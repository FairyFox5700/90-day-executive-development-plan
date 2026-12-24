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

![Flow diagram showing the progression from Strategy down to Objectives, down to Key Results, down to Initiatives, each box annotated with a short description of its characteristics](assets/week05-strategy-to-okrs-flow.png)

### 1.1 Anatomy of a good OKR

| Component | Rules of thumb |
|---|---|
| **Objective** | Qualitative, memorable, inspiring. Answers "what do we want to achieve?" Should not itself be a number. |
| **Key Results** | 2–4 per objective. Quantitative and verifiable — a neutral third party should be able to look at the data and agree whether it was hit, with no room for subjective interpretation. |
| **Initiatives** | The specific projects/work that are *hypothesized* to move the key results — these can change mid-quarter if they're not working, without changing the KR itself. |

**Common OKR mistake:** writing key results that are actually just a list of tasks ("ship feature X," "launch campaign Y"). A task being completed is not the same as an outcome being achieved — a feature can ship and move zero customer behavior. Good key results measure the *outcome*, and initiatives are the *bets* on how to get there.

![Side-by-side comparison table of three task-disguised-as-key-result examples against their corresponding true outcome-based key result equivalents](assets/week05-task-vs-outcome-kr.png)

### 1.2 Sandbagging vs. Sniping — Two Common OKR-Setting Anti-Patterns

Beyond the "task disguised as a KR" mistake, two subtler anti-patterns show up almost every planning cycle, and they pull in opposite directions:

- **Sandbagging** — deliberately setting a target you are already confident you'll hit (or have nearly hit already), so the team looks good at review time with minimal risk. A sales leader who sets "close 5 enterprise contracts" when the team already has 4 in late-stage negotiation is sandbagging — the KR measures almost nothing about future effort. The tell: a KR that would be achieved even if the team did *less* work than last quarter.
- **Sniping** — setting a target so aggressive it's effectively a lottery ticket, often to appear ambitious to leadership or to pre-justify an eventual miss as "ambitious stretch goals." The tell: a KR that requires several independent best-case assumptions to simultaneously hold true, with no credible plan behind it — it was chosen for how it sounds in a review meeting, not because anyone believes it's achievable.

Both anti-patterns have the same root cause: OKRs are being set to manage *perception of the team*, rather than to genuinely calibrate effort against a real diagnosis. The practical defense is the same question asked from Week 4: can you explain *why* this specific number, given this specific diagnosis and this specific set of initiatives — not "it sounded about right" or "it's what we said we'd do last year." A healthy OKR typically has roughly a 50–70% chance of being fully hit if the team executes well; much higher than that and you're sandbagging, much lower and you're sniping.

---

## 2. Worked Example — VerifAI's Annual Strategy and OKRs

Continuing the kernel from Week 4 (focus on regulated-industry agent evaluation), here is a full annual OKR set.

