import math
import unittest

from solar_declination_calc_kit import solar_declination, solar_declination_deg


class TestSolarDeclination(unittest.TestCase):
    def test_equinox_march(self):
        # Around 21 March (day 80) the declination should be near zero.
        # Cooper's equation is only approximate, so we allow 1 degree.
        self.assertAlmostEqual(solar_declination_deg(80), 0.0, delta=1.0)

    def test_solstice_june(self):
        # Around 21 June (day 172) the declination should be near +23.45 deg.
        self.assertAlmostEqual(solar_declination_deg(172), 23.45, delta=1.0)

    def test_solstice_december(self):
        # Around 21 December (day 355) the declination should be near -23.45 deg.
        self.assertAlmostEqual(solar_declination_deg(355), -23.45, delta=1.0)

    def test_equinox_september(self):
        # Around 22 September (day 265) the declination should be near zero.
        self.assertAlmostEqual(solar_declination_deg(265), 0.0, delta=1.0)

    def test_radians_are_consistent_with_degrees(self):
        for day in (1, 80, 172, 265, 355):
            rad = solar_declination(day)
            deg = solar_declination_deg(day)
            self.assertAlmostEqual(math.degrees(rad), deg, places=12)

    def test_wrapping_day_zero(self):
        # Day 0 is treated as day 365.
        self.assertAlmostEqual(solar_declination(0), solar_declination(365), places=12)

    def test_wrapping_negative_day(self):
        # -1 should wrap to day 364.
        self.assertAlmostEqual(solar_declination(-1), solar_declination(364), places=12)

    def test_wrapping_positive_day(self):
        # 366 should wrap to day 1.
        self.assertAlmostEqual(solar_declination(366), solar_declination(1), places=12)

    def test_output_is_float(self):
        self.assertIsInstance(solar_declination(1), float)
        self.assertIsInstance(solar_declination_deg(1), float)

    def test_declination_range(self):
        # The Cooper approximation never exceeds about 23.45 degrees.
        for day in range(1, 366):
            deg = solar_declination_deg(day)
            self.assertLessEqual(abs(deg), 23.5)

    def test_symmetry_around_solstice(self):
        # The function is not perfectly symmetric because the year length
        # is 365 and the formula uses 365 in the denominator, but days
        # equidistant from the June solstice should be close.
        # Day 172 is the June solstice; 171 and 173 should be close.
        self.assertAlmostEqual(
            solar_declination_deg(171), solar_declination_deg(173), delta=0.2
        )


if __name__ == "__main__":
    unittest.main()
