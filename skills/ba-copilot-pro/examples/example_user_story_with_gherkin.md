# Reference Example v2.2: Agent-Ready User Story & Gherkin AC (Fintech)

## `[US-PAY-042]` Withdraw Funds from Digital Wallet to Linked Bank Account
- **Traces To:** Standalone Fintech Reference *(not tied to a multi-file BRD)*
- **Provenance:** `[CONFIRMED]` (core withdrawal flow, KYC Level 2) | `[ASSUMPTION]` (fee tiers & minimum withdrawal amount)
- **Rigor Tier:** `Enterprise` (financial money-movement flow)
- **Priority / Sprint Readiness:** `Must` — `Needs Slicing (see SPIDR Slicing Flag below)`

---

### 1. User Story & INVEST Check
- **As a** Digital wallet user who has completed KYC Level 2 verification and holds at least one verified personal bank account in `ACTIVE` status,
- **I want to** Withdraw funds from my available wallet balance to my linked bank account up to `$5,000.00/day`,
- **So that** I can transfer wallet funds to my personal bank account within `<= 5 minutes` with transparent fees and zero risk of duplicate debits or lost funds.

| I (Independent) | N (Negotiable) | V (Valuable) | E (Estimable) | S (Small) | T (Testable) |
| :---: | :---: | :---: | :---: | :---: | :---: |
| Pass | Pass | Pass | Pass | **Flag** | Pass |

> **Vertical Slicing Flag (SPIDR):** This story bundles 3 independently shippable capabilities (Core withdrawal + Monthly free-tier fee engine + Async timeout reconciliation job). For a single 2-week Sprint, slice vertically:
> 1. **Slice 1 (MVP):** Core withdrawal (`$0` flat fee) + atomic balance/quota hold + safe `PENDING_RECONCILIATION` on bank timeout (manual Ops T+1 settlement).
> 2. **Slice 2:** Automated tiered withdrawal fee engine (`BR-PAY-002`) tracking monthly free transactions.
> 3. **Slice 3:** Automated Bank Inquiry job (`T+15m` / `T+1`) to auto-resolve `PENDING_RECONCILIATION` into `COMPLETED` or `FAILED_REVERSED`.

---

### 2. Explicit Scope & Non-Goals
- **In-Scope:** Domestic USD withdrawals to an owned `ACTIVE` linked bank account; monthly free-quota fee calculation; cumulative daily limit enforcement; atomic concurrency locks; safe timeout reconciliation.
- **Out-of-Scope (Non-Goals):** Withdrawals to unlinked or third-party bank accounts; cross-border / multi-currency FX payouts; user-initiated cancellation after submission to the bank gateway.

---

### 3. Business Rules (`BR-PAY-###`) & Decision Table
- **`[BR-PAY-001]` Transaction Limits & Timezone Window:** Minimum withdrawal is `$10.00/transaction`; maximum cumulative daily limit is `$5,000.00/day` across all `COMPLETED`, `PROCESSING`, and `PENDING_RECONCILIATION` withdrawals within `00:00:00`–`23:59:59 UTC` (resets at `00:00:00 UTC`). Withdrawal fees do **not** count toward the `$5,000.00` daily principal limit.
- **`[BR-PAY-002]` Monthly Tiered Fee Policy & Quote-Lock Guard (Concurrency-Safe Quota):** First **3 monthly withdrawals** in `COMPLETED`, `PROCESSING`, or `PENDING_RECONCILIATION` status per calendar month (`UTC`) are `$0.00` (locked atomically alongside daily quota to prevent free-tier race conditions; restored immediately if a transaction transitions to `FAILED_REVERSED` within the same `UTC` calendar month). From the 4th withdrawal onward, fee = `$0.50 + 0.5% × withdrawal_amount`, rounded `ROUND_HALF_UP` to `$0.01`, capped at `$25.00/transaction`. If a parallel request consumes the 3rd free slot between UI quote and submission, the backend MUST reject the losing request with `HTTP 409 ERR_FEE_CHANGED` and return the recalculated fee for explicit user re-confirmation (never silently deducting a higher fee than quoted).
- **`[BR-PAY-003]` Balance Sufficiency:** `available_balance >= withdrawal_amount + fee`. Immediately upon authentication, the system places an atomic ledger `HOLD` for `withdrawal_amount + fee`.
- **`[BR-PAY-004]` Step-Up Authentication & Account-Level Lockout:** Withdrawals `<= $1,000.00` require Biometric or Wallet PIN; withdrawals `> $1,000.00` require additional TOTP / SMS OTP step-up. **3 consecutive failed OTP/PIN attempts counted at the account level across sessions** (rolling across abandoned or restarted withdrawal attempts within 30 minutes) transition the active session to `CANCELLED` and lock withdrawal capability for **30 minutes** (`ERR_WITHDRAW_LOCKED`).
- **`[BR-PAY-005]` Timeout Reconciliation Invariant:** If the bank gateway times out (`> 30 seconds`) or returns an ambiguous `5xx`, the system MUST **NEVER auto-refund immediately** (preventing double payouts if the bank actually credited the recipient). Transition to `PENDING_RECONCILIATION`, preserve ledger `HOLD`, daily quota, and monthly free-quota reservation until definitive confirmation.

