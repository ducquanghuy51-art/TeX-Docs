-- tsbook-margin.lua: push margin notes down so that two on one side of a page never overlap.
-- Notes arrive in document order with the position measured in the previous run (sp).
-- A note that would leave the type area at the bottom is moved up, as far as the one above allows.
local lowest = {}

function tsbook_margin_shift(page, y, height, gap, floor)
  if page == 0 then
    tex.sprint("0")
    return
  end
  local top = math.max(y, floor + height)
  if lowest[page] and lowest[page] - gap < top then
    top = lowest[page] - gap
  end
  lowest[page] = top - height
  tex.sprint(tostring(y - top))
end
