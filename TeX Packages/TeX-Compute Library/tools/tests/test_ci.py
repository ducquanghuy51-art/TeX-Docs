"""Kiểm tra cấu hình CI và bless.sh (Phụ lục C9)."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import check
import texrun

REPO_ROOT = texrun.LIBRARY.parents[1]
WORKFLOW = REPO_ROOT / ".github" / "workflows" / "tc-library.yml"
BLESS_SH = REPO_ROOT / ".github" / "scripts" / "bless.sh"


class CiConfigTest(unittest.TestCase):
    def test_mainline_is_rebuild(self):
        self.assertEqual(check.MAINLINE, "rebuild")
        text = WORKFLOW.read_text(encoding="utf-8")
        self.assertIn('"$GITHUB_REF_NAME" != "rebuild"', text)
        self.assertNotIn("style/p0-freeze", text)

    def test_tools_job_reports_to_ci_report(self):
        text = WORKFLOW.read_text(encoding="utf-8")
        self.assertIn("report.sh tools", text)
        self.assertIn("poppler-utils", text)

    def test_bless_sh_supports_images(self):
        text = BLESS_SH.read_text(encoding="utf-8")
        self.assertIn('if [ "$mode" = "images" ]; then', text)
        self.assertIn("images.py", text)
        self.assertIn("--update", text)
        self.assertIn("figures.md5", text)

    def test_rest_checks_callable(self):
        self.assertTrue(callable(check.run_rest_checks))


if __name__ == "__main__":
    unittest.main()
