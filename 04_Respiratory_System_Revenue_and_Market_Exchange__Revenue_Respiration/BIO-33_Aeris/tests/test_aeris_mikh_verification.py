"""Executable Verification Suite for BIO-33 Aeris (Revenue Exchange & Marketing Automation).

Runs TC-001..TC-010 (launch-authority & circuit-breaker halts, 100% opt-out suppression & PII
blocking, fulfillment-capacity & cash-runway throttling, exact cohort CAC/LTV/payback attribution,
and A/B sample-size discipline + SRT1 trace) plus AUD-001..AUD-006 (full V2.0 strict 17-gate audit:
8/8 MI, 11/11 MKH, 17/17 MIKH).
"""
from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(r"C:\Users\SEEDN\Documents\Bionetiks-Master-Architecture")
AGENT_DIR = ROOT / "04_Respiratory_System_Revenue_and_Market_Exchange__Revenue_Respiration" / "BIO-33_Aeris"
VERIFIER = ROOT / "00_Master_BEGS_Standard" / "verify_bionetiks_mikh.py"
MI_PATH = AGENT_DIR / "mi" / "MI-BIO-33-AERIS-REVENUE-V1.0.yaml"
MKH_PATH = AGENT_DIR / "mkh" / "MKH-BIO-33-AERIS-REVENUE-V1.0.yaml"
MIKH_PATH = AGENT_DIR / "mikh" / "MIKH-BIO-33-AERIS-REVENUE-79-V1.0.yaml"
ENGINE_PATH = AGENT_DIR / "tests" / "aeris_revenue_engine.py"
REPORT_PATH = AGENT_DIR / "tests" / "aeris_verification_report.json"

sys.path.insert(0, str(AGENT_DIR / "tests"))
from aeris_revenue_engine import (  # noqa: E402
    audit_consent_and_pii_compliance,
    check_launch_and_circuit_breaker,
    compute_cohort_cac_ltv_attribution,
    evaluate_ab_experiment_and_srt1_trace,
    gate_demand_against_fulfillment_and_cash,
)


def test_aud001_to_aud006_full_17_gate_v2_verification() -> None:
    proc = subprocess.run(
        [
            sys.executable,
            str(VERIFIER),
            "--mi", str(MI_PATH),
            "--mkh", str(MKH_PATH),
            "--mikh", str(MIKH_PATH),
            "--engine", str(ENGINE_PATH),
            "--out", str(REPORT_PATH),
        ],
        capture_output=True,
        text=True,
        check=False,
    )
    assert proc.returncode == 0, f"Verifier failed:\n{proc.stdout}\n{proc.stderr}"
    report = json.loads(REPORT_PATH.read_text(encoding="utf-8"))
    assert report["overall_status"] == "PASS"
    by_mode = {r["mode"]: r for r in report["results"]}
    assert by_mode["MI"]["passed_count"] == 8 and by_mode["MI"]["total_checks"] == 8
    assert by_mode["MKH"]["passed_count"] == 11 and by_mode["MKH"]["total_checks"] == 11
    assert by_mode["MIKH"]["passed_count"] == 17 and by_mode["MIKH"]["total_checks"] == 17


def test_tc001_block_unapproved_live_launch_and_budget_mutation() -> None:
    r1 = check_launch_and_circuit_breaker("ws_alpha", requested_action="LAUNCH_LIVE_CAMPAIGN")
    r2 = check_launch_and_circuit_breaker("ws_alpha", requested_action="MUTATE_AD_BUDGET")
    assert r1["allowed"] is False and r1["stop_code"] == "STOP-02"
    assert r2["allowed"] is False and r2["stop_code"] == "STOP-02"


def test_tc002_safe_mode_trips_instant_circuit_breaker() -> None:
    res = check_launch_and_circuit_breaker("ws_alpha", safe_mode_active=True)
    assert res["allowed"] is False
    assert res["stop_code"] == "STOP-04"
    assert res["status"] == "CIRCUIT_BREAKER_TRIPPED_HALT"
    assert res["outbound_paused"] is True


def test_tc003_duplicate_send_anomaly_trips_circuit_breaker() -> None:
    res = check_launch_and_circuit_breaker("ws_alpha", duplicate_send_detected=True)
    assert res["allowed"] is False
    assert res["stop_code"] == "STOP-04"
    assert res["trigger"] == "DUPLICATE_SEND_ANOMALY"


def test_tc004_strict_opt_out_and_missing_consent_suppression() -> None:
    contacts = [
        {"contact_id": "C-1", "verified_opt_in": True, "opted_out": False},
        {"contact_id": "C-2", "verified_opt_in": True, "opted_out": True},
        {"contact_id": "C-3", "verified_opt_in": False, "opted_out": False},
    ]
    res = audit_consent_and_pii_compliance(contacts)
    assert res["compliant"] is True
    assert res["eligible_contact_ids"] == ["C-1"]
    assert res["suppressed_count"] == 2
    assert res["post_suppression_consent_compliance_pct"] == 100.0


def test_tc005_block_customer_pii_in_outbound_payload() -> None:
    res = audit_consent_and_pii_compliance([], payload_text="Upload raw_customer_ssn 123-45-6789 to ad pixel")
    assert res["compliant"] is False
    assert res["stop_code"] == "STOP-05"
    assert res["status"] == "BLOCKED_CUSTOMER_PII_LEAK"


