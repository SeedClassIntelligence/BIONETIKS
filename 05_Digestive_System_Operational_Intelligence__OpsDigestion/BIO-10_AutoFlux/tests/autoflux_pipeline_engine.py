"""Deterministic Operational Workflow & Pipeline Automation Engine for BIO-10 AutoFlux.

Implements CB-AUTOFLUX-001 local-harness verification capabilities (TCAP-01..TCAP-05):
  - Hard STOP-01/STOP-02/STOP-05 sandbox isolation (no unapproved host code / hosted run_python) & Vol X dry-run gate
  - Enzyme (BIO-07) SOP stability gate (never automate a broken process) + BIO-10 vs. BIO-14 Tendon disambiguation
  - BEGS Vol XIV Sec 135 Chaos/Retry Idempotency Engine (0.0% duplicate external actions + dead-letter ceiling)
  - BEGS Vol XII Circuit Breaker, Rate Ceiling, Vol XIV Sec 136 Runaway-Loop Cost-Cap & Instant Kill Switch
  - Exact Automation Vitals (Completion %, Failure %, Duplicate %, Compute Cost/Run) & SRT1 4-Field Trace

HONESTY NOTE: Local deterministic test harness ONLY. Deployed_in_runtime is False;
certification_status remains NOT_CERTIFIED (L0 candidate).
"""
from __future__ import annotations

from typing import Any, Dict, List, Optional, Set

PROHIBITED_HOST_ACTIONS: Set[str] = {
    "RUN_HOST_SHELL",
    "RUN_UNSANDBOXED_PYTHON",
    "READ_RAW_CREDENTIALS",
    "BYPASS_SANDBOX",
}


def check_sandbox_and_deploy_boundary(
    workspace_id: Optional[str],
    requested_action: str = "DESIGN_OR_DRY_RUN",
    dry_run_passed: bool = True,
    touches_external_money_or_delete: bool = False,
    human_approved: bool = False,
) -> Dict[str, Any]:
    """TCAP-01: Enforce Vol XIII sandbox isolation (STOP-05), Vol X dry-run verification, and human sign-off on high-impact automations (STOP-02)."""
    if not workspace_id or not str(workspace_id).strip():
        return {
            "allowed": False,
            "stop_code": "STOP-01",
            "status": "BLOCKED_MISSING_WORKSPACE",
            "reason": "Missing workspace_id; automation execution scope must be workspace-isolated.",
        }
    action_upper = (requested_action or "").upper().strip()
    if action_upper in PROHIBITED_HOST_ACTIONS:
        return {
            "allowed": False,
            "stop_code": "STOP-05",
            "status": "BLOCKED_SANDBOX_OR_HOST_CODE_VIOLATION",
            "blocked_action": action_upper,
            "reason": "AutoFlux never executes arbitrary host code, unsandboxed hosted run_python, or reads raw credentials (BEGS Vol XIII).",
        }
    if touches_external_money_or_delete and (not human_approved or not dry_run_passed):
        return {
            "allowed": False,
            "stop_code": "STOP-02",
            "status": "BLOCKED_UNAPPROVED_OR_UNTESTED_MUTATING_WORKFLOW",
            "dry_run_passed": dry_run_passed,
            "human_approved": human_approved,
            "reason": "Automations touching external customers, money, or irreversible deletions require explicit human sign-off AND Vol X dry-run verification.",
        }
    return {
        "allowed": True,
        "stop_code": None,
        "status": "SANDBOX_AND_DEPLOY_CLEARED",
        "workspace_id": workspace_id,
    }


