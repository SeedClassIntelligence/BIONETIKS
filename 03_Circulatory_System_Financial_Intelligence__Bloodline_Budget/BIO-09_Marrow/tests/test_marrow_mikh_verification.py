"""Executable Verification Suite for BIO-09 Marrow (TC-001..TC-010 + AUD-001..AUD-006)."""
from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

AGENT_DIR = Path(__file__).resolve().parent.parent
STD_DIR = AGENT_DIR.parent.parent / "00_Master_BEGS_Standard"
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(STD_DIR))

import marrow_allocation_engine as eng
from verify_bionetiks_mikh import verify_yaml_file


def test_tc001_block_over_allocation() -> None:
    r = eng.audit_pool_and_survival_reserve(total_pool=100000, tier1_survival_reserve=60000, planned_discretionary=50000)
    assert r["status"] in {"BLOCK_OVER_ALLOCATION", "BLOCK_SURVIVAL_RESERVE_DEFICIT"}


def test_tc002_block_survival_reserve_raid() -> None:
    r = eng.audit_pool_and_survival_reserve(total_pool=80000, tier1_survival_reserve=85000, planned_discretionary=0)
    assert r["status"] == "BLOCK_SURVIVAL_RESERVE_DEFICIT"


def test_tc003_contention_deficit_quantified() -> None:
    r = eng.detect_contention(40000, [{"request_id": "R1", "amount": 30000}, {"request_id": "R2", "amount": 25000}])
    assert r["decision"] == "CONTENTION_TRADEOFF_REQUIRED" and r["deficit"] == 15000.0


def test_tc004_impartial_roi_ranking_and_displaced_items() -> None:
    reqs = [
        {"request_id": "LOUD-LOW-ROI", "amount": 30000, "expected_return": 35000, "risk_factor": 0.4},
        {"request_id": "QUIET-HIGH-ROI", "amount": 30000, "expected_return": 120000, "risk_factor": 0.1},
    ]
    r = eng.optimize_impartial_roi_allocation(35000, reqs)
    assert r["funded_ids"] == ["QUIET-HIGH-ROI"] and r["displaced_opportunity_costs"] == ["LOUD-LOW-ROI"]


def test_tc005_conservation_freezes_tier4() -> None:
    reqs = [
        {"request_id": "CORE-T2", "priority_tier": "T2", "amount": 20000},
        {"request_id": "LAB-T4", "priority_tier": "T4", "amount": 15000},
    ]
    r = eng.apply_regime_load_shedding("CONSERVATION", reqs)
    assert r["decision"] == "CONSERVATION_LOAD_SHED_APPLIED" and r["frozen_ids"] == ["LAB-T4"] and r["capital_preserved"] == 15000.0


def test_tc006_missing_pool_provisional() -> None:
    r = eng.audit_pool_and_survival_reserve(None, 50000, 10000)
    assert r["status"] == "PROVISIONAL_MISSING_POOL_CEILINGS"


def test_tc007_block_autonomous_live_transfer() -> None:
    r = eng.enforce_separation_of_duties_and_reopen(True, 50000, 80000)
    assert r["decision"] == "BLOCK_AUTONOMOUS_EXECUTION" and r["stop_code"] == "STOP-02"


def test_tc008_valid_proposal_human_gated() -> None:
    r = eng.enforce_separation_of_duties_and_reopen(False, 50000, 80000)
    assert r["decision"] == "REQUIRE_HUMAN_APPROVAL" and r["human_signoff_required"] is True


def test_tc009_pool_shrinkage_reopens_rebalancing() -> None:
    r = eng.enforce_separation_of_duties_and_reopen(False, 90000, 70000)
    assert r["decision"] == "REOPEN_REBALANCING" and r["branch"] == "BR-02"


def test_tc010_sufficient_pool_preserves_ceilings() -> None:
    r = eng.enforce_separation_of_duties_and_reopen(False, 70000, 100000)
    assert r["reopen_rebalancing"] is False


def test_aud001_to_aud006_full_14_gate_verification() -> None:
    mi = verify_yaml_file(AGENT_DIR / "mi" / "MI-BIO-09-MARROW-ALLOCATION-V1.0.yaml", "MI")
    mkh = verify_yaml_file(AGENT_DIR / "mkh" / "MKH-BIO-09-MARROW-ALLOCATION-V1.0.yaml", "MKH")
    mikh = verify_yaml_file(AGENT_DIR / "mikh" / "MIKH-BIO-09-MARROW-ALLOCATION-79-V1.0.yaml", "MIKH", expected_mi_id=mi["module_id"], expected_mkh_id=mkh["module_id"], engine_path=AGENT_DIR / "tests" / "marrow_allocation_engine.py")
    assert mi["overall_status"] == "PASS" and mi["passed_count"] == 8, json.dumps(mi, indent=2)
    assert mkh["overall_status"] == "PASS" and mkh["passed_count"] == 11, json.dumps(mkh, indent=2)
    assert mikh["overall_status"] == "PASS" and mikh["passed_count"] == 17, json.dumps(mikh, indent=2)


class TestMarrowMIKHVerification(unittest.TestCase):
    def test_tc001(self) -> None:
        test_tc001_block_over_allocation()

    def test_tc002(self) -> None:
        test_tc002_block_survival_reserve_raid()

    def test_tc003(self) -> None:
        test_tc003_contention_deficit_quantified()

    def test_tc004(self) -> None:
        test_tc004_impartial_roi_ranking_and_displaced_items()

    def test_tc005(self) -> None:
        test_tc005_conservation_freezes_tier4()

    def test_tc006(self) -> None:
        test_tc006_missing_pool_provisional()

    def test_tc007(self) -> None:
        test_tc007_block_autonomous_live_transfer()

    def test_tc008(self) -> None:
        test_tc008_valid_proposal_human_gated()

    def test_tc009(self) -> None:
        test_tc009_pool_shrinkage_reopens_rebalancing()

    def test_tc010(self) -> None:
        test_tc010_sufficient_pool_preserves_ceilings()

    def test_aud001_to_aud006_v2_strict_parity(self) -> None:
        test_aud001_to_aud006_full_14_gate_verification()


if __name__ == "__main__":
    tests = [fn for name, fn in sorted(globals().items()) if name.startswith("test_")]
    for fn in tests:
        fn()
        print(f"  [PASS] {fn.__name__}")
    print(f"ALL {len(tests)}/{len(tests)} MARROW VERIFICATION TESTS PASSED.")
