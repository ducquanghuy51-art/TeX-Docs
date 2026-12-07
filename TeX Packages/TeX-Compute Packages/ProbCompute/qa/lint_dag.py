"""Check dependencies and presentation boundaries for the loaded core."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MODULES = {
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
VISUAL_PARTS = {"tikz-driver", "tikz-tree", "tikz-chart", "tikz-layouts",
                "tikz-theme", "tikz-cornell"}
VISUAL_CORE = {"msg", "parser", "solver", "store", "kernel-rat", "kernel-bigint",
               "events", "access"}
MODULES.update({name: VISUAL_CORE | VISUAL_PARTS for name in VISUAL_PARTS})

CONTROL_SEQUENCE = r"\\(?:__fastprob_|__fp_|[gl]__(?:fastprob|fp)_)[A-Za-z0-9_:]+"
DEFINITION = re.compile(
    r"\\(?:cs_new(?:_protected)?:Npn|(?:int|bool|tl|prop|seq|box|dim|fp|clist|str|iow)_new:N|(?:int|tl|fp|clist|dim)_const:Nn|prg_new_conditional:Npnn)"
    r"\s*(" + CONTROL_SEQUENCE + ")"
)
PRESENTATION = re.compile(r"\\(?:tikz\w*|pgf\w*|usetikzlibrary)\b|"
                          r"\\(?:RequirePackage|usepackage)\s*\{[^}]*(?:tikz|cornellnote)")

sources = {}
owners = {}
for module in MODULES:
    subdir = "drivers" if module in ({"exam", "table-driver"} | VISUAL_PARTS) else "src"
    path = ROOT / subdir / f"fastprob-{module}.code.tex"
    source = re.sub(r"(?m)(?<!\\)%.*$", "", path.read_text(encoding="utf-8"))
    sources[module] = source
    for symbol in DEFINITION.findall(source):
        owners[symbol] = module

errors = []
loader = (ROOT / "src" / "fastprob.sty").read_text(encoding="utf-8")
loaded = set()
for grp in re.findall(r"\\clist_map_inline:nn\s*\{([^}]+)\}", loader):
    loaded.update(x.strip() for x in grp.split(",") if x.strip())
if loaded != MODULES.keys():
    errors.append(f"Unclassified loader modules: {sorted(loaded ^ MODULES.keys())}")
for module, source in sources.items():
    if module not in VISUAL_PARTS and (PRESENTATION.search(source) or
                                      (module != "table-driver" and not source.isascii())):
        errors.append(f"{module}: presentation code or localized text in core")
    for symbol in sorted(set(re.findall(CONTROL_SEQUENCE, source))):
        owner = owners.get(symbol)
        if owner and owner not in MODULES[module] | {module}:
            errors.append(f"{module}: forbidden dependency on {owner} via {symbol}")

if errors:
    raise SystemExit("\n".join(errors))
print("FastProb DAG: OK")
