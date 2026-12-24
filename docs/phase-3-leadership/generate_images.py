"""
Image generation script for Phase 3 — Leadership and Organizational
Management (Week 6: Leadership & Delegation, Week 7: Operating Model).

Run with:  python generate_images.py
Outputs all PNGs into ./assets/ using the shared branded viz toolkit at
repo_root/scripts/viz.py.
"""

import sys, pathlib
REPO_ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "scripts"))
from viz import *
ASSETS = pathlib.Path(__file__).resolve().parent / "assets"
ASSETS.mkdir(exist_ok=True)


# ===========================================================================
# README HERO IMAGE
# ===========================================================================

flow_diagram(
    filename=str(ASSETS / "phase3-hero-week06-week07.png"),
    title="Phase 3 — Leadership and Organizational Management",
    direction="LR",
    steps=[
        ("Week 6\nLeadership & Delegation",
         "Build the team structure,\ndecision rights, and\nfeedback practices"),
        ("Week 7\nOperating Model",
         "Build the recurring cadences\nthat keep the org running\nwithout you"),
    ],
    colors=[NAVY, TEAL],
)

# ===========================================================================
# WEEK 6 — Leadership and Team Management
# ===========================================================================

# 1. Org chart — 15 engineers across 3 teams (5 + 6 + 4 = 15)
org_chart(
    filename=str(ASSETS / "week06-org-chart.png"),
    title="VerifAI Engineering Org — 15 Engineers Across 3 Teams",
    root="CTO",
    levels=[[
        ("Engineering Lead\nAI Platform", ["Engineer"] * 5),
        ("Engineering Lead\nProduct Engineering", ["Engineer"] * 6),
        ("Engineering Lead\nInfra & Reliability", ["Engineer"] * 4),
    ]],
)

# 2. Decision-rights (RACI-style) matrix
table_image(
    filename=str(ASSETS / "week06-decision-rights-matrix.png"),
    title="Decision-Rights (RACI-Style) Matrix",
    headers=["Decision", "Responsible", "Accountable", "Consulted", "Informed"],
    rows=[
        ["Technical implementation details", "Individual engineer /\nEngineering lead",
         "Engineering lead", "Principal engineer\n(if cross-team)", "CTO"],
        ["Architecture standards\n(e.g., eval framework)", "Principal engineer",
         "Principal engineer", "All 3 engineering leads", "Whole engineering org"],
        ["Product priorities\n(what gets built next)", "Product manager",
         "Product manager", "Engineering leads,\nHead of Sales", "CEO"],
        ["Infrastructure budget", "Head of Infra &\nReliability", "CTO / Finance",
         "Head of Infra &\nReliability", "All engineering leads"],
        ["Company strategy", "CEO (drafts), exec\nteam (co-creates)", "CEO",
         "Board, executive team", "Whole company"],
        ["Hiring decisions\nfor a team", "Engineering lead\n(interviews, recommends)",
         "CTO (final approval,\nsenior/principal roles)", "HR / People", "Relevant team"],
        ["Incident response\nduring an outage", "On-call engineer",
         "Engineering lead\n(during), postmortem\nowner (after)",
         "Infra & Reliability lead", "CTO, affected\naccount owners"],
    ],
    col_widths=[0.22, 0.2, 0.22, 0.18, 0.18],
    font_size=9.5,
)

# 3. Delegation framework flow (TD)
flow_diagram(
    filename=str(ASSETS / "week06-delegation-framework.png"),
    title="A Simple Delegation Framework",
    direction="TD",
    steps=[
        "Define the OUTCOME\nclearly (not the method)",
        "Define the BOUNDARIES\n(budget, timeline, must-not-dos)",
        "Confirm the person has\nthe CAPABILITY and CONTEXT",
        "Agree on CHECK-IN\ncadence (not micromanagement)",
        "Give REAL AUTHORITY\n(let them decide within\nthe boundaries)",
        "Hold them ACCOUNTABLE\nfor the outcome,\nnot the method",
    ],
)

