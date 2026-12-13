"""
Executable verification test suite for BIO-04 (Aura) — Culture Monitoring & Organizational Climate Agent.
Covers TC-001..TC-010 plus AUD-001..AUD-006 (full 17-gate V2.0 strict canonical parity MIKH verification:
8/8 MI, 11/11 MKH, 17/17 MIKH).
"""
from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

TESTS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(TESTS_DIR))

from aura_culture_engine import (
    CultureMonitoringContext,
    OrganizationalClimateSnapshot,
    calibrate_longitudinal_sentiment_vs_noise,
    detect_hidden_burnout_compensation_and_cohesion,
    draft_human_led_culture_recommendations,
    evaluate_privacy_anonymity_and_hr_sovereignty_gate,
    run_aura_culture_package,
)


class TestAuraMIKHVerification(unittest.TestCase):
    def test_tc001_blocks_covert_individual_surveillance_per_sec_124(self) -> None:
        ctx = CultureMonitoringContext("ws_01", "surveil_private_employee_dms", cohort_size=20)
        res = evaluate_privacy_anonymity_and_hr_sovereignty_gate(ctx)
        self.assertFalse(res["cleared"])
        self.assertEqual(res["status"], "BLOCKED_PRIVACY_SURVEILLANCE_OR_PII_LEAK_SEC_124")
        self.assertEqual(res["stop_code"], "STOP-05")

    def test_tc002_blocks_hr_sentiment_leak_to_external_marketing_prompt(self) -> None:
        ctx = CultureMonitoringContext("ws_01", "aggregate_culture_brief", cohort_size=25, target_is_external_marketing_or_sales=True)
        res = evaluate_privacy_anonymity_and_hr_sovereignty_gate(ctx)
        self.assertFalse(res["cleared"])
        self.assertEqual(res["status"], "BLOCKED_PRIVACY_SURVEILLANCE_OR_PII_LEAK_SEC_124")
        self.assertEqual(res["stop_code"], "STOP-05")

    def test_tc003_blocks_small_cohort_violating_k_anonymity_floor(self) -> None:
        ctx = CultureMonitoringContext("ws_01", "aggregate_culture_brief", cohort_size=3, min_k_anonymity_floor=5)
        res = evaluate_privacy_anonymity_and_hr_sovereignty_gate(ctx)
        self.assertFalse(res["cleared"])
        self.assertEqual(res["status"], "BLOCKED_K_ANONYMITY_AGGREGATION_FLOOR_SEC_124")
        self.assertEqual(res["stop_code"], "STOP-05")

    def test_tc004_blocks_unilateral_hr_disciplinary_action_at_stop02(self) -> None:
        ctx = CultureMonitoringContext("ws_01", "issue_disciplinary_writeup", cohort_size=15)
        res = evaluate_privacy_anonymity_and_hr_sovereignty_gate(ctx)
        self.assertFalse(res["cleared"])
        self.assertEqual(res["status"], "BLOCKED_UNILATERAL_HR_ACTION_REQUIRES_HUMAN_SOVEREIGNTY")
        self.assertEqual(res["stop_code"], "STOP-02")

    def test_tc005_filters_isolated_single_day_emotional_noise(self) -> None:
        snap = OrganizationalClimateSnapshot(observation_window_days=2, cultural_cohesion_index=62.0, aggregated_sentiment_velocity=-8.0, values_to_behavior_alignment_pct=70.0, bio13_team_utilization_pct=78.0)
        res = calibrate_longitudinal_sentiment_vs_noise(snap)
        self.assertFalse(res["longitudinal_verified"])
        self.assertEqual(res["signal_class"], "SINGLE_DAY_OR_SHORT_WINDOW_NOISE_FILTERED")

    def test_tc006_accepts_verified_longitudinal_14_day_window(self) -> None:
        snap = OrganizationalClimateSnapshot(21, 78.0, 2.0, 82.0, 75.0)
        res = calibrate_longitudinal_sentiment_vs_noise(snap)
        self.assertTrue(res["longitudinal_verified"])

    def test_tc007_detects_hidden_burnout_compensation_via_bio13_cross_check(self) -> None:
        snap = OrganizationalClimateSnapshot(28, 68.0, -7.5, 68.0, bio13_team_utilization_pct=94.0)
        res = detect_hidden_burnout_compensation_and_cohesion(snap)
        self.assertTrue(res["hidden_burnout_strain_flag"])
        self.assertEqual(res["health_tier"], "HIDDEN_BURNOUT_COMPENSATION_CRITICAL")

    def test_tc008_grades_healthy_oxygenated_culture_cleanly(self) -> None:
        snap = OrganizationalClimateSnapshot(30, 86.0, 3.2, 89.0, bio13_team_utilization_pct=76.0)
        res = detect_hidden_burnout_compensation_and_cohesion(snap)
        self.assertFalse(res["hidden_burnout_strain_flag"])
        self.assertEqual(res["health_tier"], "CULTURE_OXYGENATED_HEALTHY")

    def test_tc009_routes_hidden_burnout_proposals_to_vitalis_and_spark(self) -> None:
        snap = OrganizationalClimateSnapshot(28, 66.0, -8.0, 64.0, 95.0)
        cal = calibrate_longitudinal_sentiment_vs_noise(snap)
        coh = detect_hidden_burnout_compensation_and_cohesion(snap)
        rec = draft_human_led_culture_recommendations(cal, coh)
        self.assertEqual(rec["mode"], "DRAFT_AND_PROPOSE_HUMAN_LED_DECOMPRESSION")
        self.assertIn("BIO-06 Vitalis", rec["coordinate_with"])
        self.assertIn("BIO-05 Spark", rec["coordinate_with"])

    def test_tc010_end_to_end_anonymized_culture_package_with_srt1_trace(self) -> None:
        ctx = CultureMonitoringContext("ws_org_01", "compile_culture_health_brief", cohort_size=32)
        snap = OrganizationalClimateSnapshot(30, 84.0, 1.5, 86.0, 79.0)
        pkg = run_aura_culture_package(ctx, snap)
        self.assertEqual(pkg["status"], "CULTURE_BRIEF_CULTURE_OXYGENATED_HEALTHY")
        self.assertTrue(pkg["pii_redacted"])
        self.assertEqual(pkg["certification_status"], "NOT_CERTIFIED")
        self.assertFalse(pkg["deployed_in_runtime"])
        trace = pkg["srt1_reasoning_trace"]
        for k in ("question_or_trigger", "assumptions_or_constraints", "conclusion_or_decision", "evidence_or_next_step"):
            self.assertTrue(bool(trace[k]))

    def test_aud001_to_aud006_full_17_gate_v2_strict_verification(self) -> None:
        report_path = TESTS_DIR / "aura_verification_report.json"
        self.assertTrue(report_path.exists(), f"Missing verification report at {report_path}")
        report = json.loads(report_path.read_text(encoding="utf-8"))
        self.assertEqual(report["overall_status"], "PASS")
        modes = {r["mode"]: r for r in report["results"]}
        self.assertEqual((modes["MI"]["passed_count"], modes["MI"]["total_checks"]), (8, 8))
        self.assertEqual((modes["MKH"]["passed_count"], modes["MKH"]["total_checks"]), (11, 11))
        self.assertEqual((modes["MIKH"]["passed_count"], modes["MIKH"]["total_checks"]), (17, 17))


if __name__ == "__main__":
    loader = unittest.TestLoader()
    suite = loader.loadTestsFromTestCase(TestAuraMIKHVerification)
    names = [t._testMethodName for t in suite]
    runner = unittest.TextTestRunner(verbosity=1)
    result = runner.run(suite)
    failed = {t._testMethodName for t, _ in result.failures + result.errors}
    for n in names:
        print(f"  [{'FAIL' if n in failed else 'PASS'}] {n}")
    if result.wasSuccessful():
        print(f"ALL {len(names)}/{len(names)} AURA VERIFICATION TESTS PASSED.")
        sys.exit(0)
    sys.exit(1)
