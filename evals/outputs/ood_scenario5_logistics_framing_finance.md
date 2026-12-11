# Executive Framing & Tool-Verified Business Case: Warehouse Drone Inventory Dashboard

- **Rigor Tier:** **Enterprise Governance** *(Discovery & Investment Gate — intentionally holding back functional/UI specifications to prevent premature spec bloat before problem validation)*
- **Context Grounding:** `[NO-CODEBASE-ACCESS]` — No existing WMS integration specs, drone vendor contracts, or audited warehouse KPI baselines were provided. All financial parameters from Ops are tagged `[ASSUMPTION]` until verified by Finance/IT; stated sponsor constraints are tagged `[CONSTRAINT]`.
- **Overall Governance Status:** **AMBER / CONDITIONAL HOLD** — Do **not** authorize `$180,000` custom software CAPEX immediately. Pivot to a **2-week KPI Baseline Audit & Zero-Code/Vendor-Native Pilot**.

---

## Part 1: Anti-Order-Taker Challenge & Problem Framing (Playbook 01 §0)

### 1.1 Problem vs. Solution Separation
The VP of Operations has prescribed a high-cost technical solution (*"custom real-time warehouse drone inventory dashboard immediately"*) `[CONSTRAINT]` without proving the underlying operational bottleneck or baseline KPIs.

- **Prescribed Solution (Challenged):** Build a bespoke real-time streaming dashboard (`$180k` CAPEX, `$10k/mo` steady-state OPEX) `[ASSUMPTION]`.
- **Reframed Neutral Problem Statement (`OBJ-001`):**
  - **Who hurts:** Warehouse Operations Managers, Inventory Control Leads, Cycle-Count Clerks, and Order Fulfillment Planners `[INFERRED]`.
  - **How often:** Recurring bin-level inventory discrepancies, manual cycle-count bottlenecks, or pick-face stockouts across daily/weekly shifts `[ASSUMPTION — frequency unmeasured]`.
  - **Quantified pain today:** Ops claims **`$30,000/month` (`$360,000/year`)** in recoverable savings `[ASSUMPTION]`, **but zero audited KPI baseline exists** (missing current Inventory Record Accuracy `[IRA %]`, monthly cycle-count labor/overtime spend, GL inventory shrink/write-offs, and SLA stockout penalties).
  - **Target outcome metric (`KPI-001` to `KPI-003`):** Reduce audited inventory variance cost and cycle-count labor spend by `>= $30,000/month` within 5 months of project kickoff, while achieving measurable `IRA %` and time-to-reconcile targets *(exact baseline & target thresholds currently `[UNVERIFIED]`)*.

### 1.2 Impact Mapping / JTBD Snapshot (Exposing Gold-Plating)

> **Job-to-Be-Done (JTBD):** *When warehouse bin quantities drift from WMS records between cycle counts, Inventory Control Leads want rapid, trusted discrepancy alerts injected into their reconciliation workflow so they can prevent stockouts, shrink write-offs, and wasted manual re-counts.*

| Business Goal | Target Actor | Desired Behavior Change | Requested Scope vs. Minimal Needle-Moving Deliverable |
| :--- | :--- | :--- | :--- |
| **`OBJ-001`:** Recover `$30k/mo` in verified warehouse inventory/labor cost `[ASSUMPTION]` | **Inventory Control Lead** `[INFERRED]` | Stop running blind full-aisle manual counts; resolve **only** drone-flagged bin exceptions within 1 shift. | **Requested:** Custom real-time UI dashboard.<br>**Minimal Deliverable:** Automated exception task queue pushed directly into the **existing WMS** (no new standalone screen to monitor). |
| **`OBJ-001`** | **Warehouse Shift Supervisor** `[INFERRED]` | Reallocate saved cycle-count temp/overtime hours or cut agency headcount so savings hit P&L. | **Requested:** Live sub-second drone telemetry view.<br>**Minimal Deliverable:** **Shift-end / hourly batch variance digest** in existing BI (Power BI/Looker/Tableau) + shift-roster adjustment SOP. |
| **`OBJ-001`** | **Fulfillment / Pick Planner** `[INFERRED]` | Re-route pickers away from short bins before pick-path failures trigger SLA penalties. | **Requested:** Custom real-time visual dashboard.<br>**Minimal Deliverable:** WMS automated bin-hold rule when scan discrepancy exceeds threshold `[INFERRED]`. |

