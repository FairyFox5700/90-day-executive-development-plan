"""
Generates all branded PNG infographics used by the Phase 5 (Executive
Communication) lesson files — Week 10 (executive writing/presentations) and
Week 11 (stakeholder management/negotiation) — replacing the previous Mermaid
code fences with real, rendered matplotlib images.

Run with:  python generate_images.py
"""

import sys, pathlib
REPO_ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "scripts"))
from viz import *
ASSETS = pathlib.Path(__file__).resolve().parent / "assets"
ASSETS.mkdir(exist_ok=True)


def p(name):
    return str(ASSETS / name)


# ===========================================================================
# WEEK 10 — Executive writing and presentations
# ===========================================================================

# 1. Bottom-up (engineering-style) communication flow
flow_diagram(
    steps=["Context", "Data", "Analysis", "Conclusion\n(at the very end)"],
    filename=p("week10-bottomup-flow.png"),
    title="Engineering-style communication (bottom-up)",
    direction="LR",
    colors=[SLATE, SLATE, SLATE, CORAL],
    subtitle="The conclusion arrives last — risky for a time-poor executive audience",
)

# 2. Top-down (executive-style) communication flow
flow_diagram(
    steps=["Conclusion /\nRecommendation\n(stated first)",
           "Key supporting\narguments (2-4)",
           "Supporting data,\navailable on request"],
    filename=p("week10-topdown-flow.png"),
    title="Executive-style communication (top-down)",
    direction="LR",
    colors=[GOLD, TEAL, TEAL],
    subtitle="Lead with the answer, then justify it — respects limited executive attention",
)

# 3. Pyramid Principle worked example — branch diagram (root + 3 supporting args)
branch_diagram(
    root="Invest \u20ac200,000 in Q1 to build the AI evaluation platform",
    branches=[
        ("Strategic fit", "Enables core regulated-industry bet; no substitute revenue path"),
        ("Strong ROI", "\u20ac150k/yr new ARR clears Week 3 capital allocation bar"),
        ("Manageable risk", "Execution risk only — within our control, unlike demand risk"),
    ],
    filename=p("week10-pyramid-principle.png"),
    title="The Pyramid Principle — VerifAI investment recommendation",
    branch_colors=[TEAL, GOLD, CORAL],
)

# 4. Technical-to-business translation table
table_image(
    filename=p("week10-translation-table.png"),
    title="Assignment B — Technical-to-Business Translation",
    headers=["Technical concept", "Business explanation"],
    rows=[
        ["Caching", "Reduces infrastructure costs and improves response time"],
        ["Horizontal scaling", "Supports more customers without sacrificing reliability"],
        ["Agent evaluation", "Reduces the risk of deploying unreliable AI systems"],
        ["RAG", "Helps employees retrieve relevant enterprise information"],
        ["Observability", "Reduces time spent diagnosing production problems"],
    ],
    col_widths=[0.32, 0.68],
)

# 5. Five-slide executive presentation structure
flow_diagram(
    steps=[
        ("Slide 1\nProblem &\nOpportunity", "Why this matters, in business terms"),
        ("Slide 2\nBusiness\nImpact", "Quantify what's at stake"),
        ("Slide 3\nProposed\nSolution", "What you recommend, non-technically"),
        ("Slide 4\nInvestment &\nRisks", "Cost, timeline, top risks"),
        ("Slide 5\nRecommendation", "The direct ask"),
    ],
    filename=p("week10-five-slide-structure.png"),
    title="Assignment C — The Five-Slide Executive Presentation",
    direction="TD",
    colors=[TEAL, TEAL, TEAL, TEAL, GOLD],
)

# 6. Self-evaluation rubric table
table_image(
    filename=p("week10-self-evaluation-rubric.png"),
    title="Assignment D — Recorded Presentation Self-Evaluation Rubric",
    headers=["Dimension", "Self-evaluation question"],
    rows=[
        ["Clarity", "Could someone unfamiliar with the project follow the argument on a single listen?"],
        ["Structure", "Did you lead with the conclusion/recommendation, pyramid-style?"],
        ["Confidence", "Did you state the recommendation directly, without excessive hedging?"],
        ["Conciseness", "Did you stay within 5 minutes, cutting anything not load-bearing?"],
        ["Business relevance", "Did you consistently translate technical details into business outcomes?"],
    ],
    col_widths=[0.28, 0.72],
)