#### Withdrawal Processing Decision Table (First-Match Priority Order)
| Priority | Account Locked (`BR-PAY-004`) | KYC L2 & Bank `ACTIVE` | Limits (`>= $10` & `<= $5,000/day`) | Sufficient `amount + fee` (`BR-PAY-002`, `BR-PAY-003`) | Step-Up Auth (`<= $1k` PIN / `> $1k` OTP) | System Action / Error Code |
| :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| 1 | Yes (within 30m) | Any | Any | Any | Any | Block entry with countdown (`ERR_WITHDRAW_LOCKED`) |
| 2 | No | Bank Circuit Breaker `OPEN` (`NFR-PAY-004`) | Any | Any | Any | Block before OTP with bank maintenance banner (`ERR_BANK_PAUSED`) |
| 3 | No | No | Any | Any | Any | Block entry (`ERR_KYC_OR_BANK_INACTIVE`) |
| 4 | No | Yes | No | Any | Any | Block submit & display remaining daily quota (`ERR_LIMIT_EXCEEDED` / `ERR_MIN_AMOUNT`) |
| 5 | No | Yes | Yes | No | Any | Disable "Continue" (`ERR_INSUFFICIENT_BALANCE`) |
| 6 | No | Yes | Yes | Yes | Missing OTP for `> $1,000` | Prompt step-up OTP challenge (`ERR_STEP_UP_REQUIRED`) |
| 7 | No | Yes | Yes | Yes | Failed `< 3` times | Preserve balance; show remaining attempts (`ERR_AUTH_FAILED`) |
| 8 | No | Yes | Yes | Yes | Failed `= 3` times | Set `CANCELLED`, lock withdrawals 30 min, alert Email + SMS (`ERR_WITHDRAW_LOCKED`) |
| 9 | No | Yes | Yes | Yes | Passed | Atomic DB lock on balance + daily quota + monthly free count, `HOLD`, dispatch Bank API |

---

