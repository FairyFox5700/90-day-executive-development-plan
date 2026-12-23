# Week 5 — Strategic Planning and Execution (OKRs)

**Phase 2: Strategic Thinking · Week 5 of 12**

> "Ideas are easy. Execution is everything." — John Doerr, *Measure What Matters*

---

## 🎯 Learning Objectives

| # | Objective |
|---|---|
| 1 | Translate strategy into measurable **Objectives and Key Results (OKRs)** |
| 2 | Learn to prioritize competing projects with a structured scoring method |
| 3 | Understand resource allocation and dependency mapping across objectives |
| 4 | Distinguish **leading indicators** from **lagging indicators** |
| 5 | Understand strategic trade-offs and make them explicit rather than implicit |

**Time budget:** 3 hours

---

## 1. From Strategy to OKRs

Week 4 established the **what and why** (diagnosis, guiding policy, coherent actions). This week covers the **how we'll know it's working** — the measurement and execution layer.

```mermaid
flowchart LR
    S["Strategy\n(Week 4)"] --> O["Objectives\n(qualitative, inspiring,\ntime-bound)"]
    O --> KR["Key Results\n(quantitative, measurable,\nverifiable)"]
    KR --> I["Initiatives\n(the actual projects/work\nthat moves the KRs)"]
```

### 1.1 Anatomy of a good OKR

| Component | Rules of thumb |
|---|---|
| **Objective** | Qualitative, memorable, inspiring. Answers "what do we want to achieve?" Should not itself be a number. |
| **Key Results** | 2–4 per objective. Quantitative and verifiable — a neutral third party should be able to look at the data and agree whether it was hit, with no room for subjective interpretation. |
| **Initiatives** | The specific projects/work that are *hypothesized* to move the key results — these can change mid-quarter if they're not working, without changing the KR itself. |

**Common OKR mistake:** writing key results that are actually just a list of tasks ("ship feature X," "launch campaign Y"). A task being completed is not the same as an outcome being achieved — a feature can ship and move zero customer behavior. Good key results measure the *outcome*, and initiatives are the *bets* on how to get there.

| ❌ Task disguised as a Key Result | ✅ True outcome-based Key Result |
|---|---|
| "Ship the new onboarding flow" | "Increase self-serve signup-to-active-customer conversion from 12% to 20%" |
| "Launch enterprise pricing tier" | "Close 5 enterprise contracts at the new pricing tier" |
| "Hire 3 sales reps" | "Generate €150,000 in net-new ARR from outbound sales" |

---

## 2. Worked Example — VerifAI's Annual Strategy and OKRs

Continuing the kernel from Week 4 (focus on regulated-industry agent evaluation), here is a full annual OKR set.

### Objective 1: Achieve product-market fit in regulated-industry agent evaluation

| Key Result | Target | Owner |
|---|---|---|
| KR1 | Sign 5 paying design-partner customers in regulated industries (finance, healthcare, legal) | Head of Sales |
| KR2 | Achieve Net Promoter Score (NPS) ≥ 40 among design partners | Head of Product |
| KR3 | Reach Net Revenue Retention ≥ 100% among first-cohort customers by year-end | CEO / CRO |

- **Required resources:** 2 founding sales hires, 1 customer success hire, dedicated engineering capacity for design-partner feedback loops.
- **Quarterly milestones:** Q1 — sign first 2 design partners; Q2 — sign 3 more + ship top 3 requested features; Q3 — measure NPS and retention; Q4 — convert design partners to standard contracts.
- **Risks:** regulated-industry sales cycles are long (6–12 months) — Q1/Q2 milestones may slip; design partners may request highly custom features that don't generalize.
- **Progress measurement:** weekly pipeline review; monthly customer health scorecard.

### Objective 2: Build a scalable and reliable platform

| Key Result | Target | Owner |
|---|---|---|
| KR1 | Platform uptime ≥ 99.9% measured monthly | Head of Engineering (Infra) |
| KR2 | Reduce average evaluation latency from 8s to under 2s per agent trace | Principal Engineer |
| KR3 | Pass SOC 2 Type I audit | CTO |

- **Required resources:** 1 infrastructure/reliability engineer hire, external SOC 2 auditor budget.
- **Quarterly milestones:** Q1 — begin SOC 2 readiness; Q2 — complete latency optimization; Q3 — SOC 2 Type I audit; Q4 — SOC 2 Type II readiness begins.
- **Risks:** SOC 2 process typically takes longer than engineering teams estimate; latency work may compete for the same engineers needed for Objective 1's design-partner features.
- **Progress measurement:** uptime/latency dashboards reviewed weekly; audit milestones tracked monthly with external auditor.

### Objective 3: Establish a repeatable customer acquisition process

