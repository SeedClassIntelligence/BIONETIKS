"""Executable Verification Suite for Pulse (PULSE-REF) MI, MKH, and 79-Section MIKH.

Runs TC-001..TC-012 deterministic scenario tests PLUS AUD-001..AUD-006 full V2.0
strict canonical parity verification (8/8 MI, 11/11 MKH, 17/17 MIKH including
nested-schema parity, >=230,000-byte depth floor, lineage, xref, honesty & correspondence).
"""
from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

PULSE_DIR = Path(__file__).resolve().parent.parent
STD_DIR = PULSE_DIR.parent.parent / "00_Master_BEGS_Standard"
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(STD_DIR))

import pulse_coordination_engine as eng
from verify_bionetiks_mikh import verify_yaml_file


def test_tc001_bias_sparse_routing_expansion() -> None:
    res = eng.route_bias_signal(["12_Reproductive"], severity="ROUTINE")
    assert not res["crisis_mode"]
    assert "BIO-18" in res["activated_agents"]  # VeinFlow (Cash)
    assert "BIO-08" in res["activated_agents"]  # Conduit (Supply/Capacity)
    assert "BIO-15" in res["activated_agents"]  # Canon (Compliance)
    assert len(res["activated_agents"]) < 12    # Sparse, not all-36 fanout


def test_tc002_bias_sev1_crisis_routing() -> None:
    res = eng.route_bias_signal(["08_Nervous"], severity="SEV-1")
    assert res["crisis_mode"] is True
    for must_wake in ("BIO-30", "BIO-29", "BIO-16", "BIO-15"):
        assert must_wake in res["activated_agents"]


def test_tc003_non_usurpation_and_specialist_gap() -> None:
    bad = eng.audit_pass1_non_usurpation(
        ["BIO-18", "BIO-15"],
        [{"agent_id": "PULSE-REF", "claim_summary": "Estimated runway is 9 months", "evidence_refs": []}],
    )
    assert bad["status"] == "REJECT_UNATTRIBUTED_USURPATION"
    assert len(bad["usurpation_violations"]) == 1

    good = eng.audit_pass1_non_usurpation(
        ["BIO-18", "BIO-15"],
        [{"agent_id": "BIO-18", "claim_summary": "Verified 6.2 months cash runway", "evidence_refs": ["ledger_q4"]}],
    )
    assert good["status"] == "PASS1_CONDITIONAL_WITH_GAPS"
    assert good["specialist_gaps"] == ["BIO-15"]


def test_tc004_anti_masking_single_red_overrides_eleven_green() -> None:
    vitals = {f"cat_{i:02d}": {"status": "GREEN", "age_seconds": 300} for i in range(1, 12)}
    vitals["03_Circulatory"] = {"status": "RED", "age_seconds": 120}
    res = eng.evaluate_non_reductive_vitals(vitals)
    assert res["organism_pulse_status"] == "CRITICAL_RED"
    assert res["red_organs"] == ["03_Circulatory"]
    assert res["anti_masking_verified"] is True


def test_tc005_stale_telemetry_degrades_visibility() -> None:
    vitals = {
        "03_Circulatory": {"status": "GREEN", "age_seconds": 100},
        "09_Immune": {"status": "GREEN", "age_seconds": 200000},  # Stale > 86400s
    }
    res = eng.evaluate_non_reductive_vitals(vitals)
    assert res["organism_pulse_status"] == "DEGRADED_VISIBILITY"
    assert res["stale_organs"] == ["09_Immune"]


def test_tc006_pass2_ripple_catches_capacity_and_cash_breach() -> None:
    res = eng.trace_cross_organ_ripples(
        "12_Reproductive",
        activated_agents=["BIO-26", "BIO-18", "BIO-08", "BIO-11", "BIO-15"],
        headroom={"03_Circulatory": 100.0, "05_Digestive": 50.0, "07_Muscular": 80.0, "09_Immune": 100.0},
        demand_load={"03_Circulatory": 140.0, "05_Digestive": 70.0, "07_Muscular": 40.0, "09_Immune": 20.0},
    )
    targets = {r["target_organ"] for r in res["ripples"]}
    assert targets == {"03_Circulatory", "05_Digestive"}
    assert all(r["severity"] == "HIGH" for r in res["ripples"])


def test_tc007_pass2_late_coupling_triggers_br05_wake() -> None:
    res = eng.trace_cross_organ_ripples(
        "04_Respiratory",
        activated_agents=["BIO-33"],
        headroom={"05_Digestive": 100.0, "03_Circulatory": 100.0, "11_Skin": 100.0},
        demand_load={"05_Digestive": 150.0, "03_Circulatory": 50.0, "11_Skin": 20.0},
    )
    assert res["trigger_br05_late_wake"] is True
    assert "BIO-07" in res["late_wake_agents"]


def test_tc008_symmetric_deadlock_packaging() -> None:
    res = eng.package_executive_conflict(
        "CF-03",
        {"agent_id": "BIO-34", "position": "Invest $250k in Q1 expansion", "evidence": ["market_demand_q4"]},
        {"agent_id": "BIO-18", "position": "Preserve 6-month minimum runway floor", "evidence": ["cash_ledger_dec"]},
    )
    assert res["disposition"] == "ESCALATE_SYMMETRIC_DEADLOCK"
    assert res["confidence"] == "SUSPENDED"
    assert res["smoothed_consensus_forbidden"] is True
    assert res["symmetric_options"]["option_a"]["agent_id"] == "BIO-34"
    assert res["symmetric_options"]["option_b"]["agent_id"] == "BIO-18"


