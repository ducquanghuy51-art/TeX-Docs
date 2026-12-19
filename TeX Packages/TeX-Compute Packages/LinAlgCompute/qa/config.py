"""QA settings of LinAlgCompute, read by the shared tools in ../tools/."""
PREFIX = "fastlinalg"
ALLOWED_PREFIXES = ("\\LinAlg", "\\LP")

_LAYERS = {
    "msg": 0, "kernel-bigint": 0, "kernel-rat": 0,
    "parser": 1, "store": 3,
    "solver-gauss": 4, "solver-param": 4, "solver-region": 4,
    "solver-simplex": 4, "solver-matrix": 4,
    "pedagogy": 5, "tikz": 6,
}
_DRIVERS = {"pedagogy", "tikz"}  # presentation layers, L5 and L6
_EXPORT_BRIDGE = (
    r"\\cs_new:Npn\s+\\__lpcompute_rat_to_fp:n\s+#1\s*"
    r"\{\\fp_eval:n\{\(\\__lpcompute_rat_p:n\{#1\}\)/"
    r"\(\\__lpcompute_rat_q:n\{#1\}\)\}\}"
)

LINT = {
    "modules": {m: f"{'drivers' if m in _DRIVERS else 'src'}/lpcompute-{m}.code.tex" for m in _LAYERS},
    "optional": {"tikz"},
    "layers": _LAYERS,
    "same_layer_ok": set(_LAYERS.values()),
    "symbols": {
        "definition": r"\\cs_(?:new|set)(?:_protected)?:Npn\s+(\\__lpcompute_[a-z_]+:[a-zA-Z]+)",
        "reference": r"\\__lpcompute_[a-z_]+:[a-zA-Z]+",
    },
    "forbid": [
        {"message": "presentation in computational layer", "except": _DRIVERS,
         "pattern": r"\\(?:tikz[a-zA-Z]*|pgf[a-zA-Z]*|textbf|texttt|fbox|parbox|includegraphics|xrightarrow)\b"
                    r"|\\begin\s*\{(?:tabular|array|(?:p|b|v|V)?matrix|aligned|tikzpicture|enumerate|itemize)\}"},
        {"message": "floating point in computational layer", "except": _DRIVERS,
         "drop": {"kernel-rat": _EXPORT_BRIDGE},
         "pattern": r"\\fp_(?:eval|compare(?:_p)?|set|gset|to_int):\w+"},
        {"message": "floating-point export used before drawing", "except": _DRIVERS | {"kernel-rat"},
         "pattern": r"\\__lpcompute_rat_to_fp:n"},
    ],
}
