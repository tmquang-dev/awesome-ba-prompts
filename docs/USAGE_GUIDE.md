# BA Copilot Pro v2.2 — Complete Usage Guide

> **Language:** **English** | [Tiếng Việt](vi/USAGE_GUIDE.md)  
> **Companion Reference:** [Prompt Cookbook (35+ Ready-to-Use Starters)](PROMPT_COOKBOOK.md)

This guide shows you how to get 100% value out of `ba-copilot-pro` v2.2 across **Claude Code, OpenAI Codex, Cursor, GitHub Copilot, OpenCode, Gemini CLI, Antigravity**, and **ChatGPT / Claude Web Projects**.

---

## 1. First 3 Minutes: Confirm the Skill Is Active

After installing (see [README](../README.md)), open a **new agent session** and run a quick smoke test:

> `"Draft a quick User Story + Gherkin AC for wallet-to-bank withdrawal (max $5,000/day). Urgent for Sprint Planning in 15 minutes — ship the full draft now without asking many questions."`

### 4 Signs `ba-copilot-pro` v2.2 Actually Fired (vs. Vanilla Zero-Shot)
1. **Traceable IDs everywhere:** `US-###`, `BR-###`, `NFR-###`, `AC-###`, `ASM-###`.
2. **Deterministic tables instead of prose:** A prioritized **Decision Table**, a **State Transition Matrix** (including ambiguous bank timeout → `PENDING_RECONCILIATION`, never auto-refund!), and a **Constraints Matrix** (Idempotency, Concurrency, RBAC, Non-Goals).
3. **Honest sizing & danger-rated assumptions:** An **INVEST + SPIDR Slicing Flag** if oversized, plus an **Assumptions Table scored `L×I / 25`** with `<= 3` A/B/C blocking decisions.
4. **Tool-verified math:** When you ask for a Business Case (ROI/Payback/NPV), the agent actually executes `financial_case_calc.py` instead of guessing mental arithmetic.

### Forcing Activation (If Your Agent Didn't Auto-Trigger)
- Slash command (Claude Code / Antigravity / Cursor / Codex): `/ba-copilot-pro <your request>`
- Explicit natural-language cue: `"Use the ba-copilot-pro skill to..."`
- Career coaching companion skill (always user-invoked to keep 0 background context cost): `/ba-career-coach <your request>`

---

## 2. Master the 2 Interaction Modes

`ba-copilot-pro` v2.2 automatically adapts its interviewing style and **Rigor Tier (`Lite` / `Standard` / `Enterprise`)** based on your intent — you can steer it explicitly with one phrase:

| Mode | When to Use | How to Trigger | What the Agent Does |
| :--- | :--- | :--- | :--- |
| **Guided Discovery Mode** | Vague idea, early discovery, complex domain rules you haven't decided yet. | *"Don't draft yet — interview me step by step (1–2 questions with A/B/C options)."* | Asks **1–2 targeted questions per turn** with concrete **A / B / C recommended defaults** and posts a rolling `[CONFIRMED]` recap every 2 turns before synthesizing the spec. |
| **Urgent / Ship-Now Mode** | Sprint Planning in 15 minutes, executive ask, or you want a strong v1 draft immediately to critique. | *"Urgent — skip the interview and ship the full draft now with danger-rated assumptions."* | Ships the **complete structured deliverable immediately**, surfaces every assumption scored `L×I / 25`, and leaves at most **`<= 3` blocking A/B/C decisions** for User Stories (or **`<= 5`** for full BRDs/CRs). |

---

## 3. End-to-End Delivery Pipeline (Chaining All 7 Playbooks)

Instead of isolated one-off prompts, chain all 7 playbooks inside a single project folder (`docs/ba/`) so every ID traces cleanly from Business Objective → UAT Sign-Off → Post-Launch KPI Audit:

```mermaid
flowchart LR
    D1["1. Framing & Discovery (Playbook 01)"] --> D2["2. Process & Prototype (Playbook 03)"]
    D2 --> D3["3. BRD, Mapping & AI Spec (Playbook 02 & 06)"]
    D3 --> D4["4. Stories & Ramp-Up ROI (Playbook 02 & 04)"]
    D4 --> D5["5. Audit & Pre-Mortem (Playbook 05)"]
    D5 --> D6["6. Migration, UAT & Release (Playbook 07)"]
```

