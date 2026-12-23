# Week 9 — Product Strategy, Pricing and Go-to-Market

**Phase 4: Business Development and Entrepreneurship · Week 9 of 12**

> "Positioning is not what you do to a product. Positioning is what you do to the mind of the prospect." — Al Ries and Jack Trout (foundational to April Dunford's *Obviously Awesome*)

---

## 🎯 Learning Objectives

| # | Objective |
|---|---|
| 1 | Understand **product-market fit** and how to recognize it |
| 2 | Learn **product positioning** (Dunford's method) |
| 3 | Understand common **pricing models** and how to choose one |
| 4 | Learn **enterprise sales** fundamentals and **go-to-market (GTM)** strategy |
| 5 | Distinguish **product-led growth (PLG)** from **sales-led growth (SLG)** |
| 6 | Build a complete, numbers-backed GTM plan including a 90-day launch plan |

**Time budget:** 3 hours

---

## 1. Product-Market Fit (PMF)

**Definition:** the state where a product satisfies strong market demand to the point that growth becomes substantially easier — word of mouth increases, retention improves, and sales stop feeling like constant persuasion.

### 1.1 Signals you have PMF (vs. don't yet)

| Signal | PMF present | PMF absent |
|---|---|---|
| **Retention curve** | Flattens out after initial drop-off (a durable cohort keeps using/paying) | Keeps declining toward zero — nobody sticks around |
| **Customer reaction to price increase** | Muted — customers grumble but stay | Customers churn immediately |
| **Sales motion** | Customers pull the product toward them (inbound interest, referrals) | Sales must constantly push, educate, and convince from scratch each time |
| **Usage pattern** | Deepens over time (more seats, more usage, more integration) | Flat or declining usage after initial signup |
| **Sean Ellis test** | ≥ 40% of users say they'd be "very disappointed" if the product disappeared | Well below 40% |

**Honest self-assessment for VerifAI at this stage (per Week 8's discovery):** the design-partner phase (Week 5's Objective 1) exists precisely because PMF is not yet proven — the organization is explicitly testing for these signals before scaling spend, rather than assuming PMF exists because the idea is compelling.

---

## 2. Product Positioning (April Dunford's Method)

Positioning answers: **"Compared to the alternatives the customer is already considering, why should they believe this product solves their problem better?"** Dunford's ***Obviously Awesome*** framework has five components, built in sequence:

```mermaid
flowchart TD
    A["1. Competitive Alternatives\n(what would the customer do\nif your product didn't exist?)"] --> B["2. Unique Attributes\n(what do you have that\nalternatives don't?)"]
    B --> C["3. Value\n(what value do those\nattributes enable?)"]
    C --> D["4. Target Market\n(who cares most about\nthat value?)"]
    D --> E["5. Market Category\n(what frame of reference\nmakes the value obvious?)"]
```

### 2.1 Worked positioning for VerifAI

| Component | VerifAI's answer |
|---|---|
| **1. Competitive alternatives** | Manual spot-checks by compliance teams; in-house scripts built by ML engineers; generic LLM-observability tools (tracing, not evaluation) |
| **2. Unique attributes** | Purpose-built evaluation primitives for regulated-industry compliance rules; audit-ready evidence trails; pre-built policy templates for financial/healthcare regulations |
| **3. Value enabled** | Faster regulatory audits, reduced risk of undetected agent failures, freed-up engineering time no longer spent building/maintaining in-house eval scripts |
| **4. Target market** | Risk/compliance and engineering leaders at mid-to-large regulated enterprises actively deploying AI agents into production |
| **5. Market category** | Not "AI observability" (too broad, invites comparison to tracing tools) — instead, position as **"AI agent compliance and audit assurance,"** a category regulated buyers already have budget and mental models for |

**Why the category choice matters so much:** choosing "observability" invites comparison against well-funded developer-tooling competitors on developer-experience grounds (a fight VerifAI may lose). Choosing "compliance and audit assurance" invites comparison against the *actual alternative* (manual compliance work, risk exposure) on grounds where VerifAI's regulated-industry focus is the clear differentiator — this is positioning doing real strategic work, not just marketing wordplay.

---

## 3. Pricing Models

| Model | Description | Best fit | Risk |
|---|---|---|---|
| **Flat subscription** | Fixed monthly/annual fee regardless of usage | Simple products, predictable usage | Doesn't capture value from heavy users; may underprice enterprise accounts |
| **Per-seat** | Price scales with number of users | Collaboration tools, clear "per-user" value | Can discourage broad internal adoption (admins limit seats to control cost) |
| **Usage-based** | Price scales with consumption (API calls, evaluations run, data processed) | Infrastructure/AI products where cost-to-serve scales with usage | Unpredictable customer bills can create friction; requires careful metering |
| **Hybrid (subscription + usage)** | Base platform fee + metered overage | Captures both platform value and usage-driven value; common in modern AI SaaS | More complex to explain and to model financially |
| **Annual contract / enterprise license** | Negotiated annual fee, often tiered by scope (seats, data volume, support level) | Large enterprise buyers who prefer budget predictability and procurement simplicity | Longer sales cycles; requires strong enterprise sales capability |

### 3.1 Three-tier pricing design for VerifAI

| Plan | Target customer | Pricing concept | Indicative structure |
|---|---|---|---|
| **Starter** | Small AI teams (startups, Segment 2 from Week 8) | Monthly subscription | €500/month flat, up to 10,000 evaluations/month included |
| **Business** | Growing companies (Segment 1 from Week 8) | Subscription + usage | €2,000/month base + €0.05 per evaluation beyond 50,000/month included |
| **Enterprise** | Large regulated organizations (ICP, Segment 3 from Week 8) | Annual contract | Starting at €60,000/year, scoped by data volume, compliance modules, and support SLA; negotiated |

### 3.2 Unit economics per plan

| Plan | Avg. monthly revenue/customer | Est. cost to serve/month | Gross margin | Illustrative CAC | CAC payback |
|---|---:|---:|---:|---:|---|
| Starter | €500 | €120 | 76% | €800 (self-serve/light-touch sales) | 2.1 months |
| Business | €3,500 (incl. avg. usage overage) | €700 | 80% | €5,000 (inside sales) | 1.8 months |
| Enterprise | €6,000 (avg. monthly equivalent of €72,000/yr) | €1,000 | 83% | €25,000 (enterprise sales + implementation support) | 5.2 months |

**Reading this table:** Enterprise has the longest CAC payback (consistent with longer sales cycles) but the highest absolute margin and, typically, far higher retention and expansion once embedded — justifying the higher upfront acquisition investment, especially given the durable competitive advantage (switching costs) discussed in Week 4.

---

## 4. Enterprise Sales Fundamentals

### 4.1 The enterprise sales cycle (simplified)

```mermaid
flowchart LR
    P["Prospecting /\nQualification"] --> D["Discovery\n(Mom-Test-style,\nWeek 8 skills)"]
    D --> E["Evaluation / Pilot\n(technical proof,\nsecurity review)"]
    E --> N["Negotiation\n(procurement, legal,\npricing)"]
    N --> C["Close"]
    C --> O["Onboarding"]
    O --> R["Renewal / Expansion"]
```

Each stage in regulated-industry enterprise sales typically involves **multiple stakeholders** (echoing the user-vs-buyer distinction from Week 8): a technical champion, an economic buyer, security/compliance reviewers, and procurement/legal. A realistic GTM plan accounts for this multi-threaded, multi-month cycle rather than assuming a single decision-maker and a short cycle.

### 4.2 Product-Led Growth (PLG) vs. Sales-Led Growth (SLG)

| | Product-Led Growth (PLG) | Sales-Led Growth (SLG) |
|---|---|---|
| **Primary acquisition driver** | The product itself (free trial, self-serve signup, in-product virality) | Human sales relationships and outbound/inbound sales process |
| **Best fit** | Low price point, individual/team-level buyer, fast time-to-value | High price point, committee-based buying, complex/regulated requirements |
| **VerifAI's Starter plan** | PLG-appropriate — low friction, self-serve signup suits small AI teams | — |
| **VerifAI's Enterprise plan** | — | SLG-appropriate — compliance/security review and multi-stakeholder buy-in require a human sales and solutions engineering process |

**Strategic implication:** VerifAI's three-tier structure deliberately supports **both** motions — PLG captures the Starter segment efficiently and cheaply, while SLG is reserved for the higher-value, longer-cycle Enterprise segment where human relationship-building and trust-building genuinely change outcomes. Trying to force PLG onto the Enterprise segment (or an expensive sales team onto the Starter segment) would misallocate resources relative to each segment's actual buying behavior.

---

## 5. Building the 90-Day Launch Plan

### 5.1 Full GTM strategy outline

| Element | VerifAI's answer |
|---|---|
| **Target market** | Regulated enterprises deploying AI agents (ICP from Week 8) |
| **Ideal customer** | Financial services / healthcare company, 500+ employees, active AI agent deployment, existing compliance function |
| **Product positioning** | "AI agent compliance and audit assurance" (Section 2) |
| **Main value proposition** | Reduce risk of undetected AI agent failures while cutting the manual compliance review burden |
| **Pricing structure** | Three-tier hybrid model (Section 3.1) |
| **Distribution channels** | Direct enterprise sales (outbound + warm intros via design partners), compliance/risk industry conferences, content marketing targeted at regulatory/compliance audiences |
| **Sales process** | Multi-threaded enterprise sales cycle (Section 4.1), supported by a technical pilot period with design partners |
| **Customer onboarding** | Dedicated implementation support for Enterprise tier; self-serve guided setup for Starter tier |
| **Retention strategy** | Quarterly business reviews with Enterprise accounts; proactive compliance-update notifications tied to regulatory changes; expansion into adjacent compliance workflows over time |

### 5.2 90-day launch plan

```mermaid
gantt
    title VerifAI 90-Day Launch Plan
    dateFormat  YYYY-MM-DD
    section Weeks 1-4
    Finalize pricing & positioning      :a1, 2027-01-01, 14d
    Build design-partner pilot program  :a2, after a1, 14d
    section Weeks 5-8
    Run paid pilots with 2-3 design partners :b1, after a2, 28d
    Develop case studies / early reference material :b2, after a2, 21d
    section Weeks 9-12
    Public launch (positioning + pricing live) :c1, after b1, 7d
    Begin outbound enterprise sales motion :c2, after c1, 21d
    First Monthly Business Review on launch metrics :c3, after c2, 7d
```

| Phase | Weeks | Key activities | Success metric |
|---|---|---|---|
| **Phase 1: Finalize & prep** | 1–4 | Lock pricing/positioning; recruit 2–3 design partners from Week 8 discovery contacts | Signed pilot agreements with 2–3 design partners |
| **Phase 2: Pilot & prove** | 5–8 | Run paid pilots; gather usage data, testimonials, case studies | Documented ROI/case study from at least 1 design partner; NPS ≥ 40 among pilots |
| **Phase 3: Launch & scale outbound** | 9–12 | Public launch of positioning/pricing; begin outbound enterprise sales; first post-launch business review | 10 qualified enterprise leads generated; first post-pilot contract signed at full price |

---

## 📘 Practical Assignment

1. **Design a complete go-to-market strategy** for your AI platform: target market, ideal customer, product positioning (using Dunford's 5-component method), main value proposition, pricing structure, distribution channels, sales process, customer onboarding, retention strategy.
2. **Create three pricing tiers** (Starter / Business / Enterprise or your own naming) specifying target customer and pricing concept for each.
3. **Calculate, per tier:** expected revenue per customer, cost of serving each customer, gross margin, customer acquisition cost, expected payback period (use Week 2's formulas).
4. **Create a 90-day launch plan** with phases, key activities, and success metrics per phase.

**Deliverable:** `portfolio/09-go-to-market-strategy.pdf`

---

## ✅ Self-Test

1. Name two concrete signals that indicate product-market fit exists, beyond "the idea is compelling."
2. Using Dunford's framework, why does choosing the right **market category** matter as much as choosing the right features?
3. Why might a hybrid (subscription + usage) pricing model suit an AI product better than a flat subscription?
4. When is PLG likely to outperform SLG, and vice versa?
5. Why does Enterprise tier CAC payback being longer than Starter tier NOT automatically mean Enterprise is a worse investment?

<details>
<summary><b>Click to reveal answers</b></summary>

1. Any two of: retention curve flattening after initial drop-off, muted reaction to price increases, inbound/referral-driven sales motion, deepening usage over time, ≥40% "very disappointed" on the Sean Ellis test.
2. Because the category frames which alternatives the customer compares you against — the wrong category (e.g., "AI observability") invites comparison on dimensions (developer tooling polish) where you may lose, while the right category (e.g., "compliance and audit assurance") invites comparison against the true alternative (manual work, risk exposure) where your differentiation is strongest.
3. Because AI inference/compute cost genuinely scales with usage (unlike traditional SaaS with near-zero marginal cost) — a flat subscription either overcharges light users or undercharges heavy users and erodes gross margin as usage grows; usage-based pricing keeps margin more consistent across customer sizes.
4. PLG outperforms when price points are low, the buyer is close to the end user, and time-to-value is fast (little need for human persuasion); SLG outperforms when price points are high, buying is committee-based, and trust/relationship-building meaningfully changes the outcome (e.g., regulated enterprise purchases).
5. Because payback period only measures how fast cash is recovered, not lifetime value or strategic durability — Enterprise customers typically have far higher absolute margin, stronger retention/expansion, and stickier switching costs (Week 4), so a longer payback can still represent a superior long-term investment, consistent with evaluating decisions on NPV/strategic value (Week 3), not payback period alone.

</details>

---

## 📚 Resources

1. Book: ***Obviously Awesome*** — April Dunford. Read the full positioning framework (Chapters 1–8) this week.
2. Book: ***Monetizing Innovation*** — Madhavan Ramanujam and Georg Tacke. Focus on the chapters on pricing-model selection.
3. [Y Combinator's Startup School](https://www.startupschool.org/) — GTM and sales modules.
4. [HubSpot Academy](https://academy.hubspot.com/) — free inbound marketing and sales certification courses.

---

## 🏁 Phase 4 Milestone Check

By completing Weeks 8–9, you should be able to: segment a market and defend an ICP choice; conduct Mom-Test-compliant customer discovery and distinguish real from assumed problems; position a product against true alternatives rather than generic competitors; design a defensible, segment-appropriate pricing model; and build a credible, phased 90-day launch plan with success metrics.

**Reassess yourself (see [TRACKER.md](../../TRACKER.md)):** Business development — baseline 2/5, target 3/5.

---

## ➡️ Next: [Phase 5, Week 10 — Executive Writing and Presentations](../phase-5-communication/week-10-executive-communication.md)

With a validated strategy, organization, and go-to-market plan, Phase 5 covers how to communicate all of it persuasively to executives, investors, and stakeholders.
