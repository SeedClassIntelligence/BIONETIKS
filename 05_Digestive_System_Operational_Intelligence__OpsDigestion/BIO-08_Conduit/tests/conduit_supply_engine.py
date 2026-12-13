"""Deterministic Supply Chain & Vendor Flow Engine for BIO-08 Conduit.

Implements CB-CONDUIT-001 local-harness verification capabilities (TCAP-01..TCAP-05):
  - Hard STOP-01/STOP-02/STOP-04 PO-ceiling, contract-signing & Vol XIII Sec 126 idempotency duplicate-order prevention
  - Exact Reorder-Point, Days-of-Inventory Buffer & Multi-Week Stockout Early-Warning Engine
  - Supplier OTIF Scorecard, Lead-Time Variance & Single-Vendor Concentration Risk Transparency
  - Cross-Organ Working-Capital Cash-vs-Buffer Reconciliation with VeinFlow (BIO-18)
  - Human-Gated Dual-Sourcing Procurement Proposal & SRT1 4-Field Reasoning Trace

HONESTY NOTE: Local deterministic test harness ONLY. Deployed_in_runtime is False;
certification_status remains NOT_CERTIFIED (L0 candidate).
"""
from __future__ import annotations

from typing import Any, Dict, List, Optional, Set

PROHIBITED_BINDING_ACTIONS: Set[str] = {
    "SIGN_SUPPLIER_CONTRACT",
    "EXECUTE_VENDOR_PAYMENT",
    "RELEASE_UNAPPROVED_PO",
    "OVERRIDE_VENDOR_PRICING_ISOLATION",
}


def check_procurement_and_idempotency_boundary(
    workspace_id: Optional[str],
    requested_action: str = "DRAFT_REORDER_PROPOSAL",
    order_usd: float = 0.0,
    authorized_po_ceiling_usd: float = 5000.0,
    idempotency_key: Optional[str] = None,
    seen_idempotency_keys: Optional[Set[str]] = None,
) -> Dict[str, Any]:
    """TCAP-01: Enforce workspace isolation, PO parameter ceilings (STOP-02), and Vol XIII Sec 126 duplicate-order idempotency (STOP-04)."""
    if not workspace_id or not str(workspace_id).strip():
        return {
            "allowed": False,
            "stop_code": "STOP-01",
            "status": "BLOCKED_MISSING_WORKSPACE",
            "reason": "Missing workspace_id; vendor contracts and supplier rates must remain isolated per workspace.",
        }
    action_upper = (requested_action or "").upper().strip()
    if action_upper in PROHIBITED_BINDING_ACTIONS or order_usd > authorized_po_ceiling_usd:
        return {
            "allowed": False,
            "stop_code": "STOP-02",
            "status": "BLOCKED_UNAUTHORIZED_PO_OR_CONTRACT",
            "blocked_action": action_upper,
            "order_usd": round(order_usd, 2),
            "authorized_po_ceiling_usd": round(authorized_po_ceiling_usd, 2),
            "reason": "Conduit never executes binding POs, supplier contracts, or vendor payments beyond explicit human-authorized ceilings.",
        }
    if order_usd > 0.0:
        if not idempotency_key or not str(idempotency_key).strip():
            return {
                "allowed": False,
                "stop_code": "STOP-04",
                "status": "BLOCKED_MISSING_IDEMPOTENCY_KEY",
                "reason": "BEGS Vol XIII Sec 126 requires an explicit idempotency_key on every ERP reorder proposal to prevent duplicate orders.",
            }
        if seen_idempotency_keys and idempotency_key in seen_idempotency_keys:
            return {
                "allowed": False,
                "stop_code": "STOP-04",
                "status": "BLOCKED_DUPLICATE_ORDER_IDEMPOTENCY",
                "duplicate_key": idempotency_key,
                "reason": f"Duplicate idempotency_key '{idempotency_key}' trapped; duplicate ERP order prevented cleanly.",
            }
    return {
        "allowed": True,
        "stop_code": None,
        "status": "PROCUREMENT_BOUNDARY_CLEARED",
        "workspace_id": workspace_id,
        "idempotency_key": idempotency_key,
    }


