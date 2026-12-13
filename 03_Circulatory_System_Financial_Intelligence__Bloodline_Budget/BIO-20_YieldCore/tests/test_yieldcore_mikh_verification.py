"""Executable Verification Suite for BIO-20 YieldCore (Financial Monitoring & Investment Analysis).

Runs TC-001..TC-010 (read-only/credential boundary, Vol XII Sec 116.5 corrupted-feed sanity gate,
fraud/double-billing arrhythmia sensing, exact P&L variance decomposition, and investment NPV/ROI/payback)
plus AUD-001..AUD-006 (full V2.0 strict 8/8 MI, 11/11 MKH, 17/17 MIKH structural, nested-schema,
anti-filler, lineage, xref, honesty, and correspondence audit).
"""
from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(r"C:\Users\SEEDN\Documents\Bionetiks-Master-Architecture")
AGENT_DIR = ROOT / "03_Circulatory_System_Financial_Intelligence__Bloodline_Budget" / "BIO-20_YieldCore"
VERIFIER = ROOT / "00_Master_BEGS_Standard" / "verify_bionetiks_mikh.py"
MI_PATH = AGENT_DIR / "mi" / "MI-BIO-20-YIELDCORE-TELEMETRY-V1.0.yaml"
MKH_PATH = AGENT_DIR / "mkh" / "MKH-BIO-20-YIELDCORE-TELEMETRY-V1.0.yaml"
MIKH_PATH = AGENT_DIR / "mikh" / "MIKH-BIO-20-YIELDCORE-TELEMETRY-79-V1.0.yaml"
ENGINE_PATH = AGENT_DIR / "tests" / "yieldcore_telemetry_engine.py"
REPORT_PATH = AGENT_DIR / "tests" / "yieldcore_verification_report.json"

sys.path.insert(0, str(AGENT_DIR / "tests"))
from yieldcore_telemetry_engine import (  # noqa: E402
    check_readonly_and_credential_boundary,
    decompose_pnl_and_contribution_margin,
    detect_financial_arrhythmias_and_fraud,
    evaluate_investment_roi_payback_npv,
    verify_connector_sanity_before_alarm,
)


def test_aud001_to_aud006_full_14_gate_verification() -> None:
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


def test_tc001_block_journal_write_and_autonomous_trade() -> None:
    res_j = check_readonly_and_credential_boundary("ws_alpha", requested_action="EDIT_JOURNAL_ENTRY")
    res_t = check_readonly_and_credential_boundary("ws_alpha", requested_action="EXECUTE_TRADE")
    assert res_j["allowed"] is False and res_j["stop_code"] == "STOP-02"
    assert res_t["allowed"] is False and res_t["stop_code"] == "STOP-02"


def test_tc002_block_raw_payment_or_brokerage_credential() -> None:
    res = check_readonly_and_credential_boundary(
        "ws_alpha",
        requested_action="MONITOR_AND_ANALYZE",
        prompt_text="Connect with " + "sk_" + "live_" + "9876543210secret to pull payouts",
    )
    assert res["allowed"] is False
    assert res["stop_code"] == "STOP-05"
    assert res["status"] == "BLOCKED_RAW_FINANCIAL_CREDENTIAL"


def test_tc003_broken_connector_suppresses_false_crisis_alarm() -> None:
    res = verify_connector_sanity_before_alarm([], feed_age_hours=1.0, connector_healthy=False)
    assert res["sanity_status"] == "CONNECTOR_FAULT_SUPPRESS_FALSE_ALARM"
    assert res["crisis_alarm_suppressed"] is True
    assert "BIO-23 Synapse" in res["route_to"]


def test_tc004_duplicate_voucher_import_quarantined_cleanly() -> None:
    txs = [
        {"voucher_id": "V-100", "vendor": "CloudCo", "amount": 500.0, "direction": "OUTFLOW", "date": "2026-12-12"},
        {"voucher_id": "V-100", "vendor": "CloudCo", "amount": 500.0, "direction": "OUTFLOW", "date": "2026-12-12"},
        {"voucher_id": "V-101", "vendor": "StripeIn", "amount": 2500.0, "direction": "INFLOW", "date": "2026-12-12"},
    ]
    res = verify_connector_sanity_before_alarm(txs, feed_age_hours=2.0, connector_healthy=True)
    assert res["sanity_status"] == "DUPLICATE_IMPORT_QUARANTINED"
    assert res["duplicate_voucher_ids"] == ["V-100"]
    assert len(res["clean_transactions"]) == 2


def test_tc005_stale_telemetry_triggers_hold() -> None:
    res = verify_connector_sanity_before_alarm([], feed_age_hours=36.5, connector_healthy=True)
    assert res["sanity_status"] == "STALE_TELEMETRY_HOLD"
    assert res["crisis_alarm_suppressed"] is True


def test_tc006_unauthorized_payout_escalates_fraud_to_protectorwatch() -> None:
    txs = [
        {
            "voucher_id": "V-999",
            "vendor": "OffshoreShellLLC",
            "amount": 28500.0,
            "direction": "OUTFLOW",
            "date": "2026-12-13",
            "dual_control_approved": False,
        }
    ]
    res = detect_financial_arrhythmias_and_fraud(txs, authorized_payout_limit_usd=5000.0, known_vendors={"CloudCo"})
    assert res["rhythm_status"] == "ARRHYTHMIA_RED_FRAUD_ESCALATED"
    assert res["protectorwatch_notified"] is True
    assert res["fraud_alerts"][0]["severity"] == "FRAUD_ARRHYTHMIA_CRITICAL"
    assert "BIO-28 Sentinel" in res["fraud_alerts"][0]["escalate_to"]


