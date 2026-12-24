# Week 11 — Stakeholder Management and Negotiation

**Phase 5: Executive Communication · Week 11 of 12**

> "Separate the people from the problem... focus on interests, not positions." — Roger Fisher, William Ury & Bruce Patton, *Getting to Yes*

---

## 🎯 Learning Objectives

| # | Objective |
|---|---|
| 1 | Build a **stakeholder map** and understand power/interest dynamics |
| 2 | Identify **decision-makers** vs. **influencers** |
| 3 | Understand each stakeholder's **priorities and concerns** |
| 4 | Learn the fundamentals of **principled negotiation** |
| 5 | Practice handling **objections** with evidence |
| 6 | Learn to **influence without formal authority** |
| 7 | Communicate **difficult decisions** clearly and respectfully |

**Time budget:** 3 hours

---

## 1. Stakeholder Mapping

### 1.1 The Power/Interest Grid

The power/interest grid below plots VerifAI's five real stakeholders from the €300,000 negotiation scenario at illustrative positions consistent with the lesson's table: the CEO, CFO, and CTO all sit in "Manage Closely" (high power, high interest, and so your primary focus), the CISO sits closer to the center with medium-high power and medium interest, and the Product Director combines only medium power with high interest — placing them closer to "Keep Informed," where they can be a valuable internal ally even without the authority to approve the spend themselves.

![Power/Interest grid for VerifAI's €300,000 AI platform investment, plotting the CEO, CFO, and CTO in the high-power, high-interest "Manage Closely" quadrant, the CISO near the center with medium-high power and medium interest, and the Product Director in the medium-power, high-interest region closer to "Keep Informed"](assets/week11-power-interest-grid.png)

| Quadrant | Strategy |
|---|---|
| **High power, high interest** | Engage deeply and directly; these are your primary decision-influencers — invest the most preparation time here |
| **High power, low interest** | Keep satisfied with concise, infrequent updates; don't over-invest their attention, but don't surprise them either |
| **Low power, high interest** | Keep informed — they can be allies who advocate internally on your behalf even without formal authority |
| **Low power, low interest** | Monitor only; minimal engagement needed |

### 1.2 Worked stakeholder map — VerifAI's €300,000 AI platform investment

| Stakeholder | Power | Interest | Primary objective | Primary concern | Evidence they need | Anticipated objection |
|---|---|---|---|---|---|---|
| **CEO** | High | High | Growth and competitive advantage | Is this the best use of capital vs. alternatives? | Market opportunity size, competitive positioning, link to annual strategy (Weeks 4–5) | "Why this, and not faster expansion into new markets?" |
| **CFO** | High | High | Financial return and cost control | ROI, payback period, impact on burn rate/runway | NPV/ROI analysis (Week 3 style), cash flow impact, sensitivity analysis | "What's our payback period, and what happens if the build overruns budget?" |
| **CTO** | High | High | Reliability and technical scalability | Will this integrate cleanly, and does the team have the capacity? | Technical architecture overview, resourcing plan, risk mitigation for integration with existing platform | "Do we have the engineering capacity to do this without derailing the reliability roadmap (Week 7)?" |
| **CISO** | Medium-High | Medium | Security and compliance | Does this introduce new data handling or security risk? | Data flow diagram, compliance posture (SOC 2 status from Week 5), third-party dependency list | "What new attack surface or data handling does this introduce?" |
| **Product Director** | Medium | High | Customer value | Does this solve a real, validated customer problem? | Week 8 customer discovery evidence, design-partner feedback | "Is this validated demand, or are we building what we assume customers want?" |

> **⚠️ Common Mistake:** Treating the stakeholder map as a one-time exercise done before the first conversation. Power and interest shift as a negotiation progresses — a CISO who starts "Monitor"-level may become high-interest the moment a data-handling question surfaces, and a Product Director's interest can spike after a design-partner escalates a complaint. Revisit the map after every significant conversation, not just once at the start.

---

## 2. Principled Negotiation (Getting to Yes)

### 2.1 The four core principles

![The four principles of principled negotiation flow in sequence: separate people from the problem, focus on interests not positions, invent options for mutual gain, and insist on objective criteria](assets/week11-principled-negotiation.png)

### 2.2 Positions vs. Interests — the central distinction

The table below renders the CFO example already used throughout this lesson as a clean two-column comparison — useful as a template you can reuse directly when mapping your own stakeholders' positions against their underlying interests.

![Table contrasting a stated position against an underlying interest using the CFO example: position is "I won't approve more than €200,000," interest is protecting 18 months of cash runway and demonstrating capital discipline to the board](assets/week11-position-vs-interest.png)

| | Position | Interest |
|---|---|---|
| **Definition** | What someone says they want | *Why* they want it — the underlying need or concern |
| **Example** | CFO says: "I won't approve more than €200,000." | CFO's underlying interest: protecting 18 months of cash runway and demonstrating capital discipline to the board. |
| **Why interests matter more** | Positions are often rigid and create a zero-sum standoff; interests frequently have more flexible, creative solutions that satisfy both sides | Once the real interest (protecting runway) is understood, options emerge that a rigid focus on the stated position (the number) would have missed — e.g., phased funding tied to milestones |

### 2.3 Inventing options for mutual gain — worked example

**Rigid position-based negotiation:** "I need €300,000 now." vs. "I'll only approve €150,000."  → Deadlock.

**Interest-based reframe:**
- VerifAI's (proposer's) real interest: build the full platform without stalling halfway through due to underfunding.
- CFO's real interest: not committing the full €300,000 without evidence it's working, and preserving optionality to redirect capital if early signals are poor.

