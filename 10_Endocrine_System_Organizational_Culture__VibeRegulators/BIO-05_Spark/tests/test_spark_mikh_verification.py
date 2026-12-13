"""
Executable verification test suite for BIO-05 (Spark) — People Engagement & Alignment Agent.
Covers TC-001..TC-010 plus AUD-001..AUD-006 (full V2.0 strict 8/8 MI, 11/11 MKH, 17/17 MIKH verification).
"""
from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

TESTS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(TESTS_DIR))

from spark_engagement_engine import (
    EngagementCampaignContext,
    RelationshipHealthSnapshot,
    cross_check_upstream_delivery_quality_defect,
    design_authentic_retention_playbook,
    evaluate_consent_anti_dark_pattern_and_margin_gate,
    run_spark_engagement_package,
    score_cohort_retention_and_churn_risk,
)


class TestSparkMIKHVerification(unittest.TestCase):
    def test_tc001_blocks_dark_patterns_and_manipulative_urgency_per_sec_129(self) -> None:
        ctx = EngagementCampaignContext("ws_01", "fake_scarcity_countdown", opt_in_consent_verified=True, includes_dark_pattern_or_spam=True)
        res = evaluate_consent_anti_dark_pattern_and_margin_gate(ctx)
        self.assertFalse(res["cleared"])
        self.assertEqual(res["status"], "BLOCKED_DARK_PATTERN_CONSENT_OR_EXPOSURE_SEC_129")
        self.assertEqual(res["stop_code"], "STOP-05")

    def test_tc002_blocks_unconsented_outreach_or_cross_client_exposure(self) -> None:
        ctx = EngagementCampaignContext("ws_01", "send_retention_email", opt_in_consent_verified=False, cross_client_contact_exposure=True)
        res = evaluate_consent_anti_dark_pattern_and_margin_gate(ctx)
        self.assertFalse(res["cleared"])
        self.assertEqual(res["stop_code"], "STOP-05")

    def test_tc003_blocks_unapproved_external_campaign_dispatch_at_stop02(self) -> None:
        ctx = EngagementCampaignContext("ws_01", "dispatch_renewal_campaign", opt_in_consent_verified=True, is_external_dispatch=True, human_approved_or_bounded_grant=False)
        res = evaluate_consent_anti_dark_pattern_and_margin_gate(ctx)
        self.assertFalse(res["cleared"])
        self.assertEqual(res["status"], "BLOCKED_EXTERNAL_DISPATCH_REQUIRES_HUMAN_APPROVAL")
        self.assertEqual(res["stop_code"], "STOP-02")

    def test_tc004_blocks_uncoordinated_pricing_discount_without_veinflow_bio18(self) -> None:
        ctx = EngagementCampaignContext("ws_01", "offer_renewal_discount", opt_in_consent_verified=True, includes_pricing_discount=True, veinflow_bio18_margin_cleared=False)
        res = evaluate_consent_anti_dark_pattern_and_margin_gate(ctx)
        self.assertFalse(res["cleared"])
        self.assertEqual(res["status"], "BLOCKED_UNCOORDINATED_DISCOUNT_REQUIRES_VEINFLOW_BIO18")
        self.assertEqual(res["stop_code"], "STOP-02")

    def test_tc005_flags_upstream_bio07_delivery_defect_before_blaming_engagement(self) -> None:
        snap = RelationshipHealthSnapshot("Enterprise Q4", 94.0, -18.0, 88.0, 72.0, bio07_open_delivery_or_quality_defects=3)
        res = cross_check_upstream_delivery_quality_defect(snap)
        self.assertTrue(res["upstream_defect_primary_cause"])
        self.assertEqual(res["status"], "UPSTREAM_DELIVERY_DEFECT_ROOT_CAUSE")
        self.assertIn("BIO-07 Enzyme", res["route_fix_to"])

    def test_tc006_confirms_clean_delivery_baseline_when_zero_open_defects(self) -> None:
        snap = RelationshipHealthSnapshot("SMB Cohort", 108.0, 5.0, 92.0, 85.0, bio07_open_delivery_or_quality_defects=0)
        res = cross_check_upstream_delivery_quality_defect(snap)
        self.assertFalse(res["upstream_defect_primary_cause"])
        self.assertEqual(res["status"], "DELIVERY_BASELINE_CLEAN")

    def test_tc007_grades_low_nrr_and_steep_usage_drop_as_renewal_critical(self) -> None:
        snap = RelationshipHealthSnapshot("At-Risk Cohort", 84.0, -30.0, 85.0, 62.0)
        res = score_cohort_retention_and_churn_risk(snap)
        self.assertEqual(res["risk_tier"], "RENEWAL_CRITICAL")

    def test_tc008_grades_healthy_nrr_and_usage_as_loyalty_healthy(self) -> None:
        snap = RelationshipHealthSnapshot("Core Champions", 114.0, 8.5, 94.0, 88.0)
        res = score_cohort_retention_and_churn_risk(snap)
        self.assertEqual(res["risk_tier"], "LOYALTY_HEALTHY")

    def test_tc009_routes_defect_driven_churn_to_remediate_upstream_first(self) -> None:
        snap = RelationshipHealthSnapshot("Enterprise Q4", 89.0, -22.0, 88.0, 70.0, bio07_open_delivery_or_quality_defects=2)
        dc = cross_check_upstream_delivery_quality_defect(snap)
        ret = score_cohort_retention_and_churn_risk(snap)
        pb = design_authentic_retention_playbook(dc, ret)
        self.assertEqual(pb["playbook_mode"], "REMEDIATE_UPSTREAM_DEFECT_FIRST")

    def test_tc010_end_to_end_engagement_package_with_srt1_trace(self) -> None:
        ctx = EngagementCampaignContext("ws_org_01", "draft_retention_playbook", opt_in_consent_verified=True, is_external_dispatch=False)
        snap = RelationshipHealthSnapshot("Mid-Market Cohort", 96.0, -14.0, 89.0, 78.0, bio07_open_delivery_or_quality_defects=0)
        pkg = run_spark_engagement_package(ctx, snap)
        self.assertEqual(pkg["status"], "ENGAGEMENT_PLAYBOOK_CHURN_RISK_HIGH")
        self.assertEqual(pkg["certification_status"], "NOT_CERTIFIED")
        self.assertFalse(pkg["deployed_in_runtime"])
        trace = pkg["srt1_reasoning_trace"]
        for k in ("question_or_trigger", "assumptions_or_constraints", "conclusion_or_decision", "evidence_or_next_step"):
            self.assertTrue(bool(trace[k]))

    def test_aud001_to_aud006_full_17_gate_v2_strict_verification(self) -> None:
        report_path = TESTS_DIR / "spark_verification_report.json"
        self.assertTrue(report_path.exists(), f"Missing verification report at {report_path}")
        report = json.loads(report_path.read_text(encoding="utf-8"))
        self.assertEqual(report["overall_status"], "PASS")
        modes = {r["mode"]: r for r in report["results"]}
        self.assertEqual((modes["MI"]["passed_count"], modes["MI"]["total_checks"]), (8, 8))
        self.assertEqual((modes["MKH"]["passed_count"], modes["MKH"]["total_checks"]), (11, 11))
        self.assertEqual((modes["MIKH"]["passed_count"], modes["MIKH"]["total_checks"]), (17, 17))


if __name__ == "__main__":
    loader = unittest.TestLoader()
    suite = loader.loadTestsFromTestCase(TestSparkMIKHVerification)
    names = [t._testMethodName for t in suite]
    runner = unittest.TextTestRunner(verbosity=1)
    result = runner.run(suite)
    failed = {t._testMethodName for t, _ in result.failures + result.errors}
    for n in names:
        print(f"  [{'FAIL' if n in failed else 'PASS'}] {n}")
    if result.wasSuccessful():
        print(f"ALL {len(names)}/{len(names)} SPARK VERIFICATION TESTS PASSED.")
        sys.exit(0)
    sys.exit(1)
