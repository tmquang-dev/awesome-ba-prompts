# BA Copilot Pro v2.2 — Agentic Prompt Cookbook

> **Language:** **English** | [Tiếng Việt](vi/PROMPT_COOKBOOK.md)  
> **Usage Guide:** [Complete Usage Guide](USAGE_GUIDE.md)

Unlike legacy 20-line chatbot templates, `ba-copilot-pro` v2.2 already embeds Senior BA discipline (INVEST, Gherkin, Decision Tables, State Matrices, Concurrency/Idempotency, Safe Mermaid, Python ROI/IRR verification, UAT/Migration/RTM, and 3-Lens Adversarial Audits) inside its 7 playbooks.

Use these **35+ short, copy-paste Agentic Prompt Starters** (2–4 lines each) to trigger the exact playbook, Rigor Tier (`Lite/Standard/Enterprise`), tool, and output format you need. Replace bracketed `[placeholders]` with your context — and write in **any language** you prefer!

---

## Quick Index
- [1. Discovery & Elicitation (Playbook 01)](#1-discovery--elicitation-playbook-01)
- [2. Agent-Ready Specs, User Stories & Rules (Playbook 02)](#2-agent-ready-specs-user-stories--rules-playbook-02)
- [3. Process Modeling, Visuals & Prototypes (Playbook 03)](#3-process-modeling-visuals--prototypes-playbook-03)
- [4. Strategy, Governance, Finance & Comms (Playbook 04)](#4-strategy-governance-finance--comms-playbook-04)
- [5. Audits, Change Impact & Safeguards (Playbook 05)](#5-audits-change-impact--safeguards-playbook-05)
- [6. AI & LLM Product Feature BA (Playbook 06)](#6-ai--llm-product-feature-ba-playbook-06)
- [7. UAT, Data Migration, RTM & Release Readiness (Playbook 07)](#7-uat-data-migration-rtm--release-readiness-playbook-07)
- [8. Career Coaching (`ba-career-coach`)](#8-career-coaching-ba-career-coach)
- [9. Multi-Step Power Combos (End-to-End Workflows)](#9-multi-step-power-combos-end-to-end-workflows)

---

## 1. Discovery & Elicitation (Playbook 01)

### 1.0 Problem Framing & Anti-Order-Taker Check (Before Writing a Spec!)
> **Triggers:** Separates problem from premature solution, runs Impact Mapping/JTBD, quantifies Cost of Doing Nothing, and tests `$0` process alternatives.
```text
A stakeholder asked us to build: "[describe requested feature/dashboard/tool]".
Before drafting any spec, run the Problem Framing & Anti-Order-Taker Gate: separate the true problem from the proposed solution, quantify the Cost of Doing Nothing over 12 months, propose a $0 process-first alternative, and recommend Proceed / Pivot / Stop.
```

### 1.1 Pre-Meeting Stakeholder Intel & Silent Stakeholders
> **Triggers:** Web/workspace grounding, political risk flags, silent stakeholders, 5 high-leverage questions.
```text
Prepare a pre-meeting intelligence brief for my upcoming discovery call with [Name, Title] at [Company/Department] about [initiative].
Known context/tensions: [brief background].
Identify silent stakeholders who could block us later, top alignment risks, and the single must-ask question.
```

### 1.2 Guided Progressive Discovery Interview (Vague Idea → Spec)
> **Triggers:** 1–2 questions per turn with A/B/C defaults + rolling synthesis every 2 turns.
```text
I need to specify a new feature: [1–2 sentence vague idea] for [domain/product].
Do NOT draft the spec yet — run a Guided Discovery interview with me (1–2 questions per turn with recommended A/B/C options) until we lock scope, rules, and edge cases.
```

### 1.3 60-Minute Discovery Workshop Agenda & Funnel Questions
> **Triggers:** Timeboxed agenda prioritizing elicitation over slides + conflict-probing questions.
```text
Design a 60-minute [kickoff / requirements workshop / 1:1 interview] agenda for [project].
Attendees: [list names & roles].
Include conversational funnel questions that expose conflicting priorities between [Team A] and [Team B].
```

### 1.4 Tough Stakeholder Roleplay Practice
> **Triggers:** Realistic in-character pushback + post-session debrief of missed hidden concerns.
```text
Roleplay as [Name, Title], who is [cautious/resistant] toward [project] because [reason].
Stay realistically vague and hide 2–3 unspoken concerns until I probe for them. Answer one question at a time; when I say "break character", debrief what I missed and rewrite my 2 weakest questions.
```

### 1.5 Raw Meeting Notes / Transcript → Structured REQs + BLUF Email
> **Triggers:** Provenance tagging (`[CONFIRMED/INFERRED/ASSUMPTION/CONFLICT]`) + send-ready summary `<350` words.
```text
Extract structured requirements from [attached transcript / notes below] for [project] (Attendees: [list]).
Tag every requirement with provenance, flag contradictions between speakers, and draft a ready-to-send BLUF summary email (<350 words) leading with decisions and action items.
```

### 1.6 One-Page Elicitation Plan
> **Triggers:** Technique selection matrix + sequencing + single-source risk flags.
```text
Build a 1-page elicitation plan for [initiative] over [X weeks].
Stakeholder groups: [list]. Already settled/existing docs: [list or inspect docs/].
Recommend the best technique per group, engagement order, and missing stakeholder risks.
```

---

## 2. Agent-Ready Specs, User Stories & Rules (Playbook 02)

### 2.1 Sprint-Ready User Story (Urgent Mode)
> **Triggers:** INVEST + SPIDR Slicing Flag + Decision Table + State Matrix + Constraints Matrix + Gherkin AC + `<=3` A/B/C decisions.
```text
Write an Agent-Ready User Story + Gherkin AC for: [feature & core limits/rules].
Context: [domain / check repo files if present].
Urgent mode for Sprint Planning — ship the complete draft immediately with danger-rated assumptions and at most 3 blocking A/B/C decisions.
```

### 2.2 Oversized Epic / Story Slicer (SPIDR)
> **Triggers:** 2 vertical slicing options where Slice 1 ships demonstrable E2E value + recommendation.
```text
This Epic/Story is too big for one Sprint: "[paste epic or story description]".
Context & constraints: [system, team size, sprint length].
Propose 2 vertical slicing options using SPIDR (no horizontal backend/frontend splits), recommend one, and flag any slice still too large.
```

### 2.3 Full Agent-Ready BRD / PRD
> **Triggers:** Dynamic FR/BR/NFR counts, full Traceability IDs (`OBJ → FR → BR → AC`), Constraints vs. Assumptions, save to `docs/ba/`.
```text
Draft an Agent-Ready BRD/PRD for [project name & goal] and save it to docs/ba/[slug].md.
Inspect existing workspace docs/schemas first. Include Objectives, Non-Goals, Mermaid flow, RACI, Business Rules + Decision Table, State Matrix, Gherkin ACs, and Danger-Rated Assumptions.
Run check_traceability.py --strict after saving.
```

### 2.4 Policy / Contract → Atomic Business Rules & Decision Table
> **Triggers:** Constraint/Computation/Derivation/Inference extraction + complete condition-action matrix + gap flags.
```text
Extract all atomic business rules from [attached policy PDF / text below].
Collapse all multi-condition or tiered rules into deterministic Decision Tables, flag every overlapping or missing branch, and list A/B/C validation questions for stakeholders.
```

### 2.5 Codebase-Aware Data Dictionary
> **Triggers:** Reads actual Prisma/SQL/OpenAPI/TS models first, matches repo naming convention, flags PII & ambiguity.
```text
Inspect [path to schema/models/OpenAPI or pasted fields] and build a complete Data Dictionary.
Match our repo's existing naming convention, classify PII/sensitivity per field, specify validation/rounding rules, and flag ambiguous fields or missing audit/idempotency columns.
```

### 2.6 Cross-System API / Event Integration Field Mapping
> **Triggers:** Source → Transform → Target field mapping, Auth/SLA/Versioning contract, Retry/Idempotency/DLQ policy.
```text
Build a Cross-System Integration Field Mapping Specification between [Source System, e.g., OMS] and [Target System, e.g., ERP] for [event/endpoint].
Inspect existing schemas/contracts in the repo first. Output the Contract Header, Field-Level Mapping Table (transformations, null defaults, rounding, PII), and Retry + Dead-Letter Queue (DLQ) replay policy.
```

---

## 3. Process Modeling, Visuals & Prototypes (Playbook 03)

### 3.1 Brownfield As-Is Extraction (Detect `[CODE-DRIFT]`)
> **Triggers:** Reads real controllers/jobs/enums first, outputs BPMN-ready structure, exposes gaps between docs and code.
```text
Inspect [code paths / controllers / cron jobs] to map the ACTUAL As-Is process for [business process].
Output a BPMN-ready structure (Pools, Lanes, Events, Verb-Noun Tasks, exact Gateway conditions, Message Flows) and flag every [CODE-DRIFT] where implementation differs from [stated policy / docs].
```

### 3.2 As-Is → To-Be Process Redesign + Safe Mermaid
> **Triggers:** Pain-point delta table, syntax-safe quoted Mermaid swimlanes, phased rollout & migration risks.
```text
Redesign this As-Is process into a To-Be workflow solving [top pain points] within [budget/regulatory/tech constraints]:
[describe As-Is or point to file].
Output a Pain-Point → Change → Quantified Impact table, a syntax-safe Mermaid Flowchart with swimlanes, and a 2-phase rollout plan.
```

### 3.3 5 Whys Root Cause Analysis
> **Triggers:** Causal chain(s), Root Cause vs. Contributing Factor table, cheap pre-solution validation steps.
```text
Run a structured 5 Whys Root Cause Analysis on this operational/product issue: [symptom + metrics/timeline].
Separate true root causes from contributing factors, rank by likelihood + evidence, and propose 2–3 cheap validation checks before recommending solutions.
```

### 3.4 First-Week Operations SOP
> **Triggers:** Day-1 step-by-step instructions, `WARNING` callouts for error-prone steps, Exceptions Table, 1-screen Quick Card.
```text
Convert [process description / file] into a First-Week SOP for [role, e.g., Tier-1 Support Agents].
Known tricky steps: [list]. Known exceptions: [list].
Include an Exceptions Playbook table and a 1-screen quick-reference card at the end.
```

### 3.5 System Visuals Suite (Sequence + State + ERD)
> **Triggers:** Syntax-safe Mermaid `sequenceDiagram` (with `alt` timeouts), `stateDiagram-v2` (with reconciliation states), and `erDiagram`.
```text
Generate syntax-safe Mermaid diagrams for [feature/system]:
1. sequenceDiagram showing API/Event interactions plus timeout and error `alt` branches
2. stateDiagram-v2 covering the full entity lifecycle including failure/reconciliation states
3. erDiagram with PK/FK, types, cardinality, and key integrity rules.
```

### 3.6 UI Design Gap Audit & Clickable HTML Prototype
> **Triggers:** Design/Figma/screenshot inspection for missing UI states OR standalone single-file `.html` stakeholder mockup.
```text
[Attach Figma link/screenshots OR describe workflow]:
1. Inspect the UI flow and flag every missing state (Empty, Loading, Error, Permission Denied, Timeout, Overflow).
2. Build a self-contained single-file HTML clickable prototype (saved to docs/ba/[slug]-prototype.html) so stakeholders can click through the happy path and key edge cases before engineering starts.
```

---

## 4. Strategy, Governance, Finance & Comms (Playbook 04)

### 4.1 Stakeholder Map & Influence Strategy
> **Triggers:** Interest/Influence + Attitude with evidence + tailored non-generic engagement + key champion & pre-alignments.
```text
Build a Stakeholder Map and Influence Analysis for [project] involving: [list people, roles, departments, known attitudes].
Avoid generic advice ("keep informed") — give specific channels, cadence, recurring check-in questions, who to pre-align 1:1, and derailment triggers.
```

### 4.2 RACI Matrix & Authority Bottleneck Audit
> **Triggers:** Hard RACI validation (1 A, >=1 R, >3 C bottleneck, >4 A overload) + real authority mismatch critique.
```text
Create a RACI matrix for [project] covering Activities: [list] and Roles: [list].
Audit for decision bottlenecks (>3 C), overloaded owners (>4 A), unused roles, and flag any Accountable role that lacks real organizational authority to sign off.
```

### 4.3 Stakeholder Conflict Mediation
> **Triggers:** Underlying needs analysis, 3 resolution options (concessions & impact), tailored framing & facilitation talking points.
```text
Mediate a requirement conflict under constraints [budget/timeline/tech]:
- [Stakeholder A, Role] demands [X] because [reason].
- [Stakeholder B, Role] demands [Y] because [reason].
Uncover underlying needs, compare 3 resolution paths, recommend which to pitch first, and write neutral facilitation talking points.
```

### 4.4 MoSCoW / RICE / WSJF Prioritization + 30% Budget Cut Plan
> **Triggers:** Non-tautological rationale, deferral risk, and Must-Have descope fallback.
```text
Prioritize these requirements for [project] under [deadline/budget/capacity] using [MoSCoW / RICE / WSJF]:
[list items or point to docs/ba/file.md].
Include deferral risk, dependencies, and explicitly show which "Must Have" items can be slimmed down if timeline or budget is cut by 30%.
```

### 4.5 CFO Business Case (Tool-Verified ROI, Fixed/Variable OPEX Ramp-Up, Discounted Payback, IRR & Tail Risk)
> **Triggers:** Executes `financial_case_calc.py` with adoption ramp-up (`--ramp-curve`), `--variable-opex`, and `--leakage-stress` — 0% arithmetic drift + Discounted Payback + IRR + 4-way sensitivity + Tail Risk (`Combined + Leakage`) + Hard vs. Soft savings audit.
```text
Build a CFO-ready financial business case for [project].
Parameters: CAPEX [X] over [N] build months, fixed OPEX [Y1]/month + variable usage OPEX [Y2]/month, steady-state gross benefit [Z]/month starting Month [M] with adoption ramp curve [e.g., 25,60,100%], horizon [24/36] months, WACC [10%], optional leakage stress [L]/month.
Run financial_case_calc.py for Base, -30% Benefit, +30% Cost, Combined Stress, Leakage Stress, Tail Risk (Combined + Leakage), Break-Even, Discounted Payback, IRR, and NPV; audit Hard vs. Soft Savings and write a 30-second CFO summary.
```

### 4.6 Executive Comms Pack (BLUF Email / Quick Slack / Tech-to-Biz)
> **Triggers:** Strict word caps (`<250w` email, `<100w` Slack, `<200w` zero-jargon translation) + RAG status + quantified impact.
```text
Draft a [BLUF Executive Status Email (<250w) / Quick Slack message (<100w) / Tech-to-Business translation (<200w)] for [audience].
Facts/tech explanation: [paste notes, PRs, or developer message].
Pending decisions needed: [list]. Lead with RAG status, decision recommendation, and quantified impact.
```

### 4.7 Buy vs. Build & Weighted RFP Vendor Evaluation
> **Triggers:** 3–5 year TCO comparison (incl. switching/lock-in cost), Weighted RFP Scoring Matrix with Pass/Fail gates, scripted live-demo edge cases, and contract guardrails.
```text
Run a Buy vs. Build & Weighted RFP Vendor Evaluation for [capability, e.g., Enterprise Billing / CRM / AI Support Platform].
Options: [Vendor A], [Vendor B], and [Build In-House]. Constraints: [budget, compliance, data residency, target launch].
Compare 3-year TCO (verified via financial_case_calc.py) including switching/exit cost, build a Weighted RFP Matrix with mandatory pass/fail gates, script 4 tough live-demo edge cases, and list the top 3 contract guardrails.
```

---

## 5. Audits, Change Impact & Safeguards (Playbook 05)

### 5.1 Codebase-Aware Change Request Impact Analysis (6 Dimensions)
> **Triggers:** Inspects repo/tracker first, outputs CR Verdict, `CR-REQ` ADD/MODIFY/DEPRECATE delta, Decision Table, Rollback triggers, 3 options, RACI, Safe Mermaid.
```text
Inspect the current codebase/docs [and issue tracker if connected] and run a 6-dimension Change Request Impact Analysis for: [describe CR & urgency].
Deliver a clear Verdict, traceable Requirements Delta + Gherkin ACs, Rollback Triggers, 3 Delivery Options, Danger-Rated Assumptions, and a ready-to-send executive approval email.
```

### 5.2 3-Lens Adversarial Spec Audit + Traceability Check
> **Triggers:** Runs `check_traceability.py --strict`, audits via QA + Tech Lead + Security lenses, gives drop-in rewrites.
```text
Run check_traceability.py --strict on [docs/ba/ or pasted spec], then audit it through all 3 adversarial lenses (QA concurrency/boundaries, Tech Lead scale/rollback, Security/Fraud/Compliance).
Rank findings by Severity (Blocker / High / Medium) with concrete drop-in rewrites for every defect.
```

### 5.3 Assumptions Audit (Danger Rating `L×I / 25`)
> **Triggers:** Uncovers implicit/unstated assumptions, ranks highest danger first, unsoftened, with `<1 day` validation tests.
```text
Run an unsoftened Assumptions Audit on [paste proposal / point to docs/ba/file.md].
Expose both stated and hidden implicit assumptions, rank by Danger Score (Likelihood 1–5 × Impact 1–5), explain what breaks if false, and give the cheapest validation test (<1 day) for each.
```

### 5.4 Scope Creep Detection & Disposition
> **Triggers:** Baseline scope diff + Absorb / Defer / Reject / Escalate recommendations.
```text
Compare our signed Scope Statement ([paste or file]) against the current requirements list ([paste or file]).
Classify every item as In-Scope, Scope Creep, or Ambiguous, and assign a disposition (Absorb / Defer to Phase 2 / Reject / Formal CR) with 1-sentence rationale.
```

### 5.5 12-Month Solution Pre-Mortem & Context-Specific Risk Register
> **Triggers:** 5 plausible failure narratives + 1 action this month per failure + zero generic filler risks.
```text
Run a 12-month Solution Pre-Mortem and Risk Register for [proposed solution / spec file].
Write the 5 most plausible failure narratives (what failed, ignored early warning sign, who got hurt) with 1 action we must take this month for each — plus a concise Risk Register separating BA-influenceable risks from escalations.
```

---

## 6. AI & LLM Product Feature BA (Playbook 06)

### 6.1 AI / LLM Feature Specification (Hybrid Rule Engine + Eval Contract)
> **Triggers:** AI Fit & Authority Boundary Gate, Deterministic Routing Decision Table, Confusion Matrix, Golden Eval Dataset (`EVAL-###`), Shadow → Canary → Circuit Breaker, Prompt Injection & Token Surge guards.
```text
Write a full Agent-Ready specification for an AI/LLM feature: [describe AI capability, volume, business goal, constraints].
Enforce the Hybrid LLM + Deterministic Policy Rule Engine boundary, build the AI Routing Decision Table, define the Asymmetric Error Cost & Golden Eval Contract (EVAL-###), add Gherkin ACs for Prompt Injection / Timeout / Circuit Breaker, and model Token Cost + 5x peak-surge graceful degradation.
```

### 6.2 AI Feature Risk & Feasibility Audit (Pre-Approval Gate)
> **Triggers:** Adversarial check on hallucination, threshold gaming/smurfing, PII/privacy compliance, leakage ROI impact.
```text
Audit this proposed AI feature ([paste proposal or file]) before executive approval.
Stress-test: (1) Which decisions MUST be moved out of the LLM into deterministic rules, (2) Prompt injection / threshold-gaming abuse vectors, (3) PII compliance gaps, and (4) how a 2%–3% false-positive leakage rate affects payback using financial_case_calc.py.
```

---

## 7. UAT, Data Migration, RTM & Release Readiness (Playbook 07)

### 7.1 Legacy Data Migration & Cut-Over Specification (Freeze or Zero-Downtime CDC)
> **Triggers:** Pre-Migration Data Profiling (dirty-data audit), Freeze vs. Zero-Downtime Dual-Write/CDC selection, cleansing/mapping table, dry-run reconciliation checksums (`0.00` variance), rollback Point of No Return.
```text
Write a Data Migration & Cut-Over Specification for migrating [entities & historical depth, e.g., 24m open balances] from [Legacy System] to [New System] under downtime constraint [scheduled freeze window OR 24/7 zero downtime].
Inspect available schemas first. Include Pre-Migration Data Profiling, Cut-Over pattern (Freeze vs. Zero-Downtime Dual-Write/CDC), Field Mapping & Cleansing rules, ordered load sequence, Dry-Run Reconciliation Gate (row counts + 0.00 control totals), and Rollback Point of No Return.
```

### 7.2 UAT Execution Pack, Defect Triage & Business Sign-Off
> **Triggers:** UAT Entry/Exit Criteria, traceable Business Scenario Matrix (`UAT-###`), `S1–S4` severity triage SLA, Business Sign-Off template.
```text
Create a UAT Execution Pack from [docs/ba/file.md or feature scope] for [release name].
Include UAT Entry/Exit Criteria, Business Scenario Matrix covering every Must-Have FR/BR/AC across all RBAC roles, S1–S4 Defect Triage SLA table, and a formal Business Sign-Off block.
```

### 7.3 Requirements Traceability Matrix (RTM) & Go/No-Go Release Readiness
> **Triggers:** Runs `check_traceability.py --strict`, builds full `OBJ → FR → BR → US → AC → UAT` RTM, Go/No-Go checklist, and 30/60/90-day Benefit Realization KPI audit.
```text
Run check_traceability.py --strict on [docs/ba/], then generate:
1. Full Requirements Traceability Matrix (OBJ -> FR -> BR -> US -> AC -> UAT) flagging any uncovered requirement
2. Go/No-Go Release Readiness & Hypercare Checklist
3. 30 / 60 / 90-Day Post-Launch Benefit Realization plan tracking real P&L and KPI impact against OBJ-###.
```

---

## 8. Career Coaching (`ba-career-coach`)

> Invoke explicitly with `/ba-career-coach` (or *"Use the `ba-career-coach` skill..."*).

- **CV Experience Translation:**
  > `/ba-career-coach Translate my [X years] experience as a [Customer Support Lead / QA / Operations Analyst] into credible Business Analyst resume bullets. Ask me for concrete metrics first and flag anything that sounds inflated.`
- **Live Realistic BA Mock Interview:**
  > `/ba-career-coach Interview me for a [Junior / Mid / Senior] BA role at a [Fintech / SaaS / E-commerce] company. Ask one behavioral or scenario question at a time, push back on generic answers, and give a harsh debrief after 8 questions.`
- **Practice Case + Live Stakeholder Roleplay:**
  > `/ba-career-coach Generate a messy realistic BA practice case in [Logistics / Healthcare / Retail] with 4–5 conflicting stakeholders and hidden concerns. Do not solve it — stay in character as whichever stakeholder I interview.`
- **Harsh Senior BA Portfolio Review (Grade A–F):**
  > `/ba-career-coach Review my practice [BRD / User Story / Use Case] below as a tough Senior BA reviewing a new hire before a stakeholder meeting. Give a letter grade A–F, top 3 issues, line-level rewrites, and honest hiring-manager feedback.`

---

## 9. Multi-Step Power Combos (End-to-End Workflows)

### Combo A: Greenfield Feature from Raw Idea → Dev-Ready Package
1. **Turn 1 (Discovery):** `"Run a Guided Discovery interview (1–2 questions with A/B/C defaults) for [feature idea]."`
2. **Turn 2 (BRD + Visuals):** `"Synthesize our locked decisions into docs/ba/[slug]-brd.md with Decision Tables, State Matrix, and syntax-safe Mermaid diagrams. Run check_traceability.py --strict."`
3. **Turn 3 (Prototype + Slice):** `"Generate a clickable prototype docs/ba/[slug]-prototype.html for stakeholder demo, and slice the BRD into Sprint-ready vertical User Stories in docs/ba/[slug]-stories.md."`
4. **Turn 4 (Pre-Sign-Off Gate):** `"Run a 12-month Solution Pre-Mortem, Assumptions Danger Audit, and 3-Lens Adversarial Audit on docs/ba/ — patch any Blocker/High issues inline."`

### Combo B: Brownfield Urgent Executive Change Request
1. **Turn 1 (Ground & Impact):** `"Inspect our repo schema/jobs/docs and run a 6-dimension Change Request Impact Analysis for [CR]. Output verdict, rollback triggers, 3 delivery options, and blocking A/B/C decisions."`
2. **Turn 2 (Executive Alignment):** `"Draft both a <100w Slack ping and a <250w BLUF email for leadership to sign off on Option 2 by [deadline]."`
3. **Turn 3 (Spec Delta):** `"Once Option 2 is approved, write the incremental User Stories + Gherkin ACs + zero-regression shadow-run checklist to docs/ba/cr-[id].md and verify with check_traceability.py --strict."`

### Combo C: AI Product Pitch to Executive Board / CFO
1. **Turn 1 (Spec + Verified Finance):** `"Build the AI Feature BA Spec (Playbook 06) and run financial_case_calc.py for [AI initiative + cost/benefit numbers + leakage stress]."`
2. **Turn 2 (Board Defense):** `"Run an unsoftened Assumptions Audit + 12-month AI Pre-Mortem (threshold gaming, mega-sale token surge, soft-savings P&L trap) and summarize 3 mandatory funding gates in a 30-second CFO brief."`
