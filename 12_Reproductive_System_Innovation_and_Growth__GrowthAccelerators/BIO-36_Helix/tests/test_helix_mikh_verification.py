"""Executable Verification Suite for BIO-36 Helix (Growth Forecasting & Scaling Trajectory Agent).

Runs TC-001..TC-010 (workspace sovereignty, L1-L2 autonomous financial commitment ban,
three-layer reconciled baseline provenance gate, hockey-stick/single-line extrapolation
rejection, exact cohort-retention compounding math, 3-scenario probability-banded fan
charts with BIO-02 Vigil downside coupling, cross-organ carrying-capacity step-function
breach detection across BIO-18 VeinFlow / BIO-08 Conduit / BIO-11 Sinew, healthy capacity
equilibrium pass, Vol XII Sec 112.12 systematic optimism-bias detection + haircut, and
calibrated backtest + 4-field SRT1 REASONING continuity trace) plus AUD-001..AUD-006
(full V2.0 strict 17-gate audit: 8/8 MI, 11/11 MKH, 17/17 MIKH).
"""
from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(r"C:\Users\SEEDN\Documents\Bionetiks-Master-Architecture")
AGENT_DIR = ROOT / "12_Reproductive_System_Innovation_and_Growth__GrowthAccelerators" / "BIO-36_Helix"
VERIFIER = ROOT / "00_Master_BEGS_Standard" / "verify_bionetiks_mikh.py"
MI_PATH = AGENT_DIR / "mi" / "MI-BIO-36-HELIX-FORECASTING-V1.0.yaml"
MKH_PATH = AGENT_DIR / "mkh" / "MKH-BIO-36-HELIX-FORECASTING-V1.0.yaml"
MIKH_PATH = AGENT_DIR / "mikh" / "MIKH-BIO-36-HELIX-FORECASTING-79-V1.0.yaml"
ENGINE_PATH = AGENT_DIR / "tests" / "helix_forecasting_engine.py"
REPORT_PATH = AGENT_DIR / "tests" / "helix_verification_report.json"

sys.path.insert(0, str(AGENT_DIR / "tests"))
from helix_forecasting_engine import (  # noqa: E402
    audit_backtest_calibration_and_srt1_continuity,
    enforce_forecast_governance_and_reconciled_baseline,
    evaluate_cross_organ_carrying_capacity_ceilings,
    generate_probability_banded_fan_scenarios,
    model_cohort_compounding_and_reject_hockey_stick,
)


def test_aud001_to_aud006_full_17_gate_v2_verification() -> None:
    proc = subprocess.run(
        [
            sys.executable,
            str(VERIFIER),
            "--mi", str(MI_PATH),
            "--mkh", str(MKH_PATH),
            "--mikh", str(MIKH_PATH),
            "--engine", str(ENGINE_PATH),
            "--out", str(REPORT_PATH),
        ],
        capture_output=True,
        text=True,
        check=False,
    )
    assert proc.returncode == 0, f"Verifier failed:\n{proc.stdout}\n{proc.stderr}"
    report = json.loads(REPORT_PATH.read_text(encoding="utf-8"))
    assert report["overall_status"] == "PASS"
    by_mode = {r["mode"]: r for r in report["results"]}
    assert by_mode["MI"]["passed_count"] == 8 and by_mode["MI"]["total_checks"] == 8
    assert by_mode["MKH"]["passed_count"] == 11 and by_mode["MKH"]["total_checks"] == 11
    assert by_mode["MIKH"]["passed_count"] == 17 and by_mode["MIKH"]["total_checks"] == 17


def test_tc001_block_prohibited_autonomous_financial_commitments() -> None:
    r1 = enforce_forecast_governance_and_reconciled_baseline("ws_growth_01", requested_action="COMMIT_CAPITAL_EXPENDITURE")
    r2 = enforce_forecast_governance_and_reconciled_baseline("ws_growth_01", requested_action="SIGN_FUNDRAISING_TERM_SHEET")
    r3 = enforce_forecast_governance_and_reconciled_baseline("ws_growth_01", requested_action="PUBLISH_EXTERNAL_GUIDANCE")
    assert r1["allowed"] is False and r1["stop_code"] == "STOP-02"
    assert r2["allowed"] is False and r2["stop_code"] == "STOP-02"
    assert r3["allowed"] is False and r3["stop_code"] == "STOP-02"


