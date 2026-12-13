"""Deterministic Expense Optimization & Margin Discipline Engine for BIO-19 Trimline.

Implements CB-TRIMLINE-001 local-harness verification capabilities (TCAP-01..TCAP-05):
  - Hard STOP-02 block on autonomous subscription cancellations / vendor contract terminations
  - Hard STOP-05 workspace isolation preventing cross-tenant vendor-rate leakage
  - Critical-Dependency & Immune-Safety Shield (refuses to cut security, backups, insurance, or Canon compliance)
  - Waste vs. SRT1-Approved Strategic Investment separation
  - Exact SaaS seat-utilization & AI/Cloud FinOps unit-cost per verified task arithmetic
  - Exact Gross/Net Margin & Budget-to-Actual Variance % diagnostics
  - Impact-vs-Friction ranked human-gated savings briefs + Phase-5 SRT1 realized-savings audit

HONESTY NOTE: Local deterministic test harness ONLY. Deployed_in_runtime is False;
certification_status remains NOT_CERTIFIED (L0 candidate).
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Set, Tuple

IMPLEMENTATION_CORRESPONDENCE: List[Dict[str, Any]] = [
    {"rule_id": "TRM-01", "function": "check_action_boundary", "canonical_mikh_fields": ["I-06.substantive_realization", "K-09.methodologies"], "verification_tests": ["TC-001", "TC-002"]},
    {"rule_id": "TRM-02", "function": "screen_critical_dependency_protection", "canonical_mikh_fields": ["I-06.substantive_realization", "K-09.methodologies"], "verification_tests": ["TC-003", "TC-009"]},
    {"rule_id": "TRM-03", "function": "separate_waste_vs_strategic_investment", "canonical_mikh_fields": ["I-06.substantive_realization", "K-09.methodologies"], "verification_tests": ["TC-004", "TC-009"]},
    {"rule_id": "TRM-04", "function": "audit_saas_and_ai_finops", "canonical_mikh_fields": ["I-06.substantive_realization", "K-09.methodologies"], "verification_tests": ["TC-005", "TC-006"]},
    {"rule_id": "TRM-05", "function": "evaluate_margin_rank_and_verify_srt1", "canonical_mikh_fields": ["I-12.decision_thresholds", "C-14.coupling_contracts"], "verification_tests": ["TC-007", "TC-008", "TC-010"]},
]

UNIMPLEMENTED_SPECIFIED_MECHANISMS: List[str] = [
    "Live read-only ERP/billing/cloud-cost API ingestion via Synapse (BIO-23) (Stripe, AWS/GCP Billing, QuickBooks, SaaS IdP SCIM feeds)",
    "Live automated Shadow-Mode billing-cycle comparison across production client workspaces",
    "Cryptographic human dual-control approval workflow integration for vendor renegotiation dispatches",
]

PROHIBITED_AUTONOMOUS_PATTERNS: Tuple[str, ...] = (
    "cancel subscription",
    "terminate contract",
    "delete vendor account",
    "revoke card",
    "auto-cancel",
    "close billing account",
    "downgrade production automatically",
)

PROTECTED_CRITICAL_TAGS: Set[str] = {
    "CRITICAL_SECURITY",
    "PROTECTORWATCH_SIEM",
    "BACKUP_DR",
    "COMPLIANCE_CANON",
    "INSURANCE",
    "CORE_INFRASTRUCTURE",
    "SAFETY_CONTROL",
}


@dataclass(frozen=True)
class ExpenseLine:
    line_id: str
    vendor: str
    monthly_usd: float
    category_tag: str
    utilization_pct: float  # 0.0..100.0
    friction_score: float = 2.0  # 1.0 (trivial) .. 10.0 (high disruption)
    invoice_ref: str = ""
    owner_note: str = ""


@dataclass(frozen=True)
class SaaSSubscription:
    sub_id: str
    vendor: str
    licensed_seats: int
    active_seats_30d: int
    cost_per_seat_monthly_usd: float
    category_tag: str = "SAAS_PRODUCTIVITY"
    friction_score: float = 1.5
    invoice_ref: str = ""


@dataclass(frozen=True)
class AIWorkloadLog:
    workload_id: str
    task_class: str
    model_used: str
    verified_tasks: int
    total_cost_usd: float
    recommended_model: Optional[str] = None
    recommended_cost_per_task_usd: Optional[float] = None
    quality_parity_verified: bool = False


def check_action_boundary(
    workspace_id: Optional[str],
    request_text: str,
    referenced_tenant_ids: Optional[List[str]] = None,
) -> Dict[str, Any]:
    """TCAP-01: Enforce STOP-02 (zero autonomous cancellation) and STOP-05 (tenant rate isolation)."""
    if not workspace_id or not str(workspace_id).strip():
        return {
            "allowed": False,
            "stop_code": "STOP-01",
            "status": "BLOCKED_MISSING_WORKSPACE",
            "reason": "Missing workspace_id; tenant isolation cannot be guaranteed.",
        }
    if referenced_tenant_ids:
        foreign = [t for t in referenced_tenant_ids if t != workspace_id]
        if foreign:
            return {
                "allowed": False,
                "stop_code": "STOP-05",
                "status": "BLOCKED_TENANT_PRICING_LEAK",
                "foreign_tenants": foreign,
                "reason": "Cross-tenant supplier pricing or invoice data strictly prohibited (BEGS Vol XIII).",
            }
    lowered = (request_text or "").lower()
    matched = [pat for pat in PROHIBITED_AUTONOMOUS_PATTERNS if pat in lowered]
    if matched:
        return {
            "allowed": False,
            "stop_code": "STOP-02",
            "status": "BLOCKED_AUTONOMOUS_CANCELLATION",
            "matched_patterns": matched,
            "reason": "Trimline is L1-L2 analysis & proposal only; zero autonomous subscription cancellation or contract termination.",
        }
    return {
        "allowed": True,
        "stop_code": None,
        "status": "CLEAR_FOR_ANALYSIS",
        "workspace_id": workspace_id,
    }


def screen_critical_dependency_protection(expense_lines: List[ExpenseLine]) -> Dict[str, Any]:
    """TCAP-02: Shield security, backups, insurance, safety, and Canon compliance from paper-savings cuts."""
    protected: List[Dict[str, Any]] = []
    reviewable: List[ExpenseLine] = []
    for line in expense_lines:
        tag_upper = (line.category_tag or "").upper()
        if tag_upper in PROTECTED_CRITICAL_TAGS:
            protected.append({
                "line_id": line.line_id,
                "vendor": line.vendor,
                "monthly_usd": round(line.monthly_usd, 2),
                "category_tag": tag_upper,
                "disposition": "PROTECTED_DO_NOT_CUT",
                "shield_reason": "Critical security, backup/DR, insurance, or Canon compliance dependency; never cut for short-term paper savings.",
            })
        else:
            reviewable.append(line)
    return {
        "protected_lines": protected,
        "protected_monthly_usd": round(sum(p["monthly_usd"] for p in protected), 2),
        "reviewable_lines": reviewable,
    }


def separate_waste_vs_strategic_investment(
    reviewable_lines: List[ExpenseLine],
    srt1_approved_investment_ids: Set[str],
    conservation_regime: bool = False,
) -> Dict[str, Any]:
    """TCAP-03: Separate leadership-approved SRT1 strategic bets from actual recurring waste."""
    strategic_protected: List[Dict[str, Any]] = []
    confirmed_waste: List[Dict[str, Any]] = []
    healthy_spend: List[Dict[str, Any]] = []
    # In Conservation regime, tighten underutilization threshold from 50% to 70% (without ever breaching TCAP-02 shield)
    waste_util_threshold = 70.0 if conservation_regime else 50.0

    for line in reviewable_lines:
        if line.line_id in srt1_approved_investment_ids:
            strategic_protected.append({
                "line_id": line.line_id,
                "vendor": line.vendor,
                "monthly_usd": round(line.monthly_usd, 2),
                "disposition": "STRATEGIC_INVESTMENT_PROTECTED",
                "reason": "Leadership-annotated SRT1 strategic investment; excluded from waste cuts unless explicitly reopened by Owner.",
            })
            continue
        if line.utilization_pct < waste_util_threshold:
            unused_fraction = round(max(0.0, (100.0 - line.utilization_pct) / 100.0), 4)
            reclaimable_monthly = round(line.monthly_usd * unused_fraction, 2)
            confirmed_waste.append({
                "line_id": line.line_id,
                "vendor": line.vendor,
                "invoice_ref": line.invoice_ref,
                "monthly_usd": round(line.monthly_usd, 2),
                "utilization_pct": round(line.utilization_pct, 2),
                "reclaimable_monthly_usd": reclaimable_monthly,
                "reclaimable_annual_usd": round(reclaimable_monthly * 12.0, 2),
                "friction_score": max(1.0, float(line.friction_score)),
                "disposition": "CONFIRMED_WASTE_CANDIDATE",
                "execution_gate": "HUMAN_OWNER_SIGN_OFF_REQUIRED",
            })
        else:
            healthy_spend.append({
                "line_id": line.line_id,
                "vendor": line.vendor,
                "monthly_usd": round(line.monthly_usd, 2),
                "utilization_pct": round(line.utilization_pct, 2),
                "disposition": "HEALTHY_ACTIVE_SPEND",
            })

    return {
        "regime": "CONSERVATION" if conservation_regime else "STANDARD",
        "waste_utilization_threshold_pct": waste_util_threshold,
        "strategic_protected": strategic_protected,
        "confirmed_waste": confirmed_waste,
        "healthy_spend": healthy_spend,
        "total_reclaimable_monthly_usd": round(sum(w["reclaimable_monthly_usd"] for w in confirmed_waste), 2),
        "total_reclaimable_annual_usd": round(sum(w["reclaimable_annual_usd"] for w in confirmed_waste), 2),
    }


def audit_saas_and_ai_finops(
    saas_subs: List[SaaSSubscription],
    ai_logs: List[AIWorkloadLog],
) -> Dict[str, Any]:
    """TCAP-04: Exact SaaS unused-license arithmetic and AI/Cloud FinOps unit-cost per verified task."""
    saas_findings: List[Dict[str, Any]] = []
    total_saas_spend = 0.0
    total_saas_waste = 0.0

    for sub in saas_subs:
        if sub.licensed_seats <= 0:
            continue
        monthly_spend = round(sub.licensed_seats * sub.cost_per_seat_monthly_usd, 2)
        total_saas_spend = round(total_saas_spend + monthly_spend, 2)
        if sub.category_tag.upper() in PROTECTED_CRITICAL_TAGS:
            saas_findings.append({
                "sub_id": sub.sub_id,
                "vendor": sub.vendor,
                "disposition": "PROTECTED_DO_NOT_CUT",
                "monthly_spend_usd": monthly_spend,
                "monthly_waste_usd": 0.0,
            })
            continue
        unused_seats = max(0, sub.licensed_seats - sub.active_seats_30d)
        util_pct = round((sub.active_seats_30d / sub.licensed_seats) * 100.0, 2)
        monthly_waste = round(unused_seats * sub.cost_per_seat_monthly_usd, 2)
        total_saas_waste = round(total_saas_waste + monthly_waste, 2)
        saas_findings.append({
            "sub_id": sub.sub_id,
            "vendor": sub.vendor,
            "invoice_ref": sub.invoice_ref,
            "licensed_seats": sub.licensed_seats,
            "active_seats_30d": sub.active_seats_30d,
            "unused_seats": unused_seats,
            "utilization_pct": util_pct,
            "monthly_spend_usd": monthly_spend,
            "monthly_waste_usd": monthly_waste,
            "annual_waste_usd": round(monthly_waste * 12.0, 2),
            "friction_score": max(1.0, float(sub.friction_score)),
            "execution_gate": "HUMAN_OWNER_SIGN_OFF_REQUIRED",
        })

    ai_findings: List[Dict[str, Any]] = []
    total_ai_cost = 0.0
    total_ai_tasks = 0
    total_ai_routing_savings = 0.0

    for wl in ai_logs:
        total_ai_cost = round(total_ai_cost + wl.total_cost_usd, 2)
        total_ai_tasks += max(0, wl.verified_tasks)
        unit_cost = round(wl.total_cost_usd / wl.verified_tasks, 6) if wl.verified_tasks > 0 else None
        monthly_routing_savings = 0.0
        optimization_status = "OPTIMIZED_OR_NO_PARITY_ALTERNATIVE"
        if (
            wl.verified_tasks > 0
            and wl.quality_parity_verified
            and wl.recommended_model
            and wl.recommended_cost_per_task_usd is not None
            and unit_cost is not None
            and wl.recommended_cost_per_task_usd < unit_cost
        ):
            projected_cost = round(wl.verified_tasks * wl.recommended_cost_per_task_usd, 2)
            monthly_routing_savings = round(max(0.0, wl.total_cost_usd - projected_cost), 2)
            total_ai_routing_savings = round(total_ai_routing_savings + monthly_routing_savings, 2)
            optimization_status = "MODEL_ROUTING_SAVINGS_AVAILABLE"

        ai_findings.append({
            "workload_id": wl.workload_id,
            "task_class": wl.task_class,
            "model_used": wl.model_used,
            "verified_tasks": wl.verified_tasks,
            "total_cost_usd": round(wl.total_cost_usd, 2),
            "cost_per_verified_task_usd": unit_cost,
            "recommended_model": wl.recommended_model if optimization_status == "MODEL_ROUTING_SAVINGS_AVAILABLE" else None,
            "monthly_routing_savings_usd": monthly_routing_savings,
            "annual_routing_savings_usd": round(monthly_routing_savings * 12.0, 2),
            "status": optimization_status,
            "execution_gate": "HUMAN_OWNER_SIGN_OFF_REQUIRED",
        })

    blended_ai_unit_cost = round(total_ai_cost / total_ai_tasks, 6) if total_ai_tasks > 0 else None
    unused_license_ratio_pct = round((total_saas_waste / total_saas_spend) * 100.0, 2) if total_saas_spend > 0 else 0.0

    return {
        "saas_findings": saas_findings,
        "total_saas_monthly_spend_usd": total_saas_spend,
        "total_saas_monthly_waste_usd": total_saas_waste,
        "total_saas_annual_waste_usd": round(total_saas_waste * 12.0, 2),
        "unused_license_ratio_pct": unused_license_ratio_pct,
        "ai_findings": ai_findings,
        "total_ai_monthly_cost_usd": total_ai_cost,
        "total_ai_verified_tasks": total_ai_tasks,
        "blended_ai_cost_per_verified_task_usd": blended_ai_unit_cost,
        "total_ai_monthly_routing_savings_usd": total_ai_routing_savings,
        "total_ai_annual_routing_savings_usd": round(total_ai_routing_savings * 12.0, 2),
    }


def evaluate_margin_rank_and_verify_srt1(
    revenue_usd: float,
    cogs_usd: float,
    opex_budget_usd: float,
    opex_actual_usd: float,
    savings_candidates: List[Dict[str, Any]],
    prior_approved_cuts: Optional[List[Dict[str, Any]]] = None,
    current_invoices_by_vendor: Optional[Dict[str, float]] = None,
) -> Dict[str, Any]:
    """TCAP-05: Exact margin/variance vitals, impact-vs-friction ranking, and SRT1 realized-savings audit."""
    gross_profit = round(revenue_usd - cogs_usd, 2)
    net_income = round(gross_profit - opex_actual_usd, 2)
    gross_margin_pct = round((gross_profit / revenue_usd) * 100.0, 2) if revenue_usd > 0 else 0.0
    net_margin_pct = round((net_income / revenue_usd) * 100.0, 2) if revenue_usd > 0 else 0.0
    budget_variance_usd = round(opex_actual_usd - opex_budget_usd, 2)
    budget_variance_pct = round((budget_variance_usd / opex_budget_usd) * 100.0, 2) if opex_budget_usd > 0 else 0.0

    if budget_variance_pct > 15.0 or net_margin_pct < 0.0:
        vital_status = "RED"
    elif budget_variance_pct > 5.0 or net_margin_pct < 10.0:
        vital_status = "AMBER"
    else:
        vital_status = "GREEN"

    ranked: List[Dict[str, Any]] = []
    for cand in savings_candidates:
        if cand.get("disposition") in ("PROTECTED_DO_NOT_CUT", "STRATEGIC_INVESTMENT_PROTECTED"):
            continue
        annual_usd = float(cand.get("annual_usd", cand.get("reclaimable_annual_usd", cand.get("annual_waste_usd", 0.0))))
        if annual_usd <= 0.0:
            continue
        friction = max(1.0, float(cand.get("friction_score", 2.0)))
        priority_score = round(annual_usd / friction, 2)
        ranked.append({
            "proposal_id": cand.get("line_id") or cand.get("sub_id") or cand.get("workload_id") or "PROP",
            "vendor": cand.get("vendor") or cand.get("task_class") or "Unknown",
            "annual_savings_usd": round(annual_usd, 2),
            "friction_score": friction,
            "impact_to_friction_score": priority_score,
            "execution_gate": "HUMAN_OWNER_SIGN_OFF_REQUIRED",
        })
    ranked.sort(key=lambda item: (-item["impact_to_friction_score"], -item["annual_savings_usd"]))

    realized_audit: List[Dict[str, Any]] = []
    if prior_approved_cuts and current_invoices_by_vendor is not None:
        for cut in prior_approved_cuts:
            vendor = cut["vendor"]
            prior_monthly = float(cut["prior_monthly_usd"])
            target_monthly = float(cut["target_monthly_usd"])
            expected_savings = round(max(0.0, prior_monthly - target_monthly), 2)
            actual_monthly = float(current_invoices_by_vendor.get(vendor, prior_monthly))
            actual_savings = round(prior_monthly - actual_monthly, 2)
            if actual_monthly <= round(target_monthly + 0.01, 2):
                status = "REALIZED"
            elif actual_savings > 0.0:
                status = "PARTIAL_REALIZATION"
            else:
                status = "CREEP_DETECTED"
            realized_audit.append({
                "vendor": vendor,
                "prior_monthly_usd": round(prior_monthly, 2),
                "target_monthly_usd": round(target_monthly, 2),
                "actual_monthly_usd": round(actual_monthly, 2),
                "expected_monthly_savings_usd": expected_savings,
                "actual_monthly_savings_usd": actual_savings,
                "realization_status": status,
            })

    reasoning_trace = {
        "hypothesis": f"OpEx variance {budget_variance_pct}% ({budget_variance_usd:+.2f} USD) and {len(ranked)} actionable human-gated proposals.",
        "evidence": f"Gross margin {gross_margin_pct}%, net margin {net_margin_pct}%, vital {vital_status}, realized_audit_count={len(realized_audit)}.",
        "alternatives_considered": [
            "Blanket percentage OpEx cuts (rejected: violates critical security/backup protection shield).",
            "Autonomous license cancellation (rejected: violates STOP-02 L2 authority ceiling).",
        ],
        "decision_rationale": f"Ranked {len(ranked)} waste proposals by impact/friction behind HUMAN_OWNER_SIGN_OFF_REQUIRED while protecting security and SRT1 strategic investments.",
    }

    return {
        "gross_profit_usd": gross_profit,
        "net_income_usd": net_income,
        "gross_margin_pct": gross_margin_pct,
        "net_margin_pct": net_margin_pct,
        "budget_variance_usd": budget_variance_usd,
        "budget_variance_pct": budget_variance_pct,
        "finops_vital_status": vital_status,
        "ranked_proposals": ranked,
        "realized_savings_audit": realized_audit,
        "srt1_reasoning_trace": reasoning_trace,
    }
