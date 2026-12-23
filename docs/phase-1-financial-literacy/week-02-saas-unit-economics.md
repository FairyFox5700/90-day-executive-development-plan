# Week 2 — SaaS Unit Economics and Recurring Revenue Metrics

**Phase 1: Financial Literacy · Week 2 of 12**

> "Growth covers up a lot of sins — until it doesn't." — common VC aphorism about SaaS unit economics

---

## 🎯 Learning Objectives

| # | Objective |
|---|---|
| 1 | Understand recurring revenue and compute **MRR** and **ARR** |
| 2 | Compute **Customer Acquisition Cost (CAC)** |
| 3 | Compute **Customer Lifetime Value (LTV)** and the **LTV:CAC ratio** |
| 4 | Distinguish **gross margin** from **contribution margin** |
| 5 | Model **churn** and **retention**, and understand their compounding effect |
| 6 | Compute **CAC payback period** and use it as a cash-discipline signal |

**Time budget:** 3 hours

---

## 1. Why SaaS Needs Its Own Metrics

A traditional income statement (Week 1) tells you whether *last month* was profitable. It does **not** tell you whether the business is getting structurally healthier or sicker over time — because a subscription business's value is mostly in **future** cash flows from **existing** customers, which don't show up on a single month's P&L.

SaaS unit economics exist to answer one question: **"For every customer we acquire, do we make more money from them over their lifetime than it cost us to acquire and serve them — and how fast do we get that money back?"**

```mermaid
flowchart LR
    A["Acquire a customer\n(spend CAC)"] --> B["Serve the customer\n(incur COGS, variable costs)"]
    B --> C["Customer pays\nmonthly/annually"]
    C --> D["Customer eventually churns"]
    D --> E["Total revenue collected\nover lifetime = LTV"]
    E -->|"compare to"| A
```

---

## 2. MRR and ARR

**Monthly Recurring Revenue (MRR)** = the normalized monthly value of all active subscription contracts.
**Annual Recurring Revenue (ARR)** = MRR × 12.

```
MRR = Σ (number of customers in each plan × monthly price of that plan)
ARR = MRR × 12
```

**Important nuance:** usage-based and one-time fees are generally **excluded** from MRR/ARR because they are not guaranteed recurring — investors and operators want a number that reflects predictable, contracted revenue. Implementation fees in particular are a one-time cash event, not a measure of the recurring engine's health.

### MRR movements — the full picture

A single MRR number hides what's actually happening. Always decompose it:

| Component | Meaning |
|---|---|
| **New MRR** | From brand-new customers this month |
| **Expansion MRR** | Existing customers upgrading plans / buying more seats or usage |
| **Contraction MRR** | Existing customers downgrading |
| **Churned MRR** | Customers who cancelled |
| **Net New MRR** | New + Expansion − Contraction − Churned |

```mermaid
flowchart LR
    Start["MRR at start\nof month"] --> New["+ New MRR"]
    New --> Exp["+ Expansion MRR"]
    Exp --> Con["− Contraction MRR"]
    Con --> Churn["− Churned MRR"]
    Churn --> End["= MRR at end\nof month"]
```

A company can have healthy *gross* new MRR but flat *net* MRR if churn and contraction are eating it alive — this is one of the most common things leadership misses when only looking at top-line revenue growth.

---

## 3. The Worked Model — VerifAI, Month 12

**Assumptions given:**

| Metric | Assumption |
|---|---|
| Customers | 50 |
| Average monthly subscription | €500 |
| Monthly infrastructure cost/customer | €100 |
| Monthly customer churn | 2% |
| Monthly marketing budget | €5,000 |
| Employees | 5 |

### 3.1 MRR and ARR

```
MRR = 50 customers × €500/month = €25,000
ARR = €25,000 × 12 = €300,000
```

### 3.2 Infrastructure costs (COGS)

```
Monthly infrastructure cost = 50 × €100 = €5,000
```

### 3.3 Gross Profit and Gross Margin

```
Gross Profit = MRR − Infrastructure cost = €25,000 − €5,000 = €20,000
Gross Margin = Gross Profit / MRR = €20,000 / €25,000 = 80%
```

**80% gross margin** is within the healthy SaaS range (70–85%), meaning the core subscription unit is strongly profitable before any sales, marketing, or R&D is considered.

### 3.4 Customer Acquisition Cost (CAC)

CAC answers: *"What does it cost, fully loaded, to acquire one paying customer?"*

```
CAC = Total Sales & Marketing spend in period / Number of new customers acquired in period
```

With a €5,000 monthly marketing budget — and assuming, for this illustrative model, that this spend acquired **5 new customers** this month:

