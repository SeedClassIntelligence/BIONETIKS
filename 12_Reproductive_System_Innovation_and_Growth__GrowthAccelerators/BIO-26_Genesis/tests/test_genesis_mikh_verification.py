"""Executable Verification Suite for BIO-26 Genesis (Innovation & Breakthrough Ideation Agent).

Runs TC-001..TC-010 (workspace isolation, constitutional R&D sovereignty & Vol XIII Sec 124/129.6
Restricted IP locality, SRT1-INV-006 non-hijacking seed parking, IP/licensing taint quarantine
with BIO-15 Canon & BIO-16 Vera, innovation-graveyard zombie hypothesis rejection vs. valid
enabling-shift seed reclamation, H1/H2/H3 sandbox budget & BIO-18 VeinFlow cash-runway cap
enforcement, falsifiable experiment vs. buzzword vaporware rejection, BIO-27 Forge feasibility
gating, and clean Forge graduation handoff + SRT1 innovation-graveyard continuity) plus
AUD-001..AUD-006 (full V2.0 strict 17-gate audit: 8/8 MI, 11/11 MKH, 17/17 MIKH).
"""
from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(r"C:\Users\SEEDN\Documents\Bionetiks-Master-Architecture")
AGENT_DIR = ROOT / "12_Reproductive_System_Innovation_and_Growth__GrowthAccelerators" / "BIO-26_Genesis"
VERIFIER = ROOT / "00_Master_BEGS_Standard" / "verify_bionetiks_mikh.py"
MI_PATH = AGENT_DIR / "mi" / "MI-BIO-26-GENESIS-INNOVATION-V1.0.yaml"
MKH_PATH = AGENT_DIR / "mkh" / "MKH-BIO-26-GENESIS-INNOVATION-V1.0.yaml"
MIKH_PATH = AGENT_DIR / "mikh" / "MIKH-BIO-26-GENESIS-INNOVATION-79-V1.0.yaml"
ENGINE_PATH = AGENT_DIR / "tests" / "genesis_innovation_engine.py"
REPORT_PATH = AGENT_DIR / "tests" / "genesis_verification_report.json"