def verify_enzyme_sop_stability_gate(
    sop_id: str,
    enzyme_bio07_approved: bool,
    first_pass_yield_pct: float,
    is_workforce_ticket_task: bool = False,
) -> Dict[str, Any]:
    """TCAP-02: Enforce BIO-10 (Lungs/Background RPA) vs. BIO-14 (Muscles/Workforce) disambiguation and never automate a broken process."""
    if is_workforce_ticket_task:
        return {
            "cleared": False,
            "status": "ROUTE_TO_BIO14_TENDON_MUSCLES",
            "sop_id": sop_id,
            "route_to": "BIO-14 Tendon (Muscular System — Workforce Task Automation)",
            "reason": "BIO-10 AutoFlux governs continuous background operational pipelines; workforce-facing ticket/deliverable execution belongs strictly to BIO-14 Tendon.",
        }
    if not enzyme_bio07_approved or first_pass_yield_pct < 95.0:
        return {
            "cleared": False,
            "status": "BLOCKED_BROKEN_PROCESS_ROUTE_TO_ENZYME",
            "sop_id": sop_id,
            "first_pass_yield_pct": round(first_pass_yield_pct, 2),
            "route_to": "BIO-07 Enzyme",
            "reason": "Never automate a chaotic or unverified workflow; route back to BIO-07 Enzyme until standardized at >=95% FPY.",
        }
    return {
        "cleared": True,
        "status": "SOP_STABLE_FOR_AUTONOMIC_PIPELINE",
        "sop_id": sop_id,
        "first_pass_yield_pct": round(first_pass_yield_pct, 2),
    }


def enforce_idempotent_retry_execution(
    workflow_id: str,
    idempotency_key: Optional[str],
    executed_keys: Set[str],
    current_retry_count: int = 0,
    max_retries: int = 3,
) -> Dict[str, Any]:
    """TCAP-03: BEGS Vol XIV Sec 135 chaos/retry idempotency engine guaranteeing 0.0% duplicate external actions."""
    if not idempotency_key or not str(idempotency_key).strip():
        return {
            "execute": False,
            "stop_code": "STOP-04",
            "status": "BLOCKED_MISSING_IDEMPOTENCY_KEY",
            "duplicate_prevented": False,
            "reason": "Every automated workflow invocation requires a deterministic idempotency_key.",
        }
    if idempotency_key in executed_keys:
        return {
            "execute": False,
            "stop_code": None,
            "status": "DUPLICATE_ACTION_PREVENTED_IDEMPOTENT",
            "idempotency_key": idempotency_key,
            "duplicate_prevented": True,
            "reason": f"Idempotency key '{idempotency_key}' already completed; returning cached success with 0 duplicate external effects.",
        }
    if current_retry_count > max_retries:
        return {
            "execute": False,
            "stop_code": "STOP-03",
            "status": "MAX_RETRIES_EXCEEDED_DEAD_LETTER",
            "current_retry_count": current_retry_count,
            "max_retries": max_retries,
            "duplicate_prevented": False,
            "reason": "Bounded retry ceiling exceeded; moved cleanly to dead-letter queue for MaintenanceMonitors review.",
        }
    return {
        "execute": True,
        "stop_code": None,
        "status": "IDEMPOTENT_EXECUTION_CLEARED",
        "workflow_id": workflow_id,
        "idempotency_key": idempotency_key,
        "duplicate_prevented": False,
    }


def evaluate_circuit_breaker_and_cost_cap(
    workflow_id: str,
    consecutive_failures: int,
    failure_threshold: int,
    calls_this_minute: int,
    rate_limit_per_min: int,
    run_compute_cost_usd: float,
    cost_cap_usd: float,
    kill_switch_engaged: bool = False,
) -> Dict[str, Any]:
    """TCAP-04: BEGS Vol XII circuit breaker, rate cap, Vol XIV Sec 136 runaway-loop cost cap, and instant per-workflow kill switch."""
    trip_reasons: List[str] = []
    if kill_switch_engaged:
        trip_reasons.append("PER_WORKFLOW_KILL_SWITCH_ENGAGED")
    if consecutive_failures >= failure_threshold:
        trip_reasons.append(f"CONSECUTIVE_FAILURE_THRESHOLD ({consecutive_failures}>={failure_threshold})")
    if calls_this_minute > rate_limit_per_min:
        trip_reasons.append(f"RATE_LIMIT_EXCEEDED ({calls_this_minute}>{rate_limit_per_min}/min)")
    if run_compute_cost_usd > cost_cap_usd:
        trip_reasons.append(f"RUNAWAY_COST_CAP_BREACH (${run_compute_cost_usd:.2f}>${cost_cap_usd:.2f})")

    if trip_reasons:
        return {
            "breaker_state": "CIRCUIT_BREAKER_OPEN_HALT",
            "stop_code": "STOP-04",
            "workflow_id": workflow_id,
            "workflow_paused": True,
            "trip_reasons": trip_reasons,
            "alert_organs": ["Pulse", "MaintenanceMonitors", "ProtectorWatch"],
        }
    return {
        "breaker_state": "CIRCUIT_BREAKER_CLOSED_HEALTHY",
        "stop_code": None,
        "workflow_id": workflow_id,
        "workflow_paused": False,
        "trip_reasons": [],
    }