# 4. SBI feedback model flow (LR)
flow_diagram(
    filename=str(ASSETS / "week06-sbi-feedback-model.png"),
    title="The SBI Feedback Model",
    direction="LR",
    steps=[
        ("Situation", "Anchor to a specific,\nrecent, concrete moment"),
        ("Behavior", "Describe the observable\nbehavior, not a motive\nor character trait"),
        ("Impact", "State the concrete effect\non team, project, business"),
    ],
)

# 5. Vague vs. SBI feedback comparison table
table_image(
    filename=str(ASSETS / "week06-vague-vs-sbi-feedback.png"),
    title="Vague / Trait-Based Feedback vs. SBI Feedback",
    headers=["Vague / trait-based feedback", "SBI feedback"],
    rows=[
        ["\"You're not a very good listener in meetings.\"",
         "\"In yesterday's design review, you interrupted two junior "
         "engineers before they finished — I noticed they were quieter "
         "for the rest of the meeting, and I think we lost some of "
         "their input.\""],
        ["\"You need to be more strategic.\"",
         "\"In the last three roadmap discussions, each proposal was "
         "scoped to the next 2 weeks — I'd like to see one option in "
         "each discussion that considers the next 2 quarters.\""],
    ],
    col_widths=[0.5, 0.5],
    font_size=10,
)

# 6. Psychological safety — illustrative team-effectiveness bar chart
bar_chart(
    filename=str(ASSETS / "week06-psychological-safety-impact.png"),
    title="Illustrative Drivers of Team Effectiveness (Project Aristotle)",
    categories=["Individual\ntalent", "Seniority", "Team\ncomposition",
                "Psychological\nsafety"],
    series={"Illustrative relative score (0-100)": [42, 38, 55, 88]},
    ylabel="Illustrative relative score",
)

print("\nWeek 6 images complete.\n")

# ===========================================================================
# WEEK 7 — Organizational Leverage and Operational Excellence
# ===========================================================================

# 1. Bottleneck example flow (LR) — Design Review highlighted as bottleneck
flow_diagram(
    filename=str(ASSETS / "week07-bottleneck-example.png"),
    title="Finding the Bottleneck: End-to-End Delivery Flow",
    direction="LR",
    steps=[
        "Idea / Request",
        "Design Review\n(2-week queue)",
        "Engineering Build\n(1 week)",
        "QA / Eval\n(3 days)",
        "Deploy\n(1 day)",
    ],
    colors=[TEAL, CORAL, TEAL, TEAL, TEAL],
)

# 2. Operating model table (6 processes, condensed columns)
table_image(
    filename=str(ASSETS / "week07-operating-model-table.png"),
    title="VerifAI's Operating Model — Six Recurring Processes",
    headers=["Process", "Purpose", "Participants", "Decision Owner", "Success Metric"],
    rows=[
        ["Weekly Leadership\nMeeting", "Surface & resolve cross-team\nblockers; align near-term priorities",
         "CEO, CTO, Head of Sales,\nHead of Product",
         "CEO (company-wide);\nfunction heads (own domain)",
         "Runs ≤45 min; blockers\nresolved within 1 week"],
        ["Monthly Business\nReview (MBR)", "Review financial & operational\nhealth against plan",
         "Executive team,\nboard observer (optional)", "CEO",
         "Deck prepared in <2h using\ntemplated dashboards"],
        ["Quarterly Strategy\nReview", "Revisit strategy/OKRs; decide\npersist, pivot, or adjust",
         "Full executive team,\noptionally board",
         "CEO + exec team\n(CEO breaks ties)",
         "Written rationale for any\nOKR dropped or changed"],
        ["Engineering Review\nProcess", "Maintain architecture quality &\nknowledge sharing across teams",
         "Principal engineer,\nengineering leads",
         "Principal engineer\n(architecture standards)",
         "% of major changes with a\ndesign doc reviewed first"],
        ["Product Prioritization\nProcess", "Decide what gets built next,\nbalancing requests & debt",
         "Product manager,\nengineering leads",
         "Product manager\n(accountable)",
         "Roadmap items ship within\n20% of estimated timeline"],
        ["Incident Management\nProcess", "Restore service quickly; learn\nfrom failures without blame",
         "On-call engineer, incident\ncommander, affected lead",
         "Incident commander (during);\nengineering lead (postmortem)",
         "MTTR; % of incidents with\ncompleted postmortem"],
    ],
    col_widths=[0.16, 0.26, 0.2, 0.2, 0.18],
    font_size=9,
)

