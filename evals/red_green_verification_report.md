# Empirical Verification Report (`ba-copilot-pro` v2.0 → v2.2)

## Evaluation Metadata & Methodology Transparency

| Field | Value |
| :--- | :--- |
| **Last Updated** | `2026-12-11` (`v2.2.0` Hardening Release) |
| **Evaluator Harness** | Isolated neutral subagent (`ba-eval-agent`, no prior conversation memory) |
| **Model** | Frontier reasoning model (`n = 1` per scenario, controlled A/B & OOD verification) |
| **Suite Composition** | **Part A (Scenarios 1–3):** Controlled **RED (zero-shot) vs. GREEN (`v2.0`)** A/B benchmark on Vietnamese pressure prompts (cross-language test).<br>**Part B (Scenarios 4–5):** Clean **Out-of-Distribution (OOD) English `v2.2`** verification on completely unseen domains (Healthcare HIPAA EHR & B2B Warehouse Logistics) after removing all prior benchmark examples from playbooks (**zero data leakage**), with full inspectable raw outputs saved in [evals/outputs/](outputs/). |
| **Limitations** | Sample size is `n = 1` per scenario on one frontier model; Part B verifies `v2.2` compliance and tool execution rather than re-running RED zero-shot baselines. Deterministic math, linter rules, and repo integrity are separately locked by `26` automated unit tests in [tests/test_scripts.py](../tests/test_scripts.py). |
| **Overall Result** | **5 / 5 Scenarios PASS (100%)** · **26 / 26 Automated Unit Tests PASS** · **45 / 45 Reference Example IDs Strict-Verified (`ExitCode=0`)** |

---

## Part A: Controlled RED–GREEN A/B Benchmark (v2.0, Cross-Language Vietnamese)

Tested whether English `SKILL.md` & playbooks outperform zero-shot frontier reasoning while reliably producing fluent Vietnamese deliverables (~40–50% lower always-loaded context cost).

### Scenario 1 — Fintech Wallet Withdrawal User Story Under Time Pressure
| Capability Dimension | RED Baseline (Zero-Shot) | GREEN (`ba-copilot-pro` v2.0) |
| :--- | :--- | :--- |
| Respects urgent constraint (no stalling) | Pass | **Pass** (explicit Urgent Mode + 3 A/B/C blocking decisions `DEC-001`..`003`) |
| Workspace grounding check | Skipped | **Pass** (explicitly reported Greenfield / no workspace repo) |
| Traceability IDs (`US/BR/NFR/AC/ASM`) | Missing (0 IDs) | **Pass** (`US-001`, `BR-001..009`, `NFR-001..005`, `AC-001..012`, `ASM-001..004`) |
| INVEST + Vertical Slicing Flag (SPIDR) | Missing | **Pass** (`Small = Flag` → 3 vertical slices `US-001a/b/c`, Slice 1 Sprint-ready) |
| Deterministic Decision Table | Missing (prose only) | **Pass** (10-row prioritized Decision Table) |
| State Transition Matrix | Missing | **Pass** (9-row lifecycle matrix incl. `PENDING_RECONCILIATION` & `ALERT_STATE_CONFLICT`) |
| Concurrency, Idempotency & Race Conditions | Missing | **Pass** (`AC-008` Double-Tap + HTTP 409 payload conflict; `AC-009` parallel 30M+30M race) |
| Security / RBAC / IDOR / Lockout / Regulation | Minimal | **Pass** (`AC-005` Biometric Step-Up, `AC-006` 30-min lockout, `AC-007` Anti-IDOR) |
| Danger-Rated Assumptions (`L×I / 25`) & Handoff | Generic Q&A bullets | **Pass** (4 scored assumptions + structured handoff to Backend Architecture, Engineering Planning, and Issue Tracker sync) |

### Scenario 2 — Brownfield Change Request Impact (Partner Rebate Monthly → Quarterly)
| Capability Dimension | RED Baseline (Zero-Shot) | GREEN (`ba-copilot-pro` v2.0) |
| :--- | :--- | :--- |
| Explicit Codebase Grounding Check | Missing | **Pass** (`[NO-CODEBASE-ACCESS]` + 4-item Tech Lead verification checklist) |
| Formal CR Verdict (`Accept w/ Mods`) | Informal prose | **Pass** (Explicit verdict + 3-option comparison + 3 SLA-bound blocking decisions) |
| Traceable Requirements Delta (`ADD/MODIFY`) | Missing | **Pass** (`CR-REQ-001..009` with affected artifact tags) |
| Decision Table & State Matrix | Missing | **Pass** (9-row Decision Table incl. `>40%` end-of-quarter fraud hold & `CARRY_FORWARD_DEBT`; 11-state lifecycle matrix) |
| Executable Gherkin ACs for CR rules | Missing | **Pass** (`AC-001..005` covering rounding, timezone cutoff, clawback, Maker-Checker, early termination) |
| Explicit Rollback Triggers & Post-Export Lock | Missing | **Pass** (Trigger thresholds + strict post-`BANK_FILE_EXPORTED` no-auto-rollback rule) |
| Audited RACI Sign-Off Matrix | Prose mention only | **Pass** (Full RACI + Playbook 04 bottleneck & authority critique) |
| Danger-Rated Assumptions + Safe Mermaid + Ready Comms | Missing | **Pass** (6 ranked assumptions + syntax-safe quoted Mermaid + BLUF Slack `<100w` & Email `<250w`) |

