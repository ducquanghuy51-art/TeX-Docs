"""Kiểm tra images.py (Phụ lục C5)."""
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import images


def _write_ppm(path, width, height, rgb_list):
    body = bytes(v for rgb in rgb_list for v in rgb)
    path.write_bytes(f"P6\n{width} {height}\n255\n".encode("ascii") + body)


class ImagesTest(unittest.TestCase):
    def test_read_ppm_and_shares(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "a.ppm"
            _write_ppm(p, 2, 2, [(255, 255, 255), (0, 0, 0), (0, 0, 0), (255, 0, 0)])
            w, h, px = images.read_ppm(p)
            self.assertEqual((w, h, len(px)), (2, 2, 12))
            self.assertEqual(images.share(px, (0, 0, 0)), 0.5)
            self.assertEqual(images.non_bg_share(px), 0.75)

    def test_diff_share(self):
        a = bytes([255, 255, 255, 0, 0, 0])
        b = bytes([255, 255, 255, 255, 0, 0])
        self.assertEqual(images.diff_share(a, b), 0.5)

    def test_md5_roundtrip(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "figures.md5"
            entries = {"page-01.png": "abc123", "page-02.png": "def456"}
            path.write_text(images.format_md5_file(entries), encoding="utf-8")
            self.assertEqual(images.parse_md5_file(path), entries)

    def test_compare_pages_pass_and_fail(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            def_ppm = d / "def.ppm"
            prb_ppm = d / "prb.ppm"
            blank_ppm = d / "blank.ppm"
            def_png = d / "def.png"
            _write_ppm(def_ppm, 2, 2, [(255, 255, 255), (0, 0, 0), (255, 255, 255), (255, 255, 255)])
            _write_ppm(prb_ppm, 2, 2, [(255, 255, 0), (255, 0, 255), (255, 255, 0), (255, 255, 0)])
            _write_ppm(blank_ppm, 2, 2, [(255, 255, 255)] * 4)
            def_png.write_bytes(b"fake-png")
            digest = images.md5_file(def_png)

            errs, entries = images.compare_pages([def_ppm], [prb_ppm], [def_png], {"page-01.png": digest})
            self.assertEqual(errs, [])
            self.assertEqual(entries, {"page-01.png": digest})

            errs_blank, _ = images.compare_pages([blank_ppm], [blank_ppm], [def_png], {"page-01.png": "bad"})
            self.assertEqual(len(errs_blank), 3)

    def test_missing_pdftoppm_is_error(self):
        with tempfile.TemporaryDirectory() as tmp:
            with mock.patch("images.shutil.which", return_value=None):
                errs = images.check_package(Path(tmp))
                self.assertTrue(errs)
                self.assertIn("pdftoppm", errs[0])

    def test_probe_theme_exists(self):
        self.assertTrue(images.PROBE_THEME.is_file())
        self.assertIn("TCDefineTheme", images.PROBE_THEME.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
