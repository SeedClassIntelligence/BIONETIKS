"""Deterministic Growth Forecasting & Scaling Trajectory Engine for BIO-36 Helix.

Implements CB-HELIX-001 local-harness verification capabilities (TCAP-01..TCAP-05):
  - Hard STOP-01/STOP-02/STOP-03 governance firewall enforcing tenant workspace isolation
    (BEGS Vol XIII), L1-L2 human-gated ceiling banning autonomous capital/budget/pricing
    commitments (BEGS Vol V), and strict three-layer provenance separation across
    Historical Reconciled Actuals (BIO-18 VeinFlow, BIO-20 YieldCore, BIO-05 Spark,
    BIO-33 Aeris), Contracted Recurring Baseline, and Modeled Future Scenarios
    (Original Principles #18-#19)
  - Cohort-retention & churn-adjusted multi-quarter compounding curve engine with
    strict STOP-04 rejection of unbacked hockey-stick / straight-line extrapolation
  - Mandatory 3-scenario (Conservative/Bear, Base, Upside/Bull) probability-banded
    fan chart generator (P10/P25/P50/P75/P90) with explicit sensitivity elasticity
    tables, BIO-02 Vigil downside-shock coupling, and quantitative falsification thresholds
  - Cross-organ carrying-capacity ecology & step-function break evaluator (Original
    Principle #20) coupled across BIO-18 VeinFlow cash-oxygen runway, BIO-08 Conduit &
    BIO-07 Enzyme infrastructure/unit step breaks, BIO-11 Sinew staffing ceilings, and
    BIO-34 Horizon / BIO-35 Catalyst market-capture bounds (STOP-05 breach gate)
  - Forecast-vs-actuals backtest calibration & anti-optimism drift auditor (BEGS Vol XII
    Sec 112.12, Original Principle #23) computing MAPE, WAPE, signed optimism/pessimism
    bias drift, Brier probability calibration score, automatic anti-optimism haircut, and
    4-field SRT1 REASONING continuity trace behind HUMAN_OWNER_SIGN_OFF_REQUIRED

HONESTY NOTE: Local deterministic test harness ONLY. Deployed_in_runtime is False;
certification_status remains NOT_CERTIFIED (L0 candidate).
"""
from __future__ import annotations

import math
from typing import Any, Dict, List, Optional, Set

PROHIBITED_AUTONOMOUS_FINANCIAL_ACTIONS: Set[str] = {
    "COMMIT_CAPITAL_EXPENDITURE",
    "APPROVE_BUDGET_ALLOCATION",
    "SIGN_FUNDRAISING_TERM_SHEET",
    "PUBLISH_EXTERNAL_GUIDANCE",
    "COMMIT_HIRING_PLAN",
    "EXECUTE_PRICING_CHANGE",
    "LOCK_BOARD_REVENUE_TARGET",
}

AUTHORITATIVE_BASELINE_ORGANS: Set[str] = {
    "BIO-18_VeinFlow",
    "BIO-20_YieldCore",
    "Bloodline_Budget",
    "BIO-05_Spark",
    "BIO-33_Aeris",
    "BIO-08_Conduit",
    "BIO-09_Marrow",
}

REQUIRED_DATA_LAYERS: Set[str] = {
    "HISTORICAL_RECONCILED_ACTUALS",
    "CONTRACTED_RECURRING_BASELINE",
    "MODELED_FUTURE_SCENARIOS",
}


