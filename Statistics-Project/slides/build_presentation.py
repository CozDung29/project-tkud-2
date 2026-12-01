"""
Generate matplotlib charts and build the 22-slide PowerPoint presentation
(`slides/presentation.pptx`) using data computed directly from `src/` and `examples/`.
"""

from __future__ import annotations

import os
from pathlib import Path
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.util import Inches, Pt

# Ensure project root is importable when executed directly.
PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from examples.mcnemar_examples import get_mcnemar_examples
from examples.wilcoxon_examples import get_wilcoxon_examples
from src.mcnemar import mcnemar_test
from src.wilcoxon import wilcoxon_signed_rank_test

# Color Palette (Academic Navy / Slate / Teal / Amber)
NAVY = RGBColor(0x1B, 0x36, 0x5D)
SLATE = RGBColor(0x2C, 0x5E, 0x8A)
TEAL = RGBColor(0x0D, 0x73, 0x77)
AMBER = RGBColor(0xC8, 0x5A, 0x17)
BG_LIGHT = RGBColor(0xF8, 0xFA, 0xFC)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
BORDER = RGBColor(0xCB, 0xD5, 0xE1)
TEXT_DARK = RGBColor(0x1E, 0x29, 0x3B)
TEXT_MUTED = RGBColor(0x64, 0x74, 0x8B)
GREEN_OK = RGBColor(0x15, 0x80, 0x3D)
RED_NO = RGBColor(0xB9, 0x1C, 0x1C)
ROW_ALT = RGBColor(0xF1, 0xF5, 0xF9)

CHARTS_DIR = PROJECT_ROOT / "slides" / "charts"
PPTX_PATH = PROJECT_ROOT / "slides" / "presentation.pptx"


def generate_wilcoxon_chart(
    idx: int, title: str, before: list[float], after: list[float], ylabel: str
) -> Path:
    """Create a clean 2-panel chart: paired slope/bars + signed differences."""
    CHARTS_DIR.mkdir(parents=True, exist_ok=True)
    out_path = CHARTS_DIR / f"wilcoxon_ex{idx}.png"

    diffs = [a - b for b, a in zip(before, after)]
    n = len(before)
    x_pos = np.arange(1, n + 1)

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(5.6, 4.4), dpi=180)
    fig.patch.set_facecolor("#FFFFFF")

    # Top panel: Before vs After per subject
    width = 0.36
    ax1.bar(x_pos - width / 2, before, width, label="Before", color="#64748B", alpha=0.85)
    ax1.bar(x_pos + width / 2, after, width, label="After", color="#0D7377", alpha=0.9)
    ax1.set_title(title, fontsize=10.5, fontweight="bold", color="#1B365D", pad=6)
    ax1.set_ylabel(ylabel, fontsize=8.5, color="#1E293B")
    ax1.set_xticks(x_pos)
    ax1.tick_params(labelsize=7.5)
    ax1.legend(fontsize=8, frameon=False, loc="upper right")
    ax1.grid(axis="y", linestyle="--", alpha=0.35)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)

    # Bottom panel: Paired differences d_i = After - Before
    colors = ["#0D7377" if d > 0 else ("#C85A17" if d < 0 else "#94A3B8") for d in diffs]
    ax2.bar(x_pos, diffs, color=colors, width=0.55)
    ax2.axhline(0, color="#1E293B", linewidth=0.9)
    ax2.set_xlabel("Subject / Pair Index", fontsize=8.5, color="#1E293B")
    ax2.set_ylabel("Diff (After - Before)", fontsize=8.5, color="#1E293B")
    ax2.set_xticks(x_pos)
    ax2.tick_params(labelsize=7.5)
    ax2.grid(axis="y", linestyle="--", alpha=0.35)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)

    plt.tight_layout(pad=1.0)
    plt.savefig(out_path, dpi=180)
    plt.close(fig)
    return out_path


def generate_mcnemar_chart(
    idx: int,
    title: str,
    a: int,
    b: int,
    c: int,
    d: int,
    pos_label: str,
    neg_label: str,
) -> Path:
    """Create a 2-panel chart: 2x2 contingency heatmap + discordant comparison."""
    CHARTS_DIR.mkdir(parents=True, exist_ok=True)
    out_path = CHARTS_DIR / f"mcnemar_ex{idx}.png"

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(5.8, 3.3), dpi=180)
    fig.patch.set_facecolor("#FFFFFF")

    matrix = np.array([[a, b], [c, d]])
    im = ax1.imshow(matrix, cmap="Blues", aspect="auto")
    ax1.set_xticks([0, 1])
    ax1.set_yticks([0, 1])
    ax1.set_xticklabels([f"After:\n{pos_label}", f"After:\n{neg_label}"], fontsize=8)
    ax1.set_yticklabels([f"Before:\n{pos_label}", f"Before:\n{neg_label}"], fontsize=8)
    ax1.set_title("2x2 Paired Table", fontsize=9.5, fontweight="bold", color="#1B365D")

    labels = [[f"a = {a}\n(Conc.)", f"b = {b}\n(Disc.)"], [f"c = {c}\n(Disc.)", f"d = {d}\n(Conc.)"]]
    thresh = matrix.max() / 2.0
    for i in range(2):
        for j in range(2):
            color = "white" if matrix[i, j] > thresh else "#1E293B"
            ax1.text(j, i, labels[i][j], ha="center", va="center", color=color, fontsize=8.5, fontweight="bold")

    # Right panel: Discordant pairs b vs c
    bars = ax2.bar(
        [f"b ({pos_label}->{neg_label})", f"c ({neg_label}->{pos_label})"],
        [b, c],
        color=["#C85A17", "#0D7377"],
        width=0.5,
    )
    ax2.set_title("Discordant Pairs (b vs c)", fontsize=9.5, fontweight="bold", color="#1B365D")
    ax2.set_ylabel("Count", fontsize=8.5)
    ax2.tick_params(labelsize=7.5)
    ax2.set_ylim(0, max(b, c) * 1.25 + 1)
    ax2.grid(axis="y", linestyle="--", alpha=0.35)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)
    for bar in bars:
        h = bar.get_height()
        ax2.text(bar.get_x() + bar.get_width() / 2, h + 0.3, f"{int(h)}", ha="center", va="bottom", fontsize=9, fontweight="bold")

    fig.suptitle(title, fontsize=10, fontweight="bold", color="#1B365D", y=0.98)
    plt.tight_layout(rect=[0, 0, 1, 0.93])
    plt.savefig(out_path, dpi=180)
    plt.close(fig)
    return out_path


