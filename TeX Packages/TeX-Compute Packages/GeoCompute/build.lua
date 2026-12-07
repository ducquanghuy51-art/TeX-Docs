-- l3build configuration for fastgeo (converged structure).
module = "fastgeo"

sourcefiledir = "src"
sourcefiles   = {"fastgeo.sty"}
installfiles  = {"fastgeo.sty"}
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