"""QA settings of FuncCompute, read by the shared tools in ../tools/."""
PREFIX = "fastcalc"
ALLOWED_PREFIXES = ("\\Calc",)

LINT = {"run": [["texlua", "scripts/lint-src.lua"]]}

# fastcalc-tkztab-driver loads tkz-tab (TikZ); the default load stays TikZ-free.
TABLE_DEFAULT = False
