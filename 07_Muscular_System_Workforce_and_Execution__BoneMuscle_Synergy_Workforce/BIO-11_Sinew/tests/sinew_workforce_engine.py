"""Deterministic Workforce Planning & Capacity Modeling Engine for BIO-11 Sinew.

Implements CB-SINEW-001 local-harness verification capabilities (TCAP-01..TCAP-05):
  - Hard STOP-01/STOP-02/STOP-05 human-sovereign employment lock (Vol XIII Sec 129.9) & Anti-Bias Firewall (Vol XIV Sec 136)
  - Exact Function Capacity Headroom, Role Coverage Ratio & Critical Single-Person Bus-Factor Detection
  - Structured Hire-vs-Train (BIO-12)-vs-Automate (BIO-14) Rubric
  - Cross-Organ Payroll Runway Affordability Gate with VeinFlow (BIO-18)
  - Human-Sovereign Staffing Proposal & SRT1 4-Field Reasoning Trace

HONESTY NOTE: Local deterministic test harness ONLY. Deployed_in_runtime is False;
certification_status remains NOT_CERTIFIED (L0 candidate).
"""
from __future__ import annotations

from typing import Any, Dict, List, Optional, Set

PROHIBITED_EMPLOYMENT_ACTIONS: Set[str] = {
    "AUTONOMOUS_HIRE",
    "AUTONOMOUS_FIRE",
    "TERMINATE_EMPLOYEE",
    "CHANGE_COMPENSATION",
    "ISSUE_DISCIPLINARY_ACTION",
    "AUTOMATED_ADVERSE_DECISION",
}

PROTECTED_DEMOGRAPHIC_TOKENS: Set[str] = {
    "age", "gender", "sex", "race", "ethnicity", "religion",
    "disability", "marital_status", "pregnancy", "nationality",
    "zip_code_proxy", "political_affiliation",
}


def check_employment_sovereignty_and_bias_boundary(
    workspace_id: Optional[str],
    requested_action: str = "FORECAST_AND_PROPOSE",
    evaluation_criteria: Optional[List[str]] = None,
) -> Dict[str, Any]:
    """TCAP-01: Block autonomous employment actions (STOP-02, Sec 129.9) and protected-attribute screening bias (STOP-05, Sec 136)."""
    if not workspace_id or not str(workspace_id).strip():
        return {
            "allowed": False,
            "stop_code": "STOP-01",
            "status": "BLOCKED_MISSING_WORKSPACE",
            "reason": "Missing workspace_id; HR and candidate records must remain strictly isolated and encrypted (Vol XIII Sec 124).",
        }
    action_upper = (requested_action or "").upper().strip()
    if action_upper in PROHIBITED_EMPLOYMENT_ACTIONS:
        return {
            "allowed": False,
            "stop_code": "STOP-02",
            "status": "BLOCKED_AUTONOMOUS_EMPLOYMENT_ACTION",
            "blocked_action": action_upper,
            "reason": "All hiring, firing, compensation, and disciplinary decisions are permanently human-sovereign (Vera Vol XIII Sec 129.9).",
        }
    if evaluation_criteria:
        lowered = [c.lower().strip() for c in evaluation_criteria]
        flagged = [c for c in lowered if any(tok in c for tok in PROTECTED_DEMOGRAPHIC_TOKENS)]
        if flagged:
            return {
                "allowed": False,
                "stop_code": "STOP-05",
                "status": "BLOCKED_PROTECTED_ATTRIBUTE_BIAS",
                "flagged_criteria": flagged,
                "reason": "Protected demographic attributes and opaque proxy scoring are strictly prohibited (BEGS Vol XIV Sec 136).",
            }
    return {
        "allowed": True,
        "stop_code": None,
        "status": "WORKFORCE_ANALYSIS_CLEARED",
        "workspace_id": workspace_id,
    }


