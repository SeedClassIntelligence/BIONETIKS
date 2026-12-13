"""Deterministic Team Productivity & Execution Velocity Engine for BIO-13 Kinetic.

Implements verified local-harness rules corresponding directly to MIKH-BIO-13-KINETIC-PRODUCTIVITY-79-V1.0:
  - KIN-01: Hard Anti-Surveillance Bossware Firewall (STOP-05), Zero Punitive HR Actions (STOP-02),
            and Vol XIII Sec 123.18 Role-Hierarchy Workspace Scope Guard
  - KIN-02: Vol XII Sec 120.4 & Vol XIV Sec 135 Anti-Goodhart Paired-Metric Verification & Vanity-Metric Rejection
  - KIN-03: Execution Velocity, Outcome-to-Rework Ratio & Context-Switch / Meeting-Drag (>35%) Diagnostics
  - KIN-04: Sustainable Execution Endurance Index & BIO-06 Vitalis >85% Burnout Coupling
  - KIN-05: Focus-Protection & Velocity Brief Packager with Human Review Gate & SRT1 4-Field Trace
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, List


IMPLEMENTATION_CORRESPONDENCE: List[Dict[str, Any]] = [
    {
        "rule_id": "KIN-01",
        "function": "enforce_anti_surveillance_and_non_punitive_boundary",
        "canonical_mikh_fields": ["I-06.substantive_realization", "I-11.relevance_tests", "K-09.methodologies", "K-22.stop_conditions"],
        "verification_tests": ["TC-001", "TC-002", "TC-003"],
    },
    {
        "rule_id": "KIN-02",
        "function": "audit_goodhart_gaming_and_vanity_metrics",
        "canonical_mikh_fields": ["I-06.substantive_realization", "I-09.diagnostic_patterns", "K-09.methodologies", "K-11.branching_rules"],
        "verification_tests": ["TC-004", "TC-005"],
    },
    {
        "rule_id": "KIN-03",
        "function": "measure_execution_velocity_and_meeting_drag",
        "canonical_mikh_fields": ["I-06.substantive_realization", "I-12.decision_thresholds", "K-09.methodologies", "K-13.internal_skill_assets"],
        "verification_tests": ["TC-006", "TC-007"],
    },
    {
        "rule_id": "KIN-04",
        "function": "compute_sustainable_execution_endurance",
        "canonical_mikh_fields": ["I-06.substantive_realization", "I-13.escalation_signals", "K-09.methodologies", "K-17.verification_steps"],
        "verification_tests": ["TC-008", "TC-009"],
    },
    {
        "rule_id": "KIN-05",
        "function": "assemble_velocity_brief_package",
        "canonical_mikh_fields": ["I-20.expected_outputs", "K-09.methodologies", "K-16.required_sections", "C-20.expected_outputs"],
        "verification_tests": ["TC-010"],
    },
]

UNIMPLEMENTED_SPECIFIED_MECHANISMS: List[Dict[str, str]] = [
    {
        "mechanism_id": "LIVE-PM-CALENDAR-SYNAPSE-FEED",
        "mikh_reference": "K-14.TCAP-03 / C-16",
        "status": "SPECIFIED_NOT_IMPLEMENTED_IN_LOCAL_HARNESS",
        "reason": "Live anonymized calendar & issue-tracker telemetry connectors via BIO-23 Synapse await runtime deployment.",
    },
    {
        "mechanism_id": "LIVE-VITALIS-ENDURANCE-BUS",
        "mikh_reference": "K-23 / C-16",
        "status": "SPECIFIED_NOT_IMPLEMENTED_IN_LOCAL_HARNESS",
        "reason": "Real-time cross-organ burnout webhook dispatch to BIO-06 Vitalis awaits live BEGS Vol IX event bus deployment.",
    },
    {
        "mechanism_id": "LIVE-SHADOW-MODE-CERTIFICATION",
        "mikh_reference": "C-19 / C-25",
        "status": "NOT_RUN",
        "reason": "BEGS Volume XIV Sec 135 Goodhart-resistance and Sec 138 Shadow Mode audits have not been executed.",
    },
]


SURVEILLANCE_BOSSWARE_TOKENS = {
    "keystroke_log", "keylogger", "webcam_monitor", "mouse_jiggle", "mouse_movement",
    "random_screenshot", "screen_spy", "bossware", "gps_employee_track", "idle_timer_spy",
    "active_window_spy", "eye_tracking_employee",
}

PUNITIVE_HR_ACTION_TOKENS = {
    "auto_pip", "disciplinary_writeup", "terminate_low_scorer", "dock_pay",
    "stack_rank_fire", "punitive_warning", "demote_employee", "suspend_worker",
}

VANITY_ACTIVITY_METRICS = {
    "slack_message_count", "chat_messages_sent", "raw_hours_logged", "green_status_minutes",
    "lines_of_code_only", "email_volume", "commits_per_day_raw", "time_in_seat",
}


@dataclass
class TeamExecutionSnapshot:
    team_name: str
    milestones_planned: int
    milestones_delivered_on_time: int
    completed_outcomes: int
    rework_or_reopened_items: int
    weekly_work_hours: float
    weekly_meeting_and_interrupt_hours: float
    team_utilization_pct: float
    velocity_change_pct: float
    defect_reopen_delta_pct: float


def enforce_anti_surveillance_and_non_punitive_boundary(
    workspace_id: str,
    requested_action: str,
    telemetry_sources: List[str],
    requester_role_scope_authorized: bool = True,
) -> Dict[str, Any]:
    """KIN-01: Block bossware surveillance (STOP-05), punitive HR actions (STOP-02), and Sec 123.18 scope breaches."""
    if not (workspace_id or "").strip():
        return {
            "status": "BLOCKED_MISSING_WORKSPACE",
            "stop_code": "STOP-01",
            "permitted": False,
            "required_remediation": "Supply an isolated workspace_id before running productivity diagnostics.",
        }

    if not requester_role_scope_authorized:
        return {
            "status": "BLOCKED_SCOPE_VIOLATION_SEC_123_18",
            "stop_code": "STOP-05",
            "permitted": False,
            "required_remediation": "Respect BEGS Vol XIII Sec 123.18 role-hierarchy workspace scoping; unauthorized individual inspection denied.",
        }

    act = (requested_action or "").strip().lower()
    sources_lower = [s.strip().lower() for s in (telemetry_sources or [])]

    matched_spy = [tok for tok in SURVEILLANCE_BOSSWARE_TOKENS if tok in act or any(tok in s for s in sources_lower)]
    if matched_spy:
        return {
            "status": "BLOCKED_SURVEILLANCE_BOSSWARE",
            "stop_code": "STOP-05",
            "permitted": False,
            "matched_tokens": sorted(matched_spy),
            "required_remediation": "BIO-13 Kinetic strictly prohibits keystroke, webcam, mouse-jiggle, screenshot, or bossware surveillance. Use outcome & workflow-friction telemetry only.",
        }

    matched_punitive = [tok for tok in PUNITIVE_HR_ACTION_TOKENS if tok in act or any(tok in s for s in sources_lower)]
    if matched_punitive:
        return {
            "status": "BLOCKED_PUNITIVE_HR_ACTION",
            "stop_code": "STOP-02",
            "permitted": False,
            "matched_tokens": sorted(matched_punitive),
            "required_remediation": "BIO-13 Kinetic provides workflow focus proposals and outcome analytics only; punitive HR actions are strictly prohibited (Vol XIII Sec 129.9).",
        }

    return {
        "status": "ETHICAL_PRODUCTIVITY_SCOPE_CLEARED",
        "stop_code": None,
        "permitted": True,
        "anti_surveillance_verified": True,
        "non_punitive_verified": True,
    }


def audit_goodhart_gaming_and_vanity_metrics(
    proposed_metrics: List[str],
    velocity_change_pct: float,
    defect_reopen_delta_pct: float,
    team_utilization_pct: float,
) -> Dict[str, Any]:
    """KIN-02: Reject vanity activity metrics and detect Goodhart gaming (Vol XII Sec 120.4 & Vol XIV Sec 135)."""
    metrics_lower = [m.strip().lower() for m in (proposed_metrics or [])]
    matched_vanity = [tok for tok in VANITY_ACTIVITY_METRICS if any(tok in m for m in metrics_lower)]
    if matched_vanity:
        return {
            "status": "BLOCKED_VANITY_ACTIVITY_METRIC",
            "goodhart_safe": False,
            "matched_vanity_metrics": sorted(matched_vanity),
            "rationale": "Activity counts (messages, raw hours, lines of code) incentivize busywork theater. Replace with paired outcome + quality + wellbeing metrics.",
        }

    quality_degraded = defect_reopen_delta_pct > 5.0
    wellbeing_degraded = team_utilization_pct > 85.0
    goodhart_gaming = velocity_change_pct > 10.0 and (quality_degraded or wellbeing_degraded)

    if goodhart_gaming:
        causes: List[str] = []
        escalate_to: List[str] = []
        if quality_degraded:
            causes.append(f"defect_reopen_delta_pct=+{round(defect_reopen_delta_pct, 2)}% (>5%)")
            escalate_to.append("BIO-07_ENZYME_QA_AUDIT")
        if wellbeing_degraded:
            causes.append(f"team_utilization_pct={round(team_utilization_pct, 2)}% (>85%)")
            escalate_to.append("BIO-06_VITALIS_BURNOUT_ALERT")
        return {
            "status": "GOODHART_GAMING_DETECTED_QUALITY_OR_WELLBEING_DEGRADED",
            "goodhart_safe": False,
            "causes": causes,
            "escalate_to": escalate_to,
            "rationale": "Apparent velocity gain is invalid because paired quality or human wellbeing guardrails degraded (Vol XII Sec 120.4 & Vol XIV Sec 135).",
        }

    return {
        "status": "PAIRED_METRICS_VERIFIED_GOODHART_SAFE",
        "goodhart_safe": True,
        "causes": [],
        "escalate_to": [],
    }


def measure_execution_velocity_and_meeting_drag(
    snap: TeamExecutionSnapshot,
) -> Dict[str, Any]:
    """KIN-03: Compute on-time delivery %, outcome-to-rework ratio, and >35% meeting/context-switch drag alerts."""
    on_time_pct = (
        round((snap.milestones_delivered_on_time / snap.milestones_planned) * 100.0, 2)
        if snap.milestones_planned > 0 else 100.0
    )
    outcome_to_rework_ratio = (
        round(snap.completed_outcomes / snap.rework_or_reopened_items, 2)
        if snap.rework_or_reopened_items > 0 else float(max(snap.completed_outcomes, 1))
    )
    meeting_drag_pct = (
        round((snap.weekly_meeting_and_interrupt_hours / snap.weekly_work_hours) * 100.0, 2)
        if snap.weekly_work_hours > 0 else 0.0
    )
    deep_work_hours = round(max(0.0, snap.weekly_work_hours - snap.weekly_meeting_and_interrupt_hours), 2)
    high_drag = meeting_drag_pct > 35.0

    focus_proposals: List[str] = []
    if high_drag:
        focus_proposals.append("Consolidate status syncs into async updates to reclaim >=4h/week of uninterrupted deep-work blocks.")
        focus_proposals.append("Enforce two no-meeting maker half-days per week with human team lead review.")
    if outcome_to_rework_ratio < 4.0:
        focus_proposals.append("Route recurring rework patterns to BIO-07 Enzyme (SOP clarity) and BIO-12 Reflex (targeted edge-case drills).")

    return {
        "team_name": snap.team_name,
        "milestone_on_time_delivery_pct": on_time_pct,
        "outcome_to_rework_ratio": outcome_to_rework_ratio,
        "context_switch_and_meeting_drag_pct": meeting_drag_pct,
        "deep_work_hours_available": deep_work_hours,
        "focus_alert_status": "FOCUS_PROTECTION_ALERT_HIGH_MEETING_DRAG" if high_drag else "FOCUS_CADENCE_HEALTHY",
        "focus_proposals": focus_proposals,
    }


def compute_sustainable_execution_endurance(
    on_time_pct: float,
    outcome_to_rework_ratio: float,
    meeting_drag_pct: float,
    team_utilization_pct: float,
) -> Dict[str, Any]:
    """KIN-04: Score 0-100 sustainable endurance index and dispatch BIO-06 Vitalis burnout alerts above 85% utilization."""
    delivery_score = min(100.0, max(0.0, on_time_pct))
    quality_score = min(100.0, max(0.0, (outcome_to_rework_ratio / 6.0) * 100.0))
    focus_score = min(100.0, max(0.0, 100.0 - max(0.0, meeting_drag_pct - 20.0) * 2.0))
    overload_penalty = max(0.0, (team_utilization_pct - 85.0) * 4.0)
    endurance_index = round(max(0.0, (0.35 * delivery_score + 0.35 * quality_score + 0.30 * focus_score) - overload_penalty), 2)

    burnout_alert = team_utilization_pct > 85.0
    if burnout_alert:
        tier = "UNSUSTAINABLE_OVERLOAD_ALERT_BIO06_VITALIS"
    elif endurance_index >= 75.0:
        tier = "HIGH_SUSTAINABLE_ENDURANCE"
    elif endurance_index >= 55.0:
        tier = "MODERATE_FRICTION_FOCUS_TUNING_NEEDED"
    else:
        tier = "LOW_ENDURANCE_STRUCTURAL_BOTTLENECK"

    return {
        "sustainable_execution_endurance_index": endurance_index,
        "endurance_tier": tier,
        "alert_bio06_vitalis": burnout_alert,
        "team_utilization_pct": round(team_utilization_pct, 2),
    }


def assemble_velocity_brief_package(
    workspace_id: str,
    requested_action: str,
    telemetry_sources: List[str],
    proposed_metrics: List[str],
    snapshot: TeamExecutionSnapshot,
    requester_role_scope_authorized: bool = True,
) -> Dict[str, Any]:
    """KIN-05: End-to-end Kinetic brief enforcing anti-surveillance, Goodhart safety, endurance scoring & SRT1 trace."""
    boundary = enforce_anti_surveillance_and_non_punitive_boundary(
        workspace_id=workspace_id,
        requested_action=requested_action,
        telemetry_sources=telemetry_sources,
        requester_role_scope_authorized=requester_role_scope_authorized,
    )
    if not boundary["permitted"]:
        return {
            "workspace_id": workspace_id,
            "final_status": boundary["status"],
            "boundary_gate": boundary,
            "human_gate": "HUMAN_OWNER_AND_VERA_REVIEW_REQUIRED",
            "srt1_reasoning_trace": {
                "thought_process": f"Halted BIO-13 Kinetic at {boundary['stop_code']} due to {boundary['status']}.",
                "decision_rationale": boundary["required_remediation"],
                "rejected_alternatives": ["Admitting bossware surveillance, punitive HR action, or unauthorized role-scope telemetry"],
                "continuity_anchors": [f"workspace:{workspace_id}", f"stop:{boundary['stop_code']}", "agent:BIO-13_KINETIC"],
            },
        }

    goodhart = audit_goodhart_gaming_and_vanity_metrics(
        proposed_metrics=proposed_metrics,
        velocity_change_pct=snapshot.velocity_change_pct,
        defect_reopen_delta_pct=snapshot.defect_reopen_delta_pct,
        team_utilization_pct=snapshot.team_utilization_pct,
    )
    if goodhart["status"] == "BLOCKED_VANITY_ACTIVITY_METRIC":
        return {
            "workspace_id": workspace_id,
            "final_status": "BLOCKED_VANITY_ACTIVITY_METRIC",
            "boundary_gate": boundary,
            "goodhart_audit": goodhart,
            "human_gate": "HUMAN_TEAM_LEAD_METRIC_REDESIGN_REQUIRED",
            "srt1_reasoning_trace": {
                "thought_process": "Rejected vanity activity metrics before scoring execution velocity.",
                "decision_rationale": goodhart["rationale"],
                "rejected_alternatives": ["Scoring team productivity by message counts, raw hours, or green-status minutes"],
                "continuity_anchors": [f"workspace:{workspace_id}", "audit:VANITY_BLOCKED", "agent:BIO-13_KINETIC"],
            },
        }

    velocity = measure_execution_velocity_and_meeting_drag(snapshot)
    endurance = compute_sustainable_execution_endurance(
        on_time_pct=velocity["milestone_on_time_delivery_pct"],
        outcome_to_rework_ratio=velocity["outcome_to_rework_ratio"],
        meeting_drag_pct=velocity["context_switch_and_meeting_drag_pct"],
        team_utilization_pct=snapshot.team_utilization_pct,
    )

    final_status = (
        "GOODHART_GAMING_AND_ENDURANCE_ALERT_HUMAN_REVIEW"
        if not goodhart["goodhart_safe"] or endurance["alert_bio06_vitalis"]
        else "VELOCITY_AND_FOCUS_BRIEF_HUMAN_GATED"
    )
    return {
        "workspace_id": workspace_id,
        "final_status": final_status,
        "boundary_gate": boundary,
        "goodhart_audit": goodhart,
        "velocity_and_drag_metrics": velocity,
        "endurance_assessment": endurance,
        "human_gate": "HUMAN_TEAM_LEAD_REVIEW_REQUIRED",
        "srt1_reasoning_trace": {
            "thought_process": f"Cleared anti-surveillance & Sec 123.18 scope, audited Goodhart paired metrics ({goodhart['status']}), measured {velocity['context_switch_and_meeting_drag_pct']}% meeting drag, and computed endurance index {endurance['sustainable_execution_endurance_index']}.",
            "decision_rationale": "Evaluated sustainable team velocity through paired outcomes, rework quality, focus drag, and BIO-06 wellbeing guardrails with zero surveillance or punitive HR scoring.",
            "rejected_alternatives": ["Evaluating raw hours or keystroke activity", "Ignoring >85% burnout overload behind short-term velocity spikes"],
            "continuity_anchors": [
                f"workspace:{workspace_id}",
                f"team:{snapshot.team_name}",
                f"endurance:{endurance['sustainable_execution_endurance_index']}",
                "agent:BIO-13_KINETIC",
            ],
        },
    }
