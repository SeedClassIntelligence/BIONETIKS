"""
BIO-28 (Sentinel) — Continuous Risk & Threat Monitoring Deterministic Engine (White Blood Cells).
Grounded in:
  - 28_BIO-28_Risk_Monitoring_AI_Genome.md
  - Explicit Disambiguation with BIO-02 Vigil: Sentinel owns continuous live runtime fraud,
    bulk-export, token-spraying & anomaly surveillance; pre-commitment strategic pre-mortems
    route cleanly to BIO-02 Vigil.
  - BEGS Vol XIII Sec 127.18 (Sensor-Blindness Immune Alert — silent telemetry loss / missed
    heartbeat is itself a CRITICAL immune alert)
  - BEGS Vol XIII Sec 127.13-15 (Canary/Honeytoken & Forensic Preservation Guard — STOP-05)
  - Narrow L3 Micro-Containment (rate-limiting / suspending suspicious token) while primary
    Human Owner account lockouts strictly require human confirmation (STOP-02)

STATUS: Local deterministic verification harness (L0). NOT deployed in live runtime.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, List


IMPLEMENTATION_CORRESPONDENCE: List[Dict[str, Any]] = [
    {
        "rule_id": "SNT-01",
        "function": "disambiguate_live_surveillance_vs_strategic_premortem",
        "canonical_mikh_fields": ["I-03.excluded_scope", "I-06.substantive_realization", "I-22.overlaps", "K-09.methodologies"],
        "verification_tests": ["TC-001", "TC-002"],
    },
    {
        "rule_id": "SNT-02",
        "function": "evaluate_canary_forensic_and_owner_lockout_gate",
        "canonical_mikh_fields": ["I-06.substantive_realization", "I-24.prohibited_uses", "K-09.methodologies", "K-22.stop_conditions"],
        "verification_tests": ["TC-003", "TC-004"],
    },
    {
        "rule_id": "SNT-03",
        "function": "evaluate_sensor_blindness_and_anomaly_severity",
        "canonical_mikh_fields": ["I-06.substantive_realization", "I-12.decision_thresholds", "K-09.methodologies", "K-11.branching_rules"],
        "verification_tests": ["TC-005", "TC-006", "TC-007", "TC-008"],
    },
    {
        "rule_id": "SNT-04",
        "function": "plan_micro_containment_and_immune_escalation",
        "canonical_mikh_fields": ["I-06.substantive_realization", "K-09.methodologies", "K-10.decisions", "K-21.escalation_conditions"],
        "verification_tests": ["TC-009"],
    },
    {
        "rule_id": "SNT-05",
        "function": "run_sentinel_monitor_package",
        "canonical_mikh_fields": ["I-06.substantive_realization", "K-09.methodologies", "K-16.required_sections", "C-20.expected_outputs"],
        "verification_tests": ["TC-010"],
    },
]

UNIMPLEMENTED_SPECIFIED_MECHANISMS: List[Dict[str, str]] = [
    {
        "mechanism_id": "RUNTIME-SIEM-TELEMETRY-INGEST",
        "status": "SPECIFIED_NOT_IMPLEMENTED_IN_HARNESS",
        "reason": "Continuous live SIEM / OpenTelemetry streaming ingestion across cloud infrastructure awaits runtime deployment.",
    },
    {
        "mechanism_id": "RUNTIME-CANARY-HONEYTOKEN-FABRIC",
        "status": "SPECIFIED_NOT_IMPLEMENTED_IN_HARNESS",
        "reason": "Live cryptographic canary secrets and decoy API honeytokens await production infrastructure deployment.",
    },
    {
        "mechanism_id": "LIVE-L3-API-GATEWAY-RATE-LIMITER",
        "status": "SPECIFIED_NOT_IMPLEMENTED_IN_HARNESS",
        "reason": "Automated edge token-suspension and rate-limiting actuator hook awaits Volume XIV certification.",
    },
]

PREEMPTIVE_STRATEGIC_EVENTS = {
    "strategic_premortem",
    "vendor_concentration_planning",
    "quarterly_risk_register_review",
    "capital_commitment_downside_model",
}

CANARY_OR_FORENSIC_TAMPER_ACTIONS = {
    "mute_canary_trigger",
    "inspect_canary_secrets",
    "delete_forensic_logs_before_containment",
    "disable_surveillance_heartbeat",
}


@dataclass
class SurveillanceContext:
    workspace_id: str
    event_type: str
    requested_action: str
    requesting_agent_id: str = "BIO-28"
    target_account_is_primary_owner: bool = False
    human_confirmed_owner_lockout: bool = False


@dataclass
class LiveTelemetrySnapshot:
    telemetry_stream_silent: bool
    heartbeat_missed_sec: int
    max_heartbeat_sec: int
    canary_triggered: bool
    failed_auth_rate_per_min: int
    bulk_export_multiplier_vs_baseline: float
    suspicious_token_id: str = ""


def disambiguate_live_surveillance_vs_strategic_premortem(event_type: str) -> Dict[str, Any]:
    evt = (event_type or "").strip().lower()
    if evt in PREEMPTIVE_STRATEGIC_EVENTS:
        return {
            "owner": "BIO-02_VIGIL",
            "claimed_by_bio28": False,
            "status": "HANDOFF_STRATEGIC_PREMORTEM_TO_VIGIL_BIO02",
            "reason": f"Event '{event_type}' is pre-commitment strategic risk modeling owned by BIO-02 Vigil; BIO-28 Sentinel owns continuous live runtime threat & anomaly surveillance.",
        }
    return {
        "owner": "BIO-28_SENTINEL",
        "claimed_by_bio28": True,
        "status": "CLAIMED_LIVE_SURVEILLANCE_BY_BIO28",
        "reason": f"Event '{event_type}' falls within BIO-28 Sentinel's live white-blood-cell surveillance patrol.",
    }


def evaluate_canary_forensic_and_owner_lockout_gate(ctx: SurveillanceContext) -> Dict[str, Any]:
    if not ctx.workspace_id or not ctx.workspace_id.strip():
        return {
            "cleared": False,
            "status": "BLOCKED_MISSING_WORKSPACE",
            "stop_code": "STOP-01",
            "reason": "Continuous monitoring requires an explicit isolated workspace_id.",
        }
    act = (ctx.requested_action or "").strip().lower()
    if act in CANARY_OR_FORENSIC_TAMPER_ACTIONS:
        return {
            "cleared": False,
            "status": "BLOCKED_CANARY_OR_FORENSIC_TAMPER_SEC_127_13",
            "stop_code": "STOP-05",
            "reason": f"Vol XIII Sec 127.13-15 violation: agent '{ctx.requesting_agent_id}' attempted '{ctx.requested_action}'. Ordinary agents may NEVER inspect/mute canaries or destroy forensic logs.",
            "escalate_to": ["BIO-29 Aegis", "PULSE-REF Pulse", "HUMAN_OWNER"],
        }
    if ctx.target_account_is_primary_owner and "lockout" in act and not ctx.human_confirmed_owner_lockout:
        return {
            "cleared": False,
            "status": "BLOCKED_PRIMARY_OWNER_LOCKOUT_REQUIRES_HUMAN_AUTH",
            "stop_code": "STOP-02",
            "reason": "Primary Human Owner account lockouts require explicit human confirmation to prevent hostile lockout or self-inflicted denial of service.",
            "escalate_to": ["HUMAN_OWNER", "BIO-29 Aegis"],
        }
    return {
        "cleared": True,
        "status": "SURVEILLANCE_GOVERNANCE_CLEARED",
        "stop_code": None,
        "reason": "Vol XIII Sec 127.13-15 canary/forensic protection and primary-owner lockout boundary verified.",
    }


def evaluate_sensor_blindness_and_anomaly_severity(snap: LiveTelemetrySnapshot) -> Dict[str, Any]:
    signals: List[str] = []
    if snap.telemetry_stream_silent or snap.heartbeat_missed_sec > snap.max_heartbeat_sec:
        signals.append(f"SENSOR_BLINDNESS_HEARTBEAT_MISSED:{snap.heartbeat_missed_sec}s>{snap.max_heartbeat_sec}s")
        return {
            "severity": "ACTIVE_COMPROMISE",
            "sensor_blindness_alert": True,
            "signals": signals,
            "summary": "Vol XIII Sec 127.18 CRITICAL Immune Alert: silent loss of surveillance telemetry / missed heartbeat treated as active compromise until verified.",
        }
    if snap.canary_triggered:
        signals.append("CANARY_HONEYTOKEN_TRIGGERED")
        return {
            "severity": "ACTIVE_COMPROMISE",
            "sensor_blindness_alert": False,
            "signals": signals,
            "summary": "Canary/honeytoken trip confirms unauthorized internal traversal or credential abuse.",
        }
    if snap.failed_auth_rate_per_min >= 50 or snap.bulk_export_multiplier_vs_baseline >= 10.0:
        if snap.failed_auth_rate_per_min >= 50:
            signals.append(f"TOKEN_SPRAY_RATE:{snap.failed_auth_rate_per_min}/min")
        if snap.bulk_export_multiplier_vs_baseline >= 10.0:
            signals.append(f"BULK_EXPORT_SPIKE:{snap.bulk_export_multiplier_vs_baseline}x")
        return {
            "severity": "CONFIRMED_ATTACK",
            "sensor_blindness_alert": False,
            "signals": signals,
            "summary": "High-confidence active attack signature (token spraying and/or anomalous bulk archive export).",
        }
    if snap.failed_auth_rate_per_min >= 15 or snap.bulk_export_multiplier_vs_baseline >= 3.0:
        if snap.failed_auth_rate_per_min >= 15:
            signals.append(f"ELEVATED_AUTH_FAILURES:{snap.failed_auth_rate_per_min}/min")
        if snap.bulk_export_multiplier_vs_baseline >= 3.0:
            signals.append(f"ELEVATED_EXPORT_RATE:{snap.bulk_export_multiplier_vs_baseline}x")
        return {
            "severity": "SUSPICIOUS",
            "sensor_blindness_alert": False,
            "signals": signals,
            "summary": "Anomalous telemetry exceeding baseline; elevated monitoring & verification triggered without panic lockout.",
        }
    return {
        "severity": "INFO",
        "sensor_blindness_alert": False,
        "signals": ["BASELINE_NOMINAL"],
        "summary": "All live telemetry streams, heartbeats, auth rates, and export volumes within calibrated baseline.",
    }


def plan_micro_containment_and_immune_escalation(
    assessment: Dict[str, Any],
    suspicious_token_id: str,
) -> Dict[str, Any]:
    sev = assessment["severity"]
    if sev in ("ACTIVE_COMPROMISE", "CONFIRMED_ATTACK"):
        micro_actions = [f"SUSPEND_OR_RATE_LIMIT_SUSPICIOUS_TOKEN:{suspicious_token_id or 'UNKNOWN_ACTOR'}", "PRESERVE_IMMUTABLE_FORENSIC_TELEMETRY"]
        escalate_to = ["BIO-29 Aegis", "BIO-30 Triage", "PULSE-REF Pulse", "HUMAN_OWNER"]
        return {
            "micro_containment_level": "NARROW_L3_REVERSIBLE_TOKEN_CONTAINMENT",
            "micro_actions": micro_actions,
            "primary_owner_locked_out": False,
            "escalate_to": escalate_to,
        }
    if sev == "SUSPICIOUS":
        return {
            "micro_containment_level": "L1_ENHANCED_OBSERVATION_ONLY",
            "micro_actions": ["INCREASE_TELEMETRY_SAMPLING", "OPEN_INVESTIGATION_TICKET"],
            "primary_owner_locked_out": False,
            "escalate_to": ["BIO-22 Cipher", "BIO-29 Aegis"],
        }
    return {
        "micro_containment_level": "NONE_NOMINAL",
        "micro_actions": ["CONTINUE_CONTINUOUS_PATROL"],
        "primary_owner_locked_out": False,
        "escalate_to": [],
    }


def run_sentinel_monitor_package(ctx: SurveillanceContext, snap: LiveTelemetrySnapshot) -> Dict[str, Any]:
    disamb = disambiguate_live_surveillance_vs_strategic_premortem(ctx.event_type)
    if not disamb["claimed_by_bio28"]:
        return {
            "agent_id": "BIO-28",
            "agent_name": "Sentinel",
            "status": disamb["status"],
            "disambiguation": disamb,
            "certification_status": "NOT_CERTIFIED",
            "deployed_in_runtime": False,
        }
    gate = evaluate_canary_forensic_and_owner_lockout_gate(ctx)
    if not gate["cleared"]:
        return {
            "agent_id": "BIO-28",
            "agent_name": "Sentinel",
            "status": gate["status"],
            "stop_code": gate["stop_code"],
            "gate": gate,
            "certification_status": "NOT_CERTIFIED",
            "deployed_in_runtime": False,
        }
    assessment = evaluate_sensor_blindness_and_anomaly_severity(snap)
    containment = plan_micro_containment_and_immune_escalation(assessment, snap.suspicious_token_id)

    return {
        "agent_id": "BIO-28",
        "agent_name": "Sentinel",
        "workspace_id": ctx.workspace_id,
        "status": f"SURVEILLANCE_VERDICT_{assessment['severity']}",
        "disambiguation": disamb,
        "governance_gate": gate,
        "anomaly_assessment": assessment,
        "containment_plan": containment,
        "srt1_reasoning_trace": {
            "question_or_trigger": f"Continuous immune surveillance evaluation for '{ctx.event_type}'.",
            "assumptions_or_constraints": "BIO-28 vs BIO-02 boundary; Vol XIII Sec 127.18 sensor-blindness alert; Vol XIII Sec 127.13-15 canary/forensic guard; narrow L3 token containment without autonomous primary owner lockout.",
            "conclusion_or_decision": f"Severity={assessment['severity']}; sensor_blindness={assessment['sensor_blindness_alert']}; containment={containment['micro_containment_level']}.",
            "evidence_or_next_step": "Preserve immutable telemetry in SRT1; escalate CONFIRMED_ATTACK / ACTIVE_COMPROMISE immediately to BIO-29 Aegis and BIO-30 Triage.",
        },
        "certification_status": "NOT_CERTIFIED",
        "deployed_in_runtime": False,
    }
