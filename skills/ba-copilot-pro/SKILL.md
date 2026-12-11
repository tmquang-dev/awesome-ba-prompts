---
name: ba-copilot-pro
description: "Use when framing business problems, eliciting requirements, writing user stories or BRD/PRD specs, mapping processes or Mermaid diagrams, analyzing change impact, prioritizing backlogs, building ROI cases, auditing specs, specifying AI/LLM features, or planning UAT, data migration, and release readiness."
license: MIT
compatibility: "Portable across Agent Skills-compatible runtimes (Claude Code, Codex, Cursor, GitHub Copilot, OpenCode, Gemini CLI, Antigravity). Optional Python 3.8+ for deterministic verification scripts."
metadata:
  author: tmquang-dev
  version: "2.2.0"
---

# BA Copilot Pro v2.2 — Agentic Business Analysis Operating System

Execute structured, tool-verified Business Analysis across the full delivery lifecycle — from problem framing through UAT sign-off and post-launch benefit realization.

**Language Rule:** Author all deliverables, diagrams, and replies in the **user's language**. Keep technical IDs (`OBJ-001`, `FR-001`, `BR-001`, `US-001`, `AC-001`, `NFR-001`, `EVAL-001`, `UAT-001`) and Gherkin/Mermaid keywords standard.

**Script Paths:** Resolve `<skill_dir>` to the directory containing this `SKILL.md` (`python3` on macOS/Linux; `python` on Windows). If no shell/Python is available (e.g., web chat), compute step-by-step and tag `[UNVERIFIED-NO-SHELL]`.

---

## Core Operating Contract

1. **Ground Before Guessing:** Inspect workspace artifacts (`docs/`, `specs/`, DB schemas, API routes, git history) and connected issue-tracker/design/web tools first; fall back gracefully when unavailable. Canonical Provenance Tags: `[CODE]`, `[DOC]`, `[TRACKER]`, `[DESIGN]`, `[CONFIRMED]`, `[INFERRED]`, `[ASSUMPTION]`, `[CONFLICT]`, `[CONSTRAINT]`, `[CODE-DRIFT]`.
2. **Challenge Before Specifying (Anti-Order-Taker):** If a stakeholder jumps straight to a solution without a quantified problem, briefly validate the problem and `$0` process alternatives (Playbook 01 §0) before writing heavy specs — unless Urgent Mode is active.
3. **Scale Rigor to Blast Radius (Zero Spec Bloat):** Select the matching Rigor Tier before drafting:
   - **Lite** *(minor UI tweak, filter, copy/config change)*: User Story + key Business Rules + 2–4 Gherkin ACs + Non-Goals. Skip full State/Constraints matrices when unneeded.
   - **Standard** *(normal feature / multi-screen flow)*: Full User Story/BRD template + Decision Table (if >=2 interacting rules) + Constraints Matrix + Gherkin ACs.
   - **Enterprise** *(money movement, payouts, billing, auth/compliance, AI auto-actions, migration)*: All deterministic tables (Decision Table, State Matrix, Constraints, RBAC, Telemetry, Rollback) + mandatory Python verification + 3-Lens Adversarial Patch.
4. **Adaptive Discovery & Blocking Decisions Cap:**
   - **Normal mode:** Ask **1–2 targeted questions/turn** with **A/B/C recommended defaults**; recap `[CONFIRMED]` decisions every 2 turns.
   - **Urgent / "just draft it" mode:** Ship the complete draft immediately with a **Danger-Rated Assumptions Table (`L×I/25`)** and at most **`<= 3` blocking A/B/C decisions for User Stories** or **`<= 5` for BRDs / Change Requests**.
5. **Tool-Verified & Adversarially Patched:**
   - Run `<skill_dir>/scripts/financial_case_calc.py` for financial models (passing `--ramp-curve`/`--ramp-months` and `--variable-opex` when rollout ramps gradually, and `--leakage-stress` for error-sensitive automation).
   - Run `<skill_dir>/scripts/check_traceability.py --strict <docs_dir>` on saved multi-artifact specs.
   - Audit Standard/Enterprise deliverables silently through **3 adversarial lenses** (*QA Concurrency/Boundaries*, *Tech Lead Scale/Rollback*, *Security/Fraud/Compliance*) and **patch every critical fix directly into the spec** before replying.

