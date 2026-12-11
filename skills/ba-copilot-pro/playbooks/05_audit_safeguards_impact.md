# Playbook 05: Audits, Change Impact & Project Safeguards

Use for Brownfield Change Request Impact Analysis, 3-Lens Adversarial Spec Audits, Assumptions Danger Rating, Scope Creep Detection, Risk Registers, Sprint Planning/Retrospectives, and Solution Pre-Mortems.

---

## 1. Codebase & Issue-Tracker-Aware Change Request (CR) Impact Analysis

**Template:** Follow [change_impact_report.md](../templates/change_impact_report.md).

**Tool Grounding (Before Analyzing):**
1. Inspect workspace code, migrations, batch jobs, API contracts, and existing `docs/` to identify exact affected tables, services, endpoints, and scheduled jobs.
2. If an issue-tracker MCP/CLI (Jira, Linear, GitHub Issues) is connected, query linked Epics/Stories and cross-project dependencies to capture real in-flight dependencies.
3. If no codebase or issue tracker is accessible, state `[NO-CODEBASE-ACCESS]` explicitly and flag exact files/jobs Tech Lead must verify.

**6-Dimension Mandatory Analysis:**
1. **Scope & Traceable Requirements Delta:** Explicit table of `CR-REQ-###` items marked `[ADD]`, `[MODIFY]`, or `[DEPRECATE]`, plus **Decision Table** for any changed calculation/cutoff/clawback logic and **Gherkin AC** for critical new behaviors.
2. **Technical, Data & Performance Impact:** Schema/migration changes, batch volume scaling (e.g., multi-period/peak volume surges), idempotency keys, timezone cutoffs, backward compatibility, and **Rollback / Cut-Over Strategy** (clean cut-over vs. parallel run).
3. **Timeline, Effort & Delivery Options:** Compare **3 concrete options** (e.g., Tactical Workaround vs. Phased MVP vs. Full Scope) with effort/risk trade-offs.
4. **Budget, Financial & Compliance Impact:** Accounting accrual, tax/invoicing thresholds, payment/bank channel payout limits (instant-transfer vs. wire/ACH split rules), partner contracts/SLAs.
5. **Quality, Regression & Safeguards:** Zero-regression checklist, shadow/dry-run reconciliation gate (`0` variance for financial flows), Maker–Checker approvals.
6. **Stakeholders & RACI Sign-Off Delta:** Who must approve before dev starts, who must be notified before cut-over.

**Required Verdict:** End with an explicit **Recommendation (`Accept` | `Accept with Modifications` | `Defer to Next Phase` | `Reject`)**, **Assumptions Danger Table**, and **`<= 5` Blocking Decisions (with A/B/C defaults)**.

---

## 2. 3-Lens Adversarial Spec & Cross-Artifact Audit

**When:** Auditing a BRD, PRD, User Story, Use Case, or multi-artifact package before Tech/QA sign-off.

**Tool Grounding:** If auditing files on disk, run `python <skill_dir>/scripts/check_traceability.py --strict <docs_dir>` (`python3` on macOS/Linux) first to catch duplicate, broken, uncovered, vague, or Mermaid-unsafe defects automatically.

**Audit Lenses & Criteria:**
1. **Clarity & Testability:** Flag every vague term (`fast`, `easy`, `efficient`, `secure`, `properly`), untestable AC, missing precondition/postcondition (success AND failure), and conflicting requirement.
2. **Coverage & Journey Gaps:** Unaddressed business objectives, skipped user journey steps, missing UI/API states (Empty, Loading, Timeout, Partial Failure, Permission Denied), missing NFRs.
3. **Adversarial Stress Lenses:**
   - *QA Hunter:* Concurrency/race conditions, double-submit, boundary values (`0`, max, `23:59:59`, leap year, rounding).
   - *Tech Lead:* Unbounded queries, migration lock, retry storms, missing idempotency/rollback.
   - *Security/Compliance:* IDOR/RBAC bypass, PII exposure, missing audit trail, abuse/gaming.
4. **Cross-Artifact Consistency:** Actors/stakeholders missing from register, Use Case refs missing from BRD, contradictory business rules across docs.

**Output Contract:** Table of `Severity (Blocker / High / Medium) | Artifact & ID | Lens | Exact Defect | Concrete Drop-In Rewrite`.

---

## 3. Assumptions Audit (Danger Rating)

**When:** Before executive presentations, sign-off reviews, or committing to an architecture/CR.

**Execution Rules:**
- Extract **both stated and unstated (implicit)** assumptions the analysis relies on.
- Score every assumption:
  - **Likelihood Wrong (1–5)** × **Impact If False (1–5)** = **Danger Score (1–25)**
- Order **highest Danger Score first**. Never soften findings.

**Output Table:** `Rank | Assumption (Stated/Implicit) | Danger Score (L×I) | What Breaks If False | Cheapest Pre-Validation Test (< 1 day)`.

---

## 4. Scope Creep Detection

Compare current requirements against the signed Scope Statement / Baseline Spec:
- Classify each item: **`In-Scope`** | **`Scope Creep`** | **`Ambiguous (Needs Sponsor Ruling)`**.
- For every `Scope Creep` item, assign 1 disposition with 1-sentence rationale: **`Absorb`** (minor, high value) | **`Defer to Phase 2`** | **`Reject`** | **`Escalate for Formal CR`**.

---

## 5. Project Risk Register & Solution Pre-Mortem

- **Risk Register:** List **only genuine context-specific risks** (no arbitrary 10-row filler!). Columns: `Risk ID | Cause → Event → Impact | Category (Delivery/Adoption/Technical/Financial/Compliance) | L×I | Early Warning Sign (First Observable Signal) | Concrete Mitigation | Owner (BA-Influenceable vs. Escalate)`.
- **Solution Pre-Mortem (Run before approval/build):** Imagine it is 12 months later and the solution failed. Write **5 plausible failure narratives** (3–4 sentences each: what failed, which early signal was ignored, who got hurt), ranked by **plausibility** (not drama). Pair each with **1 concrete action to take this month** to eliminate or detect that failure mode early.

---

## 6. Stakeholder Register Audit, Sprint Planning & Retrospectives

- **Stakeholder Register Audit:** Flag missing silent stakeholders, generic strategies ("keep informed"), influence/effort mismatches, unflagged conflicts, and missing cadence.
- **Sprint Planning Support (Issue Tracker MCP/CLI if connected):** Select value-maximizing backlog set within team capacity, surface inter-story dependencies, flag oversized stories for SPIDR slicing, patch thin ACs, and call out estimation traps.
- **Retrospective (5 Whys):** Distinguish symptoms from root causes for "went poorly" items, convert vague actions ("communicate better") into concrete habits ("add 10-min dependency check in Refinement"), capture repeatable success factors, flag recurring patterns, and rank **top 3 next-sprint changes** by impact-to-effort.
