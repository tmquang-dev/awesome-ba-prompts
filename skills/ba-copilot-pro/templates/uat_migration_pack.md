# Template: UAT, Data Migration, RTM & Release Readiness Pack (`Playbook 07`)

Use this structure for Data Migration, UAT execution, RTM sign-off, OCM, and Go/No-Go readiness via Playbook 07. Reference tables (RTM & Benefit Realization) are automatically parsed by `<skill_dir>/scripts/check_traceability.py --strict` without creating duplicate ID errors against source BRDs.

---

# `<Release / Project Name>` — Migration, UAT & Release Readiness Pack
- **Release Version / Target Cut-Over:** `v1.0 — YYYY-MM-DD HH:MM UTC`
- **Baseline Specs Covered:** `<links to docs/ba/*-brd.md, *-stories.md>`

## 1. Data Profiling & Migration Cut-Over Specification *(Omit if pure greenfield)*
- **Pre-Migration Data Profiling Findings:** Duplicate keys, orphan FKs, null mandatory fields, legacy anomalies + cleanup owners & SLAs.
- **Cut-Over Pattern:** `Big-Bang Freeze Window` *(exact UTC window)* **OR** `Zero-Downtime Delta Sync / Dual-Write` *(backfill → CDC catch-up → shadow check → traffic cut-over)*.

| Legacy Table.Column | Cleansing / Deduplication / Null Rule | Transformation Formula | Target Table.Column | Reconciliation Key |
| :--- | :--- | :--- | :--- | :--- |

- **Mandatory Dry-Run Gate:** `100%` row count match, `0.00` financial control-total variance, `>= 20` edge-case spot checks.
- **Rollback Trigger & Point of No Return:** `<exact variance/time trigger + cutoff timestamp>`.

## 2. UAT Execution Pack & Defect Triage
- **Entry Criteria:** `100%` QA pass, `0` open S1/S2, anonymized prod-like UAT data, RBAC test accounts ready.
- **Exit Criteria:** `100%` Must-Have scenarios passed, `0` open S1/S2, signed mitigation for any deferred S3, Sponsor Sign-Off.

| UAT-ID | Traces To (`FR/BR/US/AC`) | Business Role | End-to-End Business Scenario | Expected Outcome (Pass/Fail) | Status |
| :--- | :--- | :--- | :--- | :--- | :---: |

| Severity | Definition | Resolution SLA | Release Gate |
| :---: | :--- | :--- | :--- |
| **S1 — Blocker** | Financial loss, data corruption, security bypass, or unusable core flow | `< 4h` | **Blocks Go-Live** |
| **S2 — Critical** | Major business rule broken; unsustainable workaround | `< 24h` | **Blocks Go-Live** |
| **S3 — Major** | Non-critical defect with documented workaround | Next patch | Conditional Go |
| **S4 — Minor** | Cosmetic / copy polish | Backlog | Non-blocking |

## 3. Requirements Traceability Matrix (RTM)
| Objective (`OBJ`) | Functional Req (`FR`) | Business Rules (`BR`) | User Story (`US`) | Acceptance Criteria (`AC`) | UAT Case (`UAT`) | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |

## 4. Go / No-Go Release Readiness & OCM Plan
- **Technical Readiness:** `[ ]` Dry-run `0` variance · `[ ]` Rollback tested · `[ ]` Alerts & Circuit Breakers live · `[ ]` Telemetry events firing.
- **Business & OCM Readiness:** `[ ]` UAT signed · `[ ]` Legal/Compliance archived · `[ ]` Day-1 SOPs & role training complete · `[ ]` External notice sent · `[ ]` Hypercare war-room (`Day 1–14`) staffed.

## 5. Post-Launch Benefit Realization (30 / 60 / 90 Days) & Living Docs Sign-Off
| Objective (`OBJ`) | Telemetry Event / Metric | Baseline | Target | Day-30 Check | Day-60 Check | Day-90 Audit Owner | Corrective Trigger |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |

- **UAT & Go-Live Sign-Off:** Sponsor `[ ]` · Finance/Risk `[ ]` · Engineering Lead `[ ]` · Ops Lead `[ ]`
- **Living Docs Revision History:** Record baseline spec version bump (`v1.0 → v1.1`) and approved CR references.
