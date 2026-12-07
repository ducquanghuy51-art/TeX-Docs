# Upgrading to fastgeo 2.4.0 (from 2.3.0, 2.2.0 and 2.1)

This lists every change a document can notice, with the way back where there is one. The full history (including internal
changes) is in [`CHANGELOG.md`](CHANGELOG.md); `DG-03 #n` refers to `evaluation/evaluation_03_backend_strengths_weaknesses.md`.

## 2.4.0: licence (CC0 1.0, public domain) and themes

The package is dedicated to the public domain under CC0 1.0 (file `LICENSE`): no permission, no licence text, no attribution is needed. This changes no behaviour.

### Themes (nothing changes unless you choose a theme)

**A document that does not choose a theme looks exactly as before**: the drawing commands read the style of the theme `default` of `fastgeo-draw.sty`, which holds the values that were written in `fastgeo.sty`
(checked page by page, `qa/test_legacy_defaults.py`); without `fastgeo-draw.sty` nothing changes at all. With a theme chosen (`\GeoTheme`, `geofigure[theme=...]`), `\GeoDrawLine`, `\GeoMarkRightAngle`, `\GeoMarkAngle`,
`\GeoMarkEqualSegments`, `\GeoAutoLabel`, `\GeoLocusPlot` and the styles `geo point`, `geo primary`... take their default style from the theme; a style given in the call still replaces it.
Way back: `\GeoSetup{themes=false}` (also set by `compat=2.1` and `compat=2.2`). With `\GeoSetup{themes=false}` before `\GeoActivatePrintStyles`, the `geo ...` styles get their old fixed values.

## The short way back

```latex
\GeoSetup{compat=2.1}     % behave like the releases before 2.2, as far as that is possible
\GeoSetup{compat=2.2}     % the 2.2 behaviour (as 2.3 but \GeoAssert... ignores surplus objects again)
\GeoSetup{compat=2.3}     % the defaults of this release again
```

`compat=2.1` is the same as `\GeoSetup{legacy-zero=true, triangle-objects=all, surd-search=false}`. Each of the three keys can
be used alone. What it does **not** restore is listed in "No way back" below.

## Changes you may notice

### Undefined values are `nan`, not 0 (phase 2). Way back: `legacy-zero=true`

| Before | Now |
|---|---|
| `\GeoVal` of a missing object or attribute (typo, object removed by `\GeoScopeEnd` / `\GeoClearWorkspace`) read 0 | `nan`; a TikZ coordinate `nan` stops with "Unknown function nan". Use `\GeoValStrict` / `\GeoValCheck` to be told |
| parallel lines, zero weights, collinear points, ... gave `(0,0)` | `nan` and one warning |
| `\GeoPoint{type=intersection}` of skew 3D lines gave the middle of the common perpendicular | `nan`; `skew=midpoint` keeps the old result |
| a test that reads objects that do not exist passed | it fails (`test_random_generators.tex` Test 8 was passing for that reason; the test is fixed) |
| `\GeoIf...` with an undefined argument | "false" and one warning |

Also undefined now (phase 9; **legacy-zero** gives 0 for them, which is what two of the three returned before): `\GeoTangentLength` from a point inside the circle (was
0), `\GeoPolePoint` of a line through the centre (was `inf`), the centre of a similitude that is a pure translation (was the origin).

### Triangles are lean (phase 5). Way back: `triangle-objects=all` (or `objects=all` for one triangle)

`\GeoTriangle` builds its numbers and 36 objects at once and the other 75 (advanced centres, circles, ...) when something asks for
them: named in `centers=`/`lines=`/`circles=`, used as an argument of a command, `\GeoRealize{T_Ha}`. A bare `\GeoVal{T_fermat.x}`
of an object nobody asked for is `nan`. In return a triangle costs 9,100 instead of 29,700 pool characters.

### Tolerances are relative (phases 1 and 3). Way back: none (they fix wrong answers); use `tol=`

- Objects of size below about $10^{-5}$ are no longer called degenerate (they gave `(0,0)` and a "singular system" warning).
- `\GeoIfCollinear`, `\GeoIfParallel`, `\GeoIfPerpendicular` answered "yes" for any configuration smaller than about $3\cdot10^{-5}$;
  they now compare an angle (about $10^{-9}$ rad). `\GeoIfConcurrent`, `\GeoIfConcyclic`, `\GeoIfTangent` use relative tests too.
  `\GeoSetup{tol=...}` or `\GeoIfCollinear[tol=...]{...}{...}{...}` set the tolerance.