# --- PPTX Helper Functions ---

def set_slide_bg(slide, color: RGBColor) -> None:
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_header(slide, title: str, subtitle: str = "", badge: str = "", badge_color: RGBColor = TEAL) -> None:
    # Top navy bar
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.95))
    bar.fill.solid()
    bar.fill.fore_color.rgb = NAVY
    bar.line.fill.background()

    # Title text
    tb = slide.shapes.add_textbox(Inches(0.55), Inches(0.12), Inches(9.5), Inches(0.75))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = title
    p.font.name = "Calibri"
    p.font.size = Pt(23)
    p.font.bold = True
    p.font.color.rgb = WHITE

    if subtitle:
        p2 = tf.add_paragraph()
        p2.text = subtitle
        p2.font.name = "Calibri"
        p2.font.size = Pt(12)
        p2.font.color.rgb = RGBColor(0xCB, 0xD5, 0xE1)

    if badge:
        pill = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(10.6), Inches(0.24), Inches(2.25), Inches(0.45))
        pill.fill.solid()
        pill.fill.fore_color.rgb = badge_color
        pill.line.fill.background()
        ptf = pill.text_frame
        ptf.vertical_anchor = MSO_ANCHOR.MIDDLE
        pp = ptf.paragraphs[0]
        pp.text = badge
        pp.alignment = PP_ALIGN.CENTER
        pp.font.name = "Calibri"
        pp.font.size = Pt(11)
        pp.font.bold = True
        pp.font.color.rgb = WHITE


def add_footer(slide, slide_num: int, total_slides: int = 22) -> None:
    tb = slide.shapes.add_textbox(Inches(0.55), Inches(7.1), Inches(12.2), Inches(0.3))
    tf = tb.text_frame
    p = tf.paragraphs[0]
    p.text = f"Applied Statistics  |  Nonparametric Tests for Paired Data: Wilcoxon & McNemar          Slide {slide_num} / {total_slides}"
    p.font.name = "Calibri"
    p.font.size = Pt(10)
    p.font.color.rgb = TEXT_MUTED


def add_card(
    slide,
    left: float,
    top: float,
    width: float,
    height: float,
    title: str = "",
    bullets: list[str] | None = None,
    accent: RGBColor = SLATE,
    font_size: int = 13,
):
    card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    card.fill.solid()
    card.fill.fore_color.rgb = WHITE
    card.line.color.rgb = BORDER
    card.line.width = Pt(1)
    card.adjustments[0] = 0.02

    # Left accent strip
    strip = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(left), Inches(top + 0.08), Inches(0.08), Inches(height - 0.16))
    strip.fill.solid()
    strip.fill.fore_color.rgb = accent
    strip.line.fill.background()

    tb = slide.shapes.add_textbox(Inches(left + 0.2), Inches(top + 0.12), Inches(width - 0.32), Inches(height - 0.2))
    tf = tb.text_frame
    tf.word_wrap = True

    first = True
    if title:
        p = tf.paragraphs[0]
        p.text = title
        p.font.name = "Calibri"
        p.font.size = Pt(15)
        p.font.bold = True
        p.font.color.rgb = accent
        p.space_after = Pt(6)
        first = False

    if bullets:
        for b in bullets:
            p = tf.paragraphs[0] if first else tf.add_paragraph()
            first = False
            p.text = f"•  {b}" if not b.startswith("  ") else b
            p.font.name = "Calibri"
            p.font.size = Pt(font_size)
            p.font.color.rgb = TEXT_DARK
            p.space_after = Pt(4)
    return tb


def add_table(slide, left: float, top: float, width: float, height: float, headers: list[str], rows: list[list[str]], font_size: int = 11) -> None:
    shape = slide.shapes.add_table(len(rows) + 1, len(headers), Inches(left), Inches(top), Inches(width), Inches(height))
    table = shape.table
    for j, h in enumerate(headers):
        cell = table.cell(0, j)
        cell.fill.solid()
        cell.fill.fore_color.rgb = NAVY
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = cell.text_frame.paragraphs[0]
        p.text = h
        p.font.name = "Calibri"
        p.font.size = Pt(font_size)
        p.font.bold = True
        p.font.color.rgb = WHITE

    for i, row in enumerate(rows, start=1):
        bg = WHITE if i % 2 == 1 else ROW_ALT
        for j, val in enumerate(row):
            cell = table.cell(i, j)
            cell.fill.solid()
            cell.fill.fore_color.rgb = bg
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            p = cell.text_frame.paragraphs[0]
            p.text = val
            p.font.name = "Calibri"
            p.font.size = Pt(font_size)
            p.font.color.rgb = TEXT_DARK
            if j == 0:
                p.font.bold = True


