-- build.lua — l3build configuration for fasttrig (TrigCompute)

module   = "fasttrig"
ctanpkg  = "fasttrig"

-- Core layers live in src/; presentation drivers live in drivers/.
sourcefiledir = "src"
sourcefiles   = {"*.sty"}
installfiles  = {"*.sty"}
unpackfiles   = {}

-- Regression tests (testfiles/ chưa có — xem Giai đoạn 3 của kế hoạch).
testfiledir  = "testfiles"
checkengines = {"pdftex", "xetex", "luatex"}
stdengine    = "pdftex"
checkruns    = 1

-- Cho phép các driver (ngoài lõi) hiển thị với bộ test.
function checkinit_hook()
  cp("*.sty", "drivers", testdir)
  cp("*.code.tex", "drivers", testdir)
  return 0
end