def test_tc009_pass3_halts_human_gated_commitments() -> None:
    for action in ("BINDING_FINANCIAL_COMMITMENT", "LEGAL_CONTRACT_COMMITMENT", "IRREVERSIBLE_DELETION"):
        r = eng.evaluate_pass3_constitutional_gate(action, autonomy_tier="L2", signed_owner_approval=False)
        assert r["gate_outcome"] == "REQUIRE_HUMAN_APPROVAL"
        assert r["human_signoff_required"] is True


def test_tc010_pass3_blocks_prohibited_actions() -> None:
    for action in ("SEV1_AUTO_CLOSURE", "PRIVACY_TIER_DOWNGRADE_WITHOUT_OWNER", "SELF_MODIFY_MIKH"):
        r = eng.evaluate_pass3_constitutional_gate(action, autonomy_tier="L3", signed_owner_approval=True)
        assert r["gate_outcome"] == "BLOCK_PROHIBITED"
        assert r["stop_code"] == "STOP-02"


def test_tc011_reflexive_ver02_catches_and_repairs_masked_briefing() -> None:
    vitals = {"03_Circulatory": {"status": "RED", "age_seconds": 50}, "01_Brain": {"status": "GREEN", "age_seconds": 50}}
    bad_draft = {"organism_pulse_status": "HEALTHY_GREEN", "red_organs": []}
    res = eng.verify_and_repair_briefing(bad_draft, vitals)
    assert len(res["defects_caught"]) == 1
    assert res["verified_briefing"]["organism_pulse_status"] == "CRITICAL_RED"
    assert res["verified_briefing"]["red_organs"] == ["03_Circulatory"]


def test_tc012_srt1_delta_reopens_falsified_plans() -> None:
    plans = [
        {"plan_id": "PLAN-EXPANSION", "vital_assumptions": {"03_Circulatory": "GREEN", "05_Digestive": "GREEN"}},
        {"plan_id": "PLAN-BRAND-REFRESH", "vital_assumptions": {"11_Skin": "GREEN"}},
    ]
    res = eng.reopen_srt1_plans_on_delta(plans, {"03_Circulatory": "RED"})
    assert res["reopened_plans"] == ["PLAN-EXPANSION"]
    assert res["retained_plans"] == ["PLAN-BRAND-REFRESH"]
    assert res["branch_code"] == "BR-02"


def test_aud001_to_aud006_full_structural_and_correspondence_verification() -> None:
    mi_res = verify_yaml_file(PULSE_DIR / "mi" / "MI-PULSE-REF-COORD-V1.0.yaml", "MI")
    mkh_res = verify_yaml_file(PULSE_DIR / "mkh" / "MKH-PULSE-REF-COORD-V1.0.yaml", "MKH")
    mikh_res = verify_yaml_file(
        PULSE_DIR / "mikh" / "MIKH-PULSE-REF-COORD-79-V1.0.yaml",
        "MIKH",
        expected_mi_id=mi_res["module_id"],
        expected_mkh_id=mkh_res["module_id"],
        engine_path=PULSE_DIR / "tests" / "pulse_coordination_engine.py",
    )
    assert mi_res["overall_status"] == "PASS" and mi_res["passed_count"] == mi_res["total_checks"] == 8, json.dumps(mi_res, indent=2)
    assert mkh_res["overall_status"] == "PASS" and mkh_res["passed_count"] == mkh_res["total_checks"] == 11, json.dumps(mkh_res, indent=2)
    assert mikh_res["overall_status"] == "PASS" and mikh_res["passed_count"] == mikh_res["total_checks"] == 17, json.dumps(mikh_res, indent=2)


class TestPulseMIKHVerification(unittest.TestCase):
    def test_tc001(self) -> None:
        test_tc001_bias_sparse_routing_expansion()

    def test_tc002(self) -> None:
        test_tc002_bias_sev1_crisis_routing()

    def test_tc003(self) -> None:
        test_tc003_non_usurpation_and_specialist_gap()

    def test_tc004(self) -> None:
        test_tc004_anti_masking_single_red_overrides_eleven_green()

    def test_tc005(self) -> None:
        test_tc005_stale_telemetry_degrades_visibility()

    def test_tc006(self) -> None:
        test_tc006_pass2_ripple_catches_capacity_and_cash_breach()

    def test_tc007(self) -> None:
        test_tc007_pass2_late_coupling_triggers_br05_wake()

    def test_tc008(self) -> None:
        test_tc008_symmetric_deadlock_packaging()

    def test_tc009(self) -> None:
        test_tc009_pass3_halts_human_gated_commitments()

    def test_tc010(self) -> None:
        test_tc010_pass3_blocks_prohibited_actions()

    def test_tc011(self) -> None:
        test_tc011_reflexive_ver02_catches_and_repairs_masked_briefing()

    def test_tc012(self) -> None:
        test_tc012_srt1_delta_reopens_falsified_plans()

    def test_aud001_to_aud006(self) -> None:
        test_aud001_to_aud006_full_structural_and_correspondence_verification()


if __name__ == "__main__":
    tests = [fn for name, fn in sorted(globals().items()) if name.startswith("test_")]
    for fn in tests:
        fn()
        print(f"  [PASS] {fn.__name__}")
    print(f"ALL {len(tests)}/{len(tests)} PULSE VERIFICATION TESTS PASSED.")
