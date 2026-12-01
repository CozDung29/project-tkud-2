"""
Mathematical and probability utility functions implemented from scratch.

This module provides normal, chi-square (df=1), and binomial probability
calculations as well as average-rank assignment with tie handling, using only
the Python standard library (`math`).
"""

from __future__ import annotations

import math
from typing import Sequence


def normal_cdf(z: float) -> float:
    """Return the standard normal cumulative distribution function Phi(z)."""
    return 0.5 * (1.0 + math.erf(z / math.sqrt(2.0)))


def normal_two_sided_p_value(z: float) -> float:
    """Return the two-sided p-value P(|Z| >= |z|) for Z ~ N(0, 1)."""
    # math.erfc(|z| / sqrt(2)) avoids precision loss in the upper tail.
    return min(1.0, max(0.0, math.erfc(abs(z) / math.sqrt(2.0))))


def chi2_df1_sf(x: float) -> float:
    """
    Return the survival function P(X >= x) for X ~ chi-square(df=1).

    Since X = Z^2 where Z ~ N(0, 1), P(chi2_1 >= x) = P(|Z| >= sqrt(x)).
    """
    if x <= 0.0:
        return 1.0
    return min(1.0, max(0.0, math.erfc(math.sqrt(x / 2.0))))


def binomial_pmf_half(k: int, n: int) -> float:
    """
    Return P(X = k) for X ~ Binomial(n, p=0.5).

    Uses exact integer combinations for n <= 1000 and log-gamma arithmetic
    for larger n to prevent floating-point overflow.
    """
    if n < 0 or k < 0 or k > n:
        return 0.0
    if n <= 1000:
        return math.ldexp(math.comb(n, k), -n)
    log_prob = (
        math.lgamma(n + 1)
        - math.lgamma(k + 1)
        - math.lgamma(n - k + 1)
        - n * math.log(2.0)
    )
    return math.exp(log_prob)


def exact_binomial_two_sided_p_value(k: int, n: int) -> float:
    """
    Return the exact two-sided p-value for X ~ Binomial(n, p=0.5).

    Because Binomial(n, 0.5) is symmetric, the two-sided p-value equals
    min(1.0, 2 * sum_{i=0}^{min(k, n-k)} P(X = i)).
    """
    if n <= 0:
        return 1.0
    m = min(k, n - k)
    tail_prob = sum(binomial_pmf_half(i, n) for i in range(m + 1))
    return min(1.0, 2.0 * tail_prob)


def rank_with_ties(
    values: Sequence[float], tol: float = 1e-12
) -> tuple[list[float], list[int]]:
    """
    Assign 1-based ranks to positive values, using average ranks for ties.

    Returns:
        ranks: List of ranks aligned with the input order.
        tie_groups: List of group sizes t_j (> 1) for each tied value group.
    """
    n = len(values)
    if n == 0:
        return [], []

    indexed = sorted(enumerate(values), key=lambda pair: pair[1])
    ranks = [0.0] * n
    tie_groups: list[int] = []

    i = 0
    while i < n:
        j = i + 1
        while j < n and abs(indexed[j][1] - indexed[i][1]) <= tol:
            j += 1
        # Positions i..j-1 (0-based) correspond to 1-based ranks (i+1)..j.
        avg_rank = (i + 1 + j) / 2.0
        group_size = j - i
        if group_size > 1:
            tie_groups.append(group_size)
        for idx in range(i, j):
            original_pos = indexed[idx][0]
            ranks[original_pos] = avg_rank
        i = j

    return ranks, tie_groups
