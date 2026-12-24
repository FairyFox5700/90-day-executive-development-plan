# Week 8 — Customer Discovery and Market Validation

**Phase 4: Business Development and Entrepreneurship · Week 8 of 12**

> "The biggest mistake founders make is treating their first conversations with customers as a pitch, when they should be an investigation." — paraphrased from Rob Fitzpatrick, *The Mom Test*

---

## 🎯 Learning Objectives

| # | Objective |
|---|---|
| 1 | Understand **customer segmentation** and build an **Ideal Customer Profile (ICP)** |
| 2 | Learn how to conduct genuinely useful **customer interviews** |
| 3 | Distinguish a **real problem** from an **assumed problem** |
| 4 | Learn to validate **willingness to pay** without asking leading questions |
| 5 | Understand the difference between a **user** and a **buyer** |

**Time budget:** 3 hours

---

## 1. Customer Segmentation and Ideal Customer Profile (ICP)

### 1.1 Why segment before you interview

A product cannot be "for everyone" in its early stage — resources are too limited (Week 3's opportunity cost applies directly here). Segmentation forces a deliberate choice about **who to talk to first**, which should flow directly from the Week 4 strategic diagnosis (for VerifAI: regulated industries, where the cost of an AI agent failure is highest).

![Branch diagram showing VerifAI's total addressable market splitting into three candidate customer segments — enterprise engineering teams, AI startups, and companies deploying internal AI agents in regulated industries — with the third segment highlighted in gold as the chosen Ideal Customer Profile](assets/week08-segmentation-branch.png)

The diagram above makes the segmentation decision visible as a tree, not just a list: out of the full addressable market, VerifAI deliberately narrows to one branch. The gold highlight on Segment 3 is intentional — it is a reminder that an ICP choice is a trade-off (slower, committee-based sales) accepted in exchange for a sharper, more defensible value proposition, not a default or an afterthought.

### 1.2 Three candidate segments for VerifAI

| Segment | Company size | Industry | # Engineers | AI adoption level | Existing evaluation process | Budget owner | Decision-makers |
|---|---|---|---|---|---|---|---|
| **Enterprise engineering teams** | 1,000+ employees | Cross-industry (tech-forward enterprises) | 200+ | High — multiple AI products in production | Ad hoc, built in-house, inconsistent | VP Engineering | VP Engineering, sometimes CTO |
| **AI startups** | 10–200 employees | AI-native product companies | 5–50 | Very high — AI is the core product | Usually none, or a few scripts; "move fast" culture | Founder/CTO | Founder/CTO (fast decisions, low budget) |
| **Companies deploying internal AI agents (regulated)** | 500–10,000+ employees | Financial services, healthcare, legal, insurance | 50–500 | Medium, growing fast under pressure to "adopt AI" | Often informal, manual spot-checks; compliance team aware but under-resourced | Head of Risk/Compliance, jointly with Engineering | CTO, Chief Risk Officer, sometimes CISO — often a *committee* decision |

**Why Segment 3 is the chosen ICP** (per the Week 4 strategic diagnosis): the problem is most acute and most budgeted for (compliance risk has real financial/legal teeth), switching costs are naturally higher once embedded in an audit workflow, and the buyer (compliance/risk) has a different, more durable motivation than a startup optimizing purely for speed. The trade-off: a committee-based, slower sales cycle — an explicit, accepted cost given the strategy (consistent with Week 9's go-to-market planning).

![Side-by-side comparison table of the three candidate customer segments for VerifAI, showing company size, industry, AI adoption level, budget owner, and decision-makers for each, with the regulated-industries row highlighted as the chosen ICP](assets/week08-segment-comparison-table.png)

Rendering the same comparison as a table (rather than prose) makes the trade-offs easier to scan at a glance: notice how the "Decision-makers" column alone tells most of the story — a single founder/CTO decision (AI startups) moves far faster than a committee decision involving a CTO, Chief Risk Officer, and sometimes a CISO (regulated industries). That slower cycle is the explicit price paid for the regulated segment's stronger problem urgency and stickier switching costs.

> ⚠️ **Common mistake:** choosing an ICP because it is the *easiest* segment to sell to (fast cycle, low friction, enthusiastic early users — often AI startups) rather than the segment with the strongest **durable** advantage (strongest problem, best switching costs, most defensible moat — often Segment 3). Early traction with the "easy" segment can feel like validation while quietly building a business with no long-term defensibility. Re-check your ICP choice against the Week 4 strategic diagnosis, not just against which segment responds to your first outreach emails.

---

## 2. The Mom Test — Asking Questions That Get Honest Answers

**Core problem the Mom Test solves:** people are instinctively polite and want to be encouraging — if you ask "would you use a tool like this?" almost everyone says yes, even your own mother, regardless of whether they ever actually would. The Mom Test is a set of rules for asking questions that remain useful **even if the person is trying to be nice to you.**

### 2.1 The three rules of the Mom Test

![Pyramid diagram of the Mom Test's three rules ordered from most foundational at top to most tactical at bottom: talk about their life not your idea, ask about specifics in the past not opinions about the future, and talk less listen more](assets/week08-mom-test-pyramid.png)

The pyramid orders the rules from the mindset shift (top) down to the moment-to-moment discipline (bottom): first reorient the *entire conversation* away from your idea and onto their life; then, within that conversation, insist on past-tense specifics rather than future-tense opinions; finally, in the moment, physically talk less. Skipping the top rule makes the bottom two nearly impossible — if you're still subtly pitching, no amount of "ask about the past" phrasing will rescue the data.

| Rule | Why |
|---|---|
| **1. Talk about their life, not your idea.** | Discussing your idea invites opinions and politeness; discussing their life/work invites facts. |
| **2. Ask about specifics in the past, not generics or opinions about the future.** | "What did you do the last time this happened?" is verifiable; "Would you use X?" is a hypothetical guess dressed as data. |
| **3. Talk less, listen more.** | Every minute you spend pitching is a minute you're not learning anything new. |

### 2.2 Good vs. bad questions

![Two-column comparison table contrasting four bad, leading or hypothetical interview questions against their Mom Test compliant rewrites that ask about specific past behavior instead](assets/week08-bad-vs-good-questions.png)

| ❌ Bad question (leading, hypothetical, about your idea) | ✅ Good question (Mom Test compliant) |
|---|---|
| "Would you pay for a tool that evaluates your AI agents?" | "How do you currently evaluate your AI agents today?" |
| "Do you think agent evaluation is an important problem?" | "Tell me about the last time an AI agent in production did something wrong. What happened next?" |
| "Would it help if we showed you a compliance dashboard?" | "Walk me through what happens when your compliance team needs to review an AI decision — who's involved, and how long does it take?" |
| "Is €2,000/month a reasonable price for this?" | "What's currently budgeted for AI governance/compliance tooling, and who approved that budget?" (reveals real willingness-to-pay signal, not a hypothetical reaction to a number) |

### 2.3 Full interview script for VerifAI's ICP

![Three-stage flow diagram of the VerifAI customer interview script: an opening that builds rapport without pitching, a core discovery block of eight grouped questions, and a closing referral ask used only when genuine signal emerged](assets/week08-interview-script-flow.png)

The flow above collapses the full eight-question script into three stages so the *shape* of a good interview is easy to remember under pressure: open without pitching, spend the overwhelming majority of the conversation on past-tense discovery, and close with a low-pressure referral ask — never a pitch, even if the conversation went well. The eight core questions below fill in the detail behind the middle stage.

**Opening (build rapport, Mom-Test-compliant framing — no pitch):**
> "Thanks for your time — I'm trying to understand how teams like yours think about AI agent reliability and oversight today. I'm not here to sell you anything; I'd love to just understand your current process and the real pain points."

**Core discovery questions:**
1. "How do you currently evaluate AI agents before and after they go into production?"
2. "Walk me through the last time an agent produced an incorrect or non-compliant result — what happened, who was involved, how long did it take to catch and fix?"
3. "How much engineering or compliance time, roughly, is spent per month investigating agent failures or doing manual reviews?"
4. "Which tools, if any, do you currently use for this? What do you like/dislike about them?"
5. "What's the single most expensive or time-consuming part of this whole process today?"
6. "Have you previously paid for a tool to help with this? What happened with that — did you keep using it?"
7. "Who else, besides you, is usually involved in deciding to adopt a new tool like this?" (reveals the real buying committee)
8. "If this problem went completely unsolved for another year, what's the realistic worst case for your organization?"

**Closing (optional, only if genuine signal emerged — still Mom-Test-compliant):**
> "This has been incredibly helpful. Is there anyone else on your team dealing with this who'd be worth talking to?"

> ⚠️ **Common mistake:** asking question 8 ("cost of inaction") too early, before rapport is built — it can read as a leading, fear-based pitch question if asked first. Sequence matters: process questions first (low-stakes, easy to answer factually), then the more emotionally loaded incident and cost questions once the person is already talking freely.

---

## 3. Real Problem vs. Assumed Problem

A **real problem** is one the customer is already actively, demonstrably trying to solve — spending time, money, or workarounds on it right now. An **assumed problem** is one the founder believes should matter to the customer, based on logic or intuition, without direct evidence the customer is currently acting on it.

![Decision tree asking whether the person is already spending time, money, or workarounds on the problem today, branching to real problem in green if yes concretely, or assumed problem in coral if no, vague, or hypothetical](assets/week08-real-vs-assumed-problem.png)

| Signal of a **real** problem | Signal of an **assumed** problem |
|---|---|
| They've already cobbled together an internal script or spreadsheet to deal with it | They say "that would be nice to have" but can't point to current effort spent on it |
| They can describe a specific recent incident in detail, unprompted | Their answers are generic ("yeah, I guess that happens sometimes") |
| They've previously paid (even a small amount) for *something* adjacent | They've never spent money or meaningful time on anything related |
| They get visibly more animated/frustrated describing it | They answer politely but without energy |

### 3.1 Synthesizing interview notes into a problem frequency table

A single interview, however vivid, is an anecdote — not a pattern. After five or more interviews, the single most valuable analysis step is **tallying how often each distinct theme recurs**, so you can rank problems by frequency rather than by whichever story you remember most vividly (a well-documented cognitive bias: the most memorable data point is not necessarily the most common one).

**How to do it:**
1. After each interview, write down every distinct pain point mentioned, in the interviewee's own words where possible.
2. Group similar statements across interviews into a small number of recurring **themes** (e.g., "manual review is slow," "no audit trail for regulators," "false positives waste engineer time").
3. Tally how many of your five-plus interviewees mentioned each theme, and note whether each mention showed "real problem" signals (Section 3's table) or only "assumed problem" signals.
4. Rank themes by frequency × strength of signal — a theme mentioned by 4/5 people with strong real-problem signals outranks a theme mentioned by 2/5 people with weak, hypothetical-sounding signals, even if the second theme sounds more exciting to build.

**Worked illustrative example** (5 interviews with VerifAI's regulated-industry ICP):

| Theme | Mentioned by (# of 5 interviews) | Real-problem signal strength | Rank |
|---|---|---|---|
| Manual compliance review is slow and error-prone | 4/5 | Strong — all 4 described a specific recent incident | 1 |
| No audit-ready evidence trail for regulators | 3/5 | Strong — 2 described a failed/difficult audit | 2 |
| Engineers spend too much time on false-positive investigation | 3/5 | Moderate — generic descriptions, no specific incident | 3 |
| "Would be nice to have a dashboard" | 2/5 | Weak — no current spend, no past attempt to solve it | 4 |

Reading this table top to bottom gives a defensible, evidence-based priority order for what to build first — in this illustrative example, "manual compliance review is slow" should drive the initial product scope, not "a dashboard would be nice," even though a dashboard is easier to picture and demo.

> ⚠️ **Common mistake:** stopping the analysis at "I heard this a few times" without actually counting. Without an explicit tally, founders systematically over-weight the most recent interview or the most emotionally memorable quote — a simple table forces discipline and makes the prioritization defensible to a co-founder, investor, or your own future self three months later.

---

## 4. Willingness to Pay — Validating Without Leading

Directly asking "would you pay €X?" is a Mom Test violation — it invites a polite, hypothetical answer. Better signals:

| Technique | Example |
|---|---|
| **Ask about current spend on adjacent solutions** | "What's currently budgeted for AI governance or compliance tooling?" |
| **Ask about past purchasing behavior** | "Have you paid for anything to solve this before? What was it, and did you keep paying for it?" |
| **Ask who controls the budget and how buying decisions get made** | Reveals whether this is even a fundable problem within their organization, independent of your product |
| **Propose a small, real commitment** (a paid pilot, a deposit, a signed LOI) rather than a hypothetical price | Real commitment, even small, is the strongest possible signal — talk is cheap, money and signatures are not |

---

## 5. User vs. Buyer

In enterprise B2B (especially regulated industries), the person who **uses** the product daily is frequently **not** the person who **buys** it — and conflating the two leads to products that delight users but never get purchased, or products that satisfy buyers' checklists but that users quietly route around.

| | User | Buyer |
|---|---|---|
| **VerifAI example** | ML/platform engineer who runs evaluations day-to-day | Head of Risk/Compliance or CTO who approves the budget |
| **Primary motivation** | Ease of use, workflow fit, saves them personal time/frustration | Risk reduction, audit defensibility, cost justification, vendor credibility |
| **What they need to see** | A tool that fits smoothly into their existing workflow (CI/CD, dashboards) | Evidence of ROI, compliance credentials, references from similar regulated customers |

**Practical implication:** customer discovery interviews should deliberately include *both* personas, and the resulting product and go-to-market plan (Week 9) must satisfy both — a product only the user loves may never get bought; a product only the buyer's checklist loves may get bought once and then quietly abandoned at renewal.

---

## 📘 Practical Assignment

1. Define **three customer segments** for your AI product idea (use the template table in Section 1.2), and explicitly state which one you'd prioritize as your ICP and why, connecting back to your Week 4 strategy.
2. Document, for your chosen ICP: company size, industry, number of engineers, AI adoption level, existing evaluation processes, problems with monitoring agents, budget ownership, purchasing decision-makers.
3. Write a full **customer interview script**, Mom-Test-compliant, covering at minimum the eight question types modeled in Section 2.3.
4. **Conduct five interviews if possible** (real people in your network, adjacent professional contacts, or — if genuinely unavailable — simulate five realistic interview transcripts based on your best understanding of the segment, clearly labeled as simulated). Do not start by pitching your product.
5. Analyze the responses and identify **recurring problems** — group them into themes, and for each theme, assess: is this a real problem (per Section 3's signals) or an assumed one. Build a **problem frequency table** (Section 3.1) tallying how many interviews mentioned each theme and the strength of its real-problem signal.
6. Note any signals (or lack of them) on willingness to pay and on the user-vs-buyer distinction.

**Deliverable:** `portfolio/08-customer-discovery-report.pdf`

---

## ✅ Self-Test

1. Why does asking "would you use a tool like this?" produce unreliable data, even from an honest respondent?
2. Rewrite this bad question into a Mom-Test-compliant one: "Do you think AI governance is important for your company?"
3. Give two concrete signals that a problem is "real" rather than "assumed."
4. Why is directly asking about price a weak way to validate willingness to pay? What's a stronger alternative?
5. Give an example (from any industry) of a product that satisfies the user but not the buyer, or vice versa.
6. In the problem frequency table method (Section 3.1), why should a theme mentioned by 4/5 interviewees with strong real-problem signals outrank a theme mentioned by only 2/5 interviewees — even if the second theme sounds more exciting to build?
7. Why is it risky to choose an ICP purely because it's the segment that responds fastest to outreach, rather than the segment identified by your Week 4 strategic diagnosis?
8. In the full interview script (Section 2.3), why should the "cost of inaction" question typically come later rather than at the very start of the conversation?

<details>
<summary><b>Click to reveal answers</b></summary>

1. Because it asks for a hypothetical prediction about future behavior, phrased in a way that invites a polite, encouraging answer rather than a factual, verifiable one — people are generally bad at predicting their own future behavior, and often answer to be agreeable rather than accurate.
2. E.g., "Tell me about the last time your company had to deal with an AI governance or compliance issue — what happened?"
3. Any two of: they've already built a workaround or are spending time/money on it; they can describe a specific recent incident unprompted and in detail; they've previously paid for something adjacent; visible energy/frustration describing it, vs. a generic, low-energy answer.
4. Directly asking about price invites a hypothetical, often polite answer disconnected from real budget reality; stronger alternatives include asking about current spend on adjacent solutions, past purchasing behavior, who controls the budget, or proposing a real (even small) paid commitment.
5. Any reasonable example — e.g., an enterprise security tool that IT loves for compliance checklists but that developers find so cumbersome they build workarounds around it (buyer satisfied, user frustrated); or a free consumer app that users love but that has no viable path to a paying buyer (user satisfied, no real buyer identified).
6. Because frequency × signal strength is a proxy for how large and how urgent the problem actually is across your target market; a vivid but rare, weakly-evidenced theme is far more likely to be a one-off anecdote or an assumed problem than a pattern worth building a product around — counting guards against recency and memorability bias.
7. Because the fastest-responding segment is often the easiest to sell to precisely because the problem is less acute or the switching costs are lower — which usually means weaker long-term defensibility and a shakier moat, even though early traction feels validating. The ICP choice should be anchored to durable strategic advantage (Week 4), not response speed.
8. Because it's an emotionally loaded, somewhat leading question — asking it before rapport is built and before factual, lower-stakes process questions can make the interview feel like a fear-based pitch rather than an investigation, undermining the honest, Mom-Test-compliant tone of the rest of the conversation.

</details>

---

## 📚 Resources

1. Book: ***The Mom Test*** — Rob Fitzpatrick. Short, practical — read the whole book this week if possible (it's under 150 pages).
2. [Y Combinator's Startup School](https://www.startupschool.org/) — free customer discovery and early-stage startup curriculum.
3. [Strategyzer](https://www.strategyzer.com/) — Business Model Canvas and Value Proposition Canvas tools, useful for structuring segment/ICP work.

---

## ➡️ Next: [Week 9 — Product Strategy, Pricing and Go-to-Market](week-09-gtm-pricing.md)

With validated customer problems and a clear ICP, Week 9 covers how to turn that insight into a priced, positioned product with a repeatable go-to-market motion.
