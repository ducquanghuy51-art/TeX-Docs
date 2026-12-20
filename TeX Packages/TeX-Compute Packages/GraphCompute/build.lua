-- build.lua — l3build configuration for fastgraph (GraphCompute)

module   = "fastgraph"
ctanpkg  = "fastgraph"

-- Core layers L0–L6 live in src/; presentation drivers live in drivers/.
sourcefiledir = "src"
sourcefiles   = {"*.sty", "*.code.tex"}
installfiles  = {"*.sty", "*.code.tex"}
unpackfiles   = {}

-- Regression tests: run on all three engines (plan-001 §7).
testfiledir    = "testfiles"
supportdir     = "support"
checksuppfiles = {"fastgraph-test.sty"}
checkengines   = {"pdftex", "xetex", "luatex"}
stdengine      = "pdftex"
checkruns      = 1

-- Static linters (forbid display vocabulary in src/, enforce the layer DAG,
-- gatekeeping files, and driver isolation). A lint failure aborts `l3build check`.
function checkinit_hook()
  cp("*.sty", "drivers", testdir)
  cp("*.code.tex", "drivers", testdir)
  local ok1 = os.execute("texlua scripts/lint-src.lua")
  if not (ok1 == true or ok1 == 0) then return 1 end
  local ok2 = os.execute("texlua scripts/lint-drivers.lua")
  if not (ok2 == true or ok2 == 0) then return 1 end
  return 0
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