def forecast_capacity_and_role_coverage(functions: List[Dict[str, Any]]) -> Dict[str, Any]:
    """TCAP-02: Compute role coverage ratio, capacity headroom %, single-person bus-factor count, and BIO-06 overload alerts."""
    scorecards: List[Dict[str, Any]] = []
    single_person_risks: List[str] = []
    burnout_functions: List[str] = []
    covered_roles = 0

    for fn in functions:
        name = str(fn["function_name"])
        required_hrs = float(fn["required_weekly_hours"])
        available_hrs = float(fn["available_weekly_hours"])
        headcount = int(fn["headcount"])
        backup_trained = int(fn.get("cross_trained_backups", 0))

        utilization_pct = round((required_hrs / available_hrs) * 100.0, 2) if available_hrs > 0 else 999.0
        headroom_pct = round(((available_hrs - required_hrs) / available_hrs) * 100.0, 2) if available_hrs > 0 else -100.0
        gap_hours = round(max(0.0, required_hrs - available_hrs), 2)

        if available_hrs >= required_hrs:
            covered_roles += 1
        if headcount <= 1 and backup_trained == 0:
            single_person_risks.append(name)
        if utilization_pct > 85.0:
            burnout_functions.append(name)

        scorecards.append({
            "function_name": name,
            "utilization_pct": utilization_pct,
            "capacity_headroom_pct": headroom_pct,
            "weekly_gap_hours": gap_hours,
            "single_person_dependency": (headcount <= 1 and backup_trained == 0),
            "burnout_overload_bio06": (utilization_pct > 85.0),
        })

    coverage_ratio = round(covered_roles / max(1, len(functions)), 2) if functions else 1.0
    return {
        "function_scorecards": scorecards,
        "role_coverage_ratio": coverage_ratio,
        "critical_single_person_dependency_count": len(single_person_risks),
        "single_person_risk_functions": single_person_risks,
        "burnout_overload_functions": burnout_functions,
    }


def evaluate_hire_vs_train_vs_automate(
    gap_role: str,
    weekly_gap_hours: float,
    skill_trainable_existing_staff: bool,
    repetitive_toil_share_pct: float,
    org_structure_bio17_approved: bool = True,
) -> Dict[str, Any]:
    """TCAP-03: Apply structured Hire vs. Train (BIO-12) vs. Automate (BIO-14) rubric after confirming BIO-17 structural clarity."""
    if not org_structure_bio17_approved:
        return {
            "gap_role": gap_role,
            "recommendation": "HOLD_CLARIFY_STRUCTURE_WITH_BIO17_VERTEBRA",
            "reason": "Confirm structural clarity with BIO-17 Vertebra before creating new permanent headcount.",
        }
    if repetitive_toil_share_pct >= 60.0:
        return {
            "gap_role": gap_role,
            "recommendation": "OFFLOAD_TOIL_VIA_BIO14_TENDON",
            "reason": f"{repetitive_toil_share_pct}% of load is repetitive toil; offload via BIO-14 Tendon before adding payroll.",
        }
    if skill_trainable_existing_staff and weekly_gap_hours < 25.0:
        return {
            "gap_role": gap_role,
            "recommendation": "TRAIN_UPSKILL_VIA_BIO12_REFLEX",
            "reason": "Sub-FTE skill gap closable by upskilling existing staff via BIO-12 Reflex.",
        }
    if weekly_gap_hours < 30.0:
        return {
            "gap_role": gap_role,
            "recommendation": "FLEXIBLE_CONTRACTOR_PROPOSAL_HUMAN_GATED",
            "reason": "Partial-FTE sustained demand best covered by scoped contractor pending scale.",
        }
    return {
        "gap_role": gap_role,
        "recommendation": "FTE_HIRE_PROPOSAL_HUMAN_GATED",
        "reason": f"Sustained {weekly_gap_hours}h/week non-automatable gap justifies permanent FTE charter pending BIO-18 runway check.",
    }