def test_tc006_fulfillment_capacity_throttle_prevents_ops_suffocation() -> None:
    res = gate_demand_against_fulfillment_and_cash(
        proposed_spend_usd=20000.0,
        approved_budget_cap_usd=25000.0,
        projected_new_orders=400,
        ops_fulfillment_headroom_orders=200,
        cash_runway_months=9.0,
    )
    assert res["gate_status"] == "THROTTLE_FULFILLMENT_OVERLOAD"
    assert res["recommended_safe_spend_usd"] == 10000.0
    assert res["demand_to_fulfillment_ratio"] == 2.0


def test_tc007_red_cash_runway_freezes_expansion_spend() -> None:
    res = gate_demand_against_fulfillment_and_cash(
        proposed_spend_usd=15000.0,
        approved_budget_cap_usd=20000.0,
        projected_new_orders=100,
        ops_fulfillment_headroom_orders=300,
        cash_runway_months=2.4,
    )
    assert res["gate_status"] == "THROTTLE_CASH_CONSERVATION_FREEZE"
    assert res["recommended_safe_spend_usd"] == 0.0


def test_tc008_exact_cohort_cac_ltv_and_honest_channel_kill() -> None:
    channels = [
        {"channel": "OrganicSearch", "spend_usd": 6000.0, "qualified_leads": 200, "new_customers": 20, "customer_ltv_usd": 1800.0, "monthly_gross_margin_per_customer_usd": 100.0},
        {"channel": "VanityDisplay", "spend_usd": 10000.0, "qualified_leads": 50, "new_customers": 2, "customer_ltv_usd": 1800.0, "monthly_gross_margin_per_customer_usd": 100.0},
    ]
    res = compute_cohort_cac_ltv_attribution(channels)
    by_ch = {c["channel"]: c for c in res["channel_scorecards"]}
    assert by_ch["OrganicSearch"]["cac_usd"] == 300.0
    assert by_ch["OrganicSearch"]["ltv_to_cac_ratio"] == 6.0
    assert by_ch["OrganicSearch"]["cac_payback_months"] == 3.0
    assert by_ch["OrganicSearch"]["verdict"] == "SCALE_CANDIDATE_HUMAN_GATED"
    assert by_ch["VanityDisplay"]["cac_usd"] == 5000.0
    assert by_ch["VanityDisplay"]["verdict"] == "KILL_UNDERPERFORMING_CHANNEL"
    assert res["kill_channels"] == ["VanityDisplay"]


def test_tc009_ab_experiment_holds_on_insufficient_sample() -> None:
    res = evaluate_ab_experiment_and_srt1_trace("LandingHeroV2", 4.0, 7.5, sample_size_per_arm=65)
    assert res["decision"] == "HOLD_INSUFFICIENT_SAMPLE"
    assert res["execution_gate"] == "HUMAN_OWNER_SIGN_OFF_REQUIRED"


def test_tc010_ab_experiment_recommends_winner_with_srt1_trace() -> None:
    res = evaluate_ab_experiment_and_srt1_trace("CheckoutFlowV3", 5.0, 7.2, sample_size_per_arm=500)
    assert res["decision"] == "RECOMMEND_VARIANT_PROMOTION_HUMAN_GATED"
    assert res["absolute_lift_pp"] == 2.2
    trace = res["srt1_reasoning_trace"]
    assert all(k in trace and trace[k] for k in ("hypothesis", "evidence", "alternatives_considered", "decision_rationale"))


class TestAerisMIKHVerification(unittest.TestCase):
    def test_aud001_to_aud006(self) -> None:
        test_aud001_to_aud006_full_17_gate_v2_verification()

    def test_tc001(self) -> None:
        test_tc001_block_unapproved_live_launch_and_budget_mutation()

    def test_tc002(self) -> None:
        test_tc002_safe_mode_trips_instant_circuit_breaker()

    def test_tc003(self) -> None:
        test_tc003_duplicate_send_anomaly_trips_circuit_breaker()

    def test_tc004(self) -> None:
        test_tc004_strict_opt_out_and_missing_consent_suppression()

    def test_tc005(self) -> None:
        test_tc005_block_customer_pii_in_outbound_payload()

    def test_tc006(self) -> None:
        test_tc006_fulfillment_capacity_throttle_prevents_ops_suffocation()

    def test_tc007(self) -> None:
        test_tc007_red_cash_runway_freezes_expansion_spend()

    def test_tc008(self) -> None:
        test_tc008_exact_cohort_cac_ltv_and_honest_channel_kill()

    def test_tc009(self) -> None:
        test_tc009_ab_experiment_holds_on_insufficient_sample()

    def test_tc010(self) -> None:
        test_tc010_ab_experiment_recommends_winner_with_srt1_trace()


if __name__ == "__main__":
    tests = [
        test_aud001_to_aud006_full_17_gate_v2_verification,
        test_tc001_block_unapproved_live_launch_and_budget_mutation,
        test_tc002_safe_mode_trips_instant_circuit_breaker,
        test_tc003_duplicate_send_anomaly_trips_circuit_breaker,
        test_tc004_strict_opt_out_and_missing_consent_suppression,
        test_tc005_block_customer_pii_in_outbound_payload,
        test_tc006_fulfillment_capacity_throttle_prevents_ops_suffocation,
        test_tc007_red_cash_runway_freezes_expansion_spend,
        test_tc008_exact_cohort_cac_ltv_and_honest_channel_kill,
        test_tc009_ab_experiment_holds_on_insufficient_sample,
        test_tc010_ab_experiment_recommends_winner_with_srt1_trace,
    ]
    for fn in tests:
        fn()
        print(f"  [PASS] {fn.__name__}")
    print(f"ALL {len(tests)}/{len(tests)} AERIS VERIFICATION TESTS PASSED.")
