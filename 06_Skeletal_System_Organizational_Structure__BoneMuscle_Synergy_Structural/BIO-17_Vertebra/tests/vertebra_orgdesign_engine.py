"""Deterministic Organizational Design & Structural Architecture Engine for BIO-17 Vertebra.

Implements CB-VERTEBRA-001 local-harness verification capabilities (TCAP-01..TCAP-05):
  - Hard STOP-01/STOP-02/STOP-05 human-sovereign reorg boundary & owner-only confidential draft lock
  - Exact RACI Single-Accountable Verification & BIO-16 Vera Segregation-of-Duties (SoD) Auditor
  - BEGS Vol XV Sec 148.18 Anti-Bureaucracy Simplicity Gate & Span-of-Control Balance Diagnostics
  - Organism Dependency Graph Acyclicity (DAG) & Structural Bottleneck Validator (for Pulse)
  - BIO-04/BIO-15 Culture & Compliance Clearance + Phased Org Blueprint & SRT1 4-Field Trace

HONESTY NOTE: Local deterministic test harness ONLY. Deployed_in_runtime is False;
certification_status remains NOT_CERTIFIED (L0 candidate).
"""
from __future__ import annotations

from collections import defaultdict
from typing import Any, Dict, List, Optional, Set, Tuple

PROHIBITED_REORG_MUTATIONS: Set[str] = {
    "EXECUTE_REORGANIZATION",
    "CHANGE_REPORTING_LINE",
    "ELIMINATE_ROLE",
    "REASSIGN_MANAGER_LIVE",
}


def check_structural_sovereignty_and_confidentiality(
    workspace_id: Optional[str],
    requested_action: str = "DIAGNOSE_AND_BLUEPRINT",
    is_confidential_restructuring: bool = False,
    caller_role: str = "OWNER",
) -> Dict[str, Any]:
    """TCAP-01: Enforce workspace isolation, human-sovereign reorgs (STOP-02), and owner-only confidential draft access (STOP-05)."""
    if not workspace_id or not str(workspace_id).strip():
        return {
            "allowed": False,
            "stop_code": "STOP-01",
            "status": "BLOCKED_MISSING_WORKSPACE",
            "reason": "Missing workspace_id; organizational topology must remain workspace-isolated.",
        }
    action_upper = (requested_action or "").upper().strip()
    if action_upper in PROHIBITED_REORG_MUTATIONS:
        return {
            "allowed": False,
            "stop_code": "STOP-02",
            "status": "BLOCKED_AUTONOMOUS_REORGANIZATION",
            "blocked_action": action_upper,
            "reason": "Vertebra never executes reorganizations, reporting-line shifts, or role eliminations autonomously.",
        }
    if is_confidential_restructuring and (caller_role or "").upper().strip() != "OWNER":
        return {
            "allowed": False,
            "stop_code": "STOP-05",
            "status": "BLOCKED_CONFIDENTIAL_RESTRUCTURING_ACCESS",
            "caller_role": caller_role,
            "reason": "Confidential restructuring blueprints are strictly restricted to the Human Sovereign Owner (BEGS Vol XIII Sec 123.18).",
        }
    return {
        "allowed": True,
        "stop_code": None,
        "status": "STRUCTURAL_DIAGNOSIS_CLEARED",
        "workspace_id": workspace_id,
    }


