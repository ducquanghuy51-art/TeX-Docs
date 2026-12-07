-- build.lua — l3build configuration for fastcalc (FuncCompute)

module   = "fastcalc"
ctanpkg  = "fastcalc"

-- Sources live in src/ (core layers L0–L6); drivers/ is outside the core.
sourcefiledir = "src"
sourcefiles   = {"*.sty", "*.lua"}
installfiles  = {"*.sty", "*.lua"}
unpackfiles   = {}

-- Regression tests: run on all three engines (plan-001 §0).
testfiledir    = "testfiles"
supportdir     = "support"
checksuppfiles = {"fastcalc-test.sty"}
checkengines   = {"pdftex", "xetex", "luatex"}
stdengine      = "pdftex"
checkruns      = 1

-- Static linter (forbids display vocabulary in src/, enforces the layer DAG
-- and the gatekeeping files).  A lint failure aborts `l3build check`.
function checkinit_hook()
  -- reference drivers (outside the core) are made visible to the tests
  cp("*.sty", "drivers", testdir)
  cp("*.code.tex", "drivers", testdir)
  local ok = os.execute("texlua scripts/lint-src.lua")
  if ok == true or ok == 0 then return 0 end
  return 1
end
