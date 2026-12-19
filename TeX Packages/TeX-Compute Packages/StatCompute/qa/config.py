"""QA settings of StatCompute, read by the shared tools in ../tools/."""
PREFIX = "faststats"
ALLOWED_PREFIXES = ("\\Stat", "\\FastPlot")

# src/faststats.sty must load every .code.tex of src/ exactly once.
LINT = {"loader": {"file": "src/faststats.sty", "parts": "src"}}
