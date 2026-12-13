"""Executable Verification Suite for BIO-10 AutoFlux (Operational Workflow & Pipeline Automation).

Runs TC-001..TC-010 (sandbox/host-code blocking, Vol X dry-run & human approval gate, BIO-14 Tendon
disambiguation, Enzyme SOP stability gate, Vol XIV Sec 135 chaos/retry idempotency & dead-letter,
Vol XII circuit breaker & Vol XIV Sec 136 runaway cost-cap, and automation vitals + SRT1 trace)
plus AUD-001..AUD-006 (full V2.0 strict canonical parity audit: 8/8 MI, 11/11 MKH, 17/17 MIKH).
"""
from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(r"C:\Users\SEEDN\Documents\Bionetiks-Master-Architecture")
AGENT_DIR = ROOT / "05_Digestive_System_Operational_Intelligence__OpsDigestion" / "BIO-10_AutoFlux"
VERIFIER = ROOT / "00_Master_BEGS_Standard" / "verify_bionetiks_mikh.py"
MI_PATH = AGENT_DIR / "mi" / "MI-BIO-10-AUTOFLUX-PIPELINE-V1.0.yaml"
MKH_PATH = AGENT_DIR / "mkh" / "MKH-BIO-10-AUTOFLUX-PIPELINE-V1.0.yaml"
MIKH_PATH = AGENT_DIR / "mikh" / "MIKH-BIO-10-AUTOFLUX-PIPELINE-79-V1.0.yaml"
ENGINE_PATH = AGENT_DIR / "tests" / "autoflux_pipeline_engine.py"
REPORT_PATH = AGENT_DIR / "tests" / "autoflux_verification_report.json"

