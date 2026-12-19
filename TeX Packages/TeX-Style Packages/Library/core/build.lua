module = "tsbook"
sourcefiledir = "src"
sourcefiles   = {"*.cls", "*.sty", "*.lua"}
installfiles  = {"*.cls", "*.sty", "*.lua"}
typesetfiles  = {}
testfiledir   = "testfiles"
checkengines  = {"luatex"}
stdengine     = "luatex"
checkformat   = "latex"
checkruns     = 2
-- the tests load the plain style, which lives in a sibling project
function checkinit_hook()
  return cp("tsstyle-plain.sty", "../styles/plain/src", testdir)
end
