"""QA settings of SeqCompute, read by the shared tools in ../tools/."""
PREFIX = "fastseq"
ALLOWED_PREFIXES = ("\\Seq", "\\Fin")

_LAYERS = {
    "fastseq-kernel": 0, "fastseq-parser": 1, "fastseq-store": 2, "fastseq-sum": 3,
    "fastseq-prog": 4, "fastseq-general": 4, "fastseq-recurrence": 4, "fastseq-diff": 4,
    "fastseq-limit": 4, "fastseq-induction": 4, "fastseq-finance": 4,
    "fastseq-access": 5, "fastseq": 6,
}
_TOP = {"fastseq"}  # L6, the entry point

LINT = {
    "glob": "src/*.sty",
    "layers": _LAYERS,
    "requires": True,
    "external": {"expl3"},
    "forbid": [
        {"message": "non-ASCII character in core layer", "except": _TOP, "comments": True,
         "pattern": r"[^\x00-\x7F]"},
        {"message": "presentation/TikZ token in core layer", "except": _TOP,
         "pattern": r"\\begin\{tikzpicture\}|\\tikz\b|\\definecolor\b|\\colorlet\b|\\color\b|xcolor|pgfplots"},
    ],
}