### 4. State Transition Matrix
| From State | Event / Trigger | Guard Condition | To State | Ledger & Quota Side Effect |
| :--- | :--- | :--- | :--- | :--- |
| `INITIATED` | Auth fails `3` times or user cancels / timeout `120s` | No bank call dispatched (`BR-PAY-004`) | `CANCELLED` *(Terminal)* | Zero ledger impact; if `3` failed OTPs, activate 30-minute withdrawal lock |
| `INITIATED` | Auth verified | Passes `BR-PAY-001`..`BR-PAY-004` + atomic row lock | `PROCESSING` | Ledger `HOLD (amount + fee)`; reserve daily quota & monthly free-quota slot |
| `PROCESSING` | Bank Webhook / Response `SUCCESS` | Valid webhook signature + matching `txn_id` | `COMPLETED` *(Terminal)* | Ledger `DEBIT` from `HOLD`; push success notification |
| `PROCESSING` | Definitive Bank Reject (`BANK_MAINTENANCE` / `INVALID_ACCT`) | 100% confirmed funds not disbursed | `FAILED_REVERSED` *(Terminal)* | Ledger `RELEASE (amount + fee)`; restore daily quota (if same UTC day) & monthly free slot (if same UTC month) |
| `PROCESSING` | Bank Timeout `> 30s` or ambiguous `5xx` | Outcome uncertain (`BR-PAY-005`) | `PENDING_RECONCILIATION` | **Retain** `HOLD`, daily quota, and monthly free-quota slot; enqueue Bank Inquiry job |
| `PENDING_RECONCILIATION` | Inquiry / T+1 Reconciliation confirms disbursed | Matching bank settlement reference | `COMPLETED` *(Terminal)* | Ledger `DEBIT` from `HOLD`; push completion alert |
| `PENDING_RECONCILIATION` | Inquiry / T+1 Reconciliation confirms not disbursed | Definitive bank cancellation code | `FAILED_REVERSED` *(Terminal)* | Ledger `RELEASE (amount + fee)`; restore daily quota (if same UTC day) & monthly free slot (if same UTC month) |

---

### 5. Constraints & Invariants Matrix
| Dimension | Mandatory Requirement |
| :--- | :--- |
| **Performance & SLA (`[NFR-PAY-001]`)** | Synchronous initiation API `P95 <= 1.5s` (excluding external bank wait); hard bank gateway timeout at `30 seconds`. |
| **Concurrency & Idempotency (`[NFR-PAY-002]`)** | Every confirmation request requires client-generated `idempotency_key` (UUID v4). Balance, daily quota, and monthly free-withdrawal count MUST update inside a single atomic DB transaction (`SELECT ... FOR UPDATE`) to eliminate both duplicate retries and parallel multi-device race conditions. |
| **Security, RBAC & Audit (`[NFR-PAY-003]`)** | Server-side ownership verification of `wallet_id` and `linked_bank_id` (anti-IDOR). Mask bank account numbers to last 4 digits (`****4821`) in UI/logs. Retain immutable Audit Logs for `>= 5 years` (using pseudonymized user references if RTBF deletion is requested). |
| **Integration & Fallback (`[NFR-PAY-004]`)** | Per-bank Circuit Breaker opens automatically if error/timeout rate exceeds `20%` over 5 consecutive minutes, surfacing a bank maintenance banner early before OTP. |
| **Hard Invariants** | `available_balance >= 0` always; cumulative daily principal `<= $5,000.00` always; monthly free withdrawals `<= 3` even under parallel submission; **never auto-refund while bank status is ambiguous (`BR-PAY-005`)**. |

---

### 6. Acceptance Criteria (Gherkin BDD)

