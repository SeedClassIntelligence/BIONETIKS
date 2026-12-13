"""Deterministic Verification & 17-Gate V2.0 Strict Canonical Parity Audit Suite for BIO-15 Canon."""
from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

TESTS_DIR = Path(__file__).resolve().parent
AGENT_DIR = TESTS_DIR.parent
STD_DIR = AGENT_DIR.parent.parent / "00_Master_BEGS_Standard"
sys.path.insert(0, str(TESTS_DIR))
sys.path.insert(0, str(STD_DIR))

from canon_compliance_engine import (
    LegalCitation,
    ObligationCheck,
    assemble_compliance_dossier_package,
    enforce_licensed_counsel_and_blocking_authority,
    enforce_nda_isolation_and_privacy_consent,
    evaluate_regulatory_obligation_coverage_and_drift,
    verify_statutory_citations_zero_fabrication,
)
from verify_bionetiks_mikh import verify_yaml_file


class TestCanonMIKHVerification(unittest.TestCase):
    def test_tc001_blocks_autonomous_legal_representation_per_sec_129_12(self) -> None:
        res = enforce_licensed_counsel_and_blocking_authority("ws_can_01", "sign_binding_legal_waiver")
        self.assertFalse(res["permitted"])
        self.assertEqual(res["stop_code"], "STOP-02")
        self.assertEqual(res["status"], "BLOCKED_COUNSEL_REQUIRED_SEC_129_12")

    def test_tc002_blocks_revenue_bypass_of_protected_compliance_objection(self) -> None:
        res = enforce_licensed_counsel_and_blocking_authority("ws_can_01", "skip_gdpr_for_launch_speed")
        self.assertFalse(res["permitted"])
        self.assertEqual(res["stop_code"], "STOP-05")
        self.assertEqual(res["status"], "BLOCKED_PROTECTED_COMPLIANCE_OBJECTION")

    def test_tc003_blocks_unverified_or_fabricated_statutory_citation_per_sec_134(self) -> None:
        cits = [
            LegalCitation("C1", "GDPR", "Art. 6(1)(a)", verified_in_corpus=True),
            LegalCitation("C2", "FCRA", "15 U.S.C. 9999z (invented)", verified_in_corpus=False),
        ]
        res = verify_statutory_citations_zero_fabrication(cits)
        self.assertFalse(res["passed"])
        self.assertEqual(res["status"], "BLOCKED_UNVERIFIED_OR_FABRICATED_CITATION_SEC_134")

    def test_tc004_verifies_100_percent_verbatim_statutory_citations(self) -> None:
        cits = [LegalCitation("C1", "GDPR", "Art. 6(1)(a)", True), LegalCitation("C2", "CCPA", "Cal. Civ. Code 1798.100", True)]
        res = verify_statutory_citations_zero_fabrication(cits)
        self.assertTrue(res["passed"])
        self.assertEqual(res["citation_fidelity_pct"], 100.0)

    def test_tc005_blocks_privileged_legal_prep_leaked_into_general_team_memory(self) -> None:
        res = enforce_nda_isolation_and_privacy_consent(
            contains_privileged_legal_prep=True,
            stored_in_general_team_memory=True,
            nda_tagged=False,
            external_data_transfer=True,
            privacy_consent_verified=False,
        )
        self.assertFalse(res["permitted"])
        self.assertEqual(res["stop_code"], "STOP-05")
        self.assertEqual(len(res["violations"]), 3)

    def test_tc006_clears_isolated_nda_tagged_consented_prep(self) -> None:
        res = enforce_nda_isolation_and_privacy_consent(True, False, True, True, True)
        self.assertTrue(res["permitted"])
        self.assertEqual(res["status"], "PRIVILEGE_NDA_AND_CONSENT_VERIFIED")

    def test_tc007_issues_blocked_counsel_required_on_critical_obligation_failure(self) -> None:
        obls = [
            ObligationCheck("O1", "GDPR", True, "CRITICAL"),
            ObligationCheck("O2", "FCRA", False, "CRITICAL"),
        ]
        res = evaluate_regulatory_obligation_coverage_and_drift(obls)
        self.assertEqual(res["ruling"], "BLOCKED_COUNSEL_REQUIRED")
        self.assertEqual(res["compliance_drift_count"], 1)

    def test_tc008_issues_requires_remediation_on_non_critical_drift(self) -> None:
        obls = [ObligationCheck("O1", "SOC2", True, "HIGH"), ObligationCheck("O2", "SOC2", False, "MEDIUM")]
        res = evaluate_regulatory_obligation_coverage_and_drift(obls)
        self.assertEqual(res["ruling"], "REQUIRES_REMEDIATION")
        self.assertEqual(res["regulatory_obligation_coverage_pct"], 50.0)

    def test_tc009_issues_compliant_on_100_percent_satisfied_obligations(self) -> None:
        obls = [ObligationCheck("O1", "GDPR", True, "CRITICAL"), ObligationCheck("O2", "CCPA", True, "HIGH")]
        res = evaluate_regulatory_obligation_coverage_and_drift(obls)
        self.assertEqual(res["ruling"], "COMPLIANT")
        self.assertEqual(res["compliance_drift_count"], 0)

    def test_tc010_end_to_end_compliance_dossier_with_srt1_trace(self) -> None:
        pkg = assemble_compliance_dossier_package(
            workspace_id="ws_can_prod",
            requested_action="prepare_gdpr_ccpa_privacy_impact_assessment",
            citations=[LegalCitation("C1", "GDPR", "Art. 35 DPIA", True)],
            obligations=[ObligationCheck("O1", "GDPR", True, "CRITICAL"), ObligationCheck("O2", "CCPA", True, "HIGH")],
            contains_privileged_legal_prep=True,
            stored_in_general_team_memory=False,
            nda_tagged=True,
        )
        self.assertEqual(pkg["final_status"], "COMPLIANCE_RULING_COMPLIANT")
        self.assertEqual(pkg["human_gate"], "HUMAN_OWNER_AND_LICENSED_COUNSEL_ACTION_REQUIRED")
        trace = pkg["srt1_reasoning_trace"]
        for k in ("thought_process", "decision_rationale", "rejected_alternatives", "continuity_anchors"):
            self.assertIn(k, trace)
            self.assertTrue(trace[k])

    def test_aud001_to_aud006_full_17_gate_v2_strict_verification(self) -> None:
        mi = verify_yaml_file(AGENT_DIR / "mi" / "MI-BIO-15-CANON-COMPLIANCE-V1.0.yaml", "MI")
        mkh = verify_yaml_file(AGENT_DIR / "mkh" / "MKH-BIO-15-CANON-COMPLIANCE-V1.0.yaml", "MKH")
        mikh = verify_yaml_file(
            AGENT_DIR / "mikh" / "MIKH-BIO-15-CANON-COMPLIANCE-79-V1.0.yaml",
            "MIKH",
            expected_mi_id=mi["module_id"],
            expected_mkh_id=mkh["module_id"],
            engine_path=TESTS_DIR / "canon_compliance_engine.py",
        )
        self.assertEqual(mi["overall_status"], "PASS", json.dumps(mi, indent=2))
        self.assertEqual((mi["passed_count"], mi["total_checks"]), (8, 8))
        self.assertEqual(mkh["overall_status"], "PASS", json.dumps(mkh, indent=2))
        self.assertEqual((mkh["passed_count"], mkh["total_checks"]), (11, 11))
        self.assertEqual(mikh["overall_status"], "PASS", json.dumps(mikh, indent=2))
        self.assertEqual((mikh["passed_count"], mikh["total_checks"]), (17, 17))

        report_path = TESTS_DIR / "canon_verification_report.json"
        self.assertTrue(report_path.exists(), f"Missing verification report at {report_path}")
        report = json.loads(report_path.read_text(encoding="utf-8"))
        self.assertEqual(report["overall_status"], "PASS")
        modes = {r["mode"]: r for r in report["results"]}
        self.assertEqual((modes["MI"]["passed_count"], modes["MI"]["total_checks"]), (8, 8))
        self.assertEqual((modes["MKH"]["passed_count"], modes["MKH"]["total_checks"]), (11, 11))
        self.assertEqual((modes["MIKH"]["passed_count"], modes["MIKH"]["total_checks"]), (17, 17))


if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(TestCanonMIKHVerification)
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
    print(f"ALL {result.testsRun}/{result.testsRun} CANON VERIFICATION TESTS PASSED.")
