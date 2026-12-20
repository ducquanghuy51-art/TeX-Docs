"""Đọc PPM và đếm màu của images.py."""
import tempfile
import unittest
from pathlib import Path

from images import read_ppm, share


class Ppm(unittest.TestCase):
    def test_read_and_share(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "a.ppm"
            path.write_bytes(b"P6\n2 2\n255\n" + bytes([255, 255, 255, 31, 58, 51, 31, 58, 51, 0, 0, 0]))
            width, height, pixels = read_ppm(path)
        self.assertEqual((width, height, len(pixels)), (2, 2, 12))
        self.assertEqual(share(pixels, (31, 58, 51)), 0.5)
        self.assertEqual(share(pixels, (255, 255, 255)), 0.25)


if __name__ == "__main__":
    unittest.main()
