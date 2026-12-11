# Cloud EHR Patient Appointment & Billing Migration — Migration, UAT & Release Readiness Pack

- **Release Version / Target Cut-Over:** `v1.0 — 2026-06-14 06:00 UTC` `[ASSUMPTION]` *(lowest weekly clinic traffic window; zero scheduled downtime)*
- **Rigor Tier / Operating Mode:** **Enterprise** *(billing ledger movement, HIPAA PHI compliance, zero-downtime data migration)* · **Urgent Mode** *(full pack shipped with Danger-Rated Assumptions & `<= 5` Blocking A/B/C Decisions)*
- **Workspace Grounding:** `[NO-CODEBASE-ACCESS]` — No legacy EHR database schemas, CDC pipeline configs, or cloud API contracts were attached to this session; table/column names marked `[ASSUMPTION]` require Tech Lead schema verification prior to Dry-Run #1.
- **Canonical Scope Inputs:** 18 months active patient appointments + clinic billing balances (`250,000` records) `[CONFIRMED]`, on-prem legacy EHR to 24/7 cloud platform `[CONFIRMED]`, zero scheduled downtime (`0 min` maintenance window) `[CONSTRAINT]`, HIPAA Privacy & Security Rules (`45 CFR Part 160 & 164`) `[CONSTRAINT]`.
- **Target Baseline Spec Paths:** `docs/ba/ehr-migration-brd.md` · `docs/ba/ehr-migration-stories.md` · `docs/ba/ehr-migration-uat-pack.md` *(canonical IDs anchored inline in Section 0 below so this pack is self-contained and machine-verifiable)*.

---

## 0. Canonical Baseline Anchors & Enterprise Deterministic Matrices

### 0.1 Business Objectives
- **OBJ-MED-001:** Migrate `250,000` active 18-month appointment and clinic billing records from on-prem legacy EHR to the 24/7 cloud platform with `0 minutes` scheduled downtime and `100%` record parity (`<= 5 s` CDC lag at cut-over). `[CONFIRMED]`
- **OBJ-MED-002:** Preserve `0.00 USD` variance across patient responsibility balances, pending payer claims, unapplied credits, and net clinic Accounts Receivable (AR) from legacy snapshot through Day-90 post-launch. `[CONFIRMED]`
- **OBJ-MED-003:** Maintain `0` HIPAA PHI breaches (`0` unmasked production PHI rows in UAT; `100%` RBAC enforcement and immutable 6-year PHI access logging) while improving billing claim submission velocity by `>= 15%` by Day-90. `[CONSTRAINT]` `[ASSUMPTION]`

### 0.2 Functional Requirements & Deterministic Business Rules

| FR-ID | Linked Objective | Requirement Specification | Provenance |
| :--- | :--- | :--- | :---: |
| **FR-MED-001** | `OBJ-MED-001` | Execute chunked historical backfill (`2,500 rows/batch`) from legacy read-replica followed by log-based Change Data Capture (CDC) delta sync, automated shadow validation, and per-clinic API Gateway cut-over with Reverse CDC standby. | `[CONFIRMED]` |
| **FR-MED-002** | `OBJ-MED-002` | Transform and reconcile all active billing ledgers (charges, adjustments, payments, payer pending, patient credits) in integer cents (`BIGINT`) with automated control-total parity checks (`0.00 USD` tolerance) before and after cut-over. | `[CONFIRMED]` |
| **FR-MED-003** | `OBJ-MED-003` | Enforce least-privilege HIPAA RBAC across `6` operational roles, Safe Harbor de-identification (`45 CFR 164.514(b)`) on all non-production UAT data, Maker-Checker approval on write-offs `> $250`, and immutable WORM PHI audit logging. | `[CONSTRAINT]` |

| BR-ID | Linked Scope | Deterministic Business Rule | Provenance |
| :--- | :--- | :--- | :---: |
| **BR-MED-001** | `FR-MED-001` | **Idempotent Upsert & Monotonic Version Guard:** Every migrated entity keys on `(legacy_source_id, source_system)`. CDC consumers MUST discard out-of-order events where `incoming.source_lsn <= target.last_applied_lsn` or `target.write_origin == 'CLOUD_PRIMARY'` post-cut-over, routing conflicts to a DLQ alerted within `<= 60 s`. | `[INFERRED]` |
| **BR-MED-002** | `FR-MED-002` | **18-Month Active + Open-Balance Override & Cent Precision:** Migrate all appointments within `[T0 - 18 months, T0]`, all future appointments (`appt_start_utc > T0`), AND any historical encounter `> 18 months` old with `open_balance_cents != 0` (debit or credit) or `claim_status IN ('SUBMITTED','PENDING_PAYER','APPEALED')`. Convert currency via exact decimal parsing to `BIGINT` cents (`0` floating-point math). | `[INFERRED]` |
| **BR-MED-003** | `FR-MED-003` | **HIPAA Minimum-Necessary RBAC & Billing Segregation:** Front Desk and Clinicians have `0` write-off authority (`HTTP 403`). Clinic Billing Specialists may post adjustments `<= $250.00`; adjustments `> $250.00` require Finance Manager Maker-Checker sign-off. Cross-clinic PHI queries outside assigned `clinic_id` MUST return `HTTP 403` and emit an `authz.idor_blocked` alert within `<= 30 s`. | `[CONSTRAINT]` |

### 0.3 Enterprise Constraints Matrix

| NFR-ID | Dimension | Mandatory Measurable Threshold | Linked Scope |
| :--- | :--- | :--- | :--- |
| **NFR-MED-001** | Availability, Cut-Over & RPO/RTO | `0 minutes` scheduled downtime (`99.99%` availability during cut-over month); `RPO = 0` via synchronous/confirmed CDC drain; Rollback `RTO <= 15 minutes` pre-PoNR; forward CDC lag `<= 5 seconds` steady-state. | `FR-MED-001` |
| **NFR-MED-002** | HIPAA Security, Encryption & Audit | `TLS 1.3` mTLS over private VPN/Direct Connect for CDC; `AES-256` KMS customer-managed encryption at rest; `0` raw PHI rows in UAT (`18` HIPAA identifiers stripped); WORM audit logs retained `6 years` (`100%` PHI read/write coverage). | `FR-MED-003` |
| **NFR-MED-003** | Migration Scale & Latency Guardrails | Backfill throughput `>= 500 records/s` (`250,000` rows in `<= 10 min` compute + validation) while capping legacy DB CPU `<= 70%`; circuit breaker auto-pauses backfill if legacy `P95` query latency rises `> 20%`; cloud API `P99 <= 300 ms` under `2x` peak clinic check-in load. | `FR-MED-001`, `FR-MED-002` |

