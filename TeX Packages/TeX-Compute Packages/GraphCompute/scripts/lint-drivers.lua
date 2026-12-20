-- scripts/lint-drivers.lua — enforces strict driver isolation (plan-001 §1.2 & §7.1).
--
-- Files in drivers/ must only call the public backend contract (\fastgraph_*)
-- and must never touch private functions/variables (\__fastgraph_*, \l__fastgraph_*,
-- \g__fastgraph_*) or raw internal object tables (g__fastgraph_obj_).

local errors = 0
local function fail(file, lineno, msg)
  errors = errors + 1
  io.stderr:write(string.format("LINT-DRIVERS %s:%d: %s\n", file, lineno, msg))
end

local function list_drivers()
  local files = {}
  -- lfs ships with texlua and lists a directory on Windows and Linux alike
  for name in require("lfs").dir("drivers") do
    if name ~= "." and name ~= ".." then files[#files + 1] = name end
  end
  table.sort(files)
  return files
end

for _, fname in ipairs(list_drivers()) do
  if fname:match("%.sty$") or fname:match("%.code%.tex$") then
    local path = "drivers/" .. fname
    local fh = io.open(path, "r")
    if fh then
      local n = 0
      for line in fh:lines() do
        n = n + 1
        local code = line:gsub("\\%%", "\0"):gsub("%%.*$", ""):gsub("%z", "\\%%")
        -- drivers may define their own driver-private macros \__fastgraph_tikz_* or \__fastgraph_table_* or \__fastgraph_exam_*,
        -- but must never touch core private names (kernel, parser, store, services, core, tree, analyze, algebra, algo, geo, lattice, grid, access, obj)
        for priv in code:gmatch("__fastgraph_([a-z0-9_]+)") do
          if not (priv:match("^tikz_") or priv:match("^table_") or priv:match("^exam_")) then
            fail(path, n, "driver touches core private symbol '__fastgraph_" .. priv .. "'")
          end
        end
      end
      fh:close()
    end
  end
end

if errors > 0 then
  io.stderr:write(string.format("LINT-DRIVERS: %d violation(s)\n", errors))
  os.exit(1)
end
print("LINT-DRIVERS: drivers/ clean")
os.exit(0)
