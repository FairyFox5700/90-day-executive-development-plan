"""Generate all branded PNG infographics for Phase 1 — Financial Literacy
(Weeks 1-3). Run with: python generate_images.py
"""
import sys, pathlib
REPO_ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "scripts"))
from viz import *
ASSETS = pathlib.Path(__file__).resolve().parent / "assets"
ASSETS.mkdir(exist_ok=True)

# =============================================================================
# WEEK 1 — Financial Statements
# =============================================================================

# 1. The three statements and the question each answers
branch_diagram(
    root="Every company produces three statements",
    branches=[
        ("Income Statement (P&L)", "Did we make money this period?"),
        ("Balance Sheet", "What do we own and owe right now?"),
        ("Cash Flow Statement", "Did cash actually move in or out?"),
    ],
    filename=str(ASSETS / "week01-three-statements-overview.png"),
    title="The Three Financial Statements",
    branch_colors=[NAVY, TEAL, GOLD],
)

# 2. VerifAI Month 12 income statement waterfall
waterfall_chart(
    filename=str(ASSETS / "week01-income-statement-waterfall.png"),
    title="VerifAI — Month 12 Income Statement",
    labels=["Revenue", "COGS", "=Gross Profit", "OpEx", "=Operating Profit", "Tax", "=Net Profit"],
    values=[30000, -8500, 21500, -18500, 3000, -750, 2250],
)

# 3. Balance sheet table
table_image(
    filename=str(ASSETS / "week01-balance-sheet-table.png"),
    title="VerifAI — Balance Sheet (End of Month 12)",
    headers=["Assets", "€", "Liabilities & Equity", "€"],
    rows=[
        ["Cash", "45,000", "Accounts payable", "6,000"],
        ["Accounts receivable", "8,000", "Deferred revenue", "18,000"],
        ["Prepaid software licenses", "2,000", "Accrued salaries", "4,000"],
        ["Equipment", "7,000", "Total Liabilities", "28,000"],
        ["", "", "Share capital", "20,000"],
        ["", "", "Retained earnings", "14,000"],
        ["", "", "Total Equity", "34,000"],
        ["Total Assets", "62,000", "Total Liabilities + Equity", "62,000"],
    ],
    highlight_rows=[7],
)

# 3b. Three categories of cash movement (conceptual flow)
flow_diagram(
    steps=[
        ("Operating Activities", "Customer payments, salaries, suppliers"),
        ("Investing Activities", "Equipment, capitalized software, M&A"),
        ("Financing Activities", "Raising capital, loans, dividends"),
        ("Net Change in Cash", "Sum of all three"),
        ("Ending Cash Balance", "Ties to the Balance Sheet"),
    ],
    filename=str(ASSETS / "week01-cash-flow-categories-flow.png"),
    title="The Three Categories of Cash Movement",
    direction="LR",
    colors=[TEAL, TEAL, TEAL, GOLD, NAVY],
)

# 4. Cash flow breakdown donut
donut_chart(
    filename=str(ASSETS / "week01-cash-flow-donut.png"),
    title="VerifAI — Month 12 Cash Movement",
    labels=["Operating (+€5,250)", "Investing (−€1,000)"],
    values=[5250, 1000],
    colors=[GREEN, CORAL],
    center_text="Net +€4,250",
)

# 5. NEW — Breakeven analysis
fixed_cost = 18500
variable_cost_per_customer = 283
price_per_customer = 1000
volumes = list(range(0, 101, 10))
fixed_series = [fixed_cost for _ in volumes]
total_cost_series = [fixed_cost + variable_cost_per_customer * v for v in volumes]
revenue_series = [price_per_customer * v for v in volumes]
breakeven_volume = fixed_cost / (price_per_customer - variable_cost_per_customer)
print(f"Week1 breakeven volume ~= {breakeven_volume:.1f} customers")

line_chart(
    filename=str(ASSETS / "week01-breakeven-analysis.png"),
    title="Breakeven Analysis — Fixed vs. Variable Costs vs. Revenue",
    x_values=volumes,
    series={
        "Fixed Costs": fixed_series,
        "Total Cost (Fixed + Variable)": total_cost_series,
        "Revenue": revenue_series,
    },
    ylabel="€ per month",
    xlabel="Customer volume",
    currency="€",
)

# 6. Revenue -> Profit -> Cash flow diagram
flow_diagram(
    steps=[
        ("Revenue", "What you billed"),
        ("Profit", "What's left on paper, after costs"),
        ("Cash", "What's actually in the bank"),
    ],
    filename=str(ASSETS / "week01-revenue-profit-cash-flow.png"),
    title="Revenue ≠ Profit ≠ Cash",
    direction="LR",
    colors=[TEAL, GOLD, CORAL],
)

