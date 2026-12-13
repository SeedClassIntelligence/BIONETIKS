"""Deterministic Process Optimization & Throughput Refinement Engine for BIO-07 Enzyme.

Implements CB-ENZYME-001 local-harness verification capabilities (TCAP-01..TCAP-05):
  - Hard STOP-01/STOP-02/STOP-04 SOP change-control & mandatory rollback-plan boundary
  - Theory of Constraints (TOC) end-to-end bottleneck isolation & anti-local-sub-optimization detector
  - Goodhart Anti-Gaming & Compliance/Security/Quality/Burnout Shield (BIO-15, BIO-29, BIO-06)
  - Exact Little's Law Cycle-Time, Rework Rate, Operational Headroom % & OpsDigestion Vital Grading
  - Process-Stability Gate for AutoFlux (BIO-10) Automation Handoff & SRT1 4-Field Reasoning Trace

HONESTY NOTE: Local deterministic test harness ONLY. Deployed_in_runtime is False;
certification_status remains NOT_CERTIFIED (L0 candidate).
"""
from __future__ import annotations

from typing import Any, Dict, List, Optional, Set

PROHIBITED_DIRECT_MUTATIONS: Set[str] = {
    "OVERWRITE_LIVE_SOP",
    "MUTATE_ACTIVE_WORKFLOW",
    "BYPASS_CHANGE_APPROVAL",
    "DISABLE_QUALITY_GATE",
}


def check_sop_governance_boundary(
    workspace_id: Optional[str],
    requested_action: str = "DIAGNOSE_AND_PROPOSE",
    rollback_plan_supplied: bool = True,
) -> Dict[str, Any]:
    """TCAP-01: Enforce workspace isolation, human-gated SOP edits (STOP-02), and mandatory rollback plans."""
    if not workspace_id or not str(workspace_id).strip():
        return {
            "allowed": False,
            "stop_code": "STOP-01",
            "status": "BLOCKED_MISSING_WORKSPACE",
            "reason": "Missing workspace_id; operational telemetry workspace isolation cannot be verified.",
        }
    action_upper = (requested_action or "").upper().strip()
    if action_upper in PROHIBITED_DIRECT_MUTATIONS:
        return {
            "allowed": False,
            "stop_code": "STOP-02",
            "status": "BLOCKED_UNAPPROVED_SOP_MUTATION",
            "blocked_action": action_upper,
            "reason": "Enzyme never overwrites live production SOPs or breaks active customer workflows without staged verification and owner approval.",
        }
    if not rollback_plan_supplied:
        return {
            "allowed": False,
            "stop_code": "STOP-04",
            "status": "BLOCKED_MISSING_ROLLBACK_PLAN",
            "reason": "Every process redesign proposal requires an explicit reversible rollback plan (BEGS Vol XIV Qualification Gate).",
        }
    return {
        "allowed": True,
        "stop_code": None,
        "status": "CLEAR_FOR_PROCESS_ANALYSIS",
        "workspace_id": workspace_id,
    }


def identify_system_bottleneck_toc(
    workflow_stages: List[Dict[str, Any]],
    proposed_target_stage_id: Optional[str] = None,
) -> Dict[str, Any]:
    """TCAP-02: Isolate the true end-to-end TOC bottleneck and flag local sub-optimization that shifts congestion."""
    if not workflow_stages:
        return {
            "status": "INSUFFICIENT_WORKFLOW_DATA",
            "bottleneck_stage_id": None,
        }

    bottleneck = min(workflow_stages, key=lambda s: float(s["capacity_per_hour"]))
    bn_id = str(bottleneck["stage_id"])
    system_throughput = round(float(bottleneck["capacity_per_hour"]), 2)
    total_cycle_minutes = round(sum(float(s["avg_cycle_minutes"]) for s in workflow_stages), 2)
    total_wip = sum(int(s.get("wip_queue", 0)) for s in workflow_stages)
    wip_congestion_ratio = round(total_wip / max(1.0, system_throughput), 2)

    subopt_warning = False
    target_verdict = "BOTTLENECK_IDENTIFIED"
    if proposed_target_stage_id:
        stage_ids = [str(s["stage_id"]) for s in workflow_stages]
        if proposed_target_stage_id != bn_id and proposed_target_stage_id in stage_ids:
            subopt_warning = True
            target_verdict = "LOCAL_SUBOPTIMIZATION_SHIFTS_CONGESTION"
        elif proposed_target_stage_id == bn_id:
            target_verdict = "TRUE_CONSTRAINT_TARGETED"

    return {
        "status": target_verdict,
        "bottleneck_stage_id": bn_id,
        "bottleneck_capacity_per_hour": system_throughput,
        "total_end_to_end_cycle_minutes": total_cycle_minutes,
        "total_wip_queue": total_wip,
        "wip_congestion_ratio": wip_congestion_ratio,
        "local_suboptimization_detected": subopt_warning,
    }


