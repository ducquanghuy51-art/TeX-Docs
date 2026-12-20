"""Theme có sẵn: chữ trên nền đạt độ tương phản 4,5:1 (plan-003, 7.6)."""
import re
import unittest

from texrun import LIBRARY

SOURCES = LIBRARY / "core" / "src"


def colours(name):
    text = (SOURCES / f"tctheme-{name}.dtx").read_text(encoding="utf-8")
    return dict(re.findall(r"color\.(\w+)\s*=\s*\{HTML\}\{([0-9A-F]{6})\}", text))


def luminance(code):
    def channel(pair):
        value = int(pair, 16) / 255
        return value / 12.92 if value <= 0.04045 else ((value + 0.055) / 1.055) ** 2.4
    r, g, b = (channel(code[i:i + 2]) for i in (0, 2, 4))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


class ContrastTest(unittest.TestCase):
    def test_ink_on_canvas(self):
        base = colours("default")
        self.assertIn("ink", base)
        for path in sorted(SOURCES.glob("tctheme-*.dtx")):
            name = path.stem.removeprefix("tctheme-")
            theme = {**base, **colours(name)}
            low, high = sorted((luminance(theme["ink"]), luminance(theme["canvas"])))
            with self.subTest(theme=name):
                self.assertGreaterEqual((high + 0.05) / (low + 0.05), 4.5)


if __name__ == "__main__":
    unittest.main()