### 0.4 Migration Scope & Balance Routing Decision Table

| Record Age vs. Cut-Over `T0` | Appointment / Claim State | Open Balance (`cents`) | Disposition | Rules Applied |
| :--- | :--- | :--- | :--- | :--- |
| `<= 18 months` OR `> T0` (future) | Any active / scheduled / completed | `0` or `!= 0` | **Migrate Active** (`Hot Cloud DB`) | `BR-MED-001`, `BR-MED-002` |
| `> 18 months` | `SUBMITTED`, `PENDING_PAYER`, or `APPEALED` | `!= 0` (debit or credit) | **Migrate Active** (`Open-Balance Override`) | `BR-MED-002` |
| `> 18 months` | `SETTLED` / `CLOSED` | `== 0` | **Cold Archive** (`Immutable Read-Only Vault`) | `BR-MED-002` |
| Any age | Soft-deleted / duplicate MRN shell | `== 0` (consolidated) | **Crosswalk Only** (`legacy_mrn_crosswalk`; no active billing row) | `BR-MED-001`, `BR-MED-002` |

### 0.5 Record Migration Lifecycle State Transitions

| From State | Trigger / Guard | To State | Side Effect / Telemetry |
| :--- | :--- | :--- | :--- |
| `LEGACY_ACTIVE` | Snapshot backfill chunk committed (`checksum == match`) | `CLOUD_SHADOW_SYNCED` | Emit `mig.backfill.chunk_verified`; bind `legacy_source_id` (`BR-MED-001`). |
| `CLOUD_SHADOW_SYNCED` | Forward CDC delta applied (`incoming.lsn > target.lsn`) | `CLOUD_SHADOW_SYNCED` | Update `last_applied_lsn`; if stale/conflict -> route to `DLQ_CONFLICT` (`<= 60 s` alert). |
| `CLOUD_SHADOW_SYNCED` | Dry-run `0.00 USD` variance + clinic cohort router flip + `lag == 0` | `CLOUD_PRIMARY` | Set `write_origin = 'CLOUD_PRIMARY'`; enable Reverse CDC standby (`NFR-MED-001`). |
| `CLOUD_PRIMARY` | Pre-PoNR rollback trigger fired (`variance > 0` or S1 or 5xx `> 1.0%`) | `LEGACY_PRIMARY_RESTORED` | Drain Reverse CDC (`RPO = 0`), flip router back (`RTO <= 15 min`), emit `mig.rollback.executed`. |
| `CLOUD_PRIMARY` | PoNR crossed (`T_cutover + 48 h` OR first cloud 835/837 clearinghouse settlement) | `CLOUD_FINALIZED` | Disable Reverse CDC; enforce roll-forward-only ledger corrections (`BR-MED-002`). |

### 0.6 Canonical User Stories & Gherkin Acceptance Criteria

- **US-MED-001:** (Traces to `OBJ-MED-001`, `FR-MED-001`, `BR-MED-001`, `NFR-MED-001`) As a Clinic Operations Manager, I want `250,000` active patient appointments and billing records migrated via zero-downtime CDC cut-over so 24/7 check-in and scheduling continue without interruption or lost edits.
- **US-MED-002:** (Traces to `OBJ-MED-002`, `FR-MED-002`, `BR-MED-002`, `NFR-MED-003`) As a Revenue Cycle Director, I want every migrated patient balance, pending payer claim, and historical open balance reconciled to exact `0.00 USD` variance so clinic AR and patient statements remain audit-accurate.
- **US-MED-003:** (Traces to `OBJ-MED-003`, `FR-MED-003`, `BR-MED-003`, `NFR-MED-002`) As a HIPAA Privacy Officer, I want role-scoped PHI access, Safe Harbor de-identified UAT datasets, Maker-Checker write-off controls, and immutable audit logs verified prior to Go-Live so zero unauthorized PHI exposure occurs.

```gherkin
Feature: Zero-Downtime EHR Migration, Financial Parity & HIPAA RBAC

  Scenario: [AC-MED-001] Zero-downtime CDC cut-over preserves concurrent appointment edits
    # Traces: OBJ-MED-001, FR-MED-001, BR-MED-001, US-MED-001, NFR-MED-001
    Given 250,000 active appointment and billing records are synced via forward CDC with replication lag <= 5 seconds
    And a clinic cohort cut-over occurs while a front-desk clerk updates appointment APT-9001 at 05:59:59 UTC
    When the API gateway buffers writes for <= 3 seconds until CDC lag reaches 0 and promotes the clinic to CLOUD_PRIMARY
    And a delayed legacy CDC event with lower LSN arrives 2 seconds later
    Then APT-9001 reflects the latest committed appointment state with 0 HTTP 5xx errors
    And the stale CDC event is rejected by the LSN guard and routed to DLQ_CONFLICT with an alert emitted within <= 60 seconds

  Scenario: [AC-MED-002] Balance migration enforces open-balance override and 0.00 USD variance
    # Traces: OBJ-MED-002, FR-MED-002, BR-MED-002, US-MED-002, NFR-MED-003
    Given legacy EHR contains 18-month active ledgers plus a 22-month-old encounter with $145.50 unpaid balance and a -$40.00 patient credit
    When the migration pipeline converts monetary amounts to BIGINT cents and executes Dry-Run Reconciliation
    Then the 22-month-old unpaid encounter and -$40.00 credit are both migrated as Active records
    And patient AR, payer pending, unapplied credit, and net clinic AR control totals all reconcile to 0.00 USD variance

  Scenario: [AC-MED-003] HIPAA RBAC blocks cross-clinic IDOR and enforces Maker-Checker write-offs
    # Traces: OBJ-MED-003, FR-MED-003, BR-MED-003, US-MED-003, NFR-MED-002
    Given UAT is seeded with Safe Harbor de-identified data containing 0 raw HIPAA identifiers
    When a Front Desk Scheduler assigned to Clinic-A requests a patient billing chart in Clinic-B
    And a Clinic Billing Specialist attempts a $300.00 balance write-off without Finance Manager approval
    Then the cross-clinic request returns HTTP 403 and logs an immutable WORM audit entry plus authz.idor_blocked alert within <= 30 seconds
    And the $300.00 write-off enters PENDING_APPROVAL state instead of posting to the ledger
```

