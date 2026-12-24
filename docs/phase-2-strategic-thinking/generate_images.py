"""
Generates every PNG infographic referenced by the Phase 2 (Strategic
Thinking) week files: Week 4 (Strategy & Competitive Advantage) and
Week 5 (Strategic Execution / OKRs).

Run with:  python generate_images.py
"""

import sys, pathlib
REPO_ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "scripts"))
from viz import *

ASSETS = pathlib.Path(__file__).resolve().parent / "assets"
ASSETS.mkdir(exist_ok=True)


def path(name):
    return str(ASSETS / name)


# ===========================================================================
# WEEK 4 — Strategy and Competitive Advantage
# ===========================================================================

# 1. Rumelt's kernel of good strategy (replaces the kernel flowchart)
pyramid_diagram(
    path("week04-kernel-pyramid.png"),
    title="Rumelt's Kernel of Good Strategy (top to bottom)",
    levels=[
        ("Diagnosis — what is actually going on?", NAVY),
        ("Guiding Policy — the overall approach chosen", TEAL),
        ("Coherent Actions — a mutually reinforcing set of steps", GOLD),
    ],
)

# 2. Vision -> Strategy -> Objectives/OKRs -> Roadmap hierarchy
flow_diagram(
    steps=[
        ("Vision", "Aspirational, long-term\n'why we exist'"),
        ("Strategy", "The specific, coherent bet on\nhow we will win, given a real diagnosis"),
        ("Objectives / OKRs", "Measurable near-term targets\nthat show the strategy is working"),
        ("Roadmap", "The sequenced list of\nproducts/features that execute the strategy"),
    ],
    filename=path("week04-vision-strategy-roadmap.png"),
    title="Strategy Sits Between Vision and Roadmap",
    direction="TD",
    figsize=(7.5, 9.5),
)

# 3. Durable competitive advantage 2x2 matrix with VerifAI's candidate advantages plotted
matrix_2x2(
    path("week04-competitive-advantage-matrix.png"),
    title="Is This a Durable Competitive Advantage?",
    x_label="Ease of replication by a well-funded competitor  (left = hard, right = easy)",
    y_label="Value created for the customer  (bottom = low, top = high)",
    quadrants={
        "tl": ("Durable Moat", "Hard to replicate + high customer value —\ndefend and compound this", GREEN),
        "tr": ("Temporary Lead", "High value but copyable —\nkeep innovating, don't get complacent", GOLD),
        "bl": ("Hidden Gem", "Hard to replicate, but not yet\nvisible/monetized — worth developing", TEAL),
        "br": ("Not Worth Building", "Low value and easy to copy —\ndon't invest further here", CORAL),
    },
    points=[
        (0.18, 0.88, "Proprietary data"),
        (0.28, 0.72, "Switching costs"),
        (0.22, 0.80, "Brand / trust"),
        (0.68, 0.55, "Cost advantage"),
        (0.20, 0.68, "Regulatory moat"),
    ],
)

# 4. Five Forces intensity rating (1-5) for the VerifAI market
bar_chart(
    path("week04-five-forces.png"),
    title="Five Forces Intensity — VerifAI Market (1 = low, 5 = high)",
    categories=[
        "Competitive rivalry",
        "Threat of new entrants",
        "Bargaining power of buyers",
        "Bargaining power of suppliers",
        "Threat of substitutes",
    ],
    series={"Intensity (1-5)": [3, 4, 2, 5, 4]},
    ylabel="Intensity score",
    horizontal=True,
    figsize=(10, 5.2),
)

# 5. 12-month replication test branch diagram
branch_diagram(
    root="Claimed Competitive Advantage",
    branches=[
        ("Yes — replicable within 12 months", "Temporary lead. Valuable,\nbut must keep innovating."),
        ("No — durable", "Defend and compound it."),
    ],
    filename=path("week04-replication-test.png"),
    title="The 12-Month Replication Test",
    branch_colors=[CORAL, GREEN],
    figsize=(9, 5.0),
)

