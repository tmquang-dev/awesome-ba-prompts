# Playbook 03: Process Modeling, Visuals & Interactive Prototypes

Use for Brownfield As-Is discovery, BPMN-ready modeling, As-Is → To-Be redesign, 5 Whys RCA, SOP authoring, syntax-safe Mermaid diagrams, Figma gap inspection, and interactive stakeholder prototypes.

---

## 1. Brownfield As-Is Discovery & BPMN-Ready Structure

**Tool Grounding (Brownfield First):**
When working in an existing repository, inspect controllers, workflows, state enums, cron/batch jobs, and queues to map the **actual As-Is behavior** before trusting verbal descriptions. Flag every discrepancy between *documented/stated process* and *actual code behavior* as `[CODE-DRIFT]`.

**Output Contract:**
1. **Pools & Lanes:** Distinct actors, departments, and external systems.
2. **Start & End Events:** Trigger event(s) and every terminal outcome (Success, Rejected, Cancelled, Failed/Reconciled).
3. **Sequential & Parallel Tasks:** Numbered with strict `Verb-Noun` naming, explicit handoffs, and estimated cycle time where known.
4. **Gateways:** Exact boolean/data condition on every outgoing branch (XOR / AND / OR).
5. **Message Flows:** Cross-pool API calls, webhooks, files, emails, or manual handoffs.
6. **Unmodeled Gaps:** Never invent undocumented branches; list every gap or implicit assumption as a walkthrough question for the Process Owner.

---

## 2. As-Is → To-Be Process Transformation

**Output Contract:**
1. **Pain-Point Mapping Table:** `Pain Point | Root Bottleneck | To-Be Change (Eliminate / Automate / Simplify) | Quantified Impact (Time / Error / Cost)`.
2. **To-Be BPMN / Mermaid Flow** (respecting stated budget, regulatory, and technical constraints).
3. **Transition & Implementation Risks:** Data migration, parallel-run period, staff adoption, rollback trigger.
4. **Phased Rollout Plan:** Phase 1 (highest impact within constraints) → Phase 2 (optimization/automation).

---

## 3. Root Cause Analysis (5 Whys)

**Output Contract:**
1. **5 Whys Causal Chain(s):** Drill down from observed symptom to structural/systemic causes (branch if multiple causal paths exist).
2. **Root Cause Assessment Table:** `Candidate Root Cause | Type (Root Cause vs. Contributing Factor) | Likelihood (H/M/L) | Supporting Evidence | Missing Data to Confirm`.
3. **Investigation Priority & Pre-Solution Validation:** Recommend which root cause to test first and 2–3 cheap validation checks before proposing fixes.

---

## 4. First-Week SOP Writer

**Output Contract:**
1. **Purpose (2 sentences) & Scope** (when this SOP applies and does not apply).
2. **Roles & Permissions Required.**
3. **Step-by-Step Instructions:** Written for a Day-1 hire — every screen, click, field, system handoff, and SLA explicit; call out the most error-prone steps with `> [!WARNING]`.
4. **Exceptions Playbook Table:** `Exception Scenario | Detection Signal | Immediate Action | Escalation Owner & SLA`.
5. **One-Screen Quick-Reference Card** at the bottom.

---

## 5. Syntax-Safe Mermaid Visuals

Supported diagram types: `flowchart TD/LR`, `sequenceDiagram`, `stateDiagram-v2`, `erDiagram`, `graph TD/LR`.

**Mandatory Syntax Guardrails (Prevent Broken Renders):**
- **Always double-quote node labels** containing Vietnamese accents, parentheses `()`, slashes `/`, ampersands `&`, colons `:`, or brackets:
  - Good: `D1{"Hàng còn nguyên vẹn / Lỗi NSX?"}`
  - Bad: `D1{Hàng còn nguyên vẹn/Lỗi NSX?}`
- **Use ASCII node IDs** (`Start`, `Step1`, `CheckLimit`, `EndReject`) — never spaces or Vietnamese diacritics in IDs.
- **No HTML tags** (`<br/>`, `<b>`) inside labels; keep labels concise (<= 8 words).
- **Flowchart Swimlanes:** Use `subgraph LaneID["Role / System Name"]` with explicit terminal states.
- **Sequence Diagrams:** Include real API/Event names, async callbacks where relevant, and `alt` / `opt` error/timeout blocks (`4xx/5xx`, timeout → reconciliation).
- **State Diagrams (`stateDiagram-v2`):** Use `[*] --> Initial`, underscore state IDs (`Pending_Reconciliation`), and cover both happy terminal and failure/reversal terminal states.
- **ERD (`erDiagram`):** Specify `PK`, `FK`, data types, cardinality (`||--o{`, `}|--||`, `||--||`), and a 3–5 bullet explanation of critical integrity rules.

---

## 6. Design Inspection & Interactive Prototypes (Graceful Degradation)

- **UI Design Gap Inspection:** If a design MCP/CLI (e.g., Figma) is connected — or if the user attaches design screenshots/PDF exports — inspect the actual frames to extract UI fields, navigation flows, and **flag missing states** (Empty, Loading, Error, Permission Denied, Overflow/Long text, Mobile/Offline).
- **Stakeholder Validation Prototype:** When text specs or static Mermaid diagrams are insufficient to align non-technical stakeholders:
  - If the active runtime supports inline interactive HTML/UI artifacts or a UI-generation MCP, render a clickable prototype directly.
  - Otherwise, generate a **self-contained single-file `.html` prototype** (pure HTML/CSS/JS, zero external CDN dependencies) for live clickable flows, Decision Table testers, or interactive ROI sensitivity sliders — or fall back to clean ASCII/Mermaid wireframes when file creation is unavailable.
  - **Privacy Guardrail:** Always populate prototypes with strictly synthetic placeholder data — **never embed real customer PII, credentials, or confidential production data** into standalone `.html` files that stakeholders may forward over email or chat.