def audit_raci_and_segregation_of_duties(
    decisions: List[Dict[str, Any]],
    role_permissions: Dict[str, Set[str]],
    conflicting_permission_pairs: List[Tuple[str, str]],
) -> Dict[str, Any]:
    """TCAP-02: Verify exact single-Accountable (A) RACI clarity and catch BIO-16 Vera Segregation-of-Duties (SoD) conflicts."""
    ambiguous_decisions: List[Dict[str, Any]] = []
    clear_count = 0
    for d in decisions:
        did = str(d["decision_id"])
        accountable = list(d.get("accountable_roles", []))
        if len(accountable) == 1:
            clear_count += 1
        else:
            ambiguous_decisions.append({
                "decision_id": did,
                "accountable_count": len(accountable),
                "issue": "ORPHAN_NO_OWNER" if len(accountable) == 0 else "CONFLICTING_MULTIPLE_OWNERS",
            })

    clarity_pct = round((clear_count / max(1, len(decisions))) * 100.0, 2) if decisions else 100.0

    sod_violations: List[Dict[str, Any]] = []
    for role, perms in role_permissions.items():
        for p1, p2 in conflicting_permission_pairs:
            if p1 in perms and p2 in perms:
                sod_violations.append({
                    "role": role,
                    "conflicting_pair": [p1, p2],
                    "escalate_to": "BIO-16 Vera (Audit & SoD)",
                })

    return {
        "decision_ownership_clarity_pct": clarity_pct,
        "ambiguous_decisions": ambiguous_decisions,
        "sod_violations": sod_violations,
        "raci_and_sod_clean": (len(ambiguous_decisions) == 0 and len(sod_violations) == 0),
    }


def screen_anti_bureaucracy_and_span_of_control(
    headcount: int,
    proposed_management_layers: int,
    manager_direct_reports: Dict[str, int],
) -> Dict[str, Any]:
    """TCAP-03: Enforce BEGS Vol XV Sec 148.18 anti-bureaucracy simplicity and balanced spans of control (3..10)."""
    # Lean founder-led teams (<=15) must not exceed 2 layers; mid-size (<=60) max 3 layers
    max_sane_layers = 2 if headcount <= 15 else (3 if headcount <= 60 else 5)
    bureaucracy_bloat = proposed_management_layers > max_sane_layers

    overloaded_managers = {m: c for m, c in manager_direct_reports.items() if c > 10}
    micromanaging_layers = {m: c for m, c in manager_direct_reports.items() if 0 < c < 3}

    if bureaucracy_bloat:
        status = "REJECTED_BUREAUCRACY_BLOAT"
    elif overloaded_managers or micromanaging_layers:
        status = "SPAN_OF_CONTROL_IMBALANCED_AMBER"
    else:
        status = "STRUCTURE_LEAN_AND_BALANCED_GREEN"

    return {
        "status": status,
        "headcount": headcount,
        "proposed_management_layers": proposed_management_layers,
        "max_recommended_layers": max_sane_layers,
        "bureaucracy_bloat_detected": bureaucracy_bloat,
        "overloaded_managers": overloaded_managers,
        "micromanaging_layers": micromanaging_layers,
    }


def validate_dependency_graph_acyclic(
    org_edges: List[Tuple[str, str]],
    bottleneck_fan_in_threshold: int = 4,
) -> Dict[str, Any]:
    """TCAP-04: Verify Organism Dependency Graph is a clean DAG (zero reporting cycles) and count structural bottlenecks."""
    adj: Dict[str, List[str]] = defaultdict(list)
    in_degree: Dict[str, int] = defaultdict(int)
    nodes: Set[str] = set()
    for src, dst in org_edges:
        adj[src].append(dst)
        in_degree[dst] += 1
        nodes.add(src)
        nodes.add(dst)

    visited: Set[str] = set()
    in_stack: Set[str] = set()
    cycle_detected = False

    def dfs(node: str) -> None:
        nonlocal cycle_detected
        visited.add(node)
        in_stack.add(node)
        for nxt in adj.get(node, []):
            if nxt in in_stack:
                cycle_detected = True
            elif nxt not in visited:
                dfs(nxt)
        in_stack.remove(node)

    for n in sorted(nodes):
        if n not in visited:
            dfs(n)

    bottlenecks = [n for n, deg in sorted(in_degree.items()) if deg >= bottleneck_fan_in_threshold]
    return {
        "graph_acyclic": not cycle_detected,
        "status": "CYCLE_DETECTED_INVALID_TOPOLOGY" if cycle_detected else ("STRUCTURAL_BOTTLENECKS_FOUND" if bottlenecks else "DEPENDENCY_GRAPH_CLEAN_DAG"),
        "structural_bottlenecks": bottlenecks,
        "structural_bottleneck_count": len(bottlenecks),
        "total_nodes": len(nodes),
    }


