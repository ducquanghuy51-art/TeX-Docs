-- build-common.lua — cấu hình l3build dùng chung cho mọi gói (plan-003, mục 2 và 9).
-- build.lua của gói đặt `module` rồi dofile tệp này.

assert(module ~= "" and module ~= nil, "build.lua phải đặt `module` trước")

ctanpkg = module

-- VERSION nằm ở gốc thư viện: "<SemVer> <ngày ISO>".
local function find_library()
  local dir = "."
  for _ = 1, 5 do
    if fileexists(dir .. "/build-common.lua") then return dir end
    dir = dir == "." and ".." or (dir .. "/..")
  end
  error("không tìm thấy gốc thư viện")
end
libraryroot = find_library()

local function read_version()
  local file = assert(io.open(libraryroot .. "/VERSION", "r"))
  local version, date = file:read("a"):match("^(%S+)%s+(%d%d%d%d%-%d%d%-%d%d)")
  file:close()
  assert(version, "VERSION phải có dạng `<phiên bản> <YYYY-MM-DD>`")
  return version, date
end
packageversion, packagedate = read_version()

sourcefiledir = "src"
sourcefiles   = {"*.dtx"}
driverfiledir = "drivers"
installfiles  = {"*.sty", "*.code.tex", "*.lua"}
unpackfiles   = {"*.ins"}
unpackexe     = "pdftex"

testfiledir  = "testfiles"
checkengines = {"pdftex", "xetex", "luatex"}
stdengine    = "pdftex"
checkruns    = 1
checkopts    = "-interaction=nonstopmode"

typesetfiles = {module .. ".dtx", module .. "-user.ltx"}
typesetexe   = "pdflatex"

-- Tên dtx: <name>.dtx sinh <name>.sty (guard `package`),
-- <name>-<module>.dtx sinh <name>-<module>.code.tex (guard `code`).
local function write_ins(dtxfiles)
  local lines = {
    "\\input docstrip.tex",
    "\\keepsilent",
    "\\askforoverwritefalse",
    "\\preamble",
    "",
    "Generated file. Edit the .dtx source instead.",
    "\\endpreamble",
    "\\generate{",
  }
  for _, dtx in ipairs(dtxfiles) do
    local stem = dtx:gsub("%.dtx$", "")
    local target, guard = stem .. ".code.tex", "code"
    if stem == module then target, guard = stem .. ".sty", "package" end
    lines[#lines + 1] = "  \\file{" .. target .. "}{\\from{" .. dtx .. "}{" .. guard .. "}}"
    -- <name>-lua.dtx còn sinh <name>-lua.lua (guard `lua`), không lời đầu TeX.
    if stem == module .. "-lua" then
      lines[#lines + 1] = "  \\file{" .. stem .. ".lua}{\\nopreamble\\nopostamble\\from{"
        .. dtx .. "}{lua}}"
    end
  end
  lines[#lines + 1] = "}"
  lines[#lines + 1] = "\\endbatchfile"
  local file = assert(io.open(unpackdir .. "/" .. module .. ".ins", "wb"))
  file:write(table.concat(lines, "\n"), "\n")
  file:close()
end

local function stamp_version()
  for _, glob in ipairs({"*.sty", "*.code.tex"}) do
    for _, name in ipairs(filelist(unpackdir, glob)) do
      local path = unpackdir .. "/" .. name
      local file = assert(io.open(path, "rb"))
      local text = file:read("a")
      file:close()
      text = text:gsub("@VERSION@", packageversion):gsub("@DATE@", packagedate)
      file = assert(io.open(path, "wb"))
      file:write(text)
      file:close()
    end
  end
end

local default_unpack = bundleunpack
function bundleunpack(sourcedirs, sources)
  -- Lượt đầu chỉ chép nguồn; .ins được sinh sau rồi mới chạy docstrip.
  local runfiles = unpackfiles
  unpackfiles = {}
  local err = default_unpack(sourcedirs, sources)
  unpackfiles = runfiles
  if err ~= 0 then return err end
  if direxists(driverfiledir) then
    err = cp("*.dtx", driverfiledir, unpackdir)
    if err ~= 0 then return err end
  end
  local dtxfiles = filelist(unpackdir, "*.dtx")
  table.sort(dtxfiles)
  write_ins(dtxfiles)
  err = run(unpackdir, unpackexe .. " -interaction=batchmode " .. module .. ".ins > " .. os_null)
  if err ~= 0 then return err end
  stamp_version()
  return 0
end

-- Gói dùng lõi (`usescore = true`): l3build chỉ bung nguồn của gói phụ thuộc,
-- nên tệp của lõi được chép vào thư mục test tại đây.
if usescore then
  local coredir = libraryroot .. "/core"
  checkdeps = {coredir}
  function checkinit_hook()
    for _, glob in ipairs(installfiles) do
      local err = cp(glob, coredir .. "/build/unpacked", testdir)
      if err ~= 0 then return err end
    end
    return 0
  end
end

-- Tài liệu nhà phát triển là <name>.dtx; tài liệu người dùng ẩn phần cài đặt.
function docinit_hook()
  local err = cp("*.dtx", unpackdir, typesetdir)
  if err ~= 0 then return err end
  local file = assert(io.open(typesetdir .. "/" .. module .. "-user.ltx", "wb"))
  file:write("\\def\\UserDocOnly{}\\input{" .. module .. ".dtx}\n")
  file:close()
  return 0
end

-- Gói CTAN cần cả drivers/, README và LICENSE.
textfiles = {"README.md", "CHANGELOG.md"}
local default_copyctan = copyctan
function copyctan()
  default_copyctan()
  local pkgdir = ctandir .. "/" .. ctanpkg
  if direxists(driverfiledir) then
    mkdir(pkgdir .. "/" .. driverfiledir)
    cp("*.dtx", driverfiledir, pkgdir .. "/" .. driverfiledir)
  end
  cp("LICENSE", libraryroot, pkgdir)
end
