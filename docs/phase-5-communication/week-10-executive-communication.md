# Week 10 — Executive Writing and Presentations

**Phase 5: Executive Communication · Week 10 of 12**

> "Start with the answer." — Barbara Minto, *The Pyramid Principle*

---

## 🎯 Learning Objectives

| # | Objective |
|---|---|
| 1 | Learn executive, **top-down communication** |
| 2 | Apply the **Pyramid Principle** to structure any argument or document |
| 3 | Communicate in terms of **business outcomes**, not technical activity |
| 4 | Translate technical risk into **non-technical language** |
| 5 | Create a **concise decision document** |
| 6 | Present a **recommendation**, not just findings |

**Time budget:** 3 hours

---

## 1. Executive Communication — The Fundamental Shift

Engineers are trained to communicate **bottom-up**: context, data, analysis, and only at the end, a conclusion. This mirrors how the work was actually done, but it is exactly backwards for executive audiences, who have limited time and need to decide whether to keep listening.

![Engineering-style communication flows bottom-up: Context, then Data, then Analysis, with the Conclusion only arriving at the very end](assets/week10-bottomup-flow.png)

The engineering-style sequence above is how most technical work actually happens — and it is exactly the wrong order to present it in to an executive, because the one thing they need (the conclusion) is withheld until last.

![Executive-style communication flows top-down: the Conclusion or Recommendation is stated first, followed by 2-4 key supporting arguments, with supporting data available on request](assets/week10-topdown-flow.png)

**Why this matters practically:** an executive or board member may only have 90 seconds of genuine attention before being pulled into the next issue. If the recommendation is buried in paragraph six, it may never be read. Leading with the conclusion is not a stylistic preference — it is a response to how executives' time and attention actually work.

> **⚠️ Common Mistake:** Treating "top-down" as simply "shorter." Top-down is a *reordering*, not a compression — the supporting arguments and data still need to exist and be rigorous; they just move from the front of the document to a defensible, available-on-request position behind the headline. Executives who sense that a confident headline is **not** backed by real evidence lose trust fast, so never let top-down structure become a substitute for having done the analysis.

---

## 2. The Pyramid Principle (Barbara Minto)

### 2.1 Core structure

Every pyramid has a main message at the top, 2–4 supporting arguments beneath it, and the underlying data/evidence for each argument at the base — the figure below renders this structure using VerifAI's own Q1 investment recommendation as the worked example, so you can see the abstract shape and a real instance of it in a single image.

