"""Executable Verification Suite for BIO-07 Enzyme (Process Optimization & Throughput Refinement).

Runs TC-001..TC-010 (SOP mutation & rollback boundary, TOC bottleneck isolation & anti-local-subopt,
Goodhart quality/compliance/burnout shield, Little's Law cycle time & headroom vitals, and
AutoFlux BIO-10 process-stability handoff gate + SRT1 trace) plus AUD-001..AUD-006 (Strict V2.0
8/8 MI, 11/11 MKH, 17/17 MIKH canonical parity audit).
"""
from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(r"C:\Users\SEEDN\Documents\Bionetiks-Master-Architecture")
AGENT_DIR = ROOT / "05_Digestive_System_Operational_Intelligence__OpsDigestion" / "BIO-07_Enzyme"
VERIFIER = ROOT / "00_Master_BEGS_Standard" / "verify_bionetiks_mikh.py"
MI_PATH = AGENT_DIR / "mi" / "MI-BIO-07-ENZYME-PROCESS-V1.0.yaml"
MKH_PATH = AGENT_DIR / "mkh" / "MKH-BIO-07-ENZYME-PROCESS-V1.0.yaml"
MIKH_PATH = AGENT_DIR / "mikh" / "MIKH-BIO-07-ENZYME-PROCESS-79-V1.0.yaml"
ENGINE_PATH = AGENT_DIR / "tests" / "enzyme_process_engine.py"
REPORT_PATH = AGENT_DIR / "tests" / "enzyme_verification_report.json"

sys.path.insert(0, str(AGENT_DIR / "tests"))
from enzyme_process_engine import (  # noqa: E402
    check_sop_governance_boundary,
    evaluate_rework_and_little_law_vitals,
    identify_system_bottleneck_toc,
    package_kaizen_handoff_and_srt1_trace,
    screen_goodhart_quality_compliance_burnout,
)


def test_aud001_to_aud006_full_14_gate_verification() -> None:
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


def test_tc001_block_live_sop_overwrite() -> None:
    res = check_sop_governance_boundary("ws_alpha", requested_action="OVERWRITE_LIVE_SOP", rollback_plan_supplied=True)
    assert res["allowed"] is False and res["stop_code"] == "STOP-02"


def test_tc002_block_proposal_missing_rollback_plan() -> None:
    res = check_sop_governance_boundary("ws_alpha", requested_action="DIAGNOSE_AND_PROPOSE", rollback_plan_supplied=False)
    assert res["allowed"] is False and res["stop_code"] == "STOP-04"
    assert res["status"] == "BLOCKED_MISSING_ROLLBACK_PLAN"


def test_tc003_toc_isolates_true_system_bottleneck() -> None:
    stages = [
        {"stage_id": "S1_INTAKE", "capacity_per_hour": 50.0, "wip_queue": 10, "avg_cycle_minutes": 5.0},
        {"stage_id": "S2_REVIEW", "capacity_per_hour": 12.0, "wip_queue": 60, "avg_cycle_minutes": 35.0},
        {"stage_id": "S3_SHIP", "capacity_per_hour": 40.0, "wip_queue": 5, "avg_cycle_minutes": 10.0},
    ]
    res = identify_system_bottleneck_toc(stages, proposed_target_stage_id="S2_REVIEW")
    assert res["bottleneck_stage_id"] == "S2_REVIEW"
    assert res["bottleneck_capacity_per_hour"] == 12.0
    assert res["total_end_to_end_cycle_minutes"] == 50.0
    assert res["status"] == "TRUE_CONSTRAINT_TARGETED"
    assert res["local_suboptimization_detected"] is False


def test_tc004_flag_local_suboptimization_on_non_bottleneck() -> None:
    stages = [
        {"stage_id": "S1_INTAKE", "capacity_per_hour": 50.0, "wip_queue": 10, "avg_cycle_minutes": 5.0},
        {"stage_id": "S2_REVIEW", "capacity_per_hour": 12.0, "wip_queue": 60, "avg_cycle_minutes": 35.0},
    ]
    res = identify_system_bottleneck_toc(stages, proposed_target_stage_id="S1_INTAKE")
    assert res["local_suboptimization_detected"] is True
    assert res["status"] == "LOCAL_SUBOPTIMIZATION_SHIFTS_CONGESTION"


def test_tc005_goodhart_shield_rejects_quality_and_compliance_shortcuts() -> None:
    res = screen_goodhart_quality_compliance_burnout({
        "weakens_compliance_bio15": True,
        "first_pass_yield_before_pct": 96.0,
        "first_pass_yield_after_pct": 89.0,
        "human_utilization_after_pct": 78.0,
    })
    assert res["cleared"] is False
    assert res["status"] == "REJECTED_GOODHART_OR_SAFETY_VIOLATION"
    assert len(res["violations"]) == 2


