"""QA settings of GraphCompute, read by the shared tools in ../tools/."""
PREFIX = "fastgraph"
ALLOWED_PREFIXES = ("\\Graph",)

LINT = {"run": [["texlua", "scripts/lint-src.lua"], ["texlua", "scripts/lint-drivers.lua"]]}
