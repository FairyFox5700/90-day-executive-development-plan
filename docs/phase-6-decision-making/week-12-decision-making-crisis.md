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

Compare this €22,100 expected value against the opportunity cost of the 3 weeks of pre-sales engineering time spent elsewhere (e.g., on the design-partner pilots from Week 9) — if that alternative use of time has a higher expected value, the rational choice is to decline the deal, even though a 30% chance of winning sounds appealing in isolation.

### 1.2 Why expected value alone is not enough

Expected value treats a guaranteed €20,000 and a 20% chance of €100,000 (EV = €20,000) as equivalent — but they are not equivalent in practice, because of **variance and ruin risk**. A company with limited cash runway cannot treat a wide-variance bet the same as a sure thing, even at equal expected value, because a bad outcome in the tail could threaten the company's survival. This is why executives must combine expected value with **risk assessment**, not use it in isolation.

---

## 2. Risk Assessment

### 2.1 A simple risk matrix

```mermaid
flowchart TD
    subgraph Matrix["Likelihood x Impact"]
    direction LR
    LL["Low Likelihood,\nLow Impact:\nACCEPT"]
    LH["Low Likelihood,\nHigh Impact:\nMITIGATE / INSURE"]
    HL["High Likelihood,\nLow Impact:\nMONITOR"]
    HH["High Likelihood,\nHigh Impact:\nAVOID / ACT NOW"]
    end
```

| Quadrant | Example (VerifAI context) | Typical response |
|---|---|---|
| High likelihood, high impact | Key foundation-model provider deprecates the API version VerifAI depends on | Must actively mitigate now — build abstraction layers, maintain fallback providers |
| Low likelihood, high impact | A major data breach at a regulated-industry customer traced to VerifAI's platform | Insure/mitigate — strong security posture, incident response plan, appropriate liability insurance |
| High likelihood, low impact | Minor UI bugs reported by beta users | Monitor and triage normally, no special executive attention needed |
| Low likelihood, low impact | A competitor's minor feature announcement with no customer overlap | Accept — not worth management attention |

---

## 3. Reversible vs. Irreversible Decisions (One-Way vs. Two-Way Doors)

**The core distinction (popularized by Jeff Bezos as "Type 1 vs. Type 2 decisions"):**

| | Reversible ("Two-Way Door") | Irreversible ("One-Way Door") |
|---|---|---|
| **Definition** | Can be undone or significantly adjusted if wrong, at acceptable cost | Cannot be undone, or undoing it is prohibitively expensive/slow |
| **Appropriate decision speed** | Fast — delegate aggressively, decide with ~70% of desired information, correct course if wrong | Slow and deliberate — gather more information, involve more stakeholders, apply more rigorous analysis |
| **VerifAI examples** | Pricing experiment on the Starter tier for one quarter; A/B testing a landing page; piloting a new outbound sales script | Signing a 3-year enterprise office lease; a priced funding round with specific investor terms; a public product pricing change affecting existing enterprise contracts; an acquisition |

```mermaid
flowchart TD
    D["New decision arises"] --> Q{"Can this be reversed\nor adjusted later\nat acceptable cost?"}
    Q -->|"Yes — Two-Way Door"| FAST["Decide fast.\nDelegate.\n~70% information is enough.\nBias toward action."]
    Q -->|"No — One-Way Door"| SLOW["Decide slowly and carefully.\nSeek more information.\nInvolve more stakeholders.\nApply full risk assessment."]
```

**Why this distinction is one of the highest-leverage mental models for an executive:** many organizations slow down *every* decision to "one-way door" rigor by default, which is enormously costly in lost speed and opportunity cost (Week 3) for decisions that were actually easily reversible. Conversely, treating a genuinely irreversible decision (e.g., a priced funding round, a key executive hire) with "two-way door" speed is how organizations make their most expensive mistakes. The skill is correctly classifying which type of door you're facing *before* deciding how much process to apply.

---

## 4. Scenario Planning

Rather than a single point forecast, scenario planning explicitly models multiple plausible futures and stress-tests a decision against each.

| Scenario | Key assumption | Implication for VerifAI's Q1 capital allocation (Week 3) |
|---|---|---|
| **Base case** | Design partners convert at expected rate, SOC 2 timeline holds | Proceed with planned €500,000 allocation as modeled |
| **Downside case** | Only 1 of 3 design partners converts; SOC 2 audit slips 2 quarters | Delay the second-phase sales hire investment; reallocate capital toward closing the gap with existing design partners before scaling further |
| **Upside case** | All design partners convert quickly, unprompted inbound interest emerges from the regulated-industry positioning | Accelerate enterprise sales hiring ahead of the original plan; revisit European market expansion (previously deferred in Week 3) sooner than planned |

**Practical discipline:** for each scenario, pre-define **trigger conditions** (specific, observable signals) and **the decision that trigger would activate** — this converts scenario planning from an abstract exercise into an operational early-warning system, directly connected to the leading indicators discussed in Week 5.

---

## 5. Crisis Management

### 5.1 A structured crisis response framework

```mermaid
flowchart TD
    C["Crisis detected"] --> R["1. Immediate Response\n(stabilize, stop the bleeding)"]
    R --> A["2. Responsibility Allocation\n(who owns what, right now)"]
    A --> COM["3. Customer Communication\n(honest, timely, proportionate)"]
    COM --> FIN["4. Financial Impact Assessment"]
    FIN --> REC["5. Recovery Strategy"]
    REC --> PREV["6. Long-Term Prevention Plan\n(blameless postmortem, Week 7)"]
```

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

| | Good decision | Bad decision |
|---|---|---|
| **Good outcome** | Deserved success — reinforce the process that led here | "Resulting" trap — got lucky; reinforcing this process would be a mistake |
| **Bad outcome** | Bad luck — the process was still sound, don't abandon it reflexively | Deserved failure — the process needs to change |

**Practical discipline:** maintain a **decision journal** (this week's deliverable) that records, *at the time of the decision* — not in hindsight — what was known, what alternatives were considered, what the expected value and risk assessment were, and why the choice was made. Reviewing this later lets you judge the quality of your reasoning honestly, separate from how the dice happened to land.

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

<details>
<summary><b>Click to reveal answers</b></summary>

1. Because expected value is an average over many hypothetical repetitions, but a company only gets to "play" major bets a small number of times — a single severe downside outcome (ruin risk) can threaten survival regardless of a favorable average, so variance and downside severity must be weighed alongside EV, not ignored in its favor.
2. Ask: "If this turns out to be wrong, can we undo or substantially adjust it later at acceptable cost?" If yes, treat it as a two-way door (decide fast, delegate, ~70% information is enough); if no, slow down and apply full rigor.
3. Mitigate or insure against it — don't ignore it just because it's unlikely (the impact is too severe to simply monitor), but don't necessarily avoid the underlying activity entirely either; build specific safeguards sized to the severity of the potential impact.
4. "Resulting" is judging the quality of a past decision purely by how its outcome turned out, rather than by the quality of the reasoning and information available at the time — it's dangerous because it can lead to reinforcing lucky-but-poor decision processes, or abandoning sound processes just because they happened to produce one bad outcome due to genuine uncertainty.
5. Because the speed of an effective immediate response depends on people surfacing the full truth quickly (e.g., an engineer admitting exactly what broke and why) — in a low-safety environment, people are more likely to hide, minimize, or delay disclosing problems out of fear of blame, directly slowing phase 1 of the crisis response framework.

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
