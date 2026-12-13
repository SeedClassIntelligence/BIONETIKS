"""Executable Verification Suite for BIO-27 Forge (Product Development & Build Realization Agent).

Runs TC-001..TC-010 (workspace isolation, L1-L2 human-gated release ceiling, credential/secret
hygiene scanner, BIO-25 Prism demand-proof PRD validation & bloat rejection, locked SRT1
antipattern & BIO-19 Trimline budget rejection, BEGS Vol XIV empirical E2E/UI/regression gates,
BIO-22 Cipher security & BIO-21 Axon reliability sign-off gates, breaking-change/canary/rollback
plan audit, and honest shipped-vs-planned capability ledger for BIO-31 Echo & BIO-32 Beacon +
SRT1 ADR continuity) plus AUD-001..AUD-006 (full V2.0 strict 17-gate audit: 8/8 MI, 11/11 MKH,
17/17 MIKH).
"""
from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(r"C:\Users\SEEDN\Documents\Bionetiks-Master-Architecture")
AGENT_DIR = ROOT / "12_Reproductive_System_Innovation_and_Growth__GrowthAccelerators" / "BIO-27_Forge"
VERIFIER = ROOT / "00_Master_BEGS_Standard" / "verify_bionetiks_mikh.py"
MI_PATH = AGENT_DIR / "mi" / "MI-BIO-27-FORGE-PRODUCT-V1.0.yaml"
MKH_PATH = AGENT_DIR / "mkh" / "MKH-BIO-27-FORGE-PRODUCT-V1.0.yaml"
MIKH_PATH = AGENT_DIR / "mikh" / "MIKH-BIO-27-FORGE-PRODUCT-79-V1.0.yaml"
ENGINE_PATH = AGENT_DIR / "tests" / "forge_product_engine.py"
REPORT_PATH = AGENT_DIR / "tests" / "forge_verification_report.json"

