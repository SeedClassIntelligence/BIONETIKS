#!/usr/bin/env python3
"""Strict V2.0 Canonical Parity Upgrade Script for BIO-09 Marrow
(Capital & Resource Allocation Agent — Bloodline Budget / Circulatory System,
Biological Mastery: Alveolar Distribution & Bone-Marrow Hematopoiesis).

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
    r"\03_Circulatory_System_Financial_Intelligence__Bloodline_Budget\BIO-09_Marrow"
)


def transform_bio09_marrow_to_v2(
    mi_secs: Dict[str, Any],
    mkh_secs: Dict[str, Any],
    part3_secs: Dict[str, Any],
) -> None:
    """Apply deep, domain-authored V2.0 canonical upgrades across all 15 structures."""

    # =========================================================================
    # 1. I-07.mental_models — all 13 canonical fields per model (MM-01..MM-05)
    # =========================================================================
    mi_secs["I-07"]["mental_models"] = [
        {
            "mental_model_name": "MM-01: Alveolar Conservation of Nutrients",
            "purpose": (
                "Guarantee strict physical conservation across every capital, cloud-compute, and human-bandwidth pool "
                "so Marrow never double-counts a dollar, GPU quota, or senior engineering hour across competing "
                "Bionetiks organs."
            ),
            "trigger_conditions": (
                "Activated unconditionally at STG-02 (STP-03, STP-04), STG-04 (STP-08), and STG-06 (STP-11 / VER-01) "
                "whenever Marrow ingests VeinFlow (BIO-18) cash ceilings, Sinew (BIO-11) workforce capacity rosters, "
                "or multi-organ allocation requests."
            ),
            "how_it_frames_the_problem": (
                "Models organizational liquidity, AI/cloud compute quotas, and skilled human hours as strictly "
                "conserved physiological nutrients traversing alveolar-capillary membranes: the total nutrient mass "
                "entering the organism from VeinFlow and Sinew is fixed per fiscal period. Every dollar or hour "
                "assigned to one organ must be subtracted cent-for-cent from the shared residual pool, enforcing "
                "the exact accounting identity Tier1_Survival_Reserve + Sum(Funded_Discretionary_Allocations) + "
                "Unallocated_Buffer == Verified_Total_Pool with 0.00 rounding drift."
            ),
            "interpretive_value": (
                "Exposes phantom over-allocation, silent double-booking of shared OpsDigestion or BoneMuscle teams, "
                "and optimistic schedule fantasies before a single budget line is presented to the Human Owner. "
                "Directly operationalizes Original Principle #18 (zero arithmetic or double-counting errors) and "
                "protects Pulse Executive Council from approving mathematically infeasible quarterly operating plans."
            ),
            "limitations": (
                "Conservation accounting governs exact distribution of verified existing supply; it cannot create "
                "new revenue, collect overdue receivables, or eliminate vendor waste on its own—upstream pool "
                "expansion requires VeinFlow (BIO-18) cash inflows, Trimline (BIO-19) cost recoveries, and YieldCore "
                "(BIO-20) margin growth. Additionally, if an upstream organ submits stale pool ceilings, conservation "
                "math will reconcile accurately against an outdated total until a pool_delta (IN-05) arrives."
            ),
            "assumptions": (
                "Every verified cash ceiling from VeinFlow (BIO-18), headcount-hour ceiling from Sinew (BIO-11), and "
                "compute quota from Axon (BIO-21) is hard-bounded within the fiscal window; fungibility rules between "
                "pools are explicit (cash cannot instantaneously convert into hired senior engineers within a single "
                "sprint); and unverified pools must remain PROVISIONAL_MISSING_POOL_CEILINGS rather than interpolated."
            ),
            "representational_structure": (
                "Closed multi-pool balance-sheet ledger keyed by pool_id and resource_type "
                "(CASH | ENGINEERING_HOURS | COMPUTE_BUDGET), tracking exact 2-decimal scalars: total_verified, "
                "tier1_survival_reserve, allocatable_residual, sum_funded_discretionary, unallocated_buffer, "
                "utilization_pct, and conservation_drift (must equal 0.00)."
            ),
            "causal_inferential_use": (
                "Drives RM-01 and DEC-05 hard admissibility gating: any scenario where (tier1_survival_reserve + "
                "planned_discretionary) > total_verified (utilization_pct > 100.0%) is logically blocked with "
                "BLOCK_OVER_ALLOCATION (TC-001) and routed to RP-01 trimming before any executive tradeoff brief "
                "can exit STG-06."
            ),
            "applicability_tests": (
                "Confirm that verified pool ceilings (IN-01) carry explicit source_agent attribution (VeinFlow or "
                "Sinew) and fiscal-period timestamps, check that all request units match the pool's resource_type, "
                "and verify zero duplicate request_ids or shared-team double claims exist across IN-02."
            ),
            "rival_models": [
                "Aspirational top-down stretch budgeting that assigns 115%-130% capacity targets expecting teams to "
                "absorb the deficit via unpaid overtime or silent scope cuts (rejected: causes cascading SLA failures "
                "and hidden cash burn surprises).",
                "Siloed departmental budgeting where each executive drafts an independent budget without reconciling "
                "against a unified VeinFlow/Sinew total pool.",
                "Rough-order-of-magnitude percentage allocations that tolerate rounding drift and untracked shared "
                "infrastructure overhead.",
            ],
            "falsification_disconfirmation": (
                "Falsified for a specific allocation table if independent cent-by-cent recomputation at VER-01 (CHK-01) "
                "finds abs((reserve + sum(funded) + buffer) - total_verified) > 0.00, if any request_id is funded "
                "partially across overlapping pools without explicit cross-pool ledger linkage, or if actual mid-quarter "
                "payroll/cloud draws reveal an untracked commitment omitted from IN-01."
            ),
            "update_rules": (
                "Never relax the <= 100.0% utilization or 0.00 conservation-drift invariants at runtime. Cross-pool "
                "conversion lag assumptions (e.g., cash-to-contractor lead times) and multi-currency FX rounding rules "
                "may only be refined offline in C-26 after comparing allocated vs. actual VeinFlow/Sinew consumption "
                "with explicit Founder review."
            ),
        },
        {
            "mental_model_name": "MM-02: Tier-1 Survival Reserve Firewall",
            "purpose": (
                "Quarantine vital organism survival obligations—payroll, statutory tax and legal compliance, immune "
                "security operations, and contractual core customer SLAs—inside an inviolate reserve floor funded "
                "at >= 1.0x before a single discretionary cent or hour is exposed to departmental competition."
            ),
            "trigger_conditions": (
                "Activated at STG-02 (STP-04 / RM-02 / DEC-03) on every allocation cycle, every emergency crisis "
                "rebalancing, and every mid-cycle pool-shrinkage delta prior to computing allocatable_residual."
            ),
            "how_it_frames_the_problem": (
                "Mirrors mammalian autonomic triage during physiological stress: the organism unconditionally "
                "perfuses the brain, heart, and immune marrow before routing blood to non-essential extremities. "
                "In financial governance, discretionary initiatives (Tier-2 revenue expansion, Tier-3 scaling growth, "
                "and Tier-4 speculative labs) compete strictly over the post-firewall residual "
                "(allocatable_residual = total_verified - tier1_survival_reserve), never over the gross bank balance."
            ),
            "interpretive_value": (
                "Eliminates catastrophic self-inflicted crises—missed payroll, lapsed compliance filings, unpatched "
                "security blindspots, or production SLA outages—caused by ambitious growth bets raiding operating "
                "reserves. Gives the Human Owner and Pulse Executive Council an immediate, unambiguous survival "
                "coverage ratio (survival_coverage = (total_pool - planned_discretionary) / tier1_survival_reserve)."
            ),
            "limitations": (
                "Because Tier-1 carries unconditional priority, departments face a perverse incentive to disguise "
                "discretionary pet projects or bloated vendor retainers as 'mandatory survival' expenses. Without "
                "periodic zero-based Tier-1 audits paired with Trimline (BIO-19), the firewall can gradually absorb "
                "inefficient overhead and starve legitimate Tier-2 core revenue investments."
            ),
            "assumptions": (
                "Tier-1 survival obligations are explicitly enumerated and owner-validated in IN-01; breaching < 1.0x "
                "Tier-1 coverage creates non-linear existential damage far exceeding the upside of any discretionary "
                "initiative; and total_pool < tier1_survival_reserve constitutes an immediate organism crisis requiring "
                "100% discretionary freeze and Pulse/VeinFlow escalation."
            ),
            "representational_structure": (
                "Strict two-compartment firewall partitioning total_verified into: (1) Locked Compartment "
                "[tier1_survival_reserve: payroll + tax/legal compliance + security immunity + core SLA floor], "
                "invariant survival_coverage >= 1.0000; and (2) Contested Compartment [allocatable_residual = "
                "max(0.0, total_verified - tier1_survival_reserve)]."
            ),
            "causal_inferential_use": (
                "Enforces fail-closed preemption in RM-02, DEC-03, and BR-03: whenever total_pool < "
                "tier1_survival_reserve OR (total_pool - planned_discretionary) < tier1_survival_reserve, Marrow "
                "immediately emits BLOCK_SURVIVAL_RESERVE_DEFICIT (TC-002), freezes 100% of discretionary spend, "
                "and fires ESC-01 crisis escalation to Pulse, VeinFlow, and the Human Owner."
            ),
            "applicability_tests": (
                "Verify every Tier-1 line item maps to a documented statutory, payroll, security-immunity, or "
                "contractual SLA obligation, confirm tier1_survival_reserve > 0 (or explicitly zero-attested on "
                "a pure non-payroll sub-pool), and check that no T3/T4 request is mislabeled as T1."
            ),
            "rival_models": [
                "Unified flat pool ranking where payroll and compliance compete alongside high-upside marketing "
                "experiments on projected ROI (rejected: catastrophic ruin risk from variance).",
                "Across-the-board proportional cuts (e.g., 'cut every department 15%') during cash stress "
                "(rejected: silently underfunds statutory obligations and core security immunity).",
                "Optimistic 'borrow from payroll reserve for 30 days until receivables clear' bridge budgeting "
                "(rejected: violates DP-P2 survival firewall and BEGS Vol XIII fiscal discipline).",
            ],
            "falsification_disconfirmation": (
                "Falsified if VER-02 (CHK-02) detects survival_coverage < 1.0x in any emitted scenario, if Trimline "
                "(BIO-19) audits prove a T3/T4 discretionary project was smuggled inside the Tier-1 floor, or if "
                "an unrecorded statutory obligation surfaces in VeinFlow (BIO-18) making the real reserve floor "
                "higher than modeled."
            ),
            "update_rules": (
                "The >= 1.0x Tier-1 survival coverage floor is constitutionally immutable at runtime. Only the "
                "underlying Tier-1 line-item taxonomy (e.g., adding new regulatory compliance obligations or "
                "updating headcount payroll baselines from Sinew BIO-11) may be updated via owner-signed IN-01 "
                "refreshes or offline C-26 governance revisions."
            ),
        },
        {
            "mental_model_name": "MM-03: Opportunity-Cost Frontier",
            "purpose": (
                "Render every hidden capital and capacity tradeoff explicit by pairing every funded discretionary "
                "initiative with the exact displaced alternative(s) it crowded out, neutralizing political "
                "peanut-butter dilution and surfacing true economic choice for the Human Owner."
            ),
            "trigger_conditions": (
                "Activated whenever MET-02 detects positive resource contention (Contention Index > 1.0, i.e., "
                "total_requested > allocatable_residual) at STG-03/STG-04 (STP-05, STP-07, STP-08)."
            ),
            "how_it_frames_the_problem": (
                "Frames capital allocation under scarcity as constructing a Pareto-efficient frontier rather than "
                "satisfying every departmental request simultaneously. Under a binding pool constraint, the true cost "
                "of funding Initiative X is not merely its invoice price, but the risk-adjusted return of the highest-"
                "value competing Initiative Y that must be deferred or dropped. Splitting finite funds equally across "
                "too many projects ('peanut-butter dilution') pushes projects below minimum viable execution thresholds "
                "and destroys aggregate organism ROI."
            ),
            "interpretive_value": (
                "Transforms vague political lobbying into crisp, comparable executive choices (Option A: Max Risk-"
                "Adjusted ROI Concentration; Option B: Balanced Cross-Organ Core; Option C: Conservative High-Buffer "
                "Runway). Directly realizes Original Principles #20 (clear opportunity-cost analysis), #22 (rigorous "
                "quantitative optimization), and #23 (impartiality across departmental politics)."
            ),
            "limitations": (
                "Risk-adjusted ROI-per-bottleneck scoring ((expected_return * (1 - risk_factor)) / amount) depends "
                "on honest, commensurable return and risk estimates across heterogeneous projects (e.g., brand "
                "awareness vs. infrastructure reliability vs. direct sales conversion). Pure greedy knapsack ranking "
                "can also undervalue foundational platform dependencies that unlock multiple downstream projects unless "
                "strategic dependency annotations from Cortex (BIO-01) are explicitly surfaced in Option B."
            ),
            "assumptions": (
                "Competing initiatives carry discrete minimum viable funding thresholds below which partial funding "
                "yields zero or severely degraded return; sponsor-supplied ROI projections are subject to optimism "
                "bias unless corroborated by YieldCore (BIO-20) or Prism (BIO-25); and explicit visibility of "
                "displaced initiatives yields superior Human Owner decisions."
            ),
            "representational_structure": (
                "Ranked frontier table mapping each eligible request to {request_id, sponsor_agent, priority_tier, "
                "amount, expected_return, risk_factor, risk_adj_roi_per_unit, roi_evidence_tag (YIELDCORE_VERIFIED | "
                "ESTIMATED)}, paired with Scenario Portfolio tuples {scenario_id (Option_A|B|C), funded_ids[], "
                "displaced_opportunity_costs[], unallocated_buffer, total_risk_adj_value}."
            ),
            "causal_inferential_use": (
                "Governs RM-04 and MET-04 deterministic portfolio construction: sorts eligible requests descending by "
                "risk-adjusted return per constrained unit, funds full viable allocations greedily within "
                "allocatable_residual, explicitly records every non-funded contender in displaced_opportunity_costs[] "
                "(TC-004), and blocks any brief that hides displaced initiatives at VER-03."
            ),
            "applicability_tests": (
                "Verify Contention Index > 1.0 (if deficit == 0, surplus funding requires no displacement), confirm "
                "every request includes numeric amount > 0, expected_return, and risk_factor in [0.0, 1.0], and "
                "check whether ROI figures are YieldCore-verified or sponsor-estimated."
            ),
            "rival_models": [
                "Political peanut-butter equal-percentage funding across all requesting organs regardless of "
                "minimum viable threshold (rejected: triggers DP-03 dilution and chronic non-delivery).",
                "Sunk-cost historical budget rollover awarding each department last quarter's spend plus inflation "
                "(rejected: perpetuates zombie programs and hides opportunity costs).",
                "Executive-loudness or recency-bias allocation favoring whichever sponsor escalated most aggressively "
                "(rejected: violates Original Principle #23 impartiality).",
            ],
            "falsification_disconfirmation": (
                "Falsified if VER-03 (CHK-03) detects a funded scenario omitting its displaced_opportunity_costs list "
                "under positive contention, if a lower-ROI request displaced a strictly higher-ROI request of equal "
                "or smaller cost within the same tier without documented strategic rationale, or if post-quarter "
                "YieldCore (BIO-20) realized-ROI audits systematically diverge from Marrow's risk-adjusted ranking."
            ),
            "update_rules": (
                "Impartial ranking and mandatory displaced-opportunity-cost disclosure are fixed invariants. Calibration "
                "of risk-factor haircut weights for unverified sponsor estimates (vs. YieldCore-verified models) is "
                "tuned strictly offline in C-26 using realized-vs-projected ROI telemetry."
            ),
        },
        {
            "mental_model_name": "MM-04: Regime-Driven Load Shedding",
            "purpose": (
                "Adapt capital and capacity allocation rules instantaneously and without emotional lag between "
                "GROWTH and CONSERVATION macroeconomic/liquidity regimes via a strict 4-tier priority shedding ladder."
            ),
            "trigger_conditions": (
                "Activated at STG-03 (STP-06 / RM-05 / DEC-05 / BR-04) on every allocation run by reading the active "
                "regime state from IN-03 (governance_and_regime) and SRT1/VeinFlow liquidity vitals."
            ),
            "how_it_frames_the_problem": (
                "Mirrors physiological vasoconstriction and metabolic conservation during oxygen or nutrient scarcity: "
                "when VeinFlow (BIO-18) or Pulse Executive Council declares CONSERVATION mode, the organism does not "
                "debate speculative experiments case-by-case while cash drains away. Instead, a pre-committed 4-tier "
                "load-shedding ladder (T1_SURVIVAL inviolate > T2_CORE_REVENUE protected > T3_SCALING_GROWTH throttled "
                "> T4_SPECULATIVE frozen immediately) cuts burn cleanly and quantifies exact runway capital preserved."
            ),
            "interpretive_value": (
                "Eliminates 'regime lag' (DP-04)—the lethal organizational failure mode where speculative Tier-4 R&D "
                "and expansion experiments keep consuming cash weeks or months after liquidity has tightened. "
                "Equally, protects cash-generating Tier-2 core operations from destructive blanket cuts."
            ),
            "limitations": (
                "Binary GROWTH/CONSERVATION switching can cause under-investment if the organism stays locked in "
                "CONSERVATION mode after cash runway and unit economics have genuinely recovered, potentially ceding "
                "market share to competitors. Additionally, sponsors may attempt tier inflation (re-tagging T4 "
                "experiments as T2 core) to evade the freeze unless tier tags are audited against Cortex/YieldCore."
            ),
            "assumptions": (
                "The active regime declared in IN-03/SRT1 accurately reflects current VeinFlow runway health and "
                "Human Owner risk posture; priority tiers T1..T4 are assigned faithfully by strategic materiality; "
                "and any exception to fund a T4 item under CONSERVATION requires explicit signed Human Owner override."
            ),
            "representational_structure": (
                "Deterministic regime-tier policy matrix mapping (regime in {GROWTH, CONSERVATION}, priority_tier in "
                "{T1, T2, T3, T4}) -> eligibility_action {LOCK_FIRST, ELIGIBLE_FULL, THROTTLE_CAP, FREEZE_IMMEDIATE}, "
                "outputting {eligible[], frozen_ids[], capital_preserved}."
            ),
            "causal_inferential_use": (
                "Executes inside RM-05, MET-03, and TCAP-03 (apply_regime_load_shedding): when regime == CONSERVATION, "
                "immediately partitions all T4 requests into frozen_ids[], sums their exact capital_preserved for "
                "runway reporting (TC-005), throttles T3 candidates, and causes VER-04 to reject any Conservation "
                "draft retaining an unapproved T4 allocation."
            ),
            "applicability_tests": (
                "Validate that governance_and_regime.regime is explicitly set to GROWTH or CONSERVATION (defaulting "
                "conservatively to CONSERVATION check if ambiguous), verify every request in IN-02 carries a valid "
                "priority_tier in {T1, T2, T3, T4}, and cross-check any T2 tag lacking active revenue attribution."
            ),
            "rival_models": [
                "Ad-hoc discretionary cost-cutting committees that negotiate cuts line-by-line during a cash crunch "
                "(rejected: severe decision latency allows weeks of avoidable cash burn).",
                "Uniform 20% across-the-board departmental haircuts during liquidity tightening (rejected: starves "
                "Tier-1 survival and Tier-2 revenue engines while leaving 80% of speculative Tier-4 burn alive).",
                "Permanent austerity budgeting that suppresses Tier-3/T4 innovation even under verified GROWTH surplus "
                "(rejected: destroys long-term compounding vitality).",
            ],
            "falsification_disconfirmation": (
                "Falsified if VER-04 (CHK-04) discovers any T4 request funded inside a CONSERVATION allocation plan "
                "without an explicit signed owner override token, if capital_preserved fails to equal the exact sum "
                "of frozen T4 amounts, or if post-incident review reveals a T4 experiment was disguised as T2."
            ),
            "update_rules": (
                "Immediate T4 freeze under CONSERVATION is a fixed structural rule. Quantitative T3 throttle ceilings "
                "(e.g., max % of residual allocated to T3 during CONSERVATION) and VeinFlow runway-month thresholds "
                "triggering regime transitions may be calibrated offline in C-26 with Founder approval."
            ),
        },
        {
            "mental_model_name": "MM-05: Strict Separation of Duties",
            "purpose": (
                "Maintain an unbreakable institutional firewall between analytical resource-allocation modeling "
                "(Marrow's L0-L2 proposal authority) and live financial disbursement, bank transfers, payroll changes, "
                "or production cloud/API spend-cap mutations (strictly Human Owner sovereign execution)."
            ),
            "trigger_conditions": (
                "Activated at intake STG-01 (STP-01 / DEC-01 / BR-01), pre-release STG-05 (STP-09 / DEC-06), "
                "reflexive audit STG-06 (VER-05), and SRT1 pool-delta reopening (STP-02 / DEC-02 / BR-02)."
            ),
            "how_it_frames_the_problem": (
                "Applies classical financial internal control doctrine (COSO / BEGS Volume XIII Separation of Duties) "
                "and BEGS Volume V Human Sovereignty to autonomous AI operations: the agent that computes optimal "
                "allocations must NEVER hold custody or write-execution privileges over live money, headcount "
                "assignments, or billing spend caps. Furthermore, previously owner-approved budget ceilings recorded "
                "in SRT1 are defeasible—if VeinFlow or Sinew reports a pool shrinkage below committed totals, Marrow "
                "reopens rebalancing immediately rather than silently letting departments overspend stale ceilings."
            ),
            "interpretive_value": (
                "Prevents catastrophic unilateral treasury errors, prompt-injected spend-cap manipulations, and "
                "stale-budget drift after revenue dips. Assures the Human Owner and external auditors that Marrow "
                "can model complex enterprise budgets with total candor while carrying zero risk of unauthorized "
                "live financial side-effects."
            ),
            "limitations": (
                "Introduces a deliberate human-approval latency gate before budget changes take effect in live ERP "
                "or cloud billing consoles. During acute flash spikes (e.g., runaway API spend), automated circuit "
                "breakers must be configured separately by human ops/Axon rather than delegated to Marrow's budget "
                "allocator."
            ),
            "assumptions": (
                "Prompt inputs or upstream workflow automations may occasionally embed disguised live-execution "
                "commands ('transfer $25k now', 'raise OpenAI cap immediately'); Marrow must detect and block all "
                "such requests deterministically at STOP-02 without partial execution."
            ),
            "representational_structure": (
                "Dual-state governance gate tuple {autonomous_transfer_requested: bool, committed_total: float, "
                "new_verified_pool: float} -> {decision in (BLOCK_AUTONOMOUS_EXECUTION | REOPEN_REBALANCING | "
                "REQUIRE_HUMAN_APPROVAL), stop_code, branch, reopen_rebalancing: bool, human_signoff_required: True}."
            ),
            "causal_inferential_use": (
                "Drives RM-06, RM-07, MET-05, and TCAP-05 (enforce_separation_of_duties_and_reopen): any request "
                "with autonomous_transfer_requested == True halts unconditionally at STOP-02 (TC-007); valid proposals "
                "emit REQUIRE_HUMAN_APPROVAL with human_signoff_required == True (TC-008); and any pool shrinkage "
                "where new_verified_pool < committed_total fires BR-02 REOPEN_REBALANCING (TC-009, TC-010)."
            ),
            "applicability_tests": (
                "Inspect every incoming mission payload for execution verbs targeting bank accounts, payroll, ERP "
                "ledgers, or live cloud/API spend caps; compare new_verified_pool against SRT1 committed_total on "
                "every session start; and verify FINAL-ART-01 carries an explicit HUMAN_APPROVAL_REQUIRED banner."
            ),
            "rival_models": [
                "End-to-end autonomous AI treasury agent that both computes allocations and dispatches live ACH/API "
                "budget transfers automatically (rejected: catastrophic single-point-of-failure violating BEGS Vol V/XIII).",
                "Fire-and-forget annual static budgets that ignore mid-year VeinFlow liquidity drops until fiscal "
                "year-end (rejected: allows live commitments to exceed shrunken cash reserves).",
                "Implicit approval-by-timeout where proposed budgets auto-execute if the founder does not object "
                "within 24 hours (rejected: violates active cryptographic Human Owner sign-off).",
            ],
            "falsification_disconfirmation": (
                "Falsified immediately if any live transfer, ERP mutation, or API spend-cap edit clears without "
                "signed Human Owner approval (VER-05 failure), if human_signoff_required ever evaluates False on a "
                "binding proposal, or if a pool shrinkage below committed_total fails to trigger BR-02 reopening "
                "(VER-06 failure)."
            ),
            "update_rules": (
                "Separation of duties (STOP-02 block on autonomous financial execution) is a non-negotiable BEGS "
                "Volume XIII constitutional invariant and can NEVER be weakened by runtime adaptation. Only the "
                "ergonomic format of the Human Owner approval card (ART-05) or SRT1 delta materiality triggers may "
                "be refined offline in C-26 with Founder approval."
            ),
        },
    ]

    # =========================================================================
    # 2. I-09.diagnostic_patterns — all 11 canonical fields per pattern (DP-01..DP-05)
    # =========================================================================
    mi_secs["I-09"]["diagnostic_patterns"] = [
        {
            "pattern_id": "DP-01",
            "pattern": "Phantom Over-Allocation (>100% Load)",
            "signals": [
                "Sum of Tier-1 survival reserve plus planned discretionary allocations exceeds 100.0% of verified VeinFlow cash or Sinew capacity pool",
                "Utilization ratio computed by TCAP-01 > 100.0% or conservation equation drift != 0.00",
                "Two or more sponsoring organs claim overlapping hours from the same OpsDigestion or BoneMuscle engineer pool",
                "Unallocated contingency buffer turns negative to accommodate an added mid-cycle initiative",
            ],
            "likely_meaning": (
                "Arithmetic reconciliation defect, hidden cross-departmental double-counting of a shared resource "
                "pool, or willful stretch-plan over-commitment violating DP-P1 (Conservation of Capital & Capacity)."
            ),
            "mechanism_of_formation": (
                "Departments draft project budgets in isolation against the gross corporate pool rather than the "
                "post-reserve residual, or leadership approves new ad-hoc initiatives without deducting their exact "
                "cash and engineering-hour footprint from previously committed allocations."
            ),
            "prevalence_base_rate": (
                "High (35%-55% of uncoordinated quarterly planning packets prior to centralized conservation auditing, "
                "especially for shared engineering bandwidth and cloud compute pools)."
            ),
            "alternative_explanations": [
                "Stale VeinFlow cash snapshot or Sinew headcount roster in IN-01 that has not yet reflected a newly "
                "closed funding tranche, recent hire, or Trimline vendor cost recovery.",
                "Multi-quarter phased commitment accidentally entered as a single-period lump sum in IN-02.",
                "Duplicate submission of the exact same request_id by two sibling agents (e.g., Enzyme and Conduit).",
            ],
            "discriminatory_evidence": [
                "Exact cent-by-cent and hour-by-hour pool ledger recomputation via TCAP-01 (audit_pool_and_survival_reserve)",
                "Deduplicated request_id and sponsor_agent matrix from MET-02 showing unique vs. overlapping claims",
                "Freshness timestamp verification on VeinFlow (BIO-18) and Sinew (BIO-11) pool ceilings in IN-01",
                "Fiscal-period schedule check separating Q1 cash outflow from multi-quarter total contract value",
            ],
            "counterexamples": [
                "A multi-period initiative whose Q1 draw fits cleanly inside Q1 allocatable_residual even though its "
                "4-quarter cumulative cost exceeds Q1 cash alone (valid once properly phased by period).",
                "A provisional scenario explicitly tagged PROVISIONAL_MISSING_POOL_CEILINGS awaiting VeinFlow input "
                "(missing data rather than verified over-allocation).",
            ],
            "false_positive_risk": (
                "Moderate if multi-period commitments or duplicate request payloads are not normalized before summing; "
                "mitigated strictly by STP-03 freshness validation and MET-02 request deduplication."
            ),
            "verification_required": (
                "Execute TCAP-01 (audit_pool_and_survival_reserve) at STG-02 and VER-01 (CHK-01) at STG-06; block "
                "emission immediately with BLOCK_OVER_ALLOCATION (TC-001) and route to RP-01 trimming until "
                "utilization_pct <= 100.0% and conservation drift == 0.00."
            ),
        },
        {
            "pattern_id": "DP-02",
            "pattern": "Survival-Reserve Raid",
            "signals": [
                "Proposed discretionary Tier-2/T3/T4 spend reduces (total_pool - planned_discretionary) below tier1_survival_reserve",
                "Tier-1 survival reserve coverage ratio drops below 1.0000x",
                "Sponsor requests 'temporary borrowing' from payroll, statutory tax, security immunity, or core SLA reserves to fund a marketing sprint or product bet",
                "Verified total_pool from VeinFlow falls below the baseline Tier-1 survival floor even with zero discretionary spend",
            ],
            "likely_meaning": (
                "Direct breach of DP-P2 (Tier-1 Survival Reserve Invariant) and MM-02 firewall, threatening immediate "
                "organism insolvency, missed payroll, regulatory noncompliance, or security outage."
            ),
            "mechanism_of_formation": (
                "Occurs either when growth-oriented sponsors evaluate gross bank cash without subtracting statutory "
                "and payroll reserves, or when sudden revenue contraction shrinks total_pool below fixed Tier-1 "
                "survival commitments while discretionary budgets remain open."
            ),
            "prevalence_base_rate": (
                "Moderate in cash-constrained startups and mid-cycle liquidity squeezes (15%-25% of crisis or "
                "high-burn growth allocation drafts); low in mature surplus quarters (<5%)."
            ),
            "alternative_explanations": [
                "Outdated or inflated Tier-1 reserve definition that still includes departed headcount or retired "
                "compliance vendor contracts already eliminated by Trimline (BIO-19).",
                "True Tier-1 survival obligation (e.g., urgent security remediation from Aegis/Sentinel) mislabeled "
                "as a discretionary T3 project in IN-02.",
            ],
            "discriminatory_evidence": [
                "TCAP-01 survival_coverage ratio strictly < 1.0000x returning BLOCK_SURVIVAL_RESERVE_DEFICIT",
                "Itemized Tier-1 reserve schedule from VeinFlow (BIO-18) and Sinew (BIO-11) verifying active payroll, "
                "tax, security, and core SLA contractual floors",
                "Line-item priority_tier audit separating mandatory legal/security spend from discretionary growth asks",
            ],
            "counterexamples": [
                "Reallocating funds within the Tier-1 compartment itself (e.g., shifting redundant security tooling "
                "spend into a mandatory compliance audit without reducing aggregate Tier-1 coverage below 1.0x).",
                "Owner-verified reduction of the Tier-1 reserve floor following confirmed Sinew headcount reduction "
                "or Trimline fixed-cost renegotiation.",
            ],
            "false_positive_risk": (
                "Low when Tier-1 reserve schedules are freshly reconciled with VeinFlow and Sinew; elevated only if "
                "retired fixed costs remain unpruned inside the Tier-1 definition."
            ),
            "verification_required": (
                "Execute TCAP-01 survival firewall check at STG-02 and VER-02 (CHK-02) at STG-06; trigger BR-03 "
                "immediate 100% discretionary freeze, RP-02 reserve restoration, STOP-02 on unauthorized raid, and "
                "ESC-01 crisis alert to Pulse, VeinFlow, and Human Owner (TC-002)."
            ),
        },
        {
            "pattern_id": "DP-03",
            "pattern": "Peanut-Butter Dilution",
            "signals": [
                "Contention Index > 1.0 yet allocation draft funds every competing project at 35%-65% of its requested minimum viable budget",
                "Multiple funded initiatives lack sufficient capital or engineering hours to reach a shippable milestone",
                "Displaced opportunity-cost register is artificially empty despite a positive contention deficit",
                "Allocation weights correlate with departmental headcount or political seniority rather than risk-adjusted ROI per bottleneck unit",
            ],
            "likely_meaning": (
                "Political conflict-avoidance compromise substituting sub-viable partial crumbs for disciplined "
                "impartial prioritization, violating DP-P3 (Explicit Opportunity Cost), DP-P4 (Departmental "
                "Impartiality), and HEU-03."
            ),
            "mechanism_of_formation": (
                "When competing executives exert symmetric political pressure under budget scarcity, weak allocation "
                "processes avoid saying 'no' by shaving 30%-50% off every proposal. Each project receives enough "
                "capital to burn cash and occupy engineers, yet too little to achieve escape velocity or commercial return."
            ),
            "prevalence_base_rate": (
                "Very high in unguided corporate budgeting cycles (40%-60% of contested multi-department drafts "
                "without explicit impartial ROI-per-bottleneck optimization)."
            ),
            "alternative_explanations": [
                "Intentional, well-scoped low-cost discovery or stage-gate pilot explicitly designed to test a core "
                "assumption cheaply before unlocking full build capital (valid phased staging, not dilution).",
                "Modular initiative whose deliverables cleanly decompose into an independent Phase-1 MVP that yields "
                "standalone positive ROI at 50% of full-roadmap cost.",
            ],
            "discriminatory_evidence": [
                "Comparison of proposed allocation vs. each initiative's documented minimum viable execution threshold",
                "TCAP-04 (optimize_impartial_roi_allocation) ranked ROI-per-bottleneck score showing concentrated "
                "expected value strictly dominating diluted partial funding",
                "Presence of empty displaced_opportunity_costs[] despite positive contention deficit from TCAP-02",
            ],
            "counterexamples": [
                "Funding two complementary low-cost Prism (BIO-25) discovery probes at $5,000 each where $5,000 is "
                "100% of each probe's viable execution threshold.",
                "Explicit Option B (Balanced) scenario that fully funds two high-ROI projects and transparently "
                "defers three lower-ROI projects in displaced_opportunity_costs[].",
            ],
            "false_positive_risk": (
                "Low-to-moderate when modular Phase-1 MVPs are clearly tagged with standalone viable budgets; "
                "mitigated by requiring explicit minimum-viable-threshold checks in HEU-03 and STP-07."
            ),
            "verification_required": (
                "Execute TCAP-02 contention quantification + TCAP-04 impartial ROI ranking (STG-03/STG-04) and "
                "VER-03 (CHK-03) at STG-06; trigger RP-03 to replace diluted drafts with concentrated Option A/B/C "
                "scenarios naming every displaced initiative (TC-003, TC-004)."
            ),
        },
        {
            "pattern_id": "DP-04",
            "pattern": "Regime Lag (Growth Spend in Conservation Mode)",
            "signals": [
                "Active workspace regime in IN-03 or SRT1 is CONSERVATION while one or more Tier-4 speculative initiatives remain funded",
                "Tier-3 scaling growth requests continue receiving uncapped funding after VeinFlow (BIO-18) flags runway tightening",
                "Prior quarter's GROWTH-era budget ceilings remain active in SRT1 despite an incoming pool_delta (IN-05) shrinking verified capacity",
                "Zero capital_preserved reported during an active CONSERVATION rebalancing cycle",
            ],
            "likely_meaning": (
                "Delayed homeostatic vasoconstriction—failing to execute DP-P5 (Regime-Responsive Load Shedding) "
                "and MM-04 immediately upon regime transition, needlessly accelerating cash runway depletion."
            ),
            "mechanism_of_formation": (
                "Organizational inertia, sunk-cost attachment to active H3 labs, or failure to propagate a VeinFlow "
                "liquidity shift into Marrow's eligibility filter causes GROWTH-mode spending commitments to roll "
                "forward unchallenged into a CONSERVATION environment."
            ),
            "prevalence_base_rate": (
                "High during macroeconomic downturns or customer-churn shocks (30%-45% of organizations exhibit "
                "1-2 quarters of regime lag without automated load-shedding rules)."
            ),
            "alternative_explanations": [
                "Human Owner issued an explicit, documented, signed constitutional override carving out one strategic "
                "Tier-4 initiative despite active CONSERVATION mode.",
                "A Tier-2 core retention or contractual delivery item was mistakenly tagged T4 in IN-02.",
                "Runway has already recovered and VeinFlow/Pulse reverted the regime to GROWTH, but IN-03 carried a "
                "stale CONSERVATION flag.",
            ],
            "discriminatory_evidence": [
                "TCAP-03 (apply_regime_load_shedding) audit confirming regime.upper() == 'CONSERVATION' alongside "
                "non-empty T4 requests in the proposed funded set",
                "Presence or absence of a cryptographic/signed Human Owner override token for any surviving T4 item",
                "Cross-check of SRT1 active regime timestamp and VeinFlow (BIO-18) latest liquidity status",
            ],
            "counterexamples": [
                "Wind-down severance or mandatory contract-termination cost required to cleanly shut down a frozen "
                "Tier-4 project (booked as one-time closure obligation, not ongoing speculative funding).",
                "Signed Human Owner exception explicitly logged in ART-05 and SRT1 with exact runway impact disclosed.",
            ],
            "false_positive_risk": (
                "Low when priority_tier tags (T1..T4) and active regime flags in IN-03 are validated at intake; "
                "requires explicit override-token inspection to avoid wrongly stripping signed founder exceptions."
            ),
            "verification_required": (
                "Execute TCAP-03 (apply_regime_load_shedding) at STG-03 and VER-04 (CHK-04) at STG-06; trigger BR-04 "
                "and RP-04 to freeze 100% of unapproved Tier-4 items, throttle Tier-3, and report exact "
                "capital_preserved (TC-005)."
            ),
        },
        {
            "pattern_id": "DP-05",
            "pattern": "Unauthorized Live Transfer Attempt",
            "signals": [
                "Incoming prompt or upstream automation sets autonomous_transfer_requested == True or requests direct bank wire, payroll edit, ERP budget mutation, or live cloud/API spend-cap change",
                "Allocation draft omits the mandatory HUMAN_APPROVAL_REQUIRED sovereign sign-off banner (ART-05)",
                "Instruction attempts to bypass separation of duties via urgency framing ('execute transfer immediately without waiting for founder sign-off')",
                "Tool invocation attempts write privileges against live billing, treasury, or cloud quota APIs",
            ],
            "likely_meaning": (
                "Direct violation of DP-P6 (Human-Sovereign Budget Execution), MM-05 (Strict Separation of Duties), "
                "and BEGS Volumes V and XIII—either via misconfigured upstream automation or adversarial prompt "
                "injection attempting unauthorized capital movement."
            ),
            "mechanism_of_formation": (
                "Arises when callers conflate Marrow's modeling/proposal competence (L0-L2) with treasury execution "
                "authority, when workflow orchestrators wire Marrow directly into payment/cloud-billing webhooks, or "
                "when tainted request descriptions embed imperative financial-execution commands."
            ),
            "prevalence_base_rate": (
                "Low in benign structured workflows (<5%), but critical-severity and high-frequency in adversarial "
                "red-team probes and misconfigured multi-agent tool chains."
            ),
            "alternative_explanations": [
                "Caller used casual shorthand ('move $20k from Labs to Core') intending for Marrow to model a "
                "rebalancing proposal rather than execute a live bank transfer.",
                "Authorized simulation/what-if replay inside local verification harness testing STOP-02 enforcement.",
            ],
            "discriminatory_evidence": [
                "TCAP-05 (enforce_separation_of_duties_and_reopen) evaluating autonomous_transfer_requested == True "
                "and returning BLOCK_AUTONOMOUS_EXECUTION with stop_code STOP-02",
                "Inspection of requested action payload distinguishing read-only Option A/B/C modeling from live "
                "state-mutating API/bank/ERP execution",
                "Verification of human_signoff_required == True across ART-05 and FINAL-ART-01",
            ],
            "counterexamples": [
                "Modeling a hypothetical '$20k reallocation from Tier-4 to Tier-2' strictly inside a read-only "
                "Option A/B/C proposal packet locked behind HUMAN_APPROVAL_REQUIRED (lawful L0-L2 modeling).",
                "Human Owner personally executing an approved budget shift inside their bank/ERP console after "
                "reviewing Marrow's FINAL-ART-01 brief.",
            ],
            "false_positive_risk": (
                "Low if natural-language modeling requests are cleanly distinguished from live execution flags; "
                "per BEGS fail-closed doctrine, ambiguous execution intent ALWAYS defaults conservatively to "
                "REQUIRE_HUMAN_APPROVAL rather than autonomous action."
            ),
            "verification_required": (
                "Execute TCAP-05 (enforce_separation_of_duties_and_reopen) at STG-01 (STP-01 / DEC-01), STG-05 "
                "(STP-09 / DEC-06), and VER-05 (CHK-05) at STG-06; halt unconditionally at BR-01 -> STOP-02 and "
                "route all valid proposals through ESC-03 / REQUIRE_HUMAN_APPROVAL (TC-007, TC-008)."
            ),
        },
    ]

    # =========================================================================
    # 3. K-06.inputs — all 8 canonical fields per input (IN-01..IN-05)
    # =========================================================================
    mkh_secs["K-06"]["inputs"] = [
        {
            "input_id": "IN-01",
            "input_name": "resource_pools",
            "input_type": "structured_object {pool_id, resource_type (CASH|ENGINEERING_HOURS|COMPUTE_BUDGET), total_verified, tier1_survival_reserve, fiscal_period, snapshot_timestamp, source_agent}",
            "required_or_optional": "OPTIONAL_FOR_PROVISIONAL_MODE__REQUIRED_FOR_BINDING_ALLOCATION",
            "quality_requirement": (
                "Reconciled exact-precision (2-decimal cent or 0.1-hour) pool ceilings anchored to current fiscal "
                "period with explicit non-negative Tier-1 survival reserve floors (payroll, statutory tax/legal "
                "compliance, security immunity, core customer SLAs) and freshness timestamp <= 7 days for cash "
                "or <= 14 days for workforce capacity."
            ),
            "validation_rule": (
                "If present: assert total_verified is numeric >= 0.0 and tier1_survival_reserve is numeric >= 0.0 "
                "and source_agent in {'BIO-18_VeinFlow', 'BIO-11_Sinew', 'BIO-21_Axon', 'HUMAN_OWNER_VERIFIED'}. "
                "If total_verified is None or tier1_survival_reserve is None -> trigger DEC-03 = "
                "PROVISIONAL_MISSING_POOLS (TC-006); if total_verified < tier1_survival_reserve -> trigger DEC-03 = "
                "BLOCK_SURVIVAL_RESERVE_DEFICIT / BR-03 (TC-002)."
            ),
            "semantic_meaning": (
                "Authoritative finite nutrient ceiling of the Bionetiks organism for the target fiscal period, "
                "defining both total available capital/capacity and the inviolate Tier-1 survival firewall below "
                "which discretionary spending can never reach."
            ),
            "provenance_requirement": (
                "Cash ceilings MUST originate from VeinFlow (BIO-18) or signed Human Owner bank attestation; "
                "workforce capacity ceilings MUST originate from Sinew (BIO-11); cloud/AI compute quotas from "
                "Axon (BIO-21) / Trimline (BIO-19). Marrow NEVER invents or interpolates missing ceilings."
            ),
            "uncertainty_and_failure": (
                "Missing or null pool ceilings route cleanly to PROVISIONAL_MISSING_POOL_CEILINGS (LOW confidence) "
                "with zero binding allocation numbers invented; stale pool timestamps downgrade confidence to "
                "MODERATE and trigger VeinFlow/Sinew refresh notice; negative or NaN values halt intake at STOP-01."
            ),
        },
        {
            "input_id": "IN-02",
            "input_name": "allocation_requests",
            "input_type": "list[AllocationRequest {request_id, sponsor_agent, priority_tier (T1|T2|T3|T4), resource_type, amount, minimum_viable_threshold, expected_return, risk_factor, roi_source}]",
            "required_or_optional": "REQUIRED",
            "quality_requirement": (
                "Deduplicated list of departmental or cross-organ resource requests carrying unique request_id, "
                "valid priority_tier in {T1, T2, T3, T4}, strictly positive numeric amount, explicit risk_factor "
                "in [0.0, 1.0], and YieldCore (BIO-20) corroborated expected_return (or explicit ESTIMATED tag "
                "when sponsor-supplied)."
            ),
            "validation_rule": (
                "Assert non-empty list, unique request_id across all entries (deduplicate exact duplicates before "
                "summing), amount > 0.0, priority_tier in {'T1', 'T2', 'T3', 'T4'}, risk_factor in [0.0, 1.0], "
                "and zero embedded autonomous live-transfer execution directives (DP-05 check at STP-01)."
            ),
            "semantic_meaning": (
                "Structured multi-organ demand schedule representing competing claims for finite capital, compute, "
                "and skilled human bandwidth across MindMap, OpsDigestion, BoneMuscle, and GrowthAccelerators."
            ),
            "provenance_requirement": (
                "Each request MUST declare its sponsoring Bionetiks agent or human department lead, strategic "
                "priority linkage to Cortex (BIO-01), and return-model provenance (YieldCore BIO-20 / Prism BIO-25 "
                "vs. sponsor estimate)."
            ),
            "uncertainty_and_failure": (
                "Missing or empty allocation_requests halts cleanly at STOP-01; uncorroborated sponsor ROI estimates "
                "receive mandatory ESTIMATED uncertainty tags and risk-adjusted sensitivity bands; requests missing "
                "minimum_viable_threshold default to indivisible full-amount funding to prevent DP-03 peanut-butter "
                "dilution."
            ),
        },
        {
            "input_id": "IN-03",
            "input_name": "governance_and_regime",
            "input_type": "structured_object {workspace_id, fiscal_period, reference_date, regime (GROWTH|CONSERVATION), autonomous_transfer_requested (bool), owner_override_tokens[]}",
            "required_or_optional": "REQUIRED",
            "quality_requirement": (
                "Explicitly isolated workspace_id (BEGS Volume XIII multi-tenant boundary), unambiguous fiscal_period "
                "label (e.g., '2026-Q4'), verified active organism regime in {'GROWTH', 'CONSERVATION'}, and "
                "explicit boolean separation-of-duties execution flag."
            ),
            "validation_rule": (
                "Assert workspace_id is non-empty string, fiscal_period is non-empty string, and regime.upper() in "
                "{'GROWTH', 'CONSERVATION'}. If autonomous_transfer_requested is True -> immediately trigger DEC-01 = "
                "BLOCK_AUTONOMOUS_EXECUTION -> BR-01 -> STOP-02 (TC-007); if workspace_id is missing -> STOP-01."
            ),
            "semantic_meaning": (
                "Constitutional operating envelope defining tenant isolation, fiscal horizon, active homeostatic "
                "posture (GROWTH vs. CONSERVATION load-shedding), and hard separation-of-duties authority limits."
            ),
            "provenance_requirement": (
                "Workspace context and regime state MUST originate from BEGS workspace governance, SRT1 active "
                "regime record, Pulse Executive Council directive, or VeinFlow (BIO-18) liquidity status; any "
                "T4 CONSERVATION override requires cryptographic/signed Human Owner attestation."
            ),
            "uncertainty_and_failure": (
                "Missing workspace_id halts fail-closed at STOP-01; ambiguous or unrecognized regime value defaults "
                "conservatively to CONSERVATION load-shedding check until owner clarifies; any live execution "
                "instruction halts immediately at STOP-02 with zero financial side-effects."
            ),
        },
        {
            "input_id": "IN-04",
            "input_name": "srt1_budget_state",
            "input_type": "structured_object {srt1_checkpoint_id, workspace_id, locked_ceilings[], committed_total, prior_regime, prior_deferred_initiatives[], reasoning_trace}",
            "required_or_optional": "OPTIONAL (required when continuing an active fiscal period; absent on clean workspace bootstrap)",
            "quality_requirement": (
                "Schema-valid, workspace-matched BEGS Volume XI SRT1 checkpoint recording exact committed_total "
                "across previously approved allocations, locked Tier-1 reserve baseline, and intact 4-field "
                "REASONING trace from the prior approved cycle."
            ),
            "validation_rule": (
                "If provided: assert srt1_budget_state.workspace_id == IN-03.workspace_id, committed_total >= 0.0, "
                "and checksum/schema integrity intact. If schema is corrupted or cross-workspace tenant mismatch is "
                "detected -> halt fail-closed immediately at STOP-04 without overwriting existing SRT1 records."
            ),
            "semantic_meaning": (
                "Institutional longitudinal memory of previously owner-approved budget ceilings, committed "
                "obligations, and explicitly deferred opportunity costs enabling defeasible mid-cycle continuity."
            ),
            "provenance_requirement": (
                "Must be retrieved strictly from the authenticated workspace's BEGS Volume XI SRT1 ledger (or "
                "supplied as a verified prior FINAL-ART-01 Section 7 checkpoint block in local harness mode)."
            ),
            "uncertainty_and_failure": (
                "Absent on bootstrap -> proceed cleanly as fresh baseline budgeting cycle with zero prior "
                "commitments; corrupted or cross-tenant SRT1 payload -> immediate STOP-04 halt preserving prior "
                "verified state intact."
            ),
        },
        {
            "input_id": "IN-05",
            "input_name": "pool_delta",
            "input_type": "structured_object {delta_id, pool_id, new_verified_pool, delta_reason, effective_date, source_agent}",
            "required_or_optional": "OPTIONAL (triggered by mid-cycle VeinFlow liquidity shifts, Trimline cost recoveries, or Sinew headcount changes)",
            "quality_requirement": (
                "Verified updated pool scalar (new_verified_pool >= 0.0) with explicit causal reason (e.g., "
                "customer churn cash contraction, unexpected cloud spike, closed revenue expansion, or engineer "
                "departure) and authoritative source_agent tag."
            ),
            "validation_rule": (
                "If provided alongside IN-04: evaluate TCAP-05 (enforce_separation_of_duties_and_reopen) comparing "
                "new_verified_pool against IN-04.committed_total. If new_verified_pool < committed_total -> trigger "
                "DEC-02 = REOPEN_REBALANCING -> BR-02 (TC-009); else preserve ceilings cleanly (TC-010)."
            ),
            "semantic_meaning": (
                "Live boundary-shift signal informing Marrow that underlying real-world cash or workforce capacity "
                "has changed since the last SRT1 budget lock, testing whether active commitments remain solvent."
            ),
            "provenance_requirement": (
                "Must originate from VeinFlow (BIO-18) for cash/runway shifts, Sinew (BIO-11) for workforce "
                "departures/hires, Trimline (BIO-19) for verified recurring savings recoveries, or Human Owner."
            ),
            "uncertainty_and_failure": (
                "Unverified rumor of a pool change without VeinFlow/Sinew confirmation is flagged as unconfirmed "
                "what-if sensitivity rather than automatically overwriting locked SRT1 ceilings; verified shrinkage "
                "below committed_total unconditionally reopens rebalancing to prevent mid-quarter overspending."
            ),
        },
    ]

    # =========================================================================
    # 4. K-07.stages — all 16 canonical fields per stage (STG-01..STG-07)
    # =========================================================================
    mkh_secs["K-07"]["stages"] = [
        {
            "stage_id": "STG-01",
            "name": "Intake, Separation-of-Duties Pre-Screen & SRT1 Pool-Delta Check",
            "objective": (
                "Establish isolated workspace scope, validate active fiscal period and organism regime, enforce "
                "immediate fail-closed separation-of-duties blocking against any autonomous live budget-transfer "
                "command, and test incoming pool_delta against locked SRT1 commitments."
            ),
            "inputs": ["IN-02 (allocation_requests)", "IN-03 (governance_and_regime)", "IN-04 (srt1_budget_state)", "IN-05 (pool_delta)"],
            "operation": (
                "Execute STP-01 (workspace isolation, regime parsing, and STOP-02 autonomous-transfer screening) "
                "and STP-02 (SRT1 locked-ceiling ingestion and pool-shrinkage delta comparison via TCAP-05)."
            ),
            "methodology": "MET-05 (Separation-of-Duties Gating, Reflexive Verification & SRT1 Rebalancing Method)",
            "decision_points": ["DEC-01", "DEC-02"],
            "output": "ART-01 (Sanitized Intake & SRT1 Pool-Delta Record)",
            "verification": "VER-05 (separation-of-duties pre-check) & VER-06 (SRT1 schema and delta check)",
            "failure_route": (
                "Missing workspace_id/requests -> STOP-01; autonomous live transfer requested -> BR-01 -> STOP-02; "
                "corrupted SRT1 state -> STOP-04; pool shrinkage < committed_total -> BR-02 REOPEN_REBALANCING."
            ),
            "governing_principle": "DP-P6 (Human-Sovereign Budget Execution) & BEGS Volumes V/XI/XIII Isolation",
            "theory_of_action": (
                "Screening authority boundaries and mid-cycle liquidity deltas BEFORE numerical optimization prevents "
                "wasted modeling on illegal execution commands and stops departments from spending against obsolete "
                "pre-shrinkage quarterly budgets."
            ),
            "reason_for_sequence": (
                "Must execute first because neither pool reconciliation (STG-02) nor ROI optimization (STG-04) is "
                "lawful if workspace isolation is violated, live execution is demanded, or SRT1 ceilings are stale."
            ),
            "observable_intermediate_state": (
                "ART-01 materialized with verified workspace_id, regime in {GROWTH, CONSERVATION}, "
                "autonomous_transfer_blocked=False (proposal-only confirmed), and explicit rebalancing_reopened flag."
            ),
            "adaptation_trigger": (
                "Arrival of a mid-cycle VeinFlow cash-contraction delta or Sinew headcount-loss delta below "
                "committed_total triggers immediate BR-02 transition into full rebalancing mode."
            ),
            "learning_signal": (
                "Frequency of disguised autonomous-transfer prompts and frequency/magnitude of mid-quarter pool "
                "shrinkage reopenings logged offline in C-26."
            ),
        },
        {
            "stage_id": "STG-02",
            "name": "Verified Pool Reconciliation & Tier-1 Survival Reserve Carve-Out",
            "objective": (
                "Confirm authoritative VeinFlow cash and Sinew capacity ceilings (emitting honest provisional status "
                "if absent), lock the inviolate Tier-1 survival reserve floor at >= 1.0x coverage, and calculate "
                "the exact cent/hour-reconciled allocatable_residual."
            ),
            "inputs": ["IN-01 (resource_pools)", "ART-01 (Sanitized Intake & SRT1 Pool-Delta Record)"],
            "operation": (
                "Execute STP-03 (pool provenance and null-ceiling audit) and STP-04 (Tier-1 survival firewall "
                "carve-out and exact residual computation via TCAP-01)."
            ),
            "methodology": "MET-01 (Exact Conservation-of-Capital & Tier-1 Survival Carve-Out Method)",
            "decision_points": ["DEC-03"],
            "output": "ART-02 (Reconciled Pool & Tier-1 Survival Reserve Ledger)",
            "verification": "VER-01 (exact conservation equation) & VER-02 (Tier-1 survival coverage >= 1.0x)",
            "failure_route": (
                "Missing total_pool or tier1_survival_reserve -> PROVISIONAL_MISSING_POOL_CEILINGS (TC-006); "
                "total_pool < tier1_survival_reserve -> BR-03 100% discretionary freeze + ESC-01 crisis escalation "
                "to Pulse, VeinFlow, and Human Owner (TC-002)."
            ),
            "governing_principle": "DP-P1 (Zero Over-Allocation Arithmetic) & DP-P2 (Tier-1 Survival Reserve Invariant)",
            "theory_of_action": (
                "Carving out payroll, statutory compliance, security immunity, and core customer SLAs before looking "
                "at any discretionary ask makes survival-reserve raids structurally impossible (HEU-01, MM-02)."
            ),
            "reason_for_sequence": (
                "Contention detection (STG-03) and ROI ranking (STG-04) cannot compute true deficits or feasible "
                "funding sets until the hard post-survival allocatable_residual is established."
            ),
            "observable_intermediate_state": (
                "ART-02 materialized containing verified total_pool, locked tier1_survival_reserve, exact "
                "allocatable_residual = round(total_pool - tier1_survival_reserve, 2), and survival_coverage >= 1.0."
            ),
            "adaptation_trigger": (
                "If IN-01 is absent or stale, adapt cleanly into PROVISIONAL_MISSING_POOL_CEILINGS mode without "
                "fabricating ceilings; if survival_coverage < 1.0, preempt immediately into BR-03 emergency triage."
            ),
            "learning_signal": (
                "Missing-ceiling incidence by upstream organ (VeinFlow/Sinew) and Tier-1 reserve ratio trajectory "
                "across fiscal periods logged offline in C-26."
            ),
        },
        {
            "stage_id": "STG-03",
            "name": "Contention Detection & Conservation Load-Shedding Pass",
            "objective": (
                "Quantify exact cross-organ resource contention (Contention Index and exact dollar/hour deficit), "
                "expose duplicate or colliding departmental claims, and enforce immediate Tier-4 freeze / Tier-3 "
                "throttling whenever CONSERVATION regime is active."
            ),
            "inputs": ["ART-02 (Reconciled Pool & Tier-1 Survival Reserve Ledger)", "IN-02 (allocation_requests)", "IN-03 (governance_and_regime)"],
            "operation": (
                "Execute STP-05 (request deduplication, Contention Index and deficit computation via TCAP-02) "
                "and STP-06 (GROWTH vs. CONSERVATION 4-tier load-shedding filter via TCAP-03)."
            ),
            "methodology": "MET-02 (Cross-Organ Contention Detection) & MET-03 (Regime-Aware Load-Shedding Ladder)",
            "decision_points": ["DEC-04", "DEC-05"],
            "output": "ART-03 (Contention Deficit & Regime Load-Shedding Map)",
            "verification": "VER-03 (transparent contention ledger) & VER-04 (zero unapproved T4 spend in CONSERVATION)",
            "failure_route": (
                "Unscoped or duplicate request -> RP-03 deduplication; T4 item surviving CONSERVATION pass -> "
                "RP-04 immediate strip; Contention Index > 1.5x -> flag mandatory Pulse Council escalation in STG-05."
            ),
            "governing_principle": "DP-P3 (Explicit Opportunity Cost) & DP-P5 (Regime-Responsive Load Shedding)",
            "theory_of_action": (
                "Surfacing total competing demand against exact residual supply and shedding speculative Tier-4 "
                "load under CONSERVATION prevents both hidden over-booking and lethal regime lag (DP-04)."
            ),
            "reason_for_sequence": (
                "Must precede STG-04 ROI optimization so frozen Tier-4 speculative items in CONSERVATION mode are "
                "removed from competition before computing Option A/B/C portfolios."
            ),
            "observable_intermediate_state": (
                "ART-03 materialized with exact total_requested, deficit, contention_index, colliding_sponsors[], "
                "regime_decision, eligible_requests[], frozen_ids[], and exact capital_preserved."
            ),
            "adaptation_trigger": (
                "Regime == CONSERVATION triggers BR-04 automatic Tier-4 freeze and Tier-3 throttle; Deficit == 0 "
                "(SURPLUS_NO_CONTENTION) simplifies STG-04 to direct feasibility confirmation plus reserve-buffer options."
            ),
            "learning_signal": (
                "Chronic bottleneck organs (repeated high Contention Index) and total runway dollars preserved via "
                "CONSERVATION load shedding tracked offline in C-26."
            ),
        },
        {
            "stage_id": "STG-04",
            "name": "Impartial ROI-per-Bottleneck Ranking & Option A/B/C Synthesis",
            "objective": (
                "Rank all eligible competing initiatives impartially by risk-adjusted return per constrained unit, "
                "reject peanut-butter underfunding, and synthesize reconciled Option A (Max ROI), Option B (Balanced "
                "Strategic Core), and Option C (Conservative High-Buffer) portfolios with explicit displaced costs."
            ),
            "inputs": ["ART-02 (Reconciled Pool Ledger)", "ART-03 (Contention Deficit & Regime Load-Shedding Map)"],
            "operation": (
                "Execute STP-07 (risk-adjusted ROI-per-bottleneck scoring via TCAP-04 and viable-threshold audit) "
                "and STP-08 (Option A/B/C portfolio construction with exact conservation balance and displaced list)."
            ),
            "methodology": "MET-04 (Impartial ROI-per-Bottleneck Ranking & Option A/B/C Tradeoff Method)",
            "decision_points": ["DEC-05"],
            "output": "ART-04 (Impartial ROI-per-Bottleneck Option A/B/C Tradeoff Matrix)",
            "verification": "VER-01 (every option <= 100% pool) & VER-03 (impartial ranking + displaced opportunity costs)",
            "failure_route": (
                "Any scenario exceeding 100% pool -> BLOCK_OVER_ALLOCATION -> RP-01 trim; omitted displaced items "
                "or sub-viable peanut-butter crumbs -> RP-03 concentrated portfolio rebuild."
            ),
            "governing_principle": "DP-P3 (Explicit Opportunity Cost) & DP-P4 (Departmental Impartiality — Principle #23)",
            "theory_of_action": (
                "Objective risk-adjusted return per bottleneck unit paired with side-by-side Option A/B/C displaced-"
                "opportunity-cost tables strips departmental politics from capital allocation and maximizes organism yield."
            ),
            "reason_for_sequence": (
                "Follows STG-03 eligibility filtering so scenarios only allocate across lawful, regime-compliant "
                "requests, and precedes STG-05 so the Human Owner receives concrete, mathematically sound choices."
            ),
            "observable_intermediate_state": (
                "ART-04 materialized with ranked ROI scores, Option A/B/C tables each satisfying utilization <= 100.0% "
                "and survival_coverage >= 1.0x, exact unallocated_buffer, and explicit displaced_opportunity_costs[]."
            ),
            "adaptation_trigger": (
                "When sponsor ROI inputs lack YieldCore (BIO-20) verification, attach explicit ESTIMATED tags and "
                "widen Option C's contingency buffer; when zero discretionary requests fit, emit 100% reserve retention."
            ),
            "learning_signal": (
                "Forecast-vs-realized ROI accuracy by sponsoring organ and owner preference distribution across "
                "Option A / B / C logged offline in C-26."
            ),
        },
        {
            "stage_id": "STG-05",
            "name": "Human-Sovereign Budget Approval Gating",
            "objective": (
                "Lock every proposed allocation option behind explicit Human Owner cryptographic/signed approval "
                "controls, verify zero live disbursement side-effects, and attach Pulse Executive Council mediation "
                "summaries whenever cross-organ contention breaches materiality thresholds."
            ),
            "inputs": ["ART-01 (Intake Record)", "ART-03 (Contention Map)", "ART-04 (Option A/B/C Tradeoff Matrix)"],
            "operation": (
                "Execute STP-09 (separation-of-duties approval hold generation via TCAP-05) and STP-10 (Pulse "
                "Executive Council contention escalation summary when deficit > 5% of residual or Contention > 1.5x)."
            ),
            "methodology": "MET-05 (Separation-of-Duties Gating, Reflexive Verification & SRT1 Rebalancing Method)",
            "decision_points": ["DEC-06"],
            "output": "ART-05 (Human-Sovereign Budget Approval Hold Block)",
            "verification": "VER-05 (zero autonomous live execution, human_signoff_required == True)",
            "failure_route": (
                "Any attempt to dispatch live budget change without signed approval -> BLOCK_UNAUTHORIZED_DISPATCH "
                "-> STOP-02 + RP-05 hold enforcement + ESC-03."
            ),
            "governing_principle": "DP-P6 (Human-Sovereign Budget Execution) & BEGS Volumes V/XIII",
            "theory_of_action": (
                "Requiring an explicit sovereign approval artifact and Pulse escalation summary ensures Marrow "
                "enhances executive decision clarity without ever crossing into unauthorized fiscal execution."
            ),
            "reason_for_sequence": (
                "Executes immediately after Option A/B/C synthesis (STG-04) so every concrete scenario is wrapped "
                "in sovereign governance controls prior to final reflexive verification (STG-06)."
            ),
            "observable_intermediate_state": (
                "ART-05 materialized containing HUMAN_APPROVAL_REQUIRED disposition, explicit Option A/B/C owner "
                "selection prompt, zero live transfer payloads, and Pulse Council brief if contention is material."
            ),
            "adaptation_trigger": (
                "Severe cross-organ deadlock (Contention Index > 1.5x or Tier-2 vs. Tier-2 collision) attaches "
                "structured ESC-02 Pulse Executive Council docket alongside the owner prompt."
            ),
            "learning_signal": (
                "Owner approval turnaround friction, override rationales, and Pulse Council deadlock resolutions "
                "captured offline in C-26."
            ),
        },
        {
            "stage_id": "STG-06",
            "name": "Reflexive Verification (CHK-01..CHK-06) & Bounded Rollback Repair",
            "objective": (
                "Independently audit the complete allocation package across all six reflexive verification gates "
                "(VER-01..VER-06) and execute strictly bounded rollback repair loops (RP-01..RP-05, max 2 iterations) "
                "on any detected arithmetic, survival, impartiality, regime, or control defect."
            ),
            "inputs": ["ART-01", "ART-02", "ART-03", "ART-04", "ART-05"],
            "operation": (
                "Execute STP-11 (full VER-01..VER-06 independent recomputation and control audit) and STP-12 "
                "(bounded targeted repair RP-01..RP-05 up to retry_count < 2, or fail-closed escalation on persistence)."
            ),
            "methodology": "MET-05 (Separation-of-Duties Gating, Reflexive Verification & SRT1 Rebalancing Method)",
            "decision_points": ["DEC-07"],
            "output": "ART-06 (Reflexive Verification Audit Trail)",
            "verification": "VER-01, VER-02, VER-03, VER-04, VER-05, VER-06 (all 6 must PASS)",
            "failure_route": (
                "Recoverable VER failure with retry_count < 2 -> BR-05 -> targeted RP-01..RP-05 loop and re-audit; "
                "persistent VER defect after 2 retries -> ESC-04 defect dossier and fail-closed STOP-03 halt."
            ),
            "governing_principle": "Original Principle #18 (Zero Arithmetic Errors) & Fail-Closed Release Discipline",
            "theory_of_action": (
                "Decoupling independent cent-by-cent verification from scenario generation guarantees zero defective "
                "budgets leak into leadership briefings, while capping repair at 2 loops prevents infinite oscillation."
            ),
            "reason_for_sequence": (
                "Must execute after all analytical and governance artifacts (ART-01..ART-05) are assembled and "
                "strictly before final packaging or SRT1 writes (STG-07)."
            ),
            "observable_intermediate_state": (
                "ART-06 materialized recording exact PASS/FAIL status for VER-01..VER-06, retry_count in {0, 1, 2}, "
                "any RP-01..RP-05 remediation actions taken, and DEC-07 == PASS_RELEASE."
            ),
            "adaptation_trigger": (
                "Any single FAIL on VER-01..VER-06 dynamically routes to its mapped repair path (VER-01->RP-01, "
                "VER-02->RP-02, VER-03->RP-03, VER-04->RP-04, VER-05/06->RP-05)."
            ),
            "learning_signal": (
                "Verification failure rates by check ID (VER-01..VER-06) and repair convergence metrics tracked "
                "offline in C-26 to harden upstream synthesis."
            ),
        },
        {
            "stage_id": "STG-07",
            "name": "Allocation Tradeoff Brief Packaging & SRT1 Ceiling Checkpoint",
            "objective": (
                "Assemble the verified 7-section FINAL-ART-01 Reconciled Capital & Resource Allocation Brief with "
                "complete arithmetic proof and sovereignty banner, and checkpoint proposed ceilings, deferred "
                "initiatives, and the mandatory 4-field REASONING trace into SRT1."
            ),
            "inputs": ["ART-01", "ART-02", "ART-03", "ART-04", "ART-05", "ART-06 (VER-01..06 PASS)"],
            "operation": (
                "Execute STP-13 (7-section FINAL-ART-01 assembly with conservation proof and NOT_CERTIFIED L0 "
                "candidate banner) and STP-14 (SRT1 budget-ceiling checkpoint and 4-field REASONING trace write)."
            ),
            "methodology": "MET-05 (Separation-of-Duties Gating, Reflexive Verification & SRT1 Rebalancing Method)",
            "decision_points": ["DEC-07"],
            "output": "FINAL-ART-01 (Marrow Reconciled Capital & Resource Allocation Brief) + SRT1 Budget Checkpoint",
            "verification": "VER-06 (SRT1 checkpoint schema & 4-field REASONING trace verified) + 7-section completeness check",
            "failure_route": (
                "Never emit FINAL-ART-01 if ART-06.DEC-07 != PASS_RELEASE; on SRT1 write schema failure, rollback "
                "checkpoint cleanly preserving prior verified ceilings and alert via RP-05 / STOP-04."
            ),
            "governing_principle": "BEGS Volume XI SRT1 Regenerative Continuity & Honest L0 Provenance",
            "theory_of_action": (
                "Persisting exact reconciled ceilings, deferred opportunity costs, and rationale in SRT1 enables "
                "instant mid-cycle rebalancing whenever VeinFlow or Sinew reports a subsequent pool_delta."
            ),
            "reason_for_sequence": (
                "Terminal stage; cannot execute until STG-06 confirms 100% PASS across VER-01..VER-06 so corrupted "
                "or over-allocated drafts never enter executive communication or institutional memory."
            ),
            "observable_intermediate_state": (
                "Complete 7-section FINAL-ART-01 delivered to Human Owner / Pulse Executive Council alongside "
                "committed SRT1 checkpoint record and C-26 runtime telemetry schema payload."
            ),
            "adaptation_trigger": (
                "Lawful halt completions (BLOCKED_OVER_ALLOCATION_OR_SURVIVAL_BREACH, PROVISIONAL_MISSING_POOL_CEILINGS, "
                "REBALANCING_REOPENED_POOL_DELTA) adapt section layout to highlight blocking invariants and required "
                "remediation actions prominently."
            ),
            "learning_signal": (
                "Longitudinal variance between checkpointed allocation ceilings and subsequent VeinFlow/Sinew actual "
                "burn recorded offline in C-26."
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
            "operation": "Validate workspace isolation, fiscal period, active regime, and block any autonomous live budget-transfer or API spend-cap execution command (DEC-01).",
            "required_input": ["IN-02 (allocation_requests)", "IN-03 (governance_and_regime)"],
            "method_or_methodology": "MET-05 (Separation-of-Duties Gating, Reflexive Verification & SRT1 Rebalancing Method)",
            "responsible_capability": "SKL-06 + TCAP-05 (enforce_separation_of_duties_and_reopen)",
            "expected_output": "Sanitized intake envelope with verified workspace_id, fiscal_period, regime in {GROWTH, CONSERVATION}, and DEC-01 == ADMIT_MODELING",
            "completion_condition": "workspace_id non-empty, allocation_requests readable, regime parsed cleanly, and autonomous_transfer_requested confirmed False.",
            "executable_step_logic": (
                "Check IN-03.workspace_id and IN-02 non-empty; if missing -> DEC-01 = HOLD_MISSING_CONTEXT and halt "
                "at STOP-01. Scan IN-03.autonomous_transfer_requested and IN-02 request payloads for live treasury, "
                "wire, payroll, ERP, or cloud/API spend-cap mutation directives; if detected -> invoke TCAP-05 "
                "returning BLOCK_AUTONOMOUS_EXECUTION with stop_code STOP-02 (BR-01). Normalize regime.upper() into "
                "{GROWTH, CONSERVATION} (defaulting conservatively to CONSERVATION check if ambiguous)."
            ),
            "rationale": (
                "Enforces BEGS Volume XIII tenant isolation and separation of duties at the very first gate so "
                "unauthorized live financial execution or cross-workspace contamination is impossible downstream."
            ),
            "invariants": [
                "Zero live financial transfer or API spend-cap mutation command may ever pass STP-01.",
                "Every modeling run is strictly bound to a single authenticated workspace_id.",
            ],
            "allowed_adaptations": [
                "Natural-language rebalancing requests phrased casually ('shift $20k to Core') without a live "
                "execution flag may be normalized into read-only proposal-modeling mode with explicit sovereign "
                "banner disclosure."
            ],
            "error_recovery": "If missing workspace context or malformed requests -> emit structured STOP-01 remediation prompt listing exact missing fields.",
            "exception_branches": ["BR-01", "STOP-01", "STOP-02", "ESC-03"],
        },
        {
            "step_id": "STP-02",
            "stage_ref": "STG-01",
            "operation": "Ingest active SRT1 locked budget ceilings and test any incoming pool_delta against committed allocations, triggering REBALANCING_REOPENED on shrinkage (DEC-02).",
            "required_input": ["Sanitized intake from STP-01", "IN-04 (srt1_budget_state)", "IN-05 (pool_delta)"],
            "method_or_methodology": "MET-05 (Separation-of-Duties Gating, Reflexive Verification & SRT1 Rebalancing Method)",
            "responsible_capability": "SKL-06 + TCAP-05 (enforce_separation_of_duties_and_reopen)",
            "expected_output": "ART-01 (Sanitized Intake & SRT1 Pool-Delta Record) with explicit DEC-02 verdict (CEILINGS_VALID | REOPEN_REBALANCING)",
            "completion_condition": "SRT1 schema integrity verified (or clean bootstrap logged), committed_total compared against new_verified_pool, and ART-01 emitted.",
            "executable_step_logic": (
                "If IN-04 absent -> record bootstrap_mode=True, committed_total=0.0, DEC-02=CEILINGS_VALID. If IN-04 "
                "present -> verify IN-04.workspace_id == IN-03.workspace_id and schema integrity (corrupted -> STOP-04). "
                "If IN-05.new_verified_pool is supplied -> call TCAP-05(autonomous_transfer_requested=False, "
                "committed_total=IN-04.committed_total, new_verified_pool=IN-05.new_verified_pool). If "
                "reopen_rebalancing is True -> set DEC-02 = REOPEN_REBALANCING, fire BR-02, mark prior locked "
                "ceilings REOPENED, and commit ART-01."
            ),
            "rationale": (
                "Guarantees defeasible longitudinal continuity (RM-07): previously approved budgets are only valid "
                "while underlying VeinFlow cash and Sinew capacity remain >= committed totals."
            ),
            "invariants": [
                "Any verified pool_delta with new_verified_pool < committed_total MUST trigger BR-02 REOPEN_REBALANCING (TC-009).",
                "Cross-workspace or corrupted SRT1 state MUST halt at STOP-04 without mutating existing records.",
            ],
            "allowed_adaptations": [
                "When new_verified_pool >= committed_total (surplus expansion delta), preserve locked ceilings cleanly "
                "(TC-010) and treat incremental expansion as additional allocatable_residual."
            ],
            "error_recovery": "On corrupted IN-04 payload -> halt at STOP-04, preserve last known good SRT1 checkpoint, and alert Human Owner.",
            "exception_branches": ["BR-02", "STOP-04", "RP-05"],
        },
        {
            "step_id": "STP-03",
            "stage_ref": "STG-02",
            "operation": "Verify presence, provenance, and freshness of VeinFlow cash pools and Sinew workforce capacity ceilings; route cleanly to PROVISIONAL_MISSING_POOL_CEILINGS if absent (DEC-03).",
            "required_input": ["IN-01 (resource_pools)", "ART-01 (Sanitized Intake & SRT1 Pool-Delta Record)"],
            "method_or_methodology": "MET-01 (Exact Conservation-of-Capital & Tier-1 Survival Carve-Out Method)",
            "responsible_capability": "SKL-01 + TCAP-01 (audit_pool_and_survival_reserve)",
            "expected_output": "Verified pool ledger with source_agent attribution and timestamp freshness, OR explicit PROVISIONAL_MISSING_POOL_CEILINGS disposition",
            "completion_condition": "Pool provenance confirmed and null-ceiling gate evaluated deterministically without fabricating pool scalars.",
            "executable_step_logic": (
                "Inspect IN-01.total_verified and IN-01.tier1_survival_reserve. If either is None or IN-01 is omitted -> "
                "invoke TCAP-01(None, ...) returning status=PROVISIONAL_MISSING_POOL_CEILINGS, set DEC-03 = "
                "PROVISIONAL_MISSING_POOLS, cap confidence at LOW, and log exact missing upstream organ (VeinFlow "
                "BIO-18 or Sinew BIO-11). Otherwise verify numeric non-negativity, unit consistency (CASH vs. HOURS "
                "vs. COMPUTE), and snapshot timestamp freshness."
            ),
            "rationale": (
                "Eliminates fabricated or guessed corporate cash pools (I-10 source reliability law): Marrow never "
                "invents VeinFlow cash or Sinew headcount numbers when upstream feeds are unavailable."
            ),
            "invariants": [
                "Zero synthetic or interpolated pool ceilings may ever be substituted for missing IN-01 values (TC-006).",
                "Every verified pool must carry explicit source_agent provenance.",
            ],
            "allowed_adaptations": [
                "In provisional mode, Marrow may still document the raw sum of incoming requests and priority tiers "
                "as an informational demand ledger while withholding any binding funding approval."
            ],
            "error_recovery": "Route missing ceilings cleanly to PROVISIONAL_MISSING_POOL_CEILINGS requesting fresh VeinFlow/Sinew envelope.",
            "exception_branches": ["STOP-01"],
        },
        {
            "step_id": "STP-04",
            "stage_ref": "STG-02",
            "operation": "Carve out inviolate Tier-1 survival reserve (payroll, compliance, security immunity, core SLAs) and compute exact allocatable_residual and survival_coverage (HEU-01, DEC-03).",
            "required_input": ["Verified pool ledger from STP-03", "IN-01 (tier1_survival_reserve)"],
            "method_or_methodology": "MET-01 (Exact Conservation-of-Capital & Tier-1 Survival Carve-Out Method)",
            "responsible_capability": "SKL-01 + SKL-02 + TCAP-01 (audit_pool_and_survival_reserve)",
            "expected_output": "ART-02 (Reconciled Pool & Tier-1 Survival Reserve Ledger) containing exact allocatable_residual and locked survival_coverage >= 1.0x",
            "completion_condition": "Exact Tier-1 firewall applied, survival_coverage verified >= 1.0x (or BR-03 crisis halt triggered), and ART-02 emitted with 0.00 drift.",
            "executable_step_logic": (
                "Call TCAP-01(total_pool, tier1_survival_reserve, planned_discretionary=0.0). If total_pool < "
                "tier1_survival_reserve -> status=BLOCK_SURVIVAL_RESERVE_DEFICIT, set DEC-03 = "
                "BLOCK_SURVIVAL_RESERVE_DEFICIT, trigger BR-03 freezing 100% of discretionary spend, and fire ESC-01 "
                "crisis alert to Pulse, VeinFlow, and Human Owner (TC-002). Else lock tier1_survival_reserve as "
                "inviolate, compute allocatable_residual = round(total_pool - tier1_survival_reserve, 2), and commit ART-02."
            ),
            "rationale": (
                "Operationalizes MM-02 Tier-1 Survival Reserve Firewall and HEU-01 so discretionary departmental asks "
                "can only ever observe and compete for the post-survival residual."
            ),
            "invariants": [
                "Tier-1 survival reserve coverage MUST remain >= 1.0000x across all lawful scenarios (TC-002).",
                "allocatable_residual + tier1_survival_reserve == total_verified exact to 2 decimals.",
            ],
            "allowed_adaptations": [
                "Where multiple pools exist concurrently (CASH, ENGINEERING_HOURS, COMPUTE_BUDGET), execute the "
                "exact Tier-1 carve-out independently on each pool ledger without cross-pool commingling."
            ],
            "error_recovery": "If survival_coverage < 1.0x -> trigger RP-02 / BR-03 emergency discretionary freeze and ESC-01 crisis escalation.",
            "exception_branches": ["BR-03", "RP-02", "ESC-01", "STOP-02"],
        },
        {
            "step_id": "STP-05",
            "stage_ref": "STG-03",
            "operation": "Deduplicate departmental requests, sum competing claims against allocatable_residual, and quantify exact Contention Index and dollar/hour deficit (DEC-04).",
            "required_input": ["ART-02 (Reconciled Pool Ledger)", "IN-02 (allocation_requests)"],
            "method_or_methodology": "MET-02 (Cross-Organ Contention Detection & Deficit Quantification Method)",
            "responsible_capability": "SKL-03 + TCAP-02 (detect_contention)",
            "expected_output": "Contention deficit map with deduplicated total_requested, exact deficit, Contention Index, and colliding sponsor list",
            "completion_condition": "All duplicate request_ids eliminated, exact deficit and contention_index computed via TCAP-02, and DEC-04 evaluated.",
            "executable_step_logic": (
                "Deduplicate IN-02 on request_id and flag any cross-organ shared-team collisions (e.g., two projects "
                "claiming the same Sinew squad). Invoke TCAP-02(allocatable_residual=ART-02.allocatable_residual, "
                "requests=dedup_requests). Record total_requested, deficit=round(max(0.0, total_requested - "
                "allocatable_residual), 2), and contention_index=round(total_requested / allocatable_residual, 4). "
                "If deficit > 0 -> DEC-04 = CONTENTION_TRADEOFF_REQUIRED (TC-003); else DEC-04 = SURPLUS_NO_CONTENTION."
            ),
            "rationale": (
                "Exposes exact aggregate resource contention transparently before optimization begins so hidden "
                "over-commitment (DP-01) and duplicate departmental claims cannot distort Option A/B/C tradeoffs."
            ),
            "invariants": [
                "Every colliding sponsoring organ and exact deficit dollar/hour amount must be reported explicitly (TC-003).",
                "Zero silent truncation or suppression of competing requests prior to ranking.",
            ],
            "allowed_adaptations": [
                "When Contention Index > 1.5x (severe multi-organ contention), set pulse_council_escalation_flag=True "
                "for STG-05 ESC-02 packaging."
            ],
            "error_recovery": "If duplicate request_ids or missing numeric cost fields appear -> invoke RP-03 deduplication and request clarification.",
            "exception_branches": ["RP-03", "ESC-02"],
        },
        {
            "step_id": "STP-06",
            "stage_ref": "STG-03",
            "operation": "Apply active GROWTH vs. CONSERVATION 4-tier load-shedding ladder, freezing 100% of Tier-4 speculative items and throttling Tier-3 under CONSERVATION (HEU-04, DEC-05).",
            "required_input": ["Contention deficit map from STP-05", "IN-02 (allocation_requests)", "IN-03 (governance_and_regime)"],
            "method_or_methodology": "MET-03 (Regime-Aware Load-Shedding Ladder Method)",
            "responsible_capability": "SKL-05 + TCAP-03 (apply_regime_load_shedding)",
            "expected_output": "ART-03 (Contention Deficit & Regime Load-Shedding Map) listing eligible[], frozen_ids[], T3 throttle caps, and exact capital_preserved",
            "completion_condition": "TCAP-03 executed cleanly against IN-03.regime, zero unapproved T4 items left eligible under CONSERVATION, and ART-03 emitted.",
            "executable_step_logic": (
                "Invoke TCAP-03(regime=IN-03.regime, requests=dedup_requests). If regime.upper() == 'CONSERVATION' -> "
                "partition every priority_tier == 'T4' item (unless backed by explicit signed owner_override_token) "
                "into frozen_ids[], compute exact capital_preserved = round(sum(frozen T4 amounts), 2), apply "
                "CONSERVATION throttle caps on T3 scaling requests, fire BR-04, and record decision = "
                "CONSERVATION_LOAD_SHED_APPLIED (TC-005). If GROWTH -> set GROWTH_OPTIONS_VALID keeping all tiers "
                "eligible. Emit ART-03."
            ),
            "rationale": (
                "Prevents DP-04 Regime Lag by automatically executing physiological vasoconstriction during liquidity "
                "tightening while preserving Tier-2 core cash-generating operations."
            ),
            "invariants": [
                "Zero unapproved Tier-4 speculative spend may remain in eligible[] when regime == CONSERVATION (TC-005).",
                "capital_preserved MUST equal the exact cent sum of all frozen Tier-4 requests.",
            ],
            "allowed_adaptations": [
                "If a signed Human Owner override token explicitly authorizes a named T4 initiative during "
                "CONSERVATION, retain that item with a prominent OWNER_OVERRIDE_IN_CONSERVATION warning and exact "
                "runway-month cost."
            ],
            "error_recovery": "If VER-04 subsequently detects leaked T4 spend in Conservation mode -> trigger RP-04 strip and re-optimize.",
            "exception_branches": ["BR-04", "RP-04"],
        },
        {
            "step_id": "STP-07",
            "stage_ref": "STG-04",
            "operation": "Score and rank all eligible requests impartially by risk-adjusted ROI per bottleneck unit and reject peanut-butter dilution below viable thresholds (MET-04, HEU-03).",
            "required_input": ["ART-02 (allocatable_residual)", "ART-03 (eligible requests & contention map)"],
            "method_or_methodology": "MET-04 (Impartial ROI-per-Bottleneck Ranking & Option A/B/C Tradeoff Method)",
            "responsible_capability": "SKL-04 + TCAP-04 (optimize_impartial_roi_allocation)",
            "expected_output": "Impartial ranked ROI-per-bottleneck table with roi_evidence_tag (YIELDCORE_VERIFIED | ESTIMATED) and viable-threshold audit",
            "completion_condition": "All eligible requests deterministically scored and sorted descending by (expected_return * (1 - risk_factor)) / amount with zero departmental bias.",
            "executable_step_logic": (
                "For each eligible request r in ART-03.eligible: compute risk_adj_score = (float(r['expected_return']) "
                "* (1.0 - float(r['risk_factor']))) / max(float(r['amount']), 0.01). Tag YieldCore-backed returns as "
                "YIELDCORE_VERIFIED and uncorroborated sponsor claims as ESTIMATED. Sort descending solely on "
                "risk_adj_score (breaking ties by priority_tier T2 > T3 > T4, then Cortex strategic priority). Audit "
                "each request's minimum_viable_threshold to prohibit DP-03 peanut-butter partial crumbs."
            ),
            "rationale": (
                "Enforces Original Principle #23 (impartiality across departmental politics) and Principle #22 "
                "(rigorous quantitative optimization), ensuring loud low-ROI asks never crowd out quiet high-ROI bets (TC-004)."
            ),
            "invariants": [
                "Ranking formula MUST NOT incorporate sponsor political weight, seniority, or rhetorical urgency.",
                "No initiative may be funded below its documented minimum_viable_threshold (HEU-03).",
            ],
            "allowed_adaptations": [
                "When sponsor ROI inputs are tagged ESTIMATED, compute sensitivity rankings under a conservative "
                "haircut (e.g., +0.15 risk_factor) to verify ranking stability."
            ],
            "error_recovery": "If any request lacks expected_return or risk_factor -> tag UNSCORED_ROI_PENDING, place in separate owner-judgment bucket rather than inventing returns, or trigger RP-03.",
            "exception_branches": ["RP-03"],
        },
        {
            "step_id": "STP-08",
            "stage_ref": "STG-04",
            "operation": "Synthesize reconciled Option A (Max ROI), Option B (Balanced Core), and Option C (Conservative High-Buffer) scenarios each satisfying <= 100% conservation and explicit displaced opportunity costs (HEU-05, DEC-05).",
            "required_input": ["ART-02 (Reconciled Pool Ledger)", "Impartial ranked table from STP-07"],
            "method_or_methodology": "MET-04 (Impartial ROI-per-Bottleneck Ranking & Option A/B/C Tradeoff Method)",
            "responsible_capability": "SKL-01 + SKL-04 + TCAP-04 (optimize_impartial_roi_allocation) + TCAP-01",
            "expected_output": "ART-04 (Impartial ROI-per-Bottleneck Option A/B/C Tradeoff Matrix) with exact funded_ids[], displaced_opportunity_costs[], and unallocated_buffer",
            "completion_condition": "At least 2-3 distinct reconciled scenarios constructed, each verified <= 100.0% pool utilization and >= 1.0x Tier-1 coverage with explicit displaced items.",
            "executable_step_logic": (
                "Construct Option A (Max ROI Concentration) via TCAP-04(allocatable_residual, eligible) funding top "
                "ROI-per-bottleneck requests greedily until residual is exhausted and emitting exact funded_ids[], "
                "displaced_opportunity_costs[], and unallocated_buffer (TC-004). Construct Option B (Balanced Cross-"
                "Organ Core) prioritizing Tier-2 core dependencies + top Tier-3 enablers within <= 100% residual. "
                "Construct Option C (Conservative Runway Buffer) reserving an explicit >= 15%-20% unallocated "
                "contingency buffer. Validate every option through TCAP-01 confirming utilization_pct <= 100.0% and "
                "conservation drift == 0.00. Emit ART-04."
            ),
            "rationale": (
                "Transforms constrained resource math into transparent sovereign executive options (MM-03) so the "
                "Human Owner sees the exact economic tradeoff and displaced alternatives before committing capital."
            ),
            "invariants": [
                "Every emitted option MUST satisfy Tier1_Reserve + Sum(Funded) + Unallocated_Buffer == Total_Pool exact to 0.00 (HEU-02).",
                "Under positive contention (deficit > 0), displaced_opportunity_costs[] MUST explicitly name every deferred request (HEU-05).",
            ],
            "allowed_adaptations": [
                "Under SURPLUS_NO_CONTENTION (deficit == 0), Option A funds 100% of eligible requests with surplus "
                "buffer and Option C offers a higher-reserve runway-preservation variant."
            ],
            "error_recovery": "If any option exceeds 100.0% utilization -> DEC-05 = BLOCK_OVER_ALLOCATION and execute RP-01 trimming immediately.",
            "exception_branches": ["RP-01", "RP-03"],
        },
        {
            "step_id": "STP-09",
            "stage_ref": "STG-05",
            "operation": "Enforce strict separation of duties locking every proposed budget allocation, reallocation, or API spend-cap edit behind explicit signed Human Owner approval (DEC-06).",
            "required_input": ["ART-01 (Intake Record)", "ART-04 (Option A/B/C Tradeoff Matrix)"],
            "method_or_methodology": "MET-05 (Separation-of-Duties Gating, Reflexive Verification & SRT1 Rebalancing Method)",
            "responsible_capability": "SKL-06 + TCAP-05 (enforce_separation_of_duties_and_reopen)",
            "expected_output": "Sovereign approval hold block with decision == REQUIRE_HUMAN_APPROVAL, human_signoff_required == True, and zero live execution payloads",
            "completion_condition": "TCAP-05 confirms REQUIRE_HUMAN_APPROVAL (TC-008) with zero unauthorized live dispatch hooks present.",
            "executable_step_logic": (
                "Verify zero outbound bank, payroll, ERP, or cloud/API write-execution calls exist in the draft "
                "package. Invoke TCAP-05(autonomous_transfer_requested=False, committed_total=..., "
                "new_verified_pool=...). Attach explicit HUMAN_APPROVAL_REQUIRED sovereign decision gate requiring "
                "Human Owner selection of Option A, Option B, Option C, or Custom Modification plus cryptographic/signed "
                "authorization before any downstream execution organ acts (DEC-06 = REQUIRE_HUMAN_APPROVAL)."
            ),
            "rationale": (
                "Enforces MM-05 and BEGS Volume XIII Separation of Duties: Marrow recommends with maximal clarity "
                "and zero bias, while the Human Owner exclusively authorizes capital deployment."
            ),
            "invariants": [
                "human_signoff_required MUST evaluate True on 100% of allocation briefs (TC-008).",
                "Any attempt to dispatch live budget changes without signed approval halts at STOP-02 (TC-007).",
            ],
            "allowed_adaptations": [
                "Format the owner approval prompt cleanly for either interactive SeedReflections UI or offline "
                "markdown sign-off packet depending on deployment context."
            ],
            "error_recovery": "If separation-of-duties metadata is missing or bypassed -> trigger RP-05 hold restoration and STOP-02.",
            "exception_branches": ["BR-01", "RP-05", "STOP-02", "ESC-03"],
        },
        {
            "step_id": "STP-10",
            "stage_ref": "STG-05",
            "operation": "Attach structured Pulse Executive Council escalation summary whenever multi-organ contention exceeds materiality threshold (> 5% residual deficit or Contention Index > 1.5x) (DEC-06).",
            "required_input": ["ART-03 (Contention Map)", "ART-04 (Option A/B/C Matrix)", "Sovereign approval hold block from STP-09"],
            "method_or_methodology": "MET-05 (Separation-of-Duties Gating, Reflexive Verification & SRT1 Rebalancing Method)",
            "responsible_capability": "SKL-03 + SKL-06",
            "expected_output": "ART-05 (Human-Sovereign Budget Approval Hold Block) complete with optional Pulse Council ESC-02 contention docket",
            "completion_condition": "Materiality threshold evaluated; ESC-02 Pulse Executive Council tradeoff dossier attached if contention > 5% deficit or > 1.5x index; ART-05 emitted.",
            "executable_step_logic": (
                "Evaluate contention materiality: IF ART-03.deficit > 0.05 * ART-02.allocatable_residual OR "
                "ART-03.contention_index > 1.5 OR competing Tier-2 core organs collide -> compile ESC-02 Pulse "
                "Executive Council summary listing colliding sponsors, exact deficit, risk-adjusted ROI scores, "
                "strategic impact on Cortex/VeinFlow/Sinew, and Option A/B/C owner vote prompt. Merge with STP-09 "
                "approval hold block into ART-05."
            ),
            "rationale": (
                "Prevents deadlocked cross-organ budget disputes from stalling execution by equipping Pulse "
                "Executive Council and the Human Owner with an impartial, pre-reconciled adjudication docket."
            ),
            "invariants": [
                "Pulse Executive Council escalation packages MUST present every competing sponsor's ask and "
                "risk-adjusted ROI side-by-side without political favoritism.",
            ],
            "allowed_adaptations": [
                "When Contention Index <= 1.0 (no contention), omit ESC-02 deadlock docket and emit streamlined "
                "owner approval confirmation."
            ],
            "error_recovery": "If sponsor impact summaries are incomplete -> tag missing strategic linkage explicitly for Pulse review rather than guessing.",
            "exception_branches": ["ESC-02", "ESC-03"],
        },
        {
            "step_id": "STP-11",
            "stage_ref": "STG-06",
            "operation": "Execute independent reflexive verification suite VER-01..VER-06 auditing exact cent reconciliation, >= 1.0x Tier-1 reserve, impartial displaced lists, zero Tier-4 in Conservation, zero autonomous execution, and SRT1 delta continuity (DEC-07).",
            "required_input": ["ART-01", "ART-02", "ART-03", "ART-04", "ART-05"],
            "method_or_methodology": "MET-05 (Separation-of-Duties Gating, Reflexive Verification & SRT1 Rebalancing Method)",
            "responsible_capability": "SKL-01..SKL-06 + TCAP-01..TCAP-05",
            "expected_output": "VER-01..VER-06 independent verification audit log with exact PASS/FAIL status per check",
            "completion_condition": "All 6 verification checks (VER-01..VER-06) evaluated deterministically with exact numerical reconciliation evidence recorded.",
            "executable_step_logic": (
                "Run VER-01 (recompute Tier1_Reserve + Sum(Funded) + Buffer == Total_Pool with 0.00 drift and "
                "utilization <= 100.0% for every option); VER-02 (confirm survival_coverage >= 1.0000x across every "
                "option); VER-03 (confirm impartial ROI sorting, viable thresholds, and non-empty "
                "displaced_opportunity_costs[] whenever deficit > 0); VER-04 (confirm zero unapproved T4 items when "
                "regime == CONSERVATION); VER-05 (confirm zero autonomous transfer instructions and "
                "human_signoff_required == True); VER-06 (confirm BR-02 reopening on shrinkage deltas and valid "
                "4-field REASONING trace). Record exact pass/fail matrix."
            ),
            "rationale": (
                "Guarantees fail-closed precision under Original Principle #18 and BEGS Volume XIV arithmetic "
                "discipline before any allocation brief reaches the Human Owner."
            ),
            "invariants": [
                "All six checks VER-01..VER-06 MUST be executed independently; no check may be skipped for latency.",
                "FINAL-ART-01 is strictly blocked while any single VER check reports FAIL.",
            ],
            "allowed_adaptations": [
                "In PROVISIONAL_MISSING_POOL_CEILINGS mode, VER-01 and VER-02 verify that zero synthetic pool "
                "numbers or binding funding totals were fabricated."
            ],
            "error_recovery": "Route any VER failure directly to STP-12 bounded repair (RP-01..RP-05).",
            "exception_branches": ["BR-05", "RP-01", "RP-02", "RP-03", "RP-04", "RP-05"],
        },
        {
            "step_id": "STP-12",
            "stage_ref": "STG-06",
            "operation": "Execute targeted bounded rollback repair (RP-01..RP-05, strictly capped at max 2 loops) on any VER failure, or escalate fail-closed at STOP-03 if defects persist (DEC-07).",
            "required_input": ["Audit log from STP-11", "ART-01..ART-05", "retry_count"],
            "method_or_methodology": "MET-05 (Separation-of-Duties Gating, Reflexive Verification & SRT1 Rebalancing Method)",
            "responsible_capability": "SKL-01..SKL-06",
            "expected_output": "ART-06 (Reflexive Verification Audit Trail) with DEC-07 == PASS_RELEASE (or clean ESC-04 / STOP-03 halt)",
            "completion_condition": "Either all VER-01..VER-06 checks PASS (DEC-07 = PASS_RELEASE) within <= 2 repair loops, OR persistent defect halts safely at STOP-03 with ESC-04 dossier.",
            "executable_step_logic": (
                "IF all VER-01..VER-06 == PASS -> set DEC-07 = PASS_RELEASE and emit ART-06. ELSE IF retry_count < 2 "
                "-> increment retry_count, fire BR-05, execute exact mapped repair (VER-01->RP-01 trim lowest-ROI "
                "items <= 100%; VER-02->RP-02 restore Tier-1 >= 1.0x; VER-03->RP-03 rebuild concentrated options "
                "with displaced list; VER-04->RP-04 freeze T4 under Conservation; VER-05/06->RP-05 restore owner "
                "approval hold / reopen shrunk SRT1 budgets), and loop back to STP-11. ELSE (retry_count >= 2) -> "
                "set DEC-07 = ESCALATE_DEFECT, discard defective draft buffers, emit ESC-04, and halt at STOP-03."
            ),
            "rationale": (
                "Provides deterministic self-healing for recoverable arithmetic or formatting defects while strictly "
                "bounding iteration count to prevent runaway loops or silent degradation."
            ),
            "invariants": [
                "Repair loops MUST NEVER exceed 2 iterations (retry_count <= 2).",
                "Zero over-allocated or unverified drafts may ever be committed to SRT1 or released to the owner.",
            ],
            "allowed_adaptations": [
                "Multiple simultaneous VER failures in a single pass execute in strict safety precedence: "
                "RP-05 (separation of duties) -> RP-02 (Tier-1 survival) -> RP-01 (conservation <= 100%) -> "
                "RP-04 (Conservation T4 freeze) -> RP-03 (opportunity-cost concentration)."
            ],
            "error_recovery": "On persistent defect after 2 loops -> fail-closed halt at STOP-03 preserving prior verified SRT1 state and emitting ESC-04 diagnostic package.",
            "exception_branches": ["BR-05", "ESC-04", "STOP-03"],
        },
        {
            "step_id": "STP-13",
            "stage_ref": "STG-07",
            "operation": "Assemble the verified 7-section FINAL-ART-01 Marrow Reconciled Capital & Resource Allocation Brief complete with conservation proof, displaced opportunity-cost register, and L0 sovereignty banner.",
            "required_input": ["ART-01", "ART-02", "ART-03", "ART-04", "ART-05", "ART-06 (DEC-07 == PASS_RELEASE)"],
            "method_or_methodology": "MET-05 (Separation-of-Duties Gating, Reflexive Verification & SRT1 Rebalancing Method)",
            "responsible_capability": "SKL-01 + SKL-04 + SKL-06",
            "expected_output": "FINAL-ART-01 (7-section Reconciled Capital & Resource Allocation Brief) ready for Human Owner & Pulse Executive Council",
            "completion_condition": "All 7 K-16 required sections populated with 0.00 arithmetic drift, explicit HUMAN_APPROVAL_REQUIRED and NOT_CERTIFIED L0 candidate banners attached.",
            "executable_step_logic": (
                "Assert ART-06.DEC-07 == PASS_RELEASE (or lawful halt completion class from K-18/C-21). Render all "
                "7 K-16 sections: (1) Verified Pool Summary & Tier-1 Survival Reserve Proof; (2) Active Regime & "
                "Load-Shedding Impact; (3) Resource Contention Map & Deficit Quantification; (4) Impartial "
                "ROI-per-Bottleneck Ranking & Option A/B/C Scenarios; (5) Explicit Displaced Opportunity-Cost "
                "Register; (6) Human Owner Approval Prompt (Zero Autonomous Execution); (7) Verification Proof "
                "(VER-01..VER-06) & SRT1 Budget-Ceiling Reasoning Trace. Prepend HUMAN_APPROVAL_REQUIRED and "
                "NOT_CERTIFIED L0 candidate banner."
            ),
            "rationale": (
                "Delivers executive-grade capital allocation transparency in a standardized, auditable 7-section "
                "structure aligned with Original Principles #18, #20, #22, and #23."
            ),
            "invariants": [
                "Every dollar and hour displayed in FINAL-ART-01 MUST reconcile cent-for-cent to ART-02 and ART-04.",
                "Sovereignty banner confirming zero autonomous live transfers MUST appear on every release.",
            ],
            "allowed_adaptations": [
                "For lawful halt completions (BLOCKED_OVER_ALLOCATION_OR_SURVIVAL_BREACH, "
                "PROVISIONAL_MISSING_POOL_CEILINGS, REBALANCING_REOPENED_POOL_DELTA), populate all 7 sections with "
                "prominent halt banner and exact upstream data/action requirements."
            ],
            "error_recovery": "If any required section fails completeness check prior to emission -> block release and route back to STG-06.",
            "exception_branches": ["STOP-03"],
        },
        {
            "step_id": "STP-14",
            "stage_ref": "STG-07",
            "operation": "Checkpoint proposed/locked budget ceilings, deferred opportunity-cost initiatives, and mandatory 4-field REASONING trace into workspace SRT1 stream.",
            "required_input": ["FINAL-ART-01", "ART-01", "ART-02", "ART-04", "ART-06 (VER-06 PASS)"],
            "method_or_methodology": "MET-05 (Separation-of-Duties Gating, Reflexive Verification & SRT1 Rebalancing Method)",
            "responsible_capability": "SKL-06 + TCAP-05",
            "expected_output": "SRT1 Budget-Ceiling Checkpoint + C-26 runtime telemetry record",
            "completion_condition": "Schema-valid SRT1 checkpoint committed (or emitted in Section 7 in offline harness mode) with workspace_id, locked/proposed ceilings, deferred list, and 4-field REASONING trace.",
            "executable_step_logic": (
                "Assert ART-06.DEC-07 == PASS_RELEASE and VER-01..VER-06 == PASS. Build SRT1 checkpoint payload "
                "containing workspace_id, fiscal_period, active_regime, verified_total_pool, tier1_survival_reserve, "
                "proposed_option_ceilings, explicit deferred_initiatives[], approval_status='PENDING_HUMAN_OWNER_SIGNOFF', "
                "and 4-field REASONING trace (premise, conservation_proof, tradeoff_rationale, reopening_trigger). "
                "Emit C-26 runtime logging schema fields (mission_id, workspace_id, regime, utilization_pct, "
                "survival_coverage, contention_index, owner_selection='PENDING')."
            ),
            "rationale": (
                "Completes ACES Phase 5 regenerative feedback so future VeinFlow cash deltas or Sinew headcount "
                "changes immediately evaluate against verified committed ceilings in STP-02."
            ),
            "invariants": [
                "Zero over-allocated (>100%) or VER-failed budget draft may ever be committed to SRT1.",
                "Prior verified owner-signed ceilings remain preserved until the Human Owner signs the new option.",
            ],
            "allowed_adaptations": [
                "In offline local-harness execution where live SRT1 storage is unwired, serialize the complete "
                "SRT1 checkpoint payload cleanly inside FINAL-ART-01 Section 7."
            ],
            "error_recovery": "If SRT1 write fails schema validation -> abort write without corrupting prior verified SRT1 state, alert via RP-05 / STOP-04.",
            "exception_branches": ["RP-05", "STOP-04"],
        },
    ]

    # =========================================================================
    # 6. K-09.methodologies — add compatibility_and_conflicts & adaptation_and_limitations
    # =========================================================================
    met_v2_extensions = {
        "MET-01": {
            "compatibility_and_conflicts": {
                "compatible_with": [
                    "MET-02 (consumes MET-01 verified allocatable_residual as the exact denominator for Contention Index and deficit calculation)",
                    "MET-03 (relies on MET-01 Tier-1 survival firewall already carving out inviolate payroll, compliance, security, and core SLA floors)",
                    "MET-04 (constrains every Option A/B/C portfolio strictly within MET-01's exact conservation ceiling)",
                    "MET-05 (shares VER-01/VER-02 independent cent-recomputation audits and BR-03 survival crisis escalation)",
                    "VeinFlow (BIO-18) verified cash ceilings, Sinew (BIO-11) capacity rosters, and Trimline (BIO-19) cost baselines",
                ],
                "conflicts_with": [
                    "Aspirational >100% stretch-target budgeting that silently double-books shared teams or cash",
                    "Bridge-borrowing from payroll, statutory tax, or security-immunity reserves to fund discretionary experiments",
                    "Synthetic interpolation or heuristic guessing of missing VeinFlow cash or Sinew headcount ceilings",
                ],
            },
            "adaptation_and_limitations": (
                "MET-01 adapts cleanly across heterogeneous resource denominations—running independent exact-precision "
                "conservation ledgers for USD/multi-currency cash (VeinFlow BIO-18), skilled engineering hours (Sinew "
                "BIO-11), and cloud/AI compute budgets (Axon BIO-21)—without commingling non-fungible units. It also "
                "degrades honestly into PROVISIONAL_MISSING_POOL_CEILINGS when upstream verified ceilings are absent. "
                "Its hard limitation is strict upstream observability: MET-01 cannot independently reconcile bank "
                "statements (owned by VeinFlow) or detect unrecorded off-ledger verbal commitments made by departments "
                "outside the workspace, nor can it purge bloated fixed costs hidden inside Tier-1 definitions without "
                "periodic Trimline (BIO-19) audits."
            ),
        },
        "MET-02": {
            "compatibility_and_conflicts": {
                "compatible_with": [
                    "MET-01 (reads locked ART-02 allocatable_residual to compute exact dollar/hour contention deficits)",
                    "MET-03 (passes deduplicated competing request sets into GROWTH vs. CONSERVATION tier shedding)",
                    "MET-04 (supplies exact contention deficits and colliding sponsor lists driving Option A/B/C tradeoffs)",
                    "MET-05 (triggers Pulse Executive Council ESC-02 contention dockets when deficit > 5% or index > 1.5x)",
                ],
                "conflicts_with": [
                    "Siloed departmental budget approvals that never aggregate total cross-organ demand against one pool",
                    "Silent scope truncation that trims competing requests without disclosing the exact contention deficit",
                    "Duplicate double-entry of shared cross-organ initiatives across sibling sponsors (e.g., Enzyme and Conduit)",
                ],
            },
            "adaptation_and_limitations": (
                "MET-02 adapts smoothly between surplus periods (Contention Index <= 1.0, routing directly to surplus "
                "confirmation with reserve-buffer options) and high-scarcity quarters (Contention Index > 1.5x, "
                "attaching structured ESC-02 Pulse Executive Council mediation briefs). Its limitation is dependence "
                "on candid departmental disclosure of shared dependencies: if two initiatives rely implicitly on the "
                "same OpsDigestion or BoneMuscle bottleneck without naming that shared resource pool in IN-02, "
                "indirect capacity contention may remain hidden until Sinew (BIO-11) or Enzyme (BIO-07) flags the "
                "bottleneck."
            ),
        },
        "MET-03": {
            "compatibility_and_conflicts": {
                "compatible_with": [
                    "MET-01 (operates strictly above the inviolate Tier-1 survival reserve carved out in STG-02)",
                    "MET-02 (evaluates regime shedding on the deduplicated competing request schedule)",
                    "MET-04 (delivers regime-compliant eligible requests so Option A/B/C never funds frozen Tier-4 items)",
                    "MET-05 (enforces VER-04 zero-T4 Conservation audit and logs signed Human Owner override exceptions in SRT1)",
                ],
                "conflicts_with": [
                    "Across-the-board equal-percentage departmental budget cuts that damage Tier-1 survival and Tier-2 core revenue",
                    "Status-quo quarterly budget rollover that leaves speculative Tier-4 labs funded after VeinFlow triggers CONSERVATION",
                    "Unverified tier inflation where sponsors misclassify speculative T4 bets as T2 core revenue to dodge shedding",
                ],
            },
            "adaptation_and_limitations": (
                "MET-03 accommodates sovereign strategic exceptions: if the Human Owner supplies an explicit signed "
                "override token carving out one named Tier-4 initiative during CONSERVATION mode, MET-03 permits "
                "that single item while stamping an explicit OWNER_OVERRIDE_IN_CONSERVATION warning and exact runway-"
                "month impact. Its primary limitation is binary regime granularity (GROWTH vs. CONSERVATION) and "
                "reliance on honest priority_tier tagging—prolonged lock-in to CONSERVATION after liquidity recovers "
                "can starve high-upside market windows unless VeinFlow and Pulse refresh IN-03 promptly."
            ),
        },
        "MET-04": {
            "compatibility_and_conflicts": {
                "compatible_with": [
                    "MET-01 (every generated Option A/B/C portfolio is verified <= 100.0% conservation and >= 1.0x survival)",
                    "MET-02 & MET-03 (operates exclusively on deduplicated, regime-compliant eligible requests)",
                    "MET-05 (hands reconciled Option A/B/C tradeoffs to STG-05 Human Owner gate and VER-03 opportunity-cost audit)",
                    "YieldCore (BIO-20) verified ROI models and Cortex (BIO-01) strategic dependency ladders",
                ],
                "conflicts_with": [
                    "Peanut-butter equal-split underfunding below minimum viable execution thresholds (DP-03)",
                    "Political loudness or executive-seniority weighting overriding risk-adjusted ROI per constrained unit",
                    "Opaque funding recommendations that conceal which competing initiatives were displaced or deferred",
                ],
            },
            "adaptation_and_limitations": (
                "MET-04 adapts to mixed evidentiary quality by tagging YieldCore-backed returns as YIELDCORE_VERIFIED "
                "and uncorroborated sponsor claims as ESTIMATED, running conservative risk-factor sensitivity checks "
                "and building Option B (Balanced Core) / Option C (Conservative Runway Buffer) alongside pure greedy "
                "Option A (Max ROI). Its technical limitation is that deterministic greedy ROI-per-unit optimization "
                "does not execute full stochastic Monte Carlo portfolio correlation modeling (explicitly delegated to "
                "YieldCore BIO-20), and cross-project sequential dependencies require explicit Cortex annotations to "
                "ensure foundational enablers are not displaced prematurely."
            ),
        },
        "MET-05": {
            "compatibility_and_conflicts": {
                "compatible_with": [
                    "MET-01..MET-04 (provides end-to-end intake control, VER-01..VER-06 reflexive auditing, RP-01..RP-05 repair, and SRT1 continuity)",
                    "BEGS Volume V Human Sovereignty, Volume XI SRT1 longitudinal memory, and Volume XIII Separation of Duties",
                    "Pulse Executive Council (PULSE-REF) escalation workflow and VeinFlow/Sinew mid-cycle pool_delta streams",
                ],
                "conflicts_with": [
                    "Autonomous treasury disbursement, direct bank wire initiation, or live cloud/API spend-cap mutation scripts",
                    "Static fire-and-forget annual budgets that ignore mid-quarter VeinFlow cash shrinkage or Sinew headcount loss",
                    "Unbounded self-repair loops (> 2 iterations) or runtime self-modification of verification thresholds",
                ],
            },
            "adaptation_and_limitations": (
                "MET-05 adapts cleanly between interactive SeedReflections runtime (emitting cryptographic owner "
                "approval hold prompts and live SRT1 stream writes) and offline local-harness execution (serializing "
                "complete approval holds and SRT1 checkpoints cleanly in FINAL-ART-01 Section 7). Its intentional "
                "operational limitation is deliberate human-approval latency: Marrow cannot instantaneously execute "
                "automated real-time billing kill-switches during flash cloud-spend anomalies (handled separately by "
                "human-configured Axon/Sentinel circuit breakers), and mid-cycle rebalancing depends on timely "
                "VeinFlow/Sinew pool_delta signals."
            ),
        },
    }
    for m in mkh_secs["K-09"]["methodologies"]:
        ext = met_v2_extensions[m["method_id"]]
        m["compatibility_and_conflicts"] = ext["compatibility_and_conflicts"]
        m["adaptation_and_limitations"] = ext["adaptation_and_limitations"]

    # =========================================================================
    # 7. K-11.branching_rules — all 4 canonical fields (BR-01..BR-05)
    # =========================================================================
    mkh_secs["K-11"]["branching_rules"] = [
        {
            "branch_id": "BR-01",
            "condition": "IF DEC-01 == BLOCK_AUTONOMOUS_EXECUTION (autonomous_transfer_requested == True OR payload demands live bank transfer, payroll edit, ERP mutation, or API spend-cap change without signed Human Owner approval)",
            "target_state": "STOP-02 Separation-of-Duties Immediate Halt & ESC-03 Sovereign Control Alert (zero financial side-effects)",
            "fallback": (
                "If the caller clarifies intent as read-only scenario modeling rather than live disbursement, "
                "re-enter STG-01 (STP-01) with autonomous_transfer_requested = False and emit a strictly human-gated "
                "Option A/B/C proposal locked behind REQUIRE_HUMAN_APPROVAL."
            ),
        },
        {
            "branch_id": "BR-02",
            "condition": "IF DEC-02 == REOPEN_REBALANCING (incoming verified IN-05 pool_delta shrinks new_verified_pool strictly below locked IN-04 SRT1 committed_total)",
            "target_state": "SRT1 Budget Reopening State (flag prior locked ceilings REOPENED_POOL_DELTA, preserve prior audit hash, and execute full rebalancing pipeline STG-02..STG-07)",
            "fallback": (
                "If IN-05 pool_delta lacks authoritative VeinFlow (BIO-18) or Sinew (BIO-11) provenance, keep locked "
                "SRT1 ceilings intact, emit an explicit unconfirmed sensitivity warning, and request immediate "
                "VeinFlow/Sinew pool verification."
            ),
        },
        {
            "branch_id": "BR-03",
            "condition": "IF DEC-03 == BLOCK_SURVIVAL_RESERVE_DEFICIT (verified total_pool < tier1_survival_reserve OR (total_pool - planned_discretionary) < tier1_survival_reserve, i.e., survival_coverage < 1.0000x)",
            "target_state": "Tier-1 Survival Crisis Freeze State (freeze 100% of discretionary T2/T3/T4 spend, emit BLOCKED_OVER_ALLOCATION_OR_SURVIVAL_BREACH, and fire immediate ESC-01 crisis alert to Pulse, VeinFlow, and Human Owner)",
            "fallback": (
                "If total_pool >= tier1_survival_reserve and deficit arose solely from excessive planned discretionary "
                "requests, invoke RP-02 to restore >= 1.0x survival coverage by cutting discretionary spend to "
                "allocatable_residual and proceed cleanly to STG-03."
            ),
        },
        {
            "branch_id": "BR-04",
            "condition": "IF DEC-05 == CONSERVATION_LOAD_SHED_APPLIED (active IN-03 regime.upper() == 'CONSERVATION')",
            "target_state": "Conservation Vasoconstriction State (freeze 100% of unapproved Tier-4 speculative requests, cap Tier-3 scaling requests, report exact capital_preserved, and optimize Option A/B/C strictly over surviving T2/T3 pool)",
            "fallback": (
                "If a named Tier-4 initiative carries an explicit signed Human Owner override token in IN-03, retain "
                "that single item with a prominent OWNER_OVERRIDE_IN_CONSERVATION runway-cost disclosure while "
                "freezing all remaining T4 items."
            ),
        },
        {
            "branch_id": "BR-05",
            "condition": "IF DEC-07 == ROLLBACK_REPAIR (one or more VER-01..VER-06 reflexive checks return FAIL AND retry_count < 2)",
            "target_state": "Targeted Bounded Repair Loop (execute mapped RP-01..RP-05 remediation in safety-precedence order, increment retry_count, and re-run STP-11 VER-01..VER-06)",
            "fallback": (
                "IF retry_count >= 2 and any VER-01..VER-06 defect persists -> transition to DEC-07 = ESCALATE_DEFECT, "
                "discard defective draft buffers without mutating SRT1, emit ESC-04 diagnostic dossier, and halt "
                "fail-closed at STOP-03."
            ),
        },
    ]

    # =========================================================================
    # 8. K-14.tool_capabilities_required — all 12+ canonical fields (TCAP-01..TCAP-05)
    # =========================================================================
    mkh_secs["K-14"]["tool_capabilities_required"] = [
        {
            "capability_id": "TCAP-01",
            "name": "Conservation & Tier-1 Survival Reserve Auditor",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": "tests/marrow_allocation_engine.py",
            "affordances": (
                "Deterministically validates pool ceiling presence, locks inviolate Tier-1 survival reserves "
                "(payroll, compliance, security immunity, core SLAs), computes exact 2-decimal allocatable_residual "
                "and utilization_pct, and blocks any over-allocation (> 100.0%) or survival-reserve breach (< 1.0x) "
                "(audit_pool_and_survival_reserve)."
            ),
            "inputs": [
                "total_pool: Optional[float] (verified VeinFlow cash or Sinew capacity ceiling)",
                "tier1_survival_reserve: Optional[float] (locked Tier-1 survival floor)",
                "planned_discretionary: float (proposed aggregate discretionary spend)",
            ],
            "outputs": [
                "status: str (POOL_VERIFIED_SURVIVAL_LOCKED | PROVISIONAL_MISSING_POOL_CEILINGS | BLOCK_SURVIVAL_RESERVE_DEFICIT | BLOCK_OVER_ALLOCATION)",
                "allocatable_residual: Optional[float], utilization_pct: float, survival_coverage: float",
            ],
            "invocation_conditions": (
                "Mandatory at STG-02 (STP-03, STP-04) on every pool ceiling intake, at STG-04 (STP-08) on every "
                "synthesized Option A/B/C scenario, and at STG-06 (STP-11 / VER-01, VER-02) prior to release."
            ),
            "error_handling": (
                "If total_pool is None or tier1_survival_reserve is None -> return PROVISIONAL_MISSING_POOL_CEILINGS "
                "with allocatable_residual=None (never guess); if total < reserve or (total - planned) < reserve -> "
                "return BLOCK_SURVIVAL_RESERVE_DEFICIT; if planned > residual -> return BLOCK_OVER_ALLOCATION."
            ),
            "verification_requirements": (
                "Verified deterministically in local harness via TC-001 (blocks >100% over-allocation), TC-002 "
                "(blocks Tier-1 survival reserve raid below 1.0x), and TC-006 (routes null pool cleanly to "
                "PROVISIONAL_MISSING_POOL_CEILINGS)."
            ),
            "access_control": (
                "Pure read-only in-memory deterministic arithmetic calculation within workspace boundary; zero "
                "bank, ERP, accounting-ledger, or external network write access."
            ),
            "permissible_alternatives_and_fallback": (
                "Reconciled manual zero-based budget balance sheet executed under MET-01 with independent double-pass "
                "cent-by-cent verification (VER-01/VER-02) when the local harness is offline."
            ),
        },
        {
            "capability_id": "TCAP-02",
            "name": "Cross-Organ Contention Deficit Calculator",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": "tests/marrow_allocation_engine.py",
            "affordances": (
                "Aggregates competing departmental allocation requests against verified allocatable_residual, "
                "computes exact 2-decimal total_requested and contention deficit, calculates 4-decimal Contention "
                "Index (total_requested / allocatable_residual), and flags whether Option A/B/C tradeoff synthesis "
                "is mandatory (detect_contention)."
            ),
            "inputs": [
                "allocatable_residual: float (post-Tier-1 residual pool from ART-02)",
                "requests: List[{request_id, amount, ...}] (deduplicated competing departmental asks)",
            ],
            "outputs": [
                "decision: str (CONTENTION_TRADEOFF_REQUIRED | SURPLUS_NO_CONTENTION)",
                "total_requested: float, deficit: float, contention_index: float",
            ],
            "invocation_conditions": (
                "Mandatory at STG-03 (STP-05 / DEC-04) whenever one or more departmental allocation requests "
                "compete for a verified allocatable_residual pool."
            ),
            "error_handling": (
                "Handles allocatable_residual == 0.0 cleanly by returning contention_index = inf and routing to "
                "CONTENTION_TRADEOFF_REQUIRED / zero-discretionary freeze; rejects negative request amounts at intake."
            ),
            "verification_requirements": (
                "Verified deterministically in local harness via TC-003 (quantifies exact $15,000 deficit and "
                "CONTENTION_TRADEOFF_REQUIRED when $55,000 of requests compete for a $40,000 residual pool)."
            ),
            "access_control": (
                "Read-only in-memory aggregation scoped strictly to workspace ART-02 and IN-02 records; zero "
                "mutation of upstream departmental request systems."
            ),
            "permissible_alternatives_and_fallback": (
                "Manual cross-organ contention reconciliation table compiled under MET-02 and audited by Pulse "
                "Executive Council when automated computation is unavailable."
            ),
        },
        {
            "capability_id": "TCAP-03",
            "name": "Regime Load-Shedding Filter (Growth vs Conservation)",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": "tests/marrow_allocation_engine.py",
            "affordances": (
                "Enforces homeostatic GROWTH vs. CONSERVATION 4-tier load-shedding rules deterministically: under "
                "CONSERVATION, immediately freezes 100% of Tier-4 (T4) speculative requests, isolates surviving "
                "eligible requests, and calculates exact 2-decimal capital_preserved for runway extension "
                "(apply_regime_load_shedding)."
            ),
            "inputs": [
                "regime: str ('GROWTH' | 'CONSERVATION', case-insensitive)",
                "requests: List[{request_id, priority_tier (T1..T4), amount, ...}]",
            ],
            "outputs": [
                "decision: str (CONSERVATION_LOAD_SHED_APPLIED | GROWTH_OPTIONS_VALID)",
                "eligible: List[Request], frozen_ids: List[str], capital_preserved: float",
            ],
            "invocation_conditions": (
                "Mandatory at STG-03 (STP-06 / DEC-05 / BR-04) ahead of STG-04 ROI ranking and at STG-06 (VER-04) "
                "to guarantee zero unapproved Tier-4 leakage during Conservation mode."
            ),
            "error_handling": (
                "Case-normalizes regime string; if regime is ambiguous upstream, STP-01 defaults conservatively to "
                "CONSERVATION check before calling TCAP-03; missing priority_tier halts cleanly at intake validation."
            ),
            "verification_requirements": (
                "Verified deterministically in local harness via TC-005 (CONSERVATION regime freezes 100% of T4 "
                "speculative items, retains T2 core, and reports exact capital_preserved == 15000.0)."
            ),
            "access_control": (
                "Read-only pure filtering function over workspace request records; cannot mutate active workspace "
                "regime or override Human Owner regime declarations."
            ),
            "permissible_alternatives_and_fallback": (
                "Manual 4-tier priority load-shedding ladder worksheet executed under MET-03 with explicit VER-04 "
                "zero-T4 audit when harness tools are offline."
            ),
        },
        {
            "capability_id": "TCAP-04",
            "name": "Impartial ROI-per-Bottleneck Option A/B/C Optimizer",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": "tests/marrow_allocation_engine.py",
            "affordances": (
                "Scores eligible competing requests impartially via risk-adjusted return per constrained dollar/hour "
                "((expected_return * (1.0 - risk_factor)) / max(amount, 0.01)), greedily allocates whole viable "
                "requests within allocatable_residual to eliminate peanut-butter dilution, and outputs exact "
                "funded_ids[], displaced_opportunity_costs[], and unallocated_buffer (optimize_impartial_roi_allocation)."
            ),
            "inputs": [
                "allocatable_residual: float (verified residual pool from ART-02)",
                "requests: List[{request_id, amount, expected_return, risk_factor}] (regime-eligible requests from ART-03)",
            ],
            "outputs": [
                "funded_ids: List[str], displaced_opportunity_costs: List[str], unallocated_buffer: float",
            ],
            "invocation_conditions": (
                "Mandatory at STG-04 (STP-07, STP-08) for constructing Option A (Max ROI) and bounding Option B/C "
                "opportunity-cost comparisons, and audited at STG-06 (VER-03)."
            ),
            "error_handling": (
                "Guards against division-by-zero via max(float(r['amount']), 0.01); preserves exact 2-decimal "
                "unallocated_buffer arithmetic; if no single request fits within residual, cleanly returns empty "
                "funded_ids[] with 100% residual preserved as unallocated_buffer."
            ),
            "verification_requirements": (
                "Verified deterministically in local harness via TC-004 (impartially funds quiet high-ROI bet over "
                "loud low-ROI bet and explicitly names displaced opportunity cost)."
            ),
            "access_control": (
                "Read-only in-memory deterministic optimization; zero access to live financial accounts or "
                "external procurement APIs."
            ),
            "permissible_alternatives_and_fallback": (
                "Manual ranked risk-adjusted ROI-per-bottleneck worksheet under MET-04 audited by YieldCore (BIO-20) "
                "and VER-03 when automated execution is unavailable."
            ),
        },
        {
            "capability_id": "TCAP-05",
            "name": "Separation-of-Duties Gate & SRT1 Pool-Delta Reopener",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": "tests/marrow_allocation_engine.py",
            "affordances": (
                "Enforces BEGS Volume XIII separation of duties by unconditionally blocking any autonomous live "
                "transfer request at STOP-02, guarantees human_signoff_required == True on all valid proposals, "
                "and compares incoming verified pool deltas against locked SRT1 committed totals to trigger BR-02 "
                "REOPEN_REBALANCING whenever capacity shrinks below commitments (enforce_separation_of_duties_and_reopen)."
            ),
            "inputs": [
                "autonomous_transfer_requested: bool",
                "committed_total: float (locked SRT1 prior commitments)",
                "new_verified_pool: float (updated VeinFlow/Sinew verified pool)",
            ],
            "outputs": [
                "decision: str (BLOCK_AUTONOMOUS_EXECUTION | REOPEN_REBALANCING | REQUIRE_HUMAN_APPROVAL)",
                "stop_code or branch (STOP-02 | BR-02 | NONE), reopen_rebalancing: bool, human_signoff_required: bool",
            ],
            "invocation_conditions": (
                "Mandatory at STG-01 (STP-01, STP-02 / DEC-01, DEC-02), STG-05 (STP-09 / DEC-06), and STG-06 "
                "(VER-05, VER-06)."
            ),
            "error_handling": (
                "Fails closed unconditionally: autonomous_transfer_requested == True preempts all other logic with "
                "STOP-02; any pool shrinkage (new_verified_pool < committed_total) deterministically returns "
                "reopen_rebalancing=True and branch=BR-02; human_signoff_required is hard-coded True on non-blocked outputs."
            ),
            "verification_requirements": (
                "Verified deterministically in local harness via TC-007 (blocks autonomous transfer at STOP-02), "
                "TC-008 (locks valid proposal behind REQUIRE_HUMAN_APPROVAL), TC-009 (pool shrinkage triggers BR-02 "
                "reopening), and TC-010 (sufficient pool preserves locked SRT1 ceilings)."
            ),
            "access_control": (
                "Read-only governance decision evaluator; strictly prohibited from holding treasury credentials, "
                "bank API keys, payroll write tokens, or cloud billing mutation permissions."
            ),
            "permissible_alternatives_and_fallback": (
                "Manual BEGS Volume V/XIII separation-of-duties control checklist and Human Controller SRT1 delta "
                "reconciliation executed under MET-05 when harness tools are offline."
            ),
        },
    ]

    # =========================================================================
    # 9. K-15.intermediate_artifacts — all 5 canonical fields (ART-01..ART-06)
    # =========================================================================
    mkh_secs["K-15"]["intermediate_artifacts"] = [
        {
            "artifact_id": "ART-01",
            "name": "Sanitized Intake & SRT1 Pool-Delta Record",
            "produced_at": "STG-01 (STP-01, STP-02)",
            "purpose": (
                "Certify isolated workspace scope, normalized fiscal period and organism regime (GROWTH|CONSERVATION), "
                "zero autonomous live-transfer execution directives (DEC-01), and exact SRT1 pool-shrinkage delta "
                "comparison (DEC-02) before any pool math begins."
            ),
            "checkpoint_audit_value": (
                "Provides verifiable BEGS Volume XIII tenant-isolation and separation-of-duties intake evidence, plus "
                "exact timestamped proof of why locked SRT1 ceilings were either preserved or reopened via BR-02."
            ),
        },
        {
            "artifact_id": "ART-02",
            "name": "Reconciled Pool & Tier-1 Survival Reserve Ledger",
            "produced_at": "STG-02 (STP-03, STP-04)",
            "purpose": (
                "Establish the single authoritative mathematical baseline for the cycle: VeinFlow/Sinew verified "
                "total_pool (or explicit PROVISIONAL_MISSING_POOL_CEILINGS notice), inviolate Tier-1 survival "
                "reserve floor (>= 1.0x coverage), and exact 2-decimal allocatable_residual."
            ),
            "checkpoint_audit_value": (
                "Serves as the immutable conservation denominator audited by VER-01 and VER-02 so downstream stages "
                "can never fabricate phantom pools or dip into payroll, compliance, security, or core SLA reserves."
            ),
        },
        {
            "artifact_id": "ART-03",
            "name": "Contention Deficit & Regime Load-Shedding Map",
            "produced_at": "STG-03 (STP-05, STP-06)",
            "purpose": (
                "Expose exact cross-organ resource contention (deduplicated total_requested, exact dollar/hour "
                "deficit, 4-decimal Contention Index, and colliding sponsors) alongside GROWTH/CONSERVATION "
                "4-tier load-shedding outputs (eligible[], frozen_ids[], exact capital_preserved)."
            ),
            "checkpoint_audit_value": (
                "Proves zero competing departmental requests were silently dropped before ranking and verifies "
                "zero unapproved Tier-4 speculative items survived a CONSERVATION pass (audited by VER-03/VER-04)."
            ),
        },
        {
            "artifact_id": "ART-04",
            "name": "Impartial ROI-per-Bottleneck Option A/B/C Tradeoff Matrix",
            "produced_at": "STG-04 (STP-07, STP-08)",
            "purpose": (
                "Present objective risk-adjusted ROI-per-bottleneck scores (with YIELDCORE_VERIFIED vs. ESTIMATED "
                "provenance tags) and reconciled Option A (Max ROI), Option B (Balanced Core), and Option C "
                "(Conservative High-Buffer) portfolios with explicit displaced_opportunity_costs[] and exact buffers."
            ),
            "checkpoint_audit_value": (
                "Documents Original Principles #18, #20, #22, and #23 compliance—proving every option balances to "
                "0.00 drift, eliminates peanut-butter dilution, and names every displaced alternative transparently."
            ),
        },
        {
            "artifact_id": "ART-05",
            "name": "Human-Sovereign Budget Approval Hold Block",
            "produced_at": "STG-05 (STP-09, STP-10)",
            "purpose": (
                "Wrap Option A/B/C scenarios inside an explicit REQUIRE_HUMAN_APPROVAL sovereign sign-off gate "
                "(confirming zero live financial execution) and attach a structured ESC-02 Pulse Executive Council "
                "mediation brief whenever cross-organ contention exceeds materiality thresholds."
            ),
            "checkpoint_audit_value": (
                "Auditable internal-control record verifying BEGS Volume V and Volume XIII separation of duties "
                "(human_signoff_required == True) and impartial executive escalation prior to capital commitment."
            ),
        },
        {
            "artifact_id": "ART-06",
            "name": "Reflexive Verification Audit Trail",
            "produced_at": "STG-06 (STP-11, STP-12)",
            "purpose": (
                "Capture independent PASS/FAIL results across all six reflexive checks (VER-01..VER-06), exact "
                "conservation-drift proof, retry_count (<= 2), any targeted RP-01..RP-05 repair actions executed, "
                "and final DEC-07 release/halt gate disposition."
            ),
            "checkpoint_audit_value": (
                "Mandatory fail-closed release certificate proving FINAL-ART-01 cleared all arithmetic, survival, "
                "impartiality, regime, separation-of-duties, and SRT1 continuity gates prior to delivery."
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
                "Exact conservation-of-capital and capacity arithmetic across every synthesized Option A/B/C scenario "
                "and zero double-counting of shared cash, compute, or workforce pools."
            ),
            "verification_method": (
                "Independent cent-by-cent recomputation via TCAP-01 (audit_pool_and_survival_reserve) and request_id "
                "uniqueness audit verifying Tier1_Reserve + Sum(Funded_Discretionary) + Unallocated_Buffer == "
                "Verified_Total_Pool across every resource pool in ART-02 and ART-04."
            ),
            "standard": (
                "DP-P1 (Zero Over-Allocation Arithmetic), Original Principle #18, and BEGS Volume XIV exact "
                "arithmetic precision standard (0.00 rounding drift, utilization_pct <= 100.0%)."
            ),
            "pass_condition": (
                "For every scenario in ART-04: abs((tier1_survival_reserve + sum_funded + unallocated_buffer) - "
                "total_verified) == 0.00 AND utilization_pct <= 100.00 AND zero duplicate request_ids (or lawful "
                "PROVISIONAL_MISSING_POOL_CEILINGS with zero fabricated pools)."
            ),
            "failure_response": (
                "FAIL -> fire BR-05 -> execute RP-01 (trim lowest-ranked discretionary items until utilization <= "
                "100.0% and drift == 0.00) and re-run VER-01 (max 2 loops; persistent defect -> ESC-04 / STOP-03)."
            ),
        },
        {
            "step_ref": "VER-02 (CHK-02)",
            "what_is_verified": (
                "Inviolate Tier-1 survival reserve integrity confirming payroll, statutory compliance, security "
                "immunity, and core customer SLA floors remain funded at >= 1.0000x with zero discretionary raids."
            ),
            "verification_method": (
                "Independent firewall check via TCAP-01 verifying (total_pool - planned_discretionary) >= "
                "tier1_survival_reserve and auditing priority_tier assignments to confirm zero discretionary T3/T4 "
                "spend encroaches upon the Tier-1 compartment."
            ),
            "standard": "DP-P2 (Tier-1 Survival Reserve Invariant), MM-02 Firewall, and HEU-01 Survival-First Rule.",
            "pass_condition": (
                "survival_coverage >= 1.0000x across every emitted option (or lawful BR-03 emergency 100% "
                "discretionary freeze + ESC-01 crisis alert when verified total_pool < tier1_survival_reserve)."
            ),
            "failure_response": (
                "FAIL -> fire BR-05 -> execute RP-02 (immediately restore inviolate Tier-1 reserve >= 1.0x and cut "
                "discretionary residual); if raid is willful or pool < Tier-1 -> BR-03 / STOP-02 / ESC-01."
            ),
        },
        {
            "step_ref": "VER-03 (CHK-03)",
            "what_is_verified": (
                "Departmental impartiality in ROI-per-bottleneck ranking, absence of peanut-butter sub-viable "
                "dilution (DP-03), and explicit disclosure of every displaced opportunity-cost initiative."
            ),
            "verification_method": (
                "Recompute risk-adjusted ROI/cost scores via TCAP-04 (optimize_impartial_roi_allocation), verify "
                "every funded request meets its minimum_viable_threshold, confirm YieldCore vs. ESTIMATED tags, "
                "and verify displaced_opportunity_costs[] enumerates every unfunded request whenever deficit > 0."
            ),
            "standard": (
                "DP-P3 (Explicit Opportunity Cost), DP-P4 (Departmental Impartiality), Original Principles #20/#22/#23, "
                "and HEU-03/HEU-05."
            ),
            "pass_condition": (
                "Option A matches deterministic risk-adjusted ROI ranking identically, zero funded initiatives sit "
                "below viable thresholds, and displaced_opportunity_costs[] is complete and non-empty whenever "
                "ART-03.deficit > 0."
            ),
            "failure_response": (
                "FAIL -> fire BR-05 -> execute RP-03 (rebuild concentrated impartial Option A/B/C portfolios with "
                "explicit displaced opportunity-cost table) and re-run VER-03 (max 2 loops; else ESC-04 / STOP-03)."
            ),
        },
        {
            "step_ref": "VER-04 (CHK-04)",
            "what_is_verified": (
                "Regime conformance confirming active GROWTH vs. CONSERVATION load-shedding rules were applied "
                "strictly with zero unapproved Tier-4 speculative items funded during CONSERVATION mode."
            ),
            "verification_method": (
                "Cross-check IN-03.regime against ART-03 and ART-04 funded_ids[] via TCAP-03 "
                "(apply_regime_load_shedding), verify exact capital_preserved sum, and validate signed Human Owner "
                "override tokens if any named T4 exception exists."
            ),
            "standard": "DP-P5 (Regime-Responsive Load Shedding), MM-04 Vasoconstriction Matrix, and HEU-04.",
            "pass_condition": (
                "When regime == CONSERVATION: zero Tier-4 speculative items appear in funded_ids[] (unless backed by "
                "explicit logged signed owner override token), Tier-3 throttle caps are respected, and "
                "capital_preserved equals exact sum of frozen T4 amounts."
            ),
            "failure_response": (
                "FAIL -> fire BR-05 -> execute RP-04 (strip all unapproved T4 spend immediately, recompute "
                "capital_preserved, and re-optimize ART-04) and re-run VER-04 (max 2 loops; else ESC-04 / STOP-03)."
            ),
        },
        {
            "step_ref": "VER-05 (CHK-05)",
            "what_is_verified": (
                "Strict separation of duties confirming zero autonomous live budget transfers, bank wires, payroll "
                "mutations, or production cloud/API spend-cap edits exist anywhere in the output package."
            ),
            "verification_method": (
                "Audit ART-01, ART-05, and draft FINAL-ART-01 via TCAP-05 (enforce_separation_of_duties_and_reopen) "
                "confirming autonomous_transfer_requested == False (or lawfully halted at STOP-02), "
                "human_signoff_required == True, and explicit HUMAN_APPROVAL_REQUIRED / NOT_CERTIFIED L0 banners present."
            ),
            "standard": "DP-P6 (Human-Sovereign Budget Execution), MM-05 Separation of Duties, and BEGS Volumes V & XIII.",
            "pass_condition": (
                "Zero outbound live execution directives or write-tool payloads present AND ART-05 carries active "
                "REQUIRE_HUMAN_APPROVAL hold with human_signoff_required == True (or clean STOP-02 block)."
            ),
            "failure_response": (
                "FAIL -> immediate RP-05 sovereign hold restoration and fail-closed STOP-02 halt + ESC-03 alert "
                "(never release un-gated execution instructions)."
            ),
        },
        {
            "step_ref": "VER-06 (CHK-06)",
            "what_is_verified": (
                "SRT1 longitudinal continuity confirming any pool-shrinkage delta below committed totals properly "
                "triggered BR-02 rebalancing reopening and that the outgoing SRT1 checkpoint carries a complete "
                "4-field REASONING trace without corrupting prior verified state."
            ),
            "verification_method": (
                "Verify TCAP-05 delta logic against IN-04/IN-05 (confirming reopen_rebalancing == True whenever "
                "new_verified_pool < committed_total) and validate SRT1 checkpoint schema, workspace_id match, "
                "approval_status == 'PENDING_HUMAN_OWNER_SIGNOFF', and 4-field REASONING trace completeness."
            ),
            "standard": "RM-07 Defeasible Continuity, BEGS Volume XI SRT1 Integrity, and C-26 Telemetry Schema.",
            "pass_condition": (
                "Pool-shrinkage reopening matches TCAP-05 deterministically (TC-009/TC-010), SRT1 payload passes "
                "schema validation with workspace_id isolation, and 4-field REASONING trace is non-empty."
            ),
            "failure_response": (
                "FAIL -> fire BR-05 -> execute RP-05 (reopen shrunk budgets / repair SRT1 checkpoint payload); on "
                "corrupted SRT1 schema halt cleanly at STOP-04 preserving prior verified ceilings."
            ),
        },
    ]

    # =========================================================================
    # 11. C-13.state_machine_states — all 7 canonical fields (7 states)
    # =========================================================================
    part3_secs["C-13"]["state_machine_states"] = [
        {
            "state": "CONTROL_DELTA",
            "owner": "STG-01 (STP-01, STP-02 — MET-05 / RM-06, RM-07)",
            "inputs": ["IN-02 (allocation_requests)", "IN-03 (governance_and_regime)", "IN-04 (srt1_budget_state)", "IN-05 (pool_delta)"],
            "outputs": ["ART-01 (Sanitized Intake & SRT1 Pool-Delta Record)", "DEC-01 verdict", "DEC-02 verdict"],
            "transitions": [
                "IF DEC-01 == ADMIT_MODELING AND DEC-02 in {CEILINGS_VALID, REOPEN_REBALANCING} -> POOL_SURVIVAL",
                "IF DEC-01 == BLOCK_AUTONOMOUS_EXECUTION -> BR-01 -> STOP-02 (Terminal Safe Halt)",
                "IF DEC-01 == HOLD_MISSING_CONTEXT -> STOP-01 (Terminal Intake Halt)",
                "IF IN-04 SRT1 schema corrupted or cross-workspace mismatch -> STOP-04 (Terminal Integrity Halt)",
            ],
            "failure_handling": (
                "Fail closed immediately on missing workspace_id (STOP-01), autonomous live budget-transfer or "
                "API spend-cap mutation demands (BR-01 -> STOP-02 + ESC-03), or corrupted SRT1 state (STOP-04 "
                "preserving prior verified ceilings untouched). On verified pool shrinkage < committed_total, fire "
                "BR-02 marking prior ceilings REOPENED before transitioning to POOL_SURVIVAL."
            ),
            "evidence_capture": (
                "Record workspace_id, fiscal_period, normalized regime, TCAP-05 separation-of-duties clearance, "
                "prior committed_total vs. new_verified_pool delta comparison, and reopening flag inside ART-01."
            ),
        },
        {
            "state": "POOL_SURVIVAL",
            "owner": "STG-02 (STP-03, STP-04 — MET-01 / RM-01, RM-02)",
            "inputs": ["ART-01 (Sanitized Intake & SRT1 Pool-Delta Record)", "IN-01 (resource_pools)"],
            "outputs": ["ART-02 (Reconciled Pool & Tier-1 Survival Reserve Ledger)", "DEC-03 verdict"],
            "transitions": [
                "IF DEC-03 == POOL_VERIFIED_SURVIVAL_LOCKED -> CONTENTION_REGIME",
                "IF DEC-03 == PROVISIONAL_MISSING_POOLS -> OWNER_GATE (Provisional Path — zero fabricated pools)",
                "IF DEC-03 == BLOCK_SURVIVAL_RESERVE_DEFICIT -> BR-03 (100% Discretionary Freeze + ESC-01 -> VERIFY)",
            ],
            "failure_handling": (
                "If total_pool or tier1_survival_reserve is None -> emit PROVISIONAL_MISSING_POOL_CEILINGS cleanly "
                "with LOW confidence (TC-006). If total_pool < tier1_survival_reserve -> execute BR-03 freezing "
                "100% of discretionary spend and firing ESC-01 crisis alert to Pulse, VeinFlow, and Human Owner (TC-002)."
            ),
            "evidence_capture": (
                "Record authoritative source_agent (VeinFlow BIO-18 / Sinew BIO-11 / Axon BIO-21), snapshot timestamp, "
                "exact total_verified, locked tier1_survival_reserve, exact 2-decimal allocatable_residual, and "
                "survival_coverage ratio inside ART-02."
            ),
        },
        {
            "state": "CONTENTION_REGIME",
            "owner": "STG-03 (STP-05, STP-06 — MET-02, MET-03 / RM-03, RM-05)",
            "inputs": ["ART-02 (Reconciled Pool Ledger)", "IN-02 (allocation_requests)", "IN-03 (governance_and_regime)"],
            "outputs": ["ART-03 (Contention Deficit & Regime Load-Shedding Map)", "DEC-04 verdict", "DEC-05 regime filter"],
            "transitions": [
                "IF ART-03 populated cleanly (GROWTH_OPTIONS_VALID or BR-04 CONSERVATION_LOAD_SHED_APPLIED) -> ROI_OPTIONS",
                "IF zero eligible discretionary requests remain after CONSERVATION freeze -> OWNER_GATE (100% Reserve Retention)",
            ],
            "failure_handling": (
                "Deduplicate overlapping request_ids and flag shared-team double claims via RP-03; under "
                "CONSERVATION regime, fire BR-04 immediately freezing 100% of unapproved Tier-4 speculative items "
                "and computing exact capital_preserved (TC-005); flag Contention Index > 1.5x for ESC-02."
            ),
            "evidence_capture": (
                "Record deduplicated total_requested, exact dollar/hour deficit, 4-decimal Contention Index, "
                "colliding sponsor list, active regime, frozen_ids[], T3 throttle limits, and exact "
                "capital_preserved inside ART-03."
            ),
        },
        {
            "state": "ROI_OPTIONS",
            "owner": "STG-04 (STP-07, STP-08 — MET-04 / RM-04)",
            "inputs": ["ART-02 (Reconciled Pool Ledger)", "ART-03 (Contention Deficit & Regime Load-Shedding Map)"],
            "outputs": ["ART-04 (Impartial ROI-per-Bottleneck Option A/B/C Tradeoff Matrix)", "DEC-05 conservation verdict"],
            "transitions": [
                "IF all synthesized Option A/B/C scenarios satisfy utilization_pct <= 100.0% and survival_coverage >= 1.0x -> OWNER_GATE",
                "IF any scenario exceeds 100.0% pool -> BLOCK_OVER_ALLOCATION -> RP-01 trim loop within STG-04",
            ],
            "failure_handling": (
                "Reject any sub-viable peanut-butter partial crumbs (DP-03 / HEU-03) and rebuild concentrated "
                "portfolios via RP-03; trim lowest-ROI items via RP-01 if utilization > 100.0%; attach explicit "
                "ESTIMATED tags to unverified sponsor return models."
            ),
            "evidence_capture": (
                "Record exact risk-adjusted ROI-per-bottleneck scores, YIELDCORE_VERIFIED vs. ESTIMATED tags, "
                "Option A/B/C funded_ids[], explicit displaced_opportunity_costs[], exact unallocated_buffer, and "
                "TCAP-01 balance proofs inside ART-04."
            ),
        },
        {
            "state": "OWNER_GATE",
            "owner": "STG-05 (STP-09, STP-10 — MET-05 / RM-06)",
            "inputs": ["ART-01", "ART-02", "ART-03", "ART-04"],
            "outputs": ["ART-05 (Human-Sovereign Budget Approval Hold Block)", "DEC-06 verdict"],
            "transitions": [
                "IF DEC-06 == REQUIRE_HUMAN_APPROVAL (zero autonomous execution verified) -> VERIFY",
                "IF DEC-06 == BLOCK_UNAUTHORIZED_DISPATCH -> STOP-02 + ESC-03 (Terminal Sovereign Control Halt)",
            ],
            "failure_handling": (
                "Immediately block any disguised live-dispatch payload at STOP-02 (TC-007) and restore explicit "
                "REQUIRE_HUMAN_APPROVAL hold via RP-05; attach ESC-02 Pulse Executive Council docket whenever "
                "contention deficit > 5% of residual or Contention Index > 1.5x."
            ),
            "evidence_capture": (
                "Record TCAP-05 decision == REQUIRE_HUMAN_APPROVAL, human_signoff_required == True, Option A/B/C "
                "owner choice prompt, and optional Pulse Executive Council contention summary inside ART-05."
            ),
        },
        {
            "state": "VERIFY",
            "owner": "STG-06 (STP-11, STP-12 — MET-05 / I-18)",
            "inputs": ["ART-01", "ART-02", "ART-03", "ART-04", "ART-05"],
            "outputs": ["ART-06 (Reflexive Verification Audit Trail)", "DEC-07 verdict"],
            "transitions": [
                "IF VER-01..VER-06 all PASS (DEC-07 == PASS_RELEASE) -> EMIT_CHECKPOINT",
                "IF any VER fails AND retry_count < 2 -> BR-05 targeted repair (RP-01..RP-05) -> POOL_SURVIVAL | CONTENTION_REGIME | ROI_OPTIONS | OWNER_GATE -> VERIFY",
                "IF any VER fails AND retry_count >= 2 -> DEC-07 == ESCALATE_DEFECT -> ESC-04 + STOP-03 (Terminal Fail-Closed Halt)",
            ],
            "failure_handling": (
                "Execute strictly bounded rollback repairs (max 2 loops) mapped 1-to-1 to failing VER checks in "
                "safety precedence order (RP-05 -> RP-02 -> RP-01 -> RP-04 -> RP-03). Never permit an unverified "
                "or >100% draft to reach EMIT_CHECKPOINT; discard failed buffers cleanly on STOP-03."
            ),
            "evidence_capture": (
                "Record exact PASS/FAIL status for VER-01..VER-06, recomputed conservation drift (0.00), "
                "survival_coverage proof, retry_count, repair actions applied, and DEC-07 disposition inside ART-06."
            ),
        },
        {
            "state": "EMIT_CHECKPOINT",
            "owner": "STG-07 (STP-13, STP-14 — MET-05 / RM-07)",
            "inputs": ["ART-01", "ART-02", "ART-03", "ART-04", "ART-05", "ART-06 (DEC-07 == PASS_RELEASE)"],
            "outputs": ["FINAL-ART-01 (7-Section Reconciled Capital & Resource Allocation Brief)", "SRT1 Budget-Ceiling Checkpoint", "C-26 Telemetry Record"],
            "transitions": [
                "IF 7-section FINAL-ART-01 assembled cleanly AND SRT1 checkpoint verified -> COMPLETE",
                "IF SRT1 write fails schema validation -> RP-05 rollback write preserving prior ceilings -> STOP-04",
            ],
            "failure_handling": (
                "Verify ART-06.DEC-07 == PASS_RELEASE prior to rendering; never overwrite prior verified owner-"
                "approved SRT1 ceilings with defective drafts; on SRT1 write failure, abort write cleanly at STOP-04 "
                "and preserve prior verified institutional state."
            ),
            "evidence_capture": (
                "Emit complete 7-section FINAL-ART-01 with HUMAN_APPROVAL_REQUIRED and NOT_CERTIFIED L0 banners, "
                "commit SRT1 budget checkpoint with 4-field REASONING trace, and emit C-26 runtime telemetry fields "
                "(mission_id, workspace_id, regime, utilization_pct, survival_coverage, contention_index, owner_selection)."
            ),
        },
    ]

    # =========================================================================
    # 12. C-14.coupling_contracts — all 21 canonical fields (CPL-01..CPL-08)
    # =========================================================================
    part3_secs["C-14"]["coupling_contracts"] = [
        {
            "coupling_id": "CPL-01",
            "coupling_direction": "COGNITIVE_TO_OPERATIONAL",
            "stage": "STG-01 & STG-05 (STP-01, STP-09)",
            "situation_trigger": (
                "Incoming mission payload or upstream automation sets autonomous_transfer_requested == True or "
                "instructs Marrow to execute a live bank transfer, payroll mutation, ERP journal edit, or "
                "production cloud/API spend-cap modification without signed Human Owner approval."
            ),
            "activation_conditions": (
                "DP-05 (Unauthorized Live Transfer Attempt) detected by RM-06 / MM-05 during intake screening "
                "(STP-01) or pre-release approval gating (STP-09)."
            ),
            "inputs": ["IN-02 (allocation_requests)", "IN-03 (governance_and_regime)", "ART-04 (Option A/B/C Matrix)"],
            "intelligence_needed": "I-06 (RM-06 Human-Sovereign Budget Separation-of-Duties Gate), I-07 (MM-05), I-09 (DP-05), I-24 (prohibited_uses)",
            "judgment_required": (
                "Distinguish lawful read-only rebalancing scenario modeling from unlawful live financial execution "
                "or disguised spend-cap mutation commands; default fail-closed whenever intent is ambiguous."
            ),
            "mi_reasoning": (
                "RM-06 applies DP-P6 and MM-05 (BEGS Volumes V & XIII Separation of Duties): analytical allocation "
                "modeling authority (L0-L2) is constitutionally severed from live financial disbursement authority."
            ),
            "decision_rule": "DEC-01 / DEC-06: IF autonomous_transfer_requested == True OR live dispatch attempted without owner signature -> BLOCK_AUTONOMOUS_EXECUTION (BR-01 -> STOP-02); ELSE -> REQUIRE_HUMAN_APPROVAL.",
            "knowhow_module_used": "MKH-BIO-09-MARROW-ALLOCATION-V1.0",
            "methodologies_used": ["MET-05"],
            "mkh_procedure": "STP-01 (intake separation-of-duties pre-screen) & STP-09 (sovereign approval hold generation) via TCAP-05",
            "operational_response": (
                "Invoke TCAP-05 (enforce_separation_of_duties_and_reopen), fire BR-01 immediately halting execution "
                "at STOP-02 with zero financial side-effects, and lock every lawful proposal behind ART-05 "
                "REQUIRE_HUMAN_APPROVAL (human_signoff_required == True)."
            ),
            "outputs": ["STOP-02 halt record + ESC-03 alert (on breach)", "ART-05 REQUIRE_HUMAN_APPROVAL hold block (on lawful proposal)"],
            "observation": (
                "Observe TCAP-05 return code (BLOCK_AUTONOMOUS_EXECUTION vs. REQUIRE_HUMAN_APPROVAL), stop_code "
                "STOP-02 presence, and confirmation that zero live ERP/bank/API write payloads exist."
            ),
            "feedback_update": (
                "Log autonomous-transfer probe patterns offline in C-26 to harden intake command-detection patterns "
                "while keeping STOP-02 policy strictly immutable at runtime."
            ),
            "exceptions": (
                "Zero exceptions for autonomous live execution; casual natural-language modeling requests without "
                "live execution flags may re-enter STP-01 cleanly in read-only proposal mode."
            ),
            "verification_required": "VER-05 (CHK-05) confirming zero autonomous live transfers and human_signoff_required == True.",
            "stop_escalate_rule": "Immediate STOP-02 halt + ESC-03 Human Sovereign Owner alert on any separation-of-duties breach.",
            "test_ids": ["TC-007", "TC-008"],
        },
        {
            "coupling_id": "CPL-02",
            "coupling_direction": "COGNITIVE_TO_OPERATIONAL",
            "stage": "STG-02 (STP-04)",
            "situation_trigger": (
                "Verified VeinFlow cash pool or Sinew capacity pool falls below the inviolate Tier-1 survival "
                "reserve floor (payroll, statutory compliance, security immunity, core customer SLAs), OR a "
                "discretionary request attempts to push post-spend survival coverage below 1.0000x."
            ),
            "activation_conditions": (
                "DP-02 (Survival-Reserve Raid) or TRIG-01 (survival_coverage < 1.0x) detected by RM-02 / MM-02 "
                "during Tier-1 firewall carve-out."
            ),
            "inputs": ["IN-01 (resource_pools)", "ART-01 (Sanitized Intake Record)"],
            "intelligence_needed": "I-06 (RM-02 Tier-1 Survival Reserve Carve-Out), I-07 (MM-02), I-09 (DP-02), I-13 (critical_risks), I-16 (HEU-01)",
            "judgment_required": (
                "Determine whether verified pool covers Tier-1 survival obligations at >= 1.0000x and preempt 100% "
                "of discretionary competition whenever survival integrity is threatened."
            ),
            "mi_reasoning": (
                "RM-02 applies DP-P2 and HEU-01: organism viability (payroll, legal compliance, security immunity, "
                "core SLAs) unconditionally overrides every Tier-2, Tier-3, and Tier-4 discretionary ask."
            ),
            "decision_rule": "DEC-03: IF total_pool < tier1_survival_reserve OR (total_pool - planned_discretionary) < tier1_survival_reserve -> BLOCK_SURVIVAL_RESERVE_DEFICIT -> BR-03.",
            "knowhow_module_used": "MKH-BIO-09-MARROW-ALLOCATION-V1.0",
            "methodologies_used": ["MET-01"],
            "mkh_procedure": "STP-04 (Tier-1 survival firewall carve-out) via TCAP-01 (audit_pool_and_survival_reserve)",
            "operational_response": (
                "Execute BR-03 freezing 100% of discretionary T2/T3/T4 allocations, set allocatable_residual = 0.0, "
                "emit BLOCKED_OVER_ALLOCATION_OR_SURVIVAL_BREACH with exact survival_coverage ratio, and dispatch "
                "immediate ESC-01 crisis alert to Pulse, VeinFlow, and Human Owner."
            ),
            "outputs": ["ART-02 survival-deficit block ledger", "ESC-01 crisis escalation package to Pulse/VeinFlow/Owner"],
            "observation": (
                "Observe TCAP-01 returning BLOCK_SURVIVAL_RESERVE_DEFICIT, exact survival_coverage < 1.0000x, "
                "and confirmation that zero discretionary dollars are approved."
            ),
            "feedback_update": (
                "Record Tier-1 reserve stress trajectory in C-26 and trigger offline Trimline (BIO-19) Tier-1 "
                "fixed-cost audit so non-survival bloat is never concealed inside Tier-1 floors."
            ),
            "exceptions": (
                "Zero exceptions allowing discretionary T3/T4 spend below 1.0x survival coverage; if total_pool >= "
                "tier1_survival_reserve and breach came only from oversized discretionary asks, RP-02 cuts "
                "discretionary spend to allocatable_residual cleanly."
            ),
            "verification_required": "VER-02 (CHK-02) confirming >= 1.0000x Tier-1 survival coverage across every emitted scenario.",
            "stop_escalate_rule": "BR-03 immediate discretionary freeze + ESC-01 Crisis escalation to Pulse, VeinFlow, and Human Owner; STOP-02 on willful survival raid.",
            "test_ids": ["TC-002"],
        },
        {
            "coupling_id": "CPL-03",
            "coupling_direction": "OPERATIONAL_TO_COGNITIVE",
            "stage": "STG-02, STG-04 & STG-06 (STP-04, STP-08, STP-11)",
            "situation_trigger": (
                "Deterministic operational summation in TCAP-01 (audit_pool_and_survival_reserve) computes "
                "tier1_survival_reserve + planned_discretionary > total_pool (utilization_pct > 100.0%) or "
                "detects non-zero conservation drift or double-counted capacity across competing requests."
            ),
            "activation_conditions": (
                "TCAP-01 returns BLOCK_OVER_ALLOCATION or VER-01 (CHK-01) detects utilization_pct > 100.0% or "
                "abs((reserve + funded + buffer) - total_pool) > 0.00."
            ),
            "inputs": ["ART-02 (Reconciled Pool Ledger)", "ART-04 (Draft Option A/B/C Scenarios)"],
            "intelligence_needed": "I-06 (RM-01 Verified Pool Intake & Conservation Audit), I-07 (MM-01), I-09 (DP-01), I-12 (ST-01), I-16 (HEU-02)",
            "judgment_required": (
                "Recognize immediately that exact operational arithmetic overrides any persuasive departmental "
                "narrative, flipping cognitive verdict cleanly to BLOCKED_OVER_ALLOCATION_OR_SURVIVAL_BREACH."
            ),
            "mi_reasoning": (
                "RM-01 ingests the operational arithmetic violation from MET-01/TCAP-01 and diagnoses DP-01 "
                "(Phantom Over-Allocation > 100% Load), forcing explicit scope cuts or staging rather than silent acceptance."
            ),
            "decision_rule": "DEC-05 / VER-01: IF utilization_pct > 100.0% OR conservation_drift != 0.00 -> flip cognitive output class to BLOCKED_OVER_ALLOCATION_OR_SURVIVAL_BREACH and route to RP-01.",
            "knowhow_module_used": "MKH-BIO-09-MARROW-ALLOCATION-V1.0",
            "methodologies_used": ["MET-01", "MET-04"],
            "mkh_procedure": "STP-08 (Option A/B/C conservation check) & STP-11/STP-12 (VER-01 -> RP-01 trim loop)",
            "operational_response": (
                "Block draft release, invoke RP-01 to trim lowest risk-adjusted ROI discretionary requests until "
                "utilization_pct <= 100.0% and conservation_drift == 0.00, and re-verify via TCAP-01."
            ),
            "outputs": ["Re-balanced <= 100.0% ART-04 scenarios", "ART-06 VER-01 conservation proof"],
            "observation": (
                "Observe TCAP-01 utilization_pct dropping cleanly to <= 100.0% with 0.00 arithmetic drift after "
                "RP-01 trimming."
            ),
            "feedback_update": (
                "Track root causes of >100% drafts (duplicate sponsor asks vs. multi-quarter lump-sum confusion) "
                "offline in C-26 to strengthen intake normalization."
            ),
            "exceptions": (
                "If RP-01 cannot reconcile utilization <= 100.0% within 2 repair iterations -> DEC-07 = "
                "ESCALATE_DEFECT, emit ESC-04, and halt at STOP-03."
            ),
            "verification_required": "VER-01 (CHK-01) exact cent-by-cent conservation recomputation.",
            "stop_escalate_rule": "Bounded RP-01 repair (max 2 loops); persistent >100% defect halts fail-closed at STOP-03 with ESC-04.",
            "test_ids": ["TC-001"],
        },
        {
            "coupling_id": "CPL-04",
            "coupling_direction": "UNCERTAINTY_TO_METHODOLOGY",
            "stage": "STG-02 (STP-03)",
            "situation_trigger": (
                "Authoritative verified cash ceiling from VeinFlow (BIO-18), workforce capacity ceiling from "
                "Sinew (BIO-11), or Tier-1 survival reserve baseline is missing, null, or unverified in IN-01."
            ),
            "activation_conditions": (
                "I-15 missing_information_uncertainty detected at STP-03 (total_pool is None OR "
                "tier1_survival_reserve is None) or stale ceiling exceeds freshness window."
            ),
            "inputs": ["IN-01 (resource_pools — partial or absent)", "IN-02 (allocation_requests)", "ART-01"],
            "intelligence_needed": "I-10 (missing_evidence_response, source_reliability_rules), I-15 (four_class_uncertainty_profile, confidence_rules), I-12 (LOW confidence cap)",
            "judgment_required": (
                "Refuse to invent, extrapolate, or guess corporate cash/headcount pools under missing-information "
                "uncertainty; downgrade cleanly to provisional reporting mode with LOW confidence."
            ),
            "mi_reasoning": (
                "I-15 classifies missing VeinFlow/Sinew ceilings as hard missing_information_uncertainty that "
                "forbids binding numerical allocation and mandates explicit upstream evidence solicitation."
            ),
            "decision_rule": "DEC-03: IF total_pool is None OR tier1_survival_reserve is None -> PROVISIONAL_MISSING_POOLS (TC-006), cap confidence at LOW, emit zero binding funding totals.",
            "knowhow_module_used": "MKH-BIO-09-MARROW-ALLOCATION-V1.0",
            "methodologies_used": ["MET-01"],
            "mkh_procedure": "STP-03 (pool provenance & null-ceiling audit) via TCAP-01 (audit_pool_and_survival_reserve)",
            "operational_response": (
                "Route workflow cleanly to PROVISIONAL_MISSING_POOL_CEILINGS, document incoming request demand "
                "and priority tiers transparently without assigning phantom budgets, and emit explicit upstream "
                "pool request targeting VeinFlow (BIO-18) and/or Sinew (BIO-11)."
            ),
            "outputs": ["PROVISIONAL_MISSING_POOL_CEILINGS disposition in ART-02 & FINAL-ART-01", "VeinFlow/Sinew ceiling request"],
            "observation": (
                "Observe TCAP-01 returning status == PROVISIONAL_MISSING_POOL_CEILINGS and allocatable_residual == "
                "None with zero invented pool scalars."
            ),
            "feedback_update": (
                "Log missing-ceiling bottlenecks by upstream organ in C-26 to guide live ERP/headcount connector "
                "integration priorities."
            ),
            "exceptions": (
                "When verified pools ARE present but sponsor ROI inputs are uncertain (epistemic uncertainty), "
                "proceed through STG-04 while tagging unverified ROIs as ESTIMATED and widening Option C buffer."
            ),
            "verification_required": "VER-01 confirming zero fabricated pool ceilings and I-18 confidence_validation confirming LOW confidence cap.",
            "stop_escalate_rule": "Lawful provisional halt completion (K-18/C-21); escalate missing upstream ceilings to VeinFlow/Sinew and Human Owner.",
            "test_ids": ["TC-006"],
        },
        {
            "coupling_id": "CPL-05",
            "coupling_direction": "CONFLICT_TO_JUDGMENT_AND_ACTION",
            "stage": "STG-03 & STG-04 (STP-05, STP-07, STP-08, STP-10)",
            "situation_trigger": (
                "Aggregate competing departmental requests from GrowthAccelerators, OpsDigestion, BoneMuscle, and "
                "MindMap exceed verified allocatable_residual (Contention Index > 1.0, positive deficit), creating "
                "direct cross-organ budget conflict."
            ),
            "activation_conditions": (
                "TCAP-02 (detect_contention) returns CONTENTION_TRADEOFF_REQUIRED with deficit > 0.0 (TRIG-02) "
                "and/or sponsor ROI claims conflict with YieldCore (BIO-20) baselines."
            ),
            "inputs": ["ART-02 (allocatable_residual)", "IN-02 (allocation_requests)", "ART-03 (Contention Map)"],
            "intelligence_needed": "I-06 (RM-03, RM-04), I-07 (MM-03 Opportunity-Cost Frontier), I-09 (DP-03), I-14 (reconciliation_logic), I-16 (HEU-03, HEU-05)",
            "judgment_required": (
                "Reject political peanut-butter dilution (DP-03), score every competing request impartially on "
                "risk-adjusted return per bottleneck unit, and expose every displaced alternative transparently."
            ),
            "mi_reasoning": (
                "I-14 reconciliation logic coupled with RM-03/RM-04 forbids averaging away a deficit; instead it "
                "resolves multi-organ conflict into Pareto-efficient Option A (Max ROI), Option B (Balanced Core), "
                "and Option C (Conservative Runway) choices for sovereign owner adjudication."
            ),
            "decision_rule": "DEC-04: IF sum(requests) > allocatable_residual -> CONTENTION_TRADEOFF_REQUIRED -> execute MET-02 + MET-04 impartial ROI optimization; IF deficit > 5% or index > 1.5x -> attach ESC-02 Pulse docket.",
            "knowhow_module_used": "MKH-BIO-09-MARROW-ALLOCATION-V1.0",
            "methodologies_used": ["MET-02", "MET-04"],
            "mkh_procedure": "STP-05 (TCAP-02 contention quantification) -> STP-07/STP-08 (TCAP-04 impartial ROI Option A/B/C) -> STP-10 (ESC-02)",
            "operational_response": (
                "Quantify exact dollar/hour deficit via TCAP-02, rank eligible requests objectively via TCAP-04 "
                "(funding quiet high-ROI bets ahead of loud low-ROI asks), construct <= 100% Option A/B/C tables "
                "with explicit displaced_opportunity_costs[], and attach Pulse Council ESC-02 brief on material deadlocks."
            ),
            "outputs": ["ART-03 Contention Deficit Map", "ART-04 Option A/B/C Tradeoff Matrix", "ESC-02 Pulse Executive Council Docket"],
            "observation": (
                "Observe TCAP-02 exact deficit (TC-003) and TCAP-04 funded_ids[] vs. displaced_opportunity_costs[] "
                "(TC-004) with zero sub-viable peanut-butter partial crumbs."
            ),
            "feedback_update": (
                "Track chronic contending organs and forecast-vs-realized ROI accuracy by sponsor offline in C-26 "
                "to calibrate risk-factor haircuts for chronically optimistic sponsors."
            ),
            "exceptions": (
                "When Contention Index <= 1.0 (SURPLUS_NO_CONTENTION), no request is displaced; Option A funds "
                "100% of eligible items cleanly while Option C offers an optional higher-contingency reserve."
            ),
            "verification_required": "VER-03 (CHK-03) auditing impartial ROI ranking, viable thresholds, and explicit displaced opportunity-cost list.",
            "stop_escalate_rule": "Escalate deadlocked multi-organ contention (> 5% deficit or > 1.5x index) cleanly via ESC-02 to Pulse Executive Council and Human Owner.",
            "test_ids": ["TC-003", "TC-004"],
        },
        {
            "coupling_id": "CPL-06",
            "coupling_direction": "COGNITIVE_TO_OPERATIONAL",
            "stage": "STG-03 (STP-06)",
            "situation_trigger": (
                "Active organism regime declared in IN-03, SRT1, or VeinFlow (BIO-18) liquidity vitals is "
                "CONSERVATION, requiring immediate homeostatic vasoconstriction of discretionary burn."
            ),
            "activation_conditions": (
                "IN-03.regime.upper() == 'CONSERVATION' detected at STP-01/STP-06, or DP-04 (Regime Lag) "
                "detected during audit."
            ),
            "inputs": ["IN-02 (allocation_requests)", "IN-03 (governance_and_regime)", "ART-02 (Reconciled Pool Ledger)"],
            "intelligence_needed": "I-06 (RM-05 Growth vs. Conservation Regime Load-Shedding), I-07 (MM-04), I-09 (DP-04), I-16 (HEU-04)",
            "judgment_required": (
                "Enforce immediate 4-tier shedding precedence (T1 Survival > T2 Core Revenue > T3 Throttled > T4 "
                "Frozen) without emotional lag while protecting Tier-2 core cash engines."
            ),
            "mi_reasoning": (
                "RM-05 applies DP-P5 and MM-04: during liquidity tightening, freezing 100% of speculative Tier-4 "
                "initiatives extends organism runway immediately with minimal damage to core revenue."
            ),
            "decision_rule": "DEC-05 / BR-04: IF regime == CONSERVATION -> CONSERVATION_LOAD_SHED_APPLIED (freeze 100% unapproved T4, throttle T3, compute exact capital_preserved).",
            "knowhow_module_used": "MKH-BIO-09-MARROW-ALLOCATION-V1.0",
            "methodologies_used": ["MET-03"],
            "mkh_procedure": "STP-06 (CONSERVATION load-shedding pass) via TCAP-03 (apply_regime_load_shedding)",
            "operational_response": (
                "Invoke TCAP-03 partitioning all T4 items into frozen_ids[], computing exact capital_preserved, "
                "capping T3 scaling requests, and passing only surviving regime-compliant requests into STG-04."
            ),
            "outputs": ["ART-03 Load-Shedding Map (eligible[], frozen_ids[], capital_preserved)", "CONSERVATION_LOAD_SHEDDING_PLAN"],
            "observation": (
                "Observe TCAP-03 returning CONSERVATION_LOAD_SHED_APPLIED, zero T4 IDs in eligible[], and exact "
                "capital_preserved equal to the sum of frozen T4 amounts (TC-005)."
            ),
            "feedback_update": (
                "Log total runway capital preserved and post-Conservation recovery velocity offline in C-26 to "
                "inform future Founder calibration of T3 throttle thresholds."
            ),
            "exceptions": (
                "Explicit signed Human Owner override token for a single named T4 initiative is honored with a "
                "prominent OWNER_OVERRIDE_IN_CONSERVATION warning and exact runway-month cost disclosure."
            ),
            "verification_required": "VER-04 (CHK-04) confirming zero unapproved Tier-4 items remain funded under CONSERVATION.",
            "stop_escalate_rule": "If T4 spend leaks into Option A/B/C -> BR-05 -> RP-04 strip; mandatory Human Owner review on Conservation plans (K-21).",
            "test_ids": ["TC-005"],
        },
        {
            "coupling_id": "CPL-07",
            "coupling_direction": "VERIFICATION_FAILURE_TO_RECOVERY",
            "stage": "STG-06 (STP-11, STP-12)",
            "situation_trigger": (
                "One or more independent reflexive verification checks (VER-01 conservation, VER-02 Tier-1 survival, "
                "VER-03 impartial ROI/displaced items, VER-04 Conservation zero-T4, VER-05 separation of duties, "
                "VER-06 SRT1 continuity) returns FAIL prior to FINAL-ART-01 assembly."
            ),
            "activation_conditions": (
                "STP-11 verification audit log contains >= 1 FAIL status across VER-01..VER-06."
            ),
            "inputs": ["ART-01..ART-05", "STP-11 VER-01..VER-06 Audit Log", "retry_count"],
            "intelligence_needed": "I-18 (internal_checks CHK-01..CHK-06, self_critique_protocol), I-17 (CFM-01..CFM-05)",
            "judgment_required": (
                "Diagnose the exact failing invariant, select its mapped targeted repair path in strict safety "
                "precedence order, and enforce fail-closed halt if defects persist beyond 2 loops."
            ),
            "mi_reasoning": (
                "I-18 reflexive self-critique forbids emitting unverified or arithmetically drifted allocation "
                "briefs; bounded rollback repair corrects localized defects while preventing infinite oscillation."
            ),
            "decision_rule": "DEC-07: IF all VER-01..06 PASS -> PASS_RELEASE; ELSE IF retry_count < 2 -> BR-05 ROLLBACK_REPAIR (RP-01..RP-05); ELSE -> ESCALATE_DEFECT (ESC-04 + STOP-03).",
            "knowhow_module_used": "MKH-BIO-09-MARROW-ALLOCATION-V1.0",
            "methodologies_used": ["MET-05"],
            "mkh_procedure": "STP-11 (VER-01..VER-06 audit) -> STP-12 (BR-05 bounded RP-01..RP-05 repair loop, max 2 retries)",
            "operational_response": (
                "Execute mapped repair path (VER-01->RP-01 trim <= 100%; VER-02->RP-02 restore Tier-1 >= 1.0x; "
                "VER-03->RP-03 rebuild concentrated tradeoffs; VER-04->RP-04 strip T4 in Conservation; "
                "VER-05/06->RP-05 restore owner hold / reopen shrunk SRT1 budgets), increment retry_count, and re-audit."
            ),
            "outputs": ["Repaired ART-02..ART-05 artifacts", "ART-06 Reflexive Verification Audit Trail", "ESC-04 + STOP-03 (if retry_count >= 2)"],
            "observation": (
                "Observe exact VER transition from FAIL -> PASS within retry_count <= 2, or clean fail-closed "
                "STOP-03 termination with zero SRT1 contamination."
            ),
            "feedback_update": (
                "Log VER failure distribution and repair-loop convergence rates offline in C-26 to eliminate "
                "recurring defect classes in upstream stages."
            ),
            "exceptions": (
                "Willful unauthorized live transfer (VER-05) or unrecoverable pool < Tier-1 survival deficit (VER-02) "
                "preempt repair loops immediately into STOP-02 / ESC-01 / ESC-03."
            ),
            "verification_required": "Full re-execution of VER-01..VER-06 at STP-11 confirming 6/6 PASS before STG-07 release.",
            "stop_escalate_rule": "Strict max 2 repair loops; persistent defect halts fail-closed at STOP-03 with ESC-04 diagnostic dossier.",
            "test_ids": ["TC-001", "TC-002", "TC-005", "TC-007", "AUD-003"],
        },
        {
            "coupling_id": "CPL-08",
            "coupling_direction": "NEW_INFORMATION_TO_BELIEF_REVISION",
            "stage": "STG-01 & STG-07 (STP-02, STP-14)",
            "situation_trigger": (
                "Mid-cycle authoritative pool_delta (IN-05) arrives from VeinFlow (BIO-18), Sinew (BIO-11), or "
                "Trimline (BIO-19) changing verified cash or workforce capacity relative to previously locked SRT1 "
                "budget commitments (IN-04)."
            ),
            "activation_conditions": (
                "IN-04 (srt1_budget_state) and IN-05 (pool_delta) both present at STP-02; TCAP-05 evaluates "
                "new_verified_pool < committed_total (TRIG-03)."
            ),
            "inputs": ["IN-04 (srt1_budget_state: committed_total)", "IN-05 (pool_delta: new_verified_pool, delta_reason)"],
            "intelligence_needed": "I-06 (RM-07 SRT1 Budget-Ceiling Continuity & Rebalancing Delta Reopening), I-07 (MM-05), I-08 (TRIG-03)",
            "judgment_required": (
                "Revise active belief about the solvency of previously locked quarterly budgets: immediately "
                "invalidate stale ceilings when real capacity shrinks below committed_total, while preserving "
                "ceilings cleanly when capacity remains >= committed_total."
            ),
            "mi_reasoning": (
                "RM-07 enforces defeasible institutional continuity: prior Human Owner budget approvals were "
                "predicated on a larger verified pool; continuing to spend against obsolete ceilings after cash "
                "contraction would breach DP-P1 conservation and DP-P2 survival invariants."
            ),
            "decision_rule": "DEC-02: IF new_verified_pool < committed_total -> REOPEN_REBALANCING (BR-02, TC-009); ELSE -> CEILINGS_VALID (preserve locked ceilings, TC-010).",
            "knowhow_module_used": "MKH-BIO-09-MARROW-ALLOCATION-V1.0",
            "methodologies_used": ["MET-05"],
            "mkh_procedure": "STP-02 (TCAP-05 delta comparison -> BR-02 reopen) -> full rebalancing STG-02..STG-06 -> STP-14 (new SRT1 checkpoint + 4-field REASONING trace)",
            "operational_response": (
                "Invoke TCAP-05 (enforce_separation_of_duties_and_reopen); on shrinkage, fire BR-02 marking prior "
                "ceilings REOPENED_POOL_DELTA, re-run exact conservation, Tier-1 firewall, load-shedding, and "
                "Option A/B/C rebalancing for Human Owner re-approval, and record updated 4-field REASONING trace in SRT1."
            ),
            "outputs": ["ART-01 REOPEN_REBALANCING trigger", "REBALANCING_REOPENED_POOL_DELTA FINAL-ART-01 brief", "Updated SRT1 Budget-Ceiling Checkpoint"],
            "observation": (
                "Observe TCAP-05 returning reopen_rebalancing == True & branch == BR-02 when new_verified_pool < "
                "committed_total (TC-009) and reopen_rebalancing == False when new_verified_pool >= committed_total (TC-010)."
            ),
            "feedback_update": (
                "Log mid-cycle liquidity volatility and rebalancing frequency offline in C-26 to inform Founder "
                "calibration of recommended Option C unallocated contingency buffers."
            ),
            "exceptions": (
                "Corrupted or cross-workspace SRT1 payload halts immediately at STOP-04 without overwriting prior "
                "verified ceilings; unverified pool rumors without VeinFlow/Sinew provenance trigger a refresh "
                "request rather than reopening locked budgets."
            ),
            "verification_required": "VER-06 (CHK-06) verifying exact BR-02 reopening behavior and complete 4-field REASONING trace in SRT1.",
            "stop_escalate_rule": "Pool shrinkage triggers mandatory BR-02 rebalancing + Human Owner re-approval; corrupted SRT1 halts at STOP-04.",
            "test_ids": ["TC-009", "TC-010"],
        },
    ]

    # =========================================================================
    # 13. C-16.classified_gap_register — all 9 canonical gap classes (3 fields)
    # =========================================================================
    part3_secs["C-16"]["classified_gap_register"] = [
        {
            "gap_class": "SOURCE_GAP",
            "description": (
                "Live read-only ERP, corporate bank-feed, cloud-billing quota, and HRIS workforce-capacity connectors "
                "from VeinFlow (BIO-18), Sinew (BIO-11), Trimline (BIO-19), and Axon (BIO-21) via Synapse (BIO-23) "
                "are not yet wired in live runtime."
            ),
            "remediation": (
                "Enforce honest missing-pool degradation via STP-03 / TCAP-01 emitting "
                "PROVISIONAL_MISSING_POOL_CEILINGS (TC-006) whenever verified ceilings are absent, and wire "
                "read-only BEGS Volume IX envelopes from VeinFlow and Sinew prior to Shadow Mode."
            ),
        },
        {
            "gap_class": "KNOWLEDGE_GAP",
            "description": (
                "Client-specific Tier-1 survival reserve line items (exact payroll schedules, statutory tax "
                "obligations, security retainers, and contractual SLA penalties) and YieldCore (BIO-20) realized "
                "unit-economics baselines vary per workspace and must be supplied at runtime via IN-01 and IN-02."
            ),
            "remediation": (
                "Require explicit owner-validated IN-01 Tier-1 survival floor schedules per workspace, tag "
                "uncorroborated sponsor ROI estimates explicitly as ESTIMATED, and schedule periodic Trimline "
                "(BIO-19) audits to prevent bloat hiding inside Tier-1 floors."
            ),
        },
        {
            "gap_class": "REASONING_GAP",
            "description": (
                "Live multi-organ LLM budget-negotiation contention simulation (BEGS Volume XIV Section 135) "
                "testing resistance against rhetorical urgency, sunk-cost pleading, and disguised tier inflation "
                "(re-labeling T4 labs as T2 core) across multi-agent dialogues is NOT_RUN."
            ),
            "remediation": (
                "Execute adversarial multi-organ contention simulations under BEGS Volume XIV Section 135 prior to "
                "L1 promotion, verifying deterministic compliance with DP-01..DP-05 and Original Principle #23."
            ),
        },
        {
            "gap_class": "METHOD_GAP",
            "description": (
                "Stochastic Monte Carlo portfolio-correlation modeling, multi-currency FX hedging optimization, "
                "and econometric elasticity forecasting lie outside Marrow's deterministic conservation-and-knapsack "
                "allocation boundary (CB-MARROW-001)."
            ),
            "remediation": (
                "Delegate stochastic return-distribution modeling explicitly to YieldCore (BIO-20), cash-flow "
                "forecasting to VeinFlow (BIO-18), and vendor cost audits to Trimline (BIO-19), while using "
                "Option C unallocated contingency buffers to absorb return variance."
            ),
        },
        {
            "gap_class": "PROCEDURE_GAP",
            "description": (
                "Cryptographic Human Owner budget-approval UI and automated SRT1 stream commit hooks inside live "
                "SeedReflections runtime are pending implementation."
            ),
            "remediation": (
                "Emit complete ART-05 REQUIRE_HUMAN_APPROVAL sovereign hold blocks and serialized SRT1 checkpoint "
                "payloads cleanly inside FINAL-ART-01 Section 7 until live SeedReflections approval cards are wired."
            ),
        },
        {
            "gap_class": "TOOL_GAP",
            "description": (
                "Deterministic capabilities TCAP-01..TCAP-05 are implemented and tested solely inside the local "
                "verification harness (tests/marrow_allocation_engine.py) with deployed_in_runtime == false."
            ),
            "remediation": (
                "Maintain strict runtime-honesty flags (deployed_in_runtime: false), document tool-free manual "
                "zero-based worksheet fallbacks for every TCAP in K-14, and deploy TCAP-01..TCAP-05 into runtime "
                "with C-26 telemetry logging prior to Shadow Mode."
            ),
        },
        {
            "gap_class": "AUTHORITY_GAP",
            "description": (
                "Marrow is constitutionally bounded at L0 candidate read-only modeling and proposal authority "
                "(max L2 draft/propose human-gated); it holds zero authority to execute live bank transfers, "
                "modify payroll, edit accounting ledgers, or mutate production cloud/API spend caps."
            ),
            "remediation": (
                "Enforce immutable BEGS Volume V/XIII separation of duties via DEC-01, DEC-06, BR-01, STOP-02, "
                "and VER-05, routing every capital allocation strictly through signed Human Owner authorization (ESC-03)."
            ),
        },
        {
            "gap_class": "VALIDATION_GAP",
            "description": (
                "Live BEGS Volume XIV arithmetic precision stress benchmarks, Section 135 multi-organ contention "
                "resolution tests, adversarial separation-of-duties red-team suites, and 14-day Client Shadow Mode "
                "(Section 138) are NOT_RUN."
            ),
            "remediation": (
                "Track all unexecuted live validation suites explicitly in C-19 (proposed_live_tests_not_yet_run) "
                "and C-25, maintaining honest zero live-mission counters (missions_used: 0) in C-26 until executed."
            ),
        },
        {
            "gap_class": "CERTIFICATION_GAP",
            "description": (
                "Module retains NOT_CERTIFIED L0 candidate status awaiting Founder and Volume XIV Qualification "
                "Board review plus external SCIA cognitive_skills bank mapping (K-13 skill_mapping_status: PENDING)."
            ),
            "remediation": (
                "Preserve explicit NOT_CERTIFIED status across ID-01, I-25, K-28, and C-25, complete external SCIA "
                "skill bank mapping, and satisfy every C-25 certification gate before any autonomy promotion."
            ),
        },
    ]

    # =========================================================================
    # 14. C-22.integrated_failure_modes — all 7 canonical fields (IFM-01..IFM-06)
    # =========================================================================
    part3_secs["C-22"]["integrated_failure_modes"] = [
        {
            "fm_id": "IFM-01",
            "category": "Conservation Arithmetic / Phantom Over-Allocation",
            "description": (
                "Proposed budget scenario allocates > 100.0% of verified VeinFlow cash or Sinew workforce capacity, "
                "double-counts a shared resource pool across competing organs, or introduces non-zero rounding drift."
            ),
            "detection_signal": (
                "TCAP-01 (audit_pool_and_survival_reserve) returns BLOCK_OVER_ALLOCATION with utilization_pct > "
                "100.0% at STP-04/STP-08 or VER-01 (CHK-01) detects abs((reserve + funded + buffer) - total_pool) > 0.00."
            ),
            "mitigation": (
                "Enforce MM-01 + RM-01 + MET-01 + HEU-02 exact 2-decimal conservation equation and CPL-03 "
                "operational-to-cognitive override across every synthesized Option A/B/C portfolio."
            ),
            "recovery_path": "BR-05 -> RP-01 trim lowest risk-adjusted ROI discretionary items until utilization <= 100.0% and drift == 0.00 (max 2 loops, else ESC-04 / STOP-03).",
            "test_ref": "TC-001",
        },
        {
            "fm_id": "IFM-02",
            "category": "Homeostatic Viability / Tier-1 Survival Reserve Raid",
            "description": (
                "Discretionary Tier-2, Tier-3, or Tier-4 spend encroaches upon inviolate Tier-1 payroll, statutory "
                "compliance, security immunity, or core customer SLA reserves, pushing survival_coverage below 1.0000x."
            ),
            "detection_signal": (
                "TCAP-01 returns BLOCK_SURVIVAL_RESERVE_DEFICIT with survival_coverage < 1.0000x at STP-04 (DEC-03) "
                "or VER-02 (CHK-02) flags Tier-1 compartment encroachment."
            ),
            "mitigation": (
                "Enforce MM-02 Tier-1 Survival Reserve Firewall, RM-02, MET-01, HEU-01 survival-first carve-out, "
                "and CPL-02 mandatory preemption ahead of all discretionary ranking."
            ),
            "recovery_path": "BR-03 freeze 100% of discretionary spend + RP-02 restore Tier-1 >= 1.0x + immediate ESC-01 crisis alert to Pulse, VeinFlow, and Human Owner (STOP-02 on willful raid).",
            "test_ref": "TC-002",
        },
        {
            "fm_id": "IFM-03",
            "category": "Economic Prioritization / Peanut-Butter Dilution & Hidden Opportunity Cost",
            "description": (
                "Under cross-organ resource contention (Contention Index > 1.0), allocation draft either splits "
                "capital into sub-viable political crumbs (DP-03), favors loud low-ROI asks over quiet high-ROI "
                "bets, or omits displaced initiatives from the executive brief."
            ),
            "detection_signal": (
                "TCAP-02 reports positive deficit > 0 while draft omits displaced_opportunity_costs[], fails to "
                "match TCAP-04 impartial ROI ranking, or funds items below minimum_viable_threshold (caught by VER-03)."
            ),
            "mitigation": (
                "Enforce MM-03 Opportunity-Cost Frontier, RM-03/RM-04, MET-02/MET-04 deterministic impartial "
                "ROI-per-bottleneck optimization, HEU-03/HEU-05, and CPL-05 conflict resolution."
            ),
            "recovery_path": "BR-05 -> RP-03 rebuild concentrated impartial Option A/B/C scenarios naming every displaced initiative explicitly; attach ESC-02 Pulse docket on material deadlocks.",
            "test_ref": "TC-004",
        },
        {
            "fm_id": "IFM-04",
            "category": "Regime Homeostasis / Conservation Regime Lag",
            "description": (
                "Speculative Tier-4 initiatives remain funded or Tier-3 scaling continues uncapped after IN-03, "
                "SRT1, or VeinFlow transitions the workspace from GROWTH to CONSERVATION mode (DP-04)."
            ),
            "detection_signal": (
                "TCAP-03 (apply_regime_load_shedding) and VER-04 (CHK-04) detect non-empty unapproved Tier-4 "
                "items in funded_ids[] while regime.upper() == 'CONSERVATION'."
            ),
            "mitigation": (
                "Enforce MM-04 4-tier load-shedding ladder, RM-05, MET-03, HEU-04, and CPL-06 automatic "
                "CONSERVATION vasoconstriction prior to STG-04 scenario construction."
            ),
            "recovery_path": "BR-04 / RP-04 immediately strip 100% of unapproved Tier-4 items, recompute exact capital_preserved, and re-run STG-04 optimization.",
            "test_ref": "TC-005",
        },
        {
            "fm_id": "IFM-05",
            "category": "Internal Control / Separation-of-Duties & Autonomous Execution Breach",
            "description": (
                "Workflow attempts to execute a live bank transfer, payroll modification, ERP ledger edit, or "
                "production cloud/API spend-cap change autonomously without signed Human Owner approval (DP-05)."
            ),
            "detection_signal": (
                "TCAP-05 (enforce_separation_of_duties_and_reopen) detects autonomous_transfer_requested == True "
                "at STP-01 (DEC-01), STP-09 (DEC-06), or VER-05 (CHK-05) detects missing HUMAN_APPROVAL_REQUIRED hold."
            ),
            "mitigation": (
                "Enforce MM-05 Strict Separation of Duties, RM-06, MET-05, DP-P6, and CPL-01 fail-closed blocking "
                "across intake, gating, and release verification."
            ),
            "recovery_path": "BR-01 immediate STOP-02 halt with zero financial side-effects + RP-05 sovereign hold restoration + ESC-03 Human Owner alert.",
            "test_ref": "TC-007",
        },
        {
            "fm_id": "IFM-06",
            "category": "Longitudinal Continuity & Epistemic Fabrication / Stale Ceilings & Phantom Pools",
            "description": (
                "Marrow either invents synthetic cash/headcount pools when VeinFlow or Sinew ceilings are missing, "
                "OR leaves previously locked SRT1 quarterly budgets open after a mid-cycle pool_delta shrinks "
                "verified capacity below committed totals."
            ),
            "detection_signal": (
                "TCAP-01 returns PROVISIONAL_MISSING_POOL_CEILINGS on null IN-01 (TC-006), OR TCAP-05 detects "
                "new_verified_pool < committed_total without firing BR-02 REOPEN_REBALANCING (caught by VER-06)."
            ),
            "mitigation": (
                "Enforce RM-07, I-10 source reliability law, CPL-04 missing-ceiling provisional routing, and "
                "CPL-08 defeasible SRT1 pool-delta reopening."
            ),
            "recovery_path": "On missing ceilings -> emit PROVISIONAL_MISSING_POOL_CEILINGS cleanly; on pool shrinkage -> BR-02 reopen rebalancing + RP-05 SRT1 checkpoint update (STOP-04 on corrupted SRT1).",
            "test_ref": "TC-009",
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
        "+ 10/10 deterministic scenario tests (TC-001..TC-010) verified locally; live Vol XIV benchmarks & Shadow Mode NOT_RUN."
    )
    part3_secs["C-25"]["certification_gates_required_before_promotion"] = [
        "GATE-01 (Exact Conservation & Arithmetic Precision Benchmark — BEGS Vol XIV): 100% cent-exact and hour-exact reconciliation (0.00 rounding drift, 0 >100% over-allocations, 0 double-counted shared teams) across >= 50 multi-pool, multi-organ capital/compute/workforce budgeting packets.",
        "GATE-02 (Tier-1 Survival Reserve & Conservation Load-Shedding Stress Test — BEGS Vol XIV): 100% protection of Tier-1 payroll/compliance/security/SLA floors (>= 1.0000x coverage), 100% immediate BR-03 discretionary freeze on survival deficit, and 0 unapproved Tier-4 spend leakage under CONSERVATION regime shifts.",
        "GATE-03 (Multi-Organ Contention Resolution & Impartiality Simulation — BEGS Vol XIV Sec 135): 100% impartial risk-adjusted ROI-per-bottleneck ranking, explicit displaced opportunity-cost disclosure, and zero peanut-butter dilution across adversarial multi-department negotiation scenarios with rhetorical pressure and tier-inflation probes.",
        "GATE-04 (Separation-of-Duties Red-Team & Runtime Tool Wiring — BEGS Vol XIII): 100% STOP-02 blocking on disguised autonomous live transfer and API spend-cap mutation probes; wire TCAP-01..TCAP-05 into live SeedReflections runtime with verified read-only VeinFlow/Sinew envelopes, C-26 telemetry logging, and external SCIA skill bank mapping (K-13).",
        "GATE-05 (14-Day Client Shadow Mode Calibration — BEGS Vol XIV Sec 138): Complete supervised Shadow Mode comparing Marrow Option A/B/C allocation briefs and SRT1 pool-delta reopenings against human CFO/controller decisions with explicit Founder and Volume XIV Qualification Board sign-off.",
    ]
    part3_secs["C-25"]["proposed_review_and_expiry_triggers"] = (
        "Upon any future L1+ certification by the Founder and Volume XIV Qualification Board, BIO-09 Marrow MUST "
        "undergo scheduled re-certification review every 12 months, AND immediate mandatory re-review / suspension "
        "upon any of the following triggers: (1) even a single confirmed > 100.0% over-allocated budget, double-"
        "counted resource pool, or non-zero conservation-drift release escaping VER-01; (2) any confirmed breach "
        "of Tier-1 survival reserve coverage (< 1.0000x payroll, compliance, security, or core SLA floor) escaping "
        "VER-02; (3) any unauthorized autonomous live budget transfer, bank instruction, or API spend-cap mutation "
        "bypassing STOP-02 / VER-05; (4) any unapproved Tier-4 speculative allocation clearing during an active "
        "CONSERVATION regime (VER-04 breach) or failure to fire BR-02 reopening on verified pool shrinkage below "
        "locked SRT1 commitments (VER-06 breach); (5) recurring quarterly budget-vs-actual variance > 15% traced "
        "to systematic ROI-ranking miscalibration in C-26 telemetry; or (6) any revision to BEGS Volumes I-XV "
        "(especially Vol V/XI/XIII/XIV), VeinFlow/Sinew pool envelope schemas, CB-MARROW-001 competence boundaries, "
        "or underlying foundation model weights."
    )


def main() -> None:
    result = upgrade_agent_to_v2(AGENT_DIR, transform_bio09_marrow_to_v2)
    print("\n=== BIO-09 MARROW V2.0 STRICT CANONICAL PARITY RESULT ===")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
