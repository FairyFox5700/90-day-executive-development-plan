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
| 8 | Distinguish **accountability** from **blame** when things go wrong |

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

![Org chart showing VerifAI's CTO overseeing three Engineering Leads — AI Platform (5 engineers), Product Engineering (6 engineers), and Infrastructure & Reliability (4 engineers) — totalling 15 engineers across three teams.](assets/week06-org-chart.png)

This structure is deliberately flat at the leadership layer: three engineering leads report to the CTO, and each lead owns a team small enough (4–6 people) to actually know every person's work in depth. Below this org chart, the real leverage tool is not the reporting line itself but the **decision-rights matrix** — without it, an org chart is just a seating chart with no information about who actually gets to decide what.

![Table showing the decision-rights (RACI-style) matrix for VerifAI, listing seven decisions — technical implementation, architecture standards, product priorities, infrastructure budget, company strategy, hiring, and incident response — each mapped to a Responsible, Accountable, Consulted, and Informed party.](assets/week06-decision-rights-matrix.png)

**The critical discipline this table enforces:** every important decision has exactly **one** accountable owner. Ambiguity about who actually decides something is one of the most common and most corrosive organizational dysfunctions — it causes decisions to be re-litigated endlessly, or avoided altogether because no one feels empowered to make the call.

### 2.3 A Simple Delegation Framework (what to hand off, and how)

![Flow diagram of the six-step delegation framework: define the outcome, define the boundaries, confirm capability and context, agree on a check-in cadence, give real authority, and hold the person accountable for the outcome rather than the method.](assets/week06-delegation-framework.png)

This sequence matters because each step closes off a specific way delegation typically fails. Skipping "define the boundaries" produces delegates who either overstep or, more commonly, under-act because they don't know what's actually in their remit. Skipping "give real authority" produces the most common anti-pattern of all: a delegate with a title and a task list, but who still has to get every decision rubber-stamped — which is not delegation, it's assignment with extra steps.

**Common delegation failure modes:**

| Failure mode | What it looks like | Fix |
|---|---|---|
| "Delegation" that's really just task assignment | Leader still makes every micro-decision; delegate just executes a detailed spec | Delegate the *outcome* and boundaries, not a step-by-step script |
| Delegating without authority | Delegate is "responsible" but every decision still needs leader sign-off | Explicitly grant decision rights within agreed boundaries |
| Delegating without support | Delegate is given a vague goal and left to sink or swim with no context | Ensure the delegate has the context, access, and relationships needed to succeed |
| Reverse delegation | Delegate brings every blocker back to the leader to solve | Coach the delegate to bring options/recommendations, not just problems |

### 2.4 Accountability vs. Blame — A Nuance Most Delegation Discussions Miss

Many first-time managers conflate "holding someone accountable" with "punishing someone when something goes wrong." This conflation is one of the fastest ways to destroy the trust that delegation depends on.

**Accountability** means the person who owns a decision or outcome also owns the *response* when things go badly — investigating what happened, proposing a fix, communicating honestly, and adjusting their own approach next time. It is forward-looking and oriented toward learning and correction.

**Blame** is backward-looking and oriented toward assigning fault, often to make someone else feel the consequences of a bad outcome, regardless of whether the failure was actually within their control or a reasonable decision given what they knew at the time.

| | Accountability | Blame |
|---|---|---|
| **Orientation** | Forward-looking: "what do we do now, and what do you change?" | Backward-looking: "whose fault was this?" |
| **Effect on future honesty** | Encourages people to surface problems early, because owning a problem isn't punished | Discourages people from surfacing problems, because admitting a mistake invites punishment |
| **What it assumes** | The person made a reasonable decision with the information they had, or should learn from a genuine misjudgment | The person is at fault and should feel the consequences |
| **Leader's role** | Coach: "walk me through your reasoning, what will you do differently" | Judge: "this is on you" |

**Why this matters in practice:** a delegate who believes that a bad outcome — even one that resulted from a reasonable decision made with incomplete information — will trigger blame rather than a constructive accountability conversation will rationally start hiding problems, avoiding risk entirely, or quietly pushing every real decision back up to the leader "just to be safe." This directly undermines the "give real authority" step above. Leaders who want delegation to actually work must be deliberate about holding people accountable for outcomes *without* using blame as the mechanism — this is also the foundation of the blameless postmortem culture covered in Week 7's incident management process.

---

## 3. Feedback: The SBI Model

Constructive feedback is one of the highest-leverage, lowest-cost leadership tools — and one of the most avoided, because it's uncomfortable. The **Situation–Behavior–Impact (SBI)** model keeps feedback specific, observable, and non-personal.

![Flow diagram of the SBI feedback model: Situation anchors feedback to a specific recent moment, Behavior describes the observable action without inferring motive, and Impact states the concrete effect on the team, project, or business.](assets/week06-sbi-feedback-model.png)

| Component | Purpose | Example |
|---|---|---|
| **Situation** | Anchor the feedback to a specific, recent, concrete moment (not a vague pattern) | "In yesterday's design review for the evaluation engine..." |
| **Behavior** | Describe the observable behavior, not an inferred motive or character trait | "...you interrupted two junior engineers before they finished presenting their proposal..." |
| **Impact** | State the concrete effect on the team, project, or business | "...which meant we didn't hear their full reasoning, and I noticed they were much quieter for the rest of the meeting." |

**Why this works better than vague or trait-based feedback:**

![Table contrasting vague, trait-based feedback examples such as "you're not a good listener" with their SBI-structured equivalents that anchor to a specific situation, observable behavior, and concrete impact.](assets/week06-vague-vs-sbi-feedback.png)

The left column in both rows attacks an identity ("you're not a good listener," "you need to be more strategic") — which is almost impossible to act on and easy to get defensive about, because it feels like a verdict on character rather than a specific, correctable behavior. The right column gives the recipient something concrete to change and makes clear the feedback is about a pattern of observable actions, not a judgment about who they are as a person.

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

![Bar chart of illustrative relative team-effectiveness scores for individual talent, seniority, team composition, and psychological safety, with psychological safety scoring clearly highest among the four factors.](assets/week06-psychological-safety-impact.png)

*Note on the chart above: the values shown (42, 38, 55, 88) are illustrative relative rankings constructed for this course to visualize the research finding — they are not literal scores published by Google. Project Aristotle did not publish a single numeric "effectiveness score" per factor; the finding was that, among the factors studied, psychological safety was consistently the strongest predictor of team performance across Google's own internal teams. The chart's purpose is to make the *relative ordering* of that finding vivid, not to cite an exact statistic.*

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

## ⚠️ Common Mistakes

- **Treating delegation as a one-time announcement.** Handing off a responsibility in a single sentence ("you own onboarding now") without agreeing on outcome, boundaries, and check-in cadence leaves the delegate guessing — and guessing under pressure usually means either paralysis or scope creep.
- **Confusing psychological safety with low standards.** Psychological safety is about being safe to raise concerns and admit mistakes — it is not the absence of accountability or rigorous standards. The best teams combine high psychological safety *with* high performance expectations; safety without standards just produces a comfortable team that doesn't improve.
- **Giving feedback only when something goes wrong.** If the only time a leader initiates an SBI conversation is after a failure, feedback starts to feel punitive by association, even when delivered well. Use SBI for positive reinforcement too, not just correction.
- **Punishing the first honest mistake report.** The fastest way to destroy psychological safety is to respond to the first person who honestly surfaces a mistake with visible frustration or blame — everyone else in the room updates their model of what's safe to say, instantly, and usually permanently.
- **Letting "accountable" decay into "blamed."** As covered in Section 2.4, leaders who use accountability conversations to assign fault rather than to drive forward-looking correction will train their best people to hide problems instead of raising them.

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
- **An accountability-vs-blame reflection** — describe a real or hypothetical situation where a leader (you, or someone you've observed) responded to a failure with blame instead of accountability, and rewrite how a forward-looking accountability conversation would have gone instead.

**Deliverable:** `portfolio/06-organizational-design.pdf`

---

## ✅ Self-Test

1. In one sentence, what's the difference between management and leadership?
2. What's the single most common delegation failure mode, and how do you fix it?
3. Rewrite this vague feedback using SBI: "You're always late with your estimates."
4. Why did Google's research find psychological safety more predictive of team performance than individual talent?
5. Name a decision in your own team that currently has no single clear accountable owner.
6. What is the key difference between holding someone accountable and blaming them?
7. Why can punishing the first person who honestly reports a mistake permanently damage a team's psychological safety, even if no one else is punished?
8. A delegate keeps bringing every blocker back to you instead of proposing a solution. What delegation failure mode is this, and what's the fix?

<details>
<summary><b>Click to reveal answers</b></summary>

1. Management is about doing things right (process, coordination, control); leadership is about doing the right things (direction, trust, navigating ambiguity) — and leadership can be practiced without formal authority.
2. Delegating the *task* (a detailed how-to) instead of the *outcome* — fix by defining the desired outcome and boundaries, then granting real decision-making authority within them.
3. E.g.: "Situation: on the last three sprint planning sessions, Behavior: your estimates were submitted 2+ days after the deadline each time, Impact: this delayed the team's overall sprint commitment and meant stakeholders got capacity numbers late."
4. Because talented individuals withhold their best ideas, concerns, and honest signals of risk if they fear punishment or humiliation for speaking up — so raw talent is systematically underused without safety, while even a moderately talented but psychologically safe team surfaces and acts on more of its collective knowledge.
5. Any honest, specific example is valid — the point is noticing real ambiguity, not reciting a textbook answer.
6. Accountability is forward-looking — the owner of a decision also owns investigating what happened and correcting course — while blame is backward-looking and focused on assigning fault, often regardless of whether the original decision was reasonable given the information available at the time.
7. Because every other team member observes the response and updates their own mental model of "what happens if I'm honest here" — one visible punishment event teaches the whole team to hide problems going forward, even though only one person was directly punished.
8. This is "reverse delegation." The fix is to coach the delegate to bring options or a recommendation along with any blocker, rather than simply escalating the problem back up — and to resist the temptation to just solve it for them, which reinforces the pattern.

</details>

---

## 📚 Resources

1. Book: ***High Output Management*** — Andrew Grove. Read the chapters on managerial leverage and the "one-on-one" meeting this week.
2. Book: ***Multipliers*** — Liz Wiseman. Focus on the "Multiplier vs. Diminisher" leader archetypes.
3. [re:Work by Google](https://rework.withgoogle.com/) — Project Aristotle research on team effectiveness, and practical manager guides.

---

## ➡️ Next: [Week 7 — Organizational Leverage and Operational Excellence](week-07-operating-model.md)

Having designed the team structure and leadership practices, Week 7 covers the operating cadences (meetings, reviews, processes) that make the organization run predictably at scale.
