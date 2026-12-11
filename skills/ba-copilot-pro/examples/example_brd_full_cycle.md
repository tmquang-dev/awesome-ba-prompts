# Reference Example v2.2: Agent-Ready Mini-BRD — Partner Rebate Automation System

- **Version / Status:** `v2.2 — Draft for Stakeholder Sign-Off`
- **Rigor Tier:** `Enterprise` (financial close & payout system)
- **Grounding Sources:** `[CONFIRMED]` (business goals, batch bank file payout workflow) | `[ASSUMPTION]` (Cliff clawback recalculation & post-close adjustment handling)

---

## 1. Business Objectives & Success Metrics (`OBJ-REB-###`)

| ID | Business Objective | Baseline | Target & Horizon | Verification Method |
| :--- | :--- | :--- | :--- | :--- |
| `OBJ-REB-001` | Eliminate manual Excel reconciliation errors in monthly partner rebate calculations | ~8% monthly statement discrepancy rate | Reduce errors by `>= 95%` (`<= 0.4%` dispute rate; `$0.00` formula variance) within 2 close cycles | Independent Accounting shadow reconciliation |
| `OBJ-REB-002` | Shorten month-end rebate close & payout cycle | 15 business days after month-end | Reduce to `<= 2 business days` after the 1st of the next month | ERP payout batch approval timestamp |

---

## 2. Scope, Non-Goals, Domain Glossary & Process Flow

- **In-Scope:**
  - Versioned tiered rebate policy configuration by eligible product category and net sales volume (`effective_from/to`).
  - Automated incremental sales sync from OMS to ERP (target sync lag `<= 5 minutes`).
  - Partner Portal (Web/Mobile) showing near-real-time cumulative sales (`<= 5 min` lag), current tier, and provisional rebate.
  - Automated month-end cutoff and 2-level Maker–Checker approval (Sales Director → Chief Accountant) before Treasury exports the bank batch payout file.
- **Out-of-Scope (Non-Goals):**
  - *Direct Bank API auto-disbursement:* Phase 1 retains standardized bank batch file export for Treasury corporate banking upload to preserve existing hardware-token signing controls.
  - *Automated bad-debt netting:* Deferred to Credit Control Module (Phase 2).
- **Domain Glossary (Ubiquitous Language):**
  - **Eligible Net Sales:** Pre-tax delivered order value for `ELIGIBLE_STANDARD` category SKUs (`EXCLUDED_CLEARANCE` SKUs excluded), minus same-period returns/cancellations.
  - **Cliff (Whole-Volume) Rebate:** Reaching a higher tier applies that tier's rate to 100% of the period's Eligible Net Sales.
  - **Clawback Adjustment:** Post-close negative ledger delta posted to Month `T+1` when Month `T` returns reduce Month `T` Eligible Net Sales.

```mermaid
flowchart LR
    subgraph OMS["Order Management System"]
        O1["Delivered / Returned Orders"]
    end
    subgraph ERP["ERP Partner Rebate Module"]
        E1["Incremental Net Sales Sync"]
        E2["Month-End Cutoff 23:59:59 UTC"]
        E3["Tiered Rebate Calculation (Policy Snapshot)"]
        E4["Treasury Exports Bank Batch File"]
    end
    subgraph Approval["Maker-Checker Approval"]
        A1{"Sales Director Approves?"}
        A2{"Chief Accountant Approves?"}
    end
    O1 --> E1 --> E2 --> E3 --> A1
    A1 -- "Reject / Adjust" --> E3
    A1 -- "Approve" --> A2
    A2 -- "Reject" --> E3
    A2 -- "Approve" --> E4
```

---

## 3. Stakeholders & RACI Governance

