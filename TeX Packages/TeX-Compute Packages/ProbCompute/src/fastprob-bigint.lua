local M = {}
local base = 10000

local function trim(a)
  while #a > 1 and a[#a] == 0 do a[#a] = nil end
  return a
end

local function limbs(s)
  local a = {}
  for i = #s, 1, -4 do
    a[#a + 1] = tonumber(s:sub(math.max(1, i - 3), i))
  end
  return a
end

local function decimal(a, negative)
  local out = {tostring(a[#a])}
  for i = #a - 1, 1, -1 do out[#out + 1] = string.format("%04d", a[i]) end
  local s = table.concat(out)
  return negative and s ~= "0" and "-" .. s or s
end

local function compare(a, b)
  if #a ~= #b then return #a - #b end
  for i = #a, 1, -1 do
    if a[i] ~= b[i] then return a[i] - b[i] end
  end
  return 0
end

local function subtract(a, b)
  local borrow = 0
  for i = 1, #a do
    local v = a[i] - (b[i] or 0) - borrow
    borrow = v < 0 and 1 or 0
    a[i] = v % base
  end
  return trim(a)
end

local function multiply(a, b)
  local r = {}
  for i = 1, #a + #b do r[i] = 0 end
  for i = 1, #a do
    local carry = 0
    for j = 1, #b do
      local k = i + j - 1
      local value = r[k] + a[i] * b[j] + carry
      r[k], carry = value % base, value // base
    end
    r[i + #b] = carry
  end
  return trim(r)
end

local function divide(a, b)
  local q, r = {}, {0}
  for i = #a, 1, -1 do
    table.insert(r, 1, a[i])
    trim(r)
    local lo, hi = 0, base - 1
    while lo < hi do
      local mid = (lo + hi + 1) // 2
      if compare(multiply(b, {mid}), r) <= 0 then
        lo = mid
      else
        hi = mid - 1
      end
    end
    q[i] = lo
    if lo > 0 then subtract(r, multiply(b, {lo})) end
  end
  return trim(q), r
end

function M.run(op, x, y)
  local nx, ny = x:sub(1, 1) == "-", y:sub(1, 1) == "-"
  local a, b = limbs(x:gsub("^-", "")), limbs(y:gsub("^-", ""))
  if op == "mul" then return decimal(multiply(a, b), nx ~= ny) end
  if op == "divmod" then
    local q, r = divide(a, b)
    return decimal(q, nx ~= ny), decimal(r, nx)
  end
  while compare(b, {0}) ~= 0 do
    local _, r = divide(a, b)
    a, b = b, r
  end
  return decimal(a)
end

return M