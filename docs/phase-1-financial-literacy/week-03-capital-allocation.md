# Week 3 — Capital Allocation and Investment Decisions

**Phase 1: Financial Literacy · Week 3 of 12**

> "Capital allocation is the most important job of a CEO, and it is the least taught." — paraphrased from William Thorndike, *The Outsiders*

---

## 🎯 Learning Objectives

| # | Objective |
|---|---|
| 1 | Distinguish **capital expenditure (CapEx)** from **operating expenditure (OpEx)** |
| 2 | Compute and interpret **Return on Investment (ROI)** and **payback period** |
| 3 | Understand **discounted cash flow (DCF)** and **Net Present Value (NPV)** at a working level |
| 4 | Understand **opportunity cost** and apply it to compare competing investments |
| 5 | Build a defensible capital allocation decision across multiple competing proposals |

**Time budget:** 3 hours

---

## 1. CapEx vs. OpEx

| | CapEx (Capital Expenditure) | OpEx (Operating Expenditure) |
|---|---|---|
| **Definition** | Spending on assets that provide value over multiple years | Spending consumed within the current period |
| **Accounting treatment** | Capitalized on the balance sheet, then depreciated/amortized over its useful life | Expensed immediately on the income statement |
| **Examples (AI SaaS company)** | Servers/GPUs purchased outright, capitalized software development, office buildout | Cloud hosting (pay-as-you-go), salaries, SaaS subscriptions, marketing spend |
| **Why it matters for decisions** | Changes how an investment hits profit over time — a €500k CapEx project might depreciate at €100k/year for 5 years, softening its P&L impact in year 1 even though the cash leaves immediately | OpEx hits the P&L fully and immediately in the period incurred |

**Modern nuance for AI/cloud companies:** most infrastructure today is OpEx (cloud compute billed monthly) rather than CapEx (buying physical servers). This is a deliberate shift the industry made over the last 15 years precisely because OpEx is more flexible — it scales down if the business contracts, whereas CapEx is a sunk, illiquid commitment. When evaluating "build vs. buy" or "own vs. rent" infrastructure decisions, this CapEx/OpEx trade-off is central.

---

## 2. Core Investment Evaluation Tools

### 2.1 Return on Investment (ROI)

```
ROI = (Gain from Investment − Cost of Investment) / Cost of Investment
```

Simple, intuitive, but **ignores time** — a 50% ROI realized in 1 year is very different from a 50% ROI realized over 5 years. Never use ROI alone for comparing investments with different time horizons.

### 2.2 Payback Period

```
Payback Period = Initial Investment / Annual Cash Flow Generated
```

Answers: *"How long until I get my money back?"* Simple and widely used for a first-pass filter, but it **ignores everything that happens after payback** and ignores the time value of money.

### 2.3 Time Value of Money and Discounted Cash Flow (DCF)

**The core idea:** €1 today is worth more than €1 next year, because today's €1 can be invested and grow, and because future cash flows carry risk/uncertainty. DCF converts future cash flows into their equivalent value today ("present value") using a **discount rate** that reflects that risk/opportunity cost.

```
Present Value (PV) = Future Cash Flow / (1 + discount rate)^number of years
```

**Net Present Value (NPV)** sums the present values of all future cash flows from a project, minus the initial investment:

```
NPV = Σ [ Cash Flow in Year t / (1 + r)^t ]  −  Initial Investment
```

| NPV result | Interpretation |
|---|---|
| NPV > 0 | Investment is expected to create value above the cost of capital — worth doing, all else equal |
| NPV = 0 | Investment exactly returns the cost of capital, no more |
| NPV < 0 | Investment destroys value relative to alternatives — avoid |

**Worked mini-example:** Investing €100,000 in an automation project expected to generate €40,000/year in savings for 3 years, discount rate 10%:

```
PV Year 1 = €40,000 / 1.10^1 = €36,364
PV Year 2 = €40,000 / 1.10^2 = €33,058
PV Year 3 = €40,000 / 1.10^3 = €30,053
Total PV of cash flows = €99,475
NPV = €99,475 − €100,000 = −€525
```

This project has a **slightly negative NPV** at a 10% discount rate — despite "paying back" in under 3 years on a simple basis, it technically does not clear the bar of the company's cost of capital. This is exactly the kind of nuance that simple payback period hides and DCF reveals.

> **Why the discount rate matters so much:** the discount rate should reflect what else the company could do with that capital (its opportunity cost, see below) and the risk of the specific project. A risky new-market expansion should be discounted at a higher rate than a low-risk infrastructure efficiency project, even if their projected cash flows look identical on paper.

### 2.4 Opportunity Cost

**Definition:** the value of the next-best alternative you give up by choosing one option. Every euro spent on Proposal A is a euro that cannot be spent on Proposal B, C, D, or E.