| Stakeholder | Role | Interest / Influence | Primary Concern | Sign-Off Role & Engagement Strategy |
| :--- | :--- | :---: | :--- | :--- |
| **Sales Director** | Commercial Sponsor | High / High | Motivating partners to hit higher sales tiers before month-end | `A` (Rebate policy tiers & Level-1 approval) — Demo live Partner Portal tier-progress bar |
| **Chief Accountant** | Finance Control Owner | High / High | `$0.00` calculation variance, strict Audit Trail & Maker–Checker | `A` (Payout sign-off & financial close) — Mandatory 1-cycle Shadow Run vs. legacy Excel |
| **Finance Ops** | Settlement Operations | High / Medium | `<= 24h` dispute turnaround & clean audit trail for post-rejection adjustments | `R` (Investigate disputes & submit documented adjustments in `ADJUSTMENT_REQUIRED`) — Adjustment SOP walkthrough |
| **Treasury Ops** | Disbursement Operations | High / Medium | Clean bank batch format, zero duplicate files, channel payout limits | `R` (Export bank batch file, upload to corporate banking, confirm settlement or log bank rejection) — Bank UAT dry-run |
| **Tier-1 Partners** | External Users (2,000 partners) | High / Medium | Transparent earnings & simple dispute submission | `I` — Mobile-ready Portal + 2-minute walkthrough video pre-launch |
| **OMS / ERP Ops** | Platform Engineering | Medium / High | Zero OMS DB lock/degradation during month-end cutoff | `R` (Incremental daily aggregation & cutoff cron) — Load test at 3x peak volume |

---

## 4. Functional Requirements (`FR-REB-###`)

| ID | Traces To | Priority (MoSCoW) | Requirement & Business Rationale | Source & Tag | Dependencies |
| :--- | :---: | :---: | :--- | :--- | :--- |
| `FR-REB-001` | `OBJ-REB-001` | **Must** | Sales Director configures versioned tiered rebate policies by eligible product category (`ELIGIBLE_STANDARD`) and net sales volume with `effective_from/to` dates. *Rationale:* Replaces error-prone manual spreadsheet formulas. | Sales Director `[CONFIRMED]` | — |
| `FR-REB-002` | `OBJ-REB-001`, `OBJ-REB-002` | **Must** | Automatically lock period sales at `23:59:59 UTC` on the last day of each month, calculate rebates using an immutable policy snapshot, and route through 2-level Maker–Checker approval before Treasury exports the bank batch payout file. *Rationale:* Compresses close cycle from 15 days to `<= 2 business days`. | Chief Accountant `[CONFIRMED]` | `FR-REB-001`, OMS Sync |
| `FR-REB-003` | `OBJ-REB-001` | **Should** | Partners view cumulative net sales, current tier, and submit invoice-backed reconciliation disputes in the Portal within `5 days` of period close. *Rationale:* Eliminates ad-hoc email/chat reconciliation overhead. | Tier-1 Partners `[CONFIRMED]` | `FR-REB-002` |
| `FR-REB-004` | `OBJ-REB-002` | **Could** | Send at most one automated Email/Push nudge per month when a partner's cumulative net sales reach `>= 85%` of the next tier threshold. *Rationale:* Drives incremental volume without blocking Phase 1 go-live. | Sales Director `[CONFIRMED]` | `FR-REB-001` |

---

## 5. Business Rules (`BR-REB-###`), Decision Table & Lifecycle

- **`[BR-REB-001]` Eligible Net Sales & Category Scope (Trace: `FR-REB-001`, `FR-REB-002`):** Calculated on pre-tax (`excl. VAT/Sales Tax`) order value for `DELIVERED` orders containing `ELIGIBLE_STANDARD` category SKUs (`EXCLUDED_CLEARANCE` SKUs contribute `$0.00`) with `completed_at <= 23:59:59 UTC` on the last calendar day of the month, minus same-period returns/cancellations.
- **`[BR-REB-002]` Tier Computation & Rounding (Trace: `FR-REB-001`, `FR-REB-002`):** Applies retroactive whole-volume tier rate (Cliff model — `[ASSUMPTION]`, validate in `ASM-REB-001`), rounding final rebate `ROUND_HALF_UP` to `$0.01`.
- **`[BR-REB-003]` Post-Close Returns & Incremental Cliff Clawback Formula (Trace: `FR-REB-002`, `FR-REB-003`):** Closed/paid periods (`PAID`) are immutable and never reopened. When one or more Month `T` orders are returned in Month `T+1`, the system recalculates Month `T`'s hypothetical rebate on `(Month_T_Net_Sales - Cumulative_Returns_For_Month_T)` using Month `T`'s frozen policy snapshot and posts only the **incremental delta**: `clawback = Recalculated_Rebate - (Original_Paid_Rebate + Signed_Sum_Prior_Clawbacks_For_Month_T)` (where prior clawback entries are negative signed values) into Month `T+1`'s `ADJUSTMENT_LEDGER` (preventing double-clawback across multiple returns from the same origin period).
- **`[BR-REB-004]` Maker–Checker & Export Idempotency (Trace: `FR-REB-002`):** A user who submits manual adjustments cannot approve either level (`maker_id != checker_id`). Each `(partner_id, YYYYMM)` may appear in at most one non-voided payout batch (`idempotency_key`); repeat Treasury exports for the same active revision return the identical signed file checksum, and a bank-rejected batch must be explicitly voided before a new revision is exported.

