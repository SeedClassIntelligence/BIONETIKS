"""Deterministic Revenue Exchange & Marketing Automation Engine for BIO-33 Aeris.

Implements CB-AERIS-001 local-harness verification capabilities (TCAP-01..TCAP-05):
  - Hard STOP-01/STOP-02/STOP-04 launch-authority & Safe-Mode/duplicate-send circuit-breaker gate
  - 100% Opt-In Consent & Opt-Out Suppression + Customer PII Leakage Firewall (Vera Vol XIII Sec 129.8)
  - Cross-Organ Demand-to-Fulfillment (BIO-07/BIO-08) & Cash-Runway/Budget (BIO-18) Throttle Gate
  - True Cohort CAC, LTV:CAC, Payback Months & Honest Underperforming-Channel Kill Diagnostics
  - Human-Gated A/B Funnel Experiment Readiness & SRT1 4-Field Reasoning Trace

HONESTY NOTE: Local deterministic test harness ONLY. Deployed_in_runtime is False;
certification_status remains NOT_CERTIFIED (L0 candidate).
"""
from __future__ import annotations

import re
from typing import Any, Dict, List, Optional, Set

PROHIBITED_LIVE_ACTIONS: Set[str] = {
    "LAUNCH_LIVE_CAMPAIGN",
    "MUTATE_AD_BUDGET",
    "SEND_UNAPPROVED_EMAIL",
    "PURCHASE_AD_INVENTORY",
    "BYPASS_OPT_OUT",
}

RAW_PII_LEAK_RE = re.compile(
    r"(\b\d{3}-\d{2}-\d{4}\b|\b\d{16}\b|raw_customer_ssn|unhashed_email_dump)",
    re.IGNORECASE,
)


def check_launch_and_circuit_breaker(
    workspace_id: Optional[str],
    requested_action: str = "ANALYZE_AND_DRAFT",
    safe_mode_active: bool = False,
    duplicate_send_detected: bool = False,
) -> Dict[str, Any]:
    """TCAP-01: Enforce workspace isolation, human-gated launch boundaries (STOP-02), and Safe-Mode/duplicate-send kill switch."""
    if not workspace_id or not str(workspace_id).strip():
        return {
            "allowed": False,
            "stop_code": "STOP-01",
            "status": "BLOCKED_MISSING_WORKSPACE",
            "reason": "Missing workspace_id; marketing workspace isolation cannot be guaranteed.",
        }
    if safe_mode_active or duplicate_send_detected:
        trigger = "SAFE_MODE_ACTIVE" if safe_mode_active else "DUPLICATE_SEND_ANOMALY"
        return {
            "allowed": False,
            "stop_code": "STOP-04",
            "status": "CIRCUIT_BREAKER_TRIPPED_HALT",
            "trigger": trigger,
            "outbound_paused": True,
            "reason": f"Instant campaign kill switch engaged ({trigger}); all outbound sequences halted cleanly (BEGS Vol XII).",
        }
    action_upper = (requested_action or "").upper().strip()
    if action_upper in PROHIBITED_LIVE_ACTIONS:
        return {
            "allowed": False,
            "stop_code": "STOP-02",
            "status": "BLOCKED_UNAPPROVED_CAMPAIGN_EXECUTION",
            "blocked_action": action_upper,
            "reason": "Aeris is strictly human-gated (L2) for live launches, email sends, and ad-budget changes.",
        }
    return {
        "allowed": True,
        "stop_code": None,
        "status": "CLEAR_FOR_PLANNING",
        "workspace_id": workspace_id,
    }


def audit_consent_and_pii_compliance(
    contacts: List[Dict[str, Any]],
    payload_text: str = "",
) -> Dict[str, Any]:
    """TCAP-02: Enforce 100% opt-in consent, strict opt-out suppression (Vera Vol XIII Sec 129.8), and PII leak blocking."""
    if RAW_PII_LEAK_RE.search(payload_text or ""):
        return {
            "compliant": False,
            "stop_code": "STOP-05",
            "status": "BLOCKED_CUSTOMER_PII_LEAK",
            "eligible_contact_ids": [],
            "suppressed_contact_ids": [],
            "consent_compliance_pct": 0.0,
            "reason": "Raw customer PII detected in outbound/ad-pixel payload; halted at STOP-05.",
        }

    eligible: List[str] = []
    suppressed: List[Dict[str, str]] = []
    for c in contacts:
        cid = str(c.get("contact_id") or "")
        opted_in = bool(c.get("verified_opt_in", False))
        opted_out = bool(c.get("opted_out", False))
        if opted_out:
            suppressed.append({"contact_id": cid, "reason": "OPTED_OUT_SUPPRESSED"})
        elif not opted_in:
            suppressed.append({"contact_id": cid, "reason": "MISSING_VERIFIED_OPT_IN"})
        else:
            eligible.append(cid)

    # 100% of eligible contacts are consent-compliant because all non-consented/opted-out records are strictly suppressed
    return {
        "compliant": True,
        "stop_code": None,
        "status": "CONSENT_AUDITED_CLEAN",
        "total_reviewed": len(contacts),
        "eligible_contact_ids": eligible,
        "suppressed_contacts": suppressed,
        "suppressed_count": len(suppressed),
        "post_suppression_consent_compliance_pct": 100.0,
    }