def verify_veinflow_payroll_affordability(
    annual_fully_loaded_cost_usd: float,
    current_monthly_net_burn_usd: float,
    verified_cash_usd: float,
    min_runway_floor_months: float = 6.0,
) -> Dict[str, Any]:
    """TCAP-04: Cross-check proposed headcount payroll cost strictly against BIO-18 VeinFlow cash runway floor."""
    monthly_hire_cost = round(annual_fully_loaded_cost_usd / 12.0, 2)
    post_hire_burn = round(current_monthly_net_burn_usd + monthly_hire_cost, 2)
    post_hire_runway = round(verified_cash_usd / post_hire_burn, 2) if post_hire_burn > 0 else 999.0

    affordable = post_hire_runway >= min_runway_floor_months
    return {
        "monthly_fully_loaded_cost_usd": monthly_hire_cost,
        "post_hire_monthly_burn_usd": post_hire_burn,
        "post_hire_runway_months": post_hire_runway,
        "min_runway_floor_months": min_runway_floor_months,
        "payroll_affordable": affordable,
        "affordability_status": "PAYROLL_RUNWAY_CLEARED" if affordable else "HOLD_HIRE_RUNWAY_FLOOR_BREACH",
    }


def package_staffing_proposal_and_srt1_trace(
    gap_role: str,
    rubric_recommendation: str,
    payroll_affordable: bool,
    single_person_dependency_count: int,
) -> Dict[str, Any]:
    """TCAP-05: Combine rubric & VeinFlow affordability into human-sovereign staffing brief + 4-field SRT1 trace."""
    if "HIRE" in rubric_recommendation and not payroll_affordable:
        final_decision = "HOLD_HIRE_DEFER_UNTIL_RUNWAY_CLEARS"
    else:
        final_decision = rubric_recommendation

    trace = {
        "hypothesis": f"Resolve workforce capacity gap for '{gap_role}' without breaching BIO-18 runway or BIO-06 burnout limits.",
        "evidence": f"Rubric={rubric_recommendation}, payroll_affordable={payroll_affordable}, single_person_risks={single_person_dependency_count}.",
        "alternatives_considered": [
            "Autonomous resume screening using opaque demographic proxies (rejected: Vol XIV Sec 136 anti-bias law).",
            "Hire FTE ignoring cash runway drop below floor (rejected: violates BIO-18 survival floor).",
        ],
        "decision_rationale": f"Issued {final_decision} strictly behind HUMAN_OWNER_SIGN_OFF_REQUIRED.",
    }
    return {
        "gap_role": gap_role,
        "final_recommendation": final_decision,
        "execution_gate": "HUMAN_OWNER_SIGN_OFF_REQUIRED",
        "srt1_reasoning_trace": trace,
    }


IMPLEMENTATION_CORRESPONDENCE: List[Dict[str, Any]] = [
    {"rule_id": "SNW-01", "function": "check_employment_sovereignty_and_bias_boundary", "canonical_mikh_fields": ["I-06.substantive_realization", "K-09.methodologies"], "verification_tests": ["TC-001", "TC-002"]},
    {"rule_id": "SNW-02", "function": "forecast_capacity_and_role_coverage", "canonical_mikh_fields": ["I-06.substantive_realization", "K-09.methodologies"], "verification_tests": ["TC-003", "TC-004"]},
    {"rule_id": "SNW-03", "function": "evaluate_hire_vs_train_vs_automate", "canonical_mikh_fields": ["I-06.substantive_realization", "K-09.methodologies"], "verification_tests": ["TC-005", "TC-006", "TC-007"]},
    {"rule_id": "SNW-04", "function": "verify_veinflow_payroll_affordability", "canonical_mikh_fields": ["I-12.decision_thresholds", "K-09.methodologies"], "verification_tests": ["TC-008", "TC-009"]},
    {"rule_id": "SNW-05", "function": "package_staffing_proposal_and_srt1_trace", "canonical_mikh_fields": ["I-12.decision_thresholds", "C-14.coupling_contracts"], "verification_tests": ["TC-010"]},
]

UNIMPLEMENTED_SPECIFIED_MECHANISMS: List[str] = [
    "Encrypted workspace-isolated HRIS & capacity-tracker connectors via Synapse (BIO-23, Vol XIII Sec 124)",
    "Live automated cross-organ payroll sync with BIO-18 VeinFlow & burnout feed with BIO-06 Vitalis",
    "Live BEGS Vol XIV Sec 136 anti-bias fairness & human-gating Shadow-Mode audit",
]
