# QA tools shared by the `*Compute` packages

| Tool | What it does | Run from a package folder |
| :--- | :--- | :--- |
| `gate.py` | Required files and folders, then `check_api.py` and `check_conventions.py` | `python gate/check.py` |
| `check_api.py` | `api/` layout, links, documented and well named public commands | `python qa/check_api.py` |
| `check_conventions.py` | `YYYY-MM-DD` dates, `kebab-case` keys, `table` on by default | part of the gate |
| `lint_dag.py` | Module layers, dependencies and core purity | `python qa/lint_dag.py` |
| `qa.py` | Compiles `tests/*.tex` with the three engines | `python qa/qa.py` |

The settings of a package are in `<Pkg>/qa/config.py`: `PREFIX`, `ALLOWED_PREFIXES`,
`LINT` (rules are described at the top of `lint_dag.py`) and, where needed,
`TABLE_DEFAULT = False`.

`GeoCompute` and `LinAlgCompute` and `ProbCompute` keep their own `qa/qa.py`: they compare
printed values, expected markers or rendered pages of that package.
