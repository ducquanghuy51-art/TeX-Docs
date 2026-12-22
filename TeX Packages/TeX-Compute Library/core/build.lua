-- build.lua — tccore (lõi của TeX-Compute Library)
module = "tccore"

local dir = "."
while not io.open(dir .. "/build-common.lua", "r") do dir = dir .. "/.." end
dofile(dir .. "/build-common.lua")