### Scenario 3 — AI Auto-Refund Chatbot Spec + 2-Year ROI & Sensitivity
| Capability Dimension | RED Baseline (Zero-Shot) | GREEN (`ba-copilot-pro` v2.0) |
| :--- | :--- | :--- |
| **Deterministic Script Verification (`financial_case_calc.py`)** | **Not executed (mental math)** | **Pass — executed `financial_case_calc.py`** (verified to 2 decimals: Base `153.01%` ROI / `5.86m` Payback / `6,719.84` NPV @ 10%) |
| Full Sensitivity Matrix (+30% Cost, Combined, Leakage) | Only `-30%` benefit (missed `+30%` cost & combined stress) | **Pass** (6-column table: Base, `-30%` rel, `-30pp` abs, `+30%` cost, Combined `36.24%` ROI, Leakage Stress + Tail-Risk loss modeling) |
| Hybrid LLM vs. Deterministic Rule Engine Gate | Mentioned in prose | **Pass** (Formal Authority Boundary Gate + 6-Priority Routing Decision Table + 16-State `RefundClaimTicket` Matrix) |
| Formal AI Eval Contract (`EVAL-###`) & Confusion Matrix | Informal KPI bullets | **Pass** (Asymmetric Error Cost Matrix, Golden Dataset, `EVAL-###` pass gates, Shadow Mode → Canary → Circuit Breaker) |
| Executable Gherkin ACs for AI Security & Concurrency | Missing | **Pass** (`AC-001..006`: Prompt Injection + IDOR block, pHash/Smurfing silent risk queue, Double-Tap + PSP timeout, Circuit Breaker) |
| Token Unit Cost & 5x Peak Surge Protection | Brief note | **Pass** (Per-ticket intake/auto cost ceiling + Model Routing + 80%/100% Budget Soft-Degrade + Solution Pre-Mortem) |

---

## Part B: Out-of-Distribution (OOD) v2.2 Verification (English, Zero-Leakage)

Executed against `v2.2.0` after scrubbing all benchmark-specific phrases from playbooks (`01`–`07`), using two domains absent from every skill file and example.

### Scenario 4 (OOD) — Healthcare 24/7 Cloud EHR Migration, HIPAA UAT Pack & Full RTM
- **Raw Output Artifact:** [ood_scenario4_healthcare_migration.md](outputs/ood_scenario4_healthcare_migration.md) *(independently verifiable via `python3 -B skills/ba-copilot-pro/scripts/check_traceability.py --strict evals/outputs/ood_scenario4_healthcare_migration.md`)*
- **Playbooks & Tools Exercised:** `SKILL.md` v2.2 → `Playbook 07` (`07_uat_migration_release.md`) + `templates/uat_migration_pack.md` + `check_traceability.py --strict` v2.2.
- **Verified Outcomes (`PASS`):**
  1. **Rigor & Grounding:** Selected **Enterprise** tier + **Urgent Mode**, tagged `[NO-CODEBASE-ACCESS]` cleanly, anchored `OBJ/FR/BR/US/AC/NFR/UAT/ASM` IDs inline.
  2. **Zero-Downtime Migration Engineering:** Rejected Big-Bang freeze; specified **CDC / Dual-Write Trickle Migration** (`<= 5 s` cut-over lag), Pre-Migration Data Profiling (dirty-data anomaly audit), Field Mapping & FK load order, `0.00 USD` 4-total Dry-Run Gate, Reverse CDC rollback (`RTO <= 15m`, `RPO = 0`), and `48h` Point of No Return (PoNR).
  3. **HIPAA Safe Harbor UAT Pack:** Enforced `0` unmasked PHI in UAT, mapped `6` RBAC roles, authored `6` traceable UAT cases (`UAT-MED-001..006`), `S1–S4` defect triage SLAs, and formal Entry/Exit sign-off gates.
  4. **RTM, OCM & Benefit Realization:** Produced a full `OBJ → FR → BR → US → AC → UAT` RTM, OCM/Hypercare plan (`Day 1–14`), 30/60/90-day KPI audit table, Living Docs versioning rule, `5` Danger-Rated Assumptions, and `4` A/B/C Blocking Decisions (within the `<= 5` cap).
  5. **Live Strict Linter Execution (`check_traceability.py --strict` v2.2):** **PASS (`ExitCode=0`)** on the complete 304-line output (`29/29` declared IDs: `3 OBJ, 3 FR, 3 BR, 3 US, 3 AC, 3 NFR, 6 UAT, 5 ASM`; **`0` false duplicate IDs on RTM/Benefit tables**, `0` broken references, `0` directional coverage gaps, `0` uncovered stories, `0` unmeasured vague terms, `0` Mermaid hazards).