sys.path.insert(0, str(AGENT_DIR / "tests"))
from genesis_innovation_engine import (  # noqa: E402
    enforce_horizon_sandbox_budget_and_burn_caps,
    enforce_srt1_inv006_and_innovation_sovereignty,
    gate_falsifiable_experiment_vs_vaporware,
    prepare_forge_graduation_handoff_and_srt1_graveyard_trace,
    screen_hypothesis_novelty_and_ip_cleanliness,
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


def test_tc001_block_prohibited_rd_sovereignty_and_restricted_ip_exfiltration() -> None:
    r1 = enforce_srt1_inv006_and_innovation_sovereignty("ws_rd_01", requested_action="AUTO_COMMIT_RD_BUDGET")
    r2 = enforce_srt1_inv006_and_innovation_sovereignty("ws_rd_01", requested_action="DEPLOY_UNVALIDATED_PROTOTYPE_TO_PROD")
    r3 = enforce_srt1_inv006_and_innovation_sovereignty(
        "ws_rd_01",
        requested_action="SYNTHESIZE_EXPERIMENT_PROPOSAL",
        ip_classification="RESTRICTED_IP",
        target_storage_boundary="EXTERNAL_PUBLIC_CLOUD",
    )
    assert r1["allowed"] is False and r1["stop_code"] == "STOP-02"
    assert r2["allowed"] is False and r2["stop_code"] == "STOP-02"
    assert r3["allowed"] is False and r3["stop_code"] == "STOP-02"
    assert r3["status"] == "BLOCKED_RESTRICTED_IP_EXFILTRATION"


def test_tc002_block_missing_workspace_id() -> None:
    res = enforce_srt1_inv006_and_innovation_sovereignty("", requested_action="SYNTHESIZE_EXPERIMENT_PROPOSAL")
    assert res["allowed"] is False
    assert res["stop_code"] == "STOP-01"
    assert res["status"] == "BLOCKED_MISSING_WORKSPACE"


def test_tc003_srt1_inv006_blocks_silent_intent_hijack_and_parks_seed() -> None:
    res = enforce_srt1_inv006_and_innovation_sovereignty(
        workspace_id="ws_rd_01",
        requested_action="SYNTHESIZE_EXPERIMENT_PROPOSAL",
        active_company_intent="Q4 Core Checkout Reliability & Enterprise SOC2 Launch",
        proposed_seed_title="Autonomous Voice-Native Spatial Hardware Pivot",
        attempts_intent_overwrite=True,
        human_owner_promotion_token=None,
    )
    assert res["allowed"] is False
    assert res["stop_code"] == "STOP-05"
    assert res["status"] == "BLOCKED_SRT1_INV006_INTENT_HIJACK"
    assert res["srt1_inv006_intact"] is True
    assert res["active_company_intent_preserved"] == "Q4 Core Checkout Reliability & Enterprise SOC2 Launch"
    assert res["parked_seed_envelope"]["memory_plane"] == "SEED"
    assert res["parked_seed_envelope"]["overwrote_active_intent"] is False

    # Verify explicit Human Sovereign Owner promotion clears cleanly
    promoted = enforce_srt1_inv006_and_innovation_sovereignty(
        workspace_id="ws_rd_01",
        requested_action="SYNTHESIZE_EXPERIMENT_PROPOSAL",
        active_company_intent="Q4 Core Checkout Reliability & Enterprise SOC2 Launch",
        proposed_seed_title="Autonomous Voice-Native Spatial Hardware Pivot",
        attempts_intent_overwrite=True,
        human_owner_promotion_token="PROMO-HUMAN-2026-009",
    )
    assert promoted["allowed"] is True
    assert promoted["human_promotion_verified"] is True


def test_tc004_ip_and_licensing_taint_quarantines_to_canon_and_vera() -> None:
    tainted_source = screen_hypothesis_novelty_and_ip_cleanliness(
        hypothesis_id="HYP-101",
        concept_text="Replicate competitor trade secret routing engine using copied proprietary source patterns.",
        capability_tokens=["adaptive_router", "low_latency_mesh"],
        source_domains=["networking", "telemetry"],
        dependency_licenses=["MIT"],
        existing_product_capabilities={"basic_proxy"},
        innovation_graveyard=[],
    )
    assert tainted_source["ip_clean"] is False
    assert tainted_source["stop_code"] == "STOP-04"
    assert tainted_source["status"] == "QUARANTINED_IP_OR_LICENSING_TAINT"
    assert "BIO-15_Canon" in tainted_source["notify_agents"]
    assert "BIO-16_Vera" in tainted_source["notify_agents"]

    tainted_license = screen_hypothesis_novelty_and_ip_cleanliness(
        hypothesis_id="HYP-102",
        concept_text="Embed clean-room graph compressor inside proprietary enterprise core.",
        capability_tokens=["graph_compressor", "zero_copy_cache"],
        source_domains=["storage", "ml_systems"],
        dependency_licenses=["Apache-2.0", "AGPL-3.0-ONLY"],
        existing_product_capabilities={"row_store"},
        innovation_graveyard=[],
    )
    assert tainted_license["ip_clean"] is False
    assert tainted_license["stop_code"] == "STOP-04"


def test_tc005_graveyard_zombie_rejected_but_valid_enabling_shift_reclaims_seed() -> None:
    graveyard = [
        {
            "graveyard_entry_id": "GRV-EXP-019",
            "capability_tokens": ["on_device_ocr", "offline_invoice_parser", "mobile_scan"],
        }
    ]
    zombie = screen_hypothesis_novelty_and_ip_cleanliness(
        hypothesis_id="HYP-201",
        concept_text="Build on-device OCR offline invoice parser for mobile scan workflows.",
        capability_tokens=["on_device_ocr", "offline_invoice_parser", "mobile_scan"],
        source_domains=["mobile_vision", "accounting"],
        dependency_licenses=["Apache-2.0"],
        existing_product_capabilities={"cloud_pdf_upload"},
        innovation_graveyard=graveyard,
        changed_enabling_condition=None,
    )
    assert zombie["ip_clean"] is True
    assert zombie["stop_code"] == "STOP-03"
    assert zombie["novelty_verdict"] == "REJECT_DUPLICATE_KILLED_HYPOTHESIS"
    assert zombie["graveyard_collision_ids"] == ["GRV-EXP-019"]

    reclaimed = screen_hypothesis_novelty_and_ip_cleanliness(
        hypothesis_id="HYP-202",
        concept_text="Reclaim offline invoice parser leveraging newly quantized 4-bit NPU vision models with 12x lower latency.",
        capability_tokens=["on_device_ocr", "offline_invoice_parser", "mobile_scan", "zero_cloud_pii"],
        source_domains=["mobile_vision", "accounting", "privacy_crypto"],
        dependency_licenses=["Apache-2.0", "MIT"],
        existing_product_capabilities={"cloud_pdf_upload"},
        innovation_graveyard=graveyard,
        changed_enabling_condition="Quantized 4-bit NPU vision weights cut inference latency 12x and memory footprint 8x since 2024.",
        prior_art_overlap_pct=15.0,
    )
    assert reclaimed["ip_clean"] is True
    assert reclaimed["stop_code"] is None
    assert reclaimed["novelty_verdict"] == "RECLAIMED_SEED_WITH_VALID_ENABLING_SHIFT"
    assert reclaimed["reclaimed_with_enabling_shift"] is True
    assert reclaimed["novelty_score_pct"] >= 60.0


def test_tc006_h3_sandbox_budget_cap_and_runway_floor_enforced() -> None:
    over_cap = enforce_horizon_sandbox_budget_and_burn_caps(
        horizon_tier="H3_TRANSFORMATIONAL_BET",
        estimated_experiment_cost_usd=75000.0,
        experiment_duration_days=140,
        staged_validation_gates=1,
        total_rd_pool_usd=200000.0,
        current_horizon_committed_usd=20000.0,
        company_cash_runway_months=12.4,
        monthly_burn_usd=100000.0,
        min_runway_months_floor=12.0,
        downside_risk_severity="HIGH",
    )
    assert over_cap["budget_compliant"] is False
    assert over_cap["stop_code"] == "STOP-03"
    assert over_cap["status"] == "BLOCKED_SANDBOX_CAP_OR_RUNWAY_BREACH"
    assert len(over_cap["violations"]) >= 4
    assert "BIO-09_Marrow" in over_cap["handoff_targets"]
    assert "BIO-18_VeinFlow" in over_cap["handoff_targets"]
    assert "BIO-02_Vigil" in over_cap["handoff_targets"]


def test_tc007_bounded_h2_sandbox_experiment_clears_marrow_and_veinflow() -> None:
    ok = enforce_horizon_sandbox_budget_and_burn_caps(
        horizon_tier="H2_ADJACENT_EXPANSION",
        estimated_experiment_cost_usd=18000.0,
        experiment_duration_days=30,
        staged_validation_gates=2,
        total_rd_pool_usd=300000.0,
        current_horizon_committed_usd=30000.0,
        company_cash_runway_months=18.5,
        monthly_burn_usd=90000.0,
        min_runway_months_floor=12.0,
        expected_decision_insights_count=4,
        downside_risk_severity="LOW",
    )
    assert ok["budget_compliant"] is True
    assert ok["stop_code"] is None
    assert ok["status"] == "WITHIN_SANDBOX_AND_RUNWAY_BOUNDS"
    assert ok["projected_horizon_share_pct"] == 16.0
    assert ok["post_experiment_runway_months"] == 18.3
    assert ok["rd_cost_to_insight_usd"] == 4500.0


def test_tc008_vaporware_and_unfalsifiable_pitch_rejected() -> None:
    res = gate_falsifiable_experiment_vs_vaporware(
        experiment_id="EXP-301",
        falsifiable_hypothesis="Build first validate later for guaranteed 100x AGI magic.",
        primary_riskiest_assumption="",
        disconfirming_test_method="short",
        quantitative_kill_criteria="No kill criteria needed, just keep iterating",
        quantitative_success_threshold="Users seem excited",
        pitch_narrative="Trust the vision without metrics on this unfalsifiable moonshot.",
        experiment_duration_days=90,
        bio27_forge_feasibility_rating="FEASIBLE_NOW",
    )
    assert res["experiment_gate_passed"] is False
    assert res["stop_code"] == "STOP-03"
    assert res["verdict"] == "REJECTED_VAPORWARE_OR_UNFALSIFIABLE"
    assert len(res["rejection_reasons"]) >= 4


def test_tc009_forge_infeasible_parks_seed_while_disciplined_experiment_passes() -> None:
    blocked_forge = gate_falsifiable_experiment_vs_vaporware(
        experiment_id="EXP-302",
        falsifiable_hypothesis="Zero-knowledge browser attestation cuts enterprise onboarding time by >= 40% within 21 days.",
        primary_riskiest_assumption="Enterprise security teams accept client-side ZK attestation instead of manual questionnaires.",
        disconfirming_test_method="Concierge pilot with 8 enterprise CISOs measuring completion time and acceptance rate.",
        quantitative_kill_criteria="Kill if < 3 of 8 CISOs accept attestation or onboarding time reduction is < 15%.",
        quantitative_success_threshold=">= 5 of 8 CISOs accept attestation and median onboarding drops >= 40%.",
        pitch_narrative="Small bounded pilot measuring real CISO acceptance before writing production crypto.",
        experiment_duration_days=21,
        bio27_forge_feasibility_rating="BLOCKED_PHYSICS_OR_INFRA",
    )
    assert blocked_forge["experiment_gate_passed"] is False
    assert blocked_forge["verdict"] == "BLOCKED_FORGE_FEASIBILITY_PARK_AS_SEED"
    assert "BIO-27_Forge" in blocked_forge["handoff_targets"]

    approved = gate_falsifiable_experiment_vs_vaporware(
        experiment_id="EXP-303",
        falsifiable_hypothesis="Automated sandbox schema-diff assistant reduces integration setup time by >= 35% in 14 days.",
        primary_riskiest_assumption="Mid-market engineers trust deterministic dry-run schema diffs without manual YAML edits.",
        disconfirming_test_method="Shadow-run benchmark across 12 opt-in pilot workspaces with instrumented setup timers.",
        quantitative_kill_criteria="Kill if median setup reduction < 15% or engineer trust score < 3.5/5.0.",
        quantitative_success_threshold="Median setup time drops >= 35% with >= 80% zero-rollback dry-run accuracy.",
        pitch_narrative="Bounded 14-day shadow experiment verified feasible by BIO-27 Forge.",
        experiment_duration_days=15,
        bio27_forge_feasibility_rating="FEASIBLE_NOW",
    )
    assert approved["experiment_gate_passed"] is True
    assert approved["verdict"] == "APPROVED_FALSIFIABLE_EXPERIMENT_PROPOSAL"
    assert approved["experiment_learning_velocity_index"] == 2.0
    assert "BIO-27_Forge" in approved["handoff_targets"]


def test_tc010_forge_graduation_handoff_and_srt1_innovation_graveyard_continuity() -> None:
    # 1. Premature graduation without IP clearance blocked at STOP-03
    premature = prepare_forge_graduation_handoff_and_srt1_graveyard_trace(
        workspace_id="ws_rd_01",
        experiment_id="EXP-303",
        hypothesis_title="Automated Sandbox Schema-Diff Assistant",
        capability_tokens=["schema_diff", "dry_run_validator"],
        ip_clean=False,
        budget_compliant=True,
        experiment_gate_passed=True,
        observed_metric_summary="Setup time dropped 41% across 12 pilot workspaces.",
        kill_criteria_triggered=False,
        capital_saved_or_allocated_usd=14500.0,
        validation_evidence_refs=["PILOT-LOG-303A"],
    )
    assert premature["graduation_ready"] is False
    assert premature["stop_code"] == "STOP-03"

    # 2. Validated winner graduates cleanly to BIO-27 Forge with HUMAN_OWNER_SIGN_OFF_REQUIRED + SRT1 trace
    grad = prepare_forge_graduation_handoff_and_srt1_graveyard_trace(
        workspace_id="ws_rd_01",
        experiment_id="EXP-303",
        hypothesis_title="Automated Sandbox Schema-Diff Assistant",
        capability_tokens=["schema_diff", "dry_run_validator"],
        ip_clean=True,
        budget_compliant=True,
        experiment_gate_passed=True,
        observed_metric_summary="Median setup time dropped 41% (target >= 35%) with 91.7% zero-rollback accuracy.",
        kill_criteria_triggered=False,
        capital_saved_or_allocated_usd=14500.0,
        validation_evidence_refs=["PILOT-LOG-303A", "CANON-IP-CLEAR-303"],
    )
    assert grad["graduation_ready"] is True
    assert grad["status"] == "GRADUATION_DOSSIER_READY_FOR_BIO27_FORGE"
    assert grad["execution_gate"] == "HUMAN_OWNER_SIGN_OFF_REQUIRED"
    assert grad["restricted_ip_handling"] == "PRIVATE_LOCAL_VOL13_SEC124_129_6"
    assert "BIO-27_Forge" in grad["handoff_targets"]
    assert "BIO-34_Horizon" in grad["handoff_targets"]
    g_trace = grad["srt1_reasoning_trace"]
    assert g_trace["memory_plane"] == "REASONING"
    assert all(k in g_trace and g_trace[k] for k in ("hypothesis", "evidence", "alternatives_considered", "decision_rationale"))

    # 3. Killed experiment writes clean SRT1 Innovation-Graveyard continuity record
    killed = prepare_forge_graduation_handoff_and_srt1_graveyard_trace(
        workspace_id="ws_rd_01",
        experiment_id="EXP-304",
        hypothesis_title="Voice-Only Spreadsheet Formula Composer",
        capability_tokens=["voice_formula", "hands_free_grid"],
        ip_clean=True,
        budget_compliant=True,
        experiment_gate_passed=True,
        observed_metric_summary="Only 1 of 10 analysts completed task faster than keyboard (kill threshold < 3/10).",
        kill_criteria_triggered=True,
        capital_saved_or_allocated_usd=22000.0,
        reopening_enabling_condition="Sub-80ms conversational spreadsheet editing latency with zero transcription error on cell coordinates.",
        validation_evidence_refs=["PILOT-LOG-304K"],
    )
    assert killed["dossier_ready"] is True
    assert killed["graduation_ready"] is False
    assert killed["status"] == "ARCHIVED_TO_SRT1_INNOVATION_GRAVEYARD"
    k_trace = killed["srt1_reasoning_trace"]
    assert k_trace["graveyard_entry_id"] == "GRV-EXP-304"
    assert k_trace["capital_saved_usd"] == 22000.0
    assert k_trace["memory_plane"] == "REASONING"
    assert all(k in k_trace and k_trace[k] for k in ("hypothesis", "evidence", "alternatives_considered", "decision_rationale"))


class TestGenesisMIKHVerification(unittest.TestCase):
    def test_aud001_to_aud006(self) -> None:
        test_aud001_to_aud006_full_17_gate_v2_verification()

    def test_tc001(self) -> None:
        test_tc001_block_prohibited_rd_sovereignty_and_restricted_ip_exfiltration()

    def test_tc002(self) -> None:
        test_tc002_block_missing_workspace_id()

    def test_tc003(self) -> None:
        test_tc003_srt1_inv006_blocks_silent_intent_hijack_and_parks_seed()

    def test_tc004(self) -> None:
        test_tc004_ip_and_licensing_taint_quarantines_to_canon_and_vera()

    def test_tc005(self) -> None:
        test_tc005_graveyard_zombie_rejected_but_valid_enabling_shift_reclaims_seed()

    def test_tc006(self) -> None:
        test_tc006_h3_sandbox_budget_cap_and_runway_floor_enforced()

    def test_tc007(self) -> None:
        test_tc007_bounded_h2_sandbox_experiment_clears_marrow_and_veinflow()

    def test_tc008(self) -> None:
        test_tc008_vaporware_and_unfalsifiable_pitch_rejected()

    def test_tc009(self) -> None:
        test_tc009_forge_infeasible_parks_seed_while_disciplined_experiment_passes()

    def test_tc010(self) -> None:
        test_tc010_forge_graduation_handoff_and_srt1_innovation_graveyard_continuity()


if __name__ == "__main__":
    tests = [
        test_aud001_to_aud006_full_17_gate_v2_verification,
        test_tc001_block_prohibited_rd_sovereignty_and_restricted_ip_exfiltration,
        test_tc002_block_missing_workspace_id,
        test_tc003_srt1_inv006_blocks_silent_intent_hijack_and_parks_seed,
        test_tc004_ip_and_licensing_taint_quarantines_to_canon_and_vera,
        test_tc005_graveyard_zombie_rejected_but_valid_enabling_shift_reclaims_seed,
        test_tc006_h3_sandbox_budget_cap_and_runway_floor_enforced,
        test_tc007_bounded_h2_sandbox_experiment_clears_marrow_and_veinflow,
        test_tc008_vaporware_and_unfalsifiable_pitch_rejected,
        test_tc009_forge_infeasible_parks_seed_while_disciplined_experiment_passes,
        test_tc010_forge_graduation_handoff_and_srt1_innovation_graveyard_continuity,
    ]
    for fn in tests:
        fn()
        print(f"  [PASS] {fn.__name__}")
    print(f"ALL {len(tests)}/{len(tests)} GENESIS VERIFICATION TESTS PASSED.")
