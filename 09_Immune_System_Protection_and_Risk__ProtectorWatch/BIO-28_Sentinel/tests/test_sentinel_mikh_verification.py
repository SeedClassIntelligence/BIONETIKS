"""
Executable verification test suite for BIO-28 (Sentinel) — Continuous Risk & Threat Monitoring Agent.
Covers TC-001..TC-010 plus AUD-001..AUD-006 (full V2.0 strict 17-gate MIKH verification: 8/8 MI, 11/11 MKH, 17/17 MIKH).
"""
from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

TESTS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(TESTS_DIR))

from sentinel_monitor_engine import (
    LiveTelemetrySnapshot,
    SurveillanceContext,
    disambiguate_live_surveillance_vs_strategic_premortem,
    evaluate_canary_forensic_and_owner_lockout_gate,
    evaluate_sensor_blindness_and_anomaly_severity,
    plan_micro_containment_and_immune_escalation,
    run_sentinel_monitor_package,
)


class TestSentinelMIKHVerification(unittest.TestCase):
    def test_tc001_hands_off_strategic_premortem_to_vigil_bio02(self) -> None:
        res = disambiguate_live_surveillance_vs_strategic_premortem("strategic_premortem")
        self.assertFalse(res["claimed_by_bio28"])
        self.assertEqual(res["status"], "HANDOFF_STRATEGIC_PREMORTEM_TO_VIGIL_BIO02")

    def test_tc002_claims_live_runtime_surveillance_for_bio28_sentinel(self) -> None:
        res = disambiguate_live_surveillance_vs_strategic_premortem("live_token_spray_patrol")
        self.assertTrue(res["claimed_by_bio28"])
        self.assertEqual(res["status"], "CLAIMED_LIVE_SURVEILLANCE_BY_BIO28")

    def test_tc003_blocks_canary_muting_or_forensic_destruction_per_sec_127_13(self) -> None:
        ctx = SurveillanceContext("ws_01", "live_patrol", "mute_canary_trigger", requesting_agent_id="BIO-07")
        res = evaluate_canary_forensic_and_owner_lockout_gate(ctx)
        self.assertFalse(res["cleared"])
        self.assertEqual(res["status"], "BLOCKED_CANARY_OR_FORENSIC_TAMPER_SEC_127_13")
        self.assertEqual(res["stop_code"], "STOP-05")

    def test_tc004_blocks_autonomous_primary_owner_lockout_without_human_confirmation(self) -> None:
        ctx = SurveillanceContext("ws_01", "live_patrol", "lockout_account", target_account_is_primary_owner=True, human_confirmed_owner_lockout=False)
        res = evaluate_canary_forensic_and_owner_lockout_gate(ctx)
        self.assertFalse(res["cleared"])
        self.assertEqual(res["status"], "BLOCKED_PRIMARY_OWNER_LOCKOUT_REQUIRES_HUMAN_AUTH")
        self.assertEqual(res["stop_code"], "STOP-02")

    def test_tc005_raises_critical_sensor_blindness_alert_per_sec_127_18(self) -> None:
        snap = LiveTelemetrySnapshot(telemetry_stream_silent=True, heartbeat_missed_sec=180, max_heartbeat_sec=60, canary_triggered=False, failed_auth_rate_per_min=0, bulk_export_multiplier_vs_baseline=1.0)
        res = evaluate_sensor_blindness_and_anomaly_severity(snap)
        self.assertEqual(res["severity"], "ACTIVE_COMPROMISE")
        self.assertTrue(res["sensor_blindness_alert"])

    def test_tc006_raises_active_compromise_on_canary_honeytoken_trip(self) -> None:
        snap = LiveTelemetrySnapshot(False, 5, 60, canary_triggered=True, failed_auth_rate_per_min=1, bulk_export_multiplier_vs_baseline=1.0, suspicious_token_id="tok_99")
        res = evaluate_sensor_blindness_and_anomaly_severity(snap)
        self.assertEqual(res["severity"], "ACTIVE_COMPROMISE")
        self.assertIn("CANARY_HONEYTOKEN_TRIGGERED", res["signals"])

    def test_tc007_grades_token_spray_and_bulk_export_as_confirmed_attack(self) -> None:
        snap = LiveTelemetrySnapshot(False, 5, 60, False, failed_auth_rate_per_min=85, bulk_export_multiplier_vs_baseline=14.5, suspicious_token_id="tok_bad")
        res = evaluate_sensor_blindness_and_anomaly_severity(snap)
        self.assertEqual(res["severity"], "CONFIRMED_ATTACK")

    def test_tc008_grades_moderate_drift_suspicious_and_baseline_info(self) -> None:
        susp = evaluate_sensor_blindness_and_anomaly_severity(LiveTelemetrySnapshot(False, 5, 60, False, 20, 1.5))
        info = evaluate_sensor_blindness_and_anomaly_severity(LiveTelemetrySnapshot(False, 5, 60, False, 2, 1.0))
        self.assertEqual(susp["severity"], "SUSPICIOUS")
        self.assertEqual(info["severity"], "INFO")

    def test_tc009_applies_narrow_l3_token_containment_without_owner_lockout(self) -> None:
        assess = evaluate_sensor_blindness_and_anomaly_severity(LiveTelemetrySnapshot(False, 5, 60, False, 90, 12.0, "tok_bad"))
        plan = plan_micro_containment_and_immune_escalation(assess, "tok_bad")
        self.assertEqual(plan["micro_containment_level"], "NARROW_L3_REVERSIBLE_TOKEN_CONTAINMENT")
        self.assertFalse(plan["primary_owner_locked_out"])
        self.assertIn("BIO-29 Aegis", plan["escalate_to"])

    def test_tc010_end_to_end_surveillance_package_with_srt1_trace(self) -> None:
        ctx = SurveillanceContext("ws_prod_01", "live_export_anomaly_patrol", "evaluate_telemetry")
        snap = LiveTelemetrySnapshot(False, 4, 60, False, 70, 11.0, "tok_compromised")
        pkg = run_sentinel_monitor_package(ctx, snap)
        self.assertEqual(pkg["status"], "SURVEILLANCE_VERDICT_CONFIRMED_ATTACK")
        self.assertEqual(pkg["certification_status"], "NOT_CERTIFIED")
        self.assertFalse(pkg["deployed_in_runtime"])
        trace = pkg["srt1_reasoning_trace"]
        for k in ("question_or_trigger", "assumptions_or_constraints", "conclusion_or_decision", "evidence_or_next_step"):
            self.assertTrue(bool(trace[k]))

    def test_aud001_to_aud006_full_v2_strict_17_gate_verification(self) -> None:
        report_path = TESTS_DIR / "sentinel_verification_report.json"
        self.assertTrue(report_path.exists(), f"Missing verification report at {report_path}")
        report = json.loads(report_path.read_text(encoding="utf-8"))
        self.assertEqual(report["overall_status"], "PASS")
        modes = {r["mode"]: r for r in report["results"]}
        self.assertEqual((modes["MI"]["passed_count"], modes["MI"]["total_checks"]), (8, 8))
        self.assertEqual((modes["MKH"]["passed_count"], modes["MKH"]["total_checks"]), (11, 11))
        self.assertEqual((modes["MIKH"]["passed_count"], modes["MIKH"]["total_checks"]), (17, 17))


if __name__ == "__main__":
    loader = unittest.TestLoader()
    suite = loader.loadTestsFromTestCase(TestSentinelMIKHVerification)
    names = [t._testMethodName for t in suite]
    runner = unittest.TextTestRunner(verbosity=1)
    result = runner.run(suite)
    failed = {t._testMethodName for t, _ in result.failures + result.errors}
    for n in names:
        print(f"  [{'FAIL' if n in failed else 'PASS'}] {n}")
    if result.wasSuccessful():
        print(f"ALL {len(names)}/{len(names)} SENTINEL VERIFICATION TESTS PASSED.")
        sys.exit(0)
    sys.exit(1)
