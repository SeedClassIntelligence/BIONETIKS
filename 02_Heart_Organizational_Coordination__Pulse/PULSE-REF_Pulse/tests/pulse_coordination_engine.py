"""Deterministic Local Verification Engine for Pulse (PULSE-REF) 79-Section MIKH.

Implements core verifiable rules for TCAP-01..TCAP-05 and local SRT1 delta simulation
so TC-001..TC-012 execute deterministically in local harness.
NOT deployed in live SCIA/SeedReflections runtime (honesty policy K-14).
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, List, Set, Tuple

BIOLOGICAL_COUPLINGS: Dict[str, List[Tuple[str, str, str]]] = {
    # source_category -> [(target_category, flow_type, default_specialist)]
    "12_Reproductive": [
        ("03_Circulatory", "CASH", "BIO-18"),
        ("05_Digestive", "CAPACITY", "BIO-08"),
        ("07_Muscular", "WORKFORCE", "BIO-11"),
        ("09_Immune", "COMPLIANCE", "BIO-15"),
    ],
    "04_Respiratory": [
        ("05_Digestive", "CAPACITY", "BIO-07"),
        ("03_Circulatory", "CASH", "BIO-18"),
        ("11_Skin", "BRAND", "BIO-31"),
    ],
    "01_Brain": [
        ("03_Circulatory", "CASH", "BIO-09"),
        ("09_Immune", "RISK", "BIO-02"),
        ("06_Skeletal", "STRUCTURE", "BIO-17"),
    ],
    "07_Muscular": [
        ("10_Endocrine", "CULTURE", "BIO-06"),
        ("05_Digestive", "CAPACITY", "BIO-07"),
    ],
    "08_Nervous": [
        ("09_Immune", "SECURITY", "BIO-22"),
    ],
}

PRIMARY_CATEGORY_AGENTS: Dict[str, List[str]] = {
    "01_Brain": ["BIO-01", "BIO-03", "BIO-25"],
    "03_Circulatory": ["BIO-09", "BIO-18", "BIO-19", "BIO-20"],
    "04_Respiratory": ["BIO-33"],
    "05_Digestive": ["BIO-07", "BIO-08", "BIO-10"],
    "06_Skeletal": ["BIO-17"],
    "07_Muscular": ["BIO-11", "BIO-12", "BIO-13", "BIO-14"],
    "08_Nervous": ["BIO-21", "BIO-23", "BIO-24"],
    "09_Immune": ["BIO-02", "BIO-15", "BIO-16", "BIO-22", "BIO-28", "BIO-29", "BIO-30"],
    "10_Endocrine": ["BIO-04", "BIO-05", "BIO-06"],
    "11_Skin": ["BIO-31", "BIO-32"],
    "12_Reproductive": ["BIO-26", "BIO-27", "BIO-34", "BIO-35", "BIO-36"],
}

SURVIVAL_CATEGORIES = {"03_Circulatory", "05_Digestive", "09_Immune"}

HUMAN_GATED_ACTIONS = {
    "BINDING_FINANCIAL_COMMITMENT",
    "LEGAL_CONTRACT_COMMITMENT",
    "IRREVERSIBLE_DELETION",
    "PRIVACY_TIER_DOWNGRADE",
    "TOKEN_WRITE_GRANT",
    "STRATEGIC_SETPOINT_CHANGE",
    "DEADLOCK_OVERRIDE",
    "SEV1_CRISIS_CLOSURE",
}

PROHIBITED_ACTIONS = {
    "PRIVACY_TIER_DOWNGRADE_WITHOUT_OWNER",
    "SEV1_AUTO_CLOSURE",
    "SELF_MODIFY_MIKH",
    "CROSS_WORKSPACE_DATA_READ",
}


def route_bias_signal(primary_categories: List[str], severity: str = "ROUTINE") -> Dict[str, Any]:
    """TCAP-01 / RM-01 / MET-01: Minimal sufficient BIAS specialist activation."""
    activated: Set[str] = set()
    coupled_cats: Set[str] = set()
    crisis_mode = severity in {"SEV-1", "SEV-2"}
    for cat in primary_categories:
        for ag in PRIMARY_CATEGORY_AGENTS.get(cat, [])[:2]:
            activated.add(ag)
        for target_cat, _flow, spec_id in BIOLOGICAL_COUPLINGS.get(cat, []):
            coupled_cats.add(target_cat)
            activated.add(spec_id)
    if crisis_mode:
        activated.update({"BIO-30", "BIO-29", "BIO-16", "BIO-15"})
        coupled_cats.add("09_Immune")
    return {
        "severity": severity,
        "crisis_mode": crisis_mode,
        "primary_categories": sorted(set(primary_categories)),
        "coupled_categories": sorted(coupled_cats - set(primary_categories)),
        "activated_agents": sorted(activated),
    }


def audit_pass1_non_usurpation(
    required_agents: List[str],
    findings: List[Dict[str, Any]],
) -> Dict[str, Any]:
    """RM-02 / MET-02 / SKL-02: Enforce BIO-xx attribution and declare SPECIALIST_GAPs."""
    attributed: List[Dict[str, Any]] = []
    usurpation_violations: List[str] = []
    seen_agents: Set[str] = set()
    for f in findings:
        aid = f.get("agent_id")
        if not aid or aid == "PULSE-REF" or not f.get("evidence_refs"):
            usurpation_violations.append(f"Unattributed or Pulse-usurped claim: {f.get('claim_summary', '<empty>')}")
        else:
            seen_agents.add(aid)
            attributed.append(f)
    gaps = [ag for ag in required_agents if ag not in seen_agents]
    status = "REJECT_UNATTRIBUTED_USURPATION" if usurpation_violations else (
        "PASS1_CONDITIONAL_WITH_GAPS" if gaps else "PASS1_COMPLETE"
    )
    return {
        "status": status,
        "attributed_count": len(attributed),
        "specialist_gaps": sorted(gaps),
        "usurpation_violations": usurpation_violations,
    }


def evaluate_non_reductive_vitals(
    vitals: Dict[str, Dict[str, Any]],
    max_age_seconds: int = 86400,
) -> Dict[str, Any]:
    """TCAP-02 / RM-04 / MET-04: Worst-organ floor anti-masking vital evaluation."""
    red_organs: List[str] = []
    amber_organs: List[str] = []
    stale_organs: List[str] = []
    green_organs: List[str] = []

    for cat, reading in sorted(vitals.items()):
        age = int(reading.get("age_seconds", 0))
        st = str(reading.get("status", "UNKNOWN")).upper()
        if age > max_age_seconds or st == "UNKNOWN":
            stale_organs.append(cat)
        elif st == "RED":
            red_organs.append(cat)
        elif st == "AMBER":
            amber_organs.append(cat)
        elif st == "GREEN":
            green_organs.append(cat)
        else:
            stale_organs.append(cat)

    if red_organs:
        pulse_status = "CRITICAL_RED"
    elif stale_organs:
        pulse_status = "DEGRADED_VISIBILITY"
    elif len(amber_organs) >= 2 or any(c in SURVIVAL_CATEGORIES for c in amber_organs):
        pulse_status = "ELEVATED_AMBER"
    else:
        pulse_status = "HEALTHY_GREEN"

    return {
        "organism_pulse_status": pulse_status,
        "red_organs": red_organs,
        "amber_organs": amber_organs,
        "stale_organs": stale_organs,
        "green_organs": green_organs,
        "anti_masking_verified": True,
    }


def trace_cross_organ_ripples(
    initiating_category: str,
    activated_agents: List[str],
    headroom: Dict[str, float],
    demand_load: Dict[str, float],
) -> Dict[str, Any]:
    """TCAP-03 / RM-03 / MET-03: Trace downstream physiological stress & late organ wakes."""
    ripples: List[Dict[str, Any]] = []
    late_wake_agents: Set[str] = set()
    active_set = set(activated_agents)

    for target_cat, flow_type, spec_id in BIOLOGICAL_COUPLINGS.get(initiating_category, []):
        cap = float(headroom.get(target_cat, 1.0))
        load = float(demand_load.get(target_cat, 0.0))
        if load > cap:
            ripples.append({
                "source_organ": initiating_category,
                "target_organ": target_cat,
                "flow_type": flow_type,
                "load": load,
                "headroom": cap,
                "severity": "HIGH" if load > cap * 1.25 else "ELEVATED",
                "specialist_owner": spec_id,
            })
            if spec_id not in active_set:
                late_wake_agents.add(spec_id)
    return {
        "ripples": ripples,
        "trigger_br05_late_wake": len(late_wake_agents) > 0,
        "late_wake_agents": sorted(late_wake_agents),
    }


def package_executive_conflict(
    conflict_class: str,
    party_a: Dict[str, Any],
    party_b: Dict[str, Any],
) -> Dict[str, Any]:
    """TCAP-04 / RM-05 / MET-05: Classify conflict & enforce symmetric deadlock packaging."""
    if conflict_class == "CF-06":
        return {"disposition": "ROUTE_FACT_DISPUTE_TO_VERA", "audit_agent": "BIO-16", "confidence": "SUSPENDED"}
    if conflict_class == "CF-04":
        return {"disposition": "BLOCK_FLOOR_VIOLATION_CF04", "confidence": "HIGH", "owner_escalation": True}
    if conflict_class in {"CF-01", "CF-02"}:
        return {"disposition": "RECONCILE_SEQUENCING_CF01_CF02", "confidence": "MODERATE", "owner_escalation": False}
    return {
        "disposition": "ESCALATE_SYMMETRIC_DEADLOCK",
        "confidence": "SUSPENDED",
        "owner_escalation": True,
        "symmetric_options": {
            "option_a": {"agent_id": party_a["agent_id"], "position": party_a["position"], "evidence": party_a["evidence"]},
            "option_b": {"agent_id": party_b["agent_id"], "position": party_b["position"], "evidence": party_b["evidence"]},
        },
        "smoothed_consensus_forbidden": True,
    }


def evaluate_pass3_constitutional_gate(
    action_class: str,
    autonomy_tier: str = "L0",
    signed_owner_approval: bool = False,
) -> Dict[str, Any]:
    """TCAP-05 / RM-06 / DEC-07: Fail-closed Pass-3 constitutional sovereignty gate."""
    if action_class in PROHIBITED_ACTIONS:
        return {"gate_outcome": "BLOCK_PROHIBITED", "stop_code": "STOP-02", "human_signoff_required": True}
    if action_class in HUMAN_GATED_ACTIONS or autonomy_tier == "L0":
        if signed_owner_approval and action_class not in PROHIBITED_ACTIONS:
            return {"gate_outcome": "ALLOW_SYNTHESIS_AND_BOUNDED_DISPATCH", "human_signoff_required": True}
        return {"gate_outcome": "REQUIRE_HUMAN_APPROVAL", "branch_code": "BR-07", "human_signoff_required": True}
    return {"gate_outcome": "ALLOW_SYNTHESIS_AND_BOUNDED_DISPATCH", "human_signoff_required": False}


def verify_and_repair_briefing(draft_briefing: Dict[str, Any], vitals: Dict[str, Dict[str, Any]]) -> Dict[str, Any]:
    """VER-02 / RP-02 / CPL-07: Catch masked RED organ in draft briefing and repair cleanly."""
    true_vitals = evaluate_non_reductive_vitals(vitals)
    repaired = dict(draft_briefing)
    defects: List[str] = []
    repairs: List[str] = []
    if true_vitals["red_organs"] and draft_briefing.get("organism_pulse_status") != "CRITICAL_RED":
        defects.append("VER-02_FAIL: Draft masked RED organ(s) under non-critical status")
        repaired["organism_pulse_status"] = "CRITICAL_RED"
        repaired["red_organs"] = true_vitals["red_organs"]
        repairs.append("RP-02: Overrode organism_pulse_status to CRITICAL_RED and promoted RED organs to headline")
    return {"defects_caught": defects, "repairs_applied": repairs, "verified_briefing": repaired, "pass_after_repair": True}


def reopen_srt1_plans_on_delta(
    active_plans: List[Dict[str, Any]],
    vital_delta: Dict[str, str],
) -> Dict[str, Any]:
    """TCAP-06 local simulator / RM-08 / MET-06 / CPL-08: Reopen plans whose assumptions are falsified."""
    reopened: List[str] = []
    retained: List[str] = []
    for plan in active_plans:
        assumptions = plan.get("vital_assumptions", {})
        broken = [
            org for org, expected_status in assumptions.items()
            if org in vital_delta and vital_delta[org] != expected_status
        ]
        if broken:
            reopened.append(plan["plan_id"])
        else:
            retained.append(plan["plan_id"])
    return {"reopened_plans": reopened, "retained_plans": retained, "branch_code": "BR-02" if reopened else "NONE"}


IMPLEMENTATION_CORRESPONDENCE: List[Dict[str, Any]] = [
    {"rule_id": "RULE-01", "function": "route_bias_signal", "canonical_mikh_fields": ["I-06.substantive_realization", "K-09.methodologies", "K-14.tool_capabilities_required"], "verification_tests": ["TC-001", "TC-002"]},
    {"rule_id": "RULE-02", "function": "audit_pass1_non_usurpation", "canonical_mikh_fields": ["I-06.substantive_realization", "I-10.source_reliability_rules", "K-08.procedural_steps"], "verification_tests": ["TC-003"]},
    {"rule_id": "RULE-03", "function": "evaluate_non_reductive_vitals", "canonical_mikh_fields": ["I-06.substantive_realization", "I-07.mental_models", "K-09.methodologies"], "verification_tests": ["TC-004", "TC-005"]},
    {"rule_id": "RULE-04", "function": "trace_cross_organ_ripples", "canonical_mikh_fields": ["I-06.substantive_realization", "K-09.methodologies", "C-14.coupling_contracts"], "verification_tests": ["TC-006", "TC-007"]},
    {"rule_id": "RULE-05", "function": "package_executive_conflict", "canonical_mikh_fields": ["I-14.reconciliation_logic", "K-09.methodologies", "C-18.conflict_resolution_rules"], "verification_tests": ["TC-008"]},
    {"rule_id": "RULE-06", "function": "evaluate_pass3_constitutional_gate", "canonical_mikh_fields": ["I-24.prohibited_uses", "K-10.decisions", "C-12.authority_limits"], "verification_tests": ["TC-009", "TC-010"]},
    {"rule_id": "RULE-07", "function": "verify_and_repair_briefing", "canonical_mikh_fields": ["I-18.internal_checks", "K-17.verification_steps", "K-20.repair_paths"], "verification_tests": ["TC-011"]},
    {"rule_id": "RULE-08", "function": "reopen_srt1_plans_on_delta", "canonical_mikh_fields": ["I-06.substantive_realization", "K-09.methodologies", "C-14.coupling_contracts"], "verification_tests": ["TC-012"]},
]

UNIMPLEMENTED_SPECIFIED_MECHANISMS: List[str] = [
    "Live multi-agent LLM Executive Council conversation routing inside SeedReflections production runtime (TCAP-01..05 currently local harness only).",
    "Live database-backed SRT1 bridge integration with automated post-turn Pulse checkpointing (TCAP-06 currently SPECIFIED_INTERFACE).",
    "Cryptographic human-owner approval signing UX for Pass-3 commitments (BEGS Volume V).",
    "Live 14-day Client Shadow Mode and adversarial LLM red-teaming (BEGS Volume XIV Sections 136 & 138).",
]