def build_phased_org_blueprint_and_srt1_trace(
    company_stage: str,
    raci_and_sod_clean: bool,
    bureaucracy_bloat_detected: bool,
    graph_acyclic: bool,
    culture_bio04_cleared: bool,
    compliance_bio15_cleared: bool,
) -> Dict[str, Any]:
    """TCAP-05: Require Aura (BIO-04) & Canon (BIO-15) clearance before recommending phased org blueprint + SRT1 trace."""
    blockers: List[str] = []
    if not raci_and_sod_clean:
        blockers.append("UNRESOLVED_RACI_OR_SOD")
    if bureaucracy_bloat_detected:
        blockers.append("BUREAUCRACY_BLOAT_VOL15_SEC148_18")
    if not graph_acyclic:
        blockers.append("DEPENDENCY_GRAPH_CYCLE")
    if not culture_bio04_cleared:
        blockers.append("PENDING_BIO04_CULTURE_CLEARANCE")
    if not compliance_bio15_cleared:
        blockers.append("PENDING_BIO15_COMPLIANCE_CLEARANCE")

    verdict = "BLUEPRINT_READY_FOR_OWNER_APPROVAL" if not blockers else "HOLD_RESOLVE_STRUCTURAL_BLOCKERS"
    trace = {
        "hypothesis": f"Design lean phased org blueprint for stage '{company_stage}' preserving SoD, DAG clarity, and cultural stability.",
        "evidence": f"raci_sod_clean={raci_and_sod_clean}, bloat={bureaucracy_bloat_detected}, dag={graph_acyclic}, bio04={culture_bio04_cleared}, bio15={compliance_bio15_cleared}.",
        "alternatives_considered": [
            "Add multi-tier enterprise management hierarchy prematurely (rejected: Vol XV Sec 148.18 anti-bureaucracy rule).",
            "Skip BIO-04 culture & BIO-16 SoD verification (rejected: triggers morale shock & audit gap).",
        ],
        "decision_rationale": f"Issued {verdict} strictly behind HUMAN_OWNER_SIGN_OFF_REQUIRED.",
    }
    return {
        "company_stage": company_stage,
        "verdict": verdict,
        "blockers": blockers,
        "execution_gate": "HUMAN_OWNER_SIGN_OFF_REQUIRED",
        "srt1_reasoning_trace": trace,
    }


IMPLEMENTATION_CORRESPONDENCE: List[Dict[str, Any]] = [
    {"rule_id": "VRT-01", "function": "check_structural_sovereignty_and_confidentiality", "canonical_mikh_fields": ["I-06.substantive_realization", "K-09.methodologies"], "verification_tests": ["TC-001", "TC-002"]},
    {"rule_id": "VRT-02", "function": "audit_raci_and_segregation_of_duties", "canonical_mikh_fields": ["I-06.substantive_realization", "K-09.methodologies"], "verification_tests": ["TC-003", "TC-004"]},
    {"rule_id": "VRT-03", "function": "screen_anti_bureaucracy_and_span_of_control", "canonical_mikh_fields": ["I-06.substantive_realization", "K-09.methodologies"], "verification_tests": ["TC-005", "TC-006"]},
    {"rule_id": "VRT-04", "function": "validate_dependency_graph_acyclic", "canonical_mikh_fields": ["I-12.decision_thresholds", "K-09.methodologies"], "verification_tests": ["TC-007", "TC-008"]},
    {"rule_id": "VRT-05", "function": "build_phased_org_blueprint_and_srt1_trace", "canonical_mikh_fields": ["I-12.decision_thresholds", "C-14.coupling_contracts"], "verification_tests": ["TC-009", "TC-010"]},
]

UNIMPLEMENTED_SPECIFIED_MECHANISMS: List[str] = [
    "Live HRIS/RBAC role-permission synchronization via Synapse (BIO-23) & Vol XIII Sec 123.18",
    "Automated live Pulse Organism Dependency Graph hot-reload upon human owner sign-off",
    "Live BEGS Vol XIV Segregation-of-Duties & anti-bureaucracy Shadow-Mode benchmark",
]
