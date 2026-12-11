#!/usr/bin/env python3
"""
Deterministic Business Case Financial Calculator for BA Copilot Pro v2.2 (Hardened).
Computes TCO, Net Benefit, ROI (on TCO & CAPEX), Simple & Discounted Payback
(from T0 & Go-Live, with >Horizon flags), NPV, Annualized IRR (overflow-safe),
Break-even thresholds, Fixed vs. Variable OPEX scaling during Adoption Ramp-Up,
and a 4-way Sensitivity + Leakage & Combined+Leakage Tail-Risk Stress table.

Pure Python standard library (zero external dependencies).
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from dataclasses import dataclass, asdict
from typing import List, Optional, Sequence


@dataclass
class ScenarioResult:
    name: str
    horizon_months: int
    build_months: int
    active_months: int
    ramp_profile: str
    monthly_gross_benefit: float
    monthly_fixed_opex: float
    monthly_variable_opex: float
    monthly_leakage: float
    monthly_net_ops_steady: float
    total_gross_benefit: float
    total_leakage: float
    capex: float
    total_opex: float
    tco: float
    net_benefit: float
    roi_on_tco_pct: Optional[float]
    roi_on_capex_pct: Optional[float]
    payback_from_golive_months: Optional[float]
    payback_from_t0_months: Optional[float]
    payback_exceeds_horizon: bool
    discounted_payback_from_t0_months: Optional[float]
    discounted_payback_exceeds_horizon: bool
    npv: Optional[float]
    irr_annual_pct: Optional[float]
    breakeven_monthly_ops_benefit: float
    breakeven_horizon_monthly_benefit: Optional[float]
    breakeven_ops_pct_of_base: Optional[float]
    breakeven_horizon_pct_of_base: Optional[float]


def build_ramp_factors(ramp_months: int, ramp_curve: Optional[Sequence[float]]) -> List[float]:
    if ramp_curve is not None:
        return [pct / 100.0 for pct in ramp_curve]
    if ramp_months > 0:
        return [i / float(ramp_months) for i in range(1, ramp_months + 1)]
    return []


def ramp_factor_for_ops_month(ops_month_idx: int, ramp_factors: Sequence[float]) -> float:
    if ops_month_idx <= 0:
        return 0.0
    if ops_month_idx <= len(ramp_factors):
        return ramp_factors[ops_month_idx - 1]
    return 1.0


def safe_discount(cf: float, r_m: float, period: int) -> float:
    """Compute cf / ((1 + r_m) ** period) without OverflowError or ZeroDivisionError."""
    if cf == 0.0 or period == 0 or r_m == 0.0:
        return cf
    base = 1.0 + r_m
    if base <= 0.0:
        return 0.0
    exponent = -period * math.log(base)
    if exponent < -745.0:
        return 0.0
    if exponent > 700.0:
        return math.copysign(1e300, cf)
    return cf * math.exp(exponent)


def solve_annual_irr(cashflows: Sequence[float]) -> Optional[float]:
    """Solve annualized IRR (%) from monthly cashflows [cf_0, cf_1, ...] via overflow-safe bisection."""
    if not cashflows or not (any(c < 0 for c in cashflows) and any(c > 0 for c in cashflows)):
        return None

    n_periods = max(1, len(cashflows) - 1)
    # Clamp lower bound so exp(-n_periods * log(1 + lo)) stays well below float64 overflow (~1e260)
    lo = max(-0.95, math.exp(-600.0 / float(n_periods)) - 1.0)
    hi = 5.0

    def npv_at(r_m: float) -> float:
        return sum(safe_discount(cf, r_m, idx) for idx, cf in enumerate(cashflows))

    f_lo, f_hi = npv_at(lo), npv_at(hi)
    if f_lo * f_hi > 0:
        hi = 50.0
        f_hi = npv_at(hi)
        if f_lo * f_hi > 0:
            return None

    for _ in range(120):
        mid = (lo + hi) / 2.0
        f_mid = npv_at(mid)
        if abs(f_mid) < 1e-9 or (hi - lo) < 1e-11:
            lo = hi = mid
            break
        if f_lo * f_mid <= 0:
            hi, f_hi = mid, f_mid
        else:
            lo, f_lo = mid, f_mid

    r_monthly = (lo + hi) / 2.0
    if r_monthly > 10.0:
        return None
    annual_irr = ((1.0 + r_monthly) ** 12 - 1.0) * 100.0
    if not math.isfinite(annual_irr) or annual_irr > 100000.0 or annual_irr < -100.0:
        return None
    return annual_irr


def compute_payback(
    capex: float,
    build_months: int,
    monthly_benefit: float,
    monthly_fixed_opex: float,
    monthly_variable_opex: float,
    build_opex: float,
    monthly_leakage: float,
    ramp_factors: Sequence[float],
    monthly_discount_rate: float = 0.0,
    max_months: int = 600,
) -> Optional[float]:
    """
    Compute exact payback from T0 in months via linear interpolation of cumulative cashflow.
    Correctly handles:
      - Unprofitable steady-state projects (returns None / Never, even with CAPEX=0)
      - CAPEX=0 projects that break even in M1 and turn cash-positive in M2+ (returns build_months)
      - CAPEX=0 projects with negative early ramp months (returns exact interpolated recovery month)
      - Standard CAPEX>0 projects (simple & discounted payback)
    """
    steady_net = monthly_benefit - monthly_fixed_opex - monthly_variable_opex - monthly_leakage
    if steady_net <= 0.0:
        return None

    cum = -capex if build_months == 0 else 0.0
    ever_negative = cum < 0.0
    ramp_end_month = build_months + len(ramp_factors)

    for month in range(1, max_months + 1):
        if month <= build_months:
            cf = -((capex / build_months) + build_opex)
        else:
            factor = ramp_factor_for_ops_month(month - build_months, ramp_factors)
            cf = (
                (monthly_benefit * factor)
                - monthly_fixed_opex
                - (monthly_variable_opex * factor)
                - (monthly_leakage * factor)
            )

        disc_cf = safe_discount(cf, monthly_discount_rate, month) if monthly_discount_rate > 0 else cf
        prev_cum = cum
        cum += disc_cf

        if cum < 0.0:
            ever_negative = True

        # Standard crossover from negative cumulative cashflow back to >= 0
        if month > build_months and prev_cum < 0.0 and cum >= 0.0:
            if disc_cf <= 0:
                return float(month)
            frac = (-prev_cum) / disc_cf
            return (month - 1) + frac

        # Zero-deficit project (CAPEX=0, never dipped negative across build or ramp) turning strictly positive
        if month >= max(build_months + 1, ramp_end_month) and not ever_negative and cum > 0.0:
            return float(build_months)

    return None


def compute_scenario(
    name: str,
    capex: float,
    build_months: int,
    horizon_months: int,
    monthly_benefit: float,
    monthly_opex: float,
    monthly_variable_opex: float = 0.0,
    build_opex: float = 0.0,
    monthly_leakage: float = 0.0,
    discount_rate: float = 0.0,
    base_monthly_benefit: Optional[float] = None,
    ramp_factors: Sequence[float] = (),
) -> ScenarioResult:
    active_months = max(0, horizon_months - build_months)
    cashflows: List[float] = [-capex if build_months == 0 else 0.0]

    total_gross_benefit = 0.0
    total_leakage = 0.0
    total_opex = build_months * build_opex
    effective_benefit_months = 0.0

    for month in range(1, horizon_months + 1):
        if month <= build_months:
            cf = -((capex / build_months) + build_opex)
        else:
            factor = ramp_factor_for_ops_month(month - build_months, ramp_factors)
            b_m = monthly_benefit * factor
            v_opex_m = monthly_variable_opex * factor
            l_m = monthly_leakage * factor
            opex_m = monthly_opex + v_opex_m
            total_gross_benefit += b_m
            total_leakage += l_m
            total_opex += opex_m
            effective_benefit_months += factor
            cf = b_m - opex_m - l_m
        cashflows.append(cf)

    tco = capex + total_opex
    total_effective_benefit = total_gross_benefit - total_leakage
    net_benefit = total_effective_benefit - tco
    monthly_net_ops_steady = monthly_benefit - monthly_opex - monthly_variable_opex - monthly_leakage

    roi_on_tco_pct = (net_benefit / tco * 100.0) if tco > 0 else None
    roi_on_capex_pct = (net_benefit / capex * 100.0) if capex > 0 else None

    sim_limit = max(600, horizon_months + 120)
    payback_from_t0 = compute_payback(
        capex=capex,
        build_months=build_months,
        monthly_benefit=monthly_benefit,
        monthly_fixed_opex=monthly_opex,
        monthly_variable_opex=monthly_variable_opex,
        build_opex=build_opex,
        monthly_leakage=monthly_leakage,
        ramp_factors=ramp_factors,
        monthly_discount_rate=0.0,
        max_months=sim_limit,
    )
    payback_from_golive = (
        max(0.0, payback_from_t0 - build_months) if payback_from_t0 is not None else None
    )
    payback_exceeds_horizon = (
        payback_from_t0 is not None and payback_from_t0 > float(horizon_months)
    )

    npv: Optional[float] = None
    discounted_payback_t0: Optional[float] = None
    if discount_rate > 0:
        monthly_r = (1.0 + discount_rate) ** (1.0 / 12.0) - 1.0
        npv = sum(safe_discount(cf, monthly_r, idx) for idx, cf in enumerate(cashflows))
        discounted_payback_t0 = compute_payback(
            capex=capex,
            build_months=build_months,
            monthly_benefit=monthly_benefit,
            monthly_fixed_opex=monthly_opex,
            monthly_variable_opex=monthly_variable_opex,
            build_opex=build_opex,
            monthly_leakage=monthly_leakage,
            ramp_factors=ramp_factors,
            monthly_discount_rate=monthly_r,
            max_months=sim_limit,
        )
    discounted_payback_exceeds_horizon = (
        discounted_payback_t0 is not None and discounted_payback_t0 > float(horizon_months)
    )

    irr_annual = solve_annual_irr(cashflows)

    breakeven_ops = monthly_opex + monthly_variable_opex + monthly_leakage
    breakeven_horizon = (
        (tco + total_leakage) / effective_benefit_months
        if effective_benefit_months > 0
        else None
    )

    ref_benefit = base_monthly_benefit if base_monthly_benefit is not None else monthly_benefit
    breakeven_ops_pct = (breakeven_ops / ref_benefit * 100.0) if ref_benefit > 0 else None
    breakeven_horizon_pct = (
        (breakeven_horizon / ref_benefit * 100.0)
        if (breakeven_horizon is not None and ref_benefit > 0)
        else None
    )

    if not ramp_factors:
        ramp_label = "Step (100% Day 1)"
    else:
        chain = " -> ".join(f"{f * 100:.0f}%" for f in ramp_factors)
        ramp_label = f"{chain} (steady)" if ramp_factors[-1] >= 0.999 else f"{chain} -> 100%"

    return ScenarioResult(
        name=name,
        horizon_months=horizon_months,
        build_months=build_months,
        active_months=active_months,
        ramp_profile=ramp_label,
        monthly_gross_benefit=round(monthly_benefit, 2),
        monthly_fixed_opex=round(monthly_opex, 2),
        monthly_variable_opex=round(monthly_variable_opex, 2),
        monthly_leakage=round(monthly_leakage, 2),
        monthly_net_ops_steady=round(monthly_net_ops_steady, 2),
        total_gross_benefit=round(total_gross_benefit, 2),
        total_leakage=round(total_leakage, 2),
        capex=round(capex, 2),
        total_opex=round(total_opex, 2),
        tco=round(tco, 2),
        net_benefit=round(net_benefit, 2),
        roi_on_tco_pct=round(roi_on_tco_pct, 2) if roi_on_tco_pct is not None else None,
        roi_on_capex_pct=round(roi_on_capex_pct, 2) if roi_on_capex_pct is not None else None,
        payback_from_golive_months=round(payback_from_golive, 2)
        if payback_from_golive is not None
        else None,
        payback_from_t0_months=round(payback_from_t0, 2)
        if payback_from_t0 is not None
        else None,
        payback_exceeds_horizon=payback_exceeds_horizon,
        discounted_payback_from_t0_months=round(discounted_payback_t0, 2)
        if discounted_payback_t0 is not None
        else None,
        discounted_payback_exceeds_horizon=discounted_payback_exceeds_horizon,
        npv=round(npv, 2) if npv is not None else None,
        irr_annual_pct=round(irr_annual, 2) if irr_annual is not None else None,
        breakeven_monthly_ops_benefit=round(breakeven_ops, 2),
        breakeven_horizon_monthly_benefit=round(breakeven_horizon, 2)
        if breakeven_horizon is not None
        else None,
        breakeven_ops_pct_of_base=round(breakeven_ops_pct, 2)
        if breakeven_ops_pct is not None
        else None,
        breakeven_horizon_pct_of_base=round(breakeven_horizon_pct, 2)
        if breakeven_horizon_pct is not None
        else None,
    )


def fmt_num(val: Optional[float], suffix: str = "") -> str:
    if val is None:
        return "N/A"
    return f"{val:,.2f}{suffix}"


def fmt_payback(val: Optional[float], exceeds_horizon: bool = False) -> str:
    if val is None:
        return "**Never**"
    flag = " (>Horizon)" if exceeds_horizon else ""
    return f"**{val:,.2f}m{flag}**"


def render_markdown(
    scenarios: List[ScenarioResult],
    currency: str,
    discount_rate: float,
    post_golive_ref: Optional[ScenarioResult] = None,
) -> str:
    base = scenarios[0]
    has_var_opex = any(s.monthly_variable_opex > 0 for s in scenarios)
    lines: List[str] = []
    lines.append(f"### Tool-Verified Financial Summary ({currency})")
    lines.append(
        f"- **Horizon:** {base.horizon_months} months from T0 "
        f"({base.build_months}m build + {base.active_months}m active operations)"
    )
    lines.append(f"- **Adoption Ramp-Up:** {base.ramp_profile}")
    if discount_rate > 0:
        lines.append(
            f"- **Discount Rate (WACC):** {discount_rate * 100:.1f}%/year "
            "(effective monthly compounding)"
        )
    lines.append("")

    headers = ["Metric"] + [s.name for s in scenarios]
    lines.append("| " + " | ".join(headers) + " |")
    lines.append("| :--- |" + " :---: |" * len(scenarios))

    rows = [
        ("Steady-State Monthly Gross Benefit", [fmt_num(s.monthly_gross_benefit) for s in scenarios]),
        ("Monthly Fixed OPEX", [fmt_num(s.monthly_fixed_opex) for s in scenarios]),
    ]
    if has_var_opex:
        rows.append(("Steady-State Monthly Variable OPEX", [fmt_num(s.monthly_variable_opex) for s in scenarios]))
    rows.extend(
        [
            ("Steady-State Monthly Leakage", [fmt_num(s.monthly_leakage) for s in scenarios]),
            ("**Steady-State Monthly Net Ops**", [f"**{fmt_num(s.monthly_net_ops_steady)}**" for s in scenarios]),
            ("Total Gross Benefit (Horizon)", [fmt_num(s.total_gross_benefit) for s in scenarios]),
            ("CAPEX (Build)", [fmt_num(s.capex) for s in scenarios]),
            ("Total OPEX", [fmt_num(s.total_opex) for s in scenarios]),
            ("**TCO (CAPEX + OPEX)**", [f"**{fmt_num(s.tco)}**" for s in scenarios]),
            ("**Net Benefit (after Leakage)**", [f"**{fmt_num(s.net_benefit)}**" for s in scenarios]),
            ("**ROI on TCO**", [f"**{fmt_num(s.roi_on_tco_pct, '%')}**" for s in scenarios]),
            ("ROI on CAPEX (Ref)", [fmt_num(s.roi_on_capex_pct, "%") for s in scenarios]),
            (
                "**Simple Payback (from Go-Live)**",
                [fmt_payback(s.payback_from_golive_months, s.payback_exceeds_horizon) for s in scenarios],
            ),
            (
                "**Simple Payback (from T0)**",
                [fmt_payback(s.payback_from_t0_months, s.payback_exceeds_horizon) for s in scenarios],
            ),
        ]
    )
    if discount_rate > 0:
        rows.append(
            (
                f"**Discounted Payback (@ {discount_rate*100:.1f}%, T0)**",
                [
                    fmt_payback(
                        s.discounted_payback_from_t0_months,
                        s.discounted_payback_exceeds_horizon,
                    )
                    for s in scenarios
                ],
            )
        )
        rows.append((f"**NPV (@ {discount_rate*100:.1f}%)**", [f"**{fmt_num(s.npv)}**" for s in scenarios]))
    rows.append(("**Annualized IRR (Horizon)**", [f"**{fmt_num(s.irr_annual_pct, '%')}**" for s in scenarios]))

    for label, vals in rows:
        lines.append("| " + label + " | " + " | ".join(vals) + " |")

    lines.append("")
    lines.append("#### Break-Even Thresholds (Base Case)")
    lines.append(
        f"- **Steady-State Monthly Ops Break-Even:** {fmt_num(base.breakeven_monthly_ops_benefit)} {currency}/month "
        f"({fmt_num(base.breakeven_ops_pct_of_base, '%')} of base monthly benefit)"
    )
    lines.append(
        f"- **Horizon Full Break-Even (ROI = 0%):** "
        f"{fmt_num(base.breakeven_horizon_monthly_benefit)} {currency}/month "
        f"({fmt_num(base.breakeven_horizon_pct_of_base, '%')} of base monthly benefit)"
    )

    if post_golive_ref is not None:
        lines.append("")
        lines.append(
            f"#### Reference: Full {post_golive_ref.active_months} Months Post-Go-Live "
            f"(Total {post_golive_ref.horizon_months}m from T0)"
        )
        ref_parts = [
            f"Gross Benefit: {fmt_num(post_golive_ref.total_gross_benefit)}",
            f"Leakage: {fmt_num(post_golive_ref.total_leakage)}",
            f"TCO: {fmt_num(post_golive_ref.tco)}",
            f"Net Benefit: **{fmt_num(post_golive_ref.net_benefit)}**",
            f"ROI on TCO: **{fmt_num(post_golive_ref.roi_on_tco_pct, '%')}**",
            f"Payback (T0): {fmt_payback(post_golive_ref.payback_from_t0_months, post_golive_ref.payback_exceeds_horizon)}",
        ]
        if discount_rate > 0:
            ref_parts.append(f"NPV (@{discount_rate*100:.1f}%): **{fmt_num(post_golive_ref.npv)}**")
        ref_parts.append(f"IRR: **{fmt_num(post_golive_ref.irr_annual_pct, '%')}**")
        lines.append("- " + " | ".join(ref_parts))

    return "\n".join(lines)


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        description="Compute verified ROI, Simple & Discounted Payback, IRR, TCO, NPV, Ramp-Up (Fixed + Variable OPEX), Break-even, and 4-way + Leakage Stress sensitivity."
    )
    p.add_argument("--capex", type=float, required=True, help="Total upfront implementation cost (>= 0).")
    p.add_argument("--build-months", type=int, default=0, help="Months of build before go-live (default: 0).")
    p.add_argument("--horizon-months", type=int, required=True, help="Total evaluation horizon in months from T0 (e.g., 24 or 36).")
    p.add_argument("--monthly-benefit", type=float, required=True, help="Steady-state gross monthly benefit during active operations (>= 0).")
    p.add_argument("--monthly-opex", type=float, required=True, help="Ongoing fixed monthly operating cost during active operations (>= 0).")
    p.add_argument("--variable-opex", type=float, default=0.0, help="Optional steady-state variable monthly OPEX (e.g., per-ticket LLM token cost) that scales with ramp-up (default: 0).")
    p.add_argument("--build-opex", type=float, default=0.0, help="Optional monthly OPEX incurred during build months (default: 0).")
    p.add_argument("--monthly-leakage", type=float, default=0.0, help="Expected baseline steady-state monthly error/fraud leakage (default: 0).")
    p.add_argument("--leakage-stress", type=float, default=None, help="Optional stress-test monthly leakage amount (also adds Combined + Leakage tail-risk column).")
    p.add_argument("--ramp-months", type=int, default=0, help="Linear adoption ramp-up over first N operational months (default: 0 = instant 100%%).")
    p.add_argument("--ramp-curve", type=str, default=None, help="Comma-separated adoption %% for initial ops months (e.g. '25,60,100'). Overrides --ramp-months.")
    p.add_argument("--discount-rate", type=float, default=0.0, help="Annual discount rate as decimal in [0, 1) (e.g., 0.10 for 10%% WACC).")
    p.add_argument("--sensitivity-pct", type=float, default=30.0, help="Sensitivity swing percentage in (0, 100) (default: 30).")
    p.add_argument("--currency", type=str, default="USD", help="Unit/currency display label (e.g., 'k USD', 'USD').")
    p.add_argument("--post-golive-ref", action="store_true", help="Also output full horizon_months of active ops post-go-live.")
    p.add_argument("--format", choices=["markdown", "json"], default="markdown", help="Output format.")
    return p


def main(argv: Optional[List[str]] = None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    args = build_parser().parse_args(argv)

    # Strict finite & range validation
    if args.horizon_months <= 0 or args.build_months < 0 or args.build_months >= args.horizon_months:
        print("Error: require horizon_months > build_months >= 0.", file=sys.stderr)
        return 2
    for flag_name, val in (
        ("--capex", args.capex),
        ("--monthly-benefit", args.monthly_benefit),
        ("--monthly-opex", args.monthly_opex),
        ("--variable-opex", args.variable_opex),
        ("--build-opex", args.build_opex),
        ("--monthly-leakage", args.monthly_leakage),
        ("--discount-rate", args.discount_rate),
        ("--sensitivity-pct", args.sensitivity_pct),
    ):
        if not math.isfinite(val):
            print(f"Error: {flag_name} must be a finite number (got {val}).", file=sys.stderr)
            return 2
        if flag_name != "--sensitivity-pct" and val < 0:
            print(f"Error: {flag_name} must be >= 0 (got {val}).", file=sys.stderr)
            return 2
    if args.discount_rate >= 1.0:
        print(
            f"Error: --discount-rate must be a decimal in [0, 1) (e.g., 0.10 for 10% WACC, got {args.discount_rate}).",
            file=sys.stderr,
        )
        return 2
    if args.leakage_stress is not None:
        if not math.isfinite(args.leakage_stress) or args.leakage_stress < 0:
            print(f"Error: --leakage-stress must be finite and >= 0 (got {args.leakage_stress}).", file=sys.stderr)
            return 2
    if args.ramp_months < 0:
        print("Error: --ramp-months must be >= 0.", file=sys.stderr)
        return 2
    if not (0.0 < args.sensitivity_pct < 100.0):
        print("Error: --sensitivity-pct must be strictly between 0 and 100.", file=sys.stderr)
        return 2

    parsed_curve: Optional[List[float]] = None
    if args.ramp_curve is not None:
        try:
            parsed_curve = [float(x.strip()) for x in args.ramp_curve.split(",") if x.strip()]
            if not parsed_curve or any((not math.isfinite(v)) or v < 0 for v in parsed_curve):
                raise ValueError
        except ValueError:
            print(
                "Error: --ramp-curve must be comma-separated finite non-negative percentages (e.g., '25,60,100').",
                file=sys.stderr,
            )
            return 2

    ramp_factors = build_ramp_factors(args.ramp_months, parsed_curve)
    swing = args.sensitivity_pct / 100.0

    scenarios = [
        compute_scenario(
            name="Base Case",
            capex=args.capex,
            build_months=args.build_months,
            horizon_months=args.horizon_months,
            monthly_benefit=args.monthly_benefit,
            monthly_opex=args.monthly_opex,
            monthly_variable_opex=args.variable_opex,
            build_opex=args.build_opex,
            monthly_leakage=args.monthly_leakage,
            discount_rate=args.discount_rate,
            base_monthly_benefit=args.monthly_benefit,
            ramp_factors=ramp_factors,
        ),
        compute_scenario(
            name=f"Benefit -{args.sensitivity_pct:g}%",
            capex=args.capex,
            build_months=args.build_months,
            horizon_months=args.horizon_months,
            monthly_benefit=args.monthly_benefit * (1.0 - swing),
            monthly_opex=args.monthly_opex,
            monthly_variable_opex=args.variable_opex,
            build_opex=args.build_opex,
            monthly_leakage=args.monthly_leakage,
            discount_rate=args.discount_rate,
            base_monthly_benefit=args.monthly_benefit,
            ramp_factors=ramp_factors,
        ),
        compute_scenario(
            name=f"Cost +{args.sensitivity_pct:g}%",
            capex=args.capex * (1.0 + swing),
            build_months=args.build_months,
            horizon_months=args.horizon_months,
            monthly_benefit=args.monthly_benefit,
            monthly_opex=args.monthly_opex * (1.0 + swing),
            monthly_variable_opex=args.variable_opex * (1.0 + swing),
            build_opex=args.build_opex * (1.0 + swing),
            monthly_leakage=args.monthly_leakage,
            discount_rate=args.discount_rate,
            base_monthly_benefit=args.monthly_benefit,
            ramp_factors=ramp_factors,
        ),
        compute_scenario(
            name=f"Combined (-{args.sensitivity_pct:g}% Ben / +{args.sensitivity_pct:g}% Cost)",
            capex=args.capex * (1.0 + swing),
            build_months=args.build_months,
            horizon_months=args.horizon_months,
            monthly_benefit=args.monthly_benefit * (1.0 - swing),
            monthly_opex=args.monthly_opex * (1.0 + swing),
            monthly_variable_opex=args.variable_opex * (1.0 + swing),
            build_opex=args.build_opex * (1.0 + swing),
            monthly_leakage=args.monthly_leakage,
            discount_rate=args.discount_rate,
            base_monthly_benefit=args.monthly_benefit,
            ramp_factors=ramp_factors,
        ),
    ]

    if args.leakage_stress is not None:
        scenarios.append(
            compute_scenario(
                name=f"Leakage Stress ({args.leakage_stress:g}/m)",
                capex=args.capex,
                build_months=args.build_months,
                horizon_months=args.horizon_months,
                monthly_benefit=args.monthly_benefit,
                monthly_opex=args.monthly_opex,
                monthly_variable_opex=args.variable_opex,
                build_opex=args.build_opex,
                monthly_leakage=args.leakage_stress,
                discount_rate=args.discount_rate,
                base_monthly_benefit=args.monthly_benefit,
                ramp_factors=ramp_factors,
            )
        )
        scenarios.append(
            compute_scenario(
                name="Tail Risk (Combined + Leakage)",
                capex=args.capex * (1.0 + swing),
                build_months=args.build_months,
                horizon_months=args.horizon_months,
                monthly_benefit=args.monthly_benefit * (1.0 - swing),
                monthly_opex=args.monthly_opex * (1.0 + swing),
                monthly_variable_opex=args.variable_opex * (1.0 + swing),
                build_opex=args.build_opex * (1.0 + swing),
                monthly_leakage=args.leakage_stress,
                discount_rate=args.discount_rate,
                base_monthly_benefit=args.monthly_benefit,
                ramp_factors=ramp_factors,
            )
        )

    post_golive_ref = None
    if args.post_golive_ref and args.build_months > 0:
        post_golive_ref = compute_scenario(
            name="Post-Go-Live Full Horizon",
            capex=args.capex,
            build_months=args.build_months,
            horizon_months=args.horizon_months + args.build_months,
            monthly_benefit=args.monthly_benefit,
            monthly_opex=args.monthly_opex,
            monthly_variable_opex=args.variable_opex,
            build_opex=args.build_opex,
            monthly_leakage=args.monthly_leakage,
            discount_rate=args.discount_rate,
            base_monthly_benefit=args.monthly_benefit,
            ramp_factors=ramp_factors,
        )

    if args.format == "json":
        payload = {
            "currency": args.currency,
            "discount_rate": args.discount_rate,
            "ramp_factors": list(ramp_factors),
            "scenarios": [asdict(s) for s in scenarios],
            "post_golive_reference": asdict(post_golive_ref) if post_golive_ref else None,
        }
        print(json.dumps(payload, indent=2, ensure_ascii=False, allow_nan=False))
    else:
        print(render_markdown(scenarios, args.currency, args.discount_rate, post_golive_ref))

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
