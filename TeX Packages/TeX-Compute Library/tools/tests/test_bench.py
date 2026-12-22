"""Cổng G2 và G4 của bench.py (Phụ lục C6)."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from bench import regressions, self_test


def jobs(**values):
    found = {
        name.replace("__", "/"): {"seconds": s, "ratio": s, "source": "a"}
        for name, s in values.items()
    }
    return {"reference_s": 1.0, "jobs": found}


class BenchTest(unittest.TestCase):
    def test_slower_by_more_than_ten_percent(self):
        self.assertEqual(len(regressions(jobs(x__solve=1.0), jobs(x__solve=1.2))), 1)

    def test_within_limit(self):
        self.assertEqual(regressions(jobs(x__solve=1.0), jobs(x__solve=1.08)), [])

    def test_noise_floor(self):
        self.assertEqual(regressions(jobs(x__solve=0.02), jobs(x__solve=0.04)), [])

    def test_changed_job_is_not_compared(self):
        current = jobs(x__solve=2.0)
        current["jobs"]["x/solve"]["source"] = "b"
        self.assertEqual(regressions(jobs(x__solve=1.0), current), [])

    def test_load_and_load_draw_limit(self):
        current = {
            "reference_s": 1.0,
            "jobs": {
                "x/load": {"seconds": 0.6, "ratio": 0.6, "source": "a"},
                "x/load-draw": {"seconds": 0.6, "ratio": 0.6, "source": "a"},
                "x/solve": {"seconds": 0.6, "ratio": 0.6, "source": "a"},
            },
        }
        found = regressions({"jobs": {}}, current)
        self.assertEqual(len(found), 2)
        self.assertTrue(any("[G2] x/load:" in f for f in found))
        self.assertTrue(any("[G2] x/load-draw:" in f for f in found))

    def test_self_test_sees_the_gate(self):
        compared, missed = self_test(jobs(x__solve=1.0), jobs(x__solve=1.0))
        self.assertEqual((compared, missed), (["x/solve"], []))


if __name__ == "__main__":
    unittest.main()
