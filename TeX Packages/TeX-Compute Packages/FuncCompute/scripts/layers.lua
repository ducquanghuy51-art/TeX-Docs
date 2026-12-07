-- scripts/layers.lua — single source of truth for the layer DAG.
-- Used by lint-src.lua (dependency / gatekeeping rules) and gate.lua.

local M = {}

-- file (without extension) -> layer number
M.layer = {
  ["fastcalc-kernel"]               = 0,
  ["fastcalc-parser"]               = 1,
  ["fastcalc-store"]                = 1,
  ["fastcalc-symbolic"]             = 2,
  ["fastcalc-evaluator"]            = 2,
  ["fastcalc-series-core"]          = 2,
  ["fastcalc-solver"]               = 3,
  ["fastcalc-domain"]               = 3,
  ["fastcalc-integrator"]           = 3,
  ["fastcalc-shapes"]               = 3,
  ["fastcalc-analysis-variation"]   = 4,
  ["fastcalc-analysis-optimum"]     = 4,
  ["fastcalc-analysis-tangent"]     = 4,
  ["fastcalc-analysis-parametric"]  = 4,
  ["fastcalc-analysis-transform"]   = 4,
  ["fastcalc-analysis-linear"]      = 4,
  ["fastcalc-analysis-measure"]     = 4,
  ["fastcalc-analysis-kinematics"]  = 4,
  ["fastcalc-analysis-series"]      = 4,
  ["fastcalc-analysis-numerics"]    = 4,
  ["fastcalc-analysis-conic"]       = 4,
  ["fastcalc-analysis-paramcond"]   = 4,
  ["fastcalc-exporter"]             = 5,
  ["fastcalc-exporter-batch2"]      = 5,
  ["fastcalc-exporter-batch3"]      = 5,
  ["fastcalc-api"]                  = 6,
  ["fastcalc-user"]                 = 6,
  ["fastcalc"]                      = 6,
}

-- The only allowed same-layer dependencies (blueprint v2 §1):
-- Parser -> ObjectStore and Symbolic -> Evaluator.
M.same_layer_ok = {
  ["fastcalc-store"]     = { ["fastcalc-parser"]   = true },
  ["fastcalc-evaluator"] = { ["fastcalc-symbolic"] = true },
  ["fastcalc-domain"]    = { ["fastcalc-solver"]   = true },   -- DomainLimit calls Core.Solver (plan 2.2.1)
  -- Parametric reads the variation structure (plan 2.3.3)
  ["fastcalc-analysis-parametric"] = { ["fastcalc-analysis-variation"] = true },
  ["fastcalc-analysis-paramcond"] = { ["fastcalc-analysis-optimum"] = true },   -- parameter isolation uses Optimum
  ["fastcalc-exporter-batch2"] = { ["fastcalc-exporter"] = true },
  ["fastcalc-exporter-batch3"] = { ["fastcalc-exporter"] = true },
  ["fastcalc-shapes"] = { ["fastcalc-integrator"] = true },
  ["fastcalc-series-core"] = { ["fastcalc-symbolic"] = true },
  ["fastcalc-analysis-kinematics"] = { ["fastcalc-analysis-measure"] = true },
  ["fastcalc"]           = { ["fastcalc-api"]       = true, ["fastcalc-user"] = true },   -- loader requires API + user layer
  ["fastcalc-user"]      = { ["fastcalc-api"]       = true },   -- user layer wraps the public API (plan-002)
}

-- unit-test files per layer (Phase 1 only so far; later phases append)
M.tests = {
  [0] = { "test-kernel" },
  [1] = { "test-parser", "test-store" },
  [2] = { "test-symbolic", "test-evaluator", "test-series" },
  [3] = { "test-solver", "test-domain", "test-integrator-quad", "test-spline-accumulation" },
  [4] = { "test-analysis-batch1", "test-measure-optimum", "test-transform-composite", "test-param-condition", "test-kinematics", "test-numerics-conic" },
  [5] = { "test-exporter-batch1", "test-exporter-batch2", "test-exporter-batch3" },
  [6] = { "test-api-batch1", "test-api-batch2", "test-api-batch3", "test-api-guards", "test-drivers", "test-user-api", "e2e-vn-survey", "e2e-vn-param", "e2e-global-ap-ib", "e2e-gdpt-8-11" },
}

return M