# 6. "NOT strategy" vs "IS strategy" comparison table
table_image(
    path("week04-strategy-vs-not.png"),
    title="This is NOT Strategy vs. This IS Strategy",
    headers=["This is NOT strategy", "This IS strategy"],
    rows=[
        ["\"Our goal is to become the market leader in AI observability.\"",
         "A specific diagnosis of why the market is open, and a coherent plan to exploit\nthat opening that competitors can't easily copy"],
        ["\"We will grow revenue 3x next year.\"",
         "An explanation of exactly where that revenue will come from and why customers\nwill choose you over the alternative"],
        ["A list of 15 initiatives the roadmap team wants to ship",
         "A deliberate choice to focus resources on the 2-3 things that matter most,\nexplicitly not doing others"],
        ["\"Be the best AI company in Europe.\"",
         "A specific, falsifiable bet about what capability or position will make you win"],
    ],
    col_widths=[0.48, 0.52],
    figsize=(13, 5.2),
)


# ===========================================================================
# WEEK 5 — Strategic Execution / OKRs
# ===========================================================================

# 1. Strategy -> Objectives -> Key Results -> Initiatives
flow_diagram(
    steps=[
        ("Strategy", "(Week 4 — the diagnosed,\ncoherent bet)"),
        ("Objectives", "Qualitative, inspiring,\ntime-bound"),
        ("Key Results", "Quantitative, measurable,\nverifiable"),
        ("Initiatives", "The actual projects/work\nthat moves the Key Results"),
    ],
    filename=path("week05-strategy-to-okrs-flow.png"),
    title="From Strategy to Executable OKRs",
    direction="TD",
    figsize=(7.5, 9.5),
)

# 2. VerifAI's three annual objectives
branch_diagram(
    root="VerifAI Annual OKRs",
    branches=[
        ("Obj 1: Product-Market Fit", "3 KRs — design partners,\nNPS, net revenue retention"),
        ("Obj 2: Reliable Platform", "3 KRs — uptime, latency,\nSOC 2 audit"),
        ("Obj 3: Repeatable Acquisition", "3 KRs — CAC payback,\nqualified leads, sales playbook"),
    ],
    filename=path("week05-annual-okrs-branches.png"),
    title="VerifAI's Three Annual Objectives",
    branch_colors=[NAVY, TEAL, GOLD],
    figsize=(12, 5.2),
)

# 3. Objective dependency chain (replaces the dependency-map flowchart)
flow_diagram(
    steps=[
        ("Obj 2: Reliable Platform", "Uptime, latency, SOC 2 —\na prerequisite for enterprise trust"),
        ("Obj 1: Product-Market Fit", "Blocked without platform trust;\nfeeds Obj 3 via reference customers"),
        ("Obj 3: Repeatable Acquisition", "Needs reference customers\nfrom Obj 1 design partners"),
    ],
    filename=path("week05-objective-dependency-chain.png"),
    title="Objective Dependency Chain — a Shared Engineering Team Creates a Real Conflict",
    direction="LR",
    figsize=(13, 4.2),
)

# 4. Prioritization matrix totals (real worked numbers), sorted, top 2 / bottom 1 highlighted
projects = [
    ("SOC 2 Type I certification", 21),
    ("Policy-violation detection engine", 22),
    ("Self-serve signup flow", 16),
    ("Latency optimization (8s to 2s)", 21),
    ("Generic LLM-as-judge integration", 17),
    ("Design-partner audit export feature", 25),
    ("Multi-language support", 13),
    ("Outbound sales playbook docs", 25),
    ("New market expansion (non-regulated)", 11),
    ("Reduce cloud infra cost", 20),
]
projects_sorted = sorted(projects, key=lambda p: p[1], reverse=True)
labels = [p[0] for p in projects_sorted]
scores = [p[1] for p in projects_sorted]
colors = []
top_cutoff = sorted(scores, reverse=True)[1]  # score of the 2nd-highest project
bottom_cutoff = min(scores)
for s in scores:
    if s >= top_cutoff:
        colors.append(GREEN)
    elif s <= bottom_cutoff:
        colors.append(CORAL)
    else:
        colors.append(SLATE)

