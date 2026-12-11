# Template: AI / LLM Feature Specification (`Playbook 06`)

Use this structure when specifying an AI/LLM-powered feature via Playbook 06. Verify financial numbers with `<skill_dir>/scripts/financial_case_calc.py` (`--ramp-curve`, `--variable-opex`, `--leakage-stress`) and traceability with `<skill_dir>/scripts/check_traceability.py --strict`.

---

# `<AI Feature Name>` — AI Product & Risk Specification
- **Version / Status:** `v1.0 — Draft for Risk, Engineering & Sponsor Sign-Off`
- **Rigor Tier:** `Enterprise`
- **Grounding Sources:** `[CODE / DOC / TRACKER / STAKEHOLDER INTERVIEW / GREENFIELD]`

## 1. Business Objectives (`OBJ-###`) & Authority Boundary Gate
| ID | Objective | Baseline | Target & Horizon | Measurement Event |
| :--- | :--- | :--- | :--- | :--- |

| Subtask | Execution Lane (`LLM` / `Deterministic Rule Engine` / `HITL`) | Authority Guardrail |
| :--- | :---: | :--- |

## 2. Deterministic AI Routing Decision Table
| Priority | Condition (Policy × Value × Risk × Evidence × Confidence) | Action | SLA & Audit Log |
| :---: | :--- | :--- | :--- |

## 3. Functional Requirements (`FR-###`), Business Rules (`BR-###`) & State Matrix
- Trace every `FR-###` to `OBJ-###` and every `BR-###` to `FR-###`.
- Include **State Transition Matrix** covering `AI_TRIAGING`, `AUTO_APPROVED_PENDING_EXECUTION`, `AMBIGUOUS_RECONCILING`, `ESCALATED_HUMAN`, `ESCALATED_RISK_QUEUE`, and terminal states.

## 4. Asymmetric Error Cost, Golden Eval Contract (`EVAL-###`) & Stage-Gates
| Error Type | Business / Financial Cost | Pass/Fail Ceiling (`EVAL-###`) | Mitigation |
| :--- | :--- | :--- | :--- |

- **`[EVAL-001]` Golden Dataset & Accuracy:** Stratified sample size, intent/extraction accuracy, zero hallucinated policy citations.
- **`[EVAL-002]` Adversarial Security Suite:** `100%` pass rate on Prompt Injection, Jailbreak, Policy Override, and PII Leakage.
- **Rollout Gates:** Gate 1 (Offline Eval) → Gate 2 (Shadow Mode 2–4w) → Gate 3 (Canary Ramp + Circuit Breaker).
- **HITL Operations:** Queue sizing/SLA, automation-bias prevention, and human-override feedback loop into Golden Dataset.

## 5. Security, RAG Governance, Multi-Tool Rollback & Model Drift (`NFR-###`)
- **`[NFR-001]` Prompt Injection & Server-Side Parameter Isolation:** Server-injected `user_id`/tenant scope; LLM never reads raw privileged credentials or overrides policy thresholds.
- **`[NFR-002]` RAG Document ACL Filtering & Index Freshness SLA:** Enforce caller-level ACL pre-retrieval (`0` cross-tenant leaks); sync source policy updates within `<= 15 min`.
- **`[NFR-003]` Multi-Tool Compensation / Rollback & Session Step/Spend Caps:** Define saga compensation for partial writes, max tool calls per session (`<= 8`), and per-session token/cost cap *(if agentic)*.
- **`[NFR-004]` PII Masking, Zero-Retention & Audit Log Retention:** Redact PII before external LLM calls, enable zero-training retention, and retain immutable decision logs `>= 24 months`.
- **`[NFR-005]` Model Drift Weekly Eval, Pinned Snapshots & Multi-Model Fallback SLA:** Pin exact model snapshots, run weekly Golden Eval drift checks, and fail over to secondary provider/deterministic fallback within `<= 15 s`.

## 6. Executable Acceptance Criteria (`AC-###` — Gherkin BDD)
Include Gherkin scenarios verifying Happy Path, Prompt Injection/IDOR denial, Abuse/Smurfing silent escalation, Timeout/Circuit Breaker fallback, and Unconditional Human Escape Hatch.

## 7. Token Economics, Peak-Surge Scaling & Financial Summary
- Unit cost ceiling, Model Routing + Prompt Caching strategy, 3x–5x seasonal surge budget alerts (`80%`) & Soft-Degrade (`100%`).
- Tool-verified Financial Table from `financial_case_calc.py` (`--ramp-curve`, `--monthly-opex`, `--variable-opex`, `--leakage-stress`, `--discount-rate`).

## 8. 12-Month AI Pre-Mortem, Danger-Rated Assumptions (`ASM-###`) & Blocking Decisions (`<= 5`)
- 3–5 plausible AI failure narratives + 1 action this month per failure, Assumptions Table (`L×I / 25`), and A/B/C blocking sign-off decisions.
