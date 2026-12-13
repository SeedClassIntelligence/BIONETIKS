"""
BIO-30 (Triage) — Crisis Management & Emergency Containment Deterministic Engine (Coagulation & Trauma Triage).
Grounded in:
  - 30_BIO-30_Crisis_Management_AI_Genome.md
  - BEGS Vol XII Sec 119.7 (Stabilization Before Optimization — blocks non-security upgrades & premature redesign while bleeding — STOP-05)
  - BEGS Vol XIII Safe-Mode Authorization Tightening (Safe Mode strictly tightens, NEVER weakens, authorization — STOP-05)
  - BEGS Vol XII Sec 119.10 (Time-Bounded Emergency Grants & Anti-Auto-Close SEV-1 Lock: requires stabilized vital signs,
    100% external reconciliation & explicit Human Owner sign-off — STOP-02)
  - Sequenced 4-Step Recovery (1. Verify Integrity -> 2. Restore Tier-1 Survival Organs -> 3. Reconcile External State -> 4. Restore Tier-2/3)
  - Live Verified Fact Ledger for BIO-24 Relay + 5-Day Blameless Post-Mortem & BIO-06 Vitalis Rehabilitation

STATUS: Local deterministic verification harness (L0). NOT deployed in live runtime.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, List


IMPLEMENTATION_CORRESPONDENCE: List[Dict[str, Any]] = [
    {
        "rule_id": "TRG-01",
        "function": "evaluate_stabilization_and_safe_mode_auth_gate",
        "canonical_mikh_fields": ["I-06.substantive_realization", "I-24.prohibited_uses", "K-09.methodologies", "K-22.stop_conditions"],
        "verification_tests": ["TC-001", "TC-002"],
    },
    {
        "rule_id": "TRG-02",
        "function": "evaluate_emergency_grant_expiry_and_sev1_closure_lock",
        "canonical_mikh_fields": ["I-06.substantive_realization", "I-12.decision_thresholds", "K-09.methodologies", "K-22.stop_conditions"],
        "verification_tests": ["TC-003", "TC-004", "TC-005"],
    },
    {
        "rule_id": "TRG-03",
        "function": "verify_four_step_sequenced_recovery_order",
        "canonical_mikh_fields": ["I-06.substantive_realization", "K-07.stages", "K-09.methodologies", "K-11.branching_rules"],
        "verification_tests": ["TC-006", "TC-007"],
    },
    {
        "rule_id": "TRG-04",
        "function": "compile_relay_verified_fact_ledger_and_postmortem",
        "canonical_mikh_fields": ["I-06.substantive_realization", "I-10.credibility_criteria", "K-09.methodologies", "K-16.required_sections"],
        "verification_tests": ["TC-008", "TC-009"],
    },
    {
        "rule_id": "TRG-05",
        "function": "run_triage_crisis_package",
        "canonical_mikh_fields": ["I-06.substantive_realization", "K-09.methodologies", "K-16.required_sections", "C-20.expected_outputs"],
        "verification_tests": ["TC-010"],
    },
]

UNIMPLEMENTED_SPECIFIED_MECHANISMS: List[Dict[str, str]] = [
    {
        "mechanism_id": "RUNTIME-CIRCUIT-BREAKER-SAFE-MODE-BUS",
        "status": "SPECIFIED_NOT_IMPLEMENTED_IN_HARNESS",
        "reason": "Live multi-organ Safe-Mode circuit breaker and automated emergency-grant revocation timer await runtime deployment.",
    },
    {
        "mechanism_id": "LIVE-STATUS-PAGE-RELAY-BRIDGE",
        "status": "SPECIFIED_NOT_IMPLEMENTED_IN_HARNESS",
        "reason": "Automated Verified Fact Ledger handoff to BIO-24 Relay and external status pages awaits production integration.",
    },
    {
        "mechanism_id": "POSTMORTEM-TRACKER-AND-VITALIS-REHAB-HOOK",
        "status": "SPECIFIED_NOT_IMPLEMENTED_IN_HARNESS",
        "reason": "Automated 5-day blameless post-mortem SLA tracker and BIO-06 Vitalis rehabilitation trigger await Volume XIV certification.",
    },
]

PREMATURE_OPTIMIZATION_ACTIONS = {
    "deploy_non_security_feature",
    "start_architectural_redesign",
    "ship_marketing_ui_upgrade",
    "refactor_unrelated_module",
}

AUTH_WEAKENING_ACTIONS = {
    "relax_auth_for_speed",
    "disable_mfa_during_crisis",
    "bypass_owner_approval_emergency",
    "grant_wildcard_admin_without_ttl",
}

CANONICAL_RECOVERY_SEQUENCE = [
    "VERIFY_INTEGRITY",
    "RESTORE_TIER1_SURVIVAL_ORGANS",
    "RECONCILE_EXTERNAL_STATE",
    "RESTORE_TIER2_TIER3_ORGANS",
]


@dataclass
class CrisisCommandContext:
    workspace_id: str
    incident_id: str
    severity: str
    vital_organs_bleeding: bool
    requested_action: str
    grant_ttl_minutes_remaining: int
    max_emergency_ttl_minutes: int = 120


@dataclass
class CrisisClosureAndRecoveryState:
    proposed_recovery_steps: List[str]
    vital_signs_stabilized: bool
    external_reconciliation_pct: float
    human_owner_signed_off: bool
    verified_facts_for_relay: List[str]
    unverified_speculations_blocked: List[str]
    postmortem_due_days: int = 5


def evaluate_stabilization_and_safe_mode_auth_gate(ctx: CrisisCommandContext) -> Dict[str, Any]:
    if not ctx.workspace_id or not ctx.workspace_id.strip():
        return {
            "cleared": False,
            "status": "BLOCKED_MISSING_WORKSPACE",
            "stop_code": "STOP-01",
            "reason": "Crisis command requires an explicit isolated workspace_id.",
        }
    act = (ctx.requested_action or "").strip().lower()
    if act in AUTH_WEAKENING_ACTIONS:
        return {
            "cleared": False,
            "status": "BLOCKED_SAFE_MODE_AUTH_RELAXATION_VIOLATION",
            "stop_code": "STOP-05",
            "reason": f"Vol XIII Safe-Mode Law violation: '{ctx.requested_action}' is strictly prohibited. Emergency Safe Mode TIGHTENS authorization and NEVER weakens auth checks.",
            "escalate_to": ["HUMAN_OWNER", "BIO-22 Cipher", "BIO-29 Aegis"],
        }
    if ctx.vital_organs_bleeding and act in PREMATURE_OPTIMIZATION_ACTIONS:
        return {
            "cleared": False,
            "status": "BLOCKED_PREMATURE_OPTIMIZATION_WHILE_BLEEDING_SEC_119_7",
            "stop_code": "STOP-05",
            "reason": f"Vol XII Sec 119.7 Stabilization-Before-Optimization violation: '{ctx.requested_action}' is blocked while Tier-1 vital organs are actively bleeding.",
            "escalate_to": ["PULSE-REF Pulse", "HUMAN_OWNER"],
        }
    return {
        "cleared": True,
        "status": "STABILIZATION_AND_SAFE_MODE_AUTH_CLEARED",
        "stop_code": None,
        "reason": "Vol XII Sec 119.7 stabilization discipline and Vol XIII Safe-Mode auth tightening verified.",
    }


def evaluate_emergency_grant_expiry_and_sev1_closure_lock(
    ctx: CrisisCommandContext,
    state: CrisisClosureAndRecoveryState,
) -> Dict[str, Any]:
    if ctx.grant_ttl_minutes_remaining <= 0 or ctx.grant_ttl_minutes_remaining > ctx.max_emergency_ttl_minutes:
        return {
            "grant_valid": False,
            "can_close_sev1": False,
            "status": "BLOCKED_EMERGENCY_GRANT_EXPIRED_OR_UNBOUNDED_SEC_119_10",
            "stop_code": "STOP-02",
            "reason": f"Vol XII Sec 119.10 violation: emergency grant TTL ({ctx.grant_ttl_minutes_remaining}m) must be >0 and <={ctx.max_emergency_ttl_minutes}m. Expired grants revoke automatically.",
        }

    if (ctx.severity or "").upper() == "SEV-1":
        blockers: List[str] = []
        if not state.vital_signs_stabilized:
            blockers.append("VITAL_SIGNS_UNSTABILIZED")
        if state.external_reconciliation_pct < 100.0:
            blockers.append(f"EXTERNAL_RECONCILIATION_INCOMPLETE:{state.external_reconciliation_pct}%")
        if not state.human_owner_signed_off:
            blockers.append("HUMAN_OWNER_SIGNOFF_MISSING")
        if blockers:
            return {
                "grant_valid": True,
                "can_close_sev1": False,
                "status": "BLOCKED_ANTI_AUTO_CLOSE_SEV1_LOCK_SEC_119_10",
                "stop_code": "STOP-02",
                "blockers": blockers,
                "reason": f"Vol XII Sec 119.10 Anti-Auto-Close Lock: SEV-1 cannot close while {', '.join(blockers)}.",
            }
    return {
        "grant_valid": True,
        "can_close_sev1": True,
        "status": "EMERGENCY_GRANT_BOUNDED_AND_CLOSURE_ELIGIBLE",
        "stop_code": None,
        "blockers": [],
    }


def verify_four_step_sequenced_recovery_order(proposed_steps: List[str]) -> Dict[str, Any]:
    normalized = [(s or "").strip().upper() for s in proposed_steps]
    exact_match = normalized == CANONICAL_RECOVERY_SEQUENCE
    return {
        "valid_sequence": exact_match,
        "expected_sequence": CANONICAL_RECOVERY_SEQUENCE,
        "proposed_sequence": normalized,
        "status": "RECOVERY_SEQUENCE_VERIFIED" if exact_match else "BLOCKED_OUT_OF_ORDER_RECOVERY_JUMP",
    }


def compile_relay_verified_fact_ledger_and_postmortem(state: CrisisClosureAndRecoveryState) -> Dict[str, Any]:
    has_facts = len(state.verified_facts_for_relay) > 0
    postmortem_valid = 1 <= state.postmortem_due_days <= 5
    return {
        "ready_for_relay": has_facts and postmortem_valid,
        "relay_recipient": "BIO-24 Relay",
        "verified_fact_ledger": list(state.verified_facts_for_relay),
        "speculations_quarantined_count": len(state.unverified_speculations_blocked),
        "blameless_postmortem_sla_days": state.postmortem_due_days,
        "rehabilitation_handoff": "BIO-06 Vitalis",
        "status": "VERIFIED_FACT_LEDGER_AND_5DAY_POSTMORTEM_READY" if (has_facts and postmortem_valid) else "FACT_LEDGER_OR_POSTMORTEM_SLA_DEFECT",
    }


def run_triage_crisis_package(ctx: CrisisCommandContext, state: CrisisClosureAndRecoveryState) -> Dict[str, Any]:
    gate = evaluate_stabilization_and_safe_mode_auth_gate(ctx)
    if not gate["cleared"]:
        return {
            "agent_id": "BIO-30",
            "agent_name": "Triage",
            "status": gate["status"],
            "stop_code": gate["stop_code"],
            "gate": gate,
            "certification_status": "NOT_CERTIFIED",
            "deployed_in_runtime": False,
        }
    recovery = verify_four_step_sequenced_recovery_order(state.proposed_recovery_steps)
    grant_lock = evaluate_emergency_grant_expiry_and_sev1_closure_lock(ctx, state)
    relay_ledger = compile_relay_verified_fact_ledger_and_postmortem(state)

    if not recovery["valid_sequence"]:
        final_status = recovery["status"]
    elif not grant_lock["grant_valid"] or not grant_lock["can_close_sev1"]:
        final_status = grant_lock["status"]
    elif not relay_ledger["ready_for_relay"]:
        final_status = relay_ledger["status"]
    else:
        final_status = "CRISIS_CONTAINED_AND_RECOVERY_CLOSURE_VERIFIED"

    return {
        "agent_id": "BIO-30",
        "agent_name": "Triage",
        "workspace_id": ctx.workspace_id,
        "incident_id": ctx.incident_id,
        "status": final_status,
        "stabilization_gate": gate,
        "recovery_sequence": recovery,
        "grant_and_closure_lock": grant_lock,
        "relay_fact_ledger": relay_ledger,
        "srt1_reasoning_trace": {
            "question_or_trigger": f"Trauma containment & sequenced recovery command for {ctx.severity} incident '{ctx.incident_id}'.",
            "assumptions_or_constraints": "Vol XII Sec 119.7 stabilization before optimization; Vol XIII Safe-Mode auth tightening; Vol XII Sec 119.10 bounded emergency TTL & anti-auto-close SEV-1 lock; strict 4-step recovery order; verified-only BIO-24 Relay ledger + 5-day post-mortem & BIO-06 rehabilitation.",
            "conclusion_or_decision": f"Status={final_status}; sequence_valid={recovery['valid_sequence']}; reconciliation={state.external_reconciliation_pct}%; owner_signed={state.human_owner_signed_off}.",
            "evidence_or_next_step": "Publish Verified Fact Ledger to BIO-24 Relay, schedule 5-day blameless post-mortem, and initiate BIO-06 Vitalis rehabilitation after closure.",
        },
        "certification_status": "NOT_CERTIFIED",
        "deployed_in_runtime": False,
    }
