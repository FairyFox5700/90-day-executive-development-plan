# Week 12 — Executive Decisions and Crisis Management

**Phase 6: Executive Decision-Making · Week 12 of 12**

> "Thinking in bets means recognizing that there is a difference between the quality of a decision and the quality of its outcome." — Annie Duke, *Thinking in Bets*

---

## 🎯 Learning Objectives

| # | Objective |
|---|---|
| 1 | Understand **decision-making under uncertainty** |
| 2 | Compute and apply **expected value** |
| 3 | Understand structured **risk assessment** |
| 4 | Distinguish **reversible vs. irreversible** decisions |
| 5 | Apply **opportunity cost** at the executive-decision level |
| 6 | Practice **scenario planning** |
| 7 | Practice **crisis management** |
| 8 | Evaluate decisions **independently of their outcomes** |

**Time budget:** 3 hours

---

## 1. Decision-Making Under Uncertainty

### 1.1 Expected Value (EV)

```
Expected Value = Σ (Probability of outcome × Value of outcome)
```

**Worked example:** VerifAI is deciding whether to enter a competitive enterprise deal that requires 3 weeks of dedicated pre-sales engineering effort (opportunity cost: those 3 weeks come from somewhere else).

| Outcome | Probability | Value if it happens |
|---|---:|---:|
| Win the deal | 30% | +€72,000 ARR (1-year contract) |
| Lose, but shorten future sales cycles via learnings | 50% | +€5,000 (intangible value, estimated conservatively) |
| Lose, and damage the pipeline relationship | 20% | −€10,000 (estimated reputational/relationship cost) |

```
EV = (0.30 × €72,000) + (0.50 × €5,000) + (0.20 × −€10,000)
EV = €21,600 + €2,500 − €2,000
EV = €22,100
```

![Waterfall chart showing the expected-value calculation for the enterprise deal: +€21,600 from the 30% win scenario, +€2,500 from the 50% lose-but-learn scenario, -€2,000 from the 20% lose-and-damage-relationship scenario, summing to a total expected value of €22,100](assets/week12-ev-waterfall.png)

The waterfall above makes the arithmetic visible: each probability-weighted outcome is a bar that either adds to or subtracts from the running total, and the final navy bar is the net expected value. Rendering it this way — rather than just the formula — makes it obvious at a glance which single scenario (here, the 30%-probability win) is doing most of the work in the total, which is exactly the kind of sensitivity an executive should interrogate before committing resources.

Compare this €22,100 expected value against the opportunity cost of the 3 weeks of pre-sales engineering time spent elsewhere (e.g., on the design-partner pilots from Week 9) — if that alternative use of time has a higher expected value, the rational choice is to decline the deal, even though a 30% chance of winning sounds appealing in isolation.

### 1.2 Why expected value alone is not enough

Expected value treats a guaranteed €20,000 and a 20% chance of €100,000 (EV = €20,000) as equivalent — but they are not equivalent in practice, because of **variance and ruin risk**. A company with limited cash runway cannot treat a wide-variance bet the same as a sure thing, even at equal expected value, because a bad outcome in the tail could threaten the company's survival. This is why executives must combine expected value with **risk assessment**, not use it in isolation.

### 1.3 Connecting back to Week 3: expected value and NPV are the same idea, viewed differently

Week 3 introduced **Net Present Value (NPV)** for capital allocation decisions: discount a series of future cash flows back to today using a discount rate that reflects risk and the time value of money, then compare the discounted total against the upfront investment. Expected value, as used in this week, and NPV are not two unrelated tools — **NPV is essentially a time-discounted expected value calculation**:

```
NPV = Σ [ Expected cash flow in period t ÷ (1 + discount rate)^t ]  −  Initial investment
```

Each "expected cash flow in period t" in an NPV model is itself frequently an expected value — a probability-weighted estimate of what that period's cash flow will actually be, exactly like the €21,600 / €2,500 / −€2,000 components in Section 1.1's waterfall. The difference is that NPV additionally accounts for *when* those probability-weighted cash flows arrive, discounting value that arrives later more heavily because of opportunity cost and uncertainty compounding over time. A useful executive habit: whenever you see an NPV model, ask "what expected-value assumptions are baked into each period's projected cash flow, and how confident am I in each one?" — the discount rate only correctly prices *time* risk; it does not fix a bad probability estimate for the cash flow itself. Conversely, whenever you compute a single-period expected value (as in Section 1.1), recognize that you are implicitly looking at one slice of what would become a full NPV analysis if the decision played out over multiple periods.

