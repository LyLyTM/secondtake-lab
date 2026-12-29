import unittest
from fractions import Fraction

from secondtake_lab import (
    ANSCOMBE_RATIO,
    CELLS_ONLY_RATIO,
    COARSE_RATIO,
    CONDITIONS,
    HELD_OUT,
    LABS,
    RECORDINGS,
    bits_per_pixel,
    boundary_all_pass_probability,
    cells_pixel_share_bound,
    conditions_passed_bounds,
    few_cells_bounds,
    held_out_fraction,
    median_joint_pass_bounds,
    quantization_mse,
    rate_gap_bits,
    ratio_of_ratios,
    recordings_per_lab,
    saving_fraction,
    size_fraction,
    stored_gb_per_tb,
)


class TestRatios(unittest.TestCase):
    def test_size_fractions(self):
        self.assertEqual(size_fraction(COARSE_RATIO), Fraction(1, 20))
        self.assertEqual(size_fraction(ANSCOMBE_RATIO), Fraction(2, 9))
        self.assertEqual(size_fraction(CELLS_ONLY_RATIO), Fraction(1, 75))

    def test_savings(self):
        self.assertEqual(saving_fraction(COARSE_RATIO), Fraction(19, 20))
        self.assertEqual(saving_fraction(ANSCOMBE_RATIO), Fraction(7, 9))
        self.assertEqual(saving_fraction(CELLS_ONLY_RATIO), Fraction(74, 75))

    def test_stored_per_tb(self):
        self.assertEqual(stored_gb_per_tb(COARSE_RATIO), Fraction(50))
        self.assertEqual(stored_gb_per_tb(ANSCOMBE_RATIO), Fraction(2000, 9))
        self.assertEqual(stored_gb_per_tb(CELLS_ONLY_RATIO), Fraction(40, 3))

    def test_ratio_of_ratios(self):
        self.assertEqual(ratio_of_ratios(COARSE_RATIO, ANSCOMBE_RATIO),
                         Fraction(40, 9))
        self.assertEqual(ratio_of_ratios(CELLS_ONLY_RATIO, COARSE_RATIO),
                         Fraction(15, 4))
        self.assertEqual(ratio_of_ratios(CELLS_ONLY_RATIO, ANSCOMBE_RATIO),
                         Fraction(50, 3))

    def test_bits_per_pixel_toy(self):
        self.assertEqual(bits_per_pixel(COARSE_RATIO), Fraction(4, 5))
        self.assertEqual(bits_per_pixel(ANSCOMBE_RATIO), Fraction(32, 9))
        self.assertEqual(bits_per_pixel(CELLS_ONLY_RATIO), Fraction(16, 75))

    def test_rate_gap_bits_toy(self):
        self.assertAlmostEqual(rate_gap_bits(COARSE_RATIO, ANSCOMBE_RATIO),
                               2.152, places=3)
        self.assertAlmostEqual(rate_gap_bits(CELLS_ONLY_RATIO, COARSE_RATIO),
                               1.907, places=3)


class TestConditions(unittest.TestCase):
    def test_bounds(self):
        b = conditions_passed_bounds()
        self.assertEqual(b["coarse_step_20x"], (10, 10))
        self.assertEqual(b["anscombe_4.5x"], (9, 10))
        self.assertEqual(b["x265_20x"], (5, 5))
        self.assertEqual(b["cells_only_75x"], (0, 9))

    def test_x265_pass_rate_half(self):
        lo, hi = conditions_passed_bounds()["x265_20x"]
        self.assertEqual(Fraction(lo, CONDITIONS), Fraction(1, 2))

    def test_same_ratio_opposite_verdict(self):
        # Coarse-step and x265 share the 20x ratio; verdicts differ by 5.
        b = conditions_passed_bounds()
        self.assertEqual(b["coarse_step_20x"][0] - b["x265_20x"][1], 5)


class TestCorpus(unittest.TestCase):
    def test_held_out_fraction(self):
        self.assertEqual(held_out_fraction(), Fraction(5, 6))
        self.assertEqual(RECORDINGS - HELD_OUT, 8)

    def test_per_lab(self):
        self.assertEqual(recordings_per_lab(), Fraction(4))
        self.assertEqual(LABS * 4, RECORDINGS)

    def test_median_joint_bounds(self):
        self.assertEqual(median_joint_pass_bounds(), (0, 40))

    def test_few_cells_bounds(self):
        self.assertEqual(few_cells_bounds(), (21, 40))
        # Dense recordings are the minority: at most 19 of 40.
        self.assertEqual(HELD_OUT - few_cells_bounds()[0], 19)

    def test_boundary_probability_toy(self):
        self.assertEqual(boundary_all_pass_probability(), Fraction(1, 1024))


class TestToys(unittest.TestCase):
    def test_quantization_mse(self):
        self.assertEqual(quantization_mse(2), Fraction(1, 3))
        self.assertEqual(quantization_mse(1), Fraction(1, 12))
        # Doubling the step quadruples MSE (+6.02 dB).
        self.assertEqual(quantization_mse(4) / quantization_mse(2), 4)

    def test_cells_share_bound(self):
        self.assertEqual(cells_pixel_share_bound(), Fraction(1, 75))

    def test_lossless_claims_have_no_numbers(self):
        # "Matched JPEG XL size, faster than its fastest setting": the only
        # exact statements are ratio ~1 (tolerance unstated) and speed > 1.
        from secondtake_lab import LOSSLESS_COMPRESSORS
        self.assertEqual(LOSSLESS_COMPRESSORS, 8)


if __name__ == "__main__":
    unittest.main()