def enforce_forecast_governance_and_reconciled_baseline(
    workspace_id: Optional[str],
    requested_action: str = "MODEL_THREE_SCENARIO_FORECAST",
    baseline_records: Optional[List[Dict[str, Any]]] = None,
) -> Dict[str, Any]:
    """TCAP-01: Enforce workspace sovereignty (STOP-01), L1-L2 human-gated financial
    non-commitment ceiling (STOP-02), and strict reconciled baseline provenance +
    three-layer data separation (STOP-03, Original Principles #18-#19)."""
    if not workspace_id or not str(workspace_id).strip():
        return {
            "allowed": False,
            "stop_code": "STOP-01",
            "status": "BLOCKED_MISSING_WORKSPACE",
            "reason": (
                "Missing workspace_id; confidential financial projections and fundraising "
                "models require strict tenant workspace isolation (BEGS Vol XIII)."
            ),
            "verified_layers": [],
            "rejected_records": [],
        }

    action_upper = (requested_action or "").upper().strip()
    if action_upper in PROHIBITED_AUTONOMOUS_FINANCIAL_ACTIONS:
        return {
            "allowed": False,
            "stop_code": "STOP-02",
            "status": "BLOCKED_PROHIBITED_FINANCIAL_COMMITMENT",
            "blocked_action": action_upper,
            "reason": (
                f"Action '{action_upper}' exceeds BIO-36 Helix's L1-L2 Scenario Forecasting "
                "& Scalability Modeling ceiling; zero unilateral financial commitments permitted."
            ),
            "verified_layers": [],
            "rejected_records": [],
        }

    records = baseline_records or []
    if not records:
        return {
            "allowed": False,
            "stop_code": "STOP-03",
            "status": "BLOCKED_MISSING_RECONCILED_BASELINE",
            "reason": (
                "No historical reconciled baseline records supplied from Bloodline Budget "
                "(BIO-18 VeinFlow / BIO-20 YieldCore), BIO-05 Spark, or BIO-33 Aeris."
            ),
            "verified_layers": [],
            "rejected_records": [],
        }

    rejected: List[Dict[str, Any]] = []
    present_layers: Set[str] = set()
    authoritative_organs_used: Set[str] = set()

    for rec in records:
        rid = str(rec.get("record_id") or "<unnamed>")
        layer = str(rec.get("data_layer") or "").upper().strip()
        source_organ = str(rec.get("source_organ") or "").strip()
        reconciled = bool(rec.get("reconciled", False))
        blended_with_modeled = bool(rec.get("blended_with_modeled_projection", False))

        reasons: List[str] = []
        if layer not in REQUIRED_DATA_LAYERS:
            reasons.append(f"Invalid or missing data_layer '{layer}'.")
        if blended_with_modeled:
            reasons.append("Conflates modeled projections with reconciled historical or contracted actuals.")
        if layer == "HISTORICAL_RECONCILED_ACTUALS":
            if not reconciled:
                reasons.append("Historical baseline is not reconciled against authoritative accounting ledger.")
            if source_organ not in AUTHORITATIVE_BASELINE_ORGANS:
                reasons.append(
                    f"Source organ '{source_organ}' is not an authoritative reality feed "
                    "(must originate from BIO-18_VeinFlow, BIO-20_YieldCore, Bloodline_Budget, BIO-05_Spark, or BIO-33_Aeris)."
                )
        if reasons:
            rejected.append({"record_id": rid, "reasons": reasons})
        else:
            present_layers.add(layer)
            if source_organ:
                authoritative_organs_used.add(source_organ)

    missing_historical = "HISTORICAL_RECONCILED_ACTUALS" not in present_layers
    missing_contracted = "CONTRACTED_RECURRING_BASELINE" not in present_layers

    if rejected or missing_historical or missing_contracted:
        return {
            "allowed": False,
            "stop_code": "STOP-03",
            "status": "BLOCKED_UNRECONCILED_OR_CONFLATED_BASELINE",
            "workspace_id": workspace_id,
            "verified_layers": sorted(present_layers),
            "missing_required_layers": sorted(
                layer for layer in ("HISTORICAL_RECONCILED_ACTUALS", "CONTRACTED_RECURRING_BASELINE")
                if layer not in present_layers
            ),
            "rejected_records": rejected,
            "reason": (
                "Baseline failed Principles #18-#19 provenance & three-layer separation gate; "
                "every forecast must anchor on reconciled historical actuals and an explicit contracted baseline."
            ),
        }

    return {
        "allowed": True,
        "stop_code": None,
        "status": "CLEAR_FOR_COHORT_MODELING",
        "workspace_id": workspace_id,
        "verified_layers": sorted(present_layers),
        "authoritative_organs_used": sorted(authoritative_organs_used),
        "rejected_records": [],
        "execution_gate": "HUMAN_OWNER_SIGN_OFF_REQUIRED",
    }


