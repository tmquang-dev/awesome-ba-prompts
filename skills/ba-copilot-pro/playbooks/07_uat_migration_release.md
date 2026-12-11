# Playbook 07: UAT, Data Migration, RTM, OCM & Release Readiness

Use for the final mile of Business Analysis: legacy Data Migration & Cut-Over specifications (Big-Bang or Zero-Downtime Dual-Write), UAT Test Plans & Business Sign-Off, Requirements Traceability Matrices (RTM), Organizational Change Management (OCM), Living Docs Baseline Versioning, Go/No-Go Release Readiness, and Post-Launch Benefit Realization.

**Template:** Follow [uat_migration_pack.md](../templates/uat_migration_pack.md).

---

## 1. Data Migration & Cut-Over Specification

**When:** Replacing a legacy system, consolidating databases, or migrating historical records/open balances before Go-Live.

**Tool Grounding:** Inspect legacy schemas/exports and target schemas first whenever workspace access exists.

**Output Contract:**
1. **Pre-Migration Data Profiling (Dirty-Data Discovery):** Quantify legacy anomalies BEFORE mapping (duplicate keys, orphan FKs, null mandatory fields, inconsistent currencies/timezones, invalid PII/tax IDs) and assign business-owner cleanup SLAs.
2. **Migration Scope & Strategy Selection:**
   - Define exact entities and historical depth (`Active` vs. `Archived Cold Storage` vs. `Out-of-Scope`).
   - Explicitly pick the Cut-Over Pattern:
     - **Option A — Big-Bang Freeze Window:** Acceptable only when business tolerates scheduled maintenance downtime; specify exact UTC/local freeze window & duration.
     - **Option B — Zero-Downtime Delta Sync / Dual-Write / Trickle Migration:** Mandatory for 24/7 systems; specify initial historical backfill, CDC/delta catch-up stream, shadow validation, idempotent upsert rules, and traffic cut-over switch.
3. **Field Mapping & Cleansing Rules Table:**
   | Legacy Table.Column | Cleansing / Deduplication / Null-Handling Rule | Transformation Formula | Target Table.Column | Reconciliation Key |
   | :--- | :--- | :--- | :--- | :--- |
4. **Dry-Run Reconciliation Gate & Rollback Point of No Return:**
   - Ordered load sequence respecting FK dependencies.
   - **Mandatory Dry-Run Gate:** Row counts (`100%` match), financial control totals (`0.00` variance on balances/open invoices), and sampled spot-checks (`>= 20` edge-case records).
   - Explicit **Rollback Trigger** and **Point of No Return** (exact timestamp/state after which roll-forward fixes replace rollback).

---

## 2. UAT (User Acceptance Testing) Execution Pack

**Output Contract:**
1. **UAT Governance & Entry / Exit Criteria:**
   - **Entry Criteria:** 100% QA system/regression tests passed; `0` open S1/S2 defects; UAT seeded with anonymized production-like data; business test accounts provisioned across every RBAC role.
   - **Exit Criteria:** `100%` critical-path (`Must`) scenarios executed & passed; `0` open `S1 Blocker` or `S2 Critical` defects; audit-log & financial reconciliation totals verified (`0.00` variance); agreed workaround + fix target for any deferred `S3 Major`; formal Business Owner sign-off.
2. **UAT Business Scenario Matrix:**
   | UAT-ID | Traces To (`FR/BR/US/AC`) | Business Role | Realistic End-to-End Business Scenario | Expected Business Outcome (Pass/Fail) | Status |
   | :--- | :--- | :--- | :--- | :--- | :---: |
3. **Defect Severity Triage Matrix:**
   | Severity | Definition | Resolution SLA | Release Impact |
   | :---: | :--- | :--- | :--- |
   | **S1 — Blocker** | Financial loss, data corruption, security bypass, or core flow unusable with no workaround | Immediate (`< 4h`) | **Blocks Go-Live** |
   | **S2 — Critical** | Major business rule broken; manual workaround unsustainable at live volume | `< 24h` | **Blocks Go-Live** |
   | **S3 — Major** | Non-critical path defect with clean documented workaround | Next patch / Sprint | Conditional Go (Sponsor sign-off) |
   | **S4 — Minor** | Cosmetic / copy / non-blocking UI polish | Backlog | Does not block Go-Live |
4. **Business UAT Sign-Off Block:** Release version, scope signed, accepted S3/S4 exceptions, Sponsor & Ops Sign-off lines.

---

## 3. Requirements Traceability Matrix (RTM)

**Tool Grounding:** Run `python <skill_dir>/scripts/check_traceability.py --strict <docs_dir>` (`python3` on macOS/Linux) first to verify zero broken, uncovered, vague, or Mermaid-unsafe defects.

**Output Table:** *(Reference table — `check_traceability.py` v2.2 recognizes RTM headers automatically and will not flag duplicates against source BRD/Story specs.)*
| Objective (`OBJ`) | Functional Req (`FR`) | Business Rules (`BR`) | User Story (`US`) | Acceptance Criteria (`AC`) | UAT / QA Case (`UAT`) | Status (`Verified / Gap`) |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |

Flag any row missing an upstream `OBJ` (unjustified gold-plating) or missing a downstream `AC`/`UAT` (unverified requirement).

---

## 4. Go / No-Go Release Readiness, OCM & Post-Launch Benefit Realization

1. **Go / No-Go Release Readiness Checklist:**
   - [ ] Technical: Migration dry-run `0` variance, rollback tested, monitoring/alerts & circuit breakers active, runbooks published, analytics/KPI telemetry events firing cleanly.
   - [ ] Business & UAT: UAT Exit Criteria met and signed; Legal/Compliance/Tax approvals archived.
2. **Organizational Change Management (OCM) & Rollout Plan:**
   - Impacted user cohorts, required behavior shifts, Day-1 SOPs & role-based training schedule, external customer/partner notice timeline, adoption champions, and Hypercare war-room staffing (`Day 1–Day 14` escalation SLA).
3. **Post-Launch Benefit Realization Plan (30 / 60 / 90 Days):**
   | Objective (`OBJ`) | Telemetry Event / Metric | Baseline | Target | Day-30 Check | Day-60 Check | Day-90 Audit Owner | Corrective Trigger |
   | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |

---

## 5. Living Docs & Baseline Versioning Governance

When an approved Change Request (`CR-###`) modifies live requirements:
1. Update the canonical baseline spec (`docs/ba/<slug>-brd.md` or `<slug>-stories.md`) directly — never leave approved rules stranded only inside CR memos.
2. Increment document version (`v1.0 → v1.1`), record a 1-line **Revision History** row referencing `CR-###` and approval date, and re-run `check_traceability.py --strict docs/ba` to confirm end-to-end consistency.
