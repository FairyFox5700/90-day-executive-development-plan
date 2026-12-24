"""
Generates all branded PNG infographics used in Week 12 (the capstone week
of Phase 6 — Executive Decision-Making). Run this script to (re)build every
image referenced by README.md and week-12-decision-making-crisis.md.
"""

import sys, pathlib
REPO_ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "scripts"))
from viz import *
ASSETS = pathlib.Path(__file__).resolve().parent / "assets"
ASSETS.mkdir(exist_ok=True)


# ---------------------------------------------------------------------------
# 0. README hero image — the week's core framework in one glance
# ---------------------------------------------------------------------------
flow_diagram(
    steps=["Expected Value", "+ Risk Assessment", "+ Reversibility", "= Better Decisions"],
    filename=str(ASSETS / "week12-framework-hero.png"),
    title="Week 12 Core Framework",
    direction="LR",
    colors=[TEAL, SLATE, SLATE, GOLD],
)


# ---------------------------------------------------------------------------
# 1. Reversible vs. irreversible decisions — one-way door / two-way door
# ---------------------------------------------------------------------------
branch_diagram(
    root="New decision arises: can it be reversed later\nat acceptable cost?",
    branches=[
        ("YES — Two-Way Door",
         "Decide fast. Delegate. ~70% information is enough. Bias toward action."),
        ("NO — One-Way Door",
         "Decide slowly. Seek more information. Involve more stakeholders. Full risk assessment."),
    ],
    filename=str(ASSETS / "week12-decision-door-branch.png"),
    title="Reversible vs. Irreversible Decisions",
    branch_colors=[TEAL, CORAL],
)


# ---------------------------------------------------------------------------
# 2. Expected value worked example — enterprise deal waterfall
# ---------------------------------------------------------------------------
waterfall_chart(
    filename=str(ASSETS / "week12-ev-waterfall.png"),
    title="Expected Value: Enterprise Deal Decision",
    labels=["Win (30%)", "Lose, learn (50%)", "Lose, damage\nrelationship (20%)", "=Expected Value"],
    values=[21600, 2500, -2000, 22100],
    currency="€",
)


# ---------------------------------------------------------------------------
# 3. Risk assessment matrix (likelihood x impact) with worked examples
# ---------------------------------------------------------------------------
matrix_2x2(
    filename=str(ASSETS / "week12-risk-matrix.png"),
    title="Risk Assessment Matrix",
    x_label="Likelihood",
    y_label="Impact",
    quadrants={
        "bl": ("ACCEPT", "Low likelihood, low impact — not worth management attention", SLATE),
        "tl": ("MITIGATE / INSURE", "Low likelihood, high impact — build safeguards sized to severity", AMBER),
        "br": ("MONITOR", "High likelihood, low impact — triage normally", TEAL),
        "tr": ("AVOID / ACT NOW", "High likelihood, high impact — actively mitigate immediately", RED),
    },
    points=[
        (0.8, 0.75, "Foundation-model\nAPI deprecation"),
        (0.2, 0.9, "Major data breach"),
        (0.75, 0.2, "Minor UI bugs"),
        (0.25, 0.15, "Competitor minor\nfeature"),
    ],
)


# ---------------------------------------------------------------------------
# 4. Scenario planning — illustrative Q1 capital allocation ARR impact
# ---------------------------------------------------------------------------
bar_chart(
    filename=str(ASSETS / "week12-scenario-bar.png"),
    title="Scenario Planning: Illustrative Q1 ARR Impact (Illustrative figures)",
    categories=["Projected ARR impact (€k)"],
    series={
        "Downside case": [100],
        "Base case": [300],
        "Upside case": [500],
    },
    ylabel="Projected ARR impact (€ thousands, illustrative)",
    currency="€",
    value_fmt="{:.0f}k",
)


# ---------------------------------------------------------------------------
# 5. Crisis management — 6-phase structured response framework
# ---------------------------------------------------------------------------
flow_diagram(
    steps=[
        "1. Immediate Response",
        "2. Responsibility Allocation",
        "3. Customer Communication",
        "4. Financial Impact Assessment",
        "5. Recovery Strategy",
        "6. Long-Term Prevention Plan",
    ],
    filename=str(ASSETS / "week12-crisis-flow.png"),
    title="Structured Crisis Response Framework",
    direction="TD",
    colors=[NAVY, SLATE, TEAL, GOLD, CORAL, GREEN],
)


# ---------------------------------------------------------------------------
# 6. "Resulting" bias — decision quality vs. outcome quality matrix
# ---------------------------------------------------------------------------
matrix_2x2(
    filename=str(ASSETS / "week12-resulting-matrix.png"),
    title="Evaluating Decisions Independently of Outcomes",
    x_label="Decision Quality (low to high)",
    y_label="Outcome Quality (low to high)",
    quadrants={
        "tl": ("\"RESULTING\" TRAP", "Low decision quality, good outcome — got lucky; don't reinforce this process", CORAL),
        "tr": ("DESERVED SUCCESS", "High decision quality, good outcome — reinforce the process", GREEN),
        "bl": ("DESERVED FAILURE", "Low decision quality, bad outcome — the process needs to change", RED),
        "br": ("BAD LUCK", "High decision quality, bad outcome — good process, don't abandon it", AMBER),
    },
)


# ---------------------------------------------------------------------------
# 7. Speed calibration — time & stakeholders for two-way vs. one-way doors
# ---------------------------------------------------------------------------
bar_chart(
    filename=str(ASSETS / "week12-door-speed-bar.png"),
    title="Calibrating Decision Speed (Illustrative figures)",
    categories=["Time gathering info (hours)", "Stakeholders consulted (#)"],
    series={
        "Two-Way Door": [2, 1],
        "One-Way Door": [20, 5],
    },
    ylabel="Illustrative relative units",
    value_fmt="{:.0f}",
)


# ---------------------------------------------------------------------------
# 8. Self-evaluation framework — reference table (decision x outcome)
# ---------------------------------------------------------------------------
table_image(
    filename=str(ASSETS / "week12-resulting-table.png"),
    title="Self-Evaluation Framework: Decision Quality x Outcome Quality",
    headers=["", "Good outcome", "Bad outcome"],
    rows=[
        ["Good decision", "Deserved success — reinforce the process", "Bad luck — process was sound, don't abandon it"],
        ["Bad decision", "\"Resulting\" trap — got lucky, don't reinforce this", "Deserved failure — the process needs to change"],
    ],
    col_widths=[0.22, 0.39, 0.39],
    highlight_rows=[1],
)


# ---------------------------------------------------------------------------
# 9. Pre-mortem analysis — practical technique flow
# ---------------------------------------------------------------------------
flow_diagram(
    steps=[
        ("1. Imagine failure", "It's one year from now. The decision has failed."),
        ("2. Write the story", "Describe, in detail, how and why it failed."),
        ("3. List every cause", "Brainstorm independently — no idea too small."),
        ("4. Work backward", "Identify which causes are most likely and preventable now."),
        ("5. Act now", "Build mitigations into the decision before committing."),
    ],
    filename=str(ASSETS / "week12-premortem-flow.png"),
    title="Pre-Mortem Analysis: A Practical Technique",
    direction="TD",
    colors=[NAVY, SLATE, SLATE, TEAL, GOLD],
)

print("\nAll Week 12 images generated successfully.")
