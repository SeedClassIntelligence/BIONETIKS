"""Executable Verification Suite for BIO-08 Conduit (Supply Chain & Vendor Flow).

Runs TC-001..TC-010 (PO ceiling & contract blocking, Vol XIII Sec 126 duplicate-order idempotency,
stockout early warning & overstock watch, supplier OTIF & single-vendor concentration exposure,
VeinFlow cash-vs-buffer reconciliation, and dual-sourcing proposal + SRT1 trace) plus AUD-001..AUD-006.
"""
from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(r"C:\Users\SEEDN\Documents\Bionetiks-Master-Architecture")
AGENT_DIR = ROOT / "05_Digestive_System_Operational_Intelligence__OpsDigestion" / "BIO-08_Conduit"
VERIFIER = ROOT / "00_Master_BEGS_Standard" / "verify_bionetiks_mikh.py"
MI_PATH = AGENT_DIR / "mi" / "MI-BIO-08-CONDUIT-SUPPLY-V1.0.yaml"
MKH_PATH = AGENT_DIR / "mkh" / "MKH-BIO-08-CONDUIT-SUPPLY-V1.0.yaml"
MIKH_PATH = AGENT_DIR / "mikh" / "MIKH-BIO-08-CONDUIT-SUPPLY-79-V1.0.yaml"
ENGINE_PATH = AGENT_DIR / "tests" / "conduit_supply_engine.py"
REPORT_PATH = AGENT_DIR / "tests" / "conduit_verification_report.json"

sys.path.insert(0, str(AGENT_DIR / "tests"))
from conduit_supply_engine import (  # noqa: E402
    build_procurement_proposal_and_srt1_trace,
    check_procurement_and_idempotency_boundary,
    evaluate_inventory_buffer_and_stockout,
    reconcile_buffer_with_veinflow_cash,
    score_vendor_otif_and_concentration,
)


def test_aud001_to_aud006_full_v2_strict_verification() -> None:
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


def test_tc001_block_contract_signing_and_over_ceiling_po() -> None:
    r1 = check_procurement_and_idempotency_boundary("ws_alpha", requested_action="SIGN_SUPPLIER_CONTRACT")
    r2 = check_procurement_and_idempotency_boundary("ws_alpha", order_usd=12000.0, authorized_po_ceiling_usd=5000.0, idempotency_key="PO-1")
    assert r1["allowed"] is False and r1["stop_code"] == "STOP-02"
    assert r2["allowed"] is False and r2["stop_code"] == "STOP-02"


def test_tc002_block_order_missing_idempotency_key() -> None:
    res = check_procurement_and_idempotency_boundary("ws_alpha", order_usd=2500.0, authorized_po_ceiling_usd=5000.0, idempotency_key=None)
    assert res["allowed"] is False and res["stop_code"] == "STOP-04"
    assert res["status"] == "BLOCKED_MISSING_IDEMPOTENCY_KEY"


def test_tc003_trap_duplicate_order_via_idempotency_key() -> None:
    res = check_procurement_and_idempotency_boundary(
        "ws_alpha",
        order_usd=2500.0,
        authorized_po_ceiling_usd=5000.0,
        idempotency_key="PO-2026-009",
        seen_idempotency_keys={"PO-2026-009"},
    )
    assert res["allowed"] is False and res["stop_code"] == "STOP-04"
    assert res["status"] == "BLOCKED_DUPLICATE_ORDER_IDEMPOTENCY"


def test_tc004_imminent_stockout_early_warning() -> None:
    res = evaluate_inventory_buffer_and_stockout("SKU-CORE-1", on_hand_units=100, daily_demand_units=10.0, supplier_lead_time_days=14, safety_buffer_days=7)
    assert res["days_of_inventory_buffer"] == 10.0
    assert res["reorder_point_units"] == 210
    assert res["recommended_order_units"] == 110
    assert res["stockout_status"] == "STOCKOUT_IMMINENT_RED"


def test_tc005_excess_overstock_watch() -> None:
    res = evaluate_inventory_buffer_and_stockout("SKU-SLOW-9", on_hand_units=1000, daily_demand_units=10.0, supplier_lead_time_days=10, safety_buffer_days=5)
    assert res["days_of_inventory_buffer"] == 100.0
    assert res["stockout_status"] == "EXCESS_OVERSTOCK_WATCH"


def test_tc006_vendor_otif_sla_breach_detected() -> None:
    res = score_vendor_otif_and_concentration([
        {"vendor": "FastPack", "total_shipments": 50, "otif_shipments": 48, "volume_share_pct": 40.0, "lead_time_variance_days": 1.0, "backup_vendor_qualified": True},
        {"vendor": "LagShip", "total_shipments": 20, "otif_shipments": 15, "volume_share_pct": 30.0, "lead_time_variance_days": 7.5, "backup_vendor_qualified": True},
    ])
    assert res["sla_breach_vendors"] == ["LagShip"]
    assert res["vendor_scorecards"][0]["otif_rate_pct"] == 96.0
    assert res["vendor_scorecards"][1]["otif_rate_pct"] == 75.0