# =============================================================================
# WEEK 2 — SaaS Unit Economics
# =============================================================================

# 0. Customer lifecycle (acquire -> serve -> pay -> churn -> LTV vs CAC)
flow_diagram(
    steps=[
        ("Acquire a customer", "Spend CAC"),
        ("Serve the customer", "Incur COGS, variable costs"),
        ("Customer pays", "Monthly / annually"),
        ("Customer eventually churns", "Average lifetime ends"),
        ("Total revenue = LTV", "Compared back to CAC"),
    ],
    filename=str(ASSETS / "week02-customer-lifecycle-flow.png"),
    title="The SaaS Customer Lifecycle",
    direction="LR",
)

# 1. MRR bridge
flow_diagram(
    steps=[
        ("Starting MRR", "Beginning of month"),
        ("+ New MRR", "From new customers"),
        ("+ Expansion MRR", "Upsells / upgrades"),
        ("− Contraction MRR", "Downgrades"),
        ("− Churned MRR", "Cancellations"),
        ("Ending MRR", "End of month"),
    ],
    filename=str(ASSETS / "week02-mrr-bridge.png"),
    title="The MRR Bridge",
    direction="LR",
    colors=[NAVY, GREEN, GREEN, CORAL, CORAL, GOLD],
)

# 2. LTV vs CAC ratio bar
ratio_bar(
    filename=str(ASSETS / "week02-ltv-cac-ratio.png"),
    title="LTV vs. CAC — VerifAI",
    label_a="LTV", value_a=20000,
    label_b="CAC", value_b=1000,
    unit="€",
    benchmark_note="Healthy SaaS benchmark is 3:1 to 5:1 — VerifAI's 20:1 is excellent, but may also signal under-investment in growth spend.",
)

# 3. Monthly P&L waterfall (50-customer model)
waterfall_chart(
    filename=str(ASSETS / "week02-monthly-pnl-waterfall.png"),
    title="VerifAI — Monthly P&L at 50 Customers",
    labels=["MRR", "Infra", "=Gross Profit", "Marketing", "Salaries", "=Net Result"],
    values=[25000, -5000, 20000, -5000, -20000, -5000],
)

# 4. NEW — Compounding churn effect
months = list(range(0, 13))
churn_rate = 0.02
new_per_month = 5
start_customers = 50

with_new = [start_customers]
for _ in months[1:]:
    with_new.append(with_new[-1] * (1 - churn_rate) + new_per_month)

churn_only = [start_customers * ((1 - churn_rate) ** m) for m in months]

print("Week2 compounding churn — with new sales:", [round(v, 1) for v in with_new])
print("Week2 compounding churn — zero new sales:", [round(v, 1) for v in churn_only])
print(f"Week2 retained fraction after 12mo with zero new sales: {0.98**12:.3f}")

line_chart(
    filename=str(ASSETS / "week02-compounding-churn.png"),
    title="Compounding Churn — Customer Base Over 12 Months",
    x_values=months,
    series={
        "With 5 new customers/month": with_new,
        "Zero new sales (2% churn only)": churn_only,
    },
    ylabel="Active customers",
    xlabel="Month",
)

# 5. Scenario comparison — gross margin % and LTV (€ thousands)
base_margin, base_ltv = 80, 20
infra_margin, infra_ltv = round((500 - 140) / 500 * 100), round(500 * 0.72 * 50 / 1000)
churn_margin, churn_ltv = 80, round(500 * 0.80 * 25 / 1000)
print(f"Week2 scenarios -> base: margin={base_margin}% ltv={base_ltv}k | "
      f"+40% infra: margin={infra_margin}% ltv={infra_ltv}k | "
      f"2x churn: margin={churn_margin}% ltv={churn_ltv}k")

bar_chart(
    filename=str(ASSETS / "week02-scenario-comparison.png"),
    title="Scenario Comparison — Gross Margin % and LTV (€000s)",
    categories=["Base Case", "+40% Infra Cost", "2x Churn"],
    series={
        "Gross Margin %": [base_margin, infra_margin, churn_margin],
        "LTV (€000s)": [base_ltv, infra_ltv, churn_ltv],
    },
)

