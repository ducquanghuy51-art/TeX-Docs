-- build.lua — l3build configuration for fastcalc (FuncCompute)

module   = "fastcalc"
ctanpkg  = "fastcalc"

-- Sources live in src/ (core layers L0–L6); drivers/ is outside the core.
sourcefiledir = "src"
sourcefiles   = {"*.sty", "*.lua"}
installfiles  = {"*.sty", "*.lua", "*.code.tex"}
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

-- drivers/ holds runtime files that src/ loads, so they must be unpacked and installed too.
local unpack_src = bundleunpack
function bundleunpack(sourcedirs, sources)
  local err = unpack_src(sourcedirs, sources)
  if err ~= 0 then return err end
  for _, glob in ipairs(installfiles) do
    err = cp(glob, "drivers", unpackdir)
    if err ~= 0 then return err end
  end
  return 0
end