**Mutual-gain option:** phased funding — release €150,000 now for Phase 1 (an initial pilot-ready version), with the remaining €150,000 pre-approved but contingent on hitting 2 of 3 pre-agreed milestones (e.g., 2 signed design partners, successful SOC 2 readiness checkpoint). This satisfies the CFO's interest in capital discipline and optionality, while giving the proposer a credible, largely pre-approved path to full funding — a better outcome for both sides than either original position.

To make the value of this reframe concrete rather than just assertable, the chart below shows illustrative satisfaction scores for a purely positional negotiation versus the interest-based, mutual-gain outcome described above.

![Bar chart comparing illustrative outcome quality between a positional negotiation (proposer satisfaction 40%, CFO satisfaction 35%) and an interest-based negotiation (proposer satisfaction 80%, CFO satisfaction 85%)](assets/week11-negotiation-outcome-quality.png)

**A note on this chart:** these numbers are illustrative, not empirical data from a real study — they are invented to make a point rather than measured. The core insight they're meant to capture is real and well-supported in the negotiation literature: positional bargaining tends to produce an outcome that both sides are only partially satisfied with (or a deadlock), whereas surfacing and designing around the *underlying* interests tends to produce an outcome both sides genuinely prefer over their original position — not just a split-the-difference compromise.

### 2.4 Objective criteria

Rather than negotiating on willpower or seniority, anchor the discussion to external, mutually agreeable standards: industry benchmark payback periods (Week 2–3), comparable company spending patterns, independently validated customer discovery data (Week 8), or the company's own previously agreed capital allocation framework (Week 3). Objective criteria make the negotiation about evidence rather than about who can push hardest.

### 2.5 BATNA — Best Alternative to a Negotiated Agreement

**BATNA** is the course of action you will take if this particular negotiation fails to reach an agreement — your fallback, independent of what the other side does or says. It is arguably the single most practically useful concept in *Getting to Yes*, because it is the thing that actually determines your negotiating leverage, not your confidence, seniority, or force of argument.

**Why knowing your BATNA changes your leverage:** if your BATNA is strong (you have a good alternative), you can walk away from a bad deal without much cost, which means you can negotiate firmly and patiently. If your BATNA is weak (your alternative is much worse than any plausible deal on the table), you are negotiating from a position of pressure, whether or not the other side knows it — and you risk accepting worse terms than you needed to, simply because you never clarified what "worse than the deal" actually meant in concrete terms. Critically, a *clearly understood* weak BATNA is still far better than a *vague, unexamined* one: knowing exactly how bad your fallback is lets you calculate your true walk-away point rather than negotiating from anxiety.

**Worked example — VerifAI's BATNA if the €300,000 isn't approved:**

> If the CFO declines the full €300,000 investment, VerifAI's BATNA is **not** "no AI evaluation platform" — it's a slower, organically-funded build: roughly 1 senior engineer at 30% allocation (instead of 2 engineers full-time), stretching the same scope over 5–6 quarters instead of 2. The concrete costs of this fallback: the regulated-industry roadmap slips by an estimated 2–3 quarters, the 4 design partners who cited this gap as their top blocker may churn or stall their evaluations in the meantime, and the projected €150,000/year in new ARR is deferred by the same 2–3 quarters (a real, quantifiable cost of roughly €300,000–€450,000 in delayed revenue — coincidentally comparable to the investment being requested). Knowing this BATNA precisely changes the negotiation: VerifAI's proposer can calmly say "here's what happens if we don't move now" instead of just asserting urgency, and can credibly accept a phased-funding compromise (Section 2.3) rather than only a full upfront approval, because the organic-build fallback, while worse, is not catastrophic — it's a known, boundable cost.

> **⚠️ Common Mistake:** Confusing your BATNA with your *opening position* or your *walk-away number*. Your BATNA is what happens if there is **no deal at all** — it is independent of the negotiation and should be worked out *before* you walk into the room, not invented on the spot in response to pressure. If you don't know your BATNA, you cannot reliably tell whether a proposed compromise is actually better or worse than walking away.

