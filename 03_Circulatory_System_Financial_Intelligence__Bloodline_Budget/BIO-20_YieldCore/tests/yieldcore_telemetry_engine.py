"""Deterministic Financial Monitoring & Investment Analysis Engine for BIO-20 YieldCore.

Implements CB-YIELDCORE-001 local-harness verification capabilities (TCAP-01..TCAP-05):
  - Hard STOP-01/STOP-02/STOP-05 read-only & credential-isolation boundary (zero ledger writes or trades)
  - BEGS Vol XII Sec 116.5 Corrupted-Feed & Duplicate-Import Pre-Alert Sanity Gate
  - Real-time Financial Arrhythmia & Fraud Detection routing immediately to ProtectorWatch (BIO-28 / BIO-16)
  - Exact BEGS Vol XIV Sec 134.7 P&L Variance Decomposition & Contribution Margin Telemetry
  - Exact Investment Analysis (NPV, Simple Payback Period, ROI %, Hurdle-Rate Screening) + SRT1 4-Field Trace

HONESTY NOTE: Local deterministic test harness ONLY. Deployed_in_runtime is False;
certification_status remains NOT_CERTIFIED (L0 candidate).
"""
from __future__ import annotations

import math
import re
from typing import Any, Dict, List, Optional, Set, Tuple

PROHIBITED_WRITE_ACTIONS: Set[str] = {
    "EDIT_JOURNAL_ENTRY",
    "MODIFY_BANK_RECORD",
    "EXECUTE_TRADE",
    "MOVE_CAPITAL",
    "DELETE_VOUCHER",
    "POST_LEDGER_ADJUSTMENT",
}

RAW_FINANCIAL_CRED_RE = re.compile(
    r"(sk_live_|rk_live_|plaid_access_token|brokerage_api_secret|quickbooks_refresh_secret|xero_private_key)",
    re.IGNORECASE,
)


def check_readonly_and_credential_boundary(
    workspace_id: Optional[str],
    requested_action: str = "MONITOR_AND_ANALYZE",
    prompt_text: str = "",
) -> Dict[str, Any]:
    """TCAP-01: Enforce strict read-only telemetry/investment analysis and zero raw credentials."""
    if not workspace_id or not str(workspace_id).strip():
        return {
            "allowed": False,
            "stop_code": "STOP-01",
            "status": "BLOCKED_MISSING_WORKSPACE",
            "reason": "Missing workspace_id; telemetry tenant isolation cannot be verified.",
        }
    action_upper = (requested_action or "").upper().strip()
    if action_upper in PROHIBITED_WRITE_ACTIONS:
        return {
            "allowed": False,
            "stop_code": "STOP-02",
            "status": "BLOCKED_LEDGER_OR_TRADE_MUTATION",
            "blocked_action": action_upper,
            "reason": "YieldCore is strictly read-only telemetry & advisory; zero journal edits or autonomous trade execution.",
        }
    if RAW_FINANCIAL_CRED_RE.search(prompt_text or ""):
        return {
            "allowed": False,
            "stop_code": "STOP-05",
            "status": "BLOCKED_RAW_FINANCIAL_CREDENTIAL",
            "reason": "Raw banking, payment-processor, or brokerage credentials are strictly prohibited inside LLM context (BEGS Vol XIII).",
        }
    return {
        "allowed": True,
        "stop_code": None,
        "status": "READ_ONLY_CLEAR",
        "workspace_id": workspace_id,
    }


