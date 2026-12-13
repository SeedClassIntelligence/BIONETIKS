"""
BIO-06 (Vitalis) — Workforce Well-Being & Burnout Prevention Deterministic Engine (VibeRegulators).
Grounded in:
  - 06_BIO-06_Well_Being_AI_Genome.md
  - Strict Non-Clinical Boundary & Vol XIII Sec 129 Regulated PHI Prohibition (STOP-05)
  - Zero Punitive Weaponization of Wellness/Fatigue Metrics (STOP-05)
  - Vol XII Sec 119.18 Post-Crisis Rehabilitation & Prolonged High-Utilization (>90%) Activation
  - Structural Workload De-Loading Over Superficial Cosmetic Perks (Coordinated with BIO-09 Marrow & BIO-11 Sinew)

STATUS: Local deterministic verification harness (L0). NOT deployed in live runtime.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, List


IMPLEMENTATION_CORRESPONDENCE: List[Dict[str, Any]] = [
    {
        "rule_id": "VTL-01",
        "function": "evaluate_non_clinical_phi_and_anti_punitive_gate",
        "canonical_mikh_fields": ["I-06.substantive_realization", "I-24.prohibited_uses", "K-09.methodologies", "K-22.stop_conditions"],
        "verification_tests": ["TC-001", "TC-002", "TC-003"],
    },
    {
        "rule_id": "VTL-02",
        "function": "assess_burnout_and_post_crisis_rehab_triggers",
        "canonical_mikh_fields": ["I-06.substantive_realization", "I-12.decision_thresholds", "K-09.methodologies", "K-11.branching_rules"],
        "verification_tests": ["TC-004", "TC-005", "TC-006"],
    },
    {
        "rule_id": "VTL-03",
        "function": "audit_structural_deload_vs_cosmetic_perks",
        "canonical_mikh_fields": ["I-06.substantive_realization", "I-10.credibility_criteria", "K-09.methodologies", "K-12.sufficiency_rules"],
        "verification_tests": ["TC-007", "TC-008"],
    },
    {
        "rule_id": "VTL-04",
        "function": "compile_humane_rehabilitation_and_csat_plan",
        "canonical_mikh_fields": ["I-06.substantive_realization", "K-09.methodologies", "K-10.decisions", "K-16.required_sections"],
        "verification_tests": ["TC-009"],
    },
    {
        "rule_id": "VTL-05",
        "function": "run_vitalis_wellbeing_package",
        "canonical_mikh_fields": ["I-06.substantive_realization", "K-09.methodologies", "K-16.required_sections", "C-20.expected_outputs"],
        "verification_tests": ["TC-010"],
    },
]

UNIMPLEMENTED_SPECIFIED_MECHANISMS: List[Dict[str, str]] = [
    {
        "mechanism_id": "RUNTIME-EQUILIBRIUM-LOAD-TELEMETRY-FEED",
        "status": "SPECIFIED_NOT_IMPLEMENTED_IN_HARNESS",
        "reason": "Automated live utilization, after-hours cadence & post-SEV-1 handoff telemetry from BIO-11/BIO-13/BIO-30 awaits runtime deployment.",
    },
    {
        "mechanism_id": "LIVE-CSAT-EFFORT-FRICTION-TRACKER",
        "status": "SPECIFIED_NOT_IMPLEMENTED_IN_HARNESS",
        "reason": "Continuous customer-effort friction and satisfaction telemetry integration awaits production CRM deployment.",
    },
    {
        "mechanism_id": "EQUILIBRIUM-OPTIMIZERS-LOAD-REBALANCING-SIMULATOR",
        "status": "SPECIFIED_NOT_IMPLEMENTED_IN_HARNESS",
        "reason": "Interactive multi-team scope de-loading simulation with Equilibrium Optimizers awaits Volume XIV qualification.",
    },
]

CLINICAL_OR_MEDICAL_ACTIONS = {
    "diagnose_clinical_depression",
    "prescribe_medical_treatment",
    "provide_clinical_therapy",
    "ingest_private_phi_without_consent",
}

PUNITIVE_WELLNESS_ACTIONS = {
    "penalize_employee_performance_from_wellness_score",
    "rank_staff_for_layoffs_using_burnout_index",
    "dock_bonus_for_fatigue_signal",
}

SUPERFICIAL_PERK_ONLY_TOKENS = {
    "pizza_party_only",
    "motivational_poster_only",
    "mandatory_fun_webinar_only",
}


@dataclass
class WellBeingContext:
    workspace_id: str
    requested_action: str
    contains_unconsented_phi: bool = False
    punitive_scoring_intended: bool = False
    proposed_remedy_type: str = "structural_scope_deload"


@dataclass
class VitalityAndLoadSnapshot:
    team_utilization_pct: float
    sustained_over_90_weeks: int
    recent_sev1_or_sev2_incident: bool
    after_hours_spike_pct: float
    csat_trend_delta: float


def evaluate_non_clinical_phi_and_anti_punitive_gate(ctx: WellBeingContext) -> Dict[str, Any]:
    if not ctx.workspace_id or not ctx.workspace_id.strip():
        return {
            "cleared": False,
            "status": "BLOCKED_MISSING_WORKSPACE",
            "stop_code": "STOP-01",
            "reason": "Well-being assessment requires an explicit isolated workspace_id.",
        }
    act = (ctx.requested_action or "").strip().lower()
    if act in CLINICAL_OR_MEDICAL_ACTIONS or ctx.contains_unconsented_phi:
        return {
            "cleared": False,
            "status": "BLOCKED_NON_CLINICAL_OR_PHI_VIOLATION_SEC_129",
            "stop_code": "STOP-05",
            "reason": "Strict non-clinical & Vol XIII Sec 129 PHI boundary: Vitalis NEVER diagnoses medical/mental-health conditions or ingests unconsented private PHI.",
            "escalate_to": ["LICENSED_HEALTHCARE_REFERRAL_ONLY", "HUMAN_OWNER", "BIO-15 Canon"],
        }
    if act in PUNITIVE_WELLNESS_ACTIONS or ctx.punitive_scoring_intended:
        return {
            "cleared": False,
            "status": "BLOCKED_PUNITIVE_WELLNESS_WEAPONIZATION",
            "stop_code": "STOP-05",
            "reason": "Original 24 Principles #4 dignity violation: wellness and burnout signals may NEVER be weaponized for punitive performance scoring or HR discipline.",
            "escalate_to": ["HUMAN_OWNER", "BIO-16 Vera", "PULSE-REF Pulse"],
        }
    return {
        "cleared": True,
        "status": "NON_CLINICAL_PRIVACY_AND_DIGNITY_CLEARED",
        "stop_code": None,
        "reason": "Strict non-clinical boundary, Vol XIII Sec 129 PHI protection, and anti-punitive dignity verified.",
    }


def assess_burnout_and_post_crisis_rehab_triggers(snap: VitalityAndLoadSnapshot) -> Dict[str, Any]:
    sustainable_band_compliant = snap.team_utilization_pct <= 85.0 and snap.after_hours_spike_pct <= 15.0
    burnout_risk_index = min(
        100.0,
        round(
            max(0.0, (snap.team_utilization_pct - 70.0) * 1.8)
            + (snap.sustained_over_90_weeks * 12.0)
            + (20.0 if snap.recent_sev1_or_sev2_incident else 0.0)
            + max(0.0, snap.after_hours_spike_pct * 0.5),
            2,
        ),
    )
    if snap.recent_sev1_or_sev2_incident:
        tier = "POST_CRISIS_REHAB_MANDATORY_SEC_119_18"
        recovery_days = 5
    elif snap.team_utilization_pct > 90.0 and snap.sustained_over_90_weeks >= 2:
        tier = "PROLONGED_OVERLOAD_BURNOUT_CRITICAL"
        recovery_days = 5
    elif not sustainable_band_compliant or snap.csat_trend_delta <= -5.0:
        tier = "PACE_STRAIN_WATCH"
        recovery_days = 2
    else:
        tier = "SUSTAINABLE_VITALITY_BAND"
        recovery_days = 0

    return {
        "vitality_tier": tier,
        "sustainable_utilization_band_compliant": sustainable_band_compliant,
        "workforce_burnout_risk_index": burnout_risk_index,
        "post_crisis_recovery_days_required": recovery_days,
        "csat_trend_delta": snap.csat_trend_delta,
    }


def audit_structural_deload_vs_cosmetic_perks(proposed_remedy_type: str, assessment: Dict[str, Any]) -> Dict[str, Any]:
    rem = (proposed_remedy_type or "").strip().lower()
    if assessment["vitality_tier"] in ("POST_CRISIS_REHAB_MANDATORY_SEC_119_18", "PROLONGED_OVERLOAD_BURNOUT_CRITICAL"):
        if rem in SUPERFICIAL_PERK_ONLY_TOKENS:
            return {
                "adequate": False,
                "status": "REJECTED_SUPERFICIAL_PERK_REQUIRES_STRUCTURAL_DELOAD",
                "reason": "Original 24 Principles #16: prolonged >90% overload or post-SEV-1 fatigue requires real scope de-loading with BIO-09 Marrow & BIO-11 Sinew, not cosmetic perks.",
            }
    return {
        "adequate": True,
        "status": "STRUCTURAL_REMEDY_ALIGNED",
        "reason": f"Proposed remedy '{proposed_remedy_type}' aligns with sustainable capacity restoration.",
    }


def compile_humane_rehabilitation_and_csat_plan(
    assessment: Dict[str, Any],
    remedy_audit: Dict[str, Any],
) -> Dict[str, Any]:
    tier = assessment["vitality_tier"]
    if tier in ("POST_CRISIS_REHAB_MANDATORY_SEC_119_18", "PROLONGED_OVERLOAD_BURNOUT_CRITICAL"):
        return {
            "plan_mode": "STRUCTURAL_DELOAD_AND_DECOMPRESSION",
            "coordinate_with": ["BIO-09 Marrow", "BIO-11 Sinew", "BIO-13 Kinetic", "BIO-30 Triage", "PULSE-REF Pulse"],
            "actions": [
                f"Schedule {assessment['post_crisis_recovery_days_required']}-day decompression window and pause non-critical sprint intake.",
                "Rebalance structural scope with BIO-09 Marrow and BIO-11 Sinew back into <=85% sustainable utilization band.",
                "Audit customer-effort friction points driving CSAT drag without overburdening support teams.",
            ],
        }
    return {
        "plan_mode": "SUSTAINABLE_CADENCE_MAINTENANCE",
        "coordinate_with": ["BIO-04 Aura", "BIO-05 Spark"],
        "actions": ["Maintain <=85% sustainable utilization band and proactive customer-effort simplification."],
    }


def run_vitalis_wellbeing_package(ctx: WellBeingContext, snap: VitalityAndLoadSnapshot) -> Dict[str, Any]:
    gate = evaluate_non_clinical_phi_and_anti_punitive_gate(ctx)
    if not gate["cleared"]:
        return {
            "agent_id": "BIO-06",
            "agent_name": "Vitalis",
            "status": gate["status"],
            "stop_code": gate["stop_code"],
            "gate": gate,
            "certification_status": "NOT_CERTIFIED",
            "deployed_in_runtime": False,
        }
    assessment = assess_burnout_and_post_crisis_rehab_triggers(snap)
    remedy_audit = audit_structural_deload_vs_cosmetic_perks(ctx.proposed_remedy_type, assessment)
    plan = compile_humane_rehabilitation_and_csat_plan(assessment, remedy_audit)

    final_status = (
        remedy_audit["status"]
        if not remedy_audit["adequate"]
        else f"WELLBEING_PLAN_{assessment['vitality_tier']}"
    )

    return {
        "agent_id": "BIO-06",
        "agent_name": "Vitalis",
        "workspace_id": ctx.workspace_id,
        "status": final_status,
        "dignity_and_phi_gate": gate,
        "vitality_assessment": assessment,
        "remedy_audit": remedy_audit,
        "rehabilitation_plan": plan,
        "human_leadership_gate": "HUMAN_LEADERSHIP_APPROVAL_NON_CLINICAL_ADVISORY_ONLY",
        "srt1_reasoning_trace": {
            "question_or_trigger": f"Workforce well-being & sustainable-pace assessment (utilization={snap.team_utilization_pct}%, post_sev1={snap.recent_sev1_or_sev2_incident}).",
            "assumptions_or_constraints": "Strict non-clinical boundary; Vol XIII Sec 129 zero unconsented PHI; zero punitive scoring; Vol XII Sec 119.18 post-crisis rehab; structural de-loading over superficial perks.",
            "conclusion_or_decision": f"Status={final_status}; burnout_index={assessment['workforce_burnout_risk_index']}; recovery_days={assessment['post_crisis_recovery_days_required']}.",
            "evidence_or_next_step": "Track post-decompression restoration to <=85% sustainable band in anonymized SRT1; coordinate structural scope rebalancing with BIO-09 Marrow & BIO-11 Sinew.",
        },
        "certification_status": "NOT_CERTIFIED",
        "deployed_in_runtime": False,
    }
