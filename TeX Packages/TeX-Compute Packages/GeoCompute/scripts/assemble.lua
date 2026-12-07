#!/usr/bin/env texlua
-- Assemble fastgeo.sty from the parts in src/ (phase 6, task 6.1).
--
--   texlua scripts/assemble.lua            write fastgeo.sty
--   texlua scripts/assemble.lua --check    do not write; exit 1 if fastgeo.sty differs from the parts
--   texlua scripts/assemble.lua --version  print the version recorded in src/VERSION
--
-- The package is WRITTEN as the files listed in src/PARTS (one per module) and RELEASED as the single file
-- fastgeo.sty: users, CTAN and every test tool keep using one file.  Edit the parts, never fastgeo.sty.
-- src/VERSION holds "<version> <date>" (for example "2.2.0 2026/11/10"); the tokens @FG_VERSION@ and @FG_DATE@
-- in the parts are replaced by them.  That file is the single source of truth for the version number.

local function read(path)
  local f = assert(io.open(path, "rb"), "cannot open " .. path)
  local s = f:read("*a")
  f:close()
  return s
end

-- the repository root is the parent of the directory that contains this script
local script = arg[0]:gsub("\\", "/")
local root = script:match("^(.*)/scripts/[^/]*$") or "."

local version, date = read(root .. "/src/VERSION"):match("^%s*(%S+)%s+(%S+)")
assert(version and date, "src/VERSION must contain '<version> <date>'")

if arg[1] == "--version" then
  print(version, date)
  return
end

local parts = {}
for name in read(root .. "/src/PARTS"):gmatch("[^\r\n]+") do
  local text = read(root .. "/src/" .. name)
  text = text:gsub("@FG_VERSION@", version):gsub("@FG_DATE@", date)
  parts[#parts + 1] = text
end
local out = table.concat(parts)

if arg[1] == "--check" then
  local current = read(root .. "/src/fastgeo.sty")
  if current ~= out then
    io.stderr:write("fastgeo.sty is NOT the assembly of src/ (run: texlua scripts/assemble.lua)\n")
    os.exit(1)
  end
  print("fastgeo.sty matches src/ (" .. #parts .. " parts, version " .. version .. ")")
  return
end

local f = assert(io.open(root .. "/src/fastgeo.sty", "wb"))
f:write(out)
f:close()
print("wrote fastgeo.sty from " .. #parts .. " parts (version " .. version .. ", " .. date .. ")")
