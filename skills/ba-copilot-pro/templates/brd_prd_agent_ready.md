# Template: Agent-Ready BRD / PRD Specification

Use this structure when authoring a Business / Product Requirements Document via Playbook 02. Maintain stable Traceability IDs throughout so `<skill_dir>/scripts/check_traceability.py --strict` passes with zero errors or coverage gaps.

---

# `<Project / Initiative Name>` — Requirements Specification
- **Version / Status:** `v1.0 — Draft for Review`
- **Rigor Tier:** `Standard | Enterprise`
- **Grounding Sources:** `[CODE / DOC / TRACKER / DESIGN / STAKEHOLDER INTERVIEW / GREENFIELD]`

## 1. Business Objectives & Success Metrics (`OBJ-###`)
| ID | Business Objective | Baseline Metric | Target Metric & Horizon | Verification Method |
| :--- | :--- | :--- | :--- | :--- |

## 2. Scope, Non-Goals, Domain Glossary & System Context
- **In-Scope:** `<concrete capabilities>`
- **Out-of-Scope (Non-Goals):** `<capability + explicit rationale for exclusion>`
- **Domain Glossary (Ubiquitous Language):** `<definitions of overloaded business terms so Finance, Ops, QA, and Dev align>`
- **System / Process Diagram:** `<Syntax-safe Mermaid flowchart / sequence / state diagram with double-quoted labels>`

## 3. Stakeholders & RACI Governance
| Stakeholder | Role / Dept | Interest / Influence | Primary Concern | Engagement & Sign-Off Role (RACI) |
| :--- | :--- | :---: | :--- | :--- |

## 4. Functional Requirements (`FR-###`)
| ID | Traces To | Priority (MoSCoW) | Requirement & Rationale | Source & Tag | Dependencies |
| :--- | :--- | :---: | :--- | :--- | :--- |

## 5. Business Rules (`BR-###`), Decision Tables & Lifecycle
- **`[BR-001]`** `(Trace: FR-001)` `<Unambiguous rule with exact rounding/timezone/boundaries>`
- Include **Decision Table(s)** for all multi-condition / tiered / routing logic.
- Include **State Transition Matrix** for all core lifecycle entities (zero dead-end non-terminal states).

## 6. Data Contract, RBAC Matrix & Telemetry Instrumentation
- **Data Contract / API Field Mapping:** Key entities/fields (matching target repo naming convention), `Source → Transform → Target` mapping for integrations, and PII classification.
- **RBAC Matrix:** `Role | Resource | Allowed Actions | Row-Level / Tenant Scope`.
- **Analytics & KPI Telemetry Events:** `Event Name | Trigger | Properties | KPI Formula (Numerator / Denominator / Exclusions) | Freshness SLA`.

## 7. Non-Functional Requirements (`NFR-###`) & Acceptance Criteria (`AC-###`)
Evaluate every applicable Enterprise NFR (mark `N/A` with rationale if not applicable):
- **`[NFR-001]` Performance & Scale:** `<P95 latency, batch volume, surge capacity>`
- **`[NFR-002]` Availability, DR & BCP:** `<Uptime SLA, RTO, RPO>`
- **`[NFR-003]` Security, Privacy & RTBF:** `<RBAC/Anti-IDOR, encryption, Audit Log retention, RTBF pseudonymization>`
- **`[NFR-004]` Accessibility & Localization:** `<WCAG 2.1 AA, i18n, timezone/multi-currency FX rules>`
- Include **Gherkin Acceptance Criteria (`AC-###`)** tracing every Must-Have `FR`, `BR`, and `NFR`.

## 8. Hard Constraints vs. Danger-Rated Assumptions (`ASM-###`)
- **Hard Constraints (`[CONSTRAINT]`):** `<Budget, deadline, legal/regulatory, existing architecture>`
- **Assumptions Table:**
  | ID | Assumption (Stated/Implicit) | Danger (`L×I / 25`) | Impact If False | Cheapest Validation Test (`< 1 day`) |
  | :--- | :--- | :---: | :--- | :--- |

## 9. Dependencies, Risks & Phased Rollout
- External dependencies + failure impact + phased rollout plan (Phase 1 MVP → Phase 2) + Revision History block for Living Docs.

## 10. Open Blocking Decisions *(Max `<= 5`)* & Delivery Handoff
- Concrete decisions with **A / B / C options + Recommended default** and Decision Owner.
- **Handoff Status:** `Needs Stakeholder Sign-Off` → Next stage: Technical Architecture Review / Engineering Implementation Planning / UAT & Release Readiness / Issue Tracker Sync.