# 7. Curse of knowledge — branch diagram
branch_diagram(
    root="What the expert knows",
    branches=[
        ("Over-explained:\nmechanism / implementation detail", "Corrective: cut it, or move to an appendix slide"),
        ("Under-explained:\nthe 'so what' business consequence", "Corrective: state the consequence first, explicitly"),
    ],
    filename=p("week10-curse-of-knowledge.png"),
    title="The Curse of Knowledge (Made to Stick)",
    branch_colors=[CORAL, TEAL],
)

print("Week 10 images complete.")

# ===========================================================================
# WEEK 11 — Stakeholder management and negotiation
# ===========================================================================

# 1. Power/Interest grid with real stakeholders plotted
matrix_2x2(
    filename=p("week11-power-interest-grid.png"),
    title="Power / Interest Grid — VerifAI \u20ac300,000 AI Platform Investment",
    x_label="Interest",
    y_label="Power",
    quadrants={
        "tl": ("Keep Informed", "Low power, high interest — potential allies", TEAL),
        "tr": ("Manage Closely", "High power, high interest — primary decision-influencers", NAVY),
        "bl": ("Monitor", "Low power, low interest — minimal engagement", SLATE),
        "br": ("Keep Satisfied", "High power, low interest — concise, infrequent updates", GOLD),
    },
    points=[
        (0.8, 0.85, "CEO"),
        (0.85, 0.9, "CFO"),
        (0.75, 0.8, "CTO"),
        (0.45, 0.6, "CISO"),
        (0.75, 0.5, "Product Director"),
    ],
)

# 2. Four principles of principled negotiation
flow_diagram(
    steps=[
        "Separate people\nfrom problem",
        "Focus on interests,\nnot positions",
        "Invent options for\nmutual gain",
        "Insist on\nobjective criteria",
    ],
    filename=p("week11-principled-negotiation.png"),
    title="The Four Principles of Principled Negotiation (Getting to Yes)",
    direction="TD",
    colors=[NAVY, TEAL, TEAL, GOLD],
)

# 3. Position vs interest table (CFO example)
table_image(
    filename=p("week11-position-vs-interest.png"),
    title="Position vs. Interest — The CFO Example",
    headers=["", "Position", "Interest"],
    rows=[
        ["CFO example",
         "\"I won't approve more than \u20ac200,000.\"",
         "Protecting 18 months of cash runway and demonstrating capital discipline to the board."],
    ],
    col_widths=[0.16, 0.38, 0.46],
    font_size=10,
)

# 4. Objection-handling framework
flow_diagram(
    steps=["Objection\nraised", "Acknowledge", "Evidence", "Reframe", "Propose\nnext step"],
    filename=p("week11-objection-handling.png"),
    title="Structured Objection-Handling Framework",
    direction="LR",
    colors=[CORAL, SLATE, SLATE, TEAL, GOLD],
)

# 5. Sources of influence without formal authority
table_image(
    filename=p("week11-influence-sources.png"),
    title="Sources of Influence Without Formal Authority",
    headers=["Source of influence", "How to build it"],
    rows=[
        ["Expertise credibility", "Demonstrate sound judgment on smaller decisions before asking for trust on a bigger one"],
        ["Relationship capital", "Understand colleagues' real priorities and concerns before you need something from them"],
        ["Reciprocity", "Help others with their priorities first, without an immediate ask attached"],
        ["Evidence & preparation", "Show up with objective criteria and data that make your position hard to dismiss"],
        ["Coalition-building", "Identify low-power, high-interest allies who advocate internally when you're not in the room"],
    ],
    col_widths=[0.32, 0.68],
)

# 6. Negotiation outcome quality — illustrative bar chart
bar_chart(
    filename=p("week11-negotiation-outcome-quality.png"),
    title="Illustrative Outcome Quality — Positional vs. Interest-Based Negotiation",
    categories=["Proposer satisfaction", "CFO satisfaction"],
    series={
        "Positional negotiation": [40, 35],
        "Interest-based negotiation": [80, 85],
    },
    ylabel="Illustrative satisfaction (%)",
)

print("Week 11 images complete.")

# ===========================================================================
# README hero image — Week 10 -> Week 11
# ===========================================================================

flow_diagram(
    steps=[
        ("Week 10\nExecutive Writing &\nPresentations", "Structure a compelling, top-down recommendation"),
        ("Week 11\nStakeholder Management\n& Negotiation", "Defend and adapt it under real stakeholder pressure"),
    ],
    filename=p("phase5-hero-week10-week11.png"),
    title="Phase 5 — Executive Communication",
    direction="LR",
    colors=[TEAL, GOLD],
)

print("README hero image complete.")
print("All images generated in:", ASSETS)