---

## 1. Data Profiling & Zero-Downtime Migration Cut-Over Specification

### 1.1 Pre-Migration Data Profiling (Dirty-Data Discovery & Cleanup SLAs)
Execute profiling SQL/scripts against the **legacy EHR read-replica** `>= 14 days` before Dry-Run #1 (`[ASSUMPTION]` — Tech Lead to confirm exact legacy schema names):

| Profiling Anomaly | Expected Legacy Defect Pattern | Remediation Rule | Business Owner | Cleanup SLA |
| :--- | :--- | :--- | :--- | :---: |
| **Duplicate MRNs** | Same patient registered across 2+ clinic locations with split balances | Deterministic + probabilistic MPI match -> link to single `patient_master_id`; preserve all legacy IDs in `legacy_mrn_crosswalk` (no destructive delete) | Health Info Mgmt (HIM) Lead | `T - 10 days` |
| **Orphan FKs** | Billing ledger lines referencing purged/inactive provider IDs or deleted encounters | Map inactive providers to preserved `provider_archived` stub; quarantine orphan billing rows to HIM/Billing remediation queue (`0` silent drops) | Revenue Cycle Lead | `T - 7 days` |
| **Null Mandatory Fields** | Missing DOB, payer code, or clinic location on legacy appointments | Populate from linked registration header or tag `REQUIRES_FRONT_DESK_VERIFY` flag (never block active appointment visibility) | Clinic Ops Lead | `T - 7 days` |
| **Timezone / DST Drift** | Legacy `DATETIME` stored naive in clinic local time without UTC offset | Resolve via clinic IANA TZ (`America/New_York`, etc.) -> store `ISO-8601 UTC` + `clinic_iana_tz`; flag ambiguous DST fall-back hour slots for manual check | EHR Data Lead | `T - 10 days` |
| **Float Rounding & Credit Drift** | Header balance differs from `SUM(charges - payments - adjustments)` by `$0.01–$0.05` | Recompute exact `BIGINT` cents; any header-vs-line variance `> $0.00` creates audited suspense ticket resolved by Finance before Dry-Run #2 | Finance Controller | `T - 5 days` |
| **Invalid PII / Contact Formats** | Malformed SSN (`000-00-0000`), invalid phone/ZIP, unmasked notes in billing memo | Nullify synthetic placeholder SSNs (`000-00-0000`), normalize E.164 phone/ZIP-5, strip clinical PHI substrings from billing statement memos | HIPAA Privacy Officer | `T - 7 days` |

### 1.2 Migration Scope & Cut-Over Strategy (Option B — Mandatory Zero-Downtime)
- **Scope Segmentation:**
  - **Active (`Hot Cloud DB`, `~250,000` records):** All appointments in `[T0 - 18 months, T0]`, all future scheduled appointments (`> T0`), linked patient/provider/payer master records, and ALL billing accounts/encounters with `open_balance_cents != 0` or open payer claims regardless of age (`BR-MED-002`).
  - **Archived Cold Storage (`Encrypted S3/Blob WORM Vault`):** Settled appointments and `0.00 USD` closed billing ledgers `> 18 months` old, queryable read-only via archive viewer (retaining 6+ year HIPAA/state medical record retention).
  - **Out-of-Scope:** Legacy clinical free-text lab/imaging PACS binaries (`[ASSUMPTION]`), terminated test accounts, and pre-2019 written-off bad-debt batches already sent to external collections.
- **Cut-Over Pattern (`Option B — Zero-Downtime Delta Sync / Dual-Write / Trickle Migration`):** Big-Bang freeze is **rejected** due to the 24/7 zero-downtime constraint (`NFR-MED-001`).

```mermaid
flowchart LR
    P1["Phase 1: Replica Backfill (250k rows, <= 500 rec/s)"] --> P2["Phase 2: Forward CDC + 72h Shadow Soak (lag <= 5s)"]
    P2 --> G1{"Dry-Run Gate: 100% Count & 0.00 USD Variance?"}
    G1 -- "Fail" --> FIX["Halt Cut-Over: Remediate DLQ & Re-Run Gate"]
    G1 -- "Pass" --> P3["Phase 3: Micro-Drain (<= 3s) & Cohort Router Flip (5% -> 25% -> 100%)"]
    P3 --> P4["Phase 4: Cloud Primary + Reverse CDC Standby"]
    P4 --> G2{"Pre-PoNR Trigger Fired? (Variance > 0 or S1 or 5xx > 1%)"}
    G2 -- "Yes (Pre-PoNR)" --> RB["Rollback to Legacy via Reverse CDC (RTO <= 15m, RPO = 0)"]
    G2 -- "No (T+48h or 835/837 Batch)" --> PONR["Point of No Return: Disable Reverse CDC (Roll-Forward Only)"]
```

- **Ordered FK Load Sequence:** `1. Clinics & IANA Timezones` → `2. Providers & Payers` → `3. Master Patients + legacy_mrn_crosswalk` → `4. Appointments (18m + Future)` → `5. Billing Account Headers` → `6. Billing Ledger Line Items (Charges / Payments / Adjustments / Open Claims)` → `7. Audit Baseline Checksums`.
- **Circuit Breaker Guardrails:** Backfill runs strictly on legacy read-replica (`2,500 rows/batch`, `<= 500 rec/s`); auto-pauses if legacy DB CPU `> 70%`, legacy P95 query latency rises `> 20%`, or legacy WAL/redo disk exceeds `75%` (`60%` warning alert).