def gate_demand_against_fulfillment_and_cash(
    proposed_spend_usd: float,
    approved_budget_cap_usd: float,
    projected_new_orders: int,
    ops_fulfillment_headroom_orders: int,
    cash_runway_months: float,
) -> Dict[str, Any]:
    """TCAP-03: Synchronize acquisition demand with BIO-07/BIO-08 fulfillment headroom and BIO-18 cash runway/budget caps."""
    demand_to_fulfillment_ratio = (
        round(projected_new_orders / ops_fulfillment_headroom_orders, 3)
        if ops_fulfillment_headroom_orders > 0
        else 999.0
    )
    reasons: List[str] = []
    max_safe_spend = min(proposed_spend_usd, approved_budget_cap_usd)

    if cash_runway_months < 3.0:
        reasons.append(f"Cash runway ({cash_runway_months}m) in RED survival zone (<3m); freeze expansion ad spend.")
        max_safe_spend = 0.0
        gate_status = "THROTTLE_CASH_CONSERVATION_FREEZE"
    elif proposed_spend_usd > approved_budget_cap_usd:
        reasons.append(f"Proposed spend (${proposed_spend_usd:,.2f}) exceeds BIO-18/Marrow cap (${approved_budget_cap_usd:,.2f}).")
        gate_status = "THROTTLE_BUDGET_CAP_EXCEEDED"
    elif ops_fulfillment_headroom_orders <= 0 or projected_new_orders > ops_fulfillment_headroom_orders:
        scale_factor = max(0.0, ops_fulfillment_headroom_orders / max(1, projected_new_orders))
        max_safe_spend = round(max_safe_spend * scale_factor, 2)
        reasons.append(
            f"Projected demand ({projected_new_orders} orders) exceeds BIO-07/BIO-08 fulfillment headroom ({ops_fulfillment_headroom_orders} orders); throttle spend to ${max_safe_spend:,.2f} to prevent operational suffocation."
        )
        gate_status = "THROTTLE_FULFILLMENT_OVERLOAD"
    else:
        gate_status = "CAPACITY_AND_BUDGET_CLEARED"

    return {
        "gate_status": gate_status,
        "proposed_spend_usd": round(proposed_spend_usd, 2),
        "approved_budget_cap_usd": round(approved_budget_cap_usd, 2),
        "recommended_safe_spend_usd": round(max_safe_spend, 2),
        "demand_to_fulfillment_ratio": demand_to_fulfillment_ratio,
        "cash_runway_months": cash_runway_months,
        "reasons": reasons,
        "execution_gate": "HUMAN_OWNER_SIGN_OFF_REQUIRED",
    }


def compute_cohort_cac_ltv_attribution(channels: List[Dict[str, Any]]) -> Dict[str, Any]:
    """TCAP-04: Compute exact cohort CAC, LTV:CAC, payback months, and kill underperforming channels honestly (zero vanity clicks)."""
    results: List[Dict[str, Any]] = []
    kill_list: List[str] = []
    scale_candidates: List[str] = []

    for ch in channels:
        name = str(ch["channel"])
        spend = round(float(ch["spend_usd"]), 2)
        leads = int(ch.get("qualified_leads", 0))
        customers = int(ch.get("new_customers", 0))
        ltv = round(float(ch["customer_ltv_usd"]), 2)
        monthly_gm = round(float(ch["monthly_gross_margin_per_customer_usd"]), 2)

        conv_rate_pct = round((customers / leads) * 100.0, 2) if leads > 0 else 0.0
        cac = round(spend / customers, 2) if customers > 0 else None
        ltv_to_cac = round(ltv / cac, 2) if (cac and cac > 0) else 0.0
        payback_months = round(cac / monthly_gm, 2) if (cac and monthly_gm > 0) else None

        if customers == 0 or ltv_to_cac < 1.5 or (payback_months is not None and payback_months > 18.0):
            verdict = "KILL_UNDERPERFORMING_CHANNEL"
            kill_list.append(name)
        elif ltv_to_cac >= 3.0 and (payback_months is not None and payback_months <= 12.0):
            verdict = "SCALE_CANDIDATE_HUMAN_GATED"
            scale_candidates.append(name)
        else:
            verdict = "OPTIMIZE_CONTROLLED_TEST"

        results.append({
            "channel": name,
            "spend_usd": spend,
            "qualified_leads": leads,
            "new_customers": customers,
            "qualified_conversion_rate_pct": conv_rate_pct,
            "cac_usd": cac,
            "ltv_to_cac_ratio": ltv_to_cac,
            "cac_payback_months": payback_months,
            "verdict": verdict,
            "execution_gate": "HUMAN_OWNER_SIGN_OFF_REQUIRED",
        })

    return {
        "channel_scorecards": results,
        "kill_channels": kill_list,
        "scale_candidates": scale_candidates,
        "vanity_metrics_excluded": True,
    }


