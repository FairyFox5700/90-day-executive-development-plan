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

![Flow diagram showing the SaaS customer lifecycle: acquire a customer by spending CAC, serve them incurring COGS, collect payments, until they eventually churn, at which point total revenue collected equals LTV which is compared back to CAC](assets/week02-customer-lifecycle-flow.png)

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

![Flow diagram of the MRR bridge: starting MRR plus new MRR plus expansion MRR minus contraction MRR minus churned MRR equals ending MRR](assets/week02-mrr-bridge.png)

This "MRR bridge" view is far more useful operationally than a single net number: a healthy bridge shows New + Expansion comfortably outpacing Contraction + Churned, with a visible margin of safety. If the gap narrows over consecutive months, that's an earlier and more actionable warning signal than waiting for net MRR itself to go flat or negative.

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

![Ratio bar chart comparing LTV of €20,000 against CAC of €1,000 for VerifAI, with a benchmark note explaining the healthy 3:1 to 5:1 range versus the actual 20:1 result](assets/week02-ltv-cac-ratio.png)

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

![Table summarizing CAC payback period benchmarks: under 12 months excellent, 12-18 months acceptable, over 18 months risky, with VerifAI's actual 2.5-month payback highlighted](assets/week02-cac-payback-table.png)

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

The waterfall below renders this same monthly P&L visually — MRR stepping down through infrastructure cost to gross profit, then through marketing and salaries to the net operating result.

![Waterfall chart of VerifAI's monthly P&L at 50 customers: MRR of €25,000 down through infrastructure, gross profit, marketing, and salaries to a net operating loss of €5,000](assets/week02-monthly-pnl-waterfall.png)

Even with excellent unit economics *per customer*, the company as a whole is **not yet profitable** at 50 customers — because fixed costs (salaries) haven't yet been covered by the gross profit generated. This is the single most important reconciliation in this week's lesson: **great unit economics and a company-level operating loss can coexist, and usually do, at an early stage.** The question becomes how many more customers at this same economics it takes to break even:

```
Break-even customers = Fixed Costs / Gross Profit per Customer
                      = (€20,000 salaries + €5,000 marketing) / €400
                      = €25,000 / €400
                      ≈ 63 customers
```

At 50 customers today vs. ~63 needed to break even, VerifAI needs roughly **13 more customers** (a 26% increase) to reach operating break-even at current pricing and cost structure — useful context for Week 3's capital allocation decisions.

### 3.10 Sensitivity Deep-Dive — Three Scenarios Compared

The practical assignment asks what happens under two stress scenarios: a 40% increase in infrastructure cost, and churn doubling to 4%. Working the actual arithmetic for each, rather than just describing it qualitatively, is the point of this deep-dive.

**Scenario B — Infrastructure cost +40% (€100 → €140/customer):**
```
Gross Margin = (€500 − €140) / €500 = €360 / €500 = 72%
LTV = €500 × 72% × 50 months = €360 × 50 = €18,000   (down from €20,000, a 10% drop)
```

**Scenario C — Churn doubles (2% → 4%):**
```
Average Lifetime = 1 / 0.04 = 25 months            (down from 50 months)
LTV = €500 × 80% × 25 months = €400 × 25 = €10,000  (down from €20,000, a 50% drop)
```

The chart below compares gross margin % and LTV (in €000s) across all three scenarios side by side.

![Bar chart comparing gross margin percentage and LTV in thousands of euros across three scenarios: base case, plus 40 percent infrastructure cost, and 2x churn](assets/week02-scenario-comparison.png)

**The asymmetry is the key insight:** a 40% increase in a *cost* line (infrastructure) only erodes LTV by 10%, but a 2x increase in *churn* erodes LTV by 50% — a full order of magnitude more damaging. This single comparison answers the assignment's question "should you prioritize acquiring customers or retaining existing customers?" with hard numbers: **retention economics dominate cost economics** for this business. A management team that spends its attention primarily on squeezing infrastructure costs while ignoring a creeping churn rate is optimizing the wrong lever.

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

A business with 2% monthly churn loses **~22% of its customer base annually** even with zero new sales (compounding: 0.98^12 ≈ 0.785 retained, i.e. a 21.5% annual loss). This means new customer acquisition isn't just about *growth* — a large fraction of it is simply **replacing what leaked out**.

The chart below models this precisely over 12 months for VerifAI, comparing the actual trajectory (starting at 50 customers, 2% monthly churn, +5 new customers/month) against a reference line showing what would happen with zero new sales at the same churn rate.

![Line chart showing customer count over 12 months: one line starting at 50 customers growing to roughly 93 with 2% monthly churn and 5 new customers added each month, versus a reference line showing the same churn with zero new sales declining to roughly 39](assets/week02-compounding-churn.png)

```
With 5 new customers/month: 50 → ~54 → ~58 → ~62 → ... → ~93 by Month 12
Zero new sales (reference):  50 → ~49 → ~48 → ~47 → ... → ~39 by Month 12  (= 50 × 0.98^12 ≈ 39.2)
```

### 5.2.1 Deep Dive — Cohort Retention

A single blended churn number hides *when* customers leave. A **cohort retention** view tracks a group of customers who joined in the same month and follows what % of that specific group is still active N months later — this is the technique behind every serious SaaS retention analysis.

**Worked example:** VerifAI's January cohort has 10 new customers. If the company observes:

| Month since joining | % of cohort still active | Customers remaining (of 10) |
|---|---:|---:|
| 0 (joined) | 100% | 10.0 |
| 3 | 94% | 9.4 |
| 6 | 89% | 8.9 |
| 12 | 78% | 7.8 |
| 24 | 61% | 6.1 |

Notice the 12-month figure (78%) lines up almost exactly with the blended 0.98^12 ≈ 78.5% computed above — a useful sanity check that the blended churn assumption is consistent with cohort-level behavior. **Why cohort analysis matters beyond the sanity check:** if a *later* cohort (say, customers who joined in June) retains worse than the January cohort at the same age (e.g., only 70% at 12 months instead of 78%), that's an early warning that something has changed — pricing, onboarding quality, product-market fit for newer segments — well before it shows up in a single blended company-wide churn number, because newer cohorts are still a small fraction of the total base.

---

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

## 📕 Common Mistakes

- **Computing CAC from marketing spend alone.** As noted in Section 3.4, CAC must be fully loaded — sales salaries, commissions, and tools belong in the numerator, not just ad spend.
- **Using raw revenue instead of gross-margin-adjusted revenue in LTV.** This overstates how profitable a customer actually is and makes CAC comparisons misleading (Section 3.6).
- **Treating a single blended churn rate as the whole story.** As the cohort retention deep-dive shows, blended churn can mask a *newer* cohort that is retaining far worse than older ones.
- **Reacting to cost increases more aggressively than retention declines.** The sensitivity deep-dive in Section 3.10 shows a 2x churn increase is roughly 5x more damaging to LTV than a 40% infrastructure cost increase — many teams instinctively do the opposite and over-index on cost-cutting.
- **Confusing LTV:CAC health with CAC payback health.** A business can have an excellent LTV:CAC ratio and still be cash-constrained if payback period is long — always look at both together (Self-Test Q5 below).

---

## ✅ Self-Test

1. Why are usage-based and one-time fees typically excluded from MRR?
2. If monthly churn is 5%, what is the approximate average customer lifetime in months?
3. Why does the LTV formula use gross margin instead of raw revenue?
4. A company has LTV:CAC of 1.5:1. Is this healthy? What should it do?
5. What's the difference between what CAC payback tells you and what LTV:CAC tells you?
6. What is a cohort retention table, and why is it more informative than a single blended churn rate?
7. Using the sensitivity deep-dive numbers, which hurts LTV more in percentage terms: a 40% increase in infrastructure cost, or churn doubling — and what does that imply about where management attention should go?
8. What does Net Revenue Retention (NRR) measure, and what does an NRR above 100% imply about a company's existing customer base?

<details>
<summary><b>Click to reveal answers</b></summary>

1. They are not contracted, predictable future revenue — MRR/ARR are meant to represent the recurring engine specifically, which is what makes SaaS valuable and forecastable.
2. 1 / 0.05 = 20 months.
3. Because LTV should represent the *profit* generated by a customer, not top-line revenue — comparing gross-margin-adjusted LTV to CAC (a cost) is an apples-to-apples profitability comparison.
4. Not healthy — below the 3:1 benchmark. The company should raise prices, reduce CAC (more efficient channels), improve retention (which raises lifetime and therefore LTV), or some combination, before scaling spend further.
5. LTV:CAC tells you whether a customer is profitable *over their full lifetime* (a long-term health metric); CAC payback tells you how quickly you recover the cash spent to acquire them (a short-term cash/runway metric). A business can have a great LTV:CAC ratio but a dangerously long payback period if most of the value is realized far in the future.
6. A cohort retention table tracks the % of a specific group of customers (who joined in the same period) still active N months later. It's more informative than blended churn because it reveals whether *newer* cohorts are retaining better or worse than older ones — an early signal of changing product-market fit, pricing, or onboarding quality that a single blended number hides until it's already affected the whole base.
7. Churn doubling drops LTV by 50% (€20,000 → €10,000); the 40% infra cost increase drops LTV by only 10% (€20,000 → €18,000) — roughly 5x more damaging. This implies retention/churn deserves materially more management attention than cost-cutting at the margin, for this cost structure.
8. NRR measures how much revenue the *existing* customer base generates this period compared to the same period prior, including expansion and contraction/churn, but excluding new customers. NRR above 100% means the existing base alone is growing in value even with zero new sales — one of the strongest possible signals of product stickiness and pricing power.

</details>

---

## 📚 Resources

- [OpenView Partners — SaaS benchmarks and metrics](https://openviewpartners.com/)
- [Stripe — SaaS metrics guide](https://stripe.com/resources/more/saas-metrics)
- Book: ***Financial Intelligence for Entrepreneurs*** — Karen Berman and Joe Knight

---

## ➡️ Next: [Week 3 — Capital Allocation and Investment Decisions](week-03-capital-allocation.md)

Now that you can evaluate whether a company's recurring-revenue engine works, Week 3 moves up a level: given a fixed pool of capital, how do executives decide *where* to invest it?
