# Week 6 — Leadership and Team Management

**Phase 3: Leadership and Organizational Management · Week 6 of 12**

> "A manager's output = the output of their organization + the output of the neighboring organizations under their influence." — Andrew Grove, *High Output Management*

---

## 🎯 Learning Objectives

| # | Objective |
|---|---|
| 1 | Distinguish **leadership** from **management** |
| 2 | Understand major leadership styles and when each is appropriate |
| 3 | Design **delegation** structures and a decision-rights (RACI-style) matrix |
| 4 | Practice **accountability and ownership** language and structures |
| 5 | Give **constructive feedback** using a structured model (SBI) |
| 6 | Understand **psychological safety** and its measurable business impact |
| 7 | Practice managing team conflict and disagreement constructively |

**Time budget:** 3 hours

---

## 1. Leadership vs. Management — A Working Distinction

| | Management | Leadership |
|---|---|---|
| **Core question** | "Are we doing things right?" | "Are we doing the right things?" |
| **Focus** | Process, planning, coordination, control | Direction, motivation, vision, change |
| **Typical activities** | Setting schedules, allocating resources, tracking metrics, running reviews | Setting direction, building trust, developing people, navigating ambiguity |
| **Can exist without the other?** | Yes — someone can manage a process without inspiring anyone | Yes — someone can lead (influence, inspire) with zero formal authority |
| **Needed at a startup?** | Yes, even at 5 people — someone must track commitments and deadlines | Yes, even at 5 people — someone must hold the "why" and keep people aligned through uncertainty |

