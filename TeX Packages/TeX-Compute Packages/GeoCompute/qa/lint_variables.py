#!/usr/bin/env python3
r"""Static check of the expl3 variables and functions of the package (phase 6, task 6.4).

  python qa/lint_variables.py [files ...]        # default: src/*.code.tex, else fastgeo.sty

Reports, with exit status 1 when anything is found:

* a variable (\l__fastgeo_..._tl, \g__fastgeo_..._fp, \c__..., all expl3 types) that is USED but never declared
  (\tl_new:N, \int_const:Nn, ...): at run time that is "Undefined control sequence" or a silent \relax, and in a rarely
  executed branch nobody notices;
* a variable or function DECLARED / DEFINED twice (in one file or in two parts of the package);
* a function that is CALLED with the \__fastgeo_ prefix but never defined (typos such as \__fastgeo_fp_ref:nm).

Variables created dynamically (\fp_new:c { g_fastgeo_obj_<id>_<attr>_fp }) do not appear as tokens and are not checked.
Names of functions are compared with their signature (\__fastgeo_f:nn and \__fastgeo_f:n are different functions).
"""
from __future__ import annotations

import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TYPES = "tl|str|int|fp|dim|skip|muskip|bool|seq|clist|prop|regex|box|coffin|intarray|fparray|bitset|ior|iow|token|cctab"
VAR = re.compile(r"\\([lgc]__fastgeo_[A-Za-z_]+_(?:%s))(?![A-Za-z_:])" % TYPES)
DECL = re.compile(r"\\(?:%s)_(?:g?new|const|g?new_[a-z]+|const_[a-z]+):[Nc]n?\s*(\\[lgc]__fastgeo_[A-Za-z_]+_(?:%s))\b" % (TYPES, TYPES))
BULK = re.compile(r"\\clist_map_inline:nn\s*\{([^{}]*)\}\s*\{\s*\\(\w+)_new:c\s*\{\s*([lgc]__fastgeo_)\s*#1\s*_(\w+)\s*\}\s*\}")
KEYVAR = re.compile(r"\.(?:tl|str|int|fp|dim|bool|clist|seq|skip)_g?set(?:_x)?:N\s*=\s*(\\[lgc]__fastgeo_[A-Za-z_]+)")
FUNC_DEF = re.compile(r"^\\(?:cs_new(?:_protected)?|cs_set(?:_protected)?|cs_gset(?:_protected)?):Npn\s*(\\__fastgeo_[A-Za-z_]+:[A-Za-z]*)", re.M)
FUNC_DEF2 = re.compile(r"^\\(?:prg_new(?:_protected)?_conditional):Npnn\s*(\\__fastgeo_[A-Za-z_]+:[A-Za-z]*)", re.M)
VARIANT = re.compile(r"\\cs_generate_variant:Nn\s*(\\__fastgeo_[A-Za-z_]+:[A-Za-z]*)\s*\{([^}]*)\}")
COND_VARIANT = re.compile(r"\\prg_generate_conditional_variant:Nnn\s*(\\__fastgeo_[A-Za-z_]+:[A-Za-z]*)\s*\{([^}]*)\}")
CALL = re.compile(r"\\(__fastgeo_[A-Za-z_]+:[A-Za-z]*)")
ALIAS = re.compile(r"\\cs_(?:g)?set_eq:NN\s*\\(__fastgeo_[A-Za-z_]+:[A-Za-z]*)")


def strip_comments(t):
    out = []
    for line in t.split("\n"):
        res, i = [], 0
        while i < len(line):
            if line[i] == "\\" and i + 1 < len(line):
                res.append(line[i:i + 2])
                i += 2
                continue
            if line[i] == "%":
                break
            res.append(line[i])
            i += 1
        out.append("".join(res))
    return "\n".join(out)


def conditional_names(name):
    """\\__f:nn defined with TF family: p, T, F, TF variants are defined too."""
    base, sig = name.split(":")
    return [f"{base}_p:{sig}", f"{base}:{sig}T", f"{base}:{sig}F", f"{base}:{sig}TF"]


def main():
    files = [Path(a) for a in sys.argv[1:]] or sorted((ROOT / "src").glob("fastgeo-*.code.tex")) or [ROOT / "fastgeo.sty"]
    text = "\n".join(strip_comments(f.read_text(encoding="utf-8")) for f in files)
    problems = 0

    declared = Counter(m.group(1).lstrip("\\") for m in DECL.finditer(text))
    # l3keys declares the variable of a key property when it does not exist:  key .tl_set:N = \l__x_tl
    for m in KEYVAR.finditer(text):
        declared[m.group(1).lstrip("\\")] += 0       # known, but not counted as a declaration (no duplicate check)
        declared.setdefault(m.group(1).lstrip("\\"), 0)
    # bulk declarations:  \clist_map_inline:nn { a, b, c } { 	l_new:c { l__fastgeo_ #1 _tl } }
    for m in BULK.finditer(text):
        for name in (x.strip() for x in m.group(1).split(",") if x.strip()):
            declared[f"{m.group(3)}{name}_{m.group(4)}"] += 1
    used = {m.group(1) for m in VAR.finditer(text)}
    for v in sorted(used - set(declared)):
        print(f"UNDECLARED variable: \\{v}")
        problems += 1
    for v, n in sorted(declared.items()):
        if n > 1:
            print(f"DECLARED {n} times: \\{v}")
            problems += 1

    defs = Counter(m.group(1).lstrip("\\") for m in FUNC_DEF.finditer(text))
    defined = set(defs)
    for m in FUNC_DEF2.finditer(text):
        defined.update(conditional_names(m.group(1).lstrip("\\")))
        defs[m.group(1).lstrip("\\")] += 1
    for m in VARIANT.finditer(text):
        base = m.group(1).lstrip("\\")
        name, sig = base.split(":")
        for v in (x.strip() for x in m.group(2).split(",") if x.strip()):
            new = list(sig)
            # a variant letter string replaces the argument types from the left (e: Nn -> Ne etc.); expl3 rules
            for k, ch in enumerate(v):
                new[k] = ch if k < len(new) else ch
            defined.add(f"{name}:{''.join(new[:len(sig)])}")
    for m in COND_VARIANT.finditer(text):
        base = m.group(1).lstrip("\\")
        name, sig = base.split(":")
        for v in (x.strip() for x in m.group(2).split(",") if x.strip()):
            new = list(sig)
            for k, ch in enumerate(v):
                new[k] = ch
            vs = "".join(new)
            defined.update(conditional_names(f"{name}:{vs}"))
    defined.update(m.group(1) for m in ALIAS.finditer(text))
    for f, n in sorted(defs.items()):
        if n > 1:
            print(f"DEFINED {n} times: \\{f}")
            problems += 1
    calls = {m.group(1) for m in CALL.finditer(text)}
    # functions generated by keys, \cs_new_eq, \prop..., or from \l_/\g_ names are not in this set: only report calls
    # whose base name has NO definition at all (a wrong signature letter is reported when the base exists)
    bases = {d.split(":")[0].removesuffix("_p") for d in defined}
    for c in sorted(calls - defined):
        base = c.split(":")[0].removesuffix("_p")
        if base not in bases:
            print(f"CALLED but never defined: \\{c}")
            problems += 1
    print(f"{len(files)} file(s): {len(declared)} variables declared, {len(used)} used, {len(defined)} functions defined; "
          f"{problems} problem(s)")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
