"""Unit tests for the from-scratch Wilcoxon Signed-Rank Test implementation."""

from __future__ import annotations

import math
import unittest

from examples.wilcoxon_examples import get_wilcoxon_examples
from src.statistical_utils import rank_with_ties
from src.wilcoxon import wilcoxon_signed_rank_test


class TestWilcoxonSignedRank(unittest.TestCase):
    """Verify ranking, zero handling, exact p-values, normal approx, and edge cases."""

    def test_ranking_with_ties(self) -> None:
        values = [4.0, 2.0, 4.0, 1.0, 4.0, 7.0]
        # Sorted: 1.0(r1), 2.0(r2), 4.0(r3,r4,r5 -> avg 4.0), 7.0(r6)
        ranks, tie_groups = rank_with_ties(values)
        self.assertEqual(ranks, [4.0, 2.0, 4.0, 1.0, 4.0, 6.0])
        self.assertEqual(tie_groups, [3])

    def test_exact_no_ties_manual_verification(self) -> None:
        # n_r = 6, differences: [+1, +2, +3, +4, +5, -6] -> W- = 6, W+ = 15, W = 6
        before = [10, 10, 10, 10, 10, 10]
        after = [11, 12, 13, 14, 15, 4]
        res = wilcoxon_signed_rank_test(before, after)

        self.assertEqual(res.n_nonzero, 6)
        self.assertEqual(res.n_zero, 0)
        self.assertAlmostEqual(res.w_plus, 15.0)
        self.assertAlmostEqual(res.w_minus, 6.0)
        self.assertAlmostEqual(res.statistic, 6.0)
        self.assertEqual(res.method_used, "exact")

        # Manual enumeration of 2^6 = 64 sign assignments with sum <= 6:
        # {} (0), {1}, {2}, {3}, {4}, {5}, {6}, {1,2}, {1,3}, {1,4}, {1,5}, {2,3}, {2,4}, {1,2,3}
        # That is 14 outcomes in lower tail + 14 in upper tail = 28 / 64 = 0.4375.
        self.assertIsNotNone(res.exact_p_value)
        assert res.exact_p_value is not None
        self.assertAlmostEqual(res.exact_p_value, 28.0 / 64.0, places=10)
        self.assertFalse(res.reject_null)

    def test_zero_differences_excluded(self) -> None:
        before = [10, 20, 30, 40, 50]
        after = [10, 22, 30, 45, 49]
        # Non-zero diffs: +2, +5, -1 -> abs: 2, 5, 1 -> ranks: 2, 3, 1
        res = wilcoxon_signed_rank_test(before, after)
        self.assertEqual(res.n_total, 5)
        self.assertEqual(res.n_zero, 2)
        self.assertEqual(res.n_nonzero, 3)
        self.assertAlmostEqual(res.w_plus, 5.0)
        self.assertAlmostEqual(res.w_minus, 1.0)
        self.assertAlmostEqual(res.statistic, 1.0)

    def test_all_zero_differences_edge_case(self) -> None:
        before = [5.0, 5.0, 5.0, 5.0]
        after = [5.0, 5.0, 5.0, 5.0]
        res = wilcoxon_signed_rank_test(before, after)
        self.assertEqual(res.n_nonzero, 0)
        self.assertEqual(res.w_plus, 0.0)
        self.assertEqual(res.w_minus, 0.0)
        self.assertEqual(res.p_value, 1.0)
        self.assertFalse(res.reject_null)

    def test_tie_corrected_variance_and_large_sample_approx(self) -> None:
        # 30 non-zero differences (> exact_threshold=25) with ties
        before = [0.0] * 30
        after = [1.0] * 10 + [2.0] * 17 + [-3.0] * 3
        res = wilcoxon_signed_rank_test(before, after, exact_threshold=25)
        self.assertEqual(res.method_used, "normal_approximation")
        self.assertIsNone(res.exact_p_value)
        self.assertEqual(sorted(res.tie_groups), [3, 10, 17])
        # Verify tie-corrected variance formula manually
        n_r = 30
        mean_w = n_r * (n_r + 1) / 4.0
        tie_corr = ((10**3 - 10) + (17**3 - 17) + (3**3 - 3)) / 48.0
        var_w = (n_r * (n_r + 1) * (2 * n_r + 1)) / 24.0 - tie_corr
        expected_z = (res.statistic - mean_w) / math.sqrt(var_w)
        self.assertAlmostEqual(res.z_statistic, expected_z, places=10)
        self.assertTrue(res.reject_null)

    def test_three_examples_decisions(self) -> None:
        examples = get_wilcoxon_examples()
        self.assertEqual(len(examples), 3)

        r1 = wilcoxon_signed_rank_test(examples[0].before, examples[0].after)
        r2 = wilcoxon_signed_rank_test(examples[1].before, examples[1].after)
        r3 = wilcoxon_signed_rank_test(examples[2].before, examples[2].after)

        self.assertTrue(r1.reject_null)   # Exam scores improved significantly
        self.assertTrue(r2.reject_null)   # Blood pressure reduced significantly
        self.assertFalse(r3.reject_null)  # Task completion times not significant

    def test_invalid_inputs_raise(self) -> None:
        with self.assertRaises(ValueError):
            wilcoxon_signed_rank_test([1, 2], [1])
        with self.assertRaises(ValueError):
            wilcoxon_signed_rank_test([], [])
        with self.assertRaises(ValueError):
            wilcoxon_signed_rank_test([1, 2], [2, 3], alpha=1.2)


if __name__ == "__main__":
    unittest.main()
