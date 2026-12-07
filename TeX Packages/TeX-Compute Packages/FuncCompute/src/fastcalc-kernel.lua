-- fastcalc-kernel.lua — optional LuaLaTeX acceleration branch of Core.Kernel.
-- Evaluates a scalar expression written in l3fp syntax (numbers, + - * / ^,
-- parentheses, sin cos tan exp ln sqrt abs, inf, nan) and prints the value in
-- l3fp style: `nan', `inf', `-inf' or a decimal with 16 significant digits.

fastcalc = fastcalc or {}

local env = {
  sin = math.sin, cos = math.cos, tan = math.tan, exp = math.exp,
  ln = math.log, sqrt = math.sqrt, abs = math.abs,
  inf = math.huge, nan = 0 / 0,
}

local function format(v)
  if type(v) ~= "number" or v ~= v then return "nan" end
  if v == math.huge then return "inf" end
  if v == -math.huge then return "-inf" end
  return string.format("%.16g", v)
end

function fastcalc.eval(expr)
  local chunk = load("return " .. expr, "fastcalc", "t", env)
  if not chunk then tex.sprint(-2, "nan"); return end
  local ok, v = pcall(chunk)
  if not ok then tex.sprint(-2, "nan"); return end
  tex.sprint(-2, format(v))
end

return fastcalc
