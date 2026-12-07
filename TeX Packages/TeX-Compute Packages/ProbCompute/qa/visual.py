"""Geometry checks and locked raster references for the FastProb fixtures."""

from collections import Counter, defaultdict
from fractions import Fraction
import itertools
import json
from pathlib import Path
import re
import subprocess


ROOT = Path(__file__).resolve().parents[1]
BASELINE = ROOT / "tests" / "visual" / "baseline"
FIXTURES = ("phase5-beamer", "phase5-tree-layout", "phase5-plot-layout", "phase5-theme",
            "example-08_2026-11-21_tikz-print-proof")
DPI = (150, 300)
PIXEL_DELTA = 24
PIXEL_FRACTION = 0.005


def require(condition, message):
    if not condition:
        raise ValueError(message)


def pt(value):
    require(value.endswith("pt"), f"Not a TeX point measurement: {value}")
    return float(value[:-2])


def read_geometry(output):
    manifest = {}
    for name in FIXTURES[:-1]:
        records = (output / f"{name}.fpqa").read_text(encoding="utf-8").splitlines()
        manifest[name] = [row.split("|") for row in records]
    (output / "geometry.json").write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    return manifest


def check_geometry(manifest):
    tree = manifest["phase5-tree-layout"]
    expected_leaves = "A,B/C/h,B/C/i,B/C/j,B/D/k,B/D/l,B/D/m"
    require(any(row == ["tree", "T", expected_leaves] for row in tree), "Tree DFS order")
    require(any(row[:4] == ["node", "T", "A", "1"] for row in tree), "Shallow leaf depth")
    nodes = []
    for row in tree + [["tree"]]:
        if row[0] == "tree":
            for first, second in itertools.combinations(nodes, 2):
                _, _, ax, ay, aw, ah = first
                _, _, bx, by, bw, bh = second
                require(abs(ax - bx) >= (aw + bw) / 2 or abs(ay - by) >= (ah + bh) / 2,
                        f"Tree boxes overlap: {first[0]} and {second[0]}")
            nodes = []
        if row[0] == "node":
            nodes.append([row[2], row[3], *(pt(value) for value in row[4:])])

    roles = {(row[4], row[5]) for row in tree if row[0] == "branch"}
    require({("B/C/h", "accent"), ("B/D/k", "highlight")} <= roles, "Internal Bayes hypothesis")
    require(all(row[6] for row in tree if row[0] == "branch"), "Empty edge route")
    boxes = [list(map(pt, row[2:])) for row in manifest["phase5-beamer"] if row[0] == "bbox"]
    require(len(boxes) == 2 and max(abs(a - b) for a, b in zip(*boxes)) <= 0.2, "Overlay bbox drift")

    theme = manifest["phase5-theme"]
    joints = {row[2]: Fraction(row[3]) for row in theme if row[:2] == ["value", "joint"]}
    require(joints == {"A/B": Fraction(".48"), "A/nB": Fraction(".12"),
                       "nA/B": Fraction(".08"), "nA/nB": Fraction(".32")}, "Bayes joint probabilities")
    names = {row[2] for row in theme if row[0] == "anchor"}
    require({"light-root", "dark-root", "dark-export-root"} <= names, "Embedded instance names")

    plot = manifest["phase5-plot-layout"]
    bars = Counter(row[2] for row in plot if row[0] == "bar")
    require(bars["Textbook"] == 13 and bars["Dense"] == 16, "PMF support size")
    tick_intervals = defaultdict(list)
    bar_intervals = defaultdict(list)
    for row in plot:
        if row[0] == "tick":
            x, half = map(float, row[3:])
            tick_intervals[row[1]].append((x - half, x + half))
        elif row[0] == "bar":
            x, _, half = map(float, row[4:])
            bar_intervals[row[1]].append((x - half, x + half))
    for intervals in [*tick_intervals.values(), *bar_intervals.values()]:
        require(all(left[1] <= right[0] + 1e-7
                    for left, right in itertools.pairwise(sorted(intervals))), "Tick/bar bounds overlap")
    values = {(row[1], row[2]): row[3] for row in plot if row[0] == "value"}
    require(Fraction(values["mean", "Textbook"]) == Fraction(21, 5), "Binomial mean")
    require(values["mode", "Tied"] == "1,2", "Tied binomial modes")
    require(0 < Fraction(values["tail", "Short"]) < 1, "Missing CDF tail")
    marker = {row[1]: float(row[2]) for row in plot if row[0] == "marker"}
    textbook_bars = {int(row[3]): float(row[4]) for row in plot if row[:1] == ["bar"]
                     and row[2] == "Textbook"}
    expected = textbook_bars[4] + (textbook_bars[5] - textbook_bars[4]) / 5
    require(abs(marker["Textbook"] - expected) < 1e-7 and marker["Short"] == 1,
            "Mean marker position or off-support clamp")
    require({(row[1], row[2]) for row in plot if row[0] == "fill"}
            == {("3", "1"), ("3", "2"), ("3", "3"), ("2", "1")}, "Venn shade mask")
    anchors = {row[2]: row[3:] for row in plot if row[0] == "cdf"}
    require(all(anchors.get("draw-" + anchor[6:]) == coords
                for anchor, coords in anchors.items() if anchor.startswith("short-"))
            and sum(name.startswith("short-") for name in anchors) == 8, "CDF export coordinates")

    for name, centers in (("V", [(-.68, -.33), (.68, -.33), (0, .85)]),
                          ("VTwo", [(-.65, 0), (.65, 0)])):
        regions = [row for row in plot if row[:1] == ["venn"] and row[2] == name]
        require({int(row[3]) for row in regions} == set(range(2 ** len(centers))), "Venn mask coverage")
        require(sum(Fraction(row[6]) for row in regions) == 1, "Venn atomic mass")
        for row in regions:
            x, y = map(float, row[4].strip("()").split(","))
            actual = sum(1 << bit for bit, (cx, cy) in enumerate(centers)
                         if (x - cx) ** 2 + (y - cy) ** 2 < 1.14 ** 2)
            require(actual == int(row[3]), f"Venn {row[5]} points to mask {actual}, expected {row[3]}")

    require(["grid", "10", "36"] in plot and ["grid", "2", "4"] in plot, "Grid mask count")
    pascal = {(int(row[1]), int(row[2])): row[3] for row in plot if row[0] == "pascal"}
    require("fastprob/highlight" in pascal[4, 2] and "fastprob/accent" in pascal[4, 2]
            and "fastprob/accent" in pascal[6, 3], "Pascal row and hockey-stick roles")