### Numbers and printing

| Before | Now | Way back |
|---|---|---|
| `\GeoVal{Plane.d}` was 0 | the constant term of the plane (circles: still $2r$) | none |
| `\GeoNum{1+2}` was 0 | 3 | none |
| a zero could be printed `-0` | `0` (phase 7) | none |
| `format=frac` printed `18817/5432` for $2\sqrt3$ | a decimal; a fraction only within $10^{-12}$ (phase 8) | none |
| `format=surd` printed a decimal for $(1+\sqrt5)/2$, $3-\sqrt2$, $\sqrt2+\sqrt3$ | the surd (phase 8) | `surd-search=false` |
| `\GeoVal{x}^2` for $x<0$ is $-(x^2)$ | unchanged; use `\GeoValP{x}^2` (new, phase 7) | |

### Constructions that changed result

| Before | Now |
|---|---|
| `type=circle-tangent-ppc` (circle through two points tangent to a circle): always an error | works (phase 4) |
| `circle-tangent-ppl` with a line parallel to `AB`: r = 0 | one solution |
| `type=monge` with `through=`: three points at $10^{12}$; `chord-of-length` with `midpoint=`: horizontal chord | correct results |
| `type=newton` with four lines: `nan` (then `y=0` before phase 2) | the Newton-Gauss line |
| `type=barycenter` ignored `barycentric=`; `type=barycentric` failed with `weights=` | both keys accepted by both types (phase 7) |
| `\GeoMidpoint{M}{A}{B}` only | also `\GeoMidpoint{id=M, points={A,B}}`; an optional first argument `[...]` now exists, so a `[` right after the command is read as keys |
| `\GeoVal{R\i.x}` (object name with a macro): worked before phase 2, `nan` in 2.2 pre-releases | works again (phase 9) |
| `\GeoAutoClip` without a list did not terminate; its `[keys]` were ignored | works |
| `<T>_fermat`, `<T>_fermat1`, `<T>_torricelli`, `<T>_fermat2` had the wrong weights (not the Fermat points) | correct (phase 10); documents that used them change |
| the perimeter of an ellipse was Ramanujan's approximation (error 2e-11 to 2.4e-4) | exact (arithmetic-geometric mean), phase 10 |

### The `\GeoAssert...` commands examine every object and check how many they get (version 2.3). Way back: `compat=2.2` (or `assert-legacy=true`)

| Before | Now |
|---|---|
| `\GeoAssertCollinear{A,B,C,D,E}` looked at `A,B,C` only: a wrong `D` or `E` still printed PASS; the same for the 5th point of `\GeoAssertConcyclic` and the 4th line of `\GeoAssertConcurrent`, and for the 3rd object of `\GeoAssertOrthogonal` and `\GeoAssertTangent` | every further point or line is tested; the error is the largest one |
| `\GeoAssertCollinear{A}` or `{A,B}` printed PASS | one warning and FAIL (the minimum is 3 points, 4 points for `Concyclic`, 3 lines for `Concurrent`, exactly 2 objects for `Orthogonal` and `Tangent`) |

A document that printed PASS only because of this will now print FAIL: the figure was not what the assertion claimed. With
`compat=2.2` the surplus objects are ignored again (one warning says so); a count below the minimum is reported in either mode.
The objects given as keys (`point1=`, `line1=`, ...) are not counted.

### Rounding noise in intersections is 0 (version 2.3). Way back: `snap-zero=false` (or `compat=2.2`)

A coordinate of the intersection of a line and a circle, or of two circles, that is smaller than $10^{-13}$ of the size of the figure
(the largest of the centre coordinates and radii involved) is now `0`; before it was the rounding residue (`1e-15` for a figure of size 5,
`1e-12` for size 5000). The residue is at most a few $10^{-15}$ of the size, so nothing real is lost; a coordinate of $10^{-9}$ stays.

### `reflect` with `line=` is the image of a line (version 2.3). Way back: none

`\GeoSolve{type=reflect, line=L, across=M, line-out=L'}` is the mirror image of the line `L` in the line `M`. Before, `line=` was ignored
by `reflect` and the result was `nan`. The point form (`point=`, `across=`) is unchanged.