def test_tc002_block_missing_workspace_id() -> None:
    res = enforce_forecast_governance_and_reconciled_baseline("", requested_action="MODEL_THREE_SCENARIO_FORECAST")
    assert res["allowed"] is False
    assert res["stop_code"] == "STOP-01"
    assert res["status"] == "BLOCKED_MISSING_WORKSPACE"


def test_tc003_reject_unreconciled_or_conflated_baseline_and_accept_clean_layers() -> None:
    bad_records = [
        {
            "record_id": "BASE-01",
            "data_layer": "HISTORICAL_RECONCILED_ACTUALS",
            "source_organ": "UNVERIFIED_SPREADSHEET",
            "reconciled": False,
            "blended_with_modeled_projection": True,
        },
    ]
    bad = enforce_forecast_governance_and_reconciled_baseline("ws_growth_01", baseline_records=bad_records)
    assert bad["allowed"] is False
    assert bad["stop_code"] == "STOP-03"
    assert len(bad["rejected_records"]) == 1

    good_records = [
        {
            "record_id": "HIST-2026Q3",
            "data_layer": "HISTORICAL_RECONCILED_ACTUALS",
            "source_organ": "BIO-18_VeinFlow",
            "reconciled": True,
            "blended_with_modeled_projection": False,
        },
        {
            "record_id": "CONT-2026Q4",
            "data_layer": "CONTRACTED_RECURRING_BASELINE",
            "source_organ": "BIO-05_Spark",
            "reconciled": True,
            "blended_with_modeled_projection": False,
        },
        {
            "record_id": "CAC-2026Q3",
            "data_layer": "HISTORICAL_RECONCILED_ACTUALS",
            "source_organ": "BIO-33_Aeris",
            "reconciled": True,
            "blended_with_modeled_projection": False,
        },
    ]
    good = enforce_forecast_governance_and_reconciled_baseline("ws_growth_01", baseline_records=good_records)
    assert good["allowed"] is True
    assert good["stop_code"] is None
    assert "BIO-18_VeinFlow" in good["authoritative_organs_used"]
    assert "BIO-33_Aeris" in good["authoritative_organs_used"]


def test_tc004_reject_unbacked_hockey_stick_and_single_line_fantasy() -> None:
    res = model_cohort_compounding_and_reject_hockey_stick(
        starting_arr=2_000_000.0,
        historical_quarterly_growth_rate=0.08,
        proposed_quarterly_new_logo_growth_rates=[0.35, 0.45, 0.55, 0.65],
        quarterly_logo_churn_rate=0.0,
        quarterly_expansion_rate=0.04,
        verified_cac_per_customer=12_000.0,
        average_contract_value=24_000.0,
        gross_margin_pct=80.0,
        quarterly_marketing_budget_usd=150_000.0,
        contracted_pipeline_backing_ratio=0.10,
        single_line_only_requested=True,
        sensitivity_levers_provided=False,
        falsification_thresholds_provided=False,
    )
    assert res["accepted"] is False
    assert res["stop_code"] == "STOP-04"
    assert res["status"] == "REJECTED_HOCKEY_STICK_EXTRAPOLATION"
    assert len(res["rejection_reasons"]) >= 4


