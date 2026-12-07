-- scripts/gate.lua <layer> — gatekeeping runner (plan-001 §0).
--
-- Runs `l3build check` for every unit-test file of layers 0..<layer>.  Only if
-- all of them pass on all engines is gate/L<layer>.ok written; lint-src.lua
-- then permits source files of layer <layer>+1.
--
--   texlua scripts/gate.lua 0

package.path = "scripts/?.lua;" .. package.path
local layers = require("layers")

local target = tonumber(arg[1])
if target == nil then
  io.stderr:write("usage: texlua scripts/gate.lua <layer>\n")
  os.exit(2)
end

os.execute('mkdir gate 2>nul')

local names = {}
for k = 0, target do
  for _, t in ipairs(layers.tests[k] or {}) do names[#names + 1] = t end
end
if #names == 0 then
  io.stderr:write("gate: no tests registered up to layer " .. target .. "\n")
  os.exit(2)
end

-- A recorded .tlg must itself be clean: a FAIL line or a non-zero failure
-- count saved as the reference would otherwise make `check` pass vacuously.
local bad = false
for _, t in ipairs(names) do
  local f = io.open("testfiles/" .. t .. ".tlg", "r")
  if not f then
    io.stderr:write("gate: missing testfiles/" .. t .. ".tlg\n"); bad = true
  else
    for line in f:lines() do
      if line:match("^FAIL") or line:match("^FAILURES") or line:match("^! ") then
        io.stderr:write("gate: " .. t .. ".tlg records a failure: " .. line .. "\n"); bad = true; break
      end
    end
    f:close()
  end
end
if bad then os.remove("gate/L" .. target .. ".ok"); os.exit(1) end

local cmd = "l3build check " .. table.concat(names, " ")
print("gate: " .. cmd)
local ok = os.execute(cmd)
if ok == true or ok == 0 then
  local f = assert(io.open("gate/L" .. target .. ".ok", "w"))
  f:write(os.date("%Y-%m-%d %H:%M:%S"), " layers 0..", target, " : ", table.concat(names, " "), "\n")
  f:close()
  print("gate: L" .. target .. " PASSED -> gate/L" .. target .. ".ok")
  os.exit(0)
end
os.remove("gate/L" .. target .. ".ok")
io.stderr:write("gate: L" .. target .. " FAILED (no gate file written)\n")
os.exit(1)
