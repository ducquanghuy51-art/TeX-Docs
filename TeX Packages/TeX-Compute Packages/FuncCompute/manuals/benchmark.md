# Benchmark (plan-001 §5.3.2)

Measured on the development machine (Windows 11, TeX Live 2025), wall-clock for a whole
document of 50 function objects `x^3 - k x + 1`, each analysed by `get_variation_table`,
`get_special_points` (range [-10,10]) and `get_asymptotes` (`bench/benchmark50.tex`):

| engine    | seconds | valid payloads |
| :-------- | ------: | -------------: |
| pdfLaTeX  |    36.3 |          50/50 |
| LuaLaTeX  |    42.4 |          50/50 |
| XeLaTeX   |    34.6 |          50/50 |

Per command on one cubic with irrational roots (LuaLaTeX, `os.clock`):

| command                         | seconds |
| :------------------------------ | ------: |
| `get_variation_table`           |   0.074 |
| `get_special_points`            |   0.712 |
| `get_asymptotes`                |   0.017 |
| `get_domain`                    |   0.002 |
| `get_summary`                   |   0.120 |
| `get_value_table` (5 rows)      |   0.007 |
| `get_tangents` (`at`)           |   0.004 |

Almost all of the time of `get_special_points` is the numeric root finder
(`__fastcalc_solve`: bracket scan on F and F', Brent, Newton polish) for a polynomial whose roots
are not rational: about 0.55 s per solve in `l3fp`.  Polynomials with rational roots take the exact
branch and are 10-50 times faster.

`\fastcalc_set:n { backend = lua }` (LuaLaTeX only; `fastcalc-kernel.lua` must be findable, e.g.
through `LUAINPUTS`) routes every `\__fastcalc_fp_eval:n` call -- the AST evaluator, hence the
solver's inner loops -- through Lua instead of `l3fp`.  Same 50-object document:

| engine / backend  | seconds |
| :---------------- | ------: |
| LuaLaTeX, `l3fp`  |    42.4 |
| LuaLaTeX, `lua`   |    24.1 |

**The target of plan-001 (< 1.0 s for 50 objects on the Lua kernel) is not met**, even with the Lua
backend (1.7x faster than `l3fp`).  The scan / Brent / Newton loops and the expl3 macro expansion
around every evaluation stay in TeX.  Next steps: move the loops themselves into Lua and cache solver
results in the object store.  (An earlier version of this file said that `backend = lua` did not
exist; that was wrong.)
