#!/usr/bin/env texlua
-- Assemble fastgeo-draw.sty from the modular parts in src-draw/ (plan-013, phase 1).
--
--   texlua scripts/assemble_draw.lua --check    verify src-draw/PARTS and module readability
--   texlua scripts/assemble_draw.lua --write    assemble fastgeo-draw.sty from src-draw/PARTS

local function read(path)
  local f = assert(io.open(path, "rb"), "cannot open " .. path)
  local s = f:read("*a")
  f:close()
  return s
end

local script = arg[0]:gsub("\\", "/")
local root = script:match("^(.*)/scripts/[^/]*$") or "."

local parts = {}
local count = 0
for name in read(root .. "/drivers/PARTS"):gmatch("[^\r\n]+") do
  name = name:match("^%s*(.-)%s*$")
  if name ~= "" and not name:match("^%%") then
    count = count + 1
    parts[#parts + 1] = read(root .. "/drivers/" .. name)
  end
end

local header = table.concat({
  "% fastgeo-draw.sty: assembled from src-draw/ (plan-013, v2.0)",
  "\\RequirePackage{fastgeo}",
  "\\RequirePackage{tikz}",
  "\\usetikzlibrary{backgrounds,decorations.pathreplacing,patterns}",
  "\\RequirePackage{expl3}",
  "\\ProvidesExplPackage {fastgeo-draw} {2026/11/19} {2.0.0} {Unified TikZ drawing layer and 3-tier theme engine for fastgeo}",
  "",
}, "\n")

local assembled = header .. table.concat(parts, "\n")

if arg[1] == "--check" then
  print(string.format("src-draw verified: %d module(s) ready (%d bytes)", count, #assembled))
  return
elseif arg[1] == "--write" then
  local out = assert(io.open(root .. "/drivers/fastgeo-draw.sty", "wb"))
  out:write(assembled)
  out:close()
  print(string.format("wrote fastgeo-draw.sty from %d src-draw module(s)", count))
  return
else
  print(string.format("src-draw dry-run ok: %d module(s) (%d bytes); pass --write to overwrite fastgeo-draw.sty", count, #assembled))
end
