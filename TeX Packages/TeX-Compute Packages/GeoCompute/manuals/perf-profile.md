# Profile of fastgeo (phase 5, task 5.1)

Measured with `bench/profile.py` (counters in an instrumented *copy* of the package), `bench/ablate_triangle.py` (the
package cut at section markers) and `bench/count_realizations.py`. pdflatex, TeX Live 2025, Windows. Counts and pool
characters are exact; times of single runs have a spread of 2x between sessions (see `bench/compare.py`), so only the
proportions in section 2 and the interleaved A/B ratios in `docs/perf-results.md` should be trusted.

## 1. What one command creates (counts, exact)

Per command, N = 10 commands, package of phase 4 (before lean triangles) and of phase 5:

| command | objects | `fp_set` calls = NEW fp names | NEW property lists | deferred Layer-2 builders |
|---|---:|---:|---:|---:|
| `\GeoPoint` | 1.0 | 5.0 | 1.1 | 1.0 |
| `\GeoCircle` | 1.1 | 8.5 | 1.3 | 1.1 |
| `\GeoLine{through=}` | 1.2 | 17.0 | 1.4 | 1.2 |
| `\GeoTriangle`, phase 4 | **111.8** | **642** | **112** | **112** |
| `\GeoTriangle`, phase 5 default | 37 | 202 | 37 | 37 |
| `\GeoTriangle[objects=core]` | 1 | 22 | 1 | 1 |

(The triangle rows are the difference with a document containing only the three vertex points.) The earlier
evaluation (`evaluation_01`) quoted about 88 sub-objects; the current number is **112**, which agrees with the
`seq_count` of the object list.

Every `fp_set` of a *new* attribute creates a control-sequence name (`\g_fastgeo_obj_<id>_<attr>_fp`): the number of
new names equals the number of `fp_set` calls (642 = 642). That is the string-pool cost; with distinct ids it is paid
once per id and never returned (section 4).

## 2. Where the time and the pool of one full triangle go (ablation, N = 12, one run)

| section of `\GeoTriangle` (cumulative cut) | seconds per triangle | pool characters per triangle | step: seconds | step: characters |
|---|---:|---:|---:|---:|
| core: sides, area, R, r, centres, scalar metrics | 0.006 | 1,082 | +0.006 | +1,082 |
| + vertices, classical centres, feet, touch points (level 1) | 0.075 | 9,650 | +0.069 | +8,568 |
| + advanced centres: Fermat, Feuerbach, Brocard, Soddy ... (level 2) | 0.153 | 15,300 | +0.078 | +5,650 |
| + lines (built only if requested) | 0.160 | 15,300 | +0.006 | 0 |
| + circles (level 4) | 0.307 | 25,550 | +0.147 | +10,251 |
| + excenters, extouch points, Brocard ... (level 5, everything) | 0.500 | 30,542 | +0.193 | +4,992 |

**The three largest components** are the level 5 block (39 % of the time), the circles (29 %) and the advanced
centres (16 %); level 1 costs 14 % and the *numbers of the triangle itself* 1 %. In other words 99 % of the cost of
`\GeoTriangle` is the creation of derived objects, most of which the documents never read: in the 60 documents of the
repository 119 triangles are created and only 28 of them are completed after the first pass
(`bench/count_realizations.py`). This confirmed the hypothesis of task 5.2 (lazy derived objects) and the
recommendation of 5.3 (option D, do not create unused attributes) and led to rejecting options A-C for now.

Not separated: the plan asked to split the cost into name creation, `fp` arithmetic and property storage. A direct
split was not measured; what is known is that all 642 writes create a name, that the arithmetic of the core is 1 %
of the time, and that the sections differ by the number of objects, not by the cost of formulas (the circles section
creates 21 objects for 29 % of the time).

## 3. Other costs found

- **`\GeoScopeEnd` scanned every object of the document** and, for each, searched the list saved at
  `\GeoScopeBegin` (`\seq_if_in`): 400 scopes after 400 objects took 27.7 s (phase 4) and take 0.8 s now.
- **The time per object grows with the number of names already defined.** One point costs 1.8 ms with 1,000 points in
  the document and 6 ms with 8,000 (measured twice, also with a chunked object list, so it is not the list). A
  microbenchmark of 80,000 `\fp_new:c` runs at a constant 0.06 ms per variable, so the growth is in the package's
  own look-ups (hash chains grow with the number of names). Not fixed; fewer names (lean triangles) is the remedy.
- **`\GeoClearWorkspace` and scopes do not return the string pool** (experiment in `docs/performance.md`, section 4).
- **Cost of a point, circle, line:** 190, 300 and 460 pool characters, 0.5-1 ms: negligible next to a triangle.

## 4. Decisions taken from this profile

| task | decision |
|---|---|
| 5.2 lazy derived objects | done, by levels; the formulas are untouched, only their execution is conditional |
| 5.3 storage | option D only (do not create unused attributes). A (shorter names), B (one property list per object) and C (arrays) were **not** tried: after D the pool allows about 520 triangles and nobody asked for more |
| 5.4 cleanup | values were already unreadable after phase 2; the pool cannot be freed (measured); `\GeoScopeEnd` made linear; reuse of ids documented |
| 5.5 `\GeoOptimize` | `objects=core` for the body (1.7 s instead of 66 s); the optimiser itself is unchanged |