| Key Result | Target | Owner |
|---|---|---|
| KR1 | Reduce CAC payback period from current baseline to under 12 months | Head of Marketing |
| KR2 | Generate 50 qualified enterprise leads per quarter from outbound + content | Head of Marketing |
| KR3 | Document and validate a repeatable sales playbook used by 2+ reps independently | Head of Sales |

- **Required resources:** marketing budget increase, sales enablement content, CRM/tooling investment.
- **Quarterly milestones:** Q1 — baseline current funnel metrics; Q2 — launch outbound motion; Q3 — validate playbook with 2nd sales hire; Q4 — achieve target CAC payback.
- **Risks:** a repeatable playbook may not emerge if the first sales hire's success is personality-driven rather than process-driven — the team must explicitly test for this by handing the playbook to a second person.
- **Progress measurement:** monthly funnel and CAC payback reporting; quarterly playbook replication test.

### Dependency map across objectives

```mermaid
flowchart TD
    O1["Obj 1: Product-Market Fit"] -->|"depends on"| O2["Obj 2: Reliable Platform\n(uptime/latency/SOC2 needed\nto win regulated customers)"]
    O1 -->|"feeds"| O3["Obj 3: Repeatable Acquisition\n(design partners become\nreference customers)"]
    O2 -->|"blocks"| O1
```

This diagram matters because it reveals a real **resourcing conflict**: the same engineering team is needed for both design-partner feature requests (Objective 1) and platform reliability/SOC 2 work (Objective 2). A credible annual plan must name this conflict explicitly and decide a sequencing or hiring response — rather than pretending both objectives can be fully resourced simultaneously with the current headcount.

---

## 3. Leading vs. Lagging Indicators

| | Leading Indicators | Lagging Indicators |
|---|---|---|
| **Definition** | Predictive signals that move *before* the outcome and that you can still act on | Outcome measures that confirm *after the fact* whether you succeeded |
| **Characteristic** | Influenceable in the short term | Often influenceable only in the long term, by the time you see it, it may be too late to change course for that period |
| **VerifAI examples** | Number of design-partner discovery calls booked; number of feature requests converted into shipped features within 2 weeks; outbound reply rate | ARR; NPS; Net Revenue Retention; SOC 2 audit pass/fail |

**Why this distinction matters operationally:** a management team that only tracks lagging indicators (like quarterly ARR) finds out they're off-track *after* the quarter is already lost. Tracking the right leading indicators (like weekly qualified-lead volume, or design-partner call cadence) lets you intervene **while there's still time to change the outcome.**

```mermaid
flowchart LR
    L1["Leading Indicator\n(e.g. qualified leads/week)"] -->|"predicts, with lag"| LG["Lagging Indicator\n(e.g. quarterly ARR)"]
    L1 -->|"actionable NOW"| ACT["Course-correct\nthis week"]
    LG -->|"only visible AFTER\nthe period ends"| TOO_LATE["Too late to change\nthis period's result"]
```

---

## 4. Prioritization Matrix for Competing Projects

With limited engineering and go-to-market capacity, not every good idea can be funded. A simple, defensible scoring framework (a lightweight RICE/ICE hybrid) forces explicit trade-offs instead of prioritizing by whoever argues loudest.

### 4.1 Scoring dimensions

| Dimension | Scale | Question |
|---|---|---|
| **Business Impact** | 1–5 | How much does this move a key strategic metric (ARR, retention, margin)? |
| **Customer Value** | 1–5 | How much do customers (or prospects) explicitly want this? |
| **Cost** | 1–5 (5 = cheapest) | How much engineering/GTM effort does this consume, inverted so higher = better |
| **Implementation Time** | 1–5 (5 = fastest) | How quickly can this be delivered, inverted so higher = better |
| **Risk** | 1–5 (5 = lowest risk) | How likely is this to fail or backfire, inverted so higher = better |
| **Strategic Alignment** | 1–5 | How directly does this serve the Week 4 guiding policy (regulated-industry focus)? |

### 4.2 Worked prioritization of 10 hypothetical projects

| # | Project | Business Impact | Customer Value | Cost (inv.) | Time (inv.) | Risk (inv.) | Strategic Alignment | **Total** |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | SOC 2 Type I certification | 4 | 4 | 2 | 2 | 4 | 5 | **21** |
| 2 | Automated policy-violation detection engine | 5 | 5 | 2 | 2 | 3 | 5 | **22** |
| 3 | Self-serve signup flow | 2 | 2 | 3 | 3 | 4 | 2 | **16** |
| 4 | Latency optimization (8s → 2s) | 3 | 4 | 3 | 3 | 4 | 4 | **21** |
| 5 | Generic LLM-as-judge integration | 2 | 3 | 4 | 4 | 3 | 1 | **17** |
| 6 | Design-partner custom audit export feature | 4 | 5 | 3 | 4 | 4 | 5 | **25** |
| 7 | Multi-language support | 1 | 2 | 2 | 2 | 4 | 2 | **13** |
| 8 | Outbound sales playbook documentation | 3 | 3 | 5 | 5 | 5 | 4 | **25** |
| 9 | New market expansion (non-regulated verticals) | 2 | 2 | 2 | 2 | 2 | 1 | **11** |
| 10 | Reduce cloud infra cost (margin improvement) | 3 | 1 | 4 | 4 | 5 | 3 | **20** |

