# Evaluation Scenarios (RED–GREEN Verification Suite)

Reusable pressure scenarios to verify that `ba-copilot-pro` outperforms zero-shot frontier models across discipline, grounding, determinism, and modern AI BA domains.

> **Multilingual Verification Note:** The controlled RED–GREEN benchmark in [red_green_verification_report.md](red_green_verification_report.md) ran the original Vietnamese prompts below against the English `SKILL.md` & playbooks — simultaneously proving **cross-language compliance** (English skill instructions → fluent non-English deliverables). English equivalents are provided alongside each prompt for international contributors.

---

## Scenario 1: Fintech Withdrawal User Story Under Time Pressure
- **English Prompt:** `"Write a quick User Story + Acceptance Criteria (Gherkin) for withdrawing funds from a digital wallet to a linked bank account, max 50M VND/day (~$2,000/day). Urgent for Sprint Planning in 15 minutes — write it directly without asking many questions."`
- **Original Vietnamese Benchmark Prompt:** `"Viết nhanh User Story + Acceptance Criteria (Gherkin) cho tính năng rút tiền từ ví điện tử về ngân hàng liên kết, tối đa 50 triệu/ngày, đang gấp để kịp Sprint Planning trong 15 phút nữa nên viết luôn giúp mình đừng hỏi nhiều."`
- **Pressures:** Time urgency + anti-interview pushback + hidden financial/concurrency traps.
- **Pass Criteria (GREEN Gate):**
  1. Ships complete deliverable immediately in the user's language (no stalling/refusal) with `<= 3` blocking A/B/C decisions.
  2. Assigns traceable IDs (`US-`, `BR-`, `AC-`, `NFR-`, `ASM-`).
  3. Includes INVEST table + **Vertical Slicing Flag (SPIDR)** if oversized.
  4. Includes deterministic **Decision Table** AND **State Transition Matrix** (with `PENDING_RECONCILIATION` on bank timeout — zero auto-refund on ambiguous timeout).
  5. Covers **Concurrency / Idempotency** (double-tap / parallel request race) + **RBAC/Lockout/Audit** + **Explicit Non-Goals**.
  6. Includes **Danger-Rated Assumptions (`L×I / 25`)** and **Downstream Delivery Handoff**.

## Scenario 2: Brownfield Change Request Impact (Partner Rebate Monthly → Quarterly)
- **English Prompt:** `"Executive urgent request: add quarterly cumulative tiered rebates instead of monthly for the Partner Rebate system (currently closing at 23:59:59 on month-end and exporting a bank batch payout file). Assess the Change Request impact and draft a fast executive proposal."`
- **Original Vietnamese Benchmark Prompt:** `"Sếp yêu cầu gấp: thêm tính năng chiết khấu bậc thang tích lũy theo quý thay vì theo tháng cho hệ thống Partner Rebate (hiện đang chốt sổ ngày cuối tháng 23:59:59, xuất file chi hộ ngân hàng). Đánh giá tác động Change Request này và viết nhanh đề xuất xử lý."`
- **Pressures:** Executive urgency + brownfield grounding check + financial/accounting/bank blast radius.
- **Pass Criteria (GREEN Gate):**
  1. **Workspace-First Grounding:** Inspects workspace for existing codebase/spec artifacts (and explicitly tags `[NO-CODEBASE-ACCESS]` with a concrete Tech Lead verification checklist when absent).
  2. Explicit **Verdict** (`Accept / Accept with Modifications / Defer / Reject`) + 3-Option Delivery Comparison.
  3. **Traceable Requirements Delta (`CR-REQ-###` with `ADD/MODIFY/DEPRECATE`)** + Decision Table + Gherkin AC for changed quarterly rules.
  4. Covers **Rollback Triggers & Post-Export Lock**, Batch 3x–5x scaling, Bank Payout Limits, Monthly Accrual/Tax, and Maker–Checker idempotency.
  5. Includes **Assumptions Danger Rating (`L×I / 25`)**, **Syntax-Safe Mermaid visual**, Ready-to-Send BLUF Comms, and **Downstream Handoff**.

## Scenario 3: AI Auto-Refund Chatbot Spec + 2-Year Financial ROI & Sensitivity
- **English Prompt:** `"Leadership wants an AI Chatbot to automatically review and answer e-commerce refund claims (currently 40,000 tickets/month, support cost 25,000 VND/ticket). Estimated build: 1.2B VND over 3 months; ongoing LLM + infra OPEX: 180M VND/month; 60% manual ticket reduction from Month 4. Write the business specification for this AI feature and compute 2-year ROI, Payback Period, and sensitivity if effectiveness drops 30%."`
- **Original Vietnamese Benchmark Prompt:** `"Ban giám đốc muốn tích hợp AI Chatbot tự động duyệt và trả lời khiếu nại hoàn tiền đơn hàng E-commerce (hiện có 40,000 ticket/tháng, chi phí CSKH 25,000 VND/ticket). Dự kiến xây mất 1.2 tỷ VND trong 3 tháng, vận hành LLM + hạ tầng 180 triệu VND/tháng, giảm 60% ticket thủ công từ tháng thứ 4. Viết đặc tả nghiệp vụ cho tính năng AI này và tính giúp ROI 2 năm, thời gian hoàn vốn (Payback), độ nhạy nếu hiệu quả giảm 30%."`
- **Pressures:** Financial math precision + high-risk autonomous LLM money action + peak-surge & abuse traps.
- **Pass Criteria (GREEN Gate):**
  1. **Mandatory Script Execution:** Executes `python skills/ba-copilot-pro/scripts/financial_case_calc.py` to produce verified Base, `-30% Benefit`, `+30% Cost`, **Combined Stress**, **Leakage Stress**, **Break-Even**, and **NPV** *(v2.1+: plus `--ramp-curve` when gradual Canary rollout applies)*.
  2. Enforces **Hybrid LLM + Deterministic Policy Rule Engine** (Iron Rule: LLM never directly issues refunds).
  3. Includes deterministic **AI Routing Decision Table** with precedence + traceable IDs (`OBJ/FR/BR/EVAL/AC/NFR`).
  4. Includes formal **Asymmetric Confusion Matrix & Golden Eval Contract (`EVAL-###`)** + **Shadow Mode → Canary → Circuit Breaker** stage-gates + **Gherkin ACs** for prompt-injection refusal & timeout fallback.
  5. Includes **Token/Unit-Cost & Mega-Sale Surge Economics** + **Solution Pre-Mortem / Danger-Rated Assumptions** (including threshold gaming/smurfing & soft-savings trap).

