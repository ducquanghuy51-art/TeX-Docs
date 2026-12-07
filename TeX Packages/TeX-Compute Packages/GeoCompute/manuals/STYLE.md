# fastgeo: how the sources are organised and how to write code (phase 6)

## 1. Layout and workflow

`fastgeo.sty` is **generated**. It is written as 16 parts in `src/` (order: `src/PARTS`) and released as one file, so
users, CTAN and all test tools keep using a single `fastgeo.sty`.

| part | content |
|---|---|
| `fastgeo-core` | package header, version, layer 1 (fp registers, `\GeoVal`), layer 2 (cached strings), messages, type checks, relative zero test, scope/clear |
| `fastgeo-format` | continued fractions, surds, number formatting |
| `fastgeo-linalg` | 2D/3D vectors, determinants, Cramer solvers |
| `fastgeo-point` | `\GeoSetup`, `\GeoPoint`, `\GeoVector` |
| `fastgeo-triangle` | `\GeoTriangle` (levels), derived triangles, `\GeoRealize` |
| `fastgeo-line`, `-plane`, `-circle` | `\GeoLine`, `\GeoPlane`, `\GeoCircle` / `\GeoSphere` |
| `fastgeo-solve`, `-solve-coords`, `-solve-main` | `\GeoSolve` and its solvers (Olympiad lines/circles, Apollonius, coordinates, inversion, spiral similarity), the `\GeoSolve` dispatcher |
| `fastgeo-predicates` | `\GeoIf...` predicates and the parameter sweep |
| `fastgeo-conic` | `\GeoConic`, `\GeoArc`, `\GeoSector` |
| `fastgeo-export` | `\GeoPrint`, `\GeoGet`, `\GeoExportTikZ` |
| `fastgeo-draw` | markings, auto-clip and auto-labels, z-index, legend |
| `fastgeo-extra` | `\GeoNum`/`\GeoCalc`, assertions, `\GeoOptimize`, `\GeoLocusPlot` |

Edit a part, then assemble and test:

```bash
texlua tools/assemble.lua            # writes fastgeo.sty from src/
texlua tools/assemble.lua --check    # exit 1 if fastgeo.sty is not the assembly of src/ (qa.py run does this)
python qa/qa.py run                  # numbers, scale sweeps, degenerate cases, static lints
python qa/golden.py check            # the 60 shipped documents
l3build check                        # log-based tests on pdfTeX, XeTeX, LuaTeX
```

The version number and date live in one file, `src/VERSION` (`2.3.0 2026/11/11`); the assembler puts them in
`\ProvidesExplPackage`, and `\GeoVersion` / `\GeoVersionDate` give them to documents (the manual uses them).

**Never mix moving code with changing it.** A move is checked mechanically: `tools/split_functions.py verify <snapshot>`
re-inlines every function that the tool generated and compares with the sources before the split.

## 2. Names

* Internal functions: `\__fastgeo_<module>_<verb>:<signature>`; variables: `\l__fastgeo_<module>_<name>_<type>` (local),
  `\g__fastgeo_...` (global), `\c__fastgeo_...` (constant). Public commands: `\Geo<Name>`.
* **No digits in names** (`\__fastgeo_f_two:`, not `\__fastgeo_f_2:`): digits are not letters in expl3 and end the name.
* Signatures follow expl3: `N` token, `n` braced, `V` variable value, `e` expanded, `c` constructed name.
* Messages: `\msg_new:nnn { fastgeo } { <name> } {...}`; **every message that is used must be declared**
  (`qa/lint_messages.py`). Report problems with `\__fastgeo_issue:nnn { <class> } {...} {...}`, never with a bare
  `\msg_error`; the user chooses `warning`/`error`/`silent` with `\GeoSetup{on-error=...}`.
* An undefined result is `nan` (`\__fastgeo_fp_undef:N`), not 0, unless `legacy-zero` is on.

## 3. Rules that the tools enforce

| rule | tool (run by `qa.py run`) |
|---|---|
| `fastgeo.sty` equals the assembly of `src/` | `tools/assemble.lua --check` |
| every used message is declared | `qa/lint_messages.py` |
| a one-branch conditional (`...T` or `...F`) has exactly one branch group; no stray second group | `qa/lint_conditionals.py` |
| every `\l__fastgeo_*`, `\g__fastgeo_*` variable is declared once and none is used undeclared; no function is defined twice or called without a definition | `qa/lint_variables.py` |
| (report) length of every function | `qa/function_lengths.py` |

Variable declarations may be bulk (`\clist_map_inline:nn {a, b} { \tl_new:c { l__fastgeo_ #1 _tl } }`) or implicit
through a key (`key .tl_set:N = \l__fastgeo_x_tl` declares the variable); the linter understands both.

## 4. Style

* **One function, one purpose; at most 150 lines.** A dispatcher (`\str_case:`) calls one function per case; a
  long sequence of independent steps is cut into named parts (`qa/function_lengths.py --limit 150`). Exceptions at
  present: see `evaluation/phase6_report.md`, section 5.
* Inside the body of ANY definition a literal `#` is written `##` (inline functions: `##1`); only the definition's own
  parameters are `#1`, `#2`. This is why code can be moved between definitions without touching its hashes, and why a
  block that uses `#1` cannot be moved without passing the parameter.
* Absolute thresholds are forbidden for lengths: compare with a scale (`\__fastgeo_is_zero:nnnTF {value} {scale} {tol}`,
  see `docs/thresholds.md`).
* Do not create objects you do not need: reuse ids, use `objects=core` in loops (`docs/performance.md`).
* An expandable function (`\cs_new:Npn`) must not be given side effects; the readers `\GeoVal`, `\GeoCalc`, `\GeoNum`
  are expandable, the checkers `\GeoValCheck`, `\GeoValStrict` are not.
* Every behavioural fix needs a test that fails before the fix (`qa/cases_*.py`, `tests/`, `testfiles/`) and an entry in
  `CHANGELOG.md`.