# 6. CAC payback benchmark table
table_image(
    filename=str(ASSETS / "week02-cac-payback-table.png"),
    title="CAC Payback Period — Benchmarks vs. VerifAI",
    headers=["Payback Period", "Interpretation"],
    rows=[
        ["< 12 months", "Excellent — capital-efficient growth"],
        ["12–18 months", "Acceptable for enterprise SaaS"],
        ["> 18 months", "Risky — growth consumes cash for a long time"],
        ["VerifAI actual: 2.5 months", "Excellent — among the strongest payback profiles"],
    ],
    highlight_rows=[3],
)

# =============================================================================
# WEEK 3 — Capital Allocation
# =============================================================================

# 1. Matrix 2x2 of the five proposals
matrix_2x2(
    filename=str(ASSETS / "week03-proposal-matrix.png"),
    title="Capital Allocation — Certainty vs. Strategic Importance",
    x_label="Certainty of cash flows",
    y_label="Strategic importance",
    quadrants={
        "tl": ("High importance, high uncertainty", "Stage the investment carefully", CORAL),
        "tr": ("High importance, high certainty", "Fund first — core bets", GREEN),
        "bl": ("Low importance, high uncertainty", "Avoid or defer", RED),
        "br": ("Low importance, high certainty", "Fund if budget remains", GOLD),
    },
    points=[
        (0.68, 0.92, "Eval platform"),
        (0.55, 0.78, "Hire engineers"),
        (0.85, 0.42, "Infra efficiency"),
        (0.22, 0.45, "New markets"),
        (0.50, 0.82, "Enterprise sales"),
    ],
)

# 2. ROI ranking (horizontal bar)
bar_chart(
    filename=str(ASSETS / "week03-roi-ranking.png"),
    title="Approximate 1-Year ROI by Proposal",
    categories=["Hire engineers\n(enabler, N/A)", "New markets", "Enterprise sales",
                "Infra efficiency", "Eval platform"],
    series={"1-yr ROI %": [0, 60, 39, 75, 75]},
    ylabel="ROI %",
    horizontal=True,
)

# 3. Capital allocation donut
donut_chart(
    filename=str(ASSETS / "week03-capital-allocation-donut.png"),
    title="€500,000 Capital Allocation — Actual Split",
    labels=["Eval platform", "Enterprise sales", "Infra efficiency", "Engineer hire"],
    values=[200000, 180000, 80000, 40000],
    center_text="€500,000\nAllocated",
)

# 4. NPV worked example — nominal vs discounted cash flows
discount_rate = 0.10
nominal = [40000, 40000, 40000]
discounted = [round(cf / (1 + discount_rate) ** (i + 1)) for i, cf in enumerate(nominal)]
npv = sum(discounted) - 100000
print(f"Week3 NPV worked example -> discounted: {discounted}, NPV = {npv}")

bar_chart(
    filename=str(ASSETS / "week03-npv-worked-example.png"),
    title=f"€100,000 Automation Project — NPV = €{npv:,.0f} at 10% Discount Rate",
    categories=["Year 1", "Year 2", "Year 3"],
    series={
        "Nominal Cash Flow": nominal,
        "Discounted Present Value": discounted,
    },
    ylabel="€",
    currency="€",
)

# 5. Decision framework flow
flow_diagram(
    steps=[
        "List proposals",
        "Estimate financials",
        "Score strategic fit",
        "Rank",
        "Allocate",
        "Document rejections",
        "Document assumptions",
    ],
    filename=str(ASSETS / "week03-decision-framework-flow.png"),
    title="Capital Allocation Decision Framework",
    direction="LR",
)

# 6. NPV interpretation branch diagram
branch_diagram(
    root="NPV result",
    branches=[
        (">0: value-creating", "Proceed — exceeds cost of capital"),
        ("=0: breakeven", "Marginal — no value added"),
        ("<0: value-destroying", "Avoid — destroys value"),
    ],
    filename=str(ASSETS / "week03-npv-interpretation-branch.png"),
    title="Interpreting the NPV Result",
    branch_colors=[GREEN, AMBER, RED],
)

print("\nAll Phase 1 images generated successfully.")

# =============================================================================
# README hero image
# =============================================================================
flow_diagram(
    steps=[
        ("Week 1", "Read the three financial statements"),
        ("Week 2", "Master SaaS unit economics (MRR, CAC, LTV, churn)"),
        ("Week 3", "Allocate capital across competing investments"),
    ],
    filename=str(ASSETS / "phase1-week-progression.png"),
    title="Phase 1 — Financial Literacy, Week by Week",
    direction="LR",
    colors=[NAVY, TEAL, GOLD],
)
print("wrote README hero image.")

