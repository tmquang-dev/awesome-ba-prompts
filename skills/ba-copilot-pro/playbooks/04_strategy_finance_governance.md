# Playbook 04: Strategy, Prioritization, Financial Case & Governance

Use for Stakeholder Maps, RACI audits, Conflict Resolution, Backlog Prioritization (MoSCoW / RICE / WSJF), Tool-Verified Financial Business Cases (ROI / Payback / NPV / TCO), and Executive Communications.

---

## 1. Stakeholder Map & Influence Analysis

**Output Contract:**
1. **Interest/Influence Matrix & Attitude Table:**
   `Stakeholder | Role/Dept | Interest (H/L) | Influence (H/L) | Placement Rationale (1 sentence) | Attitude (Champion/Supportive/Neutral/Cautious/Resistant) + Evidence`.
2. **Tailored Engagement Plan:** Channel, Cadence, Specific Content Needed, and **1 recurring check-in question** per stakeholder. Never write generic filler like *"keep informed"* or *"manage closely"*.
3. **Influence Map & Pre-Alignment Alliances:** Who influences whom? Identify the **single highest-leverage champion** to win over first, and which 1:1 alignments must happen before the first group workshop.
4. **Derailment Risk Flags:** Trigger condition + preemptive mitigation per high-risk stakeholder.

---

## 2. RACI Matrix & Bottleneck Audit

**Hard Validation Rules:**
- Every activity has **exactly one `A` (Accountable)** and **at least one `R` (Responsible)**.
- Flag any activity with **> 3 `C` (Consulted)** as a `[DECISION BOTTLENECK]`.
- Flag any role holding **`A` on > 4 activities** as `[OVERLOAD RISK]`.
- Flag any listed stakeholder with zero assignments as `[UNNEEDED / MISSING ROLE]`.
- **Authority Critique:** Explicitly audit whether every `A` role actually holds real organizational budget/approval authority to be held accountable; flag mismatches.

---

## 3. Stakeholder Conflict Resolution

**Output Contract:**
1. **Underlying Needs:** Separate stated position from true business/KPI need for both parties.
2. **3 Resolution Options:** Span Compromise, Phased Delivery, and Scope/Architecture Adjustment — state **Who Gains | Who Concedes | Project Impact (Cost/Time/Risk)** for each.
3. **Recommended Lead Option & Framing:** Which option to present first and tailored framing for Party A vs. Party B.
4. **Facilitation Talking Points:** Neutral, non-defensive phrasing for the live alignment session.

---

## 4. Prioritization (MoSCoW / RICE / WSJF)

Select framework by context:
- **MoSCoW (Release / Fixed-Deadline Scope Control):** Output `ID | Requirement | Priority (Must/Should/Could/Won't) | Non-Tautological Rationale (WHY, not category definition) | Blocks/Dependencies | Risk of Deferral`. Always add a **Must-Have Descope Plan**: which `Must` items can be slimmed into a smaller Phase-1 slice if budget or deadline is cut by 30%.
- **RICE / WSJF (Multi-Initiative Roadmap Ranking):** Score `Reach × Impact × Confidence ÷ Effort` (RICE) or `(User Value + Time Criticality + Risk Reduction) ÷ Job Size` (WSJF), expose all scoring assumptions, and flag rank-sensitive assumptions.

---

## 5. Tool-Verified Financial Business Case (CFO-Ready)

> **MANDATORY TOOL RULE:** Execute `python <skill_dir>/scripts/financial_case_calc.py` (`python3` on macOS/Linux) with the case parameters to compute all numbers. Never rely on unverified mental math when shell/Python is available. Whenever rollout is gradual (e.g., Shadow Mode → Canary → Full Adoption), explicitly pass `--ramp-months` or `--ramp-curve` (e.g., `--ramp-curve 25,60,100`), separate fixed vs. usage-scaled costs via `--monthly-opex` + `--variable-opex`, and pass `--leakage-stress` whenever automation carries error/fraud exposure.