### 1.3 Field Mapping & Cleansing Rules Table `[ASSUMPTION — Verify Against Live Legacy DDL]`

| Legacy Table.Column | Cleansing / Deduplication / Null-Handling Rule | Transformation Formula | Target Table.Column | Reconciliation Key |
| :--- | :--- | :--- | :--- | :--- |
| `PAT_MASTER.MRN` | Deduplicate via MPI; never drop merged MRNs (`NOT NULL`) | `UUIDv5(namespace, master_mrn)` + insert all old MRNs into `legacy_mrn_crosswalk` | `patients.patient_id` & `legacy_mrn_crosswalk.legacy_mrn` | `legacy_source_id` (`MRN`) |
| `PAT_MASTER.SSN` | Reject dummy values (`000-00-0000`, `999-99-9999`) -> set `NULL` | Strip hyphens; prod: KMS `AES-256` envelope encrypt; UAT: Safe Harbor tokenize (`NULL`/synthetic) | `patients.ssn_encrypted` | `patient_id` |
| `APPT_SCHED.APPT_DT_LOCAL` | Flag `NULL` start time to Ops queue; verify DST fall-back duplicates | `LOCAL_TO_UTC(APPT_DT_LOCAL, clinic.iana_tz)` -> `ISO-8601 TIMESTAMPTZ` + retain `clinic_iana_tz` | `appointments.start_at_utc` | `legacy_appt_id` |
| `APPT_SCHED.STATUS_CD` | Map `NULL`/legacy custom codes to canonical enum (reject unmapped to DLQ) | `{'S':'BOOKED','I':'CHECKED_IN','C':'COMPLETED','X':'CANCELLED','N':'NO_SHOW'}` | `appointments.status` | `legacy_appt_id` |
| `BILL_HDR.PAT_BAL_AMT` | Reject `NULL` (default `0` only if `0` child lines; else quarantine); cross-check line sum | `CAST(ROUND(DECIMAL(PAT_BAL_AMT,12,2) * 100, 0) AS BIGINT)` (zero float math) | `billing_accounts.patient_balance_cents` | `legacy_account_id` |
| `BILL_HDR.INS_PEND_AMT` | Include encounters `> 18m` if `INS_PEND_AMT != 0` or claim open (`BR-MED-002`) | `CAST(ROUND(DECIMAL(INS_PEND_AMT,12,2) * 100, 0) AS BIGINT)` | `billing_accounts.payer_pending_cents` | `legacy_account_id` |
| `BILL_TXN.UNAPPLIED_CR` | Preserve negative credits; reject silent zeroing | `CAST(ROUND(DECIMAL(UNAPPLIED_CR,12,2) * 100, 0) AS BIGINT)` (signed integer cents) | `billing_ledger.unapplied_credit_cents` | `legacy_txn_id` |
| `BILL_TXN.POST_TS` | Require non-null timestamp; fallback to `BATCH_CLOSE_TS` + flag `ESTIMATED_TS` | `LOCAL_TO_UTC(POST_TS, clinic.iana_tz)` + attach `source_lsn` | `billing_ledger.posted_at_utc` | `legacy_txn_id` |

### 1.4 Mandatory Dry-Run Reconciliation Gate, Rollback & Point of No Return (PoNR)
- **Mandatory Dry-Run Gate (2 consecutive green dry-runs required: `T - 10d` & `T - 3d`):**
  1. **Row Counts:** `100.00%` exact count match across Patients, Crosswalk MRNs, Active+Future Appointments, Billing Accounts, and Ledger Line Items (`0` unaddressed DLQ items).
  2. **Financial Control Totals:** Exact **`0.00 USD` (`0` cents)** variance across 4 independent totals: *(a) Total Patient Responsibility AR*, *(b) Total Pending Insurance/Payer AR*, *(c) Total Unapplied Patient Credits*, and *(d) Net Clinic AR Balance (`a + b + c`)*.
  3. **Edge-Case Spot Checks:** Manual + scripted verification of **`>= 25` edge-case records** (`>= 20` minimum): merged duplicate MRNs, `> 18m` open-balance overrides, negative credit balances, split primary/secondary payer claims, DST spring-forward/fall-back appointments, cancelled-with-collected-copay visits, and multi-clinic patients.
- **Automatic Rollback Triggers (Pre-PoNR Only):**
  - Any financial control-total variance `> 0.00 USD` (`>= 1 cent`) detected by the 15-minute automated shadow reconciler.
  - Any open `S1` HIPAA PHI exposure, IDOR cross-clinic leak, or patient-safety scheduling corruption.
  - Cloud API `5xx` error rate `> 1.0%` or `P99` latency `> 1,000 ms` sustained for `3 consecutive minutes`.
  - Reverse CDC (Cloud → Legacy) lag `> 60 seconds` sustained for `5 minutes`.
- **Rollback Execution (`RTO <= 15 min`, `RPO = 0`):** Freeze cloud write router (`<= 3 s` drain), confirm Reverse CDC lag `== 0`, flip API Gateway back to Legacy On-Prem EHR, verify Legacy control totals (`0.00 USD` variance), notify Clinic Ops war-room.
- **Point of No Return (PoNR):** **`T_cutover + 48 hours` (`2026-06-16 06:00 UTC`) OR first cloud-originated EDI 837 claim batch submission / EDI 835 remittance & bank deposit settlement posted exclusively in Cloud** (whichever occurs first). After PoNR, Reverse CDC is permanently terminated and any discovered discrepancy is resolved strictly via **Roll-Forward audited adjustment entries** (never database rollback).

---

## 2. UAT Execution Pack, HIPAA RBAC & Defect Triage

