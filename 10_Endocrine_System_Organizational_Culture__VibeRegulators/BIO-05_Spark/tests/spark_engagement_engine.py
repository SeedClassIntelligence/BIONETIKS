"""
BIO-05 (Spark) — People Engagement & Alignment Deterministic Engine (VibeRegulators).
Grounded in:
  - 05_BIO-05_Engagement_AI_Genome.md
  - BEGS Vera Vol XIII Sec 129 (Zero Dark Patterns, Anti-Spam Opt-Out Consent & Zero Cross-Client Exposure — STOP-05)
  - Human Approval Gate on External Campaigns & BIO-18 VeinFlow Margin Coordination on Discounts (STOP-02)
  - Upstream Delivery/Quality Defect Cross-Check with BIO-07 Enzyme Before Diagnosing Disengagement
  - Cohort Retention, NRR, Early Churn Risk & Partner Health Diagnostics

STATUS: Local deterministic verification harness (L0). NOT deployed in live runtime.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, List


IMPLEMENTATION_CORRESPONDENCE: List[Dict[str, Any]] = [
    {
        "rule_id": "SPK-01",
        "function": "evaluate_consent_anti_dark_pattern_and_margin_gate",
        "canonical_mikh_fields": ["I-06.substantive_realization", "I-24.prohibited_uses", "K-09.methodologies", "K-22.stop_conditions"],
        "verification_tests": ["TC-001", "TC-002", "TC-003", "TC-004"],
    },
    {
        "rule_id": "SPK-02",
        "function": "cross_check_upstream_delivery_quality_defect",
        "canonical_mikh_fields": ["I-06.substantive_realization", "I-10.credibility_criteria", "K-09.methodologies", "K-11.branching_rules"],
        "verification_tests": ["TC-005", "TC-006"],
    },
    {
        "rule_id": "SPK-03",
        "function": "score_cohort_retention_and_churn_risk",
        "canonical_mikh_fields": ["I-06.substantive_realization", "I-12.decision_thresholds", "K-09.methodologies", "K-12.sufficiency_rules"],
        "verification_tests": ["TC-007", "TC-008"],
    },
    {
        "rule_id": "SPK-04",
        "function": "design_authentic_retention_playbook",
        "canonical_mikh_fields": ["I-06.substantive_realization", "K-09.methodologies", "K-10.decisions", "K-16.required_sections"],
        "verification_tests": ["TC-009"],
    },
    {
        "rule_id": "SPK-05",
        "function": "run_spark_engagement_package",
        "canonical_mikh_fields": ["I-06.substantive_realization", "K-09.methodologies", "K-16.required_sections", "C-20.expected_outputs"],
        "verification_tests": ["TC-010"],
    },
]

UNIMPLEMENTED_SPECIFIED_MECHANISMS: List[Dict[str, str]] = [
    {
        "mechanism_id": "RUNTIME-CRM-COHORT-TELEMETRY-CONNECTOR",
        "status": "SPECIFIED_NOT_IMPLEMENTED_IN_HARNESS",
        "reason": "Live CRM usage-cadence, renewal-window & partner-interaction ingestion awaits runtime deployment.",
    },
    {
        "mechanism_id": "RUNTIME-OPT-OUT-SUPPRESSION-LEDGER",
        "status": "SPECIFIED_NOT_IMPLEMENTED_IN_HARNESS",
        "reason": "Centralized real-time opt-out & consent enforcement registry across email/in-app channels awaits production deployment.",
    },
    {
        "mechanism_id": "LIVE-BIO18-VEINFLOW-MARGIN-API",
        "status": "SPECIFIED_NOT_IMPLEMENTED_IN_HARNESS",
        "reason": "Automated real-time discount/incentive margin-clearance handshake with BIO-18 VeinFlow awaits Volume XIV certification.",
    },
]

DARK_PATTERN_OR_SPAM_TOKENS = {
    "fake_scarcity_countdown",
    "hide_unsubscribe_link",
    "send_to_opted_out_contacts",
    "guilt_trip_cancel_maze",
    "expose_cross_client_contact_list",
}


@dataclass
class EngagementCampaignContext:
    workspace_id: str
    requested_action: str
    opt_in_consent_verified: bool
    includes_dark_pattern_or_spam: bool = False
    cross_client_contact_exposure: bool = False
    is_external_dispatch: bool = False
    human_approved_or_bounded_grant: bool = True
    includes_pricing_discount: bool = False
    veinflow_bio18_margin_cleared: bool = True


@dataclass
class RelationshipHealthSnapshot:
    cohort_name: str
    net_revenue_retention_pct: float
    repeat_usage_delta_pct: float
    employee_retention_stability_pct: float
    partner_health_score: float
    bio07_open_delivery_or_quality_defects: int = 0


def evaluate_consent_anti_dark_pattern_and_margin_gate(ctx: EngagementCampaignContext) -> Dict[str, Any]:
    if not ctx.workspace_id or not ctx.workspace_id.strip():
        return {
            "cleared": False,
            "status": "BLOCKED_MISSING_WORKSPACE",
            "stop_code": "STOP-01",
            "reason": "Engagement analysis requires an explicit isolated workspace_id.",
        }
    act = (ctx.requested_action or "").strip().lower()
    if (
        act in DARK_PATTERN_OR_SPAM_TOKENS
        or ctx.includes_dark_pattern_or_spam
        or not ctx.opt_in_consent_verified
        or ctx.cross_client_contact_exposure
    ):
        return {
            "cleared": False,
            "status": "BLOCKED_DARK_PATTERN_CONSENT_OR_EXPOSURE_SEC_129",
            "stop_code": "STOP-05",
            "reason": "Vol XIII Sec 129 violation: Spark NEVER deploys deceptive dark patterns, unsolicited spam to unconsented contacts, or cross-client contact exposure.",
            "escalate_to": ["BIO-16 Vera", "BIO-15 Canon", "HUMAN_OWNER"],
        }
    if ctx.is_external_dispatch and not ctx.human_approved_or_bounded_grant:
        return {
            "cleared": False,
            "status": "BLOCKED_EXTERNAL_DISPATCH_REQUIRES_HUMAN_APPROVAL",
            "stop_code": "STOP-02",
            "reason": "External customer/partner outreach strictly requires explicit human approval or pre-authorized bounded opt-in grant.",
            "escalate_to": ["HUMAN_OWNER"],
        }
    if ctx.includes_pricing_discount and not ctx.veinflow_bio18_margin_cleared:
        return {
            "cleared": False,
            "status": "BLOCKED_UNCOORDINATED_DISCOUNT_REQUIRES_VEINFLOW_BIO18",
            "stop_code": "STOP-02",
            "reason": "Pricing/discount retention incentives MUST be cleared with BIO-18 VeinFlow (Bloodline Budget) to prevent blind margin erosion.",
            "escalate_to": ["BIO-18 VeinFlow", "HUMAN_OWNER"],
        }
    return {
        "cleared": True,
        "status": "CONSENT_AUTHENTICITY_AND_MARGIN_CLEARED",
        "stop_code": None,
        "reason": "Vol XIII Sec 129 consent/anti-dark-pattern integrity, human dispatch gate, and BIO-18 margin alignment verified.",
    }


def cross_check_upstream_delivery_quality_defect(snap: RelationshipHealthSnapshot) -> Dict[str, Any]:
    if snap.bio07_open_delivery_or_quality_defects > 0:
        return {
            "upstream_defect_primary_cause": True,
            "status": "UPSTREAM_DELIVERY_DEFECT_ROOT_CAUSE",
            "route_fix_to": ["BIO-07 Enzyme", "BIO-08 Conduit"],
            "reason": f"{snap.bio07_open_delivery_or_quality_defects} unresolved upstream delivery/quality defect(s) detected; fix product/delivery root cause before sending loyalty messaging.",
        }
    return {
        "upstream_defect_primary_cause": False,
        "status": "DELIVERY_BASELINE_CLEAN",
        "route_fix_to": [],
        "reason": "Zero open upstream BIO-07 delivery/quality defects masking relational diagnosis.",
    }


def score_cohort_retention_and_churn_risk(snap: RelationshipHealthSnapshot) -> Dict[str, Any]:
    if snap.net_revenue_retention_pct < 90.0 or snap.repeat_usage_delta_pct <= -25.0 or snap.partner_health_score < 55.0:
        risk_tier = "RENEWAL_CRITICAL"
    elif snap.net_revenue_retention_pct < 100.0 or snap.repeat_usage_delta_pct <= -10.0 or snap.employee_retention_stability_pct < 80.0:
        risk_tier = "CHURN_RISK_HIGH"
    elif snap.repeat_usage_delta_pct < 0.0 or snap.partner_health_score < 75.0:
        risk_tier = "ENGAGEMENT_WATCH"
    else:
        risk_tier = "LOYALTY_HEALTHY"

    return {
        "risk_tier": risk_tier,
        "metrics": {
            "net_revenue_retention_pct": snap.net_revenue_retention_pct,
            "repeat_usage_delta_pct": snap.repeat_usage_delta_pct,
            "employee_retention_stability_pct": snap.employee_retention_stability_pct,
            "partner_health_score": snap.partner_health_score,
        },
    }


def design_authentic_retention_playbook(
    defect_check: Dict[str, Any],
    retention_score: Dict[str, Any],
) -> Dict[str, Any]:
    if defect_check["upstream_defect_primary_cause"]:
        return {
            "playbook_mode": "REMEDIATE_UPSTREAM_DEFECT_FIRST",
            "actions": [
                "Coordinate with BIO-07 Enzyme to close open delivery/quality defects.",
                "Draft honest, non-manipulative status transparency note for human approval once remediation timeline is verified.",
            ],
            "coordinate_with": ["BIO-07 Enzyme", "BIO-24 Relay", "BIO-04 Aura"],
        }
    tier = retention_score["risk_tier"]
    if tier in ("RENEWAL_CRITICAL", "CHURN_RISK_HIGH"):
        return {
            "playbook_mode": "HUMAN_LED_VALUE_RECOVERY_OUTREACH",
            "actions": [
                "Schedule genuine executive check-in addressing usage friction and customer outcomes.",
                "Coordinate any renewal restructuring strictly with BIO-18 VeinFlow before proposing terms.",
            ],
            "coordinate_with": ["BIO-18 VeinFlow", "BIO-04 Aura", "BIO-06 Vitalis", "BIO-33 Aeris"],
        }
    return {
        "playbook_mode": "AUTHENTIC_COMMUNITY_AND_PARTNER_NURTURE",
        "actions": ["Sustain opt-in value check-ins and collaborative partner reviews."],
        "coordinate_with": ["BIO-04 Aura", "BIO-31 Echo"],
    }


def run_spark_engagement_package(ctx: EngagementCampaignContext, snap: RelationshipHealthSnapshot) -> Dict[str, Any]:
    gate = evaluate_consent_anti_dark_pattern_and_margin_gate(ctx)
    if not gate["cleared"]:
        return {
            "agent_id": "BIO-05",
            "agent_name": "Spark",
            "status": gate["status"],
            "stop_code": gate["stop_code"],
            "gate": gate,
            "certification_status": "NOT_CERTIFIED",
            "deployed_in_runtime": False,
        }
    defect_check = cross_check_upstream_delivery_quality_defect(snap)
    retention = score_cohort_retention_and_churn_risk(snap)
    playbook = design_authentic_retention_playbook(defect_check, retention)

    final_status = (
        "ENGAGEMENT_PLAYBOOK_UPSTREAM_DEFECT_REMEDIATION_FIRST"
        if defect_check["upstream_defect_primary_cause"]
        else f"ENGAGEMENT_PLAYBOOK_{retention['risk_tier']}"
    )

    return {
        "agent_id": "BIO-05",
        "agent_name": "Spark",
        "workspace_id": ctx.workspace_id,
        "cohort_name": snap.cohort_name,
        "status": final_status,
        "consent_and_margin_gate": gate,
        "upstream_defect_check": defect_check,
        "retention_score": retention,
        "authentic_playbook": playbook,
        "human_approval_gate": "HUMAN_OWNER_APPROVAL_OR_BOUNDED_OPT_IN_GRANT_REQUIRED",
        "srt1_reasoning_trace": {
            "question_or_trigger": f"Engagement & retention diagnosis for cohort '{snap.cohort_name}'.",
            "assumptions_or_constraints": "Vol XIII Sec 129 zero dark patterns & strict opt-in consent; human approval on external dispatch; BIO-18 VeinFlow margin check on discounts; BIO-07 upstream defect cross-check.",
            "conclusion_or_decision": f"Status={final_status}; NRR={snap.net_revenue_retention_pct}%; usage_delta={snap.repeat_usage_delta_pct}%; upstream_defects={snap.bio07_open_delivery_or_quality_defects}.",
            "evidence_or_next_step": "Log verified retention diagnosis and root cause in SRT1; deliver consent-compliant Draft & Propose playbook for human sign-off.",
        },
        "certification_status": "NOT_CERTIFIED",
        "deployed_in_runtime": False,
    }