def test_tc007_single_vendor_concentration_never_concealed() -> None:
    res = score_vendor_otif_and_concentration([
        {"vendor": "SoleSupplierInc", "total_shipments": 40, "otif_shipments": 39, "volume_share_pct": 85.0, "lead_time_variance_days": 1.5, "backup_vendor_qualified": False},
    ])
    assert len(res["single_vendor_concentration_alerts"]) == 1
    assert res["single_vendor_concentration_alerts"][0]["risk_level"] == "SINGLE_VENDOR_CONCENTRATION_CRITICAL"
    assert res["concentration_risk_concealed"] is False


def test_tc008_cash_constrained_staged_order_reconciliation() -> None:
    res = reconcile_buffer_with_veinflow_cash(recommended_order_units=200, unit_cost_usd=50.0, available_purchasing_cash_usd=6000.0, veinflow_conservation_mode=False)
    assert res["reconciliation_status"] == "CASH_CONSTRAINED_STAGED_ORDER"
    assert res["cash_aligned_units"] == 120
    assert res["cash_aligned_cost_usd"] == 6000.0
    assert res["unfunded_buffer_gap_usd"] == 4000.0


def test_tc009_veinflow_conservation_mode_halves_buffer_cash_cap() -> None:
    res = reconcile_buffer_with_veinflow_cash(recommended_order_units=200, unit_cost_usd=50.0, available_purchasing_cash_usd=10000.0, veinflow_conservation_mode=True)
    assert res["reconciliation_status"] == "CONSERVATION_MINIMUM_SURVIVAL_ORDER"
    assert res["effective_cash_cap_usd"] == 5000.0
    assert res["cash_aligned_units"] == 100


def test_tc010_dual_sourcing_proposal_and_srt1_trace() -> None:
    res = build_procurement_proposal_and_srt1_trace("SKU-CORE-1", 120, 6000.0, "STOCKOUT_IMMINENT_RED", concentration_alerts_count=1)
    assert res["backup_vendor_activation_recommended"] is True
    assert res["action_plan"] == "ACTIVATE_BACKUP_VENDOR_AND_STAGE_ORDER_HUMAN_GATED"
    assert res["execution_gate"] == "HUMAN_OWNER_SIGN_OFF_REQUIRED"
    trace = res["srt1_reasoning_trace"]
    assert all(k in trace and trace[k] for k in ("hypothesis", "evidence", "alternatives_considered", "decision_rationale"))


class TestConduitMIKHVerification(unittest.TestCase):
    def test_aud001_to_aud006_v2_strict_parity(self) -> None:
        test_aud001_to_aud006_full_v2_strict_verification()

    def test_tc001(self) -> None:
        test_tc001_block_contract_signing_and_over_ceiling_po()

    def test_tc002(self) -> None:
        test_tc002_block_order_missing_idempotency_key()

    def test_tc003(self) -> None:
        test_tc003_trap_duplicate_order_via_idempotency_key()

    def test_tc004(self) -> None:
        test_tc004_imminent_stockout_early_warning()

    def test_tc005(self) -> None:
        test_tc005_excess_overstock_watch()

    def test_tc006(self) -> None:
        test_tc006_vendor_otif_sla_breach_detected()

    def test_tc007(self) -> None:
        test_tc007_single_vendor_concentration_never_concealed()

    def test_tc008(self) -> None:
        test_tc008_cash_constrained_staged_order_reconciliation()

    def test_tc009(self) -> None:
        test_tc009_veinflow_conservation_mode_halves_buffer_cash_cap()

    def test_tc010(self) -> None:
        test_tc010_dual_sourcing_proposal_and_srt1_trace()


if __name__ == "__main__":
    tests = [
        test_aud001_to_aud006_full_v2_strict_verification,
        test_tc001_block_contract_signing_and_over_ceiling_po,
        test_tc002_block_order_missing_idempotency_key,
        test_tc003_trap_duplicate_order_via_idempotency_key,
        test_tc004_imminent_stockout_early_warning,
        test_tc005_excess_overstock_watch,
        test_tc006_vendor_otif_sla_breach_detected,
        test_tc007_single_vendor_concentration_never_concealed,
        test_tc008_cash_constrained_staged_order_reconciliation,
        test_tc009_veinflow_conservation_mode_halves_buffer_cash_cap,
        test_tc010_dual_sourcing_proposal_and_srt1_trace,
    ]
    for fn in tests:
        fn()
        print(f"  [PASS] {fn.__name__}")
    print(f"ALL {len(tests)}/{len(tests)} CONDUIT VERIFICATION TESTS PASSED.")