![Branch diagram showing VerifAI's Annual OKRs root node branching into three objectives: Product-Market Fit with 3 key results about design partners NPS and net revenue retention; Reliable Platform with 3 key results about uptime latency and SOC 2 audit; and Repeatable Acquisition with 3 key results about CAC payback qualified leads and sales playbook](assets/week05-annual-okrs-branches.png)

This diagram is a one-glance summary of the full annual bet: three objectives, each anchored by exactly three verifiable key results. Before reading the detailed tables below, use this picture to sanity-check the overall shape of the plan — if your own company's OKR set can't be summarized this cleanly in one diagram, that's usually a sign there are too many objectives, or that some "key results" are really just task lists in disguise.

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

![Flow diagram showing the objective dependency chain: Obj 2 Reliable Platform as a prerequisite for enterprise trust, feeding into Obj 1 Product-Market Fit which is blocked without platform trust, which in turn feeds Obj 3 Repeatable Acquisition via reference customers](assets/week05-objective-dependency-chain.png)

This diagram matters because it reveals a real **resourcing conflict**: the same engineering team is needed for both design-partner feature requests (Objective 1) and platform reliability/SOC 2 work (Objective 2). A credible annual plan must name this conflict explicitly and decide a sequencing or hiring response — rather than pretending both objectives can be fully resourced simultaneously with the current headcount.

---

## 3. Leading vs. Lagging Indicators

| | Leading Indicators | Lagging Indicators |
|---|---|---|
| **Definition** | Predictive signals that move *before* the outcome and that you can still act on | Outcome measures that confirm *after the fact* whether you succeeded |
| **Characteristic** | Influenceable in the short term | Often influenceable only in the long term, by the time you see it, it may be too late to change course for that period |
| **VerifAI examples** | Number of design-partner discovery calls booked; number of feature requests converted into shipped features within 2 weeks; outbound reply rate | ARR; NPS; Net Revenue Retention; SOC 2 audit pass/fail |

**Why this distinction matters operationally:** a management team that only tracks lagging indicators (like quarterly ARR) finds out they're off-track *after* the quarter is already lost. Tracking the right leading indicators (like weekly qualified-lead volume, or design-partner call cadence) lets you intervene **while there's still time to change the outcome.**

![Line chart over a 12-week quarter showing two series: a weekly leading indicator of qualified leads per week trending steadily upward from 8 to 24, and a lagging indicator of cumulative quarter ARR that stays flat at zero until it jumps to 32 thousand euros only at week 12 when the quarter closes](assets/week05-leading-lagging-indicators.png)

**A concrete illustrative scenario for reading this chart:** imagine the qualified-leads-per-week line (leading indicator) rising steadily from 8 in week 1 to 24 by week 12 — a clear, visible, actionable upward trend by around week 4 or 5. Meanwhile the cumulative-quarter-ARR line (lagging indicator) reports exactly €0 for eleven straight weeks, because enterprise deals in the regulated-industry pipeline take the full quarter to close, and only "land" — all at once — in week 12, when it confirms €32k of new ARR. A team watching *only* the ARR line has no information at all until the quarter is essentially over; a team watching the leads line could have noticed a dip or plateau in week 3 or 4 and adjusted outbound effort immediately, days or weeks before it would have shown up in ARR. This is precisely why leading indicators earn a place in a weekly review even though the lagging indicator is the number that ultimately "counts."

---

> ⚠️ **Common Mistakes with OKRs**
>
> - **Writing tasks and calling them Key Results.** Covered above — the single most common failure, and the easiest to self-audit by asking "could this be 100% complete and move zero customer behavior?"
> - **Sandbagging or sniping targets** (see Section 1.2) — both quietly convert OKRs from a calibration tool into a performance-theater exercise.
> - **Too many objectives.** Three well-chosen objectives with three Key Results each (as in VerifAI's example) is already a stretch for most organizations to resource; seven or eight objectives usually means nothing is actually prioritized.
> - **Only reviewing OKRs once a quarter.** By the time a quarterly review reveals a miss, there is no time left in the quarter to course-correct — see the cadence pyramid in Section 6 below.
> - **Treating the Key Result as untouchable even when the initiative clearly isn't working.** Initiatives should be swapped freely mid-quarter if they aren't moving the KR; the KR itself should only change if the underlying strategic diagnosis has genuinely changed.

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

![Horizontal bar chart of the 10-project prioritization matrix total scores sorted in descending order, with the top two scores shown in green for fund these, the bottom score shown in coral for defer this, and the remaining scores shown in grey](assets/week05-prioritization-scores.png)

**Reading the result:** Projects 6 and 8 (design-partner audit export, sales playbook documentation) score highest — both are cheap/fast, low-risk, and tightly aligned with the regulated-industry strategy. Project 9 (non-regulated market expansion) scores lowest, consistent with Week 4's strategic diagnosis that this isn't yet the right bet. This is exactly the kind of explicit, defensible prioritization that should drive the roadmap — not whichever stakeholder has the most political capital that quarter. Notice also that the chart deliberately highlights only the clear winners and the clear loser; the middle of the pack (scores 16–21) is intentionally left grey, because small score differences in that range shouldn't be over-interpreted as precise rankings — the scoring model is a forcing function for discussion, not a formula precise to the single point.

### 4.3 Mid-Quarter OKR Check-In — A Worked Example

Halfway through the quarter (week 6 of 12), suppose the team reviews KR2 under Objective 2 ("reduce average evaluation latency from 8s to under 2s") and finds latency currently sitting at 6.5s — barely moved from the 8s starting point, well behind the pace needed to hit 2s by quarter-end. Here is the concrete sequence a disciplined team follows:

1. **Diagnose before reacting.** Is the KR off-track because the *initiative* chosen (e.g., a caching layer rewrite) isn't working, or because the *target* itself was never realistic given current resourcing? These require different responses.
2. **If the initiative is the problem:** change the initiative, not the KR. For example, abandon the caching rewrite in favor of a narrower, faster win (e.g., batching evaluation calls), and redeploy the same engineers — the 2s commitment stays intact.
3. **If the target itself was unrealistic:** say so explicitly, in writing, at the check-in — don't quietly let the quarter end with a miss nobody acknowledged. A credible team might revise down to "4s by quarter-end, with a committed plan to reach 2s next quarter" — this is not the same as moving the goalposts after the fact; it is naming a planning error honestly, mid-course, while there's still time to act on the correction.
4. **Never just hope.** "We'll probably catch up" with no changed initiative and no changed resourcing is the single most common failure mode at the halfway check-in — if nothing about the plan changes, the second half of the quarter will look exactly like the first half.

---

## 5. Strategic Trade-offs — Making Them Explicit

A mature strategic plan names its trade-offs directly rather than implying "we can do everything." Example trade-offs forced by the OKRs above:

| Trade-off | What's chosen | What's explicitly deprioritized |
|---|---|---|
| Depth vs. breadth of customer segments | Deep focus on regulated industries | Broader, faster-growing but lower-trust segments (e.g., consumer AI startups) |
| Platform investment vs. feature velocity | SOC 2 + latency work funded this year | Some customer-requested features will wait, even if vocal customers are unhappy |
| Sales hiring vs. runway | Fund 2 sales hires conservatively | Can't yet afford a full outbound team — growth will be slower in exchange for capital efficiency |

---

## 6. The OKR Review Cadence

OKRs fail almost as often from a broken *review rhythm* as from badly-written Key Results. Each cadence layer below answers a different question and catches different kinds of drift — skipping a layer (especially the weekly one) is how teams discover a missed quarter only when it's already over.

![Pyramid diagram of the OKR review cadence from top to bottom: Weekly tactical check-ins on leading indicators, Monthly operational review of key result progress, Quarterly OKR grading and re-planning, Annual strategy refresh and objective reset](assets/week05-cadence-pyramid.png)

Read this pyramid as a nesting structure, not a strict hierarchy of importance: the **weekly** layer is where leading indicators are inspected and tactical course-corrections happen (as in the Section 4.3 worked example above); the **monthly** layer rolls those weeks up into a progress check against each Key Result's target trajectory; the **quarterly** layer is where OKRs are formally graded (commonly 0.0–1.0, with 0.6–0.7 considered a healthy, well-calibrated hit for an ambitious OKR) and the next quarter's OKRs are set; and the **annual** layer is where the Week 4 strategic kernel itself is revisited — not just the OKRs under it. A team that only ever meets at the quarterly layer is, by construction, incapable of catching an off-track KR with enough runway left in the quarter to fix it.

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
6. What is the difference between "sandbagging" and "sniping" an OKR target, and what single question helps you catch both?
7. A Key Result is at 6.5s against an 8s-to-2s latency target, halfway through the quarter. Walk through the correct sequence of steps before deciding whether to change the initiative, the target, or neither.
8. Why does only reviewing OKRs once a quarter make the mid-quarter check-in in Section 4.3 impossible, and which cadence layer is specifically responsible for catching an off-track KR while there's still time to act?

<details>
<summary><b>Click to reveal answers</b></summary>

1. It describes a task/output, not an outcome — it can be fully completed while moving zero customer behavior. Rewrite: "Increase self-serve signup-to-active conversion from 12% to 20%."
2. E.g., weekly qualified-lead volume (leading) predicts quarterly new ARR (lagging); design-partner call cadence (leading) predicts signed design-partner count (lagging).
3. Because the key result represents the *outcome you're committed to*; if an initiative isn't moving that outcome, the fix is to try a different initiative, not to quietly redefine success. Changing the KR itself erodes the discipline OKRs are meant to enforce.
4. Low strategic alignment with the diagnosed guiding policy (regulated-industry focus from Week 4), low business impact given current stage, and high risk relative to proven, higher-scoring alternatives — opportunity cost again: capacity spent here is capacity not spent on higher-confidence bets.
5. Any honest, specific answer is valid — the goal is practising the habit of naming trade-offs rather than pretending resources are unlimited.
6. Sandbagging is setting a target you're already confident you'll hit with minimal effort (it would be met even with less work than last period); sniping is setting a target so aggressive it requires multiple best-case assumptions to simultaneously hold, chosen more to sound ambitious than to be achievable. The diagnostic question: "would this target still require genuinely more/better effort than we're already putting in, and do we have a credible (not lottery-ticket) plan to hit it?"
7. First diagnose whether the initiative (e.g. a caching rewrite) isn't working, or whether the original target was never realistic given resourcing — these require different fixes. If it's the initiative, swap it for a different approach while keeping the 2s commitment. If the target itself was unrealistic, say so explicitly in writing at the check-in and propose a revised, honest interim target with a credible plan to still reach the original goal later — rather than silently hoping the second half of the quarter looks different from the first with no actual change.
8. A quarterly-only cadence means the team only learns a KR is off-track after the quarter has already ended, by which point there is zero time left to influence that quarter's result. The **weekly** layer of the cadence pyramid is specifically responsible for catching drift early enough that a course-correction (changed initiative, reallocated effort) can still change the outcome.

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