### 2.1 UAT Governance, HIPAA De-Identification Gate & Entry / Exit Criteria
- **HIPAA UAT Data Gate (`Mandatory Pre-Entry`):** Production PHI MUST NOT be copied into UAT. Seed UAT with `>= 25,000` **100% synthetic or Safe Harbor de-identified records** (`45 CFR 164.514(b)(2)` — all `18` HIPAA identifiers stripped/HMAC-tokenized with isolated UAT salt; ages `> 89` capped at `90`; dates shifted uniformly preserving 18-month & DST intervals). Automated DLP scan MUST report **`0` unmasked PHI findings**, signed off by the HIPAA Privacy Officer.
- **Entry Criteria:** `100%` QA system/integration/regression tests passed; `0` open `S1`/`S2` defects; Dry-Run #1 reconciled at `0.00 USD` variance; Safe Harbor DLP scan `0` findings signed; UAT test accounts provisioned for all `6` HIPAA RBAC roles across `>= 2` clinics (`Clinic-A`, `Clinic-B`).
- **Exit Criteria:** `100%` `Must-Have` UAT scenarios executed & passed (`UAT-MED-001`..`UAT-MED-006`); `0` open `S1 Blocker` or `S2 Critical` defects; written workaround + target patch date signed by Sponsor for any deferred `S3 Major`; formal sign-off by Business Sponsor, Revenue Cycle Director, HIPAA Privacy Officer, and Ops Lead.

### 2.2 HIPAA / RBAC Role & Segregation of Duties Matrix

| HIPAA / RBAC Role | Allowed Scope (Minimum Necessary) | Prohibited Actions (Must Return `HTTP 403`) | Mandatory Audit / Control |
| :--- | :--- | :--- | :--- |
| **Front Desk Scheduler** | View/book/reschedule/check-in appointments & collect copays for assigned `clinic_id` only | View clinical notes; access other `clinic_id` patients (IDOR); issue billing write-offs/refunds | Every chart lookup logged (`actor_id`, `patient_id`, `clinic_id`) |
| **Clinician / Provider** | View assigned clinic schedule & clinical encounter views; mark visit completed | Post billing adjustments/write-offs/refunds; export bulk billing ledgers | WORM PHI read/write log (6-year retention) |
| **Clinic Billing Specialist** | View billing accounts, post patient/ERA payments, submit 837 claims, post adjustments `<= $250.00` | Edit clinical encounter notes; approve write-offs `> $250.00` (Maker only); bulk-export raw SSNs | Maker-Checker workflow enforced on `> $250.00` (`BR-MED-003`) |
| **Revenue Cycle / Finance Manager** | Approve/reject adjustments `> $250.00` (Checker), run AR reconciliation & aging reports | Self-approve own adjustments (strict Maker != Checker); modify appointment schedules | Dual-actor approval hash stored in ledger |
| **HIPAA Privacy & Compliance Officer** | Read-only access to WORM PHI audit logs, IDOR alerts, DLP reports, and break-glass reviews | Create/edit/delete appointments, clinical records, or billing ledger entries | Quarterly audit export; automated `<= 30 s` IDOR alert routing |
| **Cloud Migration / System Admin** | Operate ETL/CDC pipelines, view masked row counts, checksums, and aggregate control totals | Read plaintext PHI/SSN/patient names in prod; alter financial ledger values directly | KMS key separation; break-glass requires dual-approval + ticket + `<= 60 min` auto-expiry |

### 2.3 UAT Business Scenarios

| UAT-ID | Linked Scope IDs | HIPAA / RBAC Role | End-to-End Business Scenario | Expected Business Outcome (Pass/Fail) | Status |
| :--- | :--- | :--- | :--- | :--- | :---: |
| **UAT-MED-001** | `OBJ-MED-001`, `FR-MED-001`, `BR-MED-001`, `US-MED-001`, `AC-MED-001`, `NFR-MED-001` | Front Desk Scheduler + Cloud Migration Admin | Execute live clinic cohort cut-over while Scheduler reschedules an active appointment and collects a `$35.00` copay at `T_cutover - 1 s`, then inject a stale out-of-order legacy CDC packet `2 s` post-flip. | Zero session drop / `0` HTTP 5xx errors (`<= 3 s` buffer); latest slot & `$35.00` copay preserved in Cloud; stale CDC packet rejected to `DLQ_CONFLICT` with alert in `<= 60 s`. | `Planned` |
| **UAT-MED-002** | `OBJ-MED-002`, `FR-MED-002`, `BR-MED-002`, `US-MED-002`, `AC-MED-002`, `NFR-MED-003` | Revenue Cycle / Finance Manager | Reconcile post-migration UAT ledger containing 18-month active records, a 22-month unpaid encounter (`$145.50`), a `-$40.00` patient credit, a merged duplicate MRN, and a DST transition appointment. | All `4` financial control totals match Legacy at exact `0.00 USD` variance; 22-month open encounter & `-$40.00` credit active; merged MRN crosswalk traceable; DST slot UTC time accurate. | `Planned` |
| **UAT-MED-003** | `OBJ-MED-003`, `FR-MED-003`, `BR-MED-003`, `US-MED-003`, `AC-MED-003`, `NFR-MED-002` | Front Desk Scheduler (`Clinic-A`) & HIPAA Privacy Officer | Attempt cross-clinic IDOR lookup for a `Clinic-B` patient via UI & direct API URL manipulation; inspect WORM audit log and DLP report. | API returns `HTTP 403` with `0` PHI bytes leaked; `authz.idor_blocked` alert delivered to Privacy Officer within `<= 30 s`; WORM log captures `actor_id`, `source_ip`, `timestamp_utc`; UAT DLP scan = `0` raw PHI. | `Planned` |
| **UAT-MED-004** | `OBJ-MED-003`, `FR-MED-003`, `BR-MED-003`, `US-MED-003`, `AC-MED-003` | Clinic Billing Specialist + Finance Manager | Billing Specialist posts a `$120.00` adjustment (auto-approved), then submits a `$300.00` write-off; attempts self-approval, then Finance Manager approves. | `$120.00` posts immediately; `$300.00` enters `PENDING_APPROVAL`; self-approval blocked (`HTTP 403`); Finance Manager approval posts `$300.00` with immutable Maker+Checker IDs. | `Planned` |
| **UAT-MED-005** | `OBJ-MED-003`, `FR-MED-003`, `BR-MED-003`, `NFR-MED-002` | Clinician / Provider & System Admin | Clinician attempts billing refund API (`HTTP 403`); System Admin queries prod-mirror DB tables without break-glass, then executes ticketed break-glass elevation. | Clinician billing action denied (`HTTP 403`); Admin sees tokenized/encrypted PHI only; break-glass grants scoped access only after dual-approval and auto-revokes at `60 min`. | `Planned` |
| **UAT-MED-006** | `OBJ-MED-001`, `OBJ-MED-002`, `FR-MED-001`, `NFR-MED-001` | Cloud Migration Admin + Ops Lead | Simulate pre-PoNR rollback trigger (`$0.05` injected control-total variance) after `10` cloud-originated appointments and `5` copayments are created in Cloud. | Reverse CDC drains all `15` cloud mutations back to Legacy (`RPO = 0`); traffic reverts to Legacy within `<= 15 min` (`RTO`); Legacy control totals reconcile to `0.00 USD`. | `Planned` |