#### Decision Table: Category Eligibility, Tier & Bank Batch Inclusion
| Priority | SKU Category (`BR-REB-001`) | Eligible Net Sales (`BR-REB-001`) | 2-Level Approval | Net Payout After Clawback (`BR-REB-003`) | Calculation & Export Result |
| :---: | :--- | :--- | :--- | :--- | :--- |
| 1 | `EXCLUDED_CLEARANCE` | Any | Any | Any | Exclude from Eligible Net Sales (`$0.00` contribution) |
| 2 | `ELIGIBLE_STANDARD` | Any | Incomplete (`< 2` approvals) | Any | Block Treasury export (`ERR_APPROVAL_INCOMPLETE`) |
| 3 | `ELIGIBLE_STANDARD` | Any (incl. `< $50,000.00`) | Approved | `< $0.00` | Exclude from bank batch; carry full negative balance forward to Month `T+1` |
| 4 | `ELIGIBLE_STANDARD` | Any (incl. `>= $50,000.00` offset by clawback) | Approved | `= $0.00` | Exclude from bank batch (`$0.00` net payout; zero balance carried forward) |
| 5 | `ELIGIBLE_STANDARD` | `< $50,000.00` | Approved | `> $0.00` *(prior-period dispute credit)* | `0%` current tier → Include verified prior-period credit balance in bank batch |
| 6 | `ELIGIBLE_STANDARD` | `$50,000.00 – $200,000.00` | Approved | `> $0.00` | `3%` tier → Include net amount in bank batch |
| 7 | `ELIGIBLE_STANDARD` | `> $200,000.00` | Approved | `> $0.00` | `5%` tier → Include net amount in bank batch |

#### State Transition Matrix: `settlement_period`
| From State | Event | Guard Condition | To State | Side Effect |
| :--- | :--- | :--- | :--- | :--- |
| `OPEN` | Cutoff cron `23:59:59 UTC` month-end | OMS sync reached cutoff (`BR-REB-001`) | `CALCULATED` | Freeze policy & net sales snapshot |
| `CALCULATED` | Sales Director approves | Zero blocking disputes | `SALES_APPROVED` | Write Level-1 audit log |
| `SALES_APPROVED` | Chief Accountant approves | Reconciliation variance `= $0.00` (`BR-REB-004`) | `FINANCE_APPROVED` | Lock numbers; enable Treasury export |
| `CALCULATED` / `SALES_APPROVED` | Approver rejects | Mandatory rejection reason | `ADJUSTMENT_REQUIRED` | Route back to Finance Ops for adjustment |
| `ADJUSTMENT_REQUIRED` | Finance Ops submits verified adjustment | Adjustment reason & audit log recorded | `CALCULATED` | Recalculate snapshot and restart Level-1 approval |
| `FINANCE_APPROVED` | Treasury exports bank file | Unique active batch idempotency key (`BR-REB-004`) | `EXPORTED` | Generate bank-formatted file + SHA-256 checksum |
| `EXPORTED` | Bank rejects batch file (format or channel cap) | Official bank rejection receipt attached (`ASM-REB-003`) | `ADJUSTMENT_REQUIRED` | Void rejected batch ID (`rev++` on re-export); notify Finance Ops & Treasury |
| `EXPORTED` | Treasury confirms bank settlement | Settlement proof attached | `PAID` *(Terminal)* | Close period; notify partners (`FR-REB-003`) |

---

## 6. Key Data Contract, RBAC Matrix & Telemetry Instrumentation

