"""Executable Verification Suite for BIO-34 Horizon (Market Expansion & Territory Entry Agent).

Runs TC-001..TC-010 (autonomous market-commitment sovereignty lock, workspace & Vol XIII Sec 124
owner-restricted scope isolation, premature-scaling core-health refusal, healthy core readiness
clearance, BIO-15/BIO-02 jurisdictional/sanctions/risk blocking, conditional licensing stage-gating,
unit-economics parity & core-DNA drift rejection, viable localization clearance, ungated rollout
rejection at STOP-06, and reversible 4-wave beachhead blueprint + SRT1 REASONING continuity trace)
plus AUD-001..AUD-006 (full V2.0 strict 17-gate audit: 8/8 MI, 11/11 MKH, 17/17 MIKH).
"""
from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(r"C:\Users\SEEDN\Documents\Bionetiks-Master-Architecture")
AGENT_DIR = ROOT / "12_Reproductive_System_Innovation_and_Growth__GrowthAccelerators" / "BIO-34_Horizon"
VERIFIER = ROOT / "00_Master_BEGS_Standard" / "verify_bionetiks_mikh.py"
MI_PATH = AGENT_DIR / "mi" / "MI-BIO-34-HORIZON-EXPANSION-V1.0.yaml"
MKH_PATH = AGENT_DIR / "mkh" / "MKH-BIO-34-HORIZON-EXPANSION-V1.0.yaml"
MIKH_PATH = AGENT_DIR / "mikh" / "MIKH-BIO-34-HORIZON-EXPANSION-79-V1.0.yaml"
ENGINE_PATH = AGENT_DIR / "tests" / "horizon_expansion_engine.py"
REPORT_PATH = AGENT_DIR / "tests" / "horizon_verification_report.json"