def tool_version(command):
    result = subprocess.run(command, check=True, capture_output=True, text=True)
    return (result.stdout or result.stderr).splitlines()[0].strip()


def pdf_fonts(path):
    result = subprocess.run(["pdffonts", str(path)], check=True, capture_output=True, text=True)
    return sorted({re.sub(r"^[A-Z]{6}\+", "", line.split()[0])
                   for line in result.stdout.splitlines()[2:] if line.strip()})


def render(engine, output):
    from PIL import Image, ImageChops, __version__

    metadata = {
        "engine": tool_version([engine, "--version"]),
        "poppler": tool_version(["pdftoppm", "-v"]),
        "pillow": __version__,
        "fonts": {name: pdf_fonts(output / f"{name}.pdf") for name in FIXTURES},
    }
    target = output / "rasters"
    target.mkdir(exist_ok=True)
    files = set()
    for dpi in DPI:
        folder = target / str(dpi)
        folder.mkdir(exist_ok=True)
        variants = [(name, name, []) for name in FIXTURES]
        variants.append(("phase5-theme", "phase5-theme-gray", ["-gray"]))
        for name, label, options in variants:
            prefix = folder / label
            for stale in folder.glob(f"{label}-[0-9]*.png"):
                stale.unlink()
            raster = subprocess.run(["pdftoppm", "-r", str(dpi), "-png", *options,
                                     str(output / f"{name}.pdf"), str(prefix)],
                                    check=True, capture_output=True)
            require(b"Syntax Error" not in raster.stderr, f"Invalid PDF references in {name}")
            for file in folder.glob(f"{label}-[0-9]*.png"):
                with Image.open(file) as raw:
                    image = raw.convert("RGB")
                    if name.startswith("example-08"):
                        red, green, blue = image.split()
                        require(ImageChops.difference(red, green).getbbox() is None
                                and ImageChops.difference(red, blue).getbbox() is None,
                                "Print-proof PDF contains chromatic pixels")
                    difference = ImageChops.difference(image, Image.new("RGB", image.size, "white"))
                    bbox = difference.convert("L").point(lambda v: 255 if v > 5 else 0).getbbox()
                    require(bbox is not None, f"Blank page {file.name}")
                    image.crop(bbox).save(file, optimize=True)
                files.add(file.relative_to(target))
    return target, metadata, files


def compare_images(current, reference, diff_path):
    from PIL import Image, ImageChops

    with Image.open(current) as first, Image.open(reference) as second:
        size = tuple(max(a, b) for a, b in zip(first.size, second.size))
        a = Image.new("RGB", size, "white")
        b = a.copy()
        a.paste(first, (0, 0))
        b.paste(second, (0, 0))
        diff = ImageChops.difference(a, b)
        channels = diff.split()
        mask = ImageChops.lighter(ImageChops.lighter(channels[0], channels[1]), channels[2])
        changed = sum(mask.histogram()[PIXEL_DELTA + 1:]) / (size[0] * size[1])
    if changed > PIXEL_FRACTION:
        diff_path.parent.mkdir(parents=True, exist_ok=True)
        diff.save(diff_path)
    return changed


def verify(engine, output, action, baseline_root=BASELINE):
    import shutil

    check_geometry(read_geometry(output))
    target, metadata, images = render(engine, output)
    reference = baseline_root / engine
    if action == "record":
        require(not reference.exists(), f"Refusing to replace existing baseline {reference}")
        shutil.copytree(target, reference)
        (reference / "environment.json").write_text(
            json.dumps(metadata, indent=2) + "\n", encoding="utf-8"
        )
        shutil.copyfile(output / "geometry.json", reference / "geometry.json")
        print(f"{engine} recorded {len(images)} visual references")
        return

    expected = json.loads((reference / "environment.json").read_text(encoding="utf-8"))
    require(expected == metadata, f"{engine} baseline environment or PDF fonts changed")
    require(images == {p.relative_to(reference) for p in reference.rglob("*.png")},
            f"{engine} baseline page inventory changed")
    failures = []
    max_change = 0.0
    for item in sorted(images):
        changed = compare_images(target / item, reference / item, output / "visual-diff" / item)
        max_change = max(max_change, changed)
        if changed > PIXEL_FRACTION:
            failures.append(f"{item}: {changed:.2%}")
    require(not failures, f"{engine} visual review required: {', '.join(failures)}")
    print(f"{engine} geometry PASS, {len(images)} images PASS, max delta {max_change:.2%}")
