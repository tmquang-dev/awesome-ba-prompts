# Playbook 06: Business Analysis for AI & LLM Product Features

Use whenever specifying, auditing, or building a business case for AI/LLM-powered features (chatbots, copilots, auto-approval, RAG search, document/vision extraction, multi-tool agents).

**Template:** Follow [ai_feature_spec.md](../templates/ai_feature_spec.md).

---

## 1. AI Fit & Authority Boundary Gate (Mandatory First Step)

Before writing requirements, classify every subtask in the feature into 1 of 3 execution lanes:

| Subtask Type | Execution Engine | Rule |
| :--- | :--- | :--- |
| **Language understanding, classification, summarization, OCR/Vision extraction, RAG Q&A** | **LLM / Multimodal Model** | Probabilistic — always outputs structured JSON + Confidence Score + Citations. |
| **Policy eligibility, monetary caps, pricing, permissions, state transitions, issuing payouts/writes** | **Deterministic Policy Rule Engine** | **IRON RULE:** An LLM MUST NEVER directly execute irreversible financial, legal, or security actions. The LLM proposes structured inputs; the Deterministic Rule Engine authorizes and invokes APIs. |
| **Ambiguous, high-value, fraud-flagged, distressed-user, or low-confidence cases** | **Human-in-the-Loop (HITL) Escalation** | Always provide an unconditional user escape hatch ("Speak to human") + AI-generated handoff summary so the user never repeats themselves. |

---

## 2. Deterministic AI Routing Decision Table (Required)

Every AI workflow MUST define an explicit **Decision Table** with row precedence resolving conflicting signals:

| Priority | Condition Combination (Policy × Value × Risk × Evidence × Confidence) | Action | SLA / Audit Log |
| :---: | :--- | :--- | :--- |
| 1 | User requests human OR severe distress/legal threat OR API/LLM timeout | `ESCALATE_IMMEDIATE` | Transfer + transcript summary |
| 2 | Fraud/abuse flag / duplicate media hash / blacklist / velocity cap exceeded | `ESCALATE_RISK_QUEUE` | Silent flag (do not tip off abuser) |
| 3 | Policy explicitly ineligible (verified via deterministic system facts) | `AUTO_REJECT_WITH_APPEAL` | Cite exact versioned policy + "Request human review" CTA |
| 4 | Missing/unclear required evidence (retry count < max) | `REQUEST_EVIDENCE` | Explicit guidance; escalate if retries exhausted |
| 5 | Deterministic policy PASS + Value <= Tier Cap + Confidence >= Threshold + No Risk | `AUTO_APPROVE_VIA_ENGINE` | Idempotent API call + full audit snapshot |
| 6 | Any remaining / borderline case (Value > Cap OR Confidence < Threshold OR CB Open) | `ESCALATE_WITH_AI_DRAFT` | AI pre-fills recommendation for human reviewer |

*Customize thresholds, reason codes, and caps to the exact domain.*

---

## 3. Asymmetric Error Cost, Evaluation Contract (`EVAL-###`) & HITL Operations

1. **Asymmetric Confusion Matrix & Cost Table:**
   - **False Positive (e.g., False Auto-Approve):** Direct financial/compliance loss — state max ceiling (e.g., `< 1.0%` rate AND `< 0.5%` total auto-approved value).
   - **False Negative (e.g., False Auto-Reject):** CSAT drop + appeal cost — state max ceiling (e.g., `< 2.0%`) + mandatory appeal button.
   - **Over-Escalation:** Reduces deflection ROI — balance against False Positive risk.
2. **Golden Evaluation Dataset (`EVAL-001`..`EVAL-00N`):**
   - Stratified labeled test set covering every intent, edge case, and user tier (`>= 500` historical cases + `>= 50` adversarial cases).
   - **Adversarial & Security Suite:** **100% pass rate** on Prompt Injection, Policy Override attempts, Jailbreak, and PII leakage tests.
   - **Grounding / Citation Accuracy:** Zero hallucinated policy clauses (every cited rule maps to an active versioned Policy KB ID).