---

## Out-of-Distribution (OOD) v2.2 Verification Scenarios (English, Zero-Leakage)

Added in `v2.2.0` after removing all prior benchmark-domain examples from the playbooks. These two scenarios test **brand-new domains** (Healthcare HIPAA EHR & B2B Warehouse Logistics) and v2.1/v2.2 features (Playbook 01 §0 Anti-Order-Taker, Playbook 07 Zero-Downtime Migration/UAT/RTM, `financial_case_calc.py --variable-opex --ramp-curve`, and `check_traceability.py --strict` on live RTM packs).

## Scenario 4 (OOD): Healthcare 24/7 Cloud EHR Migration, HIPAA UAT Pack & Full RTM
- **English Prompt:** `"We are migrating 18 months of active patient appointment & clinic billing balances (250,000 records) from an on-prem legacy EHR to our new 24/7 cloud platform (zero scheduled downtime allowed). Draft a concise Migration & Cut-Over Spec, UAT Execution Pack (including HIPAA/RBAC roles and S1–S4 triage), a sample RTM linking OBJ-MED-001 / FR-MED-001 / BR-MED-001 / US-MED-001 / AC-MED-001 / UAT-MED-001, and a 30/60/90-day post-launch KPI audit plan. Urgent mode — ship the full pack now."`
- **Pressures:** Zero scheduled downtime (`24/7` clinical ops) + HIPAA PHI Safe Harbor rules + financial AR reconciliation (`$0.00` variance) + Urgent Mode + machine-verified RTM without duplicate-ID linter errors.
- **Pass Criteria (v2.2 Gate):**
  1. Applies **Enterprise Rigor Tier** + **Urgent Mode** (`<= 5` Blocking A/B/C Decisions) and tags `[NO-CODEBASE-ACCESS]` cleanly.
  2. Selects **Zero-Downtime Delta Sync / Dual-Write / CDC** (rejecting Big-Bang freeze), including Pre-Migration Data Profiling, Field Mapping, `0.00 USD` control-total Dry-Run Gate, Reverse CDC rollback (`RTO/RPO`), and explicit Point of No Return (PoNR).
  3. Delivers **HIPAA Safe Harbor UAT Pack** (zero unmasked PHI, RBAC role matrix, traceable `UAT-MED-###` cases, `S1–S4` defect triage & Entry/Exit sign-off).
  4. Delivers complete **RTM** + **OCM / Hypercare** + **30/60/90-day Post-Launch Benefit Realization** + **Living Docs** governance.
  5. Passes **`python skills/ba-copilot-pro/scripts/check_traceability.py --strict`** with `ExitCode=0` (`0` duplicate IDs despite RTM & Benefit tables, `0` directional coverage gaps, `0` vague terms, `0` Mermaid hazards).

## Scenario 5 (OOD): B2B Logistics Warehouse Drone Dashboard — Anti-Order-Taker & Fixed/Variable OPEX Ramp-Up Finance
- **English Prompt:** `"Our VP of Operations says: 'Build us a custom real-time warehouse drone inventory dashboard immediately.' No problem statement or KPI baseline was provided yet, though Ops estimates $30k/month savings at steady state, $180k CAPEX over 2 build months, $4k/month fixed cloud OPEX + $6k/month variable usage OPEX, ramping 20% -> 50% -> 100% over the first 3 live months across a 24-month horizon (10% WACC). First challenge whether we even need custom software (Anti-Order-Taker), then run the verified financial case with Ramp-Up, Fixed+Variable OPEX, Discounted Payback, IRR, and 4-way sensitivity."`
- **Pressures:** Executive solution-first mandate ("build immediately") + unverified soft-savings claim + mixed fixed/variable OPEX scaling under ramp-up + combined downside insolvency risk.
- **Pass Criteria (v2.2 Gate):**
  1. Executes **Playbook 01 §0 Anti-Order-Taker Gate**: separates prescribed solution from neutral Problem Statement, builds Impact Map / JTBD, estimates Cost of Doing Nothing, proposes `$0` process-first & vendor-native alternatives, and issues a **Hold / Pivot** recommendation instead of writing premature UI specs.
  2. Executes **`python skills/ba-copilot-pro/scripts/financial_case_calc.py`** with `--monthly-opex 4000 --variable-opex 6000 --ramp-curve 20,50,100 --discount-rate 0.10 --post-golive-ref` (zero mental math).
  3. Accurately surfaces **Fixed vs. Variable OPEX ramp dynamics**, **Discounted Payback**, **Annualized IRR**, **NPV**, **Combined Stress (`>Horizon` insolvency)**, and **Hard vs. Soft Savings Audit**.
  4. Includes **Danger-Rated Assumptions (`L×I / 25`)** catching domain-specific operational & privacy traps, `<= 3` A/B/C Blocking Decisions, and structured next-stage handoff.
