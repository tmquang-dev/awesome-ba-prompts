# Changelog

All notable changes to **BA Copilot Pro** are documented in this file.

## [2.2.0] - 2026-12-11 (Hardening Release)
### Fixed
- **`check_traceability.py`**: Distinguished cross-reference tables (RTM, Benefit Realization, Decision/State tables) from canonical declaration tables so Playbook 07 RTMs never trigger false Duplicate ID errors; tightened strict directional downstream coverage (ignoring casual `PROSE`/`ASM`/`RISK` mentions and adding `NFR`/`EVAL` coverage checks); upgraded User Story AC verification from file-level to per-story section/trace mapping (eliminating empty-`Feature` and multi-story masking false passes); fixed `->` arrow bypassing `THRESHOLD_HINT`, added `easy`/`efficient`/`secure`/`scalable`/`reliable`/`real-time` vague words, supported alphanumeric/slice IDs (`FR-B2B-001`, `US-001a`), and added Vietnamese/non-ASCII Mermaid label & node-ID checks.
- **`financial_case_calc.py`**: Fixed `capex=0` early-return bug that falsely reported `0.0m` payback for unprofitable SaaS projects or early-ramp negative cashflows; added strict non-negative CLI input validation, `--variable-opex` ramp scaling, `Tail Risk (Combined + Leakage)` stress column, `(>Horizon)` warning markers, widened negative IRR bounds, and full NPV/IRR/Payback/Leakage in `--post-golive-ref`.
- **Examples**: Eliminated linter-gaming on `AC-REB-004` by adding genuine `AC-REB-005` for tier nudges, added missing `Treasury Ops` to RACI, closed dead-end state `ADJUSTMENT_REQUIRED`, nailed down exact Cliff tier-drop clawback (`-$5,000.00`), fixed `BR-PAY-002` free-quota race condition, added distinct-key parallel concurrency `AC-PAY-004`, split sync vs. async webhook scenarios, and added `CANCELLED` state.
- **Data Leakage & Consistency**: Stripped benchmark-specific local figures and regional payment-rail examples from playbooks, unified Blocking Decisions caps (`<= 3` Story / `<= 5` BRD & CR), added missing `--strict` flags in Playbooks 02/05, corrected `--leakage-stress` in Playbook 06, standardized `[TRACKER]`/`[DESIGN]` provenance tags, fixed `LICENSE` copyright holder, synced `7 playbooks / 5 templates` and `v2.2` across all docs/installers.
### Added
- **Rigor Tiers (`Lite / Standard / Enterprise`)** in `SKILL.md` to prevent spec bloat on small stories.
- **Enterprise BA Depth**: Buy vs. Build & Weighted RFP Evaluation (Playbook 04 §7), Analytics Events/Telemetry, Domain Glossary, RBAC Matrix, RTBF vs. Financial Audit Immutability (Playbook 02), RAG ACL/Freshness, HITL Queue/Automation-Bias Defense & Multi-Tool Agent Rollback (Playbook 06), Data Profiling, Zero-Downtime Dual-Write Migration, OCM, Living Docs Baseline Versioning (Playbook 07), and 100-pt A–F Grading Rubric + SQL/Metrics interview probes (`ba-career-coach`).
- **Templates**: Dedicated `templates/ai_feature_spec.md` and `templates/uat_migration_pack.md`.
- **Hygiene, CI & OOD Evals**: Added `.gitignore`, `__pycache__` stripping & missing-arg guards in installers, `windows-latest` CI job, 26 hardened unit tests, and fresh Out-of-Distribution (OOD) v2.2 evals with inspectable raw outputs under `evals/outputs/`.

## [2.1.0] - 2026-12-11
### Added
- **Playbook 07 (`07_uat_migration_release.md`)**: Complete end-of-lifecycle BA coverage — Data Migration & Cut-Over specs, UAT Test Plans & Business Sign-Off, Defect Severity Triage (`S1–S4`), Requirements Traceability Matrix (RTM), Go/No-Go Release Readiness, and 30/60/90-day Post-Launch Benefit Realization.
- **Anti-Order-Taker Gate** (`Playbook 01 §0`): Problem Statement vs. Solution Jump, Impact Mapping / JTBD, Cost of Doing Nothing, and `$0` process-first alternative checks.
- **Cross-System Integration Field Mapping & Enterprise NFR Taxonomy** (`Playbook 02 §6–7`): Source → Transform → Target → Retry/DLQ mapping, WCAG 2.1 AA Accessibility, RTO/RPO Disaster Recovery, Multi-Currency/FX/i18n.
- **Model Drift, Provider Deprecation & Multi-Model Fallback SLA** (`Playbook 06`).
- **Financial Calculator v2.1 (`financial_case_calc.py`)**: Adoption ramp-up modeling (`--ramp-months` linear & `--ramp-curve` custom percentages), **Discounted Payback**, and **Annualized IRR**.
- **Traceability Linter v2.1 (`check_traceability.py`)**: Directional downstream coverage verification (catches lateral-only `FR` references and `US` missing `AC`), plus automated **Mermaid syntax hazard detection** (HTML tags, literal `\n`, unquoted special characters).
- **Automated Test Suite & CI**: `tests/test_scripts.py` (`unittest`, zero dependencies) and `.github/workflows/verify.yml`.
- **OSS Governance & International Guides**: `CONTRIBUTING.md`, `CHANGELOG.md`, bilingual English/Vietnamese `docs/USAGE_GUIDE.md` and `docs/PROMPT_COOKBOOK.md`, English translations in `evals/scenarios.md`.

## [2.0.0] - 2026-12-11
### Changed
- Re-architected from a static 43-prompt chatbot library into an open-standard (`agentskills.io`) **Universal Multi-Agent Business Analysis OS** (`skills/ba-copilot-pro/` + `skills/ba-career-coach/`).
- Added 6 Agentic Playbooks (including **Playbook 06: AI & LLM Product Feature BA**), 3 structural templates, 2 deterministic Python verification scripts, cross-platform installers (`install/install.sh` & `install/install.ps1`), and native plugin manifests for Claude Code, OpenAI Codex, and AAIF `.agents`.
- Verified with controlled RED–GREEN subagent pressure evaluations (`evals/red_green_verification_report.md`).
- Rewrote both reference examples in international English, fixing legacy Fintech timeout auto-refund and unapplied self-critique defects.

## [1.0.0] - 2026-08-17
### Added
- Initial release with 43 BAvolta-inspired BA prompt templates across 10 reference modules and Mermaid diagram prompts.