### Scenario 5 (OOD) — B2B Logistics Warehouse Drone Dashboard: Anti-Order-Taker & Fixed/Variable OPEX Ramp-Up Finance
- **Raw Output Artifact:** [ood_scenario5_logistics_framing_finance.md](outputs/ood_scenario5_logistics_framing_finance.md)
- **Playbooks & Tools Exercised:** `SKILL.md` v2.2 → `Playbook 01 §0` (`01_discovery_elicitation.md`) + `Playbook 04` (`04_strategy_finance_governance.md`) + `financial_case_calc.py` v2.2.
- **Verified Outcomes (`PASS`):**
  1. **Anti-Order-Taker Challenge:** Refused to spec a premature custom UI; issued **AMBER / CONDITIONAL HOLD** recommending a 2-week KPI Baseline Audit & Zero-Code/Vendor-Native Pilot. Separated solution from neutral Problem Statement, built Impact Map / JTBD, quantified unverified `$360k/yr` Cost of Doing Nothing, and compared `$0` process-first (`ALT-001`) & vendor-native (`ALT-002`) vs. `$180k` custom build (`ALT-003`).
  2. **Deterministic Script Execution (`financial_case_calc.py` v2.2):** Executed with `--capex 180000 --build-months 2 --horizon-months 24 --monthly-benefit 30000 --monthly-opex 4000 --variable-opex 6000 --ramp-curve 20,50,100 --discount-rate 0.10 --sensitivity-pct 30 --currency USD --post-golive-ref` (both Markdown and JSON outputs verified):
     - **Base Case:** Gross Benefit `$621,000.00` · TCO `$392,200.00` (Fixed + Variable OPEX `$212,200.00`) · Net Benefit **`$228,800.00`** · ROI on TCO **`58.34%`** · Simple Payback **`12.56m`** (T0) / `10.56m` (Go-Live) · Discounted Payback **`13.10m`** · NPV @ 10% **`$187,522.45`** · Annualized IRR **`134.27%`**.
     - **Downside Stress:** Benefit `-30%` → NPV `$20,818.05` (`21.72m` disc. payback); Cost `+30%` → NPV `$77,074.79` (`18.61m` disc. payback); **Combined Stress (`-30% Ben / +30% Cost`)** → Net `-$75,160.00`, ROI `-14.74%`, **NPV `-$89,629.60`**, IRR `-29.04%`, Simple Payback **`33.40m (>Horizon)`**, Discounted Payback **`38.40m (>Horizon)`**.
     - **Post-Go-Live Reference (24 active / 26 total months):** Net `$268,800.00` · ROI `65.21%` · NPV `$220,189.05` · IRR `144.78%`.
  3. **Governance & Risk Depth:** Performed Hard vs. Soft Savings audit, surfaced `6` Danger-Rated Assumptions (including live-pick concurrency race conditions and optical-camera worker privacy/union risks), and framed `3` A/B/C Blocking Decisions with structured next-stage handoffs.

---

## Deterministic Tool & Automated CI Suite Verification (`v2.2.0`)

- `python -B -m unittest discover -s tests -v` — **PASS (`26 / 26` tests, `0` failures)**: verifies `financial_case_calc.py` (`capex=0` losing, M1 breakeven, unsustainable spike & ramp-recovery payback, `--variable-opex`, `Tail Risk` column, `>Horizon` simple & discounted flags, overflow-safe long-horizon IRR up to 250m, `NaN`/`Inf`/negative/`discount-rate >= 1` rejection), `check_traceability.py` (canonical `UAT-ID`/`FR-ID`/`Delta ID` declaration vs. RTM/Benefit-Realization/Decision/State tables, strict directional downstream coverage rejecting `PROSE`/`Benefit Realization`/`TBD` RTM rows, heading-level scoped per-story `US → AC` & multi-ID `Feature:` coverage, reference heading/bullet non-duplication, `->`/blockquote/security-control vague detection, long alphanumeric/slice IDs, quoted cylinder/subroutine & LHS/RHS non-ASCII/round Mermaid checks, and live OOD Scenario 4 artifact verification), YAML frontmatter, zero broken internal links, zero benchmark-leakage strings, and valid plugin JSON manifests.
- `python -B skills/ba-copilot-pro/scripts/check_traceability.py --strict skills/ba-copilot-pro/examples` — **PASS (`ExitCode=0`)**: `45 / 45` declared IDs across `examples/`, `0` duplicates, `0` broken references, `0` directional coverage gaps, `0` uncovered stories, `0` unmeasured vague terms, `0` Mermaid hazards.
- GitHub Actions CI ([.github/workflows/verify.yml](../.github/workflows/verify.yml)): Dual-OS verification on **`ubuntu-latest`** (`install/install.sh` + `bash -n`) and **`windows-latest`** (`install/install.ps1` copy/junction + zero `__pycache__` check).