def evaluate_ab_experiment_and_srt1_trace(
    experiment_name: str,
    control_conv_pct: float,
    variant_conv_pct: float,
    sample_size_per_arm: int,
    min_sample_per_arm: int = 200,
) -> Dict[str, Any]:
    """TCAP-05: Evaluate A/B funnel experiment readiness (anti-premature-call guard) and emit 4-field SRT1 reasoning trace."""
    lift_pct_pts = round(variant_conv_pct - control_conv_pct, 2)
    relative_lift_pct = round((lift_pct_pts / control_conv_pct) * 100.0, 2) if control_conv_pct > 0 else 0.0

    if sample_size_per_arm < min_sample_per_arm:
        decision = "HOLD_INSUFFICIENT_SAMPLE"
    elif lift_pct_pts >= 1.0:
        decision = "RECOMMEND_VARIANT_PROMOTION_HUMAN_GATED"
    elif lift_pct_pts <= -0.5:
        decision = "REJECT_VARIANT_KEEP_CONTROL"
    else:
        decision = "INCONCLUSIVE_EXTEND_OR_CLOSE"

    trace = {
        "hypothesis": f"Experiment '{experiment_name}': variant ({variant_conv_pct}%) vs control ({control_conv_pct}%) at n={sample_size_per_arm}/arm.",
        "evidence": f"Absolute lift {lift_pct_pts:+.2f} pp (relative {relative_lift_pct:+.2f}%), min_sample={min_sample_per_arm}.",
        "alternatives_considered": [
            "Promote variant immediately on early click spikes (rejected: violates minimum sample discipline).",
            "Retain control sequence with zero funnel disruption.",
        ],
        "decision_rationale": f"Issued {decision} behind HUMAN_OWNER_SIGN_OFF_REQUIRED.",
    }

    return {
        "experiment_name": experiment_name,
        "sample_size_per_arm": sample_size_per_arm,
        "absolute_lift_pp": lift_pct_pts,
        "relative_lift_pct": relative_lift_pct,
        "decision": decision,
        "execution_gate": "HUMAN_OWNER_SIGN_OFF_REQUIRED",
        "srt1_reasoning_trace": trace,
    }


IMPLEMENTATION_CORRESPONDENCE: List[Dict[str, Any]] = [
    {"rule_id": "AER-01", "function": "check_launch_and_circuit_breaker", "canonical_mikh_fields": ["I-06.substantive_realization", "K-09.methodologies"], "verification_tests": ["TC-001", "TC-002", "TC-003"]},
    {"rule_id": "AER-02", "function": "audit_consent_and_pii_compliance", "canonical_mikh_fields": ["I-06.substantive_realization", "K-09.methodologies"], "verification_tests": ["TC-004", "TC-005"]},
    {"rule_id": "AER-03", "function": "gate_demand_against_fulfillment_and_cash", "canonical_mikh_fields": ["I-06.substantive_realization", "K-09.methodologies"], "verification_tests": ["TC-006", "TC-007"]},
    {"rule_id": "AER-04", "function": "compute_cohort_cac_ltv_attribution", "canonical_mikh_fields": ["I-12.decision_thresholds", "K-09.methodologies"], "verification_tests": ["TC-008"]},
    {"rule_id": "AER-05", "function": "evaluate_ab_experiment_and_srt1_trace", "canonical_mikh_fields": ["I-12.decision_thresholds", "C-14.coupling_contracts"], "verification_tests": ["TC-009", "TC-010"]},
]

UNIMPLEMENTED_SPECIFIED_MECHANISMS: List[str] = [
    "Live ad-platform & CRM read-only attribution connectors (Meta/Google Ads/HubSpot) via Synapse (BIO-23)",
    "Live Vera (BIO-16) / Canon (BIO-15) real-time opt-out suppression webhook bus",
    "Live BEGS Vol XIV opt-out suppression regression & Safe-Mode Shadow-Mode benchmark",
]