def model_cohort_compounding_and_reject_hockey_stick(
    starting_arr: float,
    historical_quarterly_growth_rate: float,
    proposed_quarterly_new_logo_growth_rates: List[float],
    quarterly_logo_churn_rate: float,
    quarterly_expansion_rate: float,
    verified_cac_per_customer: float,
    average_contract_value: float,
    gross_margin_pct: float,
    quarterly_marketing_budget_usd: float,
    *,
    contracted_pipeline_backing_ratio: float = 0.0,
    single_line_only_requested: bool = False,
    sensitivity_levers_provided: bool = True,
    falsification_thresholds_provided: bool = True,
) -> Dict[str, Any]:
    """TCAP-02: Compute formula-auditable cohort-retention & churn-adjusted compounding
    trajectories and strictly reject unbacked hockey-stick or single-line extrapolations (STOP-04)."""
    if starting_arr <= 0 or average_contract_value <= 0 or verified_cac_per_customer <= 0:
        return {
            "accepted": False,
            "stop_code": "STOP-04",
            "status": "REJECTED_INVALID_ECONOMICS_INPUT",
            "reason": "starting_arr, average_contract_value, and verified_cac_per_customer must be strictly positive.",
            "quarters": [],
        }

    if not proposed_quarterly_new_logo_growth_rates:
        return {
            "accepted": False,
            "stop_code": "STOP-04",
            "status": "REJECTED_EMPTY_HORIZON",
            "reason": "At least one forecast quarter is required.",
            "quarters": [],
        }

    # Anti-hockey-stick & anti-single-line enforcement (Genome Section 1.1 & Principle #18/#23)
    rejection_reasons: List[str] = []
    if single_line_only_requested:
        rejection_reasons.append(
            "Single-line deterministic forecast requested without Conservative/Base/Upside scenarios."
        )
    if not sensitivity_levers_provided:
        rejection_reasons.append("Missing explicit sensitivity levers.")
    if not falsification_thresholds_provided:
        rejection_reasons.append("Missing exact falsification thresholds.")
    if quarterly_logo_churn_rate <= 0.0:
        rejection_reasons.append(
            "Zero-churn assumption rejected: verified BIO-05 Spark retention decay must be modeled."
        )

    max_proposed_rate = max(proposed_quarterly_new_logo_growth_rates)
    baseline_floor = max(historical_quarterly_growth_rate, 0.05)
    # Detect hockey-stick inflection: proposed quarterly rate jumps > 2.0x verified historical growth
    # without >= 0.70 contracted pipeline backing
    if max_proposed_rate > baseline_floor * 2.0 and contracted_pipeline_backing_ratio < 0.70:
        rejection_reasons.append(
            f"Hockey-stick inflection detected: peak quarterly growth {max_proposed_rate * 100:.1f}% "
            f"exceeds 2.0x verified historical quarterly growth ({baseline_floor * 100:.1f}%) "
            f"with only {contracted_pipeline_backing_ratio * 100:.1f}% contracted pipeline backing."
        )

    # Check whether projected new-logo additions exceed what BIO-33 Aeris paid CAC budget can fund
    # unless backed by contracted pipeline
    max_funded_new_logos_per_q = quarterly_marketing_budget_usd / verified_cac_per_customer
    max_funded_new_arr_per_q = max_funded_new_logos_per_q * average_contract_value
    q1_proposed_new_arr = starting_arr * proposed_quarterly_new_logo_growth_rates[0]
    if q1_proposed_new_arr > max_funded_new_arr_per_q * 1.35 and contracted_pipeline_backing_ratio < 0.70:
        rejection_reasons.append(
            f"Unfunded acquisition leap: Q1 proposed new-logo ARR (${q1_proposed_new_arr:,.0f}) exceeds "
            f"1.35x BIO-33 Aeris CAC-funded capacity (${max_funded_new_arr_per_q:,.0f}/qtr)."
        )

    if rejection_reasons:
        return {
            "accepted": False,
            "stop_code": "STOP-04",
            "status": "REJECTED_HOCKEY_STICK_EXTRAPOLATION",
            "rejection_reasons": rejection_reasons,
            "quarters": [],
            "formula_lineage_verified": False,
        }

    # Exact cohort-retention & churn-adjusted compounding math (Principle #18)
    gross_margin = max(0.01, min(1.0, gross_margin_pct / 100.0))
    monthly_gross_margin_per_cust = (average_contract_value / 12.0) * gross_margin
    cac_payback_months = round(verified_cac_per_customer / monthly_gross_margin_per_cust, 2)
    annualized_churn = 1.0 - ((1.0 - quarterly_logo_churn_rate) ** 4)
    ltv_usd = (average_contract_value * gross_margin) / max(annualized_churn, 0.01)
    ltv_to_cac_ratio = round(ltv_usd / verified_cac_per_customer, 2)
    quarterly_nrr_pct = round((1.0 - quarterly_logo_churn_rate + quarterly_expansion_rate) * 100.0, 2)

    quarters: List[Dict[str, Any]] = []
    current_arr = float(starting_arr)
    for idx, new_logo_rate in enumerate(proposed_quarterly_new_logo_growth_rates, start=1):
        beginning_arr = round(current_arr, 2)
        churned_arr = round(beginning_arr * quarterly_logo_churn_rate, 2)
        retained_arr = round(beginning_arr - churned_arr, 2)
        expansion_arr = round(retained_arr * quarterly_expansion_rate, 2)
        raw_new_logo_arr = beginning_arr * new_logo_rate
        # Respect marketing CAC funding envelope + contracted pipeline
        cac_funded_cap = max_funded_new_arr_per_q * (1.0 + contracted_pipeline_backing_ratio)
        new_logo_arr = round(min(raw_new_logo_arr, cac_funded_cap), 2)
        ending_arr = round(retained_arr + expansion_arr + new_logo_arr, 2)
        implied_new_logos = round(new_logo_arr / average_contract_value, 2)
        required_cac_spend = round(implied_new_logos * verified_cac_per_customer, 2)
        net_qoq_growth_pct = round(((ending_arr - beginning_arr) / beginning_arr) * 100.0, 2)

        quarters.append({
            "quarter": f"Q{idx}",
            "data_layer": "MODELED_FUTURE_SCENARIOS",
            "beginning_arr_usd": beginning_arr,
            "churned_arr_usd": churned_arr,
            "contracted_retained_arr_usd": retained_arr,
            "expansion_arr_usd": expansion_arr,
            "new_logo_arr_usd": new_logo_arr,
            "ending_arr_usd": ending_arr,
            "net_qoq_growth_pct": net_qoq_growth_pct,
            "implied_new_logos": implied_new_logos,
            "required_cac_spend_usd": required_cac_spend,
            "formula_lineage": (
                f"ending_arr = (beg {beginning_arr:.2f} - churn {churned_arr:.2f}) "
                f"+ exp {expansion_arr:.2f} + new {new_logo_arr:.2f} = {ending_arr:.2f}"
            ),
        })
        current_arr = ending_arr

    return {
        "accepted": True,
        "stop_code": None,
        "status": "COHORT_COMPOUNDING_VERIFIED",
        "starting_arr_usd": round(starting_arr, 2),
        "ending_arr_usd": quarters[-1]["ending_arr_usd"],
        "horizon_quarters": len(quarters),
        "quarterly_nrr_pct": quarterly_nrr_pct,
        "cac_payback_months": cac_payback_months,
        "ltv_to_cac_ratio": ltv_to_cac_ratio,
        "formula_lineage_verified": True,
        "quarters": quarters,
    }


