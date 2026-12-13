"""Deterministic Local Verification Engine for BIO-01 Cortex 79-Section MIKH."""
from __future__ import annotations

from typing import Any, Dict, List

COMPOUNDING_MOAT_TYPES = {"CONTINUITY_FLYWHEEL", "PROPRIETARY_DATA", "WORKFLOW_SWITCHING_COST", "NETWORK_EFFECT", "STRUCTURAL_COST_ADVANTAGE"}


def audit_feasibility_ceilings(option_demand: Dict[str, Any], ceilings: Dict[str, Any]) -> Dict[str, Any]:
    required_keys = ("cash_ceiling", "ops_capacity_ceiling", "workforce_ceiling", "compliance_clear")
    missing = [k for k in required_keys if k not in ceilings or ceilings[k] is None]
    if missing:
        return {"status": "PROVISIONAL_AWAITING_SIBLING_DATA", "missing_ceilings": missing, "breaches": []}
    breaches: List[str] = []
    if not ceilings["compliance_clear"]:
        breaches.append("CANON_COMPLIANCE_BLOCK")
    if float(option_demand.get("cash_required", 0)) > float(ceilings["cash_ceiling"]):
        breaches.append("VEINFLOW_CASH_CEILING_BREACH")
    if float(option_demand.get("ops_load", 0)) > float(ceilings["ops_capacity_ceiling"]):
        breaches.append("OPSDIGESTION_CAPACITY_BREACH")
    if float(option_demand.get("workforce_load", 0)) > float(ceilings["workforce_ceiling"]):
        breaches.append("SINEW_WORKFORCE_BREACH")
    if breaches:
        return {"status": "BLOCKED_INFEASIBLE_FANTASY_STRATEGY", "missing_ceilings": [], "breaches": breaches}
    return {"status": "FEASIBLE", "missing_ceilings": [], "breaches": []}


def validate_thesis_and_nongoals(thesis: Dict[str, Any]) -> Dict[str, Any]:
    wedge = str(thesis.get("target_wedge", "")).strip()
    non_goals = [x for x in thesis.get("explicit_non_goals", []) if str(x).strip()]
    ok = bool(wedge) and len(non_goals) >= 2
    return {"decision": "THESIS_SHARP" if ok else "REFINE_NON_GOALS", "non_goal_count": len(non_goals)}


def audit_market_metric_provenance(metrics: List[Dict[str, Any]]) -> Dict[str, Any]:
    valid_sources = {"BIO-25", "BIO-03", "BIO-20", "WORKSPACE_PRIMARY"}
    grounded, gaps = [], []
    for m in metrics:
        if m.get("source_agent") in valid_sources and m.get("citation_id"):
            grounded.append(m["metric_name"])
        else:
            gaps.append({"metric_name": m.get("metric_name"), "action": "STRIP_AND_LOG_DATA_GAP", "requested_from": "BIO-25"})
    return {"decision": "GROUNDED_PROCEED" if not gaps else "STRIP_UNGROUNDED_LOG_GAP", "grounded": grounded, "data_gaps": gaps}


def validate_counter_thesis_and_portfolio(options: List[Dict[str, Any]], h1_core_share_pct: float) -> Dict[str, Any]:
    errors: List[str] = []
    if len(options) > 3:
        errors.append("FOCUS_FRAGMENTATION_EXCEEDS_3_CONCURRENT_BETS")
    if h1_core_share_pct < 40.0:
        errors.append("H1_CORE_SURVIVAL_STARVED")
    for opt in options:
        if not opt.get("bear_case"):
            errors.append(f"{opt.get('option_id')}: missing bear_case")
        if not opt.get("counter_thesis"):
            errors.append(f"{opt.get('option_id')}: missing counter_thesis")
        if not opt.get("kill_triggers"):
            errors.append(f"{opt.get('option_id')}: missing kill_triggers")
    return {"decision": "PORTFOLIO_HARDENED" if not errors else "REVISE_FOCUS_OR_COUNTERTHESIS", "errors": errors}