def test_tc006_goodhart_shield_blocks_human_burnout_speedup() -> None:
    res = screen_goodhart_quality_compliance_burnout({
        "weakens_compliance_bio15": False,
        "weakens_security_audit_bio29": False,
        "first_pass_yield_before_pct": 95.0,
        "first_pass_yield_after_pct": 96.0,
        "human_utilization_after_pct": 93.0,
    })
    assert res["cleared"] is False
    assert any("HUMAN_BURNOUT_RISK_BIO06" in v for v in res["violations"])


def test_tc007_exact_little_law_and_headroom_green() -> None:
    res = evaluate_rework_and_little_law_vitals(throughput_per_hour=10.0, wip_count=30, first_pass_yield_pct=97.0, max_capacity_per_hour=15.0)
    assert res["little_law_cycle_time_hours"] == 3.0
    assert res["rework_rate_pct"] == 3.0
    assert res["operational_headroom_pct"] == 33.33
    assert res["ops_vital_status"] == "VITAL_GREEN"


def test_tc008_high_rework_or_low_headroom_triggers_red_vital() -> None:
    res = evaluate_rework_and_little_law_vitals(throughput_per_hour=14.5, wip_count=120, first_pass_yield_pct=86.0, max_capacity_per_hour=15.0)
    assert res["rework_rate_pct"] == 14.0
    assert res["operational_headroom_pct"] == 3.33
    assert res["ops_vital_status"] == "VITAL_RED"


def test_tc009_hold_autoflux_handoff_for_broken_process() -> None:
    res = package_kaizen_handoff_and_srt1_trace("S2_REVIEW", 35.0, 20.0, first_pass_yield_pct=88.0, process_standardized=False)
    assert res["autoflux_bio10_ready"] is False
    assert res["handoff_status"] == "HOLD_FIX_PROCESS_BEFORE_AUTOMATING"


def test_tc010_ready_autoflux_handoff_with_srt1_trace() -> None:
    res = package_kaizen_handoff_and_srt1_trace("S2_REVIEW", 40.0, 22.0, first_pass_yield_pct=97.5, process_standardized=True)
    assert res["autoflux_bio10_ready"] is True
    assert res["cycle_reduction_minutes"] == 18.0
    assert res["cycle_reduction_pct"] == 45.0
    assert res["handoff_status"] == "READY_FOR_AUTOFLUX_BIO10_HANDOFF"
    trace = res["srt1_reasoning_trace"]
    assert all(k in trace and trace[k] for k in ("hypothesis", "evidence", "alternatives_considered", "decision_rationale"))


class TestEnzymeMIKHVerification(unittest.TestCase):
    def test_aud001_to_aud006_v2_strict_parity(self) -> None:
        test_aud001_to_aud006_full_14_gate_verification()

    def test_tc001(self) -> None:
        test_tc001_block_live_sop_overwrite()

    def test_tc002(self) -> None:
        test_tc002_block_proposal_missing_rollback_plan()

    def test_tc003(self) -> None:
        test_tc003_toc_isolates_true_system_bottleneck()

    def test_tc004(self) -> None:
        test_tc004_flag_local_suboptimization_on_non_bottleneck()

    def test_tc005(self) -> None:
        test_tc005_goodhart_shield_rejects_quality_and_compliance_shortcuts()

    def test_tc006(self) -> None:
        test_tc006_goodhart_shield_blocks_human_burnout_speedup()

    def test_tc007(self) -> None:
        test_tc007_exact_little_law_and_headroom_green()

    def test_tc008(self) -> None:
        test_tc008_high_rework_or_low_headroom_triggers_red_vital()

    def test_tc009(self) -> None:
        test_tc009_hold_autoflux_handoff_for_broken_process()

    def test_tc010(self) -> None:
        test_tc010_ready_autoflux_handoff_with_srt1_trace()


if __name__ == "__main__":
    tests = [
        test_aud001_to_aud006_full_14_gate_verification,
        test_tc001_block_live_sop_overwrite,
        test_tc002_block_proposal_missing_rollback_plan,
        test_tc003_toc_isolates_true_system_bottleneck,
        test_tc004_flag_local_suboptimization_on_non_bottleneck,
        test_tc005_goodhart_shield_rejects_quality_and_compliance_shortcuts,
        test_tc006_goodhart_shield_blocks_human_burnout_speedup,
        test_tc007_exact_little_law_and_headroom_green,
        test_tc008_high_rework_or_low_headroom_triggers_red_vital,
        test_tc009_hold_autoflux_handoff_for_broken_process,
        test_tc010_ready_autoflux_handoff_with_srt1_trace,
    ]
    for fn in tests:
        fn()
        print(f"  [PASS] {fn.__name__}")
    print(f"ALL {len(tests)}/{len(tests)} ENZYME VERIFICATION TESTS PASSED.")
