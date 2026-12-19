-- build.lua — l3build configuration for faststats (StatCompute)

module   = "faststats"
ctanpkg  = "faststats"

sourcefiledir = "src"
sourcefiles   = {"*.sty", "*.code.tex"}
installfiles  = {"*.sty", "*.code.tex"}
unpackfiles   = {}

testfiledir  = "testfiles"
checkengines = {"pdftex", "xetex", "luatex"}
stdengine    = "pdftex"
checkruns    = 1

function checkinit_hook()
  cp("*.sty", "drivers", testdir)
  cp("*.code.tex", "drivers", testdir)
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