# 3. Cadence hierarchy pyramid (top to bottom)
pyramid_diagram(
    filename=str(ASSETS / "week07-cadence-hierarchy.png"),
    title="The Cadence Hierarchy",
    levels=[
        ("Weekly Leadership Meeting\n(tactical, short-cycle)", NAVY),
        ("Monthly Business Review\n(operational health check)", TEAL),
        ("Quarterly Strategy Review\n(re-confirm or adjust direction)", GOLD),
        ("Annual Strategy / OKR Reset\n(Weeks 4-5 process)", CORAL),
    ],
)

# 4. Meeting-cost opportunity-cost bar chart
bar_chart(
    filename=str(ASSETS / "week07-meeting-cost-opportunity.png"),
    title="Annual Cost of One Weekly Meeting vs. Alternative Uses (€)",
    categories=["Weekly meeting\n(8 people, 1h/wk)", "Part-time\ncontractor\n(illustrative)",
                "Annual SOC 2\naudit (illustrative)", "3 months of cloud\ninfra (illustrative)"],
    series={"Annual cost (€, illustrative)": [31200, 28000, 25000, 30000]},
    ylabel="Annual cost (€)",
    currency="€",
)

# 5. Automate / Delegate / Eliminate decision tree
branch_diagram(
    filename=str(ASSETS / "week07-automate-delegate-eliminate.png"),
    title="Automate, Delegate, or Eliminate?",
    root="Recurring activity",
    branches=[
        ("Eliminate", "Stop doing it"),
        ("Automate", "Build/buy automation"),
        ("Delegate", "Assign clear ownership"),
        ("Keep", "Review next quarter"),
    ],
    branch_colors=[RED, TEAL, GOLD, SLATE],
)

# 6. Five activities to automate/delegate/eliminate — worked example table
table_image(
    filename=str(ASSETS / "week07-five-activities-worked-example.png"),
    title="Worked Example — Five Activities to Automate, Delegate, or Eliminate",
    headers=["Activity", "Current State", "Decision", "Rationale"],
    rows=[
        ["CEO manually reviewing every\nexpense report under €500",
         "Weekly, ~1 hour", "Eliminate",
         "Low-value control for low-dollar\namounts; policy + spot-check audit"],
        ["Weekly all-hands status\nslide built manually",
         "2 hours/week by\nChief of Staff", "Automate",
         "Pull live metrics from existing\ndashboards into templated deck"],
        ["New customer onboarding\nchecklist run manually by CS",
         "3 hours per new\ncustomer", "Automate",
         "Build a repeatable onboarding\nworkflow/checklist tool"],
        ["Principal engineer reviewing\nall PRs across all 3 teams",
         "Daily, significant\ntime", "Delegate",
         "Team-level senior reviewers for\nroutine PRs; principal reviews\ncross-team changes only"],
        ["CTO personally handling all\ncustomer escalations",
         "As-needed, unpredictable,\nhigh interrupt cost", "Delegate",
         "Escalation process with clear\nowner (Head of CS) and criteria"],
    ],
    col_widths=[0.28, 0.2, 0.14, 0.38],
    font_size=9.3,
)

print("\nWeek 7 images complete.\n")
print("All images written to", ASSETS)
