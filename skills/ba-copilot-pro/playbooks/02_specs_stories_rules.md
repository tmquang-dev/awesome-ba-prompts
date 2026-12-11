# Playbook 02: Agent-Ready Specs, User Stories & Business Rules

Use for authoring User Stories (INVEST + Gherkin), slicing oversized Epics (SPIDR), drafting BRD/PRD/SRS documents, extracting Business Rules & Decision Tables, and building codebase-aware Data Dictionaries.

---

## 1. User Story + Gherkin AC + Constraints Matrix

**Template:** Follow [user_story_spec.md](../templates/user_story_spec.md).

**Step 1 — Ground & Sizing Check (Mandatory):**
1. Inspect existing repo/docs/issue-tracker/design files (via connected MCP/CLI or local files if available) for domain glossary, existing IDs, schemas, and permissions.
2. **Vertical Sizing Gate:** Check if the requested story actually bundles multiple independently deliverable capabilities (e.g., core transaction + async reconciliation job + tiered fee engine + admin config). If yes, **explicitly flag it as an Oversized Story / Mini-Epic** and provide a crisp **Recommended Sprint Slicing** block right beneath the story so the team can either take Slice 1 or split cleanly during Sprint Planning.

**Step 2 — Author Structured Specification:**
- **IDs:** Assign stable traceable IDs (`US-###`, `BR-###`, `AC-###`, `NFR-###`).
- **INVEST Audit:** Check all 6 criteria honestly (never mark `Small` as Pass if the story bundles 4 subsystems!).
- **Business Rules & Decision Table:** Any rule with >=2 interacting variables (e.g., KYC level × Quota × Balance × Auth tier) MUST be expressed as a deterministic **Decision Table** with explicit row precedence.
- **State Transition Matrix (Required for stateful workflows/money/orders):** Define `From State | Trigger / Event | Guard Condition | To State | Side Effect / Rollback`. Always include **ambiguous/timeout/reconciliation** states where applicable (e.g., never auto-refund on an ambiguous bank timeout!).
- **Constraints Matrix:** Explicitly specify (a) Technical & Performance SLA (P95 latency, throughput), (b) Concurrency & Idempotency (double-submit, race condition locks), (c) Security & RBAC/PII/Audit Log, (d) Integration & Fallback, and (e) **Explicit Non-Goals / Out-of-Scope**.
- **Gherkin Acceptance Criteria:**
  - Include every distinct happy path (no artificial minimum — 1–2 is fine if focused), validation/boundary errors, security/permission denials, concurrency/idempotency cases, and external failure/timeout cases.
  - Every `Then` assertion must be **binary pass/fail** with concrete thresholds (zero vague words: replace "fast", "user-friendly", "properly" with measurable values).
  - Never mix synchronous immediate responses and asynchronous callback completions inside the same `Then` block.

**Step 3 — Inline Adversarial Patch:**
Run the 3-Lens Adversarial Check (QA Concurrency/Boundaries, Tech Lead/Ops, Security/Fraud) and **patch all findings directly into the Rules, Tables, and Gherkin Scenarios**.

---

## 2. Epic & Story Slicer (SPIDR + Vertical Slicing)

**When:** An Epic or Story is too large for 1 Sprint or blocks estimation in Refinement.

**Slicing Strategies (Apply >= 3 relevant patterns):**
- **S — Spike:** Timeboxed technical/data uncertainty investigation first.
- **P — Paths / Workflow Steps:** Happy path end-to-end first, then alternate/exception flows.
- **I — Interfaces / Channels:** Simple UI/API/CSV first, rich UX or extra channels next.
- **D — Data Variations / User Types:** Single currency/tier/role first, then multi-variant.
- **R — Rules:** Core mandatory business rules first, then secondary/edge/promotional rules.

**Output Contract:**
1. Present **2 distinct vertical slicing options** (never horizontal layers like "Backend story" + "Frontend story").
2. In each option, order slices so **Slice 1 alone delivers demonstrable end-to-end value** to a stakeholder.
3. Recommend 1 option in 2 crisp sentences with trade-off rationale.
4. Flag any slice still too large to build and test independently in 1 Sprint.

---

## 3. Agent-Ready BRD / PRD / SRS Document

**Template:** Follow [brd_prd_agent_ready.md](../templates/brd_prd_agent_ready.md).

**Rules:**
- **No arbitrary counts:** Include the exact number of Objectives (`OBJ-###`), Functional Requirements (`FR-###`), Business Rules (`BR-###`), and NFRs (`NFR-###`) warranted by scope — never pad or truncate to hit an artificial "5–7" quota.
- **Strict Separation:** Keep **Assumptions** (unverified beliefs that carry danger if false) strictly separate from **Constraints** (hard immovable limits: budget, law, fixed deadline, legacy system).
- **Mandatory Traceability:** Every `FR` traces to an `OBJ` and stakeholder source; every `US`/`AC` traces to `FR` and `BR`.
- **Verification:** When saved to a workspace directory, run `python <skill_dir>/scripts/check_traceability.py --strict <dir>` (`python3` on macOS/Linux) to verify zero broken, uncovered, or vague IDs.
- **Handoff Gate:** After saving a major BRD/PRD, stop for stakeholder approval before proceeding to technical architecture or engineering implementation planning.

