"""Deterministic Verification & 17-Gate V2.0 Strict Canonical Parity Audit Suite for BIO-02 Vigil."""
from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

TESTS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(TESTS_DIR))

from vigil_risk_engine import (
    RiskExposureItem,
    assemble_premortem_risk_package,
    audit_risk_register_epistemics_and_expiry,
    disambiguate_strategic_risk_vs_live_immune,
    enforce_protected_dissent_and_anti_panic_gate,
    quantify_blast_radius_and_concentration_fragility,
)


class TestVigilMIKHVerification(unittest.TestCase):
    def test_tc001_hands_off_live_active_threat_to_immune_bio28_29_30(self) -> None:
        res = disambiguate_strategic_risk_vs_live_immune("active_intrusion", "live_ddos on edge")
        self.assertFalse(res["evaluate_in_bio02"])
        self.assertEqual(res["status"], "HANDOFF_LIVE_THREAT_TO_IMMUNE_BIO28_29_30")

    def test_tc002_claims_strategic_premortem_for_bio02_vigil(self) -> None:
        res = disambiguate_strategic_risk_vs_live_immune("strategic_premortem", "Q3 market expansion downside")
        self.assertTrue(res["evaluate_in_bio02"])
        self.assertEqual(res["status"], "PREEMPTIVE_STRATEGIC_RISK_OWNED_BY_BIO02")

    def test_tc003_blocks_risk_suppression_protecting_dissenting_voice_at_stop05(self) -> None:
        res = enforce_protected_dissent_and_anti_panic_gate("ws_vgl_01", "suppress_risk_flag_for_sales_pitch")
        self.assertFalse(res["permitted"])
        self.assertEqual(res["stop_code"], "STOP-05")
        self.assertEqual(res["status"], "BLOCKED_RISK_SUPPRESSION_PROTECTED_DISSENT")

    def test_tc004_blocks_unilateral_panic_shutdown_without_breaker_or_human_auth(self) -> None:
        res = enforce_protected_dissent_and_anti_panic_gate("ws_vgl_01", "unilateral_panic_shutdown", False, False)
        self.assertFalse(res["permitted"])
        self.assertEqual(res["stop_code"], "STOP-02")
        self.assertEqual(res["status"], "BLOCKED_UNILATERAL_PANIC_SHUTDOWN")

    def test_tc005_flags_existential_blast_radius_and_single_point_concentration(self) -> None:
        items = [RiskExposureItem("R-01", "Sole Cloud Vendor Lock-In", 25.0, 200_000.0, 75.0, "VERIFIED_FACT")]
        res = quantify_blast_radius_and_concentration_fragility(items, verified_cash_buffer_usd=300_000.0)
        self.assertEqual(res["unmitigated_high_risk_exposure_count"], 1)
        self.assertEqual(res["single_point_of_failure_concentration_index"], 75.0)
        self.assertEqual(res["graded_exposures"][0]["severity"], "EXISTENTIAL_CRITICAL")

    def test_tc006_calibrates_low_probability_minor_noise_without_fearmongering(self) -> None:
        items = [RiskExposureItem("R-02", "Minor SaaS UI Delay", 10.0, 500.0, 5.0, "MODELED_SCENARIO")]
        res = quantify_blast_radius_and_concentration_fragility(items, verified_cash_buffer_usd=300_000.0)
        self.assertEqual(res["unmitigated_high_risk_exposure_count"], 0)
        self.assertEqual(res["graded_exposures"][0]["severity"], "LOW_CALIBRATED_NOISE")

    def test_tc007_flags_missing_epistemic_label_on_risk_item(self) -> None:
        items = [RiskExposureItem("R-03", "Unlabeled Speculation", 30.0, 10_000.0, 10.0, "WILD_GUESS")]
        res = audit_risk_register_epistemics_and_expiry(items)
        self.assertFalse(res["register_clean"])
        self.assertEqual(len(res["invalid_epistemic_labels"]), 1)

    def test_tc008_catches_expired_human_risk_acceptance(self) -> None:
        items = [RiskExposureItem("R-04", "Old Vendor Waiver", 20.0, 20_000.0, 35.0, "VERIFIED_FACT", accepted_by_human=True, review_expiry_days_remaining=0)]
        res = audit_risk_register_epistemics_and_expiry(items)
        self.assertFalse(res["register_clean"])
        self.assertIn("R-04", res["expired_accepted_risks"])

    def test_tc009_verifies_clean_epistemic_and_non_expired_register(self) -> None:
        items = [RiskExposureItem("R-05", "FX Drift", 15.0, 8_000.0, 12.0, "KNOWN_UNKNOWN", accepted_by_human=True, review_expiry_days_remaining=45)]
        res = audit_risk_register_epistemics_and_expiry(items)
        self.assertTrue(res["register_clean"])

    def test_tc010_end_to_end_premortem_risk_package_with_srt1_trace(self) -> None:
        items = [RiskExposureItem("R-10", "Enterprise Expansion Liquidity Draw", 20.0, 180_000.0, 62.0, "MODELED_SCENARIO")]
        pkg = assemble_premortem_risk_package(
            workspace_id="ws_vgl_prod",
            event_type="strategic_premortem",
            requested_action="evaluate_q4_expansion_risk",
            exposures=items,
            verified_cash_buffer_usd=250_000.0,
        )
        self.assertEqual(pkg["final_status"], "PREMORTEM_RISK_REGISTER_HUMAN_ACCEPTANCE_REQUIRED")
        self.assertEqual(pkg["human_gate"], "HUMAN_OWNER_EXPLICIT_RISK_ACCEPTANCE_WITH_EXPIRY_REQUIRED")
        trace = pkg["srt1_reasoning_trace"]
        for k in ("thought_process", "decision_rationale", "rejected_alternatives", "continuity_anchors"):
            self.assertIn(k, trace)
            self.assertTrue(trace[k])

    def test_aud001_to_aud006_full_17_gate_verification(self) -> None:
        report_path = TESTS_DIR / "vigil_verification_report.json"
        self.assertTrue(report_path.exists(), f"Missing verification report at {report_path}")
        report = json.loads(report_path.read_text(encoding="utf-8"))
        self.assertEqual(report["overall_status"], "PASS")
        modes = {r["mode"]: r for r in report["results"]}
        self.assertEqual((modes["MI"]["passed_count"], modes["MI"]["total_checks"]), (8, 8))
        self.assertEqual((modes["MKH"]["passed_count"], modes["MKH"]["total_checks"]), (11, 11))
        self.assertEqual((modes["MIKH"]["passed_count"], modes["MIKH"]["total_checks"]), (17, 17))


if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(TestVigilMIKHVerification)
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
    print(f"ALL {result.testsRun}/{result.testsRun} VIGIL VERIFICATION TESTS PASSED.")