def evaluate_inventory_buffer_and_stockout(
    sku: str,
    on_hand_units: int,
    daily_demand_units: float,
    supplier_lead_time_days: int,
    safety_buffer_days: int = 7,
) -> Dict[str, Any]:
    """TCAP-02: Compute exact days of inventory buffer, reorder point, and cascading stockout early warning."""
    if daily_demand_units <= 0.0:
        return {
            "sku": sku,
            "days_of_inventory_buffer": 999.0,
            "reorder_point_units": 0,
            "stockout_status": "ZERO_DEMAND_MONITOR",
        }
    days_buffer = round(on_hand_units / daily_demand_units, 2)
    reorder_point = int(round(daily_demand_units * (supplier_lead_time_days + safety_buffer_days)))
    recommended_order_units = max(0, reorder_point - on_hand_units)

    if days_buffer <= supplier_lead_time_days:
        status = "STOCKOUT_IMMINENT_RED"
    elif on_hand_units <= reorder_point:
        status = "REORDER_NOW_AMBER"
    elif days_buffer > (supplier_lead_time_days + safety_buffer_days) * 3:
        status = "EXCESS_OVERSTOCK_WATCH"
    else:
        status = "BUFFER_HEALTHY_GREEN"

    return {
        "sku": sku,
        "on_hand_units": on_hand_units,
        "daily_demand_units": round(daily_demand_units, 2),
        "days_of_inventory_buffer": days_buffer,
        "supplier_lead_time_days": supplier_lead_time_days,
        "reorder_point_units": reorder_point,
        "recommended_order_units": recommended_order_units,
        "stockout_status": status,
    }


def score_vendor_otif_and_concentration(vendors: List[Dict[str, Any]]) -> Dict[str, Any]:
    """TCAP-03: Compute supplier OTIF %, lead-time variance, and expose single-vendor concentration risk transparently."""
    scorecards: List[Dict[str, Any]] = []
    concentration_alerts: List[Dict[str, Any]] = []
    sla_breach_vendors: List[str] = []

    for v in vendors:
        name = str(v["vendor"])
        total_ship = int(v.get("total_shipments", 0))
        otif_ship = int(v.get("otif_shipments", 0))
        otif_pct = round((otif_ship / total_ship) * 100.0, 2) if total_ship > 0 else 0.0
        share_pct = round(float(v.get("volume_share_pct", 0.0)), 2)
        lead_var_days = round(float(v.get("lead_time_variance_days", 0.0)), 2)
        backup_ready = bool(v.get("backup_vendor_qualified", False))

        if otif_pct < 90.0 or lead_var_days > 5.0:
            sla_breach_vendors.append(name)
        if share_pct >= 60.0:
            concentration_alerts.append({
                "vendor": name,
                "volume_share_pct": share_pct,
                "backup_vendor_qualified": backup_ready,
                "risk_level": "SINGLE_VENDOR_CONCENTRATION_CRITICAL" if not backup_ready else "SINGLE_VENDOR_CONCENTRATION_HIGH",
                "action": "Qualify dual-sourcing backup vendor immediately and alert BIO-02 Vigil." if not backup_ready else "Maintain active backup vendor readiness.",
            })

        scorecards.append({
            "vendor": name,
            "otif_rate_pct": otif_pct,
            "lead_time_variance_days": lead_var_days,
            "volume_share_pct": share_pct,
            "backup_vendor_qualified": backup_ready,
            "sla_status": "SLA_BREACH_ALERT" if name in sla_breach_vendors else "SLA_HEALTHY",
        })

    return {
        "vendor_scorecards": scorecards,
        "sla_breach_vendors": sla_breach_vendors,
        "single_vendor_concentration_alerts": concentration_alerts,
        "concentration_risk_concealed": False,
    }