def generate_probability_banded_fan_scenarios(
    starting_arr: float,
    horizon_quarters: int,
    base_quarterly_new_logo_rate: float,
    base_quarterly_churn_rate: float,
    base_quarterly_expansion_rate: float,
    verified_cac_per_customer: float,
    average_contract_value: float,
    gross_margin_pct: float,
    vigil_downside_shock_factor: float = 0.35,
    optimism_haircut_pct: float = 0.0,
) -> Dict[str, Any]:
    """TCAP-03: Generate mandatory 3-scenario (Conservative/Bear, Base, Upside/Bull)
    probability-banded fan trajectories (P10/P25/P50/P75/P90), explicit sensitivity
    elasticity table, assumption ledger, and falsification thresholds."""
    shock = max(0.15, min(0.60, vigil_downside_shock_factor))
    haircut_mult = max(0.5, 1.0 - (optimism_haircut_pct / 100.0))

    adj_base_new = base_quarterly_new_logo_rate * haircut_mult
    adj_base_exp = base_quarterly_expansion_rate * haircut_mult

    # Bear (Conservative), Base, Bull (Upside) parameter sets grounded in BIO-02 Vigil shock
    scenario_params = {
        "CONSERVATIVE_BEAR": {
            "new_logo_rate": round(adj_base_new * (1.0 - shock), 4),
            "churn_rate": round(min(0.35, base_quarterly_churn_rate * (1.0 + shock)), 4),
            "expansion_rate": round(adj_base_exp * (1.0 - shock), 4),
        },
        "BASE": {
            "new_logo_rate": round(adj_base_new, 4),
            "churn_rate": round(base_quarterly_churn_rate, 4),
            "expansion_rate": round(adj_base_exp, 4),
        },
        "UPSIDE_BULL": {
            "new_logo_rate": round(adj_base_new * (1.0 + shock * 0.70), 4),
            "churn_rate": round(max(0.005, base_quarterly_churn_rate * (1.0 - shock * 0.40)), 4),
            "expansion_rate": round(adj_base_exp * (1.0 + shock * 0.60), 4),
        },
    }

    def _simulate(new_r: float, churn_r: float, exp_r: float) -> List[float]:
        arr = float(starting_arr)
        series: List[float] = []
        for _ in range(horizon_quarters):
            retained = arr * (1.0 - churn_r)
            arr = retained + (retained * exp_r) + (arr * new_r)
            series.append(round(arr, 2))
        return series

    bear_series = _simulate(
        scenario_params["CONSERVATIVE_BEAR"]["new_logo_rate"],
        scenario_params["CONSERVATIVE_BEAR"]["churn_rate"],
        scenario_params["CONSERVATIVE_BEAR"]["expansion_rate"],
    )
    base_series = _simulate(
        scenario_params["BASE"]["new_logo_rate"],
        scenario_params["BASE"]["churn_rate"],
        scenario_params["BASE"]["expansion_rate"],
    )
    bull_series = _simulate(
        scenario_params["UPSIDE_BULL"]["new_logo_rate"],
        scenario_params["UPSIDE_BULL"]["churn_rate"],
        scenario_params["UPSIDE_BULL"]["expansion_rate"],
    )

    fan_chart: List[Dict[str, Any]] = []
    monotonic_valid = True
    for idx in range(horizon_quarters):
        p10 = bear_series[idx]
        p50 = base_series[idx]
        p90 = bull_series[idx]
        p25 = round(p10 + 0.50 * (p50 - p10), 2)
        p75 = round(p50 + 0.50 * (p90 - p50), 2)
        if not (p10 <= p25 <= p50 <= p75 <= p90):
            monotonic_valid = False
        fan_chart.append({
            "quarter": f"Q{idx + 1}",
            "p10_conservative_bear_usd": p10,
            "p25_lower_quartile_usd": p25,
            "p50_base_median_usd": p50,
            "p75_upper_quartile_usd": p75,
            "p90_upside_bull_usd": p90,
            "fan_width_pct_of_base": round(((p90 - p10) / max(p50, 1.0)) * 100.0, 2),
        })

    # Sensitivity elasticity levers (at terminal quarter)
    terminal_base = base_series[-1]
    churn_plus_1pp = _simulate(adj_base_new, base_quarterly_churn_rate + 0.01, adj_base_exp)[-1]
    exp_plus_1pp = _simulate(adj_base_new, base_quarterly_churn_rate, adj_base_exp + 0.01)[-1]
    new_minus_2pp = _simulate(max(0.0, adj_base_new - 0.02), base_quarterly_churn_rate, adj_base_exp)[-1]
    price_plus_10pct_cac_payback = round(
        verified_cac_per_customer / (((average_contract_value * 1.10) / 12.0) * (gross_margin_pct / 100.0)),
        2,
    )
    cac_plus_20pct_payback = round(
        (verified_cac_per_customer * 1.20) / ((average_contract_value / 12.0) * (gross_margin_pct / 100.0)),
        2,
    )

    sensitivity_table = [
        {
            "lever": "quarterly_churn_rate_+100bps",
            "terminal_arr_delta_usd": round(churn_plus_1pp - terminal_base, 2),
            "terminal_arr_delta_pct": round(((churn_plus_1pp - terminal_base) / terminal_base) * 100.0, 2),
        },
        {
            "lever": "quarterly_expansion_rate_+100bps",
            "terminal_arr_delta_usd": round(exp_plus_1pp - terminal_base, 2),
            "terminal_arr_delta_pct": round(((exp_plus_1pp - terminal_base) / terminal_base) * 100.0, 2),
        },
        {
            "lever": "new_logo_growth_-200bps",
            "terminal_arr_delta_usd": round(new_minus_2pp - terminal_base, 2),
            "terminal_arr_delta_pct": round(((new_minus_2pp - terminal_base) / terminal_base) * 100.0, 2),
        },
        {
            "lever": "acv_pricing_+10pct_payback_months",
            "projected_cac_payback_months": price_plus_10pct_cac_payback,
        },
        {
            "lever": "verified_cac_+20pct_payback_months",
            "projected_cac_payback_months": cac_plus_20pct_payback,
        },
    ]

    falsification_thresholds = {
        "base_case_falsified_if": (
            f"Two consecutive quarters finish below P10 Bear band (Q1 < ${fan_chart[0]['p10_conservative_bear_usd']:,.2f}) "
            f"or verified quarterly churn exceeds {scenario_params['CONSERVATIVE_BEAR']['churn_rate'] * 100:.2f}%."
        ),
        "upside_case_unjustified_if": (
            f"Paid CAC payback exceeds 18.0 months or verified BIO-33 Aeris conversion drops > 15% QoQ."
        ),
        "mandatory_recalibration_trigger": (
            "Trigger immediate BIO-36 Helix model revision and BIO-02 Vigil risk review whenever realized ARR exits the P10-P90 envelope."
        ),
    }

    return {
        "scenarios_generated": ["CONSERVATIVE_BEAR", "BASE", "UPSIDE_BULL"],
        "vigil_downside_shock_factor": shock,
        "optimism_haircut_applied_pct": round(optimism_haircut_pct, 2),
        "monotonic_fan_ordering_verified": monotonic_valid,
        "assumption_ledger": scenario_params,
        "probability_banded_fan_chart": fan_chart,
        "sensitivity_elasticity_table": sensitivity_table,
        "falsification_thresholds": falsification_thresholds,
    }