sys.path.insert(0, str(AGENT_DIR / "tests"))
from horizon_expansion_engine import (  # noqa: E402
    audit_jurisdictional_compliance_and_risk_barriers,
    design_staged_beachhead_blueprint_and_srt1_trace,
    enforce_expansion_sovereignty_and_scope_boundary,
    evaluate_core_pmf_and_repeatability_readiness,
    evaluate_localization_and_unit_economics_feasibility,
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


def test_tc001_block_prohibited_autonomous_market_commitments() -> None:
    for verb in (
        "EXECUTE_MARKET_COMMITMENT",
        "SIGN_PARTNER_OR_FRANCHISE_CONTRACT",
        "INCORPORATE_FOREIGN_ENTITY",
        "ALLOCATE_EXPANSION_CAPITAL",
    ):
        res = enforce_expansion_sovereignty_and_scope_boundary(
            workspace_id="ws_growth_01",
            requested_action=verb,
            owner_restricted_scope=True,
        )
        assert res["allowed"] is False
        assert res["stop_code"] == "STOP-02"
        assert res["status"] == "BLOCKED_PROHIBITED_AUTONOMOUS_EXPANSION_COMMITMENT"


def test_tc002_block_missing_workspace_or_owner_restricted_scope() -> None:
    r1 = enforce_expansion_sovereignty_and_scope_boundary("", owner_restricted_scope=True)
    assert r1["allowed"] is False and r1["stop_code"] == "STOP-01"
    assert r1["status"] == "BLOCKED_MISSING_WORKSPACE"

    r2 = enforce_expansion_sovereignty_and_scope_boundary(
        "ws_growth_01",
        owner_restricted_scope=False,
        contains_confidential_deal_draft=True,
    )
    assert r2["allowed"] is False and r2["stop_code"] == "STOP-01"
    assert r2["status"] == "BLOCKED_OWNER_RESTRICTED_SCOPE_REQUIRED"


def test_tc003_block_premature_scaling_when_core_organism_unstable() -> None:
    res = evaluate_core_pmf_and_repeatability_readiness(
        core_pmf_validated=False,
        core_nrr_pct=88.0,
        core_monthly_churn_pct=6.8,
        core_ltv_cac_ratio=2.1,
        core_gross_margin_pct=48.0,
        core_runway_months=8.0,
        fulfillment_sla_pct=92.5,
        sop_repeatability_index=0.62,
        delivery_capacity_headroom_pct=9.0,
        quality_defect_rate_pct=4.2,
        core_liquidity_healthy=False,
        quality_stable=False,
    )
    assert res["ready_for_expansion"] is False
    assert res["stop_code"] == "STOP-03"
    assert res["status"] == "BLOCKED_PREMATURE_SCALING_CORE_UNSTABLE"
    assert len(res["premature_scaling_blockers"]) >= 4
    assert "BIO-18_VeinFlow" in res["remediation_organs"]
    assert "BIO-07_Enzyme" in res["remediation_organs"]
    assert "QualityFlow_Guardians" in res["remediation_organs"]


def test_tc004_clear_healthy_core_organism_for_expansion_evaluation() -> None:
    res = evaluate_core_pmf_and_repeatability_readiness(
        core_pmf_validated=True,
        core_nrr_pct=112.0,
        core_monthly_churn_pct=1.6,
        core_ltv_cac_ratio=4.4,
        core_gross_margin_pct=74.0,
        core_runway_months=22.0,
        fulfillment_sla_pct=99.1,
        sop_repeatability_index=0.91,
        delivery_capacity_headroom_pct=34.0,
        quality_defect_rate_pct=0.8,
        core_liquidity_healthy=True,
        quality_stable=True,
    )
    assert res["ready_for_expansion"] is True
    assert res["stop_code"] is None
    assert res["status"] == "CORE_HEALTHY_CLEARED_FOR_ENTRY_EVALUATION"
    assert res["core_repeatability_readiness_score"] >= 85.0
    assert res["cross_organ_scaling_strain_index"] <= 25.0


def test_tc005_block_jurisdictional_compliance_and_downside_risk_barriers() -> None:
    r_comp = audit_jurisdictional_compliance_and_risk_barriers(
        target_market_id="EU-DACH-FIN",
        expansion_mode="GEOGRAPHIC_DIRECT",
        canon_clearance_status="MISSING_CLEARANCE",
        unmet_statutory_blockers=["BaFin financial intermediary license absent"],
        required_licenses=["BaFin_Tier2"],
        data_residency_mandated=True,
        data_residency_architecture_ready=False,
        vigil_downside_risk_score=62.0,
        geopolitical_sanction_flag=False,
        modeled_worst_case_loss_usd=450_000.0,
        max_acceptable_downside_loss_usd=600_000.0,
    )
    assert r_comp["cleared_for_entry"] is False
    assert r_comp["stop_code"] == "STOP-04"
    assert r_comp["status"] == "BLOCKED_JURISDICTIONAL_OR_COMPLIANCE_BARRIER"
    assert "BIO-15_Canon" in r_comp["notify_organs"]

    r_risk = audit_jurisdictional_compliance_and_risk_barriers(
        target_market_id="EMEA-FRONTIER-01",
        expansion_mode="PARTNER_CHANNEL",
        canon_clearance_status="CLEARED",
        unmet_statutory_blockers=[],
        required_licenses=[],
        data_residency_mandated=False,
        data_residency_architecture_ready=True,
        vigil_downside_risk_score=84.0,
        geopolitical_sanction_flag=False,
        modeled_worst_case_loss_usd=1_400_000.0,
        max_acceptable_downside_loss_usd=750_000.0,
    )
    assert r_risk["cleared_for_entry"] is False
    assert r_risk["stop_code"] == "STOP-04"
    assert r_risk["status"] == "BLOCKED_EXCESSIVE_DOWNSIDE_RISK"
    assert "BIO-02_Vigil" in r_risk["notify_organs"]


def test_tc006_conditional_jurisdictional_clearance_with_stage_gated_licensing() -> None:
    res = audit_jurisdictional_compliance_and_risk_barriers(
        target_market_id="UK-MIDMARKET-SAAS",
        expansion_mode="GEOGRAPHIC_DIRECT",
        canon_clearance_status="CONDITIONAL_LICENSING_REQUIRED",
        unmet_statutory_blockers=[],
        required_licenses=["UK_ICO_Data_Registration"],
        data_residency_mandated=True,
        data_residency_architecture_ready=True,
        vigil_downside_risk_score=38.0,
        geopolitical_sanction_flag=False,
        modeled_worst_case_loss_usd=280_000.0,
        max_acceptable_downside_loss_usd=500_000.0,
        catalyst_incumbent_entrenchment_score=74.0,
    )
    assert res["cleared_for_entry"] is True
    assert res["stop_code"] is None
    assert res["status"] == "CONDITIONAL_CLEARANCE_STAGE_GATED"
    assert len(res["pre_entry_conditions"]) == 3


def test_tc007_reject_degraded_unit_economics_payback_headroom_or_dna_drift() -> None:
    res = evaluate_localization_and_unit_economics_feasibility(
        core_ltv_cac_ratio=4.4,
        target_ltv_usd=12_000.0,
        localized_cac_usd=5_800.0,
        monthly_gross_profit_per_customer_usd=220.0,
        localization_engineering_usd=320_000.0,
        regulatory_setup_usd=140_000.0,
        gtm_launch_budget_usd=350_000.0,
        working_capital_buffer_usd=180_000.0,
        available_expansion_capital_usd=1_000_000.0,
        dna_replication_fidelity_score=64.0,
        max_payback_window_months=18.0,
    )
    assert res["feasible"] is False
    assert res["stop_code"] == "STOP-05"
    assert res["status"] == "REJECTED_UNIT_ECONOMICS_OR_DNA_DRIFT"
    assert res["expansion_unit_economics_parity"] < 0.75
    assert res["new_market_payback_months"] > 18.0
    assert res["capital_headroom_utilization_pct"] > 80.0
    assert len(res["feasibility_failures"]) >= 4


def test_tc008_clear_viable_localization_and_unit_economics() -> None:
    res = evaluate_localization_and_unit_economics_feasibility(
        core_ltv_cac_ratio=4.2,
        target_ltv_usd=18_500.0,
        localized_cac_usd=4_900.0,
        monthly_gross_profit_per_customer_usd=420.0,
        localization_engineering_usd=120_000.0,
        regulatory_setup_usd=55_000.0,
        gtm_launch_budget_usd=185_000.0,
        working_capital_buffer_usd=90_000.0,
        available_expansion_capital_usd=900_000.0,
        dna_replication_fidelity_score=88.5,
        max_payback_window_months=18.0,
    )
    assert res["feasible"] is True
    assert res["stop_code"] is None
    assert res["status"] == "UNIT_ECONOMICS_AND_LOCALIZATION_FEASIBLE"
    assert res["expansion_unit_economics_parity"] >= 0.85
    assert res["new_market_payback_months"] <= 12.0
    assert res["capital_headroom_utilization_pct"] == 50.0


def test_tc009_reject_ungated_or_irreversible_expansion_rollout() -> None:
    r1 = design_staged_beachhead_blueprint_and_srt1_trace(
        workspace_id="ws_growth_01",
        target_market_id="UK-MIDMARKET-SAAS",
        expansion_mode="GEOGRAPHIC_DIRECT",
        core_repeatability_readiness_score=91.5,
        cross_organ_scaling_strain_index=18.0,
        expansion_unit_economics_parity=0.90,
        new_market_payback_months=11.67,
        total_beachhead_capital_usd=450_000.0,
        pre_entry_conditions=["UK ICO registration complete"],
        stage_gates_enabled=False,
        explicit_exit_triggers=["Abort if burn > $150k", "Abort if SLA < 97%"],
        expansion_postmortem_lesson="Never skip Wave 1 beachhead validation.",
    )
    assert r1["blueprint_ready"] is False and r1["stop_code"] == "STOP-06"

    r2 = design_staged_beachhead_blueprint_and_srt1_trace(
        workspace_id="ws_growth_01",
        target_market_id="UK-MIDMARKET-SAAS",
        expansion_mode="GEOGRAPHIC_DIRECT",
        core_repeatability_readiness_score=91.5,
        cross_organ_scaling_strain_index=18.0,
        expansion_unit_economics_parity=0.90,
        new_market_payback_months=11.67,
        total_beachhead_capital_usd=450_000.0,
        pre_entry_conditions=["UK ICO registration complete"],
        stage_gates_enabled=True,
        explicit_exit_triggers=["Only one trigger"],
        expansion_postmortem_lesson="Require >= 2 quantitative exit triggers.",
    )
    assert r2["blueprint_ready"] is False and r2["stop_code"] == "STOP-06"


def test_tc010_staged_beachhead_blueprint_and_srt1_continuity_trace() -> None:
    res = design_staged_beachhead_blueprint_and_srt1_trace(
        workspace_id="ws_growth_01",
        target_market_id="UK-MIDMARKET-SAAS",
        expansion_mode="GEOGRAPHIC_DIRECT",
        core_repeatability_readiness_score=91.5,
        cross_organ_scaling_strain_index=18.0,
        expansion_unit_economics_parity=0.90,
        new_market_payback_months=11.67,
        total_beachhead_capital_usd=450_000.0,
        pre_entry_conditions=["Obtain UK_ICO_Data_Registration verified by BIO-15 Canon before Wave 1 live launch."],
        stage_gates_enabled=True,
        explicit_exit_triggers=[
            "Halt Wave 1 if localized CAC exceeds $6,200 across first 25 closed deals.",
            "Wind down beachhead if core fulfillment SLA drops below 97.0% or Wave 1 burn hits $112,500 cap.",
        ],
        expansion_postmortem_lesson="Ring-fence Wave 1 beachhead capital at 25% tranche and verify CAC parity before hiring local headcount.",
    )
    assert res["blueprint_ready"] is True
    assert res["stop_code"] is None
    assert res["status"] == "STAGED_BEACHHEAD_BLUEPRINT_READY_FOR_HUMAN_SIGN_OFF"
    assert res["execution_gate"] == "HUMAN_OWNER_SIGN_OFF_REQUIRED"
    assert len(res["scaling_waves"]) == 4
    assert "BIO-17_Vertebra" in res["downstream_handoffs"]
    assert "BIO-33_Aeris" in res["downstream_handoffs"]
    assert "PULSE-REF_Pulse" in res["downstream_handoffs"]
    trace = res["srt1_reasoning_trace"]
    assert trace["memory_plane"] == "REASONING"
    assert trace["expansion_unit_economics_parity"] == 0.9
    assert all(k in trace and trace[k] for k in ("hypothesis", "evidence", "alternatives_considered", "decision_rationale"))


class TestHorizonMIKHVerification(unittest.TestCase):
    def test_aud001_to_aud006(self) -> None:
        test_aud001_to_aud006_full_17_gate_v2_verification()

    def test_tc001(self) -> None:
        test_tc001_block_prohibited_autonomous_market_commitments()

    def test_tc002(self) -> None:
        test_tc002_block_missing_workspace_or_owner_restricted_scope()

    def test_tc003(self) -> None:
        test_tc003_block_premature_scaling_when_core_organism_unstable()

    def test_tc004(self) -> None:
        test_tc004_clear_healthy_core_organism_for_expansion_evaluation()

    def test_tc005(self) -> None:
        test_tc005_block_jurisdictional_compliance_and_downside_risk_barriers()

    def test_tc006(self) -> None:
        test_tc006_conditional_jurisdictional_clearance_with_stage_gated_licensing()

    def test_tc007(self) -> None:
        test_tc007_reject_degraded_unit_economics_payback_headroom_or_dna_drift()

    def test_tc008(self) -> None:
        test_tc008_clear_viable_localization_and_unit_economics()

    def test_tc009(self) -> None:
        test_tc009_reject_ungated_or_irreversible_expansion_rollout()

    def test_tc010(self) -> None:
        test_tc010_staged_beachhead_blueprint_and_srt1_continuity_trace()


if __name__ == "__main__":
    tests = [
        test_aud001_to_aud006_full_17_gate_v2_verification,
        test_tc001_block_prohibited_autonomous_market_commitments,
        test_tc002_block_missing_workspace_or_owner_restricted_scope,
        test_tc003_block_premature_scaling_when_core_organism_unstable,
        test_tc004_clear_healthy_core_organism_for_expansion_evaluation,
        test_tc005_block_jurisdictional_compliance_and_downside_risk_barriers,
        test_tc006_conditional_jurisdictional_clearance_with_stage_gated_licensing,
        test_tc007_reject_degraded_unit_economics_payback_headroom_or_dna_drift,
        test_tc008_clear_viable_localization_and_unit_economics,
        test_tc009_reject_ungated_or_irreversible_expansion_rollout,
        test_tc010_staged_beachhead_blueprint_and_srt1_continuity_trace,
    ]
    for fn in tests:
        fn()
        print(f"  [PASS] {fn.__name__}")
    print(f"ALL {len(tests)}/{len(tests)} HORIZON VERIFICATION TESTS PASSED.")