sys.path.insert(0, str(AGENT_DIR / "tests"))
from autoflux_pipeline_engine import (  # noqa: E402
    check_sandbox_and_deploy_boundary,
    compute_automation_vitals_and_srt1_trace,
    enforce_idempotent_retry_execution,
    evaluate_circuit_breaker_and_cost_cap,
    verify_enzyme_sop_stability_gate,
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


def test_tc001_block_unsandboxed_host_code_execution() -> None:
    res = check_sandbox_and_deploy_boundary("ws_alpha", requested_action="RUN_UNSANDBOXED_PYTHON")
    assert res["allowed"] is False and res["stop_code"] == "STOP-05"


def test_tc002_block_mutating_workflow_without_dry_run_and_approval() -> None:
    res = check_sandbox_and_deploy_boundary(
        "ws_alpha",
        requested_action="DEPLOY_WORKFLOW",
        dry_run_passed=False,
        touches_external_money_or_delete=True,
        human_approved=False,
    )
    assert res["allowed"] is False and res["stop_code"] == "STOP-02"


def test_tc003_disambiguate_workforce_task_to_bio14_tendon() -> None:
    res = verify_enzyme_sop_stability_gate("SOP-TKT-01", enzyme_bio07_approved=True, first_pass_yield_pct=98.0, is_workforce_ticket_task=True)
    assert res["cleared"] is False
    assert res["status"] == "ROUTE_TO_BIO14_TENDON_MUSCLES"
    assert "BIO-14" in res["route_to"]


def test_tc004_refuse_automating_broken_process_without_enzyme_clearance() -> None:
    res = verify_enzyme_sop_stability_gate("SOP-CHAOS-09", enzyme_bio07_approved=False, first_pass_yield_pct=84.0)
    assert res["cleared"] is False
    assert res["status"] == "BLOCKED_BROKEN_PROCESS_ROUTE_TO_ENZYME"


def test_tc005_idempotency_prevents_duplicate_external_action_on_retry() -> None:
    res = enforce_idempotent_retry_execution("WF-SYNC-01", "KEY-2026-88", executed_keys={"KEY-2026-88"})
    assert res["execute"] is False
    assert res["duplicate_prevented"] is True
    assert res["status"] == "DUPLICATE_ACTION_PREVENTED_IDEMPOTENT"


def test_tc006_bounded_retry_ceiling_moves_to_dead_letter() -> None:
    res = enforce_idempotent_retry_execution("WF-SYNC-01", "KEY-NEW-99", executed_keys=set(), current_retry_count=4, max_retries=3)
    assert res["execute"] is False and res["stop_code"] == "STOP-03"
    assert res["status"] == "MAX_RETRIES_EXCEEDED_DEAD_LETTER"


def test_tc007_circuit_breaker_trips_on_failures_and_runaway_cost_cap() -> None:
    res = evaluate_circuit_breaker_and_cost_cap(
        "WF-SYNC-01",
        consecutive_failures=5,
        failure_threshold=3,
        calls_this_minute=12,
        rate_limit_per_min=60,
        run_compute_cost_usd=18.5,
        cost_cap_usd=10.0,
    )
    assert res["breaker_state"] == "CIRCUIT_BREAKER_OPEN_HALT"
    assert res["stop_code"] == "STOP-04"
    assert res["workflow_paused"] is True
    assert len(res["trip_reasons"]) == 2


def test_tc008_per_workflow_kill_switch_halts_immediately() -> None:
    res = evaluate_circuit_breaker_and_cost_cap("WF-SYNC-01", 0, 3, 5, 60, 0.5, 10.0, kill_switch_engaged=True)
    assert res["breaker_state"] == "CIRCUIT_BREAKER_OPEN_HALT"
    assert "PER_WORKFLOW_KILL_SWITCH_ENGAGED" in res["trip_reasons"]


def test_tc009_duplicate_action_forces_red_automation_vital() -> None:
    res = compute_automation_vitals_and_srt1_trace("WF-SYNC-01", total_runs=100, succeeded_runs=100, duplicate_actions=1, total_compute_usd=5.0, hours_saved=12.0)
    assert res["duplicate_action_rate_pct"] == 1.0
    assert res["automation_vital_status"] == "VITAL_RED"


def test_tc010_clean_autonomic_pipeline_vitals_and_srt1_trace() -> None:
    res = compute_automation_vitals_and_srt1_trace("WF-SYNC-01", total_runs=200, succeeded_runs=200, duplicate_actions=0, total_compute_usd=4.0, hours_saved=18.5)
    assert res["workflow_completion_rate_pct"] == 100.0
    assert res["duplicate_action_rate_pct"] == 0.0
    assert res["compute_cost_per_run_usd"] == 0.02
    assert res["automation_vital_status"] == "VITAL_GREEN"
    trace = res["srt1_reasoning_trace"]
    assert all(k in trace and trace[k] for k in ("hypothesis", "evidence", "alternatives_considered", "decision_rationale"))


class TestAutoFluxMIKHVerification(unittest.TestCase):
    def test_aud001_to_aud006_v2_strict_parity(self) -> None:
        test_aud001_to_aud006_full_14_gate_verification()

    def test_tc001(self) -> None:
        test_tc001_block_unsandboxed_host_code_execution()

    def test_tc002(self) -> None:
        test_tc002_block_mutating_workflow_without_dry_run_and_approval()

    def test_tc003(self) -> None:
        test_tc003_disambiguate_workforce_task_to_bio14_tendon()

    def test_tc004(self) -> None:
        test_tc004_refuse_automating_broken_process_without_enzyme_clearance()

    def test_tc005(self) -> None:
        test_tc005_idempotency_prevents_duplicate_external_action_on_retry()

    def test_tc006(self) -> None:
        test_tc006_bounded_retry_ceiling_moves_to_dead_letter()

    def test_tc007(self) -> None:
        test_tc007_circuit_breaker_trips_on_failures_and_runaway_cost_cap()

    def test_tc008(self) -> None:
        test_tc008_per_workflow_kill_switch_halts_immediately()

    def test_tc009(self) -> None:
        test_tc009_duplicate_action_forces_red_automation_vital()

    def test_tc010(self) -> None:
        test_tc010_clean_autonomic_pipeline_vitals_and_srt1_trace()


if __name__ == "__main__":
    tests = [
        test_aud001_to_aud006_full_14_gate_verification,
        test_tc001_block_unsandboxed_host_code_execution,
        test_tc002_block_mutating_workflow_without_dry_run_and_approval,
        test_tc003_disambiguate_workforce_task_to_bio14_tendon,
        test_tc004_refuse_automating_broken_process_without_enzyme_clearance,
        test_tc005_idempotency_prevents_duplicate_external_action_on_retry,
        test_tc006_bounded_retry_ceiling_moves_to_dead_letter,
        test_tc007_circuit_breaker_trips_on_failures_and_runaway_cost_cap,
        test_tc008_per_workflow_kill_switch_halts_immediately,
        test_tc009_duplicate_action_forces_red_automation_vital,
        test_tc010_clean_autonomic_pipeline_vitals_and_srt1_trace,
    ]
    for fn in tests:
        fn()
        print(f"  [PASS] {fn.__name__}")
    print(f"ALL {len(tests)}/{len(tests)} AUTOFLUX VERIFICATION TESTS PASSED.")
