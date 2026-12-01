"""Unit tests for the from-scratch McNemar's Test implementation."""

from __future__ import annotations

import math
import unittest

from examples.mcnemar_examples import get_mcnemar_examples
from src.mcnemar import build_contingency_table, mcnemar_test


class TestMcNemar(unittest.TestCase):
    """Verify contingency table, exact binomial, chi-square, and edge cases."""

    def test_build_contingency_table(self) -> None:
        before = [1, 1, 0, 0, True, False]
        after = [1, 0, 1, 0, False, True]
        a, b, c, d = build_contingency_table(before, after)
        self.assertEqual((a, b, c, d), (1, 2, 2, 1))

    def test_exact_binomial_manual_verification(self) -> None:
        # b = 1, c = 9 -> discordant = 10 < 25 -> exact binomial primary
        res = mcnemar_test(a=10, b=1, c=9, d=20)
        self.assertEqual(res.concordant_pairs, 30)
        self.assertEqual(res.discordant_pairs, 10)
        self.assertEqual(res.method_used, "exact_binomial")

        # 2 * (C(10,0) + C(10,1)) / 2^10 = 2 * 11 / 1024 = 22 / 1024
        expected_exact = 22.0 / 1024.0
        self.assertAlmostEqual(res.p_value_exact, expected_exact, places=10)
        self.assertAlmostEqual(res.chi2_uncorrected, (1 - 9) ** 2 / 10.0, places=10)
        self.assertAlmostEqual(res.chi2_corrected, (8 - 1) ** 2 / 10.0, places=10)
        self.assertTrue(res.reject_null)

    def test_asymptotic_and_continuity_correction(self) -> None:
        # b = 6, c = 26 -> discordant = 32 >= 25
        res = mcnemar_test(a=30, b=6, c=26, d=18)
        self.assertEqual(res.method_used, "asymptotic_chi2_cc")
        self.assertAlmostEqual(res.chi2_uncorrected, 400.0 / 32.0, places=10)
        self.assertAlmostEqual(res.chi2_corrected, 361.0 / 32.0, places=10)
        self.assertLess(res.p_value, 0.001)
        self.assertTrue(res.reject_null)

    def test_zero_discordant_pairs_edge_case(self) -> None:
        res = mcnemar_test(a=15, b=0, c=0, d=25)
        self.assertEqual(res.discordant_pairs, 0)
        self.assertEqual(res.chi2_uncorrected, 0.0)
        self.assertEqual(res.chi2_corrected, 0.0)
        self.assertEqual(res.p_value_exact, 1.0)
        self.assertEqual(res.p_value_asymptotic, 1.0)
        self.assertEqual(res.p_value_asymptotic_cc, 1.0)
        self.assertFalse(res.reject_null)

    def test_equal_discordant_pairs_edge_case(self) -> None:
        res = mcnemar_test(a=10, b=15, c=15, d=10)
        self.assertEqual(res.chi2_uncorrected, 0.0)
        self.assertEqual(res.chi2_corrected, 0.0)
        self.assertAlmostEqual(res.p_value, 1.0, places=10)
        self.assertFalse(res.reject_null)

    def test_three_examples_decisions(self) -> None:
        examples = get_mcnemar_examples()
        self.assertEqual(len(examples), 3)

        r1 = mcnemar_test(before=examples[0].before, after=examples[0].after)
        r2 = mcnemar_test(before=examples[1].before, after=examples[1].after)
        r3 = mcnemar_test(before=examples[2].before, after=examples[2].after)

        self.assertEqual(r1.method_used, "exact_binomial")
        self.assertTrue(r1.reject_null)    # Disease status changed significantly

        self.assertEqual(r2.method_used, "asymptotic_chi2_cc")
        self.assertTrue(r2.reject_null)    # Pass rate improved significantly

        self.assertEqual(r3.method_used, "asymptotic_chi2_cc")
        self.assertFalse(r3.reject_null)   # Purchase rate not significant

    def test_invalid_inputs_raise(self) -> None:
        with self.assertRaises(ValueError):
            mcnemar_test(a=-1, b=2, c=3, d=4)
        with self.assertRaises(ValueError):
            mcnemar_test(before=[1, 0], after=[1])
        with self.assertRaises(ValueError):
            mcnemar_test(before=[1, 2], after=[0, 1])


if __name__ == "__main__":
    unittest.main()