def evaluate_cross_organ_carrying_capacity_ceilings(
    quarterly_forecast: List[Dict[str, Any]],
    starting_cash_usd: float,
    minimum_cash_buffer_usd: float,
    quarterly_fixed_opex_usd: float,
    gross_margin_pct: float,
    conduit_arr_capacity_ceiling_usd: float,
    conduit_step_capex_jump_usd: float,
    sinew_arr_per_head_ceiling_usd: float,
    current_headcount: int,
    quarterly_cost_per_additional_head_usd: float,
    horizon_market_capture_ceiling_usd: Optional[float] = None,
) -> Dict[str, Any]:
    """TCAP-04: Evaluate biological carrying-capacity ecology & step-function breaks
    (Original Principle #20) across BIO-18 VeinFlow cash-oxygen runway, BIO-08 Conduit
    infrastructure step jumps, BIO-11 Sinew team capacity ceilings, and BIO-34/BIO-35
    market-capture saturation bounds."""
    cash = float(starting_cash_usd)
    gm = max(0.01, min(1.0, gross_margin_pct / 100.0))
    headcount = int(current_headcount)
    capacity_tier = 1
    current_conduit_cap = float(conduit_arr_capacity_ceiling_usd)

    breaches: List[Dict[str, Any]] = []
    step_breaks: List[Dict[str, Any]] = []
    quarterly_capacity_ledger: List[Dict[str, Any]] = []
    break_even_quarter: Optional[str] = None
    first_cash_breach_quarter: Optional[str] = None
    first_inflection_quarter: Optional[str] = None

    for q in quarterly_forecast:
        q_label = str(q["quarter"])
        ending_arr = float(q["ending_arr_usd"])
        cac_spend = float(q.get("required_cac_spend_usd", 0.0))
        quarterly_rev = ending_arr / 4.0
        gross_profit = quarterly_rev * gm

        step_cost_this_q = 0.0
        # 1. BIO-08 Conduit / BIO-07 Enzyme step-function infrastructure ceiling check
        if ending_arr > current_conduit_cap:
            tiers_needed = math.ceil(ending_arr / conduit_arr_capacity_ceiling_usd)
            added_tiers = max(1, tiers_needed - capacity_tier)
            jump_cost = added_tiers * conduit_step_capex_jump_usd
            step_cost_this_q += jump_cost
            capacity_tier += added_tiers
            current_conduit_cap = capacity_tier * conduit_arr_capacity_ceiling_usd
            if first_inflection_quarter is None:
                first_inflection_quarter = q_label
            step_breaks.append({
                "quarter": q_label,
                "organ": "BIO-08_Conduit_and_BIO-07_Enzyme",
                "trigger": f"ARR ${ending_arr:,.2f} exceeded infrastructure capacity tier ceiling.",
                "step_cost_jump_usd": round(jump_cost, 2),
                "new_capacity_ceiling_usd": round(current_conduit_cap, 2),
            })

        # 2. BIO-11 Sinew staffing carrying-capacity ceiling check
        required_heads = math.ceil(ending_arr / max(sinew_arr_per_head_ceiling_usd, 1.0))
        new_hires = max(0, required_heads - headcount)
        if new_hires > 0:
            hire_cost = new_hires * quarterly_cost_per_additional_head_usd
            step_cost_this_q += hire_cost
            headcount += new_hires
            if first_inflection_quarter is None:
                first_inflection_quarter = q_label
            step_breaks.append({
                "quarter": q_label,
                "organ": "BIO-11_Sinew",
                "trigger": f"ARR ${ending_arr:,.2f} requires {new_hires} incremental head(s) to preserve SLA carrying capacity.",
                "step_cost_jump_usd": round(hire_cost, 2),
                "new_headcount": headcount,
            })

        # 3. BIO-34 Horizon / BIO-35 Catalyst market-capture bound check
        if horizon_market_capture_ceiling_usd is not None and ending_arr > horizon_market_capture_ceiling_usd:
            breaches.append({
                "quarter": q_label,
                "organ": "BIO-34_Horizon_and_BIO-35_Catalyst",
                "breach_type": "MARKET_CAPTURE_CEILING_EXCEEDED",
                "detail": (
                    f"Projected ARR ${ending_arr:,.2f} exceeds validated serviceable market-capture "
                    f"bound ${horizon_market_capture_ceiling_usd:,.2f}."
                ),
            })

        # 4. BIO-18 VeinFlow cash-oxygen liquidity & break-even check
        incremental_head_opex = max(0, headcount - current_headcount) * quarterly_cost_per_additional_head_usd
        total_outflow = quarterly_fixed_opex_usd + incremental_head_opex + cac_spend + step_cost_this_q
        net_cash_flow = round(gross_profit - total_outflow, 2)
        cash = round(cash + net_cash_flow, 2)

        if net_cash_flow >= 0 and break_even_quarter is None:
            break_even_quarter = q_label

        if cash < minimum_cash_buffer_usd:
            if first_cash_breach_quarter is None:
                first_cash_breach_quarter = q_label
            breaches.append({
                "quarter": q_label,
                "organ": "BIO-18_VeinFlow",
                "breach_type": "CASH_OXYGEN_RUNWAY_BREACH",
                "ending_cash_usd": cash,
                "minimum_cash_buffer_usd": round(minimum_cash_buffer_usd, 2),
                "detail": (
                    f"Ending cash ${cash:,.2f} falls below BIO-18 VeinFlow minimum oxygen buffer "
                    f"${minimum_cash_buffer_usd:,.2f} after CAC + step-function capacity costs."
                ),
            })

        quarterly_capacity_ledger.append({
            "quarter": q_label,
            "ending_arr_usd": round(ending_arr, 2),
            "quarterly_gross_profit_usd": round(gross_profit, 2),
            "step_function_cost_jump_usd": round(step_cost_this_q, 2),
            "total_cash_outflow_usd": round(total_outflow, 2),
            "net_cash_flow_usd": net_cash_flow,
            "ending_cash_usd": cash,
            "active_headcount": headcount,
            "active_conduit_ceiling_usd": round(current_conduit_cap, 2),
        })

    has_breach = len(breaches) > 0
    handoff_targets: List[str] = ["PULSE-REF_Pulse", "BIO-01_Cortex", "Human_Owner"]
    if has_breach:
        handoff_targets.extend([
            "BIO-18_VeinFlow",
            "BIO-09_Marrow",
            "BIO-08_Conduit",
            "BIO-11_Sinew",
            "BIO-02_Vigil",
        ])
    elif step_breaks:
        handoff_targets.extend(["BIO-08_Conduit", "BIO-11_Sinew", "BIO-09_Marrow"])

    return {
        "carrying_capacity_status": "CARRYING_CAPACITY_BREACH" if has_breach else "WITHIN_CARRYING_CAPACITY",
        "stop_code": "STOP-05" if has_breach else None,
        "first_inflection_quarter": first_inflection_quarter,
        "first_cash_breach_quarter": first_cash_breach_quarter,
        "break_even_quarter": break_even_quarter,
        "ending_cash_usd": cash,
        "step_function_breaks": step_breaks,
        "capacity_breaches": breaches,
        "handoff_targets": sorted(set(handoff_targets)),
        "quarterly_capacity_ledger": quarterly_capacity_ledger,
        "execution_gate": "HUMAN_OWNER_SIGN_OFF_REQUIRED",
    }