> **Executive framing:** the real question is never "is this a good investment?" in isolation — it's "is this the *best* use of this capital, compared to every other thing we could do with it, including doing nothing (holding cash) or returning it to shareholders?"

---

## 3. Decision Framework for Comparing Competing Investments

```mermaid
flowchart TD
    A["List all competing\nproposals"] --> B["Estimate for each:\ninvestment, return,\ntime to benefit, risk"]
    B --> C["Score strategic\nimportance separately\nfrom pure financial return"]
    C --> D["Rank by a blended view\nof NPV/ROI + strategic fit + risk"]
    D --> E["Allocate capital to\nhighest-ranked proposals\nuntil budget exhausted"]
    E --> F["Document why\nrejected proposals\nwere rejected"]
    F --> G["Document assumptions\nthat could invalidate\nthe decision"]
```

A good capital allocation decision is never a single formula — it blends **quantitative return** with **strategic importance**, **risk**, and **reversibility** (see Week 12 for more on reversible vs. irreversible decisions).

---

## 4. Worked Assignment — €500,000 Capital Allocation as CTO

**Scenario:** As CTO of VerifAI (the fictional AI agent evaluation company from Weeks 1–2), you have **€500,000** available for investment. Five proposals compete for this budget.

### 4.1 Proposal evaluation table

| Proposal | Initial Investment | Expected Annual Return | Time to Realize Benefit | Operational Risk | Strategic Importance |
|---|---:|---:|---|---|---|
| **1. Build AI evaluation platform (core product)** | €200,000 | €150,000/yr in new ARR enabled | 6–9 months | Medium (execution risk) | **Very High** — this *is* the product |
| **2. Hire 5 additional engineers** | €400,000/yr (fully loaded, ongoing) | Enables Proposal 1 and future roadmap | 3–6 months to ramp | Medium (hiring/ramp risk) | High — but mostly an *enabler*, not a standalone return |
| **3. Improve infrastructure efficiency** | €80,000 | €60,000/yr in reduced cloud costs (raises gross margin) | 2–3 months | Low | Medium — directly improves unit economics from Week 2 |
| **4. Launch in two additional European markets** | €150,000 | €90,000/yr in new ARR (uncertain) | 9–12 months | High (market/demand risk) | Medium — optionality, but unproven demand |
| **5. Invest in enterprise sales** | €180,000/yr (ongoing) | €250,000/yr in new ARR (if hires perform) | 6–12 months | Medium-High (sales ramp is unpredictable) | High — directly drives the growth engine |

### 4.2 Simple ROI / payback pass

| Proposal | Approx. 1-year ROI | Approx. payback |
|---|---:|---|
| 1. Eval platform | 75% (150k/200k) | ~16 months |
| 3. Infra efficiency | 75% (60k/80k) | ~16 months |
| 5. Enterprise sales | 39% (250k/180k minus investment, recurring cost) | ~9 months if ramp succeeds, longer if not |
| 2. Hire 5 engineers | N/A — not a standalone revenue generator, evaluate as enabler cost | — |
| 4. New markets | 60% (90k/150k) | ~20 months, high uncertainty |

### 4.3 Reasoned allocation of €500,000

Given a single €500,000 pool (treating proposal 2 and 5 as partially-fundable ongoing commitments rather than one-time spends, and assuming the budget funds roughly a year of runway for ongoing items):

