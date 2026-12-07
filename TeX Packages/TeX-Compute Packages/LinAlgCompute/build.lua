-- build.lua — l3build configuration for fastlinalg / lpcompute (LinAlgCompute)

module   = "fastlinalg"
ctanpkg  = "fastlinalg"

sourcefiledir = "src"
sourcefiles   = {"*.sty", "*.code.tex"}
installfiles  = {"*.sty", "*.code.tex"}
unpackfiles   = {}

testfiledir  = "testfiles"
checkengines = {"pdftex", "xetex", "luatex"}
stdengine    = "pdftex"
checkruns    = 1

function checkinit_hook()
  cp("*.code.tex", "drivers", testdir)
  return 0
end