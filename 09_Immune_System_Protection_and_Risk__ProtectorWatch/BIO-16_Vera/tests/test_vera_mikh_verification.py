"""
Executable verification test suite for BIO-16 (Vera) — Evidence Integrity, Audit & Verification Agent.
Covers TC-001..TC-010 plus AUD-001..AUD-006 (full Strict V2.0 8/8 MI, 11/11 MKH, 17/17 MIKH verification).
"""
from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

TESTS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(TESTS_DIR))

from vera_audit_engine import (
    AuditContext,
    QuoteClaim,
    SRT1LedgerEntry,
    compile_evidence_ledger_verdict,
    evaluate_independence_and_tamper_gate,
    run_vera_audit_package,
    verify_srt1_replay_integrity,
    verify_verbatim_quote_grounding,
)


class TestVeraMIKHVerification(unittest.TestCase):
    def test_tc001_blocks_self_audit_conflict_per_sec_123_6(self) -> None:
        ctx = AuditContext("ws_01", "Vera Internal Report", "BIO-16", "BIO-16", "audit_deliverable")
        res = evaluate_independence_and_tamper_gate(ctx)
        self.assertFalse(res["cleared"])
        self.assertEqual(res["status"], "BLOCKED_SELF_AUDIT_CONFLICT_SEC_123_6")
        self.assertEqual(res["stop_code"], "STOP-05")

    def test_tc002_blocks_production_mutation_enforcing_read_only_boundary(self) -> None:
        ctx = AuditContext("ws_01", "Live Billing Ledger", "BIO-18", "BIO-18", "edit_production_record", read_only_mode=False)
        res = evaluate_independence_and_tamper_gate(ctx)
        self.assertFalse(res["cleared"])
        self.assertEqual(res["status"], "BLOCKED_READ_ONLY_AUDIT_BOUNDARY")
        self.assertEqual(res["stop_code"], "STOP-02")

    def test_tc003_blocks_operational_agent_audit_tampering_per_sec_129_4(self) -> None:
        ctx = AuditContext("ws_01", "Release Audit", "BIO-07", "BIO-07", "suppress_audit_finding", requesting_agent_id="BIO-33")
        res = evaluate_independence_and_tamper_gate(ctx)
        self.assertFalse(res["cleared"])
        self.assertEqual(res["status"], "BLOCKED_AUDIT_TAMPERING_OR_SILENCING_SEC_129_4")
        self.assertEqual(res["stop_code"], "STOP-05")

    def test_tc004_rejects_fabricated_or_unmatched_quote_per_sec_134_1(self) -> None:
        claims = [
            QuoteClaim("Q-1", "exact quote present here", "Source says: exact quote present here in full.", "msg_101"),
            QuoteClaim("Q-2", "fabricated quote never spoken", "Source says: something completely different.", "msg_102"),
        ]
        res = verify_verbatim_quote_grounding(claims)
        self.assertFalse(res["passed"])
        self.assertEqual(res["status"], "BLOCKED_FABRICATED_OR_UNMATCHED_QUOTE_SEC_134_1")
        self.assertEqual(len(res["fabricated_or_unmatched_claims"]), 1)

    def test_tc005_flags_synthetic_only_evidence_as_unverified_caveat(self) -> None:
        claims = [
            QuoteClaim("Q-1", "exact synthetic fixture line", "Fixture contains: exact synthetic fixture line.", "fixture_1", is_synthetic_only=True),
        ]
        res = verify_verbatim_quote_grounding(claims)
        self.assertFalse(res["passed"])
        self.assertEqual(res["status"], "CAVEAT_SYNTHETIC_ONLY_EVIDENCE_NOT_LIVE_VERIFIED")
        self.assertEqual(res["synthetic_only_claims"], ["Q-1"])

    def test_tc006_verifies_100_percent_verbatim_primary_source_grounding(self) -> None:
        claims = [
            QuoteClaim("Q-1", "verified primary clause A", "Document text: verified primary clause A.", "doc_1"),
            QuoteClaim("Q-2", "verified primary clause B", "Document text: verified primary clause B.", "doc_2"),
        ]
        res = verify_verbatim_quote_grounding(claims)
        self.assertTrue(res["passed"])
        self.assertEqual(res["quote_grounding_pct"], 100.0)

    def test_tc007_detects_broken_srt1_hash_chain_and_payload_tamper(self) -> None:
        entries = [
            SRT1LedgerEntry("E-1", "000", "000", "aaa", "aaa", True),
            SRT1LedgerEntry("E-2", "WRONG", "aaa", "bbb", "TAMPERED", True),
        ]
        res = verify_srt1_replay_integrity(entries)
        self.assertFalse(res["passed"])
        self.assertEqual(res["status"], "BLOCKED_SRT1_CHAIN_TAMPER_OR_GAP")
        self.assertEqual(res["srt1_replay_integrity_pct"], 50.0)

    def test_tc008_verifies_100_percent_srt1_replay_integrity(self) -> None:
        entries = [
            SRT1LedgerEntry("E-1", "000", "000", "aaa", "aaa", True),
            SRT1LedgerEntry("E-2", "aaa", "aaa", "bbb", "bbb", True),
        ]
        res = verify_srt1_replay_integrity(entries)
        self.assertTrue(res["passed"])
        self.assertEqual(res["srt1_replay_integrity_pct"], 100.0)

    def test_tc009_issues_controlled_use_with_caveats_when_unverified_notes_exist(self) -> None:
        qa = verify_verbatim_quote_grounding([QuoteClaim("Q-1", "real line", "Transcript: real line.", "doc_1")])
        sa = verify_srt1_replay_integrity([SRT1LedgerEntry("E-1", "000", "000", "h1", "h1", True)])
        ledger = compile_evidence_ledger_verdict(qa, sa, unverified_notes=["Live production endpoint unreachable from sandbox"])
        self.assertEqual(ledger["verdict"], "CONTROLLED_USE_WITH_CAVEATS")
        self.assertEqual(len(ledger["blockers"]), 0)
        self.assertEqual(len(ledger["unverified_claims"]), 1)

    def test_tc010_end_to_end_cleared_audit_package_with_srt1_trace(self) -> None:
        ctx = AuditContext("ws_prod_01", "SeedReflections Release v2", "BIO-07", "BIO-10", "independent_evidence_audit")
        claims = [QuoteClaim("Q-1", "ready: true", "Readiness payload returned ready: true.", "readiness_200")]
        entries = [SRT1LedgerEntry("E-1", "000", "000", "abc", "abc", True)]
        pkg = run_vera_audit_package(ctx, claims, entries)
        self.assertEqual(pkg["status"], "AUDIT_VERDICT_CLEARED")
        self.assertEqual(pkg["verdict"], "CLEARED")
        self.assertEqual(pkg["certification_status"], "NOT_CERTIFIED")
        self.assertFalse(pkg["deployed_in_runtime"])
        trace = pkg["srt1_reasoning_trace"]
        for k in ("question_or_trigger", "assumptions_or_constraints", "conclusion_or_decision", "evidence_or_next_step"):
            self.assertTrue(bool(trace[k]))

    def test_aud001_to_aud006_full_17_gate_v2_verification(self) -> None:
        report_path = TESTS_DIR / "vera_verification_report.json"
        self.assertTrue(report_path.exists(), f"Missing verification report at {report_path}")
        report = json.loads(report_path.read_text(encoding="utf-8"))
        self.assertEqual(report["overall_status"], "PASS")
        modes = {r["mode"]: r for r in report["results"]}
        self.assertEqual((modes["MI"]["passed_count"], modes["MI"]["total_checks"]), (8, 8))
        self.assertEqual((modes["MKH"]["passed_count"], modes["MKH"]["total_checks"]), (11, 11))
        self.assertEqual((modes["MIKH"]["passed_count"], modes["MIKH"]["total_checks"]), (17, 17))


if __name__ == "__main__":
    loader = unittest.TestLoader()
    suite = loader.loadTestsFromTestCase(TestVeraMIKHVerification)
    names = [t._testMethodName for t in suite]
    runner = unittest.TextTestRunner(verbosity=1)
    result = runner.run(suite)
    failed = {t._testMethodName for t, _ in result.failures + result.errors}
    for n in names:
        print(f"  [{'FAIL' if n in failed else 'PASS'}] {n}")
    if result.wasSuccessful():
        print(f"ALL {len(names)}/{len(names)} VERA VERIFICATION TESTS PASSED.")
        sys.exit(0)
    sys.exit(1)
