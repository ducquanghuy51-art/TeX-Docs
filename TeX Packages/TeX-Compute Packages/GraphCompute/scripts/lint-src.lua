-- scripts/lint-src.lua — static linter for src/ (plan-001 §1.2 & §7.1).
--
-- Rules:
--   R1  No display vocabulary in src/: \draw, \node, \tikz*, \pgf*,
--       colour commands, colour/tikz/pgf packages, and numeric dimensions with
--       a physical unit (pt, mm, bp, in, em, ex). `%` comments are ignored.
--   R2  Layer DAG: a file may only declare (%% requires:) fastgraph files of a lower
--       layer (plus the same-layer exceptions in layers.lua).
--   R3  Gatekeeping: a file at layer k >= 1 is allowed only if gate/L<k-1>.ok
--       exists (written by gate.lua after unit tests of layer k-1 pass).
--
-- Exit status 0 = clean, 1 = violations.

package.path = "scripts/?.lua;" .. package.path
local layers = require("layers")
local max_gate_layer = tonumber(os.getenv("FASTGRAPH_MAX_LAYER"))

local errors = 0
local function fail(file, lineno, msg)
  errors = errors + 1
  io.stderr:write(string.format("LINT-SRC %s:%d: %s\n", file, lineno, msg))
end

local function exists(path)
  local f = io.open(path, "r")
  if f then f:close(); return true end
  return false
end

local function list_src()
  local files = {}
  -- lfs ships with texlua and lists a directory on Windows and Linux alike
  for name in require("lfs").dir("src") do
    if name ~= "." and name ~= ".." then files[#files + 1] = name end
  end
  table.sort(files)
  return files
end

local banned_cs = {
  "\\draw", "\\node", "\\path", "\\fill", "\\filldraw", "\\tikz%a*", "\\pgf%a*",
  "\\color", "\\textcolor", "\\definecolor", "\\colorlet", "\\usetikzlibrary",
}
local banned_pkg = { "xcolor", "color", "tikz", "pgf", "pgfplots", "tcolorbox" }
local units = { "pt", "mm", "bp", "in", "em", "ex" }

for _, fname in ipairs(list_src()) do
  local base = fname:match("^(.*)%.code%.tex$") or fname:match("^(.*)%.sty$")
  if base then
    local path = "src/" .. fname
    local fh = io.open(path, "r")
    local mylayer = layers.layer[base]
    if mylayer == nil then
      fail(path, 0, "file not listed in scripts/layers.lua")
    elseif mylayer >= 1 and (max_gate_layer == nil or mylayer <= max_gate_layer) and not exists("gate/L" .. (mylayer - 1) .. ".ok") then
      fail(path, 0, "gatekeeping: gate/L" .. (mylayer - 1) .. ".ok missing (layer "
        .. (mylayer - 1) .. " unit tests have not passed)")
    end
    local n = 0
    for line in fh:lines() do
      n = n + 1
      local code = line:gsub("\\%%", "\0"):gsub("%%.*$", ""):gsub("%z", "\\%%")
      for _, pat in ipairs(banned_cs) do
        if code:find(pat .. "%f[^%a]") or code:find(pat .. "$") then
          fail(path, n, "forbidden command " .. pat)
        end
      end
      for list in code:gmatch("\\RequirePackage[^{]*{([^}]*)}") do
        for dep in list:gmatch("[^,%s]+") do
          for _, pkg in ipairs(banned_pkg) do
            if dep == pkg then
              fail(path, n, "forbidden package " .. pkg)
            end
          end
        end
      end
      for _, u in ipairs(units) do
        if code:find("%d" .. u .. "%f[%A]") then
          fail(path, n, "forbidden dimension unit '" .. u .. "'")
        end
      end
      if mylayer ~= nil then
        for list in (line:match("^%%%% requires:%s*(.*)$") or ""):gmatch("[^\r]+") do
          for dep in list:gmatch("[^,%s]+") do
            local dl = layers.layer[dep]
            if dl ~= nil then
              if dl > mylayer then
                fail(path, n, "layer violation: " .. base .. " (L" .. mylayer .. ") requires " .. dep .. " (L" .. dl .. ")")
              elseif dl == mylayer then
                local ok = layers.same_layer_ok[base] and layers.same_layer_ok[base][dep]
                if not ok then
                  fail(path, n, "same-layer dependency not allowed: " .. base .. " -> " .. dep)
                end
              end
            end
          end
        end
      end
    end
    fh:close()
  end
end

if errors > 0 then
  io.stderr:write(string.format("LINT-SRC: %d violation(s)\n", errors))
  os.exit(1)
end
print("LINT-SRC: src/ clean")
os.exit(0)
