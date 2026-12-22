"""Kiểm tra tcgen.py (Phụ lục C2)."""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import tcgen
import texrun

SAMPLE_TOML = """\
name      = "fastsample"
prefix    = "Sample"
meaning   = "Sample package of TeX-Compute Library"
draw      = true
tolerance = 1e-9

[objects.Pair]
module  = "pair"
meaning = "Two rational numbers"
input   = ["a!", "b!"]
solve   = { keys = [], fields = { sum = "rat", product = "rat", quotient = "rat" } }
draw    = { keys = [], reads = ["a", "b"] }
limits  = { a = 100 }
uses    = []

[roles]
"sample.point" = "point"

[messages.empty-pair]
vi   = "Cap so '#1' rong."
en   = "Pair '#1' is empty."
args = 1

[exceptions]
"""

EXTRA_KEYS = {
    "a": {"type": "rat", "meaning": "First number", "owner": "fastsample", "example": "3/4"},
    "b": {"type": "rat", "meaning": "Second number", "owner": "fastsample", "example": "-2"},
}


class TcGenTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name) / "SampleCompute"
        self.root.mkdir()
        (self.root / "package.toml").write_text(SAMPLE_TOML, encoding="utf-8")
        self.keys = {**texrun.load_keys(), **EXTRA_KEYS}

    def test_generate_sample_package(self):
        manifest = texrun.load_package(self.root)
        files = tcgen.generate_files(self.root, manifest, self.keys)
        expected = {
            "src/fastsample.dtx",
            "src/fastsample-api.dtx",
            "src/fastsample-msg.dtx",
            "drivers/fastsample-draw.dtx",
            "bench/load.tex",
            "bench/load-draw.tex",
            "bench/figures.tex",
            "testfiles/contract-load-01.lvt",
            "testfiles/contract-load-02.lvt",
            "testfiles/contract-keys-01.lvt",
            "testfiles/contract-order-01.lvt",
            "testfiles/contract-atomic-01.lvt",
            "testfiles/contract-groups-01.lvt",
        }
        self.assertTrue(expected.issubset(files.keys()))
        for rel, content in files.items():
            with self.subTest(file=rel):
                self.assertTrue(content.startswith(tcgen.TEX_HEADER))
                self.assertNotIn("\r", content)
                for line in content.splitlines():
                    self.assertEqual(line, line.rstrip())

        api = files["src/fastsample-api.dtx"]
        self.assertIn(r"\tc_object_declare:nnn { Pair } { sum, product, quotient } { a, b }", api)
        self.assertIn(r"\tc_command_new:nnn { SampleDefinePair }", api)
        self.assertIn(r"\tc_command_new:nnn { SampleSolvePair }", api)
        self.assertIn(r"\tc_command_new:nnn { SampleDrawPair }", api)
        self.assertIn(r"\tc_object_limit:nn { a } { 100 }", api)
        self.assertIn(r"\tc_theme_new_role:nn { sample.point } { point }", api)

        msg = files["src/fastsample-msg.dtx"]
        self.assertIn(r"\tc_msg_new:nnnn { fastsample } { empty-pair }", msg)
        self.assertIn("Pair~'#1'~is~empty.", msg)

        entry = files["src/fastsample.dtx"]
        self.assertIn(r"\DocInput{fastsample-pair.dtx}", entry)
        self.assertIn(r"\DocInput{fastsample-draw-pair.dtx}", entry)
        self.assertIn(r"\RequirePackage { tccore }", entry)

    def test_generate_core_keys_dtx(self):
        core_dir = Path(self.tmp.name) / "core"
        core_dir.mkdir()
        core_manifest = {
            "name": "tccore",
            "prefix": "TC",
            "meaning": "Core",
            "draw": False,
            "objects": {},
            "messages": {},
            "roles": {},
        }
        files = tcgen.generate_files(core_dir, core_manifest, self.keys)
        self.assertIn("src/tccore-keys.dtx", files)
        self.assertIn(r"\tc_setup_key:nnn { locale } { choice } { vi }", files["src/tccore-keys.dtx"])
        self.assertIn(r"\tc_setup_choices:nn { locale } { vi, en }", files["src/tccore-keys.dtx"])
        self.assertNotIn(r"\RequirePackage { tccore }", files["src/tccore.dtx"])

    def test_check_detects_single_line_drift(self):
        script = texrun.LIBRARY / "tools" / "tcgen.py"
        # First generate with the real library keys (which exist in keys.toml)
        proc = subprocess.run(
            [sys.executable, str(script), "--package", str(self.root)],
            capture_output=True, text=True,
        )
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        ok = subprocess.run(
            [sys.executable, str(script), "--package", str(self.root), "--check"],
            capture_output=True, text=True,
        )
        self.assertEqual(ok.returncode, 0, ok.stdout + ok.stderr)

        api_path = self.root / "src" / "fastsample-api.dtx"
        api_path.write_text(api_path.read_text(encoding="utf-8") + "% drift\n", encoding="utf-8")
        bad = subprocess.run(
            [sys.executable, str(script), "--package", str(self.root), "--check"],
            capture_output=True, text=True,
        )
        self.assertEqual(bad.returncode, 1)
        self.assertIn("src/fastsample-api.dtx", bad.stdout)

    def test_stubs_create_missing_and_never_overwrite(self):
        manifest = texrun.load_package(self.root)
        # Pre-create an existing file
        mod_path = self.root / "src" / "fastsample-pair.dtx"
        mod_path.parent.mkdir(parents=True, exist_ok=True)
        mod_path.write_text("% keep me\n", encoding="utf-8")

        created = tcgen.generate_stubs(self.root, manifest)
        created_names = {p.relative_to(self.root).as_posix() for p in created}
        self.assertNotIn("src/fastsample-pair.dtx", created_names)
        self.assertEqual(mod_path.read_text(encoding="utf-8"), "% keep me\n")
        self.assertIn("testfiles/pair-01.lvt", created_names)
        self.assertIn("oracle/pair.py", created_names)
        self.assertIn("drivers/fastsample-draw-pair.dtx", created_names)
        self.assertIn("testfiles/pair-draw-01.lvt", created_names)

        draw_stub = (self.root / "drivers" / "fastsample-draw-pair.dtx").read_text(encoding="utf-8")
        self.assertIn("not-implemented", draw_stub)
        self.assertIn("SampleDrawPair", draw_stub)
        oracle_stub = (self.root / "oracle" / "pair.py").read_text(encoding="utf-8")
        self.assertIn("raise NotImplementedError", oracle_stub)


if __name__ == "__main__":
    unittest.main()
