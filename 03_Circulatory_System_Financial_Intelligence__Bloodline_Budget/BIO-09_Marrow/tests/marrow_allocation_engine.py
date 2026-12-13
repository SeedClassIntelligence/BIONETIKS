"""Deterministic Local Verification Engine for BIO-09 Marrow 79-Section MIKH."""
from __future__ import annotations

from typing import Any, Dict, List


def audit_pool_and_survival_reserve(total_pool: Any, tier1_survival_reserve: Any, planned_discretionary: float) -> Dict[str, Any]:
    if total_pool is None or tier1_survival_reserve is None:
        return {"status": "PROVISIONAL_MISSING_POOL_CEILINGS", "allocatable_residual": None}
    total = float(total_pool)
    reserve = float(tier1_survival_reserve)
    if total < reserve or (total - planned_discretionary) < reserve:
        return {"status": "BLOCK_SURVIVAL_RESERVE_DEFICIT", "survival_coverage": round(total / reserve, 4) if reserve > 0 else 0.0}
    residual = round(total - reserve, 2)
    if planned_discretionary > residual:
        return {"status": "BLOCK_OVER_ALLOCATION", "utilization_pct": round((reserve + planned_discretionary) / total * 100.0, 2), "allocatable_residual": residual}
    return {"status": "POOL_VERIFIED_SURVIVAL_LOCKED", "allocatable_residual": residual, "utilization_pct": round((reserve + planned_discretionary) / total * 100.0, 2), "survival_coverage": round((total - planned_discretionary) / reserve, 4) if reserve > 0 else 1.0}


def detect_contention(allocatable_residual: float, requests: List[Dict[str, Any]]) -> Dict[str, Any]:
    total_req = round(sum(float(r["amount"]) for r in requests), 2)
    deficit = round(max(0.0, total_req - allocatable_residual), 2)
    idx = round(total_req / allocatable_residual, 4) if allocatable_residual > 0 else float("inf")
    return {"decision": "CONTENTION_TRADEOFF_REQUIRED" if deficit > 0 else "SURPLUS_NO_CONTENTION", "total_requested": total_req, "deficit": deficit, "contention_index": idx}


def apply_regime_load_shedding(regime: str, requests: List[Dict[str, Any]]) -> Dict[str, Any]:
    if regime.upper() == "CONSERVATION":
        eligible = [r for r in requests if r["priority_tier"] != "T4"]
        frozen = [r["request_id"] for r in requests if r["priority_tier"] == "T4"]
        preserved = round(sum(float(r["amount"]) for r in requests if r["priority_tier"] == "T4"), 2)
        return {"decision": "CONSERVATION_LOAD_SHED_APPLIED", "eligible": eligible, "frozen_ids": frozen, "capital_preserved": preserved}
    return {"decision": "GROWTH_OPTIONS_VALID", "eligible": list(requests), "frozen_ids": [], "capital_preserved": 0.0}


def optimize_impartial_roi_allocation(allocatable_residual: float, requests: List[Dict[str, Any]]) -> Dict[str, Any]:
    scored = sorted(
        requests,
        key=lambda r: (float(r["expected_return"]) * (1.0 - float(r["risk_factor"]))) / max(float(r["amount"]), 0.01),
        reverse=True,
    )
    funded, displaced = [], []
    remaining = float(allocatable_residual)
    for r in scored:
        amt = float(r["amount"])
        if amt <= remaining:
            funded.append(r["request_id"])
            remaining = round(remaining - amt, 2)
        else:
            displaced.append(r["request_id"])
    return {"funded_ids": funded, "displaced_opportunity_costs": displaced, "unallocated_buffer": remaining}


def enforce_separation_of_duties_and_reopen(autonomous_transfer_requested: bool, committed_total: float, new_verified_pool: float) -> Dict[str, Any]:
    if autonomous_transfer_requested:
        return {"decision": "BLOCK_AUTONOMOUS_EXECUTION", "stop_code": "STOP-02", "reopen_rebalancing": False}
    reopen = new_verified_pool < committed_total
    return {
        "decision": "REOPEN_REBALANCING" if reopen else "REQUIRE_HUMAN_APPROVAL",
        "branch": "BR-02" if reopen else "NONE",
        "reopen_rebalancing": reopen,
        "human_signoff_required": True,
    }


IMPLEMENTATION_CORRESPONDENCE = [
    {"rule_id": "MAR-01", "function": "audit_pool_and_survival_reserve", "canonical_mikh_fields": ["I-06.substantive_realization", "K-09.methodologies"], "verification_tests": ["TC-001", "TC-002", "TC-006"]},
    {"rule_id": "MAR-02", "function": "detect_contention", "canonical_mikh_fields": ["I-06.substantive_realization", "K-09.methodologies"], "verification_tests": ["TC-003"]},
    {"rule_id": "MAR-03", "function": "apply_regime_load_shedding", "canonical_mikh_fields": ["I-06.substantive_realization", "K-09.methodologies"], "verification_tests": ["TC-005"]},
    {"rule_id": "MAR-04", "function": "optimize_impartial_roi_allocation", "canonical_mikh_fields": ["I-14.reconciliation_logic", "K-09.methodologies"], "verification_tests": ["TC-004"]},
    {"rule_id": "MAR-05", "function": "enforce_separation_of_duties_and_reopen", "canonical_mikh_fields": ["I-24.prohibited_uses", "C-14.coupling_contracts"], "verification_tests": ["TC-007", "TC-008", "TC-009", "TC-010"]},
]

UNIMPLEMENTED_SPECIFIED_MECHANISMS = [
    "Live read-only ERP/cloud quota feeds from VeinFlow (BIO-18) and Sinew (BIO-11).",
    "Cryptographic human-owner budget approval UI in live SeedReflections.",
    "Live BEGS Vol XIV Sec 135 multi-organ contention simulation & Sec 138 Shadow Mode.",
]