fig, ax = plt.subplots(figsize=(10.5, 6.2))
y = np.arange(len(labels))
bars = ax.barh(y, scores, color=colors, height=0.62, zorder=3, edgecolor=WHITE, linewidth=1.2)
for b, s in zip(bars, scores):
    ax.text(b.get_width() + 0.4, b.get_y() + b.get_height() / 2, f"{s}", va="center",
            fontsize=10.5, fontweight="bold", color=INK)
ax.set_yticks(y)
ax.set_yticklabels(labels, fontsize=10.5)
ax.invert_yaxis()
ax.set_xlabel("Total prioritization score (Impact + Value + Cost + Time + Risk + Alignment)",
              fontsize=10.5, color=SLATE)
ax.xaxis.grid(True, color=LIGHT_BG, linewidth=1.4, zorder=0)
ax.set_axisbelow(True)
ax.spines[["top", "right"]].set_visible(False)
legend_handles = [
    mpatches.Patch(color=GREEN, label="Fund these (top 2)"),
    mpatches.Patch(color=SLATE, label="Middle of the pack"),
    mpatches.Patch(color=CORAL, label="Defer this (lowest score)"),
]
ax.legend(handles=legend_handles, frameon=False, fontsize=9.5, loc="lower right")
ax.set_title("10-Project Prioritization Matrix — Total Scores (Sorted)",
              fontsize=15, fontweight="bold", color=NAVY, pad=14)
fig.tight_layout(pad=1.2)
fig.savefig(path("week05-prioritization-scores.png"), dpi=200, bbox_inches="tight", facecolor=WHITE)
plt.close(fig)
print(f"wrote {path('week05-prioritization-scores.png')}")

# 5. Leading vs. lagging indicators, illustrative 12-week quarter
line_chart(
    path("week05-leading-lagging-indicators.png"),
    title="Leading vs. Lagging Indicators — a 12-Week Quarter",
    x_values=list(range(1, 13)),
    series={
        "Qualified leads/week (leading)": [8, 9, 10, 12, 11, 14, 16, 15, 18, 20, 22, 24],
        "Cumulative quarter ARR, \u20ack (lagging, confirmed late)": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 32],
    },
    ylabel="Leads/week   /   \u20ack ARR",
    xlabel="Week of the quarter",
    annotate_last=True,
)

# 6. OKR review cadence hierarchy
pyramid_diagram(
    path("week05-cadence-pyramid.png"),
    title="The OKR Review Cadence (top to bottom)",
    levels=[
        ("Weekly — tactical check-ins on leading indicators", NAVY),
        ("Monthly — operational review of Key Result progress", TEAL),
        ("Quarterly — OKR grading and re-planning", GOLD),
        ("Annual — strategy refresh and objective reset", CORAL),
    ],
)

# 7. Task disguised as a KR vs. true outcome-based KR
table_image(
    path("week05-task-vs-outcome-kr.png"),
    title="Task Disguised as a Key Result vs. True Outcome-Based Key Result",
    headers=["Task disguised as a Key Result", "True outcome-based Key Result"],
    rows=[
        ["Ship the new onboarding flow", "Increase self-serve signup-to-active-customer conversion from 12% to 20%"],
        ["Launch enterprise pricing tier", "Close 5 enterprise contracts at the new pricing tier"],
        ["Hire 3 sales reps", "Generate \u20ac150,000 in net-new ARR from outbound sales"],
    ],
    col_widths=[0.42, 0.58],
    figsize=(13, 4.0),
)

# ===========================================================================
# README hero image
# ===========================================================================

flow_diagram(
    steps=[
        ("Week 4", "Diagnose the market and\narticulate a real strategy"),
        ("Week 5", "Translate that strategy into\nOKRs, priorities, and a cadence"),
    ],
    filename=path("phase2-hero-week04-week05.png"),
    title="Phase 2 — From Strategy to Execution",
    direction="LR",
    figsize=(9, 3.6),
)

print("\nAll images generated successfully.")
