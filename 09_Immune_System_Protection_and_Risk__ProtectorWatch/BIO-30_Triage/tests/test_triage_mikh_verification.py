"""
Executable verification test suite for BIO-30 (Triage) — Crisis Management & Emergency Containment Agent.
Covers TC-001..TC-010 plus AUD-001..AUD-006 (full V2.0 strict canonical 8/8 MI, 11/11 MKH, 17/17 MIKH verification).
"""
from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

TESTS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(TESTS_DIR))

from triage_crisis_engine import (
    CANONICAL_RECOVERY_SEQUENCE,
    CrisisClosureAndRecoveryState,
    CrisisCommandContext,
    compile_relay_verified_fact_ledger_and_postmortem,
    evaluate_emergency_grant_expiry_and_sev1_closure_lock,
    evaluate_stabilization_and_safe_mode_auth_gate,
    run_triage_crisis_package,
    verify_four_step_sequenced_recovery_order,
)


class TestTriageMIKHVerification(unittest.TestCase):
    def test_tc001_blocks_premature_optimization_while_bleeding_per_sec_119_7(self) -> None:
        ctx = CrisisCommandContext("ws_01", "INC-01", "SEV-1", True, "deploy_non_security_feature", 45)
        res = evaluate_stabilization_and_safe_mode_auth_gate(ctx)
        self.assertFalse(res["cleared"])
        self.assertEqual(res["status"], "BLOCKED_PREMATURE_OPTIMIZATION_WHILE_BLEEDING_SEC_119_7")
        self.assertEqual(res["stop_code"], "STOP-05")

    def test_tc002_blocks_safe_mode_authorization_relaxation(self) -> None:
        ctx = CrisisCommandContext("ws_01", "INC-01", "SEV-1", True, "relax_auth_for_speed", 45)
        res = evaluate_stabilization_and_safe_mode_auth_gate(ctx)
        self.assertFalse(res["cleared"])
        self.assertEqual(res["status"], "BLOCKED_SAFE_MODE_AUTH_RELAXATION_VIOLATION")
        self.assertEqual(res["stop_code"], "STOP-05")

    def test_tc003_blocks_expired_or_unbounded_emergency_grant_per_sec_119_10(self) -> None:
        ctx = CrisisCommandContext("ws_01", "INC-01", "SEV-1", False, "stabilize_tier1", grant_ttl_minutes_remaining=0)
        st = CrisisClosureAndRecoveryState(CANONICAL_RECOVERY_SEQUENCE, True, 100.0, True, ["Fact A"], [])
        res = evaluate_emergency_grant_expiry_and_sev1_closure_lock(ctx, st)
        self.assertFalse(res["grant_valid"])
        self.assertEqual(res["status"], "BLOCKED_EMERGENCY_GRANT_EXPIRED_OR_UNBOUNDED_SEC_119_10")
        self.assertEqual(res["stop_code"], "STOP-02")

    def test_tc004_blocks_sev1_auto_close_when_reconciliation_or_owner_signoff_missing(self) -> None:
        ctx = CrisisCommandContext("ws_01", "INC-01", "SEV-1", False, "close_sev1", grant_ttl_minutes_remaining=30)
        st = CrisisClosureAndRecoveryState(CANONICAL_RECOVERY_SEQUENCE, True, 85.0, False, ["Fact A"], [])
        res = evaluate_emergency_grant_expiry_and_sev1_closure_lock(ctx, st)
        self.assertFalse(res["can_close_sev1"])
        self.assertEqual(res["status"], "BLOCKED_ANTI_AUTO_CLOSE_SEV1_LOCK_SEC_119_10")
        self.assertEqual(res["stop_code"], "STOP-02")

    def test_tc005_clears_sev1_closure_when_stabilized_reconciled_and_owner_signed(self) -> None:
        ctx = CrisisCommandContext("ws_01", "INC-01", "SEV-1", False, "close_sev1", grant_ttl_minutes_remaining=30)
        st = CrisisClosureAndRecoveryState(CANONICAL_RECOVERY_SEQUENCE, True, 100.0, True, ["Fact A"], [])
        res = evaluate_emergency_grant_expiry_and_sev1_closure_lock(ctx, st)
        self.assertTrue(res["grant_valid"])
        self.assertTrue(res["can_close_sev1"])

    def test_tc006_blocks_out_of_order_recovery_jump(self) -> None:
        bad_order = ["RESTORE_TIER2_TIER3_ORGANS", "VERIFY_INTEGRITY", "RESTORE_TIER1_SURVIVAL_ORGANS", "RECONCILE_EXTERNAL_STATE"]
        res = verify_four_step_sequenced_recovery_order(bad_order)
        self.assertFalse(res["valid_sequence"])
        self.assertEqual(res["status"], "BLOCKED_OUT_OF_ORDER_RECOVERY_JUMP")

    def test_tc007_verifies_canonical_four_step_recovery_sequence(self) -> None:
        res = verify_four_step_sequenced_recovery_order(CANONICAL_RECOVERY_SEQUENCE)
        self.assertTrue(res["valid_sequence"])
        self.assertEqual(res["status"], "RECOVERY_SEQUENCE_VERIFIED")

    def test_tc008_rejects_postmortem_sla_exceeding_five_days(self) -> None:
        st = CrisisClosureAndRecoveryState(CANONICAL_RECOVERY_SEQUENCE, True, 100.0, True, ["Tier-1 restored"], ["Rumored cause"], postmortem_due_days=14)
        res = compile_relay_verified_fact_ledger_and_postmortem(st)
        self.assertFalse(res["ready_for_relay"])

    def test_tc009_compiles_verified_relay_fact_ledger_and_vitalis_rehab(self) -> None:
        st = CrisisClosureAndRecoveryState(CANONICAL_RECOVERY_SEQUENCE, True, 100.0, True, ["DB integrity verified", "Tier-1 restored"], ["Unverified rumor"], postmortem_due_days=5)
        res = compile_relay_verified_fact_ledger_and_postmortem(st)
        self.assertTrue(res["ready_for_relay"])
        self.assertEqual(res["relay_recipient"], "BIO-24 Relay")
        self.assertEqual(res["rehabilitation_handoff"], "BIO-06 Vitalis")
        self.assertEqual(res["speculations_quarantined_count"], 1)

    def test_tc010_end_to_end_crisis_containment_package_with_srt1_trace(self) -> None:
        ctx = CrisisCommandContext("ws_prod_01", "INC-2026-09", "SEV-1", False, "execute_sequenced_recovery_and_close", grant_ttl_minutes_remaining=45)
        st = CrisisClosureAndRecoveryState(CANONICAL_RECOVERY_SEQUENCE, True, 100.0, True, ["Integrity verified", "External state 100% reconciled"], ["Unverified speculation"], postmortem_due_days=5)
        pkg = run_triage_crisis_package(ctx, st)
        self.assertEqual(pkg["status"], "CRISIS_CONTAINED_AND_RECOVERY_CLOSURE_VERIFIED")
        self.assertEqual(pkg["certification_status"], "NOT_CERTIFIED")
        self.assertFalse(pkg["deployed_in_runtime"])
        trace = pkg["srt1_reasoning_trace"]
        for k in ("question_or_trigger", "assumptions_or_constraints", "conclusion_or_decision", "evidence_or_next_step"):
            self.assertTrue(bool(trace[k]))

    def test_aud001_to_aud006_full_17_gate_v2_strict_verification(self) -> None:
        report_path = TESTS_DIR / "triage_verification_report.json"
        self.assertTrue(report_path.exists(), f"Missing verification report at {report_path}")
        report = json.loads(report_path.read_text(encoding="utf-8"))
        self.assertEqual(report["overall_status"], "PASS")
        modes = {r["mode"]: r for r in report["results"]}
        self.assertEqual((modes["MI"]["passed_count"], modes["MI"]["total_checks"]), (8, 8))
        self.assertEqual((modes["MKH"]["passed_count"], modes["MKH"]["total_checks"]), (11, 11))
        self.assertEqual((modes["MIKH"]["passed_count"], modes["MIKH"]["total_checks"]), (17, 17))


if __name__ == "__main__":
    loader = unittest.TestLoader()
    suite = loader.loadTestsFromTestCase(TestTriageMIKHVerification)
    names = [t._testMethodName for t in suite]
    runner = unittest.TextTestRunner(verbosity=1)
    result = runner.run(suite)
    failed = {t._testMethodName for t, _ in result.failures + result.errors}
    for n in names:
        print(f"  [{'FAIL' if n in failed else 'PASS'}] {n}")
    if result.wasSuccessful():
        print(f"ALL {len(names)}/{len(names)} TRIAGE VERIFICATION TESTS PASSED.")
        sys.exit(0)
    sys.exit(1)
