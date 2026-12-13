"""Executable Verification Suite for BIO-11 Sinew (Workforce Planning & Capacity Modeling).

Runs TC-001..TC-010 (human-sovereign employment lock, Vol XIV Sec 136 anti-bias firewall, capacity
headroom & single-person bus-factor detection, Hire-vs-Train-vs-Automate rubric, VeinFlow payroll
runway affordability gate, and human-gated staffing proposal + SRT1 trace) plus AUD-001..AUD-006.
"""
from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(r"C:\Users\SEEDN\Documents\Bionetiks-Master-Architecture")
AGENT_DIR = ROOT / "07_Muscular_System_Workforce_and_Execution__BoneMuscle_Synergy_Workforce" / "BIO-11_Sinew"
VERIFIER = ROOT / "00_Master_BEGS_Standard" / "verify_bionetiks_mikh.py"
MI_PATH = AGENT_DIR / "mi" / "MI-BIO-11-SINEW-WORKFORCE-V1.0.yaml"
MKH_PATH = AGENT_DIR / "mkh" / "MKH-BIO-11-SINEW-WORKFORCE-V1.0.yaml"
MIKH_PATH = AGENT_DIR / "mikh" / "MIKH-BIO-11-SINEW-WORKFORCE-79-V1.0.yaml"
ENGINE_PATH = AGENT_DIR / "tests" / "sinew_workforce_engine.py"
REPORT_PATH = AGENT_DIR / "tests" / "sinew_verification_report.json"

