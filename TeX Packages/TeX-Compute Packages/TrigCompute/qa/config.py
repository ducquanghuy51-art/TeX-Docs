"""QA settings of TrigCompute, read by the shared tools in ../tools/."""
PREFIX = "fasttrig"
ALLOWED_PREFIXES = ("\\Trig",)

_BASE = {"fasttrig-kernel", "fasttrig-parser", "fasttrig-store"}
_ANGLE = _BASE | {"fasttrig-angle"}
_ALLOW = {
    "fasttrig-kernel": set(),
    "fasttrig-parser": {"fasttrig-kernel"},
    "fasttrig-store": {"fasttrig-kernel"},
    "fasttrig-angle": _BASE,
    "fasttrig-transform": _ANGLE,
    "fasttrig-verify": _ANGLE,
    "fasttrig-triangle": _ANGLE,
    "fasttrig-wave": _ANGLE,
    "fasttrig-extrema": _ANGLE | {"fasttrig-wave"},
    "fasttrig-model": _ANGLE | {"fasttrig-triangle", "fasttrig-wave"},
    "fasttrig-roots": _ANGLE,
    "fasttrig-equation": _ANGLE | {"fasttrig-roots"},
    "fasttrig-param": _ANGLE | {"fasttrig-roots", "fasttrig-equation"},
    "fasttrig-inequality": _ANGLE | {"fasttrig-roots"},
    "fasttrig-access": {"fasttrig-kernel", "fasttrig-store"},
}
_ALLOW["fasttrig"] = set(_ALLOW) | {"fasttrig-table-driver", "fasttrig-exam", "fasttrig-tikz-driver"}

LINT = {
    "glob": "src/*.sty",
    "allow": _ALLOW,
    "requires": True,
    "forbid": [
        {"message": "non-ASCII character in src/", "comments": True, "pattern": r"[^\x00-\x7F]"},
        {"message": "forbidden \\usepackage in src/", "comments": True, "pattern": r"\\usepackage\s*(?:\[|\{)"},
        {"message": "forbidden TikZ library in src/", "comments": True, "pattern": r"\\usetikzlibrary\b"},
        {"message": "forbidden tikzpicture in src/", "comments": True, "pattern": r"\\begin\{tikzpicture\}"},
        {"message": "forbidden colour definition in src/", "comments": True,
         "pattern": r"\\definecolor\b|\\colorlet\b"},
    ],
}
