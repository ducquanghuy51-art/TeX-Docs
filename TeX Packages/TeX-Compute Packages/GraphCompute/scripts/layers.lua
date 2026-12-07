-- scripts/layers.lua — single source of truth for the fastgraph layer DAG.
-- Used by lint-src.lua (dependency / gatekeeping rules) and gate.lua.

local M = {}

-- file (without extension) -> layer number (L0 .. L6)
M.layer = {
  ["fastgraph-kernel"]          = 0,
  ["fastgraph-parser"]          = 1,
  ["fastgraph-store"]           = 2,
  ["fastgraph-services"]        = 3,
  ["fastgraph-core"]            = 3,
  ["fastgraph-tree"]            = 3,
  ["fastgraph-analyze"]         = 4,
  ["fastgraph-algebra"]         = 4,
  ["fastgraph-algo-basic"]      = 4,
  ["fastgraph-algo-euler"]      = 4,
  ["fastgraph-algo-hamilton"]   = 4,
  ["fastgraph-algo-path"]       = 4,
  ["fastgraph-algo-mst"]        = 4,
  ["fastgraph-algo-matching"]   = 4,
  ["fastgraph-algo-flow"]       = 4,
  ["fastgraph-algo-coloring"]   = 4,
  ["fastgraph-algo-extremal"]   = 4,
  ["fastgraph-algo-tournament"] = 4,
  ["fastgraph-geo"]             = 4,
  ["fastgraph-lattice"]         = 4,
  ["fastgraph-grid"]            = 4,
  ["fastgraph-access"]          = 5,
  ["fastgraph"]                 = 6,
}

-- Allowed same-layer dependencies (plan-001 §1.2):
M.same_layer_ok = {
  ["fastgraph-core"]          = { ["fastgraph-services"]      = true },
  ["fastgraph-tree"]          = { ["fastgraph-services"]      = true, ["fastgraph-core"] = true },
  ["fastgraph-algebra"]       = { ["fastgraph-analyze"]       = true },
  ["fastgraph-algo-euler"]    = { ["fastgraph-algo-path"]     = true, ["fastgraph-analyze"] = true },
  ["fastgraph-algo-hamilton"] = { ["fastgraph-analyze"]       = true },
  ["fastgraph-algo-mst"]      = { ["fastgraph-analyze"]       = true },
  ["fastgraph-algo-matching"] = { ["fastgraph-analyze"]       = true },
  ["fastgraph-algo-flow"]     = { ["fastgraph-analyze"]       = true },
  ["fastgraph-algo-coloring"] = { ["fastgraph-analyze"]       = true },
  ["fastgraph-algo-extremal"] = { ["fastgraph-analyze"]       = true },
  ["fastgraph-algo-tournament"] = { ["fastgraph-analyze"]     = true },
  ["fastgraph-grid"]          = { ["fastgraph-algo-matching"] = true },
}

-- Unit-test files per layer
M.tests = {
  [0] = { "test-kernel-arithmetic", "test-kernel-ds" },
  [1] = { "test-parser-dual-entry" },
  [2] = { "test-store-guards" },
  [3] = { "test-core-new", "test-core-transform", "test-tree-prufer" },
  [4] = {
    "test-analyze", "test-algebra",
    "test-algo-traverse", "test-algo-euler", "test-algo-hamilton",
    "test-algo-path", "test-algo-mst",
    "test-algo-matching", "test-algo-flow", "test-algo-coloring",
    "test-algo-extremal", "test-algo-tournament",
    "test-geo-hull", "test-lattice-pick-farey", "test-grid-tile"
  },
  [5] = { "test-access-dot" },
  [6] = { "test-driver-tables-exam", "test-driver-tikz" },
}

return M