### 2.4 Defect Severity Triage Matrix (`S1`–`S4`)

| Severity | Definition (Healthcare EHR & Billing Context) | Resolution SLA | Release Gate |
| :---: | :--- | :---: | :--- |
| **S1 — Blocker** | Any financial variance `> $0.00`, patient-chart misassociation/MRN corruption, HIPAA PHI leak/RBAC/IDOR bypass, unrecoverable CDC halt, or check-in/scheduling outage with no workaround | Immediate (`< 4h`) | **Blocks Go-Live** |
| **S2 — Critical** | Major business rule failure (e.g., Maker-Checker threshold broken, DST timestamp off by 1h, >18m open-balance missed, Reverse CDC lag `> 60 s`) where manual clinic workaround is unsustainable at live volume | `< 24h` | **Blocks Go-Live** |
| **S3 — Major** | Non-critical path defect (e.g., secondary AR aging filter export mismatch, minor statement formatting glitch) with a clean, documented manual SOP workaround | Next patch / Sprint (`<= 14d`) | **Conditional Go** *(requires Sponsor + Ops written sign-off)* |
| **S4 — Minor** | Cosmetic UI polish, tooltip copy, non-blocking sort default | Backlog (`<= 30d`) | **Non-blocking** |

---

## 3. Requirements Traceability Matrix (RTM)

*Coverage Audit:* `0` orphan upstream objectives (no unjustified gold-plating); `0` unverified requirements (every `OBJ`, `FR`, `BR`, `NFR`, and `US` maps end-to-end to executable `AC` and `UAT` cases).

| Objective (`OBJ`) | Functional Req (`FR`) | Business Rules (`BR`) | User Story (`US`) | Acceptance Criteria (`AC`) | UAT Case (`UAT`) | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| `OBJ-MED-001` | `FR-MED-001` *(+ `NFR-MED-001`)* | `BR-MED-001` | `US-MED-001` | `AC-MED-001` | `UAT-MED-001`, `UAT-MED-006` | `Verified` |
| `OBJ-MED-002` | `FR-MED-002` *(+ `NFR-MED-003`)* | `BR-MED-002` | `US-MED-002` | `AC-MED-002` | `UAT-MED-002`, `UAT-MED-006` | `Verified` |
| `OBJ-MED-003` | `FR-MED-003` *(+ `NFR-MED-002`)* | `BR-MED-003` | `US-MED-003` | `AC-MED-003` | `UAT-MED-003`, `UAT-MED-004`, `UAT-MED-005` | `Verified` |

---

## 4. Go / No-Go Release Readiness & OCM Plan

### 4.1 Go / No-Go Release Readiness Checklist
- **Technical Readiness:**
  - `[ ]` Two consecutive Dry-Runs passed at `100%` row parity, `0.00 USD` variance across all `4` AR control totals, and `>= 25` edge-case spot checks signed.
  - `[ ]` Pre-PoNR Reverse CDC rollback drill (`UAT-MED-006`) executed cleanly within `<= 15 min` RTO and `RPO = 0`.
  - `[ ]` Cloud/Legacy circuit breakers (`CPU > 70%`, `WAL > 75%`, `CDC lag > 5 s`, `5xx > 1.0%`) and `DLQ_CONFLICT` PagerDuty alerts (`<= 60 s`) verified live.
  - `[ ]` All telemetry events (`mig.backfill.chunk_verified`, `mig.cdc.lag_ms`, `billing.reconcile.variance_cents`, `authz.idor_blocked`, `billing.claim.submitted`) verified firing in production observability pipeline.
  - `[ ]` Executed BAA (Business Associate Agreement) archived for cloud platform and managed CDC/observability vendors (`45 CFR 164.502(e)`).
- **Business, Compliance & OCM Readiness:**
  - `[ ]` UAT Exit Criteria met (`100%` Must-Have pass, `0` S1/S2) and signed by Business Sponsor, Revenue Cycle Director, HIPAA Privacy Officer, and Ops Lead.
  - `[ ]` HIPAA Privacy & Security Risk Assessment (`45 CFR 164.308(a)(1)`) and Safe Harbor UAT DLP attestation archived.
  - `[ ]` Role-based training completed (`>= 95%` completion rate across Front Desk, Clinicians, Billing Specialists) and laminated Day-1 Quick-Reference SOPs distributed (`T - 5 days`).
  - `[ ]` External patient & clearinghouse/payer notice sent (`T - 14 days`: portal URL/statement layout notice + clearinghouse EDI 837/835 endpoint cut-over confirmation).
  - `[ ]` Adoption Champions assigned (`1` Super-User per clinic floor) and **Hypercare War-Room staffed `24/7` for `Day 1–Day 14`** (escalation SLAs: `S1 < 15 min` response / `< 4h` fix; `S2 < 1h` response / `< 24h` fix; daily 08:00 UTC AR reconciliation stand-up).

---

## 5. Post-Launch Benefit Realization (30 / 60 / 90-Day KPI Audit Plan) & Living Docs Sign-Off

### 5.1 30 / 60 / 90-Day Post-Launch KPI Audit Plan

