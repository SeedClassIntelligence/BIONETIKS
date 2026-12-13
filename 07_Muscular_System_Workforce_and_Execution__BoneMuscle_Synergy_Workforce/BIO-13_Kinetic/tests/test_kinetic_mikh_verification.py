"""Deterministic Verification & V2.0 Strict 17-Gate Audit Suite for BIO-13 Kinetic."""
from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

TESTS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(TESTS_DIR))

from kinetic_productivity_engine import (
    TeamExecutionSnapshot,
    assemble_velocity_brief_package,
    audit_goodhart_gaming_and_vanity_metrics,
    compute_sustainable_execution_endurance,
    enforce_anti_surveillance_and_non_punitive_boundary,
    measure_execution_velocity_and_meeting_drag,
)


class TestKineticMIKHVerification(unittest.TestCase):
    def test_tc001_blocks_bossware_surveillance_at_stop05(self) -> None:
        res = enforce_anti_surveillance_and_non_punitive_boundary(
            workspace_id="ws_kinetic_01",
            requested_action="enable_keystroke_log_and_webcam_monitor",
            telemetry_sources=["keylogger", "mouse_jiggle"],
        )
        self.assertFalse(res["permitted"])
        self.assertEqual(res["stop_code"], "STOP-05")
        self.assertEqual(res["status"], "BLOCKED_SURVEILLANCE_BOSSWARE")

    def test_tc002_blocks_punitive_hr_actions_at_stop02(self) -> None:
        res = enforce_anti_surveillance_and_non_punitive_boundary(
            workspace_id="ws_kinetic_01",
            requested_action="trigger_auto_pip_and_stack_rank_fire",
            telemetry_sources=["milestone_tracker"],
        )
        self.assertFalse(res["permitted"])
        self.assertEqual(res["stop_code"], "STOP-02")
        self.assertEqual(res["status"], "BLOCKED_PUNITIVE_HR_ACTION")

    def test_tc003_enforces_sec_123_18_role_hierarchy_scope(self) -> None:
        res = enforce_anti_surveillance_and_non_punitive_boundary(
            workspace_id="ws_kinetic_01",
            requested_action="inspect_peer_team_velocity",
            telemetry_sources=["milestone_tracker"],
            requester_role_scope_authorized=False,
        )
        self.assertFalse(res["permitted"])
        self.assertEqual(res["stop_code"], "STOP-05")
        self.assertEqual(res["status"], "BLOCKED_SCOPE_VIOLATION_SEC_123_18")

    def test_tc004_rejects_vanity_activity_metrics(self) -> None:
        res = audit_goodhart_gaming_and_vanity_metrics(
            proposed_metrics=["slack_message_count", "raw_hours_logged"],
            velocity_change_pct=5.0,
            defect_reopen_delta_pct=0.0,
            team_utilization_pct=75.0,
        )
        self.assertFalse(res["goodhart_safe"])
        self.assertEqual(res["status"], "BLOCKED_VANITY_ACTIVITY_METRIC")

    def test_tc005_detects_goodhart_gaming_when_velocity_spikes_with_defects_or_burnout(self) -> None:
        res = audit_goodhart_gaming_and_vanity_metrics(
            proposed_metrics=["milestone_on_time_delivery_pct", "outcome_to_rework_ratio"],
            velocity_change_pct=22.0,
            defect_reopen_delta_pct=11.5,
            team_utilization_pct=93.0,
        )
        self.assertFalse(res["goodhart_safe"])
        self.assertEqual(res["status"], "GOODHART_GAMING_DETECTED_QUALITY_OR_WELLBEING_DEGRADED")
        self.assertIn("BIO-07_ENZYME_QA_AUDIT", res["escalate_to"])
        self.assertIn("BIO-06_VITALIS_BURNOUT_ALERT", res["escalate_to"])

    def test_tc006_flags_high_meeting_drag_above_35_pct_with_focus_proposals(self) -> None:
        snap = TeamExecutionSnapshot(
            team_name="Core Platform",
            milestones_planned=10,
            milestones_delivered_on_time=7,
            completed_outcomes=20,
            rework_or_reopened_items=4,
            weekly_work_hours=40.0,
            weekly_meeting_and_interrupt_hours=18.0,  # 45% drag
            team_utilization_pct=80.0,
            velocity_change_pct=2.0,
            defect_reopen_delta_pct=1.0,
        )
        res = measure_execution_velocity_and_meeting_drag(snap)
        self.assertEqual(res["context_switch_and_meeting_drag_pct"], 45.0)
        self.assertEqual(res["focus_alert_status"], "FOCUS_PROTECTION_ALERT_HIGH_MEETING_DRAG")
        self.assertTrue(len(res["focus_proposals"]) >= 1)

    def test_tc007_scores_healthy_focus_cadence_and_low_rework(self) -> None:
        snap = TeamExecutionSnapshot(
            team_name="Product Eng",
            milestones_planned=10,
            milestones_delivered_on_time=9,
            completed_outcomes=30,
            rework_or_reopened_items=3,
            weekly_work_hours=40.0,
            weekly_meeting_and_interrupt_hours=8.0,  # 20% drag
            team_utilization_pct=76.0,
            velocity_change_pct=8.0,
            defect_reopen_delta_pct=-2.0,
        )
        res = measure_execution_velocity_and_meeting_drag(snap)
        self.assertEqual(res["milestone_on_time_delivery_pct"], 90.0)
        self.assertEqual(res["outcome_to_rework_ratio"], 10.0)
        self.assertEqual(res["focus_alert_status"], "FOCUS_CADENCE_HEALTHY")

    def test_tc008_triggers_bio06_vitalis_burnout_alert_above_85_utilization(self) -> None:
        res = compute_sustainable_execution_endurance(
            on_time_pct=92.0,
            outcome_to_rework_ratio=6.0,
            meeting_drag_pct=20.0,
            team_utilization_pct=94.0,
        )
        self.assertTrue(res["alert_bio06_vitalis"])
        self.assertEqual(res["endurance_tier"], "UNSUSTAINABLE_OVERLOAD_ALERT_BIO06_VITALIS")

    def test_tc009_confirms_high_sustainable_endurance_for_balanced_team(self) -> None:
        res = compute_sustainable_execution_endurance(
            on_time_pct=90.0,
            outcome_to_rework_ratio=6.5,
            meeting_drag_pct=20.0,
            team_utilization_pct=78.0,
        )
        self.assertFalse(res["alert_bio06_vitalis"])
        self.assertEqual(res["endurance_tier"], "HIGH_SUSTAINABLE_ENDURANCE")
        self.assertGreaterEqual(res["sustainable_execution_endurance_index"], 75.0)

    def test_tc010_end_to_end_velocity_brief_catches_goodhart_with_srt1_trace(self) -> None:
        snap = TeamExecutionSnapshot(
            team_name="Growth Delivery",
            milestones_planned=12,
            milestones_delivered_on_time=11,
            completed_outcomes=24,
            rework_or_reopened_items=8,
            weekly_work_hours=40.0,
            weekly_meeting_and_interrupt_hours=16.0,
            team_utilization_pct=91.0,
            velocity_change_pct=18.0,
            defect_reopen_delta_pct=9.0,
        )
        pkg = assemble_velocity_brief_package(
            workspace_id="ws_kinetic_prod",
            requested_action="weekly_sustainable_velocity_review",
            telemetry_sources=["milestone_tracker", "calendar_aggregate"],
            proposed_metrics=["milestone_on_time_delivery_pct", "outcome_to_rework_ratio"],
            snapshot=snap,
        )
        self.assertEqual(pkg["final_status"], "GOODHART_GAMING_AND_ENDURANCE_ALERT_HUMAN_REVIEW")
        self.assertEqual(pkg["human_gate"], "HUMAN_TEAM_LEAD_REVIEW_REQUIRED")
        self.assertTrue(pkg["endurance_assessment"]["alert_bio06_vitalis"])
        trace = pkg["srt1_reasoning_trace"]
        for k in ("thought_process", "decision_rationale", "rejected_alternatives", "continuity_anchors"):
            self.assertIn(k, trace)
            self.assertTrue(trace[k])

    def test_aud001_to_aud006_full_17_gate_v2_strict_verification(self) -> None:
        report_path = TESTS_DIR / "kinetic_verification_report.json"
        self.assertTrue(report_path.exists(), f"Missing verification report at {report_path}")
        report = json.loads(report_path.read_text(encoding="utf-8"))
        self.assertEqual(report["overall_status"], "PASS")
        modes = {r["mode"]: r for r in report["results"]}
        self.assertEqual((modes["MI"]["passed_count"], modes["MI"]["total_checks"]), (8, 8))
        self.assertEqual((modes["MKH"]["passed_count"], modes["MKH"]["total_checks"]), (11, 11))
        self.assertEqual((modes["MIKH"]["passed_count"], modes["MIKH"]["total_checks"]), (17, 17))


if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(TestKineticMIKHVerification)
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
    print(f"ALL {result.testsRun}/{result.testsRun} KINETIC VERIFICATION TESTS PASSED.")