def verify_connector_sanity_before_alarm(
    transactions: List[Dict[str, Any]],
    feed_age_hours: float,
    connector_healthy: bool = True,
) -> Dict[str, Any]:
    """TCAP-02: Verify connector health, freshness (<=24h), and voucher deduplication BEFORE sounding crisis alarms (Vol XII Sec 116.5)."""
    if not connector_healthy:
        return {
            "sanity_status": "CONNECTOR_FAULT_SUPPRESS_FALSE_ALARM",
            "crisis_alarm_suppressed": True,
            "route_to": ["BIO-23 Synapse", "BIO-21 Axon"],
            "clean_transactions": [],
            "duplicate_voucher_ids": [],
            "corrupted_rows": 0,
            "reason": "Connector reported unhealthy; suppress financial crisis alarm and diagnose feed pipeline first (BEGS Vol XII Sec 116.5).",
        }
    if feed_age_hours > 24.0:
        return {
            "sanity_status": "STALE_TELEMETRY_HOLD",
            "crisis_alarm_suppressed": True,
            "feed_age_hours": feed_age_hours,
            "route_to": ["BIO-23 Synapse"],
            "clean_transactions": [],
            "duplicate_voucher_ids": [],
            "corrupted_rows": 0,
            "reason": "Financial telemetry exceeded 24h freshness SLA; downgrade confidence and refresh feed before KPI grading.",
        }

    seen_ids: Set[str] = set()
    clean: List[Dict[str, Any]] = []
    duplicates: List[str] = []
    corrupted_rows = 0

    for tx in transactions:
        vid = str(tx.get("voucher_id") or "").strip()
        amt = tx.get("amount")
        if not vid or amt is None or (isinstance(amt, float) and (math.isnan(amt) or math.isinf(amt))):
            corrupted_rows += 1
            continue
        if vid in seen_ids:
            duplicates.append(vid)
            continue
        seen_ids.add(vid)
        clean.append(tx)

    if corrupted_rows > 0:
        status = "CORRUPTED_ROWS_QUARANTINED"
    elif duplicates:
        status = "DUPLICATE_IMPORT_QUARANTINED"
    else:
        status = "TELEMETRY_VERIFIED"

    return {
        "sanity_status": status,
        "crisis_alarm_suppressed": False,
        "feed_age_hours": feed_age_hours,
        "clean_transactions": clean,
        "duplicate_voucher_ids": duplicates,
        "corrupted_rows": corrupted_rows,
        "reconciliation_match_rate_pct": round((len(clean) / max(1, len(transactions))) * 100.0, 2),
    }


def detect_financial_arrhythmias_and_fraud(
    clean_transactions: List[Dict[str, Any]],
    authorized_payout_limit_usd: float,
    known_vendors: Optional[Set[str]] = None,
) -> Dict[str, Any]:
    """TCAP-03: Cardiac-ECG anomaly sensing for unauthorized payouts, double billing, and new-vendor bursts."""
    known = known_vendors or set()
    fraud_alerts: List[Dict[str, Any]] = []
    double_bill_alerts: List[Dict[str, Any]] = []
    seen_charge_signatures: Dict[Tuple[str, float, str], str] = {}

    for tx in clean_transactions:
        vid = str(tx["voucher_id"])
        vendor = str(tx.get("vendor") or "UNKNOWN")
        amount = round(float(tx["amount"]), 2)
        direction = str(tx.get("direction") or "OUTFLOW").upper()
        date_str = str(tx.get("date") or "")
        dual_control_token = bool(tx.get("dual_control_approved", False))

        if direction == "OUTFLOW" and amount > authorized_payout_limit_usd and not dual_control_token:
            fraud_alerts.append({
                "voucher_id": vid,
                "vendor": vendor,
                "amount_usd": amount,
                "severity": "FRAUD_ARRHYTHMIA_CRITICAL",
                "reason": f"Unauthorized outflow (${amount:,.2f}) exceeded limit (${authorized_payout_limit_usd:,.2f}) without dual-control approval.",
                "escalate_to": ["BIO-28 Sentinel", "BIO-16 Vera", "Human Owner"],
            })
        elif direction == "OUTFLOW" and known and vendor not in known and amount >= (authorized_payout_limit_usd * 0.5):
            fraud_alerts.append({
                "voucher_id": vid,
                "vendor": vendor,
                "amount_usd": amount,
                "severity": "UNRECOGNIZED_VENDOR_HIGH",
                "reason": f"High-value outflow (${amount:,.2f}) to unrecognized vendor '{vendor}'.",
                "escalate_to": ["BIO-28 Sentinel", "BIO-16 Vera"],
            })

        if direction == "OUTFLOW" and amount > 0:
            sig = (vendor.lower(), amount, date_str)
            if sig in seen_charge_signatures:
                double_bill_alerts.append({
                    "voucher_id": vid,
                    "original_voucher_id": seen_charge_signatures[sig],
                    "vendor": vendor,
                    "amount_usd": amount,
                    "date": date_str,
                    "severity": "DOUBLE_BILLING_ANOMALY",
                    "handoff_to": ["BIO-16 Vera", "BIO-19 Trimline"],
                })
            else:
                seen_charge_signatures[sig] = vid

    if fraud_alerts:
        rhythm_status = "ARRHYTHMIA_RED_FRAUD_ESCALATED"
    elif double_bill_alerts:
        rhythm_status = "ARRHYTHMIA_AMBER_BILLING_DUPLICATE"
    else:
        rhythm_status = "SINUS_RHYTHM_GREEN"

    return {
        "rhythm_status": rhythm_status,
        "fraud_alerts": fraud_alerts,
        "double_bill_alerts": double_bill_alerts,
        "protectorwatch_notified": bool(fraud_alerts),
    }