**Required Financial Outputs:**
1. **Cashflow & Timeline Model:** Separate **Build/CAPEX phase**, **Ramp-Up / Adoption phase** (if applicable), and **Steady-State Operations/OPEX phase**. State horizon explicitly (e.g., 24 months from T0 = 3m build + 21m ops; optionally include 24m post-go-live reference).
2. **Core Metrics Table (from script):**
   - Gross Benefit, CAPEX, Cumulative OPEX, **TCO (CAPEX + OPEX)**, **Net Benefit**
   - **ROI on TCO** (primary for AI/SaaS/IT where OPEX dominates) AND **ROI on CAPEX** (reference)
   - **Simple Payback** (from T0 & Go-Live) AND **Discounted Payback** (when WACC > 0)
   - **NPV** & **Annualized IRR** (when discount rate / cashflow sign change applies)
   - **Break-Even Threshold** (minimum steady-state monthly effectiveness/volume to cover OPEX and to break even over horizon)
3. **4-Way Sensitivity & Stress Matrix (Mandatory):**
   - Base Case
   - Downside A: **-30% Benefits** (specify relative vs. absolute if percentage-based!)
   - Downside B: **+30% Costs (CAPEX & OPEX)**
   - Worst-Case Combined Stress: **-30% Benefits AND +30% Costs**
   - *(If AI/automation touches money/refunds)* **Leakage-Adjusted Case:** explicitly model error/fraud leakage cost against net monthly savings!
4. **Hard Savings vs. Soft Savings Audit:** Call out what operational action is required (headcount reallocation, vendor contract reduction, avoided hiring) so projected savings hit actual P&L.
5. **30-Second CFO Executive Summary:** One paragraph (<= 90 words) with Go / Conditional-Go / No-Go verdict + top 2–3 release gates, followed by **Finance Validation Assumptions**.

---

## 6. Executive & Stakeholder Communication Playbook

Apply **BLUF (Bottom Line Up Front)** and **RAG Status** (Red/Amber/Green with explicit thresholds):
- **Status Update Email (< 250 words):** Lead with what the executive cares about in the first 2 sentences (Status + Decision Needed). For pending decisions, present options + **your recommendation + 1-sentence rationale**. Quantify every risk (`"2-week slip to Q2 launch"`, never `"potential timeline impact"`). Close with 1 primary next step + owner.
- **Quick Slack/Teams Message (< 100 words):** Greeting → Deadline + exact ask in sentence 1 → 1–2 lines context → zero padding.
- **Technical-to-Business Translation (< 200 words):** Zero jargon. Structure: (1) Business impact, (2) Decision/action needed, (3) Cost of inaction, (4) Options with business pros/cons.

---

## 7. Buy vs. Build & Weighted RFP Vendor Evaluation

**When:** Evaluating whether to build in-house, buy SaaS/COTS, or select among competing enterprise vendors.

**Output Contract:**
1. **3-Year / 5-Year TCO Comparison (`Buy` vs. `Build` vs. `Hybrid`):** Include licensing, custom integration engineering, data migration, internal support headcount, annual price escalation, and **Vendor Exit / Switching Cost (Lock-in Risk)**. Verify totals via `financial_case_calc.py`.
2. **Weighted RFP Evaluation Matrix:**
   | Criterion Category | Weight (%) | Mandatory Pass/Fail Gate? | Vendor A (1–5) | Vendor B (1–5) | Build In-House (1–5) | Evidence / Notes |
   | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
   *(Typical weights: Core Functional Fit 30%, Integration/API & Data Portability 20%, Security/Compliance 20%, TCO & Commercial Terms 20%, Implementation Speed & Support SLA 10%.)*
3. **Scripted Demo & Proof-of-Value Scenarios:** Define 3–5 concrete edge-case scenarios every vendor MUST demonstrate live (preventing polished sales slideware from hiding gaps).
4. **Recommendation & Contract Guardrails:** Winner + top 3 contractual protections (SLA credits, data export format on termination, price-cap renewal clause).
