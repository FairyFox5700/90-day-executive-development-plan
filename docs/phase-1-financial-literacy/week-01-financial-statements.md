# Week 1 — How Businesses Work Financially

**Phase 1: Financial Literacy · Week 1 of 12**

> "Accounting is the language of business. If you can't read the statements, you're functionally illiterate in the boardroom." — adapted from Warren Buffett

---

## 🎯 Learning Objectives

By the end of this week you will be able to:

| # | Objective |
|---|---|
| 1 | Read and build the three primary financial statements: income statement, balance sheet, cash flow statement |
| 2 | Explain the difference between **revenue**, **profit**, and **cash** — and why they are never the same number |
| 3 | Classify costs as **fixed** or **variable** and explain why that classification drives every pricing and scaling decision |
| 4 | Distinguish **gross profit** from **operating profit** and know what each tells you |
| 5 | Diagnose how a profitable company can still go bankrupt |

**Time budget:** 3 hours (90 min Saturday · 90 min Sunday) + 30 min weekday review

---

## 1. The Three Statements — Why They Exist

Every company, from a two-person startup to Microsoft, produces three financial statements. Each answers a **different question**:

![Diagram showing the three financial statements branching from a single root, each labelled with the question it answers for decision makers](assets/week01-three-statements-overview.png)

The diagram above is the mental model to carry into every finance conversation for the rest of this programme: whenever someone hands you a number, your first instinct should be to ask *which of the three questions* it's actually answering, because the same word ("profit", "cash", "value") means different things depending on which statement it comes from.

| Statement | Question it answers | Time dimension | Core equation |
|---|---|---|---|
| **Income Statement (P&L)** | Did we make a profit over a period? | A *period* (month, quarter, year) | Revenue − Expenses = Profit |
| **Balance Sheet** | What do we own, owe, and what's left for owners? | A single *point in time* (snapshot) | Assets = Liabilities + Equity |
| **Cash Flow Statement** | Did cash actually move, and where from/to? | A *period* | Cash in − Cash out = Net change in cash |

**The critical insight for this week:** these three statements can — and routinely do — tell three different stories about the same company at the same time. A company can show a profit on the income statement, have a healthy-looking balance sheet, and still run out of cash within the quarter. Understanding *why* this happens is the single most important financial-literacy skill for an engineer moving into executive territory, because most technical leaders have never been forced to reconcile these three views.

---

## 2. The Income Statement (Profit & Loss)

### 2.1 Structure

The waterfall below renders VerifAI's actual Month 12 numbers (Section 2.3) so you can see the structure and the real figures together rather than as an abstract flow.

