"""QA settings of SetCompute, read by the shared tools in ../tools/."""
PREFIX = "fastset"
ALLOWED_PREFIXES = ("\\Set", "\\Logic")

_LAYERS = {
    "fastset-kernel": 0, "fastset-parser": 1, "fastset-store": 2, "fastset-real": 3,
    "fastset-ineq": 4, "fastset-param": 4, "fastset-finite": 4, "fastset-venn": 4,
    "fastset-logic": 4, "fastset-condition": 4, "fastset-quantifier": 4, "fastset-karnaugh": 4,
    "fastset-access": 5, "fastset": 6,
}

LINT = {
    "glob": "src/*.sty",
    "layers": _LAYERS,
    "same_layer_ok": {4},
    "base_only": {1, 2},
    "requires": True,
    "external": {"expl3"},
    "extra": {"fastset": {"fastset-table-driver", "fastset-exam", "fastset-tikz-driver"}},
    "forbid": [
        {"message": "TikZ reference in src/", "comments": True,
         "pattern": r"\\usetikzlibrary|\\begin\{tikzpicture\}|\\tikz\b"},
        {"message": "forbidden external package in src/", "comments": True,
         "pattern": r"\\RequirePackage\{(?:tikz|pgf|xcolor)\}"},
        {"message": "non-ASCII character in src/", "comments": True, "pattern": r"[^\x00-\x7F]"},
    ],
}
