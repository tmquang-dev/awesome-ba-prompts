# Template: Change Request Impact Assessment (`CR-###`)

Use this structure when executing Change Request Impact Analysis via Playbook 05.

---

# `[CR-###]` Change Request Impact Report: `<Title>`
- **Requested By:** `<Name / Role>` | **Urgency:** `<Normal / High / Financial-Critical>`
- **Grounding Status:** `[CODE]` / `[TRACKER]` / `[NO-CODEBASE-ACCESS — Tech Verification Required]`
- **Verdict:** **`Accept` | `Accept with Modifications (Recommended)` | `Defer to Next Phase` | `Reject`**

## 1. Executive Summary & Blast Radius
- 3–4 bullets: Overall risk level, core financial/operational blast radius, and recommended path.

## 2. Blocking Decisions Required Before Dev Starts *(Max `<= 5`)*
| # | Decision Topic | Options (A / B / C) | Recommended Default | Owner & SLA |
| :---: | :--- | :--- | :--- | :--- |

## 3. Six-Dimension Impact Assessment

### 3.1 Scope & Traceable Requirements Delta (`CR-REQ-###`)

| Delta ID | Action (`ADD`/`MODIFY`/`DEPRECATE`) | Requirement / Business Rule Change | Affected Existing IDs / Artifacts |
| :--- | :---: | :--- | :--- |

- Include **Decision Table** for changed formulas/cutoffs/clawbacks and **Gherkin ACs** for critical changed edge cases.

### 3.2 Technical, Data, Performance & Rollback Impact
- Schema / migration delta, batch/query scale impact, idempotency key changes, timezone cutoffs, backward compatibility, and **Explicit Rollback Trigger & Procedure** (plus post-export no-auto-rollback guard if financial).

### 3.3 Financial, Accounting, Tax & Operational Impact
- Accruals, tax/invoicing rules, payment channel limits, partner/customer contracts & SLAs.

### 3.4 Quality & Zero-Regression Safeguards
- Mandatory dry-run/shadow reconciliation gate, Maker–Checker controls, regression scope.

### 3.5 Stakeholder & RACI Sign-Off Delta
- Who must sign off before build, before cut-over, and who receives rollout comms.

### 3.6 Dependencies & Downstream Systems
- ERP, BI/DW, Portals, Partner notifications, third-party APIs, and Living Docs baseline sync (`v1.x → v1.y`).

## 4. Delivery Options Comparison (3 Options)
| Criterion | Option 1: Tactical Workaround | Option 2: Phased MVP (Recommended) | Option 3: Full Scope |
| :--- | :--- | :--- | :--- |

## 5. Assumptions Audit (Danger-Rated)
| ID | Assumption (Stated/Implicit) | Danger (`L×I / 25`) | What Breaks If False | Cheap Pre-Validation (`< 1 day`) |
| :--- | :--- | :---: | :--- | :--- |

## 6. Target Workflow Visual (Safe Mermaid) & Next Delivery Handoff
- Concise syntax-safe Mermaid diagram of the changed critical flow + ready-to-send BLUF comms + exact next delivery stage (Backend Architecture & Migration Review, Engineering Implementation Planning, Issue Tracker Sync).
