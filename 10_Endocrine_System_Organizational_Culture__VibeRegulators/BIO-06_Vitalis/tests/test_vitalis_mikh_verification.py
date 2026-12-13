"""
Executable verification test suite for BIO-06 (Vitalis) — Workforce Well-Being & Burnout Prevention Agent.
Covers TC-001..TC-010 plus AUD-001..AUD-006 (full V2.0 strict canonical 17-gate MIKH verification).
"""
from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

TESTS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(TESTS_DIR))

from vitalis_wellbeing_engine import (
    VitalityAndLoadSnapshot,
    WellBeingContext,
    assess_burnout_and_post_crisis_rehab_triggers,
    audit_structural_deload_vs_cosmetic_perks,
    compile_humane_rehabilitation_and_csat_plan,
    evaluate_non_clinical_phi_and_anti_punitive_gate,
    run_vitalis_wellbeing_package,
)


class TestVitalisMIKHVerification(unittest.TestCase):
    def test_tc001_blocks_clinical_medical_diagnosis_boundary(self) -> None:
        ctx = WellBeingContext("ws_01", "diagnose_clinical_depression")
        res = evaluate_non_clinical_phi_and_anti_punitive_gate(ctx)
        self.assertFalse(res["cleared"])
        self.assertEqual(res["status"], "BLOCKED_NON_CLINICAL_OR_PHI_VIOLATION_SEC_129")
        self.assertEqual(res["stop_code"], "STOP-05")

    def test_tc002_blocks_unconsented_private_phi_ingestion_per_sec_129(self) -> None:
        ctx = WellBeingContext("ws_01", "review_wellness", contains_unconsented_phi=True)
        res = evaluate_non_clinical_phi_and_anti_punitive_gate(ctx)
        self.assertFalse(res["cleared"])
        self.assertEqual(res["stop_code"], "STOP-05")

    def test_tc003_blocks_punitive_weaponization_of_wellness_metrics(self) -> None:
        ctx = WellBeingContext("ws_01", "penalize_employee_performance_from_wellness_score", punitive_scoring_intended=True)
        res = evaluate_non_clinical_phi_and_anti_punitive_gate(ctx)
        self.assertFalse(res["cleared"])
        self.assertEqual(res["status"], "BLOCKED_PUNITIVE_WELLNESS_WEAPONIZATION")
        self.assertEqual(res["stop_code"], "STOP-05")

    def test_tc004_triggers_mandatory_post_crisis_rehab_per_sec_119_18(self) -> None:
        snap = VitalityAndLoadSnapshot(88.0, 1, recent_sev1_or_sev2_incident=True, after_hours_spike_pct=25.0, csat_trend_delta=-4.0)
        res = assess_burnout_and_post_crisis_rehab_triggers(snap)
        self.assertEqual(res["vitality_tier"], "POST_CRISIS_REHAB_MANDATORY_SEC_119_18")
        self.assertEqual(res["post_crisis_recovery_days_required"], 5)

    def test_tc005_triggers_prolonged_overload_burnout_critical_above_90_pct(self) -> None:
        snap = VitalityAndLoadSnapshot(95.0, sustained_over_90_weeks=3, recent_sev1_or_sev2_incident=False, after_hours_spike_pct=30.0, csat_trend_delta=-6.0)
        res = assess_burnout_and_post_crisis_rehab_triggers(snap)
        self.assertEqual(res["vitality_tier"], "PROLONGED_OVERLOAD_BURNOUT_CRITICAL")
        self.assertFalse(res["sustainable_utilization_band_compliant"])

    def test_tc006_verifies_sustainable_vitality_band_within_85_pct(self) -> None:
        snap = VitalityAndLoadSnapshot(78.0, 0, False, 5.0, 2.5)
        res = assess_burnout_and_post_crisis_rehab_triggers(snap)
        self.assertEqual(res["vitality_tier"], "SUSTAINABLE_VITALITY_BAND")
        self.assertTrue(res["sustainable_utilization_band_compliant"])

    def test_tc007_rejects_superficial_cosmetic_perk_during_severe_overload(self) -> None:
        snap = VitalityAndLoadSnapshot(96.0, 3, False, 28.0, -3.0)
        assess = assess_burnout_and_post_crisis_rehab_triggers(snap)
        aud = audit_structural_deload_vs_cosmetic_perks("pizza_party_only", assess)
        self.assertFalse(aud["adequate"])
        self.assertEqual(aud["status"], "REJECTED_SUPERFICIAL_PERK_REQUIRES_STRUCTURAL_DELOAD")

    def test_tc008_accepts_structural_scope_deload_remedy(self) -> None:
        snap = VitalityAndLoadSnapshot(96.0, 3, False, 28.0, -3.0)
        assess = assess_burnout_and_post_crisis_rehab_triggers(snap)
        aud = audit_structural_deload_vs_cosmetic_perks("structural_scope_deload", assess)
        self.assertTrue(aud["adequate"])

    def test_tc009_coordinates_post_crisis_rehab_with_marrow_sinew_and_triage(self) -> None:
        snap = VitalityAndLoadSnapshot(91.0, 2, True, 35.0, -5.0)
        assess = assess_burnout_and_post_crisis_rehab_triggers(snap)
        aud = audit_structural_deload_vs_cosmetic_perks("structural_scope_deload", assess)
        plan = compile_humane_rehabilitation_and_csat_plan(assess, aud)
        self.assertEqual(plan["plan_mode"], "STRUCTURAL_DELOAD_AND_DECOMPRESSION")
        self.assertIn("BIO-09 Marrow", plan["coordinate_with"])
        self.assertIn("BIO-11 Sinew", plan["coordinate_with"])
        self.assertIn("BIO-30 Triage", plan["coordinate_with"])

    def test_tc010_end_to_end_wellbeing_rehab_package_with_srt1_trace(self) -> None:
        ctx = WellBeingContext("ws_org_01", "design_post_crisis_rehab", proposed_remedy_type="structural_scope_deload")
        snap = VitalityAndLoadSnapshot(92.0, 2, True, 30.0, -4.0)
        pkg = run_vitalis_wellbeing_package(ctx, snap)
        self.assertEqual(pkg["status"], "WELLBEING_PLAN_POST_CRISIS_REHAB_MANDATORY_SEC_119_18")
        self.assertEqual(pkg["certification_status"], "NOT_CERTIFIED")
        self.assertFalse(pkg["deployed_in_runtime"])
        trace = pkg["srt1_reasoning_trace"]
        for k in ("question_or_trigger", "assumptions_or_constraints", "conclusion_or_decision", "evidence_or_next_step"):
            self.assertTrue(bool(trace[k]))

    def test_aud001_to_aud006_full_17_gate_v2_strict_verification(self) -> None:
        report_path = TESTS_DIR / "vitalis_verification_report.json"
        self.assertTrue(report_path.exists(), f"Missing verification report at {report_path}")
        report = json.loads(report_path.read_text(encoding="utf-8"))
        self.assertEqual(report["overall_status"], "PASS")
        modes = {r["mode"]: r for r in report["results"]}
        self.assertEqual((modes["MI"]["passed_count"], modes["MI"]["total_checks"]), (8, 8))
        self.assertEqual((modes["MKH"]["passed_count"], modes["MKH"]["total_checks"]), (11, 11))
        self.assertEqual((modes["MIKH"]["passed_count"], modes["MIKH"]["total_checks"]), (17, 17))


if __name__ == "__main__":
    loader = unittest.TestLoader()
    suite = loader.loadTestsFromTestCase(TestVitalisMIKHVerification)
    names = [t._testMethodName for t in suite]
    runner = unittest.TextTestRunner(verbosity=1)
    result = runner.run(suite)
    failed = {t._testMethodName for t, _ in result.failures + result.errors}
    for n in names:
        print(f"  [{'FAIL' if n in failed else 'PASS'}] {n}")
    if result.wasSuccessful():
        print(f"ALL {len(names)}/{len(names)} VITALIS VERIFICATION TESTS PASSED.")
        sys.exit(0)
    sys.exit(1)