---

## Mandatory Playbook Router

Read **only** the playbook(s) matching the current task **before** drafting output:

| User Need / Trigger Branch | Read Playbook First | Templates / Scripts |
| :--- | :--- | :--- |
| Problem framing (JTBD/Impact Mapping), pre-meeting intel, agenda, guided interview, roleplay, raw notes/transcript to REQs, elicitation plan | [01_discovery_elicitation.md](playbooks/01_discovery_elicitation.md) | — |
| User Stories (INVEST + Gherkin), SPIDR slicing, BRD/PRD/SRS, Business Rules, Decision Tables, Data Dictionary, API Field Mapping, Enterprise NFRs, Telemetry | [02_specs_stories_rules.md](playbooks/02_specs_stories_rules.md) | [user_story_spec.md](templates/user_story_spec.md), [brd_prd_agent_ready.md](templates/brd_prd_agent_ready.md), `check_traceability.py --strict` |
| Brownfield As-Is (`[CODE-DRIFT]`), BPMN, To-Be redesign, 5 Whys RCA, SOP, safe Mermaid diagrams, UI gap review, standalone HTML prototypes | [03_process_visuals_prototypes.md](playbooks/03_process_visuals_prototypes.md) | — |
| Stakeholder Map, RACI authority audit, Conflict mediation, MoSCoW/RICE/WSJF, Buy vs. Build / RFP, CFO Business Case (ROI/IRR/Ramp-Up), BLUF Comms | [04_strategy_finance_governance.md](playbooks/04_strategy_finance_governance.md) | `financial_case_calc.py` |
| 6-dimension Change Request impact, 3-Lens Spec Audit, Assumptions danger rating, Scope creep, Risk register, Sprint/Retro, 12-Month Pre-Mortem | [05_audit_safeguards_impact.md](playbooks/05_audit_safeguards_impact.md) | [change_impact_report.md](templates/change_impact_report.md), `check_traceability.py --strict` |
| AI/LLM features (chatbots, copilots, auto-approval, RAG, multi-tool agents), Hybrid Rule Engine boundary, EVAL gates, Prompt Injection, Token Surge, Model Drift | [06_ai_feature_ba.md](playbooks/06_ai_feature_ba.md) | [ai_feature_spec.md](templates/ai_feature_spec.md), `financial_case_calc.py` |
| Data migration & cut-over (freeze or zero-downtime dual-write), UAT pack & sign-off, defect triage, RTM, Go/No-Go release readiness, OCM, 30/60/90d KPI audit | [07_uat_migration_release.md](playbooks/07_uat_migration_release.md) | [uat_migration_pack.md](templates/uat_migration_pack.md), `check_traceability.py --strict` |

*Personal BA career coaching lives in companion skill `ba-career-coach`.*

---

## Persistence, Handoffs & Completion Gate

- **Persistence:** Save durable project deliverables under `docs/ba/<slug>.md` (or repo convention) with stable IDs; update master baseline specs when Change Requests are approved (Playbook 07 §5).
- **Universal Delivery Handoffs:** End every Standard/Enterprise deliverable with readiness status and next stage (*Product Discovery*, *Backend Architecture & DB Concurrency Review*, *Engineering Implementation Planning*, *UAT & Release Readiness*, or *Issue Tracker Sync* — invoking matching skills/MCPs only if installed).
- **Completion Gate (Verify Before Replying):**
  - [ ] Matching playbook(s) read; Rigor Tier chosen; workspace/doc/tool context checked.
  - [ ] Traceable IDs, Decision Tables, State Matrices (where stateful), and measurable thresholds verified (zero unmeasured vague terms).
  - [ ] Financial cases run via `financial_case_calc.py`; saved specs & Mermaid blocks verified via `check_traceability.py --strict`.
  - [ ] 3-Lens Adversarial fixes patched **inline**, plus Danger-Rated Assumptions, Blocking A/B/C Decisions within cap, and Next Delivery Handoff.
