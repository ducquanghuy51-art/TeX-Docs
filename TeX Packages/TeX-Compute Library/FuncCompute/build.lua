-- build.lua — fastfunc
module = "fastfunc"

usescore = true  -- gói nạp tccore

local dir = "."
while not io.open(dir .. "/build-common.lua", "r") do dir = dir .. "/.." end
dofile(dir .. "/build-common.lua")