1. **Stage 1 — Problem Framing & Discovery (`Playbook 01`):** Validate the underlying business problem & `$0` alternatives first, then ingest meeting transcripts/notes/whiteboards into `docs/ba/01-discovery.md` (`[CONFIRMED]`, `[INFERRED]`, `[ASSUMPTION]`, `[CONFLICT]`) + BLUF summary (`<350w`).
2. **Stage 2 — As-Is/To-Be & Prototype (`Playbook 03`):** Inspect existing code (flagging `[CODE-DRIFT]`), map To-Be BPMN + safe Mermaid diagrams, and generate a clickable `.html` prototype for stakeholder alignment.
3. **Stage 3 — Agent-Ready BRD, Integration Mapping & AI Spec (`Playbook 02` + `Playbook 06`):** Synthesize `docs/ba/03-brd.md` with `OBJ/FR/BR`, Decision Tables, State Matrices, API Field Mapping (`Source → Transform → Target`), Enterprise NFRs (WCAG, RTO/RPO, Multi-Currency), and AI `EVAL-###` gates.
4. **Stage 4 — Slicing, Stories & CFO Business Case (`Playbook 02` + `Playbook 04`):** Slice Epics via SPIDR into `docs/ba/04-stories.md` with Gherkin ACs + Constraints Matrices; run `financial_case_calc.py` with `--ramp-curve` (Discounted Payback + IRR + 4-way sensitivity).
5. **Stage 5 — Adversarial Audit & Pre-Mortem (`Playbook 05` + `check_traceability.py`):** Run `check_traceability.py --strict docs/ba` (verifying directional coverage, US-to-AC coverage, ambiguity, and Mermaid safety) + 3-Lens Adversarial Audit + 12-Month Pre-Mortem.
6. **Stage 6 — Data Migration, UAT & Benefit Realization (`Playbook 07`):** Author Data Migration & Cut-Over specs, UAT Execution Pack (`S1–S4` defect triage + Business Sign-Off), RTM, Go/No-Go checklist, and 30/60/90-day KPI audit plan.

---

## 4. Context Power-Ups (How to Unlock Senior-BA Output)

### A. Brownfield / Codebase-First Analysis (80% of Real BA Work)
Open your agent **inside the actual software repository** and explicitly tell it to ground itself first:
- *"Read `prisma/schema.prisma`, `src/routes/refunds*`, and `docs/` first, then run a 6-dimension Change Request Impact Analysis for..."*
- *"Reverse-engineer the actual As-Is settlement workflow from `jobs/monthly_rebate.*` and flag any `[CODE-DRIFT]` against the policy doc in `docs/rebate-policy.md`."*

### B. Multimodal Input Ingestion
Attach messy real-world sources directly (most modern agents natively read images, PDFs, and text transcripts):
- Meeting transcripts (`.txt`, `.md`, `.vtt`), policy PDFs, whiteboard photos, legacy spreadsheet exports, or UI screenshots.

### C. Connected MCP / CLI Tools (Graceful Degradation)
- **If you have Jira / Linear / GitHub Issues / Figma MCP connected:** Share the issue key or Figma URL — the agent inspects real dependencies, Epic hierarchies, and UI frames (flagging missing Empty/Loading/Error states).
- **If you have NO MCPs connected:** Everything still works cleanly using local files, pasted context, standalone `.html` prototypes, and copy-ready Markdown artifacts.

### D. Running the 2 Python Verification Scripts Manually or in CI
Both scripts use **pure Python 3 standard library** (zero `pip install` needed):

```bash
# 1. Deterministic CFO Financial Model (Base + Ramp-Up Fixed/Variable OPEX + 4-Way Sensitivity + Leakage/Tail Risk + NPV + Discounted Payback + IRR)
python3 skills/ba-copilot-pro/scripts/financial_case_calc.py \
  --capex 150 --build-months 3 --horizon-months 24 \
  --monthly-benefit 75 --monthly-opex 15 --variable-opex 5 \
  --ramp-curve 25,60,100 --leakage-stress 15 --discount-rate 0.10 \
  --currency "k USD" --post-golive-ref

# 2. Automated Spec Traceability & Ambiguity Lint (Great as a CI / Pre-PR Gate!)
python3 skills/ba-copilot-pro/scripts/check_traceability.py --strict docs/ba
```