```gherkin
Feature: [US-PAY-042] Withdraw funds from digital wallet to linked bank account

  Background:
    Given the user is authenticated with KYC Level 2 verified
    And the user owns an ACTIVE linked Chase bank account ending in "4821"

  Scenario: [AC-PAY-001a] [Happy Path - Sync Initiation] 3rd free withdrawal of the month locks funds and enters PROCESSING
    # Traces: US-PAY-042, BR-PAY-001, BR-PAY-002, BR-PAY-003, BR-PAY-004, NFR-PAY-001
    Given the user's available wallet balance is $2,000.00
    And the user has 2 withdrawals in COMPLETED/PROCESSING/PENDING_RECONCILIATION status in the current UTC month
    And the user's cumulative daily withdrawal principal today is $0.00
    When the user submits $500.00 to Chase ****4821 (fee $0.00, total $500.00) via FaceID with idempotency_key "IDEMP-001"
    Then within <= 1.5 seconds, the system places a $500.00 ledger HOLD (available balance becomes $1,500.00)
    And reserves the 3rd monthly free-quota slot and $500.00 of daily quota
    And creates a withdrawal in "PROCESSING" status and displays "Withdrawal processing (estimated within 5 minutes)"

  Scenario: [AC-PAY-001b] [Async Bank Webhook & Idempotency] Verified bank SUCCESS settles debit and ignores duplicate callback
    # Traces: US-PAY-042, BR-PAY-003, NFR-PAY-002, NFR-PAY-003
    Given withdrawal "WD-001" for $500.00 is in "PROCESSING" status with $500.00 in ledger HOLD
    When Chase sends a signed webhook confirming "SUCCESS" for "WD-001"
    Then "WD-001" transitions to "COMPLETED", settles the $500.00 ledger DEBIT, and sends a completion push notification
    When Chase delivers the identical "SUCCESS" webhook for "WD-001" a second time
    Then the endpoint returns HTTP 200 idempotently with zero additional ledger entries

  Scenario: [AC-PAY-002] [Business Rule - Tiered Fee] 4th withdrawal of the month enforces BR-PAY-002 fee
    # Traces: US-PAY-042, BR-PAY-002, BR-PAY-003
    Given the user's available wallet balance is $1,005.00
    And the user has 3 withdrawals counted toward the monthly free quota (including any PROCESSING/PENDING_RECONCILIATION)
    When the user enters a withdrawal amount of $1,000.00
    Then the system calculates fee = $5.50 ($0.50 + 0.5% * $1,000.00) and total required = $1,005.50
    And disables "Continue" with error "Insufficient balance for $1,000.00 + $5.50 fee (available: $1,005.00)"
    And creates zero transaction records in the database

  Scenario: [AC-PAY-003] [Concurrency - Same Idempotency Key] Double-tap deduplicates without duplicate debit
    # Traces: US-PAY-042, BR-PAY-001, BR-PAY-002, NFR-PAY-002
    Given the user's available wallet balance is $3,500.00, daily usage is $0.00, and 2 monthly free slots are used (quoted fee $0.00)
    When the client sends 2 concurrent $3,000.00 withdrawal requests sharing idempotency_key "IDEMP-002"
    Then the system creates exactly 1 withdrawal for $3,000.00 ($0.00 fee) and returns the same transaction ID to both calls
    And available balance is exactly $500.00 (never negative or double-debited)

  Scenario: [AC-PAY-004a] [Concurrency - Distinct Idempotency Keys] Parallel multi-device requests serialize via atomic DB lock
    # Traces: US-PAY-042, BR-PAY-001, BR-PAY-002, BR-PAY-003, NFR-PAY-002
    Given the user's available wallet balance is $3,500.00, daily usage is $0.00, and 2 monthly free slots are used
    When two devices submit parallel $3,000.00 withdrawals within 50ms using distinct keys "IDEMP-A" and "IDEMP-B"
    Then atomic row-level locking accepts exactly 1 request (HTTP 202 "PROCESSING", consuming the 3rd free slot)
    And rejects the 2nd request with HTTP 422 "ERR_INSUFFICIENT_BALANCE" (available balance remaining: $500.00)
    And available balance never drops below $0.00

  Scenario: [AC-PAY-004b] [Concurrency - Stale Fee Quote] Losing parallel request rejects with ERR_FEE_CHANGED instead of silent charge
    # Traces: US-PAY-042, BR-PAY-002, NFR-PAY-002
    Given the user's available wallet balance is $2,000.00, daily usage is $0.00, and 2 monthly free slots are used
    When two devices submit parallel $500.00 withdrawals (both carrying quoted_fee = $0.00) using keys "IDEMP-C" and "IDEMP-D"
    Then atomic locking accepts the 1st request at $0.00 fee (consuming the 3rd free slot)
    And rejects the 2nd request with HTTP 409 "ERR_FEE_CHANGED" returning refreshed_fee = $3.00 ($0.50 + 0.5% * $500.00) for explicit re-confirmation

  Scenario: [AC-PAY-005] [External Timeout - Safe Reconciliation] Bank gateway times out after 30 seconds
    # Traces: US-PAY-042, BR-PAY-005, NFR-PAY-001
    Given the user has authenticated a free-tier withdrawal of $500.00
    When the bank gateway fails to respond within 30 seconds (Timeout)
    Then the transaction transitions to "PENDING_RECONCILIATION"
    And the $500.00 ledger HOLD, $500.00 daily quota, and monthly free slot remain locked (NEVER auto-refunded)
    And the UI displays "Awaiting bank confirmation. Final status will update within T+1 business day."
    And the transaction is enqueued for the automated Bank Inquiry reconciliation job

  Scenario: [AC-PAY-006] [Definitive Bank Reject] Bank explicitly rejects prior to disbursement
    # Traces: US-PAY-042, BR-PAY-001, BR-PAY-002
    Given the user has authenticated a free-tier withdrawal of $500.00
    When the bank returns definitive error "BANK_MAINTENANCE" (confirmed undisbursed)
    Then the transaction transitions to "FAILED_REVERSED"
    And $500.00 is immediately released back to available balance, daily quota is restored, and the monthly free slot is restored

  Scenario: [AC-PAY-007] [Security Rule - Account-Level Lockout] 3 consecutive wrong OTPs across sessions lock withdrawals for 30 minutes
    # Traces: US-PAY-042, BR-PAY-004, NFR-PAY-003
    Given the user already entered 2 invalid OTPs on an earlier cancelled withdrawal session within the past 10 minutes
    When the user starts a new $1,500.00 withdrawal session and enters 1 more invalid OTP (3rd consecutive account-level failure)
    Then the withdrawal transitions to "CANCELLED" with zero balance change
    And withdrawal capability is locked for exactly 30 minutes ("ERR_WITHDRAW_LOCKED")
    And an immutable security audit log is written and security alerts are sent via Email and SMS

  Scenario: [AC-PAY-008] [Integration Fallback - Circuit Breaker] High bank failure rate surfaces maintenance banner before OTP
    # Traces: US-PAY-042, NFR-PAY-004
    Given Chase gateway error and timeout rate has reached 25% (> 20%) over the last 5 consecutive minutes
    When the user selects Chase ****4821 on the withdrawal initiation screen
    Then the per-bank circuit breaker is OPEN and blocks submission before the OTP step with "Chase transfers temporarily paused"
    And creates zero ledger holds or bank API calls

  Scenario: [AC-PAY-009] [Security - Anti-IDOR] Cross-account linked_bank_id request is blocked with HTTP 403
    # Traces: US-PAY-042, NFR-PAY-003
    Given the authenticated user "USR-100" submits a $500.00 withdrawal referencing linked_bank_id "BANK-999" owned by "USR-200"
    When the withdrawal API validates server-side ownership
    Then the API returns HTTP 403 Forbidden with zero balance hold and writes a masked security violation audit log
```

