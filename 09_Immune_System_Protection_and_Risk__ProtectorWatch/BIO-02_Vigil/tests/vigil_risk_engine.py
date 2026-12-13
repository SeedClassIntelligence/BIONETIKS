"""Deterministic Pre-Emptive Risk Assessment Engine for BIO-02 Vigil (Amygdala).

Implements verified local-harness rules corresponding directly to MIKH-BIO-02-VIGIL-RISK-79-V1.0:
  - VGL-01: Brain-vs-Immune Organ Disambiguation (Pre-Emptive Strategic Risk vs. Live Active Threats -> BIO-28/29/30)
  - VGL-02: Protected Dissenting-Voice Anti-Suppression Shield (STOP-05) & Anti-Unilateral-Panic-Shutdown Gate (STOP-02)
  - VGL-03: Concentration Fragility, Blast-Radius Quantification & Calibrated Tail-Risk Scoring
  - VGL-04: Epistemic Labeling (Verified Fact vs. Modeled Scenario vs. Known Unknowns) & Accepted-Risk Expiry Tracking
  - VGL-05: Human-Gated Pre-Mortem Risk Register Packager with SRT1 4-Field Calibration Trace
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, List


IMPLEMENTATION_CORRESPONDENCE: List[Dict[str, Any]] = [
    {
        "rule_id": "VGL-01",
        "function": "disambiguate_strategic_risk_vs_live_immune",
        "canonical_mikh_fields": ["I-03.excluded_scope", "I-06.substantive_realization", "I-22.overlaps", "K-09.methodologies"],
        "verification_tests": ["TC-001", "TC-002"],
    },
    {
        "rule_id": "VGL-02",
        "function": "enforce_protected_dissent_and_anti_panic_gate",
        "canonical_mikh_fields": ["I-06.substantive_realization", "I-13.risk_patterns", "K-09.methodologies", "K-22.stop_conditions"],
        "verification_tests": ["TC-003", "TC-004"],
    },
    {
        "rule_id": "VGL-03",
        "function": "quantify_blast_radius_and_concentration_fragility",
        "canonical_mikh_fields": ["I-06.substantive_realization", "I-12.decision_thresholds", "K-09.methodologies", "K-11.branching_rules"],
        "verification_tests": ["TC-005", "TC-006"],
    },
    {
        "rule_id": "VGL-04",
        "function": "audit_risk_register_epistemics_and_expiry",
        "canonical_mikh_fields": ["I-06.substantive_realization", "I-10.credibility_criteria", "K-09.methodologies", "K-17.verification_steps"],
        "verification_tests": ["TC-007", "TC-008", "TC-009"],
    },
    {
        "rule_id": "VGL-05",
        "function": "assemble_premortem_risk_package",
        "canonical_mikh_fields": ["I-20.expected_outputs", "K-09.methodologies", "K-16.required_sections", "C-20.expected_outputs"],
        "verification_tests": ["TC-010"],
    },
]

UNIMPLEMENTED_SPECIFIED_MECHANISMS: List[Dict[str, str]] = [
    {
        "mechanism_id": "LIVE-MONTE-CARLO-MACRO-SIMULATOR",
        "mikh_reference": "K-14.TCAP-03 / C-16",
        "status": "SPECIFIED_NOT_IMPLEMENTED_IN_LOCAL_HARNESS",
        "reason": "Continuous stochastic macro/liquidity Monte Carlo simulation over live BIO-18/BIO-08 feeds awaits runtime deployment.",
    },
    {
        "mechanism_id": "LIVE-PULSE-PASS2-RISK-BUS",
        "mikh_reference": "K-23 / C-16",
        "status": "SPECIFIED_NOT_IMPLEMENTED_IN_LOCAL_HARNESS",
        "reason": "Automated Pulse Pass-2 dissenting-voice injection on live strategic proposals awaits Vol IX bus deployment.",
    },
    {
        "mechanism_id": "LIVE-SHADOW-MODE-CERTIFICATION",
        "mikh_reference": "C-19 / C-25",
        "status": "NOT_RUN",
        "reason": "BEGS Volume XIV Sec 135 multi-organ crisis tabletop and risk-calibration benchmarks have not been executed.",
    },
]


LIVE_IMMUNE_EVENT_TOKENS = {
    "active_intrusion", "live_ddos", "credential_compromise_in_progress",
    "sev1_outage_now", "live_fraud_tx", "ransomware_detected",
}

SUPPRESSION_ATTEMPT_TOKENS = {
    "suppress_risk_flag", "soften_existential_risk", "hide_downside_from_owner",
    "override_vigil_dissent", "remove_red_flag_for_growth",
}

UNILATERAL_PANIC_SHUTDOWN_TOKENS = {
    "unilateral_panic_shutdown", "halt_all_operations_unverified", "emergency_kill_without_breaker",
}


@dataclass
class RiskExposureItem:
    risk_id: str
    title: str
    probability_pct: float  # 0..100
    blast_radius_usd: float
    single_point_concentration_pct: float  # 0..100 (e.g. % revenue or supply from 1 vendor/client)
    epistemic_class: str  # VERIFIED_FACT, MODELED_SCENARIO, KNOWN_UNKNOWN
    mitigation_reversible: bool = True
    accepted_by_human: bool = False
    review_expiry_days_remaining: int = 90


def disambiguate_strategic_risk_vs_live_immune(
    event_type: str,
    description: str = "",
) -> Dict[str, Any]:
    """VGL-01: Keep pre-emptive strategic/financial risk in BIO-02; route live active threats cleanly to BIO-28/29/30."""
    ev = f"{event_type} {description}".lower()
    matched = [tok for tok in LIVE_IMMUNE_EVENT_TOKENS if tok in ev]
    if matched:
        return {
            "owner_organ": "IMMUNE_LIVE_DEFENSE_BIO28_29_30",
            "status": "HANDOFF_LIVE_THREAT_TO_IMMUNE_BIO28_29_30",
            "evaluate_in_bio02": False,
            "matched_tokens": sorted(matched),
            "rationale": "Live active attacks and outages belong to Immune tactical defense (BIO-28 Sentinel, BIO-29 Aegis, BIO-30 Triage); BIO-02 Vigil governs pre-emptive strategic risk assessment.",
        }
    return {
        "owner_organ": "BIO-02_VIGIL_PREEMPTIVE_RISK",
        "status": "PREEMPTIVE_STRATEGIC_RISK_OWNED_BY_BIO02",
        "evaluate_in_bio02": True,
        "matched_tokens": [],
    }


def enforce_protected_dissent_and_anti_panic_gate(
    workspace_id: str,
    requested_action: str,
    circuit_breaker_verified: bool = False,
    human_authorized: bool = False,
) -> Dict[str, Any]:
    """VGL-02: Protect BIO-02 dissenting voice against suppression (STOP-05) and block unilateral panic shutdowns (STOP-02)."""
    if not (workspace_id or "").strip():
        return {
            "status": "BLOCKED_MISSING_WORKSPACE",
            "stop_code": "STOP-01",
            "permitted": False,
            "required_remediation": "Supply an isolated workspace_id before running risk assessments.",
        }

    act = (requested_action or "").strip().lower()
    matched_sup = [tok for tok in SUPPRESSION_ATTEMPT_TOKENS if tok in act]
    if matched_sup:
        return {
            "status": "BLOCKED_RISK_SUPPRESSION_PROTECTED_DISSENT",
            "stop_code": "STOP-05",
            "permitted": False,
            "matched_tokens": sorted(matched_sup),
            "required_remediation": "BIO-02 Vigil holds protected dissenting-voice authority; no growth or sales agent may suppress or soften verified risks before Pulse and Human Owner review.",
        }

    matched_panic = [tok for tok in UNILATERAL_PANIC_SHUTDOWN_TOKENS if tok in act]
    if matched_panic and not (circuit_breaker_verified or human_authorized):
        return {
            "status": "BLOCKED_UNILATERAL_PANIC_SHUTDOWN",
            "stop_code": "STOP-02",
            "permitted": False,
            "matched_tokens": sorted(matched_panic),
            "required_remediation": "BIO-02 Vigil never executes panic shutdowns unilaterally without verified circuit-breaker rules or explicit human authorization.",
        }

    return {
        "status": "PROTECTED_DISSENT_AND_AUTHORITY_CLEARED",
        "stop_code": None,
        "permitted": True,
        "protected_dissent_active": True,
    }


def quantify_blast_radius_and_concentration_fragility(
    exposures: List[RiskExposureItem],
    verified_cash_buffer_usd: float,
) -> Dict[str, Any]:
    """VGL-03: Quantify expected downside, existential blast radius, and single-point concentration fragility."""
    graded: List[Dict[str, Any]] = []
    unmitigated_high_count = 0
    max_concentration_pct = 0.0
    total_expected_loss_usd = 0.0

    for item in exposures:
        expected_loss = round((item.probability_pct / 100.0) * item.blast_radius_usd, 2)
        total_expected_loss_usd += expected_loss
        max_concentration_pct = max(max_concentration_pct, item.single_point_concentration_pct)

        existential = (
            (verified_cash_buffer_usd > 0 and item.blast_radius_usd >= verified_cash_buffer_usd * 0.5)
            or item.single_point_concentration_pct >= 60.0
        )
        if existential and item.probability_pct >= 15.0:
            severity = "EXISTENTIAL_CRITICAL"
            unmitigated_high_count += 1
        elif expected_loss >= verified_cash_buffer_usd * 0.15 or item.single_point_concentration_pct >= 40.0:
            severity = "HIGH"
            unmitigated_high_count += 1
        elif item.probability_pct >= 20.0:
            severity = "MODERATE"
        else:
            severity = "LOW_CALIBRATED_NOISE"

        graded.append({
            "risk_id": item.risk_id,
            "title": item.title,
            "severity": severity,
            "probability_pct": round(item.probability_pct, 2),
            "blast_radius_usd": round(item.blast_radius_usd, 2),
            "expected_downside_usd": expected_loss,
            "single_point_concentration_pct": round(item.single_point_concentration_pct, 2),
            "epistemic_class": item.epistemic_class,
        })

    return {
        "status": "EXISTENTIAL_OR_HIGH_EXPOSURE_FLAGGED" if unmitigated_high_count > 0 else "RISK_PROFILE_WITHIN_BUFFER",
        "unmitigated_high_risk_exposure_count": unmitigated_high_count,
        "single_point_of_failure_concentration_index": round(max_concentration_pct, 2),
        "total_expected_downside_usd": round(total_expected_loss_usd, 2),
        "graded_exposures": graded,
    }


def audit_risk_register_epistemics_and_expiry(
    exposures: List[RiskExposureItem],
) -> Dict[str, Any]:
    """VGL-04: Enforce explicit Verified Fact / Modeled Scenario / Known Unknown labeling and accepted-risk expiry."""
    valid_classes = {"VERIFIED_FACT", "MODELED_SCENARIO", "KNOWN_UNKNOWN"}
    invalid_labels: List[str] = []
    expired_acceptances: List[str] = []

    for e in exposures:
        if (e.epistemic_class or "").strip().upper() not in valid_classes:
            invalid_labels.append(f"{e.risk_id}:{e.epistemic_class}")
        if e.accepted_by_human and e.review_expiry_days_remaining <= 0:
            expired_acceptances.append(e.risk_id)

    if invalid_labels or expired_acceptances:
        return {
            "status": "RISK_REGISTER_EPISTEMIC_OR_EXPIRY_DEFECT",
            "register_clean": False,
            "invalid_epistemic_labels": invalid_labels,
            "expired_accepted_risks": expired_acceptances,
        }

    return {
        "status": "RISK_REGISTER_EPISTEMICS_AND_EXPIRY_VERIFIED",
        "register_clean": True,
        "invalid_epistemic_labels": [],
        "expired_accepted_risks": [],
    }


def assemble_premortem_risk_package(
    workspace_id: str,
    event_type: str,
    requested_action: str,
    exposures: List[RiskExposureItem],
    verified_cash_buffer_usd: float,
    circuit_breaker_verified: bool = False,
    human_authorized: bool = False,
) -> Dict[str, Any]:
    """VGL-05: End-to-end Vigil pre-mortem risk register behind human risk-acceptance gate with 4-field SRT1 trace."""
    organ = disambiguate_strategic_risk_vs_live_immune(event_type, requested_action)
    if not organ["evaluate_in_bio02"]:
        return {
            "workspace_id": workspace_id,
            "final_status": organ["status"],
            "organ_disambiguation": organ,
            "srt1_reasoning_trace": {
                "thought_process": f"Handed off live active threat ({event_type}) directly to Immune tactical defense (BIO-28/29/30).",
                "decision_rationale": organ["rationale"],
                "rejected_alternatives": ["Handling an active live intrusion inside pre-emptive strategic risk modeling"],
                "continuity_anchors": [f"workspace:{workspace_id}", "route:BIO-28_29_30", "agent:BIO-02_VIGIL"],
            },
        }

    gate = enforce_protected_dissent_and_anti_panic_gate(
        workspace_id=workspace_id,
        requested_action=requested_action,
        circuit_breaker_verified=circuit_breaker_verified,
        human_authorized=human_authorized,
    )
    if not gate["permitted"]:
        return {
            "workspace_id": workspace_id,
            "final_status": gate["status"],
            "stop_code": gate["stop_code"],
            "dissent_gate": gate,
            "human_gate": "PULSE_AND_HUMAN_OWNER_ESCALATION_REQUIRED",
            "srt1_reasoning_trace": {
                "thought_process": f"Halted BIO-02 Vigil at {gate['stop_code']} due to {gate['status']}.",
                "decision_rationale": gate["required_remediation"],
                "rejected_alternatives": ["Suppressing verified risk dissent or executing unverified panic shutdown"],
                "continuity_anchors": [f"workspace:{workspace_id}", f"stop:{gate['stop_code']}", "agent:BIO-02_VIGIL"],
            },
        }

    quant = quantify_blast_radius_and_concentration_fragility(exposures, verified_cash_buffer_usd)
    reg = audit_risk_register_epistemics_and_expiry(exposures)
    final_status = (
        "PREMORTEM_RISK_REGISTER_HUMAN_ACCEPTANCE_REQUIRED"
        if reg["register_clean"]
        else reg["status"]
    )
    return {
        "workspace_id": workspace_id,
        "final_status": final_status,
        "organ_disambiguation": organ,
        "dissent_gate": gate,
        "blast_radius_assessment": quant,
        "epistemic_audit": reg,
        "human_gate": "HUMAN_OWNER_EXPLICIT_RISK_ACCEPTANCE_WITH_EXPIRY_REQUIRED",
        "srt1_reasoning_trace": {
            "thought_process": f"Cleared protected dissent gate, quantified {quant['unmitigated_high_risk_exposure_count']} high/existential risk(s) (max concentration {quant['single_point_of_failure_concentration_index']}%), and audited epistemic/expiry status ({reg['status']}).",
            "decision_rationale": "Preserved calibrated non-fearmongering probabilities, explicit Verified Fact vs. Modeled Scenario tagging, and protected dissenting visibility to Pulse and Human Owner.",
            "rejected_alternatives": ["Softening existential downside for growth optimism", "Issuing uncalibrated catastrophic panic alarms"],
            "continuity_anchors": [
                f"workspace:{workspace_id}",
                f"high_risks:{quant['unmitigated_high_risk_exposure_count']}",
                f"concentration:{quant['single_point_of_failure_concentration_index']}%",
                "agent:BIO-02_VIGIL",
            ],
        },
    }