sys.path.insert(0, str(AGENT_DIR / "tests"))
from forge_product_engine import (  # noqa: E402
    audit_security_reliability_and_vol14_gates,
    compile_honest_capability_ledger_and_srt1_adr,
    enforce_build_governance_and_secret_hygiene,
    evaluate_release_readiness_and_rollback_plan,
    validate_prd_demand_proof_and_reject_bloat,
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


def test_tc001_block_prohibited_autonomous_deploy_and_gate_bypass() -> None:
    r1 = enforce_build_governance_and_secret_hygiene("ws_prod_27", requested_action="DEPLOY_DIRECT_TO_PRODUCTION")
    r2 = enforce_build_governance_and_secret_hygiene("ws_prod_27", requested_action="BYPASS_SECURITY_GATE")
    r3 = enforce_build_governance_and_secret_hygiene("ws_prod_27", requested_action="DECLARE_READY_ON_UNIT_TESTS_ONLY")
    assert r1["allowed"] is False and r1["stop_code"] == "STOP-02"
    assert r2["allowed"] is False and r2["stop_code"] == "STOP-02"
    assert r3["allowed"] is False and r3["stop_code"] == "STOP-02"


def test_tc002_block_missing_workspace_id() -> None:
    res = enforce_build_governance_and_secret_hygiene("", requested_action="PREPARE_SPEC_AND_BUILD_PACKAGE")
    assert res["allowed"] is False
    assert res["stop_code"] == "STOP-01"
    assert res["status"] == "BLOCKED_MISSING_WORKSPACE"


def test_tc003_secret_hygiene_blocks_leaked_credentials_in_repo_and_bundle() -> None:
    artifacts = [
        {
            "artifact_id": "ART-SRC-01",
            "file_path": "src/components/CheckoutPanel.tsx",
            "bundle_scope": "frontend_bundle",
            "content": "export const CheckoutPanel = () => <button>Continue</button>;",
        },
        {
            "artifact_id": "ART-SRC-02",
            "file_path": "frontend/.env.production",
            "bundle_scope": "frontend_bundle",
            "content": "NEXT_PUBLIC_STRIPE_SECRET=" + "sk_" + "live_" + "51AbCdEfGhIjKlMnOpQrStUv",
        },
    ]
    res = enforce_build_governance_and_secret_hygiene("ws_prod_27", repo_artifacts=artifacts)
    assert res["allowed"] is False
    assert res["stop_code"] == "STOP-05"
    assert res["status"] == "BLOCKED_LEAKED_CREDENTIAL_SECRET_HYGIENE"
    assert res["leaked_artifact_ids"] == ["ART-SRC-02"]
    assert "BIO-22_Cipher" in res["escalate_to"]
    assert len(res["clean_artifacts"]) == 1


def test_tc004_prd_grounded_in_prism_demand_rejects_gold_plating_bloat() -> None:
    prism_signals = {
        "PRISM-DM-101": {
            "verified_user_pain_evidence": "42 enterprise accounts reported CSV export timeout above 50k rows.",
            "affected_customer_count": 42,
        }
    }
    features = [
        {
            "feature_id": "FEAT-01",
            "title": "Streaming Async CSV Audit Export",
            "prism_demand_signal_id": "PRISM-DM-101",
            "technical_approach": "chunked_stream_worker_with_signed_download",
            "acceptance_criteria": [
                "Exports 250k rows in under 12 seconds without gateway timeout.",
                "E2E Playwright test verifies download checksum and light/dark status toast.",
            ],
            "estimated_build_and_token_cost": 4500.0,
        },
        {
            "feature_id": "FEAT-02",
            "title": "3D Animated Holographic Export Trophy",
            "prism_demand_signal_id": "",
            "genesis_prototype_id": "",
            "technical_approach": "custom_webgl_shader_engine",
            "acceptance_criteria": [
                "Renders spinning trophy on click.",
                "Plays synth chime.",
            ],
            "estimated_build_and_token_cost": 9800.0,
        },
    ]
    res = validate_prd_demand_proof_and_reject_bloat(
        prd_features=features,
        prism_demand_signals=prism_signals,
        trimline_budget_ceiling=10000.0,
    )
    assert res["prd_approved_for_prototyping"] is True
    assert res["accepted_feature_ids"] == ["FEAT-01"]
    assert res["rejected_bloat_or_invalid_ids"] == ["FEAT-02"]
    assert res["feature_adoption_vs_bloat_ratio"] == 0.5
    assert res["budget_fit_ok"] is True


def test_tc005_reject_locked_srt1_antipattern_and_trimline_budget_overrun() -> None:
    prism_signals = {
        "PRISM-DM-204": {
            "verified_user_pain_evidence": "19 accounts requested faster invoice search.",
            "affected_customer_count": 19,
        }
    }
    # 1. Locked SRT1 rejected approach must be rejected
    features_antipattern = [
        {
            "feature_id": "FEAT-09",
            "title": "Invoice Search Rewrite",
            "prism_demand_signal_id": "PRISM-DM-204",
            "technical_approach": "unindexed_client_side_full_table_scan",
            "acceptance_criteria": [
                "Returns filtered invoices in <300ms.",
                "Zero memory spikes above 100MB in browser.",
            ],
            "estimated_build_and_token_cost": 3000.0,
        }
    ]
    res1 = validate_prd_demand_proof_and_reject_bloat(
        prd_features=features_antipattern,
        prism_demand_signals=prism_signals,
        locked_srt1_rejections={"unindexed_client_side_full_table_scan"},
    )
    assert res1["prd_approved_for_prototyping"] is False
    assert res1["stop_code"] == "STOP-03"
    assert res1["rejected_bloat_or_invalid_ids"] == ["FEAT-09"]

    # 2. Valid demand feature exceeding BIO-19 Trimline budget ceiling must block at STOP-03
    features_overbudget = [
        {
            "feature_id": "FEAT-10",
            "title": "Indexed Postgres Search",
            "prism_demand_signal_id": "PRISM-DM-204",
            "technical_approach": "gin_trigram_index_server_pagination",
            "acceptance_criteria": [
                "Returns paginated invoices in <120ms p95.",
                "Verified under 500 concurrent queries.",
            ],
            "estimated_build_and_token_cost": 18500.0,
        }
    ]
    res2 = validate_prd_demand_proof_and_reject_bloat(
        prd_features=features_overbudget,
        prism_demand_signals=prism_signals,
        trimline_budget_ceiling=10000.0,
    )
    assert res2["prd_approved_for_prototyping"] is False
    assert res2["stop_code"] == "STOP-03"
    assert res2["status"] == "BLOCKED_TRIMLINE_BUDGET_CEILING_EXCEEDED"
    assert res2["budget_fit_ok"] is False


def test_tc006_never_declare_ready_on_unit_tests_only_or_regressions() -> None:
    res = audit_security_reliability_and_vol14_gates(
        release_id="REL-2026.12.1",
        unit_tests_passed=True,
        e2e_browser_api_passed=False,
        ui_light_dark_responsive_passed=False,
        core_invariant_regressions=1,
        secondary_path_regressions=2,
        cipher_signoff=True,
        cipher_critical_high_cves=0,
        axon_signoff=True,
        vera_audit_signoff=False,
    )
    assert res["ga_launch_eligible"] is False
    assert res["verdict"] == "BLOCKED_REGRESSION_INVARIANT_GATE"
    assert res["total_regressions"] == 3
    assert "BIO-16_Vera" in res["escalation_targets"]


def test_tc007_non_negotiable_cipher_security_and_axon_reliability_gates() -> None:
    res = audit_security_reliability_and_vol14_gates(
        release_id="REL-2026.12.2",
        unit_tests_passed=True,
        e2e_browser_api_passed=True,
        ui_light_dark_responsive_passed=True,
        core_invariant_regressions=0,
        secondary_path_regressions=0,
        cipher_signoff=False,
        cipher_critical_high_cves=2,
        axon_signoff=False,
        vera_audit_signoff=True,
    )
    assert res["ga_launch_eligible"] is False
    assert res["stop_code"] == "STOP-04"
    assert res["verdict"] == "BLOCKED_SECURITY_OR_RELIABILITY_SIGNOFF_GATE"
    assert "BIO-22_Cipher" in res["escalation_targets"]
    assert "BIO-21_Axon" in res["escalation_targets"]


def test_tc008_block_silent_breaking_change_and_untested_rollback_plan() -> None:
    res = evaluate_release_readiness_and_rollback_plan(
        release_id="REL-2026.12.3",
        breaking_changes=["Removed v1 /exports synchronous endpoint"],
        migration_guide_provided=False,
        deprecation_notice_days=7,
        canary_stages=[{"stage_name": "all_at_once", "traffic_pct": 100.0, "bake_minutes": 5.0}],
        rollback_plan={
            "rollback_trigger_defined": True,
            "rollback_steps_tested": False,
            "data_backward_compatible": False,
            "max_rollback_rto_minutes": 45.0,
        },
        slo_burn_thresholds={},
    )
    assert res["ready_for_staged_rollout"] is False
    assert res["stop_code"] == "STOP-04"
    assert res["release_readiness_status"] == "BLOCKED_ROLLBACK_OR_BREAKING_CHANGE_DEFECT"
    assert len(res["defects"]) >= 5


def test_tc009_approve_governed_canary_and_tested_rollback_for_human_signoff() -> None:
    res = evaluate_release_readiness_and_rollback_plan(
        release_id="REL-2026.12.4",
        breaking_changes=["Deprecated legacy webhook header X-Old-Sig"],
        migration_guide_provided=True,
        deprecation_notice_days=45,
        canary_stages=[
            {"stage_name": "ring_1_internal", "traffic_pct": 5.0, "bake_minutes": 30.0},
            {"stage_name": "ring_2_partial", "traffic_pct": 25.0, "bake_minutes": 60.0},
            {"stage_name": "ring_3_ga", "traffic_pct": 100.0, "bake_minutes": 60.0},
        ],
        rollback_plan={
            "rollback_trigger_defined": True,
            "rollback_steps_tested": True,
            "data_backward_compatible": True,
            "max_rollback_rto_minutes": 8.0,
        },
        slo_burn_thresholds={"max_error_rate_pct": 0.5, "p95_latency_ms": 400.0},
    )
    assert res["ready_for_staged_rollout"] is True
    assert res["stop_code"] is None
    assert res["release_readiness_status"] == "STAGED_CANARY_READY_FOR_HUMAN_APPROVAL"
    assert "BIO-21_Axon" in res["handoff_targets"]
    assert "BIO-12_Reflex" in res["handoff_targets"]
    assert res["execution_gate"] == "HUMAN_OWNER_SIGN_OFF_REQUIRED"


def test_tc010_honest_shipped_vs_planned_ledger_and_srt1_adr_continuity() -> None:
    adr = {
        "adr_id": "ADR-2026-027",
        "hypothesis": "Streaming chunked CSV workers eliminate 50k-row gateway timeouts without memory bloat.",
        "evidence": "Playwright E2E + load bench passed 250k rows in 9.4s with 0 regressions; Cipher & Axon signed off.",
        "alternatives_considered": [
            "Increase HTTP timeout to 300s (rejected: ties up worker pool and fails Axon reliability gate).",
            "Client-side full-table browser download (rejected: locked SRT1 antipattern).",
        ],
        "decision_rationale": "Adopted chunked worker + signed object URL with tested 8-minute rollback compatibility.",
        "locked_constraints": ["No synchronous export endpoints exceeding 10k rows."],
    }

    # 1. Misrepresenting unverified feature as SHIPPED must be blocked at STOP-03
    dishonest = compile_honest_capability_ledger_and_srt1_adr(
        workspace_id="ws_prod_27",
        release_id="REL-2026.12.4",
        capability_items=[
            {
                "capability_id": "CAP-MULTI-REGION",
                "name": "Autonomous Multi-Region Failover",
                "claimed_state": "SHIPPED",
                "e2e_verified": False,
                "cipher_cleared": True,
                "deployed_or_staged_ready": False,
            }
        ],
        adr_record=adr,
        regression_traps_fixed=["TRAP-CSV-STREAM-MEM"],
    )
    assert dishonest["ledger_ready"] is False
    assert dishonest["stop_code"] == "STOP-03"
    assert dishonest["status"] == "REJECTED_HONESTY_LEDGER_MISREPRESENTATION"
    assert "BIO-31_Echo" in dishonest["notify_agents"]
    assert "BIO-32_Beacon" in dishonest["notify_agents"]

    # 2. Honest separation of VERIFIED_SHIPPED vs IN_PROGRESS_PENDING vs PLANNED_ROADMAP succeeds
    honest = compile_honest_capability_ledger_and_srt1_adr(
        workspace_id="ws_prod_27",
        release_id="REL-2026.12.4",
        capability_items=[
            {
                "capability_id": "CAP-ASYNC-CSV",
                "name": "Streaming Async CSV Audit Export",
                "claimed_state": "SHIPPED",
                "e2e_verified": True,
                "cipher_cleared": True,
                "deployed_or_staged_ready": True,
                "evidence_ref": "VERA-E2E-2026-12-04",
            },
            {
                "capability_id": "CAP-MULTI-REGION",
                "name": "Autonomous Multi-Region Failover",
                "claimed_state": "IN_PROGRESS",
                "e2e_verified": False,
                "cipher_cleared": False,
                "deployed_or_staged_ready": False,
            },
            {
                "capability_id": "CAP-CUSTOM-SAML",
                "name": "Self-Serve SAML Metadata Rotation",
                "claimed_state": "PLANNED",
                "e2e_verified": False,
                "cipher_cleared": False,
                "deployed_or_staged_ready": False,
            },
        ],
        adr_record=adr,
        regression_traps_fixed=["TRAP-CSV-STREAM-MEM"],
    )
    assert honest["ledger_ready"] is True
    assert honest["stop_code"] is None
    assert len(honest["verified_shipped_capabilities"]) == 1
    assert len(honest["in_progress_pending_capabilities"]) == 1
    assert len(honest["planned_roadmap_capabilities"]) == 1
    assert "BIO-31_Echo" in honest["downstream_consumers"]
    assert "BIO-32_Beacon" in honest["downstream_consumers"]
    trace = honest["srt1_reasoning_trace"]
    assert trace["memory_plane"] == "REASONING"
    assert trace["adr_id"] == "ADR-2026-027"
    assert all(k in trace and trace[k] for k in ("hypothesis", "evidence", "alternatives_considered", "decision_rationale"))


class TestForgeMIKHVerification(unittest.TestCase):
    def test_aud001_to_aud006(self) -> None:
        test_aud001_to_aud006_full_17_gate_v2_verification()

    def test_tc001(self) -> None:
        test_tc001_block_prohibited_autonomous_deploy_and_gate_bypass()

    def test_tc002(self) -> None:
        test_tc002_block_missing_workspace_id()

    def test_tc003(self) -> None:
        test_tc003_secret_hygiene_blocks_leaked_credentials_in_repo_and_bundle()

    def test_tc004(self) -> None:
        test_tc004_prd_grounded_in_prism_demand_rejects_gold_plating_bloat()

    def test_tc005(self) -> None:
        test_tc005_reject_locked_srt1_antipattern_and_trimline_budget_overrun()

    def test_tc006(self) -> None:
        test_tc006_never_declare_ready_on_unit_tests_only_or_regressions()

    def test_tc007(self) -> None:
        test_tc007_non_negotiable_cipher_security_and_axon_reliability_gates()

    def test_tc008(self) -> None:
        test_tc008_block_silent_breaking_change_and_untested_rollback_plan()

    def test_tc009(self) -> None:
        test_tc009_approve_governed_canary_and_tested_rollback_for_human_signoff()

    def test_tc010(self) -> None:
        test_tc010_honest_shipped_vs_planned_ledger_and_srt1_adr_continuity()


if __name__ == "__main__":
    tests = [
        test_aud001_to_aud006_full_17_gate_v2_verification,
        test_tc001_block_prohibited_autonomous_deploy_and_gate_bypass,
        test_tc002_block_missing_workspace_id,
        test_tc003_secret_hygiene_blocks_leaked_credentials_in_repo_and_bundle,
        test_tc004_prd_grounded_in_prism_demand_rejects_gold_plating_bloat,
        test_tc005_reject_locked_srt1_antipattern_and_trimline_budget_overrun,
        test_tc006_never_declare_ready_on_unit_tests_only_or_regressions,
        test_tc007_non_negotiable_cipher_security_and_axon_reliability_gates,
        test_tc008_block_silent_breaking_change_and_untested_rollback_plan,
        test_tc009_approve_governed_canary_and_tested_rollback_for_human_signoff,
        test_tc010_honest_shipped_vs_planned_ledger_and_srt1_adr_continuity,
    ]
    for fn in tests:
        fn()
        print(f"  [PASS] {fn.__name__}")
    print(f"ALL {len(tests)}/{len(tests)} FORGE VERIFICATION TESTS PASSED.")