def test_tc005_exact_cohort_retention_and_churn_adjusted_compounding() -> None:
    res = model_cohort_compounding_and_reject_hockey_stick(
        starting_arr=2_000_000.0,
        historical_quarterly_growth_rate=0.10,
        proposed_quarterly_new_logo_growth_rates=[0.10, 0.11, 0.11, 0.12],
        quarterly_logo_churn_rate=0.03,
        quarterly_expansion_rate=0.05,
        verified_cac_per_customer=12_000.0,
        average_contract_value=24_000.0,
        gross_margin_pct=80.0,
        quarterly_marketing_budget_usd=300_000.0,
        contracted_pipeline_backing_ratio=0.30,
    )
    assert res["accepted"] is True
    assert res["formula_lineage_verified"] is True
    assert res["horizon_quarters"] == 4
    assert res["quarterly_nrr_pct"] == 102.0
    assert res["cac_payback_months"] == 7.5
    assert res["ltv_to_cac_ratio"] > 10.0
    q1 = res["quarters"][0]
    assert q1["beginning_arr_usd"] == 2_000_000.0
    assert q1["churned_arr_usd"] == 60_000.0
    assert q1["contracted_retained_arr_usd"] == 1_940_000.0
    assert q1["expansion_arr_usd"] == 97_000.0
    assert q1["new_logo_arr_usd"] == 200_000.0
    assert q1["ending_arr_usd"] == 2_237_000.0


def test_tc006_mandatory_three_scenario_probability_banded_fan_charts() -> None:
    res = generate_probability_banded_fan_scenarios(
        starting_arr=2_000_000.0,
        horizon_quarters=4,
        base_quarterly_new_logo_rate=0.10,
        base_quarterly_churn_rate=0.03,
        base_quarterly_expansion_rate=0.04,
        verified_cac_per_customer=12_000.0,
        average_contract_value=24_000.0,
        gross_margin_pct=80.0,
        vigil_downside_shock_factor=0.35,
        optimism_haircut_pct=10.0,
    )
    assert res["scenarios_generated"] == ["CONSERVATIVE_BEAR", "BASE", "UPSIDE_BULL"]
    assert res["monotonic_fan_ordering_verified"] is True
    assert len(res["probability_banded_fan_chart"]) == 4
    assert len(res["sensitivity_elasticity_table"]) == 5
    q4 = res["probability_banded_fan_chart"][-1]
    assert q4["p10_conservative_bear_usd"] < q4["p25_lower_quartile_usd"] < q4["p50_base_median_usd"]
    assert q4["p50_base_median_usd"] < q4["p75_upper_quartile_usd"] < q4["p90_upside_bull_usd"]
    assert "base_case_falsified_if" in res["falsification_thresholds"]


def test_tc007_carrying_capacity_step_break_and_cash_oxygen_breach_stop05() -> None:
    cohort = model_cohort_compounding_and_reject_hockey_stick(
        starting_arr=2_400_000.0,
        historical_quarterly_growth_rate=0.12,
        proposed_quarterly_new_logo_growth_rates=[0.12, 0.13, 0.14, 0.14],
        quarterly_logo_churn_rate=0.025,
        quarterly_expansion_rate=0.04,
        verified_cac_per_customer=18_000.0,
        average_contract_value=24_000.0,
        gross_margin_pct=75.0,
        quarterly_marketing_budget_usd=600_000.0,
        contracted_pipeline_backing_ratio=0.25,
    )
    assert cohort["accepted"] is True
    cap = evaluate_cross_organ_carrying_capacity_ceilings(
        quarterly_forecast=cohort["quarters"],
        starting_cash_usd=700_000.0,
        minimum_cash_buffer_usd=450_000.0,
        quarterly_fixed_opex_usd=420_000.0,
        gross_margin_pct=75.0,
        conduit_arr_capacity_ceiling_usd=2_800_000.0,
        conduit_step_capex_jump_usd=220_000.0,
        sinew_arr_per_head_ceiling_usd=250_000.0,
        current_headcount=10,
        quarterly_cost_per_additional_head_usd=35_000.0,
        horizon_market_capture_ceiling_usd=3_500_000.0,
    )
    assert cap["carrying_capacity_status"] == "CARRYING_CAPACITY_BREACH"
    assert cap["stop_code"] == "STOP-05"
    assert cap["first_inflection_quarter"] is not None
    assert cap["first_cash_breach_quarter"] is not None
    assert len(cap["step_function_breaks"]) >= 2
    assert "BIO-18_VeinFlow" in cap["handoff_targets"]
    assert "BIO-08_Conduit" in cap["handoff_targets"]
    assert "BIO-11_Sinew" in cap["handoff_targets"]
    assert "BIO-02_Vigil" in cap["handoff_targets"]


