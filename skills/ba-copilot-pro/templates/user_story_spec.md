# Template: Agent-Ready User Story Specification

Use this structure when authoring a User Story specification via Playbook 02. Adapt depth to Rigor Tier (`Lite` / `Standard` / `Enterprise` per `SKILL.md`).

---

## `[US-###]` `<Concise Feature / Capability Title>`
- **Traces To:** `[OBJ-###]`, `[FR-###]` *(or `Standalone / Discovery` if greenfield)*
- **Rigor Tier:** `Lite | Standard | Enterprise`
- **Provenance:** `[CONFIRMED]` / `[INFERRED]` / `[CODE]` / `[DOC]` / `[TRACKER]` / `[DESIGN]` / `[ASSUMPTION]`
- **Priority / Sprint Readiness:** `Must | Should | Could` — `Ready | Needs Slicing | Blocked on Decisions`

### 1. User Story & INVEST Check
- **As a** `<Specific Persona & Eligibility State>`
- **I want to** `<Concrete Action / Capability>`
- **So that** `<Measurable Business or User Outcome>`

| I (Independent) | N (Negotiable) | V (Valuable) | E (Estimable) | S (Small) | T (Testable) |
| :---: | :---: | :---: | :---: | :---: | :---: |
| Pass/Flag | Pass/Flag | Pass/Flag | Pass/Flag | Pass/Flag | Pass/Flag |

> **Vertical Slicing Flag (Include if `Small = Flag` or story spans >1 subsystem):**
> Explain why this story is an oversized Mini-Epic and list 2–3 ordered vertical slices (SPIDR) where Slice 1 is independently shippable in 1 Sprint.

### 2. Explicit Scope & Non-Goals
- **In-Scope:** `<bullet list>`
- **Out-of-Scope (Non-Goals):** `<bullet list of explicitly excluded cases so Dev/QA don't guess>`

### 3. Business Rules & Decision Table
- **`[BR-001]`** `<Unambiguous rule with exact numbers/timezone/rounding>` — *Tag: `[CONFIRMED/ASSUMPTION]`*
- **`[BR-002]`** `<...>`

**Decision Table *(Required for Standard/Enterprise when >=2 rules interact)*:**
| Priority | Condition A | Condition B | Condition C | System Action / Error Code |
| :---: | :--- | :--- | :--- | :--- |

### 4. State Transition Matrix *(Required for stateful entities / money / orders)*
| From State | Event / Trigger | Guard Condition | To State | Side Effect / Ledger / Rollback |
| :--- | :--- | :--- | :--- | :--- |

### 5. Constraints & Invariants Matrix *(Standard / Enterprise)*
| Dimension | Mandatory Requirement |
| :--- | :--- |
| **Performance & SLA (`[NFR-001]`)** | `<P95 latency, timeout threshold, throughput>` |
| **Concurrency & Idempotency (`[NFR-002]`)** | `<Idempotency key, atomic DB lock, parallel multi-device & double-tap protection>` |
| **Security, RBAC & Privacy (`[NFR-003]`)** | `<Auth tier, lockout rule, ownership/IDOR check, PII masking, Audit Log>` |
| **Integration & Fallback (`[NFR-004]`)** | `<3rd-party timeout/maintenance behavior, reconciliation job, circuit breaker>` |
| **Hard Invariants** | `<e.g., Balance never negative; never auto-refund on ambiguous bank timeout>` |

### 6. Acceptance Criteria (Gherkin BDD)
```gherkin
Feature: [US-###] <Title>

  Scenario: [AC-001] [Happy Path] <Title>
    # Traces: US-###, BR-001, NFR-001
    Given <precondition>
    When <action>
    Then <measurable, binary pass/fail outcome>

  Scenario: [AC-002] [Boundary / Validation] <Title>
    ...

  Scenario: [AC-003] [Concurrency / Race Condition] <Title>
    ...

  Scenario: [AC-004] [External Timeout / Failure] <Title>
    ...

  Scenario: [AC-005] [Security / Permission] <Title>
    ...
```

### 7. Assumptions (Danger-Rated) & Blocking Decisions *(Max `<= 3` for User Stories)*
| ID | Assumption | Danger (`L×I / 25`) | Impact If False | Blocking Question (A/B/C Options) |
| :--- | :--- | :---: | :--- | :--- |

### 8. Downstream Delivery Handoff
- `<State readiness + recommended next stage: e.g., Backend Architecture & DB Concurrency Review, Engineering Implementation Plan, QA Test Case Generation, or Issue Tracker Sync>`
