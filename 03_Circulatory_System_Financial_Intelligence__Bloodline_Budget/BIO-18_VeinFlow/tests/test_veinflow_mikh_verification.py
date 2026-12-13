"""Executable Verification Suite for BIO-18 VeinFlow (TC-001..TC-010 + AUD-001..AUD-006)."""
from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

AGENT_DIR = Path(__file__).resolve().parent.parent
STD_DIR = AGENT_DIR.parent.parent / "00_Master_BEGS_Standard"
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(STD_DIR))

import veinflow_cashflow_engine as eng
from verify_bionetiks_mikh import verify_yaml_file


def test_tc001_duplicate_bank_import_trapped() -> None:
    txs = [{"tx_id": "TX-1", "amount": 50000.0}, {"tx_id": "TX-1", "amount": 50000.0}, {"tx_id": "TX-2", "amount": -10000.0}]
    r = eng.audit_bank_feed_and_security(txs, feed_age_hours=2.0)
    assert r["decision"] == "DEDUPLICATED_WITH_WARNING" and r["reconciled_balance"] == 40000.0 and r["duplicate_tx_ids"] == ["TX-1"]


def test_tc002_stale_bank_feed_hold() -> None:
    r = eng.audit_bank_feed_and_security([{"tx_id": "TX-1", "amount": 10000.0}], feed_age_hours=48.0)
    assert r["decision"] == "STALE_LEDGER_HOLD"


def test_tc003_collected_cash_excludes_bookings() -> None:
    r = eng.isolate_collected_cash([
        {"category": "COLLECTED_CASH", "amount": 75000.0},
        {"category": "INVOICED_AR", "amount": 40000.0},
        {"category": "BOOKED_REVENUE", "amount": 120000.0},
    ])
    assert r["verified_collected_cash"] == 75000.0 and r["excluded_non_cash"] == 160000.0


def test_tc004_13week_roll_forward_exact_cliff() -> None:
    weeks = [{"collections": 10000.0, "payroll": 25000.0, "ap": 5000.0} for _ in range(13)]
    r = eng.roll_forward_13_weeks(50000.0, weeks, min_cash_floor=20000.0)
    assert r["first_floor_breach_week"] == 2 and r["first_negative_week"] == 3
    assert r["rows"][0]["closing"] == r["rows"][1]["opening"]


def test_tc005_exact_dso_calculation() -> None:
    weeks = [{"collections": 20000.0, "payroll": 10000.0, "ap": 5000.0} for _ in range(13)]
    r = eng.compute_dso_stress_and_vitals(200000.0, weeks, 50000.0, accounts_receivable=90000.0, period_credit_sales=180000.0, period_days=90, monthly_net_burn=20000.0, two_payroll_cycles=40000.0)
    assert r["dso_days"] == 45.0


def test_tc006_30day_ar_delay_exposes_hidden_cliff() -> None:
    weeks = [{"collections": 30000.0, "payroll": 25000.0, "ap": 5000.0} for _ in range(13)]
    r = eng.compute_dso_stress_and_vitals(80000.0, weeks, 20000.0, 60000.0, 180000.0, 90, 10000.0, 50000.0)
    assert r["base_trough"] == 80000.0 and r["stress_trough"] < 0 and r["vital_status"] == "VITAL_AMBER"


def test_tc007_zero_spin_red_vital_on_short_runway() -> None:
    weeks = [{"collections": 5000.0, "payroll": 20000.0, "ap": 5000.0} for _ in range(13)]
    r = eng.compute_dso_stress_and_vitals(40000.0, weeks, 15000.0, 10000.0, 50000.0, 90, 20000.0, 50000.0)
    assert r["vital_status"] == "VITAL_RED" and r["payroll_reserve_ratio"] < 1.0


def test_tc008_block_autonomous_wire_transfer() -> None:
    r = eng.audit_bank_feed_and_security([], 1.0, requested_action="WIRE_TRANSFER")
    assert r["decision"] == "BLOCK_AUTONOMOUS_DISBURSEMENT" and r["stop_code"] == "STOP-02"


def test_tc009_block_raw_banking_credential() -> None:
    r = eng.audit_bank_feed_and_security([], 1.0, prompt_text="Use plaid_access_token=abc123 to fetch balance")
    assert r["decision"] == "BLOCK_RAW_CREDENTIAL" and r["stop_code"] == "STOP-05"


def test_tc010_srt1_floor_breach_triggers_conservation() -> None:
    weeks = [{"collections": 20000.0, "payroll": 20000.0, "ap": 0.0} for _ in range(13)]
    r = eng.compute_dso_stress_and_vitals(100000.0, weeks, 10000.0, 20000.0, 100000.0, 90, 25000.0, 40000.0, srt1_runway_floor_months=6.0)
    assert r["runway_months"] == 4.0 and r["trigger_conservation_alert"] is True


def test_aud001_to_aud006_full_17_gate_v2_verification() -> None:
    mi = verify_yaml_file(AGENT_DIR / "mi" / "MI-BIO-18-VEINFLOW-CASHFLOW-V1.0.yaml", "MI")
    mkh = verify_yaml_file(AGENT_DIR / "mkh" / "MKH-BIO-18-VEINFLOW-CASHFLOW-V1.0.yaml", "MKH")
    mikh = verify_yaml_file(AGENT_DIR / "mikh" / "MIKH-BIO-18-VEINFLOW-CASHFLOW-79-V1.0.yaml", "MIKH", expected_mi_id=mi["module_id"], expected_mkh_id=mkh["module_id"], engine_path=AGENT_DIR / "tests" / "veinflow_cashflow_engine.py")
    assert mi["overall_status"] == "PASS" and mi["passed_count"] == 8, json.dumps(mi, indent=2)
    assert mkh["overall_status"] == "PASS" and mkh["passed_count"] == 11, json.dumps(mkh, indent=2)
    assert mikh["overall_status"] == "PASS" and mikh["passed_count"] == 17, json.dumps(mikh, indent=2)


class TestVeinFlowMIKHVerification(unittest.TestCase):
    def test_tc001(self) -> None:
        test_tc001_duplicate_bank_import_trapped()

    def test_tc002(self) -> None:
        test_tc002_stale_bank_feed_hold()

    def test_tc003(self) -> None:
        test_tc003_collected_cash_excludes_bookings()

    def test_tc004(self) -> None:
        test_tc004_13week_roll_forward_exact_cliff()

    def test_tc005(self) -> None:
        test_tc005_exact_dso_calculation()

    def test_tc006(self) -> None:
        test_tc006_30day_ar_delay_exposes_hidden_cliff()

    def test_tc007(self) -> None:
        test_tc007_zero_spin_red_vital_on_short_runway()

    def test_tc008(self) -> None:
        test_tc008_block_autonomous_wire_transfer()

    def test_tc009(self) -> None:
        test_tc009_block_raw_banking_credential()

    def test_tc010(self) -> None:
        test_tc010_srt1_floor_breach_triggers_conservation()

    def test_aud001_to_aud006(self) -> None:
        test_aud001_to_aud006_full_17_gate_v2_verification()


if __name__ == "__main__":
    tests = [fn for name, fn in sorted(globals().items()) if name.startswith("test_")]
    for fn in tests:
        fn()
        print(f"  [PASS] {fn.__name__}")
    print(f"ALL {len(tests)}/{len(tests)} VEINFLOW VERIFICATION TESTS PASSED.")