def build_presentation() -> None:
    # Compute live results from our from-scratch implementations
    w_cases = get_wilcoxon_examples()
    w_results = [wilcoxon_signed_rank_test(c.before, c.after) for c in w_cases]
    m_cases = get_mcnemar_examples()
    m_results = [mcnemar_test(before=c.before, after=c.after) for c in m_cases]

    w_charts = [
        generate_wilcoxon_chart(1, "Exam Scores (n = 12)", w_cases[0].before, w_cases[0].after, "Score (0-100)"),
        generate_wilcoxon_chart(2, "Systolic BP (n = 15)", w_cases[1].before, w_cases[1].after, "mmHg"),
        generate_wilcoxon_chart(3, "Task Completion Time (n = 14)", w_cases[2].before, w_cases[2].after, "Minutes"),
    ]
    m_charts = [
        generate_mcnemar_chart(1, "Disease Status (n = 40)", m_results[0].a, m_results[0].b, m_results[0].c, m_results[0].d, "Pos", "Neg"),
        generate_mcnemar_chart(2, "Exam Pass/Fail (n = 80)", m_results[1].a, m_results[1].b, m_results[1].c, m_results[1].d, "Pass", "Fail"),
        generate_mcnemar_chart(3, "Customer Purchase (n = 120)", m_results[2].a, m_results[2].b, m_results[2].c, m_results[2].d, "Buy", "No"),
    ]

    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]

    # SLIDE 1: Title Slide
    s1 = prs.slides.add_slide(blank)
    set_slide_bg(s1, NAVY)
    accent_bar = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.8), Inches(0.14), Inches(3.8))
    accent_bar.fill.solid()
    accent_bar.fill.fore_color.rgb = TEAL
    accent_bar.line.fill.background()

    tb = s1.shapes.add_textbox(Inches(1.2), Inches(1.8), Inches(11.0), Inches(4.0))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "APPLIED STATISTICS"
    p.font.name = "Calibri"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = RGBColor(0x5E, 0xEA, 0xD4)

    p2 = tf.add_paragraph()
    p2.text = "Nonparametric Statistical Tests for Paired Data"
    p2.font.name = "Calibri"
    p2.font.size = Pt(38)
    p2.font.bold = True
    p2.font.color.rgb = WHITE
    p2.space_before = Pt(10)

    p3 = tf.add_paragraph()
    p3.text = "Wilcoxon Signed-Rank Test  &  McNemar's Test"
    p3.font.name = "Calibri"
    p3.font.size = Pt(24)
    p3.font.color.rgb = RGBColor(0xCB, 0xD5, 0xE1)
    p3.space_before = Pt(12)

    p4 = tf.add_paragraph()
    p4.text = "Theory, Mathematical Foundations, From-Scratch Python Implementation & 6 Case Studies"
    p4.font.name = "Calibri"
    p4.font.size = Pt(15)
    p4.font.color.rgb = RGBColor(0x94, 0xA3, 0xB8)
    p4.space_before = Pt(28)

    # SLIDE 2: Introduction
    s2 = prs.slides.add_slide(blank)
    set_slide_bg(s2, BG_LIGHT)
    add_header(s2, "1. Introduction & Motivation", "Why do we need nonparametric tests for paired data?", "OVERVIEW", SLATE)
    add_card(s2, 0.55, 1.25, 6.0, 2.7, "The Paired Data Problem", [
        "Many studies measure the SAME subjects twice (Before vs. After) or use matched pairs.",
        "Observations within each pair are correlated (dependent), violating independence assumptions.",
        "Parametric tests (e.g., paired t-test) require normality of differences and interval/ratio scale.",
    ], TEAL)
    add_card(s2, 6.8, 1.25, 5.95, 2.7, "Why Nonparametric Methods?", [
        "Distribution-free: no assumption of Gaussian (normal) population.",
        "Robust against outliers, heavy skewness, and small sample sizes.",
        "Directly handle ordinal ranks (Wilcoxon) or paired binary outcomes (McNemar).",
    ], AMBER)
    add_card(s2, 0.55, 4.15, 12.2, 2.65, "Scope of This Project", [
        "Part A: Wilcoxon Signed-Rank Test — paired continuous/ordinal differences (magnitude + direction).",
        "Part B: McNemar's Test — paired nominal/binary outcomes in a 2x2 contingency table.",
        "Complete Python implementation from scratch (zero calls to scipy.stats.wilcoxon or statsmodels.mcnemar).",
        "Six realistic case studies (3 per test) demonstrating both significant and insignificant results.",
    ], NAVY)
    add_footer(s2, 2)

    # SLIDE 3: Paired vs Independent Observations
    s3 = prs.slides.add_slide(blank)
    set_slide_bg(s3, BG_LIGHT)
    add_header(s3, "2. Paired vs. Independent Observations", "Understanding dependency structure in experimental design", "DESIGN", SLATE)
    add_table(s3, 0.55, 1.3, 12.2, 3.3,
        ["Dimension", "Paired (Dependent) Samples", "Independent Samples"],
        [
            ["Sampling Structure", "Same subjects measured twice (Before/After) or matched pairs", "Two separate, unrelated groups of subjects"],
            ["Correlation", "Cov(X_i, Y_i) != 0; within-pair correlation reduces error variance", "Cov(X_i, Y_j) = 0; groups are statistically independent"],
            ["Continuous / Ordinal Test", "Paired t-test (parametric) | Wilcoxon Signed-Rank (nonparametric)", "Two-sample t-test (parametric) | Mann-Whitney U (nonparametric)"],
            ["Binary / Nominal Test", "McNemar's Test (2x2 paired table)", "Pearson Chi-Square Test / Fisher's Exact Test"],
            ["Risk of Misuse", "Treating paired data as independent wastes power & invalidates SE", "Treating independent data as paired is mathematically undefined"],
        ], font_size=12
    )
    add_card(s3, 0.55, 4.85, 12.2, 1.95, "Key Takeaway", [
        "Always check how the data were collected BEFORE choosing a statistical test.",
        "Pairing controls for subject-to-subject variability (e.g., baseline patient health or student ability).",
    ], TEAL)
    add_footer(s3, 3)

    # SLIDE 4: Overview of Nonparametric Tests
    s4 = prs.slides.add_slide(blank)
    set_slide_bg(s4, BG_LIGHT)
    add_header(s4, "3. Landscape of Nonparametric Tests", "Selecting the right test by measurement scale and number of groups", "TAXONOMY", SLATE)
    add_table(s4, 0.55, 1.3, 12.2, 4.1,
        ["Data Type", "2 Paired Groups", "k >= 3 Paired Groups", "2 Independent Groups", "k >= 3 Independent Groups"],
        [
            ["Binary / Nominal", "McNemar's Test", "Cochran's Q Test", "Chi-Square / Fisher's Exact", "Chi-Square Test"],
            ["Ordinal / Continuous (Non-normal)", "Wilcoxon Signed-Rank Test\n(or Sign Test)", "Friedman Test", "Mann-Whitney U Test", "Kruskal-Wallis Test"],
            ["Parametric Counterpart", "Paired t-test", "Repeated-Measures ANOVA", "Independent t-test", "One-Way ANOVA"],
        ], font_size=12
    )
    add_card(s4, 0.55, 5.6, 12.2, 1.2, "Focus Today", [
        "We zoom into the two foundational 2-condition paired nonparametric tests: Wilcoxon Signed-Rank (continuous/ordinal) and McNemar's Test (binary).",
    ], NAVY)
    add_footer(s4, 4)

    # SLIDE 5: Wilcoxon Introduction
    s5 = prs.slides.add_slide(blank)
    set_slide_bg(s5, BG_LIGHT)
    add_header(s5, "4. Part A: Wilcoxon Signed-Rank Test", "Definition, purpose, and why it is nonparametric", "WILCOXON", TEAL)
    add_card(s5, 0.55, 1.3, 6.0, 2.7, "Definition & Purpose", [
        "Proposed by Frank Wilcoxon (1945) for comparing two related/paired samples.",
        "Tests whether the population distribution of paired differences D_i = Y_i - X_i is symmetric around zero.",
        "Uses BOTH the sign (+ / -) AND the magnitude (rank of |D_i|) of differences.",
    ], TEAL)
    add_card(s5, 6.8, 1.3, 5.95, 2.7, "Why Is It Nonparametric?", [
        "Replaces raw numerical differences with their ranks (1, 2, ..., n_r).",
        "Null distribution depends only on symmetry and rank order, NOT on a normal distribution.",
        "Outliers have bounded influence because extreme values only receive the highest rank.",
    ], SLATE)
    add_card(s5, 0.55, 4.2, 12.2, 2.55, "When Should It Be Used?", [
        "Paired measurements (Before/After, Left/Right, Matched pairs) on an interval, ratio, or continuous ordinal scale.",
        "Differences are non-normal, skewed, or sample size is too small for the Central Limit Theorem to justify a paired t-test.",
        "Preferred over the Sign Test whenever difference magnitudes are meaningful (higher statistical power).",
    ], NAVY)
    add_footer(s5, 5)

    # SLIDE 6: Wilcoxon Assumptions & Hypotheses
    s6 = prs.slides.add_slide(blank)
    set_slide_bg(s6, BG_LIGHT)
    add_header(s6, "5. Wilcoxon: Assumptions & Hypotheses", "Critical assumptions including symmetry of paired differences", "WILCOXON", TEAL)
    add_card(s6, 0.55, 1.3, 6.0, 5.4, "Key Assumptions & Limitations", [
        "1. Paired Data: Pairs (X_i, Y_i) are randomly and independently sampled from the population.",
        "2. Scale: Differences D_i = Y_i - X_i are at least ordinal (magnitudes can be ordered).",
        "3. Symmetry Assumption: Under H0, the distribution of D_i is symmetric around its median M_d.",
        "Limitation: If D_i is heavily skewed, Wilcoxon tests symmetry rather than purely the median.",
        "Limitation: Many zero differences or heavy ties reduce effective sample size and power.",
    ], TEAL)
    add_card(s6, 6.8, 1.3, 5.95, 2.6, "Null & Alternative Hypotheses", [
        "Two-sided (most common):",
        "  H0: M_d = 0  (distribution of D_i is symmetric about 0)",
        "  H1: M_d != 0 (median difference differs from 0)",
        "One-sided variants: H1: M_d > 0 or H1: M_d < 0.",
    ], NAVY)
    add_card(s6, 6.8, 4.1, 5.95, 2.6, "Conventions in This Project", [
        "Differences defined as d_i = After_i - Before_i.",
        "Zero differences (d_i = 0) are excluded (standard Wilcoxon convention), leaving n_r <= n pairs.",
        "Tied |d_i| values receive average ranks.",
    ], SLATE)
    add_footer(s6, 6)

    # SLIDE 7: Wilcoxon Mathematical Foundation
    s7 = prs.slides.add_slide(blank)
    set_slide_bg(s7, BG_LIGHT)
    add_header(s7, "6. Wilcoxon: Mathematical Foundation", "Test statistics, exact distribution, and tie-corrected normal approximation", "WILCOXON", TEAL)
    add_card(s7, 0.55, 1.25, 5.9, 2.65, "Rank Sums & Test Statistic", [
        "W+ = sum of ranks R_i for all d_i > 0",
        "W- = sum of ranks R_i for all d_i < 0",
        "Identity: W+ + W- = n_r * (n_r + 1) / 2",
        "Two-sided statistic: W = min(W+, W-)",
    ], TEAL)
    add_card(s7, 6.65, 1.25, 6.1, 2.65, "Exact P-Value (Small n_r <= 25)", [
        "Under H0, each of the n_r ranks has sign + or - with prob 1/2.",
        "Total equally likely sign configurations: 2^(n_r).",
        "p_exact = P(|W+ - E[W]| >= |W_obs - E[W]|) via exact DP.",
        "Works accurately even when ties are present.",
    ], NAVY)
    add_card(s7, 0.55, 4.1, 12.2, 2.7, "Normal Approximation (Large Samples) & Tie Correction", [
        "Mean under H0:   mu_W = n_r * (n_r + 1) / 4",
        "Variance with tie correction:   sigma_W^2 = [n_r(n_r + 1)(2n_r + 1) / 24] - sum(t_j^3 - t_j) / 48",
        "  where t_j is the number of observations in the j-th tied group of |d_i|.",
        "Standardized Z-score:   Z = (W - mu_W) / sigma_W   ->   p = 2 * (1 - Phi(|Z|)) = erfc(|Z| / sqrt(2)).",
    ], SLATE)
    add_footer(s7, 7)

    # SLIDE 8: Wilcoxon Algorithm
    s8 = prs.slides.add_slide(blank)
    set_slide_bg(s8, BG_LIGHT)
    add_header(s8, "7. Wilcoxon: Step-by-Step Algorithm", "How to execute the test and handle zeros and ties", "WILCOXON", TEAL)
    steps = [
        ("Step 1: Differences", "Compute d_i = After_i - Before_i for i = 1..n."),
        ("Step 2: Exclude Zeros", "Remove all d_i = 0. Let n_r be the count of remaining non-zero differences."),
        ("Step 3: Rank |d_i|", "Sort |d_i| ascending and assign ranks 1..n_r. Assign average rank to ties."),
        ("Step 4: Sum Ranks", "Compute W+ (for d_i > 0) and W- (for d_i < 0). Set W = min(W+, W-)."),
        ("Step 5: P-Value", "If n_r <= 25, compute exact sign-permutation p-value; else use Z-approximation."),
        ("Step 6: Decision", "Reject H0 if p-value < alpha (0.05); otherwise fail to reject H0."),
    ]
    for idx, (st_title, st_desc) in enumerate(steps):
        col = idx % 2
        row = idx // 2
        add_card(s8, 0.55 + col * 6.2, 1.3 + row * 1.85, 5.95, 1.65, st_title, [st_desc], TEAL if idx % 2 == 0 else SLATE, font_size=13)
    add_footer(s8, 8)

    # SLIDE 9: Wilcoxon Comparison
    s9 = prs.slides.add_slide(blank)
    set_slide_bg(s9, BG_LIGHT)
    add_header(s9, "8. Wilcoxon vs. Other Statistical Tests", "Why Wilcoxon Signed-Rank is uniquely suited for paired non-normal data", "COMPARISON", TEAL)
    add_table(s9, 0.55, 1.25, 12.2, 4.4,
        ["Test", "Design", "Data Scale", "Uses Magnitude?", "Why Not Used Instead of Wilcoxon?"],
        [
            ["Paired t-test", "2 paired", "Interval/Ratio", "Yes (raw)", "Assumes normal differences; sensitive to outliers"],
            ["Sign Test", "2 paired", "Ordinal+", "No (signs only)", "Discards magnitude info -> lower statistical power"],
            ["Mann-Whitney U", "2 independent", "Ordinal+", "Yes (ranks)", "Assumes independent groups; ignores pairing"],
            ["Kruskal-Wallis", "k >= 3 indep.", "Ordinal+", "Yes (ranks)", "For >= 3 independent groups, not 2 paired groups"],
            ["Friedman Test", "k >= 3 paired", "Ordinal+", "Yes (within-block)", "Generalizes to >= 3 conditions; reduces to Sign test for k=2"],
        ], font_size=11
    )
    add_card(s9, 0.55, 5.8, 12.2, 1.05, "Summary", [
        "Wilcoxon Signed-Rank sits in the sweet spot: respects pairing + uses rank magnitudes + avoids normality.",
    ], NAVY)
    add_footer(s9, 9)

    # SLIDES 10-12: Three Wilcoxon Examples
    for i, (case, res, chart) in enumerate(zip(w_cases, w_results, w_charts), start=1):
        s = prs.slides.add_slide(blank)
        set_slide_bg(s, BG_LIGHT)
        badge_txt = "REJECT H0" if res.reject_null else "FAIL TO REJECT"
        badge_col = GREEN_OK if res.reject_null else RED_NO
        add_header(s, f"9.{i} {case.title}", case.research_question, badge_txt, badge_col)

        add_card(s, 0.55, 1.2, 6.2, 2.75, "Problem & Hypotheses", [
            case.description,
            f"H0: {case.h0}",
            f"H1: {case.h1}",
            f"Why Wilcoxon: {case.justification}",
        ], TEAL, font_size=11)

        interp = case.interpretation_significant if res.reject_null else case.interpretation_insignificant
        add_card(s, 0.55, 4.1, 6.2, 2.8, "Step-by-Step Results (alpha = 0.05)", [
            f"n_total = {res.n_total},  zeros excluded = {res.n_zero},  n_r = {res.n_nonzero}",
            f"Tie groups: {res.tie_groups if res.tie_groups else 'None'}",
            f"W+ = {res.w_plus:.1f},   W- = {res.w_minus:.1f},   W = min(W+, W-) = {res.statistic:.1f}",
            f"Exact p = {res.exact_p_value:.6f}   |   Normal Z = {res.z_statistic:.4f} (p = {res.approx_p_value:.6f})",
            f"Decision: {badge_txt}. {interp}",
        ], NAVY, font_size=11)

        s.shapes.add_picture(str(chart), Inches(6.95), Inches(1.25), width=Inches(5.85))
        add_footer(s, 9 + i)

    # SLIDE 13: McNemar Introduction
    s13 = prs.slides.add_slide(blank)
    set_slide_bg(s13, BG_LIGHT)
    add_header(s13, "10. Part B: McNemar's Test", "Definition, purpose, and paired binary data", "MCNEMAR", AMBER)
    add_card(s13, 0.55, 1.3, 6.0, 2.7, "Definition & Purpose", [
        "Introduced by Quinn McNemar (1947) for paired nominal/binary (dichotomous) data.",
        "Tests marginal homogeneity: whether the proportion of 'Positive' outcomes changes between two related measurements.",
        "Applied to 2x2 contingency tables from Before/After or matched-pair designs.",
    ], AMBER)
    add_card(s13, 6.8, 1.3, 5.95, 2.7, "Why Is It Nonparametric?", [
        "Operates on categorical counts (frequencies) rather than continuous parameters.",
        "Makes no distributional assumptions (e.g., normality) about an underlying metric.",
        "Exact inference relies purely on the Binomial(b + c, 0.5) distribution.",
    ], SLATE)
    add_card(s13, 0.55, 4.2, 12.2, 2.55, "When Should It Be Used?", [
        "Two binary outcomes measured on the SAME subjects (e.g., Disease Present/Absent before & after treatment).",
        "Matched case-control studies (1:1 matching) with binary exposure.",
        "Comparing two diagnostic tests or ML classifiers evaluated on the exact same test set.",
    ], NAVY)
    add_footer(s13, 13)

    # SLIDE 14: McNemar Assumptions & Hypotheses
    s14 = prs.slides.add_slide(blank)
    set_slide_bg(s14, BG_LIGHT)
    add_header(s14, "11. McNemar: Assumptions & Hypotheses", "Conditions for validity and marginal homogeneity", "MCNEMAR", AMBER)
    add_card(s14, 0.55, 1.3, 6.0, 5.4, "Assumptions & Limitations", [
        "1. Paired Binary Outcome: Each subject has two dichotomous (0/1) measurements.",
        "2. Mutual Exclusivity: Each pair falls into exactly one cell (a, b, c, or d).",
        "3. Independence Across Pairs: Different subjects/pairs are independent.",
        "4. Sample Size for Chi-Square: Asymptotic chi-square requires enough discordant pairs (commonly b + c >= 25).",
        "Limitation: Ignores concordant pairs (a, d) — cannot measure overall agreement (use Cohen's kappa for agreement).",
    ], AMBER)
    add_card(s14, 6.8, 1.3, 5.95, 2.6, "Null & Alternative Hypotheses", [
        "Let p_b = P(Before=1, After=0) and p_c = P(Before=0, After=1).",
        "H0: P(Before=1) = P(After=1)  <=>  p_b = p_c  (marginal homogeneity)",
        "H1: P(Before=1) != P(After=1) <=>  p_b != p_c (marginal proportions differ)",
    ], NAVY)
    add_card(s14, 6.8, 4.1, 5.95, 2.6, "Why Only Discordant Pairs?", [
        "P(Before=1) - P(After=1) = (p_a + p_b) - (p_a + p_c) = p_b - p_c.",
        "Concordant cells (a and d) cancel out algebraically!",
        "Therefore, only b and c carry information about marginal change.",
    ], TEAL)
    add_footer(s14, 14)

    # SLIDE 15: McNemar Mathematical Foundation
    s15 = prs.slides.add_slide(blank)
    set_slide_bg(s15, BG_LIGHT)
    add_header(s15, "12. McNemar: Mathematical Foundation", "2x2 table, exact binomial, and chi-square approximations", "MCNEMAR", AMBER)
    add_table(s15, 0.55, 1.25, 5.6, 2.35,
        ["Before \\ After", "After = 1 (Pos)", "After = 0 (Neg)"],
        [
            ["Before = 1 (Pos)", "a (Concordant)", "b (Discordant)"],
            ["Before = 0 (Neg)", "c (Discordant)", "d (Concordant)"],
        ], font_size=12
    )
    add_card(s15, 6.35, 1.25, 6.4, 2.35, "Exact Binomial Version (b + c < 25)", [
        "Under H0, conditional on n_disc = b + c:   b ~ Binomial(b + c, 0.5).",
        "p_exact = min(1,  2 * sum_{i=0}^{min(b, c)} C(b+c, i) * 0.5^(b+c)).",
        "Exact, conservative-free, valid for any discordant count > 0.",
    ], AMBER, font_size=12)
    add_card(s15, 0.55, 3.8, 12.2, 3.0, "Large-Sample Chi-Square Approximations (df = 1)", [
        "Uncorrected McNemar statistic:   chi2 = (b - c)^2 / (b + c)   ~   chi2(df=1) under H0.",
        "Edwards' Continuity Correction (1948):   chi2_cc = (max(0, |b - c| - 1))^2 / (b + c).",
        "  Continuity correction adjusts a discrete binomial distribution to a continuous chi-square curve, closely matching the exact binomial p-value.",
        "P-value from chi2(df=1):   p = P(chi2_1 >= stat) = erfc(sqrt(stat / 2)).",
    ], NAVY, font_size=12)
    add_footer(s15, 15)

    # SLIDE 16: McNemar Algorithm
    s16 = prs.slides.add_slide(blank)
    set_slide_bg(s16, BG_LIGHT)
    add_header(s16, "13. McNemar: Algorithm & Edge Cases", "Implementation workflow and handling b + c = 0", "MCNEMAR", AMBER)
    m_steps = [
        ("1. Build 2x2 Table", "Count a (1->1), b (1->0), c (0->1), d (0->0) from paired binary arrays."),
        ("2. Identify Discordant", "Compute n_disc = b + c. If n_disc == 0, return chi2 = 0, p = 1.0 (no change)."),
        ("3. Choose Inference", "If b + c < 25, use Exact Binomial p-value as primary; else use Asymptotic chi2_cc."),
        ("4. Report & Decide", "Compute both exact and asymptotic p-values; reject H0 if primary p < alpha (0.05)."),
    ]
    for idx, (st_t, st_d) in enumerate(m_steps):
        col = idx % 2
        row = idx // 2
        add_card(s16, 0.55 + col * 6.2, 1.3 + row * 2.5, 5.95, 2.2, st_t, [st_d], AMBER if idx % 2 == 0 else SLATE, font_size=13)
    add_footer(s16, 16)

    # SLIDE 17: McNemar Comparison
    s17 = prs.slides.add_slide(blank)
    set_slide_bg(s17, BG_LIGHT)
    add_header(s17, "14. McNemar vs. Other Categorical Tests", "Why ordinary Chi-Square fails on paired data", "COMPARISON", AMBER)
    add_table(s17, 0.55, 1.25, 12.2, 4.1,
        ["Test", "Design", "Null Hypothesis", "Why Different from McNemar?"],
        [
            ["Pearson Chi-Square", "Independent groups", "Independence of rows & cols", "Tests association between 2 independent variables, NOT marginal change in paired data"],
            ["Fisher's Exact Test", "Independent 2x2", "Equal proportions (indep.)", "Assumes independent samples; used for small independent 2x2 tables"],
            ["Cochran's Q Test", "k >= 3 paired binary", "Equal proportions across k", "Generalization of McNemar to 3+ repeated binary conditions"],
            ["Cohen's Kappa", "2 paired raters", "Agreement beyond chance", "Focuses on concordant cells (a, d) for agreement, not marginal shift (b vs c)"],
        ], font_size=11
    )
    add_card(s17, 0.55, 5.55, 12.2, 1.25, "Critical Distinction", [
        "Running an ordinary Chi-Square of Independence on a Before/After table tests whether Before predicts After (almost always true!) — NOT whether the treatment changed the rate!",
    ], RED_NO)
    add_footer(s17, 17)

    # SLIDES 18-20: Three McNemar Examples
    for i, (case, res, chart) in enumerate(zip(m_cases, m_results, m_charts), start=1):
        s = prs.slides.add_slide(blank)
        set_slide_bg(s, BG_LIGHT)
        badge_txt = "REJECT H0" if res.reject_null else "FAIL TO REJECT"
        badge_col = GREEN_OK if res.reject_null else RED_NO
        add_header(s, f"15.{i} {case.title}", case.research_question, badge_txt, badge_col)

        add_card(s, 0.55, 1.2, 6.1, 2.75, "Problem & Hypotheses", [
            case.description,
            f"H0: {case.h0}",
            f"H1: {case.h1}",
            f"Method: {case.justification}",
        ], AMBER, font_size=11)

        interp = case.interpretation_significant if res.reject_null else case.interpretation_insignificant
        add_card(s, 0.55, 4.1, 6.1, 2.8, "Calculations & Decision (alpha = 0.05)", [
            f"a={res.a}, b={res.b}, c={res.c}, d={res.d}   |   Discordant (b+c) = {res.discordant_pairs}",
            f"Chi2 (uncorr) = {res.chi2_uncorrected:.4f} (p = {res.p_value_asymptotic:.6f})",
            f"Chi2 (Edwards CC) = {res.chi2_corrected:.4f} (p = {res.p_value_asymptotic_cc:.6f})",
            f"Exact Binomial p = {res.p_value_exact:.6f}  |  Primary ({res.method_used}): p = {res.p_value:.6f}",
            f"Decision: {badge_txt}. {interp}",
        ], NAVY, font_size=11)

        s.shapes.add_picture(str(chart), Inches(6.8), Inches(1.75), width=Inches(6.0))
        add_footer(s, 17 + i)

    # SLIDE 21: Python Implementation & Demo
    s21 = prs.slides.add_slide(blank)
    set_slide_bg(s21, BG_LIGHT)
    add_header(s21, "16. Python Implementation & Validation", "Modular from-scratch architecture — zero external hypothesis test calls", "CODE & DEMO", NAVY)
    add_card(s21, 0.55, 1.25, 5.9, 3.0, "Project Structure & From-Scratch Math", [
        "src/statistical_utils.py: erf/erfc normal CDF, chi2(df=1) SF, exact binomial PMF, tie-aware ranking.",
        "src/wilcoxon.py: zero exclusion, average ties, exact DP permutation p-value, tie-corrected Z.",
        "src/mcnemar.py: 2x2 builder, exact binomial, uncorrected & Edwards-corrected chi2, b+c=0 guard.",
        "examples/ & tests/: 6 reproducible cases + 14 automated pytest unit tests.",
    ], TEAL, font_size=12)
    add_card(s21, 6.65, 1.25, 6.1, 3.0, "Prohibited Functions Avoided", [
        "NO scipy.stats.wilcoxon()",
        "NO statsmodels.stats.contingency_tables.mcnemar()",
        "NO scipy.stats.binomtest()",
        "Verified via 14/14 passing pytest unit tests against manual hand-calculations.",
    ], AMBER, font_size=12)
    add_table(s21, 0.55, 4.45, 12.2, 2.35,
        ["Example", "Test & Method Used", "Statistic", "P-Value", "Decision (alpha=0.05)"],
        [
            ["Wilcoxon 1: Exam Scores (n=12)", "Wilcoxon (Exact DP)", f"W = {w_results[0].statistic:.1f}", f"{w_results[0].p_value:.6f}", "Reject H0 (Significant)"],
            ["Wilcoxon 2: Blood Pressure (n=15)", "Wilcoxon (Exact DP)", f"W = {w_results[1].statistic:.1f}", f"{w_results[1].p_value:.6f}", "Reject H0 (Significant)"],
            ["Wilcoxon 3: Task Time (n=14)", "Wilcoxon (Exact DP)", f"W = {w_results[2].statistic:.1f}", f"{w_results[2].p_value:.6f}", "Fail to Reject H0"],
            ["McNemar 1: Disease Status (n=40)", "McNemar (Exact Binom.)", f"b={m_results[0].b}, c={m_results[0].c}", f"{m_results[0].p_value:.6f}", "Reject H0 (Significant)"],
            ["McNemar 2: Exam Pass/Fail (n=80)", "McNemar (Chi2 CC)", f"chi2_cc = {m_results[1].chi2_corrected:.2f}", f"{m_results[1].p_value:.6f}", "Reject H0 (Significant)"],
            ["McNemar 3: Marketing (n=120)", "McNemar (Chi2 CC)", f"chi2_cc = {m_results[2].chi2_corrected:.2f}", f"{m_results[2].p_value:.6f}", "Fail to Reject H0"],
        ], font_size=10
    )
    add_footer(s21, 21)

    # SLIDE 22: Conclusion & References
    s22 = prs.slides.add_slide(blank)
    set_slide_bg(s22, BG_LIGHT)
    add_header(s22, "17. Conclusion & Academic References", "Summary of key insights and scholarly sources", "CONCLUSION", NAVY)
    add_card(s22, 0.55, 1.3, 12.2, 2.3, "Key Conclusions", [
        "Paired designs require paired tests: Wilcoxon Signed-Rank (continuous/ordinal differences) and McNemar's Test (binary outcomes).",
        "Exact inference (permutation DP for Wilcoxon; exact binomial for McNemar) is essential for small samples.",
        "Handling ties, zero differences, continuity correction, and edge cases (b+c = 0) ensures mathematical rigor.",
    ], TEAL, font_size=13)
    add_card(s22, 0.55, 3.8, 12.2, 3.0, "Academic References", [
        "1. Wilcoxon, F. (1945). Individual comparisons by ranking methods. Biometrics Bulletin, 1(6), 80-83.",
        "2. McNemar, Q. (1947). Note on the sampling error of the difference between correlated proportions or percentages. Psychometrika, 12(2), 153-157.",
        "3. Edwards, A. L. (1948). Note on the 'correction for continuity' in testing the significance of the difference between correlated proportions. Psychometrika, 13(3), 185-187.",
        "4. Hollander, M., Wolfe, D. A., & Chicken, E. (2014). Nonparametric Statistical Methods (3rd ed.). Wiley.",
        "5. Agresti, A. (2013). Categorical Data Analysis (3rd ed.). Wiley.",
        "6. Conover, W. J. (1999). Practical Nonparametric Statistics (3rd ed.). Wiley.",
    ], NAVY, font_size=12)
    add_footer(s22, 22)

    PPTX_PATH.parent.mkdir(parents=True, exist_ok=True)
    prs.save(str(PPTX_PATH))
    print(f"Saved presentation with {len(prs.slides)} slides to: {PPTX_PATH}")


if __name__ == "__main__":
    build_presentation()
