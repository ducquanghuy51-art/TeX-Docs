# fastcalc

A calculus back end in `expl3`.  It parses and analyses a function (variation table, special
points, asymptotes, tangents, parametric conditions, areas, volumes, kinematics, Taylor series,
Riemann sums, conics, ...) and returns the answers as *payloads* (property lists) through a
small `l3keys` API.  Drawing is done by drivers (`fastcalc-tikz-driver`, `-tkztab-driver`,
`-projection-driver`, `-json-driver`) that only read payloads.

```latex
\usepackage{fastcalc}
\ExplSyntaxOn
\fastcalc_function_new:n { name = f , expr = { x^3 - 3x } }
\fastcalc_get_variation_table:nN { func = f } \l_my_prop
\ExplSyntaxOff
```

Inside `\begin{document}` no `expl3` is needed: the LaTeX2e layer addresses payloads by string id.

```latex
\usepackage{fastcalc,fastcalc-tkztab-driver}
\FastCalcNewFunction{name=f, expr={x^3 - 3x}}
\FastCalcGetVariationTable{func=f}{vt1}
\FastCalcTkzTab{vt1}
\FastCalcCountRecords{vt1}{nodes}[\n]   % or print inline by omitting [\n]
```

* [`api/README.md`](api/README.md) -- API documentation index (`fastcalc-user-api.md` & `fastcalc-developer-api.md`).
* [`api/fastcalc-developer-api.md`](api/fastcalc-developer-api.md) -- full API reference (Vietnamese); section 7 is the LaTeX2e layer.
* `docs/demo-user-api.tex` -- worked example of the LaTeX2e layer.
* `docs/fastcalc-developer-reference.pdf` -- payload schemas, commands, keys, writing a driver.
* `design/design-002_2026-11-17_architecture-blueprint-v2.md`, `plans/` -- design and execution plan.
* `l3build check` runs the tests on pdfTeX, XeTeX and LuaTeX; `texlua scripts/gate.lua <k>` opens
  gate *k*; `texlua scripts/release.lua` builds the TDS archive.
