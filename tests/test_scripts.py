#!/usr/bin/env python3
"""
Hardened unit & repository-integrity test suite for BA Copilot Pro v2.2.
Pure Python standard library (unittest) — zero external dependencies.

Run from repo root:
    python3 -B -m unittest discover -s tests -v
"""

from __future__ import annotations

import json
import math
import pathlib
import re
import subprocess
import sys
import tempfile
import unittest

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRIPTS_DIR = REPO_ROOT / "skills" / "ba-copilot-pro" / "scripts"
EXAMPLES_DIR = REPO_ROOT / "skills" / "ba-copilot-pro" / "examples"
OOD_S4_PATH = REPO_ROOT / "evals" / "outputs" / "ood_scenario4_healthcare_migration.md"

sys.path.insert(0, str(SCRIPTS_DIR))
import financial_case_calc as fin  # noqa: E402
import check_traceability as trace  # noqa: E402


class TestFinancialCaseCalc(unittest.TestCase):
    def test_step_function_exact_metrics(self) -> None:
        res = fin.compute_scenario(
            name="Base",
            capex=1200,
            build_months=3,
            horizon_months=24,
            monthly_benefit=600,
            monthly_opex=180,
            discount_rate=0.10,
        )
        self.assertEqual(res.total_gross_benefit, 12600.0)
        self.assertEqual(res.tco, 4980.0)
        self.assertEqual(res.net_benefit, 7620.0)
        self.assertAlmostEqual(res.roi_on_tco_pct or 0.0, 153.01, places=2)
        self.assertAlmostEqual(res.payback_from_golive_months or 0.0, 2.86, places=2)
        self.assertAlmostEqual(res.payback_from_t0_months or 0.0, 5.86, places=2)
        self.assertFalse(res.payback_exceeds_horizon)
        self.assertFalse(res.discounted_payback_exceeds_horizon)
        self.assertAlmostEqual(res.npv or 0.0, 6719.84, places=2)
        self.assertGreater(
            res.discounted_payback_from_t0_months or 0.0,
            res.payback_from_t0_months or 0.0,
        )
        self.assertGreater(res.irr_annual_pct or 0.0, 100.0)

    def test_zero_capex_unprofitable_saas_never_pays_back(self) -> None:
        """Regression test for P0 bug: CAPEX=0 losing SaaS must return None payback, NOT 0.0."""
        res = fin.compute_scenario(
            name="Losing SaaS",
            capex=0,
            build_months=0,
            horizon_months=24,
            monthly_benefit=10,
            monthly_opex=100,
            discount_rate=0.10,
        )
        self.assertIsNone(res.payback_from_t0_months)
        self.assertIsNone(res.payback_from_golive_months)
        self.assertIsNone(res.discounted_payback_from_t0_months)
        self.assertEqual(res.net_benefit, -2160.0)

    def test_zero_capex_month1_breakeven_then_profitable_pays_back(self) -> None:
        """Regression test: CAPEX=0 with M1 breakeven (cf=0) and M2+ profit must NOT return None; front-loaded loss must return None."""
        ramp = fin.build_ramp_factors(0, [50.0, 100.0])
        # F1: build=0, M1 cf=0, M2+ cf=+100 -> never negative, profitable -> payback 0.0
        f1 = fin.compute_scenario(
            name="M1 Breakeven",
            capex=0,
            build_months=0,
            horizon_months=12,
            monthly_benefit=200,
            monthly_opex=100,
            ramp_factors=ramp,
        )
        self.assertEqual(f1.net_benefit, 1100.0)
        self.assertEqual(f1.payback_from_t0_months, 0.0)
        self.assertEqual(f1.payback_from_golive_months, 0.0)

        # F1b: build=2, build_opex=0, M3 cf=0, M4+ cf=+100 -> payback 2.0 from T0 / 0.0 from Go-Live
        f1b = fin.compute_scenario(
            name="M1 Breakeven Post Build",
            capex=0,
            build_months=2,
            horizon_months=12,
            monthly_benefit=200,
            monthly_opex=100,
            ramp_factors=ramp,
        )
        self.assertEqual(f1b.net_benefit, 900.0)
        self.assertEqual(f1b.payback_from_t0_months, 2.0)
        self.assertEqual(f1b.payback_from_golive_months, 0.0)

        # F1c: CAPEX=0, M1 windfall +120, steady-state -80/mo -> unsustainable -> None
        f1c = fin.compute_scenario(
            name="Unsustainable Spike",
            capex=0,
            build_months=0,
            horizon_months=12,
            monthly_benefit=100,
            monthly_opex=180,
            ramp_factors=fin.build_ramp_factors(0, [300.0]),
        )
        self.assertLess(f1c.net_benefit, 0.0)
        self.assertIsNone(f1c.payback_from_t0_months)

    def test_zero_capex_early_ramp_loss_recovers_accurately(self) -> None:
        """CAPEX=0 SaaS that loses money in Month 1 ramp-up must compute true recovery month (>1)."""
        # M1: 10% of 200 = 20 - 100 = -80 (cum -80)
        # M2: 50% of 200 = 100 - 100 = 0 (cum -80)
        # M3: 100% of 200 = 200 - 100 = +100 -> recovers 80/100 = 0.8 -> Payback = 2.80m
        ramp = fin.build_ramp_factors(0, [10.0, 50.0, 100.0])
        res = fin.compute_scenario(
            name="Ramped SaaS",
            capex=0,
            build_months=0,
            horizon_months=12,
            monthly_benefit=200,
            monthly_opex=100,
            ramp_factors=ramp,
        )
        self.assertAlmostEqual(res.payback_from_t0_months or 0.0, 2.80, places=2)

    def test_zero_capex_profitable_day_one_returns_zero_payback(self) -> None:
        res = fin.compute_scenario(
            name="Instant Win",
            capex=0,
            build_months=0,
            horizon_months=12,
            monthly_benefit=200,
            monthly_opex=50,
        )
        self.assertEqual(res.payback_from_t0_months, 0.0)

    def test_long_horizon_irr_no_overflow_or_zero_division(self) -> None:
        """Regression test: 15-25 year horizons must never raise ZeroDivisionError or OverflowError."""
        long_250 = fin.compute_scenario(
            name="250m Horizon",
            capex=5000,
            build_months=6,
            horizon_months=250,
            monthly_benefit=400,
            monthly_opex=150,
            discount_rate=0.08,
        )
        self.assertIsNotNone(long_250.npv)
        self.assertTrue(math.isfinite(long_250.npv or 0.0))
        self.assertIsNotNone(long_250.irr_annual_pct)

        high_irr_185 = fin.compute_scenario(
            name="185m High IRR",
            capex=10,
            build_months=0,
            horizon_months=185,
            monthly_benefit=500,
            monthly_opex=10,
            discount_rate=0.10,
        )
        self.assertIsNotNone(high_irr_185.npv)
        self.assertTrue(math.isfinite(high_irr_185.npv or 0.0))

    def test_fixed_and_variable_opex_ramp_scaling(self) -> None:
        ramp = fin.build_ramp_factors(0, [25.0, 60.0, 100.0])
        fixed_only = fin.compute_scenario(
            name="All Fixed",
            capex=1200,
            build_months=3,
            horizon_months=24,
            monthly_benefit=600,
            monthly_opex=180,
            monthly_variable_opex=0,
            ramp_factors=ramp,
        )
        split = fin.compute_scenario(
            name="Fixed+Variable",
            capex=1200,
            build_months=3,
            horizon_months=24,
            monthly_benefit=600,
            monthly_opex=60,
            monthly_variable_opex=120,
            ramp_factors=ramp,
        )
        self.assertLess(split.tco, fixed_only.tco)
        self.assertGreater(split.net_benefit, fixed_only.net_benefit)
        self.assertEqual(split.monthly_net_ops_steady, fixed_only.monthly_net_ops_steady)

    def test_payback_exceeds_horizon_flag(self) -> None:
        res = fin.compute_scenario(
            name="Slow Payback",
            capex=2000,
            build_months=3,
            horizon_months=12,
            monthly_benefit=200,
            monthly_opex=100,
            discount_rate=0.10,
        )
        self.assertTrue(res.payback_exceeds_horizon)
        self.assertTrue(res.discounted_payback_exceeds_horizon)
        self.assertAlmostEqual(res.payback_from_t0_months or 0.0, 23.0, places=2)

    def test_linear_ramp_months(self) -> None:
        factors = fin.build_ramp_factors(3, None)
        self.assertEqual(len(factors), 3)
        self.assertAlmostEqual(factors[0], 1 / 3, places=5)
        self.assertAlmostEqual(factors[1], 2 / 3, places=5)
        self.assertAlmostEqual(factors[2], 1.0, places=5)

    def test_negative_steady_state_never_pays_back(self) -> None:
        res = fin.compute_scenario(
            name="Unprofitable",
            capex=500,
            build_months=2,
            horizon_months=24,
            monthly_benefit=100,
            monthly_opex=150,
            discount_rate=0.10,
        )
        self.assertIsNone(res.payback_from_t0_months)
        self.assertIsNone(res.discounted_payback_from_t0_months)

    def test_cli_tail_risk_column_and_input_validation(self) -> None:
        proc = subprocess.run(
            [
                sys.executable, "-B",
                str(SCRIPTS_DIR / "financial_case_calc.py"),
                "--capex", "1200",
                "--build-months", "3",
                "--horizon-months", "24",
                "--monthly-benefit", "600",
                "--monthly-opex", "60",
                "--variable-opex", "120",
                "--ramp-curve", "25,60,100",
                "--leakage-stress", "100",
                "--discount-rate", "0.10",
                "--format", "json",
            ],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(proc.returncode, 0, msg=proc.stderr)
        payload = json.loads(proc.stdout)
        self.assertEqual(len(payload["scenarios"]), 6)
        self.assertIn("Tail Risk", payload["scenarios"][5]["name"])
        self.assertIn("discounted_payback_exceeds_horizon", payload["scenarios"][0])

        for bad_args in (
            ["--capex", "-100", "--horizon-months", "24", "--monthly-benefit", "50", "--monthly-opex", "10"],
            ["--capex", "100", "--horizon-months", "24", "--monthly-benefit", "50", "--monthly-opex", "-10"],
            ["--capex", "nan", "--horizon-months", "24", "--monthly-benefit", "50", "--monthly-opex", "10"],
            ["--capex", "100", "--horizon-months", "24", "--monthly-benefit", "inf", "--monthly-opex", "10"],
            ["--capex", "100", "--horizon-months", "24", "--monthly-benefit", "50", "--monthly-opex", "10", "--discount-rate", "10"],
            ["--capex", "100", "--horizon-months", "24", "--monthly-benefit", "50", "--monthly-opex", "10", "--ramp-curve", "25,nan,100"],
            ["--capex", "100", "--horizon-months", "24", "--monthly-benefit", "50", "--monthly-opex", "10", "--sensitivity-pct", "120"],
        ):
            bad = subprocess.run(
                [sys.executable, "-B", str(SCRIPTS_DIR / "financial_case_calc.py"), *bad_args],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(bad.returncode, 2, msg=f"Expected exit 2 for {bad_args}")


class TestCheckTraceability(unittest.TestCase):
    def test_repo_examples_pass_strict(self) -> None:
        files = trace.collect_markdown_files(EXAMPLES_DIR)
        res = trace.analyze_files(files, EXAMPLES_DIR)
        self.assertEqual(res["duplicates"], {})
        self.assertEqual(res["broken_references"], {})
        self.assertEqual(res["orphan_upstream_ids"], {})
        self.assertEqual(res["uncovered_user_stories"], {})
        self.assertEqual(res["vague_terms"], [])
        self.assertEqual(res["mermaid_issues"], [])
        self.assertGreaterEqual(res["total_declared_ids"], 45)

    def test_ood_scenario4_artifact_passes_strict(self) -> None:
        """Verify saved OOD Scenario 4 Healthcare Migration/UAT/RTM output passes strict linter."""
        self.assertTrue(OOD_S4_PATH.exists(), msg="Missing OOD Scenario 4 artifact")
        res = trace.analyze_files([OOD_S4_PATH], OOD_S4_PATH.parent)
        self.assertEqual(res["duplicates"], {})
        self.assertEqual(res["broken_references"], {})
        self.assertEqual(res["orphan_upstream_ids"], {})
        self.assertEqual(res["uncovered_user_stories"], {})
        self.assertEqual(res["vague_terms"], [])
        self.assertEqual(res["mermaid_issues"], [])
        self.assertEqual(res["total_declared_ids"], 29)

    def test_uat_template_and_ai_template_pass_strict_out_of_box(self) -> None:
        """Regression test for P0-1 & P1-1: UAT-ID table + Routing Requirements table + AI NFR bullets (with & without colon) must pass."""
        uat_and_brd = """# Release Spec
## 1. Business Objectives (OBJ-AI-001)
| ID | Objective |
| :--- | :--- |
| `OBJ-AI-001` | Cut ticket handle time <= 2 minutes |

## 2. Payment Routing Requirements
| FR ID | Traces To (`OBJ`) | Requirement |
| :--- | :---: | :--- |
| `FR-AI-001` | `OBJ-AI-001` | Route refund claims via deterministic policy gate |

## 3. Security & Drift (`NFR-###`)
- **`[NFR-AI-001]` Prompt Injection & Server-Side Parameter Isolation**
- **`[NFR-AI-002]` Model Drift Weekly Eval:** Run weekly Golden Eval with `<= 15 s` fallback.

## 4. UAT Execution Pack
| UAT-ID | Traces To (`FR/BR/US/AC`) | Business Role | End-to-End Business Scenario | Expected Outcome | Status |
| :--- | :--- | :--- | :--- | :--- | :---: |
| `UAT-AI-001` | `FR-AI-001`, `NFR-AI-001`, `NFR-AI-002` | Risk Analyst | Submit prompt-injection claim | Blocked with HTTP 403 within <= 2 seconds | Pass |

## 5. Requirements Traceability Matrix (RTM)
| Objective (`OBJ`) | Functional Req (`FR`) | UAT Case (`UAT`) | Status |
| :--- | :--- | :--- | :---: |
| `OBJ-AI-001` | `FR-AI-001` | `UAT-AI-001` | Verified |

## 6. Post-Launch Benefit Realization (30 / 60 / 90 Days)
| Objective (`OBJ`) | Baseline | Target |
| :--- | :--- | :--- |
| `OBJ-AI-001` | 10 min | <= 2 min |
"""
        with tempfile.TemporaryDirectory() as tmp:
            p = pathlib.Path(tmp) / "pack.md"
            p.write_text(uat_and_brd, encoding="utf-8")
            res = trace.analyze_files([p], p.parent)
        self.assertEqual(res["duplicates"], {})
        self.assertEqual(res["broken_references"], {})
        self.assertEqual(res["orphan_upstream_ids"], {})
        self.assertEqual(res["vague_terms"], [])
        self.assertEqual(res["total_declared_ids"], 5)

    def test_benefit_realization_and_rtm_tbd_cannot_mask_orphans(self) -> None:
        """Regression test for P1-2 Bypasses 1 & 2: Benefit Realization & TBD RTM rows must NOT mask orphan OBJ/FR/US."""
        sample = """# Incomplete Spec
| ID | Objective |
| :--- | :--- |
| `OBJ-001` | Uncovered objective |
| `OBJ-002` | Covered by FR-001 |

| ID | Traces To | Requirement |
| :--- | :---: | :--- |
| `FR-001` | `OBJ-002` | Linked to US-001 only |
| `FR-002` | `OBJ-002` | Only in TBD RTM row |

## `[US-001]` Story with TBD in RTM
- No Gherkin ACs anywhere.

## 3. Requirements Traceability Matrix (RTM)
| Objective (`OBJ`) | Functional Req (`FR`) | User Story (`US`) | Acceptance Criteria (`AC`) |
| :--- | :--- | :--- | :--- |
| `OBJ-002` | `FR-001` | `US-001` | TBD |
| `OBJ-002` | `FR-002` | TBD | TBD |

## 5. Post-Launch Benefit Realization (30 / 60 / 90 Days)
| Objective (`OBJ`) | Baseline | Target |
| :--- | :--- | :--- |
| `OBJ-001` | 10% | 20% |
"""
        with tempfile.TemporaryDirectory() as tmp:
            p = pathlib.Path(tmp) / "tbd.md"
            p.write_text(sample, encoding="utf-8")
            res = trace.analyze_files([p], p.parent)
        self.assertIn("OBJ-001", res["orphan_upstream_ids"])
        self.assertIn("FR-002", res["orphan_upstream_ids"])
        self.assertIn("US-001", res["uncovered_user_stories"])

    def test_prose_mention_does_not_fake_downstream_coverage(self) -> None:
        sample = """# Spec
| ID | Objective |
| :--- | :--- |
| `OBJ-001` | Grow revenue |

| ID | Traces To | Requirement |
| :--- | :---: | :--- |
| `FR-001` | `OBJ-001` | Feature one |

Note: We will discuss FR-001 in next quarter's roadmap review.
"""
        with tempfile.TemporaryDirectory() as tmp:
            p = pathlib.Path(tmp) / "spec.md"
            p.write_text(sample, encoding="utf-8")
            res = trace.analyze_files([p], p.parent)
        self.assertIn("FR-001", res["orphan_upstream_ids"])

    def test_per_story_ac_coverage_no_section_leak_and_multi_id_feature(self) -> None:
        """Regression test for P1-2 Bypasses 3 & 4: sibling ## resets active US, and Feature: [FR] [US] detects US."""
        sample = """# Sprint Stories
| ID | Requirement |
| :--- | :--- |
| `FR-001` | Checkout flow |

## `[US-001a]` First Story Covered Via Multi-ID Feature
```gherkin
Feature: [FR-001] [US-001a] Covered Checkout
  Scenario: [AC-001] Works within <= 500ms
    # Traces: FR-001
    Then response returns in <= 500ms
```

## `[US-002]` Second Story Missing AC
- Just prose, no scenarios.

## `[US-003]` Empty Feature Block
```gherkin
Feature: [US-003] Empty feature with zero scenarios
```

## 5. System NFR Tests
```gherkin
Feature: System Health
  Scenario: [AC-002] Health endpoint replies within <= 100ms
    Then status is HTTP 200
```
"""
        with tempfile.TemporaryDirectory() as tmp:
            p = pathlib.Path(tmp) / "stories.md"
            p.write_text(sample, encoding="utf-8")
            res = trace.analyze_files([p], p.parent)
        self.assertNotIn("US-001a", res["uncovered_user_stories"])
        self.assertIn("US-002", res["uncovered_user_stories"])
        self.assertIn("US-003", res["uncovered_user_stories"])

    def test_heading_and_bullet_reference_mentions_do_not_create_false_duplicates(self) -> None:
        """Regression test for P1-3: Reference headings & prose bullets must NOT trigger Duplicate ID errors."""
        sample = """# Spec
## 1. Objectives (OBJ-001)
| ID | Objective |
| :--- | :--- |
| `OBJ-001` | Cut latency |

| ID | Traces To | Requirement |
| :--- | :---: | :--- |
| `FR-001` | `OBJ-001` | Core API |

## `[US-001]` Fast Checkout
```gherkin
Feature: [US-001] Checkout
  Scenario: [AC-001] Completes in <= 300ms
    # Traces: FR-001
    Then completes in <= 300ms
```

## UAT Plan for US-001
- FR-001 depends on payment gateway: verify timeout handling.
"""
        with tempfile.TemporaryDirectory() as tmp:
            p = pathlib.Path(tmp) / "refs.md"
            p.write_text(sample, encoding="utf-8")
            res = trace.analyze_files([p], p.parent)
        self.assertEqual(res["duplicates"], {})
        self.assertEqual(res["broken_references"], {})

    def test_vague_detector_blockquotes_arrows_and_security_control_separation(self) -> None:
        sample = """# Vague Spec
- System must be fast -> happy users.
- Platform should be secure and easy to use.
- API latency must stay fast (P95 <= 200ms).
> As a buyer, I want fast, seamless checkout.
- Login must be fast with RBAC enabled (status = 1).
- Endpoint must be secure using TLS 1.3 and RBAC.
"""
        with tempfile.TemporaryDirectory() as tmp:
            p = pathlib.Path(tmp) / "vague.md"
            p.write_text(sample, encoding="utf-8")
            res = trace.analyze_files([p], p.parent)
        lines = [item["line"] for item in res["vague_terms"]]
        self.assertEqual(lines, [2, 3, 5, 6])

    def test_mermaid_linter_cylinder_subroutine_rhs_non_ascii_and_round_nodes(self) -> None:
        valid = """# Valid Diagrams
```mermaid
flowchart LR
    A["Start (OK)"] --> DB[("PostgreSQL (Primary)")]
    DB --> Sub[["Validate (Rule)"]]
    Sub --> Done([Finish])
```
"""
        invalid = """# Invalid Diagrams
```mermaid
flowchart TD
    A[Unquoted (Parens) / Slash] --> B["Safe\\nNewline"]
    B --> C["Html <br/> Tag"]
    A["OK"] --> Bước2["Đăng nhập"]
    D(Unquoted (Parens) Round) --> E["End"]
```
"""
        with tempfile.TemporaryDirectory() as tmp:
            p_ok = pathlib.Path(tmp) / "ok.md"
            p_ok.write_text(valid, encoding="utf-8")
            res_ok = trace.analyze_files([p_ok], p_ok.parent)
            self.assertEqual(res_ok["mermaid_issues"], [])

            p_bad = pathlib.Path(tmp) / "bad.md"
            p_bad.write_text(invalid, encoding="utf-8")
            res_bad = trace.analyze_files([p_bad], p_bad.parent)
            kinds = {item["kind"] for item in res_bad["mermaid_issues"]}
            self.assertIn("unquoted_special_or_non_ascii", kinds)
            self.assertIn("literal_newline", kinds)
            self.assertIn("html_tag", kinds)
            self.assertIn("non_ascii_node_id", kinds)
            # Confirm round node on line 7 is caught specifically
            unquoted_lines = [
                item["line"] for item in res_bad["mermaid_issues"] if item["kind"] == "unquoted_special_or_non_ascii"
            ]
            self.assertIn(7, unquoted_lines)

    def test_supports_long_alphanumeric_domain_and_slice_ids(self) -> None:
        sample = """# Domain IDs
| ID | Requirement |
| :--- | :--- |
| `FR-BILLING-001` | Invoice sync |

## `[US-BILLING-001a]` Sync Invoice Slice 1
```gherkin
Feature: [US-BILLING-001a] Invoice Sync
  Scenario: [AC-BILLING-001] Sync finishes in <= 10 seconds
    # Traces: FR-BILLING-001, US-BILLING-001a
    Then invoice sync completes within <= 10 seconds
```
"""
        with tempfile.TemporaryDirectory() as tmp:
            p = pathlib.Path(tmp) / "b2b.md"
            p.write_text(sample, encoding="utf-8")
            res = trace.analyze_files([p], p.parent)
        self.assertEqual(res["duplicates"], {})
        self.assertEqual(res["broken_references"], {})
        self.assertEqual(res["orphan_upstream_ids"], {})
        self.assertEqual(res["uncovered_user_stories"], {})

    def test_empty_gherkin_feature_cannot_fake_upstream_coverage_and_four_backtick_fences_work(self) -> None:
        """Regression test for v2.2.1 P2 notes: empty Feature cannot cover OBJ/FR/BR/NFR/EVAL, and 4-backtick fences work."""
        sample = """# Edge Cases
| ID | Objective |
| :--- | :--- |
| `OBJ-001` | Speed up sync |

| FR-ID | Traces To (`OBJ`) | Linked `BR` / `NFR` | Requirement |
| :--- | :--- | :--- | :--- |
| `FR-001` | `OBJ-001` | `BR-001` | Core sync |

| Hạng mục | Yêu cầu bắt buộc (`NFR`) |
| :--- | :--- |
| `[NFR-001]` | Enforce TLS 1.3 |

- **`[BR-001]` Sync Rule:** Sync batch strictly `<= 500` records.

````gherkin
Feature: [OBJ-001] [FR-001] [BR-001] [NFR-001] Empty Feature Without Scenarios
````

- API must be fast and return HTTP 200.

````mermaid
flowchart LR
    H{{"Valid Hexagon (A/B)"}} --> P[/"Valid Para (CSV)"/]
    SUB[[Unquoted Sub (v2)]] -. "async" .-> Bước2["Lỗi"]
    subgraph SG[Tiếng Việt (Chưa ngoặc)]
        X["OK"] & Bước3["Lỗi"]
    end
````
"""
        with tempfile.TemporaryDirectory() as tmp:
            p = pathlib.Path(tmp) / "edge.md"
            p.write_text(sample, encoding="utf-8")
            res = trace.analyze_files([p], p.parent)
        # 3-col FR-ID table & Vietnamese Hạng mục NFR table properly declared
        self.assertEqual(res["broken_references"], {})
        self.assertEqual(res["duplicates"], {})
        # Empty Feature block must NOT grant coverage to FR-001, BR-001, NFR-001
        self.assertIn("FR-001", res["orphan_upstream_ids"])
        self.assertIn("BR-001", res["orphan_upstream_ids"])
        self.assertIn("NFR-001", res["orphan_upstream_ids"])
        # HTTP 200 must NOT excuse 'fast'
        self.assertTrue(any(v["term"].lower() == "fast" for v in res["vague_terms"]))
        # 4-backtick Mermaid: valid hexagon/para produce 0 false positives; unquoted sub, dotted RHS, &, subgraph caught
        m_lines = {item["line"] for item in res["mermaid_issues"]}
        m_kinds = {item["kind"] for item in res["mermaid_issues"]}
        self.assertIn("unquoted_special_or_non_ascii", m_kinds)
        self.assertIn("non_ascii_node_id", m_kinds)
        self.assertNotIn(24, m_lines)  # H{{"Valid Hexagon (A/B)"}} --> P[/"Valid Para (CSV)"/] is valid!
        self.assertIn(25, m_lines)     # SUB[[Unquoted Sub (v2)]] -. "async" .-> Bước2["Lỗi"]
        self.assertIn(26, m_lines)     # subgraph SG[Tiếng Việt (Chưa ngoặc)]
        self.assertIn(27, m_lines)     # X["OK"] & Bước3["Lỗi"]


class TestRepositoryIntegrity(unittest.TestCase):
    def test_plugin_manifests_valid_and_version_aligned(self) -> None:
        versions = set()
        for rel in (
            ".claude-plugin/plugin.json",
            ".claude-plugin/marketplace.json",
            ".codex-plugin/plugin.json",
            ".agents/plugins/marketplace.json",
        ):
            data = json.loads((REPO_ROOT / rel).read_text(encoding="utf-8"))
            self.assertIn("name", data, msg=rel)
            if "version" in data:
                versions.add(data["version"])
            for pl in data.get("plugins", []):
                if "version" in pl:
                    versions.add(pl["version"])
        self.assertEqual(len(versions), 1, msg=f"Manifest version mismatch: {versions}")

    def test_skills_frontmatter_and_zero_broken_links_or_leaks(self) -> None:
        for rel in ("skills/ba-copilot-pro/SKILL.md", "skills/ba-career-coach/SKILL.md"):
            text = (REPO_ROOT / rel).read_text(encoding="utf-8")
            m = re.match(r"^---\r?\n(.*?)\r?\n---", text, re.S)
            self.assertIsNotNone(m, msg=f"Missing frontmatter in {rel}")
            fm = m.group(1)
            for key in ("name:", "description:", "license:", "version:"):
                self.assertIn(key, fm, msg=f"Missing {key} in {rel}")

        banned = re.compile(
            r"D:\\MyProject|generative_ui|Stitch MCP|generate_screen_from_text|"
            r"product-lens|product-capability|senior-backend-architect|"
            r"spec-driven-development|jira-integration|Antigravity BA Community|"
            r"180M / 24,000|NAPAS/CITAD",
            re.IGNORECASE,
        )
        check_files = [REPO_ROOT / "LICENSE"] + sorted(
            p for p in REPO_ROOT.rglob("*.md") if ".git" not in p.parts
        )
        for p in check_files:
            text = p.read_text(encoding="utf-8")
            if p.name not in ("red_green_verification_report.md", "scenarios.md"):
                self.assertIsNone(banned.search(text), msg=f"Portability/leak defect in {p.relative_to(REPO_ROOT)}")
            if p.suffix == ".md":
                for lm in re.finditer(r"\[[^\]]+\]\(([^)#]+)\)", text):
                    target = lm.group(1).strip()
                    if target.startswith(("http://", "https://", "mailto:")):
                        continue
                    resolved = (p.parent / target).resolve()
                    self.assertTrue(resolved.exists(), msg=f"Broken link '{target}' in {p.relative_to(REPO_ROOT)}")

    def test_docs_mermaid_clean(self) -> None:
        docs_dir = REPO_ROOT / "docs"
        files = trace.collect_markdown_files(docs_dir)
        res = trace.analyze_files(files, docs_dir)
        self.assertEqual(res["mermaid_issues"], [], msg=f"Mermaid issues in docs/: {res['mermaid_issues']}")

    def test_gitignore_present_and_ignores_pycache(self) -> None:
        gi = (REPO_ROOT / ".gitignore").read_text(encoding="utf-8")
        self.assertIn("__pycache__/", gi)
        self.assertIn("*.py[cod]", gi)


if __name__ == "__main__":
    unittest.main()