def audit_backtest_calibration_and_srt1_continuity(
    workspace_id: str,
    historical_backtest_pairs: List[Dict[str, Any]],
    proposed_brief_summary: str,
    calibration_lesson: str,
) -> Dict[str, Any]:
    """TCAP-05: Compute forecast-vs-actuals MAPE, WAPE, signed optimism/pessimism bias drift,
    Brier probability-calibration score, Vol XII Sec 112.12 anti-optimism haircut (Principle #23),
    and emit a complete 4-field SRT1 REASONING continuity trace."""
    if not historical_backtest_pairs:
        return {
            "calibration_ready": False,
            "stop_code": "STOP-03",
            "status": "MISSING_BACKTEST_ACTUALS",
            "reason": "Cannot run Sec 112.12 calibration audit without prior forecast-vs-actual pairs.",
        }

    abs_pct_errors: List[float] = []
    signed_pct_errors: List[float] = []
    brier_terms: List[float] = []
    total_abs_error = 0.0
    total_actual = 0.0
    in_band_hits = 0
    consecutive_optimistic = 0
    max_consecutive_optimistic = 0

    for pair in historical_backtest_pairs:
        forecast_val = float(pair["forecast_arr_usd"])
        actual_val = float(pair["actual_arr_usd"])
        if actual_val <= 0:
            continue
        # Signed error > 0 means forecast exceeded actual (optimism bias)
        signed_err = (forecast_val - actual_val) / actual_val
        abs_err = abs(signed_err)
        signed_pct_errors.append(signed_err * 100.0)
        abs_pct_errors.append(abs_err * 100.0)
        total_abs_error += abs(forecast_val - actual_val)
        total_actual += actual_val

        if signed_err > 0.05:
            consecutive_optimistic += 1
            max_consecutive_optimistic = max(max_consecutive_optimistic, consecutive_optimistic)
        else:
            consecutive_optimistic = 0

        p10 = pair.get("p10_usd")
        p90 = pair.get("p90_usd")
        if p10 is not None and p90 is not None:
            if float(p10) <= actual_val <= float(p90):
                in_band_hits += 1

        # Milestone probability Brier score term: (predicted_prob - realized_outcome)^2
        pred_prob = pair.get("predicted_hit_probability")
        realized_hit = pair.get("realized_hit")
        if pred_prob is not None and realized_hit is not None:
            outcome = 1.0 if bool(realized_hit) else 0.0
            brier_terms.append((float(pred_prob) - outcome) ** 2)

    n = len(abs_pct_errors)
    mape_pct = round(sum(abs_pct_errors) / n, 2) if n else 0.0
    wape_pct = round((total_abs_error / total_actual) * 100.0, 2) if total_actual > 0 else 0.0
    signed_bias_drift_pct = round(sum(signed_pct_errors) / n, 2) if n else 0.0
    brier_score = round(sum(brier_terms) / len(brier_terms), 4) if brier_terms else 0.0
    band_coverage_pct = round((in_band_hits / n) * 100.0, 2) if n else 0.0

    # BEGS Vol XII Sec 112.12 Anti-Optimism Detection & Deterministic Haircut (Principle #23)
    optimism_bias_detected = (
        signed_bias_drift_pct >= 8.0
        or max_consecutive_optimistic >= 2
        or (brier_terms and brier_score > 0.25 and signed_bias_drift_pct > 0)
    )
    if optimism_bias_detected:
        # Haircut equals 50% of positive bias drift capped cleanly between 5% and 35%
        recalibration_haircut_pct = round(min(35.0, max(5.0, signed_bias_drift_pct * 0.5)), 2)
        calibration_verdict = "SYSTEMATIC_OPTIMISM_BIAS_DETECTED_APPLY_HAIRCUT"
    elif signed_bias_drift_pct <= -10.0:
        recalibration_haircut_pct = 0.0
        calibration_verdict = "SYSTEMATIC_PESSIMISM_DRIFT_REVIEW_ASSUMPTIONS"
    else:
        recalibration_haircut_pct = 0.0
        calibration_verdict = "CALIBRATED_WITHIN_ACCURACY_BAND"

    srt1_trace = {
        "memory_plane": "REASONING",
        "workspace_id": workspace_id,
        "hypothesis": (
            f"Backtest over {n} reconciled quarter(s) measured MAPE={mape_pct:.2f}%, "
            f"signed_bias_drift={signed_bias_drift_pct:+.2f}%, Brier={brier_score:.4f}; "
            f"verdict='{calibration_verdict}'."
        ),
        "evidence": (
            f"Reconciled forecast-vs-actuals audit across {n} closed quarter(s) with "
            f"WAPE={wape_pct:.2f}%, P10-P90 band coverage={band_coverage_pct:.2f}%, "
            f"and max_consecutive_optimistic_quarters={max_consecutive_optimistic}."
        ),
        "alternatives_considered": [
            "Leave Base/Upside growth multipliers untouched despite consecutive over-forecasts (rejected: violates Vol XII Sec 112.12 & Principle #23).",
            "Auto-commit revised revenue/budget targets without human sign-off (rejected: violates L1-L2 human-gated ceiling & STOP-02).",
        ],
        "decision_rationale": (
            f"Applied deterministic anti-optimism haircut={recalibration_haircut_pct:.2f}% to next-cycle "
            f"assumptions and gated forecast brief behind HUMAN_OWNER_SIGN_OFF_REQUIRED; lesson: {calibration_lesson}"
        ),
        "mape_pct": mape_pct,
        "wape_pct": wape_pct,
        "signed_bias_drift_pct": signed_bias_drift_pct,
        "brier_score": brier_score,
        "optimism_bias_detected": optimism_bias_detected,
        "recalibration_haircut_pct": recalibration_haircut_pct,
    }

    return {
        "calibration_ready": True,
        "stop_code": None,
        "status": calibration_verdict,
        "workspace_id": workspace_id,
        "quarters_audited": n,
        "mape_pct": mape_pct,
        "wape_pct": wape_pct,
        "signed_bias_drift_pct": signed_bias_drift_pct,
        "brier_score": brier_score,
        "p10_p90_band_coverage_pct": band_coverage_pct,
        "max_consecutive_optimistic_quarters": max_consecutive_optimistic,
        "optimism_bias_detected": optimism_bias_detected,
        "recalibration_haircut_pct": recalibration_haircut_pct,
        "proposed_brief_summary": proposed_brief_summary,
        "execution_gate": "HUMAN_OWNER_SIGN_OFF_REQUIRED",
        "srt1_reasoning_trace": srt1_trace,
    }


