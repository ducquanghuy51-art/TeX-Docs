-- scripts/release.lua : builds the TDS tree and fastcalc.tds.zip  (plan-001 5.3.3)
--   texlua scripts/release.lua
-- Layout (TeX Directory Structure):
--   tex/latex/fastcalc/        *.sty *.lua   (core + drivers)
--   doc/latex/fastcalc/        reference PDF and sources, benchmark, demo
--   source/latex/fastcalc/     build.lua, scripts/, testfiles/, support/, design/, plans/
local lfs = require("lfs")
local root = "build/tds"
local function isdir(p) local a = lfs.attributes(p); return a and a.mode == "directory" end
local function mkdirs(p)
  local cur = ""
  for part in p:gmatch("[^/]+") do
    cur = (cur == "") and part or (cur .. "/" .. part)
    if not isdir(cur) then assert(lfs.mkdir(cur)) end
  end
end
local function copy(src, dst)
  local f = assert(io.open(src, "rb")); local s = f:read("a"); f:close()
  local g = assert(io.open(dst, "wb")); g:write(s); g:close()
end
local function rmtree(p)
  if not isdir(p) then return end
  for e in lfs.dir(p) do
    if e ~= "." and e ~= ".." then
      local q = p .. "/" .. e
      if isdir(q) then rmtree(q) else os.remove(q) end
    end
  end
  lfs.rmdir(p)
end
local function copydir(srcdir, dstdir, accept)
  mkdirs(dstdir)
  for e in lfs.dir(srcdir) do
    if e ~= "." and e ~= ".." and e ~= "build" and e ~= ".git" then
      local s = srcdir .. "/" .. e
      if isdir(s) then copydir(s, dstdir .. "/" .. e, accept)
      elseif not accept or accept(e) then copy(s, dstdir .. "/" .. e) end
    end
  end
end
local function ext(e) return e:match("%.(%w+)$") end

rmtree(root)
local tex = root .. "/tex/latex/fastcalc"
local doc = root .. "/doc/latex/fastcalc"
local src = root .. "/source/latex/fastcalc"
copydir("src", tex, function(e) return ext(e) == "sty" or ext(e) == "lua" end)
copydir("drivers", tex, function(e) return ext(e) == "sty" end)
-- documentation: regenerate the reference first
os.execute("texlua scripts/gen-docs.lua")
os.execute('cd manuals && pdflatex -interaction=nonstopmode fastcalc-developer-reference.tex >nul && pdflatex -interaction=nonstopmode fastcalc-developer-reference.tex >nul')
copydir("manuals", doc, function(e) return ext(e) == "tex" or ext(e) == "pdf" or ext(e) == "md" end)
copydir("tests/bench", doc .. "/bench", function(e) return ext(e) == "tex" end)
copydir("scripts", src .. "/scripts")
copydir("testfiles", src .. "/testfiles")
copydir("support", src .. "/support")
copydir("design", src .. "/design")
copydir("plans", src .. "/plans")
copy("build.lua", src .. "/build.lua")
copy("README.md", doc .. "/README.md")

-- zip with PowerShell (Windows) or zip (elsewhere)
local zip = "build/fastcalc.tds.zip"
os.remove(zip)
local ok = os.execute('powershell -NoProfile -Command "Compress-Archive -Path build/tds/* -DestinationPath ' .. zip .. ' -Force" 2>nul')
if not (ok == true or ok == 0) then os.execute("cd build/tds && zip -qr ../fastcalc.tds.zip .") end
local n = 0
local function count(p) for e in lfs.dir(p) do if e ~= "." and e ~= ".." then local q = p .. "/" .. e; if isdir(q) then count(q) else n = n + 1 end end end end
count(root)
print("TDS tree: " .. n .. " files; archive " .. zip)