| Priority | Proposal | Allocation | Rationale |
|---|---|---:|---|
| 1 | Build AI evaluation platform | €200,000 | Highest strategic importance — it is the core product; without it, nothing else matters. Clear, direct link between investment and new ARR. |
| 2 | Improve infrastructure efficiency | €80,000 | Fast payback, low risk, directly improves gross margin (ties back to Week 2's unit economics) — a "free win" that should almost always be funded before riskier bets. |
| 3 | Invest in enterprise sales (partial year) | €180,000 | Highest absolute return potential and directly drives the growth engine identified as under-utilized in Week 2 (LTV:CAC was 20:1 — there is room to spend more on acquisition). Funded at a reduced/partial level to manage ramp risk. |
| 4 | Hire 5 additional engineers | €40,000 (partial, e.g., 1 hire this period) | Rather than fully funding 5 hires now, fund 1 immediately tied to Proposal 1's roadmap, and revisit the remaining 4 hires once the evaluation platform and sales investment show traction — reduces risk of over-hiring ahead of revenue. |
| **Total** | | **€500,000** | |

**Rejected / deferred: Proposal 4 (new European markets).** Rationale: highest operational risk, longest and most uncertain time to benefit, and — critically — **premature given the company hasn't yet proven it can efficiently sell in its home market.** Opportunity cost framing: expanding into new markets before nailing the core product and sales motion in the first market risks spreading a small team too thin, with a real chance the €150,000 generates far less than the modeled €90,000/year. This is the clearest illustration of opportunity cost in the whole exercise — it isn't a bad idea on its own, it's a worse idea *right now* than the four other claims on the same capital.

### 4.4 Assumptions that could invalidate this decision

| Assumption | If wrong, impact |
|---|---|
| The evaluation platform build stays within 6–9 months and €200,000 | A 50% engineering overrun would eat into the funds reserved for sales and the new hire, forcing a re-prioritization mid-year |
| Enterprise sales hires ramp to productivity within 6 months | If ramp takes 12+ months (common in enterprise sales), the €250,000 projected ARR return shrinks significantly and payback stretches well past a year |
| Infrastructure efficiency savings of €60,000/yr are achievable without degrading reliability | Cutting costs too aggressively could increase downtime/incidents, damaging the product's core value proposition (reliability/observability) — ironic given VerifAI's own business is about AI reliability |
| No major competitor launches a comparable product in the next 9 months | A competitive threat could force faster, more expensive execution on Proposal 1, or make the European expansion (Proposal 4) more urgent than currently modeled |

---

## 📘 Practical Assignment

Using the scenario above (or your own numbers), produce:

1. A table evaluating all five proposals on: initial investment, expected annual return, time to realize benefit, operational risk, strategic importance, long-term benefit.
2. A ranked list of the five investments with your reasoning.
3. Your allocation of the full €500,000 (or your own hypothetical pool) across the proposals.
4. A written explanation of why you rejected or deferred the lowest-ranked proposal(s), explicitly invoking **opportunity cost**.
5. A list of the assumptions most likely to invalidate your decision, and what you would monitor to catch it early.

**Deliverable:** `portfolio/03-capital-allocation-decision.xlsx` — one tab with the evaluation table, one tab with your allocation and rationale, one tab listing key assumptions/risks.

---

## ✅ Self-Test

1. Why might a company prefer OpEx (e.g. cloud compute) over CapEx (buying servers) even if the total 3-year cost is similar?
2. A project pays back in 14 months using simple payback period. Why might it still have negative NPV?
3. What is opportunity cost, in your own words, applied to a personal (non-business) example?
4. Why should a riskier investment be evaluated with a *higher* discount rate than a safer one?
5. In the worked example, why was the new-markets proposal deferred even though its ROI (60%) wasn't the worst on paper?

<details>
<summary><b>Click to reveal answers</b></summary>

1. OpEx is flexible and scales down if the business contracts (no stranded asset), preserves cash/credit capacity, and avoids the operational burden of owning and maintaining physical infrastructure — valuable in a market (AI infra) that changes quickly, where owned hardware can become obsolete.
2. Payback period ignores the time value of money and anything that happens after the payback point — a project can pay back its capital in 14 months but still generate cash flows, when discounted at the company's cost of capital, that sum to less than the initial investment (particularly if most of the "payback" happens via meaningfully delayed cash flows or the discount rate is high due to risk).
3. Any valid example showing a forgone alternative is acceptable — e.g., "the opportunity cost of spending Saturday studying for this programme is the leisure time or other errands I didn't do instead."
4. A higher discount rate compensates for the greater uncertainty of the projected cash flows actually materializing — discounting riskier, less certain future cash flows more heavily reduces their present value, appropriately penalizing speculative bets relative to safer, more certain ones.
5. Because ROI/payback alone don't capture *strategic sequencing* and risk — the new-markets bet depended on unproven demand and would compete for the same limited management attention and capital as higher-confidence, foundational investments (core product, sales engine) that hadn't yet been proven. Opportunity cost meant funding it now would likely come at the expense of a higher-probability, more foundational win.

</details>

---

## 📚 Resources

- [NYU Stern — Corporate Finance materials](https://pages.stern.nyu.edu/adamodar/New_Home_Page/corpfin.html)
- Book: ***The Outsiders*** — William Thorndike. Case studies of CEOs renowned specifically for capital allocation discipline (Henry Singleton, Katharine Graham, and others) — read this week with a focus on how they said "no" to seemingly attractive investments.

---

## 🏁 Phase 1 Milestone Check

By completing Weeks 1–3, you should now be able to:
- Read a company's three financial statements and explain their relationship to each other.
- Build and interpret a SaaS unit economics model (MRR, ARR, CAC, LTV, churn, payback).
- Evaluate and rank competing capital investments using ROI, payback, NPV, and opportunity cost, and defend a capital allocation decision in front of a skeptical stakeholder.

**Reassess yourself (see [TRACKER.md](../../TRACKER.md)):** Financial literacy — baseline 1/5, target 3/5. Can you now explain, unprompted, why a profitable company could run out of cash, and why a 20:1 LTV:CAC ratio might mean you're under-investing in growth?

---

## ➡️ Next: [Phase 2, Week 4 — Strategy and Competitive Advantage](../phase-2-strategic-thinking/week-04-strategy-competitive-advantage.md)

With financial fluency established, Phase 2 moves from "can the business sustain itself financially?" to "is this the *right* business to be building, and why would it win?"