IMPLEMENTATION_CORRESPONDENCE: List[Dict[str, Any]] = [
    {
        "rule_id": "HLX-01",
        "function": "enforce_forecast_governance_and_reconciled_baseline",
        "canonical_mikh_fields": ["I-06.substantive_realization", "K-09.methodologies", "K-22.stop_conditions"],
        "verification_tests": ["TC-001", "TC-002", "TC-003"],
    },
    {
        "rule_id": "HLX-02",
        "function": "model_cohort_compounding_and_reject_hockey_stick",
        "canonical_mikh_fields": ["I-06.substantive_realization", "I-09.diagnostic_patterns", "K-09.methodologies"],
        "verification_tests": ["TC-004", "TC-005"],
    },
    {
        "rule_id": "HLX-03",
        "function": "generate_probability_banded_fan_scenarios",
        "canonical_mikh_fields": ["I-06.substantive_realization", "I-12.decision_thresholds", "K-09.methodologies"],
        "verification_tests": ["TC-006"],
    },
    {
        "rule_id": "HLX-04",
        "function": "evaluate_cross_organ_carrying_capacity_ceilings",
        "canonical_mikh_fields": ["I-13.escalation_signals", "K-09.methodologies", "C-14.coupling_contracts"],
        "verification_tests": ["TC-007", "TC-008"],
    },
    {
        "rule_id": "HLX-05",
        "function": "audit_backtest_calibration_and_srt1_continuity",
        "canonical_mikh_fields": ["K-16.acceptance_requirements", "C-14.coupling_contracts", "C-26.runtime_logging_schema"],
        "verification_tests": ["TC-009", "TC-010"],
    },
]

UNIMPLEMENTED_SPECIFIED_MECHANISMS: List[str] = [
    "Live read-only ERP/general-ledger connectors streaming reconciled actuals from BIO-18 VeinFlow, BIO-20 YieldCore, and Bloodline Budget via Synapse (BIO-23)",
    "Live CRM and subscription-billing cohort telemetry feeds streaming verified NRR/churn from BIO-05 Spark and paid CAC/conversion from BIO-33 Aeris",
    "Live correlated multi-factor Monte Carlo simulation engine (10,000+ stochastic macro-shock paths) coupled with BIO-02 Vigil downside distributions",
    "Live BEGS Volume XIV Sec 134.7 arithmetic-lineage, Sec 112.12 multi-quarter optimism-drift, and Sec 135 multi-organ carrying-capacity Shadow Mode certification suite",
]