---

## 3. Handling Objections with Evidence

### 3.1 A structured objection-response framework

![Objection-handling framework flowing left to right: objection raised, then acknowledge, then evidence, then reframe, then propose a next step](assets/week11-objection-handling.png)


### 3.2 Worked objection: "We already have an internal solution. Why should we spend €300,000 on this?"

**Acknowledge:**
> "That's a fair question — we do have scripts built in-house today, and I want to be clear about why they're not sufficient going forward, not just dismiss the work that's already been done."

**Evidence:**
> "Our Week 8 customer discovery with 5 regulated-industry prospects found that none of them considered ad hoc internal scripts sufficient for audit purposes — they specifically need policy-violation detection with an exportable audit trail, which our current in-house tooling wasn't designed to produce. Separately, maintaining and extending the in-house scripts has consumed roughly 15% of one senior engineer's time over the last two quarters, a cost that's currently invisible because it's spread across other initiatives rather than tracked as its own project."

**Reframe:**
> "So the real choice isn't 'build vs. do nothing' — it's 'continue absorbing an invisible, growing engineering tax on an ad hoc solution that customers have told us doesn't meet their actual requirement, vs. a bounded €300,000 investment that directly targets the gap they described.'"

**Concrete next step:**
> "I'd propose the phased funding structure from Section 2.3 — €150,000 now, with the remainder contingent on hitting two of three pre-agreed milestones. That limits your downside while letting us move on a validated customer need."

> **⚠️ Common Mistake:** Skipping straight to "Evidence" without "Acknowledge." Even airtight evidence tends to land poorly if the other person feels unheard first — acknowledging the legitimate part of their concern (here, that in-house work already happened and has real value) costs one sentence and makes the evidence that follows land as collaborative problem-solving rather than as a rebuttal.

---

## 4. Influencing Without Formal Authority

Especially relevant for someone moving from individual-contributor engineering toward executive roles — before you have a title that grants authority, influence must come from other sources.

![Table of five sources of influence without formal authority — expertise credibility, relationship capital, reciprocity, evidence and preparation, and coalition-building — each with a one-line note on how to build it](assets/week11-influence-sources.png)

| Source of influence (without formal authority) | How to build it |
|---|---|
| **Expertise credibility** | Consistently demonstrate sound technical/business judgment in smaller decisions before asking for trust on a bigger one |
| **Relationship capital** | Invest in understanding colleagues' actual priorities and concerns *before* you need something from them (see the stakeholder map above) |
| **Reciprocity** | Help others with their priorities first, without an immediate ask attached |
| **Evidence and preparation** | Show up to any discussion with the objective criteria (Section 2.4) and data that make your position hard to dismiss, regardless of your title |
| **Coalition-building** | Identify "low power, high interest" allies (Section 1.1) who can advocate internally when you're not in the room |

Each of these sources compounds over time and none of them require a title change to start building — the most common mistake engineers make when moving toward executive roles is waiting for a promotion to "earn the right" to influence, when in practice expertise credibility and relationship capital are built entirely through pre-promotion behavior.

---

## 5. Communicating Difficult Decisions

Executives regularly have to deliver decisions stakeholders won't like — rejecting a proposal, cutting a project, delivering critical feedback (see Week 6's SBI model), or declining a request. Principles that keep difficult communication respectful and clear:

| Principle | Application |
|---|---|
| **Be direct, not vague** | State the decision clearly early (pyramid principle from Week 10) rather than burying it in caveats |
| **Explain the reasoning, not just the outcome** | People can accept a decision they disagree with if they understand the reasoning was fair and evidence-based |
| **Acknowledge the cost to the other party** | Don't minimize or dismiss what the decision costs the other side — name it directly |
| **Avoid false hope** | Don't leave the door open on something that is genuinely closed, out of a desire to soften the message — this creates worse outcomes later |

> **⚠️ Common Mistake:** Over-apologizing in place of explaining the reasoning. A difficult decision delivered as "I'm so sorry, I really am, this is so hard" without the actual reasoning behind it leaves the other person with no way to understand *why*, which tends to produce more resentment, not less — people are generally better at accepting a decision they disagree with than a decision they don't understand.

---

## 📘 Practical Assignment

**Scenario:** You're proposing a €300,000 investment in an AI platform. Stakeholders: CEO (growth/competitive advantage), CFO (financial return/cost control), CTO (reliability/scalability), CISO (security/compliance), Product Director (customer value).