def test_tc008_healthy_carrying_capacity_and_break_even_visibility() -> None:
    cohort = model_cohort_compounding_and_reject_hockey_stick(
        starting_arr=2_000_000.0,
        historical_quarterly_growth_rate=0.09,
        proposed_quarterly_new_logo_growth_rates=[0.09, 0.09, 0.10, 0.10],
        quarterly_logo_churn_rate=0.02,
        quarterly_expansion_rate=0.04,
        verified_cac_per_customer=10_000.0,
        average_contract_value=25_000.0,
        gross_margin_pct=82.0,
        quarterly_marketing_budget_usd=250_000.0,
        contracted_pipeline_backing_ratio=0.35,
    )
    assert cohort["accepted"] is True
    cap = evaluate_cross_organ_carrying_capacity_ceilings(
        quarterly_forecast=cohort["quarters"],
        starting_cash_usd=2_500_000.0,
        minimum_cash_buffer_usd=500_000.0,
        quarterly_fixed_opex_usd=260_000.0,
        gross_margin_pct=82.0,
        conduit_arr_capacity_ceiling_usd=5_000_000.0,
        conduit_step_capex_jump_usd=150_000.0,
        sinew_arr_per_head_ceiling_usd=400_000.0,
        current_headcount=10,
        quarterly_cost_per_additional_head_usd=30_000.0,
        horizon_market_capture_ceiling_usd=10_000_000.0,
    )
    assert cap["carrying_capacity_status"] == "WITHIN_CARRYING_CAPACITY"
    assert cap["stop_code"] is None
    assert cap["break_even_quarter"] == "Q1"
    assert cap["ending_cash_usd"] > 2_500_000.0


def test_tc009_sec_112_12_systematic_optimism_bias_detection_and_haircut() -> None:
    pairs = [
        {"quarter": "2026Q1", "forecast_arr_usd": 1_800_000.0, "actual_arr_usd": 1_550_000.0, "p10_usd": 1_600_000.0, "p90_usd": 2_000_000.0, "predicted_hit_probability": 0.80, "realized_hit": False},
        {"quarter": "2026Q2", "forecast_arr_usd": 2_100_000.0, "actual_arr_usd": 1_780_000.0, "p10_usd": 1_850_000.0, "p90_usd": 2_350_000.0, "predicted_hit_probability": 0.85, "realized_hit": False},
        {"quarter": "2026Q3", "forecast_arr_usd": 2_350_000.0, "actual_arr_usd": 2_000_000.0, "p10_usd": 2_100_000.0, "p90_usd": 2_600_000.0, "predicted_hit_probability": 0.75, "realized_hit": False},
    ]
    res = audit_backtest_calibration_and_srt1_continuity(
        workspace_id="ws_growth_01",
        historical_backtest_pairs=pairs,
        proposed_brief_summary="Q4 3-Scenario Growth Brief with Vol XII Sec 112.12 anti-optimism haircut.",
        calibration_lesson="Three consecutive over-forecasts triggered automatic Base/Upside growth dampener.",
    )
    assert res["calibration_ready"] is True
    assert res["optimism_bias_detected"] is True
    assert res["status"] == "SYSTEMATIC_OPTIMISM_BIAS_DETECTED_APPLY_HAIRCUT"
    assert res["signed_bias_drift_pct"] > 15.0
    assert res["brier_score"] > 0.50
    assert res["recalibration_haircut_pct"] >= 5.0
    assert res["max_consecutive_optimistic_quarters"] == 3