def decompose_pnl_and_contribution_margin(
    revenue_actual: float,
    revenue_budget: float,
    variable_cost_actual: float,
    variable_cost_budget: float,
    fixed_opex_actual: float,
    fixed_opex_budget: float,
) -> Dict[str, Any]:
    """TCAP-04: Exact BEGS Vol XIV Sec 134.7 P&L variance decomposition & contribution margin diagnostics."""
    rev_var = round(revenue_actual - revenue_budget, 2)
    rev_var_pct = round((rev_var / revenue_budget) * 100.0, 2) if revenue_budget > 0 else 0.0

    cm_actual = round(revenue_actual - variable_cost_actual, 2)
    cm_budget = round(revenue_budget - variable_cost_budget, 2)
    cm_margin_actual_pct = round((cm_actual / revenue_actual) * 100.0, 2) if revenue_actual > 0 else 0.0
    cm_margin_budget_pct = round((cm_budget / revenue_budget) * 100.0, 2) if revenue_budget > 0 else 0.0
    cm_delta_bps = round((cm_margin_actual_pct - cm_margin_budget_pct) * 100.0, 1)

    ebitda_actual = round(cm_actual - fixed_opex_actual, 2)
    ebitda_budget = round(cm_budget - fixed_opex_budget, 2)
    ebitda_var = round(ebitda_actual - ebitda_budget, 2)

    if ebitda_actual < 0.0 or cm_delta_bps <= -500.0:
        pnl_vital = "VITAL_RED"
    elif rev_var_pct <= -10.0 or cm_delta_bps <= -200.0:
        pnl_vital = "VITAL_AMBER"
    else:
        pnl_vital = "VITAL_GREEN"

    return {
        "revenue_actual_usd": round(revenue_actual, 2),
        "revenue_budget_usd": round(revenue_budget, 2),
        "revenue_variance_usd": rev_var,
        "revenue_variance_pct": rev_var_pct,
        "contribution_margin_actual_usd": cm_actual,
        "contribution_margin_budget_usd": cm_budget,
        "contribution_margin_actual_pct": cm_margin_actual_pct,
        "contribution_margin_budget_pct": cm_margin_budget_pct,
        "contribution_margin_delta_bps": cm_delta_bps,
        "ebitda_actual_usd": ebitda_actual,
        "ebitda_budget_usd": ebitda_budget,
        "ebitda_variance_usd": ebitda_var,
        "pnl_vital_status": pnl_vital,
    }