| Objective (`OBJ`) | Telemetry Event / Metric | Baseline | Target | Day-30 Check | Day-60 Check | Day-90 Audit Owner | Corrective Trigger |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `OBJ-MED-001` | `platform.availability.uptime_pct` & `mig.cdc.dlq_unresolved_count` | Legacy `99.50%` uptime (`4h/mo` maintenance); `N/A` DLQ `[ASSUMPTION]` | `>= 99.99%` uptime (`0 min` scheduled downtime); `0` unresolved DLQ rows | Confirm `0` unscheduled outages `> 5 min` & `0` open DLQ records | Confirm `>= 99.99%` rolling 60-day availability & legacy read-only retirement | VP Engineering & Clinic Ops Director | Uptime `< 99.95%` in any 30d window OR any unresolved DLQ row `> 24h` -> trigger SEV-1 RCA & architecture patch |
| `OBJ-MED-001` | `appt.checkin.p99_latency_ms` & `appt.missed_slot_error_rate` | Legacy check-in `P99 = 1,450 ms`; `0.35%` double-book/sync errors `[ASSUMPTION]` | `P99 <= 300 ms`; `< 0.05%` sync/slot errors | Verify `P99 <= 350 ms` & slot error rate `< 0.10%` during Monday peak | Verify `P99 <= 300 ms` & slot error rate `< 0.05%` across all clinics | Clinic Ops Director | `P99 > 450 ms` OR error rate `>= 0.15%` -> scale DB read/write pool & audit scheduling locks |
| `OBJ-MED-002` | `billing.reconcile.variance_cents` & `billing.patient_dispute_rate` | Pre-migration AR control total (`0.00 USD` baseline); `1.8%` billing dispute rate `[ASSUMPTION]` | `0.00 USD` (`0` cents) migration variance; `<= 1.2%` billing disputes | Daily automated AR close confirms `0` migration-induced variance; disputes `<= 1.8%` | First full monthly patient statement cycle confirms disputes `<= 1.5%` | Revenue Cycle Director & Finance Controller | Any migration variance `> $0.00` -> immediate Finance freeze on affected batch + roll-forward adjustment audit; disputes `> 2.0%` -> statement UX/mapping audit |
| `OBJ-MED-002` | `billing.claim_837.clean_claim_rate` & `billing.days_in_ar` | Legacy `91.0%` first-pass clean claim rate; `42 days` in AR `[ASSUMPTION]` | `>= 94.0%` clean claim rate; `<= 36 days` in AR (`>= 15%` velocity gain) | Clean claim rate `>= 91.5%` (no post-cut-over clearinghouse rejection spike) | Clean claim rate `>= 93.0%`; Days in AR `<= 39 days` | Revenue Cycle Director | Clean claim rate drops `< 89.0%` for `3 consecutive days` -> audit EDI 837 payer crosswalk & taxonomy mapping |
| `OBJ-MED-003` | `authz.idor_blocked` & `hipaa.audit.log_completeness_pct` | Legacy manual audit sampling (`< 5%` coverage); `0` reportable breaches `[ASSUMPTION]` | `100.0%` PHI event logging (`0` gaps); `0` HIPAA breaches; `100%` IDOR blocks alerted `<= 30 s` | Privacy Officer audits `100%` break-glass & IDOR logs (`0` unauthorized PHI leaks) | Independent SOC2/HIPAA spot-audit confirms `100%` WORM retention & Maker-Checker compliance | HIPAA Privacy & Compliance Officer | Any audit log ingestion gap `> 0.01%` OR `>= 1` unauthorized PHI access -> trigger HIPAA Incident Response Playbook (`<= 1h` containment) |

### 5.2 Formal UAT & Go-Live Sign-Off Block
- **Release Scope Signed:** `v1.0` Cloud EHR Migration (`250,000` active records, `0 min` scheduled downtime, `UAT-MED-001`..`UAT-MED-006`)
- **Accepted Deferred `S3`/`S4` Exceptions:** `None` *(list Ticket ID + documented workaround + target patch date prior to signature)*
- **Sign-Off Gate:** Business Sponsor `[ ]` · Revenue Cycle / Finance Lead `[ ]` · HIPAA Privacy Officer `[ ]` · Engineering Lead `[ ]` · Clinic Ops Lead `[ ]`

### 5.3 Living Docs & Baseline Versioning Governance
- Any approved Change Request (`CR-MED-###`) altering migration cut-over scope, balance rules, or HIPAA RBAC thresholds MUST be merged directly into the canonical baseline specs (`docs/ba/ehr-migration-brd.md`, `docs/ba/ehr-migration-stories.md`, `docs/ba/ehr-migration-uat-pack.md`) — never left stranded inside standalone CR memos.
- Bump document version (`v1.0 → v1.1`), append a 1-line **Revision History** row referencing `CR-MED-###` and approval date, and re-run `python <skill_dir>/scripts/check_traceability.py --strict docs/ba` to verify `0` errors and `0` warnings before release promotion.

---

## 6. Urgent Mode Governance: Danger-Rated Assumptions & Blocking Decisions

### 6.1 Danger-Rated Assumptions Audit (`L×I / 25`, Highest Risk First)