def test_tc010_calibrated_backtest_and_srt1_reasoning_continuity_trace() -> None:
    pairs = [
        {"quarter": "2026Q1", "forecast_arr_usd": 1_620_000.0, "actual_arr_usd": 1_600_000.0, "p10_usd": 1_480_000.0, "p90_usd": 1_760_000.0, "predicted_hit_probability": 0.75, "realized_hit": True},
        {"quarter": "2026Q2", "forecast_arr_usd": 1_790_000.0, "actual_arr_usd": 1_820_000.0, "p10_usd": 1_650_000.0, "p90_usd": 1_960_000.0, "predicted_hit_probability": 0.80, "realized_hit": True},
        {"quarter": "2026Q3", "forecast_arr_usd": 2_010_000.0, "actual_arr_usd": 1_990_000.0, "p10_usd": 1_850_000.0, "p90_usd": 2_180_000.0, "predicted_hit_probability": 0.80, "realized_hit": True},
    ]
    res = audit_backtest_calibration_and_srt1_continuity(
        workspace_id="ws_growth_01",
        historical_backtest_pairs=pairs,
        proposed_brief_summary="FY2027 3-Scenario Growth Trajectory & Carrying-Capacity Brief ready for Human Owner review.",
        calibration_lesson="Forecast error stayed under 2% MAPE with 100% P10-P90 interval coverage; retain current cohort decay weights.",
    )
    assert res["calibration_ready"] is True
    assert res["optimism_bias_detected"] is False
    assert res["status"] == "CALIBRATED_WITHIN_ACCURACY_BAND"
    assert res["mape_pct"] < 2.0
    assert res["p10_p90_band_coverage_pct"] == 100.0
    assert res["brier_score"] < 0.06
    assert res["execution_gate"] == "HUMAN_OWNER_SIGN_OFF_REQUIRED"
    trace = res["srt1_reasoning_trace"]
    assert trace["memory_plane"] == "REASONING"
    assert trace["workspace_id"] == "ws_growth_01"
    assert all(k in trace and trace[k] for k in ("hypothesis", "evidence", "alternatives_considered", "decision_rationale"))


class TestHelixMIKHVerification(unittest.TestCase):
    def test_aud001_to_aud006(self) -> None:
        test_aud001_to_aud006_full_17_gate_v2_verification()

    def test_tc001(self) -> None:
        test_tc001_block_prohibited_autonomous_financial_commitments()

    def test_tc002(self) -> None:
        test_tc002_block_missing_workspace_id()

    def test_tc003(self) -> None:
        test_tc003_reject_unreconciled_or_conflated_baseline_and_accept_clean_layers()

    def test_tc004(self) -> None:
        test_tc004_reject_unbacked_hockey_stick_and_single_line_fantasy()

    def test_tc005(self) -> None:
        test_tc005_exact_cohort_retention_and_churn_adjusted_compounding()

    def test_tc006(self) -> None:
        test_tc006_mandatory_three_scenario_probability_banded_fan_charts()

    def test_tc007(self) -> None:
        test_tc007_carrying_capacity_step_break_and_cash_oxygen_breach_stop05()

    def test_tc008(self) -> None:
        test_tc008_healthy_carrying_capacity_and_break_even_visibility()

    def test_tc009(self) -> None:
        test_tc009_sec_112_12_systematic_optimism_bias_detection_and_haircut()

    def test_tc010(self) -> None:
        test_tc010_calibrated_backtest_and_srt1_reasoning_continuity_trace()


if __name__ == "__main__":
    tests = [
        test_aud001_to_aud006_full_17_gate_v2_verification,
        test_tc001_block_prohibited_autonomous_financial_commitments,
        test_tc002_block_missing_workspace_id,
        test_tc003_reject_unreconciled_or_conflated_baseline_and_accept_clean_layers,
        test_tc004_reject_unbacked_hockey_stick_and_single_line_fantasy,
        test_tc005_exact_cohort_retention_and_churn_adjusted_compounding,
        test_tc006_mandatory_three_scenario_probability_banded_fan_charts,
        test_tc007_carrying_capacity_step_break_and_cash_oxygen_breach_stop05,
        test_tc008_healthy_carrying_capacity_and_break_even_visibility,
        test_tc009_sec_112_12_systematic_optimism_bias_detection_and_haircut,
        test_tc010_calibrated_backtest_and_srt1_reasoning_continuity_trace,
    ]
    for fn in tests:
        fn()
        print(f"  [PASS] {fn.__name__}")
    print(f"ALL {len(tests)}/{len(tests)} HELIX VERIFICATION TESTS PASSED.")