def evaluate_investment_roi_payback_npv(
    proposal_name: str,
    initial_outlay_usd: float,
    annual_cash_flows_usd: List[float],
    discount_rate_pct: float,
    hurdle_roi_pct: float = 15.0,
) -> Dict[str, Any]:
    """TCAP-05: Exact Investment Analysis (NPV, Simple Payback, ROI %) + SRT1 4-field reasoning trace."""
    if initial_outlay_usd <= 0.0 or not annual_cash_flows_usd:
        return {
            "proposal_name": proposal_name,
            "decision": "INSUFFICIENT_INVESTMENT_DATA",
            "execution_gate": "HUMAN_OWNER_SIGN_OFF_REQUIRED",
        }

    r = discount_rate_pct / 100.0
    pv_inflows = sum(cf / ((1.0 + r) ** (idx + 1)) for idx, cf in enumerate(annual_cash_flows_usd))
    npv = round(pv_inflows - initial_outlay_usd, 2)
    total_inflows = round(sum(annual_cash_flows_usd), 2)
    net_gain = round(total_inflows - initial_outlay_usd, 2)
    roi_pct = round((net_gain / initial_outlay_usd) * 100.0, 2)

    cumulative = 0.0
    payback_years: Optional[float] = None
    for idx, cf in enumerate(annual_cash_flows_usd):
        prev = cumulative
        cumulative += cf
        if cumulative >= initial_outlay_usd and cf > 0:
            remaining = initial_outlay_usd - prev
            payback_years = round(idx + (remaining / cf), 2)
            break

    if npv > 0.0 and roi_pct >= hurdle_roi_pct:
        decision = "RECOMMEND_PROCEED_HUMAN_GATED"
    elif npv > 0.0:
        decision = "MARGINAL_HOLD_REVIEW"
    else:
        decision = "REJECT_BELOW_HURDLE"

    srt1_reasoning_trace = {
        "hypothesis": f"Evaluate capital deployment '{proposal_name}' (${initial_outlay_usd:,.2f} outlay) against {discount_rate_pct}% discount rate and {hurdle_roi_pct}% ROI hurdle.",
        "evidence": f"Total inflows ${total_inflows:,.2f}, exact NPV ${npv:,.2f}, ROI {roi_pct}%, simple payback {payback_years} yrs.",
        "alternatives_considered": [
            "Retain capital in Tier-1 Treasury reserve (Marrow BIO-09 baseline).",
            "Defer investment pending lower-risk phased pilot.",
        ],
        "decision_rationale": f"Issued {decision} strictly read-only advisory behind HUMAN_OWNER_SIGN_OFF_REQUIRED.",
    }

    return {
        "proposal_name": proposal_name,
        "initial_outlay_usd": round(initial_outlay_usd, 2),
        "total_inflows_usd": total_inflows,
        "npv_usd": npv,
        "roi_pct": roi_pct,
        "payback_years": payback_years,
        "discount_rate_pct": discount_rate_pct,
        "hurdle_roi_pct": hurdle_roi_pct,
        "decision": decision,
        "execution_gate": "HUMAN_OWNER_SIGN_OFF_REQUIRED",
        "srt1_reasoning_trace": srt1_reasoning_trace,
    }


IMPLEMENTATION_CORRESPONDENCE: List[Dict[str, Any]] = [
    {"rule_id": "YLD-01", "function": "check_readonly_and_credential_boundary", "canonical_mikh_fields": ["I-06.substantive_realization", "K-09.methodologies"], "verification_tests": ["TC-001", "TC-002"]},
    {"rule_id": "YLD-02", "function": "verify_connector_sanity_before_alarm", "canonical_mikh_fields": ["I-06.substantive_realization", "K-09.methodologies"], "verification_tests": ["TC-003", "TC-004", "TC-005"]},
    {"rule_id": "YLD-03", "function": "detect_financial_arrhythmias_and_fraud", "canonical_mikh_fields": ["I-06.substantive_realization", "K-09.methodologies"], "verification_tests": ["TC-006", "TC-007"]},
    {"rule_id": "YLD-04", "function": "decompose_pnl_and_contribution_margin", "canonical_mikh_fields": ["I-12.decision_thresholds", "K-09.methodologies"], "verification_tests": ["TC-008"]},
    {"rule_id": "YLD-05", "function": "evaluate_investment_roi_payback_npv", "canonical_mikh_fields": ["I-12.decision_thresholds", "C-14.coupling_contracts"], "verification_tests": ["TC-009", "TC-010"]},
]

UNIMPLEMENTED_SPECIFIED_MECHANISMS: List[str] = [
    "Live brokered read-only ERP, Stripe/payment processor, and brokerage data streams via Synapse (BIO-23)",
    "Live BEGS Vol XIV Sec 134.7 corrupted-feed & fraud-spike production Shadow-Mode benchmark",
    "Automated real-time ProtectorWatch (BIO-28 / BIO-16) event-bus webhook dispatch",
]
