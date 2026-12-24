"""
Generates all branded PNG infographics referenced by the Phase 4
(Business Development and Entrepreneurship) week files:
  - week-08-customer-discovery.md
  - week-09-gtm-pricing.md
  - README.md (hero image)

Run with: python generate_images.py
"""

import sys, pathlib
REPO_ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "scripts"))
from viz import *
ASSETS = pathlib.Path(__file__).resolve().parent / "assets"
ASSETS.mkdir(exist_ok=True)


# ===========================================================================
# README hero image
# ===========================================================================

flow_diagram(
    steps=[
        ("Week 8", "Customer discovery:\nsegment the market, find the\nreal problem, meet the ICP"),
        ("Week 9", "GTM & pricing:\nposition the product, price\nthe tiers, launch in 90 days"),
    ],
    filename=str(ASSETS / "phase4-hero-week08-week09.png"),
    title="Phase 4: Business Development and Entrepreneurship",
    direction="LR",
    colors=[TEAL, GOLD],
)


# ===========================================================================
# WEEK 8 — Customer Discovery and Market Validation
# ===========================================================================

# 1. Segmentation branch diagram (replaces mermaid flowchart)
branch_diagram(
    root="Total addressable market:\nany company using AI agents",
    branches=[
        ("Enterprise engineering\nteams", None),
        ("AI startups", None),
        ("Companies deploying internal\nAI agents / regulated industries",
         "\u2190 Chosen ICP"),
    ],
    branch_colors=[TEAL, SLATE, GOLD],
    filename=str(ASSETS / "week08-segmentation-branch.png"),
    title="Three Candidate Customer Segments for VerifAI",
)

# 2. Mom Test three rules pyramid
pyramid_diagram(
    filename=str(ASSETS / "week08-mom-test-pyramid.png"),
    title="The Mom Test — Three Rules (top = most important)",
    levels=[
        ("Talk about their life, not your idea", NAVY),
        ("Ask about specifics in the past, not opinions about the future", TEAL),
        ("Talk less, listen more", GOLD),
    ],
)

# 3. Bad vs good question table
table_image(
    filename=str(ASSETS / "week08-bad-vs-good-questions.png"),
    title="Bad Question (Leading / Hypothetical) vs. Good Question (Mom Test Compliant)",
    headers=["Bad question", "Good question"],
    rows=[
        ["Would you pay for a tool that evaluates your AI agents?",
         "How do you currently evaluate your AI agents today?"],
        ["Do you think agent evaluation is an important problem?",
         "Tell me about the last time an AI agent in production did something wrong. What happened next?"],
        ["Would it help if we showed you a compliance dashboard?",
         "Walk me through what happens when your compliance team needs to review an AI decision \u2014 who's involved, and how long does it take?"],
        ["Is \u20ac2,000/month a reasonable price for this?",
         "What's currently budgeted for AI governance/compliance tooling, and who approved that budget?"],
    ],
    col_widths=[0.5, 0.5],
    font_size=10,
)

# 4. Real vs assumed problem decision tree
branch_diagram(
    root="Is the person already spending\ntime/money/workarounds on\nthis today?",
    branches=[
        ("Yes, concretely \u2192\nLikely a REAL problem", None),
        ("No / vague / hypothetical \u2192\nLikely an ASSUMED problem", None),
    ],
    branch_colors=[GREEN, CORAL],
    filename=str(ASSETS / "week08-real-vs-assumed-problem.png"),
    title="Real Problem vs. Assumed Problem",
)

# 5. Full three-segment comparison table
table_image(
    filename=str(ASSETS / "week08-segment-comparison-table.png"),
    title="VerifAI — Three Candidate Customer Segments, Compared",
    headers=["Segment", "Company size", "Industry", "AI adoption level",
             "Budget owner", "Decision-makers"],
    rows=[
        ["Enterprise engineering teams", "1,000+ employees",
         "Cross-industry (tech-forward enterprises)",
         "High \u2014 multiple AI products in production",
         "VP Engineering", "VP Engineering, sometimes CTO"],
        ["AI startups", "10\u2013200 employees", "AI-native product companies",
         "Very high \u2014 AI is the core product",
         "Founder/CTO", "Founder/CTO (fast decisions, low budget)"],
        ["Companies deploying internal AI agents (regulated)",
         "500\u201310,000+ employees",
         "Financial services, healthcare, legal, insurance",
         "Medium, growing fast under pressure to \"adopt AI\"",
         "Head of Risk/Compliance, jointly with Engineering",
         "CTO, Chief Risk Officer, sometimes CISO \u2014 often a committee"],
    ],
    col_widths=[0.20, 0.13, 0.19, 0.19, 0.15, 0.14],
    highlight_rows=[2],
    font_size=9.3,
)

# 6. Interview script structure (new flow diagram, TD, simplified 3-stage)
flow_diagram(
    steps=[
        ("Opening", "Build rapport, no pitch:\n\"I'm trying to understand\nhow teams like yours work today\""),
        ("Core discovery", "8 questions grouped as: current\nprocess, specific incident, time/cost,\ntools, expensive step, past payment,\nbuying committee, cost of inaction"),
        ("Closing", "Referral ask only if real\nsignal emerged \u2014\n\"Who else should I talk to?\""),
    ],
    filename=str(ASSETS / "week08-interview-script-flow.png"),
    title="VerifAI Customer Interview Script — Structure",
    direction="TD",
    colors=[TEAL, NAVY, GOLD],
)