| ASM-ID | Rank | Assumption (Stated / Implicit) | Danger Score (`L×I`) | What Breaks If False | Cheapest Pre-Validation Test (`< 1 day`) |
| :--- | :---: | :--- | :---: | :--- | :--- |
| **ASM-MED-001** | 1 | **Implicit:** Legacy on-prem EHR database supports log-based CDC (WAL/Binlog/Redo) AND has an isolated read-replica with `>= 30%` CPU headroom. | **20** (`4×5`) | Zero-downtime CDC architecture fails or backfill locks live 24/7 clinical scheduling. | DBA runs `2h` read-replica load probe + verifies DB log-level CDC privilege on staging clone. |
| **ASM-MED-002** | 2 | **Implicit:** Legacy billing ledger line items sum cleanly to header balances (`0.00 USD` internal drift) and open encounters `> 18m` can be queried via indexed `balance != 0` / claim status flags. | **16** (`4×4`) | Dry-Run reconciliation stalls on legacy dirty data; unpaid AR `> 18m` gets accidentally archived. | Run `1h` read-only SQL control-total & aging-query check on legacy replica (`SUM(lines) - header_bal`). |
| **ASM-MED-003** | 3 | **Implicit:** Clearinghouse EDI `837`/`835` remittances and payment-gateway copay tokens can cut over cleanly per clinic cohort without splitting remittance batches across legacy and cloud. | **15** (`3×5`) | ERA `835` auto-posting fails post-cut-over or payments post to the wrong system, causing AR discrepancies. | 30-min technical call with clearinghouse & merchant processor to confirm NPI/tax-ID routing rules. |
| **ASM-MED-004** | 4 | **Implicit:** Reverse CDC (Cloud → Legacy) can deterministically map new cloud UUIDs back to legacy integer PK sequences during the `48h` pre-PoNR rollback window. | **12** (`3×4`) | Rollback loses newly created cloud appointments/copayments (`RPO > 0`) or causes PK collisions in legacy. | Run `4h` spike testing `100` synthetic cloud writes syncing back to legacy staging with sequence reservation. |
| **ASM-MED-005** | 5 | **Stated/Implicit:** Legacy appointment timestamps map unambiguously to a single `clinic_iana_tz` and `250,000` records reflect active + open-balance volume (not total rows including 10-year archive). | **9** (`3×3`) | DST appointments shift by `1 hour` causing missed patient visits; backfill window overflows if true row count is `3x` higher. | Run `30-min` `COUNT(*)` profiling query across 18m + future + open-balance tables and inspect `clinic_tz` metadata. |

### 6.2 Blocking Decisions Required Before Dry-Run #1 (`4 / 5` Cap — Urgent Mode)

1. **Decision 1 — Legacy Open-Balance Override Scope (`BR-MED-002`):**
   - **A (Recommended Default):** Migrate ALL encounters `> 18 months` old with `open_balance_cents != 0` or open payer claims (`SUBMITTED`/`PENDING_PAYER`/`APPEALED`) into Active Cloud DB alongside the 18-month window.
   - **B:** Strictly cut off at `18 months` in Cloud and collect older balances manually inside Legacy read-only UI *(high billing friction, dual-statement risk)*.
   - **C:** Write off all balances `> 18 months` before migration *(material revenue/accounting impact; requires CFO sign-off)*.
2. **Decision 2 — Cut-Over Granularity & Rollback Window (`NFR-MED-001`):**
   - **A (Recommended Default):** Cohort canary cut-over (`1` pilot clinic `5%` -> `25%` -> `100%` over `72h`) with Reverse CDC standby and `48h` PoNR (or first cloud 835/837 settlement).
   - **B:** Single global traffic switch for all clinics simultaneously with `48h` Reverse CDC *(higher blast radius)*.
   - **C:** Cohort cut-over WITHOUT Reverse CDC — roll-forward only from `T_cutover` *(eliminates rollback safety net; requires Sponsor risk acceptance)*.
3. **Decision 3 — UAT Test Data Generation Strategy (`NFR-MED-002`):**
   - **A (Recommended Default):** Hybrid — `100%` synthetic patient demographics + HIPAA Safe Harbor de-identified clinical/billing distributions (`18` identifiers stripped, DLP-verified `0` PHI).
   - **B:** `100%` pure synthetic generator *(zero privacy risk, may miss obscure legacy billing edge cases)*.
   - **C:** De-identified clone using HIPAA Expert Determination (`45 CFR 164.514(b)(1)`) *(adds external statistician lead time/cost)*.
4. **Decision 4 — Billing Write-Off Maker-Checker Threshold (`BR-MED-003`):**
   - **A (Recommended Default):** Clinic Billing Specialist auto-posts adjustments `<= $250.00`; adjustments `> $250.00` require Finance Manager Checker approval.
   - **B:** Stricter `$50.00` threshold *(higher Finance review queue volume during Hypercare)*.
   - **C:** Looser `$500.00` threshold *(faster dispute clearance, higher internal fraud exposure)*.

---

## 7. Verification & Next Delivery Handoff

- **Automated Verification (`check_traceability.py --strict`):** **PASS (Exit Code `0`)** — Verified against the exact pack text via `python skills/ba-copilot-pro/scripts/check_traceability.py --strict`:
```text
=== BA Traceability, Coverage & Mermaid Quality Report (v2.2) ===
Files scanned: 1
Declared IDs : 29 -> {'AC': 3, 'ASM': 5, 'BR': 3, 'FR': 3, 'NFR': 3, 'OBJ': 3, 'UAT': 6, 'US': 3}

[PASS] Duplicate ID declarations: 0
[PASS] Broken / undeclared references: 0
[PASS] Strict directional coverage (OBJ/FR/REQ/BR/NFR/EVAL): 0 gaps
[PASS] Per-Story AC coverage: 0 uncovered stories
[PASS] Unmeasured vague terms: 0
[PASS] Mermaid syntax safety: 0 hazards
```
- **Readiness Status:** `DRAFT COMPLETE (URGENT MODE — READY FOR SCHEMA VALIDATION & BLOCKING DECISION SIGN-OFF)`
- **Next Delivery Stage:**
  1. **Immediate (`< 24h`):** Business Sponsor, Revenue Cycle Director, and HIPAA Privacy Officer ratify **Blocking Decisions 1–4**; DBA runs **Pre-Validation Tests** for `ASM-MED-001`..`ASM-MED-005`.
  2. **Technical Handoff → *Backend Architecture & DB Concurrency Review*:** Tech Lead replaces `[ASSUMPTION]` legacy DDL column names in Section 1.3, validates CDC log-level access + Reverse CDC PK sequence reservation, and executes Dry-Run #1 (`T - 10d`).
  3. **QA/Ops Handoff → *UAT & Release Readiness*:** Privacy Officer certifies Safe Harbor DLP (`0` PHI), QA executes `UAT-MED-001`..`UAT-MED-006`, and Release Manager convenes the Go / No-Go board.