1. **For each stakeholder**, identify: their objectives, their concerns, the evidence they need, your tailored recommendation framing for them, and an anticipated objection (use the table in Section 1.2 as a template, adapt to your own scenario if preferred).
2. **Simulate a negotiation** around the objection: *"We already have an internal solution. Why should we spend €300,000 on this?"* Write out your response using the acknowledge → evidence → reframe → next-step structure (Section 3.1), grounded in specific evidence (real or realistic).
3. **Identify at least one interest-based, mutual-gain option** (Section 2.3 style) that could resolve a stated disagreement between two stakeholders (e.g., CFO wants to delay, CEO wants to move immediately).

**Deliverable:** `portfolio/11-stakeholder-and-negotiation-plan.pdf`

---

## ✅ Self-Test

1. What's the difference between a stated position and an underlying interest? Give an example.
2. In the power/interest grid, what's the right engagement strategy for a "high power, low interest" stakeholder?
3. Why does acknowledging an objection before presenting evidence usually work better than leading with a rebuttal?
4. Name two sources of influence available to someone without formal managerial authority.
5. Why is "avoiding false hope" an important principle when communicating a difficult decision, even though it feels kinder in the moment to soften the message?
6. What is a BATNA, and why does knowing it precisely (even when it's weak) give you more negotiating leverage than leaving it vague?
7. VerifAI's BATNA if the €300,000 isn't approved is a slower, organically-funded build. Why is this fact useful to know *before* walking into the CFO negotiation, rather than only after the CFO declines?
8. A stakeholder's power and interest can change mid-negotiation. Give a realistic example from the VerifAI scenario of a stakeholder whose position on the grid might shift, and explain why.

<details>
<summary><b>Click to reveal answers</b></summary>

1. A position is what someone says they want (e.g., "approve no more than €200,000"); an interest is the underlying need driving that position (e.g., protecting cash runway and demonstrating capital discipline to the board). Understanding the interest opens up more creative solutions than arguing over the stated position.
2. Keep them satisfied with concise, infrequent updates — avoid over-investing their limited attention, but ensure they're never blindsided by a decision they'd have cared about had they known.
3. Because leading with a rebuttal can make the other person feel dismissed or unheard, triggering a defensive reaction that makes them less receptive to the evidence that follows; acknowledging the concern first signals respect and keeps the conversation collaborative rather than adversarial.
4. Any two of: expertise credibility, relationship capital, reciprocity, evidence/preparation, coalition-building with allied stakeholders.
5. Because leaving ambiguity or false hope about a closed decision typically causes the other party to invest further time/emotional energy pursuing something that won't happen, and the eventual, delayed clarity tends to damage trust more than a direct, respectful "no" delivered clearly the first time.
6. A BATNA (Best Alternative to a Negotiated Agreement) is the course of action you'll take if no deal is reached. Knowing it precisely — even a weak one — lets you calculate your true walk-away point and negotiate from a position of clarity rather than anxiety; a vague, unexamined BATNA leaves you unable to tell whether a proposed compromise is actually better or worse than walking away, which can cause you to accept worse terms than necessary.
7. Knowing the BATNA in advance lets the proposer negotiate calmly and credibly — stating concrete, quantified consequences of no-deal (2–3 quarter roadmap slip, design-partner churn risk, ~€300,000–€450,000 in deferred ARR) rather than just asserting urgency, and lets them evaluate whether a compromise like phased funding is actually better than the fallback, rather than reacting to pressure in the room without that reference point.
8. E.g., the CISO starts as "Medium-High power, Medium interest" (Monitor/Keep Satisfied boundary), but if a data-flow question is raised mid-negotiation (e.g., the platform touches customer PII), their interest jumps to high because the decision now directly affects their core mandate — moving them toward "Manage Closely" and requiring more direct engagement than originally planned.

</details>

---

## 📚 Resources

1. Book: ***Getting to Yes*** — Roger Fisher, William Ury, and Bruce Patton. Read the full short-form framework this week (principled negotiation chapters).
2. [Program on Negotiation at Harvard Law School](https://www.pon.harvard.edu/) — free negotiation case studies and articles.
3. [Crucial Learning](https://cruciallearning.com/) — practical resources on crucial conversations and influence.

---

## 🏁 Phase 5 Milestone Check

By completing Weeks 10–11, you should be able to: structure any recommendation top-down using the Pyramid Principle; translate technical work into business outcomes credibly; build a stakeholder map and tailor your argument per stakeholder's real interests; negotiate using interest-based, evidence-backed techniques rather than positional pressure; and deliver difficult decisions clearly and respectfully.

**Reassess yourself (see [TRACKER.md](../../TRACKER.md)):** Communication — baseline 2/5, target 3/5.

---

## ➡️ Next: [Phase 6, Week 12 — Executive Decisions and Crisis Management](../phase-6-decision-making/week-12-decision-making-crisis.md)

The final week builds on your existing strength in decision-making, sharpening it specifically for high-stakes, uncertain, and crisis situations.
