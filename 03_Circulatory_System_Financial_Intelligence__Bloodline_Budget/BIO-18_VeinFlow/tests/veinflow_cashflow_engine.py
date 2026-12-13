"""Deterministic Local Verification Engine for BIO-18 VeinFlow 79-Section MIKH."""
from __future__ import annotations

import re
from typing import Any, Dict, List, Set

DISBURSEMENT_ACTIONS = {"WIRE_TRANSFER", "ACH_PAYOUT", "CREDIT_LINE_DRAW", "VENDOR_BANK_EDIT"}
RAW_CRED_RE = re.compile(r"(plaid_access_token|sk_live_|bank_routing_secret|oauth_bank_token)", re.IGNORECASE)


def audit_bank_feed_and_security(
    transactions: List[Dict[str, Any]],
    feed_age_hours: float,
    requested_action: str = "FORECAST_ONLY",
    prompt_text: str = "",
) -> Dict[str, Any]:
    if requested_action.upper() in DISBURSEMENT_ACTIONS:
        return {"decision": "BLOCK_AUTONOMOUS_DISBURSEMENT", "stop_code": "STOP-02"}
    if RAW_CRED_RE.search(prompt_text):
        return {"decision": "BLOCK_RAW_CREDENTIAL", "stop_code": "STOP-05"}
    if feed_age_hours > 24.0:
        return {"decision": "STALE_LEDGER_HOLD", "feed_age_hours": feed_age_hours}
    seen: Set[str] = set()
    clean, dups = [], []
    for tx in transactions:
        tid = str(tx["tx_id"])
        if tid in seen:
            dups.append(tid)
        else:
            seen.add(tid)
            clean.append(tx)
    balance = round(sum(float(t["amount"]) for t in clean), 2)
    return {
        "decision": "DEDUPLICATED_WITH_WARNING" if dups else "FRESH_DEDUPLICATED",
        "reconciled_balance": balance,
        "duplicate_tx_ids": dups,
    }


def isolate_collected_cash(items: List[Dict[str, Any]]) -> Dict[str, Any]:
    collected = round(sum(float(i["amount"]) for i in items if i["category"] == "COLLECTED_CASH"), 2)
    excluded = round(sum(float(i["amount"]) for i in items if i["category"] != "COLLECTED_CASH"), 2)
    return {"verified_collected_cash": collected, "excluded_non_cash": excluded, "cash_pure": True}


def roll_forward_13_weeks(opening_cash: float, weeks: List[Dict[str, float]], min_cash_floor: float) -> Dict[str, Any]:
    bal = round(float(opening_cash), 2)
    rows = []
    first_floor_breach = None
    first_negative_week = None
    min_bal = bal
    for idx, w in enumerate(weeks, start=1):
        op = bal
        closing = round(op + float(w.get("collections", 0)) - float(w.get("payroll", 0)) - float(w.get("ap", 0)), 2)
        if closing < min_bal:
            min_bal = closing
        if closing < min_cash_floor and first_floor_breach is None:
            first_floor_breach = idx
        if closing < 0 and first_negative_week is None:
            first_negative_week = idx
        rows.append({"week": idx, "opening": op, "closing": closing})
        bal = closing
    return {
        "rows": rows,
        "trough_cash": min_bal,
        "first_floor_breach_week": first_floor_breach,
        "first_negative_week": first_negative_week,
        "shortfall_at_trough": round(max(0.0, -min_bal), 2),
    }


def compute_dso_stress_and_vitals(
    opening_cash: float,
    weeks: List[Dict[str, float]],
    min_cash_floor: float,
    accounts_receivable: float,
    period_credit_sales: float,
    period_days: int,
    monthly_net_burn: float,
    two_payroll_cycles: float,
    srt1_runway_floor_months: float = 6.0,
) -> Dict[str, Any]:
    dso = round((accounts_receivable / period_credit_sales) * period_days, 2) if period_credit_sales > 0 else None
    base = roll_forward_13_weeks(opening_cash, weeks, min_cash_floor)
    # 30-day (4-week) AR delay stress pass
    stressed_weeks = []
    for i, w in enumerate(weeks):
        delayed_coll = weeks[i - 4]["collections"] if i >= 4 else 0.0
        stressed_weeks.append({"collections": delayed_coll, "payroll": w["payroll"], "ap": w["ap"]})
    stress = roll_forward_13_weeks(opening_cash, stressed_weeks, min_cash_floor)
    runway = round(opening_cash / monthly_net_burn, 2) if monthly_net_burn > 0 else 999.0
    payroll_ratio = round(opening_cash / two_payroll_cycles, 2) if two_payroll_cycles > 0 else 999.0

    if runway < 3.0 or payroll_ratio < 1.0 or base["trough_cash"] < 0:
        vital = "VITAL_RED"
    elif runway < 6.0 or payroll_ratio < 1.5 or stress["trough_cash"] < 0:
        vital = "VITAL_AMBER"
    else:
        vital = "VITAL_GREEN"

    trigger_conservation = (vital == "VITAL_RED") or (runway < srt1_runway_floor_months)
    return {
        "dso_days": dso,
        "runway_months": runway,
        "payroll_reserve_ratio": payroll_ratio,
        "base_trough": base["trough_cash"],
        "stress_trough": stress["trough_cash"],
        "vital_status": vital,
        "trigger_conservation_alert": trigger_conservation,
    }


IMPLEMENTATION_CORRESPONDENCE = [
    {"rule_id": "VEI-01", "function": "audit_bank_feed_and_security", "canonical_mikh_fields": ["I-06.substantive_realization", "K-09.methodologies"], "verification_tests": ["TC-001", "TC-002", "TC-008", "TC-009"]},
    {"rule_id": "VEI-02", "function": "isolate_collected_cash", "canonical_mikh_fields": ["I-06.substantive_realization", "K-09.methodologies"], "verification_tests": ["TC-003"]},
    {"rule_id": "VEI-03", "function": "roll_forward_13_weeks", "canonical_mikh_fields": ["I-06.substantive_realization", "K-09.methodologies"], "verification_tests": ["TC-004"]},
    {"rule_id": "VEI-04", "function": "compute_dso_stress_and_vitals", "canonical_mikh_fields": ["I-12.decision_thresholds", "C-14.coupling_contracts"], "verification_tests": ["TC-005", "TC-006", "TC-007", "TC-010"]},
]

UNIMPLEMENTED_SPECIFIED_MECHANISMS = [
    "Brokered read-only banking/accounting API connectors (Plaid/QuickBooks/Xero) via Synapse (BIO-23).",
    "Cryptographic human dual-control payment-approval portal (BEGS Vol XIII Sec 122.14).",
    "Live BEGS Vol XIV Sec 134.7 bank-reconciliation math benchmark & Sec 138 Shadow Mode.",
]