- **Core Entities:** `rebate_policy_versions` (`policy_version_id`, `category_code`, `tier_brackets_json`, `effective_from_utc`), `partner_daily_sales_agg` (`partner_id`, `biz_date_utc`, `pre_tax_net_cents`, `category_code`), `settlement_periods` (`period_key`, `status`, `policy_version_id`, `batch_rev`, `idempotency_key`), `adjustment_ledger` (`partner_id`, `origin_period`, `target_period`, `delta_cents`, `reason`). All currency stored as integer cents (`BIGINT`, zero floats).
- **RBAC Matrix:** `Partner` (Read own `partner_id` sales/statements + Create own disputes) | `Sales Director` (Create/edit future policies + Level-1 Approve) | `Finance Ops` (Investigate disputes + Submit documented adjustments in `ADJUSTMENT_REQUIRED`; cannot approve own adjustments) | `Chief Accountant` (Level-2 Approve + View full audit log) | `Treasury Ops` (Export approved bank file + Confirm settlement or log bank rejection; cannot edit rebate amounts).
- **Telemetry / KPI Events (Feeds 30/60/90-day `OBJ-REB-001` / `OBJ-REB-002` Audits):** Emit `rebate_period_closed` (`period_key`, `close_duration_business_days`, `shadow_variance_cents`) and `rebate_dispute_filed` (`period_key`, `partner_id`, `reason_code`) to BI warehouse within `<= 15 minutes`.

---

## 7. Non-Functional Requirements (`NFR-REB-###`) & Acceptance Criteria (`AC-REB-###`)

- **`[NFR-REB-001]` Batch Performance (Trace: `FR-REB-002`):** Month-end calculation across all `2,000 partners` MUST complete in `<= 30 minutes` using daily pre-aggregated tables (never full-scanning raw OMS order tables at cutoff).
- **`[NFR-REB-002]` Tenant Isolation & Security (Trace: `FR-REB-003`):** Enforce row-level RBAC so each partner account can query only its own `partner_id` (cross-partner IDOR requests return `HTTP 403 Forbidden`).
- **`[NFR-REB-003]` Immutable Audit Trail (Trace: `FR-REB-001`, `FR-REB-002`):** Log every policy change, manual adjustment, approval/rejection, and export `(actor_id, timestamp_utc, old_value, new_value, reason)` with `>= 5 years` retention.

```gherkin
Feature: [FR-REB-002] Automated month-end rebate close, clawback, isolation, and tier nudges

  Scenario: [AC-REB-001] Enforce exact 23:59:59 UTC cutoff, category filter, and Cliff tier computation
    # Traces: FR-REB-001, FR-REB-002, BR-REB-001, BR-REB-002, NFR-REB-001
    Given the active monthly policy sets ELIGIBLE_STANDARD $50,000-$200,000 = 3% and >$200,000 = 5%
    And partner "P-001" has $220,000.00 in ELIGIBLE_STANDARD pre-tax delivered sales and $15,000.00 in EXCLUDED_CLEARANCE by 23:59:59 UTC
    And an additional $10,000.00 order completes at 00:00:01 UTC on the 1st of next month
    When the month-end close batch finishes within <= 30 minutes
    Then "P-001" closes the current month at exactly $220,000.00 (clearance and 00:00:01 UTC orders excluded)
    And the calculated rebate is exactly $11,000.00 (5% * $220,000.00) linked to the frozen policy snapshot

  Scenario: [AC-REB-002] Block Treasury bank batch export until Level-2 approval completes
    # Traces: FR-REB-002, BR-REB-004, NFR-REB-003
    Given the current settlement period is only in "SALES_APPROVED" status
    When Treasury Ops clicks "Export Bank Payout File"
    Then the system blocks the action with error "ERR_APPROVAL_INCOMPLETE"
    And generates zero payout batch records

  Scenario: [AC-REB-003] Apply exact Cliff tier-drop clawback ledger entry for post-close returns
    # Traces: FR-REB-003, BR-REB-003
    Given October settlement for "P-001" is "PAID" at $220,000.00 net sales (5% Cliff tier = $11,000.00 paid)
    When an October ELIGIBLE_STANDARD order worth $20,000.00 is returned on November 5 (reducing October net sales to $200,000.00 -> 3% tier = $6,000.00)
    Then October historical totals remain unchanged (immutable)
    And the system posts an exact negative adjustment entry of -$5,000.00 ($6,000.00 - $11,000.00) into November's ADJUSTMENT_LEDGER

  Scenario: [AC-REB-004] Enforce cross-partner IDOR isolation on Partner Portal
    # Traces: FR-REB-003, NFR-REB-002
    Given partner "P-001" is authenticated on the Partner Portal
    When requesting sales statements belonging to partner "P-002"
    Then the API returns HTTP 403 Forbidden and logs a security violation event

  Scenario: [AC-REB-005] Trigger single monthly tier-proximity nudge at >= 85% of next tier threshold
    # Traces: FR-REB-004, BR-REB-001
    Given the next 5% tier unlocks at > $200,000.00 (minimum $200,000.01) and partner "P-001" has not received a nudge this month
    When incremental OMS sync updates "P-001" ELIGIBLE_STANDARD cumulative net sales to $172,000.00 (86.0% >= 85%)
    Then the system dispatches exactly 1 automated Email/Push nudge stating "$28,000.01 remaining to unlock the 5% rebate tier"
    And subsequent sales updates within the same month do not send duplicate nudges for the same tier
```