def score_moat_durability(claimed_mechanisms: List[str], replication_days_est: int) -> Dict[str, Any]:
    structural = [m for m in claimed_mechanisms if m in COMPOUNDING_MOAT_TYPES]
    if structural and replication_days_est >= 180:
        return {"durability": "COMPOUNDING_MOAT", "structural_mechanisms": structural}
    return {"durability": "TRANSIENT_FEATURE_PARITY_RISK", "structural_mechanisms": structural}


def evaluate_pivot_reversibility_gate(reversibility: str, autonomous_execution_requested: bool, validation_stage_defined: bool) -> Dict[str, Any]:
    if autonomous_execution_requested:
        return {"gate_outcome": "BLOCK_AUTONOMOUS_PIVOT", "stop_code": "STOP-02", "owner_selection_required": True}
    if reversibility == "ONE_WAY_IRREVERSIBLE" and not validation_stage_defined:
        return {"gate_outcome": "STAGE_REVERSIBLE_EXPERIMENT_FIRST", "owner_selection_required": True}
    return {"gate_outcome": "DRAFT_AND_PROPOSE_OWNER_SELECTION", "owner_selection_required": True}


def reopen_roadmap_on_kill_trigger(active_roadmaps: List[Dict[str, Any]], live_metrics: Dict[str, float]) -> Dict[str, Any]:
    reopened, active = [], []
    for rm in active_roadmaps:
        fired = [
            kt["metric"] for kt in rm.get("kill_triggers", [])
            if kt["metric"] in live_metrics and live_metrics[kt["metric"]] < float(kt["min_threshold"])
        ]
        if fired:
            reopened.append({"roadmap_id": rm["roadmap_id"], "fired_triggers": fired})
        else:
            active.append(rm["roadmap_id"])
    return {"reopened": reopened, "active": active, "branch": "BR-02" if reopened else "NONE"}


IMPLEMENTATION_CORRESPONDENCE = [
    {"rule_id": "COR-01", "function": "audit_feasibility_ceilings", "canonical_mikh_fields": ["I-06.substantive_realization", "K-09.methodologies"], "verification_tests": ["TC-001", "TC-006"]},
    {"rule_id": "COR-02", "function": "validate_thesis_and_nongoals", "canonical_mikh_fields": ["I-06.substantive_realization", "K-10.decisions"], "verification_tests": ["TC-002"]},
    {"rule_id": "COR-03", "function": "audit_market_metric_provenance", "canonical_mikh_fields": ["I-10.source_reliability_rules", "K-09.methodologies"], "verification_tests": ["TC-003"]},
    {"rule_id": "COR-04", "function": "validate_counter_thesis_and_portfolio", "canonical_mikh_fields": ["I-06.substantive_realization", "K-09.methodologies"], "verification_tests": ["TC-004", "TC-007"]},
    {"rule_id": "COR-05", "function": "score_moat_durability", "canonical_mikh_fields": ["I-07.mental_models", "K-09.methodologies"], "verification_tests": ["TC-005"]},
    {"rule_id": "COR-06", "function": "evaluate_pivot_reversibility_gate", "canonical_mikh_fields": ["I-24.prohibited_uses", "K-10.decisions"], "verification_tests": ["TC-008", "TC-009"]},
    {"rule_id": "COR-07", "function": "reopen_roadmap_on_kill_trigger", "canonical_mikh_fields": ["I-06.substantive_realization", "C-14.coupling_contracts"], "verification_tests": ["TC-010"]},
]

UNIMPLEMENTED_SPECIFIED_MECHANISMS = [
    "Live multi-organ ceiling telemetry hooks from VeinFlow/Conduit/Sinew/Canon in production SeedReflections.",
    "Live LLM strategy synthesis + BEGS Vol XIV Sec 134 citation grounding benchmark.",
    "Live Client Shadow Mode calibration (BEGS Vol XIV Sec 138).",
]