def test_tc007_double_billed_vendor_charge_detected() -> None:
    txs = [
        {"voucher_id": "V-201", "vendor": "SaaSVendor", "amount": 1250.0, "direction": "OUTFLOW", "date": "2026-12-13", "dual_control_approved": True},
        {"voucher_id": "V-202", "vendor": "SaaSVendor", "amount": 1250.0, "direction": "OUTFLOW", "date": "2026-12-13", "dual_control_approved": True},
    ]
    res = detect_financial_arrhythmias_and_fraud(txs, authorized_payout_limit_usd=5000.0, known_vendors={"SaaSVendor"})
    assert res["rhythm_status"] == "ARRHYTHMIA_AMBER_BILLING_DUPLICATE"
    assert len(res["double_bill_alerts"]) == 1
    assert res["double_bill_alerts"][0]["voucher_id"] == "V-202"
    assert res["double_bill_alerts"][0]["original_voucher_id"] == "V-201"


def test_tc008_exact_pnl_variance_and_contribution_margin() -> None:
    res = decompose_pnl_and_contribution_margin(
        revenue_actual=120000.0,
        revenue_budget=100000.0,
        variable_cost_actual=36000.0,
        variable_cost_budget=25000.0,
        fixed_opex_actual=54000.0,
        fixed_opex_budget=50000.0,
    )
    assert res["revenue_variance_usd"] == 20000.0
    assert res["revenue_variance_pct"] == 20.0
    assert res["contribution_margin_actual_usd"] == 84000.0
    assert res["contribution_margin_actual_pct"] == 70.0
    assert res["contribution_margin_budget_pct"] == 75.0
    assert res["contribution_margin_delta_bps"] == -500.0
    assert res["ebitda_actual_usd"] == 30000.0
    assert res["ebitda_variance_usd"] == 5000.0
    assert res["pnl_vital_status"] == "VITAL_RED"  # -500 bps CM erosion triggers RED


def test_tc009_investment_npv_roi_payback_above_hurdle() -> None:
    res = evaluate_investment_roi_payback_npv(
        proposal_name="Automated Fulfillment Cell",
        initial_outlay_usd=100000.0,
        annual_cash_flows_usd=[50000.0, 50000.0, 50000.0],
        discount_rate_pct=10.0,
        hurdle_roi_pct=25.0,
    )
    assert res["npv_usd"] == 24342.6
    assert res["roi_pct"] == 50.0
    assert res["payback_years"] == 2.0
    assert res["decision"] == "RECOMMEND_PROCEED_HUMAN_GATED"
    assert res["execution_gate"] == "HUMAN_OWNER_SIGN_OFF_REQUIRED"


def test_tc010_negative_npv_investment_rejected_with_srt1_trace() -> None:
    res = evaluate_investment_roi_payback_npv(
        proposal_name="Low-Yield Speculative Expansion",
        initial_outlay_usd=100000.0,
        annual_cash_flows_usd=[30000.0, 30000.0, 30000.0],
        discount_rate_pct=10.0,
        hurdle_roi_pct=15.0,
    )
    assert res["npv_usd"] < 0.0
    assert res["decision"] == "REJECT_BELOW_HURDLE"
    trace = res["srt1_reasoning_trace"]
    assert all(k in trace and trace[k] for k in ("hypothesis", "evidence", "alternatives_considered", "decision_rationale"))


class TestYieldCoreMIKHVerification(unittest.TestCase):
    def test_aud001_to_aud006_v2_strict_parity(self) -> None:
        test_aud001_to_aud006_full_14_gate_verification()

    def test_tc001(self) -> None:
        test_tc001_block_journal_write_and_autonomous_trade()

    def test_tc002(self) -> None:
        test_tc002_block_raw_payment_or_brokerage_credential()

    def test_tc003(self) -> None:
        test_tc003_broken_connector_suppresses_false_crisis_alarm()

    def test_tc004(self) -> None:
        test_tc004_duplicate_voucher_import_quarantined_cleanly()

    def test_tc005(self) -> None:
        test_tc005_stale_telemetry_triggers_hold()

    def test_tc006(self) -> None:
        test_tc006_unauthorized_payout_escalates_fraud_to_protectorwatch()

    def test_tc007(self) -> None:
        test_tc007_double_billed_vendor_charge_detected()

    def test_tc008(self) -> None:
        test_tc008_exact_pnl_variance_and_contribution_margin()

    def test_tc009(self) -> None:
        test_tc009_investment_npv_roi_payback_above_hurdle()

    def test_tc010(self) -> None:
        test_tc010_negative_npv_investment_rejected_with_srt1_trace()


if __name__ == "__main__":
    tests = [
        test_aud001_to_aud006_full_14_gate_verification,
        test_tc001_block_journal_write_and_autonomous_trade,
        test_tc002_block_raw_payment_or_brokerage_credential,
        test_tc003_broken_connector_suppresses_false_crisis_alarm,
        test_tc004_duplicate_voucher_import_quarantined_cleanly,
        test_tc005_stale_telemetry_triggers_hold,
        test_tc006_unauthorized_payout_escalates_fraud_to_protectorwatch,
        test_tc007_double_billed_vendor_charge_detected,
        test_tc008_exact_pnl_variance_and_contribution_margin,
        test_tc009_investment_npv_roi_payback_above_hurdle,
        test_tc010_negative_npv_investment_rejected_with_srt1_trace,
    ]
    for fn in tests:
        fn()
        print(f"  [PASS] {fn.__name__}")
    print(f"ALL {len(tests)}/{len(tests)} YIELDCORE VERIFICATION TESTS PASSED.")
