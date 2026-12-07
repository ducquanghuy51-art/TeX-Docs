-- build.lua — l3build configuration for fastprob (ProbCompute)

module   = "fastprob"
ctanpkg  = "fastprob"

sourcefiledir = "src"
sourcefiles   = {"*.sty", "*.code.tex", "*.lua"}
installfiles  = {"*.sty", "*.code.tex", "*.lua"}
unpackfiles   = {}

testfiledir  = "testfiles"
checkengines = {"pdftex", "xetex", "luatex"}
stdengine    = "pdftex"
checkruns    = 1

function checkinit_hook()
  cp("*.code.tex", "drivers", testdir)
  return 0
end