![Waterfall chart of VerifAI's Month 12 income statement showing revenue stepping down through COGS to gross profit, then through operating expenses to operating profit, then tax to net profit](assets/week01-income-statement-waterfall.png)

| Line | What it includes (for a SaaS company) |
|---|---|
| **Revenue** | Subscription fees, usage-based inference charges, implementation/onboarding fees |
| **COGS** | Cloud hosting, GPU/inference compute, third-party API costs, customer support headcount directly tied to serving customers |
| **Gross Profit** | Revenue − COGS |
| **Operating Expenses (OpEx)** | Sales & Marketing, R&D/Engineering, General & Administrative (finance, HR, legal, office) |
| **Operating Profit (EBIT)** | Gross Profit − OpEx — "did the *core business* make money, ignoring financing and tax effects?" |
| **Net Profit** | Operating Profit − interest − taxes ± one-off items |

### 2.2 Gross Profit vs. Operating Profit — why the distinction matters

This is one of the most commonly confused pairs of terms by engineers moving into business roles.

| | Gross Profit | Operating Profit |
|---|---|---|
| **Measures** | How profitable the *product itself* is to deliver | How profitable the *whole operating business* is |
| **Excludes** | Operating expenses (S&M, R&D, G&A) | Interest and taxes only |
| **Tells investors** | "Is this a good business model at the unit level?" | "Is the company run efficiently as a whole?" |
| **Typical SaaS benchmark** | 70–85% gross margin is considered healthy | 10–30% operating margin at scale is considered healthy; most growth-stage SaaS companies run *negative* operating margin on purpose |

> **Why a SaaS company intentionally runs at an operating loss:** if gross margin is strong (e.g. 80%), every new customer is profitable at the unit level. The company can rationally choose to spend aggressively on S&M and R&D to acquire more of those profitable units faster than competitors — accepting an operating loss today in exchange for market share and compounding ARR. This is *not* the same as a company with bad unit economics burning cash to mask a broken model (see Week 2).

### 2.3 Worked example — Fictional company: **VerifAI**

**Business model:** VerifAI sells an enterprise AI agent evaluation and observability platform via:
- Monthly and annual SaaS subscriptions (tiered by seats/usage)
- Usage-based inference/evaluation charges (metered API calls)
- One-time enterprise implementation fees

**Month 12 income statement (fictional, illustrative):**

| Line item | Amount (€) | % of Revenue |
|---|---:|---:|
| Subscription revenue | 22,000 | |
| Usage-based revenue | 6,500 | |
| Implementation fees | 1,500 | |
| **Total Revenue** | **30,000** | **100%** |
| Cloud infrastructure (COGS) | 5,000 | 16.7% |
| Third-party inference APIs (COGS) | 2,000 | 6.7% |
| Customer support salaries (COGS) | 1,500 | 5.0% |
| **Total COGS** | **8,500** | **28.3%** |
| **Gross Profit** | **21,500** | **71.7%** |
| Engineering (R&D) salaries | 11,000 | 36.7% |
| Sales & Marketing | 5,000 | 16.7% |
| G&A (admin, legal, finance) | 2,500 | 8.3% |
| **Total OpEx** | **18,500** | **61.7%** |
| **Operating Profit (EBIT)** | **3,000** | **10.0%** |
| Interest expense | 0 | — |
| Taxes (estimate, 25%) | 750 | — |
| **Net Profit** | **2,250** | **7.5%** |

**Reading this statement, a competent executive should immediately be able to say:**
- Gross margin (71.7%) is healthy for an AI SaaS product with meaningful inference costs — if it were closer to 50%, that would signal the pricing model doesn't properly account for compute cost.
- Operating margin (10%) is positive but thin; a bad month of churn or a hiring spree would erase it.
- Engineering is the single biggest cost line (36.7% of revenue) — reasonable at this stage, but a question to track over time is whether R&D spend as % of revenue is trending down as the company scales.

### 2.4 Deep Dive — Accrual vs. Cash Accounting

Everything in Section 2.3 is built on **accrual accounting**: revenue and expenses are recorded when they are *earned or incurred*, not when cash physically changes hands. This single convention is the root cause of almost every "profitable but broke" situation an executive will encounter, so it deserves more than a passing mention.

| | Accrual Accounting | Cash Accounting |
|---|---|---|
| **Revenue recognized when** | The service/good is delivered (earned), regardless of when the invoice is paid | Cash actually lands in the bank |
| **Expense recognized when** | The cost is incurred (e.g., the month an employee worked), regardless of when paid | Cash actually leaves the bank |
| **Who uses it** | Virtually all companies above a small size, and *required* under GAAP/IFRS for anything audited or VC-backed | Very small businesses, sole traders, some tax reporting |
| **What it's good at** | Matching revenue to the period it was actually earned in, so performance between periods is comparable | Simplicity — literally tracks the bank balance |
| **What it hides** | Cash timing — a company can look profitable while its bank account is draining | Performance — a cash-basis P&L can swing wildly based on when invoices happen to be paid, unrelated to how the business actually performed |

**Worked contrast:** suppose VerifAI signs a new enterprise customer on 1-year payment terms net-60 (i.e., the customer pays 60 days after invoice) for €24,000. Under **accrual accounting**, VerifAI recognizes €2,000/month in revenue starting the month service begins — the income statement looks healthy immediately. Under **cash accounting**, VerifAI would recognize nothing for two months, then a lump sum — the P&L would show a strange, misleading spike that has nothing to do with operating performance that month.

This is precisely why the income statement (accrual) and the cash flow statement (cash) are both necessary, and why reading only one of them is a guaranteed way to misjudge a company's health. **A rule of thumb for new executives:** when you see a profitable income statement, immediately ask "what does the cash flow statement say about *this same period*?" before forming a view on financial health.

---

## 3. The Balance Sheet

### 3.1 The fundamental equation

```
Assets = Liabilities + Equity
```

This must balance — always, by definition. It is a **snapshot at a single moment**, not a period, which is why it's often described as a photograph rather than a video.

| Category | Sub-items | Notes for a SaaS company |
|---|---|---|
| **Assets** | Cash, accounts receivable, prepaid expenses, equipment, capitalized software | SaaS companies are typically "asset-light" — most value is in the team, code, and customer contracts, which don't appear as assets under standard accounting |
| **Liabilities** | Accounts payable, accrued salaries, **deferred revenue**, loans | Deferred revenue is distinctive to SaaS: when a customer pays €12,000 upfront for an annual contract, that cash is a *liability* (an obligation to deliver service) until it is "earned" month by month |
| **Equity** | Share capital, retained earnings (accumulated profit/loss) | Retained earnings connects the balance sheet to the income statement: this period's net profit flows into retained earnings |

### 3.2 Worked example — VerifAI balance sheet (end of Month 12)

The rendered table below is the same balance sheet as a presentation-ready artifact — this is the format you should aim to produce for your own portfolio deliverable this week.

![Rendered balance sheet table for VerifAI showing assets (cash, receivables, prepaid licenses, equipment) on the left totalling €62,000, balanced against liabilities and equity on the right also totalling €62,000](assets/week01-balance-sheet-table.png)

Notice: **€62,000 = €62,000.** This is not optional — if your model doesn't balance, there is an error.

### 3.3 Why deferred revenue trips up engineers

If a customer pays €12,000 upfront for a 12-month contract, your *cash* balance jumps by €12,000 immediately — but your *income statement* should only recognize €1,000/month as the service is delivered. The other €11,000 sits on the balance sheet as **deferred revenue** (a liability) until earned. This is exactly why cash and revenue diverge, and it's the first clue toward understanding Section 4.

---

## 4. The Cash Flow Statement

### 4.1 Three categories of cash movement

![Flow diagram showing operating, investing, and financing activities feeding into net change in cash, which then becomes the ending cash balance tying to the balance sheet](assets/week01-cash-flow-categories-flow.png)

| Activity type | Typical SaaS examples |
|---|---|
| **Operating** | Cash received from customers, cash paid to employees/suppliers, cash paid for cloud infrastructure |
| **Investing** | Purchasing servers/laptops, capitalizing internally developed software, acquiring another company |
| **Financing** | Raising a funding round, drawing down a line of credit, repaying a loan, issuing/buying back shares |

### 4.2 Worked example — VerifAI cash flow (Month 12)

| Line | € |
|---|---:|
| Net profit (from income statement) | 2,250 |
| + Increase in deferred revenue (customers prepaid) | +4,000 |
| − Increase in accounts receivable (invoiced, not yet paid) | −1,500 |
| + Non-cash depreciation | +500 |
| **Cash from Operating Activities** | **5,250** |
| − Equipment purchases | −1,000 |
| **Cash from Investing Activities** | **−1,000** |
| Cash from Financing Activities | 0 |
| **Net Change in Cash** | **4,250** |
| Beginning cash balance | 40,750 |
| **Ending cash balance** | **45,000** |

This ties directly to the Cash line on the balance sheet above (€45,000) — the three statements are interlocked, not independent.

The donut below shows the same Month 12 cash movement visually: most of the inflow comes from operating activities (the healthy, sustainable source of cash), with a modest investing outflow for equipment — a pattern that's a good sign at this stage, since it means the business isn't yet dependent on financing activity to stay afloat.

![Donut chart showing VerifAI's Month 12 cash movement split between operating activities (+€5,250) and investing activities (−€1,000), netting to +€4,250](assets/week01-cash-flow-donut.png)

---

## 5. Revenue ≠ Profit ≠ Cash — The Core Lesson

![Flow diagram showing revenue minus costs becomes profit on paper, and profit adjusted for the timing of cash becomes actual cash in the bank](assets/week01-revenue-profit-cash-flow.png)

**A company can be simultaneously:**
- ✅ Growing revenue
- ✅ Profitable on the income statement
- ❌ Running out of cash

**How?** Classic causes:

| Cause | Mechanism |
|---|---|
| **Customers pay late** | Revenue is recognized when earned (accrual accounting), not when cash arrives. A big enterprise deal invoiced on 60-day payment terms shows as revenue now but cash in two months. |
| **Upfront costs before revenue arrives** | Hiring a sales team or building infrastructure ahead of the customers that will pay for it — cash goes out now, revenue trickles in later. |
| **Rapid growth ("growing broke")** | Each new customer may require upfront costs (onboarding, infra provisioning) recovered only over the life of the contract. The faster you grow, the more cash is consumed *before* it's returned — a profitable, fast-growing company can be the most cash-hungry. |
| **Non-cash accounting items** | Depreciation reduces profit on paper without using cash; conversely, principal loan repayments use cash without touching the income statement at all. |

> **Mental model for interviews/board conversations:** *"Profit is an opinion, cash is a fact."* Profit depends on accounting judgment calls (when to recognize revenue, how to depreciate assets). Cash in the bank is unambiguous. This is why experienced CFOs watch the cash flow statement and the **cash runway** far more closely than the income statement.

---

## 6. Fixed vs. Variable Costs

| | Fixed Costs | Variable Costs |
|---|---|---|
| **Definition** | Don't change with volume of customers/usage (in the short run) | Scale directly with volume |
| **SaaS examples** | Engineering salaries, office rent, core platform infrastructure, G&A | Per-customer cloud compute, inference API costs, payment processing fees, customer-specific support |
| **Strategic implication** | High fixed costs + growth = operating leverage (profit grows faster than revenue once fixed costs are covered) | High variable costs = gross margin is capped regardless of scale, unless the variable cost itself can be engineered down |

**Why this matters for an AI company specifically:** inference cost is often the single largest *variable* cost line, and unlike traditional SaaS (where marginal cost of serving one more customer is near zero), AI products can have variable costs that scale with *usage intensity*, not just customer count. This is why Week 2's unit economics work treats "infrastructure cost per customer" as its own line rather than lumping it into fixed OpEx.

### 6.1 Breakeven Analysis

Fixed and variable costs only become actionable once you plot them against volume. The chart below is a new, illustrative breakeven model consistent with VerifAI's cost structure: **€18,500/month in fixed costs** (the same OpEx total from Section 2.3's income statement), **€283/customer/month in variable cost** (approximating the 28.3% COGS ratio applied to average revenue per customer), and **€1,000/customer/month in average revenue**.

![Line chart showing fixed costs as a flat line, total cost rising with customer volume, and revenue rising faster, crossing at approximately 26 customers which marks the breakeven point](assets/week01-breakeven-analysis.png)

```
Breakeven volume = Fixed Costs / (Price per customer − Variable cost per customer)
                  = €18,500 / (€1,000 − €283)
                  = €18,500 / €717
                  ≈ 26 customers
```

Below ~26 customers, fixed costs exceed the contribution generated from sales and the business operates at a loss. Above that point, **operating leverage** kicks in: because fixed costs are already covered, each additional customer contributes almost entirely to profit (minus their €283 variable cost). This is exactly the mechanism behind why SaaS companies can look unprofitable while small and then swing to strong profitability once they cross volume thresholds — the cost structure doesn't change, only which side of breakeven you're standing on.

---

## 📕 Common Mistakes

- **Confusing profit with cash.** The single most common error among first-time financial readers — see Section 5. Always ask "where's the cash flow statement?" before trusting an income statement alone.
- **Treating gross margin and operating margin as interchangeable.** A healthy gross margin does not imply a healthy operating margin — they answer different questions (Section 2.2).
- **Ignoring deferred revenue.** Engineers new to finance frequently mis-model prepaid contracts as immediate revenue, which overstates performance and misstates the balance sheet (Section 3.3).
- **Assuming all costs are fixed or all are variable.** Most companies have a genuine mix, and the split determines both margin ceiling and operating leverage (Section 6).
- **Building a model that doesn't balance.** If Assets ≠ Liabilities + Equity, there is an arithmetic or conceptual error — never "round it out" without finding the root cause.

## 🚩 Red Flags Checklist — Signs a Company's Financials Are Deteriorating

Use this checklist when reviewing any company's financials — your own, a portfolio company's, or a vendor's:

1. **Cash flow from operations is negative while the income statement shows a profit**, for more than one consecutive period — a strong early warning that accrual profit is being propped up by timing effects, not real cash generation.
2. **Accounts receivable growing faster than revenue** — customers are taking longer to pay, or revenue quality is weakening (e.g., discounting to book growth).
3. **Deferred revenue shrinking relative to new bookings** — a sign that renewal/upfront-payment momentum is slowing even if headline revenue still looks fine.
4. **Gross margin compressing quarter over quarter** without a clear strategic reason (e.g., a deliberate low-margin land-grab) — often means COGS (especially inference/compute cost for AI products) is outgrowing pricing power.
5. **Rising reliance on financing activities** to fund operating cash shortfalls, period after period — healthy companies are eventually funded by operating cash flow, not perpetual capital raises.
6. **Net working capital turning sharply negative** without an explained cause — can signal the company is stretching payables (not paying suppliers on time) to manage a cash crunch.
7. **One-off/non-recurring items appearing every period** — if "one-time" charges recur every quarter, they are not actually one-time; this is a common way to make "adjusted" profit metrics look better than reality.

---

## 📘 Practical Assignment

**Build your fictional AI SaaS company's baseline financials.**

1. **Define the business model.** Use VerifAI (or invent your own name) and specify:
   - Enterprise subscription tiers (monthly + annual)
   - Usage-based AI inference charges
   - Enterprise implementation/onboarding fees

2. **Build a one-month income statement.** Include: subscription revenue, usage revenue, implementation fees → total revenue; cloud infra, inference API costs, support salaries → COGS → gross profit; engineering, S&M, G&A → OpEx → operating profit → (estimate tax) → net profit.

3. **Build a balance sheet** (single point in time) with cash, accounts receivable, equipment as assets; accounts payable, deferred revenue, accrued salaries as liabilities; share capital + retained earnings as equity. **Confirm it balances.**

4. **Build a simple cash flow statement** reconciling net profit to the change in cash, accounting for deferred revenue and receivables timing.

5. **Write a one-paragraph answer:** *"Explain, using your own numbers, how this company could be profitable on paper but run out of cash within two quarters."*

**Deliverable:** `portfolio/01-company-financial-baseline.xlsx` — three tabs (Income Statement, Balance Sheet, Cash Flow Statement), with a short notes tab explaining your assumptions.

---

## ✅ Self-Test (answer without looking back)

1. What single equation must a balance sheet always satisfy?
2. A customer prepays €24,000 for a 2-year contract. How much revenue do you recognize this month, and where does the rest sit?
3. Name two reasons a profitable company might still run out of cash.
4. Is cloud inference cost for an AI SaaS product usually fixed or variable? Why does that matter for gross margin?
5. What is the difference between what gross profit tells you and what operating profit tells you?
6. What is the difference between accrual accounting and cash accounting, and which one does the income statement use?
7. Using VerifAI's breakeven numbers (€18,500 fixed costs, €1,000 revenue/customer, €283 variable cost/customer), approximately how many customers are needed to break even, and what happens to profit above that point?
8. Name three items from the "Red Flags Checklist" that would make you concerned about a company's financial trajectory even if its most recent income statement showed a profit.

<details>
<summary><b>Click to reveal answers</b></summary>

1. Assets = Liabilities + Equity.
2. €1,000/month (24,000 ÷ 24); the remaining €23,000 sits as deferred revenue (a liability) and is recognized €1,000/month going forward.
3. Any two of: customers paying on delayed terms, upfront costs ahead of revenue (hiring, infra), rapid growth consuming cash faster than it returns, non-cash vs. cash timing mismatches (e.g., loan principal repayments).
4. Variable — it scales with usage/customer volume; it directly determines gross margin ceiling, unlike fixed engineering salaries which don't vary with customer count.
5. Gross profit tells you whether the *product itself* is profitable to deliver (unit economics of the core offering); operating profit tells you whether the *whole business*, including overhead and growth spend, is profitable.
6. Accrual accounting records revenue/expenses when earned/incurred regardless of cash timing; cash accounting records them only when cash moves. The income statement uses accrual accounting — which is exactly why it can diverge from the cash flow statement.
7. Breakeven ≈ €18,500 / (€1,000 − €283) ≈ 26 customers. Above that volume, fixed costs are already covered, so each additional customer contributes almost entirely to profit (operating leverage).
8. Any three of: negative operating cash flow alongside reported profit, receivables growing faster than revenue, shrinking deferred revenue relative to bookings, compressing gross margin without strategic reason, rising reliance on financing to cover operating shortfalls, sharply negative working capital, or recurring "one-off" charges.

</details>

---

## 📚 Resources

1. [NYU Stern — Prof. Aswath Damodaran's site](https://pages.stern.nyu.edu/adamodar/) — free valuation and corporate finance material from one of the most cited finance academics globally.
2. Book: ***Financial Intelligence*** — Karen Berman and Joe Knight. The best non-accountant's guide to reading financial statements; read Chapters 1–5 this week.
3. [Investopedia — Financial Statements](https://www.investopedia.com/terms/f/financial-statements.asp) — quick reference for terminology.

---

## ➡️ Next: [Week 2 — SaaS Unit Economics](week-02-saas-unit-economics.md)

Having learned to read the three statements, Week 2 zooms into the metrics that matter specifically for a recurring-revenue software business: MRR, ARR, CAC, LTV, churn, and payback period.
