"""
Wilcoxon Signed-Rank Test implemented from scratch.

Statistical Convention:
    - Paired differences are computed as d_i = after_i - before_i.
    - Zero differences (|d_i| <= tol) are excluded (Pratt's alternative is not
      used; standard Wilcoxon zero-exclusion convention is used).
    - Let n_r be the number of non-zero differences.
    - Absolute differences |d_i| are ranked from 1 to n_r; ties receive average
      ranks.
    - W+ is the sum of ranks for positive differences (d_i > 0).
    - W- is the sum of ranks for negative differences (d_i < 0).
    - The two-sided test statistic is W = min(W+, W-).
    - For n_r <= exact_threshold (default 25), the exact two-sided p-value is
      computed via exact sign-permutation dynamic programming over the observed
      ranks (valid both with and without ties).
    - For larger samples (and always reported for reference), the normal
      approximation with tie-corrected variance is computed.
"""

from __future__ import annotations

from dataclasses import dataclass
import math
from typing import Sequence

from src.statistical_utils import normal_two_sided_p_value, rank_with_ties


@dataclass
class WilcoxonResult:
    """Structured output for the Wilcoxon Signed-Rank Test."""

    n_total: int
    n_zero: int
    n_nonzero: int
    differences: list[float]
    nonzero_differences: list[float]
    abs_differences: list[float]
    ranks: list[float]
    tie_groups: list[int]
    w_plus: float
    w_minus: float
    statistic: float
    exact_p_value: float | None
    z_statistic: float
    approx_p_value: float
    p_value: float
    method_used: str
    alpha: float
    reject_null: bool


def _exact_wilcoxon_two_sided_p(
    ranks: Sequence[float], w_stat: float
) -> float:
    """
    Compute the exact two-sided p-value under H0 via dynamic programming.

    Under H0 (symmetry of paired differences around 0), each non-zero rank R_i
    is equally likely to carry a '+' or '-' sign, yielding 2^n_r equally likely
    sign assignments. Because average ranks are multiples of 0.5, scaling by 2
    yields exact integers, allowing exact subset-sum counting.
    """
    n_r = len(ranks)
    if n_r == 0:
        return 1.0

    scaled_ranks = [int(round(2.0 * r)) for r in ranks]
    total_scaled = sum(scaled_ranks)
    target_scaled = int(round(2.0 * w_stat))

    # dp[s] = number of sign subsets whose positive-rank sum (scaled by 2) is s.
    dp = [0] * (total_scaled + 1)
    dp[0] = 1
    current_max = 0
    for r in scaled_ranks:
        for s in range(current_max, -1, -1):
            if dp[s]:
                dp[s + r] += dp[s]
        current_max += r

    total_outcomes = 1 << n_r  # 2^n_r
    # Two-sided tail: P(W+ <= w_stat) + P(W+ >= total - w_stat).
    # When w_stat == total / 2, the two tails overlap at the center, so p = 1.0.
    if 2 * target_scaled >= total_scaled:
        return 1.0

    lower_count = sum(dp[: target_scaled + 1])
    upper_count = sum(dp[total_scaled - target_scaled :])
    return min(1.0, (lower_count + upper_count) / total_outcomes)


def wilcoxon_signed_rank_test(
    before: Sequence[float],
    after: Sequence[float],
    alpha: float = 0.05,
    exact_threshold: int = 25,
    continuity_correction: bool = False,
    tol: float = 1e-12,
) -> WilcoxonResult:
    """
    Perform a two-sided Wilcoxon Signed-Rank Test on paired observations.

    Args:
        before: Measurements before treatment / under condition 1.
        after: Measurements after treatment / under condition 2.
        alpha: Significance level for hypothesis decision (default 0.05).
        exact_threshold: Maximum n_r for computing exact permutation p-value.
        continuity_correction: Whether to apply 0.5 continuity correction to Z.
        tol: Numerical tolerance for detecting zero differences and ties.

    Returns:
        WilcoxonResult containing test statistics, p-values, and decision.
    """
    if len(before) != len(after):
        raise ValueError(
            f"Paired samples must have equal length (got {len(before)} and {len(after)})."
        )
    if len(before) == 0:
        raise ValueError("Input samples must not be empty.")
    if not (0.0 < alpha < 1.0):
        raise ValueError("alpha must be strictly between 0 and 1.")

    # Step 1: Compute paired differences d_i = after_i - before_i.
    differences = [float(a) - float(b) for b, a in zip(before, after)]

    # Step 2: Exclude zero differences.
    nonzero_diffs = [d for d in differences if abs(d) > tol]
    n_total = len(differences)
    n_nonzero = len(nonzero_diffs)
    n_zero = n_total - n_nonzero

    if n_nonzero == 0:
        return WilcoxonResult(
            n_total=n_total,
            n_zero=n_zero,
            n_nonzero=0,
            differences=differences,
            nonzero_differences=[],
            abs_differences=[],
            ranks=[],
            tie_groups=[],
            w_plus=0.0,
            w_minus=0.0,
            statistic=0.0,
            exact_p_value=1.0,
            z_statistic=0.0,
            approx_p_value=1.0,
            p_value=1.0,
            method_used="exact",
            alpha=alpha,
            reject_null=False,
        )

    # Step 3: Rank absolute non-zero differences with average ranks for ties.
    abs_diffs = [abs(d) for d in nonzero_diffs]
    ranks, tie_groups = rank_with_ties(abs_diffs, tol=tol)

    # Step 4: Accumulate positive (W+) and negative (W-) rank sums.
    w_plus = sum(r for d, r in zip(nonzero_diffs, ranks) if d > 0)
    w_minus = sum(r for d, r in zip(nonzero_diffs, ranks) if d < 0)
    w_stat = min(w_plus, w_minus)

    # Step 5: Normal approximation with tie-corrected variance.
    # Under H0: E[W] = n_r * (n_r + 1) / 4
    mean_w = n_nonzero * (n_nonzero + 1) / 4.0
    # Var(W) = n_r(n_r+1)(2n_r+1)/24 - sum(t_j^3 - t_j)/48
    tie_correction = sum(t**3 - t for t in tie_groups) / 48.0
    var_w = (n_nonzero * (n_nonzero + 1) * (2 * n_nonzero + 1)) / 24.0 - tie_correction

    if var_w <= 0.0:
        z_stat = 0.0
        approx_p = 1.0
    else:
        sd_w = math.sqrt(var_w)
        diff_w = w_stat - mean_w
        if continuity_correction and abs(diff_w) > 0.0:
            diff_w -= math.copysign(0.5, diff_w)
        z_stat = diff_w / sd_w
        approx_p = normal_two_sided_p_value(z_stat)

    # Step 6: Exact permutation p-value for manageable sample sizes.
    exact_p: float | None = None
    if n_nonzero <= exact_threshold:
        exact_p = _exact_wilcoxon_two_sided_p(ranks, w_stat)
        p_value = exact_p
        method_used = "exact"
    else:
        p_value = approx_p
        method_used = "normal_approximation"

    return WilcoxonResult(
        n_total=n_total,
        n_zero=n_zero,
        n_nonzero=n_nonzero,
        differences=differences,
        nonzero_differences=nonzero_diffs,
        abs_differences=abs_diffs,
        ranks=ranks,
        tie_groups=tie_groups,
        w_plus=w_plus,
        w_minus=w_minus,
        statistic=w_stat,
        exact_p_value=exact_p,
        z_statistic=z_stat,
        approx_p_value=approx_p,
        p_value=p_value,
        method_used=method_used,
        alpha=alpha,
        reject_null=p_value < alpha,
    )
