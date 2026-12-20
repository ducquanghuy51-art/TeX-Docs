#!/usr/bin/env python3
"""Conventions shared by the *Compute packages, checked on src/ and drivers/.

  dates   package dates and *VersionDate are written YYYY-MM-DD
  keys    a snake_case key exists only as the alias of a kebab-case key
  digits  a precision or digits key exists only as the alias of decimals
  table   the table option is on by default (TABLE_DEFAULT = False in qa/config.py
          exempts a package whose table driver loads TikZ)
"""
import re
import sys
from pathlib import Path

from common import config, parser

DATE_LINE = re.compile(r"\\Provides(?:Expl)?(?:Package|Class|File)|VersionDate\s*\{")
SLASH_DATE = re.compile(r"\b20\d\d/\d\d/\d\d\b")
SNAKE_KEY = re.compile(r"^[ \t]*,?[ \t]*([a-z]+(?:_[a-z0-9]+)+)[ \t]*\.[a-z_]+(?::\w+)?[ \t]*[=:]", re.M)
OLD_DIGITS = re.compile(r"^[ \t]*(precision|digits)[ \t]*\.(?:int|tl)_(?:g?set)", re.M)
DECIMALS = re.compile(r"^[ \t]*decimals[ \t]*\.", re.M)
TABLE_ON = re.compile(r"^\\bool_set_true:N\s+\\l__\w+_opt_table_bool", re.M)


def check(root: Path, table_default: bool) -> list:
    errors = []
    has_table_on = False
    for folder in ("src", "drivers"):
        for path in sorted((root / folder).glob("*")):
            if path.name == "VERSION" and SLASH_DATE.search(path.read_text(encoding="utf-8")):
                errors.append(f"{folder}/VERSION: date is not YYYY-MM-DD")
            if not (path.suffix in (".sty", ".cls") or path.name.endswith(".code.tex")):
                continue
            text = path.read_text(encoding="utf-8", errors="replace")
            rel = f"{folder}/{path.name}"
            for number, line in enumerate(text.splitlines(), 1):
                if DATE_LINE.search(line) and SLASH_DATE.search(line):
                    errors.append(f"{rel}:{number}: date is not YYYY-MM-DD")
            for match in SNAKE_KEY.finditer(text):
                kebab = match[1].replace("_", "-")
                if not re.search(rf"^[ \t]*,?[ \t]*{kebab}[ \t]*\.", text, re.M):
                    number = text.count("\n", 0, match.start(1)) + 1
                    errors.append(f"{rel}:{number}: key '{match[1]}' has no kebab-case form '{kebab}'")
            if not DECIMALS.search(text):
                for match in OLD_DIGITS.finditer(text):
                    number = text.count("\n", 0, match.start(1)) + 1
                    errors.append(f"{rel}:{number}: key '{match[1]}' has no 'decimals' form")
            has_table_on = has_table_on or bool(TABLE_ON.search(text))
    if has_table_on != table_default:
        errors.append(f"table option: default is {'on' if has_table_on else 'off'}, expected {'on' if table_default else 'off'}")
    return errors


def main() -> int:
    root = parser(__doc__).parse_args().package.resolve()
    errors = check(root, config(root).get("TABLE_DEFAULT", True))
    for error in errors:
        print("CONVENTION:", error)
    if errors:
        return 1
    print(f"Conventions check passed: {root.name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
