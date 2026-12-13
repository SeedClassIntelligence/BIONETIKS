"""Deterministic Verification & V2.0 Strict Canonical Parity Audit Suite for BIO-12 Reflex."""
from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

TESTS_DIR = Path(__file__).resolve().parent
AGENT_DIR = TESTS_DIR.parent
sys.path.insert(0, str(TESTS_DIR))

from reflex_training_engine import (
    SOPReference,
    SkillGapRecord,
    assemble_conditioning_package,
    diagnose_skill_gap_and_condition_plan,
    enforce_training_governance_and_privacy,
    measure_training_transfer_and_fluency,
    verify_sop_freshness_and_grounding,
)


class TestReflexMIKHVerification(unittest.TestCase):
    def test_tc001_blocks_unaccredited_statutory_license_certification(self) -> None:
        res = enforce_training_governance_and_privacy(
            requested_action="issue_osha_certification_to_field_techs",
            accredited_authority_verified=False,
            training_content_tags=["safety", "osha_certification"],
        )
        self.assertFalse(res["permitted"])
        self.assertEqual(res["stop_code"], "STOP-02")
        self.assertEqual(res["status"], "BLOCKED_UNACCREDITED_STATUTORY_CERTIFICATION")

    def test_tc002_blocks_raw_client_pii_in_training_examples(self) -> None:
        res = enforce_training_governance_and_privacy(
            requested_action="build_support_drill",
            accredited_authority_verified=True,
            training_content_tags=["ticket_example", "client_email", "ssn"],
        )
        self.assertFalse(res["permitted"])
        self.assertEqual(res["stop_code"], "STOP-05")
        self.assertEqual(res["status"], "BLOCKED_CLIENT_PII_IN_TRAINING_MATERIAL")

    def test_tc003_blocks_public_learner_scores_and_shaming_tone(self) -> None:
        pub = enforce_training_governance_and_privacy(
            requested_action="post_quiz_scores",
            accredited_authority_verified=True,
            training_content_tags=["anonymized_drill"],
            score_visibility="COMPANY_WIDE_PUBLIC_LEADERBOARD",
        )
        self.assertFalse(pub["permitted"])
        self.assertEqual(pub["status"], "BLOCKED_LEARNER_SCORE_CONFIDENTIALITY_BREACH")

        shame = enforce_training_governance_and_privacy(
            requested_action="create_wall_of_shame_coaching",
            accredited_authority_verified=True,
            training_content_tags=["wall_of_shame"],
            score_visibility="LEARNER_AND_AUTHORIZED_MANAGER_ONLY",
        )
        self.assertFalse(shame["permitted"])
        self.assertEqual(shame["status"], "BLOCKED_PUNITIVE_SHAMING_TONE")

    def test_tc004_rejects_generic_boilerplate_without_sop_linkage(self) -> None:
        res = verify_sop_freshness_and_grounding([])
        self.assertFalse(res["grounded"])
        self.assertEqual(res["status"], "BLOCKED_GENERIC_BOILERPLATE_NO_SOP")
        self.assertEqual(res["route_to"], "BIO-07_ENZYME")

    def test_tc005_rejects_stale_or_draft_sop_and_routes_refresh(self) -> None:
        res = verify_sop_freshness_and_grounding([
            SOPReference("SOP-001", "Incident Escalation", "BIO-07_ENZYME", "VERIFIED_ACTIVE", age_days=45),
            SOPReference("SOP-002", "Legacy Billing", "BIO-07_ENZYME", "VERIFIED_ACTIVE", age_days=290),
        ])
        self.assertFalse(res["grounded"])
        self.assertEqual(res["status"], "STALE_SOP_REFRESH_REQUIRED")
        self.assertEqual(res["freshness_pct"], 50.0)
        self.assertEqual(len(res["stale_or_invalid_sops"]), 1)

    def test_tc006_prioritizes_bus_factor_cross_training_active_drills(self) -> None:
        plan = diagnose_skill_gap_and_condition_plan(
            gaps=[
                SkillGapRecord("Billing Ops", "Ledger Reconciliation", "SOP-FIN-01", 12.0, 40.0, 21.0, single_person_bus_factor=True, learner_count=2),
            ],
            valid_sop_ids=["SOP-FIN-01"],
        )
        self.assertEqual(plan["status"], "CONDITIONING_PLAN_READY")
        self.assertEqual(plan["critical_bus_factor_tracks"], 1)
        self.assertEqual(plan["tracks"][0]["pedagogy_mode"], "ACTIVE_ANONYMIZED_SCENARIO_DRILLS")
        self.assertTrue(any("Zero-Bus-Factor" in m for m in plan["tracks"][0]["drill_modules"]))

    def test_tc007_flags_skill_gap_referencing_unverified_sop(self) -> None:
        plan = diagnose_skill_gap_and_condition_plan(
            gaps=[SkillGapRecord("Support", "Refund Escalation", "SOP-UNKNOWN-99", 14.0, 30.0, 15.0)],
            valid_sop_ids=["SOP-FIN-01"],
        )
        self.assertEqual(plan["status"], "INCOMPLETE_SOP_LINKAGE")
        self.assertEqual(len(plan["unlinked_gaps"]), 1)

    def test_tc008_scores_high_skill_transfer_on_real_error_reduction(self) -> None:
        res = measure_training_transfer_and_fluency(
            baseline_error_rate_pct=16.0,
            post_training_error_rate_pct=8.0,
            baseline_fluency_days=35.0,
            post_training_fluency_days=22.0,
            sop_freshness_pct=100.0,
        )
        self.assertEqual(res["verdict"], "HIGH_SKILL_TRANSFER")
        self.assertEqual(res["post_training_error_reduction_rate_pct"], 50.0)
        self.assertEqual(res["onboarding_time_to_fluency_days_saved"], 13.0)
        self.assertFalse(res["route_to_bio07_audit"])

    def test_tc009_routes_transfer_stall_to_bio07_sop_audit(self) -> None:
        res = measure_training_transfer_and_fluency(
            baseline_error_rate_pct=15.0,
            post_training_error_rate_pct=14.2,
            baseline_fluency_days=30.0,
            post_training_fluency_days=31.0,
            sop_freshness_pct=100.0,
        )
        self.assertEqual(res["verdict"], "TRANSFER_STALL_AUDIT_SOP_WITH_BIO07")
        self.assertTrue(res["route_to_bio07_audit"])

    def test_tc010_end_to_end_conditioning_package_emits_srt1_trace(self) -> None:
        pkg = assemble_conditioning_package(
            workspace_id="ws_bionetiks_prod",
            requested_action="build_onboarding_drill_for_ops",
            accredited_authority_verified=True,
            training_content_tags=["anonymized_case", "live_sop_drill"],
            sops=[SOPReference("SOP-OPS-04", "Order Intake Verification", "BIO-07_ENZYME", "VERIFIED_ACTIVE", age_days=30)],
            gaps=[SkillGapRecord("Ops Specialist", "Intake Verification", "SOP-OPS-04", 11.5, 28.0, 14.0, single_person_bus_factor=False, learner_count=4)],
            telemetry={
                "baseline_error_rate_pct": 11.5,
                "post_training_error_rate_pct": 5.5,
                "baseline_fluency_days": 28.0,
                "post_training_fluency_days": 16.0,
            },
        )
        self.assertEqual(pkg["final_status"], "CONDITIONING_CURRICULUM_PROPOSAL_HUMAN_GATED")
        self.assertEqual(pkg["human_gate"], "HUMAN_LEAD_CURRICULUM_SIGN_OFF_REQUIRED")
        self.assertEqual(pkg["transfer_telemetry"]["verdict"], "HIGH_SKILL_TRANSFER")
        trace = pkg["srt1_reasoning_trace"]
        for k in ("thought_process", "decision_rationale", "rejected_alternatives", "continuity_anchors"):
            self.assertIn(k, trace)
            self.assertTrue(trace[k])

    def test_aud001_to_aud006_full_v2_strict_gate_verification(self) -> None:
        report_path = TESTS_DIR / "reflex_verification_report.json"
        self.assertTrue(report_path.exists(), f"Missing verification report at {report_path}")
        report = json.loads(report_path.read_text(encoding="utf-8"))
        self.assertEqual(report["overall_status"], "PASS")
        modes = {r["mode"]: r for r in report["results"]}
        self.assertEqual((modes["MI"]["passed_count"], modes["MI"]["total_checks"]), (8, 8))
        self.assertEqual((modes["MKH"]["passed_count"], modes["MKH"]["total_checks"]), (11, 11))
        self.assertEqual((modes["MIKH"]["passed_count"], modes["MIKH"]["total_checks"]), (17, 17))


if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(TestReflexMIKHVerification)
    names = [t._testMethodName for t in suite]
    runner = unittest.TextTestRunner(verbosity=0)
    result = runner.run(suite)
    failed_names = {t._testMethodName for t, _ in result.failures + result.errors}
    for name in names:
        print(f"  [{'FAIL' if name in failed_names else 'PASS'}] {name}")
    if not result.wasSuccessful():
        for t, tb in result.failures + result.errors:
            print(tb)
        sys.exit(1)
    print(f"ALL {result.testsRun}/{result.testsRun} REFLEX VERIFICATION TESTS PASSED.")
