import math
import unittest
from concrete import quantities, volume_slab, volume_column, volume_circular, MIXES


class ConcreteTests(unittest.TestCase):
    def test_m20_one_cubic_metre(self):
        q = quantities(1.0, "M20", wastage_pct=0)
        # about 1.54 * 1/5.5 = 0.28 m3 of cement = about 8 bags
        self.assertAlmostEqual(q["cement_m3"], 1.54 / 5.5, places=9)
        self.assertAlmostEqual(q["cement_bags"], 8.07, delta=0.05)

    def test_parts_add_up_to_dry_volume(self):
        for g in MIXES:
            q = quantities(2.5, g, 3)
            self.assertAlmostEqual(q["cement_m3"] + q["sand_m3"] + q["aggregate_m3"], q["dry_volume_m3"], places=9)

    def test_richer_mix_needs_more_cement(self):
        self.assertGreater(quantities(1, "M25")["cement_bags"], quantities(1, "M15")["cement_bags"])

    def test_wastage_scales_everything(self):
        self.assertAlmostEqual(quantities(1, "M20", 10)["cement_bags"], quantities(1, "M20", 0)["cement_bags"] * 1.1)

    def test_volumes(self):
        self.assertAlmostEqual(volume_slab(4, 3, 0.15), 1.8)
        self.assertAlmostEqual(volume_column(0.3, 0.3, 3, 4), 1.08)
        self.assertAlmostEqual(volume_circular(1, 2), math.pi / 2)

    def test_bad_input(self):
        with self.assertRaises(ValueError):
            quantities(1, "M99")
        with self.assertRaises(ValueError):
            quantities(-1)


if __name__ == "__main__":
    unittest.main()
