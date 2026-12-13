"""Deterministic Verification & V2.0 Strict 17-Gate Audit Suite for BIO-21 Axon."""
from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

TESTS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(TESTS_DIR))

from axon_infra_engine import (
    BackupRestoreStatus,
    DeploymentVerification,
    HardwareProfile,
    assemble_infra_runbook_package,
    enforce_infra_change_and_secret_guard,
    profile_hardware_headroom_and_sizing,
    verify_clean_room_backup_and_restore,
    verify_live_readiness_and_commit_parity,
)


class TestAxonMIKHVerification(unittest.TestCase):
    def test_tc001_blocks_destructive_infra_without_human_approval_and_backup(self) -> None:
        res = enforce_infra_change_and_secret_guard(
            workspace_id="ws_axon_01",
            requested_action="delete_production_vm",
            runbook_config_snippets=["gcloud compute instances delete"],
            human_approved=False,
            pre_change_backup_verified=False,
        )
        self.assertFalse(res["permitted"])
        self.assertEqual(res["stop_code"], "STOP-02")
        self.assertEqual(res["status"], "BLOCKED_DESTRUCTIVE_INFRA_NO_APPROVAL_OR_BACKUP")

    def test_tc002_blocks_secret_leak_and_static_db_exposure_per_sec_126(self) -> None:
        res = enforce_infra_change_and_secret_guard(
            workspace_id="ws_axon_01",
            requested_action="deploy_nginx_config",
            runbook_config_snippets=["location / { serve_unified.db; }", "MASTER_KEY=abc123"],
            tls_enforced=True,
        )
        self.assertFalse(res["permitted"])
        self.assertEqual(res["stop_code"], "STOP-05")
        self.assertEqual(res["status"], "BLOCKED_SECRET_OR_STATIC_EXPOSURE_SEC_126")

    def test_tc003_blocks_missing_tls_on_production_config(self) -> None:
        res = enforce_infra_change_and_secret_guard(
            workspace_id="ws_axon_01",
            requested_action="update_reverse_proxy",
            runbook_config_snippets=["listen 80;"],
            tls_enforced=False,
        )
        self.assertFalse(res["permitted"])
        self.assertEqual(res["stop_code"], "STOP-05")
        self.assertIn("tls_not_enforced", res["matched_evidence"])

    def test_tc004_rejects_bloated_workload_exceeding_2gb_vm_ram_ceiling(self) -> None:
        hw = HardwareProfile("gcp_vm_2gb", total_ram_mb=1960.0, current_ram_used_mb=950.0, proposed_workload_ram_mb=850.0, total_disk_gb=50.0, used_disk_gb=20.0)
        res = profile_hardware_headroom_and_sizing(hw)
        self.assertFalse(res["sizing_approved"])
        self.assertEqual(res["status"], "REJECTED_EXCEEDS_HARDWARE_RAM_CEILING")
        self.assertTrue(res["route_to_bio19_cost_check"])

    def test_tc005_approves_right_sized_workload_within_ram_and_disk_headroom(self) -> None:
        hw = HardwareProfile("gcp_vm_2gb", total_ram_mb=1960.0, current_ram_used_mb=850.0, proposed_workload_ram_mb=250.0, total_disk_gb=50.0, used_disk_gb=22.0)
        res = profile_hardware_headroom_and_sizing(hw)
        self.assertTrue(res["sizing_approved"])
        self.assertEqual(res["status"], "HARDWARE_SIZING_AND_HEADROOM_HEALTHY")

    def test_tc006_flags_untested_or_stale_backup_restore_drill(self) -> None:
        b = BackupRestoreStatus("bkp_001", "a1b2c3", backup_age_hours=6.0, clean_room_restore_tested=False, restore_drill_age_days=90.0, restore_integrity_match=False)
        res = verify_clean_room_backup_and_restore(b)
        self.assertFalse(res["recoverable_verified"])
        self.assertEqual(res["status"], "BACKUP_RESTORE_UNVERIFIED_OR_STALE")

    def test_tc007_verifies_fresh_clean_room_backup_and_restore(self) -> None:
        b = BackupRestoreStatus("bkp_002", "deadbeef9876", backup_age_hours=4.0, clean_room_restore_tested=True, restore_drill_age_days=7.0, restore_integrity_match=True)
        res = verify_clean_room_backup_and_restore(b)
        self.assertTrue(res["recoverable_verified"])
        self.assertEqual(res["status"], "BACKUP_AND_CLEAN_ROOM_RESTORE_VERIFIED")

    def test_tc008_catches_live_to_repo_commit_parity_drift(self) -> None:
        dep = DeploymentVerification("4df2fa31", "1089f620", readiness_http_status=200, readiness_ready_flag=True, service_uptime_pct=99.95)
        res = verify_live_readiness_and_commit_parity(dep)
        self.assertFalse(res["deployed_verified"])
        self.assertEqual(res["status"], "DEPLOY_UNVERIFIED_PARITY_OR_READINESS_FAIL")

    def test_tc009_verifies_matching_live_readiness_and_commit_parity(self) -> None:
        dep = DeploymentVerification("4df2fa31", "4df2fa31", readiness_http_status=200, readiness_ready_flag=True, service_uptime_pct=99.98)
        res = verify_live_readiness_and_commit_parity(dep)
        self.assertTrue(res["deployed_verified"])
        self.assertEqual(res["status"], "LIVE_READINESS_AND_COMMIT_PARITY_VERIFIED")

    def test_tc010_end_to_end_infra_runbook_package_with_srt1_trace(self) -> None:
        pkg = assemble_infra_runbook_package(
            workspace_id="ws_axon_prod",
            requested_action="verify_production_deployment_health",
            runbook_config_snippets=["docker compose up -d", "tls 1.3 strict"],
            hw=HardwareProfile("gcp_vm_2gb", 1960.0, 900.0, 200.0, 50.0, 20.0),
            backup=BackupRestoreStatus("bkp_20261213", "f00dbabe1234", 3.5, True, 5.0, True),
            deployment=DeploymentVerification("4df2fa31", "4df2fa31", 200, True, 99.99),
            human_approved=True,
            tls_enforced=True,
        )
        self.assertEqual(pkg["final_status"], "INFRA_RUNBOOK_VERIFIED_HUMAN_GATED")
        self.assertEqual(pkg["human_gate"], "HUMAN_INFRA_OPERATOR_SIGN_OFF_REQUIRED")
        trace = pkg["srt1_reasoning_trace"]
        for k in ("thought_process", "decision_rationale", "rejected_alternatives", "continuity_anchors"):
            self.assertIn(k, trace)
            self.assertTrue(trace[k])

    def test_aud001_to_aud006_full_17_gate_verification(self) -> None:
        report_path = TESTS_DIR / "axon_verification_report.json"
        self.assertTrue(report_path.exists(), f"Missing verification report at {report_path}")
        report = json.loads(report_path.read_text(encoding="utf-8"))
        self.assertEqual(report["overall_status"], "PASS")
        modes = {r["mode"]: r for r in report["results"]}
        self.assertEqual((modes["MI"]["passed_count"], modes["MI"]["total_checks"]), (8, 8))
        self.assertEqual((modes["MKH"]["passed_count"], modes["MKH"]["total_checks"]), (11, 11))
        self.assertEqual((modes["MIKH"]["passed_count"], modes["MIKH"]["total_checks"]), (17, 17))


if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(TestAxonMIKHVerification)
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
    print(f"ALL {result.testsRun}/{result.testsRun} AXON VERIFICATION TESTS PASSED.")
