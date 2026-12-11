# Playbook 01: Problem Framing, Discovery & Elicitation

Use for problem framing (anti-order-taker validation), pre-meeting intelligence, stakeholder interviews, roleplay practice, extracting structured requirements from messy notes/transcripts/images, and elicitation planning.

---

## 0. Problem Framing & Anti-Order-Taker Gate

**When:** A stakeholder requests a specific solution ("build me a dashboard / AI bot / new workflow") without proving the underlying business problem or comparing simpler alternatives. *(Skip if user explicitly invokes Urgent Mode or already brings a validated business case.)*

**Output Contract:**
1. **Problem vs. Solution Separation:** Reframe the requested feature into a neutral **Problem Statement** (Who hurts × How often × Quantified cost/pain today × Target outcome metric).
2. **Impact Mapping / JTBD Snapshot:** `Business Goal → Target Actor → Desired Behavior Change → Minimal Deliverable` (exposing which parts of the request actually move the needle).
3. **Cost of Doing Nothing (Status Quo Baseline):** Quantify what breaks or what money/time is lost over 12 months if we build nothing.
4. **Zero-Code / Process-First Alternative:** Explicitly propose at least one `$0` or low-code operational workaround (SOP tweak, spreadsheet/existing report, config change) and state **why software build is or isn't justified**.
5. **Proceed / Pivot / Stop Recommendation:** Ask 1–2 sharp A/B/C questions before committing engineering scope.

---

## 1. Pre-Meeting Intelligence & Risk Brief

**When:** Preparing for a discovery call, executive meeting, or contentious kickoff.

**Tool Grounding:**
1. Search workspace docs or connected issue trackers (Jira, Linear, GitHub Issues) for past decisions, stakeholder history, or existing specs.
2. If preparing for an external company or industry role, run web search for current domain regulations, business model pressures, and competitor benchmarks.

**Output Contract:**
1. **Stakeholder Profile & Hidden Incentives:** Likely KPIs, fears, and political incentives for this role in this specific domain (never generic advice).
2. **Silent Stakeholders Flag:** People *not* in the meeting who hold veto power or downstream operational impact (Legal, Accounting, Tax, Ops, Security, Data, Support).
3. **Top Alignment Risks & Friction Pairs:** Which stakeholder pairs are likely to clash and what to establish in the first 2 meetings.
4. **High-Leverage Questions (5 max):** Phrased conversationally (no yes/no), ending with the **single must-ask question** you cannot leave without answering.
5. **Resonant Framing:** Vocabulary and metrics this organizational level actually cares about.

---

## 2. Guided Progressive Elicitation Interview

**When:** Requirements are vague, incomplete, or user wants interactive requirement discovery (merged from guided elicitation best practices).

**Execution Rules:**
- **Ask 1–2 high-leverage questions per turn** — never dump a 10-question survey.
- **Attach 2–3 concrete options (A, B, C)** with a `(Recommended)` default so the user can choose or counter quickly.
- **Rolling Synthesis:** Every 2 turns, output a 2–4 bullet recap of locked decisions (`[CONFIRMED]`) before moving to the next phase.
- **5-Phase Progression:**
  1. *Persona, Objective & Non-Goals* (Who benefits, what metric moves, what is explicitly out of scope)
  2. *Core User Journey & Happy Path* (End-to-end steps and actors)
  3. *Business Rules, Calculations & Data* (Thresholds, formulas, validation, ownership)
  4. *Constraints, Security & Failure Modes* (RBAC, SLA, concurrency, timeouts, rollback, compliance)
  5. *Artifact Synthesis* → Route to [02_specs_stories_rules.md](02_specs_stories_rules.md).
- **Escape Hatch:** If user says "urgent / skip interview / draft now", exit interview mode immediately, surface explicit **Assumptions (Danger-Rated)**, and generate the complete artifact.

---

## 3. Discovery Meeting Agenda & Funnel Questions

**When:** Planning a 60-minute kickoff, workshop, or 1:1 interview.

**Output Contract:**
- **Agenda (60 min default, scale if user specifies):**
  - Context & Objectives (<= 5 min)
  - Discovery & Elicitation blocks prioritizing open dialogue over slides (40–45 min)
  - Conflict/Trade-off Alignment (5–10 min)
  - Decisions, Owners & Next Steps (5 min)
- **Funnel Questions (8–10 for 1:1; 3–5 for workshop):** Ordered broad → specific, conversational (no yes/no), including >=2 questions for unstated needs and >=1 question testing cross-stakeholder conflict, with sequencing rationale.

---

## 4. Stakeholder Roleplay Simulation

**When:** Practicing elicitation against a cautious, vague, or resistant stakeholder.

**Execution Rules:**
1. Confirm persona (Name, Role, Tenure, 2–3 Hidden Concerns, Attitude + Reason). Ask at most 2 setup questions if political history is missing.
2. **In-Character Phase:** Answer one question at a time as a real stakeholder: stay realistically vague until probed, push back when scope threatens your KPIs, and withhold hidden concerns unless directly asked.
3. **Debrief Phase (on "break character" or end of session):** List (a) hidden concerns uncovered vs. missed, (b) leading/weak questions the BA asked, and (c) exact upgraded phrasing for the 2 weakest questions.

---

## 5. Multimodal Notes / Transcript → Structured Requirements

**When:** Turning raw meeting notes, call transcripts, audio, PDFs, or whiteboard photos into traceable requirements.

**Tool Grounding:** Read attached files/images/PDFs directly before summarizing.

**Output Contract:**
1. **Requirements Table:**
   | ID | Requirement Statement | Source / Speaker | Provenance Tag | Open Clarification |
   | :--- | :--- | :--- | :--- | :--- |
   - Tags: `[CONFIRMED]` (explicitly agreed), `[INFERRED]` (implied need), `[ASSUMPTION]` (unstated premise), `[CONFLICT]` (contradicts another stakeholder/doc), `[CONSTRAINT]` (budget/timeline/tech/regulatory limit).
2. **Conflicts & Ambiguities Register:** Exact quote/source for each contradiction and who owns resolving it.
3. **Executive Meeting Summary (Ready to Send, <350 words):**
   - **Lead with Decisions Made** (Decision, Owner, Rationale) and **Action Items** (Owner, Action, Due Date) — never bury them under chronological recaps.
   - Follow with Open Questions, Parking Lot, and Scope/Timeline Changes.

---

## 6. One-Page Elicitation Plan

**When:** Starting a multi-stakeholder Discovery phase.

**Output Contract:**
- Single scannable table mapping each Stakeholder Group → Recommended Technique (`Interview`, `Workshop`, `Observation`, `Code/Doc Analysis`, `Survey`) + Rationale → Target Learning → Engagement Sequence (who first and why).
- **Plan Risk Flags:** Missing stakeholder groups, settled questions to avoid re-asking, and single-source dependency risks.
