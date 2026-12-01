"""
Three realistic examples for the Wilcoxon Signed-Rank Test.

1. Student examination scores before and after a training course (significant).
2. Patients' systolic blood pressure before and after treatment (significant).
3. Employees' task completion times before and after software optimization (not significant).
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Sequence

from src.wilcoxon import WilcoxonResult, wilcoxon_signed_rank_test


@dataclass
class WilcoxonExampleCase:
    """Container for an academic Wilcoxon Signed-Rank example."""

    title: str
    description: str
    research_question: str
    h0: str
    h1: str
    justification: str
    before_label: str
    after_label: str
    before: list[float]
    after: list[float]
    interpretation_significant: str
    interpretation_insignificant: str


def get_wilcoxon_examples() -> list[WilcoxonExampleCase]:
    """Return the three Wilcoxon Signed-Rank example datasets."""
    return [
        WilcoxonExampleCase(
            title="Example 1: Student Examination Scores Before and After Training",
            description=(
                "A university department evaluates whether an intensive 4-week "
                "quantitative reasoning workshop improves exam scores (0-100 scale) "
                "for n = 12 undergraduate students."
            ),
            research_question=(
                "Does the training course lead to a statistically significant change "
                "in students' examination scores?"
            ),
            h0="The median difference in exam scores (After - Before) is zero (M_d = 0).",
            h1="The median difference in exam scores (After - Before) is not zero (M_d != 0).",
            justification=(
                "The same 12 students are measured twice (paired data), the sample size "
                "is small (n = 12), and score differences contain ties and a zero "
                "difference without assuming normality."
            ),
            before_label="Before Score",
            after_label="After Score",
            before=[62, 68, 71, 65, 74, 60, 77, 69, 64, 72, 66, 70],
            after=[70, 75, 71, 73, 80, 68, 82, 74, 61, 79, 71, 78],
            interpretation_significant=(
                "At alpha = 0.05, we reject H0. There is strong statistical evidence "
                "that the training course significantly changed (increased) students' "
                "examination scores."
            ),
            interpretation_insignificant=(
                "At alpha = 0.05, we fail to reject H0. There is insufficient evidence "
                "of a systematic change in examination scores."
            ),
        ),
        WilcoxonExampleCase(
            title="Example 2: Patients' Systolic Blood Pressure Before and After Treatment",
            description=(
                "A clinical pilot study records resting systolic blood pressure (mmHg) "
                "for n = 15 hypertensive patients before and 8 weeks after starting "
                "a new medication."
            ),
            research_question=(
                "Does the antihypertensive treatment significantly change patients' "
                "systolic blood pressure?"
            ),
            h0="The median paired difference in systolic blood pressure is zero (M_d = 0).",
            h1="The median paired difference in systolic blood pressure is not zero (M_d != 0).",
            justification=(
                "Pre- and post-treatment measurements come from the same 15 patients, "
                "and clinical blood pressure changes can be skewed; the Wilcoxon "
                "Signed-Rank Test avoids the normality assumption."
            ),
            before_label="Before (mmHg)",
            after_label="After (mmHg)",
            before=[148, 152, 144, 156, 140, 149, 154, 142, 150, 146, 158, 145, 151, 143, 147],
            after=[138, 141, 146, 144, 134, 140, 142, 139, 141, 146, 147, 136, 143, 138, 137],
            interpretation_significant=(
                "At alpha = 0.05, we reject H0. The treatment produced a statistically "
                "significant reduction in systolic blood pressure."
            ),
            interpretation_insignificant=(
                "At alpha = 0.05, we fail to reject H0. There is insufficient evidence "
                "that the treatment changed systolic blood pressure."
            ),
        ),
        WilcoxonExampleCase(
            title="Example 3: Employees' Task Completion Times Before and After Software Optimization",
            description=(
                "An IT operations team measures the time (in minutes) required for "
                "n = 14 employees to complete a standardized reporting workflow before "
                "and after a minor UI optimization."
            ),
            research_question=(
                "Does the software optimization significantly change employees' task "
                "completion times?"
            ),
            h0="The median paired difference in completion time is zero (M_d = 0).",
            h1="The median paired difference in completion time is not zero (M_d != 0).",
            justification=(
                "Task times are paired by employee, and completion times are often "
                "right-skewed; the Wilcoxon Signed-Rank Test evaluates whether the "
                "median change differs from zero."
            ),
            before_label="Before (min)",
            after_label="After (min)",
            before=[34.5, 29.0, 41.2, 36.8, 31.5, 44.0, 27.5, 38.0, 33.2, 39.5, 30.0, 35.4, 42.1, 28.8],
            after=[32.0, 31.5, 39.0, 38.2, 30.0, 41.5, 29.5, 36.5, 35.0, 38.0, 32.5, 34.0, 43.0, 27.0],
            interpretation_significant=(
                "At alpha = 0.05, we reject H0. The software optimization significantly "
                "changed task completion times."
            ),
            interpretation_insignificant=(
                "At alpha = 0.05, we fail to reject H0. Improvements and slowdowns "
                "across employees are roughly balanced, so there is no statistically "
                "significant evidence that the optimization changed completion time."
            ),
        ),
    ]


def run_wilcoxon_examples(alpha: float = 0.05) -> list[tuple[WilcoxonExampleCase, WilcoxonResult]]:
    """Run all Wilcoxon examples and print detailed step-by-step results."""
    results: list[tuple[WilcoxonExampleCase, WilcoxonResult]] = []
    for case in get_wilcoxon_examples():
        res = wilcoxon_signed_rank_test(case.before, case.after, alpha=alpha)
        results.append((case, res))
        print("=" * 78)
        print(case.title)
        print("-" * 78)
        print(f"Description      : {case.description}")
        print(f"Research Question: {case.research_question}")
        print(f"H0               : {case.h0}")
        print(f"H1               : {case.h1}")
        print(f"Justification    : {case.justification}")
        print(f"n_total = {res.n_total}, zero_diffs = {res.n_zero}, n_nonzero (n_r) = {res.n_nonzero}")
        print(f"Differences (d)  : {[round(d, 2) for d in res.differences]}")
        print(f"Ranks (|d| > 0)  : {res.ranks}")
        print(f"Tie group sizes  : {res.tie_groups if res.tie_groups else 'None'}")
        print(f"W+ = {res.w_plus:.2f}, W- = {res.w_minus:.2f}, Test Statistic W = {res.statistic:.2f}")
        if res.exact_p_value is not None:
            print(f"Exact two-sided p-value        : {res.exact_p_value:.6f}")
        print(f"Normal approx Z = {res.z_statistic:.4f}, p-value = {res.approx_p_value:.6f}")
        print(f"Primary method   : {res.method_used} -> p = {res.p_value:.6f}")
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
    run_wilcoxon_examples()
