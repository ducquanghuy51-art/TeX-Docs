# Files that should probably leave the repository (phase 6, task 6.2) - NOT removed

The plan says to remove backup and build files, but also: "do not delete before agreeing with the project owner".
Nothing below has been deleted or untracked. This page records what was checked, so the decision is a one-liner.

## Tracked files (`git ls-files`)

| kind | files | size | what they are | verdict |
|---|---:|---:|---|---|
| `fastgeo.sty.bak`, `.bak2` ... `.bak6` | 6 | 2.4 MB | Older versions of the package (5,828 to 9,973 lines; the current source is 20,000 lines), added in the very first commit `84a7c78` | Recoverable from Git history of that commit; safe to remove |
| `fastgeo-manual.tex.bak`, `fastgeo-manual.pre-regroup.bak` | 2 | 0.3 MB | Backups of the manual | Safe to remove |
| `*.aux`, `*.log`, `*.out`, `*.toc`, `*.listing` | 54 + 54 + 7 + 1 + 1 | 2.1 MB | By-products of compiling the examples and tests | Safe to remove; `.gitignore` now stops new ones |
| `*.pdf` | 58 | 14.3 MB | Compiled examples (`examples/*/*.pdf`, `test_step_*.pdf`, the manual, the showcase) | **Owner's decision**: the example PDFs are the shipped result; `qa/golden/` keeps its own 60 dpi rasters, so the PDFs are not needed by the tests |
| `debug_cyclo.*`, `scratch_dispatch.aux`, `examples/texput.log` | few | tiny | Scratch files | Safe to remove |
| `tests/fastgeo.sty` | 1 | 29 bytes | **Not a duplicate**: the one-line shim `\input{../fastgeo.sty}` that lets documents in `tests/` say `\usepackage{fastgeo}` | Keep |

## Commands (run them only after agreeing)

```bash
git rm --cached fastgeo.sty.bak fastgeo.sty.bak[2-6] fastgeo-manual.tex.bak fastgeo-manual.pre-regroup.bak
git rm --cached $(git ls-files | grep -E '\.(aux|log|out|toc|listing)$')
git rm --cached debug_cyclo.tex   # only if it is really scratch
# add -r and delete the working copies as well if they are not wanted on disk
```

`.gitignore` already lists these patterns, so after `git rm --cached` they will not come back.

## Line endings

Every `git add` prints "LF will be replaced by CRLF" for the text files: the working tree has LF, the Windows Git has
`core.autocrlf=true`. No `.gitattributes` exists. Adding `* text=auto` would normalise the repository but re-write
every file once, so it was **not** done in this phase.
