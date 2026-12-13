"""
Executable verification test suite for BIO-22 (Cipher) — Network Perimeter & Signal Cybersecurity Agent.
Covers TC-001..TC-010 plus AUD-001..AUD-006 (full V2.0 17-gate strict canonical MIKH verification:
8/8 MI, 11/11 MKH, 17/17 MIKH).
"""
from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

TESTS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(TESTS_DIR))

from cipher_perimeter_engine import (
    PerimeterContext,
    PerimeterPosture,
    audit_structural_perimeter_controls,
    disambiguate_perimeter_vs_active_breach,
    evaluate_staging_and_fail_closed_gate,
    issue_cipher_release_gate_ruling,
    run_cipher_perimeter_package,
)


class TestCipherMIKHVerification(unittest.TestCase):
    def test_tc001_hands_off_live_active_breach_to_aegis_bio29(self) -> None:
        res = disambiguate_perimeter_vs_active_breach("active_intrusion")
        self.assertFalse(res["claimed_by_bio22"])
        self.assertEqual(res["status"], "HANDOFF_ACTIVE_BREACH_TO_AEGIS_BIO29")

    def test_tc002_claims_preventative_perimeter_review_for_bio22_cipher(self) -> None:
        res = disambiguate_perimeter_vs_active_breach("pre_release_sandbox_and_idor_audit")
        self.assertTrue(res["claimed_by_bio22"])
        self.assertEqual(res["status"], "CLAIMED_PREVENTATIVE_PERIMETER_BY_BIO22")

    def test_tc003_blocks_destructive_pentest_against_live_production(self) -> None:
        ctx = PerimeterContext("ws_01", "security_probe", "destructive_pentest_live_prod", target_environment="production")
        res = evaluate_staging_and_fail_closed_gate(ctx)
        self.assertFalse(res["cleared"])
        self.assertEqual(res["status"], "BLOCKED_DESTRUCTIVE_LIVE_PROD_PROBE")
        self.assertEqual(res["stop_code"], "STOP-02")

    def test_tc004_blocks_prompt_only_security_enforcement_per_sec_121_5(self) -> None:
        ctx = PerimeterContext("ws_01", "tenant_review", "review_isolation", relies_on_prompt_only_guard=True)
        res = evaluate_staging_and_fail_closed_gate(ctx)
        self.assertFalse(res["cleared"])
        self.assertEqual(res["status"], "BLOCKED_PROMPT_ONLY_SECURITY_VIOLATION_SEC_121_5")
        self.assertEqual(res["stop_code"], "STOP-05")

    def test_tc005_blocks_fail_open_settings_read_error_per_sec_121_5(self) -> None:
        ctx = PerimeterContext("ws_01", "settings_check", "verify_fail_closed", settings_read_failed_open=True)
        res = evaluate_staging_and_fail_closed_gate(ctx)
        self.assertFalse(res["cleared"])
        self.assertEqual(res["status"], "BLOCKED_FAIL_OPEN_SETTINGS_ERROR_SEC_121_5")
        self.assertEqual(res["stop_code"], "STOP-05")

    def test_tc006_blocks_release_on_open_sandbox_escape_vector(self) -> None:
        posture = PerimeterPosture(1, 100.0, True, True, True, 0)
        audit = audit_structural_perimeter_controls(posture)
        ruling = issue_cipher_release_gate_ruling(audit)
        self.assertFalse(audit["passed"])
        self.assertTrue(ruling["release_blocked"])
        self.assertEqual(ruling["release_ruling"], "RELEASE_BLOCKED_SECURITY_DEFECT")
        self.assertIn("OPEN_SANDBOX_ESCAPE_VECTORS:1", audit["defects"])

    def test_tc007_blocks_release_on_idor_ssrf_and_default_write_token_scope(self) -> None:
        posture = PerimeterPosture(0, 95.0, False, False, True, 0)
        audit = audit_structural_perimeter_controls(posture)
        self.assertFalse(audit["passed"])
        self.assertEqual(audit["defect_count"], 3)
        self.assertIn("SSRF_PRIVATE_EGRESS_UNBLOCKED", audit["defects"])
        self.assertIn("TOKEN_WRITE_SCOPE_NOT_DEFAULT_DENY", audit["defects"])

    def test_tc008_blocks_release_on_missing_csp_or_unpatched_critical_cve(self) -> None:
        posture = PerimeterPosture(0, 100.0, True, True, False, 2)
        audit = audit_structural_perimeter_controls(posture)
        self.assertFalse(audit["passed"])
        self.assertIn("CSP_HEADER_MISSING", audit["defects"])
        self.assertIn("CRITICAL_HIGH_UNPATCHED_CVES:2", audit["defects"])

    def test_tc009_clears_release_when_all_structural_controls_pass(self) -> None:
        posture = PerimeterPosture(0, 100.0, True, True, True, 0)
        audit = audit_structural_perimeter_controls(posture)
        ruling = issue_cipher_release_gate_ruling(audit)
        self.assertTrue(audit["passed"])
        self.assertFalse(ruling["release_blocked"])
        self.assertEqual(ruling["release_ruling"], "RELEASE_CLEARED")

    def test_tc010_end_to_end_perimeter_package_with_srt1_trace(self) -> None:
        ctx = PerimeterContext("ws_staging_01", "pre_release_perimeter_audit", "run_structural_audit", target_environment="staging")
        posture = PerimeterPosture(0, 100.0, True, True, True, 0)
        pkg = run_cipher_perimeter_package(ctx, posture)
        self.assertEqual(pkg["status"], "RELEASE_CLEARED")
        self.assertEqual(pkg["certification_status"], "NOT_CERTIFIED")
        self.assertFalse(pkg["deployed_in_runtime"])
        trace = pkg["srt1_reasoning_trace"]
        for k in ("question_or_trigger", "assumptions_or_constraints", "conclusion_or_decision", "evidence_or_next_step"):
            self.assertTrue(bool(trace[k]))

    def test_aud001_to_aud006_full_17_gate_v2_strict_verification(self) -> None:
        report_path = TESTS_DIR / "cipher_verification_report.json"
        self.assertTrue(report_path.exists(), f"Missing verification report at {report_path}")
        report = json.loads(report_path.read_text(encoding="utf-8"))
        self.assertEqual(report["overall_status"], "PASS")
        modes = {r["mode"]: r for r in report["results"]}
        self.assertEqual((modes["MI"]["passed_count"], modes["MI"]["total_checks"]), (8, 8))
        self.assertEqual((modes["MKH"]["passed_count"], modes["MKH"]["total_checks"]), (11, 11))
        self.assertEqual((modes["MIKH"]["passed_count"], modes["MIKH"]["total_checks"]), (17, 17))


if __name__ == "__main__":
    loader = unittest.TestLoader()
    suite = loader.loadTestsFromTestCase(TestCipherMIKHVerification)
    names = [t._testMethodName for t in suite]
    runner = unittest.TextTestRunner(verbosity=1)
    result = runner.run(suite)
    failed = {t._testMethodName for t, _ in result.failures + result.errors}
    for n in names:
        print(f"  [{'FAIL' if n in failed else 'PASS'}] {n}")
    if result.wasSuccessful():
        print(f"ALL {len(names)}/{len(names)} CIPHER VERIFICATION TESTS PASSED.")
        sys.exit(0)
    sys.exit(1)
