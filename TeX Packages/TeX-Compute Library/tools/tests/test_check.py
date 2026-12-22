"""Kiểm tra check.py theo Phụ lục C3 và bảng mục 21 của design-001."""
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import check
import tcgen
import texrun

DESIGN_RULES = (
    [f"G{i}" for i in range(1, 8)]
    + [f"A{i}" for i in range(1, 6)]
    + [f"S{i}" for i in range(1, 8)]
    + [f"K{i}" for i in range(1, 9)]
    + [f"O{i}" for i in range(1, 9)]
    + [f"E{i}" for i in range(1, 5)]
    + [f"P{i}" for i in range(1, 10)]
    + [f"H{i}" for i in range(1, 8)]
    + [f"L{i}" for i in range(1, 9)]
    + [f"T{i}" for i in range(1, 12)]
)

CLEAN_MANIFEST_TOML = """\
name      = "fastsample"
prefix    = "Sample"
meaning   = "Sample package"
draw      = true
tolerance = 1e-9

[objects.Pair]
module  = "pair"
meaning = "Two rational numbers"
input   = ["a!", "b!"]
solve   = { keys = [], fields = { sum = "rat", product = "rat" } }
draw    = { keys = [], reads = ["a", "b"] }
limits  = { a = 10 }
uses    = []

[roles]

[messages]

[exceptions]
"""

CLEAN_MODULE_DTX = r"""% \iffalse meta-comment
% Part of fastsample.
% \fi
% \begin{documentation}
% \begin{function}{\fastsample_pair_define:, \fastsample_pair_solve:}
% Not expandable. Constant time.
% \end{function}
% \end{documentation}
% \begin{implementation}
%    \begin{macrocode}
%<*code>
%<@@=fastsample>
\tl_new:N \l_@@_pair_a_tl
\cs_new_protected:Npn \fastsample_pair_define:
  {
    \tc_key_get:nN { a } \l_@@_pair_a_tl
    \tc_object_put:nV { a } \l_@@_pair_a_tl
  }
\cs_new_protected:Npn \fastsample_pair_solve:
  {
    \tc_object_put:ne { sum } { 1 }
    \tc_object_put:ne { product } { 1 }
  }
%</code>
%    \end{macrocode}
% \end{implementation}
"""

CLEAN_DRAW_DTX = r"""% \iffalse meta-comment
% Part of fastsample.
% \fi
% \begin{documentation}
% \begin{function}{\fastsample_pair_draw:}
% Not expandable. Constant time.
% \end{function}
% \end{documentation}
% \begin{implementation}
%    \begin{macrocode}
%<*code>
%<@@=fastsample>
\cs_new_protected:Npn \fastsample_pair_draw:
  {
    \tc_draw_point:nen { point } { (0,0) } { $a$ }
  }
%</code>
%    \end{macrocode}
% \end{implementation}
"""

CLEAN_TEST_LVT = r"""% T1: Pair; fields: sum, product; limit: a
\SampleDefinePair{ id = p1, a = 1, b = 2 }
\SampleSolvePair{ id = p1 }
"""

CLEAN_DRAW_TEST_LVT = r"""% T1: Pair draw
\SampleDrawPair{ id = p1 }
"""


def _make_clean_pkg(base_dir):
    lib = Path(base_dir)
    (lib / "VERSION").write_text("0.1.0 2026-12-22\n", encoding="utf-8")
    keys = {
        **texrun.load_keys(),
        "a": {"type": "rat", "meaning": "A", "owner": "fastsample", "example": "1"},
        "b": {"type": "rat", "meaning": "B", "owner": "fastsample", "example": "2"},
    }
    root = lib / "SampleCompute"
    for sub in ("src", "drivers", "oracle", "testfiles", "bench"):
        (root / sub).mkdir(parents=True, exist_ok=True)
    (root / "package.toml").write_text(CLEAN_MANIFEST_TOML, encoding="utf-8")
    (root / "build.lua").write_text('module = "fastsample"\n', encoding="utf-8")
    (root / "README.md").write_text("# fastsample\n", encoding="utf-8")
    (root / "CHANGELOG.md").write_text("# Changelog\n", encoding="utf-8")
    (root / "src" / "fastsample-pair.dtx").write_text(CLEAN_MODULE_DTX, encoding="utf-8")
    (root / "drivers" / "fastsample-draw-pair.dtx").write_text(CLEAN_DRAW_DTX, encoding="utf-8")
    (root / "oracle" / "pair.py").write_text("OBJECT = 'Pair'\n", encoding="utf-8")
    (root / "testfiles" / "pair-01.lvt").write_text(CLEAN_TEST_LVT, encoding="utf-8")
    (root / "testfiles" / "pair-01.tlg").write_text("OK\n", encoding="utf-8")
    (root / "testfiles" / "pair-draw-01.lvt").write_text(CLEAN_DRAW_TEST_LVT, encoding="utf-8")

    manifest = texrun.load_package(root)
    for rel, content in tcgen.generate_files(root, manifest, keys).items():
        path = root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
    return lib, root, manifest, keys


