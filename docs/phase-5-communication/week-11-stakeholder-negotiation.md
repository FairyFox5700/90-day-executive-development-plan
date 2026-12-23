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

```mermaid
flowchart TD
    subgraph Grid["Power / Interest Grid"]
    direction LR
    HL["High Power, Low Interest:\nMANAGE/KEEP SATISFIED\n(e.g., Board member\nnot focused on this deal)"]
    HH["High Power, High Interest:\nMANAGE CLOSELY\n(e.g., CFO, CEO)"]
    LL["Low Power, Low Interest:\nMONITOR\n(e.g., peripheral team)"]
    LH["Low Power, High Interest:\nKEEP INFORMED\n(e.g., technical champion\nwithout budget authority)"]
    end
```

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

---

## 2. Principled Negotiation (Getting to Yes)

### 2.1 The four core principles

```mermaid
flowchart TD
    P1["1. Separate the people\nfrom the problem"]
    P2["2. Focus on interests,\nnot positions"]
    P3["3. Invent options for\nmutual gain"]
    P4["4. Insist on using\nobjective criteria"]
    P1 --> P2 --> P3 --> P4
```

### 2.2 Positions vs. Interests — the central distinction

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

### 2.4 Objective criteria

Rather than negotiating on willpower or seniority, anchor the discussion to external, mutually agreeable standards: industry benchmark payback periods (Week 2–3), comparable company spending patterns, independently validated customer discovery data (Week 8), or the company's own previously agreed capital allocation framework (Week 3). Objective criteria make the negotiation about evidence rather than about who can push hardest.

---

## 3. Handling Objections with Evidence

### 3.1 A structured objection-response framework

```mermaid
flowchart TD
    O["Objection raised"] --> A["Acknowledge the\nunderlying concern\n(don't dismiss it)"]
    A --> E["Present specific\nevidence that\naddresses it"]
    E --> R["Reframe toward the\nshared interest/goal"]
    R --> N["Propose a concrete\nnext step or compromise"]
```

### 3.2 Worked objection: "We already have an internal solution. Why should we spend €300,000 on this?"

**Acknowledge:**
> "That's a fair question — we do have scripts built in-house today, and I want to be clear about why they're not sufficient going forward, not just dismiss the work that's already been done."

**Evidence:**
> "Our Week 8 customer discovery with 5 regulated-industry prospects found that none of them considered ad hoc internal scripts sufficient for audit purposes — they specifically need policy-violation detection with an exportable audit trail, which our current in-house tooling wasn't designed to produce. Separately, maintaining and extending the in-house scripts has consumed roughly 15% of one senior engineer's time over the last two quarters, a cost that's currently invisible because it's spread across other initiatives rather than tracked as its own project."

**Reframe:**
> "So the real choice isn't 'build vs. do nothing' — it's 'continue absorbing an invisible, growing engineering tax on an ad hoc solution that customers have told us doesn't meet their actual requirement, vs. a bounded €300,000 investment that directly targets the gap they described.'"

**Concrete next step:**
> "I'd propose the phased funding structure from Section 2.3 — €150,000 now, with the remainder contingent on hitting two of three pre-agreed milestones. That limits your downside while letting us move on a validated customer need."

---

## 4. Influencing Without Formal Authority

Especially relevant for someone moving from individual-contributor engineering toward executive roles — before you have a title that grants authority, influence must come from other sources.

| Source of influence (without formal authority) | How to build it |
|---|---|
| **Expertise credibility** | Consistently demonstrate sound technical/business judgment in smaller decisions before asking for trust on a bigger one |
| **Relationship capital** | Invest in understanding colleagues' actual priorities and concerns *before* you need something from them (see the stakeholder map above) |
| **Reciprocity** | Help others with their priorities first, without an immediate ask attached |
| **Evidence and preparation** | Show up to any discussion with the objective criteria (Section 2.4) and data that make your position hard to dismiss, regardless of your title |
| **Coalition-building** | Identify "low power, high interest" allies (Section 1.1) who can advocate internally when you're not in the room |

---

## 5. Communicating Difficult Decisions

Executives regularly have to deliver decisions stakeholders won't like — rejecting a proposal, cutting a project, delivering critical feedback (see Week 6's SBI model), or declining a request. Principles that keep difficult communication respectful and clear:

| Principle | Application |
|---|---|
| **Be direct, not vague** | State the decision clearly early (pyramid principle from Week 10) rather than burying it in caveats |
| **Explain the reasoning, not just the outcome** | People can accept a decision they disagree with if they understand the reasoning was fair and evidence-based |
| **Acknowledge the cost to the other party** | Don't minimize or dismiss what the decision costs the other side — name it directly |
| **Avoid false hope** | Don't leave the door open on something that is genuinely closed, out of a desire to soften the message — this creates worse outcomes later |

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

<details>
<summary><b>Click to reveal answers</b></summary>

1. A position is what someone says they want (e.g., "approve no more than €200,000"); an interest is the underlying need driving that position (e.g., protecting cash runway and demonstrating capital discipline to the board). Understanding the interest opens up more creative solutions than arguing over the stated position.
2. Keep them satisfied with concise, infrequent updates — avoid over-investing their limited attention, but ensure they're never blindsided by a decision they'd have cared about had they known.
3. Because leading with a rebuttal can make the other person feel dismissed or unheard, triggering a defensive reaction that makes them less receptive to the evidence that follows; acknowledging the concern first signals respect and keeps the conversation collaborative rather than adversarial.
4. Any two of: expertise credibility, relationship capital, reciprocity, evidence/preparation, coalition-building with allied stakeholders.
5. Because leaving ambiguity or false hope about a closed decision typically causes the other party to invest further time/emotional energy pursuing something that won't happen, and the eventual, delayed clarity tends to damage trust more than a direct, respectful "no" delivered clearly the first time.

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