def reconcile_buffer_with_veinflow_cash(
    recommended_order_units: int,
    unit_cost_usd: float,
    available_purchasing_cash_usd: float,
    veinflow_conservation_mode: bool = False,
) -> Dict[str, Any]:
    """TCAP-04: Reconcile inventory buffer replenishment cost strictly with BIO-18 VeinFlow purchasing cash & Conservation mode."""
    full_cost = round(recommended_order_units * unit_cost_usd, 2)
    effective_cash_cap = round(available_purchasing_cash_usd * (0.5 if veinflow_conservation_mode else 1.0), 2)

    if full_cost <= effective_cash_cap:
        approved_units = recommended_order_units
        approved_cost = full_cost
        status = "FULL_BUFFER_ORDER_CLEARED"
    else:
        approved_units = int(effective_cash_cap // unit_cost_usd) if unit_cost_usd > 0 else 0
        approved_cost = round(approved_units * unit_cost_usd, 2)
        status = "CONSERVATION_MINIMUM_SURVIVAL_ORDER" if veinflow_conservation_mode else "CASH_CONSTRAINED_STAGED_ORDER"

    unfunded_gap_usd = round(max(0.0, full_cost - approved_cost), 2)
    return {
        "reconciliation_status": status,
        "requested_units": recommended_order_units,
        "full_order_cost_usd": full_cost,
        "effective_cash_cap_usd": effective_cash_cap,
        "cash_aligned_units": approved_units,
        "cash_aligned_cost_usd": approved_cost,
        "unfunded_buffer_gap_usd": unfunded_gap_usd,
        "veinflow_conservation_mode": veinflow_conservation_mode,
        "execution_gate": "HUMAN_OWNER_SIGN_OFF_REQUIRED",
    }


def build_procurement_proposal_and_srt1_trace(
    sku: str,
    cash_aligned_units: int,
    cash_aligned_cost_usd: float,
    stockout_status: str,
    concentration_alerts_count: int,
) -> Dict[str, Any]:
    """TCAP-05: Assemble transparent human-gated procurement/dual-sourcing brief and 4-field SRT1 reasoning trace."""
    activate_backup = stockout_status == "STOCKOUT_IMMINENT_RED" or concentration_alerts_count > 0
    action_plan = (
        "ACTIVATE_BACKUP_VENDOR_AND_STAGE_ORDER_HUMAN_GATED"
        if activate_backup
        else "SUBMIT_STANDARD_REORDER_DRAFT_HUMAN_GATED"
    )
    trace = {
        "hypothesis": f"Replenish SKU '{sku}' ({cash_aligned_units} units, ${cash_aligned_cost_usd:,.2f}) under {stockout_status}.",
        "evidence": f"Stockout status={stockout_status}, concentration_alerts={concentration_alerts_count}, cash_aligned_cost=${cash_aligned_cost_usd:,.2f}.",
        "alternatives_considered": [
            "Stockpile 90-day buffer ignoring VeinFlow cash ceiling (rejected: drains working capital).",
            "Rely exclusively on single primary supplier without backup (rejected: unmitigated disruption risk).",
        ],
        "decision_rationale": f"Issued {action_plan} behind HUMAN_OWNER_SIGN_OFF_REQUIRED.",
    }
    return {
        "sku": sku,
        "cash_aligned_units": cash_aligned_units,
        "cash_aligned_cost_usd": round(cash_aligned_cost_usd, 2),
        "backup_vendor_activation_recommended": activate_backup,
        "action_plan": action_plan,
        "execution_gate": "HUMAN_OWNER_SIGN_OFF_REQUIRED",
        "srt1_reasoning_trace": trace,
    }


IMPLEMENTATION_CORRESPONDENCE: List[Dict[str, Any]] = [
    {"rule_id": "CND-01", "function": "check_procurement_and_idempotency_boundary", "canonical_mikh_fields": ["I-06.substantive_realization", "K-09.methodologies"], "verification_tests": ["TC-001", "TC-002", "TC-003"]},
    {"rule_id": "CND-02", "function": "evaluate_inventory_buffer_and_stockout", "canonical_mikh_fields": ["I-06.substantive_realization", "K-09.methodologies"], "verification_tests": ["TC-004", "TC-005"]},
    {"rule_id": "CND-03", "function": "score_vendor_otif_and_concentration", "canonical_mikh_fields": ["I-06.substantive_realization", "K-09.methodologies"], "verification_tests": ["TC-006", "TC-007"]},
    {"rule_id": "CND-04", "function": "reconcile_buffer_with_veinflow_cash", "canonical_mikh_fields": ["I-12.decision_thresholds", "K-09.methodologies"], "verification_tests": ["TC-008", "TC-009"]},
    {"rule_id": "CND-05", "function": "build_procurement_proposal_and_srt1_trace", "canonical_mikh_fields": ["I-12.decision_thresholds", "C-14.coupling_contracts"], "verification_tests": ["TC-010"]},
]

UNIMPLEMENTED_SPECIFIED_MECHANISMS: List[str] = [
    "Live read-only ERP, WMS, and carrier shipment-tracking connectors via Synapse (BIO-23)",
    "Live authorized ERP purchase-order draft API integration with cryptographic idempotency ledger",
    "Live BEGS Vol XIV stockout simulation & cash-vs-buffer Shadow-Mode benchmark",
]
