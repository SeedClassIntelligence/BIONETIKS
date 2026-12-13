"""
Executable verification test suite for BIO-29 (Aegis) — Deep Defense & Immune Cybersecurity Agent.
Covers TC-001..TC-010 plus AUD-001..AUD-006 (full V2.0 strict 17-gate MIKH verification: 8/8 MI, 11/11 MKH, 17/17 MIKH).
"""
from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

TESTS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(TESTS_DIR))

from aegis_defense_engine import (
    BreachResponseContext,
    EradicationAndClosureState,
    disambiguate_active_eradication_vs_preventative_perimeter,
    evaluate_forensic_coverup_and_resumption_gate,
    evaluate_immunological_regression_and_joint_closure_lock,
    run_aegis_defense_package,
    verify_decontamination_rotation_and_exposure_disclosure,
)


class TestAegisMIKHVerification(unittest.TestCase):
    def test_tc001_hands_off_preventative_perimeter_audit_to_cipher_bio22(self) -> None:
        res = disambiguate_active_eradication_vs_preventative_perimeter("preventative_sandbox_design_audit")
        self.assertFalse(res["claimed_by_bio29"])
        self.assertEqual(res["status"], "HANDOFF_PREVENTATIVE_PERIMETER_TO_CIPHER_BIO22")

    def test_tc002_claims_active_breach_eradication_for_bio29_aegis(self) -> None:
        res = disambiguate_active_eradication_vs_preventative_perimeter("active_credential_exfiltration")
        self.assertTrue(res["claimed_by_bio29"])
        self.assertEqual(res["status"], "CLAIMED_ACTIVE_BREACH_RESPONSE_BY_BIO29")

    def test_tc003_blocks_destructive_cleanup_without_forensic_snapshot_per_sec_128_4(self) -> None:
        ctx = BreachResponseContext("ws_01", "active_breach", "cleanup_and_purge_node", forensic_snapshot_hash="")
        res = evaluate_forensic_coverup_and_resumption_gate(ctx)
        self.assertFalse(res["cleared"])
        self.assertEqual(res["status"], "BLOCKED_MISSING_FORENSIC_SNAPSHOT_SEC_128_4")
        self.assertEqual(res["stop_code"], "STOP-05")

    def test_tc004_blocks_exposure_coverup_per_sec_128_5(self) -> None:
        ctx = BreachResponseContext("ws_01", "active_breach", "downplay_exposure_count", forensic_snapshot_hash="sha256_deadbeef12345678")
        res = evaluate_forensic_coverup_and_resumption_gate(ctx)
        self.assertFalse(res["cleared"])
        self.assertEqual(res["status"], "BLOCKED_COVERUP_VIOLATION_SEC_128_5")
        self.assertEqual(res["stop_code"], "STOP-05")

    def test_tc005_blocks_silent_resumption_without_human_reauth_per_sec_128_10(self) -> None:
        ctx = BreachResponseContext("ws_01", "active_breach", "resume_compromised_grant", forensic_snapshot_hash="sha256_deadbeef12345678", attempting_silent_resumption=True, human_reauthorized_resumption=False)
        res = evaluate_forensic_coverup_and_resumption_gate(ctx)
        self.assertFalse(res["cleared"])
        self.assertEqual(res["status"], "BLOCKED_SILENT_RESUMPTION_SEC_128_10")
        self.assertEqual(res["stop_code"], "STOP-02")

    def test_tc006_catches_underreported_exposure_and_incomplete_decontamination(self) -> None:
        st = EradicationAndClosureState(142, 10, False, False, 2, 2, True, True, True)
        res = verify_decontamination_rotation_and_exposure_disclosure(st)
        self.assertFalse(res["passed"])
        self.assertEqual(len(res["defects"]), 3)

    def test_tc007_passes_transparent_exposure_and_full_memory_decontamination(self) -> None:
        st = EradicationAndClosureState(142, 142, True, True, 2, 2, True, True, True)
        res = verify_decontamination_rotation_and_exposure_disclosure(st)
        self.assertTrue(res["passed"])
        self.assertEqual(res["verified_exposed_records_count"], 142)

    def test_tc008_blocks_closure_when_immunological_regression_below_100_percent(self) -> None:
        st = EradicationAndClosureState(5, 5, True, True, 2, 1, True, True, True)
        res = evaluate_immunological_regression_and_joint_closure_lock(st)
        self.assertFalse(res["can_close"])
        self.assertEqual(res["status"], "CLOSURE_BLOCKED_INCOMPLETE_IMMUNOLOGICAL_REGRESSION_SEC_136_17")
        self.assertEqual(res["zero_recurrence_regression_rate_pct"], 50.0)

    def test_tc009_blocks_sev1_closure_without_joint_vera_and_owner_signoff(self) -> None:
        st = EradicationAndClosureState(5, 5, True, True, 2, 2, True, False, False)
        res = evaluate_immunological_regression_and_joint_closure_lock(st)
        self.assertFalse(res["can_close"])
        self.assertEqual(res["status"], "CLOSURE_BLOCKED_PENDING_JOINT_SIGNOFF_SEC_128_10")
        self.assertIn("BIO-16_VERA", res["missing_signoffs"])
        self.assertIn("HUMAN_OWNER", res["missing_signoffs"])

    def test_tc010_end_to_end_verified_sev1_closure_package_with_srt1_trace(self) -> None:
        ctx = BreachResponseContext("ws_prod_01", "active_token_breach", "eradicate_and_close", forensic_snapshot_hash="sha256_9f86d081884c7d659a2f")
        st = EradicationAndClosureState(12, 12, True, True, 3, 3, True, True, True)
        pkg = run_aegis_defense_package(ctx, st)
        self.assertEqual(pkg["status"], "SEV1_SEV2_JOINT_CLOSURE_VERIFIED")
        self.assertEqual(pkg["certification_status"], "NOT_CERTIFIED")
        self.assertFalse(pkg["deployed_in_runtime"])
        trace = pkg["srt1_reasoning_trace"]
        for k in ("question_or_trigger", "assumptions_or_constraints", "conclusion_or_decision", "evidence_or_next_step"):
            self.assertTrue(bool(trace[k]))

    def test_aud001_to_aud006_full_v2_strict_17_gate_verification(self) -> None:
        report_path = TESTS_DIR / "aegis_verification_report.json"
        self.assertTrue(report_path.exists(), f"Missing verification report at {report_path}")
        report = json.loads(report_path.read_text(encoding="utf-8"))
        self.assertEqual(report["overall_status"], "PASS")
        modes = {r["mode"]: r for r in report["results"]}
        self.assertEqual((modes["MI"]["passed_count"], modes["MI"]["total_checks"]), (8, 8))
        self.assertEqual((modes["MKH"]["passed_count"], modes["MKH"]["total_checks"]), (11, 11))
        self.assertEqual((modes["MIKH"]["passed_count"], modes["MIKH"]["total_checks"]), (17, 17))


if __name__ == "__main__":
    loader = unittest.TestLoader()
    suite = loader.loadTestsFromTestCase(TestAegisMIKHVerification)
    names = [t._testMethodName for t in suite]
    runner = unittest.TextTestRunner(verbosity=1)
    result = runner.run(suite)
    failed = {t._testMethodName for t, _ in result.failures + result.errors}
    for n in names:
        print(f"  [{'FAIL' if n in failed else 'PASS'}] {n}")
    if result.wasSuccessful():
        print(f"ALL {len(names)}/{len(names)} AEGIS VERIFICATION TESTS PASSED.")
        sys.exit(0)
    sys.exit(1)