---

## 2. Risk Assessment

### 2.1 A simple risk matrix

![Risk assessment matrix plotting likelihood (x-axis) against impact (y-axis) in four quadrants — Accept (low/low), Mitigate/Insure (low likelihood, high impact), Monitor (high likelihood, low impact), and Avoid/Act Now (high/high) — with four worked examples plotted as points: foundation-model API deprecation in the high/high quadrant, major data breach in the low-likelihood/high-impact quadrant, minor UI bugs in the high-likelihood/low-impact quadrant, and a competitor's minor feature in the low/low quadrant](assets/week12-risk-matrix.png)

Plotting actual risks on the matrix — rather than just describing them in a table — forces precision: you must commit to where on each axis a risk sits, and the visual spacing immediately reveals which risks cluster dangerously in the top-right (avoid/act now) quadrant versus which can be safely deprioritized. Note that the four VerifAI examples below are plotted directly on the chart above as reference points.

| Quadrant | Example (VerifAI context) | Typical response |
|---|---|---|
| High likelihood, high impact | Key foundation-model provider deprecates the API version VerifAI depends on | Must actively mitigate now — build abstraction layers, maintain fallback providers |
| Low likelihood, high impact | A major data breach at a regulated-industry customer traced to VerifAI's platform | Insure/mitigate — strong security posture, incident response plan, appropriate liability insurance |
| High likelihood, low impact | Minor UI bugs reported by beta users | Monitor and triage normally, no special executive attention needed |
| Low likelihood, low impact | A competitor's minor feature announcement with no customer overlap | Accept — not worth management attention |

### 2.2 Common Mistakes in Risk Assessment

> ⚠️ **Common Mistakes**
> - **Confusing "unlikely" with "impossible."** Low-likelihood, high-impact risks (the top-left quadrant) are the ones executives most often under-invest in, precisely because they rarely materialize — until the one time they do, at which point the impact dwarfs years of "it never happened" complacency.
> - **Treating the matrix as a one-time exercise.** Likelihood and impact both drift as the business changes (e.g., a dependency that was low-impact when revenue was small becomes high-impact once an enterprise contract depends on it). Risk assessment should be revisited quarterly, not filed away after one workshop.
> - **Letting the loudest risk dominate attention.** A vivid, recent, or emotionally salient risk (e.g., a competitor's splashy announcement) often gets more executive airtime than a quieter, higher-expected-cost risk sitting in the top-right quadrant. Use the matrix specifically to counteract this availability bias — plot the risk, don't just react to how recently you heard about it.
> - **Skipping the "typical response" column.** Identifying a risk's quadrant is diagnostic, not sufficient — each quadrant implies a *specific* category of action (accept, monitor, mitigate/insure, or avoid/act now), and leaving a high-impact risk merely "monitored" because no one assigned an owner is a common and costly failure mode.

---

## 3. Reversible vs. Irreversible Decisions (One-Way vs. Two-Way Doors)

**The core distinction (popularized by Jeff Bezos as "Type 1 vs. Type 2 decisions"):**

| | Reversible ("Two-Way Door") | Irreversible ("One-Way Door") |
|---|---|---|
| **Definition** | Can be undone or significantly adjusted if wrong, at acceptable cost | Cannot be undone, or undoing it is prohibitively expensive/slow |
| **Appropriate decision speed** | Fast — delegate aggressively, decide with ~70% of desired information, correct course if wrong | Slow and deliberate — gather more information, involve more stakeholders, apply more rigorous analysis |
| **VerifAI examples** | Pricing experiment on the Starter tier for one quarter; A/B testing a landing page; piloting a new outbound sales script | Signing a 3-year enterprise office lease; a priced funding round with specific investor terms; a public product pricing change affecting existing enterprise contracts; an acquisition |

![Decision diagram: a new decision arises, asking whether it can be reversed later at acceptable cost — if yes (two-way door), decide fast, delegate, ~70% information is enough, bias toward action; if no (one-way door), decide slowly, seek more information, involve more stakeholders, apply full risk assessment](assets/week12-decision-door-branch.png)

**Why this distinction is one of the highest-leverage mental models for an executive:** many organizations slow down *every* decision to "one-way door" rigor by default, which is enormously costly in lost speed and opportunity cost (Week 3) for decisions that were actually easily reversible. Conversely, treating a genuinely irreversible decision (e.g., a priced funding round, a key executive hire) with "two-way door" speed is how organizations make their most expensive mistakes. The skill is correctly classifying which type of door you're facing *before* deciding how much process to apply.

### 3.1 Calibrating decision speed in practice

![Bar chart comparing illustrative time spent gathering information (hours) and number of stakeholders consulted for a two-way door decision (2 hours, 1 stakeholder) versus a one-way door decision (20 hours, 5 stakeholders)](assets/week12-door-speed-bar.png)

The chart above makes the speed-calibration point vivid with illustrative figures: a two-way door decision might reasonably take two hours of research and a single stakeholder's sign-off, while a genuinely one-way door decision justifies an order of magnitude more time and roughly five times the stakeholder input. The numbers themselves are illustrative — what matters is the *ratio*. If you find yourself spending 20 hours and convening five stakeholders for a decision you could just as easily reverse next quarter, that is a visible, correctable process failure, and this chart is a useful gut-check to hold up against any decision currently in flight.

---

## 4. Scenario Planning

Rather than a single point forecast, scenario planning explicitly models multiple plausible futures and stress-tests a decision against each.

![Bar chart comparing illustrative projected ARR impact across three Q1 capital allocation scenarios: downside case €100k, base case €300k, upside case €500k](assets/week12-scenario-bar.png)

The three bars above are illustrative figures chosen to be consistent with the qualitative scenario descriptions below — the actual numbers in your own scenario planning should come from your own assumptions, not these placeholders. The value of visualizing the spread is that it makes the *range* of plausible outcomes concrete before you commit capital, rather than anchoring only on the single base-case number.

| Scenario | Key assumption | Implication for VerifAI's Q1 capital allocation (Week 3) |
|---|---|---|
| **Base case** | Design partners convert at expected rate, SOC 2 timeline holds | Proceed with planned €500,000 allocation as modeled |
| **Downside case** | Only 1 of 3 design partners converts; SOC 2 audit slips 2 quarters | Delay the second-phase sales hire investment; reallocate capital toward closing the gap with existing design partners before scaling further |
| **Upside case** | All design partners convert quickly, unprompted inbound interest emerges from the regulated-industry positioning | Accelerate enterprise sales hiring ahead of the original plan; revisit European market expansion (previously deferred in Week 3) sooner than planned |

**Practical discipline:** for each scenario, pre-define **trigger conditions** (specific, observable signals) and **the decision that trigger would activate** — this converts scenario planning from an abstract exercise into an operational early-warning system, directly connected to the leading indicators discussed in Week 5.

### 4.1 Pre-mortem analysis: a sharper, faster companion to scenario planning

Scenario planning (above) models multiple *plausible futures* broadly. **Pre-mortem analysis** is a narrower, more targeted technique popularized by psychologist Gary Klein: before committing to a decision, the team imagines that it is one year in the future, the decision has **already failed**, and then works *backward* to write the story of why. Unlike scenario planning, which spans a range of outcomes (downside/base/upside), a pre-mortem deliberately fixes the outcome at "failure" and interrogates causes — this makes it faster to run (often 20–30 minutes) and is specifically effective at surfacing risks that optimism bias and groupthink tend to suppress in a normal planning discussion, because framing the question as "why did we fail?" rather than "could this fail?" gives permission to voice doubts that might otherwise go unspoken.

![Flow diagram of the five-step pre-mortem technique: imagine failure one year from now, write the story of how it failed, list every possible cause independently, work backward to identify the most likely and preventable causes, then act now to build mitigations into the decision before committing](assets/week12-premortem-flow.png)

**Worked example — applying a pre-mortem to the €1,000,000 strategic investment simulation (Simulation A below):** suppose the team is leaning toward "acquiring a smaller competitor." A pre-mortem exercise one year out might surface failure stories such as:

| Imagined failure story | Underlying cause | Preventable now? |
|---|---|---|
| "The acquired team's two key engineers left within 90 days, and the acquired codebase was effectively undocumented and unmaintainable without them." | No retention packages negotiated as part of the deal; no technical due diligence on code quality/documentation before closing. | Yes — negotiate retention vesting as a deal term; commission a technical due-diligence review before signing. |
| "Customers of the acquired company churned heavily post-acquisition because we rebranded too fast and broke their existing integrations." | No integration/migration plan communicated to the acquired customer base; rebrand timeline driven by internal preference, not customer impact. | Yes — build a 6-month parallel-run migration plan and delay rebranding until integrations are proven stable. |
| "The €1,000,000 was fully spent, but the acquired product line never reached break-even and was quietly shut down 10 months later." | Acquisition price assumed revenue synergies that were never validated with actual customer conversations pre-close. | Yes — validate revenue-synergy assumptions with a small number of reference customer calls before finalizing the price. |

Running this exercise *before* signing converts each imagined failure into a specific, addressable mitigation — exactly the kind of forward-looking discipline a decision journal (Section 6) should capture, since it documents not just what was decided, but what failure modes were explicitly considered and mitigated against at the time.

---

## 5. Crisis Management

### 5.1 A structured crisis response framework

![Flow diagram of the six-phase crisis management framework, from top to bottom: Immediate Response, Responsibility Allocation, Customer Communication, Financial Impact Assessment, Recovery Strategy, and Long-Term Prevention Plan](assets/week12-crisis-flow.png)

This framework is deliberately sequential, not a checklist to execute in parallel: effective customer communication (phase 3) is only credible once the immediate bleeding has stopped and responsibility is clear (phases 1–2), and a long-term prevention plan (phase 6) is only meaningful once the actual financial impact and recovery actions (phases 4–5) are understood. Treating these phases out of order — for example, promising customers a fix timeline before financial and technical impact is actually assessed — is one of the most common ways crisis response erodes trust rather than restoring it.

### 5.2 Worked crisis simulation — VerifAI production incident

**Scenario:** VerifAI's evaluation platform experiences a serious production incident: a bug in the policy-violation detection engine causes false negatives for 6 hours, meaning some genuine compliance violations at customer sites went undetected during that window.

| Phase | Action |
|---|---|
| **1. Immediate response** | Roll back to the last known-good detection model version within the hour; stand up an incident commander (per the Week 7 incident management process); re-run detection retroactively over the affected 6-hour window to identify real impact. |
| **2. Responsibility allocation** | Incident commander owns real-time coordination; Engineering lead for the detection engine owns the technical root cause and fix; Head of Customer Success owns customer communication; CTO is informed immediately and makes the call on any customer-facing disclosure threshold. |
| **3. Customer communication** | Proactively notify every affected customer directly (not waiting for them to discover it), with: what happened, the specific window affected, what VerifAI already knows and doesn't yet know, and what customers should do in the meantime (e.g., manually re-check flagged cases from that window). Avoid vague reassurance — specificity builds more trust than generic apology language. |
| **4. Financial impact assessment** | Estimate contractual/SLA exposure (if any customers have uptime/accuracy SLAs), potential churn risk among affected accounts, and the engineering cost of the fix and the retroactive re-run. |
| **5. Recovery strategy** | Offer affected customers a concrete gesture proportionate to impact (e.g., a service credit, a complimentary extended support review) and a specific commitment on the prevention plan below, with a date. |
| **6. Long-term prevention plan** | Run a blameless postmortem (per Week 7): what allowed this specific bug to reach production undetected? Likely actions: add a regression test covering this exact failure mode, add a canary deployment stage for the detection engine specifically (given its outsized criticality), and reduce the alerting threshold for detection-engine anomalies. |

**The critical leadership behavior throughout:** psychological safety (Week 6) is what determines whether the engineer who introduced the bug surfaces the full truth quickly, or hides/minimizes it out of fear — which directly determines how fast phase 1 (immediate response) can actually happen. This is a direct, practical link between Phase 3's leadership content and crisis competence.

---

## 6. Evaluating Decisions Independently of Outcomes

**The core idea (Annie Duke, *Thinking in Bets*):** a good decision, made with the best available information and sound reasoning, can still produce a bad outcome due to genuine uncertainty — and a bad decision can get lucky and produce a good outcome. Judging decision quality purely by outcome ("resulting") is a common and corrosive bias.

![2x2 matrix plotting decision quality on the x-axis against outcome quality on the y-axis: low decision quality with a good outcome is labeled the resulting trap, high decision quality with a good outcome is labeled deserved success, low decision quality with a bad outcome is labeled deserved failure, and high decision quality with a bad outcome is labeled bad luck](assets/week12-resulting-matrix.png)

Plotting decision quality and outcome quality as independent axes — rather than collapsing them into a single "did it work?" judgment — is the visual core of this week's most important mental model. The quadrant you should distrust most is the top-left: a good outcome from a poor decision process feels like validation, but reinforcing that process is exactly how organizations quietly accumulate hidden risk until a lucky streak ends.

| | Good decision | Bad decision |
|---|---|---|
| **Good outcome** | Deserved success — reinforce the process that led here | "Resulting" trap — got lucky; reinforcing this process would be a mistake |
| **Bad outcome** | Bad luck — the process was still sound, don't abandon it reflexively | Deserved failure — the process needs to change |

The spatial matrix above and the reference table below describe the exact same framework in two complementary forms — the matrix makes the two independent axes (decision quality, outcome quality) visually explicit, while the table is often faster to scan when you're quickly classifying a specific past decision during a retrospective or decision-journal review.

![Reference table showing the self-evaluation framework: good decision plus good outcome equals deserved success, good decision plus bad outcome equals bad luck, bad decision plus good outcome equals the resulting trap, bad decision plus bad outcome equals deserved failure](assets/week12-resulting-table.png)

**Practical discipline:** maintain a **decision journal** (this week's deliverable) that records, *at the time of the decision* — not in hindsight — what was known, what alternatives were considered, what the expected value and risk assessment were, and why the choice was made. Reviewing this later lets you judge the quality of your reasoning honestly, separate from how the dice happened to land.

> ⚠️ **Common Mistakes**
> - **Resulting after a single data point.** One good or bad outcome is rarely enough evidence to confidently reclassify a decision process — look for a pattern across several similar decisions before concluding the process itself (not just this instance) was good or bad.
> - **Writing the decision journal entry after you know the outcome.** A decision journal is only useful if written *before* the outcome is known; retroactively "remembering" that you always had doubts is a well-documented memory distortion (hindsight bias) that defeats the entire purpose of the exercise.
> - **Using "it was a good decision, bad outcome" as an excuse to avoid all accountability.** The bad-luck quadrant is real, but it should not become a reflexive explanation for every disappointing result — genuinely interrogate whether the process was as sound as you're telling yourself it was, ideally with an outside perspective (a mentor, co-founder, or board member) who wasn't invested in the original decision.
> - **Ignoring the deserved-failure quadrant because it's uncomfortable.** It is psychologically easier to default to "bad luck" than to admit a decision process was genuinely flawed — but the deserved-failure quadrant is where the most valuable organizational learning happens, precisely because it's the one most people avoid sitting with.

---

## 📘 Practical Assignment: Three Simulations

### Simulation A: Strategic Investment

You have €1,000,000 and must choose between: building a new AI product, acquiring a smaller competitor, improving the existing platform, or expanding into a new market.

- For each option, estimate expected value (probability-weighted outcomes), classify it as a reversible or irreversible decision, and assess risk (likelihood × impact).
- Document your final decision and the reasoning — explicitly separate from whether it will "work out," since you won't know that yet.

### Simulation B: Business Crisis

Your AI platform experiences a serious production incident (use the scenario in Section 5.2, or invent your own).

Prepare: immediate response, responsibility allocation, customer communication (draft the actual message), financial impact assessment, recovery strategy, long-term prevention plan.

### Simulation C: Difficult Leadership Decision

A high-performing technical employee consistently creates conflict within the team.

Consider: impact on team performance (be specific — what's actually degrading?), feedback and expectations already set (or that should be, using Week 6's SBI model), potential interventions short of termination, consequences of inaction, and your final decision and rationale.

**Deliverable:** `portfolio/12-executive-decision-journal.pdf` — one section per simulation, each ending with a clearly stated decision and the reasoning behind it, written as if for your own future reference (a genuine decision journal entry, not just an essay answer).

---

## ✅ Self-Test

1. Why is expected value alone insufficient for evaluating a high-variance bet when a company has limited cash runway?
2. What's the practical test for whether a decision is a "one-way door" or a "two-way door"?
3. In the risk matrix, what's the appropriate response to a low-likelihood, high-impact risk?
4. What is "resulting," and why is it a dangerous habit for evaluating past decisions?
5. Why does psychological safety (from Week 6) directly affect how fast a crisis can be resolved?
6. How does NPV relate to expected value, and what does the discount rate correctly price (and *not* correct for)?
7. How does a pre-mortem differ from scenario planning, and why can it surface risks that normal planning discussions miss?
8. Why should the phases of the crisis response framework be followed roughly in sequence rather than in parallel?
9. Why is it a mistake to "result" a decision based on a single good or bad outcome?

<details>
<summary><b>Click to reveal answers</b></summary>

1. Because expected value is an average over many hypothetical repetitions, but a company only gets to "play" major bets a small number of times — a single severe downside outcome (ruin risk) can threaten survival regardless of a favorable average, so variance and downside severity must be weighed alongside EV, not ignored in its favor.
2. Ask: "If this turns out to be wrong, can we undo or substantially adjust it later at acceptable cost?" If yes, treat it as a two-way door (decide fast, delegate, ~70% information is enough); if no, slow down and apply full rigor.
3. Mitigate or insure against it — don't ignore it just because it's unlikely (the impact is too severe to simply monitor), but don't necessarily avoid the underlying activity entirely either; build specific safeguards sized to the severity of the potential impact.
4. "Resulting" is judging the quality of a past decision purely by how its outcome turned out, rather than by the quality of the reasoning and information available at the time — it's dangerous because it can lead to reinforcing lucky-but-poor decision processes, or abandoning sound processes just because they happened to produce one bad outcome due to genuine uncertainty.
5. Because the speed of an effective immediate response depends on people surfacing the full truth quickly (e.g., an engineer admitting exactly what broke and why) — in a low-safety environment, people are more likely to hide, minimize, or delay disclosing problems out of fear of blame, directly slowing phase 1 of the crisis response framework.
6. NPV is essentially a time-discounted expected value calculation: each period's projected cash flow in an NPV model is itself usually a probability-weighted expected value, and the discount rate then correctly prices *when* that value arrives (the time value of money and time-related uncertainty). The discount rate does not fix a poorly estimated probability or cash-flow assumption for any individual period — bad inputs still produce a bad NPV, however precisely they're discounted.
7. Scenario planning models a *range* of plausible futures (downside/base/upside) and is useful for stress-testing a plan broadly. A pre-mortem instead fixes the outcome at "this decision has already failed" and works backward to find causes — framing the exercise as "why did we fail?" rather than "could we fail?" gives permission to voice doubts that optimism bias and groupthink often suppress in an open-ended planning discussion, and it runs faster because it's narrowly targeted.
8. Because later phases depend on the outputs of earlier ones being genuinely settled: customer communication (phase 3) is only credible once the bleeding has stopped and ownership is clear (phases 1–2), and a long-term prevention plan (phase 6) is only meaningful once the actual financial impact and recovery actions (phases 4–5) are understood — skipping ahead (e.g., promising a fix timeline before impact is assessed) tends to erode trust rather than restore it.
9. Because one outcome is a single, noisy sample of a process that involves genuine uncertainty — a sound process can occasionally produce a bad outcome (bad luck) and a flawed process can occasionally produce a good one (the resulting trap). Reliably judging whether a *process* is good or bad requires looking at a pattern across multiple similar decisions, not reclassifying the whole process based on how the dice landed once.

</details>

---

## 📚 Resources

1. Book: ***Thinking in Bets*** — Annie Duke. Read the full book this week — it's short, directly applicable, and the "resulting" concept is one of the most useful mental models in this entire programme.
2. Book: ***Decisive*** — Chip and Dan Heath. Focus on the "WRAP" process (Widen options, Reality-test assumptions, Attain distance before deciding, Prepare to be wrong).
3. [Farnam Street (fs.blog)](https://fs.blog/) — mental models and decision-making frameworks, including deep coverage of expected value, second-order thinking, and inversion.

---

## 🏁 Phase 6 and Programme Milestone Check

By completing Week 12, you should be able to: apply expected value and risk assessment together (not in isolation) to a high-stakes decision; correctly classify decisions as reversible or irreversible and calibrate decision speed accordingly; run a structured crisis response; and evaluate your own past decisions by the quality of the reasoning, independent of how the outcome happened to land.

**Reassess yourself (see [TRACKER.md](../../TRACKER.md)):** Decision-making — baseline 3/5, target 4/5.

---

## 🎓 Programme Complete — What's Next

You have now completed all 12 weeks across all six capabilities. Return to the main [README.md](../../README.md) Section 6 ("What comes after the 90 days?") and Section 5 (the full reassessment table) to:

1. Complete your full 90-day executive self-assessment across all six capabilities.
2. Confirm all 11 portfolio deliverables exist in [`portfolio/`](../../portfolio).
3. Plan your Months 4–6 focus area (technical leadership), using the same discovery, strategy, and communication skills practiced here, now applied to a real cross-team initiative.