---

### 7. Danger-Rated Assumptions & Blocking Decisions
| ID | Assumption | Danger (`L×I / 25`) | Impact If False | Blocking Question (A/B/C) |
| :--- | :--- | :---: | :--- | :--- |
| `[ASM-PAY-001]` | First 3 withdrawals/month free; `$0.50 + 0.5%` (cap `$25.00`) thereafter | **16** (`4×4`) | Fee revenue variance or incorrect customer pricing disclosure | Lock fee policy: **(A)** Tiered as assumed *(Recommended)* / **(B)** `$0` flat fee / **(C)** Fixed `$1.00` fee |
| `[ASM-PAY-002]` | `$5,000/day` window uses calendar UTC day (`00:00–23:59 UTC`) | **12** (`3×4`) | Mismatch with Risk/Compliance daily limit policy | Lock quota window: **(A)** Calendar UTC day *(Recommended)* / **(B)** Rolling 24 hours |
| `[ASM-PAY-003]` | Withdrawals `> $1,000` require OTP step-up | **15** (`3×5`) | Non-compliance with regional Strong Customer Authentication rules | Lock step-up threshold: **(A)** `> $1,000` OTP *(Recommended)* / **(B)** Every withdrawal requires OTP / **(C)** Biometric mandatory above `$500` |

---

### 8. Downstream Delivery Handoff
- **Readiness:** Needs PO/Risk sign-off on `ASM-PAY-001`..`ASM-PAY-003` and Sprint slicing confirmation (Slice 1 vs. full story).
- **Recommended Next Stage:** Hand off to **Backend Architecture & DB Concurrency Review** (double-entry ledger lock & idempotency store design), then sync Epic and vertical slices to the team's Issue Tracker (Jira / Linear / GitHub Issues).
