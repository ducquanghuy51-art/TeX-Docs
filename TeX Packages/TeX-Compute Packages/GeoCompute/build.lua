-- l3build configuration for fastgeo (converged structure).
module = "fastgeo"

sourcefiledir = "src"
sourcefiles   = {"fastgeo.sty"}
installfiles  = {"fastgeo.sty", "fastgeo-draw.sty"}
unpackfiles   = {}

do
  local f = io.open("src/VERSION", "r")
  if f then
    local v = f:read("*l")
    f:close()
    module_version = v and v:match("^%s*(%S+)")
  end
end

typesetfiles = {"manuals/fastgeo-manual.tex"}
docfiles     = {"manuals/reference-commands.tex", "support/style-package.tex"}

testfiledir  = "testfiles"
checkengines = {"pdftex", "xetex", "luatex"}
stdengine    = "pdftex"
checkruns    = 1

function checkinit_hook()
  cp("fastgeo-draw.sty", "drivers", testdir)
  return 0
end

ctanpkg     = "fastgeo"
ctanreadme  = "README.md"
textfiles   = {"README.md", "LICENSE", "CHANGELOG.md", "manuals/UPGRADING.md"}
typesetexe  = "xelatex"
typesetruns = 2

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
