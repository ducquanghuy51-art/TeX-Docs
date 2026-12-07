# Speed and memory: how to write large documents with fastgeo

Facts below were measured (phase 5, `bench/profile.py`, `bench/compare.py`, pdflatex, TeX Live 2025 defaults:
5,435,982 characters of string pool). Absolute times depend on the machine and vary by a factor 2-3 between sessions;
the ratios and the counts are what matters.

## 1. What a command costs

Every geometric object is stored as a few TeX registers whose *names* contain the object's id
(`\g_fastgeo_obj_<id>_<attribute>_fp`). TeX never forgets a name, so creating objects with **new ids** consumes the
string pool for the rest of the run. Creating an object with an **existing id** only overwrites its values.

| command | objects created | registers written | pool characters |
|---|---:|---:|---:|
| `\GeoPoint` | 1 | 5 | about 190 |
| `\GeoCircle` | 1 | 9 | about 300 |
| `\GeoLine{through=}` | 1 | 18 | about 460 |
| `\GeoTriangle` (earlier releases) | **112** | **642** | **about 29,700** |
| `\GeoTriangle` (phase 5, default) | 37 | 202 | about 9,100 |
| `\GeoTriangle[objects=core]` | 1 (the triangle) | 22 | about 600 |

Consequence: with distinct ids a document could hold about 175 triangles before the pool was exhausted
(`TeX capacity exceeded, sorry [pool size=5435982]`); now about 520.

## 2. Lean triangles

`\GeoTriangle` always computes the numbers of the triangle itself (`T.a`, `T.area`, `T.R`, `T.r`, `T.s`, angles,
altitudes, medians, exradii `T.ra` ...). The other objects `<id>_<name>` are organised in levels:

| level | objects | built |
|---|---|---|
| core (`objects=core`) | nothing else | on request |
| 1 (default) | `_A`, `_B`, `_C`; `_centroid`, `_circumcenter`, `_orthocenter`, `_incenter`, `_ninepoint`, `_symmedian`, `_nagel`, `_gergonne`, `_spieker`, `_bevan`, `_mittenpunkt`, `_delongchamps`; the excenters `_excenterA`..`C`; the midpoints `_midA`.., the feet `_footA`.., `_symfootA`.., `_bisectA`.., the touch points `_touchA`.., the Euler points `_eulerA`.. | always |
| 2 | `_fermat`, `_fermat1`, `_fermat2`, `_torricelli`, `_feuerbach`, `_feuerbachA`.., `_brocard1`, `_brocard2`, `_brocardcenter`, `_brocardmid`, `_soddyin`, `_soddyout`, `_apollocenterA`.., `_johnson`, `_kosnita`, `_musselman`, `_schiffler`, `_taylor` | on request |
| 4 | circles: `_circumcircle`, `_incircle`, `_ninepointcircle`, `_excircleA`.., the Apollonius, Soddy, Lemoine, Taylor, Conway ... circles | on request |
| 5 | the rest: `_Ha`, `_Hb`, `_Hc`, `_Da`.., `_Ea`.., `_Ia`.., `_Xa`, `_Yb`, `_Zc` and their relatives, the extouch points ... | on request |

"On request" means that the missing part is built, once, as soon as one of these happens:

- the name is listed in `centers=`, `lines=` or `circles=` (those keys also give a public copy);
- a command takes `<id>_<name>` as an argument (`\GeoPoint{type=midpoint, of={T_Ha, A}}`), or takes the triangle
  itself as an argument (`\GeoLine{type=..., in=T}`, `\GeoTriangle{type=medial, of=T}`): the whole triangle is
  completed;
- `\GeoRealize{T}` or `\GeoRealize{T_Ha}`;
- `objects=all` (one triangle) or `\GeoSetup{triangle-objects=all}` (all triangles) build everything at once, as in the
  earlier releases.

**One thing does not trigger it**: `\GeoVal{T_Ha.x}` is expandable and cannot build anything. If `T_Ha` has not been
built, it reads as `nan`. In a document that reads such a name before using it in any command, add
`\GeoRealize{T_Ha}` or `centers={...}`, or use `\GeoSetup{triangle-objects=all}`. (`\GeoValCheck{T_Ha.x}` and `\GeoValStrict{T_Ha.x}` are not expandable: they build it first.) In the 60 documents of this repository, 28 of 119 triangles were completed on demand and no output changed.

## 3. Loops: `\GeoOptimize`, `\GeoLocusPlot`

The body of `\GeoOptimize` is run about 70 times. A body that builds a triangle only to read `Tt.area` should say so:

```latex
\GeoOptimize{var=\tvar, from=0, to=3.14159265, steps=30, mode=max, target=Tt.area}
  {\GeoPoint{id=Pp,pos={2*cos(\tvar),2*sin(\tvar)}}
   \GeoTriangle{id=Tt,points={A,B,Pp},objects=core}}
```

Measured (benchmark B3, 30 steps): 67 s in the earlier release, 15 s with the lean default, **1.7 s** with
`objects=core`; the optimum (t = pi/2, area 4) is the same. If the body needs a sub-object, name it in a command
(`\GeoPoint{of=Tt_circumcenter}` builds it) or in `centers=`.

## 4. Memory: what clearing does and does not do

`\GeoScopeBegin ... \GeoScopeEnd` and `\GeoClearWorkspace` make the objects created inside unreadable (`\GeoVal` gives
`nan`) and free their property lists. They do **not** return the string pool: TeX keeps the names. Measured with 50
and 200 points + circles with distinct ids:

| | string characters, N = 200 |
|---|---:|
| distinct ids | 166,107 |
| distinct ids, then `\GeoClearWorkspace` | 166,107 |
| each pair inside `\GeoScopeBegin ... \GeoScopeEnd` | 166,107 |
| **the same two ids reused 200 times** | **76,401** (flat) |

So the way to build hundreds of objects is to **reuse ids** (`id=tmp` inside a loop), not to clear. A document
that needs many *different* triangles at once is limited to about 520 of them (default pool).

## 5. Known limits

- The time per object grows slowly with the number of names already defined (TeX hash chains): the cost of a point is
  about 1.8 ms at 1000 points and about 6 ms at 8000 (measured). Fewer names means faster, which is why lean triangles
  help twice.
- `\GeoOptimize` scans a grid of `steps` points and then refines the best one by golden-section search: a function with
  several maxima may be missed between grid points.
