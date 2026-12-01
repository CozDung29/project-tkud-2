"""
McNemar's Test for Paired Nominal (Binary) Data implemented from scratch.

2x2 Contingency Table Convention:
                    After = 1 (Pos)    After = 0 (Neg)
    Before = 1 (Pos)       a                  b
    Before = 0 (Neg)       c                  d

    - Concordant pairs: a (1 -> 1) and d (0 -> 0).
    - Discordant pairs: b (1 -> 0) and c (0 -> 1).
    - Only discordant pairs (b and c) provide evidence about marginal change.
    - Exact test: b ~ Binomial(b + c, 0.5) under H0.
    - Asymptotic chi-square (uncorrected): chi2 = (b - c)^2 / (b + c), df = 1.
    - Asymptotic chi-square (Edwards' continuity correction):
      chi2_cc = max(0, |b - c| - 1)^2 / (b + c), df = 1.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Sequence

from src.statistical_utils import chi2_df1_sf, exact_binomial_two_sided_p_value


@dataclass
class McNemarResult:
    """Structured output for McNemar's Test."""

    a: int
    b: int
    c: int
    d: int
    n_total: int
    concordant_pairs: int
    discordant_pairs: int
    chi2_uncorrected: float
    p_value_asymptotic: float
    chi2_corrected: float
    p_value_asymptotic_cc: float
    p_value_exact: float
    p_value: float
    method_used: str
    alpha: float
    reject_null: bool


def build_contingency_table(
    before: Sequence[int | bool], after: Sequence[int | bool]
) -> tuple[int, int, int, int]:
    """
    Construct the 2x2 paired contingency table (a, b, c, d) from binary arrays.

    Accepted values are 0/1 or False/True.
    """
    if len(before) != len(after):
        raise ValueError(
            f"Paired arrays must have equal length (got {len(before)} and {len(after)})."
        )
    if len(before) == 0:
        raise ValueError("Input arrays must not be empty.")

    a = b = c = d = 0
    for x, y in zip(before, after):
        xi = int(bool(x)) if isinstance(x, bool) else int(x)
        yi = int(bool(y)) if isinstance(y, bool) else int(y)
        if xi not in (0, 1) or yi not in (0, 1):
            raise ValueError("Binary values must be 0/1 or False/True.")
        if xi == 1 and yi == 1:
            a += 1
        elif xi == 1 and yi == 0:
            b += 1
        elif xi == 0 and yi == 1:
            c += 1
        else:
            d += 1
    return a, b, c, d


def mcnemar_test(
    a: int | None = None,
    b: int | None = None,
    c: int | None = None,
    d: int | None = None,
    *,
    before: Sequence[int | bool] | None = None,
    after: Sequence[int | bool] | None = None,
    alpha: float = 0.05,
    exact_threshold: int = 25,
    use_continuity_correction: bool = True,
) -> McNemarResult:
    """
    Perform McNemar's Test from either a 2x2 table (a, b, c, d) or paired binary arrays.

    Args:
        a, b, c, d: Cell counts of the 2x2 paired contingency table.
        before, after: Paired binary sequences (alternative to passing a, b, c, d).
        alpha: Significance level (default 0.05).
        exact_threshold: Use exact binomial p-value as primary when b + c < threshold.
        use_continuity_correction: When asymptotic is primary, choose Edwards'
            continuity-corrected chi-square if True, else uncorrected chi-square.

    Returns:
        McNemarResult with exact, uncorrected, and continuity-corrected statistics.
    """
    if not (0.0 < alpha < 1.0):
        raise ValueError("alpha must be strictly between 0 and 1.")

    if before is not None or after is not None:
        if before is None or after is None:
            raise ValueError("Both 'before' and 'after' must be provided together.")
        a, b, c, d = build_contingency_table(before, after)
    else:
        if any(v is None for v in (a, b, c, d)):
            raise ValueError(
                "Provide either (a, b, c, d) or both (before, after) sequences."
            )
        assert a is not None and b is not None and c is not None and d is not None
        if any(v < 0 for v in (a, b, c, d)):
            raise ValueError("Contingency table counts must be non-negative.")

    n_total = a + b + c + d
    if n_total == 0:
        raise ValueError("Contingency table must contain at least one observation.")

    concordant = a + d
    discordant = b + c

    # Edge case: no discordant pairs (b + c == 0) -> no evidence of marginal change.
    if discordant == 0:
        return McNemarResult(
            a=a,
            b=b,
            c=c,
            d=d,
            n_total=n_total,
            concordant_pairs=concordant,
            discordant_pairs=0,
            chi2_uncorrected=0.0,
            p_value_asymptotic=1.0,
            chi2_corrected=0.0,
            p_value_asymptotic_cc=1.0,
            p_value_exact=1.0,
            p_value=1.0,
            method_used="exact_binomial",
            alpha=alpha,
            reject_null=False,
        )

    # Exact binomial test: b ~ Binomial(b + c, 0.5) under H0.
    p_exact = exact_binomial_two_sided_p_value(b, discordant)

    # Asymptotic chi-square without continuity correction: (b - c)^2 / (b + c).
    chi2_uncorr = ((b - c) ** 2) / discordant
    p_asymp = chi2_df1_sf(chi2_uncorr)

    # Asymptotic chi-square with Edwards' continuity correction: max(0, |b - c| - 1)^2 / (b + c).
    adj_diff = max(0, abs(b - c) - 1)
    chi2_corr = (adj_diff**2) / discordant
    p_asymp_cc = chi2_df1_sf(chi2_corr)

    if discordant < exact_threshold:
        p_value = p_exact
        method_used = "exact_binomial"
    elif use_continuity_correction:
        p_value = p_asymp_cc
        method_used = "asymptotic_chi2_cc"
    else:
        p_value = p_asymp
        method_used = "asymptotic_chi2"

    return McNemarResult(
        a=a,
        b=b,
        c=c,
        d=d,
        n_total=n_total,
        concordant_pairs=concordant,
        discordant_pairs=discordant,
        chi2_uncorrected=chi2_uncorr,
        p_value_asymptotic=p_asymp,
        chi2_corrected=chi2_corr,
        p_value_asymptotic_cc=p_asymp_cc,
        p_value_exact=p_exact,
        p_value=p_value,
        method_used=method_used,
        alpha=alpha,
        reject_null=p_value < alpha,
    )