3. **Stage-Gate Rollout Protocol:**
   - **Gate 1 — Offline Golden Eval:** Pass all `EVAL-###` thresholds before staging.
   - **Gate 2 — Shadow Mode:** Evaluate live traffic silently alongside human operators for 2–4 weeks; proceed ONLY if agreement and false-positive rates pass gate.
   - **Gate 3 — Canary Rollout + Circuit Breaker:** Ramp gradually (e.g., `10% → 30% → 60%+`) starting with lowest-risk cohorts. Automatic **Circuit Breaker** disables autonomous execution if hourly financial volume exceeds rolling baseline threshold, error rate breaches SLA, or latency degrades.
4. **HITL Queue Capacity, Automation-Bias Defense & Feedback Loop:**
   - Size human escalation queue capacity & SLA for escalated + Circuit-Breaker surge volume.
   - Guard against **automation bias (rubber-stamping)** by requiring reviewers to inspect highlighted policy mismatches rather than blind one-click approval, and periodically spot-checking agreement.
   - Route every human override back into the Golden Eval Dataset for continuous calibration.

---

## 4. Security, RAG Governance, Multi-Tool Rollback & Compliance

- **Prompt Injection & Tool Boundary Isolation:** Separate untrusted user input from system instructions; validate all tool arguments (`user_id`, `entity_id`, `amount`) deterministically on the server from session/DB state.
- **RAG Access Control (ACL) & Index Freshness:** Enforce document-level tenant/role ACL filtering **before** vector retrieval (preventing cross-department or cross-tenant leakage). Specify index refresh SLA when policies change and hard tombstoning of deprecated documents.
- **Multi-Tool Agent Compensation / Rollback:** For multi-step agent workflows that call `>= 2` external write tools, define explicit compensating actions (saga/rollback) if Step `N` fails after Step `N-1` succeeded, plus step-count & spend caps per session.
- **Abuse & Privacy Guardrails:** Rolling 30/90-day velocity caps against threshold gaming/smurfing; perceptual media hashing (`pHash`) against reused evidence; PII masking before external LLM API calls; zero-retention agreements; transparency/human-appeal rights aligned with GDPR, EU AI Act, and local data protection laws.
- **Policy KB Versioning & Auditability:** Log exact `(prompt_version, model_version, kb_version, retrieved_chunks, tool_facts, confidence, rule_engine_verdict)` for `>= 24 months`.
- **Model Drift, Provider Deprecation & Multi-Model Fallback SLA:** Require pinned model snapshots (never unpinned `latest` aliases in production), scheduled weekly Golden Eval re-runs to catch silent drift, automated fallback to a secondary model/provider (or deterministic HITL queue) within `<= 15s`, and a 30-day migration gate on model deprecation.

---

## 5. Token Economics & Peak-Surge Scaling

When coupled with a Business Case (also read [04_strategy_finance_governance.md](04_strategy_finance_governance.md) and run `python <skill_dir>/scripts/financial_case_calc.py`):
1. **Unit Cost Ceiling & Fixed vs. Variable OPEX:** Separate Fixed Infra OPEX (`--monthly-opex`) from Usage-Scaled Token/API OPEX (`--variable-opex`) so ramp-up cashflows stay accurate. Compute unit cost ceiling (`Total Monthly AI OPEX ÷ Target Interactions`, e.g., `$15k / 30,000 = $0.50/interaction`) and break down Model Routing (lightweight classifier + deterministic checks + frontier/vision model only when needed) + Prompt Caching.
2. **Peak-Surge Protection (Seasonal 3x–5x Traffic Spikes):** Specify budget alerts (`80%`), rate limiting, queue graceful degradation (`100%` soft-degrade), and burst budget caps so seasonal surges do not blow up monthly OPEX or cause timeouts.
3. **Leakage-Adjusted Financial Stress & Ramp-Up:** Pass `--ramp-curve` (matching Shadow/Canary rollout) AND `--leakage-stress` (modeling false-approval leakage + Tail Risk Combined+Leakage) into `financial_case_calc.py`!
4. **12-Month AI Solution Pre-Mortem:** Include 3–5 plausible failure narratives (threshold-gaming rings, RAG stale-policy drift, peak-traffic token meltdown, silent model regression after provider update, soft-savings P&L trap).