def _run_rule(code, root, manifest, keys):
    rep = check.Report()
    check.RULES[code](rep, root, manifest, keys)
    return rep


def _append_code(path, line):
    text = path.read_text(encoding="utf-8")
    path.write_text(text.replace("%</code>", line + "\n%</code>", 1), encoding="utf-8")


class CheckRulesRegistryTest(unittest.TestCase):
    def test_all_design_rules_registered(self):
        for code in DESIGN_RULES:
            with self.subTest(rule=code):
                self.assertIn(code, check.RULES)
                self.assertEqual(check.RULES[code].__name__, f"rule_{code}")


class CheckRulesBehaviorTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.lib, self.root, self.manifest, self.keys = _make_clean_pkg(self.tmp.name)

    def test_clean_package_passes_all_rules(self):
        for code in DESIGN_RULES:
            with self.subTest(rule=code):
                rep = _run_rule(code, self.root, self.manifest, self.keys)
                self.assertEqual(rep.errors, [])

    def test_enforced_violations(self):
        # S1
        (self.root / "attic").mkdir()
        self.assertTrue(_run_rule("S1", self.root, self.manifest, self.keys).errors)
        (self.root / "attic").rmdir()

        # S2
        api = self.root / "src" / "fastsample-api.dtx"
        api.write_text(api.read_text(encoding="utf-8") + "% drift\n", encoding="utf-8")
        self.assertTrue(_run_rule("S2", self.root, self.manifest, self.keys).errors)

        # S4
        bad_m = {**self.manifest, "objects": {"Pair": {**self.manifest["objects"]["Pair"], "module": "BadName"}}}
        self.assertTrue(_run_rule("S4", self.root, bad_m, self.keys).errors)

        # S5
        (self.root / "src" / "fastsample-tmp.dtx").write_text("% tmp\n", encoding="utf-8")
        self.assertTrue(_run_rule("S5", self.root, self.manifest, self.keys).errors)
        (self.root / "src" / "fastsample-tmp.dtx").unlink()

        # S7
        mod = self.root / "src" / "fastsample-pair.dtx"
        orig = mod.read_text(encoding="utf-8")
        _append_code(mod, "\\tl_set:Nn \\l_tmpa_tl { " + "x" * 90 + " }")
        self.assertTrue(_run_rule("S7", self.root, self.manifest, self.keys).errors)
        mod.write_text(orig, encoding="utf-8")

        # A1
        _append_code(mod, "\\SampleSolvePair{ id = x }")
        self.assertTrue(_run_rule("A1", self.root, self.manifest, self.keys).errors)
        mod.write_text(orig, encoding="utf-8")

        # A2
        _append_code(mod, "\\RequirePackage{fastprob}")
        self.assertTrue(_run_rule("A2", self.root, self.manifest, self.keys).errors)
        mod.write_text(orig, encoding="utf-8")

        # A3
        _append_code(mod, "\\__fastprob_x_tl")
        self.assertTrue(_run_rule("A3", self.root, self.manifest, self.keys).errors)
        mod.write_text(orig, encoding="utf-8")

        # A4
        _append_code(mod, "\\fastsample_other_run:")
        self.assertTrue(_run_rule("A4", self.root, self.manifest, self.keys).errors)
        mod.write_text(orig, encoding="utf-8")

        # A5
        mod.write_text("% empty\n", encoding="utf-8")
        self.assertTrue(_run_rule("A5", self.root, self.manifest, self.keys).errors)
        mod.write_text(orig, encoding="utf-8")

        # K1
        _append_code(mod, "\\NewDocumentCommand\\Foo{}{}")
        self.assertTrue(_run_rule("K1", self.root, self.manifest, self.keys).errors)
        mod.write_text(orig, encoding="utf-8")

        # K5, K6
        bad_keys = {**self.keys, "BadKey": {"type": "bogus"}}
        self.assertTrue(_run_rule("K5", self.root, self.manifest, bad_keys).errors)
        self.assertTrue(_run_rule("K6", self.root, self.manifest, bad_keys).errors)

        # O1
        (self.root / "oracle" / "pair.py").unlink()
        self.assertTrue(_run_rule("O1", self.root, self.manifest, self.keys).errors)
        (self.root / "oracle" / "pair.py").write_text("OBJECT = 'Pair'\n", encoding="utf-8")

        # O2
        _append_code(mod, "\\tc_object_put:ne { ghost } { 1 }")
        self.assertTrue(_run_rule("O2", self.root, self.manifest, self.keys).errors)
        mod.write_text(orig, encoding="utf-8")

        # O3
        drv = self.root / "drivers" / "fastsample-draw-pair.dtx"
        drv_orig = drv.read_text(encoding="utf-8")
        _append_code(drv, "\\tc_object_put:ne { a } { 1 }")
        self.assertTrue(_run_rule("O3", self.root, self.manifest, self.keys).errors)
        drv.write_text(drv_orig, encoding="utf-8")

        # O4, O5
        tpath = self.root / "testfiles" / "pair-01.lvt"
        t_orig = tpath.read_text(encoding="utf-8")
        tpath.write_text("\\SampleDefinePair{}\n", encoding="utf-8")
        self.assertTrue(_run_rule("O4", self.root, self.manifest, self.keys).errors)
        lim_m = {**self.manifest, "objects": {"Pair": {**self.manifest["objects"]["Pair"], "limits": {"max-depth": 10}}}}
        self.assertTrue(_run_rule("O5", self.root, lim_m, self.keys).errors)
        tpath.write_text(t_orig, encoding="utf-8")

        # O6
        _append_code(mod, "\\tc_store_set:nn { x } { 1 }")
        self.assertTrue(_run_rule("O6", self.root, self.manifest, self.keys).errors)
        mod.write_text(orig, encoding="utf-8")

        # E1
        _append_code(mod, "\\cs_new_protected:Npn \\fastsample_gcd_aux: {}")
        self.assertTrue(_run_rule("E1", self.root, self.manifest, self.keys).errors)
        mod.write_text(orig, encoding="utf-8")

        # E2
        _append_code(mod, "\\fp_eval:n { 1 + 1 }")
        self.assertTrue(_run_rule("E2", self.root, self.manifest, self.keys).errors)
        mod.write_text(orig, encoding="utf-8")

        # P2
        _append_code(mod, "\\int_step_inline:nn { 5 } { \\fp_eval:n { 1 } }")
        self.assertTrue(_run_rule("P2", self.root, self.manifest, self.keys).errors)
        mod.write_text(orig, encoding="utf-8")

        # H1, H2
        _append_code(drv, "\\draw[red] (0,0) -- (1cm,0);")
        self.assertTrue(_run_rule("H1", self.root, self.manifest, self.keys).errors)
        drv.write_text(drv_orig, encoding="utf-8")
        _append_code(drv, "\\tc_draw_point:nen { unknownrole } { (0,0) } { x }")
        self.assertTrue(_run_rule("H2", self.root, self.manifest, self.keys).errors)
        drv.write_text(drv_orig, encoding="utf-8")

        # L1, L2, L4, L6, L8
        _append_code(mod, "\\def\\x{1}")
        self.assertTrue(_run_rule("L1", self.root, self.manifest, self.keys).errors)
        mod.write_text(orig, encoding="utf-8")
        _append_code(mod, "\\tl_new:N \\l_@@_pair_x1_tl")
        self.assertTrue(_run_rule("L2", self.root, self.manifest, self.keys).errors)
        mod.write_text(orig, encoding="utf-8")
        mod.write_text("% bare\n", encoding="utf-8")
        self.assertTrue(_run_rule("L4", self.root, self.manifest, self.keys).errors)
        mod.write_text(orig, encoding="utf-8")
        _append_code(mod, "\\textbf{hi}")
        self.assertTrue(_run_rule("L6", self.root, self.manifest, self.keys).errors)
        mod.write_text(orig, encoding="utf-8")
        mod.write_text(orig.replace("Not expandable.", ""), encoding="utf-8")
        self.assertTrue(_run_rule("L8", self.root, self.manifest, self.keys).errors)
        mod.write_text(orig, encoding="utf-8")

        # T1, T2, T10
        bad_t = self.root / "testfiles" / "BadName.lvt"
        bad_t.write_text("ok", encoding="utf-8")
        self.assertTrue(_run_rule("T1", self.root, self.manifest, self.keys).errors)
        bad_t.unlink()
        (self.root / "testfiles" / "pair-01.tlg").write_text("! Emergency stop\n", encoding="utf-8")
        self.assertTrue(_run_rule("T10", self.root, self.manifest, self.keys).errors)
        msg_m = {**self.manifest, "messages": {"untested-msg": {"vi": "x", "en": "y"}}}
        self.assertTrue(_run_rule("T2", self.root, msg_m, self.keys).errors)


if __name__ == "__main__":
    unittest.main()