```
CAC = €5,000 / 5 = €1,000 per customer
```

> **Common mistake:** CAC must include *all* costs of acquisition — marketing spend, sales salaries/commissions, tools — not just ad spend. A CAC that only counts ad spend is misleadingly low and will lead to over-optimistic payback calculations.

### 3.5 Monthly Churn and Customer Lifetime

Monthly churn of **2%** means the average customer stays for:

```
Average Customer Lifetime (months) = 1 / monthly churn rate = 1 / 0.02 = 50 months
```

This is a simplification (it assumes constant churn probability — a "survival" model), but it's the standard approximation used across the industry for early-stage modeling.

### 3.6 Customer Lifetime Value (LTV)

```
LTV = Average Revenue Per Customer per Month × Gross Margin % × Average Customer Lifetime (months)
LTV = €500 × 80% × 50 months
LTV = €400 × 50
LTV = €20,000
```

**Why multiply by gross margin, not raw revenue?** LTV should represent the *profit* a customer generates over their life, not the top-line revenue — otherwise you're comparing a cost (CAC) to a revenue figure, which overstates how good the economics really are.

### 3.7 LTV:CAC Ratio

```
LTV : CAC = €20,000 : €1,000 = 20 : 1
```

| LTV:CAC ratio | Interpretation |
|---|---|
| < 1:1 | Losing money on every customer — unsustainable |
| 1:1 – 3:1 | Weak — spending too much to acquire relative to value, or underpricing |
| **3:1 – 5:1** | **Healthy, industry benchmark target** |
| > 5:1 (e.g., 20:1 here) | Excellent unit economics — but often signals **under-investment in growth**: the company could likely spend much more on CAC and still be highly profitable per customer. A 20:1 ratio is a flag to ask "should we be spending more aggressively to grow faster?" |

### 3.8 CAC Payback Period

This answers a different, equally important question: not "is this customer profitable over their *lifetime*?" but **"how many months until we get our acquisition cost back in cash?"** — a critical cash-runway metric independent of long-term profitability.

```
CAC Payback (months) = CAC / (Monthly Revenue per Customer × Gross Margin %)
CAC Payback = €1,000 / (€500 × 80%)
CAC Payback = €1,000 / €400
CAC Payback = 2.5 months
```

| CAC Payback | Interpretation |
|---|---|
| < 12 months | Excellent — capital-efficient growth |
| 12–18 months | Acceptable for enterprise SaaS with longer sales cycles |
| > 18 months | Risky — growth consumes cash for a long time before paying for itself |

**2.5 months is very strong**, consistent with the unusually high LTV:CAC ratio above — both point to the same underlying signal: this illustrative model may be under-spending on acquisition relative to how profitable each customer is.

### 3.9 Monthly Operating Expenses (full picture)

| Line | € |
|---|---:|
| Infrastructure (COGS) | 5,000 |
| Marketing | 5,000 |
| Salaries (5 employees, illustrative avg €4,000/mo fully loaded) | 20,000 |
| **Total monthly costs** | **30,000** |
| MRR | 25,000 |
| **Net result** | **−5,000 (operating loss)** |

Even with excellent unit economics *per customer*, the company as a whole is **not yet profitable** at 50 customers — because fixed costs (salaries) haven't yet been covered by the gross profit generated. This is the single most important reconciliation in this week's lesson: **great unit economics and a company-level operating loss can coexist, and usually do, at an early stage.** The question becomes how many more customers at this same economics it takes to break even:

```
Break-even customers = Fixed Costs / Gross Profit per Customer
                      = (€20,000 salaries + €5,000 marketing) / €400
                      = €25,000 / €400
                      ≈ 63 customers
```

At 50 customers today vs. ~63 needed to break even, VerifAI needs roughly **13 more customers** (a 26% increase) to reach operating break-even at current pricing and cost structure — useful context for Week 3's capital allocation decisions.

---

## 4. Gross Margin vs. Contribution Margin

These two terms are frequently confused.

| | Gross Margin | Contribution Margin |
|---|---|---|
| **Formula** | (Revenue − COGS) / Revenue | (Revenue − *all variable costs*) / Revenue |
| **Scope of costs deducted** | Only COGS (infra, direct support, inference costs) | COGS **plus** variable sales/marketing costs that scale with volume (e.g., sales commissions, payment processing fees) |
| **Used for** | Standard financial reporting, comparing to industry benchmarks | Pricing decisions, understanding true per-unit profitability including variable go-to-market costs |

In VerifAI's case, if there were a 3% payment processing fee and a 10% sales commission on every deal, contribution margin would be lower than the 80% gross margin — and that's the number that should actually inform whether a lower price point is viable.