**Reading the result:** Projects 6 and 8 (design-partner audit export, sales playbook documentation) score highest — both are cheap/fast, low-risk, and tightly aligned with the regulated-industry strategy. Project 9 (non-regulated market expansion) scores lowest, consistent with Week 4's strategic diagnosis that this isn't yet the right bet. This is exactly the kind of explicit, defensible prioritization that should drive the roadmap — not whichever stakeholder has the most political capital that quarter.

---

## 5. Strategic Trade-offs — Making Them Explicit

A mature strategic plan names its trade-offs directly rather than implying "we can do everything." Example trade-offs forced by the OKRs above:

| Trade-off | What's chosen | What's explicitly deprioritized |
|---|---|---|
| Depth vs. breadth of customer segments | Deep focus on regulated industries | Broader, faster-growing but lower-trust segments (e.g., consumer AI startups) |
| Platform investment vs. feature velocity | SOC 2 + latency work funded this year | Some customer-requested features will wait, even if vocal customers are unhappy |
| Sales hiring vs. runway | Fund 2 sales hires conservatively | Can't yet afford a full outbound team — growth will be slower in exchange for capital efficiency |

---

## 📘 Practical Assignment

Create an annual strategy for your AI company (VerifAI or your own) with the three objectives given:
1. Achieve product-market fit.
2. Build a scalable and reliable platform.
3. Establish a repeatable customer acquisition process.

For each objective:
- Define three measurable key results (apply the "outcome, not task" test from Section 1.1).
- Identify required resources.
- Assign an owner.
- Define quarterly milestones.
- Identify risks.
- Define how progress will be measured (and name at least one **leading** indicator per objective).

Then build a **prioritization matrix for ten potential projects** using the six scoring dimensions above, and write a short paragraph on which projects you'd defer and why, explicitly connecting back to your Week 4 strategy.

**Deliverable:** `portfolio/05-company-strategy-and-okr.pdf`

---

## ✅ Self-Test

1. What's wrong with the key result "Ship the new onboarding flow"? How would you rewrite it?
2. Give an example of a leading indicator and the lagging indicator it predicts.
3. Why should initiatives (not key results) be the thing that changes when something isn't working?
4. In the worked prioritization table, why did "New market expansion" score lowest despite being a legitimate growth idea?
5. Name one real trade-off your own team/organization is implicitly making without stating it explicitly.

<details>
<summary><b>Click to reveal answers</b></summary>

1. It describes a task/output, not an outcome — it can be fully completed while moving zero customer behavior. Rewrite: "Increase self-serve signup-to-active conversion from 12% to 20%."
2. E.g., weekly qualified-lead volume (leading) predicts quarterly new ARR (lagging); design-partner call cadence (leading) predicts signed design-partner count (lagging).
3. Because the key result represents the *outcome you're committed to*; if an initiative isn't moving that outcome, the fix is to try a different initiative, not to quietly redefine success. Changing the KR itself erodes the discipline OKRs are meant to enforce.
4. Low strategic alignment with the diagnosed guiding policy (regulated-industry focus from Week 4), low business impact given current stage, and high risk relative to proven, higher-scoring alternatives — opportunity cost again: capacity spent here is capacity not spent on higher-confidence bets.
5. Any honest, specific answer is valid — the goal is practising the habit of naming trade-offs rather than pretending resources are unlimited.

</details>

---

## 📚 Resources

- Book: ***Playing to Win*** — A.G. Lafley and Roger Martin. Focus on the "Where to Play / How to Win" cascade this week.
- [WhatMatters.com](https://www.whatmatters.com/) — John Doerr's free OKR resource hub, including real company examples (Google, Intuit, and others).
- [MIT OpenCourseWare](https://ocw.mit.edu/) — free strategy and operations courses.

---

## 🏁 Phase 2 Milestone Check

By completing Weeks 4–5, you should be able to: diagnose a market and articulate a genuine strategic kernel; identify sources of durable competitive advantage; translate strategy into outcome-based OKRs; distinguish leading from lagging indicators; and defensibly prioritize competing projects using an explicit scoring framework rather than intuition alone.

**Reassess yourself (see [TRACKER.md](../../TRACKER.md)):** Strategic thinking — baseline 2/5, target 3/5.

---

## ➡️ Next: [Phase 3, Week 6 — Leadership and Team Management](../phase-3-leadership/week-06-leadership-delegation.md)

With a strategy and execution framework in place, Phase 3 covers how to build the organization and leadership practices needed to actually execute it.
