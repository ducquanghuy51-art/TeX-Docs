-- build.lua — fastsample (gói mẫu)
module = "fastsample"

local dir = "."
while not io.open(dir .. "/build-common.lua", "r") do dir = dir .. "/.." end
dofile(dir .. "/build-common.lua")
