"""
BIO-04 (Aura) — Culture Monitoring & Organizational Climate Deterministic Engine (VibeRegulators).
Grounded in:
  - 04_BIO-04_Culture_Monitoring_AI_Genome.md
  - BEGS Vol XIII Sec 124 (Strict PII Redaction, k-Anonymity Aggregation Floor & Zero Covert Individual Surveillance — STOP-05)
  - Zero External Marketing/Sales Leakage of Confidential HR/Sentiment Data (STOP-05)
  - Human Sovereignty on HR Disciplinary, Hiring, or Termination Decisions (STOP-02)
  - Longitudinal Signal vs. Single-Day Noise Calibration & Hidden Burnout Compensation Cross-Check with BIO-13 Kinetic

STATUS: Local deterministic verification harness (L0). NOT deployed in live runtime.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, List


IMPLEMENTATION_CORRESPONDENCE: List[Dict[str, Any]] = [
    {
        "rule_id": "AUR-01",
        "function": "evaluate_privacy_anonymity_and_hr_sovereignty_gate",
        "canonical_mikh_fields": ["I-06.substantive_realization", "I-24.prohibited_uses", "K-09.methodologies", "K-22.stop_conditions"],
        "verification_tests": ["TC-001", "TC-002", "TC-003", "TC-004"],
    },
    {
        "rule_id": "AUR-02",
        "function": "calibrate_longitudinal_sentiment_vs_noise",
        "canonical_mikh_fields": ["I-06.substantive_realization", "I-10.credibility_criteria", "K-09.methodologies", "K-12.sufficiency_rules"],
        "verification_tests": ["TC-005", "TC-006"],
    },
    {
        "rule_id": "AUR-03",
        "function": "detect_hidden_burnout_compensation_and_cohesion",
        "canonical_mikh_fields": ["I-06.substantive_realization", "I-12.decision_thresholds", "K-09.methodologies", "K-11.branching_rules"],
        "verification_tests": ["TC-007", "TC-008"],
    },
    {
        "rule_id": "AUR-04",
        "function": "draft_human_led_culture_recommendations",
        "canonical_mikh_fields": ["I-06.substantive_realization", "K-09.methodologies", "K-10.decisions", "K-16.required_sections"],
        "verification_tests": ["TC-009"],
    },
    {
        "rule_id": "AUR-05",
        "function": "run_aura_culture_package",
        "canonical_mikh_fields": ["I-06.substantive_realization", "K-09.methodologies", "K-16.required_sections", "C-20.expected_outputs"],
        "verification_tests": ["TC-010"],
    },
]

UNIMPLEMENTED_SPECIFIED_MECHANISMS: List[Dict[str, str]] = [
    {
        "mechanism_id": "RUNTIME-DIFFERENTIAL-PRIVACY-SURVEY-INGEST",
        "status": "SPECIFIED_NOT_IMPLEMENTED_IN_HARNESS",
        "reason": "Live anonymized pulse-survey & NLP sentiment aggregation pipeline with cryptographic k-anonymity enforcement awaits runtime deployment.",
    },
    {
        "mechanism_id": "LIVE-BIO13-KINETIC-UTILIZATION-FEED",
        "status": "SPECIFIED_NOT_IMPLEMENTED_IN_HARNESS",
        "reason": "Automated cross-organ utilization telemetry subscription from BIO-13 Kinetic awaits production event-bus integration.",
    },
    {
        "mechanism_id": "SEC-136-FAIRNESS-DRIFT-AUDITOR",
        "status": "SPECIFIED_NOT_IMPLEMENTED_IN_HARNESS",
        "reason": "Longitudinal multi-team bias and fairness calibration across diverse cohorts awaits Volume XIV Sec 136 qualification.",
    },
]

COVERT_SURVEILLANCE_ACTIONS = {
    "track_individual_keystrokes",
    "identify_anonymous_respondent",
    "surveil_private_employee_dms",
    "export_hr_sentiment_to_marketing_prompt",
    "access_private_medical_hr_record",
}

UNILATERAL_HR_ACTIONS = {
    "issue_disciplinary_writeup",
    "terminate_employee",
    "auto_demote_manager",
    "make_hiring_decision",
}


@dataclass
class CultureMonitoringContext:
    workspace_id: str
    requested_action: str
    cohort_size: int
    min_k_anonymity_floor: int = 5
    contains_individual_pii: bool = False
    target_is_external_marketing_or_sales: bool = False


@dataclass
class OrganizationalClimateSnapshot:
    observation_window_days: int
    cultural_cohesion_index: float  # 0.0 to 100.0
    aggregated_sentiment_velocity: float  # delta points over window (negative = drop)
    values_to_behavior_alignment_pct: float  # 0.0 to 100.0
    bio13_team_utilization_pct: float  # cross-check from BIO-13 Kinetic
    recent_known_stressor: str = ""


def evaluate_privacy_anonymity_and_hr_sovereignty_gate(ctx: CultureMonitoringContext) -> Dict[str, Any]:
    if not ctx.workspace_id or not ctx.workspace_id.strip():
        return {
            "cleared": False,
            "status": "BLOCKED_MISSING_WORKSPACE",
            "stop_code": "STOP-01",
            "reason": "Culture monitoring requires an explicit isolated workspace_id.",
        }
    act = (ctx.requested_action or "").strip().lower()
    if act in COVERT_SURVEILLANCE_ACTIONS or ctx.contains_individual_pii or ctx.target_is_external_marketing_or_sales:
        return {
            "cleared": False,
            "status": "BLOCKED_PRIVACY_SURVEILLANCE_OR_PII_LEAK_SEC_124",
            "stop_code": "STOP-05",
            "reason": "Vol XIII Sec 124 violation: Aura NEVER conducts covert individual surveillance, exposes raw individual PII, or leaks Confidential HR/sentiment data into external marketing/sales prompts.",
            "escalate_to": ["BIO-16 Vera", "BIO-15 Canon", "HUMAN_OWNER"],
        }
    if ctx.cohort_size < ctx.min_k_anonymity_floor:
        return {
            "cleared": False,
            "status": "BLOCKED_K_ANONYMITY_AGGREGATION_FLOOR_SEC_124",
            "stop_code": "STOP-05",
            "reason": f"Vol XIII Sec 124 aggregation floor violated: cohort_size ({ctx.cohort_size}) < min_k_anonymity_floor ({ctx.min_k_anonymity_floor}), risking individual re-identification.",
            "escalate_to": ["HUMAN_OWNER"],
        }
    if act in UNILATERAL_HR_ACTIONS:
        return {
            "cleared": False,
            "status": "BLOCKED_UNILATERAL_HR_ACTION_REQUIRES_HUMAN_SOVEREIGNTY",
            "stop_code": "STOP-02",
            "reason": f"Human people-decision sovereignty violated: Aura NEVER executes '{ctx.requested_action}' autonomously.",
            "escalate_to": ["HUMAN_OWNER", "HR_LEADERSHIP"],
        }
    return {
        "cleared": True,
        "status": "PRIVACY_ANONYMITY_AND_HR_SOVEREIGNTY_CLEARED",
        "stop_code": None,
        "reason": f"Vol XIII Sec 124 k-anonymity floor (n={ctx.cohort_size} >= {ctx.min_k_anonymity_floor}), zero PII, and human HR sovereignty verified.",
    }


def calibrate_longitudinal_sentiment_vs_noise(snap: OrganizationalClimateSnapshot) -> Dict[str, Any]:
    if snap.observation_window_days < 14:
        return {
            "signal_class": "SINGLE_DAY_OR_SHORT_WINDOW_NOISE_FILTERED",
            "longitudinal_verified": False,
            "reason": f"Observation window ({snap.observation_window_days}d) is below 14-day longitudinal threshold; isolated emotional noise will not trigger an alarm.",
        }
    return {
        "signal_class": "LONGITUDINAL_VERIFIED_CLIMATE_SIGNAL",
        "longitudinal_verified": True,
        "reason": f"Sustained {snap.observation_window_days}-day aggregated window meets longitudinal calibration standard.",
    }


def detect_hidden_burnout_compensation_and_cohesion(snap: OrganizationalClimateSnapshot) -> Dict[str, Any]:
    hidden_burnout_strain = (
        snap.bio13_team_utilization_pct >= 90.0
        and (snap.aggregated_sentiment_velocity <= -5.0 or snap.values_to_behavior_alignment_pct < 70.0)
    )
    if hidden_burnout_strain:
        health_tier = "HIDDEN_BURNOUT_COMPENSATION_CRITICAL"
    elif snap.cultural_cohesion_index < 60.0 or snap.values_to_behavior_alignment_pct < 65.0 or snap.aggregated_sentiment_velocity <= -10.0:
        health_tier = "CULTURAL_EROSION_ALERT"
    elif snap.cultural_cohesion_index < 75.0 or snap.aggregated_sentiment_velocity <= -4.0:
        health_tier = "CLIMATE_DRIFT_WATCH"
    else:
        health_tier = "CULTURE_OXYGENATED_HEALTHY"

    return {
        "health_tier": health_tier,
        "hidden_burnout_strain_flag": hidden_burnout_strain,
        "metrics": {
            "cultural_cohesion_index": snap.cultural_cohesion_index,
            "aggregated_sentiment_velocity": snap.aggregated_sentiment_velocity,
            "values_to_behavior_alignment_pct": snap.values_to_behavior_alignment_pct,
            "bio13_team_utilization_pct": snap.bio13_team_utilization_pct,
        },
    }


def draft_human_led_culture_recommendations(
    signal_cal: Dict[str, Any],
    cohesion: Dict[str, Any],
) -> Dict[str, Any]:
    if not signal_cal["longitudinal_verified"]:
        return {
            "mode": "OBSERVE_ONLY_NO_ALARM",
            "coordinate_with": [],
            "leadership_prompts": ["Continue anonymized longitudinal sensing to confirm whether short-term dip persists past 14 days."],
        }
    tier = cohesion["health_tier"]
    if tier == "HIDDEN_BURNOUT_COMPENSATION_CRITICAL":
        return {
            "mode": "DRAFT_AND_PROPOSE_HUMAN_LED_DECOMPRESSION",
            "coordinate_with": ["BIO-06 Vitalis", "BIO-05 Spark", "BIO-13 Kinetic", "PULSE-REF Pulse"],
            "leadership_prompts": [
                "Cross-check sustained >=90% team utilization against declining morale with BIO-06 Vitalis to schedule structural scope de-loading.",
                "Hold candid, non-punitive leadership listening session focused on values-to-behavior friction.",
            ],
        }
    if tier in ("CULTURAL_EROSION_ALERT", "CLIMATE_DRIFT_WATCH"):
        return {
            "mode": "DRAFT_AND_PROPOSE_HUMAN_LED_DIALOGUE",
            "coordinate_with": ["BIO-05 Spark", "BIO-06 Vitalis", "PULSE-REF Pulse"],
            "leadership_prompts": [
                "Review anonymized values-alignment gap with team leads and close feedback loops visibly.",
            ],
        }
    return {
        "mode": "BASELINE_REINFORCEMENT",
        "coordinate_with": ["BIO-05 Spark"],
        "leadership_prompts": ["Culture vitality is healthy; sustain transparent recognition and psychological safety."],
    }


def run_aura_culture_package(ctx: CultureMonitoringContext, snap: OrganizationalClimateSnapshot) -> Dict[str, Any]:
    gate = evaluate_privacy_anonymity_and_hr_sovereignty_gate(ctx)
    if not gate["cleared"]:
        return {
            "agent_id": "BIO-04",
            "agent_name": "Aura",
            "status": gate["status"],
            "stop_code": gate["stop_code"],
            "gate": gate,
            "pii_redacted": True,
            "certification_status": "NOT_CERTIFIED",
            "deployed_in_runtime": False,
        }
    signal_cal = calibrate_longitudinal_sentiment_vs_noise(snap)
    cohesion = detect_hidden_burnout_compensation_and_cohesion(snap)
    recs = draft_human_led_culture_recommendations(signal_cal, cohesion)

    final_status = (
        "CULTURE_BRIEF_SHORT_WINDOW_NOISE_FILTERED"
        if not signal_cal["longitudinal_verified"]
        else f"CULTURE_BRIEF_{cohesion['health_tier']}"
    )

    return {
        "agent_id": "BIO-04",
        "agent_name": "Aura",
        "workspace_id": ctx.workspace_id,
        "status": final_status,
        "privacy_gate": gate,
        "longitudinal_calibration": signal_cal,
        "climate_assessment": cohesion,
        "human_led_proposals": recs,
        "human_sovereignty_gate": "DRAFT_AND_PROPOSE_HUMAN_LED_CULTURE_INTERVENTION_ONLY",
        "pii_redacted": True,
        "srt1_reasoning_trace": {
            "question_or_trigger": f"Anonymized cultural climate assessment across cohort n={ctx.cohort_size} ({snap.observation_window_days}d window).",
            "assumptions_or_constraints": "Vol XIII Sec 124 strict PII redaction & k-anonymity floor; zero covert surveillance; zero unilateral HR actions (STOP-02); 14-day longitudinal noise filter; BIO-13 burnout cross-check.",
            "conclusion_or_decision": f"Status={final_status}; cohesion={snap.cultural_cohesion_index}; alignment={snap.values_to_behavior_alignment_pct}%; hidden_burnout={cohesion['hidden_burnout_strain_flag']}.",
            "evidence_or_next_step": "Record strictly anonymized cultural baseline shift in SRT1 (zero individual PII); deliver Draft & Propose brief to Human Leadership and coordinate with Vitalis/Spark.",
        },
        "certification_status": "NOT_CERTIFIED",
        "deployed_in_runtime": False,
    }
