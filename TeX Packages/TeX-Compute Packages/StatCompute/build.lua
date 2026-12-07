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