---

## 4. Business Rules Extraction & Decision Tables

**When:** Extracting executable logic from policies, SOPs, contracts, or stakeholder narratives.

**Output Contract:**
1. **Atomic Rules Table:** `BR-ID | Rule Statement (Unambiguous) | Type (Constraint / Computation / Derivation / Inference) | Source | Status (Confirmed / Ambiguous / Conflict)`.
2. **Decision Table(s):** Collapse branching/tiered rules into deterministic condition-to-action tables covering **all combinations** (explicitly flag missing/overlapping combinations as gaps!).
3. **Validation Questions:** Targeted A/B/C questions for every `Ambiguous` or `Conflict` rule.

---

## 5. Codebase-Aware Data Dictionary

**When:** Defining data fields for a database, form, event payload, or API contract.

**Tool Grounding:**
1. Search the workspace first for existing schemas (`schema.prisma`, `*.sql`, migrations, OpenAPI/Swagger, GraphQL, TypeScript interfaces, Pydantic/DTO classes).
2. **Match existing naming convention** (`snake_case` for SQL/Python, `camelCase` for JSON/TS APIs — never blindly force `snake_case` if the codebase uses `camelCase`!).

**Output Contract:**
| Field Name | Layer (DB / API / UI) | Business Definition | Type & Precision | Allowed Values / Range | Required | Validation & Rounding Rule | PII / Sensitivity | Example |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |

- Explicitly flag **ambiguous field names** (e.g., `status`, `type`, `amount` without currency/tax basis, `date` without timezone) and **missing audit/idempotency fields** (`created_at`, `updated_at`, `idempotency_key`, `version`).

---

## 6. Cross-System API / Event Integration Field Mapping

**When:** Integrating two or more services/systems (OMS → ERP, Payment Gateway, CRM, 3PL, Webhook/Kafka events).

**Output Contract:**
1. **Integration Contract Header:** Source System, Target System, Direction (`Sync REST/gRPC` vs `Async Event/Webhook/Batch`), Auth mechanism, Contract Version (e.g., `v1`), SLA/Timeout, Rate Limit, and Backwards-Compatibility rule.
2. **Field-Level Mapping Table:**
   | Source Field & Type | Transformation / Rounding / Null-Default Rule | Target Field & Type | Required | Validation / Error Code | PII / Masking |
   | :--- | :--- | :--- | :---: | :--- | :--- |
3. **Failure, Retry & Dead-Letter (DLQ) Policy:** Exact retry schedule (exponential backoff + max attempts), idempotency key definition, DLQ alerting threshold, and manual replay procedure.

---

## 7. Enterprise Non-Functional Requirements (NFR) Checklist

When drafting any BRD/PRD/SRS, explicitly evaluate (and either specify measurable targets or mark `N/A — Out of Scope` with rationale) every applicable dimension:
- **Performance & Scale:** P95/P99 latency, peak TPS / surge multiplier (e.g., 5x seasonal spike), batch completion window.
- **Availability, DR & BCP:** Uptime SLA (e.g., `99.9%`), **RTO** (Recovery Time Objective) and **RPO** (Recovery Point Objective, `= 0` for financial ledgers), graceful degradation.
- **Security, Privacy & Regulatory:** RBAC/ABAC matrix (`Role × Resource × Action × Row-Level Scope`), Anti-IDOR, encryption in transit/at rest, audit log retention (`5–10 years` for financial records), regional compliance (GDPR, SOC 2, PCI-DSS, HIPAA). Explicitly specify **Privacy Deletion (RTBF) vs. Financial Audit Immutability** (e.g., pseudonymization / crypto-shredding of PII references without altering immutable ledger totals).
- **Accessibility (UI Products):** Target **WCAG 2.1 Level AA** compliance (keyboard navigation, color contrast `>= 4.5:1`, screen-reader labels, focus states).
- **Internationalization (i18n) & Multi-Currency:** Locale/timezone storage (`UTC` at rest, display in user/business timezone), integer minor-unit currency storage (cents/minor units — zero floats), FX/fee quote-lock TTL & stale-quote rejection (`ERR_FEE_CHANGED`), rounding rule (`ROUND_HALF_UP` / `HALF_EVEN`), local tax/invoicing rules, and data retention window.
- **Observability, Analytics & Telemetry Instrumentation:** Structured logs with `correlation_id`, business & technical alerts, feature flags / kill-switches, AND explicit **Analytics Events & Metric Definitions** (`Event Name | Trigger | Required Properties | KPI Formula: Numerator / Denominator / Exclusions | Data Freshness SLA`) so post-launch `OBJ-###` audits (Playbook 07) have real measurable telemetry from Day 1.
- **Domain Glossary (Ubiquitous Language):** Define every overloaded business term (e.g., *Net Sales*, *Active User*, *Settled Order*) in a compact glossary so Sales, Finance, QA, and Engineering share identical semantics.