print("\nWeek 8 images done.")

# ===========================================================================
# WEEK 9 — Product Strategy, Pricing and Go-to-Market
# ===========================================================================

# 1. Dunford's 5-component positioning method
flow_diagram(
    steps=[
        ("1. Competitive\nAlternatives", "Manual spot-checks, in-house\nscripts, generic LLM-observability\ntools"),
        ("2. Unique\nAttributes", "Purpose-built compliance eval\nprimitives, audit-ready evidence\ntrails"),
        ("3. Value", "Faster audits, less undetected\nfailure risk, freed engineering\ntime"),
        ("4. Target\nMarket", "Risk/compliance & engineering\nleaders at regulated enterprises"),
        ("5. Market\nCategory", "\"AI agent compliance and\naudit assurance\" (not\n\"observability\")"),
    ],
    filename=str(ASSETS / "week09-positioning-flow.png"),
    title="April Dunford's 5-Component Positioning Method — VerifAI Example",
    direction="TD",
    colors=[NAVY, TEAL, GREEN, SLATE, GOLD],
)

# 1b. Enterprise sales cycle (replaces mermaid flowchart LR)
flow_diagram(
    steps=[
        ("Prospecting /\nQualification", None),
        ("Discovery", "Mom-Test-style,\nWeek 8 skills"),
        ("Evaluation /\nPilot", "Technical proof,\nsecurity review"),
        ("Negotiation", "Procurement, legal,\npricing"),
        ("Close", None),
        ("Onboarding", None),
        ("Renewal /\nExpansion", None),
    ],
    filename=str(ASSETS / "week09-sales-cycle-flow.png"),
    title="The Enterprise Sales Cycle (Simplified)",
    direction="LR",
    colors=[SLATE, TEAL, TEAL, SLATE, GOLD, NAVY, GREEN],
)

# 2. Three-tier pricing table
table_image(
    filename=str(ASSETS / "week09-pricing-tiers-table.png"),
    title="VerifAI — Three-Tier Pricing Design",
    headers=["Plan", "Target customer", "Pricing concept", "Indicative structure"],
    rows=[
        ["Starter", "Small AI teams (Segment 2)", "Monthly subscription",
         "\u20ac500/month flat, up to 10,000 evaluations/month included"],
        ["Business", "Growing companies (Segment 1)", "Subscription + usage",
         "\u20ac2,000/month base + \u20ac0.05 per evaluation beyond 50,000/month"],
        ["Enterprise", "Large regulated organizations (ICP)", "Annual contract",
         "From \u20ac60,000/year, scoped by data volume, compliance modules, SLA"],
    ],
    col_widths=[0.12, 0.26, 0.20, 0.42],
    highlight_rows=[2],
    font_size=10.2,
)

# 3. Grouped bar chart: unit economics across tiers
bar_chart(
    filename=str(ASSETS / "week09-unit-economics-bar.png"),
    title="Unit Economics by Pricing Tier",
    categories=["Starter", "Business", "Enterprise"],
    series={
        "Avg Monthly Revenue": [500, 3500, 6000],
        "Cost to Serve": [120, 700, 1000],
    },
    ylabel="Per customer, per month",
    currency="\u20ac",
)

# 4. Horizontal bar chart: CAC payback by tier
bar_chart(
    filename=str(ASSETS / "week09-cac-payback-bar.png"),
    title="CAC Payback Period by Pricing Tier",
    categories=["Starter", "Business", "Enterprise"],
    series={"": [2.1, 1.8, 5.2]},
    ylabel="Months to recover CAC",
    horizontal=True,
    value_fmt="{:.1f}mo",
)

# 5. PLG vs SLG fit matrix
matrix_2x2(
    filename=str(ASSETS / "week09-plg-vs-slg-matrix.png"),
    title="PLG vs SLG Fit",
    x_label="Price point (low \u2192 high)",
    y_label="Buying complexity (number of stakeholders)",
    quadrants={
        "tl": ("SLG can still win here",
               "Low price but many stakeholders \u2014 rare; usually signals mis-set price", SLATE),
        "tr": ("SLG-appropriate",
               "High price, committee-based buying \u2014 human sales & trust-building decide outcomes", NAVY),
        "bl": ("PLG-appropriate",
               "Low price, single buyer/user \u2014 self-serve, fast time-to-value wins", TEAL),
        "br": ("PLG with sales assist",
               "High price but few stakeholders \u2014 product-qualified leads + light-touch sales", GOLD),
    },
    points=[
        (0.18, 0.15, "Starter"),
        (0.85, 0.88, "Enterprise"),
    ],
)

# 6. 90-day launch plan timeline (replaces mermaid gantt)
timeline_chart(
    filename=str(ASSETS / "week09-90day-launch-timeline.png"),
    title="VerifAI 90-Day Launch Plan",
    phases=[
        ("Finalize pricing & positioning", 0, 2, NAVY),
        ("Build design-partner pilot program", 2, 2, TEAL),
        ("Run paid pilots", 4, 4, GOLD),
        ("Develop case studies", 4, 3, SLATE),
        ("Public launch", 8, 1, CORAL),
        ("Outbound enterprise sales motion", 9, 3, GREEN),
        ("First Monthly Business Review", 12, 1, AMBER),
    ],
)

print("\nWeek 9 images done.")
print("\nAll images generated successfully.")