---

## 5. Churn and Retention — The Silent Killer

### 5.1 Types of churn

| Type | Definition |
|---|---|
| **Logo churn** | % of *customers* lost in a period |
| **Revenue churn (gross)** | % of *MRR* lost from cancellations and downgrades |
| **Net revenue churn** | Revenue churn offset by expansion revenue — can be **negative** (net revenue retention > 100%), meaning the existing customer base is growing in value even with zero new sales |

### 5.2 Why churn compounds

A business with 2% monthly churn loses **~22% of its customer base annually** even with zero new sales (compounding: 0.98^12 ≈ 0.78). This means new customer acquisition isn't just about *growth* — a large fraction of it is simply **replacing what leaked out**.

```mermaid
flowchart TD
    M1["Month 1: 50 customers"] -->|"2% churn\n+5 new"| M2["Month 2: ~54 customers"]
    M2 -->|"2% churn\n+5 new"| M3["Month 3: ~58 customers"]
    M3 -->|"..."| MN["Compounding over 12 months"]
```

### 5.3 Net Revenue Retention (NRR)

```
NRR = (Starting MRR + Expansion − Contraction − Churned MRR) / Starting MRR
```

Best-in-class enterprise SaaS companies target **NRR > 110–120%**, meaning the existing customer base alone grows revenue year over year, before any new logo is added. This is one of the single most-watched metrics by SaaS investors.

---

## 📘 Practical Assignment

Using the assumptions table above, build a full SaaS financial model and compute:
1. MRR and ARR
2. Monthly infrastructure costs
3. Gross profit and gross margin
4. CAC (state your assumption for new customers acquired this period)
5. Estimated customer lifetime (from churn) and LTV
6. CAC payback period
7. Monthly operating expenses and whether the company is at break-even

Then answer, in writing, with numbers to back up each answer:

- **Is the business financially viable?** (Look at LTV:CAC and payback together with the break-even analysis.)
- **What happens if infrastructure costs increase by 40%?** (Recompute gross margin, LTV, and payback — model it as a second scenario column.)
- **What happens if customer churn doubles (4%)?** (Recompute average lifetime and LTV — show the % drop in LTV.)
- **Should you increase prices?** Reason from the LTV:CAC ratio — is there room, and what would it do to churn/competitiveness?
- **Should you prioritize acquisition or retention?** Compare the cost of acquiring 10 new customers vs. the MRR saved by cutting churn in half.

**Deliverable:** `portfolio/02-saas-unit-economics.xlsx` — one tab per scenario (Base Case, +40% Infra Cost, 2x Churn), plus a summary tab with your written conclusions.

---

## ✅ Self-Test

1. Why are usage-based and one-time fees typically excluded from MRR?
2. If monthly churn is 5%, what is the approximate average customer lifetime in months?
3. Why does the LTV formula use gross margin instead of raw revenue?
4. A company has LTV:CAC of 1.5:1. Is this healthy? What should it do?
5. What's the difference between what CAC payback tells you and what LTV:CAC tells you?

<details>
<summary><b>Click to reveal answers</b></summary>

1. They are not contracted, predictable future revenue — MRR/ARR are meant to represent the recurring engine specifically, which is what makes SaaS valuable and forecastable.
2. 1 / 0.05 = 20 months.
3. Because LTV should represent the *profit* generated by a customer, not top-line revenue — comparing gross-margin-adjusted LTV to CAC (a cost) is an apples-to-apples profitability comparison.
4. Not healthy — below the 3:1 benchmark. The company should raise prices, reduce CAC (more efficient channels), improve retention (which raises lifetime and therefore LTV), or some combination, before scaling spend further.
5. LTV:CAC tells you whether a customer is profitable *over their full lifetime* (a long-term health metric); CAC payback tells you how quickly you recover the cash spent to acquire them (a short-term cash/runway metric). A business can have a great LTV:CAC ratio but a dangerously long payback period if most of the value is realized far in the future.

</details>

---

## 📚 Resources

- [OpenView Partners — SaaS benchmarks and metrics](https://openviewpartners.com/)
- [Stripe — SaaS metrics guide](https://stripe.com/resources/more/saas-metrics)
- Book: ***Financial Intelligence for Entrepreneurs*** — Karen Berman and Joe Knight

---

## ➡️ Next: [Week 3 — Capital Allocation and Investment Decisions](week-03-capital-allocation.md)

Now that you can evaluate whether a company's recurring-revenue engine works, Week 3 moves up a level: given a fixed pool of capital, how do executives decide *where* to invest it?