![The Pyramid Principle applied to VerifAI's investment case: the main message "Invest €200,000 in Q1 to build the AI evaluation platform" sits at the top, branching down into three supporting arguments — strategic fit, strong ROI, and manageable risk — each with a short evidence note](assets/week10-pyramid-principle.png)

**The rule:** every level of the pyramid should be a logical grouping that fully supports the level above it — and ideally the supporting arguments should be **mutually exclusive, collectively exhaustive (MECE)**: no overlap between arguments, and nothing important left out.

### 2.2 The "So What?" / "Why?" test

Build the pyramid by alternately asking two questions:

- Going **down** the pyramid: *"Why is that true?"* (Each argument should answer "why" for the level above it.)
- Going **up** the pyramid: *"So what?"* (Each piece of evidence should answer "so what does this mean?" for the level above it.)

### 2.3 Worked example — VerifAI investment recommendation (pyramid outline)

**Main message:** *"We should invest €200,000 to build the AI evaluation platform in Q1, because it is the highest-leverage use of capital available to us right now."*

- **Argument 1 (Why?):** It directly enables our core strategic bet — regulated-industry agent evaluation — with no viable substitute path to revenue.
  - Evidence: Week 8 customer discovery showed 4 of 5 interviewed regulated-industry prospects cited manual evaluation as their single biggest AI-adoption blocker.
- **Argument 2 (Why?):** The expected return (€150,000/year in new ARR) clears our Week 3 capital allocation bar better than competing proposals.
  - Evidence: ROI and payback comparison table from Week 3's capital allocation exercise.
- **Argument 3 (Why?):** The risk is manageable and largely within our control (execution risk), unlike the new-market-expansion alternative (demand risk, outside our control).
  - Evidence: Risk assessment matrix comparing proposals by controllable vs. uncontrollable risk factors.

Each argument independently supports the main message; together they are reasonably exhaustive of the real reasons to approve the investment — this is the pyramid in action.

---

## 3. Assignment A: The Executive Summary

A one-page document, read top to bottom in under two minutes, containing:

| Section | Content | Length guide |
|---|---|---|
| **Business problem** | The diagnosed challenge (Week 4 style), stated plainly | 1–2 sentences |
| **Current situation** | Where things stand today, with the key fact(s) that make this urgent or important | 2–3 sentences |
| **Proposed solution** | What you recommend doing | 2–3 sentences |
| **Expected benefits** | Quantified where possible (ARR, cost savings, risk reduction) | 2–3 bullet points |
| **Investment required** | Cost, time, people | 1–2 sentences |
| **Main risks** | The 2–3 risks that actually matter, not an exhaustive list | 2–3 bullet points |
| **Recommendation** | A direct, unambiguous ask ("Approve €200,000 for Q1 build") | 1 sentence |

### 3.1 Worked executive summary — VerifAI AI Evaluation Platform Investment

> **Business problem:** Enterprises deploying AI agents in regulated industries lack a reliable way to detect compliance violations before they cause financial, legal, or reputational harm.
>
> **Current situation:** VerifAI currently serves 50 customers with existing evaluation tooling that does not yet support the automated, audit-ready compliance checks that regulated-industry prospects require; 4 of 5 design-partner discovery interviews cited this gap as their top AI-adoption blocker.
>
> **Proposed solution:** Build a dedicated AI evaluation platform module over Q1, focused specifically on regulated-industry compliance primitives (policy-violation detection, audit trail export).
>
> **Expected benefits:**
> - Projected €150,000/year in new ARR from previously unaddressable regulated-industry prospects.
> - Directly supports the Objective 1 "Product-Market Fit" key results committed to in our annual OKRs.
> - Differentiates VerifAI from generic LLM-observability competitors who do not offer compliance-specific evaluation.
>
> **Investment required:** €200,000, approximately 2 senior engineers for 2 quarters, no new headcount required beyond current plan.
>
> **Main risks:**
> - Execution risk: 6–9 month build timeline could slip given the complexity of regulatory rule modeling.
> - Adoption risk: design partners may request highly custom features that don't generalize to a broader market.
>
> **Recommendation:** Approve €200,000 for Q1–Q2 build of the compliance-focused evaluation module, funded from the capital allocation plan approved in Q4.

---

## 4. Assignment B: Technical-to-Business Translation

Every technical concept has a business consequence — the skill is making that translation explicit and specific, not vague ("this will make things better").

| Technical concept | Business explanation |
|---|---|
| Caching | Reduces infrastructure costs and improves response time, which lowers cost-to-serve (protecting gross margin) and improves customer-perceived reliability. |
| Horizontal scaling | Supports more customers without sacrificing reliability, removing a ceiling on how fast the sales team can sell without engineering becoming the bottleneck. |
| Agent evaluation | Reduces the risk of deploying unreliable AI systems, directly protecting customers (and VerifAI itself) from compliance and reputational incidents. |
| RAG (Retrieval-Augmented Generation) | Helps employees retrieve relevant enterprise information accurately, reducing time wasted searching for answers and reducing the risk of AI systems inventing incorrect information in regulated contexts. |
| Observability | Reduces time spent diagnosing production problems, which lowers engineering cost-to-serve and shortens the time customers are exposed to an undetected issue. |

**The translation pattern to internalize:** *[Technical capability] → [operational or financial mechanism it changes] → [business outcome stakeholders actually care about: revenue, cost, risk, or speed].* Skipping the middle mechanism is what makes translations feel vague; including it is what makes them credible to a skeptical executive.

![Table of five technical-to-business translation examples: caching, horizontal scaling, agent evaluation, RAG, and observability, each paired with its plain-language business explanation](assets/week10-translation-table.png)

The rendered table above is the clean, presentation-ready version of the same five translations — this is the format you should use directly in Assignment A's executive summary or Assignment C's slide 3, rather than pasting a markdown table into a slide deck.

> **⚠️ Common Mistake:** Translating to a vague benefit ("this will make things better" / "this improves efficiency") instead of a *specific, falsifiable* business outcome. A credible translation names a mechanism and, where possible, a number or direction of change (e.g., "reduces average incident diagnosis time from 4 hours to 30 minutes") — vague translations are a tell that the speaker hasn't actually worked out the business impact, and skeptical executives notice.

---

## 5. Assignment C: The Five-Slide Executive Presentation

| Slide | Purpose | Content guide |
|---|---|---|
| **1. Problem and opportunity** | Frame why this matters, in business terms | One diagnosed problem statement, one supporting data point, one sentence on market opportunity size |
| **2. Business impact** | Quantify what's at stake if addressed (or not) | Revenue/cost/risk numbers; before/after comparison if possible |
| **3. Proposed solution** | What you recommend doing, at a level a non-technical executive can picture | One diagram or simple visual; avoid implementation detail |
| **4. Investment and risks** | What it costs and what could go wrong | Cost, timeline, top 2–3 risks with mitigation |
| **5. Recommendation** | The direct ask | One clear sentence; what decision/approval you need, by when |

![The five-slide executive presentation structure flows top to bottom: Problem and Opportunity, then Business Impact, then Proposed Solution, then Investment and Risks, and finally Recommendation](assets/week10-five-slide-structure.png)

**Design discipline:** each slide should have **one** main point, expressible in a single headline sentence at the top of the slide (sometimes called the "Besides" or "governing thought" headline technique) — a reader skimming only the five headlines should understand the entire argument without reading any supporting content.

### 5.1 The one-sentence headline test

A slide headline passes the test if it is a **specific, assertion-based sentence** rather than a generic topic label. The quickest way to tell the difference: a topic label describes *what the slide is about*; an assertion-based headline tells the reader *what to conclude*, before they've looked at anything else on the slide.

| Vague headline (topic label) | Specific headline (assertion) |
|---|---|
| "Evaluation platform update" | "Evaluation platform build is on track for Q2 launch, pending one open risk" |
| "Infrastructure costs" | "Caching redesign will cut infrastructure spend by 18% within two quarters" |
| "Customer feedback summary" | "4 of 5 regulated-industry prospects cite manual evaluation as their top adoption blocker" |
| "Risk considerations" | "Execution risk is manageable; demand risk from the market-expansion alternative is not" |

**How to apply it:** draft your slide headline, then ask "if someone read only this sentence, would they know what I want them to believe or do?" If the honest answer is "no, they'd just know the topic," rewrite it as a direct claim with a specific noun, number, or recommendation in it. This single discipline — practiced across all five slides — is usually the fastest way to turn a mediocre deck into a sharp one.

---

## 6. Assignment D: The Five-Minute Recorded Presentation

Record yourself delivering the five-slide presentation, then self-evaluate honestly against these dimensions:

![Self-evaluation rubric for the recorded presentation, listing five dimensions — clarity, structure, confidence, conciseness, and business relevance — each paired with its self-evaluation question](assets/week10-self-evaluation-rubric.png)

**A useful technique: ***Made to Stick*'s "curse of knowledge."*** Once you know something well (the technical detail), it's hard to remember what it's like not to know it — this is why experts often over-explain mechanism and under-explain consequence to a non-expert audience. Reviewing your own recording is one of the fastest ways to catch this in yourself.

### 6.1 Diagnosing the curse of knowledge in your own recording

The diagram below makes the mechanism concrete: starting from "what the expert knows," the failure branches in two predictable directions — one toward **over-explaining** the mechanism because it feels important and hard-won to the speaker, and one toward **under-explaining** the business consequence because it feels too obvious to the speaker to be worth stating explicitly (even though it is precisely what the audience needs to hear).

![Branch diagram of the curse of knowledge: "what the expert knows" branches into "over-explained mechanism/implementation detail" with the corrective to cut it or move it to an appendix, and "under-explained business consequence" with the corrective to state the consequence first, explicitly](assets/week10-curse-of-knowledge.png)

When reviewing your own recording, timestamp every moment you catch yourself doing either: narrating an implementation detail nobody asked for, or stating a fact without connecting it to "so this means X for the business." Both are fixable the moment you can see them — the hard part is noticing them in yourself without a prompt like this diagram.

> **⚠️ Common Mistake:** Confusing *confidence* with *certainty-language padding*. Hedging ("I think maybe it could possibly help") is often an attempt to sound humble or careful, but it reads to executives as a lack of conviction in your own analysis. State the recommendation plainly, and reserve genuine uncertainty for where it actually exists (e.g., "the main open risk is X, which we'll know more about by Y date") rather than hedging the entire message.

---

## 📘 Practical Assignment

Take one of your existing (or a realistic hypothetical) AI engineering projects and prepare all four documents:

1. **Executive summary** (one page) — business problem, current situation, proposed solution, expected benefits, investment required, main risks, recommendation.
2. **Technical-to-business translation table** — take five technical concepts from your own work and translate each into a specific business outcome, following the pattern in Section 4.
3. **Five-slide executive presentation** — problem/opportunity, business impact, proposed solution, investment/risks, recommendation — with a one-sentence headline per slide.
4. **Five-minute recorded presentation** of the deck, self-evaluated against the five dimensions in Section 6.

**Deliverable:** `portfolio/10-executive-presentation.pptx`

---

## ✅ Self-Test

1. Why does leading with the conclusion matter more for executive audiences than for a technical peer-review audience?
2. What does MECE stand for, and why does it matter when building supporting arguments in a pyramid?
3. Rewrite this vague technical-to-business translation into a specific one: "Better monitoring will help the business."
4. What is the "curse of knowledge," and how does it typically show up in a technical expert's executive presentation?
5. In the five-slide structure, what's the test for whether a slide has "one main point"?
6. Apply the one-sentence headline test: why does "Infrastructure costs" fail as a slide headline, and what makes "Caching redesign will cut infrastructure spend by 18% within two quarters" pass?
7. What is the difference between leading with a direct recommendation and hedging ("I think maybe it could possibly help")? Why does hedging damage an executive's confidence in your analysis even when your underlying reasoning is sound?
8. Going "down" the pyramid you ask "Why is that true?"; going "up" you ask "So what?" — apply the "So what?" test to this raw fact: "Our design partners asked for an audit-trail export feature." What's one sentence that answers "so what"?

<details>
<summary><b>Click to reveal answers</b></summary>

1. Executive audiences have severely limited time and attention and are making a decision, not evaluating the thoroughness of your process — leading with the conclusion respects that constraint and lets them choose how deep to go, whereas a technical peer-review audience is specifically evaluating the reasoning process itself and may want the detail first.
2. Mutually Exclusive, Collectively Exhaustive — it matters because overlapping arguments waste the audience's attention re-covering the same ground, and gaps in exhaustiveness leave the audience wondering about an obvious objection you didn't address.
3. E.g.: "Improved observability reduces the average time to detect and fix a production issue from 4 hours to 30 minutes, which lowers both engineering cost-to-serve and the risk of a customer-visible outage damaging renewal conversations."
4. The curse of knowledge is the difficulty an expert has imagining what it's like *not* to know something they know deeply — it typically shows up as over-explaining mechanism/implementation detail and under-explaining the "so what" business consequence, because the mechanism feels obvious and important to the expert, while the consequence feels too obvious to state.
5. A reader skimming only the slide's headline sentence (not the body/visual) should understand the one point being made — if the headline is generic ("Update on evaluation platform") rather than a specific assertion ("Evaluation platform build is on track for Q2 launch, pending one open risk"), the slide likely contains more than one point or no clear point at all.
6. "Infrastructure costs" is a topic label — it tells the reader what the slide discusses, not what to conclude. "Caching redesign will cut infrastructure spend by 18% within two quarters" passes because it is a specific, falsifiable assertion with a mechanism (caching redesign), a number (18%), and a timeframe (two quarters) — a reader learns the conclusion without reading further.
7. A direct recommendation states your analytical conclusion plainly and lets any genuine uncertainty be named specifically (e.g., naming the one open risk and when it resolves); hedging the entire message signals that the speaker isn't confident in their own analysis, which makes executives trust the recommendation less even if the underlying reasoning is actually sound — uncertainty should be scoped and specific, not blanket.
8. E.g.: "So this means regulated-industry prospects will not consider us audit-ready — and therefore not purchasable — without this feature, directly affecting whether the €150,000/year in projected ARR actually materializes."

</details>

---

## 📚 Resources

1. Book: ***The Pyramid Principle*** — Barbara Minto. Read Part I (the pyramid structure) this week.
2. Book: ***Made to Stick*** — Chip Heath and Dan Heath. Focus on the "curse of knowledge" and "concreteness" chapters.
3. [Amazon Leadership Principles](https://www.amazon.jobs/content/en/our-workplace/leadership-principles) — Amazon's famous narrative-memo (no-slides) culture is a strong real-world case study in top-down, concise executive writing.

---

## ➡️ Next: [Week 11 — Stakeholder Management and Negotiation](week-11-stakeholder-negotiation.md)

Having learned to structure a compelling recommendation, Week 11 covers how to adapt and defend that recommendation in front of stakeholders with genuinely different priorities and objections.