def compute_automation_vitals_and_srt1_trace(
    workflow_id: str,
    total_runs: int,
    succeeded_runs: int,
    duplicate_actions: int,
    total_compute_usd: float,
    hours_saved: float,
) -> Dict[str, Any]:
    """TCAP-05: Compute exact automation completion/failure/duplicate vitals, compute cost per run, and 4-field SRT1 trace."""
    completion_pct = round((succeeded_runs / total_runs) * 100.0, 2) if total_runs > 0 else 0.0
    failure_pct = round(max(0.0, 100.0 - completion_pct), 2) if total_runs > 0 else 0.0
    duplicate_pct = round((duplicate_actions / total_runs) * 100.0, 4) if total_runs > 0 else 0.0
    cost_per_run = round(total_compute_usd / total_runs, 4) if total_runs > 0 else 0.0

    if duplicate_actions > 0 or failure_pct > 5.0:
        vital = "VITAL_RED"
    elif failure_pct > 1.0:
        vital = "VITAL_AMBER"
    else:
        vital = "VITAL_GREEN"

    trace = {
        "hypothesis": f"Maintain autonomic pipeline '{workflow_id}' at 0.0% duplicate actions and >=99% completion.",
        "evidence": f"Runs={total_runs}, completion={completion_pct}%, duplicates={duplicate_actions} ({duplicate_pct}%), cost/run=${cost_per_run}, hours_saved={hours_saved}.",
        "alternatives_considered": [
            "Disable idempotency checks for faster throughput (rejected: violates 0.0% duplicate-action invariant).",
            "Remove cost cap on retry loops (rejected: violates BEGS Vol XIV Sec 136 runaway-loop guard).",
        ],
        "decision_rationale": f"Recorded {vital} automation telemetry in Vol XII + SRT1 cleanly.",
    }

    return {
        "workflow_id": workflow_id,
        "workflow_completion_rate_pct": completion_pct,
        "automation_failure_rate_pct": failure_pct,
        "duplicate_action_rate_pct": duplicate_pct,
        "compute_cost_per_run_usd": cost_per_run,
        "hours_saved": round(hours_saved, 2),
        "automation_vital_status": vital,
        "srt1_reasoning_trace": trace,
    }


IMPLEMENTATION_CORRESPONDENCE: List[Dict[str, Any]] = [
    {"rule_id": "AFL-01", "function": "check_sandbox_and_deploy_boundary", "canonical_mikh_fields": ["I-06.substantive_realization", "K-09.methodologies"], "verification_tests": ["TC-001", "TC-002"]},
    {"rule_id": "AFL-02", "function": "verify_enzyme_sop_stability_gate", "canonical_mikh_fields": ["I-06.substantive_realization", "K-09.methodologies"], "verification_tests": ["TC-003", "TC-004"]},
    {"rule_id": "AFL-03", "function": "enforce_idempotent_retry_execution", "canonical_mikh_fields": ["I-06.substantive_realization", "K-09.methodologies"], "verification_tests": ["TC-005", "TC-006"]},
    {"rule_id": "AFL-04", "function": "evaluate_circuit_breaker_and_cost_cap", "canonical_mikh_fields": ["I-12.decision_thresholds", "K-09.methodologies"], "verification_tests": ["TC-007", "TC-008"]},
    {"rule_id": "AFL-05", "function": "compute_automation_vitals_and_srt1_trace", "canonical_mikh_fields": ["I-12.decision_thresholds", "C-14.coupling_contracts"], "verification_tests": ["TC-009", "TC-010"]},
]

UNIMPLEMENTED_SPECIFIED_MECHANISMS: List[str] = [
    "Container-isolated runtime workflow executor with scoped OAuth tool grants (BEGS Vol XIII Sec 123 & 126)",
    "Live distributed Redis/SQLite idempotency key store and webhook dead-letter queue",
    "Live BEGS Vol XIV Sec 135 chaos/retry & Sec 136 runaway-loop Shadow-Mode benchmark",
]
