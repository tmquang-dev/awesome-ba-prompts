# 🚀 BA Copilot Pro v2.2 — Universal Multi-Agent Business Analysis OS

> **Language:** **English** | [Tiếng Việt](README.vi.md)

[![Version: 2.2 Hardened](https://img.shields.io/badge/Version-2.2%20Hardened-blue.svg)](CHANGELOG.md)
[![Spec: agentskills.io](https://img.shields.io/badge/Standard-agentskills.io-purple.svg)](https://agentskills.io)
[![Agents: Claude | Codex | Cursor | Copilot | Gemini | OpenCode](https://img.shields.io/badge/Agents-Claude%20%7C%20Codex%20%7C%20Cursor%20%7C%20Copilot%20%7C%20Gemini%20%7C%20OpenCode-00b894.svg)](#-quick-install-for-any-ai-agent)
[![CI: Python Tests + Traceability](https://img.shields.io/badge/CI-Unit%20Tests%20%2B%20Strict%20Linter-brightgreen.svg)](.github/workflows/verify.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

> **An open-standard ([`agentskills.io`](https://agentskills.io)) Agentic Business Analysis Operating System for Business Analysts, Product Owners, Product Managers, and Solution Architects.**  
> Built for **Claude Code, OpenAI Codex, Cursor, GitHub Copilot, OpenCode, Gemini CLI, Antigravity** — and **ChatGPT / Claude.ai Web Projects**. Works in **any user language** automatically (English, Vietnamese, Japanese, German, Spanish, etc.).

📚 **Start here after installing:** **[Complete Usage Guide](docs/USAGE_GUIDE.md)** · **[35+ Prompt Cookbook](docs/PROMPT_COOKBOOK.md)** · **[RED–GREEN Benchmark Report](evals/red_green_verification_report.md)** · **[Changelog](CHANGELOG.md)**

---

## ⚡ Quick Install (For Any AI Agent)

### Option 1: 1-Line Universal CLI *(Recommended)*
Works with **Claude Code, Codex, Cursor, GitHub Copilot, OpenCode, Gemini CLI, Windsurf, Antigravity**:
```bash
npx skills add tmquang-dev/awesome-ba-prompts
```

### Option 2: Claude Code Native Plugin Marketplace
```text
/plugin marketplace add tmquang-dev/awesome-ba-prompts
/plugin install ba-copilot-pro@awesome-ba-prompts
```

### Option 3: No Node.js? Use Cross-Platform Installers
```bash
git clone https://github.com/tmquang-dev/awesome-ba-prompts.git
cd awesome-ba-prompts
```

- **macOS / Linux:**
  ```bash
  ./install/install.sh                        # Default: ~/.agents/skills/ (cross-agent standard)
  ./install/install.sh --target detect --link # Auto-detect all installed agents & symlink
  ./install/install.sh --target claude        # Or: codex | cursor | copilot | gemini | opencode | all
  ./install/install.sh --project /path/to/app # Install into a shared team repo (.agents/skills/)
  ```
- **Windows (PowerShell 5.1 & 7+):**
  ```powershell
  .\install\install.ps1                        # Default: %USERPROFILE%\.agents\skills\
  .\install\install.ps1 -Target detect -Link   # Auto-detect all installed agents & create junctions
  .\install\install.ps1 -Target claude         # Or: codex | cursor | copilot | gemini | opencode | all
  .\install\install.ps1 -Project "C:\path\app" # Install into a shared team repo (.agents\skills\)
  ```

### Option 4: ChatGPT Projects / Claude.ai Web UI
1. Create a **Project** in ChatGPT or Claude.ai.
2. Paste [skills/ba-copilot-pro/SKILL.md](skills/ba-copilot-pro/SKILL.md) into **Project Instructions**.
3. Upload [skills/ba-copilot-pro/playbooks/](skills/ba-copilot-pro/playbooks/) and [skills/ba-copilot-pro/templates/](skills/ba-copilot-pro/templates/) into **Project Files**. *(Optional: upload `scripts/financial_case_calc.py` with Code Interpreter enabled!)*

---

## 🎯 3-Minute Quickstart & Top 6 Ready-to-Use Prompts

Open a **new session** in your AI agent and paste any of these short starters (replace `[...]` with your context — you can write in **any language**):

| Goal | Copy-Paste Starter Prompt |
| :--- | :--- |
| **1. Guided Discovery (Vague Idea)** | `"I want to build [1-sentence idea]. Do NOT draft yet — run a Guided Discovery interview (1–2 questions/turn with recommended A/B/C options) to lock scope and rules."` |
| **2. Urgent Sprint User Story** | `"Write an Agent-Ready User Story + Gherkin AC for [feature & limits]. Urgent for Sprint Planning — ship the full draft now with danger-rated assumptions and <=3 blocking A/B/C decisions."` |
| **3. Brownfield Change Request** | `"Inspect the current codebase/schemas in this repo and run a 6-dimension Change Request Impact Analysis for [describe CR]. Include rollback triggers, 3 delivery options, and a BLUF email (<250w)."` |
| **4. CFO ROI Business Case** | `"Build a CFO business case for [project]: CAPEX [X] (build [N]m), OPEX [Y]/mo, benefit [Z]/mo from Month [M] with ramp curve [25,60,100%], [24]m horizon, WACC [10%]. Run financial_case_calc.py with Discounted Payback, IRR, sensitivity & Hard vs. Soft savings audit."` |
| **5. AI / LLM Feature Spec** | `"Write an Agent-Ready spec for an AI feature: [description]. Enforce LLM vs. Deterministic Rule Engine boundary, Routing Decision Table, EVAL contract, Prompt Injection Gherkin AC, and peak-surge token caps."` |
| **6. Migration, UAT & Go-Live** | `"Generate a Data Migration spec, UAT Execution Pack (Entry/Exit criteria + S1–S4 triage), full RTM, Go/No-Go checklist, and 30/60/90-day KPI audit plan from docs/ba/."` |

👉 **Need more?** See **[docs/USAGE_GUIDE.md](docs/USAGE_GUIDE.md)** (6-Stage End-to-End Pipeline, Rigor Tiers, Brownfield tips, Web UI, FAQ) and **[docs/PROMPT_COOKBOOK.md](docs/PROMPT_COOKBOOK.md)** (**35+ Copy-Paste Starters & Multi-Step Combos**).

---

## 🌟 Why v2.2? (Chatbot Prompts vs. Hardened Agentic BA OS)

| Dimension | v1.0 (Static Prompt Library) | v2.2 (Universal Hardened Agentic BA OS) |
| :--- | :--- | :--- |
| **Portability & Context Budget** | Single-runtime focus; bloated trigger description risked context eviction. | Open **`agentskills.io`** spec (~70-line router), Claude/Codex/AAIF manifests, Rigor Tiers (`Lite/Standard/Enterprise`), zero local tool/skill lock-in. |
| **Grounding & Brownfield** | Required manual copy-pasting (`[Paste notes/schema]`). | **Workspace-First**: inspects code, schemas, API routes, docs, and connected MCPs/CLIs before asking or assuming; tags provenance (`[CODE]`, `[CONFIRMED]`, `[ASSUMPTION]`). |
| **Clarification UX** | Asked 5–7 long open-ended questions even when urgent. | **Adaptive Discovery**: 1–2 questions with A/B/C defaults in discovery mode; instant complete draft + Danger-Rated Assumptions in urgent mode. |
| **Specification Rigor** | Narrative prose + performative self-critique; missed concurrency & reconciliation traps. | **Agent-Ready Specs**: Traceability IDs (`OBJ → FR → BR → US → AC → NFR/EVAL`), **Decision Tables**, **State Transition Matrices**, **Constraints Matrices**, and inline **3-Lens Adversarial Audit**. |
| **Math & Consistency** | Mental arithmetic for ROI; manual cross-checking. | Deterministic **Python 3 scripts** (stdlib only) for 0% arithmetic drift and automated traceability/ambiguity linting. |
| **2026+ AI Product BA** | No coverage for AI/LLM features; fragile Mermaid syntax. | Dedicated **Playbook 06 for AI/LLM features** (Eval Gates, Prompt Injection, Circuit Breakers, Token Surge), syntax-safe Mermaid, and standalone `.html` clickable prototypes. |
| **Zero-Overhead Career Prep** | Bundled CV/interview coaching into project delivery skill. | Split into companion skill **`ba-career-coach`** (`disable-model-invocation: true`, **0 background tokens**). |

---

## 📂 Repository Architecture

```text
awesome-ba-prompts/
├── README.md                                  # English overview (default)
├── README.vi.md                               # Vietnamese overview
├── CHANGELOG.md                               # Semantic release history
├── CONTRIBUTING.md                            # Contribution & local verification guide
├── LICENSE                                    # MIT
├── .github/workflows/verify.yml               # GitHub Actions CI (unittest, linter, installer checks)
├── docs/                                      # Human-facing guides (zero agent token overhead!)
│   ├── USAGE_GUIDE.md                         # Complete 7-part operational guide (EN)
│   ├── PROMPT_COOKBOOK.md                     # 35+ Agentic Prompt Starters & Combos (EN)
│   └── vi/                                    # Complete Vietnamese guides & cookbook
├── .claude-plugin/                            # Claude Code plugin & marketplace manifests
├── .codex-plugin/                             # OpenAI Codex plugin manifest
├── .agents/plugins/                           # AAIF open marketplace manifest
├── install/                                   # install.sh (macOS/Linux) & install.ps1 (Windows)
├── skills/                                    # Standard `agentskills.io` & `npx skills add` root
│   ├── ba-copilot-pro/
│   │   ├── SKILL.md                           # Compact SDO router & Core Operating Contract
│   │   ├── playbooks/                         # 7 full-lifecycle Agentic SOPs (Progressive Disclosure)
│   │   │   ├── 01_discovery_elicitation.md
│   │   │   ├── 02_specs_stories_rules.md
│   │   │   ├── 03_process_visuals_prototypes.md
│   │   │   ├── 04_strategy_finance_governance.md
│   │   │   ├── 05_audit_safeguards_impact.md
│   │   │   ├── 06_ai_feature_ba.md
│   │   │   └── 07_uat_migration_release.md
│   │   ├── templates/                         # 5 structural output contracts (Story, BRD, CR, AI, UAT/Migration)
│   │   ├── scripts/                           # Zero-dependency Python 3 verification scripts
│   │   │   ├── financial_case_calc.py         # ROI, Simple/Discounted Payback, IRR, NPV, Ramp-Up, 4-Way Sensitivity
│   │   │   └── check_traceability.py          # Directional coverage, US->AC check, ambiguity & Mermaid safety linter
│   │   └── examples/                          # 2 gold-standard specs (45/45 IDs pass --strict)
│   └── ba-career-coach/
│       └── SKILL.md                           # Companion career coaching skill (0 context load)
├── tests/                                     # Automated Python unit & repo-integrity suite
│   └── test_scripts.py
└── evals/                                     # Public RED–GREEN pressure tests & proof report
```

---

## 📚 7 Full-Lifecycle Agentic Playbooks

1. **[01_discovery_elicitation.md](skills/ba-copilot-pro/playbooks/01_discovery_elicitation.md):** **Anti-Order-Taker Problem Framing** (JTBD/Impact Mapping, Cost of Doing Nothing, `$0` process alternatives), stakeholder intel & silent-stakeholder detection, Guided Discovery (A/B/C), 60-min workshops, roleplay, multimodal notes → REQs + BLUF summary (`<350w`), 1-page elicitation plans.
2. **[02_specs_stories_rules.md](skills/ba-copilot-pro/playbooks/02_specs_stories_rules.md):** Agent-Ready User Stories (INVEST + SPIDR + Decision Tables + State Matrices + Constraints Matrices + Gherkin AC), full BRD/PRD specs, Business Rules, codebase-aware Data Dictionaries, **Cross-System API/Event Field Mapping (`Source → Transform → Target → DLQ`)**, and **Enterprise NFR Checklist** (WCAG 2.1 AA, RTO/RPO, Multi-Currency/FX/i18n).
3. **[03_process_visuals_prototypes.md](skills/ba-copilot-pro/playbooks/03_process_visuals_prototypes.md):** Brownfield As-Is extraction from code (`[CODE-DRIFT]`), BPMN-ready structures, As-Is → To-Be redesign, 5 Whys RCA, Day-1 Operations SOPs, syntax-safe Mermaid visuals, UI design gap reviews, and standalone `.html` clickable prototypes.
4. **[04_strategy_finance_governance.md](skills/ba-copilot-pro/playbooks/04_strategy_finance_governance.md):** Stakeholder Maps & Influence Analysis, RACI Bottleneck & Authority Audits, Conflict Mediation, MoSCoW / RICE / WSJF prioritization, tool-verified CFO Business Cases (Ramp-Up, Discounted Payback, IRR, NPV), and BLUF/RAG executive communications.
5. **[05_audit_safeguards_impact.md](skills/ba-copilot-pro/playbooks/05_audit_safeguards_impact.md):** Codebase-aware 6-dimension Change Request Impact Analysis (with rollback triggers & 3 delivery options), 3-Lens Adversarial Spec Audits, unsoftened Assumptions Audits (`L×I / 25`), Scope Creep detection, Risk Registers, Sprint/Retro support, and 12-month Solution Pre-Mortems.
6. **[06_ai_feature_ba.md](skills/ba-copilot-pro/playbooks/06_ai_feature_ba.md):** Production BA for AI/LLM features — Iron Rule separating LLM from Deterministic Policy Rule Engines, AI Routing Decision Tables, Asymmetric Confusion Matrices & Golden Eval Contracts (`EVAL-###`), Shadow → Canary → Circuit Breaker, Prompt Injection/Smurfing/PII guardrails, Model Drift/Deprecation SLAs, and peak-surge Token Economics.
7. **[07_uat_migration_release.md](skills/ba-copilot-pro/playbooks/07_uat_migration_release.md):** End-of-lifecycle BA execution — Legacy Data Migration & Cut-Over specifications (`0.00` variance dry-run gate), UAT Execution Pack (Entry/Exit criteria, `S1–S4` defect triage, Business Sign-Off), full Requirements Traceability Matrix (`RTM`), Go/No-Go Release Readiness, and 30/60/90-day Post-Launch Benefit Realization audits.

---

## 🧪 Deterministic Verification Tools

### 1. CFO Business Case Calculator (`financial_case_calc.py`)
```bash
python3 skills/ba-copilot-pro/scripts/financial_case_calc.py \
  --capex 150 --build-months 3 --horizon-months 24 \
  --monthly-benefit 75 --monthly-opex 15 --variable-opex 5 \
  --ramp-curve 25,60,100 --leakage-stress 15 --discount-rate 0.10 \
  --currency "k USD" --post-golive-ref
```
Outputs verified Markdown or JSON covering **Base Case**, **Adoption Ramp-Up (Fixed + Variable OPEX)**, **Benefit -30%**, **Cost +30%**, **Combined Stress**, **Leakage Stress**, **Tail Risk (Combined + Leakage)**, **ROI (TCO & CAPEX)**, **Simple & Discounted Payback**, **Annualized IRR**, **NPV**, and **Break-Even Thresholds**.

### 2. Directional Traceability, Ambiguity & Mermaid Linter (`check_traceability.py`)
```bash
python3 skills/ba-copilot-pro/scripts/check_traceability.py --strict skills/ba-copilot-pro/examples
```
Detects **duplicate IDs**, **broken references**, **directional downstream coverage gaps** (catches lateral-only `FR` refs and `US` missing `AC`), **unmeasured vague language**, and **Mermaid syntax hazards** — verified automatically in [GitHub Actions CI](.github/workflows/verify.yml) alongside `python3 -B -m unittest discover -s tests -v`.

### 3. Empirical Verification & Automated Test Suite
Verified across **5 end-to-end pressure scenarios** (3 controlled RED–GREEN cross-language A/B scenarios + 2 clean Out-of-Distribution English `v2.2` scenarios with inspectable raw outputs covering Healthcare HIPAA EHR Migration/RTM and B2B Logistics Anti-Order-Taker/Ramp-Up Finance) plus **26 automated unit & repo-integrity tests**. Read the full evidence and methodology in [evals/red_green_verification_report.md](evals/red_green_verification_report.md).

---

## 🎓 Companion Skill: `ba-career-coach`

Invoke explicitly via `/ba-career-coach` for BA CV translation, live realistic mock interviews with debriefs, domain practice cases with stakeholder roleplay, concept analogies, and harsh Senior BA portfolio grading (`A–F`) — separated cleanly at [skills/ba-career-coach/SKILL.md](skills/ba-career-coach/SKILL.md) with zero background token cost.

---

## 🤝 Author, Inspiration & License

- **Author & v2.x Architecture:** [Quang](https://github.com/tmquang-dev)
- **Original v1.0 Inspiration:** 43 BA prompts by [BAvolta.com](https://bavolta.com)
- **License & Contributing:** [MIT License](LICENSE) — see [CONTRIBUTING.md](CONTRIBUTING.md) and [CHANGELOG.md](CHANGELOG.md).
