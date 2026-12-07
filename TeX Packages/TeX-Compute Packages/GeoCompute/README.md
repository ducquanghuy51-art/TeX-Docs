# fastgeo

`fastgeo` is a pure `expl3` package for 2D and 3D computational geometry: it computes points, lines, circles, triangles and
their classical centres, conics, planes and spheres, transformations and theorems (Pascal, Desargues, Miquel, Droz-Farny, ...),
keeps every result as a 16-digit number you can use in TikZ coordinates, and prints results as exact surds or fractions.

```latex
\documentclass{article}
\usepackage{tikz}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={0,0}}\GeoPoint{id=B,pos={4,0}}\GeoPoint{id=C,pos={1,3}}
\GeoTriangle{id=T,points={A,B,C}}
Area $\GeoPrint{T.area}$, circumradius $\GeoPrint{T.R}$, orthocentre $\GeoPrint{T_orthocenter}$.
\begin{tikzpicture}
  \GeoExportTikZ{A,B,C,T_orthocenter}
  \draw (A)--(B)--(C)--cycle; \fill (T_orthocenter) circle (2pt);
\end{tikzpicture}
\end{document}
```

* **API Reference:** [`api/README.md`](./api/README.md) · [`api/fastgeo-user-api.md`](./api/fastgeo-user-api.md) (User) · [`api/fastgeo-developer-api.md`](./api/fastgeo-developer-api.md) (Developer).
* **Manual:** `fastgeo-manual.tex` (typeset with XeLaTeX or LuaLaTeX). Part IV lists every command with its syntax, mathematical
  convention, output fields and known limits.
* **Upgrading:** [`manuals/UPGRADING.md`](manuals/UPGRADING.md) lists every visible change and the way back (`\GeoSetup{compat=2.1}`).
* **Changes:** [`CHANGELOG.md`](CHANGELOG.md).
* **Style packages (2.4):** `fastgeo-draw.sty` is a neutral drawing layer with themes (`\usepackage{fastgeo-draw}`); `examples/themes/` has two sample style packages (book, print-safe exam), a template for your own and a demo;
  Part V of the manual and `manuals/fastgeo-draw-reference.md` explain how to write one.

## Requirements

LaTeX with `expl3` and the `e` expansion type (LaTeX 2022 or later); `amsmath` and `array`. Works with pdfLaTeX, XeLaTeX and LuaLaTeX.
TikZ is needed only for `\GeoExportTikZ` and the drawing helpers. **Tested** on TeX Live 2025 only (see `manuals/compatibility.md`:
12 document classes, six companion-package setups, three engines); older TeX Live versions have not been tested.

## Installing

Copy `fastgeo.sty` (and `fastgeo-draw.sty` if you want figure themes) where LaTeX finds it (next to your document, or in a `texmf` tree), or `l3build ctan` to build an archive.
`fastgeo.sty` is **generated** from the files in `src/` by `texlua tools/assemble.lua`; to change the package edit those files.

## Quality assurance

| What | Command |
|---|---|
| numeric checks against independent references (3 engines) | `python qa/qa.py run --engine pdflatex` (also `xelatex`, `lualatex`) |
| the shipped documents, text and pixels | `python qa/golden.py check` |
| log-based tests | `l3build check` |
| engine x class x package matrix | `python qa/matrix.py` |
| comparison with the original package | `python qa/release_diff.py` |
| findings of the evaluation against the tests | `python qa/acceptance.py` |
| command coverage | `python tools/coverage.py --check` |

See `qa/README.md` for the details.

## Licence

`fastgeo` is **free for everyone, for any purpose, without asking permission**: it is dedicated to the public domain under
[CC0 1.0 Universal](LICENSE) (<https://creativecommons.org/publicdomain/zero/1.0/>). You may use, copy, modify, merge, publish, sell and
redistribute `fastgeo.sty`, `fastgeo-draw.sty`, the manual, the examples and the test suite, in whole or in part, with or without changes,
in free or commercial work, and you do not have to keep any notice or name the author. The software is provided as it is, **without any warranty**.

Two things the dedication does not cover: it cannot clear the rights of other people (the competition problems that the examples in
`examples/` state (some paraphrased) belong to their authors and organisers; this project did not check their terms), and it does not grant any trademark or patent right.
A package that uses `fastgeo` as its backend needs no permission and no licence text from this project.

## Quy ước thư mục `examples/`

Các ví dụ trong `examples/` giữ quy ước đặt tên theo định lý và kỳ thi (ví dụ `vmo_2026_geometry`, `imo_2024_geometry`, `feuerbach_theorem`) — đây là ngoại lệ chính thức so với mẫu `example-NN_YYYY-MM-DD_<mô-tả>` của các gói `*Compute` khác.