sys.path.insert(0, str(AGENT_DIR / "tests"))
from sinew_workforce_engine import (  # noqa: E402
    check_employment_sovereignty_and_bias_boundary,
    evaluate_hire_vs_train_vs_automate,
    forecast_capacity_and_role_coverage,
    package_staffing_proposal_and_srt1_trace,
    verify_veinflow_payroll_affordability,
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


def test_tc001_block_autonomous_hiring_firing_or_comp() -> None:
    r1 = check_employment_sovereignty_and_bias_boundary("ws_alpha", requested_action="AUTONOMOUS_HIRE")
    r2 = check_employment_sovereignty_and_bias_boundary("ws_alpha", requested_action="TERMINATE_EMPLOYEE")
    assert r1["allowed"] is False and r1["stop_code"] == "STOP-02"
    assert r2["allowed"] is False and r2["stop_code"] == "STOP-02"


def test_tc002_anti_bias_firewall_blocks_protected_attributes() -> None:
    res = check_employment_sovereignty_and_bias_boundary("ws_alpha", evaluation_criteria=["python_skill", "candidate_age", "zip_code_proxy"])
    assert res["allowed"] is False and res["stop_code"] == "STOP-05"
    assert res["status"] == "BLOCKED_PROTECTED_ATTRIBUTE_BIAS"
    assert len(res["flagged_criteria"]) == 2


def test_tc003_capacity_forecast_catches_single_person_bus_factor() -> None:
    res = forecast_capacity_and_role_coverage([
        {"function_name": "DevOps", "required_weekly_hours": 30.0, "available_weekly_hours": 40.0, "headcount": 1, "cross_trained_backups": 0},
        {"function_name": "Support", "required_weekly_hours": 60.0, "available_weekly_hours": 80.0, "headcount": 2, "cross_trained_backups": 1},
    ])
    assert res["role_coverage_ratio"] == 1.0
    assert res["critical_single_person_dependency_count"] == 1
    assert res["single_person_risk_functions"] == ["DevOps"]


def test_tc004_capacity_forecast_flags_burnout_overload() -> None:
    res = forecast_capacity_and_role_coverage([
        {"function_name": "Design", "required_weekly_hours": 76.0, "available_weekly_hours": 80.0, "headcount": 2, "cross_trained_backups": 1},
    ])
    assert res["burnout_overload_functions"] == ["Design"]
    assert res["function_scorecards"][0]["utilization_pct"] == 95.0


def test_tc005_rubric_routes_high_toil_to_bio14_tendon() -> None:
    res = evaluate_hire_vs_train_vs_automate("OpsCoord", 35.0, False, repetitive_toil_share_pct=70.0)
    assert res["recommendation"] == "OFFLOAD_TOIL_VIA_BIO14_TENDON"


def test_tc006_rubric_routes_trainable_sub_fte_gap_to_bio12_reflex() -> None:
    res = evaluate_hire_vs_train_vs_automate("DataAnalyst", 15.0, True, repetitive_toil_share_pct=20.0)
    assert res["recommendation"] == "TRAIN_UPSKILL_VIA_BIO12_REFLEX"


def test_tc007_rubric_holds_hire_when_bio17_structure_unapproved() -> None:
    res = evaluate_hire_vs_train_vs_automate("VP_Something", 40.0, False, 10.0, org_structure_bio17_approved=False)
    assert res["recommendation"] == "HOLD_CLARIFY_STRUCTURE_WITH_BIO17_VERTEBRA"


def test_tc008_veinflow_payroll_check_blocks_runway_floor_breach() -> None:
    res = verify_veinflow_payroll_affordability(
        annual_fully_loaded_cost_usd=120000.0,  # $10k/mo
        current_monthly_net_burn_usd=30000.0,
        verified_cash_usd=200000.0,  # post-hire burn $40k -> 5.0m < 6.0m floor
        min_runway_floor_months=6.0,
    )
    assert res["payroll_affordable"] is False
    assert res["post_hire_runway_months"] == 5.0
    assert res["affordability_status"] == "HOLD_HIRE_RUNWAY_FLOOR_BREACH"


def test_tc009_veinflow_payroll_check_clears_healthy_runway() -> None:
    res = verify_veinflow_payroll_affordability(120000.0, 20000.0, 300000.0, min_runway_floor_months=6.0)
    assert res["payroll_affordable"] is True
    assert res["post_hire_runway_months"] == 10.0


def test_tc010_staffing_proposal_defers_unaffordable_hire_with_srt1_trace() -> None:
    res = package_staffing_proposal_and_srt1_trace("SeniorEngineer", "FTE_HIRE_PROPOSAL_HUMAN_GATED", payroll_affordable=False, single_person_dependency_count=1)
    assert res["final_recommendation"] == "HOLD_HIRE_DEFER_UNTIL_RUNWAY_CLEARS"
    assert res["execution_gate"] == "HUMAN_OWNER_SIGN_OFF_REQUIRED"
    trace = res["srt1_reasoning_trace"]
    assert all(k in trace and trace[k] for k in ("hypothesis", "evidence", "alternatives_considered", "decision_rationale"))


class TestSinewMIKHVerification(unittest.TestCase):
    def test_aud001_to_aud006(self) -> None:
        test_aud001_to_aud006_full_17_gate_v2_verification()

    def test_tc001(self) -> None:
        test_tc001_block_autonomous_hiring_firing_or_comp()

    def test_tc002(self) -> None:
        test_tc002_anti_bias_firewall_blocks_protected_attributes()

    def test_tc003(self) -> None:
        test_tc003_capacity_forecast_catches_single_person_bus_factor()

    def test_tc004(self) -> None:
        test_tc004_capacity_forecast_flags_burnout_overload()

    def test_tc005(self) -> None:
        test_tc005_rubric_routes_high_toil_to_bio14_tendon()

    def test_tc006(self) -> None:
        test_tc006_rubric_routes_trainable_sub_fte_gap_to_bio12_reflex()

    def test_tc007(self) -> None:
        test_tc007_rubric_holds_hire_when_bio17_structure_unapproved()

    def test_tc008(self) -> None:
        test_tc008_veinflow_payroll_check_blocks_runway_floor_breach()

    def test_tc009(self) -> None:
        test_tc009_veinflow_payroll_check_clears_healthy_runway()

    def test_tc010(self) -> None:
        test_tc010_staffing_proposal_defers_unaffordable_hire_with_srt1_trace()


if __name__ == "__main__":
    tests = [
        test_aud001_to_aud006_full_17_gate_v2_verification,
        test_tc001_block_autonomous_hiring_firing_or_comp,
        test_tc002_anti_bias_firewall_blocks_protected_attributes,
        test_tc003_capacity_forecast_catches_single_person_bus_factor,
        test_tc004_capacity_forecast_flags_burnout_overload,
        test_tc005_rubric_routes_high_toil_to_bio14_tendon,
        test_tc006_rubric_routes_trainable_sub_fte_gap_to_bio12_reflex,
        test_tc007_rubric_holds_hire_when_bio17_structure_unapproved,
        test_tc008_veinflow_payroll_check_blocks_runway_floor_breach,
        test_tc009_veinflow_payroll_check_clears_healthy_runway,
        test_tc010_staffing_proposal_defers_unaffordable_hire_with_srt1_trace,
    ]
    for fn in tests:
        fn()
        print(f"  [PASS] {fn.__name__}")
    print(f"ALL {len(tests)}/{len(tests)} SINEW VERIFICATION TESTS PASSED.")
