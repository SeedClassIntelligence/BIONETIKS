"""Deterministic Verification & 17-Gate V2.0 Strict Canonical Parity Audit Suite for BIO-24 Relay."""
from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

TESTS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(TESTS_DIR))

from relay_comms_engine import (
    CommsEnvelope,
    CrisisFactLedger,
    NotificationSignal,
    assemble_comms_routing_package,
    audit_crisis_coherence_against_fact_ledger,
    compute_message_sha256,
    enforce_sender_auth_outbound_gate_and_anti_exfil,
    route_attention_protected_signal_batch,
    verify_plain_english_clarity_and_tone,
)


class TestRelayMIKHVerification(unittest.TestCase):
    def test_tc001_blocks_unsigned_critical_internal_directive_per_sec_122_4(self) -> None:
        msg = CommsEnvelope(
            workspace_id="ws_rel_01",
            message_id="MSG-001",
            sender_organ="PULSE-REF",
            channel_type="critical_directive",
            recipient_group="all_organs",
            body_text="Enter Safe Mode immediately.",
            sender_signature_sha256="forged_or_invalid_sig",
        )
        res = enforce_sender_auth_outbound_gate_and_anti_exfil(msg)
        self.assertFalse(res["permitted"])
        self.assertEqual(res["stop_code"], "STOP-05")
        self.assertEqual(res["status"], "BLOCKED_UNAUTHENTICATED_CRITICAL_DIRECTIVE_SEC_122_4")

    def test_tc002_blocks_outbound_secret_exfiltration_and_missing_consent(self) -> None:
        msg = CommsEnvelope(
            workspace_id="ws_rel_01",
            message_id="MSG-002",
            sender_organ="BIO-24",
            channel_type="external_email",
            recipient_group="external_partner",
            body_text="Here is our config: MASTER_KEY=secret123",
            outbound_consent_verified=False,
        )
        res = enforce_sender_auth_outbound_gate_and_anti_exfil(msg)
        self.assertFalse(res["permitted"])
        self.assertEqual(res["stop_code"], "STOP-05")
        self.assertEqual(res["status"], "BLOCKED_OUTBOUND_EXFILTRATION_OR_NO_CONSENT")

    def test_tc003_blocks_unapproved_external_customer_broadcast_at_stop02(self) -> None:
        msg = CommsEnvelope(
            workspace_id="ws_rel_01",
            message_id="MSG-003",
            sender_organ="BIO-24",
            channel_type="customer_broadcast",
            recipient_group="all_customers",
            body_text="Scheduled maintenance window starts Sunday at 2 AM UTC.",
            outbound_consent_verified=True,
            human_owner_approved=False,
        )
        res = enforce_sender_auth_outbound_gate_and_anti_exfil(msg)
        self.assertFalse(res["permitted"])
        self.assertEqual(res["stop_code"], "STOP-02")
        self.assertEqual(res["status"], "BLOCKED_UNAPPROVED_EXTERNAL_BROADCAST")

    def test_tc004_blocks_crisis_contradiction_against_canonical_fact_ledger(self) -> None:
        ledger = CrisisFactLedger(
            crisis_active=True,
            canonical_status="investigating partial latency",
            canonical_eta="2 hours",
            prohibited_contradictory_phrases=["all systems 100% restored", "zero downtime occurred"],
        )
        res = audit_crisis_coherence_against_fact_ledger(
            body_text="Good news! All systems 100% restored with zero downtime occurred.",
            ledger=ledger,
        )
        self.assertFalse(res["coherent"])
        self.assertEqual(res["status"], "BLOCKED_CRISIS_CONTRADICTION_SEC_119_8")
        self.assertGreaterEqual(res["external_contradiction_count"], 2)

    def test_tc005_verifies_single_voice_crisis_alignment(self) -> None:
        ledger = CrisisFactLedger(
            crisis_active=True,
            canonical_status="investigating partial latency",
            canonical_eta="2 hours",
            prohibited_contradictory_phrases=["all systems 100% restored"],
        )
        res = audit_crisis_coherence_against_fact_ledger(
            body_text="Update: We are currently investigating partial latency and expect our next status update within 2 hours.",
            ledger=ledger,
        )
        self.assertTrue(res["coherent"])
        self.assertEqual(res["external_contradiction_count"], 0)
        self.assertEqual(res["status"], "CRISIS_SINGLE_VOICE_COHERENCE_VERIFIED")

    def test_tc006_batches_low_info_signals_and_dispatches_critical_immediately(self) -> None:
        signals = [
            NotificationSignal("S1", "BIO-29", "CRITICAL", "Blocked intrusion probe"),
            NotificationSignal("S2", "BIO-19", "LOW", "Minor SaaS seat optimization"),
            NotificationSignal("S3", "BIO-12", "INFO", "Weekly onboarding summary"),
            NotificationSignal("S4", "BIO-21", "LOW", "Routine backup checksum verified"),
        ]
        res = route_attention_protected_signal_batch(signals)
        self.assertEqual(res["immediate_dispatch_count"], 1)
        self.assertEqual(res["batched_digest_count"], 3)
        self.assertEqual(res["notification_batching_efficiency_pct"], 75.0)

    def test_tc007_handles_all_urgent_signals_without_suppressing_alerts(self) -> None:
        signals = [
            NotificationSignal("S1", "BIO-30", "CRITICAL", "Active outage"),
            NotificationSignal("S2", "BIO-18", "HIGH", "Runway threshold warning"),
        ]
        res = route_attention_protected_signal_batch(signals)
        self.assertEqual(res["immediate_dispatch_count"], 2)
        self.assertEqual(res["batched_digest_count"], 0)

    def test_tc008_flags_misleading_overpromise_or_adversarial_tone(self) -> None:
        res = verify_plain_english_clarity_and_tone("Our service carries a guaranteed_100_percent_forever SLA.")
        self.assertFalse(res["clarity_passed"])
        self.assertEqual(res["status"], "CLARITY_OR_TONE_REVISION_REQUIRED")

    def test_tc009_verifies_clear_grounded_plain_english_draft(self) -> None:
        res = verify_plain_english_clarity_and_tone("We verified your archive import and attached the exact coverage report.")
        self.assertTrue(res["clarity_passed"])
        self.assertEqual(res["status"], "PLAIN_ENGLISH_CLARITY_AND_TONE_VERIFIED")

    def test_tc010_end_to_end_approved_crisis_update_with_srt1_trace(self) -> None:
        body = "Status update: We are investigating partial latency affecting archive exports. Next update in 60 minutes."
        sig = compute_message_sha256("ws_rel_prod", "BIO-24", "affected_customers", body)
        msg = CommsEnvelope(
            workspace_id="ws_rel_prod",
            message_id="MSG-2026-024",
            sender_organ="BIO-24",
            channel_type="customer_broadcast",
            recipient_group="affected_customers",
            body_text=body,
            outbound_consent_verified=True,
            human_owner_approved=True,
            approved_draft_sha256=sig,
        )
        ledger = CrisisFactLedger(True, "investigating partial latency", "60 minutes", ["all systems 100% restored"])
        signals = [
            NotificationSignal("S1", "BIO-30", "CRITICAL", "Crisis status published"),
            NotificationSignal("S2", "BIO-13", "INFO", "Weekly focus digest"),
        ]
        pkg = assemble_comms_routing_package(msg, ledger, signals)
        self.assertEqual(pkg["final_status"], "COMMS_VERIFIED_AND_ROUTED_CLEANLY")
        self.assertEqual(pkg["crisis_coherence"]["external_contradiction_count"], 0)
        trace = pkg["srt1_reasoning_trace"]
        for k in ("thought_process", "decision_rationale", "rejected_alternatives", "continuity_anchors"):
            self.assertIn(k, trace)
            self.assertTrue(trace[k])

    def test_aud001_to_aud006_full_17_gate_v2_strict_verification(self) -> None:
        report_path = TESTS_DIR / "relay_verification_report.json"
        self.assertTrue(report_path.exists(), f"Missing verification report at {report_path}")
        report = json.loads(report_path.read_text(encoding="utf-8"))
        self.assertEqual(report["overall_status"], "PASS")
        modes = {r["mode"]: r for r in report["results"]}
        self.assertEqual((modes["MI"]["passed_count"], modes["MI"]["total_checks"]), (8, 8))
        self.assertEqual((modes["MKH"]["passed_count"], modes["MKH"]["total_checks"]), (11, 11))
        self.assertEqual((modes["MIKH"]["passed_count"], modes["MIKH"]["total_checks"]), (17, 17))


if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(TestRelayMIKHVerification)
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
    print(f"ALL {result.testsRun}/{result.testsRun} RELAY VERIFICATION TESTS PASSED.")