**Two Hidden Cost Multipliers Challenged:**
1. **"Real-Time" Latency Trap:** Unless the warehouse runs ultra-high-velocity cross-docking where seconds-old stock mismatches break active wave picking, **real-time streaming is unnecessary**. Shift-end or hourly batch reconciliation eliminates streaming infrastructure complexity and drives down both the `$180k` build and `$10k/mo` cloud OPEX.
2. **"Custom Dashboard" Swivel-Chair Trap:** A standalone dashboard does not fix inventory by itself—it forces supervisors to check another screen. Most commercial warehouse drone vendors (e.g., Gather AI, Verity, Corvus) already include native exception portals and WMS export APIs `[INFERRED]`.

### 1.3 Cost of Doing Nothing (Status Quo Baseline)
- **Theoretical 12-Month Bleed (If Ops' Claim Is 100% Hard Savings):** `$360,000/year` (`$30k/mo`, or `~$1,000/day` Cost of Delay; `$720,000` over 24 months) `[ASSUMPTION]`.
- **Actual Audited Baseline Today:** **`$0` verified.** Without Finance-signed GL shrink, overtime payroll, and stockout chargeback records, we cannot distinguish genuine P&L loss from soft efficiency claims or root causes a dashboard cannot fix (e.g., receiving-dock scan noncompliance or picker mis-picks).
- **Asymmetric Risk:** A 2-week discovery pause risks at most `~$15k` in theoretical delayed savings, whereas blindly greenlighting a custom build risks locking **`$392,200` in 24-month TCO** (`$509,860` under `+30%` cost overrun) into an under-adopted standalone tool.

### 1.4 Zero-Code / Process-First & Buy Alternatives vs. Custom Build

| Option ID | Approach | Est. Cost & Timeline `[ASSUMPTION]` | Operational Mechanism | Verdict |
| :--- | :--- | :--- | :--- | :--- |
| **`ALT-001`** *(Zero-Code / Process-First)* | **SOP + Existing WMS/BI Exception Report** | `~$0` software CAPEX; `< $500/mo` marginal BI; **1–2 weeks** | Export daily/shift CSV or API feed from existing drone vendor portal (or targeted ABC high-velocity RF cycle counts) into existing BI + morning exception standup SOP. | **Run First (2-Week Proof-of-Value).** Validates true discrepancy rate and hard savings before spending `$180k`. |
| **`ALT-002`** *(Buy / Low-Code Config)* | **Vendor-Native SaaS Portal + WMS Exception Webhook** | `$15k–$40k` integration CAPEX; vendor license OPEX; **3–6 weeks** | Use the drone vendor's native dashboard for visuals; build only a thin API/webhook connector pushing verified variance exceptions into WMS cycle-count queues. | **Preferred Production Path** if `ALT-001` proves hard savings and native portal meets `>= 80%` of operational needs. |
| **`ALT-003`** *(VP Request — Custom Build)* | **Custom Real-Time Warehouse Drone Dashboard** | **`$180,000` CAPEX** (2m build) + **`$10,000/mo` steady OPEX** (`$392,200` 24m TCO) `[CONFIRMED MODEL]` | Bespoke ingestion pipeline, custom real-time UI, custom WMS reconciliation & alerting layer. | **Not Justified Yet.** Justified *only* if multi-vendor drone fusion or sub-minute WMS pick-locking is proven mandatory and unachievable via `ALT-001`/`ALT-002`. |

### 1.5 Anti-Order-Taker Verdict
**Recommendation: PIVOT & HOLD CUSTOM BUILD.** Do not start engineering sprint 1 on a custom dashboard. Execute a **2-week Baseline Audit + `ALT-001` Zero-Code Pilot** to validate (a) whether `>= $19k–$25k/mo` of *hard* savings genuinely exist, and (b) whether existing drone-vendor/BI tools plus WMS exception routing already capture 80%+ of the value at `< 15%` of the CAPEX.

---

## Part 2: Tool-Verified Financial Business Case (Playbook 04 §5)

*All financial figures below were deterministically computed via `scripts/financial_case_calc.py` (`--capex 180000 --build-months 2 --horizon-months 24 --monthly-benefit 30000 --monthly-opex 4000 --variable-opex 6000 --ramp-curve 20,50,100 --discount-rate 0.10 --sensitivity-pct 30 --currency USD --post-golive-ref`).*

### 2.1 Cashflow & Timeline Model (Base Case — 24 Months from T0)
- **Evaluation Horizon:** **24 months from T0** = **2 build months (M1–M2)** + **22 active operational months (M3–M24)**.
- **Adoption Ramp-Up:** **`20% -> 50% -> 100%`** over the first 3 live months (M3–M5), yielding **`20.70` effective full-scale benefit-months** (`0.20 + 0.50 + 20 × 1.00`).
- **OPEX Scaling Mechanics:** Fixed cloud OPEX (`$4,000/mo`) hits at 100% from Go-Live (M3) onward (`$88,000` total across 22 live months). Variable usage OPEX (`$6,000/mo` at steady state) scales strictly with adoption ramp (`$124,200` total across `20.70` effective months) → **`$212,200` Total OPEX**, which represents **`54.1%` of TCO** (OPEX exceeds CAPEX!).

| Phase | Calendar Months | Ramp % | Monthly Gross Benefit | Fixed OPEX | Variable OPEX | Monthly Net Cashflow | Cumulative Net Cashflow (End of Phase) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Build / CAPEX** | M1–M2 (2m) | 0% | `$0.00` | `$0.00` `[ASM]` | `$0.00` | `-$90,000.00` | `-$180,000.00` |
| **Ramp-Up (Live M1)** | M3 (1m) | **20%** | `$6,000.00` | `$4,000.00` | `$1,200.00` | `+$800.00` *(fragile!)* | `-$179,200.00` |
| **Ramp-Up (Live M2)** | M4 (1m) | **50%** | `$15,000.00` | `$4,000.00` | `$3,000.00` | `+$8,000.00` | `-$171,200.00` |
| **Steady-State Ops** | M5–M24 (20m) | **100%** | `$30,000.00` | `$4,000.00` | `$6,000.00` | `+$20,000.00` | **`+$228,800.00`** |

> **Early-Ramp Cashflow Warning:** Because Fixed OPEX (`$4,000/mo`) does not scale down during ramp-up, Live Month 1 (M3 @ 20% ramp) generates only `+$800` in the Base Case—and turns **cashflow-negative** in both **Benefit `-30%` (`-$1,000`)** and **Combined Stress (`-$2,560`)**.

### 2.2 Core Metrics & 4-Way Sensitivity Stress Matrix (Tool-Verified, USD)
- **Horizon:** 24 months from T0 (2m build + 22m active operations)
- **Adoption Ramp-Up:** `20% -> 50% -> 100% (steady)`
- **Discount Rate (WACC):** `10.0%/year` (effective monthly compounding)

| Metric | Base Case | Benefit -30% | Cost +30% | Combined (-30% Ben / +30% Cost) |
| :--- | :---: | :---: | :---: | :---: |
| Steady-State Monthly Gross Benefit | `$30,000.00` | `$21,000.00` | `$30,000.00` | `$21,000.00` |
| Monthly Fixed OPEX | `$4,000.00` | `$4,000.00` | `$5,200.00` | `$5,200.00` |
| Steady-State Monthly Variable OPEX | `$6,000.00` | `$6,000.00` | `$7,800.00` | `$7,800.00` |
| **Steady-State Monthly Net Ops** | **`$20,000.00`** | **`$11,000.00`** | **`$17,000.00`** | **`$8,000.00`** |
| Total Gross Benefit (Horizon) | `$621,000.00` | `$434,700.00` | `$621,000.00` | `$434,700.00` |
| CAPEX (Build) | `$180,000.00` | `$180,000.00` | `$234,000.00` | `$234,000.00` |
| Total OPEX | `$212,200.00` | `$212,200.00` | `$275,860.00` | `$275,860.00` |
| **TCO (CAPEX + OPEX)** | **`$392,200.00`** | **`$392,200.00`** | **`$509,860.00`** | **`$509,860.00`** |
| **Net Benefit** | **`$228,800.00`** | **`$42,500.00`** | **`$111,140.00`** | **`-$75,160.00`** |
| **ROI on TCO *(Primary)*** | **`58.34%`** | **`10.84%`** | **`21.80%`** | **`-14.74%`** |
| ROI on CAPEX *(Ref)* | `127.11%` | `23.61%` | `47.50%` | `-32.12%` |
| **Simple Payback (from Go-Live)** | **`10.56m`** | **`18.14m`** | **`15.46m`** | **`31.40m (>Horizon)`** |
| **Simple Payback (from T0)** | **`12.56m`** | **`20.14m`** | **`17.46m`** | **`33.40m (>Horizon)`** |
| **Discounted Payback (@ 10.0%, T0)** | **`13.10m`** | **`21.72m`** | **`18.61m`** | **`38.40m (>Horizon)`** |
| **NPV (@ 10.0%)** | **`$187,522.45`** | **`$20,818.05`** | **`$77,074.79`** | **`-$89,629.60`** |
| **Annualized IRR (Horizon)** | **`134.27%`** | **`22.36%`** | **`46.06%`** | **`-29.04%`** |

#### Break-Even Thresholds & Post-Go-Live Reference
- **Steady-State Monthly Ops Break-Even (Base Cost):** **`$10,000.00/month`** (`33.33%` of base `$30k` benefit; rises to `$13,000.00/month` or `43.33%` under Cost `+30%`).
- **Horizon Full Break-Even (ROI = 0% over 24m):** **`$18,946.86/month`** (`63.16%` of base `$30k` benefit; rises to **`$24,630.92/month`** or **`82.10%`** under Cost `+30%`).
- **Reference — Full 24 Months Post-Go-Live (26m from T0, Base Case):** Gross Benefit `$681,000.00` | TCO `$412,200.00` | Net Benefit **`$268,800.00`** | ROI on TCO **`65.21%`** | Simple Payback (T0) **`12.56m`** | Discounted Payback (T0) **`13.10m`** | NPV (@10.0%) **`$220,189.05`** | Annualized IRR **`144.78%`** | Horizon Break-Even `$18,158.59/month` (`60.53%`).

**Key CFO Sensitivity Insight (Asymmetry Risk):**
- The project is **1.5× more sensitive to benefit overestimation than cost overrun**: a `-30%` benefit miss wipes out **`$166,704`** of NPV (leaving just `$20,818` and pushing Discounted Payback to `21.72m`—only `2.28m` inside the 24m horizon), whereas a `+30%` cost overrun removes `$110,448` of NPV (`$77,075` remaining).
- Under **Combined Stress (`-30%` Benefit / `+30%` Cost)**, the investment destroys **`-$89,629.60` in NPV** (`-29.04%` IRR) and fails to pay back for **38.40 discounted months** (`14.4m` past horizon). Because the `$30k/mo` benefit has **zero baseline proof**, benefit shortfall is the #1 financial failure mode.

### 2.3 Hard Savings vs. Soft Savings P&L Audit
To clear the **`$18,946.86/month` (`63.16%`)** horizon break-even cliff (`$24,630.92/month` if costs run `+30%`), savings must hit actual P&L—not remain theoretical "hours saved":

| Savings Type | Example Warehouse Mechanism | P&L Credit Rule | Mandatory Operational Action to Realize Cash |
| :--- | :--- | :---: | :--- |
| **Hard Savings** *(Count 100% after audit)* | Eliminating temporary/agency cycle-count shifts or weekend overtime | **Eligible** | VP Ops must commit to cutting temp agency POs / overtime budgets in the exact monthly schedule once ramp hits 50%/100%. |
| **Hard Savings** *(Count 100% after audit)* | Verified reduction in GL inventory shrink / write-offs & customer stockout chargebacks | **Eligible** | Finance Controller validates trailing 6-month GL write-off & SLA penalty baseline; attribute only incremental variance reduction. |
| **Soft Savings** *(Discount to 0–25% for CFO ROI)* | "Saves 20 min/day per FTE associate" or "faster supervisor reporting" | **Do Not Count at Face Value** | Only countable if linked to a **cancelled hiring requisition** or proven incremental order-throughput margin; otherwise FTE payroll stays flat. |

### 2.4 30-Second CFO Executive Summary *(79 words)*
> **Verdict: Conditional Hold (Defer $180k Build).** On paper, the 24-month Base Case yields **$228.8k Net Benefit**, **58.34% ROI on TCO**, **$187.5k NPV (10% WACC)**, **134.27% IRR**, and **13.10m Discounted Payback**. However, combined stress turns deeply negative (**-$89.6k NPV, 38.40m payback**), and ROI requires **$18.95k/mo** in verified benefits—yet Ops' $30k/mo claim has no baseline. Authorize CAPEX only after: (1) Finance audits hard savings, (2) a 2-week zero-code/vendor pilot disproves non-custom options, and (3) Ops signs a Month-2 ramp kill switch.

**Finance Validation Assumptions to Lock Before Capital Release:**
1. Confirm whether **drone hardware purchase/lease, battery/maintenance contracts, and WMS API license fees** are already sunk in another budget or omitted from the `$180k` CAPEX / `$10k/mo` OPEX.
2. Confirm whether **dev/staging cloud environments** incur unmodeled Build-Phase OPEX during M1–M2 (`$0` modeled today).
3. Lock Finance-approved capitalization vs. expense accounting treatment for the `$180k` build and verify the `10%` corporate WACC hurdle rate.

---

## Part 3: Adversarial Safeguards, Danger-Rated Assumptions & Blocking Decisions

### 3.1 Danger-Rated Assumptions Audit (Playbook 05 §3 — Ranked Highest First)

| Rank | ID | Assumption (Stated / Implicit) | Danger Score (`L×I/25`) | What Breaks If False | Cheapest Pre-Validation Test (`< 1 day`) |
| :---: | :---: | :--- | :---: | :--- | :--- |
| **1** | `ASM-001` | **Stated:** Steady-state savings equal `$30,000/mo` in *hard* P&L dollars. | **25** (`5×5`) | If hard savings fall below `$18,947/mo` (`63.16%`), 24m ROI turns negative even with zero cost overrun. | Pull trailing 6-month GL shrink, cycle-count overtime payroll, and stockout penalty logs with Finance Controller (2 hrs). |
| **2** | `ASM-002` | **Implicit:** Drone fleet hardware, indoor flight ops, and WMS API licensing are already paid/in-place (not hidden outside `$180k` CAPEX / `$10k/mo` OPEX). | **20** (`4×5`) | Unbudgeted hardware/WMS connector fees push true TCO past Cost `+30%` (`$509.9k`), collapsing IRR and raising break-even to `$24.6k/mo`. | Review existing drone vendor MSA and WMS API tier/rate-card with IT & Procurement (2 hrs). |
| **3** | `ASM-003` | **Stated:** A custom *real-time* drone + WMS dashboard can be built, integrated, and UAT-signed in **2 months** (`$180k`). | **16** (`4×4`) | Real-time telemetry + ERP/WMS integration frequently slips to 4–6 months; every 2 months of slip removes `~$40k` of steady-state net ops from the 24m window and inflates CAPEX. | Run a 60-min Tech Lead architecture spike on drone vendor SDK/webhooks and WMS staging APIs. |
| **4** | `ASM-004` | **Stated/Implicit:** Warehouse teams ramp adoption `20% -> 50% -> 100%` in 3 live months without WMS write-back. | **16** (`4×4`) | Passive standalone dashboards suffer adoption decay on the warehouse floor; fixed `$4k/mo` OPEX burns regardless while benefits stall below break-even. | Shadow 2 warehouse shift leads during an active cycle count to trace where discrepancy decisions actually happen (3 hrs). |
| **5** | `ASM-005` | **Implicit:** Drone scan false-positive variance rate and M1–M2 build cloud OPEX are negligible (`$0` leakage / `$0` build OPEX modeled). | **12** (`3×4`) | False discrepancy alerts trigger wasted manual bin re-checks (rework leakage) and kill operator trust; dev/staging video/telemetry pipelines add M1–M2 burn. | Sample 100 recent drone/barcode bin reads against physical audit counts to measure precision/false-positive rate (4 hrs). |
| **6** | `ASM-006` | **Implicit:** Live-shift drone scans will not conflict with in-flight picking transactions in the WMS. | **12** (`3×4`) | Scanning an aisle while pickers pull stock before WMS confirmation creates false-variance alert storms ("stale-state race condition"). | Inspect WMS pick-confirmation latency and verify whether drones fly exclusively off-shift or during active waves (1 hr). |

### 3.2 3-Lens Adversarial Safeguards (Patched Inline into Stage-Gate Criteria)
- **QA Lens (Concurrency & Data Boundaries):** If custom or webhook integration proceeds, enforce **WMS-transaction timestamp windowing** (suppress discrepancy alerts for bins with open/unposted pick or putaway tasks within the last `N` minutes) and **idempotent flight-batch ingestion** so retried drone uploads never duplicate adjustment tasks.
- **Tech Lead Lens (Scale, Cost Runaway & Rollback):** Enforce a **cloud telemetry ingestion budget cap & alert** (preventing variable OPEX from spiking above `$6k/mo` if raw drone video/images are accidentally streamed instead of structured SKU/bin JSON payloads) and keep the existing WMS manual cycle-count SOP live as a **zero-downtime fallback** if the drone feed drops.
- **Security, Privacy & Fraud Lens:** Never permit automatic inventory write-offs from a dashboard—enforce **RBAC Maker–Checker approval** for stock adjustments above dollar thresholds (preventing internal theft masking via spoofed variances), maintain immutable audit logs, and confirm with **Legal/HR** whether drone optical cameras capture warehouse worker PII/video requiring masking or union/works-council notice.
- **Silent Stakeholders Flagged (Engage Before Any Build):** Finance Controller *(hard-savings sign-off)*, WMS/ERP Systems Owner *(API limits & reconciliation rules)*, InfoSec/Legal/HR *(optical camera privacy & adjustment RBAC)*, and Warehouse Shift Leads *(workflow adoption)*.

### 3.3 Blocking Decisions Required Before Next Step (`3` Decisions — A/B/C Format)

1. **`DEC-001` — Investment Path (Challenge Custom Build First):**
   - **Option A `(Recommended)`:** Execute a **2-week `$0`/Low-Code Discovery & Pilot (`ALT-001`)**—Finance audits the `$30k/mo` baseline while Ops tests daily drone-vendor CSV/BI exception reports on 1 warehouse zone before spending any CAPEX.
   - **Option B:** Run a 4-week **Buy vs. Build RFP (`ALT-002` vs. `ALT-003`)** with scripted live demos of vendor-native portals + WMS connectors.
   - **Option C:** Approve `$180k` custom build immediately *(Not Recommended — violates capital governance with unverified ROI and `-14.74%` combined-stress ROI)*.
2. **`DEC-002` — Refresh Latency & User Workflow Target:**
   - **Option A `(Recommended)`:** **Shift-end or hourly batch exception queue pushed directly into the existing WMS** (eliminates real-time streaming overhead, prevents live-pick race conditions, and removes swivel-chair friction).
   - **Option B:** Near-real-time (5–15 min) alert webhook into Teams/Slack + thin BI view.
   - **Option C:** True sub-second real-time custom streaming dashboard *(requires proving incremental hard savings exceed the added build/OPEX premium)*.
3. **`DEC-003` — Benefit Realization & Stage-Gate Kill Switch:**
   - **Option A `(Recommended)`:** Finance Controller co-signs audited Hard Savings baseline (`>= $25k/mo` verified target for downside buffer) **and** VP Ops agrees to a **Live Month 2 Stage-Gate** (pause/decommission if verified realized savings `< $15k/mo` at 50% ramp).
   - **Option B:** Reclassify as a non-ROI strategic visibility initiative funded from discretionary IT capex without hard savings sign-off.
   - **Option C:** Proceed on unverified Ops estimate without P&L tracking *(Not Recommended)*.

---

## Next Delivery Handoff
- **Current Readiness Status:** **BLOCKED FOR CUSTOM BUILD / READY FOR 2-WEEK DISCOVERY & BASELINE AUDIT**
- **Next Stage:** **Product Discovery & Baseline KPI Validation** *(Execute `DEC-001` Option A + Finance Hard-Savings Audit + `ALT-001` Zero-Code Zone Pilot)*.
- **Subsequent Gate:** Only if Stage-Gate 1 proves `>= $25k/mo` audited hard savings **and** disqualifies `ALT-001`/`ALT-002`, proceed to **Buy vs. Build RFP** (Playbook 04 §7) or **Backend Architecture & WMS Concurrency Review + Enterprise BRD/PRD Specification** (Playbook 02).