---

## 5. Basic Prompt vs. Power-User Prompt

You don't need 20-line prompt templates anymore — adding just **1–2 grounding cues** triples output precision:

| Task | Weak Prompt (Generic Output) | Power-User Prompt (Production-Ready Output) |
| :--- | :--- | :--- |
| **User Story** | *"Write a user story for order cancellation."* | *"Write a User Story + Gherkin AC for customer self-service order cancellation (allowed until carrier pickup; partial cancel blocked; refund to original method). Check `src/orders/state.ts` first. Urgent mode — ship full draft + <=3 blocking A/B/C decisions."* |
| **Change Request** | *"Analyze impact of changing monthly billing to annual."* | *"Inspect our billing schema and cron jobs in this repo, then run a 6-dimension Change Request Impact Analysis for adding annual prepaid billing alongside monthly. Include rollback triggers, 3 delivery options, and a BLUF executive email (<250w)."* |
| **Business Case** | *"Calculate ROI for our AI support bot."* | *"Build a CFO business case for an AI support bot: $120k CAPEX (3m build), $18k/mo OPEX, 40k tickets/mo at $2.50/ticket, 60% deflection from Month 4, 24m horizon, 10% WACC. Run the financial script with $10k/mo leakage stress and audit Hard vs. Soft savings."* |
| **Spec Review** | *"Review this BRD for issues."* | *"Audit `docs/ba/03-brd.md` through all 3 adversarial lenses (QA concurrency/boundaries, Tech Lead scale/rollback, Security/Fraud), run `check_traceability.py --strict`, and give drop-in rewrites for every Blocker/High defect."* |

---

## 6. Using `ba-copilot-pro` in Web UIs (ChatGPT Projects / Claude.ai)

If you don't use a CLI/IDE agent:
1. Create a **Project** in ChatGPT or Claude.ai.
2. Paste `skills/ba-copilot-pro/SKILL.md` into **Project Instructions**.
3. Upload all **7 files** from `skills/ba-copilot-pro/playbooks/` and all **5 files** from `skills/ba-copilot-pro/templates/` into **Project Files**.
4. **Pro Tip for Scripts & Prototypes on Web:**
   - Upload `skills/ba-copilot-pro/scripts/financial_case_calc.py` too and enable **Code Interpreter / Analysis** so ChatGPT/Claude executes the exact script!
   - Enable **Artifacts / Canvas** to preview generated Mermaid diagrams and standalone `.html` interactive prototypes live.

---

## 7. Troubleshooting & FAQ

| Issue | Fix |
| :--- | :--- |
| **Agent didn't activate the skill automatically** | Start a **new conversation** after installing (most agents scan skills on session startup). Or explicitly invoke `/ba-copilot-pro` or say *"Read and follow the `ba-copilot-pro` skill."* |
| **Agent asks too many clarifying questions when I'm in a hurry** | Add *"Urgent / Ship-Now mode — draft immediately with Danger-Rated Assumptions and <=3 A/B/C decisions."* |
| **Python script fails with `python: command not found` on macOS/Linux** | Use `python3` instead of `python` (Python 3.8+ required; zero external packages needed). |
| **Mermaid diagram fails to render in Notion/GitHub** | Ask the agent to re-check Playbook 03's **Syntax-Safe Mermaid Rules**: double-quote all node labels containing parentheses `()`, slashes `/`, colons `:`, or non-ASCII accents, and keep ASCII-only node IDs. |
| **How do I update to a newer version?** | Re-run `npx skills add tmquang-dev/awesome-ba-prompts`, or if installed with `--link`, simply run `git pull` inside your cloned repo. |
| **Does it work in languages other than English?** | **Yes!** Write your prompt in Vietnamese, Japanese, German, Spanish, French, etc. — `SKILL.md` enforces replying and authoring all deliverables in the user's language while keeping compact English instructions under the hood. |
