"""
Main demonstration runner for the Applied Statistics project.

Executes all three Wilcoxon Signed-Rank Test examples and all three McNemar's
Test examples using the from-scratch implementations in `src/`.
"""

from __future__ import annotations

from examples.mcnemar_examples import run_mcnemar_examples
from examples.wilcoxon_examples import run_wilcoxon_examples


def main() -> None:
    """Run full console demonstration of both nonparametric paired tests."""
    print("*" * 78)
    print("APPLIED STATISTICS: NONPARAMETRIC TESTS FOR PAIRED DATA")
    print("Part A: Wilcoxon Signed-Rank Test | Part B: McNemar's Test")
    print("*" * 78)

    print("\n>>> PART A: WILCOXON SIGNED-RANK TEST DEMONSTRATIONS\n")
    run_wilcoxon_examples(alpha=0.05)

    print("\n>>> PART B: MCNEMAR'S TEST DEMONSTRATIONS\n")
    run_mcnemar_examples(alpha=0.05)

    print("\n" + "*" * 78)
    print("All 6 demonstrations completed successfully.")
    print("*" * 78)


if __name__ == "__main__":
    main()
