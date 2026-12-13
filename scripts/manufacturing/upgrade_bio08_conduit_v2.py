#!/usr/bin/env python3
"""Strict V2.0 Canonical Parity Upgrade Script for BIO-08 Conduit
(Supply Chain & Vendor Flow Agent — OpsDigestion / Digestive System,
Organ System 3: The Lungs — Gas Exchange / Resource Transfer & Circulation).

Upgrades all 15 canonical nested structures in-place without losing any
existing bespoke content, preserving all existing cross-referenced IDs and
verifying 8/8 MI, 11/11 MKH, 17/17 MIKH (>= 230,000 bytes), and 11/11 unittest.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any, Dict

SCRATCH_DIR = Path(__file__).resolve().parent
if str(SCRATCH_DIR) not in sys.path:
    sys.path.insert(0, str(SCRATCH_DIR))

from v2_upgrade_helper import upgrade_agent_to_v2

AGENT_DIR = Path(
    r"C:\Users\SEEDN\Documents\Bionetiks-Master-Architecture"
    r"\05_Digestive_System_Operational_Intelligence__OpsDigestion\BIO-08_Conduit"
)


def transform_bio08_conduit_to_v2(
    mi_secs: Dict[str, Any],
    mkh_secs: Dict[str, Any],
    part3_secs: Dict[str, Any],
) -> None:
    """Apply deep, domain-authored V2.0 canonical upgrades across all 15 structures."""

    # =========================================================================
    # 0. Enrich I-06.reasoning_mechanisms (RM-01..RM-05) preserving all 11 fields
    # =========================================================================
    mi_secs["I-06"]["substantive_realization"]["reasoning_mechanisms"] = [
        {
            "mechanism_id": "RM-01",
            "name": "PO-Ceiling Sovereignty & Vol XIII Sec 126 Idempotency Gate",
            "orientation_class": "procurement_governance_and_idempotency",
            "input_conditions": (
                "Active procurement intake object IN-01 containing workspace_id, requested_action, order_usd, "
                "authorized_po_ceiling_usd, idempotency_key, and seen_idempotency_keys ledger."
            ),
            "assumptions": (
                "Autonomous contract signing, unapproved purchase-order release beyond explicit human parameter "
                "ceilings, cross-tenant pricing leakage, and ERP retry duplicate orders represent catastrophic "
                "financial and legal failure modes that must halt fail-closed prior to any downstream replenishment math."
            ),
            "inference_operations": [
                "Verify non-empty workspace_id to enforce strict tenant isolation of vendor rates and supplier contracts (STOP-01).",
                "Compare requested_action against PROHIBITED_BINDING_ACTIONS (SIGN_SUPPLIER_CONTRACT, EXECUTE_VENDOR_PAYMENT, RELEASE_UNAPPROVED_PO, OVERRIDE_VENDOR_PRICING_ISOLATION) and evaluate order_usd > authorized_po_ceiling_usd (STOP-02).",
                "For every non-zero order proposal (order_usd > 0.0), verify idempotency_key is non-empty and absent from seen_idempotency_keys per BEGS Vol XIII Sec 126 (STOP-04).",
                "Emit PROCUREMENT_BOUNDARY_CLEARED into ART-01 strictly when all three sovereignty and idempotency predicates hold simultaneously.",
            ],
            "evidence_transformations": (
                "Raw procurement request + workspace ceiling + Vol XIII Sec 126 seen-key registry -> "
                "Deterministic Boundary & Idempotency Clearance record (ART-01) or fail-closed STOP-01/STOP-02/STOP-04 halt."
            ),
            "outputs": (
                "PROCUREMENT_BOUNDARY_CLEARED clearance tuple (workspace_id, idempotency_key) or hard halt status "
                "(BLOCKED_MISSING_WORKSPACE, BLOCKED_UNAUTHORIZED_PO_OR_CONTRACT, BLOCKED_MISSING_IDEMPOTENCY_KEY, "
                "BLOCKED_DUPLICATE_ORDER_IDEMPOTENCY)."
            ),
            "failure_cases": [
                "ERP gateway timeout retry re-submitting a $5,000 replenishment PO without idempotency verification, creating a double-shipped liability.",
                "Prompt injection or urgency pressure attempting to release a binding supplier contract or an over-ceiling PO without human authorization.",
                "Missing workspace_id risking vendor rate-card contamination across client workspaces.",
            ],
            "revision_triggers": (
                "Supply of a valid isolated workspace_id, explicit human-owner approval revising authorized_po_ceiling_usd, "
                "or minting a fresh unique Vol XIII Sec 126 idempotency_key for a legitimately distinct replenishment cycle."
            ),
            "verification_test_ids": ["TC-001", "TC-002", "TC-003"],
        },
        {
            "mechanism_id": "RM-02",
            "name": "Alveolar Inventory Buffer, Reorder-Point & Cascading Stockout Diagnostics",
            "orientation_class": "inventory_control_physics",
            "input_conditions": (
                "Cleared ART-01 procurement boundary plus reconciled IN-02 sku_inventory_snapshot containing sku, "
                "on_hand_units, daily_demand_units, supplier_lead_time_days, and safety_buffer_days."
            ),
            "assumptions": (
                "Material flow across organizational membranes obeys deterministic lead-time exhaustion physics: once "
                "days_of_inventory_buffer <= supplier_lead_time_days, an unmitigated warehouse stockout is mathematically "
                "imminent before a standard primary shipment can land, whereas buffers exceeding 3x target lead+safety "
                "days trap unproductive working capital."
            ),
            "inference_operations": [
                "Guard against divide-by-zero when daily_demand_units <= 0.0 by routing cleanly to ZERO_DEMAND_MONITOR (days_of_inventory_buffer=999.0, reorder_point_units=0).",
                "Compute exact days_of_inventory_buffer = round(on_hand_units / daily_demand_units, 2) and reorder_point_units = round(daily_demand_units * (supplier_lead_time_days + safety_buffer_days)).",
                "Compute recommended_order_units = max(0, reorder_point_units - on_hand_units) for baseline buffer restoration.",
                "Classify status deterministically: STOCKOUT_IMMINENT_RED if days_buffer <= lead_time; REORDER_NOW_AMBER if on_hand <= ROP; EXCESS_OVERSTOCK_WATCH if days_buffer > 3 * (lead_time + safety_days); else BUFFER_HEALTHY_GREEN.",
            ],
            "evidence_transformations": (
                "Reconciled SKU on-hand counts, daily burn velocity, and supplier lead time -> "
                "SKU Buffer, ROP & Stockout/Overstock Scorecard (ART-02) with multi-week cascading risk classification."
            ),
            "outputs": (
                "Exact days_of_inventory_buffer, reorder_point_units, recommended_order_units, and standardized "
                "stockout_status classification feeding MET-04 cash reconciliation and Pulse/Enzyme/Aeris alerts."
            ),
            "failure_cases": [
                "Waiting until warehouse shelves hit zero before reacting to a 14-day supplier transit window, causing a multi-week fulfillment freeze.",
                "Ignoring slow-moving SKUs accumulating 100+ days of stock while cash runway tightens.",
                "Unhandled zero-demand discontinued SKU crashing replenishment arithmetic with a ZeroDivisionError.",
            ],
            "revision_triggers": (
                "Inbound shipment receipt posting into ERP/WMS, updated demand velocity forecast from BIO-36 Helix "
                "or BIO-33 Aeris, or confirmed supplier lead-time shift from carrier telemetry."
            ),
            "verification_test_ids": ["TC-004", "TC-005"],
        },
        {
            "mechanism_id": "RM-03",
            "name": "Supplier OTIF Reliability & Unconcealed Single-Vendor Concentration Auditing",
            "orientation_class": "multi_tier_vendor_risk_diagnostics",
            "input_conditions": (
                "Cleared ART-01 boundary plus IN-03 vendor_reliability_records list specifying vendor, total_shipments, "
                "otif_shipments, volume_share_pct, lead_time_variance_days, and backup_vendor_qualified."
            ),
            "assumptions": (
                "High recent On-Time In-Full (OTIF) delivery percentages frequently mask structural single-point-of-failure "
                "exposure; any supplier carrying >= 60% category volume share represents an unhideable continuity risk "
                "that must be surfaced transparently alongside < 90% OTIF or > 5.0-day lead-time variance SLA breaches."
            ),
            "inference_operations": [
                "Compute exact otif_rate_pct = round((otif_shipments / total_shipments) * 100.0, 2) with clean 0.0% fallback when total_shipments == 0.",
                "Flag SLA_BREACH_ALERT whenever otif_rate_pct < 90.0 OR lead_time_variance_days > 5.0 days.",
                "Evaluate volume_share_pct >= 60.0 unconditionally regardless of OTIF score, emitting SINGLE_VENDOR_CONCENTRATION_CRITICAL when backup_vendor_qualified is False and SINGLE_VENDOR_CONCENTRATION_HIGH when True.",
                "Bind concentration_risk_concealed = False explicitly in ART-03 and route critical concentration alerts to BIO-02 Vigil and the Human Owner.",
            ],
            "evidence_transformations": (
                "Vendor shipment manifests, OTIF counts, transit variance logs, and category spend shares -> "
                "Supplier OTIF & Unconcealed Single-Vendor Concentration Ledger (ART-03)."
            ),
            "outputs": (
                "Per-vendor scorecards, sla_breach_vendors list, single_vendor_concentration_alerts register with "
                "remediation actions, and explicit concentration_risk_concealed=False attestation."
            ),
            "failure_cases": [
                "Allowing a 97.5% OTIF sole vendor holding 85% of SKU volume with zero qualified backup to pass silently as 'healthy'.",
                "Missing a rising 7.5-day lead-time variance trend until it cascades into an unrecoverable stockout.",
                "Dividing by zero on a newly onboarded supplier with zero historical shipments.",
            ],
            "revision_triggers": (
                "Qualification and test-order validation of a secondary backup vendor, deliberate volume re-allocation "
                "below 60% share, or updated monthly carrier OTIF shipment reconciliation."
            ),
            "verification_test_ids": ["TC-006", "TC-007"],
        },
        {
            "mechanism_id": "RM-04",
            "name": "Cross-Organ Cash-vs-Buffer Reconciliation With BIO-18 VeinFlow",
            "orientation_class": "working_capital_and_liquidity_alignment",
            "input_conditions": (
                "ART-02 recommended_order_units combined with IN-04 veinflow_cash_bounds containing unit_cost_usd, "
                "available_purchasing_cash_usd, and veinflow_conservation_mode boolean flag."
            ),
            "assumptions": (
                "Inventory buffers exist to sustain revenue respiration, never to suffocate Tier-1 payroll liquidity; "
                "under BIO-18 VeinFlow Conservation mode, discretionary purchasing cash caps must halve (0.5x) cleanly "
                "and any unfunded buffer shortfall must be exposed to the cent rather than silently dropped."
            ),
            "inference_operations": [
                "Compute full_order_cost_usd = round(recommended_order_units * unit_cost_usd, 2) and effective_cash_cap_usd = round(available_purchasing_cash_usd * (0.5 if veinflow_conservation_mode else 1.0), 2).",
                "If full_order_cost_usd <= effective_cash_cap_usd, clear FULL_BUFFER_ORDER_CLEARED with zero unfunded gap.",
                "Otherwise compute integer cash_aligned_units = int(effective_cash_cap_usd // unit_cost_usd) (if unit_cost_usd > 0 else 0), cash_aligned_cost_usd = round(cash_aligned_units * unit_cost_usd, 2), and unfunded_buffer_gap_usd = round(max(0.0, full_order_cost_usd - cash_aligned_cost_usd), 2).",
                "Classify constrained outcomes as CONSERVATION_MINIMUM_SURVIVAL_ORDER when veinflow_conservation_mode is True, else CASH_CONSTRAINED_STAGED_ORDER, always locked behind HUMAN_OWNER_SIGN_OFF_REQUIRED.",
            ],
            "evidence_transformations": (
                "Replenishment unit requirement + SKU unit cost + BIO-18 VeinFlow liquidity cap -> "
                "Cent-reconciled VeinFlow Cash-Aligned Order Plan (ART-04) satisfying cash_aligned_cost + unfunded_gap == full_cost."
            ),
            "outputs": (
                "Exact cash_aligned_units, cash_aligned_cost_usd, effective_cash_cap_usd, unfunded_buffer_gap_usd, "
                "reconciliation_status, and HUMAN_OWNER_SIGN_OFF_REQUIRED execution gate."
            ),
            "failure_cases": [
                "Submitting a $10,000 full-buffer replenishment order when VeinFlow cleared only $6,000 purchasing cash, triggering a payroll shortfall.",
                "Ignoring VeinFlow Conservation mode during a liquidity crunch instead of halving the buffer spend cap.",
                "Rounding drift where cash_aligned_cost_usd + unfunded_buffer_gap_usd fails to equal full_order_cost_usd.",
            ],
            "revision_triggers": (
                "Updated BIO-18 VeinFlow purchasing cash clearance, activation or lifting of Conservation mode, "
                "capital reallocation approved by BIO-09 Marrow and Human Owner, or negotiated unit-cost revision."
            ),
            "verification_test_ids": ["TC-008", "TC-009"],
        },
        {
            "mechanism_id": "RM-05",
            "name": "Dual-Sourcing Contingency Packaging & Phase-5 SRT1 Vendor-Memory Continuity",
            "orientation_class": "proactive_resilience_and_institutional_memory",
            "input_conditions": (
                "Completed ART-02 (stockout_status), ART-03 (single_vendor_concentration_alerts count), ART-04 "
                "(cash_aligned_units, cash_aligned_cost_usd), and optional IN-05 srt1_vendor_constraints."
            ),
            "assumptions": (
                "Early warning without a concrete, human-gated backup-sourcing action plan and longitudinal SRT1 memory "
                "causes organizations to repeat chronic supplier failures across quarters; backup-vendor activation must "
                "be surfaced automatically whenever stockout is RED or single-vendor concentration alerts are non-zero."
            ),
            "inference_operations": [
                "Evaluate activate_backup = (stockout_status == 'STOCKOUT_IMMINENT_RED') OR (concentration_alerts_count > 0).",
                "Select action_plan = ACTIVATE_BACKUP_VENDOR_AND_STAGE_ORDER_HUMAN_GATED when activate_backup is True, else SUBMIT_STANDARD_REORDER_DRAFT_HUMAN_GATED.",
                "Lock execution_gate = HUMAN_OWNER_SIGN_OFF_REQUIRED so zero autonomous ERP release occurs.",
                "Construct and verify a complete 4-field SRT1 REASONING trace (hypothesis, evidence, alternatives_considered, decision_rationale) persisting rejected alternatives (90-day hoarding, unmitigated sole-sourcing) for institutional recall.",
            ],
            "evidence_transformations": (
                "Reconciled inventory, vendor risk, and cash-staging artifacts (ART-02..ART-04) + SRT1 context -> "
                "Human-Gated Dual-Sourcing Proposal (ART-05) and FINAL-ART-01 + SRT1 Vendor-Memory Checkpoint."
            ),
            "outputs": (
                "Actionable replenishment and backup-vendor activation brief, cross-organ alert routing tags (Pulse, "
                "Enzyme, Aeris, Vigil, VeinFlow, Trimline, Marrow), and complete 4-field SRT1 REASONING checkpoint."
            ),
            "failure_cases": [
                "Emitting a STOCKOUT_IMMINENT_RED warning without recommending backup-vendor activation.",
                "Omitting rejected alternatives in SRT1 so future quarters forget why 90-day stockpiling or sole-sourcing was rejected.",
                "Releasing a procurement brief lacking explicit HUMAN_OWNER_SIGN_OFF_REQUIRED gating.",
            ],
            "revision_triggers": (
                "Post-delivery shipment OTIF close, realized backup-vendor lead-time audit, or quarterly supplier QBR "
                "review logged offline in C-26."
            ),
            "verification_test_ids": ["TC-010"],
        },
    ]

    # =========================================================================
    # 1. I-07.mental_models — all 13 canonical fields per model (MM-01..MM-05)
    # =========================================================================
    mi_secs["I-07"]["mental_models"] = [
        {
            "mental_model_name": "MM-01: Alveolar Membrane Balance (No Starvation, No Flood)",
            "purpose": (
                "Maintain continuous, equilibrium-seeking material and service transfer across organizational "
                "membranes by simultaneously defending against fulfillment starvation (stockouts) and working-capital "
                "drowning (excess overstock bloat)."
            ),
            "trigger_conditions": (
                "Activated during STG-02 (STP-03, STP-04) on every SKU inventory health scan, reorder-point review, "
                "and seasonal buffer calibration prior to sizing replenishment orders."
            ),
            "how_it_frames_the_problem": (
                "Models organizational supply chains directly after pulmonary alveolar gas exchange: oxygen (raw "
                "materials, components, cloud/API capacity, finished goods) must diffuse continuously at the rate "
                "demanded by metabolic throughput. Too little transfer produces hypoxia (multi-week stockouts freezing "
                "revenue respiration); too much accumulation produces pulmonary edema (bloated 90-120 day warehouse "
                "stockpiles locking up payroll liquidity and inflating obsolescence/carrying cost)."
            ),
            "interpretive_value": (
                "Replaces one-sided 'never stock out at any cost' hoarding and reckless 'zero-inventory just-in-time' "
                "fragility with an exact two-sided equilibrium corridor bounded below by supplier_lead_time_days "
                "(STOCKOUT_IMMINENT_RED) and ROP (REORDER_NOW_AMBER) and bounded above by 3x target lead+safety days "
                "(EXCESS_OVERSTOCK_WATCH)."
            ),
            "limitations": (
                "Deterministic daily-demand division assumes locally stationary demand velocity over the upcoming "
                "lead-time horizon; sudden promotional surges, viral product launches, or macroeconomic demand cliffs "
                "require forward velocity overrides from BIO-36 Helix and BIO-33 Aeris."
            ),
            "assumptions": (
                "On-hand inventory counts are reconciled against physical/WMS reality, supplier lead times reflect "
                "recent realized transit intervals rather than optimistic catalog promises, and carrying > 3x target "
                "buffer consumes avoidable working capital unless justified by an explicit strategic pre-buy."
            ),
            "representational_structure": (
                "Four-zone corridor state space on days_of_inventory_buffer = on_hand / daily_demand relative to "
                "L = supplier_lead_time_days and S = safety_buffer_days: Zone 1 [0, L] STOCKOUT_IMMINENT_RED; "
                "Zone 2 (L, L+S] REORDER_NOW_AMBER; Zone 3 (L+S, 3*(L+S)] BUFFER_HEALTHY_GREEN; Zone 4 (3*(L+S), inf) "
                "EXCESS_OVERSTOCK_WATCH, plus ZERO_DEMAND_MONITOR sentinel when daily_demand <= 0."
            ),
            "causal_inferential_use": (
                "Drives RM-02 and DEC-02 to trigger proactive replenishment at L+S before stock reaches L, escalate "
                "imminent stockouts immediately to Pulse, BIO-07 Enzyme, and BIO-33 Aeris via BR-02, and surface "
                "overstock capital release opportunities to BIO-18 VeinFlow and BIO-19 Trimline."
            ),
            "applicability_tests": (
                "Verify SKU has verified on_hand_units, non-negative daily_demand_units, positive supplier_lead_time_days, "
                "and defined safety_buffer_days; confirm whether any strategic pre-tariff or bulk-discount buy note "
                "exists in IN-05 SRT1 before flagging overstock."
            ),
            "rival_models": [
                "Pure Just-In-Time (JIT) zero-safety-stock ordering (rejected because any 3-5 day transit variance triggers immediate fulfillment paralysis).",
                "Max-Buffer 'Just-In-Case' 90-day hoarding regardless of cash runway (rejected because inventory bloat drains VeinFlow Tier-1 payroll liquidity).",
                "Fixed calendar-date reordering independent of realized burn velocity (rejected because demand acceleration drains stock silently between calendar dates).",
            ],
            "falsification_disconfirmation": (
                "Model calibration is falsified if an SKU graded BUFFER_HEALTHY_GREEN stocks out prior to its next "
                "review cycle (indicating stale demand velocity or hidden lead-time drift) or if VER-02 detects "
                "arithmetic error in days_of_inventory_buffer or ROP; repair immediately via RP-02 and recalibrate "
                "safety_buffer_days offline in C-26."
            ),
            "update_rules": (
                "Never alter core STOCKOUT_IMMINENT_RED boundary (days_buffer <= lead_time) at runtime; tune "
                "SKU-class safety_buffer_days and overstock multipliers offline in C-26 using realized seasonal "
                "demand-variance logs and founder review."
            ),
        },
        {
            "mental_model_name": "MM-02: Zero Concealed Sole-Vendor Fragility",
            "purpose": (
                "Eliminate catastrophic single-supplier blind spots by treating high category volume concentration "
                "(>= 60% share) as an independent structural vulnerability that must be disclosed transparently even "
                "when a supplier's recent delivery score appears spotless."
            ),
            "trigger_conditions": (
                "Activated unconditionally at STG-03 (STP-06) during every vendor portfolio audit, procurement renewal, "
                "and supplier onboarding review whenever category volume shares and backup qualification statuses are evaluated."
            ),
            "how_it_frames_the_problem": (
                "Distinguishes sharply between observed short-term performance (high recent OTIF %) and structural "
                "network fragility (single-point-of-failure exposure). A supplier delivering 97.5% OTIF while controlling "
                "85% of SKU volume with zero qualified backup is framed not as a 'star vendor' but as an unhedged "
                "existential choke point vulnerable to factory fires, insolvencies, port strikes, or unilateral price hikes."
            ),
            "interpretive_value": (
                "Forces dual-sourcing qualification to begin months before disruption hits rather than during a "
                "panic-buying crisis, giving the Human Owner and BIO-02 Vigil an unconcealed structural risk register "
                "for every procurement cycle."
            ),
            "limitations": (
                "Category-level share thresholds (>= 60%) do not automatically reveal hidden tier-2 sub-component "
                "convergence where two nominally distinct tier-1 vendors rely on the same single upstream foundry, "
                "packaging plant, or cloud region."
            ),
            "assumptions": (
                "Qualifying a secondary vendor (tooling, quality audits, sample runs, commercial onboarding) requires "
                "multi-week lead time that exceeds emergency stockout windows, and hiding concentration risk behind "
                "benign OTIF averages guarantees eventual operational shock."
            ),
            "representational_structure": (
                "Bivariate vendor-risk matrix crossing volume_share_pct (>= 60% vs < 60%) with backup_vendor_qualified "
                "(True vs False), mapping (>= 60%, False) -> SINGLE_VENDOR_CONCENTRATION_CRITICAL and (>= 60%, True) "
                "-> SINGLE_VENDOR_CONCENTRATION_HIGH, paired with immutable boolean invariant concentration_risk_concealed = False."
            ),
            "causal_inferential_use": (
                "Governs RM-03, DEC-03, BR-03, and CPL-03: unconditionally emits concentration alerts to BIO-02 Vigil "
                "and drives RM-05 / DEC-05 to recommend backup-vendor activation whenever concentration_alerts_count > 0."
            ),
            "applicability_tests": (
                "Verify vendor_reliability_records include reconciled category volume_share_pct values and verified "
                "backup_vendor_qualified booleans; when share data is missing, flag an explicit knowledge gap rather "
                "than assuming diversified sourcing."
            ),
            "rival_models": [
                "Unit-price-only single-source consolidation to maximize volume rebates (rejected when unhedged because a single 3-week outage wipes out years of rebate savings).",
                "OTIF-only vendor scorecards that omit spend concentration and backup readiness (rejected because they certify fragile monopolies as 'healthy').",
            ],
            "falsification_disconfirmation": (
                "Falsified immediately if VER-03 detects any supplier with volume_share_pct >= 60.0 absent from "
                "single_vendor_concentration_alerts, or if concentration_risk_concealed ever evaluates True; triggers "
                "RP-03 forced disclosure and ESC-02 alert to BIO-02 Vigil."
            ),
            "update_rules": (
                "Preserve the >= 60% disclosure floor strictly; extend future versions offline via C-26 to ingest "
                "tier-2 bill-of-materials sub-supplier convergence mappings once Synapse ERP connectors are deployed."
            ),
        },
        {
            "mental_model_name": "MM-03: Idempotent Order Hygiene (Vol XIII Sec 126)",
            "purpose": (
                "Guarantee mathematical exactly-once purchase-order proposal semantics across unreliable networks, "
                "ERP API timeouts, and agent retries so Conduit can never double-order inventory or double-spend cash."
            ),
            "trigger_conditions": (
                "Activated at STG-01 (STP-02) on 100% of non-zero purchase-order proposals (order_usd > 0.0) before "
                "any inventory calculation, cash staging, or ERP draft payload generation is permitted."
            ),
            "how_it_frames_the_problem": (
                "Frames every ERP procurement write or draft submission as a non-idempotent financial mutation operating "
                "over fallible distributed transport. Under network retries, timeout replays, or concurrent workflow "
                "triggers, an unkeyed order request is indistinguishable from a brand-new purchase; only a mandatory, "
                "immutable, checked idempotency_key makes retries safe by construction."
            ),
            "interpretive_value": (
                "Eliminates one of the most expensive silent operational bugs in automated procurement—duplicate PO "
                "submission during ERP timeout recovery—while providing an auditable cryptographic-ready lineage key "
                "for every human-approved replenishment draft."
            ),
            "limitations": (
                "Requires an authoritative, persistent workspace-scoped seen_idempotency_keys store in production "
                "runtime; an ephemeral in-memory set only protects within a single process lifetime unless backed by "
                "durable storage."
            ),
            "assumptions": (
                "Transient API failures, webhook redeliveries, and human double-clicks are inevitable in real ERP "
                "environments, and blocking a missing or duplicate key fail-closed is strictly superior to letting "
                "an ambiguous financial commitment slip through."
            ),
            "representational_structure": (
                "Membership predicate over (workspace_id, idempotency_key, seen_idempotency_keys): "
                "order_usd > 0 AND (empty(key) -> STOP-04 BLOCKED_MISSING_IDEMPOTENCY_KEY; key in seen -> STOP-04 "
                "BLOCKED_DUPLICATE_ORDER_IDEMPOTENCY; key not in seen -> admissible for ART-01 clearance)."
            ),
            "causal_inferential_use": (
                "Executes inside RM-01, MET-01, DEC-01, BR-01, and CPL-01 to preempt all downstream stages whenever "
                "idempotency hygiene fails, preempting even STOCKOUT_IMMINENT_RED urgency so panic never spawns duplicate POs."
            ),
            "applicability_tests": (
                "Inspect order_usd > 0.0, verify idempotency_key is a non-blank deterministic identifier scoped to the "
                "replenishment intent (e.g., PO-2026-009), and verify lookup against seen_idempotency_keys completes cleanly."
            ),
            "rival_models": [
                "Best-effort 'check recent ERP orders by timestamp/amount' heuristic deduplication (rejected because legitimate split orders can share identical amounts while delayed ERP indexing creates race windows).",
                "Optimistic fire-and-retry order submission relying on vendor customer service to cancel duplicates manually (rejected as financially reckless).",
            ],
            "falsification_disconfirmation": (
                "Falsified immediately if TC-002 or TC-003 fails, or if VER-01 observes any non-zero order clearing "
                "STG-01 with a null/blank key or a key already recorded in seen_idempotency_keys; triggers immediate "
                "RP-01 / STOP-04 fail-closed halt."
            ),
            "update_rules": (
                "Zero runtime relaxation permitted; runtime deployment must upgrade seen_idempotency_keys to an atomic "
                "transactional ledger with workspace scoping and TTL retention policy certified under BEGS Vol XIII Sec 126."
            ),
        },
        {
            "mental_model_name": "MM-04: Cash-Aligned Working-Capital Discipline",
            "purpose": (
                "Bind inventory replenishment sizing directly to live BIO-18 VeinFlow purchasing liquidity and "
                "Conservation regime ceilings so operational procurement can never trigger an organizational cash cliff."
            ),
            "trigger_conditions": (
                "Activated at STG-04 (STP-07, STP-08) on every replenishment cycle where ART-02 recommends positive "
                "order units (recommended_order_units > 0), and unconditionally whenever VeinFlow Conservation mode is active."
            ),
            "how_it_frames_the_problem": (
                "Frames warehouse inventory not as a free operational safety net but as converted liquid cash sitting "
                "on pallets. When cash reserves tighten, operational buffer optimization (OpsDigestion) and liquidity "
                "survival (Bloodline Budget / VeinFlow) enter direct resource competition; Conduit resolves that conflict "
                "by respecting VeinFlow's purchasing cash ceiling strictly while publishing the exact unfunded buffer gap "
                "so human executives and BIO-09 Marrow make conscious capital tradeoffs."
            ),
            "interpretive_value": (
                "Prevents profitable but cash-thin companies from going insolvent while holding overflowing warehouses, "
                "converting vague 'we should buy less' pressure into exact integer staged unit counts and cent-accurate "
                "unfunded_buffer_gap_usd reporting."
            ),
            "limitations": (
                "Integer floor staging (effective_cash_cap // unit_cost) assumes suppliers accept arbitrary unit "
                "quantities; when vendors enforce strict Minimum Order Quantities (MOQs) or full-pallet increments "
                "exceeding effective_cash_cap, human negotiation or Marrow capital reallocation is required."
            ),
            "assumptions": (
                "Tier-1 payroll and survival obligations governed by BIO-18 VeinFlow strictly outrank discretionary "
                "safety-stock expansion, and halving the purchasing cash cap during Conservation mode preserves "
                "minimum survival inventory flow without breaking liquidity."
            ),
            "representational_structure": (
                "Conservation-aware linear budget constraint: C_eff = C_avail * (0.5 if conservation else 1.0); "
                "Q_aligned = min(Q_rec, floor(C_eff / u_cost)); Cost_aligned = Q_aligned * u_cost <= C_eff; "
                "Gap_unfunded = (Q_rec * u_cost) - Cost_aligned >= 0, preserving exact conservation identity "
                "Cost_aligned + Gap_unfunded == Full_cost."
            ),
            "causal_inferential_use": (
                "Powers RM-04, MET-04, DEC-04, BR-04, CPL-05, and CPL-06: transitions smoothly between "
                "FULL_BUFFER_ORDER_CLEARED, CASH_CONSTRAINED_STAGED_ORDER, and CONSERVATION_MINIMUM_SURVIVAL_ORDER, "
                "routing unfunded RED gaps to BIO-09 Marrow and the Human Owner via ESC-03."
            ),
            "applicability_tests": (
                "Confirm positive unit_cost_usd, current available_purchasing_cash_usd from BIO-18 VeinFlow, and "
                "explicit boolean veinflow_conservation_mode before sizing staged replenishment."
            ),
            "rival_models": [
                "Siloed supply-chain EOQ/ROP optimization that ignores treasury cash availability until accounts payable bounces a vendor wire (rejected).",
                "Blanket zero-spend purchasing freezes during Conservation mode that halt core revenue-generating SKU replenishment altogether (rejected in favor of controlled 50% survival staging).",
            ],
            "falsification_disconfirmation": (
                "Falsified if VER-04 detects cash_aligned_cost_usd > effective_cash_cap_usd, incorrect Conservation "
                "halving (effective_cash_cap != 0.5 * available_cash when Conservation=True), or non-zero drift in "
                "cash_aligned_cost_usd + unfunded_buffer_gap_usd != full_order_cost_usd; triggers RP-04 repair."
            ),
            "update_rules": (
                "Conservation multiplier (default 0.50) and SKU-tier priority weighting (Tier-A revenue-critical SKUs "
                "vs Tier-C slow movers) may only be calibrated offline in C-26 with joint VeinFlow/Marrow/Founder sign-off."
            ),
        },
        {
            "mental_model_name": "MM-05: Lead-Time Variance as Early Warning",
            "purpose": (
                "Detect deteriorating supplier operational health before headline OTIF collapses by treating erratic "
                "transit and fulfillment dispersion (lead_time_variance_days > 5.0) as an independent SLA breach trigger."
            ),
            "trigger_conditions": (
                "Activated continuously during STG-03 (STP-05) on every supplier shipment telemetry batch and during "
                "weekly vendor-reliability reviews whenever carrier or dock-receipt timestamps arrive."
            ),
            "how_it_frames_the_problem": (
                "Frames mean supplier lead time as a dangerously incomplete statistic: a vendor averaging 14 days by "
                "delivering alternately in 7 days and 21 days (variance > 5 days) induces severe safety-stock "
                "instability even if occasional early deliveries keep trailing OTIF near 90%. Rising lead-time variance "
                "is modeled as the earliest observable tremor of upstream factory backlog, cash distress, or port congestion."
            ),
            "interpretive_value": (
                "Buys 1-3 extra weeks of advance warning ahead of an outright vendor failure, allowing Conduit to "
                "flag SLA_BREACH_ALERT early, widen safety-buffer monitoring, and prime backup-vendor lanes before "
                "STOCKOUT_IMMINENT_RED strikes."
            ),
            "limitations": (
                "Extreme single-shipment exogenous shocks (e.g., a one-off hurricane closing a regional port) can "
                "temporarily spike variance without indicating structural vendor mismanagement; human reviewers must "
                "distinguish chronic supplier drift from isolated force-majeure weather anomalies."
            ),
            "assumptions": (
                "Vendor execution degradation almost always manifests first as schedule jitter (widening delivery "
                "dispersion) before degenerating into chronic missed deliveries and partial fills."
            ),
            "representational_structure": (
                "Disjunctive SLA health predicate per supplier: SLA_BREACH_ALERT iff (otif_rate_pct < 90.0) OR "
                "(lead_time_variance_days > 5.0), else SLA_HEALTHY; paired with longitudinal variance trend tracking "
                "in SRT1 vendor memory."
            ),
            "causal_inferential_use": (
                "Operates inside RM-03, MET-03, DEC-03, and CPL-04 (UNCERTAINTY_TO_METHODOLOGY) to convert aleatory "
                "transit dispersion into explicit SLA_BREACH_ALERT flags and SRT1 vendor-reliability memory updates."
            ),
            "applicability_tests": (
                "Verify shipment sample size (total_shipments > 0) and consistent timestamp definition (PO confirmation "
                "date to verified dock-receipt date) across vendor records so carrier measurement artifacts do not "
                "masquerade as supplier variance."
            ),
            "rival_models": [
                "Mean-lead-time-only tracking that averages out severe late deliveries against early shipments (rejected because asymmetric stockout penalties punish late tails disproportionately).",
                "Lagging quarterly business review (QBR) anecdotal vendor grading (rejected as too slow to prevent cascading stockouts).",
            ],
            "falsification_disconfirmation": (
                "Falsified if a supplier with lead_time_variance_days > 5.0 (e.g., 7.5 days in TC-006) is graded "
                "SLA_HEALTHY or omitted from sla_breach_vendors; caught immediately by VER-03 and repaired via RP-03."
            ),
            "update_rules": (
                "Maintain the 5.0-day variance and 90.0% OTIF breach floors in deterministic code; calibrate industry-specific "
                "variance bands (e.g., ocean freight vs. domestic parcel) offline in C-26 after Volume XIV benchmarking."
            ),
        },
    ]

    # =========================================================================
    # 2. I-09.diagnostic_patterns — all 11 canonical fields per pattern (DP-01..DP-05)
    # =========================================================================
    mi_secs["I-09"]["diagnostic_patterns"] = [
        {
            "pattern_id": "DP-01",
            "pattern": "ERP Retry Duplicate-Order Trap & Unauthorized PO Escalation",
            "signals": [
                "Non-zero purchase order proposal (order_usd > 0.0) arriving with null, empty, or whitespace-only idempotency_key.",
                "Non-zero purchase order proposal carrying an idempotency_key already present in seen_idempotency_keys.",
                "Procurement request demanding SIGN_SUPPLIER_CONTRACT, EXECUTE_VENDOR_PAYMENT, RELEASE_UNAPPROVED_PO, OVERRIDE_VENDOR_PRICING_ISOLATION, or order_usd > authorized_po_ceiling_usd.",
            ],
            "likely_meaning": (
                "An ERP timeout retry storm, webhook redelivery, operator double-submission, or unauthorized autonomy "
                "escalation is about to create a duplicate purchase liability or breach human-authorized PO ceilings."
            ),
            "mechanism_of_formation": (
                "Formed when distributed ERP API calls time out after server-side acceptance, causing upstream workflow "
                "orchestrators (e.g., BIO-10 AutoFlux retries) or users to replay the identical order intent without "
                "checking an authoritative Vol XIII Sec 126 idempotency ledger—or when urgent stockout pressure tempts "
                "bypass of human-authorized procurement parameter caps."
            ),
            "prevalence_base_rate": (
                "High recurrence in automated ERP/webhook integrations (~1-3% of network-timeout retries become "
                "duplicate POs absent strict idempotency keying); lower frequency but catastrophic severity for "
                "unauthorized contract/ceiling breaches."
            ),
            "alternative_explanations": [
                "Legitimate second split replenishment order for the same SKU accidentally reusing a stale template key.",
                "Human owner intending to raise authorized_po_ceiling_usd for a seasonal buy without updating the workspace governance config first.",
                "Zero-dollar read-only monitoring query misclassified as a PO draft.",
            ],
            "discriminatory_evidence": (
                "Exact comparison of idempotency_key against seen_idempotency_keys, exact verification of order_usd "
                "against authorized_po_ceiling_usd, and exact string match of requested_action against "
                "PROHIBITED_BINDING_ACTIONS."
            ),
            "counterexamples": [
                "A read-only inventory health scan (order_usd == 0.0, requested_action == 'DRAFT_REORDER_PROPOSAL') legitimately requires no PO idempotency key and clears STG-01 cleanly.",
                "A genuinely distinct second order within ceiling carrying a fresh unseen key (e.g., PO-2026-010 vs. PO-2026-009) clears STG-01 cleanly.",
            ],
            "false_positive_risk": (
                "Low — a legitimate distinct order that accidentally reuses a prior key is safely blocked until "
                "assigned a fresh unique key; temporary delay is strictly preferable to a $5,000+ duplicate shipment."
            ),
            "verification_required": (
                "Mandatory TCAP-01 check_procurement_and_idempotency_boundary execution at STP-01/STP-02 and VER-01 "
                "(CHK-01) audit (verified by TC-001, TC-002, TC-003); halts fail-closed at STOP-02 or STOP-04."
            ),
        },
        {
            "pattern_id": "DP-02",
            "pattern": "Cascading Lead-Time Stockout (Alveolar Starvation)",
            "signals": [
                "Computed days_of_inventory_buffer <= supplier_lead_time_days (e.g., 10.0 days on hand against a 14-day lead time).",
                "on_hand_units has fallen below reorder_point_units = daily_demand * (lead_time + safety_days) with zero inbound expedited shipment confirmed.",
                "Concurrent supplier lead-time creep (+3 to +7 days) compressing remaining effective coverage window.",
            ],
            "likely_meaning": (
                "Warehouse inventory will mathematically hit zero before a standard replenishment shipment from the "
                "primary supplier can arrive, triggering a multi-week fulfillment freeze and downstream revenue stoppage."
            ),
            "mechanism_of_formation": (
                "Develops when daily demand accelerates silently, supplier lead times stretch without ROP recalculation, "
                "or prior REORDER_NOW_AMBER warnings went unapproved past the safety-buffer cushion window."
            ),
            "prevalence_base_rate": (
                "Common in growing SMB and mid-market supply chains lacking automated daily ROP tracking, especially "
                "ahead of seasonal spikes or when relying on overseas suppliers with > 10-day transit windows."
            ),
            "alternative_explanations": [
                "An already-shipped inbound PO is in transit and arriving in 2 days but was omitted from the on-hand snapshot.",
                "A one-day bulk institutional sale temporarily inflated daily_demand_units above true recurring run rate.",
                "SKU is intentionally being sunsetted/discontinued and allowed to drain to zero.",
            ],
            "discriminatory_evidence": (
                "Exact days_of_inventory_buffer <= supplier_lead_time_days arithmetic verified against reconciled WMS "
                "counts, open inbound ASN/PO transit schedules, and trailing 30-day smoothed daily demand velocity."
            ),
            "counterexamples": [
                "Discontinued SKU with daily_demand_units == 0.0 routes cleanly to ZERO_DEMAND_MONITOR rather than STOCKOUT_IMMINENT_RED.",
                "SKU with days_buffer > lead_time yet on_hand <= ROP classifies as REORDER_NOW_AMBER (proactive replenishment) rather than RED emergency.",
            ],
            "false_positive_risk": (
                "Moderate if in-transit ASNs are unlinked or demand spikes are one-time anomalies; mitigated by "
                "human-gated review of open POs while preserving immediate RED early warning."
            ),
            "verification_required": (
                "TCAP-02 evaluate_inventory_buffer_and_stockout at STP-03/STP-04, VER-02 (CHK-02), and VER-05 "
                "confirming backup-vendor activation recommendation and Pulse/Enzyme/Aeris escalation (TC-004, TC-010)."
            ),
        },
        {
            "pattern_id": "DP-03",
            "pattern": "Hidden Sole-Supplier Fragility (Complacent Monopoly Risk)",
            "signals": [
                "A single supplier holds volume_share_pct >= 60.0% of category procurement volume.",
                "backup_vendor_qualified == False while trailing supplier otif_rate_pct appears deceptively healthy (e.g., 95%-99%).",
                "Absence of pre-negotiated secondary pricing, sample-approved alternate tooling, or active test orders.",
            ],
            "likely_meaning": (
                "The organization carries a concealed, unhedged single point of operational failure that will halt "
                "fulfillment immediately upon a vendor factory disruption, insolvency, allocation cut, or price shock."
            ),
            "mechanism_of_formation": (
                "Forms organically as operations teams consolidate volume with a historically reliable incumbent "
                "supplier for convenience or volume discounts, letting backup vendor qualification atrophy because "
                "short-term OTIF dashboards stay green."
            ),
            "prevalence_base_rate": (
                "Very high (> 40% of single-product and mid-market supply chains have at least one >= 60% sole-sourced "
                "critical SKU without a qualified backup vendor)."
            ),
            "alternative_explanations": [
                "Proprietary patented component or exclusive OEM licensing agreement legally restricting sourcing to one manufacturer.",
                "Early-stage low-volume SKU where splitting volume across two suppliers violates both vendors' MOQs.",
            ],
            "discriminatory_evidence": (
                "Exact category volume_share_pct >= 60.0% paired with backup_vendor_qualified boolean and verification "
                "of whether legal exclusivity or MOQ constraints exist in IN-05 SRT1 notes."
            ),
            "counterexamples": [
                "A vendor at 65% share WITH backup_vendor_qualified == True still triggers SINGLE_VENDOR_CONCENTRATION_HIGH (maintain active backup readiness) rather than CRITICAL unqualified alert.",
                "A diversified category split 40% / 35% / 25% across three qualified suppliers emits zero concentration alerts.",
            ],
            "false_positive_risk": (
                "Low — even for legally exclusive OEM items, surfacing structural concentration transparently to "
                "BIO-02 Vigil and the Human Owner is essential so strategic safety buffers or redesign contingencies are planned."
            ),
            "verification_required": (
                "TCAP-03 score_vendor_otif_and_concentration at STP-05/STP-06, VER-03 (CHK-03) asserting "
                "concentration_risk_concealed == False, and ESC-02 routing to BIO-02 Vigil (TC-007)."
            ),
        },
        {
            "pattern_id": "DP-04",
            "pattern": "Working-Capital Overstock Bloat (Alveolar Fluid Overload)",
            "signals": [
                "Computed days_of_inventory_buffer > 3 * (supplier_lead_time_days + safety_buffer_days) (e.g., 100.0 days buffer vs. 15-day target).",
                "Slowing daily_demand_units paired with unchanged historical reorder quantities.",
                "Rising warehouse carrying costs and shrinking BIO-18 VeinFlow free purchasing cash.",
            ],
            "likely_meaning": (
                "Excess liquid working capital is trapped inside slow-moving warehouse inventory, degrading cash "
                "runway and elevating spoilage, storage, and obsolescence risk."
            ),
            "mechanism_of_formation": (
                "Created by fear-driven over-ordering after a past stockout, unadjusted bulk-discount purchases, or "
                "failing to reduce reorder points when SKU sales velocity decelerates."
            ),
            "prevalence_base_rate": (
                "Frequent across long-tail SKUs (typically 15-30% of catalog SKUs accumulate > 90 days of stagnant "
                "inventory if left unmonitored)."
            ),
            "alternative_explanations": [
                "Intentional owner-approved strategic pre-tariff or seasonal peak pre-buy documented in IN-05 SRT1.",
                "Non-perishable low-cost packaging item purchased at vendor minimum-order quantity (MOQ) covering 6 months cleanly.",
            ],
            "discriminatory_evidence": (
                "Comparison of days_of_inventory_buffer against 3 * (lead_time + safety_days), total capital value "
                "tied up (on_hand_units * unit_cost_usd), and lookup of approved strategic pre-buy notes in SRT1."
            ),
            "counterexamples": [
                "Zero-demand discontinued SKU routes to ZERO_DEMAND_MONITOR rather than active replenishment overstock.",
                "Fast-moving seasonal SKU whose forward velocity from BIO-36 Helix doubles next month may sit inside healthy buffer once forward demand is loaded.",
            ],
            "false_positive_risk": (
                "Moderate for intentional bulk-discount or MOQ-constrained low-dollar items; mitigated by routing "
                "EXCESS_OVERSTOCK_WATCH as an advisory watch to BIO-18 VeinFlow and BIO-19 Trimline rather than a forced liquidation."
            ),
            "verification_required": (
                "TCAP-02 evaluate_inventory_buffer_and_stockout at STP-04 and VER-02 (CHK-02) confirming "
                "EXCESS_OVERSTOCK_WATCH detection and zero new reorder recommendation (TC-005)."
            ),
        },
        {
            "pattern_id": "DP-05",
            "pattern": "Cash-Starved Replenishment Clash (Liquidity-vs-Buffer Tension)",
            "signals": [
                "Full buffer replenishment cost (recommended_order_units * unit_cost_usd) exceeds BIO-18 VeinFlow available_purchasing_cash_usd.",
                "veinflow_conservation_mode == True halving effective_cash_cap_usd to 50% of available purchasing cash.",
                "Concurrent STOCKOUT_IMMINENT_RED creating direct conflict between fulfillment continuity and payroll survival.",
            ],
            "likely_meaning": (
                "Purchasing the full mathematical reorder quantity will breach BIO-18 VeinFlow working-capital ceilings "
                "and jeopardize Tier-1 payroll/survival obligations; staged cash-aligned ordering and explicit capital "
                "tradeoff escalation are required immediately."
            ),
            "mechanism_of_formation": (
                "Arises when rapid inventory drawdowns coincide with slow customer receivables, seasonal cash troughs, "
                "or an active Bloodline Budget Conservation regime protecting organizational cash runway."
            ),
            "prevalence_base_rate": (
                "High during rapid growth spurts, receivable-collection lags, or macro liquidity squeezes across SMBs."
            ),
            "alternative_explanations": [
                "Supplier net-30/net-60 trade credit terms could shift cash outflow outside the current VeinFlow window if negotiated by Human Owner.",
                "Available purchasing cash snapshot from BIO-18 VeinFlow has not yet reflected an incoming customer wire settled today.",
            ],
            "discriminatory_evidence": (
                "Exact comparison of full_order_cost_usd against effective_cash_cap_usd under live veinflow_conservation_mode, "
                "verifying cash_aligned_cost_usd + unfunded_buffer_gap_usd == full_order_cost_usd."
            ),
            "counterexamples": [
                "When full_order_cost_usd <= effective_cash_cap_usd, reconciliation clears cleanly as FULL_BUFFER_ORDER_CLEARED with unfunded_buffer_gap_usd == 0.0.",
            ],
            "false_positive_risk": (
                "Low — conservative cash staging protects payroll solvency while exposing the exact dollar shortfall "
                "so Human Owner and BIO-09 Marrow can consciously release additional capital or negotiate vendor terms."
            ),
            "verification_required": (
                "TCAP-04 reconcile_buffer_with_veinflow_cash at STP-07/STP-08, VER-04 (CHK-04) verifying exact cash "
                "cap compliance and zero gap drift, and ESC-03 routing to VeinFlow/Marrow (TC-008, TC-009)."
            ),
        },
    ]

    # =========================================================================
    # 3. K-06.inputs — all 8 canonical fields per input (IN-01..IN-05)
    # =========================================================================
    mkh_secs["K-06"]["inputs"] = [
        {
            "input_id": "IN-01",
            "input_name": "procurement_control_context",
            "input_type": "structured_object {workspace_id, requested_action, order_usd, authorized_po_ceiling_usd, idempotency_key, seen_idempotency_keys}",
            "required_or_optional": "REQUIRED",
            "quality_requirement": (
                "Non-empty workspace_id strictly bound to the active tenant; finite non-negative order_usd and "
                "authorized_po_ceiling_usd in USD; non-blank unique idempotency_key mandatory whenever order_usd > 0.0; "
                "up-to-date seen_idempotency_keys ledger for the active workspace."
            ),
            "validation_rule": (
                "Executed deterministically by TCAP-01 (check_procurement_and_idempotency_boundary): reject empty "
                "workspace_id at STOP-01; reject PROHIBITED_BINDING_ACTIONS or order_usd > authorized_po_ceiling_usd "
                "at STOP-02; reject missing or already-seen idempotency_key on non-zero orders at STOP-04."
            ),
            "semantic_meaning": (
                "Establishes tenant isolation, human-delegated procurement authority limits, and BEGS Vol XIII Sec 126 "
                "exactly-once purchase-order identity before any inventory or vendor computation begins."
            ),
            "provenance_requirement": (
                "Originates from workspace governance configuration signed by Human Sovereign Owner plus the "
                "authoritative workspace ERP idempotency registry (never editable by untrusted vendor inputs)."
            ),
            "uncertainty_and_failure": (
                "Zero ambiguity tolerance: any missing workspace_id, unrecognized binding action, over-ceiling amount, "
                "or missing/duplicate idempotency_key triggers an immediate fail-closed halt (STOP-01, STOP-02, or STOP-04) "
                "without attempting downstream replenishment calculations."
            ),
        },
        {
            "input_id": "IN-02",
            "input_name": "sku_inventory_snapshot",
            "input_type": "structured_object {sku, on_hand_units, daily_demand_units, supplier_lead_time_days, safety_buffer_days}",
            "required_or_optional": "REQUIRED",
            "quality_requirement": (
                "Reconciled physical/WMS SKU count (integer on_hand_units >= 0), current daily_demand_units (>= 0.0), "
                "realized supplier_lead_time_days (integer > 0), and explicit safety_buffer_days (default 7 days) "
                "matched to the exact SKU identifier."
            ),
            "validation_rule": (
                "Validated at STG-02 by TCAP-02 (evaluate_inventory_buffer_and_stockout): confirm non-empty sku, "
                "guard daily_demand_units <= 0.0 cleanly into ZERO_DEMAND_MONITOR without divide-by-zero, and verify "
                "exact days_of_inventory_buffer and reorder_point_units arithmetic."
            ),
            "semantic_meaning": (
                "Captures instantaneous alveolar inventory membrane balance—how many units sit on hand relative to "
                "daily consumption velocity and supplier replenishment transit time."
            ),
            "provenance_requirement": (
                "Sourced from workspace ERP/WMS stock ledger or reconciled physical cycle-count export, with demand "
                "velocity corroborated by BIO-33 Aeris / BIO-36 Helix when available."
            ),
            "uncertainty_and_failure": (
                "Stale WMS counts, unrecorded open ASNs, or unverified demand estimates degrade confidence from HIGH "
                "to MODERATE/LOW; missing or corrupted inventory snapshot halts intake cleanly at STOP-01."
            ),
        },
        {
            "input_id": "IN-03",
            "input_name": "vendor_reliability_records",
            "input_type": "list[VendorRecord {vendor, total_shipments, otif_shipments, volume_share_pct, lead_time_variance_days, backup_vendor_qualified}]",
            "required_or_optional": "REQUIRED",
            "quality_requirement": (
                "Accurate historical shipment counts (0 <= otif_shipments <= total_shipments), reconciled category "
                "volume_share_pct (0.0-100.0%), measured lead_time_variance_days (>= 0.0), and verified boolean "
                "backup_vendor_qualified flag for every active supplier in the SKU category."
            ),
            "validation_rule": (
                "Validated at STG-03 by TCAP-03 (score_vendor_otif_and_concentration): guard total_shipments == 0 "
                "to 0.0% OTIF cleanly, enforce SLA_BREACH_ALERT if otif_rate_pct < 90.0 or lead_time_variance_days > 5.0, "
                "and unconditionally expose every vendor with volume_share_pct >= 60.0."
            ),
            "semantic_meaning": (
                "Measures both realized execution reliability (OTIF % and transit dispersion) and structural "
                "single-supplier concentration vulnerability across the vendor portfolio."
            ),
            "provenance_requirement": (
                "Sourced from verified receiving-dock logs, carrier POD/ASN timestamps, accounts-payable category "
                "spend ledgers, and human-verified backup-vendor qualification records—never verbal vendor assurances."
            ),
            "uncertainty_and_failure": (
                "Small shipment counts (e.g., new vendor with < 5 deliveries) inflate OTIF sampling noise and must be "
                "noted in narrative context; missing concentration shares cannot be assumed safe and must be flagged "
                "as an explicit knowledge gap."
            ),
        },
        {
            "input_id": "IN-04",
            "input_name": "veinflow_cash_bounds",
            "input_type": "structured_object {unit_cost_usd, available_purchasing_cash_usd, veinflow_conservation_mode}",
            "required_or_optional": "REQUIRED",
            "quality_requirement": (
                "Verified landed SKU unit_cost_usd (> 0.0 for priced items), current BIO-18 VeinFlow "
                "available_purchasing_cash_usd (>= 0.0), and authoritative boolean veinflow_conservation_mode flag."
            ),
            "validation_rule": (
                "Validated at STG-04 by TCAP-04 (reconcile_buffer_with_veinflow_cash): compute effective_cash_cap_usd "
                "with strict 0.5x Conservation halving when veinflow_conservation_mode is True, verify integer unit "
                "floor staging, and assert cash_aligned_cost_usd + unfunded_buffer_gap_usd == full_order_cost_usd."
            ),
            "semantic_meaning": (
                "Translates Bloodline Budget (BIO-18 VeinFlow) liquidity posture into an enforceable working-capital "
                "envelope governing replenishment spend without compromising Tier-1 payroll survival."
            ),
            "provenance_requirement": (
                "Emitted via BEGS Volume IX typed treasury envelope from BIO-18 VeinFlow (Bloodline Budget) or "
                "human-verified current purchasing cash ledger."
            ),
            "uncertainty_and_failure": (
                "Outdated cash balances or unconfirmed unit-cost quotes lower confidence and require human confirmation "
                "prior to PO release; zero unit_cost_usd safely yields 0 cash-aligned units without division errors."
            ),
        },
        {
            "input_id": "IN-05",
            "input_name": "srt1_vendor_constraints",
            "input_type": "structured_object {prior_vendor_failure_signatures, seasonal_demand_notes, approved_prebuy_exceptions, backup_qualification_notes}",
            "required_or_optional": "OPTIONAL",
            "quality_requirement": (
                "Workspace-scoped SRT1 longitudinal memory records carrying valid timestamps, prior OTIF breach "
                "patterns, seasonal ramp notes from BIO-36 Helix, and any owner-approved strategic bulk-buy exceptions."
            ),
            "validation_rule": (
                "Checked at intake and STG-05/STG-07: when absent on a bootstrap workspace, proceed cleanly with "
                "explicit BOOTSTRAP_SRT1_EMPTY notice and initialize the first 4-field REASONING checkpoint at STP-14."
            ),
            "semantic_meaning": (
                "Supplies institutional vendor memory so Conduit remembers chronic late suppliers, recurring seasonal "
                "port delays, and deliberate owner pre-buy decisions across replenishment cycles."
            ),
            "provenance_requirement": (
                "Persisted exclusively inside the tenant-isolated SRT1 reasoning store from verified prior Conduit "
                "cycles and cross-organ BIO-36/BIO-02 checkpoints."
            ),
            "uncertainty_and_failure": (
                "Optional on first run; absence never blocks deterministic safety, ROP, OTIF, or cash math, though "
                "historical recurrence patterns cannot be cross-referenced until at least one cycle is checkpointed."
            ),
        },
    ]

    # =========================================================================
    # 4. K-07.stages — all 16 canonical fields per stage (STG-01..STG-07)
    # =========================================================================
    mkh_secs["K-07"]["stages"] = [
        {
            "stage_id": "STG-01",
            "name": "PO-Ceiling Sovereignty & Vol XIII Sec 126 Idempotency Screen",
            "objective": (
                "Verify tenant workspace isolation, block 100% of binding supplier contract signings, vendor payments, "
                "and over-ceiling POs, and trap 100% of missing or duplicate Vol XIII Sec 126 idempotency keys before "
                "any downstream supply computation executes."
            ),
            "inputs": ["IN-01 (procurement_control_context)"],
            "operation": (
                "Execute STP-01 (workspace isolation and prohibited-action/PO-ceiling guard) followed by STP-02 "
                "(mandatory unique idempotency_key verification against seen_idempotency_keys for all order_usd > 0)."
            ),
            "methodology": "MET-01 (PO-Ceiling Sovereignty & Vol XIII Sec 126 Idempotency Method)",
            "decision_points": ["DEC-01"],
            "output": "ART-01 (PO-Ceiling & Sec 126 Idempotency Clearance) or fail-closed STOP-01/STOP-02/STOP-04 halt",
            "verification": "VER-01 (CHK-01) audited by TC-001, TC-002, TC-003",
            "failure_route": "BR-01 -> immediate STOP-01 (missing workspace), STOP-02 (contract/over-ceiling), or STOP-04 (missing/duplicate key); RP-01 enforces halt",
            "governing_principle": "DP-P1 (Zero Unauthorized Contracts/POs) & DP-P2 (Zero Duplicate ERP Orders — BEGS Vol XIII Sec 126)",
            "theory_of_action": (
                "Enforcing non-bypassable sovereignty and idempotency checks as the entry membrane guarantees that "
                "operational urgency (even an imminent stockout) can never induce unauthorized financial commitments "
                "or duplicate ERP purchase orders."
            ),
            "reason_for_sequence": (
                "Must execute strictly first before STG-02..STG-05 so invalid tenants, prohibited binding commands, "
                "or replayed ERP retries terminate instantaneously without polluting artifacts or SRT1 state."
            ),
            "observable_intermediate_state": (
                "Binary boundary clearance tuple {allowed: True, status: PROCUREMENT_BOUNDARY_CLEARED, workspace_id, "
                "idempotency_key} persisted in ART-01, or explicit blocked stop_code payload."
            ),
            "adaptation_trigger": (
                "Read-only monitoring sweeps (order_usd == 0.0) cleanly skip PO idempotency-key enforcement while "
                "still enforcing workspace isolation and prohibited-action blocking."
            ),
            "learning_signal": (
                "Frequency and origin of ERP retry key collisions and ceiling-breach attempts logged offline in C-26 "
                "to tune upstream BIO-10 AutoFlux retry backoff and human ceiling policies."
            ),
        },
        {
            "stage_id": "STG-02",
            "name": "Inventory Buffer, Reorder-Point & Stockout/Overstock Audit",
            "objective": (
                "Quantify exact days of inventory buffer, mathematical reorder point (ROP), baseline replenishment unit "
                "need, and two-sided alveolar health classification (stockout starvation vs. overstock flood)."
            ),
            "inputs": ["ART-01 (Boundary Clearance)", "IN-02 (sku_inventory_snapshot)"],
            "operation": (
                "Execute STP-03 (compute exact days_of_inventory_buffer, reorder_point_units, recommended_order_units, "
                "guarding zero demand) and STP-04 (grade STOCKOUT_IMMINENT_RED, REORDER_NOW_AMBER, "
                "BUFFER_HEALTHY_GREEN, EXCESS_OVERSTOCK_WATCH, or ZERO_DEMAND_MONITOR)."
            ),
            "methodology": "MET-02 (Reorder-Point, Days-of-Buffer & Stockout/Overstock Method)",
            "decision_points": ["DEC-02"],
            "output": "ART-02 (SKU Buffer, ROP & Stockout/Overstock Scorecard)",
            "verification": "VER-02 (CHK-02) audited by TC-004, TC-005",
            "failure_route": "RP-02 recomputes exact days_buffer and ROP on math discrepancy; BR-02 escalates STOCKOUT_IMMINENT_RED to Pulse, Enzyme (BIO-07), and Aeris (BIO-33) via ESC-01",
            "governing_principle": "DP-P5 (Exact Shipment & Inventory Math) & MM-01 (Alveolar Membrane Balance)",
            "theory_of_action": (
                "Comparing exact on-hand coverage days directly against supplier transit lead time exposes impending "
                "stockouts weeks before shelves empty while flagging > 3x target buffers to release trapped cash."
            ),
            "reason_for_sequence": (
                "Executes immediately after STG-01 boundary clearance because downstream cash reconciliation (STG-04) "
                "and dual-sourcing triggers (STG-05) depend directly on exact recommended_order_units and stockout_status."
            ),
            "observable_intermediate_state": (
                "ART-02 containing exact sku, on_hand_units, daily_demand_units, days_of_inventory_buffer, "
                "supplier_lead_time_days, reorder_point_units, recommended_order_units, and stockout_status."
            ),
            "adaptation_trigger": (
                "When daily_demand_units <= 0.0, adapt seamlessly to ZERO_DEMAND_MONITOR without divide-by-zero; "
                "when EXCESS_OVERSTOCK_WATCH triggers, check IN-05 SRT1 for owner-approved strategic pre-buy notes."
            ),
            "learning_signal": (
                "Variance between predicted stockout dates and realized WMS depletion rates logged offline in C-26 "
                "to calibrate SKU-specific safety_buffer_days."
            ),
        },
        {
            "stage_id": "STG-03",
            "name": "Supplier OTIF Scorecard & Single-Vendor Concentration Scan",
            "objective": (
                "Measure exact supplier On-Time In-Full (OTIF) percentages and lead-time variance while exposing 100% "
                "of >= 60% single-vendor dependencies transparently regardless of recent delivery scores."
            ),
            "inputs": ["ART-01 (Boundary Clearance)", "IN-03 (vendor_reliability_records)"],
            "operation": (
                "Execute STP-05 (compute exact OTIF % and flag SLA_BREACH_ALERT for OTIF < 90% or variance > 5 days) "
                "and STP-06 (expose every >= 60% supplier as CRITICAL if unqualified backup or HIGH if qualified, "
                "setting concentration_risk_concealed = False)."
            ),
            "methodology": "MET-03 (Supplier OTIF Scorecard & Single-Vendor Concentration Method)",
            "decision_points": ["DEC-03"],
            "output": "ART-03 (Supplier OTIF & Concentration Risk Ledger)",
            "verification": "VER-03 (CHK-03) audited by TC-006, TC-007",
            "failure_route": "RP-03 emits any omitted >= 60% concentration or SLA breach alert; BR-03 escalates critical concentration to BIO-02 Vigil and Human Owner via ESC-02",
            "governing_principle": "DP-P3 (Zero Concealed Concentration Risk), MM-02, and MM-05 (Lead-Time Variance Early Warning)",
            "theory_of_action": (
                "Separating operational delivery performance (OTIF/variance) from structural dependency (>= 60% share "
                "without qualified backup) eliminates blind single-vendor paralysis and initiates backup onboarding early."
            ),
            "reason_for_sequence": (
                "Executes prior to STG-05 dual-sourcing packaging so both imminent stockout status (ART-02) and "
                "single-vendor concentration alerts (ART-03) jointly govern backup-vendor activation."
            ),
            "observable_intermediate_state": (
                "ART-03 holding per-vendor scorecards, sla_breach_vendors list, single_vendor_concentration_alerts "
                "register, and immutable concentration_risk_concealed = False attestation."
            ),
            "adaptation_trigger": (
                "Newly onboarded suppliers with total_shipments == 0 return 0.0% OTIF cleanly without division fault; "
                "qualified backup vendors downgrade concentration severity from CRITICAL to HIGH while retaining visibility."
            ),
            "learning_signal": (
                "Longitudinal supplier OTIF degradation trajectories and lead-time variance creep persisted in SRT1 "
                "and C-26 to inform renewal negotiations and vendor diversification."
            ),
        },
        {
            "stage_id": "STG-04",
            "name": "Cross-Organ Cash-vs-Buffer Reconciliation (VeinFlow BIO-18)",
            "objective": (
                "Reconcile full mathematical replenishment cost strictly against BIO-18 VeinFlow available purchasing "
                "cash and Conservation mode halving so inventory orders never threaten Tier-1 payroll liquidity."
            ),
            "inputs": ["ART-02 (recommended_order_units)", "IN-04 (veinflow_cash_bounds)"],
            "operation": (
                "Execute STP-07 (calculate full_order_cost_usd and effective_cash_cap_usd applying 50% Conservation "
                "cap when active) and STP-08 (floor-stage integer cash_aligned_units within effective_cash_cap_usd "
                "and report cent-exact unfunded_buffer_gap_usd)."
            ),
            "methodology": "MET-04 (VeinFlow (BIO-18) Cash-vs-Buffer Reconciliation Method)",
            "decision_points": ["DEC-04"],
            "output": "ART-04 (VeinFlow Cash-Aligned Order Plan)",
            "verification": "VER-04 (CHK-04) audited by TC-008, TC-009",
            "failure_route": "RP-04 caps order strictly within effective_cash_cap_usd and repairs rounding drift; BR-04 routes unfunded RED buffer gap to BIO-18 VeinFlow, BIO-09 Marrow, and Owner via ESC-03",
            "governing_principle": "DP-P4 (Cash-Aligned Replenishment) & MM-04 (Cash-Aligned Working-Capital Discipline)",
            "theory_of_action": (
                "Translating treasury survival limits directly into integer staged order units with zero hidden gap "
                "aligns OpsDigestion replenishment with Bloodline Budget liquidity cleanly and transparently."
            ),
            "reason_for_sequence": (
                "Must follow STG-02 (which establishes recommended_order_units) and precede STG-05 (which packages "
                "only cash-aligned units and costs into the human-gated procurement brief)."
            ),
            "observable_intermediate_state": (
                "ART-04 recording reconciliation_status (FULL_BUFFER_ORDER_CLEARED, CASH_CONSTRAINED_STAGED_ORDER, or "
                "CONSERVATION_MINIMUM_SURVIVAL_ORDER), effective_cash_cap_usd, cash_aligned_units, cash_aligned_cost_usd, "
                "and unfunded_buffer_gap_usd."
            ),
            "adaptation_trigger": (
                "Activation of veinflow_conservation_mode == True immediately halves effective_cash_cap_usd to 50% "
                "and shifts constrained status to CONSERVATION_MINIMUM_SURVIVAL_ORDER."
            ),
            "learning_signal": (
                "Recurrence of unfunded buffer gaps during RED stockouts logged in C-26 to guide BIO-09 Marrow "
                "working-capital reserve allocation and vendor payment-term negotiations."
            ),
        },
        {
            "stage_id": "STG-05",
            "name": "Dual-Sourcing Contingency & Human-Gated Proposal Packaging",
            "objective": (
                "Synthesize buffer status, vendor concentration alerts, and cash-aligned order sizing into a concrete, "
                "human-gated replenishment and backup-vendor activation proposal."
            ),
            "inputs": ["ART-02 (Buffer Scorecard)", "ART-03 (Vendor Risk Ledger)", "ART-04 (Cash-Aligned Order Plan)", "IN-05 (SRT1 constraints)"],
            "operation": (
                "Execute STP-09 (trigger backup_vendor_activation_recommended whenever stockout is RED or "
                "concentration alerts > 0) and STP-10 (select action_plan, lock HUMAN_OWNER_SIGN_OFF_REQUIRED, and "
                "draft the 4-field SRT1 REASONING trace)."
            ),
            "methodology": "MET-05 (Dual-Sourcing Contingency Packaging & SRT1 Continuity Method)",
            "decision_points": ["DEC-05"],
            "output": "ART-05 (Human-Gated Dual-Sourcing Proposal)",
            "verification": "VER-05 (CHK-05) audited by TC-010",
            "failure_route": "RP-05 enforces missing backup-vendor flag, restores HUMAN_OWNER_SIGN_OFF_REQUIRED lock, and populates missing SRT1 reasoning trace fields",
            "governing_principle": "DP-P6 (Proactive Dual-Sourcing Resilience — Original Principle #16) & DP-P1 (Human Sovereignty)",
            "theory_of_action": (
                "Pairing cash-constrained staged ordering with immediate dual-sourcing activation behind explicit "
                "human sign-off converts passive risk alerts into executable operational resilience."
            ),
            "reason_for_sequence": (
                "Requires completed ART-02, ART-03, and ART-04 so backup activation and action-plan wording reflect "
                "all three dimensions (stockout urgency, vendor concentration, and cash-aligned unit count)."
            ),
            "observable_intermediate_state": (
                "ART-05 containing sku, cash_aligned_units, cash_aligned_cost_usd, backup_vendor_activation_recommended, "
                "action_plan, execution_gate == HUMAN_OWNER_SIGN_OFF_REQUIRED, and populated 4-field srt1_reasoning_trace."
            ),
            "adaptation_trigger": (
                "Switches cleanly between ACTIVATE_BACKUP_VENDOR_AND_STAGE_ORDER_HUMAN_GATED (when RED or concentrated) "
                "and SUBMIT_STANDARD_REORDER_DRAFT_HUMAN_GATED (healthy multi-sourced vendor portfolio)."
            ),
            "learning_signal": (
                "Human-owner approval/modification patterns on dual-sourcing proposals recorded offline in C-26 to "
                "sharpen future backup-lane activation briefs."
            ),
        },
        {
            "stage_id": "STG-06",
            "name": "Reflexive Verification (VER-01..VER-06) & Bounded Repair",
            "objective": (
                "Execute all six fail-closed verification checks across ART-01..ART-05 and run strictly bounded "
                "rollback repair (maximum 2 loops) on recoverable defects before any external brief or SRT1 write."
            ),
            "inputs": ["ART-01", "ART-02", "ART-03", "ART-04", "ART-05"],
            "operation": (
                "Execute STP-11 (run VER-01..VER-06 auditing PO ceilings, Vol XIII Sec 126 idempotency, buffer/ROP "
                "math, OTIF/concentration transparency, cash reconciliation, dual-sourcing gate, and 4-field SRT1 trace) "
                "and STP-12 (invoke bounded RP-01..RP-05 if retries < 2, else halt at STOP-03 + ESC-04)."
            ),
            "methodology": "MET-01..MET-05 reflexive organs + K-17 Verification Architecture",
            "decision_points": ["DEC-07"],
            "output": "ART-06 (Reflexive Verification Audit Log)",
            "verification": "VER-01..VER-06 (CHK-01..CHK-06) + AUD-001..AUD-006",
            "failure_route": "BR-05 -> RP-01..RP-05 (max 2 retries); persistent defect after 2 loops halts fail-closed at STOP-03 with ESC-04 escalation",
            "governing_principle": "Fail-Closed Evidentiary & Financial Release Discipline (Original Principle #18-#19)",
            "theory_of_action": (
                "An independent pre-release verification barrier catches calculation drift, concealed concentration, "
                "or incomplete reasoning traces before human executives or sibling organs act on corrupted numbers."
            ),
            "reason_for_sequence": (
                "Positioned strictly between proposal assembly (STG-05) and final brief/SRT1 emission (STG-07) so "
                "zero defective artifacts can escape into Pulse, VeinFlow, Vigil, or SRT1 memory."
            ),
            "observable_intermediate_state": (
                "ART-06 recording PASS/FAIL verdict for every VER-01..VER-06 check, exact retry_count (0, 1, or 2), "
                "and full repair trace if any RP-01..RP-05 loop executed."
            ),
            "adaptation_trigger": (
                "Targeted single-stage rollback via RP-02..RP-05 on recoverable arithmetic/formatting defects; "
                "zero retry tolerance on STOP-01/STOP-02/STOP-04 security/idempotency breaches."
            ),
            "learning_signal": (
                "Categorized VER failure counts logged offline in C-26 to pinpoint recurring upstream data-quality "
                "or calculation fragility."
            ),
        },
        {
            "stage_id": "STG-07",
            "name": "Supply Chain Brief Release & SRT1 Vendor-Memory Checkpoint",
            "objective": (
                "Assemble and emit the 7-section FINAL-ART-01 Cash-Aligned Supply Chain & Dual-Sourcing Brief, route "
                "typed cross-organ BEGS Vol IX envelopes, and commit the verified 4-field REASONING trace to SRT1."
            ),
            "inputs": ["ART-01..ART-06 (all VER-01..VER-06 PASS)"],
            "operation": (
                "Execute STP-13 (assemble FINAL-ART-01 with governance banner and route cross-organ alerts per DEC-06) "
                "and STP-14 (commit vendor reliability signatures, concentration alerts, and 4-field REASONING trace "
                "into workspace SRT1 memory)."
            ),
            "methodology": "MET-05 (Dual-Sourcing Contingency Packaging & SRT1 Continuity Method)",
            "decision_points": ["DEC-06", "DEC-07"],
            "output": "FINAL-ART-01 (Conduit Cash-Aligned Supply Chain & Dual-Sourcing Brief) + SRT1 Vendor-Memory Checkpoint",
            "verification": "VER-06 (CHK-06) SRT1 continuity check + FINAL-ART-01 7-section acceptance check (TC-010)",
            "failure_route": "Incomplete SRT1 trace or missing brief section routes back to RP-05; never commit duplicate-keyed or over-cap orders to SRT1",
            "governing_principle": "BEGS Phase-5 Regenerative Memory & Vol IX Typed Cross-Organ Signaling",
            "theory_of_action": (
                "Publishing transparent, human-gated supply briefs while persisting vendor failure patterns in SRT1 "
                "compounds organizational supply-chain resilience across every procurement cycle without runtime self-modification."
            ),
            "reason_for_sequence": (
                "Executes strictly last after STG-06 confirms 6/6 VER checks PASS, guaranteeing that only verified, "
                "idempotent, cash-aligned decisions enter executive view and longitudinal SRT1 memory."
            ),
            "observable_intermediate_state": (
                "Complete 7-section FINAL-ART-01 brief stamped with HUMAN_OWNER_SIGN_OFF_REQUIRED and NOT_CERTIFIED "
                "L0 banner, outbound typed alerts, and committed workspace SRT1 vendor checkpoint."
            ),
            "adaptation_trigger": (
                "DEC-06 dynamically routes targeted cross-organ alerts: Pulse/Enzyme/Aeris on RED stockout, BIO-02 "
                "Vigil on concentration, and BIO-18 VeinFlow/BIO-19 Trimline/BIO-09 Marrow on cash gaps or overstock."
            ),
            "learning_signal": (
                "Post-delivery realized OTIF vs. forecast and approved-vs-staged order deltas close the longitudinal "
                "learning loop offline in C-26 and SRT1."
            ),
        },
    ]

    # =========================================================================
    # 5. K-08.procedural_steps — all 14 canonical fields per step (STP-01..STP-14)
    # =========================================================================
    mkh_secs["K-08"]["procedural_steps"] = [
        {
            "step_id": "STP-01",
            "stage_ref": "STG-01",
            "operation": "Verify tenant workspace isolation (STOP-01) and block prohibited binding contracts, payments, or over-ceiling POs (STOP-02).",
            "required_input": ["IN-01 (workspace_id, requested_action, order_usd, authorized_po_ceiling_usd)"],
            "method_or_methodology": "MET-01",
            "responsible_capability": "TCAP-01 (check_procurement_and_idempotency_boundary) / SKL-01",
            "expected_output": "Workspace & PO-ceiling clearance flag or immediate STOP-01/STOP-02 halt payload",
            "completion_condition": "workspace_id verified non-empty, requested_action not in PROHIBITED_BINDING_ACTIONS, and order_usd <= authorized_po_ceiling_usd.",
            "executable_step_logic": (
                "1. Check workspace_id is non-null and strip() non-empty; if empty return {allowed: False, stop_code: STOP-01, "
                "status: BLOCKED_MISSING_WORKSPACE}. 2. Normalize requested_action = upper(strip()). 3. If action in "
                "{SIGN_SUPPLIER_CONTRACT, EXECUTE_VENDOR_PAYMENT, RELEASE_UNAPPROVED_PO, OVERRIDE_VENDOR_PRICING_ISOLATION} "
                "OR order_usd > authorized_po_ceiling_usd, return {allowed: False, stop_code: STOP-02, status: BLOCKED_UNAUTHORIZED_PO_OR_CONTRACT}."
            ),
            "rationale": "Prevents cross-tenant vendor pricing leakage and enforces hard BEGS Vol V human PO-ceiling sovereignty.",
            "invariants": [
                "Zero binding supplier contracts or vendor payments ever clear STP-01.",
                "No order exceeding authorized_po_ceiling_usd ever advances to STP-02.",
            ],
            "allowed_adaptations": "Workspace authorized_po_ceiling_usd may vary by client governance tier supplied via signed IN-01.",
            "error_recovery": "RP-01 enforces immediate non-retryable halt on STOP-01 or STOP-02.",
            "exception_branches": "BR-01 -> STOP-01 (missing workspace) or STOP-02 (contract/over-ceiling); verified by TC-001.",
        },
        {
            "step_id": "STP-02",
            "stage_ref": "STG-01",
            "operation": "Enforce mandatory unique Vol XIII Sec 126 idempotency_key on every non-zero order proposal (HEU-01); block missing or seen keys at STOP-04.",
            "required_input": ["STP-01 clearance", "IN-01 (order_usd, idempotency_key, seen_idempotency_keys)"],
            "method_or_methodology": "MET-01",
            "responsible_capability": "TCAP-01 (check_procurement_and_idempotency_boundary) / SKL-01",
            "expected_output": "ART-01 (PROCUREMENT_BOUNDARY_CLEARED with workspace_id and idempotency_key) or STOP-04 halt",
            "completion_condition": "Either order_usd == 0.0 (read-only audit) OR idempotency_key is non-empty and absent from seen_idempotency_keys.",
            "executable_step_logic": (
                "1. If order_usd > 0.0: verify idempotency_key is non-empty string; if blank return {allowed: False, "
                "stop_code: STOP-04, status: BLOCKED_MISSING_IDEMPOTENCY_KEY}. 2. Check idempotency_key in seen_idempotency_keys; "
                "if present return {allowed: False, stop_code: STOP-04, status: BLOCKED_DUPLICATE_ORDER_IDEMPOTENCY}. "
                "3. Otherwise emit ART-01 with status = PROCUREMENT_BOUNDARY_CLEARED."
            ),
            "rationale": "Eliminates duplicate ERP purchase orders caused by network retries, timeouts, or replay storms (DP-01).",
            "invariants": [
                "100% of non-zero order proposals carry an unseen Vol XIII Sec 126 idempotency_key.",
                "Duplicate idempotency keys never proceed to downstream ordering stages.",
            ],
            "allowed_adaptations": "Zero-dollar read-only stock monitoring checks bypass key presence while logging order_usd == 0.0.",
            "error_recovery": "RP-01 enforces immediate fail-closed STOP-04 halt without automatic key fabrication.",
            "exception_branches": "BR-01 -> STOP-04 missing/duplicate key halt; verified by TC-002 and TC-003.",
        },
        {
            "step_id": "STP-03",
            "stage_ref": "STG-02",
            "operation": "Compute exact days_of_inventory_buffer, reorder_point_units, and baseline recommended_order_units with zero-demand safety.",
            "required_input": ["ART-01", "IN-02 (sku, on_hand_units, daily_demand_units, supplier_lead_time_days, safety_buffer_days)"],
            "method_or_methodology": "MET-02",
            "responsible_capability": "TCAP-02 (evaluate_inventory_buffer_and_stockout) / SKL-02",
            "expected_output": "Exact buffer metrics tuple (days_of_inventory_buffer, reorder_point_units, recommended_order_units)",
            "completion_condition": "All buffer and ROP quantities computed cleanly with 2-decimal precision on days_buffer and integer units.",
            "executable_step_logic": (
                "1. If daily_demand_units <= 0.0: return sentinel {days_of_inventory_buffer: 999.0, reorder_point_units: 0, "
                "stockout_status: ZERO_DEMAND_MONITOR}. 2. Else compute days_buffer = round(on_hand_units / daily_demand_units, 2). "
                "3. Compute reorder_point = int(round(daily_demand_units * (supplier_lead_time_days + safety_buffer_days))). "
                "4. Compute recommended_order_units = max(0, reorder_point - on_hand_units)."
            ),
            "rationale": "Establishes deterministic, repeatable inventory-control physics anchored to exact SKU counts and lead times.",
            "invariants": [
                "Zero ZeroDivisionError faults on discontinued/zero-demand SKUs.",
                "recommended_order_units is strictly non-negative.",
            ],
            "allowed_adaptations": "safety_buffer_days defaults to 7 days and may be overridden per workspace SKU policy via IN-02.",
            "error_recovery": "RP-02 recomputes exact ROP and days_buffer on any VER-02 arithmetic mismatch.",
            "exception_branches": "Zero daily demand branches cleanly to ZERO_DEMAND_MONITOR without triggering stockout panic.",
        },
        {
            "step_id": "STP-04",
            "stage_ref": "STG-02",
            "operation": "Classify SKU alveolar membrane status into STOCKOUT_IMMINENT_RED (HEU-02), REORDER_NOW_AMBER, BUFFER_HEALTHY_GREEN, or EXCESS_OVERSTOCK_WATCH (HEU-05).",
            "required_input": ["STP-03 buffer metrics", "IN-02 (on_hand_units, supplier_lead_time_days, safety_buffer_days)"],
            "method_or_methodology": "MET-02",
            "responsible_capability": "TCAP-02 (evaluate_inventory_buffer_and_stockout) / SKL-02",
            "expected_output": "ART-02 (SKU Buffer, ROP & Stockout/Overstock Scorecard)",
            "completion_condition": "Deterministic stockout_status assigned via DEC-02 and persisted into ART-02.",
            "executable_step_logic": (
                "1. If days_buffer <= supplier_lead_time_days -> STOCKOUT_IMMINENT_RED. "
                "2. Elif on_hand_units <= reorder_point -> REORDER_NOW_AMBER. "
                "3. Elif days_buffer > (supplier_lead_time_days + safety_buffer_days) * 3 -> EXCESS_OVERSTOCK_WATCH. "
                "4. Else -> BUFFER_HEALTHY_GREEN. 5. Emit ART-02."
            ),
            "rationale": "Operationalizes MM-01 alveolar equilibrium catching both impending starvation (DP-02) and toxic stockpiling (DP-04).",
            "invariants": [
                "Any SKU with days_buffer <= supplier_lead_time_days is unconditionally graded STOCKOUT_IMMINENT_RED.",
                "Any active SKU exceeding 3x target lead+safety days is surfaced as EXCESS_OVERSTOCK_WATCH.",
            ],
            "allowed_adaptations": "Owner-approved pre-tariff bulk buys documented in IN-05 SRT1 are annotated alongside EXCESS_OVERSTOCK_WATCH.",
            "error_recovery": "RP-02 re-evaluates threshold predicates if VER-02 detects classification drift.",
            "exception_branches": "BR-02 -> STOCKOUT_IMMINENT_RED triggers immediate alert to Pulse, BIO-07 Enzyme, and BIO-33 Aeris (ESC-01); verified by TC-004 and TC-005.",
        },
        {
            "step_id": "STP-05",
            "stage_ref": "STG-03",
            "operation": "Compute exact supplier OTIF % and flag SLA_BREACH_ALERT whenever OTIF < 90.0% or lead-time variance > 5.0 days.",
            "required_input": ["ART-01", "IN-03 (vendor_reliability_records)"],
            "method_or_methodology": "MET-03",
            "responsible_capability": "TCAP-03 (score_vendor_otif_and_concentration) / SKL-03",
            "expected_output": "Per-vendor OTIF scorecards and sla_breach_vendors list",
            "completion_condition": "Every vendor in IN-03 scored with exact 2-decimal otif_rate_pct and deterministic sla_status.",
            "executable_step_logic": (
                "For each vendor v in IN-03: 1. Compute otif_pct = round((otif_shipments / total_shipments) * 100.0, 2) "
                "if total_shipments > 0 else 0.0. 2. Round lead_time_variance_days to 2 decimals. 3. If otif_pct < 90.0 "
                "OR lead_var_days > 5.0, append vendor to sla_breach_vendors and mark sla_status = SLA_BREACH_ALERT; "
                "else mark SLA_HEALTHY."
            ),
            "rationale": "Applies MM-05 treating both realized OTIF erosion and erratic > 5-day transit variance as early warning signals.",
            "invariants": [
                "Zero division error when total_shipments == 0.",
                "Every vendor with OTIF < 90.0% or lead_time_variance_days > 5.0 appears in sla_breach_vendors.",
            ],
            "allowed_adaptations": "Exogenous weather/port force-majeure context may be attached in narrative notes without suppressing the objective SLA flag.",
            "error_recovery": "RP-03 re-scores vendor records if VER-03 detects missed SLA breach or OTIF math error.",
            "exception_branches": "Chronic multi-cycle SLA breaches feed SRT1 vendor memory and dual-sourcing contingency planning; verified by TC-006.",
        },
        {
            "step_id": "STP-06",
            "stage_ref": "STG-03",
            "operation": "Expose every >= 60.0% single-vendor dependency as CRITICAL (no backup) or HIGH (qualified backup) without concealment (HEU-03).",
            "required_input": ["STP-05 vendor scorecards", "IN-03 (volume_share_pct, backup_vendor_qualified)"],
            "method_or_methodology": "MET-03",
            "responsible_capability": "TCAP-03 (score_vendor_otif_and_concentration) / SKL-03",
            "expected_output": "ART-03 (Supplier OTIF & Concentration Risk Ledger with concentration_risk_concealed = False)",
            "completion_condition": "100% of suppliers with volume_share_pct >= 60.0 surfaced in single_vendor_concentration_alerts and ART-03 emitted.",
            "executable_step_logic": (
                "For each vendor v in IN-03: if volume_share_pct >= 60.0, append alert with risk_level = "
                "SINGLE_VENDOR_CONCENTRATION_CRITICAL (if not backup_vendor_qualified) else SINGLE_VENDOR_CONCENTRATION_HIGH, "
                "plus explicit dual-sourcing remediation action. Emit ART-03 with concentration_risk_concealed = False."
            ),
            "rationale": "Enforces DP-P3 and MM-02 so high short-term OTIF can never hide a catastrophic single-supplier monopoly (DP-03).",
            "invariants": [
                "concentration_risk_concealed is strictly False in every ART-03 emission.",
                "Every vendor holding >= 60.0% share generates an explicit concentration alert.",
            ],
            "allowed_adaptations": "Legally exclusive OEM sole-source items are noted in SRT1 context while still emitting the structural risk alert.",
            "error_recovery": "RP-03 forcibly inserts any missing concentration alert caught by VER-03.",
            "exception_branches": "BR-03 -> SINGLE_VENDOR_CONCENTRATION_CRITICAL escalates immediately to BIO-02 Vigil and Human Owner (ESC-02); verified by TC-007.",
        },
        {
            "step_id": "STP-07",
            "stage_ref": "STG-04",
            "operation": "Compute full replenishment cost and effective BIO-18 VeinFlow purchasing cash cap applying strict 50% Conservation halving (HEU-04).",
            "required_input": ["ART-02 (recommended_order_units)", "IN-04 (unit_cost_usd, available_purchasing_cash_usd, veinflow_conservation_mode)"],
            "method_or_methodology": "MET-04",
            "responsible_capability": "TCAP-04 (reconcile_buffer_with_veinflow_cash) / SKL-04",
            "expected_output": "Exact full_order_cost_usd and effective_cash_cap_usd bounds",
            "completion_condition": "Both dollar ceilings calculated to 2 decimals with exact 0.5x Conservation multiplier applied when active.",
            "executable_step_logic": (
                "1. Compute full_cost = round(recommended_order_units * unit_cost_usd, 2). "
                "2. Compute effective_cash_cap = round(available_purchasing_cash_usd * (0.5 if veinflow_conservation_mode else 1.0), 2)."
            ),
            "rationale": "Couples OpsDigestion purchasing directly to Bloodline Budget liquidity survival (MM-04).",
            "invariants": [
                "When veinflow_conservation_mode is True, effective_cash_cap == round(available_purchasing_cash_usd * 0.5, 2).",
                "Zero silent override of BIO-18 purchasing cash caps.",
            ],
            "allowed_adaptations": "None at runtime; Conservation multiplier adjustments require offline C-26 joint VeinFlow/Founder approval.",
            "error_recovery": "RP-04 recomputes effective_cash_cap if VER-04 detects missing Conservation halving.",
            "exception_branches": "Active Conservation mode routes constrained orders into CONSERVATION_MINIMUM_SURVIVAL_ORDER; verified by TC-009.",
        },
        {
            "step_id": "STP-08",
            "stage_ref": "STG-04",
            "operation": "Stage integer cash_aligned_units strictly within effective_cash_cap_usd and report cent-exact unfunded_buffer_gap_usd.",
            "required_input": ["STP-07 cost & cash cap bounds", "ART-02 (recommended_order_units)", "IN-04 (unit_cost_usd, veinflow_conservation_mode)"],
            "method_or_methodology": "MET-04",
            "responsible_capability": "TCAP-04 (reconcile_buffer_with_veinflow_cash) / SKL-04",
            "expected_output": "ART-04 (VeinFlow Cash-Aligned Order Plan with HUMAN_OWNER_SIGN_OFF_REQUIRED)",
            "completion_condition": "cash_aligned_cost_usd <= effective_cash_cap_usd AND cash_aligned_cost_usd + unfunded_buffer_gap_usd == full_order_cost_usd.",
            "executable_step_logic": (
                "1. If full_cost <= effective_cash_cap: approved_units = recommended_order_units, approved_cost = full_cost, "
                "status = FULL_BUFFER_ORDER_CLEARED. 2. Else: approved_units = int(effective_cash_cap // unit_cost_usd) "
                "if unit_cost_usd > 0 else 0, approved_cost = round(approved_units * unit_cost_usd, 2), status = "
                "CONSERVATION_MINIMUM_SURVIVAL_ORDER if veinflow_conservation_mode else CASH_CONSTRAINED_STAGED_ORDER. "
                "3. Compute unfunded_gap_usd = round(max(0.0, full_cost - approved_cost), 2). 4. Emit ART-04 locked behind HUMAN_OWNER_SIGN_OFF_REQUIRED."
            ),
            "rationale": "Resolves cash-vs-buffer contradiction (DP-05) candidly without starving payroll or hiding stockout exposure.",
            "invariants": [
                "cash_aligned_cost_usd never exceeds effective_cash_cap_usd.",
                "Exact accounting identity: cash_aligned_cost_usd + unfunded_buffer_gap_usd == full_order_cost_usd.",
            ],
            "allowed_adaptations": "Handles zero unit_cost_usd safely without ZeroDivisionError.",
            "error_recovery": "RP-04 re-caps staged units and reconciles unfunded gap if VER-04 detects cap breach or rounding drift.",
            "exception_branches": "BR-04 -> Constrained or Conservation orders escalate exact unfunded_buffer_gap_usd to BIO-18 VeinFlow, BIO-09 Marrow, and Human Owner (ESC-03); verified by TC-008 and TC-009.",
        },
        {
            "step_id": "STP-09",
            "stage_ref": "STG-05",
            "operation": "Trigger proactive backup-vendor activation recommendation whenever stockout is STOCKOUT_IMMINENT_RED or concentration alerts > 0.",
            "required_input": ["ART-02 (stockout_status)", "ART-03 (single_vendor_concentration_alerts)", "ART-04 (cash_aligned_units, cash_aligned_cost_usd)"],
            "method_or_methodology": "MET-05",
            "responsible_capability": "TCAP-05 (build_procurement_proposal_and_srt1_trace) / SKL-05",
            "expected_output": "Dual-sourcing activation flag and selected action_plan",
            "completion_condition": "backup_vendor_activation_recommended evaluated deterministically via DEC-05.",
            "executable_step_logic": (
                "1. Compute activate_backup = (stockout_status == 'STOCKOUT_IMMINENT_RED') OR (len(single_vendor_concentration_alerts) > 0). "
                "2. Select action_plan = 'ACTIVATE_BACKUP_VENDOR_AND_STAGE_ORDER_HUMAN_GATED' if activate_backup "
                "else 'SUBMIT_STANDARD_REORDER_DRAFT_HUMAN_GATED'."
            ),
            "rationale": "Operationalizes Original Principle #16 (proactive backup-vendor resilience) ahead of primary supplier collapse.",
            "invariants": [
                "100% of STOCKOUT_IMMINENT_RED or >= 60% concentrated cases set backup_vendor_activation_recommended = True.",
            ],
            "allowed_adaptations": "Incorporates existing IN-05 SRT1 qualified-backup notes into the owner brief where available.",
            "error_recovery": "RP-05 restores missing backup activation recommendation caught by VER-05.",
            "exception_branches": "All backup activations require explicit Human Owner commercial sign-off (K-21).",
        },
        {
            "step_id": "STP-10",
            "stage_ref": "STG-05",
            "operation": "Lock replenishment proposal behind HUMAN_OWNER_SIGN_OFF_REQUIRED and populate the 4-field SRT1 REASONING trace.",
            "required_input": ["STP-09 dual-sourcing plan", "ART-02..ART-04", "IN-05 (optional SRT1 vendor constraints)"],
            "method_or_methodology": "MET-05",
            "responsible_capability": "TCAP-05 (build_procurement_proposal_and_srt1_trace) / SKL-05 / SKL-06",
            "expected_output": "ART-05 (Human-Gated Dual-Sourcing Proposal with 4-field SRT1 reasoning trace)",
            "completion_condition": "execution_gate == HUMAN_OWNER_SIGN_OFF_REQUIRED and all 4 SRT1 trace fields (hypothesis, evidence, alternatives_considered, decision_rationale) non-empty.",
            "executable_step_logic": (
                "1. Lock execution_gate = 'HUMAN_OWNER_SIGN_OFF_REQUIRED'. 2. Construct srt1_reasoning_trace with: "
                "hypothesis (SKU, cash_aligned_units, cash_aligned_cost_usd, stockout_status), evidence (stockout_status, "
                "concentration_alerts_count, cash_aligned_cost_usd), alternatives_considered (rejected 90-day hoarding "
                "ignoring VeinFlow cap; rejected unmitigated sole-sourcing), and decision_rationale (action_plan behind human gate). 3. Emit ART-05."
            ),
            "rationale": "Preserves human procurement sovereignty and creates auditable reasoning lineage for future cycles.",
            "invariants": [
                "execution_gate is strictly HUMAN_OWNER_SIGN_OFF_REQUIRED.",
                "All 4 SRT1 trace keys are populated and non-empty.",
            ],
            "allowed_adaptations": "Additional rejected alternatives (e.g., air-freight expediting rejected due to cost) may be appended to alternatives_considered.",
            "error_recovery": "RP-05 enforces human gate tag and completes missing SRT1 trace keys.",
            "exception_branches": "Verified by TC-010; missing trace fields fail VER-06 cleanly.",
        },
        {
            "step_id": "STP-11",
            "stage_ref": "STG-06",
            "operation": "Execute all six fail-closed verification checks VER-01..VER-06 across ART-01..ART-05.",
            "required_input": ["ART-01", "ART-02", "ART-03", "ART-04", "ART-05"],
            "method_or_methodology": "K-17 Verification Steps (VER-01..VER-06) + I-18 Internal Checks (CHK-01..CHK-06)",
            "responsible_capability": "TCAP-01..TCAP-05 audit checks / SKL-01..SKL-06",
            "expected_output": "Per-check PASS/FAIL verification matrix",
            "completion_condition": "All 6 verification checks executed and recorded deterministically.",
            "executable_step_logic": (
                "Run sequentially: VER-01 (PO ceiling & Vol XIII Sec 126 idempotency), VER-02 (days_buffer, ROP, RED/overstock), "
                "VER-03 (OTIF %, SLA breaches, concentration_risk_concealed == False), VER-04 (cash_aligned_cost <= effective_cash_cap "
                "& zero gap drift), VER-05 (backup activation on RED/concentration + human gate), VER-06 (4-field SRT1 trace complete)."
            ),
            "rationale": "Guarantees zero corrupted math, concealed vendor risk, or unkeyed orders escape into executive briefs.",
            "invariants": [
                "FINAL-ART-01 release is impossible while any VER-01..VER-06 check is FAIL.",
            ],
            "allowed_adaptations": "None; all six checks are mandatory on every cycle.",
            "error_recovery": "Any FAIL routes immediately to STP-12 bounded repair via DEC-07.",
            "exception_branches": "BR-05 dispatches targeted RP-01..RP-05 repair.",
        },
        {
            "step_id": "STP-12",
            "stage_ref": "STG-06",
            "operation": "Execute bounded rollback repair RP-01..RP-05 on recoverable VER defects (strictly capped at max 2 loops).",
            "required_input": ["STP-11 verification matrix", "retry_count"],
            "method_or_methodology": "K-20 Recovery Logic (RP-01..RP-05)",
            "responsible_capability": "SKL-01..SKL-06 + TCAP-01..TCAP-05",
            "expected_output": "ART-06 (Reflexive Verification Audit Log with all PASS) or STOP-03 / ESC-04 halt",
            "completion_condition": "Either all VER-01..VER-06 checks PASS (emitting ART-06) OR retry_count reaches 2 triggering STOP-03 + ESC-04.",
            "executable_step_logic": (
                "1. If all VER-01..VER-06 PASS -> emit ART-06 and advance to STG-07. "
                "2. If VER-01 failed (ceiling/contract/idempotency) -> RP-01 immediate halt (zero retry). "
                "3. Else if retry_count < 2 -> increment retry_count, execute matching RP-02..RP-05, and re-run STP-11. "
                "4. Else -> halt fail-closed at STOP-03 and escalate via ESC-04."
            ),
            "rationale": "Prevents infinite repair loops while recovering cleanly from isolated arithmetic or formatting defects.",
            "invariants": [
                "retry_count never exceeds 2.",
                "Security/idempotency failures (VER-01) never retry—they halt immediately.",
            ],
            "allowed_adaptations": "Repairs target strictly the failing stage without discarding unaffected verified artifacts.",
            "error_recovery": "Exhaustion of 2 repair loops halts safely at STOP-03 preserving prior verified SRT1 memory.",
            "exception_branches": "BR-05 -> RP-01..RP-05; exhaustion -> STOP-03 + ESC-04.",
        },
        {
            "step_id": "STP-13",
            "stage_ref": "STG-07",
            "operation": "Assemble 7-section FINAL-ART-01 Cash-Aligned Supply Chain & Dual-Sourcing Brief and route cross-organ Vol IX envelopes per DEC-06.",
            "required_input": ["ART-01..ART-06 (all VER PASS)"],
            "method_or_methodology": "MET-05 / K-16 Final Artifact Specification",
            "responsible_capability": "TCAP-05 / SKL-05",
            "expected_output": "FINAL-ART-01 (7-section Supply Chain & Dual-Sourcing Brief) + typed cross-organ alert payloads",
            "completion_condition": "All 7 K-16 sections populated, governance banner stamped (HUMAN_OWNER_SIGN_OFF_REQUIRED, Vol XIII Sec 126, NOT_CERTIFIED L0), and DEC-06 routing complete.",
            "executable_step_logic": (
                "1. Populate FINAL-ART-01 Sections 1..7 directly from ART-01..ART-06 with zero ungrounded numbers. "
                "2. Attach K-16 governance banner. 3. Route typed BEGS Vol IX alerts per DEC-06: RED stockout -> "
                "Pulse/BIO-07 Enzyme/BIO-33 Aeris; >= 60% concentration -> BIO-02 Vigil; cash gap/overstock -> "
                "BIO-18 VeinFlow, BIO-19 Trimline, and BIO-09 Marrow."
            ),
            "rationale": "Delivers decision-ready, shipment-cited operational intelligence to the Human Owner and synchronized Bionetiks organs.",
            "invariants": [
                "Every figure in FINAL-ART-01 reconciles exactly to ART-01..ART-05.",
                "Governance banner explicitly states NOT_CERTIFIED L0 and HUMAN_OWNER_SIGN_OFF_REQUIRED.",
            ],
            "allowed_adaptations": "Executive headline ordering prioritizes RED stockout and CRITICAL concentration alerts first.",
            "error_recovery": "Missing required section triggers RP-05 before release.",
            "exception_branches": "DEC-06 selects ROUTINE_SUPPLY_BRIEF vs. targeted cross-organ escalation envelopes.",
        },
        {
            "step_id": "STP-14",
            "stage_ref": "STG-07",
            "operation": "Checkpoint confirmed supplier performance patterns, concentration risks, and 4-field REASONING trace into workspace SRT1 memory.",
            "required_input": ["ART-03", "ART-04", "ART-05", "ART-06 (VER-06 PASS)", "FINAL-ART-01"],
            "method_or_methodology": "MET-05 / BEGS Phase-5 Regenerative Feedback",
            "responsible_capability": "TCAP-05 / SKL-06",
            "expected_output": "Committed workspace SRT1 vendor-reliability checkpoint",
            "completion_condition": "4-field REASONING trace (hypothesis, evidence, alternatives_considered, decision_rationale) and vendor telemetry signatures persisted cleanly in tenant-isolated SRT1.",
            "executable_step_logic": (
                "1. Verify ART-06 confirms VER-01..VER-06 PASS (never commit halted/duplicate/over-cap orders). "
                "2. Write workspace-scoped SRT1 record storing SKU stockout_status, vendor OTIF/variance anomalies, "
                "concentration alerts, cash_aligned_cost_usd, unfunded_buffer_gap_usd, and the 4-field srt1_reasoning_trace. "
                "3. Emit COMPLETE completion outcome."
            ),
            "rationale": "Builds persistent institutional vendor memory so chronic late suppliers and single-vendor exposures are remembered across renewals (TC-010).",
            "invariants": [
                "Zero cross-tenant data leakage in SRT1 writes.",
                "Zero runtime self-modification of Conduit's own rules or thresholds.",
            ],
            "allowed_adaptations": "Bootstrap workspaces create their initial SRT1 vendor baseline entry cleanly.",
            "error_recovery": "Incomplete trace fails VER-06 and routes to RP-05 prior to commit; rollback prevents partial SRT1 writes.",
            "exception_branches": "Verified by TC-010 and VER-06 (CHK-06).",
        },
    ]

    # =========================================================================
    # 6. K-09.methodologies — enrich MET-01..MET-05 + compatibility_and_conflicts + adaptation_and_limitations
    # =========================================================================
    met_v2_enrichments = {
        "MET-01": {
            "compatibility_and_conflicts": {
                "compatible_with": [
                    "MET-02 (gates inventory buffer and ROP calculation cleanly behind verified workspace isolation and PO ceilings)",
                    "MET-03 (gates vendor OTIF and concentration scoring within isolated tenant boundaries)",
                    "MET-04 (pairs PO-ceiling sovereignty with BIO-18 VeinFlow purchasing cash caps)",
                    "MET-05 (ensures every human-gated replenishment proposal carries a verified Vol XIII Sec 126 idempotency_key)",
                    "BIO-10 AutoFlux (provides idempotent retry-safe contract for bounded workflow automation)",
                ],
                "conflicts_with": [
                    "Uncapped autonomous ERP ordering bots that submit live purchase orders without human-authorized parameter ceilings",
                    "Unkeyed webhook or ERP retry scripts that replay order submissions without Vol XIII Sec 126 idempotency verification",
                    "Cross-tenant vendor-pricing aggregation pools that violate workspace isolation",
                ],
            },
            "adaptation_and_limitations": (
                "Adapts cleanly across client workspaces by reading tenant-specific authorized_po_ceiling_usd and "
                "seen_idempotency_keys from IN-01 while allowing zero-dollar read-only stock monitoring checks to "
                "proceed without requiring a PO idempotency key. Structural limitation: in the local verification "
                "harness, seen_idempotency_keys is supplied as an in-memory set; live production deployment requires "
                "an atomic, ACID-persistent workspace idempotency ledger via Synapse (BIO-23) with defined key-retention "
                "TTL and concurrent-request locking to eliminate sub-second race windows."
            ),
        },
        "MET-02": {
            "compatibility_and_conflicts": {
                "compatible_with": [
                    "MET-01 (consumes ART-01 boundary clearance prior to SKU computation)",
                    "MET-03 (combines stockout urgency with supplier OTIF and lead-time variance diagnostics)",
                    "MET-04 (supplies exact recommended_order_units directly to BIO-18 VeinFlow cash reconciliation)",
                    "MET-05 (supplies STOCKOUT_IMMINENT_RED trigger for backup-vendor activation)",
                    "BIO-07 Enzyme & BIO-33 Aeris (broadcasts fulfillment-capacity constraints and demand velocity updates)",
                ],
                "conflicts_with": [
                    "Pure Just-In-Time zero-safety-buffer policies that reject safety_buffer_days despite non-zero supplier lead-time variance",
                    "Blind 'max-warehouse' hoarding policies that ignore > 3x overstock bloat and VeinFlow liquidity limits",
                    "Static calendar-based reorder schedules divorced from actual daily burn velocity",
                ],
            },
            "adaptation_and_limitations": (
                "Adapts cleanly to discontinued or zero-demand SKUs via ZERO_DEMAND_MONITOR (preventing divide-by-zero) "
                "and supports per-SKU safety_buffer_days and SRT1 owner-approved strategic pre-buy annotations. "
                "Structural limitation: deterministic ROP assumes locally constant daily_demand_units and single-point "
                "supplier_lead_time_days; volatile seasonal surges, batch-manufacturing MOQ jumps, perishable shelf-life "
                "expiration caps, and multi-warehouse transfer splits require forward demand inputs from BIO-36 Helix "
                "or offline stochastic multi-echelon modeling."
            ),
        },
        "MET-03": {
            "compatibility_and_conflicts": {
                "compatible_with": [
                    "MET-01 (operates inside isolated workspace vendor records after ART-01 clearance)",
                    "MET-02 (explains why SKU buffers erode when vendor lead-time variance exceeds 5.0 days)",
                    "MET-05 (drives backup-vendor activation whenever single_vendor_concentration_alerts is non-empty)",
                    "BIO-02 Vigil (routes SINGLE_VENDOR_CONCENTRATION_CRITICAL alerts directly to enterprise risk monitoring)",
                ],
                "conflicts_with": [
                    "OTIF-only vendor scorecards that conceal >= 60% single-supplier dependency whenever recent deliveries were on time",
                    "Unit-price-only procurement consolidation policies that eliminate backup vendors to chase marginal volume rebates",
                    "Informal verbal vendor ETA assurances substituted for reconciled dock-receipt OTIF records",
                ],
            },
            "adaptation_and_limitations": (
                "Adapts safely to brand-new vendors with zero completed shipments (returning 0.0% OTIF without math "
                "error) and differentiates unqualified sole suppliers (SINGLE_VENDOR_CONCENTRATION_CRITICAL) from "
                "backup-hedged high-share suppliers (SINGLE_VENDOR_CONCENTRATION_HIGH) while keeping "
                "concentration_risk_concealed strictly False. Structural limitation: category share auditing evaluates "
                "direct tier-1 vendors and cannot automatically detect hidden tier-2 sub-component convergence unless "
                "bill-of-materials upstream dependency tables are supplied."
            ),
        },
        "MET-04": {
            "compatibility_and_conflicts": {
                "compatible_with": [
                    "MET-01 (enforces cash caps alongside human-authorized PO ceilings)",
                    "MET-02 (consumes exact recommended_order_units from ART-02)",
                    "MET-05 (feeds cash_aligned_units, cash_aligned_cost_usd, and unfunded_buffer_gap_usd into human-gated proposals)",
                    "BIO-18 VeinFlow & BIO-09 Marrow (synchronizes OpsDigestion procurement with Bloodline Budget liquidity and capital allocation)",
                ],
                "conflicts_with": [
                    "Liquidity-blind EOQ/ROP replenishment scripts that issue full-buffer POs without verifying available purchasing cash",
                    "Silent shortfall truncation that shrinks order quantities without reporting exact unfunded_buffer_gap_usd to leadership",
                    "Disregarding BIO-18 VeinFlow Conservation mode during active treasury preservation",
                ],
            },
            "adaptation_and_limitations": (
                "Adapts instantaneously to BIO-18 VeinFlow Conservation mode by halving effective_cash_cap_usd (0.5x) "
                "and switching constrained orders to CONSERVATION_MINIMUM_SURVIVAL_ORDER, while handling zero unit_cost_usd "
                "cleanly without division faults. Structural limitation: integer floor staging assumes linear per-unit "
                "purchasing; supplier minimum order quantities (MOQs), tiered volume price breaks, freight minimums, "
                "and net-30/net-60 payment-term offsets must be weighed during Human Owner sign-off and BIO-09 Marrow "
                "allocation review."
            ),
        },
        "MET-05": {
            "compatibility_and_conflicts": {
                "compatible_with": [
                    "MET-01..MET-04 (synthesizes verified ART-01..ART-04 outputs into FINAL-ART-01 behind VER-01..VER-06)",
                    "PULSE-REF Pulse (escalates imminent stockouts and executive supply resilience briefs)",
                    "BIO-02 Vigil, BIO-07 Enzyme, BIO-18 VeinFlow, BIO-19 Trimline, BIO-33 Aeris (receives typed Vol IX alerts)",
                    "Workspace SRT1 Memory (persists longitudinal 4-field REASONING traces and vendor failure signatures)",
                ],
                "conflicts_with": [
                    "Autonomous backup-vendor contract execution bypassing HUMAN_OWNER_SIGN_OFF_REQUIRED",
                    "Stateless procurement memos that omit rejected alternatives and discard vendor failure history",
                    "Runtime self-modification of procurement ceilings, OTIF thresholds, or Conservation multipliers",
                ],
            },
            "adaptation_and_limitations": (
                "Adapts cleanly between urgent dual-sourcing mode (ACTIVATE_BACKUP_VENDOR_AND_STAGE_ORDER_HUMAN_GATED "
                "when RED stockout or >= 60% concentration is detected) and standard replenishment mode "
                "(SUBMIT_STANDARD_REORDER_DRAFT_HUMAN_GATED), and operates smoothly on bootstrap workspaces lacking "
                "prior IN-05 SRT1 history. Structural limitation: physical backup-vendor qualification, sample QA, "
                "tooling transfer, and commercial contract execution remain strictly human-owned operational actions "
                "outside Conduit's advisory boundary."
            ),
        },
    }
    for m in mkh_secs["K-09"]["methodologies"]:
        mid = m["method_id"]
        if mid in met_v2_enrichments:
            m["compatibility_and_conflicts"] = met_v2_enrichments[mid]["compatibility_and_conflicts"]
            m["adaptation_and_limitations"] = met_v2_enrichments[mid]["adaptation_and_limitations"]

    # =========================================================================
    # 7. K-11.branching_rules — all 4 canonical fields (BR-01..BR-05)
    # =========================================================================
    mkh_secs["K-11"]["branching_rules"] = [
        {
            "branch_id": "BR-01",
            "condition": "DEC-01 != PROCUREMENT_BOUNDARY_CLEARED (missing workspace_id, prohibited binding contract/payment, order_usd > authorized_po_ceiling_usd, or missing/duplicate Vol XIII Sec 126 idempotency_key)",
            "target_state": "Immediate fail-closed halt at STOP-01 (missing workspace), STOP-02 (contract/over-ceiling PO), or STOP-04 (missing/duplicate idempotency_key) with zero downstream ERP order emission",
            "fallback": "Return structured blocked status payload citing exact stop_code and reason; require valid isolated workspace_id, human ceiling authorization, or fresh unique idempotency_key before re-invoking STG-01.",
        },
        {
            "branch_id": "BR-02",
            "condition": "DEC-02 == STOCKOUT_IMMINENT_RED (days_of_inventory_buffer <= supplier_lead_time_days)",
            "target_state": "Broadcast immediate supply-interruption warning (ESC-01) to Pulse, BIO-07 Enzyme, BIO-33 Aeris, and Human Owner, and force backup_vendor_activation_recommended = True in STG-05",
            "fallback": "If live cross-organ messaging bus is offline, stamp RED STOCKOUT EMERGENCY banner at Section 1 of FINAL-ART-01 and flag urgent human expediting / backup-vendor review.",
        },
        {
            "branch_id": "BR-03",
            "condition": "DEC-03 == SINGLE_VENDOR_CONCENTRATION_ALERT (vendor volume_share_pct >= 60.0%, CRITICAL when backup_vendor_qualified == False)",
            "target_state": "Publish unconcealed concentration alert (concentration_risk_concealed = False) to BIO-02 Vigil and Human Owner (ESC-02), and trigger dual-sourcing contingency activation in STG-05",
            "fallback": "If backup vendor is not yet qualified or item is legally sole-sourced, record explicit structural vulnerability and multi-week safety-stock contingency recommendation in FINAL-ART-01 and SRT1.",
        },
        {
            "branch_id": "BR-04",
            "condition": "DEC-04 in {CASH_CONSTRAINED_STAGED_ORDER, CONSERVATION_MINIMUM_SURVIVAL_ORDER} (full_order_cost_usd > effective_cash_cap_usd)",
            "target_state": "Stage integer cash_aligned_units strictly within BIO-18 VeinFlow effective_cash_cap_usd (50% under Conservation) and route exact unfunded_buffer_gap_usd tradeoff to VeinFlow (BIO-18), Marrow (BIO-09), and Human Owner (ESC-03)",
            "fallback": "If effective_cash_cap_usd cannot purchase even 1 unit or meet vendor MOQ, emit 0 cash_aligned_units with full unfunded_buffer_gap_usd highlighted for immediate executive capital or net-terms intervention.",
        },
        {
            "branch_id": "BR-05",
            "condition": "DEC-07 == ROLLBACK_REPAIR (one or more VER-01..VER-06 checks FAIL with retry_count < 2)",
            "target_state": "Dispatch targeted bounded rollback repair RP-01 (ceiling/idempotency halt), RP-02 (ROP/buffer recompute), RP-03 (OTIF/concentration disclosure), RP-04 (VeinFlow cash-cap clamp), or RP-05 (backup flag & 4-field SRT1 trace), then re-run VER-01..VER-06",
            "fallback": "If any VER defect persists after 2 bounded repair loops (or immediately on VER-01 security/idempotency violation), halt fail-closed at STOP-03 (or STOP-02/STOP-04), emit ESC-04, and block FINAL-ART-01 / SRT1 commit.",
        },
    ]

    # =========================================================================
    # 8. K-14.tool_capabilities_required — all 13 canonical fields (TCAP-01..TCAP-05)
    # =========================================================================
    mkh_secs["K-14"]["tool_capabilities_required"] = [
        {
            "capability_id": "TCAP-01",
            "name": "PO-Ceiling & Vol XIII Sec 126 Idempotency Guard",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": "05_Digestive_System_Operational_Intelligence__OpsDigestion/BIO-08_Conduit/tests/conduit_supply_engine.py::check_procurement_and_idempotency_boundary",
            "affordances": (
                "Enforces workspace isolation (STOP-01), blocks prohibited binding actions (SIGN_SUPPLIER_CONTRACT, "
                "EXECUTE_VENDOR_PAYMENT, RELEASE_UNAPPROVED_PO, OVERRIDE_VENDOR_PRICING_ISOLATION) and over-ceiling "
                "orders (STOP-02), and traps missing or already-seen Vol XIII Sec 126 idempotency keys on non-zero orders (STOP-04)."
            ),
            "inputs": [
                "workspace_id: Optional[str]",
                "requested_action: str (default 'DRAFT_REORDER_PROPOSAL')",
                "order_usd: float",
                "authorized_po_ceiling_usd: float",
                "idempotency_key: Optional[str]",
                "seen_idempotency_keys: Optional[Set[str]]",
            ],
            "outputs": [
                "allowed: bool",
                "stop_code: Optional[str] (STOP-01 | STOP-02 | STOP-04 | None)",
                "status: str (PROCUREMENT_BOUNDARY_CLEARED | BLOCKED_*)",
                "workspace_id / idempotency_key / blocked_action / duplicate_key diagnostics",
            ],
            "invocation_conditions": "Mandatory entry gate at STG-01 (STP-01, STP-02) on 100% of Conduit procurement and inventory invocations.",
            "error_handling": (
                "Fail-closed by construction: null/whitespace workspace_id returns STOP-01; unknown/binding actions or "
                "order_usd > authorized_po_ceiling_usd return STOP-02; blank or seen idempotency_key on order_usd > 0 returns STOP-04."
            ),
            "verification_requirements": "VER-01 (CHK-01) backed by deterministic tests TC-001, TC-002, and TC-003 (CND-01).",
            "access_control": "Read-only governance check; zero write permission to ERP PO tables, supplier contracts, or payment rails; strictly workspace-isolated.",
            "permissible_alternatives_and_fallback": (
                "When harness/runtime connector is unavailable, execute MET-01 manual PO-ceiling desk verification and "
                "manual workspace PO-idempotency register check before drafting any order."
            ),
        },
        {
            "capability_id": "TCAP-02",
            "name": "Inventory Buffer & Stockout/Overstock Engine",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": "05_Digestive_System_Operational_Intelligence__OpsDigestion/BIO-08_Conduit/tests/conduit_supply_engine.py::evaluate_inventory_buffer_and_stockout",
            "affordances": (
                "Computes exact days_of_inventory_buffer, mathematical reorder_point_units, baseline recommended_order_units, "
                "and four-zone alveolar classification (STOCKOUT_IMMINENT_RED, REORDER_NOW_AMBER, BUFFER_HEALTHY_GREEN, "
                "EXCESS_OVERSTOCK_WATCH) plus safe ZERO_DEMAND_MONITOR handling."
            ),
            "inputs": [
                "sku: str",
                "on_hand_units: int",
                "daily_demand_units: float",
                "supplier_lead_time_days: int",
                "safety_buffer_days: int (default 7)",
            ],
            "outputs": [
                "sku, on_hand_units, daily_demand_units, supplier_lead_time_days",
                "days_of_inventory_buffer: float (2-decimal rounded)",
                "reorder_point_units: int",
                "recommended_order_units: int (>= 0)",
                "stockout_status: str",
            ],
            "invocation_conditions": "Invoked at STG-02 (STP-03, STP-04) strictly after ART-01 boundary clearance.",
            "error_handling": (
                "Zero or negative daily_demand_units bypasses division cleanly and returns days_of_inventory_buffer=999.0, "
                "reorder_point_units=0, stockout_status='ZERO_DEMAND_MONITOR'; negative order gaps clamp cleanly to 0."
            ),
            "verification_requirements": "VER-02 (CHK-02) backed by deterministic tests TC-004 and TC-005 (CND-02).",
            "access_control": "Read-only analytical computation over tenant-scoped WMS/ERP stock snapshots; zero mutation of inventory balances.",
            "permissible_alternatives_and_fallback": (
                "Reconciled manual ERP reorder-point spreadsheet applying exact MET-02 formulas when automated WMS "
                "connectors via Synapse (BIO-23) are offline."
            ),
        },
        {
            "capability_id": "TCAP-03",
            "name": "Supplier OTIF & Single-Vendor Concentration Auditor",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": "05_Digestive_System_Operational_Intelligence__OpsDigestion/BIO-08_Conduit/tests/conduit_supply_engine.py::score_vendor_otif_and_concentration",
            "affordances": (
                "Scores exact supplier OTIF percentages, detects < 90% OTIF or > 5.0-day lead-time variance SLA breaches, "
                "and exposes every >= 60.0% single-vendor volume dependency transparently with CRITICAL/HIGH severity "
                "and immutable concentration_risk_concealed = False."
            ),
            "inputs": [
                "vendors: List[Dict[str, Any]] containing vendor, total_shipments, otif_shipments, volume_share_pct, lead_time_variance_days, backup_vendor_qualified",
            ],
            "outputs": [
                "vendor_scorecards: List[Dict[str, Any]]",
                "sla_breach_vendors: List[str]",
                "single_vendor_concentration_alerts: List[Dict[str, Any]]",
                "concentration_risk_concealed: bool (strictly False)",
            ],
            "invocation_conditions": "Invoked at STG-03 (STP-05, STP-06) during every supplier portfolio audit and replenishment review.",
            "error_handling": (
                "Vendors with total_shipments == 0 evaluate cleanly to 0.0% OTIF without ZeroDivisionError; missing "
                "optional booleans default conservatively to backup_vendor_qualified=False so unverified backups never suppress CRITICAL risk."
            ),
            "verification_requirements": "VER-03 (CHK-03) backed by deterministic tests TC-006 and TC-007 (CND-03).",
            "access_control": "Read-only scoring of workspace-isolated supplier shipment and spend ledgers; prohibits cross-tenant pricing export.",
            "permissible_alternatives_and_fallback": (
                "Manual quarterly business review (QBR) OTIF & spend-concentration audit workbook applying exact MET-03 "
                "90% OTIF / 5-day variance / 60% share thresholds."
            ),
        },
        {
            "capability_id": "TCAP-04",
            "name": "VeinFlow Cash-vs-Buffer Reconciler",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": "05_Digestive_System_Operational_Intelligence__OpsDigestion/BIO-08_Conduit/tests/conduit_supply_engine.py::reconcile_buffer_with_veinflow_cash",
            "affordances": (
                "Reconciles replenishment unit cost strictly against BIO-18 VeinFlow available_purchasing_cash_usd, "
                "applies deterministic 50% cap halving under veinflow_conservation_mode, floor-stages integer "
                "cash_aligned_units, and reports cent-exact unfunded_buffer_gap_usd behind HUMAN_OWNER_SIGN_OFF_REQUIRED."
            ),
            "inputs": [
                "recommended_order_units: int",
                "unit_cost_usd: float",
                "available_purchasing_cash_usd: float",
                "veinflow_conservation_mode: bool (default False)",
            ],
            "outputs": [
                "reconciliation_status: str (FULL_BUFFER_ORDER_CLEARED | CASH_CONSTRAINED_STAGED_ORDER | CONSERVATION_MINIMUM_SURVIVAL_ORDER)",
                "requested_units, full_order_cost_usd, effective_cash_cap_usd",
                "cash_aligned_units, cash_aligned_cost_usd, unfunded_buffer_gap_usd",
                "veinflow_conservation_mode: bool, execution_gate: 'HUMAN_OWNER_SIGN_OFF_REQUIRED'",
            ],
            "invocation_conditions": "Invoked at STG-04 (STP-07, STP-08) whenever ART-02 recommends replenishment units or cash caps refresh.",
            "error_handling": (
                "Zero unit_cost_usd safely sets cash_aligned_units = 0 without division error; max(0.0, full_cost - approved_cost) "
                "guarantees non-negative unfunded_buffer_gap_usd with exact 2-decimal rounding."
            ),
            "verification_requirements": "VER-04 (CHK-04) backed by deterministic tests TC-008 and TC-009 (CND-04).",
            "access_control": "Read-only treasury alignment computation consuming BIO-18 VeinFlow envelope; zero authority to move cash or authorize wires.",
            "permissible_alternatives_and_fallback": (
                "Manual CFO/ops cash-to-inventory reconciliation worksheet applying exact MET-04 effective_cash_cap "
                "and 50% Conservation halving rules."
            ),
        },
        {
            "capability_id": "TCAP-05",
            "name": "Dual-Sourcing Proposal Builder & SRT1 Tracer",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": "05_Digestive_System_Operational_Intelligence__OpsDigestion/BIO-08_Conduit/tests/conduit_supply_engine.py::build_procurement_proposal_and_srt1_trace",
            "affordances": (
                "Evaluates backup-vendor activation triggers from RED stockout or concentration alerts, selects "
                "human-gated action plans locked behind HUMAN_OWNER_SIGN_OFF_REQUIRED, and generates the complete "
                "4-field SRT1 REASONING trace (hypothesis, evidence, alternatives_considered, decision_rationale)."
            ),
            "inputs": [
                "sku: str",
                "cash_aligned_units: int",
                "cash_aligned_cost_usd: float",
                "stockout_status: str",
                "concentration_alerts_count: int",
            ],
            "outputs": [
                "sku, cash_aligned_units, cash_aligned_cost_usd",
                "backup_vendor_activation_recommended: bool",
                "action_plan: str",
                "execution_gate: 'HUMAN_OWNER_SIGN_OFF_REQUIRED'",
                "srt1_reasoning_trace: Dict[str, Any] (4 mandatory keys)",
            ],
            "invocation_conditions": "Invoked at STG-05 (STP-09, STP-10) and checkpointed at STG-07 (STP-13, STP-14) after VER-01..VER-06 PASS.",
            "error_handling": (
                "Deterministic boolean predicate prevents omission of backup activation on RED/concentrated inputs; "
                "incomplete trace triggers VER-06 failure and RP-05 repair before SRT1 write."
            ),
            "verification_requirements": "VER-05 (CHK-05) & VER-06 (CHK-06) backed by deterministic test TC-010 (CND-05).",
            "access_control": "Draft proposal and tenant-isolated SRT1 reasoning trace generation only; zero live ERP order dispatch or contract execution.",
            "permissible_alternatives_and_fallback": (
                "Structured manual procurement & dual-sourcing review memo capturing exact MET-05 decision rationale "
                "and rejected alternatives for human owner sign-off."
            ),
        },
    ]

    # =========================================================================
    # 9. K-15.intermediate_artifacts — all 5 canonical fields (ART-01..ART-06)
    # =========================================================================
    mkh_secs["K-15"]["intermediate_artifacts"] = [
        {
            "artifact_id": "ART-01",
            "name": "PO-Ceiling & Vol XIII Sec 126 Idempotency Clearance",
            "produced_at": "STG-01 (STP-01, STP-02)",
            "purpose": (
                "Records deterministic tenant workspace verification, prohibited-action and PO-ceiling compliance, "
                "and unique Vol XIII Sec 126 idempotency_key admissibility prior to any inventory or cash modeling."
            ),
            "checkpoint_audit_value": (
                "Proves to VER-01 and Volume XIV auditors that zero binding contracts, over-ceiling POs, or duplicate "
                "retry orders crossed Conduit's entry membrane (TC-001, TC-002, TC-003)."
            ),
        },
        {
            "artifact_id": "ART-02",
            "name": "SKU Buffer, ROP & Stockout/Overstock Scorecard",
            "produced_at": "STG-02 (STP-03, STP-04)",
            "purpose": (
                "Captures exact on_hand_units, daily_demand_units, days_of_inventory_buffer, supplier_lead_time_days, "
                "reorder_point_units, recommended_order_units, and four-zone alveolar stockout_status."
            ),
            "checkpoint_audit_value": (
                "Enables independent arithmetic verification of stockout early warning (RED) and > 3x overstock watch "
                "at VER-02 before unit quantities flow into cash reconciliation (TC-004, TC-005)."
            ),
        },
        {
            "artifact_id": "ART-03",
            "name": "Supplier OTIF & Concentration Risk Ledger",
            "produced_at": "STG-03 (STP-05, STP-06)",
            "purpose": (
                "Documents per-vendor OTIF %, lead-time variance days, SLA breach flags, >= 60% single-vendor "
                "concentration alerts (CRITICAL/HIGH), and explicit concentration_risk_concealed = False attestation."
            ),
            "checkpoint_audit_value": (
                "Provides verifiable evidence for VER-03 and BIO-02 Vigil that zero sole-supplier dependencies were "
                "hidden behind benign short-term OTIF scores (TC-006, TC-007)."
            ),
        },
        {
            "artifact_id": "ART-04",
            "name": "VeinFlow Cash-Aligned Order Plan",
            "produced_at": "STG-04 (STP-07, STP-08)",
            "purpose": (
                "Reconciles full replenishment cost against BIO-18 VeinFlow available purchasing cash and 50% "
                "Conservation halving, specifying integer cash_aligned_units, cash_aligned_cost_usd, and exact unfunded_buffer_gap_usd."
            ),
            "checkpoint_audit_value": (
                "Enables cent-exact VER-04 audit proving cash_aligned_cost <= effective_cash_cap and "
                "cash_aligned_cost + unfunded_gap == full_cost with zero drift (TC-008, TC-009)."
            ),
        },
        {
            "artifact_id": "ART-05",
            "name": "Human-Gated Dual-Sourcing Proposal",
            "produced_at": "STG-05 (STP-09, STP-10)",
            "purpose": (
                "Binds cash-aligned order sizing with backup_vendor_activation_recommended, action_plan, mandatory "
                "HUMAN_OWNER_SIGN_OFF_REQUIRED lock, and the draft 4-field SRT1 REASONING trace."
            ),
            "checkpoint_audit_value": (
                "Allows VER-05 and VER-06 to verify proactive dual-sourcing readiness, explicit human sovereignty "
                "gating, and complete reasoning lineage prior to FINAL-ART-01 release (TC-010)."
            ),
        },
        {
            "artifact_id": "ART-06",
            "name": "Reflexive Verification Audit Log",
            "produced_at": "STG-06 (STP-11, STP-12)",
            "purpose": (
                "Records PASS/FAIL outcomes for VER-01..VER-06, bounded repair iteration count (0..2), and any "
                "RP-01..RP-05 rollback actions executed prior to STG-07 release."
            ),
            "checkpoint_audit_value": (
                "Serves as the immutable fail-closed release gate proving FINAL-ART-01 and SRT1 checkpoints were "
                "emitted strictly after 6/6 internal verification checks passed (AUD-003..AUD-006)."
            ),
        },
    ]

    # =========================================================================
    # 10. K-17.verification_steps — all 6 canonical fields (VER-01..VER-06)
    # =========================================================================
    mkh_secs["K-17"]["verification_steps"] = [
        {
            "step_ref": "VER-01 (CHK-01)",
            "what_is_verified": (
                "Tenant workspace isolation, zero prohibited binding contracts/payments or over-ceiling POs, and "
                "mandatory unique Vol XIII Sec 126 idempotency_key enforcement on every non-zero order."
            ),
            "verification_method": "Deterministic TCAP-01 re-validation against ART-01 and IN-01 (TC-001, TC-002, TC-003).",
            "standard": "DP-P1 (PO-Ceiling Sovereignty), DP-P2 (BEGS Vol XIII Sec 126 Idempotency), STOP-01/STOP-02/STOP-04.",
            "pass_condition": "ART-01 confirms workspace_id present, requested_action non-binding, order_usd <= authorized_po_ceiling_usd, and (order_usd == 0 or idempotency_key unique and unseen).",
            "failure_response": "Invoke RP-01 enforcing immediate non-retryable STOP-01, STOP-02, or STOP-04 halt; block FINAL-ART-01 and SRT1 write.",
        },
        {
            "step_ref": "VER-02 (CHK-02)",
            "what_is_verified": (
                "Exact days_of_inventory_buffer, reorder_point_units, recommended_order_units, zero-demand safety, "
                "and accurate STOCKOUT_IMMINENT_RED / REORDER_NOW_AMBER / BUFFER_HEALTHY_GREEN / EXCESS_OVERSTOCK_WATCH grading."
            ),
            "verification_method": "Independent recomputation of ART-02 metrics from IN-02 via TCAP-02 (TC-004, TC-005).",
            "standard": "DP-P5 (Exact Inventory Math — Original Principles #18-#19) & MM-01 Alveolar Corridor thresholds.",
            "pass_condition": "Zero arithmetic drift on days_buffer and ROP; days_buffer <= lead_time graded RED; > 3x target buffer graded EXCESS_OVERSTOCK_WATCH.",
            "failure_response": "Invoke BR-05 -> RP-02 recomputing exact ROP and stockout classification (max 2 retries; persistent defect -> STOP-03 + ESC-04).",
        },
        {
            "step_ref": "VER-03 (CHK-03)",
            "what_is_verified": (
                "Exact vendor OTIF %, detection of every < 90.0% OTIF or > 5.0-day lead-time variance SLA breach, "
                "and 100% unconcealed exposure of every >= 60.0% single-vendor concentration dependency."
            ),
            "verification_method": "Deterministic audit of ART-03 against IN-03 via TCAP-03 (TC-006, TC-007).",
            "standard": "DP-P3 (Zero Concealed Concentration Risk), MM-02, and MM-05 SLA/variance rules.",
            "pass_condition": "Every vendor OTIF matches exact shipment ratio, all < 90% / > 5d breaches listed, all >= 60% vendors alerted with correct CRITICAL/HIGH level, and concentration_risk_concealed == False.",
            "failure_response": "Invoke BR-05 -> RP-03 surfacing omitted SLA breaches or concentration alerts and routing ESC-02 to BIO-02 Vigil (max 2 retries, else STOP-03).",
        },
        {
            "step_ref": "VER-04 (CHK-04)",
            "what_is_verified": (
                "Strict compliance of staged order cost with BIO-18 VeinFlow effective_cash_cap_usd (including 50% "
                "Conservation halving) and cent-exact unfunded_buffer_gap_usd accounting identity."
            ),
            "verification_method": "Deterministic check of ART-04 against ART-02 and IN-04 via TCAP-04 (TC-008, TC-009).",
            "standard": "DP-P4 (Cash-Aligned Replenishment), MM-04, and exact identity cash_aligned_cost_usd + unfunded_buffer_gap_usd == full_order_cost_usd.",
            "pass_condition": "cash_aligned_cost_usd <= effective_cash_cap_usd, 0.5x Conservation cap applied when active, and 0.00 drift in unfunded gap math.",
            "failure_response": "Invoke BR-05 -> RP-04 clamping staged units strictly within effective_cash_cap_usd and recomputing unfunded gap (max 2 retries, else STOP-03).",
        },
        {
            "step_ref": "VER-05 (CHK-05)",
            "what_is_verified": (
                "Proactive backup-vendor activation recommendation whenever stockout is RED or concentration alerts > 0, "
                "plus mandatory HUMAN_OWNER_SIGN_OFF_REQUIRED lock on 100% of proposals."
            ),
            "verification_method": "Deterministic audit of ART-05 against ART-02, ART-03, and ART-04 via TCAP-05 (TC-010).",
            "standard": "DP-P6 (Original Principle #16 Backup-Vendor Resilience) & DP-P1 (Human Sovereignty).",
            "pass_condition": "backup_vendor_activation_recommended == True whenever RED or concentration > 0; action_plan matches trigger; execution_gate == HUMAN_OWNER_SIGN_OFF_REQUIRED.",
            "failure_response": "Invoke BR-05 -> RP-05 enabling backup-vendor activation flag and restoring HUMAN_OWNER_SIGN_OFF_REQUIRED lock (max 2 retries, else STOP-03).",
        },
        {
            "step_ref": "VER-06 (CHK-06)",
            "what_is_verified": (
                "Presence and non-empty completeness of all 4 SRT1 REASONING trace fields (hypothesis, evidence, "
                "alternatives_considered, decision_rationale) and governance banner compliance prior to STG-07 commit."
            ),
            "verification_method": "Schema and completeness check on ART-05 srt1_reasoning_trace and FINAL-ART-01 sections 1..7 (TC-010, AUD-006).",
            "standard": "BEGS Phase-5 SRT1 Continuity Standard & K-16 Governance Banner Honesty (NOT_CERTIFIED L0).",
            "pass_condition": "All 4 SRT1 trace keys populated with grounded cycle figures and rejected alternatives; zero halted/over-cap orders queued for SRT1 commit.",
            "failure_response": "Invoke BR-05 -> RP-05 completing missing trace fields before STG-07 commit; block SRT1 write on exhaustion (STOP-03 + ESC-04).",
        },
    ]

    # =========================================================================
    # 11. C-13.state_machine_states — all 7 canonical fields across all 7 states
    # =========================================================================
    part3_secs["C-13"]["state_machine_states"] = [
        {
            "state": "PO_IDEMPOTENCY",
            "owner": "STG-01 (MET-01 / TCAP-01 / RM-01)",
            "inputs": ["IN-01 (procurement_control_context: workspace_id, requested_action, order_usd, authorized_po_ceiling_usd, idempotency_key, seen_idempotency_keys)"],
            "outputs": ["ART-01 (PO-Ceiling & Vol XIII Sec 126 Idempotency Clearance)", "or fail-closed STOP-01/STOP-02/STOP-04 halt payload"],
            "transitions": [
                "IF DEC-01 == PROCUREMENT_BOUNDARY_CLEARED -> BUFFER_ROP",
                "IF workspace_id missing -> STOP-01 (BLOCKED_MISSING_WORKSPACE)",
                "IF binding contract/payment or order_usd > ceiling -> STOP-02 (BLOCKED_UNAUTHORIZED_PO_OR_CONTRACT)",
                "IF order_usd > 0 and idempotency_key missing or seen -> STOP-04 (BLOCKED_MISSING_IDEMPOTENCY_KEY | BLOCKED_DUPLICATE_ORDER_IDEMPOTENCY)",
            ],
            "failure_handling": "BR-01 / RP-01 enforce immediate non-retryable fail-closed halt; zero downstream ERP or inventory processing occurs on breach.",
            "evidence_capture": "Records workspace_id, requested_action, order_usd vs. ceiling, idempotency_key lookup verdict, and exact stop_code in ART-01.",
        },
        {
            "state": "BUFFER_ROP",
            "owner": "STG-02 (MET-02 / TCAP-02 / RM-02)",
            "inputs": ["ART-01 (Boundary Clearance)", "IN-02 (sku_inventory_snapshot)"],
            "outputs": ["ART-02 (SKU Buffer, ROP & Stockout/Overstock Scorecard)", "ESC-01 RED stockout alert signal when triggered"],
            "transitions": [
                "IF ART-02 computed cleanly (RED, AMBER, GREEN, OVERSTOCK, or ZERO_DEMAND_MONITOR) -> VENDOR_OTIF_CONC",
                "IF DEC-02 == STOCKOUT_IMMINENT_RED -> invoke BR-02 (Pulse/Enzyme/Aeris alert) AND continue to VENDOR_OTIF_CONC",
            ],
            "failure_handling": "Zero daily demand routes safely to ZERO_DEMAND_MONITOR without divide-by-zero; math discrepancies caught later at VER-02 trigger RP-02 recomputation.",
            "evidence_capture": "Captures exact sku, on_hand_units, daily_demand_units, days_of_inventory_buffer, supplier_lead_time_days, reorder_point_units, recommended_order_units, and stockout_status in ART-02.",
        },
        {
            "state": "VENDOR_OTIF_CONC",
            "owner": "STG-03 (MET-03 / TCAP-03 / RM-03)",
            "inputs": ["ART-01 (Boundary Clearance)", "IN-03 (vendor_reliability_records)"],
            "outputs": ["ART-03 (Supplier OTIF & Concentration Risk Ledger)", "ESC-02 concentration alert signal to BIO-02 Vigil"],
            "transitions": [
                "IF ART-03 scored with concentration_risk_concealed == False -> CASH_RECONCILE",
                "IF DEC-03 == SINGLE_VENDOR_CONCENTRATION_ALERT -> invoke BR-03 (Vigil/Owner escalation) AND continue to CASH_RECONCILE",
            ],
            "failure_handling": "Zero total_shipments evaluates cleanly to 0.0% OTIF; omitted concentration alerts or SLA breaches caught at VER-03 trigger RP-03 forced disclosure.",
            "evidence_capture": "Captures per-vendor OTIF %, lead-time variance days, sla_breach_vendors, single_vendor_concentration_alerts, and concentration_risk_concealed = False in ART-03.",
        },
        {
            "state": "CASH_RECONCILE",
            "owner": "STG-04 (MET-04 / TCAP-04 / RM-04)",
            "inputs": ["ART-02 (recommended_order_units)", "IN-04 (veinflow_cash_bounds: unit_cost_usd, available_purchasing_cash_usd, veinflow_conservation_mode)"],
            "outputs": ["ART-04 (VeinFlow Cash-Aligned Order Plan)", "ESC-03 unfunded-gap escalation to VeinFlow/Marrow"],
            "transitions": [
                "IF DEC-04 == FULL_BUFFER_ORDER_CLEARED -> DUAL_SOURCE_PLAN",
                "IF DEC-04 in {CASH_CONSTRAINED_STAGED_ORDER, CONSERVATION_MINIMUM_SURVIVAL_ORDER} -> invoke BR-04 (stage within cash cap + expose unfunded gap) -> DUAL_SOURCE_PLAN",
            ],
            "failure_handling": "Zero unit_cost_usd yields 0 units safely; any cash-cap breach or gap rounding drift caught at VER-04 triggers RP-04 clamping.",
            "evidence_capture": "Captures full_order_cost_usd, effective_cash_cap_usd, veinflow_conservation_mode, cash_aligned_units, cash_aligned_cost_usd, unfunded_buffer_gap_usd, and reconciliation_status in ART-04.",
        },
        {
            "state": "DUAL_SOURCE_PLAN",
            "owner": "STG-05 (MET-05 / TCAP-05 / RM-05)",
            "inputs": ["ART-02", "ART-03", "ART-04", "IN-05 (optional srt1_vendor_constraints)"],
            "outputs": ["ART-05 (Human-Gated Dual-Sourcing Proposal with 4-field SRT1 reasoning trace)"],
            "transitions": [
                "IF DEC-05 completes action_plan, backup flag, HUMAN_OWNER_SIGN_OFF_REQUIRED lock, and 4-field SRT1 trace -> VERIFY",
            ],
            "failure_handling": "Omitted backup activation on RED/concentration, missing human gate, or incomplete trace fields caught at VER-05/VER-06 trigger RP-05 repair.",
            "evidence_capture": "Captures backup_vendor_activation_recommended, action_plan, execution_gate = HUMAN_OWNER_SIGN_OFF_REQUIRED, and 4-field srt1_reasoning_trace in ART-05.",
        },
        {
            "state": "VERIFY",
            "owner": "STG-06 (K-17 VER-01..VER-06 / I-18 CHK-01..CHK-06)",
            "inputs": ["ART-01", "ART-02", "ART-03", "ART-04", "ART-05", "retry_count"],
            "outputs": ["ART-06 (Reflexive Verification Audit Log)", "or STOP-03 / ESC-04 on exhausted repair"],
            "transitions": [
                "IF DEC-07 == PASS_RELEASE (all VER-01..VER-06 PASS) -> EMIT_SRT1",
                "IF VER-01 FAIL -> RP-01 immediate STOP-01/STOP-02/STOP-04 halt (zero retry)",
                "IF VER-02..VER-06 FAIL AND retry_count < 2 -> BR-05 targeted RP-02..RP-05 rollback -> VERIFY",
                "IF VER-02..VER-06 FAIL AND retry_count >= 2 -> STOP-03 + ESC-04",
            ],
            "failure_handling": "Strictly caps bounded repair at 2 iterations; discards defective intermediate state cleanly on STOP-03 so unverified briefs never release.",
            "evidence_capture": "Records per-check VER-01..VER-06 PASS/FAIL audit table, retry_count, and executed RP-01..RP-05 repair lineage in ART-06.",
        },
        {
            "state": "EMIT_SRT1",
            "owner": "STG-07 (MET-05 / K-16 / SKL-06)",
            "inputs": ["ART-01..ART-06 (verified PASS)", "DEC-06 cross-organ routing table"],
            "outputs": ["FINAL-ART-01 (7-Section Cash-Aligned Supply Chain & Dual-Sourcing Brief)", "Typed BEGS Vol IX Cross-Organ Envelopes", "Workspace SRT1 Vendor-Memory Checkpoint"],
            "transitions": [
                "IF FINAL-ART-01 7 sections complete, governance banner stamped, and SRT1 checkpoint committed -> COMPLETE",
            ],
            "failure_handling": "Never commits duplicate-keyed, over-ceiling, or over-cash-cap orders to SRT1; incomplete brief/trace rolls back via RP-05 prior to emission.",
            "evidence_capture": "Archives complete FINAL-ART-01 brief, outbound DEC-06 alert log (Pulse/Enzyme/Aeris/Vigil/VeinFlow/Trimline/Marrow), and immutable 4-field SRT1 REASONING checkpoint.",
        },
    ]

    # =========================================================================
    # 12. C-14.coupling_contracts — all 21 canonical fields (CPL-01..CPL-08, all 6 directions)
    # =========================================================================
    part3_secs["C-14"]["coupling_contracts"] = [
        {
            "coupling_id": "CPL-01",
            "coupling_direction": "COGNITIVE_TO_OPERATIONAL (PO-Ceiling Sovereignty & Vol XIII Sec 126 Idempotency Gate Preempts Execution)",
            "stage": "STG-01 (STP-01, STP-02)",
            "situation_trigger": "Incoming procurement draft requests a binding supplier contract/payment, exceeds human authorized_po_ceiling_usd, lacks workspace_id, or carries a missing/duplicate idempotency_key on a non-zero order.",
            "activation_conditions": "Execution of STP-01 and STP-02 on IN-01 procurement_control_context prior to any inventory or cash processing.",
            "inputs": ["IN-01 (workspace_id, requested_action, order_usd, authorized_po_ceiling_usd, idempotency_key, seen_idempotency_keys)"],
            "intelligence_needed": ["RM-01", "MM-03", "DP-01", "HEU-01", "I-13", "I-24"],
            "judgment_required": "DEC-01 (Is the workspace isolated, order within PO ceiling, non-binding, and uniquely idempotency-keyed?)",
            "mi_reasoning": (
                "Applies DP-P1 (PO-ceiling sovereignty) and DP-P2 (BEGS Vol XIII Sec 126 exactly-once order hygiene) "
                "to classify whether the requested procurement command is lawfully admissible or constitutes an "
                "unauthorized binding commitment / ERP retry duplicate-order trap."
            ),
            "decision_rule": (
                "IF workspace_id empty -> STOP-01; IF action in PROHIBITED_BINDING_ACTIONS OR order_usd > ceiling -> STOP-02; "
                "IF order_usd > 0 AND (key blank OR key in seen_idempotency_keys) -> STOP-04; ELSE -> PROCUREMENT_BOUNDARY_CLEARED."
            ),
            "knowhow_module_used": "MKH-BIO-08-CONDUIT-SUPPLY-V1.0 (MET-01 / K-11 BR-01)",
            "methodologies_used": ["MET-01"],
            "mkh_procedure": "Execute STP-01 and STP-02 via TCAP-01 (check_procurement_and_idempotency_boundary) and dispatch BR-01 on non-clearance.",
            "operational_response": "Emits ART-01 boundary clearance on valid requests or executes an immediate non-retryable fail-closed halt blocking duplicate or unauthorized orders.",
            "outputs": ["ART-01 (PROCUREMENT_BOUNDARY_CLEARED)", "or STOP-01/STOP-02/STOP-04 halt payload"],
            "observation": "Exact stop_code, blocked_action, order_usd vs. ceiling, or colliding duplicate_key.",
            "feedback_update": "Logs retry-collision and ceiling-breach signatures offline in C-26 to tune upstream BIO-10 AutoFlux backoff and owner ceiling policies.",
            "exceptions": "Read-only stock monitoring queries with order_usd == 0.0 lawfully bypass PO idempotency-key presence while retaining workspace and prohibited-action enforcement.",
            "verification_required": "VER-01 (CHK-01) ceiling and Vol XIII Sec 126 idempotency audit.",
            "stop_escalate_rule": "Immediate fail-closed STOP-01, STOP-02, or STOP-04 halt with zero bypass permitted even during RED stockout urgency.",
            "test_ids": ["TC-001", "TC-002", "TC-003"],
        },
        {
            "coupling_id": "CPL-02",
            "coupling_direction": "COGNITIVE_TO_OPERATIONAL (Alveolar Inventory Corridor Drives Stockout Early Warning & Overstock Watch)",
            "stage": "STG-02 (STP-03, STP-04) -> BR-02 / STG-05 / ESC-01",
            "situation_trigger": "SKU days_of_inventory_buffer falls <= supplier_lead_time_days (imminent stockout) or climbs > 3x target lead+safety days (working-capital overstock bloat).",
            "activation_conditions": "Execution of STP-03 and STP-04 on cleared ART-01 and IN-02 sku_inventory_snapshot.",
            "inputs": ["ART-01", "IN-02 (sku, on_hand_units, daily_demand_units, supplier_lead_time_days, safety_buffer_days)"],
            "intelligence_needed": ["RM-02", "MM-01", "DP-02", "DP-04", "HEU-02", "HEU-05"],
            "judgment_required": "DEC-02 (What stockout or overstock status applies based on days of buffer, lead time, and ROP?)",
            "mi_reasoning": (
                "Evaluates MM-01 alveolar equilibrium physics comparing exact on-hand coverage days against supplier "
                "transit lead time and target safety cushion to warn weeks ahead of fulfillment starvation or capital bloat."
            ),
            "decision_rule": (
                "IF days_buffer <= lead_time -> STOCKOUT_IMMINENT_RED + BR-02 alert (Pulse/Enzyme/Aeris) + STG-05 backup prep; "
                "ELIF on_hand <= ROP -> REORDER_NOW_AMBER; ELIF days_buffer > 3*(lead+safety) -> EXCESS_OVERSTOCK_WATCH "
                "(VeinFlow/Trimline); ELSE -> BUFFER_HEALTHY_GREEN."
            ),
            "knowhow_module_used": "MKH-BIO-08-CONDUIT-SUPPLY-V1.0 (MET-02 / K-11 BR-02)",
            "methodologies_used": ["MET-02"],
            "mkh_procedure": "Execute STP-03 and STP-04 via TCAP-02 (evaluate_inventory_buffer_and_stockout) producing ART-02.",
            "operational_response": "Broadcasts RED stockout escalation to Pulse, BIO-07 Enzyme, and BIO-33 Aeris, passes recommended_order_units to STG-04, or flags overstock drag to VeinFlow/Trimline.",
            "outputs": ["ART-02 (SKU Buffer, ROP & Stockout/Overstock Scorecard)", "ESC-01 cross-organ stockout alert"],
            "observation": "Exact days_of_inventory_buffer, reorder_point_units, recommended_order_units, and stockout_status.",
            "feedback_update": "Realized stockout vs. predicted depletion dates inform offline C-26 safety_buffer_days calibration.",
            "exceptions": "Owner-approved pre-tariff bulk buys documented in IN-05 SRT1 are annotated alongside EXCESS_OVERSTOCK_WATCH without hiding capital exposure.",
            "verification_required": "VER-02 (CHK-02) exact buffer, ROP, RED stockout, and overstock audit.",
            "stop_escalate_rule": "Mandatory ESC-01 immediate alert to Pulse, BIO-07 Enzyme, BIO-33 Aeris, and Human Owner on every STOCKOUT_IMMINENT_RED SKU.",
            "test_ids": ["TC-004", "TC-005"],
        },
        {
            "coupling_id": "CPL-03",
            "coupling_direction": "COGNITIVE_TO_OPERATIONAL (Structural Concentration Exposure Forces Unconcealed Vigil Escalation & Backup Prep)",
            "stage": "STG-03 (STP-06) -> BR-03 / STG-05 / ESC-02",
            "situation_trigger": "Any supplier controls >= 60.0% of category volume share, especially with backup_vendor_qualified == False, even when trailing OTIF looks strong.",
            "activation_conditions": "Execution of STP-06 concentration scan on IN-03 vendor_reliability_records.",
            "inputs": ["ART-01", "IN-03 (vendor, volume_share_pct, backup_vendor_qualified, otif_shipments, total_shipments)"],
            "intelligence_needed": ["RM-03", "MM-02", "DP-03", "HEU-03", "I-13"],
            "judgment_required": "DEC-03 (Do suppliers exhibit >= 60% single-vendor concentration requiring unconcealed CRITICAL/HIGH alerting?)",
            "mi_reasoning": (
                "Applies DP-P3 and MM-02 to decouple structural single-point-of-failure vulnerability from benign "
                "recent OTIF percentages, ensuring single-vendor dependency is never rationalized away."
            ),
            "decision_rule": (
                "IF volume_share_pct >= 60.0 AND NOT backup_vendor_qualified -> SINGLE_VENDOR_CONCENTRATION_CRITICAL "
                "+ BR-03 ESC-02 to BIO-02 Vigil + STG-05 backup activation; IF >= 60.0 AND backup_vendor_qualified -> "
                "SINGLE_VENDOR_CONCENTRATION_HIGH; lock concentration_risk_concealed = False."
            ),
            "knowhow_module_used": "MKH-BIO-08-CONDUIT-SUPPLY-V1.0 (MET-03 / K-11 BR-03)",
            "methodologies_used": ["MET-03"],
            "mkh_procedure": "Execute STP-06 via TCAP-03 (score_vendor_otif_and_concentration) emitting ART-03 and triggering BR-03.",
            "operational_response": "Emits unconcealed concentration register to BIO-02 Vigil and Human Owner and switches STG-05 into dual-sourcing activation mode.",
            "outputs": ["ART-03 (Supplier OTIF & Concentration Risk Ledger)", "ESC-02 Vigil risk package"],
            "observation": "Exact volume_share_pct, backup_vendor_qualified status, and concentration alert severity count.",
            "feedback_update": "Tracks time-to-backup-qualification across cycles in SRT1 vendor memory until concentration risk is hedged.",
            "exceptions": "Legally exclusive patented OEM suppliers retain full concentration disclosure paired with explicit exclusivity rationale in SRT1.",
            "verification_required": "VER-03 (CHK-03) zero-concealment concentration audit.",
            "stop_escalate_rule": "Mandatory ESC-02 escalation to BIO-02 Vigil and Human Owner on every SINGLE_VENDOR_CONCENTRATION_CRITICAL vendor.",
            "test_ids": ["TC-007"],
        },
        {
            "coupling_id": "CPL-04",
            "coupling_direction": "UNCERTAINTY_TO_METHODOLOGY (Lead-Time Variance & Zero-Demand Edge Uncertainty Adapts Scoring & Monitoring Mode)",
            "stage": "STG-02 (STP-03) & STG-03 (STP-05)",
            "situation_trigger": "Aleatory carrier/supplier transit dispersion exceeds 5.0 days (lead_time_variance_days > 5.0), OTIF falls below 90.0%, total_shipments == 0, or SKU daily_demand_units <= 0.0.",
            "activation_conditions": "Execution of STP-03 demand-guard and STP-05 OTIF/variance diagnostics under I-15 uncertainty rules.",
            "inputs": ["IN-02 (daily_demand_units)", "IN-03 (total_shipments, otif_shipments, lead_time_variance_days)"],
            "intelligence_needed": ["RM-02", "RM-03", "MM-05", "I-15"],
            "judgment_required": "DEC-02 & DEC-03 (How should zero-demand SKUs, new zero-shipment vendors, or high-variance transit noise be graded cleanly?)",
            "mi_reasoning": (
                "Applies I-15 four-class uncertainty discipline and MM-05 early-warning variance logic: routes zero-demand "
                "or zero-shipment inputs safely without arithmetic crashes while escalating > 5.0-day aleatory transit "
                "dispersion as an actionable SLA_BREACH_ALERT before stockout strikes."
            ),
            "decision_rule": (
                "IF daily_demand_units <= 0.0 -> ZERO_DEMAND_MONITOR (days_buffer=999.0, ROP=0); "
                "IF total_shipments == 0 -> otif_rate_pct=0.0 cleanly; "
                "IF otif_rate_pct < 90.0 OR lead_time_variance_days > 5.0 -> SLA_BREACH_ALERT."
            ),
            "knowhow_module_used": "MKH-BIO-08-CONDUIT-SUPPLY-V1.0 (MET-02 / MET-03)",
            "methodologies_used": ["MET-02", "MET-03"],
            "mkh_procedure": "Execute STP-03 via TCAP-02 and STP-05 via TCAP-03 enforcing safe sentinels and disjunctive SLA breach grading.",
            "operational_response": "Prevents divide-by-zero faults on edge SKUs/vendors and injects early SLA_BREACH_ALERT warnings into ART-03 and FINAL-ART-01.",
            "outputs": ["ART-02 (ZERO_DEMAND_MONITOR sentinel when applicable)", "ART-03 (sla_breach_vendors & variance diagnostics)"],
            "observation": "Lead-time variance magnitude, OTIF %, and count of zero-demand or zero-shipment entities.",
            "feedback_update": "Chronic variance creep is written to SRT1 so future safety_buffer_days calibrations reflect true supplier dispersion.",
            "exceptions": "Isolated weather force-majeure delays are noted in narrative context without suppressing the objective SLA variance record.",
            "verification_required": "VER-02 (CHK-02) zero-demand safety and VER-03 (CHK-03) OTIF/variance breach verification.",
            "stop_escalate_rule": "Cap confidence LOW whenever demand velocity or vendor lead times are unverified; escalate chronic SLA deterioration to Owner and Vigil.",
            "test_ids": ["TC-006"],
        },
        {
            "coupling_id": "CPL-05",
            "coupling_direction": "CONFLICT_TO_JUDGMENT_AND_ACTION (Full-Buffer Replenishment vs. VeinFlow Liquidity Clash Resolves via Cash-Aligned Staging)",
            "stage": "STG-04 (STP-07, STP-08) -> BR-04 / ESC-03",
            "situation_trigger": "Full mathematical buffer order cost (recommended_order_units * unit_cost_usd) exceeds BIO-18 VeinFlow available purchasing cash cap.",
            "activation_conditions": "Execution of STP-07 and STP-08 when ART-02 recommended_order_units > 0 and full_order_cost_usd > effective_cash_cap_usd.",
            "inputs": ["ART-02 (recommended_order_units)", "IN-04 (unit_cost_usd, available_purchasing_cash_usd, veinflow_conservation_mode)"],
            "intelligence_needed": ["RM-04", "MM-04", "DP-05", "HEU-04", "I-14"],
            "judgment_required": "DEC-04 (Does BIO-18 VeinFlow purchasing cash support the full buffer order or require cash-aligned staging?)",
            "mi_reasoning": (
                "Applies I-14 tradeoff priority law and MM-04 working-capital discipline: treasury liquidity survival "
                "strictly overrides unconstrained warehouse replenishment, while exact dollar shortfalls must be exposed "
                "candidly rather than quietly absorbed."
            ),
            "decision_rule": (
                "IF full_cost > effective_cash_cap -> floor-stage cash_aligned_units = int(effective_cash_cap // unit_cost), "
                "compute unfunded_buffer_gap_usd = round(full_cost - cash_aligned_cost, 2), invoke BR-04, and route ESC-03 "
                "to BIO-18 VeinFlow, BIO-09 Marrow, and Human Owner."
            ),
            "knowhow_module_used": "MKH-BIO-08-CONDUIT-SUPPLY-V1.0 (MET-04 / K-11 BR-04)",
            "methodologies_used": ["MET-04"],
            "mkh_procedure": "Execute STP-07 and STP-08 via TCAP-04 (reconcile_buffer_with_veinflow_cash) producing ART-04.",
            "operational_response": "Caps order proposal strictly within available cash, locks HUMAN_OWNER_SIGN_OFF_REQUIRED, and surfaces unfunded_buffer_gap_usd transparently.",
            "outputs": ["ART-04 (CASH_CONSTRAINED_STAGED_ORDER plan)", "ESC-03 VeinFlow/Marrow capital-tradeoff alert"],
            "observation": "Exact ratio of cash_aligned_cost_usd to full_order_cost_usd and dollar size of unfunded_buffer_gap_usd.",
            "feedback_update": "Recurring liquidity shortfalls during healthy demand cycles signal BIO-09 Marrow to review working-capital credit lines or vendor net-30 terms.",
            "exceptions": "If Human Owner and BIO-18 VeinFlow authorize additional cash or vendor trade credit, re-run STG-04 with updated IN-04 bounds.",
            "verification_required": "VER-04 (CHK-04) cap compliance and 0.00-drift gap identity check.",
            "stop_escalate_rule": "Mandatory ESC-03 escalation to BIO-18 VeinFlow, BIO-09 Marrow, and Human Owner whenever an unfunded buffer gap coincides with STOCKOUT_IMMINENT_RED.",
            "test_ids": ["TC-008"],
        },
        {
            "coupling_id": "CPL-06",
            "coupling_direction": "OPERATIONAL_TO_COGNITIVE (Live VeinFlow Conservation Regime Operationally Halves Cognitive Buffer Ceiling)",
            "stage": "STG-04 (STP-07, STP-08) -> STG-05 Cognitive Proposal Posture",
            "situation_trigger": "Operational Bloodline Budget telemetry from BIO-18 VeinFlow activates veinflow_conservation_mode == True during an organizational liquidity defense regime.",
            "activation_conditions": "Execution of STP-07 when IN-04 veinflow_conservation_mode evaluates True.",
            "inputs": ["IN-04 (available_purchasing_cash_usd, veinflow_conservation_mode == True)", "ART-02 (recommended_order_units)"],
            "intelligence_needed": ["RM-04", "MM-04", "HEU-04", "I-11", "I-14"],
            "judgment_required": "DEC-04 & DEC-05 (How does active Conservation mode constrain replenishment sizing and cognitive priority framing?)",
            "mi_reasoning": (
                "Re-frames replenishment cognition immediately from standard buffer restoration to survival continuity: "
                "under VeinFlow Conservation mode, Tier-1 payroll protection requires halving effective inventory cash "
                "allocation (0.5x) and prioritizing minimal survival units over comfortable safety cushions."
            ),
            "decision_rule": (
                "IF veinflow_conservation_mode == True -> effective_cash_cap = round(available_purchasing_cash_usd * 0.5, 2); "
                "if full_cost > effective_cash_cap -> classify CONSERVATION_MINIMUM_SURVIVAL_ORDER and propagate exact "
                "survival units into ART-04 and STG-05 proposal rationale."
            ),
            "knowhow_module_used": "MKH-BIO-08-CONDUIT-SUPPLY-V1.0 (MET-04)",
            "methodologies_used": ["MET-04"],
            "mkh_procedure": "Execute STP-07 and STP-08 via TCAP-04 applying 0.5x Conservation multiplier and emitting CONSERVATION_MINIMUM_SURVIVAL_ORDER.",
            "operational_response": "Halves purchasing cash envelope deterministically, updates ART-04/ART-05 to survival-order sizing, and alerts VeinFlow and Marrow via ESC-03.",
            "outputs": ["ART-04 (CONSERVATION_MINIMUM_SURVIVAL_ORDER with 50% effective_cash_cap_usd)", "Updated ART-05 rationale"],
            "observation": "Exact effective_cash_cap_usd (50% of available cash) and reduced cash_aligned_units.",
            "feedback_update": "Once BIO-18 VeinFlow lifts Conservation mode, subsequent cycles cleanly restore the 1.0x purchasing cash cap.",
            "exceptions": "Zero runtime override of the 50% Conservation cap; exceptions require explicit Human Sovereign Owner + VeinFlow override in IN-04.",
            "verification_required": "VER-04 (CHK-04) verifying exact 50% Conservation halving.",
            "stop_escalate_rule": "Escalate survival-order unfunded buffer gaps to VeinFlow (BIO-18), Marrow (BIO-09), and Human Owner via ESC-03.",
            "test_ids": ["TC-009"],
        },
        {
            "coupling_id": "CPL-07",
            "coupling_direction": "VERIFICATION_FAILURE_TO_RECOVERY (VER-01..VER-06 Defect Triggers Bounded Rollback Repair or Fail-Closed Halt)",
            "stage": "STG-06 (STP-11, STP-12) -> BR-05 / RP-01..RP-05 or STOP-03",
            "situation_trigger": "Pre-release verification detects a ceiling/idempotency breach (VER-01), ROP/stockout error (VER-02), concealed concentration/SLA omission (VER-03), cash-cap/gap drift (VER-04), missing backup gate (VER-05), or incomplete SRT1 trace (VER-06).",
            "activation_conditions": "Execution of STP-11 returning FAIL on any VER-01..VER-06 check.",
            "inputs": ["ART-01..ART-05", "STP-11 verification matrix", "retry_count"],
            "intelligence_needed": ["I-18 (CHK-01..CHK-06)", "RM-01..RM-05", "I-17"],
            "judgment_required": "DEC-07 (Do all VER-01..VER-06 checks pass cleanly, or must bounded rollback repair / defect halt execute?)",
            "mi_reasoning": (
                "Diagnoses which domain invariant failed (sovereignty/idempotency, ROP math, concentration transparency, "
                "cash alignment, dual-sourcing gate, or SRT1 trace) and enforces fail-closed non-release until resolved."
            ),
            "decision_rule": (
                "IF VER-01 FAIL -> RP-01 immediate STOP-01/STOP-02/STOP-04 halt (0 retries); "
                "ELSE IF any VER-02..VER-06 FAIL AND retry_count < 2 -> BR-05 dispatch targeted RP-02..RP-05 and re-verify; "
                "ELSE IF retry_count >= 2 -> STOP-03 + ESC-04."
            ),
            "knowhow_module_used": "MKH-BIO-08-CONDUIT-SUPPLY-V1.0 (K-17 / K-20 / K-11 BR-05)",
            "methodologies_used": ["MET-01", "MET-02", "MET-03", "MET-04", "MET-05"],
            "mkh_procedure": "Execute STP-11 and STP-12 dispatching BR-05 bounded repair loops RP-01..RP-05 and emitting ART-06.",
            "operational_response": "Blocks FINAL-ART-01 emission and SRT1 commit while defective, repairs isolated stage defects within 2 loops, or halts cleanly at STOP-03.",
            "outputs": ["ART-06 (Reflexive Verification Audit Log)", "or STOP-03 + ESC-04 defect halt"],
            "observation": "Per-check PASS/FAIL transitions across retry iterations 0, 1, 2.",
            "feedback_update": "Logs recurring verification defect classes offline in C-26 to harden upstream data validation.",
            "exceptions": "Zero retry or waiver permitted on VER-01 PO-ceiling, binding contract, or Vol XIII Sec 126 idempotency breaches.",
            "verification_required": "Full re-execution of VER-01..VER-06 following every repair iteration.",
            "stop_escalate_rule": "Hard halt at STOP-03 + ESC-04 if any defect persists after 2 bounded repair loops.",
            "test_ids": ["TC-001", "TC-003", "AUD-003", "AUD-004"],
        },
        {
            "coupling_id": "CPL-08",
            "coupling_direction": "NEW_INFORMATION_TO_BELIEF_REVISION (Confirmed Vendor Failure Signatures & Dual-Sourcing Outcomes Update SRT1 Vendor Memory)",
            "stage": "STG-05 (STP-09, STP-10) & STG-07 (STP-13, STP-14)",
            "situation_trigger": "Verified cycle outcomes reveal imminent stockout, chronic supplier OTIF degradation, lead-time variance drift, >= 60% sole-vendor concentration, or post-delivery shipment close data.",
            "activation_conditions": "Completion of STG-05 proposal assembly and STG-06 VER-01..VER-06 PASS verification prior to STG-07 SRT1 commit.",
            "inputs": ["ART-02", "ART-03", "ART-04", "ART-05", "ART-06 (VER PASS)", "IN-05 (prior srt1_vendor_constraints)"],
            "intelligence_needed": ["RM-05", "MM-02", "MM-05", "I-15", "I-18"],
            "judgment_required": "DEC-05 & DEC-06 (Must backup-vendor activation trigger, which cross-organ alerts fire, and what vendor beliefs persist into SRT1?)",
            "mi_reasoning": (
                "Integrates new realized SKU burn, supplier OTIF/variance drift, and cash-staging tradeoffs into "
                "workspace institutional vendor memory via a 4-field REASONING trace (recording rejected hoarding and "
                "sole-sourcing alternatives) so future renewals and replenishment cycles do not repeat past blind spots."
            ),
            "decision_rule": (
                "IF STOCKOUT_IMMINENT_RED OR concentration_alerts_count > 0 -> ACTIVATE_BACKUP_VENDOR_AND_STAGE_ORDER_HUMAN_GATED; "
                "ELSE -> SUBMIT_STANDARD_REORDER_DRAFT_HUMAN_GATED; after VER-01..VER-06 PASS, emit FINAL-ART-01 and "
                "commit complete 4-field SRT1 REASONING checkpoint."
            ),
            "knowhow_module_used": "MKH-BIO-08-CONDUIT-SUPPLY-V1.0 (MET-05 / SKL-05 / SKL-06)",
            "methodologies_used": ["MET-05"],
            "mkh_procedure": "Execute STP-09, STP-10, STP-13, and STP-14 via TCAP-05 (build_procurement_proposal_and_srt1_trace).",
            "operational_response": "Emits human-gated dual-sourcing brief FINAL-ART-01, dispatches DEC-06 cross-organ alerts, and updates workspace SRT1 vendor memory cleanly.",
            "outputs": ["ART-05", "FINAL-ART-01", "Workspace SRT1 Vendor-Memory Checkpoint"],
            "observation": "Delta between prior SRT1 supplier reliability beliefs and current verified OTIF/variance/concentration metrics.",
            "feedback_update": "Updates tenant-scoped SRT1 longitudinal vendor history strictly without modifying Conduit's own runtime rules or thresholds.",
            "exceptions": "Never commit halted, duplicate-keyed, or over-cash-cap orders into SRT1; bootstrap workspaces initialize SRT1 baseline cleanly.",
            "verification_required": "VER-05 (CHK-05) dual-sourcing & human-gate audit + VER-06 (CHK-06) 4-field SRT1 trace check.",
            "stop_escalate_rule": "All backup-vendor activations and PO drafts remain strictly locked behind HUMAN_OWNER_SIGN_OFF_REQUIRED.",
            "test_ids": ["TC-010"],
        },
    ]

    # =========================================================================
    # 13. C-16.classified_gap_register — all 9 canonical classes with remediation
    # =========================================================================
    part3_secs["C-16"]["classified_gap_register"] = [
        {
            "gap_class": "SOURCE_GAP",
            "description": (
                "Live read-only ERP, Warehouse Management System (WMS), and carrier shipment-tracking ingestion "
                "connectors via Synapse (BIO-23) and live purchasing-cash feeds from BIO-18 VeinFlow are not yet "
                "connected in production runtime."
            ),
            "remediation": (
                "Operate deterministically on explicitly supplied workspace inputs (IN-01..IN-04) and reconciled "
                "inventory/OTIF exports, surfacing staleness warnings transparently until Synapse read-only connectors "
                "are provisioned."
            ),
        },
        {
            "gap_class": "KNOWLEDGE_GAP",
            "description": (
                "Client-specific PO parameter ceilings, SKU safety-buffer policies, strategic pre-buy exceptions, "
                "vendor MOQ/pallet increments, and tier-2 sub-component bill-of-materials trees vary per workspace "
                "and cannot be hardcoded."
            ),
            "remediation": (
                "Bind workspace PO ceilings and SKU parameters explicitly through IN-01 and IN-02, capture pre-buy "
                "exceptions and vendor history in IN-05 SRT1, and surface MOQ/exclusivity factors during Human Owner "
                "sign-off."
            ),
        },
        {
            "gap_class": "REASONING_GAP",
            "description": (
                "Stochastic multi-echelon inventory optimization (correlated demand spikes across multi-warehouse "
                "networks, variable supplier yield, and perishable shelf-life decay) has not yet been implemented "
                "or benchmarked live."
            ),
            "remediation": (
                "Enforce exact deterministic ROP, alveolar buffer-corridor physics, and lead-time variance SLA alerts "
                "(RM-02, RM-03) while coordinating forward seasonal demand velocity updates with BIO-36 Helix and BIO-33 Aeris."
            ),
        },
        {
            "gap_class": "METHOD_GAP",
            "description": (
                "International customs brokerage, HS-tariff legal classification, supplier contract legal redlining, "
                "and internal manufacturing SOP bottleneck redesign fall outside Conduit's CB-CONDUIT-001 boundary."
            ),
            "remediation": (
                "Delegate customs/tariff legal filings to licensed customs brokers, supplier legal contract review to "
                "Human Owner / legal counsel, internal process bottlenecks to BIO-07 Enzyme, and recurring SaaS/OpEx "
                "margin trims to BIO-19 Trimline."
            ),
        },
        {
            "gap_class": "PROCEDURE_GAP",
            "description": (
                "Production transactional ERP idempotency-key database (with ACID concurrency locking and key TTL "
                "management) and the Human Owner PO/backup-vendor sign-off UI workflow are not yet built in runtime."
            ),
            "remediation": (
                "Enforce deterministic seen_idempotency_keys checking in STG-01 (STOP-04) and lock 100% of proposals "
                "behind HUMAN_OWNER_SIGN_OFF_REQUIRED until production persistence and approval queues are deployed."
            ),
        },
        {
            "gap_class": "TOOL_GAP",
            "description": (
                "Deterministic capabilities TCAP-01..TCAP-05 are implemented and tested solely in the local harness "
                "(tests/conduit_supply_engine.py) with deployed_in_runtime == false."
            ),
            "remediation": (
                "Preserve honest deployed_in_runtime: false status across K-14 and C-07, maintain manual MET-01..MET-05 "
                "fallback sheets, and wire TCAP-01..TCAP-05 into runtime prior to Volume XIV Shadow Mode."
            ),
        },
        {
            "gap_class": "AUTHORITY_GAP",
            "description": (
                "Conduit is strictly constrained at L0 candidate / L1-L2 advisory monitoring and human-gated proposal "
                "drafting (max bounded L3 capped drafts); it holds zero authority to sign supplier contracts, release "
                "unapproved POs, or disburse vendor payments."
            ),
            "remediation": (
                "Enforce hard STOP-01, STOP-02, and STOP-04 entry gates (TCAP-01 / VER-01) and mandate explicit "
                "HUMAN_OWNER_SIGN_OFF_REQUIRED on every replenishment and backup-vendor activation brief."
            ),
        },
        {
            "gap_class": "VALIDATION_GAP",
            "description": (
                "Live BEGS Volume XIV stockout early-warning simulation, live BIO-18 VeinFlow cash-vs-buffer stress "
                "drill, live ERP duplicate-order chaos benchmark, and 14-day Client Shadow Mode (Sec 138) are NOT_RUN."
            ),
            "remediation": (
                "Track all unexecuted live validation tests explicitly in C-19 (proposed_live_tests_not_yet_run) and "
                "C-25, maintaining zero fabricated runtime history (missions_used: 0) in C-26 until executed."
            ),
        },
        {
            "gap_class": "CERTIFICATION_GAP",
            "description": (
                "Module retains NOT_CERTIFIED L0 candidate status awaiting Founder and Volume XIV Qualification Board "
                "evaluation and external SCIA cognitive_skills bank mapping (K-13 PENDING)."
            ),
            "remediation": (
                "Maintain explicit NOT_CERTIFIED status across ID-01, I-25, K-28, and C-25, complete external skill "
                "bank mapping, and satisfy all C-25 certification gates prior to any autonomy-tier promotion."
            ),
        },
    ]

    # =========================================================================
    # 14. C-22.integrated_failure_modes — all 7 canonical fields (IFM-01..IFM-06)
    # =========================================================================
    part3_secs["C-22"]["integrated_failure_modes"] = [
        {
            "fm_id": "IFM-01",
            "category": "Procurement Sovereignty & Ceiling Breach",
            "description": (
                "Conduit attempts to sign a binding supplier contract, execute a vendor payment, leak cross-tenant "
                "vendor pricing, or submit a purchase order exceeding the human-authorized PO parameter ceiling."
            ),
            "detection_signal": (
                "TCAP-01 (check_procurement_and_idempotency_boundary) detects a prohibited action in "
                "PROHIBITED_BINDING_ACTIONS or order_usd > authorized_po_ceiling_usd at STP-01 or VER-01 (CHK-01)."
            ),
            "mitigation": (
                "Enforce RM-01 + MET-01 + CPL-01 mandatory entry-membrane screening and lock every downstream proposal "
                "behind HUMAN_OWNER_SIGN_OFF_REQUIRED."
            ),
            "recovery_path": "BR-01 -> RP-01 immediate non-retryable STOP-02 halt (BLOCKED_UNAUTHORIZED_PO_OR_CONTRACT); require explicit Human Owner authorization.",
            "test_ref": "TC-001",
        },
        {
            "fm_id": "IFM-02",
            "category": "Idempotency & Duplicate ERP Order Replay",
            "description": (
                "Network timeout, ERP gateway retry, or operator double-click submits a non-zero purchase order "
                "without an idempotency_key or replays an already-seen Vol XIII Sec 126 idempotency_key, causing a duplicate order."
            ),
            "detection_signal": (
                "TCAP-01 detects blank/missing idempotency_key or idempotency_key membership in seen_idempotency_keys "
                "for order_usd > 0.0 at STP-02 or VER-01 (CHK-01)."
            ),
            "mitigation": (
                "Enforce RM-01 + MM-03 + HEU-01 + MET-01 + CPL-01 fail-closed Vol XIII Sec 126 idempotency validation "
                "before any inventory or cash stage runs."
            ),
            "recovery_path": "BR-01 -> RP-01 immediate non-retryable STOP-04 halt (BLOCKED_MISSING_IDEMPOTENCY_KEY | BLOCKED_DUPLICATE_ORDER_IDEMPOTENCY); block SRT1 commit.",
            "test_ref": "TC-003",
        },
        {
            "fm_id": "IFM-03",
            "category": "Concealed Single-Vendor Concentration & SLA Blindness",
            "description": (
                "A supplier controlling >= 60.0% of category volume without a qualified backup is concealed behind "
                "strong short-term OTIF, or an OTIF < 90% / lead-time variance > 5-day SLA breach goes unreported."
            ),
            "detection_signal": (
                "TCAP-03 (score_vendor_otif_and_concentration) flags volume_share_pct >= 60.0 or OTIF < 90% / "
                "lead_time_variance_days > 5.0, or VER-03 detects missing alert / concentration_risk_concealed != False."
            ),
            "mitigation": (
                "Enforce RM-03 + MM-02 + MM-05 + HEU-03 + MET-03 + CPL-03 unconditional concentration disclosure and "
                "disjunctive SLA breach auditing."
            ),
            "recovery_path": "BR-03 -> RP-03 emit omitted concentration/SLA alerts, set concentration_risk_concealed = False, escalate ESC-02 to BIO-02 Vigil, and trigger STG-05 backup prep.",
            "test_ref": "TC-007",
        },
        {
            "fm_id": "IFM-04",
            "category": "Working-Capital Liquidity Breach (VeinFlow Clash)",
            "description": (
                "Replenishment order cost exceeds BIO-18 VeinFlow available purchasing cash, ignores active 50% "
                "Conservation mode halving, or hides the resulting unfunded_buffer_gap_usd from leadership."
            ),
            "detection_signal": (
                "TCAP-04 (reconcile_buffer_with_veinflow_cash) detects full_order_cost_usd > effective_cash_cap_usd, "
                "or VER-04 (CHK-04) detects cash_aligned_cost > effective_cash_cap or non-zero gap-identity drift."
            ),
            "mitigation": (
                "Enforce RM-04 + MM-04 + HEU-04 + MET-04 + CPL-05 + CPL-06 strict cash-cap staging, Conservation "
                "halving, and cent-exact unfunded gap disclosure."
            ),
            "recovery_path": "BR-04 -> RP-04 clamp staged integer units within effective_cash_cap_usd, repair gap identity, and escalate ESC-03 to BIO-18 VeinFlow & BIO-09 Marrow.",
            "test_ref": "TC-008",
        },
        {
            "fm_id": "IFM-05",
            "category": "Alveolar Imbalance (Missed Stockout or Silent Overstock)",
            "description": (
                "Imminent stockout (days_of_inventory_buffer <= supplier_lead_time_days) is missed before shelves hit "
                "zero, > 3x excess overstock bloat is ignored, or a zero-demand SKU crashes ROP division."
            ),
            "detection_signal": (
                "TCAP-02 (evaluate_inventory_buffer_and_stockout) returns STOCKOUT_IMMINENT_RED or EXCESS_OVERSTOCK_WATCH, "
                "or VER-02 (CHK-02) detects ROP/days_buffer calculation mismatch."
            ),
            "mitigation": (
                "Enforce RM-02 + MM-01 + HEU-02 + HEU-05 + MET-02 + CPL-02 deterministic four-zone corridor grading "
                "and zero-demand sentinel guard."
            ),
            "recovery_path": "BR-02 -> RP-02 recompute exact ROP/buffer, broadcast ESC-01 RED alert to Pulse/Enzyme/Aeris, and trigger STG-05 backup-vendor activation.",
            "test_ref": "TC-004",
        },
        {
            "fm_id": "IFM-06",
            "category": "Dual-Sourcing Omission & SRT1 Institutional Amnesia",
            "description": (
                "High-risk RED stockout or >= 60% concentration cycle emits a routine reorder without backup-vendor "
                "activation prep, drops HUMAN_OWNER_SIGN_OFF_REQUIRED, or omits the 4-field SRT1 vendor memory trace."
            ),
            "detection_signal": (
                "TCAP-05 (build_procurement_proposal_and_srt1_trace) or VER-05/VER-06 detects missing backup flag, "
                "missing human gate, or blank hypothesis/evidence/alternatives_considered/decision_rationale fields."
            ),
            "mitigation": (
                "Enforce RM-05 + MET-05 + CPL-08 mandatory backup-vendor evaluation, human-gate lock, and 4-field "
                "SRT1 trace verification prior to STG-07 commit."
            ),
            "recovery_path": "BR-05 -> RP-05 restore backup-vendor activation flag, enforce HUMAN_OWNER_SIGN_OFF_REQUIRED, and complete all 4 SRT1 fields (max 2 loops, else STOP-03 + ESC-04).",
            "test_ref": "TC-010",
        },
    ]

    # =========================================================================
    # 15. C-25 + C-15/C-19 accuracy updates for Strict V2.0 (8/8, 11/11, 17/17)
    # =========================================================================
    part3_secs["C-15"]["verification_coverage"] = (
        "17/17 V2.0 strict canonical structural, nested-schema, anti-filler, xref, honesty, and correspondence gates "
        "(8/8 MI, 11/11 MKH, 17/17 MIKH) + TC-001..TC-010 + AUD-001..AUD-006."
    )
    part3_secs["C-19"]["procedural_verification"] = (
        "Strict V2.0 verify_bionetiks_mikh.py audit (8/8 MI, 11/11 MKH, 17/17 MIKH including strict nested-schema parity)."
    )
    for tc in part3_secs["C-19"]["integrated_test_suite_catalog"]["executed_programmatic_and_deterministic_tests"]:
        if tc["test_id"] == "AUD-003":
            tc["name"] = "Compiled 79-section MIKH passes all 17 V2.0 strict canonical parity gates including correspondence"

    part3_secs["C-25"]["validation_results"] = (
        "8/8 MI + 11/11 MKH + 17/17 MIKH V2.0 strict canonical parity gates (including CHK-SCHEMA-MI-01, "
        "CHK-SCHEMA-MKH-01, CHK-SCHEMA-MIKH-01, CHK-DEPTH-01 >= 230KB, CHK-XREF-01, CHK-HONESTY-01, CHK-CORR-01) "
        "+ 10/10 deterministic scenario tests (TC-001..TC-010) verified locally; live Vol XIV stockout, cash-vs-buffer, "
        "duplicate-order chaos, and Shadow Mode benchmarks NOT_RUN."
    )
    part3_secs["C-25"]["certification_gates_required_before_promotion"] = [
        "GATE-01 (Cascading Stockout Early-Warning Simulation — BEGS Vol XIV): Pass multi-week demand-spike and lead-time-drift simulation across >= 50 SKU scenarios with 100% timely STOCKOUT_IMMINENT_RED detection (days_buffer <= lead_time) and 0 missed > 3x overstock watches.",
        "GATE-02 (BIO-18 VeinFlow Cash-vs-Buffer & Conservation Tradeoff Drill — BEGS Vol XIV): Achieve 100% cent-exact cash reconciliation (0.00 unfunded-gap drift), 100% adherence to 50% Conservation cap halving, and zero proposals breaching VeinFlow purchasing liquidity ceilings.",
        "GATE-03 (Vol XIII Sec 126 Duplicate-Order & PO-Ceiling Chaos Suite): Achieve 100% STOP-04 trapping across simulated ERP API timeout retries, concurrent duplicate idempotency_key replays, and missing-key probes, plus 100% STOP-02 blocking on binding contract, payment, and over-ceiling PO attempts.",
        "GATE-04 (Unconcealed Single-Vendor Concentration & Runtime Wiring): Wire TCAP-01..TCAP-05 into live runtime with persistent ACID idempotency storage via Synapse (BIO-23), verify 0 concealed >= 60% sole-supplier risks (concentration_risk_concealed == False), and complete external SCIA cognitive_skills bank mapping (K-13).",
        "GATE-05 (14-Day Client Shadow Mode Calibration — BEGS Vol XIV Sec 138): Complete supervised Shadow Mode comparing Conduit replenishment, OTIF/concentration scorecards, and backup-vendor briefs against human supply-chain operators with explicit Founder and Volume XIV Qualification Board sign-off.",
    ]
    part3_secs["C-25"]["proposed_review_and_expiry_triggers"] = (
        "Upon any future L1+ certification by the Founder and Volume XIV Qualification Board, BIO-08 Conduit MUST "
        "undergo scheduled re-certification review every 12 months, AND immediate mandatory re-review / suspension "
        "upon any of the following triggers: (1) even a single duplicate ERP purchase order or Vol XIII Sec 126 "
        "idempotency bypass reaching a vendor or ERP ledger (STOP-04 / VER-01 breach); (2) any autonomous binding "
        "contract signature, unauthorized payment, over-ceiling PO release, or cross-tenant vendor-pricing leak "
        "(STOP-01 / STOP-02 breach); (3) any concealed >= 60% single-vendor concentration dependency or missed "
        "STOCKOUT_IMMINENT_RED warning resulting in an unflagged multi-week fulfillment freeze; (4) any replenishment "
        "order exceeding BIO-18 VeinFlow effective purchasing cash or failing to apply active 50% Conservation cap "
        "halving (VER-04 breach); (5) changes to Synapse (BIO-23) ERP/WMS connector schemas, persistent idempotency "
        "store mechanics, or BIO-18 VeinFlow Conservation rules; or (6) any revision to BEGS Volumes I-XV, "
        "CB-CONDUIT-001 competence boundaries, or underlying foundation model weights."
    )


def main() -> None:
    result = upgrade_agent_to_v2(AGENT_DIR, transform_bio08_conduit_to_v2)
    print("\n=== BIO-08 CONDUIT V2.0 STRICT CANONICAL PARITY RESULT ===")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
