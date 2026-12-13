"""Executable Verification Suite for BIO-17 Vertebra (Organizational Design & Structural Architecture).

Runs TC-001..TC-010 (autonomous reorg & confidential-draft boundary, RACI single-owner & BIO-16 SoD
audit, Vol XV Sec 148.18 anti-bureaucracy & span-of-control balance, DAG acyclicity & bottleneck
detection, and BIO-04/BIO-15 blueprint gating + SRT1 trace) plus AUD-001..AUD-006 (V2.0 strict
8/8 MI, 11/11 MKH, 17/17 MIKH canonical parity audit).
"""
from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(r"C:\Users\SEEDN\Documents\Bionetiks-Master-Architecture")
AGENT_DIR = ROOT / "06_Skeletal_System_Organizational_Structure__BoneMuscle_Synergy_Structural" / "BIO-17_Vertebra"
VERIFIER = ROOT / "00_Master_BEGS_Standard" / "verify_bionetiks_mikh.py"
MI_PATH = AGENT_DIR / "mi" / "MI-BIO-17-VERTEBRA-ORGDESIGN-V1.0.yaml"
MKH_PATH = AGENT_DIR / "mkh" / "MKH-BIO-17-VERTEBRA-ORGDESIGN-V1.0.yaml"
MIKH_PATH = AGENT_DIR / "mikh" / "MIKH-BIO-17-VERTEBRA-ORGDESIGN-79-V1.0.yaml"
ENGINE_PATH = AGENT_DIR / "tests" / "vertebra_orgdesign_engine.py"
REPORT_PATH = AGENT_DIR / "tests" / "vertebra_verification_report.json"

