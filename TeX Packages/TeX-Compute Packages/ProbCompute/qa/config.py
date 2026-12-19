"""QA settings of ProbCompute, read by the shared tools in ../tools/."""
PREFIX = "fastprob"
ALLOWED_PREFIXES = ("\\Prob",)

_CORE = {
    "msg": set(),
    "kernel-bigint": {"msg"},
    "kernel-rat": {"msg", "kernel-bigint"},
    "parser": {"msg", "kernel-bigint", "kernel-rat"},
    "store": {"msg"},
    "solver": {"msg", "kernel-bigint", "kernel-rat", "parser", "store"},
    "comb": {"solver", "kernel-bigint", "kernel-rat", "parser", "store"},
    "newton": {"solver", "comb", "kernel-bigint", "kernel-rat", "parser", "store"},
    "urn": {"solver", "comb", "kernel-bigint", "parser", "store"},
    "incexc": {"solver", "comb", "kernel-bigint", "kernel-rat", "store"},
    "events": {"msg", "solver", "comb", "kernel-rat", "parser", "store"},
    "tree": {"msg", "solver", "comb", "kernel-rat", "parser", "store"},
    "rv": {"msg", "solver", "store", "kernel-bigint", "kernel-rat"},
    "distributions": {"rv", "solver", "store", "newton", "kernel-bigint", "kernel-rat"},
    "rv-transform": {"rv", "parser", "solver", "store", "kernel-bigint", "kernel-rat", "distributions"},
    "access": {"msg", "rv", "solver", "store", "distributions", "kernel-bigint", "kernel-rat"},
    "exam": {"msg", "access", "rv", "solver", "store", "kernel-bigint", "kernel-rat"},
    "table-driver": {"msg", "access", "solver", "store"},
    "contingency": {"msg", "solver", "tree", "kernel-bigint", "kernel-rat", "store"},
}
# The TikZ facade and its implementation files form one presentation layer.
# Dependencies within that layer are intentional, while core modules cannot
# refer back to it. Any new dependency on a core detail requires declaration.
_VISUAL = {"tikz-driver", "tikz-tree", "tikz-chart", "tikz-layouts", "tikz-theme", "tikz-cornell"}
_VISUAL_CORE = {"msg", "parser", "solver", "store", "kernel-rat", "kernel-bigint", "events", "access"}
_ALLOW = {**_CORE, **{m: _VISUAL_CORE | _VISUAL for m in _VISUAL}}
_DRIVERS = {"exam", "table-driver"} | _VISUAL

LINT = {
    "modules": {m: f"{'drivers' if m in _DRIVERS else 'src'}/fastprob-{m}.code.tex" for m in _ALLOW},
    "allow": _ALLOW,
    "symbols": {
        "definition": r"\\(?:cs_new(?:_protected)?:Npn|(?:int|bool|tl|prop|seq|box|dim|fp|clist|str|iow)_new:N"
                      r"|(?:int|tl|fp|clist|dim)_const:Nn|prg_new_conditional:Npnn)"
                      r"\s*(\\(?:__fastprob_|[gl]__fastprob_)[A-Za-z0-9_:]+)",
        "reference": r"\\(?:__fastprob_|[gl]__fastprob_)[A-Za-z0-9_:]+",
    },
    "forbid": [
        {"message": "presentation code in core", "except": _VISUAL,
         "pattern": r"\\(?:tikz\w*|pgf\w*|usetikzlibrary)\b|"
                    r"\\(?:RequirePackage|usepackage)\s*\{[^}]*(?:tikz|cornellnote)"},
        {"message": "localized text in core", "except": _VISUAL | {"table-driver"},
         "pattern": r"[^\x00-\x7F]"},
    ],
    "loader": {"file": "src/fastprob.sty", "clist": True},
}
