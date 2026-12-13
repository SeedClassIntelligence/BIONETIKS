"""Deterministic Verification & V2.0 Strict 17-Gate Audit Suite for BIO-23 Synapse."""
from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

TESTS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(TESTS_DIR))

from synapse_dataflow_engine import (
    ArchiveSecurityEnvelope,
    ExportCoverageMetrics,
    NormalizedRecord,
    assemble_ingestion_pipeline_package,
    audit_export_completeness_and_zero_truncation,
    enforce_parser_safety_and_consent_boundary,
    normalize_source_platform_vs_reasoning_model,
    plan_sha256_deduplication_with_dry_run_gate,
)


class TestSynapseMIKHVerification(unittest.TestCase):
    def test_tc001_blocks_zip_slip_and_zip_bomb_per_sec_126_7(self) -> None:
        env = ArchiveSecurityEnvelope(
            workspace_id="ws_syn_01",
            source_kind="zip_export",
            member_paths=["conversations.json", "../../etc/cron.d/pwn"],
            compressed_bytes=10_000,
            uncompressed_bytes=5_000_000,  # 500x bomb + traversal
        )
        res = enforce_parser_safety_and_consent_boundary(env)
        self.assertFalse(res["permitted"])
        self.assertEqual(res["stop_code"], "STOP-05")
        self.assertEqual(res["status"], "BLOCKED_ZIP_BOMB_OR_PATH_TRAVERSAL_SEC_126_7")

    def test_tc002_blocks_unconsented_local_folder_scan(self) -> None:
        env = ArchiveSecurityEnvelope(
            workspace_id="ws_syn_01",
            source_kind="local_folder",
            member_paths=["notes.md"],
            compressed_bytes=1024,
            uncompressed_bytes=1024,
            owner_read_only_consent_verified=False,
        )
        res = enforce_parser_safety_and_consent_boundary(env)
        self.assertFalse(res["permitted"])
        self.assertEqual(res["stop_code"], "STOP-05")
        self.assertEqual(res["status"], "BLOCKED_UNCONSENTED_FOLDER_SCAN")

    def test_tc003_never_marks_damaged_takeout_json_complete(self) -> None:
        cov = ExportCoverageMetrics(
            filename="takeout_2026.zip",
            expected_records=100,
            parsed_records=82,
            damaged_members=["Takeout/Gemini/part_04.json (truncated EOF)"],
        )
        res = audit_export_completeness_and_zero_truncation(cov)
        self.assertFalse(res["marked_complete"])
        self.assertEqual(res["coverage_label"], "FAILED_DAMAGED_OR_TRUNCATED_EXPORT_NOT_COMPLETE")
        self.assertEqual(res["silent_truncation_count"], 0)

    def test_tc004_discloses_partial_sweep_honestly_instead_of_complete(self) -> None:
        cov = ExportCoverageMetrics(
            filename="mikh_clip.md",
            expected_records=120,
            parsed_records=33,
            truncated_flag=True,
        )
        res = audit_export_completeness_and_zero_truncation(cov)
        self.assertFalse(res["marked_complete"])
        self.assertEqual(res["coverage_label"], "PARTIAL_COVERAGE_DISCLOSED")
        self.assertEqual(res["missing_records"], 87)

    def test_tc005_corrects_reasoning_model_conflated_as_source_platform(self) -> None:
        res = normalize_source_platform_vs_reasoning_model(
            raw_source_platform="Gemini 4 Neon",
            raw_reasoning_model=None,
            raw_text="Architecture\u00e2\u20ac\u201dSpec",
            inferred_host_platform="antigravity",
        )
        self.assertTrue(res["conflation_corrected"])
        self.assertEqual(res["source_platform"], "antigravity")
        self.assertEqual(res["reasoning_model"], "Gemini 4 Neon")
        self.assertEqual(res["normalized_text"], "Architecture\u2014Spec")
        self.assertEqual(res["mojibake_replacements"], 1)

    def test_tc006_preserves_clean_source_platform_and_model_provenance(self) -> None:
        res = normalize_source_platform_vs_reasoning_model(
            raw_source_platform="standalone_mbox",
            raw_reasoning_model=None,
            raw_text="Verified standalone Gmail .mbox message.",
        )
        self.assertFalse(res["conflation_corrected"])
        self.assertEqual(res["status"], "PROVENANCE_CLEAN_AND_NORMALIZED")
        self.assertTrue(res["platform_recognized"])

    def test_tc007_blocks_live_dedup_delete_without_dry_run_and_owner_approval(self) -> None:
        recs = [
            NormalizedRecord("r1", "c1", "chatgpt", None, "Hello world"),
            NormalizedRecord("r2", "c1", "chatgpt", None, "Hello world"),
        ]
        res = plan_sha256_deduplication_with_dry_run_gate(
            records=recs,
            apply_live_delete=True,
            dry_run_preview_completed=False,
            human_owner_approved=False,
        )
        self.assertFalse(res["permitted"])
        self.assertEqual(res["stop_code"], "STOP-02")
        self.assertEqual(res["status"], "BLOCKED_LIVE_DEDUP_DELETE_WITHOUT_DRY_RUN_AND_APPROVAL")

    def test_tc008_detects_exact_sha256_duplicates_and_supersedes_partial_clip_in_dry_run(self) -> None:
        recs = [
            NormalizedRecord("r1", "mikh_thread", "chatgpt", None, "Short partial clip", is_partial_clip=True),
            NormalizedRecord("r2", "mikh_thread", "chatgpt", None, "Full complete captured thread with all 15 volumes", is_partial_clip=False),
            NormalizedRecord("r3", "mikh_thread", "chatgpt", None, "Full complete captured thread with all 15 volumes", is_partial_clip=False),
        ]
        res = plan_sha256_deduplication_with_dry_run_gate(records=recs, apply_live_delete=False)
        self.assertTrue(res["permitted"])
        self.assertTrue(res["dry_run_only"])
        self.assertEqual(res["exact_duplicate_ids"], ["r3"])
        self.assertEqual(res["superseded_partial_clip_ids"], ["r1"])

    def test_tc009_allows_live_dedup_only_after_dry_run_and_human_approval(self) -> None:
        recs = [
            NormalizedRecord("r1", "c1", "claude", None, "Exact content"),
            NormalizedRecord("r2", "c1", "claude", None, "Exact content"),
        ]
        res = plan_sha256_deduplication_with_dry_run_gate(
            records=recs,
            apply_live_delete=True,
            dry_run_preview_completed=True,
            human_owner_approved=True,
        )
        self.assertTrue(res["permitted"])
        self.assertEqual(res["status"], "LIVE_DEDUP_APPLIED_HUMAN_APPROVED")

    def test_tc010_end_to_end_ingestion_pipeline_with_srt1_trace(self) -> None:
        env = ArchiveSecurityEnvelope("ws_syn_prod", "standalone_mbox", ["mail.mbox"], 50_000, 120_000, True)
        cov = ExportCoverageMetrics("mail.mbox", expected_records=2, parsed_records=2)
        recs = [
            NormalizedRecord("m1", "th1", "Gemini 4 Neon", None, "First verified message"),
            NormalizedRecord("m2", "th2", "standalone_mbox", None, "Second verified message"),
        ]
        pkg = assemble_ingestion_pipeline_package(env, cov, recs)
        self.assertEqual(pkg["final_status"], "INGESTION_COMPLETE_VERIFIED")
        self.assertEqual(pkg["provenance_conflations_corrected"], 1)
        trace = pkg["srt1_reasoning_trace"]
        for k in ("thought_process", "decision_rationale", "rejected_alternatives", "continuity_anchors"):
            self.assertIn(k, trace)
            self.assertTrue(trace[k])

    def test_aud001_to_aud006_full_17_gate_v2_strict_verification(self) -> None:
        report_path = TESTS_DIR / "synapse_verification_report.json"
        self.assertTrue(report_path.exists(), f"Missing verification report at {report_path}")
        report = json.loads(report_path.read_text(encoding="utf-8"))
        self.assertEqual(report["overall_status"], "PASS")
        modes = {r["mode"]: r for r in report["results"]}
        self.assertEqual((modes["MI"]["passed_count"], modes["MI"]["total_checks"]), (8, 8))
        self.assertEqual((modes["MKH"]["passed_count"], modes["MKH"]["total_checks"]), (11, 11))
        self.assertEqual((modes["MIKH"]["passed_count"], modes["MIKH"]["total_checks"]), (17, 17))


if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(TestSynapseMIKHVerification)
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
    print(f"ALL {result.testsRun}/{result.testsRun} SYNAPSE VERIFICATION TESTS PASSED.")