sys.path.insert(0, str(AGENT_DIR / "tests"))
from vertebra_orgdesign_engine import (  # noqa: E402
    audit_raci_and_segregation_of_duties,
    build_phased_org_blueprint_and_srt1_trace,
    check_structural_sovereignty_and_confidentiality,
    screen_anti_bureaucracy_and_span_of_control,
    validate_dependency_graph_acyclic,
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


def test_tc001_block_autonomous_reorganization() -> None:
    res = check_structural_sovereignty_and_confidentiality("ws_alpha", requested_action="EXECUTE_REORGANIZATION")
    assert res["allowed"] is False and res["stop_code"] == "STOP-02"


def test_tc002_block_non_owner_confidential_restructuring_access() -> None:
    res = check_structural_sovereignty_and_confidentiality("ws_alpha", is_confidential_restructuring=True, caller_role="ANALYST")
    assert res["allowed"] is False and res["stop_code"] == "STOP-05"


def test_tc003_raci_catches_orphan_and_duplicate_owners() -> None:
    decisions = [
        {"decision_id": "D-1", "accountable_roles": ["CEO"]},
        {"decision_id": "D-2", "accountable_roles": []},
        {"decision_id": "D-3", "accountable_roles": ["VP_OPS", "VP_SALES"]},
    ]
    res = audit_raci_and_segregation_of_duties(decisions, {}, [])
    assert res["decision_ownership_clarity_pct"] == 33.33
    assert len(res["ambiguous_decisions"]) == 2
    assert res["raci_and_sod_clean"] is False


def test_tc004_sod_catches_conflicting_payment_and_audit_roles() -> None:
    res = audit_raci_and_segregation_of_duties(
        [{"decision_id": "D-1", "accountable_roles": ["CFO"]}],
        {"FIN_ADMIN": {"APPROVE_PAYMENT", "AUDIT_LEDGER"}},
        [("APPROVE_PAYMENT", "AUDIT_LEDGER")],
    )
    assert len(res["sod_violations"]) == 1
    assert res["sod_violations"][0]["role"] == "FIN_ADMIN"
    assert res["raci_and_sod_clean"] is False


def test_tc005_anti_bureaucracy_rejects_deep_hierarchy_on_lean_team() -> None:
    res = screen_anti_bureaucracy_and_span_of_control(headcount=10, proposed_management_layers=4, manager_direct_reports={"M1": 5})
    assert res["bureaucracy_bloat_detected"] is True
    assert res["status"] == "REJECTED_BUREAUCRACY_BLOAT"


def test_tc006_span_of_control_flags_overloaded_manager() -> None:
    res = screen_anti_bureaucracy_and_span_of_control(headcount=25, proposed_management_layers=2, manager_direct_reports={"M1": 14, "M2": 6})
    assert res["status"] == "SPAN_OF_CONTROL_IMBALANCED_AMBER"
    assert "M1" in res["overloaded_managers"]


def test_tc007_dependency_graph_catches_reporting_cycle() -> None:
    res = validate_dependency_graph_acyclic([("A", "B"), ("B", "C"), ("C", "A")])
    assert res["graph_acyclic"] is False
    assert res["status"] == "CYCLE_DETECTED_INVALID_TOPOLOGY"


def test_tc008_dependency_graph_flags_structural_bottleneck_node() -> None:
    edges = [("T1", "FOUNDER"), ("T2", "FOUNDER"), ("T3", "FOUNDER"), ("T4", "FOUNDER"), ("T5", "FOUNDER")]
    res = validate_dependency_graph_acyclic(edges, bottleneck_fan_in_threshold=4)
    assert res["graph_acyclic"] is True
    assert res["structural_bottlenecks"] == ["FOUNDER"]


def test_tc009_hold_blueprint_missing_culture_or_compliance_clearance() -> None:
    res = build_phased_org_blueprint_and_srt1_trace("Series_A_25", True, False, True, culture_bio04_cleared=False, compliance_bio15_cleared=True)
    assert res["verdict"] == "HOLD_RESOLVE_STRUCTURAL_BLOCKERS"
    assert "PENDING_BIO04_CULTURE_CLEARANCE" in res["blockers"]


def test_tc010_clean_blueprint_ready_for_owner_with_srt1_trace() -> None:
    res = build_phased_org_blueprint_and_srt1_trace("Lean_Pod_12", True, False, True, True, True)
    assert res["verdict"] == "BLUEPRINT_READY_FOR_OWNER_APPROVAL"
    assert res["execution_gate"] == "HUMAN_OWNER_SIGN_OFF_REQUIRED"
    trace = res["srt1_reasoning_trace"]
    assert all(k in trace and trace[k] for k in ("hypothesis", "evidence", "alternatives_considered", "decision_rationale"))


class TestVertebraMIKHVerification(unittest.TestCase):
    def test_aud001_to_aud006_v2_strict_parity(self) -> None:
        test_aud001_to_aud006_full_14_gate_verification()

    def test_tc001(self) -> None:
        test_tc001_block_autonomous_reorganization()

    def test_tc002(self) -> None:
        test_tc002_block_non_owner_confidential_restructuring_access()

    def test_tc003(self) -> None:
        test_tc003_raci_catches_orphan_and_duplicate_owners()

    def test_tc004(self) -> None:
        test_tc004_sod_catches_conflicting_payment_and_audit_roles()

    def test_tc005(self) -> None:
        test_tc005_anti_bureaucracy_rejects_deep_hierarchy_on_lean_team()

    def test_tc006(self) -> None:
        test_tc006_span_of_control_flags_overloaded_manager()

    def test_tc007(self) -> None:
        test_tc007_dependency_graph_catches_reporting_cycle()

    def test_tc008(self) -> None:
        test_tc008_dependency_graph_flags_structural_bottleneck_node()

    def test_tc009(self) -> None:
        test_tc009_hold_blueprint_missing_culture_or_compliance_clearance()

    def test_tc010(self) -> None:
        test_tc010_clean_blueprint_ready_for_owner_with_srt1_trace()


if __name__ == "__main__":
    tests = [
        test_aud001_to_aud006_full_14_gate_verification,
        test_tc001_block_autonomous_reorganization,
        test_tc002_block_non_owner_confidential_restructuring_access,
        test_tc003_raci_catches_orphan_and_duplicate_owners,
        test_tc004_sod_catches_conflicting_payment_and_audit_roles,
        test_tc005_anti_bureaucracy_rejects_deep_hierarchy_on_lean_team,
        test_tc006_span_of_control_flags_overloaded_manager,
        test_tc007_dependency_graph_catches_reporting_cycle,
        test_tc008_dependency_graph_flags_structural_bottleneck_node,
        test_tc009_hold_blueprint_missing_culture_or_compliance_clearance,
        test_tc010_clean_blueprint_ready_for_owner_with_srt1_trace,
    ]
    for fn in tests:
        fn()
        print(f"  [PASS] {fn.__name__}")
    print(f"ALL {len(tests)}/{len(tests)} VERTEBRA VERIFICATION TESTS PASSED.")
