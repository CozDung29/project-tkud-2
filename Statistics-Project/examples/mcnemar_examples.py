"""
Three realistic examples for McNemar's Test.

1. Patients' disease status before and after treatment (small discordant count -> exact binomial, significant).
2. Students passing/failing an exam before and after a training course (large sample -> chi-square, significant).
3. Customers purchasing/not purchasing before and after a marketing campaign (large sample -> chi-square, not significant).
"""

from __future__ import annotations

from dataclasses import dataclass

from src.mcnemar import McNemarResult, mcnemar_test


@dataclass
class McNemarExampleCase:
    """Container for an academic McNemar's Test example."""

    title: str
    description: str
    research_question: str
    h0: str
    h1: str
    justification: str
    positive_label: str
    negative_label: str
    before: list[int]
    after: list[int]
    interpretation_significant: str
    interpretation_insignificant: str


def _expand_binary_pairs(a: int, b: int, c: int, d: int) -> tuple[list[int], list[int]]:
    """Expand cell counts (a, b, c, d) into reproducible paired binary lists."""
    before = [1] * a + [1] * b + [0] * c + [0] * d
    after = [1] * a + [0] * b + [1] * c + [0] * d
    return before, after


def get_mcnemar_examples() -> list[McNemarExampleCase]:
    """Return the three McNemar's Test example datasets."""
    b1, a1 = _expand_binary_pairs(a=12, b=12, c=2, d=14)
    b2, a2 = _expand_binary_pairs(a=30, b=6, c=26, d=18)
    b3, a3 = _expand_binary_pairs(a=25, b=17, c=23, d=55)

    return [
        McNemarExampleCase(
            title="Example 1: Patients' Disease Status Before and After Treatment",
            description=(
                "A clinical study evaluates n = 40 patients for a dermatological "
                "condition (1 = Positive/Present, 0 = Negative/Cleared) before and "
                "after a targeted therapy. Observed table: a=12, b=12, c=2, d=14."
            ),
            research_question=(
                "Does the proportion of patients with positive disease status differ "
                "significantly before and after treatment?"
            ),
            h0="The marginal probability of disease is equal before and after treatment (p_b = p_c).",
            h1="The marginal probability of disease differs before and after treatment (p_b != p_c).",
            justification=(
                "The outcome is binary (Positive/Negative) measured on the same 40 "
                "patients twice. Because discordant pairs b + c = 14 < 25, the exact "
                "binomial version of McNemar's test is used."
            ),
            positive_label="Positive",
            negative_label="Negative",
            before=b1,
            after=a1,
            interpretation_significant=(
                "At alpha = 0.05, we reject H0. Significantly more patients transitioned "
                "from Positive to Negative (b = 12) than from Negative to Positive (c = 2), "
                "indicating the treatment effectively reduced disease prevalence."
            ),
            interpretation_insignificant=(
                "At alpha = 0.05, we fail to reject H0. There is insufficient evidence "
                "of a change in disease status."
            ),
        ),
        McNemarExampleCase(
            title="Example 2: Students Passing/Failing an Exam Before and After Training",
            description=(
                "An academic readiness program tests n = 80 students on a mock "
                "certification exam (1 = Pass, 0 = Fail) before and after a 6-week "
                "prep course. Observed table: a=30, b=6, c=26, d=18."
            ),
            research_question=(
                "Does the pass rate change significantly after the training course?"
            ),
            h0="The marginal pass probability is the same before and after training (p_b = p_c).",
            h1="The marginal pass probability differs before and after training (p_b != p_c).",
            justification=(
                "Outcomes are paired binary (Pass/Fail) for the same 80 students. "
                "With b + c = 32 >= 25 discordant pairs, the asymptotic chi-square "
                "McNemar test (with Edwards' continuity correction) is appropriate."
            ),
            positive_label="Pass",
            negative_label="Fail",
            before=b2,
            after=a2,
            interpretation_significant=(
                "At alpha = 0.05, we reject H0. Far more students moved from Fail to "
                "Pass (c = 26) than from Pass to Fail (b = 6), showing the training "
                "course significantly improved the exam pass rate."
            ),
            interpretation_insignificant=(
                "At alpha = 0.05, we fail to reject H0. There is insufficient evidence "
                "of a change in pass rate."
            ),
        ),
        McNemarExampleCase(
            title="Example 3: Customers Purchasing Before and After a Marketing Campaign",
            description=(
                "An e-commerce company tracks n = 120 loyalty members (1 = Purchased, "
                "0 = Did Not Purchase) in the month before and the month after an "
                "email campaign. Observed table: a=25, b=17, c=23, d=55."
            ),
            research_question=(
                "Did the marketing campaign significantly change the proportion of "
                "customers making a purchase?"
            ),
            h0="The purchase proportion is identical before and after the campaign (p_b = p_c).",
            h1="The purchase proportion differs before and after the campaign (p_b != p_c).",
            justification=(
                "Purchase behavior is binary and paired by customer across two periods. "
                "With b + c = 40 >= 25 discordant pairs, the asymptotic chi-square "
                "McNemar test is appropriate."
            ),
            positive_label="Purchased",
            negative_label="Not Purchased",
            before=b3,
            after=a3,
            interpretation_significant=(
                "At alpha = 0.05, we reject H0. The campaign significantly altered "
                "customer purchase proportions."
            ),
            interpretation_insignificant=(
                "At alpha = 0.05, we fail to reject H0. Although 23 non-buyers began "
                "purchasing, 17 prior buyers stopped purchasing; the net difference is "
                "not statistically significant."
            ),
        ),
    ]


def run_mcnemar_examples(alpha: float = 0.05) -> list[tuple[McNemarExampleCase, McNemarResult]]:
    """Run all McNemar examples and print detailed contingency tables and results."""
    results: list[tuple[McNemarExampleCase, McNemarResult]] = []
    for case in get_mcnemar_examples():
        res = mcnemar_test(before=case.before, after=case.after, alpha=alpha)
        results.append((case, res))
        print("=" * 78)
        print(case.title)
        print("-" * 78)
        print(f"Description      : {case.description}")
        print(f"Research Question: {case.research_question}")
        print(f"H0               : {case.h0}")
        print(f"H1               : {case.h1}")
        print(f"Justification    : {case.justification}")
        print(
            f"2x2 Table        : a={res.a} ({case.positive_label}->{case.positive_label}), "
            f"b={res.b} ({case.positive_label}->{case.negative_label}), "
            f"c={res.c} ({case.negative_label}->{case.positive_label}), "
            f"d={res.d} ({case.negative_label}->{case.negative_label})"
        )
        print(
            f"Concordant (a+d) = {res.concordant_pairs}, "
            f"Discordant (b+c) = {res.discordant_pairs}"
        )
        print(
            f"Chi2 (uncorrected) = {res.chi2_uncorrected:.4f} "
            f"(p = {res.p_value_asymptotic:.6f})"
        )
        print(
            f"Chi2 (corrected)   = {res.chi2_corrected:.4f} "
            f"(p = {res.p_value_asymptotic_cc:.6f})"
        )
        print(f"Exact Binomial p   = {res.p_value_exact:.6f}")
        print(f"Primary method     : {res.method_used} -> p = {res.p_value:.6f}")
        decision = "REJECT H0" if res.reject_null else "FAIL TO REJECT H0"
        print(f"Decision (alpha={alpha}): {decision}")
        interp = (
            case.interpretation_significant
            if res.reject_null
            else case.interpretation_insignificant
        )
        print(f"Interpretation   : {interp}")
    return results


if __name__ == "__main__":
    run_mcnemar_examples()
