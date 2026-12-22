"""Kiểm tra texrun.py (Phụ lục C1)."""
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import texrun


class TexRunTest(unittest.TestCase):
    def test_discover_puts_core_first_and_finds_sample(self):
        with tempfile.TemporaryDirectory() as tmp:
            lib = Path(tmp)
            for rel in ("AlphaCompute", "core", "tools/templates/SampleCompute"):
                pkg = lib / rel
                pkg.mkdir(parents=True)
                (pkg / "package.toml").write_text('name = "x"\nprefix = "X"\n', encoding="utf-8")
            (lib / "NoManifestCompute").mkdir()
            names = [p.name for p in texrun.discover(lib)]
            self.assertEqual(names, ["core", "AlphaCompute", "SampleCompute"])

    def test_load_package_reads_prefix(self):
        with tempfile.TemporaryDirectory() as tmp:
            pkg = Path(tmp) / "SampleCompute"
            pkg.mkdir()
            (pkg / "package.toml").write_text('name = "fastsample"\nprefix = "Sample"\n', encoding="utf-8")
            manifest = texrun.load_package(pkg)
            self.assertEqual(manifest["prefix"], "Sample")
        sample = texrun.TEMPLATES / "SampleCompute"
        self.assertEqual(texrun.load_package(sample)["name"], "fastsample")

    def test_load_keys_reads_library_keys(self):
        keys = texrun.load_keys()
        self.assertIn("id", keys)
        self.assertEqual(keys["id"]["type"], "id")
        self.assertIn("locale", keys)
        self.assertEqual(keys["locale"]["default"], "vi")

    def test_load_keys_supports_temp_library(self):
        with tempfile.TemporaryDirectory() as tmp:
            lib = Path(tmp)
            (lib / "keys.toml").write_text(
                '[keys.a]\ntype = "rat"\nmeaning = "A"\nowner = "x"\nexample = "1"\n',
                encoding="utf-8",
            )
            keys = texrun.load_keys(lib)
            self.assertEqual(keys["a"]["type"], "rat")

    def test_tex_env_adds_override(self):
        env = texrun.tex_env(TC_TEST_VAR="ok")
        self.assertEqual(env["TC_TEST_VAR"], "ok")


if __name__ == "__main__":
    unittest.main()
