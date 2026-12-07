"""Check architectural boundaries for LPCompute's LaTeX modules."""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LAYERS = {
    "msg": 0, "kernel-bigint": 0, "kernel-rat": 0,
    "parser": 1, "store": 3,
    "solver-gauss": 4, "solver-param": 4, "solver-region": 4,
    "solver-simplex": 4, "solver-matrix": 4,
    "pedagogy": 5, "tikz": 6,
}
DEFINITION = re.compile(
    r"\\cs_(?:new|set)(?:_protected)?:Npn\s+(\\__lpcompute_[a-z_]+:[a-zA-Z]+)"
)
REFERENCE = re.compile(r"\\__lpcompute_[a-z_]+:[a-zA-Z]+")
VISUAL = re.compile(
    r"\\(?:tikz[a-zA-Z]*|pgf[a-zA-Z]*|textbf|texttt|fbox|parbox|includegraphics|xrightarrow)\b"
    r"|\\begin\s*\{(?:tabular|array|(?:p|b|v|V)?matrix|aligned|tikzpicture|enumerate|itemize)\}"
)
FLOAT = re.compile(r"\\fp_(?:eval|compare(?:_p)?|set|gset|to_int):\w+")
EXPORT_BRIDGE = re.compile(
    r"\\cs_new:Npn\s+\\__lpcompute_rat_to_fp:n\s+#1\s*"
    r"\{\\fp_eval:n\{\(\\__lpcompute_rat_p:n\{#1\}\)/"
    r"\(\\__lpcompute_rat_q:n\{#1\}\)\}\}"
)


def code(path):
    return re.sub(r"(?<!\\)%[^\n]*", "", path.read_text(encoding="utf-8"))


def main():
    modules = {}
    for name, layer in LAYERS.items():
        subdir = "drivers" if name in ("pedagogy", "tikz") else "src"
        path = ROOT / subdir / f"lpcompute-{name}.code.tex"
        if not path.exists() and name == "tikz":
            continue
        modules[name] = layer, code(path)

    owners = {}
    for name, (layer, source) in modules.items():
        for symbol in DEFINITION.findall(source):
            owners[symbol] = name, layer

    failures = set()
    for name, (layer, source) in modules.items():
        for symbol in REFERENCE.findall(source):
            if symbol in owners:
                owner, dependency = owners[symbol]
                if dependency > layer:
                    failures.add(f"{name} (L{layer}) -> {owner} (L{dependency}): {symbol}")
        if layer <= 4:
            for match in VISUAL.finditer(source):
                failures.add(f"{name}: presentation in computational layer: {match.group()}")
            numeric_source = EXPORT_BRIDGE.sub("", source) if name == "kernel-rat" else source
            for match in FLOAT.finditer(numeric_source):
                failures.add(f"{name}: floating point in computational layer: {match.group()}")
            if name != "kernel-rat" and r"\__lpcompute_rat_to_fp:n" in source:
                failures.add(f"{name}: floating-point export used before drawing")
    if failures:
        raise SystemExit("\n".join(sorted(failures)))
    print("T12: LPCompute layer checks passed")


if __name__ == "__main__":
    main()