### `\GeoSweep`, `\GeoOptimize`, `\GeoLocusPlot` no longer remember keys between calls (version 2.3). Way back: none

A key that is left out now has its default (`from=0`, ...) instead of the value it had in the previous call. A document that relied on that (a second `\GeoSweep` without
`from=` continuing from the first one) must write the key. Documents that give `var`, `from`, `to` every time are unchanged.

### The `\GeoIf...` predicates examine every object and check how many they get (version 2.3). Way back: `compat=2.2` (or `assert-legacy=true`)

Like the `\GeoAssert...` commands above: `\GeoIfCollinear{A,B,C,D}` is now false when D is off the line (it looked at A, B, C only and was true), `\GeoIfConcyclic` tests all points,
`\GeoIfConcurrent` all lines; fewer objects than needed (or not exactly two for `\GeoIfParallel`, `\GeoIfPerpendicular`, `\GeoIfTangent`) is one warning and the else branch. With `compat=2.2`
the surplus objects are ignored again (one warning says so).

### `\GeoSolve{id=...}` works for every kind of result (version 2.3). Not a change of behaviour for working documents

`id=` used to be a synonym of `point-out=`: for a solver whose result is a line, a circle or a number it did nothing. Now it names the main result of any solver.
A document that wrote `id=` and, say, `line-out=` together is unchanged (the explicit key wins).

### A line through two coinciding points is undefined (version 2.3). Way back: `legacy-zero=true`

`\GeoLine{through={A,A}}` and `\GeoLine{perp-bisector={A,A}}` gave one warning and the line `0x + 0y + 0 = 0` (all zeros); now the line is undefined (`nan`), as for the other
degenerate constructions of phase 2.

### Concentric circles have no radical axis (version 2.3). Way back: none

`\GeoRadicalAxis` of two concentric circles gave one warning and a nonsense line `0x + 0y + c = 0`; it is now an undefined line (`nan`),
like the other undefined results. Nothing sensible can have used the old one.

### Transformations move lines and circles (version 2.3). Not a change of behaviour

`\GeoTranslation`, `\GeoHomothety`, `\GeoPointReflection`, `\GeoGlideReflection` and `\GeoInversion` take `line=`, `circle=` (for `\GeoInversion`: `object=`)
besides `point=`; `\GeoRotation` and `\GeoReflection` are new. Points are moved as before.

### Preamble commands (version 2.3). Not a change of behaviour

`\GeoMidpoint`, `\GeoPointReflect`, `\GeoPerpendicularLineFromPoints`, `\GeoCircumcenterFromPoints`, `\GeoOrthocenter`, `\GeoAngleBisector`,
`\GeoAngleBisectorEx` and `\GeoIncenterAndContacts` exist only from `\begin{document}` on, and only if the document has not defined them (the VMO
preambles do, with `\NewDocumentCommand`, which would fail if the package had defined them already). To use them in the preamble write
`\GeoSetup{preamble-commands=true}` and do not define them yourself (or use `\RenewDocumentCommand`).

### No way back

The fixes of wrong results, the relative tolerances, the stricter `format=frac`, `-0` printed as `0`, the `.d` of a plane, the
`\GeoNum` expressions, and the loss of memory per triangle cannot be switched off, because they are not choices but corrections.

## Memory and speed (phase 5)

TeX never forgets the *name* of a register. `\GeoScopeEnd` and `\GeoClearWorkspace` make objects unreadable but do not free their
names; reuse identifiers in loops (`docs/performance.md`).

## Source layout (phase 6)

`fastgeo.sty` is generated from `src/*.code.tex` by `texlua tools/assemble.lua`; edit the parts, never the `.sty`. The released
package is still the single file `fastgeo.sty`; `\GeoVersion` and `\GeoVersionDate` print the version.

## Requirements

Developed and tested on TeX Live 2025 (LaTeX 2025-06-01, `l3kernel` 2025-09-02) with pdfLaTeX, XeLaTeX and LuaLaTeX; see
`manuals/compatibility.md` for what was tested. The package uses the `e` argument type of `expl3`, so a LaTeX kernel from 2022 or later is
needed; **older TeX Live versions have not been tested**. The manual needs XeLaTeX or LuaLaTeX.
