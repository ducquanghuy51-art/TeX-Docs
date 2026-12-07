# Compatibility: what was tested for the 2.2.0 release (2.3.0: see the note below)

Everything below was run on **one machine and one TeX distribution**: TeX Live 2025 on Windows 11 (pdfTeX 3.141592653-2.6-1.40.28,
XeTeX and LuaTeX of TeX Live 2025, `l3kernel` 2025-09-02). Nothing was run on an older TeX Live, on Linux or on macOS.

## Engine x document class x companion package (`python qa/matrix.py`)

Each cell compiles a short document in which fastgeo builds a triangle and a midpoint, reads values, formats a surd with
`\GeoGet`, and exports to TikZ. A cell passes when there is no TeX error, no fastgeo warning, and every printed value equals the
independently computed one (to 1e-9, or exactly for the surd text). **51 of 51 cells pass** (PASS=51 FAIL=0 SKIP=0).

| Document class | pdfLaTeX | XeLaTeX | LuaLaTeX |
|---|---|---|---|
| `article`, `report`, `book`, `memoir`, `scrartcl`, `amsart` | pass | pass | pass |
| `standalone`, `beamer` (inside a frame) | pass | pass | pass |
| `revtex4-2`, `llncs`, `elsarticle`, `IEEEtran` | pass | pass | pass |

| Companion packages (loaded around `fastgeo`) | pdfLaTeX | XeLaTeX | LuaLaTeX |
|---|---|---|---|
| `hyperref` before `fastgeo` | pass | pass | pass |
| `tikz` + `pgfplots`, `tcolorbox` | pass | pass | pass |
| `hyperref` + `tcolorbox` after `fastgeo` | pass | pass | pass |
| `babel[vietnamese]` + `T5` + `inputenc` | pass | not applicable | not applicable |
| `fontspec` + `unicode-math` | not applicable | pass | pass |

## The shipped documents against the ORIGINAL package (`python qa/release_diff.py`)

The golden data recorded at the first commit is the output (text and a 60 dpi raster of every page) of the package **before any
change**. Compared with the release candidate, for the 55 documents that exist in both:

* **52 are identical** in text and in every pixel of every page: the VMO solutions 2009-2026 (both versions), the Brocard, Simson-Steiner
  and locus-plot examples, and the `test_*` documents.
* **3 differ, all on purpose:**

| Document | Difference | Reason |
|---|---|---|
| `descartes_soddy_circles` | two radii are printed as exact surds, `(10+8√2)/7` and `(8√2-10)/7`, instead of `3.0448` and `0.1877` | surd recognition of `(a+b√n)/d` (phase 8) |
| `feuerbach_theorem` | the medial and orthic triangles and their labels are drawn where they belong; 6 warnings gone | the example named objects that do not exist (`T_med_A`); phase 9 |
| `test_apollonius_solvers` | `(-2, -0)` is printed `(-2, 0)` | `-0` is never printed (phase 7) |

(`test_random_generators` also differed in phases 2-9: its Test 8 read objects that never existed and passed only because missing
objects read as 0; the test is fixed, and the document is again identical to the original, now with 14 tests really passing.)

Errors and warnings (original -> release candidate): `test_diag` and `test_labels_ok` 16 errors -> 0 errors and 16 warnings (the
"Unknown message" errors became soft warnings, phase 1); `feuerbach_theorem` 6 warnings -> 0; `test_apollonius_solvers` 1 -> 1 (a
real degenerate triangle); `test_labels` (16 errors) and `test_uv` (5 errors) unchanged, they are scratch tests that use TikZ commands
outside a picture and are registered in `qa/known_broken.json`; `vmo_2016_geometry_v2.0` 0 -> 1 error, registered too: it reads a
mistyped attribute that used to be 0 and is now `nan`, which TikZ rejects (a corrected copy is in `tests/regression/`).

## Not tested

* TeX Live versions before 2025, and therefore the oldest LaTeX kernel that works. The package uses the `e` expansion type of
  `expl3`; the first kernels that have it are from 2022, so 2022 or later is *expected* to work, not *known* to.
* Linux and macOS, other `l3build` versions, `latexmk`, `arara`.
* Document classes and packages not in the tables (for example `memoir` with its own sectioning commands inside `\GeoPrint`).
* Documents longer than the repository's (the largest has 5-6 pages); memory behaviour is described in `docs/performance.md`.
* `\GeoVal` inside moving arguments other than the ones in the QA suite (`\section`, captions, `hyperref` bookmarks were tried in
  the evaluation rounds 11 and are covered by the matrix only through `hyperref` being loaded).

## Note on 2.3.0

The matrix above was measured for 2.2.0. For 2.3.0 the same suite was re-run on pdfLaTeX, XeLaTeX and LuaLaTeX of TeX Live 2025 (`python qa/qa.py run`: 2437 checks, 0 failures; `qa/matrix.py`: 51/51; `l3build check`). **Nothing else was tested**: no older TeX Live, no Linux or macOS. The IMO example documents were compiled with pdfLaTeX only.

## Note on 2.4.0 and `fastgeo-draw.sty`

Run on **TeX Live 2025 only** (the only one installed: pdfTeX 3.141592653-2.6-1.40.28, XeTeX and LuaTeX of that release), on Windows 11. **No older TeX Live, no Linux, no macOS was tested.**

* `python qa/matrix_draw.py`: **75 cells, all pass** (0 fail, 0 skip). Document classes `article`, `report`, `book`, `scrartcl`, `standalone`, `beamer` x 3 engines; companion setups `tikz` with the libraries `calc`, `arrows.meta`, `intersections`,
  `decorations.pathmorphing`, `positioning`, `shapes.geometric`; `tcolorbox`; `hyperref`; `babel[vietnamese]` + `T5` (pdfLaTeX); `fontspec` + `unicode-math` (XeLaTeX, LuaLaTeX); all of them together. A cell passes when there is no error and no warning, the figure has the
  expected paths and the theme is applied (read back from the SVG).
* Loading order (`matrix_draw.py --kind order`): the six orders of `fastgeo`, `fastgeo-draw`, `tikz`, the packages `fastgeo-theme-book` and `fastgeo-theme-exam` in both orders, and `\GeoSetup{preamble-commands=true}` before and after the packages give the same page.
* `python qa/test_preamble_vmo.py`: the two VMO examples that define wrapper commands themselves (2009, 2010) compile unchanged; with `preamble-commands=true` placed after their definitions they compile and print the same text; placed before them they fail with errors, as `UPGRADING.md` and the manual say.
* `python qa/perf_draw.py` (100 figures, pdfLaTeX, one machine, one run): see the report of phase 6 in `plans/` for the numbers.
* `l3build ctan` builds `fastgeo-ctan.zip` and `fastgeo.tds.zip` with `fastgeo.sty` and `fastgeo-draw.sty`; `l3build check` runs the log tests on both packages on three engines.

**Not tested**: the two style packages inside a real publisher class or with the fonts of a real book; the printed result of the `exam` theme on paper; a figure inside `beamer` overlays; `luaotfload`/`fontspec` font changes inside a figure; documents with thousands of figures.
