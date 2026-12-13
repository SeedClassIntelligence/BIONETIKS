"""Deterministic Capability Training & Skill Conditioning Engine for BIO-12 Reflex.

Implements verified local-harness rules corresponding directly to MIKH-BIO-12-REFLEX-TRAINING-79-V1.0:
  - REF-01: Non-Accredited Statutory License Blocker (STOP-02), Client-PII Training Scrubber & HR Learner
            Confidentiality Guard (STOP-05, Vol XIII Sec 124), and VibeRegulators Supportive-Tone Gate
  - REF-02: Live SOP Grounding & Freshness Verification against BIO-07 Enzyme / BIO-15 Canon / BIO-16 Vera
  - REF-03: Error-Rate & Bus-Factor Skill Conditioning Planner (Active Practice Drills over Generic Slides)
  - REF-04: Post-Training Error-Reduction, Time-to-Fluency & SOP-Freshness Telemetry Scorer
  - REF-05: Conditioning Brief Packager with Human Curriculum Sign-Off & SRT1 4-Field Thought-Process Trace
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional


IMPLEMENTATION_CORRESPONDENCE: List[Dict[str, Any]] = [
    {
        "rule_id": "REF-01",
        "function": "enforce_training_governance_and_privacy",
        "canonical_mikh_fields": ["I-06.substantive_realization", "I-11.prohibited_shortcuts", "K-09.methodologies", "K-11.stop_conditions"],
        "verification_tests": ["TC-001", "TC-002", "TC-003"],
    },
    {
        "rule_id": "REF-02",
        "function": "verify_sop_freshness_and_grounding",
        "canonical_mikh_fields": ["I-06.substantive_realization", "I-13.quality_standards", "K-09.methodologies", "K-11.branch_rules"],
        "verification_tests": ["TC-004", "TC-005"],
    },
    {
        "rule_id": "REF-03",
        "function": "diagnose_skill_gap_and_condition_plan",
        "canonical_mikh_fields": ["I-06.substantive_realization", "I-08.heuristics", "K-09.methodologies", "K-10.skills"],
        "verification_tests": ["TC-006", "TC-007"],
    },
    {
        "rule_id": "REF-04",
        "function": "measure_training_transfer_and_fluency",
        "canonical_mikh_fields": ["I-06.substantive_realization", "I-18.internal_checks", "K-09.methodologies", "K-18.quality_thresholds"],
        "verification_tests": ["TC-008", "TC-009"],
    },
    {
        "rule_id": "REF-05",
        "function": "assemble_conditioning_package",
        "canonical_mikh_fields": ["I-20.expected_outputs", "K-09.methodologies", "K-16.output_templates", "C-20.expected_outputs"],
        "verification_tests": ["TC-010"],
    },
]

UNIMPLEMENTED_SPECIFIED_MECHANISMS: List[Dict[str, str]] = [
    {
        "mechanism_id": "LIVE-LMS-SYNAPSE-FEED",
        "mikh_reference": "K-13.TCAP-02 / C-16",
        "status": "SPECIFIED_NOT_IMPLEMENTED_IN_LOCAL_HARNESS",
        "reason": "Live encrypted LMS and BIO-07 SOP repository webhooks via BIO-23 Synapse await runtime deployment.",
    },
    {
        "mechanism_id": "ADAPTIVE-VOICE-SIMULATOR-ENGINE",
        "mikh_reference": "K-13.TCAP-03 / C-16",
        "status": "SPECIFIED_NOT_IMPLEMENTED_IN_LOCAL_HARNESS",
        "reason": "Interactive multi-turn voice/roleplay coaching sandbox awaits runtime LLM + workspace UI integration.",
    },
    {
        "mechanism_id": "LIVE-SHADOW-MODE-CERTIFICATION",
        "mikh_reference": "C-19 / C-25",
        "status": "NOT_RUN",
        "reason": "BEGS Volume XIV Sec 138 Shadow Mode and live error-reduction calibration have not been executed.",
    },
]


REGULATED_LICENSE_TOKENS = {
    "medical_license", "clinical_license", "legal_bar", "attorney_license",
    "osha_certification", "finra_series", "cpa_license", "nursing_license",
    "commercial_pilot_license", "electrical_contractor_license", "statutory_license",
}

CLIENT_PII_TOKENS = {
    "ssn", "social_security", "credit_card", "card_number", "client_email",
    "patient_dob", "home_address", "bank_routing", "raw_client_record", "tax_id",
}

PUNITIVE_SHAMING_TOKENS = {
    "public_shaming", "wall_of_shame", "incompetent", "humiliate",
    "punitive_leaderboard", "stupid_mistake", "embarrass_learner", "name_and_shame",
}


@dataclass
class SOPReference:
    sop_id: str
    title: str
    owner_organ: str  # e.g. BIO-07_ENZYME, BIO-15_CANON, BIO-16_VERA
    status: str  # VERIFIED_ACTIVE, STALE, DRAFT, DEPRECATED
    age_days: int
    version: str = "1.0"


@dataclass
class SkillGapRecord:
    role_name: str
    capability_area: str
    linked_sop_id: str
    baseline_error_rate_pct: float
    current_ramp_days: float
    target_ramp_days: float
    single_person_bus_factor: bool = False
    learner_count: int = 1


def enforce_training_governance_and_privacy(
    requested_action: str,
    accredited_authority_verified: bool,
    training_content_tags: List[str],
    score_visibility: str = "LEARNER_AND_AUTHORIZED_MANAGER_ONLY",
) -> Dict[str, Any]:
    """REF-01: Block unaccredited statutory licenses (STOP-02), client PII & HR leaks (STOP-05), and shaming tone."""
    act = (requested_action or "").strip().lower()
    tags_lower = [t.strip().lower() for t in (training_content_tags or [])]
    vis = (score_visibility or "").strip().upper()

    # 1. Non-accredited statutory/regulated license certification gate (STOP-02)
    matched_license = [tok for tok in REGULATED_LICENSE_TOKENS if tok in act or any(tok in t for t in tags_lower)]
    if matched_license and not accredited_authority_verified:
        return {
            "status": "BLOCKED_UNACCREDITED_STATUTORY_CERTIFICATION",
            "stop_code": "STOP-02",
            "permitted": False,
            "matched_tokens": sorted(matched_license),
            "required_remediation": "Internal SOP readiness drills only; statutory licensure requires an accredited certifying authority and BIO-15 Canon verification.",
        }

    # 2. Client PII scrubbing gate in training examples (STOP-05, Vol XIII Sec 124)
    matched_pii = [tok for tok in CLIENT_PII_TOKENS if tok in act or any(tok in t for t in tags_lower)]
    if matched_pii:
        return {
            "status": "BLOCKED_CLIENT_PII_IN_TRAINING_MATERIAL",
            "stop_code": "STOP-05",
            "permitted": False,
            "matched_tokens": sorted(matched_pii),
            "required_remediation": "Scrub all real client PII and substitute synthetic anonymized scenarios before curriculum generation.",
        }

    # 3. Learner score HR confidentiality boundary (Vol XIII Sec 124)
    if vis not in {"LEARNER_ONLY", "LEARNER_AND_AUTHORIZED_MANAGER_ONLY", "AGGREGATED_ANONYMIZED_TEAM"}:
        return {
            "status": "BLOCKED_LEARNER_SCORE_CONFIDENTIALITY_BREACH",
            "stop_code": "STOP-05",
            "permitted": False,
            "score_visibility": vis,
            "required_remediation": "Restrict individual learner assessment scores to LEARNER_ONLY or LEARNER_AND_AUTHORIZED_MANAGER_ONLY per Vol XIII Sec 124.",
        }

    # 4. VibeRegulators supportive coaching tone boundary
    matched_shame = [tok for tok in PUNITIVE_SHAMING_TOKENS if tok in act or any(tok in t for t in tags_lower)]
    if matched_shame:
        return {
            "status": "BLOCKED_PUNITIVE_SHAMING_TONE",
            "stop_code": "STOP-05",
            "permitted": False,
            "matched_tokens": sorted(matched_shame),
            "required_remediation": "Reframe feedback into supportive, psychological-safety skill conditioning aligned with VibeRegulators (BIO-04/BIO-06).",
        }

    return {
        "status": "GOVERNANCE_AND_PRIVACY_CLEARED",
        "stop_code": None,
        "permitted": True,
        "score_visibility": vis,
        "supportive_coaching_verified": True,
    }


def verify_sop_freshness_and_grounding(
    sops: List[SOPReference],
    max_sop_age_days: int = 180,
) -> Dict[str, Any]:
    """REF-02: Enforce verified live SOP grounding against BIO-07 Enzyme / BIO-15 Canon; reject generic boilerplate or stale SOPs."""
    if not sops:
        return {
            "status": "BLOCKED_GENERIC_BOILERPLATE_NO_SOP",
            "grounded": False,
            "freshness_pct": 0.0,
            "stale_or_invalid_sops": [],
            "route_to": "BIO-07_ENZYME",
            "rationale": "BIO-12 Reflex refuses to substitute generic internet boilerplate when no verified internal SOP or compliance standard is linked.",
        }

    valid_sops: List[str] = []
    invalid_sops: List[Dict[str, Any]] = []

    for sop in sops:
        st = (sop.status or "").strip().upper()
        if st != "VERIFIED_ACTIVE" or sop.age_days > max_sop_age_days:
            invalid_sops.append({
                "sop_id": sop.sop_id,
                "title": sop.title,
                "owner_organ": sop.owner_organ,
                "status": st,
                "age_days": sop.age_days,
                "reason": "NON_ACTIVE_STATUS" if st != "VERIFIED_ACTIVE" else f"EXCEEDS_MAX_AGE_{max_sop_age_days}D",
            })
        else:
            valid_sops.append(sop.sop_id)

    freshness_pct = round((len(valid_sops) / len(sops)) * 100.0, 2)
    if invalid_sops:
        return {
            "status": "STALE_SOP_REFRESH_REQUIRED",
            "grounded": False,
            "freshness_pct": freshness_pct,
            "valid_sop_ids": valid_sops,
            "stale_or_invalid_sops": invalid_sops,
            "route_to": "BIO-07_ENZYME_AND_BIO-15_CANON",
            "rationale": "Stale or draft SOPs detected; never train staff on outdated workflows. Refresh SOP before launching conditioning.",
        }

    return {
        "status": "LIVE_SOP_GROUNDED_FRESH",
        "grounded": True,
        "freshness_pct": freshness_pct,
        "valid_sop_ids": valid_sops,
        "stale_or_invalid_sops": [],
        "route_to": None,
    }


def diagnose_skill_gap_and_condition_plan(
    gaps: List[SkillGapRecord],
    valid_sop_ids: List[str],
) -> Dict[str, Any]:
    """REF-03: Build active-practice micro-drill conditioning tracks prioritized by error rate and BIO-11 bus-factor risk."""
    tracks: List[Dict[str, Any]] = []
    valid_set = set(valid_sop_ids)
    unlinked_gaps: List[str] = []

    for g in gaps:
        if g.linked_sop_id not in valid_set:
            unlinked_gaps.append(f"{g.role_name}:{g.capability_area} (missing {g.linked_sop_id})")
            continue

        priority = "CRITICAL_CROSS_TRAINING" if g.single_person_bus_factor else (
            "HIGH_ERROR_REMEDIATION" if g.baseline_error_rate_pct >= 10.0 else "STANDARD_ONBOARDING_FLUENCY"
        )
        ramp_gap_days = round(max(0.0, g.current_ramp_days - g.target_ramp_days), 1)
        drill_modules = [
            f"SOP Walkthrough & Mental Model ({g.linked_sop_id})",
            f"Anonymized Edge-Case Decision Drill ({g.capability_area})",
            "Simulated Live Handoff & Peer Shadow Review (Supportive Coaching)",
        ]
        if g.single_person_bus_factor:
            drill_modules.append("Zero-Bus-Factor Backup Shadow Certification (BIO-11 Sinew Cross-Train)")

        tracks.append({
            "role_name": g.role_name,
            "capability_area": g.capability_area,
            "linked_sop_id": g.linked_sop_id,
            "priority": priority,
            "learner_count": g.learner_count,
            "baseline_error_rate_pct": round(g.baseline_error_rate_pct, 2),
            "ramp_reduction_opportunity_days": ramp_gap_days,
            "pedagogy_mode": "ACTIVE_ANONYMIZED_SCENARIO_DRILLS",
            "drill_modules": drill_modules,
            "supportive_coaching_note": "Focus on workflow friction and mastery milestones; zero punitive scoring.",
        })

    if unlinked_gaps:
        return {
            "status": "INCOMPLETE_SOP_LINKAGE",
            "tracks": tracks,
            "unlinked_gaps": unlinked_gaps,
        }

    return {
        "status": "CONDITIONING_PLAN_READY",
        "track_count": len(tracks),
        "critical_bus_factor_tracks": sum(1 for t in tracks if t["priority"] == "CRITICAL_CROSS_TRAINING"),
        "tracks": tracks,
        "unlinked_gaps": [],
    }


def measure_training_transfer_and_fluency(
    baseline_error_rate_pct: float,
    post_training_error_rate_pct: float,
    baseline_fluency_days: float,
    post_training_fluency_days: float,
    sop_freshness_pct: float,
) -> Dict[str, Any]:
    """REF-04: Measure real post-training error reduction and time-to-fluency improvement (anti-completion-vanity)."""
    if baseline_error_rate_pct <= 0.0:
        error_reduction_pct = 0.0
    else:
        error_reduction_pct = round(
            ((baseline_error_rate_pct - post_training_error_rate_pct) / baseline_error_rate_pct) * 100.0,
            2,
        )

    fluency_days_saved = round(baseline_fluency_days - post_training_fluency_days, 2)
    if error_reduction_pct >= 35.0 and fluency_days_saved >= 0.0 and sop_freshness_pct >= 100.0:
        verdict = "HIGH_SKILL_TRANSFER"
    elif error_reduction_pct >= 15.0:
        verdict = "PARTIAL_TRANSFER_NEEDS_COACHING"
    else:
        verdict = "TRANSFER_STALL_AUDIT_SOP_WITH_BIO07"

    return {
        "verdict": verdict,
        "post_training_error_reduction_rate_pct": error_reduction_pct,
        "onboarding_time_to_fluency_days_saved": fluency_days_saved,
        "sop_to_training_freshness_pct": round(sop_freshness_pct, 2),
        "route_to_bio07_audit": verdict == "TRANSFER_STALL_AUDIT_SOP_WITH_BIO07",
    }


def assemble_conditioning_package(
    workspace_id: str,
    requested_action: str,
    accredited_authority_verified: bool,
    training_content_tags: List[str],
    sops: List[SOPReference],
    gaps: List[SkillGapRecord],
    score_visibility: str = "LEARNER_AND_AUTHORIZED_MANAGER_ONLY",
    telemetry: Optional[Dict[str, float]] = None,
) -> Dict[str, Any]:
    """REF-05: End-to-end Reflex pipeline emitting human-gated conditioning brief and 4-field SRT1 trace."""
    gov = enforce_training_governance_and_privacy(
        requested_action=requested_action,
        accredited_authority_verified=accredited_authority_verified,
        training_content_tags=training_content_tags,
        score_visibility=score_visibility,
    )
    if not gov["permitted"]:
        return {
            "workspace_id": workspace_id,
            "final_status": gov["status"],
            "governance_gate": gov,
            "human_gate": "HUMAN_OWNER_AND_COMPLIANCE_REVIEW_REQUIRED",
            "srt1_reasoning_trace": {
                "thought_process": f"Halted BIO-12 Reflex training workflow at {gov['stop_code']} due to {gov['status']}.",
                "decision_rationale": gov["required_remediation"],
                "rejected_alternatives": ["Proceeding with unaccredited certification, raw client PII, or shaming training design"],
                "continuity_anchors": [f"workspace:{workspace_id}", f"stop:{gov['stop_code']}", "agent:BIO-12_REFLEX"],
            },
        }

    sop_check = verify_sop_freshness_and_grounding(sops)
    if not sop_check["grounded"]:
        return {
            "workspace_id": workspace_id,
            "final_status": sop_check["status"],
            "governance_gate": gov,
            "sop_freshness_audit": sop_check,
            "human_gate": "SOP_OWNER_REFRESH_REQUIRED",
            "srt1_reasoning_trace": {
                "thought_process": f"Blocked curriculum generation because SOP freshness check returned {sop_check['status']}.",
                "decision_rationale": sop_check["rationale"],
                "rejected_alternatives": ["Generating generic boilerplate courses disconnected from verified SOPs"],
                "continuity_anchors": [f"workspace:{workspace_id}", f"route:{sop_check['route_to']}", "agent:BIO-12_REFLEX"],
            },
        }

    plan = diagnose_skill_gap_and_condition_plan(gaps, sop_check["valid_sop_ids"])
    transfer_report = None
    if telemetry:
        transfer_report = measure_training_transfer_and_fluency(
            baseline_error_rate_pct=telemetry["baseline_error_rate_pct"],
            post_training_error_rate_pct=telemetry["post_training_error_rate_pct"],
            baseline_fluency_days=telemetry["baseline_fluency_days"],
            post_training_fluency_days=telemetry["post_training_fluency_days"],
            sop_freshness_pct=sop_check["freshness_pct"],
        )

    final_status = "CONDITIONING_CURRICULUM_PROPOSAL_HUMAN_GATED" if plan["status"] == "CONDITIONING_PLAN_READY" else plan["status"]
    return {
        "workspace_id": workspace_id,
        "final_status": final_status,
        "governance_gate": gov,
        "sop_freshness_audit": sop_check,
        "conditioning_plan": plan,
        "transfer_telemetry": transfer_report,
        "human_gate": "HUMAN_LEAD_CURRICULUM_SIGN_OFF_REQUIRED",
        "srt1_reasoning_trace": {
            "thought_process": f"Cleared Sec 124 privacy & supportive tone, verified {len(sop_check['valid_sop_ids'])} fresh SOP(s) ({sop_check['freshness_pct']}%), and built {plan.get('track_count', 0)} active-practice conditioning track(s).",
            "decision_rationale": "Grounded every drill in live BIO-07/BIO-15 SOPs, prioritized BIO-11 bus-factor cross-training, and enforced human sign-off before rollout.",
            "rejected_alternatives": ["Passive generic slide deck without SOP verification", "Public learner score leaderboard"],
            "continuity_anchors": [
                f"workspace:{workspace_id}",
                f"fresh_sops:{len(sop_check['valid_sop_ids'])}",
                f"tracks:{plan.get('track_count', 0)}",
                "agent:BIO-12_REFLEX",
            ],
        },
    }