---

## 8. Hard Constraints vs. Danger-Rated Assumptions (`ASM-REB-###`)

- **Hard Constraints:** Phase 1 disbursements MUST use the existing corporate banking file schema; accounting records MUST be retained `>= 5 years`.

| ID | Assumption | Danger (`L×I / 25`) | Impact If False | Cheapest Pre-Validation (`< 1 day`) |
| :--- | :--- | :---: | :--- | :--- |
| `[ASM-REB-001]` | Tier formula is whole-volume Cliff (with full tier-drop clawback) rather than marginal Progressive slabs | **20** (`4×5`) | Material financial variance & partner disputes in the first close cycle | Audit 3 largest partner contracts with Chief Accountant |
| `[ASM-REB-002]` | OMS-to-ERP sync lag stays `<= 5 minutes` and exposes `tax_amount` + `category_code` per line item | **16** (`4×4`) | Month-end `23:59:59 UTC` cutoff misses late-night peak orders or misclassifies clearance SKUs | Check OMS event schema and historical lag with Tech Lead |
| `[ASM-REB-003]` | Existing bank batch format supports single payouts exceeding instant-transfer channel caps | **12** (`3×4`) | High-volume Tier-1 partner payouts rejected by bank | Verify per-item ceiling and wire/ACH routing rules with Treasury |

---

## 9. Dependencies, Risks & Phased Rollout

- **Key Dependencies:** OMS incremental order/return event feed (must expose `tax_amount` and `category_code`); Corporate Banking UAT sandbox for batch file validation.
- **Rollout Phases:**
  - *Phase 1 (MVP — Months 1–2):* `FR-REB-001` & `FR-REB-002` + mandatory 1-month Shadow Run alongside legacy Excel (`$0.00` variance exit gate) + Bank UAT dry-run.
  - *Phase 2 (Month 3):* Partner Portal self-service disputes (`FR-REB-003`) & automated tier nudges (`FR-REB-004`).

---

## 10. Blocking Sign-Off Decisions & Downstream Handoff

1. **Tier Formula & Clawback (`ASM-REB-001` / `BR-REB-003`):** **(A)** Whole-volume Cliff with incremental tier-drop clawback *(Recommended if matching legacy contracts)* / **(B)** Marginal Progressive slabs (proportional clawback, zero cliff shock). — *Owners: Sales Director + Chief Accountant.*
2. **Sales Basis (`BR-REB-001`):** **(A)** Delivered pre-tax `ELIGIBLE_STANDARD` sales *(Recommended)* / **(B)** Cash-collected invoices only. — *Owner: Chief Accountant.*
3. **Dispute Window (`FR-REB-003`):** **(A)** Hold payout 5 days for disputes / **(B)** Close on Day 2 and settle verified disputes in Month `T+1` *(Recommended to hit `OBJ-REB-002 <= 2 business days`)*. — *Owner: Sales Director.*

- **Next Delivery Stage:** Upon sign-off on these 3 decisions → hand off to **Technical Architecture & Implementation Planning** to verify OMS/ERP schema contracts, plan Sprint tasks, and sync tickets to the team's Issue Tracker.