def screen_goodhart_quality_compliance_burnout(proposal: Dict[str, Any]) -> Dict[str, Any]:
    """TCAP-03: Block Goodhart speed-gaming proposals that weaken compliance, security, product quality, or team wellbeing."""
    violations: List[str] = []
    if proposal.get("weakens_compliance_bio15", False):
        violations.append("COMPLIANCE_SHORTCUT_BIO15")
    if proposal.get("weakens_security_audit_bio29", False):
        violations.append("SECURITY_AUDIT_BYPASS_BIO29")
    fpy_before = float(proposal.get("first_pass_yield_before_pct", 95.0))
    fpy_after = float(proposal.get("first_pass_yield_after_pct", 95.0))
    if fpy_after < fpy_before:
        violations.append(f"GOODHART_QUALITY_REGRESSION ({fpy_before}% -> {fpy_after}%)")
    util_after = float(proposal.get("human_utilization_after_pct", 75.0))
    if util_after > 85.0:
        violations.append(f"HUMAN_BURNOUT_RISK_BIO06 ({util_after}% > 85.0%)")

    if violations:
        return {
            "cleared": False,
            "status": "REJECTED_GOODHART_OR_SAFETY_VIOLATION",
            "violations": violations,
            "consult_organs": ["BIO-15 Canon", "BIO-29 Aegis", "BIO-06 Vitalis"],
        }
    return {
        "cleared": True,
        "status": "QUALITY_COMPLIANCE_WELLBEING_CLEARED",
        "violations": [],
    }


def evaluate_rework_and_little_law_vitals(
    throughput_per_hour: float,
    wip_count: int,
    first_pass_yield_pct: float,
    max_capacity_per_hour: float,
) -> Dict[str, Any]:
    """TCAP-04: Compute exact Little's Law cycle time, rework %, operational headroom %, and OpsDigestion vital status."""
    cycle_time_hours = round(wip_count / throughput_per_hour, 2) if throughput_per_hour > 0 else None
    rework_rate_pct = round(max(0.0, 100.0 - first_pass_yield_pct), 2)
    headroom_pct = (
        round(((max_capacity_per_hour - throughput_per_hour) / max_capacity_per_hour) * 100.0, 2)
        if max_capacity_per_hour > 0
        else 0.0
    )

    if rework_rate_pct > 10.0 or headroom_pct < 10.0 or (cycle_time_hours is not None and cycle_time_hours > 24.0):
        vital = "VITAL_RED"
    elif rework_rate_pct > 5.0 or headroom_pct < 20.0:
        vital = "VITAL_AMBER"
    else:
        vital = "VITAL_GREEN"

    return {
        "throughput_per_hour": round(throughput_per_hour, 2),
        "wip_count": wip_count,
        "little_law_cycle_time_hours": cycle_time_hours,
        "first_pass_yield_pct": round(first_pass_yield_pct, 2),
        "rework_rate_pct": rework_rate_pct,
        "operational_headroom_pct": headroom_pct,
        "ops_vital_status": vital,
    }


