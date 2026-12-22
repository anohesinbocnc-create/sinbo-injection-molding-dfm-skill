"""Tests for scripts/sinbo_injection_dfm.py — python -m unittest discover -s tests"""

import io
import json
import os
import sys
import unittest
from contextlib import redirect_stdout

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "scripts"))

import sinbo_injection_dfm as sidf  # noqa: E402


class TestWall(unittest.TestCase):
    def test_ok(self):
        self.assertEqual(sidf.wall_check("abs", 2.5)["verdict"], "ok")

    def test_thin(self):
        self.assertEqual(sidf.wall_check("abs", 0.5)["verdict"], "thin")

    def test_thick(self):
        self.assertEqual(sidf.wall_check("pp", 5.0)["verdict"], "thick")

    def test_variation_warns(self):
        r = sidf.wall_check("abs", 2.0, variation=0.3)
        self.assertTrue(r["warnings"])


class TestDraft(unittest.TestCase):
    def test_shallow_smooth(self):
        self.assertEqual(sidf.draft_check(25, "none")["recommended_draft_deg"], 1.0)

    def test_deep_smooth(self):
        self.assertEqual(sidf.draft_check(50, "none")["recommended_draft_deg"], 1.5)

    def test_texture(self):
        self.assertEqual(sidf.draft_check(25, "medium")["recommended_draft_deg"], 3.0)
        self.assertEqual(sidf.draft_check(25, "heavy")["recommended_draft_deg"], 4.0)


class TestRibBoss(unittest.TestCase):
    def test_rib_ok(self):
        r = sidf.rib_check(2.5, 1.5)
        self.assertEqual(r["rib_to_wall_ratio"], 0.6)
        self.assertEqual(r["warnings"], [])

    def test_rib_too_thick(self):
        r = sidf.rib_check(2.5, 2.0)
        self.assertTrue(r["warnings"])

    def test_rib_too_tall(self):
        r = sidf.rib_check(2.5, 1.5, height=8)
        self.assertTrue(any("height" in w for w in r["warnings"]))

    def test_boss_ok(self):
        self.assertEqual(sidf.boss_check(2.5, 1.5)["warnings"], [])

    def test_boss_too_thick(self):
        self.assertTrue(sidf.boss_check(2.5, 2.0)["warnings"])


class TestHoleFlowShrinkCorner(unittest.TestCase):
    def test_hole_ok(self):
        self.assertEqual(sidf.hole_check(3, 6)["verdict"], "ok")

    def test_hole_caution(self):
        self.assertEqual(sidf.hole_check(3, 7)["verdict"], "caution")

    def test_hole_too_deep(self):
        self.assertEqual(sidf.hole_check(3, 12)["verdict"], "too deep")

    def test_flow_ok(self):
        self.assertEqual(sidf.flow_check("abs", 2, 200)["verdict"], "ok")

    def test_flow_long(self):
        self.assertEqual(sidf.flow_check("abs", 2, 400)["verdict"], "long flow")

    def test_shrink_allowance(self):
        r = sidf.shrink_check("pom", 100)
        self.assertEqual(r["shrink_allowance_mm"], [1.8, 2.5])

    def test_shrink_tolerance_warns(self):
        r = sidf.shrink_check("pom", 100, tol=0.1)
        self.assertTrue(r["warnings"])

    def test_shrink_tolerance_ok(self):
        self.assertEqual(sidf.shrink_check("pom", 100, tol=0.4)["warnings"], [])

    def test_corner(self):
        self.assertEqual(sidf.corner_check(2.5, 1.25)["verdict"], "ok")
        self.assertEqual(sidf.corner_check(2.5, 0.5)["verdict"], "too sharp")


class TestCLI(unittest.TestCase):
    def test_wall_json(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = sidf.main(["wall", "--material", "abs", "--thickness", "2.5", "--json"])
        self.assertEqual(rc, 0)
        self.assertEqual(json.loads(buf.getvalue())["verdict"], "ok")

    def test_checklist(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = sidf.main(["checklist"])
        self.assertEqual(rc, 0)
        self.assertIn("IM-01", buf.getvalue())


if __name__ == "__main__":
    unittest.main()