**Key insight for engineers moving toward executive roles:** you do not need a title to practice leadership. You can lead a technical direction, mentor colleagues, or drive clarity in ambiguous situations long before you have "manager" in your job title. Management, in contrast, typically requires formal authority (budget, hiring/firing, performance reviews) — this is one reason leadership is the more foundational and more immediately practicable of the two skills (see Rule #1 in the main [README](../../README.md)).

### 1.1 A Spectrum of Leadership Styles

| Style | Description | When effective | When risky |
|---|---|---|---|
| **Directive** | Leader makes decisions and gives clear instructions | Crisis situations, new/inexperienced teams, time-critical decisions | Stifles initiative and ownership if overused long-term |
| **Coaching** | Leader asks questions, develops people's own judgment | Growing senior individual contributors into leads | Too slow in a genuine emergency |
| **Participative/Democratic** | Leader gathers input, decisions made collaboratively | Complex problems with distributed expertise, building buy-in | Can slow decisions and create diffusion of accountability if not bounded |
| **Delegative (laissez-faire)** | Leader sets outcomes, team owns the how | Highly experienced, trusted teams | Dangerous with inexperienced teams or unclear outcomes |
| **Servant leadership** | Leader's primary role is removing obstacles for the team | Any context, but especially scaling organizations | Can be mistaken for lack of direction if vision isn't also clearly communicated |

**Practical implication:** the best leaders are not loyal to one style — they match the style to the situation (sometimes called "situational leadership"). A principal engineer handling a production outage should be directive; the same engineer mentoring a junior hire's career growth should be coaching.

---

## 2. Delegation — The Core Leverage Skill

### 2.1 Why delegation is the highest-leverage leadership activity

Each person has a finite number of hours. A leader who does everything personally caps the organization's output at their own individual capacity. Delegation is how a leader's effective output scales **beyond** their personal hours — but delegation done poorly (unclear scope, no accountability, no support) creates more problems than it solves.

### 2.2 The Delegation (Decision Rights) Matrix — RACI-style

For VerifAI, imagine managing **15 engineers across three teams**: AI Platform, Product Engineering, Infrastructure and Reliability.

```mermaid
flowchart TD
    CEO["CEO / Executive Team"] --> CTO["CTO"]
    CTO --> PE["Principal Engineer\n(Architecture Standards)"]
    CTO --> EL1["Engineering Lead\nAI Platform"]
    CTO --> EL2["Engineering Lead\nProduct Engineering"]
    CTO --> EL3["Engineering Lead\nInfra & Reliability"]
    EL1 --> T1["5 engineers"]
    EL2 --> T2["6 engineers"]
    EL3 --> T3["4 engineers"]
```

| Decision | Responsible (does the work) | Accountable (final decision owner) | Consulted | Informed |
|---|---|---|---|---|
| Technical implementation details | Individual engineer / Engineering lead | Engineering lead | Principal engineer (if cross-team) | CTO |
| Architecture standards (e.g., which eval framework to standardize on) | Principal engineer | Principal engineer | All 3 engineering leads | Whole engineering org |
| Product priorities (what gets built next) | Product manager | Product manager | Engineering leads, Head of Sales (customer feedback) | CEO |
| Infrastructure budget | Head of Infra & Reliability | CTO / Finance | Head of Infra & Reliability | All engineering leads |
| Company strategy | CEO (drafts), executive team (co-creates) | CEO | Board, executive team | Whole company |
| Hiring decisions for a team | Engineering lead (interviews, recommends) | CTO (final approval, especially for senior/principal roles) | HR/People | Relevant team |
| Incident response during an outage | On-call engineer | Engineering lead for affected system (during), postmortem owner (after) | Infra & Reliability lead | CTO, affected customers' account owners |

**The critical discipline this table enforces:** every important decision has exactly **one** accountable owner. Ambiguity about who actually decides something is one of the most common and most corrosive organizational dysfunctions — it causes decisions to be re-litigated endlessly, or avoided altogether because no one feels empowered to make the call.

### 2.3 A Simple Delegation Framework (what to hand off, and how)

```mermaid
flowchart LR
    A["Define the OUTCOME\nclearly (not the method)"] --> B["Define the BOUNDARIES\n(budget, timeline, must-not-dos)"]
    B --> C["Confirm the person has\nthe CAPABILITY and CONTEXT"]
    C --> D["Agree on CHECK-IN\ncadence (not micromanagement)"]
    D --> E["Give REAL AUTHORITY\n(let them make decisions\nwithin the boundaries)"]
    E --> F["Hold them ACCOUNTABLE\nfor the outcome,\nnot the method"]
```

**Common delegation failure modes:**

| Failure mode | What it looks like | Fix |
|---|---|---|
| "Delegation" that's really just task assignment | Leader still makes every micro-decision; delegate just executes a detailed spec | Delegate the *outcome* and boundaries, not a step-by-step script |
| Delegating without authority | Delegate is "responsible" but every decision still needs leader sign-off | Explicitly grant decision rights within agreed boundaries |
| Delegating without support | Delegate is given a vague goal and left to sink or swim with no context | Ensure the delegate has the context, access, and relationships needed to succeed |
| Reverse delegation | Delegate brings every blocker back to the leader to solve | Coach the delegate to bring options/recommendations, not just problems |

---

## 3. Feedback: The SBI Model

Constructive feedback is one of the highest-leverage, lowest-cost leadership tools — and one of the most avoided, because it's uncomfortable. The **Situation–Behavior–Impact (SBI)** model keeps feedback specific, observable, and non-personal.

| Component | Purpose | Example |
|---|---|---|
| **Situation** | Anchor the feedback to a specific, recent, concrete moment (not a vague pattern) | "In yesterday's design review for the evaluation engine..." |
| **Behavior** | Describe the observable behavior, not an inferred motive or character trait | "...you interrupted two junior engineers before they finished presenting their proposal..." |
| **Impact** | State the concrete effect on the team, project, or business | "...which meant we didn't hear their full reasoning, and I noticed they were much quieter for the rest of the meeting." |

**Why this works better than vague or trait-based feedback:**

| ❌ Vague / trait-based feedback | ✅ SBI feedback |
|---|---|
| "You're not a very good listener in meetings." | "In yesterday's design review, you interrupted two junior engineers before they finished — I noticed they were quieter for the rest of the meeting, and I think we lost some of their input." |
| "You need to be more strategic." | "In the last three roadmap discussions, each proposal was scoped to the next 2 weeks — I'd like to see one option in each discussion that considers the next 2 quarters." |

### 3.1 Worked feedback conversation scenario

**Context:** A senior engineer on the AI Platform team consistently ships high-quality code but dismisses teammates' ideas in code reviews with curt, dismissive comments, and two junior engineers have privately raised discomfort.

**SBI-structured conversation:**
1. **Situation:** "In the last three code reviews on the evaluation-scoring module..."
2. **Behavior:** "...your comments included phrases like 'this is obviously wrong' and 'I don't know why you'd do it this way,' without explaining the reasoning or asking questions first."
3. **Impact:** "Two teammates have mentioned they now hesitate before opening PRs for your review, which is slowing down the team's review throughput and, I think, costing us some good ideas we're not hearing."
4. **Forward-looking ask:** "Going forward, I'd like review comments to lead with a question or the 'why' before a correction — for example, 'Have you considered X, because of Y?' Can we agree to that, and can I check in with you on it in two weeks?"

This keeps the conversation anchored to observable facts and concrete impact, avoids attacking character, and ends with a specific, checkable commitment.

---

## 4. Psychological Safety

**Definition (Amy Edmondson):** a shared belief that the team is safe for interpersonal risk-taking — team members can ask questions, admit mistakes, propose unconventional ideas, or flag problems without fear of punishment or humiliation.

**Why it matters, concretely:** Google's internal "Project Aristotle" research (summarized on [rework.withgoogle.com](https://rework.withgoogle.com/)) found psychological safety was the **single biggest predictor** of team effectiveness among all factors studied — more than individual talent, seniority, or team composition.

| Low psychological safety | High psychological safety |
|---|---|
| Engineers hide bugs or ship workarounds silently rather than raise concerns | Engineers flag "I think this architecture has a flaw" early, before it's expensive to fix |
| Junior staff stay silent in meetings dominated by senior voices | Junior staff's ideas get genuinely heard and evaluated on merit |
| Postmortems become blame exercises | Postmortems surface real root causes because no one fears being scapegoated |

### 4.1 Practical levers a leader controls

- **Model fallibility first:** openly admit your own mistakes before asking others to.
- **Respond to bad news with curiosity, not punishment:** "tell me more" rather than "why did this happen."
- **Explicitly invite dissent:** ask the quietest person in the room directly, "what are we missing?"
- **Separate the postmortem from performance review:** blameless postmortems (see Week 7) only work if people trust they won't be punished for honesty.

---

## 📘 Practical Assignment

**Design the organization and leadership practices for a 15-engineer company across three teams** (AI Platform, Product Engineering, Infrastructure and Reliability).

1. **Team responsibilities** — write a one-paragraph charter for each team.
2. **Technical ownership** — who owns what systems/decisions (use the decision-rights matrix as a template, expand it to at least 10 real decisions relevant to your company).
3. **Decision-making authority** — identify at least 3 decisions that are currently ambiguous in a real or hypothetical team you know, and resolve the ambiguity.
4. **Escalation procedures** — write a short, concrete escalation path (e.g., engineer → lead → CTO → CEO, with time-based triggers).
5. **Performance metrics** — 2–3 metrics per team that reflect real outcomes, not just activity.
6. **Communication channels** — which forums exist for which purposes (this connects directly into Week 7's operating model).

Then write:
- **A delegation plan** for one real responsibility you currently hold personally, that you could hand off, including outcome, boundaries, and check-in cadence.
- **A feedback conversation scenario** using the SBI model, based on a real or realistic situation.
- **A performance improvement scenario** — an engineer missing expectations for two consecutive quarters: what's your structured plan?
- **A team conflict resolution plan** — two senior engineers disagree strongly on a technical direction and it's starting to affect team morale: how do you resolve it?

**Deliverable:** `portfolio/06-organizational-design.pdf`

---

## ✅ Self-Test

1. In one sentence, what's the difference between management and leadership?
2. What's the single most common delegation failure mode, and how do you fix it?
3. Rewrite this vague feedback using SBI: "You're always late with your estimates."
4. Why did Google's research find psychological safety more predictive of team performance than individual talent?
5. Name a decision in your own team that currently has no single clear accountable owner.

<details>
<summary><b>Click to reveal answers</b></summary>

1. Management is about doing things right (process, coordination, control); leadership is about doing the right things (direction, trust, navigating ambiguity) — and leadership can be practiced without formal authority.
2. Delegating the *task* (a detailed how-to) instead of the *outcome* — fix by defining the desired outcome and boundaries, then granting real decision-making authority within them.
3. E.g.: "Situation: on the last three sprint planning sessions, Behavior: your estimates were submitted 2+ days after the deadline each time, Impact: this delayed the team's overall sprint commitment and meant stakeholders got capacity numbers late."
4. Because talented individuals withhold their best ideas, concerns, and honest signals of risk if they fear punishment or humiliation for speaking up — so raw talent is systematically underused without safety, while even a moderately talented but psychologically safe team surfaces and acts on more of its collective knowledge.
5. Any honest, specific example is valid — the point is noticing real ambiguity, not reciting a textbook answer.

</details>

---

## 📚 Resources

1. Book: ***High Output Management*** — Andrew Grove. Read the chapters on managerial leverage and the "one-on-one" meeting this week.
2. Book: ***Multipliers*** — Liz Wiseman. Focus on the "Multiplier vs. Diminisher" leader archetypes.
3. [re:Work by Google](https://rework.withgoogle.com/) — Project Aristotle research on team effectiveness, and practical manager guides.

---

## ➡️ Next: [Week 7 — Organizational Leverage and Operational Excellence](week-07-operating-model.md)

Having designed the team structure and leadership practices, Week 7 covers the operating cadences (meetings, reviews, processes) that make the organization run predictably at scale.