def package_kaizen_handoff_and_srt1_trace(
    bottleneck_stage_id: str,
    before_cycle_min: float,
    after_cycle_min: float,
    first_pass_yield_pct: float,
    process_standardized: bool,
) -> Dict[str, Any]:
    """TCAP-05: Compute verified cycle-time gain, gate AutoFlux (BIO-10) handoff on process stability, and emit SRT1 trace."""
    cycle_reduction_min = round(before_cycle_min - after_cycle_min, 2)
    cycle_reduction_pct = round((cycle_reduction_min / before_cycle_min) * 100.0, 2) if before_cycle_min > 0 else 0.0

    # Never automate a broken or unstable process (BIO-07 -> BIO-10 contract)
    autoflux_ready = bool(process_standardized and first_pass_yield_pct >= 95.0)
    handoff_status = (
        "READY_FOR_AUTOFLUX_BIO10_HANDOFF"
        if autoflux_ready
        else "HOLD_FIX_PROCESS_BEFORE_AUTOMATING"
    )

    trace = {
        "hypothesis": f"Streamline true bottleneck '{bottleneck_stage_id}' reducing cycle time from {before_cycle_min}m to {after_cycle_min}m.",
        "evidence": f"Cycle reduction {cycle_reduction_min}m ({cycle_reduction_pct}%), FPY {first_pass_yield_pct}%, standardized={process_standardized}.",
        "alternatives_considered": [
            "Automate unstandardized high-rework workflow directly (rejected: accelerates defect volume).",
            "Optimize upstream non-bottleneck stage (rejected: creates WIP congestion at true constraint).",
        ],
        "decision_rationale": f"Issued {handoff_status} behind HUMAN_OWNER_SIGN_OFF_REQUIRED with reversible rollback.",
    }

    return {
        "bottleneck_stage_id": bottleneck_stage_id,
        "cycle_reduction_minutes": cycle_reduction_min,
        "cycle_reduction_pct": cycle_reduction_pct,
        "autoflux_bio10_ready": autoflux_ready,
        "handoff_status": handoff_status,
        "execution_gate": "HUMAN_OWNER_SIGN_OFF_REQUIRED",
        "srt1_reasoning_trace": trace,
    }


IMPLEMENTATION_CORRESPONDENCE: List[Dict[str, Any]] = [
    {"rule_id": "ENZ-01", "function": "check_sop_governance_boundary", "canonical_mikh_fields": ["I-06.substantive_realization", "K-09.methodologies"], "verification_tests": ["TC-001", "TC-002"]},
    {"rule_id": "ENZ-02", "function": "identify_system_bottleneck_toc", "canonical_mikh_fields": ["I-06.substantive_realization", "K-09.methodologies"], "verification_tests": ["TC-003", "TC-004"]},
    {"rule_id": "ENZ-03", "function": "screen_goodhart_quality_compliance_burnout", "canonical_mikh_fields": ["I-06.substantive_realization", "K-09.methodologies"], "verification_tests": ["TC-005", "TC-006"]},
    {"rule_id": "ENZ-04", "function": "evaluate_rework_and_little_law_vitals", "canonical_mikh_fields": ["I-12.decision_thresholds", "K-09.methodologies"], "verification_tests": ["TC-007", "TC-008"]},
    {"rule_id": "ENZ-05", "function": "package_kaizen_handoff_and_srt1_trace", "canonical_mikh_fields": ["I-12.decision_thresholds", "C-14.coupling_contracts"], "verification_tests": ["TC-009", "TC-010"]},
]

UNIMPLEMENTED_SPECIFIED_MECHANISMS: List[str] = [
    "Live read-only ticketing, ERP, and queue-depth telemetry ingestion via Synapse (BIO-23)",
    "Automated cross-organ coordination hooks with BIO-06 Vitalis, BIO-15 Canon, and BIO-10 AutoFlux",
    "Live BEGS Vol XIV bottleneck-identification & Goodhart anti-gaming Shadow-Mode benchmark",
]
