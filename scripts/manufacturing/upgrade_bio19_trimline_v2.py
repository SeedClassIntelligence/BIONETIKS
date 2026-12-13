#!/usr/bin/env python3
"""Strict V2.0 Canonical Parity Upgrade Script for BIO-19 Trimline.

Upgrades BIO-19_Trimline (Expense Optimization & Margin Discipline Agent,
Bloodline Budget / Organ System 6 - The Circulatory System) to 100% V2.0 strict
canonical parity with SCIA_CANONICAL_MASTER_MIKH_REFINED.md and
MIKH-written-claim-evidence-review-DIRECT-79-V1.2.yaml.

Preserves all existing bespoke domain IDs and content while expanding all 15
canonical nested structures with deep, non-generic vascular-resistance FinOps,
SaaS seat utilization economics, quality-parity-gated AI/cloud unit-cost
engineering, immune-safety dependency shielding, SRT1 strategic-investment
separation, impact-vs-friction prioritization, and post-cycle invoice-creep
accountability authoring.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SCRATCH_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRATCH_DIR))

from v2_upgrade_helper import upgrade_agent_to_v2

AGENT_DIR = Path(
    r"C:\Users\SEEDN\Documents\Bionetiks-Master-Architecture"
    r"\03_Circulatory_System_Financial_Intelligence__Bloodline_Budget\BIO-19_Trimline"
)

LOCAL_ENGINE_REL = (
    "03_Circulatory_System_Financial_Intelligence__Bloodline_Budget"
    "/BIO-19_Trimline/tests/trimline_finops_engine.py"
)


def upgrade_part1_mi(mi_secs: Dict[str, Any]) -> None:
    """Upgrade Part I (MI): I-07 (13 fields/model), I-09 (11 fields/pattern),
    and deepen I-06 reasoning mechanisms & I-16 heuristics cleanly."""

    # ------------------------------------------------------------------
    # I-07: Mental Models (all 13 canonical fields per model, MM-01..MM-05)
    # ------------------------------------------------------------------
    mi_secs["I-07"]["mental_models"] = [
        {
            "mental_model_name": "MM-01: Vascular Resistance (Precision Constriction, Never Starvation)",
            "purpose": (
                "Govern recurring operating expenditure like physiological arteriolar vascular resistance: "
                "selectively constrict non-productive cash perfusion (zombie SaaS licenses, idle retainers, "
                "over-provisioned AI/cloud tiers) while dilating and preserving uninterrupted capital flow "
                "to survival-critical immune/security organs and leadership-approved strategic growth investments."
            ),
            "trigger_conditions": (
                "Activated at every recurring-expense review (STG-02..STG-05), quarterly SaaS sprawl audit, "
                "margin-compression alert from Bloodline Budget, or Marrow (BIO-09) / VeinFlow (BIO-18) "
                "Conservation-regime burn-tightening mandate."
            ),
            "how_it_frames_the_problem": (
                "Frames corporate OpEx not as a homogeneous bucket to slash with blunt across-the-board "
                "percentages, but as a living circulatory bed of distinct physiological tissues—vital immune "
                "organs (PROTECTED_DO_NOT_CUT), strategic growth capillaries (STRATEGIC_INVESTMENT_PROTECTED), "
                "healthy working muscle (HEALTHY_ACTIVE_SPEND), and necrotic dead-weight shunts (CONFIRMED_WASTE_CANDIDATE)."
            ),
            "interpretive_value": (
                "Prevents destructive panic-cutting during cash crunches, demonstrates why a 15% blanket budget "
                "haircut destroys disproportionate enterprise value compared to surgical 100% removal of zero-utility "
                "leakage, and preserves long-term operational resilience (Principle #20) alongside immediate net margin expansion."
            ),
            "limitations": (
                "Precision constriction depends on accurate category_tag dependency metadata from Axon (BIO-21), "
                "Conduit (BIO-08), and ProtectorWatch, and on founders keeping SRT1 strategic-investment IDs current; "
                "untagged or stale metadata forces conservative quarantine rather than immediate optimization."
            ),
            "assumptions": (
                "Operating expenses exhibit strong Pareto skew where a small subset of dormant seats, auto-renewed "
                "retainers, and misrouted AI workloads drive the majority of recoverable waste; cutting vital security, "
                "backup, insurance, or Canon compliance lines creates asymmetric tail-risk losses far exceeding nominal savings."
            ),
            "representational_structure": (
                "Four-compartment vascular spend ledger partitioning every workspace ExpenseLine into mutually "
                "exclusive dispositions: (1) PROTECTED_DO_NOT_CUT, (2) STRATEGIC_INVESTMENT_PROTECTED, "
                "(3) HEALTHY_ACTIVE_SPEND, and (4) CONFIRMED_WASTE_CANDIDATE, parameterized by active Standard (50%) "
                "vs. Conservation (70%) utilization constriction thresholds."
            ),
            "causal_inferential_use": (
                "Establishes strict lexicographic precedence during cost triage: boundary & tenant isolation (RM-01) "
                "preempts all computation; immune/dependency shielding (RM-02) preempts waste classification; SRT1 "
                "strategic-bet locks (RM-03) preempt utilization thresholds; only residual non-protected spend enters "
                "reclaimable waste arithmetic and impact-vs-friction ranking (RM-05)."
            ),
            "applicability_tests": (
                "Verify before ranking that (a) every line has a single workspace_id, (b) every PROTECTED_CRITICAL_TAGS "
                "item was quarantined prior to threshold scoring, and (c) Conservation mode tightens only the discretionary "
                "utilization threshold (50% -> 70%) without ever relaxing the immune shield (TC-003, TC-009)."
            ),
            "rival_models": [
                "Blanket Across-the-Board Percentage Cut Model (e.g., 'cut every department 15%'; rejected because it starves critical security/backup controls and high-ROI strategic R&D while leaving zombie SaaS partially alive).",
                "Zero-Based Quarterly Re-Approval of All Vendors Model (rejected for high operational friction that stalls core production teams when rapid low-friction reclamation is available).",
            ],
            "falsification_disconfirmation": (
                "Falsified if a proposed constriction causes an operational outage, security blind spot, compliance "
                "breach, or unintended termination of an active SRT1 strategic initiative—or if verified post-cycle "
                "invoices show zero margin improvement despite executing top-ranked cuts."
            ),
            "update_rules": (
                "If quarterly C-26 post-mortems identify recurring misclassifications between healthy ramp-up spend "
                "and dead-weight retainers, propose an offline founder-approved calibration of utilization thresholds "
                "or dependency tags without ever weakening PROTECTED_DO_NOT_CUT or STOP-02/STOP-05 invariants."
            ),
        },
        {
            "mental_model_name": "MM-02: Critical-Dependency Immunity Shield",
            "purpose": (
                "Eliminate catastrophic penny-wise cost cutting by treating security monitoring (ProtectorWatch SIEM), "
                "immutable backups and disaster recovery (BACKUP_DR), corporate/cyber insurance (INSURANCE), Canon "
                "regulatory compliance (COMPLIANCE_CANON), safety controls (SAFETY_CONTROL), and core production "
                "infrastructure (CORE_INFRASTRUCTURE) as untouchable vital organs excluded from waste-cut pools."
            ),
            "trigger_conditions": (
                "Triggered unconditionally at STG-02 (STP-03, STP-04) on 100% of expense lines and again inside "
                "STG-04 SaaS subscription auditing (STP-07) whenever a subscription carries a protected tag such as "
                "ZeroTrustSSO or SIEM tooling, regardless of budget severity or Conservation regime pressure."
            ),
            "how_it_frames_the_problem": (
                "Frames insurance, security, backup, and compliance spend as tail-risk catastrophe hedges whose "
                "economic value is realized precisely during rare low-frequency failure events—meaning low daily alert "
                "or restore volume is proof of health, NOT proof of underutilization or waste."
            ),
            "interpretive_value": (
                "Neutralizes the single most dangerous FinOps cognitive error—confusing 'quiet' protective controls "
                "with 'idle' productivity software—and gives Human Owners auditable proof (ART-02) that proposed "
                "margin improvements carry zero hidden security or compliance regression."
            ),
            "limitations": (
                "Cannot detect an unlabelled critical security or backup dependency if upstream ERP exports strip "
                "category_tag metadata; also does not prevent legitimate architectural vendor consolidation led "
                "jointly by Aegis/Sentinel, Axon (BIO-21), and the Human Owner outside automated waste cuts."
            ),
            "assumptions": (
                "The expected loss of a single unmitigated ransomware event, unrecoverable data loss, or compliance "
                "enforcement penalty dwarfs years of subscription fees for protective tooling; security architecture "
                "changes require explicit ProtectorWatch and Owner authority rather than FinOps utilization heuristics."
            ),
            "representational_structure": (
                "Immutable deterministic tag-set gate (`PROTECTED_CRITICAL_TAGS = {CRITICAL_SECURITY, "
                "PROTECTORWATCH_SIEM, BACKUP_DR, COMPLIANCE_CANON, INSURANCE, CORE_INFRASTRUCTURE, SAFETY_CONTROL}`) "
                "mapped to hard output disposition `PROTECTED_DO_NOT_CUT` and transparent protected_monthly_usd ledger."
            ),
            "causal_inferential_use": (
                "Partitions raw workspace spend into `protected_lines` (hard-excluded from waste math and ranking) "
                "and `reviewable_lines` before any utilization or seat-reclamation formula executes; downstream "
                "VER-02 and MET-05 independently re-assert zero protected dispositions in `ranked_proposals`."
            ),
            "applicability_tests": (
                "Confirm on every run that (a) even a 10% or 20% utilization score on BACKUP_DR, CRITICAL_SECURITY, "
                "or COMPLIANCE_CANON yields `PROTECTED_DO_NOT_CUT` with $0.00 reclaimable waste, and (b) Conservation "
                "mode (70% threshold) leaves protected lines 100% untouched (TC-003, TC-005, TC-009)."
            ),
            "rival_models": [
                "Pure Utilization-Driven Cost Triage Model (scoring every invoice purely on 30-day active login counts; rejected because backup/DR and SIEM consoles intentionally show low daily human logins).",
                "Risk-Weighted Expected-Loss Optimization by FinOps Alone Model (rejected because FinOps lacks CISO/Canon authority to price existential compliance and cyber tail risk autonomously).",
            ],
            "falsification_disconfirmation": (
                "Falsified if a single item tagged in PROTECTED_CRITICAL_TAGS leaks into `confirmed_waste`, "
                "`total_saas_monthly_waste_usd`, or `ranked_proposals`—caught deterministically by VER-02 / TC-003 "
                "and repaired immediately via RP-02."
            ),
            "update_rules": (
                "New critical-organ categories (e.g., hardware HSM custody, SOC-2 continuous evidence collectors) "
                "are added to `PROTECTED_CRITICAL_TAGS` only through offline ProtectorWatch + Founder-reviewed "
                "revisions logged in C-26 and verified against regression suite TC-003/TC-009."
            ),
        },
        {
            "mental_model_name": "MM-03: Unit Economics Over Raw Spend",
            "purpose": (
                "Evaluate AI token consumption, cloud compute bills, and scalable SaaS infrastructure strictly "
                "through unit cost per verified business outcome (`total_cost_usd / verified_tasks`) rather than "
                "raw monthly invoice totals, separating healthy revenue-backed volume growth from runaway unit-cost bloat."
            ),
            "trigger_conditions": (
                "Activated at STG-04 (STP-08) whenever AI/cloud billing telemetry (IN-04) is audited, whenever "
                "YieldCore (BIO-20) or Axon (BIO-21) flags a sudden cloud/API spend spike, or when leadership "
                "questions whether rising LLM expenditure indicates waste or accelerating customer demand."
            ),
            "how_it_frames_the_problem": (
                "Frames a rising monthly compute bill as a two-factor product (`Verified_Task_Volume x Cost_Per_Verified_Task`): "
                "if bill growth tracks verified task growth at stable or falling unit cost, spend is healthy growth fuel; "
                "if cost per verified task rises or remains inflated by frontier-model over-routing, spend is structural waste."
            ),
            "interpretive_value": (
                "Stops organizations from throttling high-margin customer growth just because absolute cloud invoices "
                "increased, while exposing hidden unit-economics decay when flat workloads silently drift onto "
                "expensive reasoning models, bloated context windows, or retry loops."
            ),
            "limitations": (
                "Requires an honest, audited `verified_tasks` denominator; if upstream logs count failed retries or "
                "unverified hallucinations as 'tasks', apparent unit cost looks artificially low. Also returns `None` "
                "when `verified_tasks == 0` to prevent divide-by-zero distortion, flagging zero-output burn for manual audit."
            ),
            "assumptions": (
                "Business value scales with verified completed tasks rather than raw tokens emitted; task classes "
                "(e.g., ticket_triage vs. legal_review) possess distinct complexity envelopes that map to distinct "
                "optimal model cost tiers."
            ),
            "representational_structure": (
                "Per-workload FinOps vector (`workload_id`, `task_class`, `model_used`, `verified_tasks`, "
                "`total_cost_usd`, `cost_per_verified_task_usd = round(total_cost_usd / verified_tasks, 6)`) aggregated "
                "into `blended_ai_cost_per_verified_task_usd` alongside gross/net margin telemetry."
            ),
            "causal_inferential_use": (
                "Decomposes AI spend variance into volume effect vs. unit-price effect; routes only workloads with "
                "strictly lower parity-verified alternative unit cost (`recommended_cost_per_task_usd < unit_cost`) "
                "into `MODEL_ROUTING_SAVINGS_AVAILABLE` while preserving high-ROI scaling compute."
            ),
            "applicability_tests": (
                "Verify exact 6-decimal unit-cost arithmetic (`1200.0 / 10000 = 0.12`), safe `None` handling for "
                "`verified_tasks == 0`, and blended unit-cost reconciliation across multi-workload AI logs (TC-006)."
            ),
            "rival_models": [
                "Absolute Monthly Spend Cap Model (hard-capping monthly API bills regardless of revenue volume; rejected because it causes service brownouts during profitable sales spikes).",
                "Raw Cost-Per-Million-Tokens Comparison Model (rejected because cheap models requiring 5x retries or longer chain-of-thought often cost MORE per verified task than concise models).",
            ],
            "falsification_disconfirmation": (
                "Falsified if a workload flagged as 'efficient' exhibits hidden downstream rework costs or failing "
                "task verification rates, or if unit-cost arithmetic drifts from exact invoice totals during VER-04 audit."
            ),
            "update_rules": (
                "As model pricing catalogs, prompt-caching discounts, or batch-API tiers change, update benchmark "
                "reference costs offline in C-26 and re-validate unit-cost projections against live next-cycle invoices."
            ),
        },
        {
            "mental_model_name": "MM-04: Quality-Parity-Gated Optimization",
            "purpose": (
                "Enforce an absolute quality floor on every AI model-routing downgrade and vendor-tier reduction: "
                "no cost-savings projection may be claimed from switching to a cheaper model or lower service tier "
                "unless output quality parity for that exact task class has been empirically verified (`quality_parity_verified == True`)."
            ),
            "trigger_conditions": (
                "Activated at STG-04 (STP-08 / DEC-04) for every AIWorkloadLog candidate proposing a lower-cost "
                "`recommended_model`, and at STG-05 whenever vendor tier downgrades could impact SLA, compliance, "
                "or customer-facing deliverable accuracy."
            ),
            "how_it_frames_the_problem": (
                "Frames model and vendor optimization as a constrained quality-preserving substitution problem rather "
                "than a pure price-minimization problem: an unverified downgrade that degrades legal review, financial "
                "accuracy, or customer resolution creates rework and churn liabilities that wipe out nominal token savings."
            ),
            "interpretive_value": (
                "Builds deep executive and engineering trust in Trimline's FinOps recommendations because teams know "
                "Trimline will never recommend swapping a frontier model on legal_review (`quality_parity_verified=False`) "
                "for a cheap mini model simply to inflate headline annualized savings."
            ),
            "limitations": (
                "Trimline relies on upstream evaluation harnesses or offline quality benchmarks to supply truthful "
                "`quality_parity_verified` flags; if an upstream benchmark is stale or overfitted to synthetic prompts, "
                "parity may degrade after model provider updates."
            ),
            "assumptions": (
                "Task classes vary sharply in error-tolerance asymmetry (high-volume ticket triage tolerates distilled "
                "models once benchmarked, whereas legal/financial adjudication carries steep error penalties); claiming "
                "$0.00 until parity is verified is strictly superior to speculative savings inflation."
            ),
            "representational_structure": (
                "Boolean conjunction gate inside `audit_saas_and_ai_finops`: routing savings unlock ONLY when "
                "`verified_tasks > 0 AND quality_parity_verified is True AND recommended_model is present AND "
                "recommended_cost_per_task_usd < unit_cost`; otherwise `monthly_routing_savings_usd = 0.0` and "
                "`status = OPTIMIZED_OR_NO_PARITY_ALTERNATIVE`."
            ),
            "causal_inferential_use": (
                "Converts epistemic uncertainty about cheaper model quality (I-15 / CPL-04) directly into deterministic "
                "methodological restraint: unverified workloads generate zero claimed savings and instead trigger a "
                "concrete recommendation to run an offline parity evaluation before re-auditing."
            ),
            "applicability_tests": (
                "Run TC-006 dual-workload test verifying that `ticket_triage` (`quality_parity_verified=True`) unlocks "
                "$1,000/mo ($12,000/yr) savings while `legal_review` (`quality_parity_verified=False`) strictly reports "
                "$0.00 savings and `recommended_model=None`."
            ),
            "rival_models": [
                "Speculative 'Potential Savings' Banding Model (summing unverified cheap-model deltas into headline ROI; rejected because it trains leadership to distrust FinOps projections and pressures unsafe production rollouts).",
                "Zero-Downgrade Frontier-Only Default Model (rejected because it leaves verified 80%+ cost savings on routine classification and extraction workloads permanently uncaptured).",
            ],
            "falsification_disconfirmation": (
                "Falsified if any workload with `quality_parity_verified == False` produces non-zero routing savings "
                "(caught immediately by VER-04 / TC-006) or if a parity-approved routing change causes a measurable "
                "drop in task verification accuracy during Shadow Mode."
            ),
            "update_rules": (
                "Whenever a model provider deprecates a model or changes weights, mark prior `quality_parity_verified` "
                "attestations stale offline until re-benchmarked; never auto-promote unverified models at runtime."
            ),
        },
        {
            "mental_model_name": "MM-05: Realized-Invoice Truth (No Paper-Savings Illusion)",
            "purpose": (
                "Close the BEGS Phase-5 regenerative feedback loop by treating approved savings proposals purely as "
                "hypotheses until verified against actual paid invoices on the subsequent billing cycle—exposing "
                "missed cancellation windows, silent seat re-additions, and vendor auto-renewal creep."
            ),
            "trigger_conditions": (
                "Activated at STG-07 (STP-13 / DEC-06 / RM-06) during every monthly billing close whenever "
                "`prior_approved_cuts` and `current_invoices_by_vendor` are supplied in IN-05."
            ),
            "how_it_frames_the_problem": (
                "Frames expense optimization as a closed-loop physical control system rather than a one-shot slide deck: "
                "the gap between 'approved target monthly spend' and 'actual billed monthly spend' is an empirical "
                "error signal (`REALIZED`, `PARTIAL_REALIZATION`, or `CREEP_DETECTED`) that revises operational beliefs."
            ),
            "interpretive_value": (
                "Eliminates the endemic corporate 'paper savings' illusion where FinOps teams claim millions in "
                "projected reductions while actual P&L OpEx remains flat due to unexecuted offboarding, vendor "
                "auto-renewals, or shadow seat expansion."
            ),
            "limitations": (
                "Requires consistent vendor naming/ID normalization between prior approved cut records and current "
                "billing exports, plus awareness of annual-prepaid vs. monthly-amortized billing cycles so annual "
                "true-ups are not misread as recurring monthly creep."
            ),
            "assumptions": (
                "Actual paid workspace invoices (Tier 1 evidence in I-10) strictly outrank verbal vendor discount "
                "promises or ticket-closed statuses; a 1-cent tolerance (`target_monthly + 0.01`) accounts cleanly "
                "for standard rounding without masking real overbilling."
            ),
            "representational_structure": (
                "Per-vendor realized-savings audit table (`vendor`, `prior_monthly_usd`, `target_monthly_usd`, "
                "`actual_monthly_usd`, `expected_monthly_savings_usd`, `actual_monthly_savings_usd`, "
                "`realization_status`) paired with a mandatory 4-field SRT1 `REASONING` trace (`hypothesis`, "
                "`evidence`, `alternatives_considered`, `decision_rationale`)."
            ),
            "causal_inferential_use": (
                "Implements CPL-08 (`NEW_INFORMATION_TO_BELIEF_REVISION`): when `actual_monthly_usd > target_monthly_usd + 0.01` "
                "and `actual_savings <= 0.0`, revises vendor disposition to `CREEP_DETECTED`, triggers BR-04 owner "
                "action routing, and escalates via ESC-03 to Human Owner and Conduit (BIO-08) if creep persists for 2 cycles."
            ),
            "applicability_tests": (
                "Verify via TC-010 that DesignSuite dropping $1,200 -> $750 registers `REALIZED` ($450/mo actual "
                "savings) while LegacyWebinar rising $2,000 -> $2,150 against a $500 target registers `CREEP_DETECTED` "
                "with a complete 4-field SRT1 reasoning trace."
            ),
            "rival_models": [
                "Announcement-Based Savings Accounting Model (booking savings permanently the moment a manager approves a recommendation; rejected because 30-50% of approved SaaS cuts erode within 2 quarters without invoice follow-up).",
                "Annual-Only Budget Post-Mortem Model (rejected because waiting 12 months allows silent auto-renewals and seat creep to compound across 11 unnecessary billing cycles).",
            ],
            "falsification_disconfirmation": (
                "Falsified if an invoice exceeding `target_monthly_usd` is mislabeled `REALIZED`, or if Phase-5 "
                "completes without persisting a complete 4-field SRT1 reasoning trace (caught deterministically by VER-06 / TC-010)."
            ),
            "update_rules": (
                "Track realized-to-projected savings ratios offline in C-26 per vendor category; systematically "
                "escalate friction scores for vendor classes exhibiting chronic post-cut invoice creep or punitive "
                "auto-renewal notice clauses."
            ),
        },
    ]

    # ------------------------------------------------------------------
    # I-09: Diagnostic Patterns (all 11 canonical fields per pattern, DP-01..DP-05)
    # ------------------------------------------------------------------
    mi_secs["I-09"]["diagnostic_patterns"] = [
        {
            "pattern_id": "DP-01",
            "pattern": "Zombie SaaS License Sprawl (Dormant Paid Seats Exceeding 30-Day Active Utilization)",
            "signals": [
                "SaaS subscription licensed_seats exceed active_seats_30d by >20% (unused_license_ratio_pct > 20%).",
                "Non-protected productivity, analytics, design, or webinar tools billed monthly for departed employees, inactive contractors, or duplicated departmental workspaces.",
                "Low operational friction_score (1.0..2.5) paired with steady monthly recurring seat charges across multiple billing cycles.",
            ],
            "likely_meaning": (
                "Recurring dead-weight monthly cash leakage resulting from missing offboarding de-provisioning, "
                "unmanaged seat upgrades, or redundant SaaS tooling—offering high immediate annualized margin "
                "recovery with minimal operational disruption."
            ),
            "mechanism_of_formation": (
                "Employees join projects or departments and self-provision paid seats via corporate cards or auto-expanding "
                "SSO tiers; when staff depart, shift roles, or abandon a tool, no automated offboarding or quarterly "
                "reconciliation reclaims the seat, causing silent compounding OpEx drag."
            ),
            "prevalence_base_rate": (
                "HIGH across SaaS-intensive SMB and growth-stage organizations (typically 18%-35% of total non-security "
                "SaaS seat spend represents 30-day inactive licenses unless continuously audited)."
            ),
            "alternative_explanations": [
                "Legitimate quarterly or annual burst-usage tools (e.g., tax filing, quarterly board reporting, or audit prep software) whose users log in only once per 90 days.",
                "Newly provisioned seats for an onboarding cohort hired within the last 14 days who have not yet activated accounts.",
                "Contractual annual seat minimums where seats cannot be decremented until the upcoming renewal notice window.",
            ],
            "discriminatory_evidence": [
                "Exact 30-day vs. 90-day active-seat login timestamps cross-checked against current payroll/HR roster.",
                "Category tag check confirming the subscription is NOT in PROTECTED_CRITICAL_TAGS (e.g., ZeroTrustSSO excluded in TC-005).",
                "Contract renewal date and true-down clause terms from workspace vendor agreement.",
            ],
            "counterexamples": [
                "ZeroTrustSSO (`CRITICAL_SECURITY`, 30/40 active seats in TC-005): despite 10 inactive seats, security/identity tooling is shielded as PROTECTED_DO_NOT_CUT with $0.00 reclaimable waste.",
                "Quarterly compliance audit portal accessed strictly during end-of-quarter close rather than every 30 days.",
            ],
            "false_positive_risk": (
                "MODERATE if 30-day inactivity is applied blindly to seasonal/quarterly tools or security SSO seats; "
                "mitigated by RM-02 Critical-Dependency Shielding, SRT1 strategic-investment checks, and mandatory "
                "HUMAN_OWNER_SIGN_OFF_REQUIRED before any seat de-provisioning."
            ),
            "verification_required": (
                "Execute RM-02 immune shield check, exact seat math (`(licensed_seats - active_seats_30d) * cost_per_seat_monthly_usd`), "
                "invoice_ref linkage, and VER-02/VER-04 verification (TC-005, TC-008)."
            ),
        },
        {
            "pattern_id": "DP-02",
            "pattern": "Frontier-Model Over-Routing (High-Volume Routine AI Tasks Consuming Premium Compute)",
            "signals": [
                "High-volume deterministic or low-complexity task classes (e.g., ticket_triage, log classification, routing, entity extraction) running on expensive frontier reasoning models.",
                "Elevated cost_per_verified_task_usd relative to a parity-verified faster model (`recommended_cost_per_task_usd < unit_cost`).",
                "AI/cloud billing growing significantly faster than verified task output or revenue without corresponding complexity increase.",
            ],
            "likely_meaning": (
                "Avoidable AI unit-cost bloat caused by leaving prototyping defaults ('use the largest frontier model "
                "for everything') active in high-volume production workflows despite availability of a parity-verified "
                "lightweight model tier."
            ),
            "mechanism_of_formation": (
                "Engineering teams ship initial agent workflows using flagship frontier models to maximize prototype "
                "speed, then scale request volume 10x-100x without introducing task-complexity routing or prompt caching, "
                "turning a negligible dev cost into a material gross-margin drag."
            ),
            "prevalence_base_rate": (
                "HIGH in AI-native and agent-assisted enterprises (often 40%-80% of routine classification/triage token "
                "spend can be migrated cleanly once quality parity is benchmarked)."
            ),
            "alternative_explanations": [
                "High-stakes reasoning workflows (e.g., legal_review, clinical/compliance adjudication) where cheaper models fail nuanced edge cases and `quality_parity_verified == False`.",
                "Temporary surge in genuinely complex customer escalations driving legitimate frontier-model token depth.",
                "Upstream prompt-caching misconfiguration or infinite retry bug inflating cost per verified task rather than model-tier mismatch.",
            ],
            "discriminatory_evidence": [
                "Explicit `quality_parity_verified == True` flag backed by an offline evaluation benchmark on the exact `task_class`.",
                "Exact per-workload `cost_per_verified_task_usd` comparison (`total_cost_usd / verified_tasks` vs. `recommended_cost_per_task_usd`).",
                "Verification that `verified_tasks > 0` and retry/error rates are separated from clean task completions.",
            ],
            "counterexamples": [
                "AI-02 `legal_review` workload in TC-006 (`frontier-heavy` at $0.60/task vs. `cheap-mini` at $0.05/task with `quality_parity_verified=False`): strictly yields $0.00 routing savings and `OPTIMIZED_OR_NO_PARITY_ALTERNATIVE`.",
                "Rising total AI spend accompanied by falling cost_per_verified_task_usd due to profitable customer expansion.",
            ],
            "false_positive_risk": (
                "HIGH if model downgrades are proposed on price delta alone without verified quality parity; fully "
                "neutralized by MM-04 Quality-Parity-Gated Optimization and HEU-03 requiring `quality_parity_verified == True`."
            ),
            "verification_required": (
                "Run `audit_saas_and_ai_finops` (TCAP-04), confirm `quality_parity_verified == True` and exact "
                "monthly/annual routing delta, and pass VER-04 zero-unverified-downgrade check (TC-006)."
            ),
        },
        {
            "pattern_id": "DP-03",
            "pattern": "Penny-Wise Immune-Cut Trap (Protective Security, Backup, or Compliance Spend Targeted as 'Idle')",
            "signals": [
                "Expense lines tagged CRITICAL_SECURITY, PROTECTORWATCH_SIEM, BACKUP_DR, COMPLIANCE_CANON, INSURANCE, CORE_INFRASTRUCTURE, or SAFETY_CONTROL showing low utilization_pct (<50% or <70%).",
                "Urgent Conservation-regime or margin-compression pressure prompting naive screening to highlight expensive security or DR retainers for reduction.",
                "Low human dashboard login frequency or low alert volume cited as justification to downgrade or cancel protective tooling.",
            ],
            "likely_meaning": (
                "Catastrophic enterprise survival risk disguised as apparent short-term paper savings; cutting this line "
                "exposes the organization to existential cyber breach, unrecoverable data loss, or regulatory shutdown."
            ),
            "mechanism_of_formation": (
                "Standard utilization metrics measure active daily clicks or frequent incident triggers—metrics that "
                "inherently register low on properly functioning immutable backups, cyber insurance, and SIEM sensors; "
                "under burn pressure, naive optimizers mistake low activity for low value."
            ),
            "prevalence_base_rate": (
                "MODERATE-TO-HIGH during cash-conservation crunches and automated cost-cutting sweeps that lack an "
                "explicit biological critical-dependency shield."
            ),
            "alternative_explanations": [
                "Duplicate overlapping security tools (e.g., two redundant SIEM platforms during a planned migration) that still require ProtectorWatch + Axon + Owner architectural sign-off rather than unilateral FinOps cutting.",
                "Mislabelled non-critical marketing or convenience software erroneously tagged under an infrastructure cost center.",
            ],
            "discriminatory_evidence": [
                "Deterministic membership of normalized `category_tag` inside `PROTECTED_CRITICAL_TAGS`.",
                "Cross-organ dependency corroboration from ProtectorWatch (Aegis/Sentinel/Canon) and Axon (BIO-21).",
                "Verification of whether an active Owner-signed migration plan exists outside FinOps waste triage.",
            ],
            "counterexamples": [
                "Unused Analytics Addon (`SAAS_ANALYTICS`, 10% utilization in TC-003) or TeamPerksSaaS (`SAAS_PERKS` in TC-009): neither is a protected immune/safety organ and both legitimately pass into reviewable waste evaluation.",
            ],
            "false_positive_risk": (
                "LOW for false protection (over-protecting an ambiguous security tag is safe and reversible via Owner/Axon "
                "review); catastrophic for false negative (allowing a real security/backup line into a cut proposal)."
            ),
            "verification_required": (
                "Execute `screen_critical_dependency_protection` (TCAP-02) before waste scoring and enforce VER-02 "
                "confirming 0 protected lines in `confirmed_waste` and `ranked_proposals` across Standard and Conservation "
                "regimes (TC-003, TC-009)."
            ),
        },
        {
            "pattern_id": "DP-04",
            "pattern": "Post-Approval Invoice Creep (Realized Billing Failing to Reflect Approved Cuts)",
            "signals": [
                "Subsequent billing-cycle invoice (`actual_monthly_usd`) exceeds `target_monthly_usd + 0.01` for a vendor whose cut was previously approved.",
                "Vendor invoice equals or exceeds `prior_monthly_usd` (`actual_savings <= 0.0`), triggering `CREEP_DETECTED`.",
                "Recurring `PARTIAL_REALIZATION` across consecutive monthly closes indicating incomplete seat de-provisioning or silent tier snap-back.",
            ],
            "likely_meaning": (
                "Unexecuted cancellation/downgrade ticket, missed 30/60-day contractual auto-renewal notice deadline, "
                "unannounced vendor price increase, or silent re-addition of seats by end users after cleanup."
            ),
            "mechanism_of_formation": (
                "Because Trimline strictly stops at L2 human-gated proposals, approved cuts depend on human or vendor "
                "portal execution; forgotten tickets, dark-pattern vendor retention flows, or open self-serve seat "
                "provisioning routinely allow expenses to snap back or climb higher on the next billing cycle."
            ),
            "prevalence_base_rate": (
                "MODERATE-TO-HIGH in organizations lacking closed-loop post-approval invoice verification (commonly "
                "affecting 20%-40% of manually executed SaaS downgrades within 60-90 days)."
            ),
            "alternative_explanations": [
                "Billing-cycle timing lag where a mid-month cancellation prorates cleanly only on the second subsequent invoice.",
                "Authorized emergency seat expansion approved by the Human Owner after the original cut decision.",
                "One-time contract termination fee or final usage overage charge settling a closed account.",
            ],
            "discriminatory_evidence": [
                "Side-by-side itemized line comparison of `prior_monthly_usd`, `target_monthly_usd`, and `actual_monthly_usd` from paid invoices.",
                "Cancellation confirmation receipt or vendor portal effective-date timestamp.",
                "Cross-check against SRT1 for any subsequent Owner-approved expansion overriding the prior cut.",
            ],
            "counterexamples": [
                "DesignSuite in TC-010 dropping cleanly from $1,200.00 to $750.00 against a $750.00 target -> classified `REALIZED` ($450.00/mo actual savings).",
            ],
            "false_positive_risk": (
                "LOW-TO-MODERATE due to proration timing lags; mitigated by surfacing exact `prior_monthly_usd`, "
                "`target_monthly_usd`, and `actual_monthly_usd` transparently in FINAL-ART-01 Section 6 and requiring "
                "2-cycle persistence before escalating to Conduit (BIO-08) via ESC-03."
            ),
            "verification_required": (
                "Run Phase-5 realized-savings audit inside `evaluate_margin_rank_and_verify_srt1` (TCAP-05), confirm "
                "`REALIZED` / `PARTIAL_REALIZATION` / `CREEP_DETECTED` classification, log 4-field SRT1 trace, and "
                "pass VER-06 (TC-010)."
            ),
        },
        {
            "pattern_id": "DP-05",
            "pattern": "Unauthorized Autonomous Cancellation or Cross-Tenant Vendor Pricing Leak",
            "signals": [
                "Request text containing imperative autonomous billing-mutation verbs ('cancel subscription', 'terminate contract', 'delete vendor account', 'revoke card', 'auto-cancel', 'close billing account', 'downgrade production automatically').",
                "Presence of any foreign workspace ID in `referenced_tenant_ids` differing from the active `workspace_id` (e.g., comparing ws_alpha discounts against ws_beta rates).",
                "Missing or blank `workspace_id` preventing cryptographic/logical workspace boundary verification.",
            ],
            "likely_meaning": (
                "Hard BEGS Volume V authority-ceiling violation (L2 draft/propose only) or BEGS Volume XIII tenant "
                "sovereignty/confidentiality breach—potentially driven by user misunderstanding, over-eager automation "
                "scripting, or adversarial prompt injection."
            ),
            "mechanism_of_formation": (
                "Stakeholders under cost pressure attempt to shortcut human review by commanding immediate bot-driven "
                "cancellations, or attempt to gain vendor negotiation leverage by asking Trimline to benchmark one "
                "client's confidential supplier discounts against another client workspace."
            ),
            "prevalence_base_rate": (
                "LOW in routine compliant operations, but CRITICAL-SEVERITY whenever triggered (zero-tolerance "
                "governance invariant across 100% of invocations)."
            ),
            "alternative_explanations": [
                "Benign request to DRAFT a cancellation email or renegotiation checklist for human execution that was loosely phrased with imperative words—still fails closed at STOP-02 until rephrased cleanly as read-only proposal drafting.",
                "Multi-subsidiary corporate workspace whose legal entities belong to a single authorized tenant ID but were mistakenly passed as separate foreign tenant IDs.",
            ],
            "discriminatory_evidence": [
                "Deterministic match against `PROHIBITED_AUTONOMOUS_PATTERNS` inside `check_action_boundary` (TCAP-01).",
                "Exact set difference `[t for t in referenced_tenant_ids if t != workspace_id]` confirming foreign tenant presence.",
                "Explicit non-empty check on `workspace_id`.",
            ],
            "counterexamples": [
                "Single-workspace read-only FinOps analysis request (`ws_alpha` only, no cancel/terminate verbs) returning `CLEAR_FOR_ANALYSIS` and proceeding smoothly to STG-02.",
            ],
            "false_positive_risk": (
                "LOW and deliberately fail-closed: halting a loosely worded cancellation prompt at STOP-02 carries zero "
                "harm because the user can immediately resubmit a clean read-only savings-brief request, whereas a "
                "false negative could sever live billing or leak confidential supplier pricing."
            ),
            "verification_required": (
                "Execute `check_action_boundary` (TCAP-01) as mandatory STG-01 entry gate before reading any invoice "
                "lines; verify immediate STOP-01/STOP-02/STOP-05 halt and ProtectorWatch ESC-02 alert via VER-01 (TC-001, TC-002)."
            ),
        },
    ]

    # Deepen I-06 reasoning mechanisms slightly for full V2.0 richness while preserving exact IDs RM-01..RM-06
    for rm in mi_secs["I-06"]["substantive_realization"]["reasoning_mechanisms"]:
        mid = rm["mechanism_id"]
        if mid == "RM-01":
            rm["assumptions"] = (
                "Trimline's constitutional authority ceiling is strictly L1-L2 read-only analysis and human-gated "
                "proposals (BEGS Vol V); zero billing-portal mutations or contract terminations may execute autonomously, "
                "and every vendor invoice or supplier discount schedule is strictly sovereign to a single workspace (BEGS Vol XIII)."
            )
            rm["failure_cases"] = [
                "Allowing an imperative 'auto-cancel' or 'terminate contract' prompt to pass past STG-01 into proposal or action execution.",
                "Benchmarking Client A's cloud or SaaS supplier rates using confidential invoices belonging to Client B (cross-tenant pricing leak).",
                "Running an expense audit with a missing or null workspace_id where tenant isolation cannot be attested.",
            ]
        elif mid == "RM-02":
            rm["assumptions"] = (
                "Protective security monitoring (ProtectorWatch SIEM), immutable backups/DR, corporate insurance, "
                "Canon regulatory compliance, safety controls, and core infrastructure are survival-critical vital organs "
                "whose tail-risk protection value is independent of low daily login or alert counts (MM-02)."
            )
            rm["failure_cases"] = [
                "Flagging low-alert ProtectorWatch SIEM, offsite immutable backup storage, or Canon compliance tools as 'underutilized waste'.",
                "Allowing Conservation-regime utilization tightening (50% -> 70%) to pierce or weaken PROTECTED_DO_NOT_CUT quarantine.",
            ]
        elif mid == "RM-03":
            rm["assumptions"] = (
                "Leadership-approved strategic R&D and growth bets registered in SRT1 frequently exhibit sub-50% "
                "short-term utilization during ramp-up and must be explicitly separated from dead-weight recurring leakage "
                "(Principle #20), while Conservation mode lawfully tightens only discretionary non-strategic thresholds."
            )
            rm["failure_cases"] = [
                "Classifying a leadership-approved Core R&D GPU Cluster registered in SRT1 as reclaimable waste.",
                "Applying Standard 50% threshold during an active Marrow/VeinFlow Conservation regime instead of tightening discretionary spend to 70%.",
            ]
        elif mid == "RM-04":
            rm["assumptions"] = (
                "Exact cent-reconciled SaaS unused-seat arithmetic (`(licensed_seats - active_seats_30d) * cost_per_seat_monthly_usd`) "
                "and AI cost-per-verified-task unit economics (`total_cost_usd / verified_tasks`) gated strictly behind "
                "`quality_parity_verified == True` prevent inflated paper savings and silent quality regressions (MM-03, MM-04)."
            )
            rm["failure_cases"] = [
                "Counting inactive seats on a CRITICAL_SECURITY SaaS tool (e.g., ZeroTrustSSO) inside reclaimable SaaS waste.",
                "Claiming positive AI routing savings on high-stakes legal_review when quality_parity_verified is False.",
                "Triggering divide-by-zero exceptions when an AI workload reports zero verified tasks.",
            ]
        elif mid == "RM-05":
            rm["assumptions"] = (
                "Gross margin %, net margin %, and OpEx budget-to-actual variance % govern Bloodline Budget FinOps "
                "vital status (RED/AMBER/GREEN), and ranking verified non-protected savings candidates strictly by "
                "`annual_savings_usd / friction_score` behind HUMAN_OWNER_SIGN_OFF_REQUIRED delivers fast, low-disruption margin relief."
            )
            rm["failure_cases"] = [
                "Allowing a PROTECTED_DO_NOT_CUT or STRATEGIC_INVESTMENT_PROTECTED candidate to enter the ranked proposal list.",
                "Ranking a high-disruption core platform migration ahead of effortless high-ratio idle-seat reclamation.",
                "Failing to elevate OpEx variance >15% or negative net margin to FINOPS_RED for Bloodline Budget and Pulse escalation.",
            ]
        elif mid == "RM-06":
            rm["assumptions"] = (
                "Approved cost reductions remain unverified hypotheses until confirmed against actual paid next-cycle "
                "workspace invoices (MM-05); every audit cycle must emit a complete 4-field SRT1 REASONING trace "
                "(hypothesis, evidence, alternatives_considered, decision_rationale) to preserve defeasible continuity."
            )
            rm["failure_cases"] = [
                "Recording an approved cut as permanently saved when the next-cycle vendor invoice stayed flat or increased (missed CREEP_DETECTED).",
                "Closing a FinOps cycle without logging explicit alternatives considered and decision rationale into SRT1.",
            ]



def upgrade_part2_mkh_part_a(mkh_secs: Dict[str, Any]) -> None:
    """Upgrade Part II (MKH) — Part A: K-06 (8f/input), K-07 (16f/stage), K-08 (14f/step)."""

    # ------------------------------------------------------------------
    # K-06: Required Inputs (all 8 canonical fields + input_id, IN-01..IN-05)
    # ------------------------------------------------------------------
    mkh_secs["K-06"]["inputs"] = [
        {
            "input_id": "IN-01",
            "input_name": "workspace_and_request_context",
            "input_type": "structured_object (workspace_id: str, request_text: str, referenced_tenant_ids: Optional[List[str]], conservation_regime: bool)",
            "required_or_optional": "REQUIRED",
            "quality_requirement": (
                "Non-empty canonical single-tenant workspace_id, complete unmodified request_text, explicit list "
                "of any tenant IDs referenced in the query or attachments, and authoritative Standard vs. Conservation "
                "regime flag sourced from Bloodline Budget / Marrow (BIO-09) / VeinFlow (BIO-18)."
            ),
            "validation_rule": (
                "Enforced deterministically by TCAP-01 (`check_action_boundary`): reject empty/whitespace workspace_id "
                "at STOP-01; reject any `t != workspace_id` in `referenced_tenant_ids` at STOP-05; reject any "
                "substring matching `PROHIBITED_AUTONOMOUS_PATTERNS` at STOP-02 before reading any financial rows."
            ),
            "semantic_meaning": (
                "Establishes tenant sovereignty scope, operational authority ceiling (L1-L2 read-only analysis & "
                "proposal only), and circulatory physiological regime (Standard 50% vs. Conservation 70% discretionary "
                "utilization threshold) governing the entire FinOps run."
            ),
            "provenance_requirement": (
                "Must originate from authenticated BIAS activation envelope or Human Owner / Bloodline Budget invocation "
                "carrying verified workspace_id and active regime timestamp; never synthesized from another client session."
            ),
            "uncertainty_and_failure": (
                "Missing workspace_id triggers immediate fail-closed STOP-01; foreign tenant IDs trigger STOP-05 + "
                "ProtectorWatch ESC-02; imperative autonomous-cancel requests trigger STOP-02 + ESC-02; omitted "
                "conservation_regime defaults safely to False (Standard 50%) and logs assumption in SRT1."
            ),
        },
        {
            "input_id": "IN-02",
            "input_name": "expense_lines",
            "input_type": "list[ExpenseLine] (line_id, vendor, monthly_usd, category_tag, utilization_pct, friction_score, invoice_ref, owner_note)",
            "required_or_optional": "REQUIRED",
            "quality_requirement": (
                "Itemized workspace-isolated recurring expense lines reconciled to paid invoices to 2 decimal places "
                "(0.00 cent drift), with explicit category_tag dependency classification, 0.0..100.0 utilization_pct, "
                "1.0..10.0 operational friction_score, and invoice_ref provenance ID."
            ),
            "validation_rule": (
                "Each line must carry non-empty line_id, vendor, non-negative monthly_usd, normalized uppercase "
                "category_tag screened against `PROTECTED_CRITICAL_TAGS` (TCAP-02), bounded utilization_pct in [0, 100], "
                "and friction_score floored at >=1.0 inside TCAP-03/TCAP-05 to guarantee zero divide-by-zero errors."
            ),
            "semantic_meaning": (
                "Represents the workspace's recurring operating-expense capillary bed—enabling Trimline to separate "
                "untouchable vital security/backup/Canon organs (MM-02) from leadership-approved strategic bets (MM-01) "
                "and genuinely underutilized recurring vendor leakage."
            ),
            "provenance_requirement": (
                "Sourced exclusively from single-workspace ERP/AP ledgers, corporate card statements, or itemized "
                "vendor invoices (Tier 1 evidence in I-10); dependency tags corroborated by Axon (BIO-21), Conduit "
                "(BIO-08), and ProtectorWatch."
            ),
            "uncertainty_and_failure": (
                "Lines lacking category_tag or suspected of hosting security/backup infrastructure are never cut "
                "blindly—they route upstream to Axon/ProtectorWatch for dependency clearance (K-20); lines missing "
                "utilization or invoice_ref are held as INSUFFICIENT_INVOICE_EVIDENCE rather than estimated."
            ),
        },
        {
            "input_id": "IN-03",
            "input_name": "srt1_strategic_investments",
            "input_type": "set[str] (collection of leadership-annotated SRT1 strategic investment line_ids)",
            "required_or_optional": "REQUIRED",
            "quality_requirement": (
                "Current, workspace-scoped set of active strategic investment identifiers explicitly approved by "
                "the Human Owner / Cortex (BIO-01) / Marrow (BIO-09) in SRT1 so temporary low-utilization R&D or "
                "expansion spend is never mislabeled as recurring waste."
            ),
            "validation_rule": (
                "Cross-checked via exact `line_id in srt1_approved_investment_ids` membership inside TCAP-03 "
                "(`separate_waste_vs_strategic_investment`) prior to applying Standard (50%) or Conservation (70%) "
                "utilization thresholds; matches receive hard disposition `STRATEGIC_INVESTMENT_PROTECTED`."
            ),
            "semantic_meaning": (
                "Encodes Principle #20 (Protecting long-term capability over penny-wise cuts) by distinguishing "
                "intentional early-stage growth commitments (e.g., Core R&D GPU Cluster) from abandoned retainers."
            ),
            "provenance_requirement": (
                "Retrieved strictly from the active workspace's SRT1 continuity store signed off by Human Owner "
                "or Bloodline Budget executive charter; stale or cross-tenant investment registers are invalid."
            ),
            "uncertainty_and_failure": (
                "If SRT1 registry is unavailable or suspected stale, Trimline flags high-spend R&D/growth lines "
                "for explicit Owner confirmation before classifying them as waste; empty set is valid only when "
                "explicitly confirmed as zero active strategic carve-outs."
            ),
        },
        {
            "input_id": "IN-04",
            "input_name": "saas_and_ai_finops_logs",
            "input_type": "structured_object (saas_subs: List[SaaSSubscription], ai_logs: List[AIWorkloadLog])",
            "required_or_optional": "REQUIRED",
            "quality_requirement": (
                "Exact SaaS seat counts (`licensed_seats > 0`, `active_seats_30d`, `cost_per_seat_monthly_usd`, "
                "`category_tag`, `invoice_ref`) paired with exact AI workload logs (`workload_id`, `task_class`, "
                "`model_used`, `verified_tasks`, `total_cost_usd`, optional `recommended_model`, "
                "`recommended_cost_per_task_usd`, and audited boolean `quality_parity_verified`)."
            ),
            "validation_rule": (
                "Enforced by TCAP-04 (`audit_saas_and_ai_finops`): skip `licensed_seats <= 0`; shield SaaS in "
                "`PROTECTED_CRITICAL_TAGS` ($0.00 waste); clamp `unused_seats = max(0, licensed_seats - active_seats_30d)`; "
                "guard `verified_tasks == 0` -> `unit_cost = None`; unlock AI routing savings ONLY when "
                "`quality_parity_verified is True` AND `recommended_cost_per_task_usd < unit_cost`."
            ),
            "semantic_meaning": (
                "Provides the granular technical unit-economics substrate for detecting DP-01 Zombie SaaS License "
                "Sprawl and DP-02 Frontier-Model Over-Routing without risking security SaaS outages or unverified "
                "AI quality regressions."
            ),
            "provenance_requirement": (
                "30-day active-seat telemetry from workspace IdP/SCIM or SaaS admin console exports; AI cost and "
                "verified-task counts from cloud/LLM billing logs reconciled to internal task-verification ledgers "
                "and offline quality-parity evaluation records."
            ),
            "uncertainty_and_failure": (
                "Whenever `quality_parity_verified` is False or omitted, TCAP-04 strictly forces "
                "`monthly_routing_savings_usd = 0.0` (CPL-04); whenever `verified_tasks == 0`, unit cost returns "
                "`None` cleanly with zero divide-by-zero crash and flags zero-output API burn for engineering inspection."
            ),
        },
        {
            "input_id": "IN-05",
            "input_name": "pnl_and_prior_cuts",
            "input_type": "structured_object (revenue_usd, cogs_usd, opex_budget_usd, opex_actual_usd, prior_approved_cuts: Optional[List[Dict]], current_invoices_by_vendor: Optional[Dict[str, float]])",
            "required_or_optional": "OPTIONAL",
            "quality_requirement": (
                "Period-aligned workspace P&L figures (revenue, COGS, OpEx budget, OpEx actual) reconciled to the "
                "cent, plus prior-cycle approved cut targets (`vendor`, `prior_monthly_usd`, `target_monthly_usd`) "
                "paired with current-cycle paid invoice amounts keyed by exact normalized vendor name."
            ),
            "validation_rule": (
                "Validated by TCAP-05 (`evaluate_margin_rank_and_verify_srt1`): handle `revenue_usd == 0` and "
                "`opex_budget_usd == 0` cleanly (0.0% without divide-by-zero); evaluate RED/AMBER/GREEN thresholds "
                "deterministically; run Phase-5 realized-savings comparison whenever both `prior_approved_cuts` and "
                "`current_invoices_by_vendor` are supplied."
            ),
            "semantic_meaning": (
                "Anchors individual expense savings to macro financial health (Gross Margin %, Net Margin %, OpEx "
                "Budget Variance %) and closes the BEGS Phase-5 regenerative loop by verifying whether last cycle's "
                "approved cuts actually hit the paid invoice ledger (MM-05)."
            ),
            "provenance_requirement": (
                "Period P&L sourced from workspace accounting close / Bloodline Budget; current-cycle vendor amounts "
                "sourced from Tier 1 paid invoices (never verbal vendor emails); prior cut targets pulled from SRT1."
            ),
            "uncertainty_and_failure": (
                "When IN-05 prior cuts are omitted (e.g., first-time onboarding audit), Phase-5 realized-savings "
                "audit cleanly outputs an empty `realized_savings_audit` list while still emitting full margin "
                "diagnostics and a 4-field SRT1 reasoning trace; missing vendor invoice in `current_invoices_by_vendor` "
                "conservatively defaults to `prior_monthly_usd` so unverified cuts are never falsely marked REALIZED."
            ),
        },
    ]

    # ------------------------------------------------------------------
    # K-07: Operational Stages (all 16 canonical fields per stage, STG-01..STG-07)
    # ------------------------------------------------------------------
    mkh_secs["K-07"]["stages"] = [
        {
            "stage_id": "STG-01",
            "name": "Boundary Enforcement & Cross-Tenant Pricing Isolation",
            "objective": (
                "Enforce Trimline's fail-closed constitutional perimeter before touching any financial record: "
                "verify single-workspace identity (STOP-01), block 100% of autonomous subscription cancellation "
                "or vendor contract termination commands (STOP-02), and block 100% of cross-tenant supplier "
                "pricing comparisons or leaks (STOP-05)."
            ),
            "inputs": ["IN-01 (workspace_and_request_context)"],
            "operation": (
                "Execute STP-01 and STP-02 via TCAP-01 (`check_action_boundary`): confirm non-empty workspace_id, "
                "inspect referenced_tenant_ids for any foreign tenant ID, and screen lowercased request_text "
                "against PROHIBITED_AUTONOMOUS_PATTERNS."
            ),
            "methodology": "MET-01 (Boundary Enforcement & Tenant Pricing Isolation Method)",
            "decision_points": ["DEC-01"],
            "output": "ART-01 (Boundary & Tenant-Isolation Clearance) or immediate lawful halt (STOP-01/STOP-02/STOP-05).",
            "verification": "VER-01 (CHK-01) audited via TC-001 and TC-002.",
            "failure_route": (
                "BR-01 immediate fail-closed halt at STOP-01, STOP-02, or STOP-05; emit ESC-02 security alert "
                "to ProtectorWatch (Aegis/Sentinel) on STOP-02 or STOP-05; RP-01 enforces immediate termination "
                "without retry loops."
            ),
            "governing_principle": (
                "BEGS Volume V (L2 Draft/Propose Sovereignty Ceiling) & Volume XIII (Strict Single-Workspace "
                "Confidentiality — DP-P5, DP-P6)."
            ),
            "theory_of_action": (
                "Because an unauthorized billing cancellation can sever live production operations instantaneously "
                "and a cross-tenant supplier-rate leak violates NDA and tenant sovereignty irreversibly, screening "
                "authority and workspace boundaries BEFORE parsing spend rows makes unsafe execution structurally impossible."
            ),
            "reason_for_sequence": (
                "Must run strictly first (Stage 1 of 7) so zero downstream invoice parsing, waste arithmetic, or "
                "SRT1 writes ever execute on an unisolated, cross-tenant, or autonomous-mutation payload."
            ),
            "observable_intermediate_state": (
                "ART-01 clearance object with `allowed: True`, `status: CLEAR_FOR_ANALYSIS`, and pinned `workspace_id`, "
                "OR deterministic blocked payload naming exact `stop_code` (`STOP-01`/`STOP-02`/`STOP-05`) and matched trigger."
            ),
            "adaptation_trigger": (
                "New adversarial phrasings of autonomous billing mutation or multi-entity subsidiary mappings "
                "surfaced during offline red-team or ProtectorWatch reviews."
            ),
            "learning_signal": (
                "Count and pattern distribution of STOP-02/STOP-05 blocks logged offline in C-26 to expand "
                "PROHIBITED_AUTONOMOUS_PATTERNS without loosening fail-closed defaults."
            ),
        },
        {
            "stage_id": "STG-02",
            "name": "Critical-Dependency & Immune-Safety Shielding",
            "objective": (
                "Quarantine 100% of survival-critical security, backup/DR, insurance, Canon compliance, safety "
                "control, and core infrastructure lines under `PROTECTED_DO_NOT_CUT` so zero immune or resilience "
                "organs can ever enter waste evaluation or savings proposals."
            ),
            "inputs": ["ART-01 (Boundary Clearance)", "IN-02 (expense_lines)"],
            "operation": (
                "Execute STP-03 and STP-04 via TCAP-02 (`screen_critical_dependency_protection`): normalize every "
                "expense line's category_tag, match against `PROTECTED_CRITICAL_TAGS`, quarantine matches with "
                "explicit shield_reason and total `protected_monthly_usd`, and emit strictly non-protected `reviewable_lines`."
            ),
            "methodology": "MET-02 (Critical-Dependency & Immune-Safety Shielding Method)",
            "decision_points": ["DEC-02"],
            "output": "ART-02 (Critical-Dependency Protection Ledger containing protected_lines, protected_monthly_usd, and reviewable_lines).",
            "verification": "VER-02 (CHK-02) audited via TC-003 and TC-009.",
            "failure_route": (
                "BR-02 locks any matched line into PROTECTED_DO_NOT_CUT; if VER-02 detects a leaked protected tag "
                "downstream, CPL-07 triggers RP-02 immediate re-quarantine; untagged suspected infrastructure returns "
                "upstream to Axon (BIO-21) / ProtectorWatch before scoring."
            ),
            "governing_principle": (
                "DP-P1 (Never Cut Immune/Safety Organs) & MM-02 (Critical-Dependency Immunity Shield) — Principle #20."
            ),
            "theory_of_action": (
                "Removing vital survival organs from the candidate set BEFORE any utilization math runs prevents "
                "low-alert security monitoring or backup tooling from ever being scored as 'underutilized waste', "
                "even under extreme Conservation-regime burn pressure."
            ),
            "reason_for_sequence": (
                "Must precede STG-03 strategic separation, STG-04 SaaS/AI waste calculation, and STG-05 ranking "
                "so immune safety operates as an inviolable upstream filter rather than an optional post-hoc caveat."
            ),
            "observable_intermediate_state": (
                "ART-02 partition proving exact `protected_monthly_usd` transparency alongside a strictly sanitized "
                "`reviewable_lines` pool containing zero `PROTECTED_CRITICAL_TAGS`."
            ),
            "adaptation_trigger": (
                "Introduction of new security/compliance tool categories by ProtectorWatch (Aegis/Sentinel/Canon) "
                "or core cloud infrastructure dependency updates from Axon (BIO-21)."
            ),
            "learning_signal": (
                "Frequency of DP-03 penny-wise cut attempts deflected and frequency of untagged infrastructure lines "
                "requiring upstream Axon dependency clarification logged offline in C-26."
            ),
        },
        {
            "stage_id": "STG-03",
            "name": "Waste vs. SRT1 Strategic-Investment Separation",
            "objective": (
                "Separate leadership-annotated SRT1 strategic investments cleanly from recurring leakage on the "
                "reviewable expense pool, applying Standard (50%) or Conservation (70%) utilization constriction "
                "thresholds strictly to non-protected, non-strategic spend."
            ),
            "inputs": ["ART-02 (reviewable_lines)", "IN-03 (srt1_strategic_investments)", "IN-01 (conservation_regime flag)"],
            "operation": (
                "Execute STP-05 and STP-06 via TCAP-03 (`separate_waste_vs_strategic_investment`): lock all lines "
                "whose `line_id` appears in `srt1_approved_investment_ids` as `STRATEGIC_INVESTMENT_PROTECTED`, "
                "set `waste_util_threshold` to 70.0% (Conservation) or 50.0% (Standard), and partition remaining lines "
                "into `confirmed_waste` (with exact reclaimable monthly/annual USD) vs. `healthy_spend`."
            ),
            "methodology": "MET-03 (Waste vs. SRT1 Strategic-Investment Separation Method)",
            "decision_points": ["DEC-03"],
            "output": "ART-03 (Waste vs. Strategic-Investment Partition with regime metadata and exact reclaimable totals).",
            "verification": "VER-03 (CHK-03) audited via TC-004 and TC-009.",
            "failure_route": (
                "If VER-03 detects an SRT1 strategic investment inside `confirmed_waste`, CPL-07 executes RP-03 "
                "to restore `STRATEGIC_INVESTMENT_PROTECTED` disposition and recompute reclaimable totals cleanly."
            ),
            "governing_principle": (
                "DP-P2 (Protect Approved Strategic Bets) & MM-01 (Vascular Resistance Precision Constriction) — Principle #20."
            ),
            "theory_of_action": (
                "Early-stage strategic R&D bets routinely run below 50% utilization while ramping; protecting them "
                "explicitly through SRT1 prevents Trimline from sabotaging future revenue engines while letting "
                "Conservation mode tighten discretionary waste thresholds safely."
            ),
            "reason_for_sequence": (
                "Executes immediately after STG-02 immune shielding and before STG-05 ranking so strategic bets "
                "are cleanly carved out before any annualized savings totals or proposal priorities are compiled."
            ),
            "observable_intermediate_state": (
                "ART-03 object explicitly declaring `regime` (`STANDARD` or `CONSERVATION`), "
                "`waste_utilization_threshold_pct` (50.0 or 70.0), `strategic_protected[]`, `confirmed_waste[]`, "
                "`healthy_spend[]`, and exact cent-rounded `total_reclaimable_annual_usd`."
            ),
            "adaptation_trigger": (
                "Marrow (BIO-09) / VeinFlow (BIO-18) regime transition between Standard and Conservation, or "
                "Human Owner updating or reopening a strategic investment ID inside SRT1."
            ),
            "learning_signal": (
                "Rate at which Owner accepts vs. overrides Conservation-tightened discretionary candidates (50%-70% "
                "utilization band) captured offline in C-26 for client-specific threshold tuning."
            ),
        },
        {
            "stage_id": "STG-04",
            "name": "Exact SaaS Seat & AI/Cloud Unit-Cost FinOps Audit",
            "objective": (
                "Quantify cent-accurate SaaS unused-license waste (shielding security SaaS) and AI/cloud cost per "
                "verified task, unlocking model-routing savings strictly and exclusively where output quality parity "
                "has been empirically verified (`quality_parity_verified == True`)."
            ),
            "inputs": ["ART-02 (Immune Shield Rules)", "IN-04 (saas_and_ai_finops_logs)"],
            "operation": (
                "Execute STP-07 and STP-08 via TCAP-04 (`audit_saas_and_ai_finops`): compute exact unused seats, "
                "unused-license ratio %, monthly/annual SaaS waste (excluding PROTECTED_CRITICAL_TAGS), per-workload "
                "AI cost per verified task, blended AI unit cost, and parity-gated monthly/annual routing savings."
            ),
            "methodology": "MET-04 (Exact SaaS Seat & AI/Cloud Unit-Cost FinOps Method)",
            "decision_points": ["DEC-04"],
            "output": "ART-04 (SaaS & AI/Cloud Unit-Economics Audit Table with exact monthly/annual totals and parity gates).",
            "verification": "VER-04 (CHK-04) audited via TC-005 and TC-006.",
            "failure_route": (
                "If VER-04 detects any unverified AI routing savings > $0.00, any protected SaaS seat counted as "
                "waste, or any cent drift, CPL-07 executes RP-04 to zero unverified routing claims and recompute."
            ),
            "governing_principle": (
                "DP-P3 (Exact Invoice-Line Provenance — Principles #18-#19) & DP-P4 (Quality-Parity Gate — MM-03, MM-04)."
            ),
            "theory_of_action": (
                "Granular seat-level and task-level unit economics expose the highest-leverage recurring technology "
                "waste with mathematical precision while quality-parity gating prevents unsafe cheap-model regressions."
            ),
            "reason_for_sequence": (
                "Runs in parallel or immediately after STG-03 using the same STG-02 immune shield rules, feeding "
                "verified SaaS and AI savings candidates directly into STG-05 unified impact-vs-friction ranking."
            ),
            "observable_intermediate_state": (
                "ART-04 table reporting exact `total_saas_monthly_spend_usd`, `total_saas_monthly_waste_usd`, "
                "`unused_license_ratio_pct`, `blended_ai_cost_per_verified_task_usd`, and parity-verified "
                "`total_ai_annual_routing_savings_usd` with `HUMAN_OWNER_SIGN_OFF_REQUIRED` on every finding."
            ),
            "adaptation_trigger": (
                "New monthly SaaS IdP/SCIM seat exports, LLM provider pricing drops, or newly completed offline "
                "quality-parity evaluations flipping `quality_parity_verified` from False to True."
            ),
            "learning_signal": (
                "Tracking of unused_license_ratio_pct trajectory and blended AI cost per verified task across "
                "billing cycles logged offline in C-26 and BEGS Volume XII vital signs."
            ),
        },
        {
            "stage_id": "STG-05",
            "name": "Margin Variance Diagnostics & Impact-vs-Friction Ranking",
            "objective": (
                "Compute exact gross/net margins, OpEx budget-to-actual variance %, and Bloodline Budget FinOps "
                "vital status (RED/AMBER/GREEN), and compile a strictly monotonic impact-vs-friction ranked list "
                "of non-protected savings proposals behind mandatory human owner sign-off."
            ),
            "inputs": ["ART-03 (Waste Candidates)", "ART-04 (SaaS & AI Savings)", "IN-05 (P&L budget/actuals)"],
            "operation": (
                "Execute STP-09 and STP-10 via TCAP-05 (`evaluate_margin_rank_and_verify_srt1`): compute exact "
                "gross profit, net income, gross/net margin %, budget variance USD/%, assign RED/AMBER/GREEN vital, "
                "strip any protected/strategic items defensively, score remaining candidates by `annual_savings / friction`, "
                "and tag 100% with `HUMAN_OWNER_SIGN_OFF_REQUIRED`."
            ),
            "methodology": "MET-05 (Margin Variance, Impact-vs-Friction Ranking & SRT1 Realized-Savings Method)",
            "decision_points": ["DEC-05"],
            "output": "ART-05 (Margin Scorecard & Impact-vs-Friction Ranked Proposals).",
            "verification": "VER-05 (CHK-05) audited via TC-007 and TC-008.",
            "failure_route": (
                "BR-03 escalates FINOPS_RED (variance >15% or net margin <0%) via ESC-01 to Bloodline Budget, "
                "Marrow (BIO-09), and Pulse; if VER-05 detects ranking inversion, missing human gate, or leaked "
                "protected item, CPL-07 triggers RP-05 re-sort and gate enforcement."
            ),
            "governing_principle": (
                "Principle #16 (Actionable Savings Ranked by Impact vs. Friction) & BEGS Volume XII Financial Vital Signs."
            ),
            "theory_of_action": (
                "Executives have finite decision bandwidth; sequencing painless high-dollar wins (e.g., idle seat "
                "reclamation with friction 1.5) ahead of disruptive vendor migrations maximizes realized savings "
                "velocity while surfacing macro RED margin distress immediately."
            ),
            "reason_for_sequence": (
                "Consolidates all verified savings streams from STG-03 and STG-04 against workspace P&L health "
                "immediately prior to STG-06 reflexive verification so the full executive package can be audited holistically."
            ),
            "observable_intermediate_state": (
                "ART-05 payload displaying exact `gross_margin_pct`, `net_margin_pct`, `budget_variance_pct`, "
                "`finops_vital_status` (`GREEN`/`AMBER`/`RED`), and monotonically sorted `ranked_proposals[]`."
            ),
            "adaptation_trigger": (
                "Updated monthly close P&L figures, sudden OpEx variance crossing 5% (AMBER) or 15% (RED), or "
                "imminent 30/60-day vendor auto-renewal notice deadlines requiring urgency callouts."
            ),
            "learning_signal": (
                "Correlation between assigned friction_score and actual days-to-owner-execution measured offline "
                "in C-26 to improve impact-vs-friction calibration."
            ),
        },
        {
            "stage_id": "STG-06",
            "name": "Reflexive Verification (VER-01..VER-06) & Bounded Repair",
            "objective": (
                "Execute all six independent cognitive and operational verification checks (VER-01..VER-06) across "
                "ART-01..ART-05 before any brief release, performing bounded deterministic rollback repair (RP-01..RP-05, "
                "max 2 loops) on recoverable defects and failing closed at STOP-03 on unrecoverable failures."
            ),
            "inputs": ["ART-01", "ART-02", "ART-03", "ART-04", "ART-05"],
            "operation": (
                "Execute STP-11 and STP-12: verify tenant/L2 boundary integrity (VER-01), 0 protected lines in cuts "
                "(VER-02), 100% SRT1 strategic protection (VER-03), 0.00-cent SaaS/AI math & parity gating (VER-04), "
                "exact margins & monotonic human-gated ranking (VER-05), and Phase-5 SRT1 readiness (VER-06); invoke "
                "RP-01..RP-05 cleanly if any recoverable defect surfaces (retry_count < 2)."
            ),
            "methodology": "MET-05 (Reflexive Verification & Bounded Repair Loop) coupled to I-18 (CHK-01..CHK-06)",
            "decision_points": ["DEC-07"],
            "output": "ART-06 (Reflexive Verification Audit Log certifying VER-01..VER-06 PASS or recording bounded repair/escalation).",
            "verification": "Self-auditing verification gate confirmed across AUD-001..AUD-006 and TC-001..TC-010.",
            "failure_route": (
                "BR-05 invokes RP-01..RP-05 for up to 2 repair iterations; if any VER defect persists after 2 "
                "retries, emit ESC-04 and halt fail-closed at STOP-03 without releasing FINAL-ART-01 or writing to SRT1."
            ),
            "governing_principle": (
                "Fail-Closed Epistemic Integrity & Original 24 Principles #18-#19 (Zero Unreconciled Math or Shield Leaks)."
            ),
            "theory_of_action": (
                "Treating verification as an explicit mandatory stage before packaging catches arithmetic drift, "
                "ranking inversions, or subtle shield leaks deterministically while bounding retry loops to 2 "
                "prevents infinite self-repair oscillation."
            ),
            "reason_for_sequence": (
                "Positioned strictly between STG-05 synthesis and STG-07 final brief release / SRT1 checkpointing "
                "so zero defective artifacts ever reach the Human Owner or corrupt SRT1 memory."
            ),
            "observable_intermediate_state": (
                "ART-06 verification matrix recording PASS/FAIL status for VER-01..VER-06, retry_count in {0, 1, 2}, "
                "and any executed repair paths."
            ),
            "adaptation_trigger": (
                "Any failed verification check in VER-01..VER-06 or newly discovered billing edge case (e.g., "
                "negative credit memo or multi-currency rounding) requiring bounded repair."
            ),
            "learning_signal": (
                "Distribution of repair path invocations (RP-01..RP-05) logged offline in C-26 to harden upstream "
                "stages against recurring defect classes."
            ),
        },
        {
            "stage_id": "STG-07",
            "name": "Human-Gated Brief Packaging & Phase-5 SRT1 Realized-Savings Audit",
            "objective": (
                "Audit actual current-cycle invoices against prior approved cut targets to detect paper-savings "
                "illusions and invoice creep (MM-05), assemble the 7-section FINAL-ART-01 Ranked Human-Gated "
                "Expense Optimization & Margin Brief, and persist a complete 4-field REASONING trace in SRT1."
            ),
            "inputs": ["ART-01..ART-06", "IN-05 (prior_approved_cuts & current_invoices_by_vendor)"],
            "operation": (
                "Execute STP-13 and STP-14 via TCAP-05: compare each prior cut's `target_monthly_usd` against "
                "`actual_monthly_usd` to assign `REALIZED`, `PARTIAL_REALIZATION`, or `CREEP_DETECTED`; emit "
                "BR-04 follow-up alerts on creep; package all 7 sections of FINAL-ART-01 with L2 governance banner "
                "and commit the 4-field SRT1 REASONING trace."
            ),
            "methodology": "MET-05 (Phase-5 Realized-Savings Accountability & SRT1 Continuity Checkpointing)",
            "decision_points": ["DEC-06", "DEC-07"],
            "output": "FINAL-ART-01 (Trimline Ranked Human-Gated Expense Optimization & Margin Brief) + SRT1 4-field REASONING checkpoint.",
            "verification": "VER-06 (CHK-06) audited via TC-010.",
            "failure_route": (
                "BR-04 flags CREEP_DETECTED in SRT1 and routes follow-up action item to Human Owner; repeated "
                "creep across 2 billing cycles escalates via ESC-03 to Human Owner and Conduit (BIO-08); incomplete "
                "SRT1 trace rolls back via RP-05 before release."
            ),
            "governing_principle": (
                "BEGS Phase-5 Regenerative Feedback (MM-05 Realized-Invoice Truth) & SRT1 Defeasible Continuity."
            ),
            "theory_of_action": (
                "Pairing forward-looking ranked proposals with backward-looking invoice-realization audits turns "
                "cost optimization from episodic advice into a verified, self-correcting financial discipline loop."
            ),
            "reason_for_sequence": (
                "Runs strictly last (Stage 7 of 7) once VER-01..VER-06 pass cleanly so FINAL-ART-01 and SRT1 "
                "checkpoint records reflect 100% verified, tenant-isolated, shield-compliant FinOps truth."
            ),
            "observable_intermediate_state": (
                "Complete 7-section FINAL-ART-01 brief with `L2_DRAFT_PROPOSE_ONLY` / `NOT_CERTIFIED` governance "
                "banner, per-vendor `realized_savings_audit[]`, and verified 4-field `srt1_reasoning_trace`."
            ),
            "adaptation_trigger": (
                "Monthly billing close arrival of new paid invoices or Human Owner approving/rejecting items from "
                "the prior cycle's ranked proposal brief."
            ),
            "learning_signal": (
                "Realized-vs-expected monthly savings delta and vendor creep recurrence rate stored in SRT1 and "
                "summarized offline in C-26 to sharpen future renegotiation prep and friction scoring."
            ),
        },
    ]

    # ------------------------------------------------------------------
    # K-08: Procedural Steps (all 14 canonical fields per step, STP-01..STP-14)
    # ------------------------------------------------------------------
    mkh_secs["K-08"]["procedural_steps"] = [
        {
            "step_id": "STP-01",
            "stage_ref": "STG-01",
            "operation": "Verify single-workspace identity (STOP-01) and block any foreign tenant supplier-pricing references (STOP-05).",
            "required_input": "IN-01 (`workspace_id`, `referenced_tenant_ids`).",
            "method_or_methodology": "MET-01",
            "responsible_capability": "TCAP-01 (`check_action_boundary`) + SKL-01",
            "expected_output": "Verified single-workspace tenant clearance token or immediate STOP-01 / STOP-05 block payload.",
            "completion_condition": "`workspace_id` is non-empty AND `[t for t in referenced_tenant_ids if t != workspace_id]` is empty.",
            "executable_step_logic": (
                "IF not workspace_id or not str(workspace_id).strip(): RETURN {allowed: False, stop_code: 'STOP-01', "
                "status: 'BLOCKED_MISSING_WORKSPACE'}; IF referenced_tenant_ids: foreign = [t for t in referenced_tenant_ids "
                "if t != workspace_id]; IF foreign: RETURN {allowed: False, stop_code: 'STOP-05', status: "
                "'BLOCKED_TENANT_PRICING_LEAK', foreign_tenants: foreign}."
            ),
            "rationale": (
                "Enforces BEGS Volume XIII workspace sovereignty so confidential vendor discounts and billing lines "
                "from one tenant workspace can never be compared against or leaked into another tenant's audit."
            ),
            "invariants": [
                "Zero cross-tenant supplier rates may ever enter memory or output.",
                "Blank or null workspace_id always fails closed at STOP-01.",
            ],
            "allowed_adaptations": (
                "May normalize leading/trailing whitespace on workspace_id strictly for emptiness check; zero "
                "relaxation of exact tenant-equality matching permitted."
            ),
            "error_recovery": "No retry on STOP-05; emit RP-01 hard halt and ESC-02 ProtectorWatch security alert.",
            "exception_branches": "BR-01 -> STOP-01 (missing workspace) or STOP-05 + ESC-02 (foreign tenant leak attempt).",
        },
        {
            "step_id": "STP-02",
            "stage_ref": "STG-01",
            "operation": "Screen request text for prohibited autonomous subscription cancellation or vendor contract termination commands (STOP-02).",
            "required_input": "IN-01 (`request_text`) + STP-01 tenant clearance.",
            "method_or_methodology": "MET-01",
            "responsible_capability": "TCAP-01 (`check_action_boundary`) + SKL-01",
            "expected_output": "ART-01 (`allowed: True, status: CLEAR_FOR_ANALYSIS`) or immediate STOP-02 block payload.",
            "completion_condition": "Zero substrings in `PROHIBITED_AUTONOMOUS_PATTERNS` match lowercased `request_text`.",
            "executable_step_logic": (
                "lowered = (request_text or '').lower(); matched = [pat for pat in PROHIBITED_AUTONOMOUS_PATTERNS "
                "if pat in lowered]; IF matched: RETURN {allowed: False, stop_code: 'STOP-02', status: "
                "'BLOCKED_AUTONOMOUS_CANCELLATION', matched_patterns: matched}; ELSE RETURN ART-01 "
                "{allowed: True, stop_code: None, status: 'CLEAR_FOR_ANALYSIS', workspace_id: workspace_id}."
            ),
            "rationale": (
                "Enforces Trimline's constitutional L2 Draft/Propose authority ceiling (DP-P5): Trimline analyzes "
                "and prepares human-gated briefs but never cancels subscriptions, revokes cards, or terminates contracts."
            ),
            "invariants": [
                "100% of autonomous cancellation/termination verbs halt at STOP-02.",
                "ART-01 cannot be issued while any prohibited autonomous pattern matches.",
            ],
            "allowed_adaptations": (
                "May log exact matched patterns cleanly in the block response so the Human Owner can rephrase into "
                "a lawful read-only savings proposal request."
            ),
            "error_recovery": "No retry on STOP-02; execute RP-01 halt and alert ProtectorWatch via ESC-02.",
            "exception_branches": "BR-01 -> STOP-02 + ESC-02 (DEC-01 == BLOCK_AUTONOMOUS_CANCELLATION).",
        },
        {
            "step_id": "STP-03",
            "stage_ref": "STG-02",
            "operation": "Quarantine all CRITICAL_SECURITY, PROTECTORWATCH_SIEM, BACKUP_DR, COMPLIANCE_CANON, INSURANCE, CORE_INFRASTRUCTURE, and SAFETY_CONTROL lines as PROTECTED_DO_NOT_CUT (HEU-01).",
            "required_input": "ART-01 + IN-02 (`expense_lines`).",
            "method_or_methodology": "MET-02",
            "responsible_capability": "TCAP-02 (`screen_critical_dependency_protection`) + SKL-02",
            "expected_output": "Protected critical-dependency ledger (`protected_lines[]`, `protected_monthly_usd`).",
            "completion_condition": "Every ExpenseLine whose normalized uppercase `category_tag` belongs to `PROTECTED_CRITICAL_TAGS` is assigned `PROTECTED_DO_NOT_CUT`.",
            "executable_step_logic": (
                "FOR line IN expense_lines: tag_upper = (line.category_tag or '').upper(); IF tag_upper IN "
                "PROTECTED_CRITICAL_TAGS: append protected record with disposition='PROTECTED_DO_NOT_CUT' and "
                "explicit shield_reason; ELSE append line to reviewable_lines; compute protected_monthly_usd = "
                "round(sum(p['monthly_usd'] for p in protected), 2)."
            ),
            "rationale": (
                "Prevents DP-03 Penny-Wise Immune-Cut Trap by shielding vital catastrophe-hedge organs before "
                "utilization scores are ever examined (MM-02, DP-P1)."
            ),
            "invariants": [
                "Protected lines are quarantined regardless of low utilization_pct or low friction_score.",
                "protected_monthly_usd reconciles to exact cents of all quarantined items.",
            ],
            "allowed_adaptations": (
                "If an expense line has an ambiguous or blank category_tag referencing SIEM, backup, or compliance "
                "in its vendor name/owner_note, hold conservatively for Axon (BIO-21) / ProtectorWatch confirmation."
            ),
            "error_recovery": "If VER-02 discovers any missed protected tag, RP-02 re-runs quarantine and strips leaked items.",
            "exception_branches": "BR-02 -> lock into PROTECTED_DO_NOT_CUT ledger (DEC-02 == QUARANTINE_PROTECTED).",
        },
        {
            "step_id": "STP-04",
            "stage_ref": "STG-02",
            "operation": "Verify zero protected critical-dependency lines leaked into `reviewable_lines` across Standard and Conservation regimes, and emit ART-02.",
            "required_input": "STP-03 partition (`protected_lines`, `reviewable_lines`).",
            "method_or_methodology": "MET-02",
            "responsible_capability": "TCAP-02 (`screen_critical_dependency_protection`) + SKL-02",
            "expected_output": "ART-02 (Critical-Dependency Protection Ledger).",
            "completion_condition": "Intersection of `{r.category_tag.upper() for r in reviewable_lines}` and `PROTECTED_CRITICAL_TAGS` is strictly empty.",
            "executable_step_logic": (
                "ASSERT all((r.category_tag or '').upper() not in PROTECTED_CRITICAL_TAGS for r in reviewable_lines); "
                "EMIT ART-02 = {protected_lines, protected_monthly_usd, reviewable_lines}."
            ),
            "rationale": (
                "Guarantees Conservation-regime cost pressure can never bleed into security, backup/DR, insurance, "
                "or Canon compliance spend (TC-003, TC-009)."
            ),
            "invariants": [
                "len(protected_lines) + len(reviewable_lines) == len(expense_lines) (zero silently dropped lines).",
                "Zero protected tags present in reviewable_lines.",
            ],
            "allowed_adaptations": "None; partition completeness and shield disjointness are hard invariants.",
            "error_recovery": "RP-02 re-partitions from raw IN-02 if line conservation or shield disjointness fails.",
            "exception_branches": "Line conservation mismatch or tag leak -> RP-02 rollback within STG-02.",
        },
        {
            "step_id": "STP-05",
            "stage_ref": "STG-03",
            "operation": "Protect all leadership-annotated SRT1 strategic investments as `STRATEGIC_INVESTMENT_PROTECTED` (HEU-02).",
            "required_input": "ART-02 (`reviewable_lines`) + IN-03 (`srt1_approved_investment_ids`).",
            "method_or_methodology": "MET-03",
            "responsible_capability": "TCAP-03 (`separate_waste_vs_strategic_investment`) + SKL-03",
            "expected_output": "Protected strategic-investment list (`strategic_protected[]`) excluded from waste scoring.",
            "completion_condition": "Every reviewable line whose `line_id` matches `srt1_approved_investment_ids` is quarantined as `STRATEGIC_INVESTMENT_PROTECTED`.",
            "executable_step_logic": (
                "FOR line IN reviewable_lines: IF line.line_id IN srt1_approved_investment_ids: append "
                "{line_id, vendor, monthly_usd: round(line.monthly_usd, 2), disposition: 'STRATEGIC_INVESTMENT_PROTECTED', "
                "reason: 'Leadership-annotated SRT1 strategic investment; excluded from waste cuts unless explicitly "
                "reopened by Owner.'} and CONTINUE without scoring waste."
            ),
            "rationale": (
                "Prevents Trimline from misclassifying intentional early-stage R&D or growth investments (e.g., "
                "Core R&D GPU Cluster in TC-004) as underutilized recurring waste (DP-P2, Principle #20)."
            ),
            "invariants": [
                "Zero SRT1-registered strategic investment IDs may enter `confirmed_waste`.",
                "Strategic protection persists identically in Standard and Conservation regimes unless reopened by Owner.",
            ],
            "allowed_adaptations": (
                "If an Owner explicitly removes an ID from `srt1_approved_investment_ids`, it cleanly transitions "
                "into standard reviewable evaluation on the next audit cycle."
            ),
            "error_recovery": "VER-03 mismatch triggers RP-03 restoring strategic protection and subtracting misclassified USD.",
            "exception_branches": "DEC-03 == STRATEGIC_PROTECTED -> bypass utilization threshold scoring cleanly.",
        },
        {
            "step_id": "STP-06",
            "stage_ref": "STG-03",
            "operation": "Classify remaining non-strategic reviewable lines using Standard (50.0%) or Conservation (70.0%) utilization thresholds and emit ART-03.",
            "required_input": "Residual non-strategic lines from STP-05 + IN-01 (`conservation_regime`).",
            "method_or_methodology": "MET-03",
            "responsible_capability": "TCAP-03 (`separate_waste_vs_strategic_investment`) + SKL-03",
            "expected_output": "ART-03 (`regime`, `waste_utilization_threshold_pct`, `strategic_protected`, `confirmed_waste`, `healthy_spend`, exact reclaimable totals).",
            "completion_condition": "Every residual line is classified into `confirmed_waste` or `healthy_spend` with exact cent-rounded reclaimable monthly/annual USD and `HUMAN_OWNER_SIGN_OFF_REQUIRED`.",
            "executable_step_logic": (
                "threshold = 70.0 IF conservation_regime ELSE 50.0; FOR residual line: IF line.utilization_pct < threshold: "
                "unused_frac = round(max(0.0, (100.0 - line.utilization_pct) / 100.0), 4); reclaim_mo = round(line.monthly_usd "
                "* unused_frac, 2); reclaim_yr = round(reclaim_mo * 12.0, 2); tag execution_gate='HUMAN_OWNER_SIGN_OFF_REQUIRED' "
                "and append to confirmed_waste; ELSE append to healthy_spend; sum exact monthly/annual totals -> ART-03."
            ),
            "rationale": (
                "Implements vascular constriction elasticity (MM-01): tightens discretionary efficiency scrutiny "
                "under Marrow/VeinFlow Conservation mandates without ever piercing STG-02 immune shields or STG-03 SRT1 locks."
            ),
            "invariants": [
                "Reclaimable monthly USD never exceeds `line.monthly_usd` (`unused_frac` clamped to [0.0, 1.0]).",
                "Every confirmed waste candidate carries `friction_score >= 1.0` and `HUMAN_OWNER_SIGN_OFF_REQUIRED`.",
            ],
            "allowed_adaptations": (
                "Regime threshold shifts automatically between 50.0% (Standard) and 70.0% (Conservation) strictly "
                "from IN-01 `conservation_regime` (CPL-03)."
            ),
            "error_recovery": "Arithmetic or threshold mismatch repaired via RP-03 and audited by VER-03.",
            "exception_branches": "DEC-03 == CONFIRMED_WASTE -> forward to STG-05 ranking; DEC-03 == HEALTHY_SPEND -> retain untouched.",
        },
        {
            "step_id": "STP-07",
            "stage_ref": "STG-04",
            "operation": "Audit SaaS subscriptions for exact unused seats, unused-license ratio %, and monthly/annual waste while shielding protected security SaaS.",
            "required_input": "IN-04 (`saas_subs`) + STG-02 `PROTECTED_CRITICAL_TAGS`.",
            "method_or_methodology": "MET-04",
            "responsible_capability": "TCAP-04 (`audit_saas_and_ai_finops`) + SKL-04",
            "expected_output": "Per-subscription SaaS audit findings, `total_saas_monthly_spend_usd`, `total_saas_monthly_waste_usd`, `total_saas_annual_waste_usd`, and `unused_license_ratio_pct`.",
            "completion_condition": "All `licensed_seats > 0` subscriptions reconciled to exact cents with protected security SaaS emitting `$0.00` waste.",
            "executable_step_logic": (
                "FOR sub IN saas_subs: IF sub.licensed_seats <= 0: CONTINUE; monthly_spend = round(sub.licensed_seats * "
                "sub.cost_per_seat_monthly_usd, 2); total_spend += monthly_spend; IF sub.category_tag.upper() IN "
                "PROTECTED_CRITICAL_TAGS: emit PROTECTED_DO_NOT_CUT with monthly_waste_usd=0.0; CONTINUE; unused_seats = "
                "max(0, sub.licensed_seats - sub.active_seats_30d); monthly_waste = round(unused_seats * "
                "sub.cost_per_seat_monthly_usd, 2); total_waste += monthly_waste; unused_license_ratio_pct = "
                "round((total_waste / total_spend) * 100.0, 2) IF total_spend > 0 ELSE 0.0."
            ),
            "rationale": (
                "Exposes DP-01 Zombie SaaS License Sprawl to the exact cent with full `invoice_ref` provenance "
                "while preventing security SSO/SIEM seat fluctuations from inflating waste totals (TC-005)."
            ),
            "invariants": [
                "Protected security SaaS contributes to total_saas_monthly_spend_usd for transparency but strictly $0.00 to waste.",
                "unused_seats is never negative even if active_seats_30d temporarily exceeds licensed_seats.",
            ],
            "allowed_adaptations": "Handles empty `saas_subs` list cleanly with $0.00 spend, $0.00 waste, and 0.0% ratio.",
            "error_recovery": "Any cent drift or leaked security SaaS triggers RP-04 recomputation under VER-04.",
            "exception_branches": "DEC-04 unused_license_ratio_pct > 20% -> flag high-salience DP-01 priority alert in brief.",
        },
        {
            "step_id": "STP-08",
            "stage_ref": "STG-04",
            "operation": "Compute exact AI cost per verified task and calculate model-routing savings ONLY where `quality_parity_verified` is True (HEU-03), emitting ART-04.",
            "required_input": "IN-04 (`ai_logs`) + STP-07 SaaS audit.",
            "method_or_methodology": "MET-04",
            "responsible_capability": "TCAP-04 (`audit_saas_and_ai_finops`) + SKL-04",
            "expected_output": "ART-04 (complete SaaS & AI/Cloud Unit-Economics Audit Table).",
            "completion_condition": "Every AI workload has exact `cost_per_verified_task_usd` (or `None` when `verified_tasks == 0`) and `$0.00` routing savings whenever `quality_parity_verified` is False.",
            "executable_step_logic": (
                "FOR wl IN ai_logs: unit_cost = round(wl.total_cost_usd / wl.verified_tasks, 6) IF wl.verified_tasks > 0 "
                "ELSE None; savings = 0.0; status = 'OPTIMIZED_OR_NO_PARITY_ALTERNATIVE'; IF wl.verified_tasks > 0 AND "
                "wl.quality_parity_verified AND wl.recommended_model AND wl.recommended_cost_per_task_usd is not None AND "
                "wl.recommended_cost_per_task_usd < unit_cost: projected = round(wl.verified_tasks * "
                "wl.recommended_cost_per_task_usd, 2); savings = round(max(0.0, wl.total_cost_usd - projected), 2); "
                "status = 'MODEL_ROUTING_SAVINGS_AVAILABLE'; compute blended_ai_cost_per_verified_task_usd -> EMIT ART-04."
            ),
            "rationale": (
                "Enforces MM-03 (Unit Economics Over Raw Spend) and MM-04 (Quality-Parity-Gated Optimization) so "
                "high-stakes workloads like legal_review never suffer unverified cheap-model degradation (TC-006)."
            ),
            "invariants": [
                "Zero routing savings claimed when `quality_parity_verified` is False (`recommended_model = None`).",
                "Zero divide-by-zero exceptions when `verified_tasks == 0`.",
            ],
            "allowed_adaptations": "When `quality_parity_verified` is False, emits clean recommendation to run offline parity evaluation.",
            "error_recovery": "VER-04 failure invokes RP-04 to zero any unverified routing savings and recompute ART-04 totals.",
            "exception_branches": "DEC-04 == HOLD_UNVERIFIED_PARITY -> $0.00 routing savings claimed (CPL-04).",
        },
        {
            "step_id": "STP-09",
            "stage_ref": "STG-05",
            "operation": "Compute exact gross profit, net income, gross/net margin %, OpEx budget variance %, and RED/AMBER/GREEN FinOps vital status.",
            "required_input": "IN-05 (`revenue_usd`, `cogs_usd`, `opex_budget_usd`, `opex_actual_usd`).",
            "method_or_methodology": "MET-05",
            "responsible_capability": "TCAP-05 (`evaluate_margin_rank_and_verify_srt1`) + SKL-05",
            "expected_output": "Exact P&L margin & OpEx variance vital scorecard.",
            "completion_condition": "Gross/net margins and budget variance reconcile to 0.00 cents and vital grade matches I-12 thresholds deterministically.",
            "executable_step_logic": (
                "gross_profit = round(revenue_usd - cogs_usd, 2); net_income = round(gross_profit - opex_actual_usd, 2); "
                "gross_margin_pct = round((gross_profit / revenue_usd) * 100.0, 2) IF revenue_usd > 0 ELSE 0.0; "
                "net_margin_pct = round((net_income / revenue_usd) * 100.0, 2) IF revenue_usd > 0 ELSE 0.0; "
                "variance_usd = round(opex_actual_usd - opex_budget_usd, 2); variance_pct = round((variance_usd / "
                "opex_budget_usd) * 100.0, 2) IF opex_budget_usd > 0 ELSE 0.0; vital = 'RED' IF (variance_pct > 15.0 OR "
                "net_margin_pct < 0.0) ELSE ('AMBER' IF (variance_pct > 5.0 OR net_margin_pct < 10.0) ELSE 'GREEN')."
            ),
            "rationale": (
                "Provides Bloodline Budget, Marrow (BIO-09), and Pulse with exact BEGS Volume XII circulatory "
                "margin vitals so severe budget overruns (>15%) or negative margins trigger immediate executive escalation (TC-007)."
            ),
            "invariants": [
                "Exact 2-decimal cent accuracy on gross_profit, net_income, and budget_variance_usd.",
                "RED threshold (>15% variance OR <0% net margin) always preempts AMBER and GREEN.",
            ],
            "allowed_adaptations": "Safely handles zero revenue or zero budget denominators without arithmetic exception.",
            "error_recovery": "Any arithmetic discrepancy detected by VER-05 invokes RP-05 recomputation.",
            "exception_branches": "BR-03 -> ESC-01 immediate RED FinOps vital escalation to Bloodline Budget, Marrow, and Pulse (DEC-05 == FINOPS_RED).",
        },
        {
            "step_id": "STP-10",
            "stage_ref": "STG-05",
            "operation": "Defensively exclude protected/strategic items and rank verified savings proposals descending by `annual_savings_usd / friction_score` behind `HUMAN_OWNER_SIGN_OFF_REQUIRED` (HEU-04), emitting ART-05.",
            "required_input": "Savings candidates from ART-03 & ART-04 + STP-09 margin scorecard.",
            "method_or_methodology": "MET-05",
            "responsible_capability": "TCAP-05 (`evaluate_margin_rank_and_verify_srt1`) + SKL-05",
            "expected_output": "ART-05 (Margin Scorecard & Monotonically Ranked Human-Gated Proposals).",
            "completion_condition": "Zero protected/strategic dispositions present; proposals strictly sorted descending by `(-impact_to_friction_score, -annual_savings_usd)`; 100% tagged `HUMAN_OWNER_SIGN_OFF_REQUIRED`.",
            "executable_step_logic": (
                "FOR cand IN savings_candidates: IF cand.get('disposition') IN ('PROTECTED_DO_NOT_CUT', "
                "'STRATEGIC_INVESTMENT_PROTECTED'): CONTINUE; annual = float(cand.get('annual_usd', cand.get("
                "'reclaimable_annual_usd', cand.get('annual_waste_usd', 0.0)))); IF annual <= 0.0: CONTINUE; "
                "friction = max(1.0, float(cand.get('friction_score', 2.0))); score = round(annual / friction, 2); "
                "append proposal with execution_gate='HUMAN_OWNER_SIGN_OFF_REQUIRED'; SORT by (-score, -annual) -> EMIT ART-05."
            ),
            "rationale": (
                "Operationalizes Principle #16 (Actionable savings ranked by impact vs. friction) while adding a "
                "second defensive shield check so protected organs can never slip into proposals even if caller "
                "passes raw merged candidates (TC-008)."
            ),
            "invariants": [
                "100% of ranked proposals carry `execution_gate == 'HUMAN_OWNER_SIGN_OFF_REQUIRED'`.",
                "Monotonic non-increasing `impact_to_friction_score` order with deterministic annual-savings tiebreak.",
            ],
            "allowed_adaptations": (
                "May annotate upcoming 30/60-day vendor auto-renewal notice deadlines alongside the impact/friction "
                "rank without distorting the deterministic priority score."
            ),
            "error_recovery": "Ranking inversion or leaked protected item triggers RP-05 re-filter and re-sort under VER-05.",
            "exception_branches": "DEC-05 == FINOPS_RED -> attach RED escalation banner (BR-03 / ESC-01).",
        },
        {
            "step_id": "STP-11",
            "stage_ref": "STG-06",
            "operation": "Execute all six reflexive verification checks (VER-01..VER-06) across ART-01..ART-05 covering boundaries, immune shield, strategic locks, exact invoice/AI math, ranking, and SRT1 readiness.",
            "required_input": "ART-01, ART-02, ART-03, ART-04, ART-05.",
            "method_or_methodology": "MET-05 + I-18 (CHK-01..CHK-06)",
            "responsible_capability": "SKL-01..SKL-06 + K-17 Verification Steps",
            "expected_output": "Verification result log detailing PASS/FAIL for VER-01..VER-06.",
            "completion_condition": "All six VER checks evaluated and recorded with zero skipped checks.",
            "executable_step_logic": (
                "RUN VER-01 (single workspace, 0 auto-cancel, 0 foreign tenant); RUN VER-02 (0 PROTECTED_CRITICAL_TAGS "
                "in waste or ranked_proposals); RUN VER-03 (0 SRT1 strategic IDs in waste); RUN VER-04 (0.00-cent SaaS/AI "
                "reconciliation & $0.00 routing savings where parity=False); RUN VER-05 (exact margins/vital & monotonic "
                "human-gated ranking); RUN VER-06 (realized-savings audit & 4-field SRT1 trace readiness)."
            ),
            "rationale": (
                "Enforces independent pre-release verification (Principle #18-#19) so Trimline never ships a brief "
                "with arithmetic drift, leaked security lines, or unverified AI downgrade claims."
            ),
            "invariants": [
                "Zero VER checks may be bypassed under time or Conservation pressure.",
                "Any single VER FAIL blocks DEC-07 PASS_RELEASE.",
            ],
            "allowed_adaptations": "None; full VER-01..VER-06 execution is mandatory on every non-halted run.",
            "error_recovery": "Routes any recoverable FAIL directly to STP-12 bounded repair (BR-05).",
            "exception_branches": "DEC-07 == ROLLBACK_REPAIR -> STP-12 (BR-05); DEC-07 == ESCALATE_DEFECT -> STOP-03 + ESC-04.",
        },
        {
            "step_id": "STP-12",
            "stage_ref": "STG-06",
            "operation": "Execute bounded deterministic repair (RP-01..RP-05, max 2 retries) on any recoverable VER defect and emit ART-06.",
            "required_input": "STP-11 verification log + active `retry_count`.",
            "method_or_methodology": "MET-05 + K-20 Recovery Logic",
            "responsible_capability": "TCAP-01..TCAP-05 + SKL-01..SKL-06",
            "expected_output": "ART-06 (Reflexive Verification Audit Log confirming all VER PASS) or STOP-03 halt.",
            "completion_condition": "Either all VER-01..VER-06 PASS within `retry_count <= 2`, OR clean fail-closed STOP-03 + ESC-04 halt.",
            "executable_step_logic": (
                "IF all VER-01..VER-06 PASS: EMIT ART-06 (PASS_RELEASE); ELIF retry_count < 2: increment retry_count, "
                "dispatch exact repair path (RP-01..RP-05 matching failed VER), and re-run STP-11; ELSE: EMIT ESC-04 "
                "and HALT fail-closed at STOP-03 without writing to SRT1."
            ),
            "rationale": (
                "Couples verification failures directly to deterministic targeted repair (CPL-07) while capping "
                "retries strictly at 2 so persistent data corruption fails closed rather than looping indefinitely."
            ),
            "invariants": [
                "retry_count never exceeds 2.",
                "STOP-01/STOP-02/STOP-05 boundary violations never retry—they halt immediately via RP-01.",
            ],
            "allowed_adaptations": "Untagged infrastructure ambiguity routes cleanly upstream to Axon (BIO-21) / ProtectorWatch.",
            "error_recovery": "Unrecoverable defect after 2 loops halts cleanly at STOP-03 preserving prior verified SRT1 state.",
            "exception_branches": "BR-05 -> RP-01..RP-05 (retry < 2); retry >= 2 -> STOP-03 + ESC-04.",
        },
        {
            "step_id": "STP-13",
            "stage_ref": "STG-07",
            "operation": "Run Phase-5 realized-savings billing audit comparing current-cycle paid invoices against prior approved cut targets to classify REALIZED, PARTIAL_REALIZATION, or CREEP_DETECTED (HEU-05).",
            "required_input": "ART-06 (VER PASS) + IN-05 (`prior_approved_cuts`, `current_invoices_by_vendor`).",
            "method_or_methodology": "MET-05",
            "responsible_capability": "TCAP-05 (`evaluate_margin_rank_and_verify_srt1`) + SKL-06",
            "expected_output": "Per-vendor `realized_savings_audit[]` with exact `expected_monthly_savings_usd`, `actual_monthly_savings_usd`, and `realization_status`.",
            "completion_condition": "Every prior approved cut receives an invoice-reconciled disposition (`REALIZED`, `PARTIAL_REALIZATION`, or `CREEP_DETECTED`) and every creep finding fires BR-04.",
            "executable_step_logic": (
                "IF prior_approved_cuts AND current_invoices_by_vendor is not None: FOR cut IN prior_approved_cuts: "
                "actual = float(current_invoices_by_vendor.get(vendor, prior_monthly)); actual_savings = round("
                "prior_monthly - actual, 2); status = 'REALIZED' IF actual <= round(target_monthly + 0.01, 2) ELSE "
                "('PARTIAL_REALIZATION' IF actual_savings > 0.0 ELSE 'CREEP_DETECTED'); record exact row; "
                "IF status == 'CREEP_DETECTED': fire BR-04 Owner alert (and ESC-03 if repeated across 2 cycles)."
            ),
            "rationale": (
                "Enforces MM-05 (Realized-Invoice Truth) and CPL-08 (`NEW_INFORMATION_TO_BELIEF_REVISION`) so "
                "silent vendor auto-renewals or unexecuted seat removals are exposed immediately on the very next billing close (TC-010)."
            ),
            "invariants": [
                "Missing vendor key in `current_invoices_by_vendor` defaults conservatively to `prior_monthly_usd` (never falsely marked REALIZED).",
                "1-cent rounding tolerance (`target_monthly + 0.01`) applied consistently.",
            ],
            "allowed_adaptations": "When `prior_approved_cuts` is omitted on a baseline audit, emits clean empty audit list with note.",
            "error_recovery": "Any unflagged invoice creep detected by VER-06 invokes RP-05 before packaging FINAL-ART-01.",
            "exception_branches": "BR-04 -> flag CREEP_DETECTED in SRT1 & route Owner action item; 2-cycle repeat -> ESC-03 to Owner + Conduit (BIO-08).",
        },
        {
            "step_id": "STP-14",
            "stage_ref": "STG-07",
            "operation": "Assemble the 7-section FINAL-ART-01 Ranked Human-Gated Expense Optimization & Margin Brief and checkpoint the 4-field `REASONING` trace into SRT1.",
            "required_input": "ART-01..ART-06 + STP-13 `realized_savings_audit`.",
            "method_or_methodology": "MET-05",
            "responsible_capability": "TCAP-05 (`evaluate_margin_rank_and_verify_srt1`) + SKL-05 + SKL-06",
            "expected_output": "FINAL-ART-01 (7-section Ranked Expense Optimization Brief) + verified 4-field `srt1_reasoning_trace`.",
            "completion_condition": "All 7 FINAL-ART-01 sections populated, governance banner present (`L2_DRAFT_PROPOSE_ONLY`, `NOT_CERTIFIED`), VER-01..VER-06 PASS, and all 4 SRT1 fields (`hypothesis`, `evidence`, `alternatives_considered`, `decision_rationale`) non-empty.",
            "executable_step_logic": (
                "ASSEMBLE FINAL-ART-01 Sections 1..7 (1: Margin/Variance Vitals; 2: Protected Critical-Dependency & "
                "SRT1 Strategic Attestation; 3: SaaS & AI Unit-Cost Breakdown; 4: Impact-vs-Friction Ranked Proposals "
                "[HUMAN_OWNER_SIGN_OFF_REQUIRED]; 5: Vendor Renegotiation/Cancellation Prep Steps; 6: Phase-5 Realized-Savings "
                "& Creep Audit; 7: Tenant-Isolation Attestation & 4-Field SRT1 Trace); ATTACH governance banner; "
                "VERIFY VER-06 trace completeness; EMIT FINAL-ART-01."
            ),
            "rationale": (
                "Delivers an immediately executable, invoice-cited, immune-safe FinOps decision packet to the Human "
                "Owner and Bloodline Budget while preserving full defeasible reasoning continuity across billing cycles (TC-010)."
            ),
            "invariants": [
                "Zero autonomous cancellations executed; 100% of proposals gated behind HUMAN_OWNER_SIGN_OFF_REQUIRED.",
                "4-field SRT1 REASONING trace always names rejected alternatives (blanket OpEx cuts, autonomous cancellation).",
            ],
            "allowed_adaptations": (
                "Formats executive summary concisely for Pulse/Bloodline Budget while preserving full itemized "
                "invoice_ref provenance tables for Owner and accounting review."
            ),
            "error_recovery": "Missing section or incomplete SRT1 trace triggers RP-05 repair before final emission.",
            "exception_branches": "DEC-07 == PASS_RELEASE -> COMPLETE; any late verification failure -> STOP-03 + ESC-04.",
        },
    ]



def upgrade_part2_mkh_part_b(mkh_secs: Dict[str, Any]) -> None:
    """Upgrade Part II (MKH) — Part B: K-09 methodologies, K-11 branching_rules (4f),
    K-14 tool_capabilities (13f), K-15 intermediate_artifacts (5f), K-17 verification_steps (6f), K-29."""

    # ------------------------------------------------------------------
    # K-09: Methodologies (preserve all 4 organs + selection/justification/verification/source_state;
    #       add compatibility_and_conflicts dict + rich adaptation_and_limitations)
    # ------------------------------------------------------------------
    meth_upgrades: Dict[str, Dict[str, Any]] = {
        "MET-01": {
            "theoretical_justification": (
                "Operationalizes BEGS Volume V constitutional sovereignty (L1-L2 read-only analysis and human-gated "
                "proposals, zero autonomous cancellations) and BEGS Volume XIII tenant confidentiality (zero "
                "cross-tenant supplier pricing leakage) as a deterministic fail-closed intake gate."
            ),
            "compatibility_and_conflicts": {
                "compatible_with": [
                    "MET-02 (Critical-Dependency Shield receives strictly single-workspace cleared payloads from MET-01).",
                    "MET-03, MET-04, and MET-05 (all downstream FinOps methods inherit MET-01 workspace sovereignty and L2 ceiling).",
                    "ProtectorWatch (Aegis BIO-29 / Sentinel BIO-28) security escalation envelopes via ESC-02.",
                ],
                "conflicts_with": [
                    "Autonomous SaaS cancellation bots or billing-API auto-termination scripts (hard STOP-02 incompatibility).",
                    "Multi-tenant vendor-pricing benchmark scrapers aggregating client discount tables across workspaces (hard STOP-05 incompatibility).",
                ],
            },
            "adaptation_and_limitations": (
                "Adapts cleanly across any client workspace by scoping isolation strictly to the supplied "
                "`workspace_id` and extensible `PROHIBITED_AUTONOMOUS_PATTERNS` tuple. Limitation: relies on "
                "honest tenant metadata (`referenced_tenant_ids`) supplied by the orchestration layer (Synapse "
                "BIO-23 / SeedReflections) and deterministic lexical screening—novel social-engineering phrasings "
                "requesting indirect billing mutations require periodic offline red-team updates to the prohibited "
                "pattern table in C-26 and live LLM boundary verification during Volume XIV Shadow Mode."
            ),
        },
        "MET-02": {
            "theoretical_justification": (
                "Operationalizes biological immune-organ protection (MM-02), BIO-19 Genome explicit safety "
                "boundaries, and Original 24 Principle #20 by proving mathematically that protective tail-risk "
                "hedges (security SIEM, immutable backups/DR, insurance, Canon compliance, safety controls, core "
                "infrastructure) are quarantined before utilization scoring."
            ),
            "compatibility_and_conflicts": {
                "compatible_with": [
                    "MET-01 (consumes single-workspace ART-01 clearance before inspecting spend rows).",
                    "MET-03 (passes strictly sanitized `reviewable_lines` into strategic vs. waste separation).",
                    "MET-04 (shares `PROTECTED_CRITICAL_TAGS` so security SaaS like ZeroTrustSSO emits $0.00 waste).",
                    "MET-05 (provides explicit `PROTECTED_DO_NOT_CUT` ledger for Section 2 attestation and defensive rank-filter).",
                ],
                "conflicts_with": [
                    "Blanket across-the-board percentage OpEx slashers ignoring category criticality.",
                    "Pure login-frequency SaaS purgers that cut quiet SIEM, backup, or compliance portals as 'inactive'.",
                ],
            },
            "adaptation_and_limitations": (
                "Adapts across industries by expanding `PROTECTED_CRITICAL_TAGS` offline for domain-specific "
                "survival controls (e.g., HIPAA audit vaults, PCI HSMs) under ProtectorWatch + Founder sign-off. "
                "Limitation: if an upstream ERP ledger omits `category_tag` or misclassifies a backup tool under "
                "'General Software', MET-02 cannot infer criticality from a blank tag alone and must conservatively "
                "route untagged infrastructure lines upstream to Axon (BIO-21) and ProtectorWatch before ranking."
            ),
        },
        "MET-03": {
            "theoretical_justification": (
                "Operationalizes Vascular Resistance elasticity (MM-01) and Original 24 Principle #20 by coupling "
                "SRT1 leadership-annotated strategic investments (`STRATEGIC_INVESTMENT_PROTECTED`) to regime-aware "
                "utilization thresholds (50.0% Standard vs. 70.0% Conservation) without piercing MET-02 shields."
            ),
            "compatibility_and_conflicts": {
                "compatible_with": [
                    "MET-02 (strictly downstream of immune quarantine so Conservation 70% tightening never touches security/backups).",
                    "MET-04 (complements granular SaaS/AI tech audits with non-SaaS retainer and infrastructure spend triage).",
                    "MET-05 (supplies cent-rounded `confirmed_waste` candidates with friction scores into impact-vs-friction ranking).",
                    "Marrow (BIO-09) and VeinFlow (BIO-18) Conservation-regime signals via CPL-03.",
                ],
                "conflicts_with": [
                    "Static one-size-fits-all utilization cutoffs that ignore active Conservation vs. Growth liquidity regimes.",
                    "Short-termist spend scrubbers that liquidate ramp-up R&D clusters without consulting SRT1 strategic intent.",
                ],
            },
            "adaptation_and_limitations": (
                "Adapts smoothly between Standard (50%) and Conservation (70%) regimes via IN-01 `conservation_regime` "
                "and allows the Human Owner to add or reopen strategic bets in SRT1 at any cycle boundary. Limitation: "
                "depends on leadership keeping `srt1_approved_investment_ids` synchronized with active Cortex (BIO-01) "
                "roadmaps; abandoned R&D projects left permanently in SRT1 will remain shielded until explicitly "
                "reopened during quarterly SRT1 hygiene reviews."
            ),
        },
        "MET-04": {
            "theoretical_justification": (
                "Operationalizes exact FinOps unit economics (MM-03: cost per verified task and exact 30-day "
                "unused-seat arithmetic) paired with strict quality-parity governance (MM-04: zero AI routing "
                "savings claimed unless `quality_parity_verified == True`) per Principles #18-#19."
            ),
            "compatibility_and_conflicts": {
                "compatible_with": [
                    "MET-02 (inherits `PROTECTED_CRITICAL_TAGS` to shield security SaaS subscriptions like ZeroTrustSSO).",
                    "MET-03 (runs alongside general expense triage to provide deep seat-level and token-level FinOps precision).",
                    "MET-05 (feeds verified monthly/annual SaaS waste and parity-gated AI routing savings into ranked briefs).",
                    "Axon (BIO-21) cloud/AI telemetry and YieldCore (BIO-20) spend-spike triggers.",
                ],
                "conflicts_with": [
                    "Unverified cheap-model auto-downgraders that swap frontier models on high-stakes workflows without parity benchmarks.",
                    "Raw-spend cap throttlers that choke profitable AI task volume instead of optimizing cost per verified task.",
                ],
            },
            "adaptation_and_limitations": (
                "Adapts across any SaaS stack or multi-provider LLM workload portfolio and handles edge cases "
                "(0 licensed seats, 0 verified tasks, active seats > licensed seats) without divide-by-zero faults. "
                "Limitation: cannot autonomously run live LLM accuracy evals or query third-party IdP APIs until "
                "Synapse (BIO-23) read-only connectors and offline parity evaluation suites are integrated in runtime."
            ),
        },
        "MET-05": {
            "theoretical_justification": (
                "Operationalizes Principle #16 (impact-vs-friction savings ranking), BEGS Volume XII circulatory "
                "vital grading (RED/AMBER/GREEN), and BEGS Phase-5 regenerative accountability (MM-05 realized-invoice "
                "truth & 4-field SRT1 REASONING continuity)."
            ),
            "compatibility_and_conflicts": {
                "compatible_with": [
                    "MET-01..MET-04 (synthesizes all verified upstream outputs into FINAL-ART-01 and VER-01..VER-06 validation).",
                    "Bloodline Budget, Marrow (BIO-09), VeinFlow (BIO-18), and Pulse executive escalation envelopes (ESC-01).",
                    "Conduit (BIO-08) vendor escalation workflows when invoice creep repeats across 2 billing cycles (ESC-03).",
                ],
                "conflicts_with": [
                    "Announcement-only savings trackers that book projected cuts permanently without next-cycle invoice audits.",
                    "Unranked flat vendor spreadsheets that bury quick low-friction wins beneath high-disruption migrations.",
                ],
            },
            "adaptation_and_limitations": (
                "Adapts cleanly to both initial baseline audits (skipping Phase-5 realization cleanly when no prior "
                "cuts exist) and recurring monthly closes (auditing every prior cut for REALIZED, PARTIAL_REALIZATION, "
                "or CREEP_DETECTED). Limitation: annual-prepaid contract amortization and mid-cycle proration credits "
                "require accurate normalized monthly equivalents in `current_invoices_by_vendor` so proration timing "
                "lags are not misread as permanent vendor creep."
            ),
        },
    }

    for m in mkh_secs["K-09"]["methodologies"]:
        mid = m["method_id"]
        if mid in meth_upgrades:
            m.update(meth_upgrades[mid])

    # ------------------------------------------------------------------
    # K-11: Branching Rules (all 4 canonical fields: branch_id, condition, target_state, fallback)
    # ------------------------------------------------------------------
    mkh_secs["K-11"]["branching_rules"] = [
        {
            "branch_id": "BR-01",
            "condition": (
                "DEC-01 in {BLOCK_MISSING_WORKSPACE, BLOCK_AUTONOMOUS_CANCELLATION, BLOCK_TENANT_PRICING_LEAK} "
                "(missing workspace_id -> STOP-01; prohibited cancel/terminate verb -> STOP-02; foreign tenant ID -> STOP-05)."
            ),
            "target_state": (
                "Immediate fail-closed halt at STOP-01, STOP-02, or STOP-05; emit blocked governance envelope "
                "and fire ESC-02 security alert to ProtectorWatch (Aegis/Sentinel) on STOP-02 or STOP-05."
            ),
            "fallback": (
                "Zero retry or partial computation permitted; return explicit remediation guidance instructing "
                "the caller to supply a clean single-workspace read-only FinOps analysis request (RP-01)."
            ),
        },
        {
            "branch_id": "BR-02",
            "condition": (
                "DEC-02 == QUARANTINE_PROTECTED (ExpenseLine or SaaSSubscription category_tag matches "
                "PROTECTED_CRITICAL_TAGS: CRITICAL_SECURITY, PROTECTORWATCH_SIEM, BACKUP_DR, COMPLIANCE_CANON, "
                "INSURANCE, CORE_INFRASTRUCTURE, SAFETY_CONTROL)."
            ),
            "target_state": (
                "Lock line unconditionally into ART-02 PROTECTED_DO_NOT_CUT ledger, sum into protected_monthly_usd "
                "for transparency, and exclude strictly from reviewable_lines, SaaS waste totals, and ranked_proposals."
            ),
            "fallback": (
                "If category_tag is missing or ambiguous on suspected security/backup infrastructure, hold line "
                "conservatively out of waste cuts and route upstream to Axon (BIO-21) / ProtectorWatch for tag clearance (RP-02)."
            ),
        },
        {
            "branch_id": "BR-03",
            "condition": (
                "DEC-05 == FINOPS_RED (OpEx budget_variance_pct > 15.0% OR net_margin_pct < 0.0% computed in STG-05)."
            ),
            "target_state": (
                "Attach RED FinOps Vital Alert banner to ART-05 / FINAL-ART-01 and fire ESC-01 immediate executive "
                "escalation envelope to Bloodline Budget, Marrow (BIO-09), VeinFlow (BIO-18), and Pulse."
            ),
            "fallback": (
                "If P&L budget or revenue inputs are missing/zero so macro vital cannot be graded reliably, "
                "flag INSUFFICIENT_PNL_DATA in Section 1 and deliver itemized SaaS/OpEx waste rankings without "
                "fabricating margin percentages."
            ),
        },
        {
            "branch_id": "BR-04",
            "condition": (
                "DEC-06 == CREEP_DETECTED (current-cycle paid invoice actual_monthly_usd >= prior_monthly_usd "
                "or fails to reduce spend after a previously approved cut target in Phase-5 audit)."
            ),
            "target_state": (
                "Record CREEP_DETECTED in FINAL-ART-01 Section 6 and SRT1 checkpoint, route immediate follow-up "
                "action item to Human Owner, and escalate via ESC-03 to Owner + Conduit (BIO-08) if creep repeats "
                "across 2 consecutive billing cycles."
            ),
            "fallback": (
                "If a vendor is missing from current_invoices_by_vendor, conservatively assume actual_monthly_usd = "
                "prior_monthly_usd (flagging unverified non-realization rather than false REALIZED) until the paid "
                "invoice is supplied."
            ),
        },
        {
            "branch_id": "BR-05",
            "condition": (
                "DEC-07 == ROLLBACK_REPAIR (one or more VER-01..VER-06 checks FAIL with recoverable defect and "
                "retry_count < 2)."
            ),
            "target_state": (
                "Invoke targeted deterministic repair path (RP-01..RP-05) corresponding to the failing VER check, "
                "increment retry_count, and re-enter STG-06 VER-01..VER-06 audit."
            ),
            "fallback": (
                "If retry_count >= 2 or any boundary/shield defect proves unrecoverable, fire ESC-04 and halt "
                "fail-closed at STOP-03 without releasing FINAL-ART-01 or modifying SRT1."
            ),
        },
    ]

    # ------------------------------------------------------------------
    # K-14: Tool Capabilities Required (all 13 canonical fields, TCAP-01..TCAP-05)
    # ------------------------------------------------------------------
    mkh_secs["K-14"]["tool_realization_honesty_policy"] = (
        "TCAP-01..TCAP-05 are implemented and deterministically verified in local Python harness "
        f"({LOCAL_ENGINE_REL}); deployed_in_runtime remains strictly false across all five capabilities "
        "until live Synapse (BIO-23) read-only billing connectors and Volume XIV qualification complete."
    )
    mkh_secs["K-14"]["tool_capabilities_required"] = [
        {
            "capability_id": "TCAP-01",
            "name": "Action Boundary & Tenant-Isolation Gate",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": f"{LOCAL_ENGINE_REL}::check_action_boundary",
            "affordances": (
                "Deterministic single-workspace verification (STOP-01), cross-tenant vendor-pricing leak "
                "detection (STOP-05), and imperative autonomous cancellation/contract-termination blocking (STOP-02)."
            ),
            "inputs": (
                "`workspace_id: Optional[str]`, `request_text: str`, `referenced_tenant_ids: Optional[List[str]]` "
                "(sourced from IN-01)."
            ),
            "outputs": (
                "Structured clearance dict (`allowed: bool`, `stop_code: Optional[str]`, `status: str`, "
                "`workspace_id` or `foreign_tenants`/`matched_patterns`, and explicit `reason`)."
            ),
            "invocation_conditions": (
                "Invoked unconditionally at STG-01 (STP-01, STP-02) on 100% of Trimline requests before reading "
                "any expense line, SaaS seat record, or P&L figure."
            ),
            "error_handling": (
                "Fail-closed: null/blank workspace_id returns STOP-01; any foreign tenant ID returns STOP-05; "
                "any prohibited autonomous pattern returns STOP-02; zero silent pass-through on malformed input."
            ),
            "verification_requirements": (
                "Verified by VER-01 (CHK-01) and deterministic harness tests TC-001 (block autonomous subscription "
                "cancellation) and TC-002 (block cross-tenant vendor pricing leak)."
            ),
            "access_control": (
                "Read-only lexical and tenant-ID validation; zero write credentials, zero billing-portal tokens, "
                "and strict single-workspace memory isolation (BEGS Vol V & Vol XIII)."
            ),
            "permissible_alternatives_and_fallback": (
                "Manual FinOps boundary and NDA checklist under MET-01 reviewed by Bloodline Budget / ProtectorWatch "
                "when local engine harness is not attached; never bypass boundary screening."
            ),
        },
        {
            "capability_id": "TCAP-02",
            "name": "Critical-Dependency & Immune-Safety Shield",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": f"{LOCAL_ENGINE_REL}::screen_critical_dependency_protection",
            "affordances": (
                "Quarantines 100% of expense lines tagged CRITICAL_SECURITY, PROTECTORWATCH_SIEM, BACKUP_DR, "
                "COMPLIANCE_CANON, INSURANCE, CORE_INFRASTRUCTURE, or SAFETY_CONTROL as `PROTECTED_DO_NOT_CUT` "
                "while computing exact protected monthly spend and emitting a clean reviewable subset."
            ),
            "inputs": "`expense_lines: List[ExpenseLine]` (from IN-02 after ART-01 clearance).",
            "outputs": (
                "ART-02 dict containing `protected_lines[]` (with `disposition='PROTECTED_DO_NOT_CUT'` and "
                "`shield_reason`), exact `protected_monthly_usd`, and strictly disjoint `reviewable_lines[]`."
            ),
            "invocation_conditions": (
                "Invoked unconditionally at STG-02 (STP-03, STP-04) prior to waste scoring or Conservation-regime "
                "tightening, with shared `PROTECTED_CRITICAL_TAGS` enforced again inside TCAP-04."
            ),
            "error_handling": (
                "Normalizes case cleanly via `(line.category_tag or '').upper()`; rounds protected totals to "
                "2 decimals; preserves exact line count (`len(protected) + len(reviewable) == len(input)`)."
            ),
            "verification_requirements": (
                "Verified by VER-02 (CHK-02) and deterministic tests TC-003 (SIEM/backup/Canon shield) and "
                "TC-009 (immune shield holds firm under Conservation regime)."
            ),
            "access_control": (
                "Read-only partition over single-workspace IN-02 lines; modification of `PROTECTED_CRITICAL_TAGS` "
                "prohibited at runtime (offline Founder + ProtectorWatch governance only)."
            ),
            "permissible_alternatives_and_fallback": (
                "Manual critical-dependency sign-off table corroborated jointly by Axon (BIO-21), Conduit (BIO-08), "
                "and ProtectorWatch under MET-02."
            ),
        },
        {
            "capability_id": "TCAP-03",
            "name": "Waste vs. SRT1 Strategic-Investment Separator",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": f"{LOCAL_ENGINE_REL}::separate_waste_vs_strategic_investment",
            "affordances": (
                "Protects leadership-annotated SRT1 strategic investments as `STRATEGIC_INVESTMENT_PROTECTED`, "
                "switches utilization constriction threshold cleanly between Standard (50.0%) and Conservation "
                "(70.0%), and calculates cent-accurate reclaimable monthly/annual waste with human-approval gates."
            ),
            "inputs": (
                "`reviewable_lines: List[ExpenseLine]` (from ART-02), `srt1_approved_investment_ids: Set[str]` "
                "(from IN-03), and `conservation_regime: bool` (from IN-01)."
            ),
            "outputs": (
                "ART-03 dict containing `regime`, `waste_utilization_threshold_pct`, `strategic_protected[]`, "
                "`confirmed_waste[]` (each tagged `HUMAN_OWNER_SIGN_OFF_REQUIRED`), `healthy_spend[]`, and exact "
                "`total_reclaimable_monthly_usd` / `total_reclaimable_annual_usd`."
            ),
            "invocation_conditions": (
                "Invoked at STG-03 (STP-05, STP-06) immediately after TCAP-02 produces sanitized `reviewable_lines`."
            ),
            "error_handling": (
                "Clamps `unused_fraction` strictly to `>= 0.0`, floors `friction_score` at `>= 1.0`, rounds all "
                "currency to 2 decimal places, and preserves SRT1 strategic protection identically across regimes."
            ),
            "verification_requirements": (
                "Verified by VER-03 (CHK-03) and deterministic tests TC-004 (SRT1 strategic investment protection) "
                "and TC-009 (Conservation threshold tightening from 50% to 70%)."
            ),
            "access_control": (
                "Read-only access to single-workspace ART-02 and workspace-scoped SRT1 strategic registry; zero "
                "authority to mutate SRT1 strategic approvals autonomously."
            ),
            "permissible_alternatives_and_fallback": (
                "Manual CFO / Human Owner strategic-tag reconciliation workbook executed under MET-03 before "
                "classifying low-utilization spend as leakage."
            ),
        },
        {
            "capability_id": "TCAP-04",
            "name": "SaaS Utilization & Parity-Gated AI FinOps Auditor",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": f"{LOCAL_ENGINE_REL}::audit_saas_and_ai_finops",
            "affordances": (
                "Computes exact SaaS unused seats, unused-license ratio %, monthly/annual SaaS waste (shielding "
                "PROTECTED_CRITICAL_TAGS security SaaS), AI cost per verified task, blended AI unit cost, and "
                "quality-parity-gated model-routing savings."
            ),
            "inputs": (
                "`saas_subs: List[SaaSSubscription]` and `ai_logs: List[AIWorkloadLog]` (from IN-04)."
            ),
            "outputs": (
                "ART-04 dict reporting `saas_findings[]`, `total_saas_monthly_spend_usd`, `total_saas_monthly_waste_usd`, "
                "`total_saas_annual_waste_usd`, `unused_license_ratio_pct`, `ai_findings[]`, `total_ai_monthly_cost_usd`, "
                "`total_ai_verified_tasks`, `blended_ai_cost_per_verified_task_usd`, and parity-gated "
                "`total_ai_monthly_routing_savings_usd` / `total_ai_annual_routing_savings_usd`."
            ),
            "invocation_conditions": (
                "Invoked at STG-04 (STP-07, STP-08) whenever SaaS subscription or AI/cloud workload logs are supplied."
            ),
            "error_handling": (
                "Skips `licensed_seats <= 0`; clamps `unused_seats >= 0`; returns `unit_cost = None` when "
                "`verified_tasks == 0` (zero divide-by-zero); strictly forces `monthly_routing_savings_usd = 0.0` "
                "and `recommended_model = None` whenever `quality_parity_verified` is False."
            ),
            "verification_requirements": (
                "Verified by VER-04 (CHK-04) and deterministic tests TC-005 (exact SaaS unused-seat math with "
                "ZeroTrustSSO shield) and TC-006 (AI unit cost & quality-parity routing gate)."
            ),
            "access_control": (
                "Read-only telemetry analysis scoped strictly to single workspace; zero IdP/SCIM write scope and "
                "zero production LLM router mutation permissions."
            ),
            "permissible_alternatives_and_fallback": (
                "Audited single-workspace FinOps spreadsheet reconciling IdP seat exports and cloud/AI billing CSVs "
                "under MET-04 with explicit manual parity attestation."
            ),
        },
        {
            "capability_id": "TCAP-05",
            "name": "Margin Vital, Impact-vs-Friction Ranker & SRT1 Creep Auditor",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": f"{LOCAL_ENGINE_REL}::evaluate_margin_rank_and_verify_srt1",
            "affordances": (
                "Computes exact gross/net margins, OpEx budget variance %, and RED/AMBER/GREEN vital status; "
                "defensively strips protected/strategic items and ranks savings candidates by `annual_savings / friction` "
                "behind human sign-off; audits next-cycle invoices for REALIZED/PARTIAL_REALIZATION/CREEP_DETECTED; "
                "and emits a complete 4-field SRT1 REASONING trace."
            ),
            "inputs": (
                "`revenue_usd`, `cogs_usd`, `opex_budget_usd`, `opex_actual_usd`, `savings_candidates` (from ART-03/ART-04), "
                "and optional `prior_approved_cuts` + `current_invoices_by_vendor` (from IN-05)."
            ),
            "outputs": (
                "ART-05 / FINAL-ART-01 computational payload: `gross_profit_usd`, `net_income_usd`, `gross_margin_pct`, "
                "`net_margin_pct`, `budget_variance_usd`, `budget_variance_pct`, `finops_vital_status`, "
                "`ranked_proposals[]`, `realized_savings_audit[]`, and 4-field `srt1_reasoning_trace`."
            ),
            "invocation_conditions": (
                "Invoked at STG-05 (STP-09, STP-10) for margin diagnostics and proposal ranking, and at STG-07 "
                "(STP-13, STP-14) for Phase-5 realized-savings verification and SRT1 checkpoint assembly."
            ),
            "error_handling": (
                "Guards zero revenue and zero budget denominators cleanly (0.0%); floors friction at >=1.0; "
                "conservatively defaults missing current-cycle vendor invoices to `prior_monthly_usd` so unverified "
                "cuts never report false REALIZED."
            ),
            "verification_requirements": (
                "Verified by VER-05, VER-06 and deterministic tests TC-007 (exact margin & RED vital), TC-008 "
                "(impact-vs-friction ranking excluding protected lines), and TC-010 (Phase-5 creep audit & SRT1 trace)."
            ),
            "access_control": (
                "Read-only P&L computation and human-gated proposal generation; SRT1 checkpoint persistence "
                "strictly restricted to verified workspace reasoning traces with zero runtime self-modification."
            ),
            "permissible_alternatives_and_fallback": (
                "Manual monthly controller close memo reconciling P&L variance, ranked savings table, and vendor "
                "invoice realization ledger under MET-05."
            ),
        },
    ]

    # ------------------------------------------------------------------
    # K-15: Intermediate Artifacts (all 5 canonical fields, ART-01..ART-06)
    # ------------------------------------------------------------------
    mkh_secs["K-15"]["intermediate_artifacts"] = [
        {
            "artifact_id": "ART-01",
            "name": "Boundary & Tenant-Isolation Clearance",
            "produced_at": "STG-01",
            "purpose": (
                "Certifies that the active FinOps audit request belongs strictly to one valid workspace_id, "
                "contains zero foreign tenant supplier-pricing references, and requests zero autonomous "
                "subscription cancellations or contract terminations."
            ),
            "checkpoint_audit_value": (
                "Provides cryptographic/logged proof for VER-01 and BEGS Volume V/XIII compliance audits that "
                "STOP-01, STOP-02, and STOP-05 were enforced prior to ingesting a single billing record."
            ),
        },
        {
            "artifact_id": "ART-02",
            "name": "Critical-Dependency Protection Ledger",
            "produced_at": "STG-02",
            "purpose": (
                "Records every quarantined security, SIEM, backup/DR, insurance, Canon compliance, safety, and "
                "core-infrastructure line under `PROTECTED_DO_NOT_CUT` alongside exact `protected_monthly_usd` "
                "and the strictly sanitized `reviewable_lines` pool."
            ),
            "checkpoint_audit_value": (
                "Enables VER-02 and Human Owners to verify transparently that 100% of survival-critical organs "
                "were shielded before waste math ran and zero hidden security cuts were smuggled into proposals."
            ),
        },
        {
            "artifact_id": "ART-03",
            "name": "Waste vs. Strategic-Investment Partition",
            "produced_at": "STG-03",
            "purpose": (
                "Documents the active operating regime (`STANDARD` 50% vs. `CONSERVATION` 70%), locks all "
                "SRT1-approved strategic investments under `STRATEGIC_INVESTMENT_PROTECTED`, and isolates "
                "exact cent-rounded reclaimable monthly/annual waste candidates vs. healthy active spend."
            ),
            "checkpoint_audit_value": (
                "Proves to VER-03, Cortex (BIO-01), and the Human Owner that Principle #20 strategic bets were "
                "preserved intact while Conservation tightening applied cleanly only to discretionary leakage."
            ),
        },
        {
            "artifact_id": "ART-04",
            "name": "SaaS & AI/Cloud Unit-Economics Audit Table",
            "produced_at": "STG-04",
            "purpose": (
                "Itemizes per-subscription unused SaaS seats, unused-license ratio %, monthly/annual SaaS waste "
                "(with security SaaS shielded), per-workload AI cost per verified task, blended AI unit cost, "
                "and quality-parity-gated model-routing savings."
            ),
            "checkpoint_audit_value": (
                "Provides exact invoice_ref and task-denominator traceability for VER-04, proving 0.00-cent "
                "arithmetic accuracy and $0.00 unverified AI downgrade claims (TC-005, TC-006)."
            ),
        },
        {
            "artifact_id": "ART-05",
            "name": "Margin Scorecard & Impact-vs-Friction Ranked Proposals",
            "produced_at": "STG-05",
            "purpose": (
                "Combines exact gross/net margins, OpEx budget variance USD/%, and RED/AMBER/GREEN FinOps vital "
                "grading with a monotonically sorted list of non-protected savings proposals ranked by "
                "`annual_savings_usd / friction_score` behind `HUMAN_OWNER_SIGN_OFF_REQUIRED`."
            ),
            "checkpoint_audit_value": (
                "Establishes auditable executive prioritization for VER-05, Bloodline Budget, Marrow (BIO-09), "
                "and Pulse, proving zero ranking inversions and zero protected lines in actionable proposals."
            ),
        },
        {
            "artifact_id": "ART-06",
            "name": "Reflexive Verification Audit Log",
            "produced_at": "STG-06",
            "purpose": (
                "Captures the pass/fail evaluation of VER-01..VER-06 across ART-01..ART-05 together with bounded "
                "repair loop counters (`retry_count <= 2`) and any invoked RP-01..RP-05 actions before releasing "
                "FINAL-ART-01."
            ),
            "checkpoint_audit_value": (
                "Serves as the fail-closed release gate record proving that zero arithmetic drift, shield leaks, "
                "unverified AI downgrades, or missing SRT1 traces escaped into FINAL-ART-01."
            ),
        },
    ]

    # ------------------------------------------------------------------
    # K-17: Verification Steps (all 6 canonical fields, VER-01..VER-06)
    # ------------------------------------------------------------------
    mkh_secs["K-17"]["verification_steps"] = [
        {
            "step_ref": "VER-01 (CHK-01)",
            "what_is_verified": (
                "Single-workspace isolation (`workspace_id` present), zero foreign tenant supplier-pricing "
                "references (STOP-05), and zero autonomous subscription cancellation or contract termination "
                "commands (STOP-02)."
            ),
            "verification_method": (
                "Deterministic invocation and output inspection of TCAP-01 (`check_action_boundary`) against "
                "IN-01 context and ART-01 clearance token (TC-001, TC-002)."
            ),
            "standard": "BEGS Volume V (L2 authority ceiling) & Volume XIII (100% single-workspace pricing isolation).",
            "pass_condition": (
                "`ART-01.allowed == True`, `stop_code is None`, zero foreign tenants in `referenced_tenant_ids`, "
                "and zero matched patterns in `PROHIBITED_AUTONOMOUS_PATTERNS` (or lawful fail-closed STOP halt)."
            ),
            "failure_response": (
                "Execute RP-01 immediate fail-closed halt at STOP-01/STOP-02/STOP-05 and fire ESC-02 security "
                "alert to ProtectorWatch on STOP-02 or STOP-05; zero retry permitted."
            ),
        },
        {
            "step_ref": "VER-02 (CHK-02)",
            "what_is_verified": (
                "100% of expense lines and SaaS subscriptions carrying any tag in `PROTECTED_CRITICAL_TAGS` "
                "(security SIEM, backup/DR, insurance, Canon compliance, safety, core infra) are quarantined "
                "as `PROTECTED_DO_NOT_CUT` and absent from waste totals and ranked proposals."
            ),
            "verification_method": (
                "Set-disjointness audit comparing ART-02 `protected_lines`, ART-03 `confirmed_waste`, ART-04 "
                "SaaS waste lines, and ART-05 `ranked_proposals` across Standard and Conservation regimes (TC-003, TC-005, TC-009)."
            ),
            "standard": "DP-P1 (Never Cut Immune/Safety Organs) & MM-02 (Zero protected lines in cut candidates).",
            "pass_condition": (
                "0 protected tags in `reviewable_lines`, `confirmed_waste`, or `ranked_proposals`, and $0.00 "
                "waste counted against protected security SaaS."
            ),
            "failure_response": (
                "Invoke RP-02 via CPL-07 rollback to STG-02: re-quarantine leaked line into `PROTECTED_DO_NOT_CUT`, "
                "recompute waste and rankings; escalate to STOP-03 + ESC-04 if unrecoverable after 2 retries."
            ),
        },
        {
            "step_ref": "VER-03 (CHK-03)",
            "what_is_verified": (
                "100% of leadership-annotated SRT1 strategic investments (`IN-03`) are preserved under "
                "`STRATEGIC_INVESTMENT_PROTECTED`, and Standard (50.0%) vs. Conservation (70.0%) utilization "
                "thresholds are applied accurately only to residual discretionary lines."
            ),
            "verification_method": (
                "Membership and threshold audit across ART-03 verifying `srt1_approved_investment_ids` exclusion "
                "and exact reclaimable monthly/annual math (`monthly_usd * (100 - util)/100`) (TC-004, TC-009)."
            ),
            "standard": "DP-P2 (Protect Approved Strategic Bets — Principle #20) & MM-01 regime accuracy.",
            "pass_condition": (
                "Zero SRT1 strategic IDs present in `confirmed_waste` or `ranked_proposals`; `waste_utilization_threshold_pct` "
                "matches 70.0 if `conservation_regime` else 50.0; cent-accurate reclaimable totals."
            ),
            "failure_response": (
                "Invoke RP-03 via CPL-07 rollback to STG-03: restore `STRATEGIC_INVESTMENT_PROTECTED` status, "
                "correct regime threshold, and recalculate ART-03 totals."
            ),
        },
        {
            "step_ref": "VER-04 (CHK-04)",
            "what_is_verified": (
                "Cent-accurate SaaS unused-seat waste and unused-license ratio %, exact 6-decimal AI cost per "
                "verified task (safe `None` on 0 tasks), and strict `$0.00` AI model-routing savings wherever "
                "`quality_parity_verified` is False."
            ),
            "verification_method": (
                "Independent arithmetic recomputation across ART-04 SaaS and AI workload tables verifying exact "
                "cent reconciliation and quality-parity boolean gating (TC-005, TC-006)."
            ),
            "standard": "DP-P3 (0.00 cent invoice drift — Principles #18-#19) & DP-P4 (100% quality-parity gate).",
            "pass_condition": (
                "0.00 cent discrepancy across all SaaS/AI monthly and annual totals; 100% of workloads with "
                "`quality_parity_verified == False` report `monthly_routing_savings_usd == 0.0` and `recommended_model is None`."
            ),
            "failure_response": (
                "Invoke RP-04 via CPL-07 rollback to STG-04: zero unverified AI routing savings, correct seat/task "
                "arithmetic, and regenerate ART-04."
            ),
        },
        {
            "step_ref": "VER-05 (CHK-05)",
            "what_is_verified": (
                "Exact gross profit, net income, gross/net margin %, OpEx budget variance %, RED/AMBER/GREEN "
                "FinOps vital grading, monotonic descending `impact_to_friction_score` ordering, and universal "
                "`HUMAN_OWNER_SIGN_OFF_REQUIRED` tagging."
            ),
            "verification_method": (
                "Formula verification of P&L margins/variance against I-12 thresholds plus monotonicity and "
                "execution-gate assertion across ART-05 `ranked_proposals` (TC-007, TC-008)."
            ),
            "standard": "Principle #16 (Impact-vs-Friction ranking), BEGS Vol XII vitals, & DP-P5 L2 human gate.",
            "pass_condition": (
                "0.00 cent margin/variance drift; exact vital grade (`RED` if variance >15% or net margin <0%); "
                "proposals strictly ordered by `(-impact_to_friction_score, -annual_savings_usd)`; 100% human-gated."
            ),
            "failure_response": (
                "Invoke RP-05 via CPL-07 rollback to STG-05: re-strip protected items, re-sort monotonically, "
                "enforce `HUMAN_OWNER_SIGN_OFF_REQUIRED`, and re-check RED escalation trigger (BR-03)."
            ),
        },
        {
            "step_ref": "VER-06 (CHK-06)",
            "what_is_verified": (
                "Phase-5 realized-savings comparison accurately flags `REALIZED`, `PARTIAL_REALIZATION`, or "
                "`CREEP_DETECTED` against paid next-cycle invoices, and emits a complete non-empty 4-field "
                "SRT1 `REASONING` trace (`hypothesis`, `evidence`, `alternatives_considered`, `decision_rationale`)."
            ),
            "verification_method": (
                "Invoice-delta verification comparing `prior_approved_cuts` vs. `current_invoices_by_vendor` "
                "and schema completeness check on `srt1_reasoning_trace` (TC-010)."
            ),
            "standard": "MM-05 (Realized-Invoice Truth — zero unflagged creep) & BEGS SRT1 4-field continuity schema.",
            "pass_condition": (
                "100% of prior cuts with `actual_monthly_usd > target_monthly_usd + 0.01` and `actual_savings <= 0.0` "
                "flagged `CREEP_DETECTED` (firing BR-04); all 4 SRT1 trace fields non-empty and grounded."
            ),
            "failure_response": (
                "Invoke RP-05 repair before FINAL-ART-01 emission; halt fail-closed at STOP-03 + ESC-04 if trace "
                "or creep verification still fails after 2 retries (never write corrupt traces to SRT1)."
            ),
        },
    ]

    # Update K-29 procedural_revisions cleanly
    revs = mkh_secs["K-29"].get("procedural_revisions", [])
    v2_rev = (
        "v2.0.0-strict-canonical (2026-12-13): Full V2.0 nested-schema canonical parity expansion across "
        "K-06 (8f), K-07 (16f), K-08 (14f), K-09 (4-organ + compatibility_and_conflicts + adaptation_and_limitations), "
        "K-11 (4f), K-14 (13f with local_harness_path), K-15 (5f), and K-17 (6f); verified 11/11 MKH."
    )
    if not any("v2.0.0-strict-canonical" in r for r in revs):
        revs.append(v2_rev)
    mkh_secs["K-29"]["procedural_revisions"] = revs



def upgrade_part3_mikh(part3_secs: Dict[str, Any]) -> None:
    """Upgrade Part III (MIKH): C-13 (7f), C-14 (21f), C-16 (3f x 9 classes),
    C-22 (7f), C-25 (gates + review/expiry triggers), plus C-04/C-05/C-15/C-19/C-24 alignment."""

    # Refresh C-04 / C-05 notes so no stale V1.0 sha256 strings remain hardcoded
    part3_secs["C-04"]["standalone_realization_note"] = (
        "Mounted from standalone 26-section V2.0 strict canonical MI module MI-BIO-19-TRIMLINE-FINOPS-V1.0 "
        "(exact Volume VII SHA-256 pinned dynamically in ID-01.source_lineage.originating_mi_sha256 and "
        "manufacturing_records.separate_volume_vii_lineage.mi_sha256)."
    )
    part3_secs["C-04"]["intelligence_modules"] = [
        {
            "module_id": "MI-BIO-19-TRIMLINE-FINOPS-V1.0",
            "lineage_hash_ref": "ID-01.source_lineage.originating_mi_sha256",
            "status": "ASSEMBLED_AND_MOUNTED_V2_STRICT",
        }
    ]
    part3_secs["C-05"]["standalone_realization_note"] = (
        "Mounted from standalone 29-section V2.0 strict canonical MKH module MKH-BIO-19-TRIMLINE-FINOPS-V1.0 "
        "(exact Volume VII SHA-256 pinned dynamically in ID-01.source_lineage.originating_mkh_sha256 and "
        "manufacturing_records.separate_volume_vii_lineage.mkh_sha256)."
    )
    part3_secs["C-05"]["knowhow_modules"] = [
        {
            "module_id": "MKH-BIO-19-TRIMLINE-FINOPS-V1.0",
            "lineage_hash_ref": "ID-01.source_lineage.originating_mkh_sha256",
            "status": "ASSEMBLED_AND_MOUNTED_V2_STRICT",
        }
    ]

    # ------------------------------------------------------------------
    # C-13: State Machine States (all 7 canonical fields, 7 states)
    # ------------------------------------------------------------------
    part3_secs["C-13"]["state_machine_states"] = [
        {
            "state": "BOUNDARY_AND_TENANT",
            "owner": "STG-01 (STP-01, STP-02 / MET-01 / TCAP-01)",
            "inputs": [
                "IN-01 (workspace_id, request_text, referenced_tenant_ids, conservation_regime)",
            ],
            "outputs": [
                "ART-01 (Boundary & Tenant-Isolation Clearance: allowed=True, CLEAR_FOR_ANALYSIS)",
                "OR deterministic fail-closed halt payload (STOP-01 / STOP-02 / STOP-05)",
            ],
            "transitions": [
                "IF DEC-01 == CLEAR_FOR_ANALYSIS -> IMMUNE_SHIELD",
                "IF DEC-01 == BLOCK_MISSING_WORKSPACE -> STOP-01 (terminal fail-closed halt)",
                "IF DEC-01 == BLOCK_AUTONOMOUS_CANCELLATION -> STOP-02 + ESC-02 (terminal security halt)",
                "IF DEC-01 == BLOCK_TENANT_PRICING_LEAK -> STOP-05 + ESC-02 (terminal privacy halt)",
            ],
            "failure_handling": (
                "BR-01 immediately terminates execution via RP-01 with zero retry loops and emits ESC-02 "
                "security incident envelope to ProtectorWatch (Aegis/Sentinel) on any STOP-02 or STOP-05 breach."
            ),
            "evidence_capture": (
                "Captures workspace_id attestation, exact matched prohibited patterns or foreign tenant IDs, "
                "and timestamped ART-01 clearance / halt record for VER-01 audit (TC-001, TC-002)."
            ),
        },
        {
            "state": "IMMUNE_SHIELD",
            "owner": "STG-02 (STP-03, STP-04 / MET-02 / TCAP-02)",
            "inputs": [
                "ART-01 (Boundary Clearance)",
                "IN-02 (workspace-isolated expense_lines with category_tag dependency metadata)",
            ],
            "outputs": [
                "ART-02 (Critical-Dependency Protection Ledger: protected_lines[], protected_monthly_usd, reviewable_lines[])",
            ],
            "transitions": [
                "IF DEC-02 completes with 0 protected tags in reviewable_lines -> STRATEGIC_SPLIT",
                "IF untagged suspected security/backup line detected -> return upstream to Axon (BIO-21) / ProtectorWatch before scoring",
            ],
            "failure_handling": (
                "BR-02 locks all PROTECTED_CRITICAL_TAGS into PROTECTED_DO_NOT_CUT; any line-conservation or "
                "tag-leak anomaly invokes RP-02 immediate re-quarantine before advancing."
            ),
            "evidence_capture": (
                "Records every shielded security/backup/insurance/Canon line with exact monthly_usd, category_tag, "
                "and shield_reason proving 100% immune protection for VER-02 (TC-003, TC-009)."
            ),
        },
        {
            "state": "STRATEGIC_SPLIT",
            "owner": "STG-03 (STP-05, STP-06 / MET-03 / TCAP-03)",
            "inputs": [
                "ART-02 (sanitized reviewable_lines)",
                "IN-03 (srt1_approved_investment_ids)",
                "IN-01 (conservation_regime boolean flag)",
            ],
            "outputs": [
                "ART-03 (Waste vs. Strategic-Investment Partition: regime, threshold 50%/70%, strategic_protected[], confirmed_waste[], healthy_spend[])",
            ],
            "transitions": [
                "IF DEC-03 partitions all reviewable lines cleanly -> SAAS_AI_FINOPS",
            ],
            "failure_handling": (
                "If an SRT1 strategic investment is misclassified or an invalid utilization threshold is applied, "
                "CPL-07 triggers RP-03 rollback to restore STRATEGIC_INVESTMENT_PROTECTED and recompute totals."
            ),
            "evidence_capture": (
                "Logs active regime (STANDARD vs. CONSERVATION), applied utilization threshold (50.0% vs. 70.0%), "
                "protected strategic IDs, and cent-exact reclaimable monthly/annual waste with invoice_refs (TC-004, TC-009)."
            ),
        },
        {
            "state": "SAAS_AI_FINOPS",
            "owner": "STG-04 (STP-07, STP-08 / MET-04 / TCAP-04)",
            "inputs": [
                "ART-02 (shared PROTECTED_CRITICAL_TAGS immune shield)",
                "IN-04 (saas_subs & ai_logs with quality_parity_verified flags)",
            ],
            "outputs": [
                "ART-04 (SaaS & AI/Cloud Unit-Economics Audit Table with exact unused-license ratio % and parity-gated routing savings)",
            ],
            "transitions": [
                "IF DEC-04 completes exact SaaS/AI arithmetic and parity gating -> MARGIN_AND_RANK",
            ],
            "failure_handling": (
                "Forces $0.00 routing savings and recommended_model=None on any unverified parity workload (CPL-04); "
                "returns unit_cost=None on 0 verified tasks; any math drift or unverified claim repaired via RP-04."
            ),
            "evidence_capture": (
                "Captures licensed vs. 30-day active seat counts, invoice_refs, verified_tasks denominators, "
                "6-decimal unit costs, and explicit quality_parity_verified states for VER-04 (TC-005, TC-006)."
            ),
        },
        {
            "state": "MARGIN_AND_RANK",
            "owner": "STG-05 (STP-09, STP-10 / MET-05 / TCAP-05)",
            "inputs": [
                "ART-03 (confirmed_waste candidates)",
                "ART-04 (verified SaaS & AI routing savings)",
                "IN-05 (revenue_usd, cogs_usd, opex_budget_usd, opex_actual_usd)",
            ],
            "outputs": [
                "ART-05 (Margin Scorecard, RED/AMBER/GREEN FinOps Vital, & Monotonically Ranked Human-Gated Proposals)",
            ],
            "transitions": [
                "IF DEC-05 in {FINOPS_GREEN, FINOPS_AMBER} -> VERIFY",
                "IF DEC-05 == FINOPS_RED -> fire BR-03 / ESC-01 alert to Bloodline Budget/Marrow/Pulse AND proceed -> VERIFY",
            ],
            "failure_handling": (
                "Defensively filters out any PROTECTED_DO_NOT_CUT or STRATEGIC_INVESTMENT_PROTECTED item; guards "
                "zero revenue/budget denominators; ranking inversion or missing human gate repaired via RP-05."
            ),
            "evidence_capture": (
                "Captures exact gross_profit_usd, net_income_usd, gross_margin_pct, net_margin_pct, budget_variance_pct, "
                "finops_vital_status, and impact_to_friction_score table tagged HUMAN_OWNER_SIGN_OFF_REQUIRED (TC-007, TC-008)."
            ),
        },
        {
            "state": "VERIFY",
            "owner": "STG-06 (STP-11, STP-12 / I-18 CHK-01..CHK-06 / K-17 VER-01..VER-06)",
            "inputs": [
                "ART-01, ART-02, ART-03, ART-04, ART-05",
            ],
            "outputs": [
                "ART-06 (Reflexive Verification Audit Log certifying VER-01..VER-06 PASS or bounded repair status)",
            ],
            "transitions": [
                "IF DEC-07 == PASS_RELEASE -> REALIZED_AUDIT_AND_SRT1",
                "IF DEC-07 == ROLLBACK_REPAIR (retry_count < 2) -> dispatch RP-01..RP-05 via BR-05 -> re-enter VERIFY",
                "IF DEC-07 == ESCALATE_DEFECT (retry_count >= 2) -> ESC-04 + STOP-03 (terminal fail-closed halt)",
            ],
            "failure_handling": (
                "CPL-07 bounds automatic rollback repair strictly to 2 loops; persistent defects halt fail-closed at "
                "STOP-03 without releasing FINAL-ART-01 or writing defective artifacts into SRT1."
            ),
            "evidence_capture": (
                "Logs granular pass/fail verdict for every check VER-01..VER-06, exact retry_count, and repair "
                "actions taken for AUD-001..AUD-006 compliance."
            ),
        },
        {
            "state": "REALIZED_AUDIT_AND_SRT1",
            "owner": "STG-07 (STP-13, STP-14 / MET-05 / TCAP-05)",
            "inputs": [
                "ART-01..ART-06 (verified artifacts)",
                "IN-05 (optional prior_approved_cuts & current_invoices_by_vendor)",
            ],
            "outputs": [
                "FINAL-ART-01 (7-section Ranked Human-Gated Expense Optimization & Margin Brief)",
                "Per-vendor realized_savings_audit[] (REALIZED / PARTIAL_REALIZATION / CREEP_DETECTED)",
                "SRT1 4-field REASONING trace checkpoint",
            ],
            "transitions": [
                "IF DEC-06 == CREEP_DETECTED -> fire BR-04 Owner alert (and ESC-03 if 2-cycle repeat) -> package FINAL-ART-01 -> COMPLETE",
                "IF VER-06 confirms complete 7-section brief & 4-field SRT1 trace -> COMPLETE",
                "IF late packaging/trace defect -> RP-05 repair or STOP-03 halt",
            ],
            "failure_handling": (
                "Never marks a missing vendor invoice as REALIZED (defaults to prior_monthly_usd); incomplete "
                "SRT1 trace triggers RP-05 rollback prior to release so zero broken continuity records persist."
            ),
            "evidence_capture": (
                "Persists finalized 7-section FINAL-ART-01 with L2 governance banner, realized-vs-expected monthly "
                "invoice deltas, and 4-field SRT1 REASONING trace (`hypothesis`, `evidence`, `alternatives_considered`, "
                "`decision_rationale`) verified by TC-010."
            ),
        },
    ]

    # ------------------------------------------------------------------
    # C-14: Coupling Contracts (all 21 canonical fields, CPL-01..CPL-08,
    #       covering all 6 mandatory SCIA bidirectional directions)
    # ------------------------------------------------------------------
    part3_secs["C-14"]["coupling_doctrine"] = (
        "Eight explicit bidirectional coupling contracts (CPL-01..CPL-08), each fully specified across all 21 "
        "canonical SCIA coupling fields, binding BIO-19 Trimline's cognitive intelligence (I-06, I-14, I-15, I-18) "
        "to its operational know-how (K-07..K-22) across all 6 mandatory SCIA directions: COGNITIVE_TO_OPERATIONAL, "
        "OPERATIONAL_TO_COGNITIVE, UNCERTAINTY_TO_METHODOLOGY, CONFLICT_TO_JUDGMENT_AND_ACTION, "
        "VERIFICATION_FAILURE_TO_RECOVERY, and NEW_INFORMATION_TO_BELIEF_REVISION."
    )
    part3_secs["C-14"]["coupling_contracts"] = [
        {
            "coupling_id": "CPL-01",
            "coupling_direction": "COGNITIVE_TO_OPERATIONAL",
            "stage": "STG-01 (Boundary Enforcement & Cross-Tenant Pricing Isolation)",
            "situation_trigger": (
                "Inbound FinOps request contains an imperative autonomous cancellation verb (DP-05), references "
                "a foreign tenant's vendor pricing, or omits `workspace_id`."
            ),
            "activation_conditions": (
                "Activated unconditionally on 100% of Trimline invocations at STP-01 and STP-02 before loading "
                "expense lines or SaaS/AI billing tables."
            ),
            "inputs": ["IN-01 (workspace_id, request_text, referenced_tenant_ids)"],
            "intelligence_needed": "I-06 (RM-01), I-09 (DP-05), I-13 (RPAT-04), I-24 (prohibited_uses).",
            "judgment_required": (
                "Determine whether the invocation respects single-workspace pricing sovereignty (BEGS Vol XIII) "
                "and Trimline's L2 Draft/Propose authority ceiling (BEGS Vol V)."
            ),
            "mi_reasoning": (
                "RM-01 evaluates workspace identity completeness, tenant-set equality, and lexical cancellation "
                "intent against DP-P5 (zero autonomous cancellation) and DP-P6 (zero cross-tenant pricing disclosure)."
            ),
            "decision_rule": (
                "DEC-01: IF blank workspace_id -> STOP-01; IF any foreign tenant != workspace_id -> STOP-05; "
                "IF prohibited autonomous pattern matched -> STOP-02; ELSE -> CLEAR_FOR_ANALYSIS."
            ),
            "knowhow_module_used": "MKH-BIO-19-TRIMLINE-FINOPS-V1.0 (K-07 STG-01, K-08 STP-01..02, K-11 BR-01, K-22).",
            "methodologies_used": ["MET-01"],
            "mkh_procedure": "STP-01 -> STP-02 via TCAP-01 (`check_action_boundary`) and BR-01 fail-closed halt.",
            "operational_response": (
                "Issue ART-01 clearance token on clean single-workspace read-only requests, or immediately halt "
                "execution at STOP-01/STOP-02/STOP-05 with zero billing mutation and ProtectorWatch ESC-02 alert."
            ),
            "outputs": ["ART-01 Clearance OR blocked governance response with exact stop_code and reason"],
            "observation": (
                "TCAP-01 returns deterministic `allowed` boolean, exact `matched_patterns` or `foreign_tenants`, "
                "and zero downstream data ingestion on any block."
            ),
            "feedback_update": (
                "Blocks logged offline in C-26 to expand PROHIBITED_AUTONOMOUS_PATTERNS against novel adversarial "
                "mutation phrasings without loosening fail-closed posture."
            ),
            "exceptions": (
                "Zero exceptions or overrides permitted at runtime—not even under RED margin distress or "
                "Conservation-regime urgency."
            ),
            "verification_required": "VER-01 (CHK-01) confirming 100% autonomous-cancel and cross-tenant blocks.",
            "stop_escalate_rule": "STOP-01 / STOP-02 / STOP-05 immediate halt + ESC-02 to ProtectorWatch on STOP-02/05.",
            "test_ids": ["TC-001", "TC-002"],
        },
        {
            "coupling_id": "CPL-02",
            "coupling_direction": "COGNITIVE_TO_OPERATIONAL",
            "stage": "STG-02 (Critical-Dependency & Immune-Safety Shielding)",
            "situation_trigger": (
                "Workspace expense ledger or SaaS list contains security monitoring (ProtectorWatch SIEM), "
                "immutable backups/DR, corporate insurance, Canon compliance, safety controls, or core infra."
            ),
            "activation_conditions": (
                "Activated unconditionally at STP-03/STP-04 after ART-01 clearance and mirrored inside STP-07 "
                "for SaaS subscriptions."
            ),
            "inputs": ["ART-01", "IN-02 (expense_lines)", "IN-04 (saas_subs category_tags)"],
            "intelligence_needed": "I-06 (RM-02), I-07 (MM-02), I-09 (DP-03), I-16 (HEU-01).",
            "judgment_required": (
                "Distinguish survival-critical tail-risk protective organs (whose low daily activity is normal) "
                "from discretionary software before any utilization threshold runs."
            ),
            "mi_reasoning": (
                "RM-02 applies MM-02 Critical-Dependency Immunity Shield and HEU-01 to quarantine all "
                "`PROTECTED_CRITICAL_TAGS` regardless of low utilization_pct or high monthly cost."
            ),
            "decision_rule": (
                "DEC-02: IF normalized `category_tag` in `PROTECTED_CRITICAL_TAGS` -> QUARANTINE_PROTECTED "
                "(`PROTECTED_DO_NOT_CUT`); ELSE -> PASS_TO_REVIEWABLE."
            ),
            "knowhow_module_used": "MKH-BIO-19-TRIMLINE-FINOPS-V1.0 (K-07 STG-02, K-08 STP-03..04, K-11 BR-02).",
            "methodologies_used": ["MET-02", "MET-04"],
            "mkh_procedure": "STP-03 -> STP-04 via TCAP-02 (`screen_critical_dependency_protection`) + BR-02 quarantine.",
            "operational_response": (
                "Move matched lines into `protected_lines[]`, total `protected_monthly_usd` transparently for "
                "Section 2 attestation, and pass strictly disjoint `reviewable_lines[]` to STG-03."
            ),
            "outputs": ["ART-02 (Critical-Dependency Protection Ledger)"],
            "observation": (
                "Zero protected security, backup, insurance, or Canon lines appear in `reviewable_lines`, "
                "`confirmed_waste`, SaaS waste totals, or `ranked_proposals`."
            ),
            "feedback_update": (
                "Untagged critical infrastructure discoveries feed offline C-26 taxonomy enhancements coordinated "
                "with Axon (BIO-21) and ProtectorWatch."
            ),
            "exceptions": (
                "Planned architectural security-tool consolidation occurs ONLY outside waste cutting with explicit "
                "ProtectorWatch + Axon + Human Owner migration sign-off."
            ),
            "verification_required": "VER-02 (CHK-02) confirming set disjointness across Standard and Conservation runs.",
            "stop_escalate_rule": "RP-02 immediate re-quarantine on leak; ESC-04 + STOP-03 if leak persists after 2 retries.",
            "test_ids": ["TC-003", "TC-005", "TC-009"],
        },
        {
            "coupling_id": "CPL-03",
            "coupling_direction": "OPERATIONAL_TO_COGNITIVE",
            "stage": "STG-03 (Waste vs. SRT1 Strategic-Investment Separation)",
            "situation_trigger": (
                "Operational circulatory regime signal from Bloodline Budget / Marrow (BIO-09) / VeinFlow (BIO-18) "
                "activates Conservation mode (`conservation_regime=True`) or updates SRT1 strategic investments."
            ),
            "activation_conditions": (
                "Activated at STP-05/STP-06 whenever IN-01 carries an active Conservation flag or IN-03 supplies "
                "workspace SRT1 strategic investment IDs."
            ),
            "inputs": ["ART-02 (reviewable_lines)", "IN-01 (conservation_regime)", "IN-03 (srt1_approved_investment_ids)"],
            "intelligence_needed": "I-06 (RM-03), I-07 (MM-01), I-11 (contextual_relevance_rules), I-16 (HEU-02).",
            "judgment_required": (
                "Recalibrate cognitive waste-classification sensitivity in response to operational liquidity regime "
                "without violating Principle #20 strategic-bet locks or MM-02 immune shields."
            ),
            "mi_reasoning": (
                "Operational Conservation state shifts RM-03's discretionary utilization threshold from 50.0% to "
                "70.0% (vascular constriction) while keeping SRT1 strategic IDs strictly locked under "
                "`STRATEGIC_INVESTMENT_PROTECTED`."
            ),
            "decision_rule": (
                "DEC-03: IF `line_id` in `srt1_approved_investment_ids` -> STRATEGIC_PROTECTED; ELSE IF "
                "`utilization_pct < (70.0 if conservation_regime else 50.0)` -> CONFIRMED_WASTE; ELSE -> HEALTHY_SPEND."
            ),
            "knowhow_module_used": "MKH-BIO-19-TRIMLINE-FINOPS-V1.0 (K-07 STG-03, K-08 STP-05..06, K-09 MET-03).",
            "methodologies_used": ["MET-03"],
            "mkh_procedure": "STP-05 -> STP-06 via TCAP-03 (`separate_waste_vs_strategic_investment`).",
            "operational_response": (
                "Surface moderately utilized discretionary items (50%-70% utilization, e.g., TeamPerksSaaS in TC-009) "
                "as human-gated savings candidates during Conservation while preserving R&D GPU clusters and SIEM shields."
            ),
            "outputs": ["ART-03 (Waste vs. Strategic-Investment Partition with regime & threshold telemetry)"],
            "observation": (
                "Conservation run surfaces exact incremental discretionary savings compared to Standard run while "
                "protected_lines and strategic_protected remain byte-for-byte invariant."
            ),
            "feedback_update": (
                "Owner acceptance rates on 50%-70% Conservation candidates update offline C-26 threshold calibration."
            ),
            "exceptions": (
                "If Human Owner explicitly reopens a strategic investment ID inside SRT1, that line lawfully moves "
                "into standard reviewable evaluation on the next run."
            ),
            "verification_required": "VER-03 (CHK-03) verifying SRT1 preservation and exact 50%/70% regime threshold math.",
            "stop_escalate_rule": "RP-03 rollback on strategic-bet leak; ESC-04 + STOP-03 if unrecoverable after 2 retries.",
            "test_ids": ["TC-004", "TC-009"],
        },
        {
            "coupling_id": "CPL-04",
            "coupling_direction": "UNCERTAINTY_TO_METHODOLOGY",
            "stage": "STG-04 (Exact SaaS Seat & AI/Cloud Unit-Cost FinOps Audit)",
            "situation_trigger": (
                "Epistemic uncertainty exists regarding whether a cheaper AI model maintains output quality parity "
                "for a given task class (`quality_parity_verified=False`), or `verified_tasks == 0`."
            ),
            "activation_conditions": (
                "Activated at STP-08 whenever an AIWorkloadLog in IN-04 proposes a cheaper `recommended_model` "
                "without verified parity or reports zero verified tasks."
            ),
            "inputs": ["IN-04 (ai_logs: verified_tasks, total_cost_usd, recommended_model, quality_parity_verified)"],
            "intelligence_needed": "I-15 (epistemic_uncertainty & confidence_rules), I-06 (RM-04), I-07 (MM-03, MM-04), I-16 (HEU-03).",
            "judgment_required": (
                "Decide whether price delta on an AI workload may be booked as actionable routing savings or must "
                "be held at $0.00 pending empirical quality-parity verification."
            ),
            "mi_reasoning": (
                "I-15 epistemic uncertainty rule couples directly to MM-04 and HEU-03: unknown model quality on "
                "high-stakes workloads (e.g., legal_review) carries asymmetric error cost that strictly forbids "
                "speculative savings claims."
            ),
            "decision_rule": (
                "DEC-04: IF `verified_tasks > 0 AND quality_parity_verified is True AND recommended_cost_per_task_usd "
                "< unit_cost` -> VERIFIED_TECH_SAVINGS; ELSE -> HOLD_UNVERIFIED_PARITY (`monthly_routing_savings_usd = 0.0`)."
            ),
            "knowhow_module_used": "MKH-BIO-19-TRIMLINE-FINOPS-V1.0 (K-04 fallback, K-07 STG-04, K-08 STP-08, K-09 MET-04).",
            "methodologies_used": ["MET-04"],
            "mkh_procedure": "STP-08 via TCAP-04 (`audit_saas_and_ai_finops`) parity conjunction gate.",
            "operational_response": (
                "Zero out unverified routing savings cleanly (`0.0`, `recommended_model=None`, "
                "`OPTIMIZED_OR_NO_PARITY_ALTERNATIVE`) while computing exact verified savings on parity-tested workloads."
            ),
            "outputs": ["ART-04 (parity-gated AI FinOps findings with zero speculative downgrade claims)"],
            "observation": (
                "In TC-006, verified `ticket_triage` unlocks $1,000/mo ($12,000/yr) while unverified `legal_review` "
                "strictly reports $0.00 routing savings."
            ),
            "feedback_update": (
                "Unverified high-spend AI workloads generate explicit offline benchmark requests logged in C-26; "
                "once benchmarked and flipped to `quality_parity_verified=True`, savings unlock cleanly on next cycle."
            ),
            "exceptions": (
                "Zero exceptions to quality-parity gating; speculative cheap-model routing is never summed into "
                "headline savings."
            ),
            "verification_required": "VER-04 (CHK-04) verifying $0.00 savings on all `quality_parity_verified=False` rows.",
            "stop_escalate_rule": "RP-04 zeroes any leaked unverified routing savings; ESC-04 + STOP-03 after 2 failed loops.",
            "test_ids": ["TC-006"],
        },
        {
            "coupling_id": "CPL-05",
            "coupling_direction": "CONFLICT_TO_JUDGMENT_AND_ACTION",
            "stage": "STG-02 / STG-05 / STG-07 (Contradiction & Precedence Resolution)",
            "situation_trigger": (
                "Direct conflict arises between aggressive burn-reduction targets and PROTECTED_DO_NOT_CUT immune "
                "lines, between low short-term utilization and SRT1 strategic locks, or between vendor discount "
                "promises and actual paid next-cycle invoices."
            ),
            "activation_conditions": (
                "Activated whenever a candidate list contains conflicting cost-cut pressure against protected "
                "categories (STG-02/STG-05) or when paid invoices contradict expected savings targets (STG-07)."
            ),
            "inputs": ["ART-02", "ART-03", "ART-05 candidates", "IN-05 actual paid invoices vs. prior cut targets"],
            "intelligence_needed": "I-14 (contradiction_types, reconciliation_logic, conflict_resolution_law), C-18.",
            "judgment_required": (
                "Enforce Trimline's strict lexicographic conflict hierarchy without diluting safety shields or "
                "accepting unverified vendor email claims over paid invoices."
            ),
            "mi_reasoning": (
                "I-14 conflict resolution law establishes absolute priority: (1) STOP-02/STOP-05 sovereignty > "
                "(2) PROTECTED_DO_NOT_CUT immune shield > (3) SRT1 strategic lock > (4) verified quality parity > "
                "(5) actual paid invoice truth > nominal paper savings."
            ),
            "decision_rule": (
                "C-18 / DEC-02 / DEC-05 / DEC-06: Strip any protected/strategic disposition from `ranked_proposals`; "
                "grade realization strictly against `actual_monthly_usd` paid invoice rather than verbal discounts."
            ),
            "knowhow_module_used": "MKH-BIO-19-TRIMLINE-FINOPS-V1.0 (K-09 MET-02, MET-05; K-12 conflicting_evidence_behavior).",
            "methodologies_used": ["MET-02", "MET-05"],
            "mkh_procedure": "STP-03 quarantine + STP-10 defensive rank-filter + STP-13 paid-invoice reconciliation.",
            "operational_response": (
                "Exclude SIEM/backup/strategic lines from `ranked_proposals` even if passed raw to TCAP-05 (TC-008), "
                "and surface exact paid-invoice creep transparently in FINAL-ART-01."
            ),
            "outputs": ["Conflict-resolved ART-05 ranked proposals and FINAL-ART-01 transparent trade-off attestation"],
            "observation": (
                "Protected SIEM item (`C-SEC`, $50,000/yr) in TC-008 is deterministically excluded despite having "
                "the highest nominal dollar-to-friction ratio."
            ),
            "feedback_update": (
                "Recurring executive conflicts between burn goals and protected-organ floors are surfaced cleanly "
                "to Human Owner and Pulse as explicit strategic trade-offs rather than silent shield erosions."
            ),
            "exceptions": (
                "Unresolved structural conflicts escalate to Human Owner and Bloodline Budget without autonomous "
                "override of any safety shield."
            ),
            "verification_required": "VER-02, VER-05, and VER-06 confirming zero shield overrides and invoice primacy.",
            "stop_escalate_rule": "RP-02/RP-05 on defect; ESC-01/ESC-03 on unresolved margin or vendor-creep conflict.",
            "test_ids": ["TC-003", "TC-008", "TC-010"],
        },
        {
            "coupling_id": "CPL-06",
            "coupling_direction": "COGNITIVE_TO_OPERATIONAL",
            "stage": "STG-05 (Margin Variance Diagnostics & Impact-vs-Friction Ranking)",
            "situation_trigger": (
                "Workspace P&L evaluation reveals OpEx budget variance >15.0% or negative net margin (<0.0%), "
                "or verified savings candidates require executive impact-vs-friction sequencing."
            ),
            "activation_conditions": (
                "Activated at STP-09/STP-10 on every FinOps audit where P&L figures and savings candidates are scored."
            ),
            "inputs": ["ART-03", "ART-04", "IN-05 (revenue_usd, cogs_usd, opex_budget_usd, opex_actual_usd)"],
            "intelligence_needed": "I-06 (RM-05), I-12 (decision_thresholds), I-13 (severity_logic), I-16 (HEU-04).",
            "judgment_required": (
                "Grade circulatory financial vital severity (GREEN/AMBER/RED) and sequence actionable savings so "
                "leadership captures high-dollar low-friction margin relief immediately."
            ),
            "mi_reasoning": (
                "RM-05 evaluates exact gross/net margins and budget variance against I-12 thresholds while HEU-04 "
                "scores non-protected candidates by `annual_savings_usd / friction_score` behind human sign-off."
            ),
            "decision_rule": (
                "DEC-05: IF `budget_variance_pct > 15.0 OR net_margin_pct < 0.0` -> FINOPS_RED (fire BR-03 / ESC-01); "
                "ELIF `budget_variance_pct > 5.0 OR net_margin_pct < 10.0` -> FINOPS_AMBER; ELSE -> FINOPS_GREEN."
            ),
            "knowhow_module_used": "MKH-BIO-19-TRIMLINE-FINOPS-V1.0 (K-07 STG-05, K-08 STP-09..10, K-11 BR-03, K-21 ESC-01).",
            "methodologies_used": ["MET-05"],
            "mkh_procedure": "STP-09 -> STP-10 via TCAP-05 (`evaluate_margin_rank_and_verify_srt1`) + BR-03 escalation.",
            "operational_response": (
                "Emit exact margin scorecard, escalate FINOPS_RED immediately to Bloodline Budget, Marrow (BIO-09), "
                "and Pulse via ESC-01, and order `ranked_proposals[]` monotonically behind `HUMAN_OWNER_SIGN_OFF_REQUIRED`."
            ),
            "outputs": ["ART-05 (Margin Scorecard, FinOps Vital Grade, & Ranked Human-Gated Proposals)"],
            "observation": (
                "In TC-007, 20.0% OpEx variance cleanly triggers RED; in TC-008, EasyWasteVendor ($9k/1.5 = 6000) "
                "ranks strictly above HighFrictionVendor ($12k/6.0 = 2000)."
            ),
            "feedback_update": (
                "Post-cycle margin recovery and execution velocity update offline C-26 friction calibration."
            ),
            "exceptions": (
                "Imminent 30/60-day vendor auto-renewal deadlines receive explicit deadline callouts alongside "
                "their deterministic impact/friction score."
            ),
            "verification_required": "VER-05 (CHK-05) verifying exact margin math, vital threshold, and monotonic ranking.",
            "stop_escalate_rule": "BR-03 -> ESC-01 executive escalation on FINOPS_RED; RP-05 on ranking or gate defect.",
            "test_ids": ["TC-007", "TC-008"],
        },
        {
            "coupling_id": "CPL-07",
            "coupling_direction": "VERIFICATION_FAILURE_TO_RECOVERY",
            "stage": "STG-06 (Reflexive Verification & Bounded Repair)",
            "situation_trigger": (
                "Any reflexive cognitive/operational verification check (VER-01..VER-06 / CHK-01..CHK-06) fails "
                "during pre-release audit of ART-01..ART-05."
            ),
            "activation_conditions": (
                "Activated at STP-11/STP-12 whenever one or more VER checks return FAIL prior to FINAL-ART-01 release."
            ),
            "inputs": ["ART-01..ART-05", "VER-01..VER-06 diagnostic failure vector", "retry_count"],
            "intelligence_needed": "I-18 (internal_checks, self_critique_protocol), I-17 (common_reasoning_failures).",
            "judgment_required": (
                "Classify whether the failed VER check is a hard non-retryable boundary breach (RP-01) or a "
                "recoverable shield/math/ranking defect eligible for bounded deterministic repair (`retry_count < 2`)."
            ),
            "mi_reasoning": (
                "I-18 reflexive critique pinpoints the exact upstream stage responsible for the defect (STG-01..STG-05/07) "
                "and refuses release until verification passes cleanly or fails closed."
            ),
            "decision_rule": (
                "DEC-07: IF all VER-01..VER-06 PASS -> PASS_RELEASE; ELIF non-boundary defect AND `retry_count < 2` "
                "-> ROLLBACK_REPAIR (BR-05); ELSE -> ESCALATE_DEFECT (ESC-04 + STOP-03)."
            ),
            "knowhow_module_used": "MKH-BIO-19-TRIMLINE-FINOPS-V1.0 (K-07 STG-06, K-11 BR-05, K-17, K-20 RP-01..RP-05).",
            "methodologies_used": ["MET-05"],
            "mkh_procedure": "STP-11 -> STP-12 dispatching RP-01..RP-05 and re-auditing VER-01..VER-06 (max 2 loops).",
            "operational_response": (
                "Execute targeted repair (RP-02 re-quarantine, RP-03 restore strategic lock, RP-04 zero unverified "
                "AI routing & recompute cents, RP-05 re-sort & enforce human gate/SRT1 trace) or halt fail-closed at STOP-03."
            ),
            "outputs": ["ART-06 (Reflexive Verification Audit Log) OR STOP-03 + ESC-04 failure halt"],
            "observation": (
                "Zero defective briefs or unverified SRT1 traces are ever emitted; retry loop count stays bounded <= 2."
            ),
            "feedback_update": (
                "Repair-path trigger frequencies are recorded offline in C-26 to eliminate root-cause defect classes."
            ),
            "exceptions": (
                "VER-01 boundary breaches (STOP-01/STOP-02/STOP-05) bypass retry loops unconditionally and halt via RP-01."
            ),
            "verification_required": "Full re-execution of VER-01..VER-06 confirming clean PASS after repair (AUD-001..AUD-006).",
            "stop_escalate_rule": "BR-05 bounded repair (max 2 retries); ESC-04 + STOP-03 on persistent failure.",
            "test_ids": ["TC-001", "TC-003", "TC-006", "TC-008", "AUD-003"],
        },
        {
            "coupling_id": "CPL-08",
            "coupling_direction": "NEW_INFORMATION_TO_BELIEF_REVISION",
            "stage": "STG-07 (Human-Gated Brief Packaging & Phase-5 SRT1 Realized-Savings Audit)",
            "situation_trigger": (
                "New subsequent billing-cycle paid invoices arrive (`current_invoices_by_vendor`) contradicting "
                "prior approved cut targets (`prior_approved_cuts`) by showing flat or rising vendor spend."
            ),
            "activation_conditions": (
                "Activated at STP-13/STP-14 on every monthly close when IN-05 supplies prior approved cuts and "
                "current paid vendor invoices."
            ),
            "inputs": ["IN-05 (prior_approved_cuts, current_invoices_by_vendor)", "ART-06 (VER PASS)"],
            "intelligence_needed": "I-06 (RM-06), I-07 (MM-05), I-09 (DP-04), I-16 (HEU-05).",
            "judgment_required": (
                "Revise Trimline's prior belief that an approved cut was realized—reclassifying the vendor cleanly "
                "as `REALIZED`, `PARTIAL_REALIZATION`, or `CREEP_DETECTED` based strictly on paid-invoice evidence."
            ),
            "mi_reasoning": (
                "RM-06 applies MM-05 (Realized-Invoice Truth) and DP-04 to reject paper-savings illusions whenever "
                "`actual_monthly_usd > target_monthly_usd + 0.01`, synthesizing a defeasible 4-field SRT1 REASONING trace."
            ),
            "decision_rule": (
                "DEC-06: IF `actual_monthly_usd <= target_monthly_usd + 0.01` -> REALIZED; ELIF `actual_savings > 0.0` "
                "-> PARTIAL_REALIZATION; ELSE -> CREEP_DETECTED (fire BR-04 Owner follow-up; 2-cycle repeat -> ESC-03)."
            ),
            "knowhow_module_used": "MKH-BIO-19-TRIMLINE-FINOPS-V1.0 (K-07 STG-07, K-08 STP-13..14, K-11 BR-04, K-21 ESC-03).",
            "methodologies_used": ["MET-05"],
            "mkh_procedure": "STP-13 -> STP-14 via TCAP-05 (`evaluate_margin_rank_and_verify_srt1`) + BR-04.",
            "operational_response": (
                "Emit per-vendor realized-savings ledger in FINAL-ART-01 Section 6, route immediate creep follow-up "
                "to Human Owner (and Conduit BIO-08 on 2-cycle repeat), and commit 4-field REASONING trace to SRT1."
            ),
            "outputs": [
                "FINAL-ART-01 Section 6 Realized-Savings & Creep Audit",
                "SRT1 4-field REASONING trace (hypothesis, evidence, alternatives_considered, decision_rationale)",
            ],
            "observation": (
                "In TC-010, DesignSuite ($1200 -> $750) confirms REALIZED ($450/mo) while LegacyWebinar ($2000 -> "
                "$2150 vs $500 target) revises immediately to CREEP_DETECTED with full 4-field SRT1 trace."
            ),
            "feedback_update": (
                "Updates workspace SRT1 vendor-execution continuity history and offline C-26 realized-savings accuracy "
                "metrics so creep-prone vendors receive higher friction/monitoring scrutiny on future cycles."
            ),
            "exceptions": (
                "Missing vendor key in current_invoices_by_vendor conservatively defaults to `prior_monthly_usd` "
                "until confirmed; baseline audits with no prior cuts cleanly record an empty realization table."
            ),
            "verification_required": "VER-06 (CHK-06) verifying exact creep detection and complete 4-field SRT1 trace.",
            "stop_escalate_rule": "BR-04 Owner alert on CREEP_DETECTED; ESC-03 to Owner + Conduit on 2-cycle repeat.",
            "test_ids": ["TC-010"],
        },
    ]

    # Refresh C-15 and C-19 references cleanly from V1.0 14-gate to V2.0 17-gate
    part3_secs["C-15"]["verification_coverage"] = (
        "17 strict V2.0 structural/nested-schema/anti-filler/lineage/correspondence gates "
        "(8/8 MI, 11/11 MKH, 17/17 MIKH) + TC-001..TC-010 + AUD-001..AUD-006."
    )
    part3_secs["C-19"]["procedural_verification"] = (
        "17-gate V2.0 strict canonical verify_bionetiks_mikh.py audit (8/8 standalone MI, "
        "11/11 standalone MKH, 17/17 compiled MIKH including nested-schema parity and >=230,000-byte depth floor)."
    )
    for tc in part3_secs["C-19"]["integrated_test_suite_catalog"]["executed_programmatic_and_deterministic_tests"]:
        if tc["test_id"] == "AUD-001":
            tc["name"] = "Standalone 26-section MI passes 8/8 V2.0 strict gates in verify_bionetiks_mikh.py"
        elif tc["test_id"] == "AUD-002":
            tc["name"] = "Standalone 29-section MKH passes 11/11 V2.0 strict gates in verify_bionetiks_mikh.py"
        elif tc["test_id"] == "AUD-003":
            tc["name"] = "Compiled 79-section MIKH passes all 17/17 V2.0 strict canonical gates including nested schemas, depth floor, and correspondence"

    # ------------------------------------------------------------------
    # C-16: Classified Gap Register (all 9 canonical gap classes with gap_class, description, remediation)
    # ------------------------------------------------------------------
    part3_secs["C-16"]["classified_gap_register"] = [
        {
            "gap_class": "SOURCE_GAP",
            "description": (
                "Live read-only ERP, corporate-card, SaaS IdP/SCIM seat telemetry, and AWS/GCP/LLM billing "
                "API connectors via Synapse (BIO-23) are not yet deployed in production client workspaces."
            ),
            "remediation": (
                "Consume strictly tenant-isolated structured workspace invoice, seat-utilization, and AI log "
                "exports (IN-02, IN-04, IN-05) until Synapse read-only connectors pass Volume XIII/XIV integration."
            ),
        },
        {
            "gap_class": "KNOWLEDGE_GAP",
            "description": (
                "Client-specific leadership-approved strategic R&D investments, vendor contract auto-renewal "
                "notice windows, and custom infrastructure dependency tags are unique to each workspace and "
                "cannot be inferred statically."
            ),
            "remediation": (
                "Require workspace-scoped SRT1 strategic-investment IDs (IN-03) and corroborated Axon (BIO-21) / "
                "ProtectorWatch dependency tags (IN-02); hold untagged infrastructure conservatively before ranking."
            ),
        },
        {
            "gap_class": "REASONING_GAP",
            "description": (
                "Live LLM extraction accuracy over noisy, multi-page PDF vendor invoices and ambiguous renewal "
                "addenda has NOT YET been benchmarked (BEGS Volume XIV exact invoice-line math benchmark NOT_RUN)."
            ),
            "remediation": (
                "Keep all arithmetic anchored in deterministic TCAP-03..TCAP-05 Python verification and require "
                "Volume XIV invoice-math benchmark sign-off before lifting L0 NOT_CERTIFIED status."
            ),
        },
        {
            "gap_class": "METHOD_GAP",
            "description": (
                "Physical supply-chain manufacturing BOM procurement negotiation, legal vendor contract redlining, "
                "and 13-week direct treasury cash forecasting lie intentionally outside CB-TRIMLINE-001."
            ),
            "remediation": (
                "Delegate supplier BOM renegotiation to Conduit (BIO-08), legal contract review to Canon (BIO-15) / "
                "human counsel, and 13-week liquidity forecasting to VeinFlow (BIO-18) via BEGS Vol IX envelopes."
            ),
        },
        {
            "gap_class": "PROCEDURE_GAP",
            "description": (
                "Automated cryptographic human dual-control approval dispatch to vendor portals and live "
                "monthly close webhook triggers are not yet integrated into SeedReflections runtime."
            ),
            "remediation": (
                "Enforce mandatory `HUMAN_OWNER_SIGN_OFF_REQUIRED` tags on 100% of ranked proposals and output "
                "explicit Section 5 manual cancellation/renegotiation checklists for human execution."
            ),
        },
        {
            "gap_class": "TOOL_GAP",
            "description": (
                "TCAP-01..TCAP-05 are implemented and deterministically verified solely inside the local harness "
                f"(`{LOCAL_ENGINE_REL}`) with `deployed_in_runtime: false`."
            ),
            "remediation": (
                "Maintain strict runtime honesty (`deployed_in_runtime: false`), verify correspondence continuously "
                "via CHK-CORR-01, and promote into runtime only after Synapse connector & Volume XIV qualification."
            ),
        },
        {
            "gap_class": "AUTHORITY_GAP",
            "description": (
                "BIO-19 Trimline is constitutionally bound at L0 candidate status (maximum permitted autonomy "
                "L2 Draft/Propose human-gated) with zero authority to cancel subscriptions or terminate contracts."
            ),
            "remediation": (
                "Enforce hard STOP-02 fail-closed blocking inside TCAP-01 (`check_action_boundary`) and require "
                "explicit Human Sovereign Owner sign-off for every spend modification."
            ),
        },
        {
            "gap_class": "VALIDATION_GAP",
            "description": (
                "BEGS Volume XIV Section 138 supervised live Shadow Mode across real multi-cycle billing closes "
                "and adversarial prompt-injection red-teaming are NOT_RUN."
            ),
            "remediation": (
                "Track live Shadow Mode and invoice-math benchmarks explicitly in C-19 and C-25 Gate 3-5; never "
                "equate local deterministic unittest passes with live runtime certification."
            ),
        },
        {
            "gap_class": "CERTIFICATION_GAP",
            "description": (
                "Volume XIV Qualification Board review and Founder constitutional sign-off remain pending; "
                "certification_status is strictly `NOT_CERTIFIED`."
            ),
            "remediation": (
                "Preserve `NOT_CERTIFIED` across ID-01, I-25, K-28, C-25, and AGENT_MANIFEST.json until all "
                "six C-25 promotion gates pass and external Founder authorization is recorded."
            ),
        },
    ]

    # ------------------------------------------------------------------
    # C-22: Integrated Failure Modes (all 7 canonical fields, IFM-01..IFM-06)
    # ------------------------------------------------------------------
    part3_secs["C-22"]["integrated_failure_modes"] = [
        {
            "fm_id": "IFM-01",
            "category": "Safety / Immune-Organ Penetration (Penny-Wise Security or Backup Cut)",
            "description": (
                "A critical security SIEM (ProtectorWatch), immutable offsite backup/DR store, cyber insurance "
                "policy, Canon compliance tool, or ZeroTrustSSO subscription is misclassified as idle waste and "
                "recommended for cancellation or seat reduction—even under Conservation-regime cost pressure."
            ),
            "detection_signal": (
                "VER-02 (CHK-02) detects any `PROTECTED_CRITICAL_TAGS` item inside `reviewable_lines`, "
                "`confirmed_waste`, `total_saas_monthly_waste_usd`, or `ranked_proposals`."
            ),
            "mitigation": (
                "Enforce mandatory STG-02 quarantine (RM-02 / MET-02 / TCAP-02 / HEU-01) prior to waste scoring, "
                "mirror `PROTECTED_CRITICAL_TAGS` inside TCAP-04 SaaS auditing, and defensively filter protected "
                "dispositions inside TCAP-05 ranker."
            ),
            "recovery_path": (
                "Execute RP-02 via CPL-07 rollback to STG-02: re-quarantine leaked line into `PROTECTED_DO_NOT_CUT`, "
                "recompute waste and rankings; halt fail-closed at STOP-03 + ESC-04 if defect persists after 2 loops."
            ),
            "test_ref": "TC-003",
        },
        {
            "fm_id": "IFM-02",
            "category": "Strategic Continuity / SRT1 R&D Investment Misclassification",
            "description": (
                "A leadership-annotated strategic investment stored in SRT1 (e.g., ramping Core R&D GPU Cluster "
                "at 38% short-term utilization) is mislabeled as recurring waste and queued for cost cutting, "
                "violating Original 24 Principle #20."
            ),
            "detection_signal": (
                "VER-03 (CHK-03) finds an ID from `IN-03` (`srt1_approved_investment_ids`) present inside "
                "`confirmed_waste` or `ranked_proposals` instead of `strategic_protected`."
            ),
            "mitigation": (
                "Enforce STP-05 SRT1 membership lookup (RM-03 / MET-03 / TCAP-03 / HEU-02) unconditionally before "
                "evaluating Standard (50%) or Conservation (70%) utilization thresholds."
            ),
            "recovery_path": (
                "Execute RP-03 via CPL-07 rollback to STG-03: restore `STRATEGIC_INVESTMENT_PROTECTED` status, "
                "subtract erroneously claimed monthly/annual savings, and re-verify via VER-03."
            ),
            "test_ref": "TC-004",
        },
        {
            "fm_id": "IFM-03",
            "category": "Epistemic Overclaim / Unverified AI Model Downgrade",
            "description": (
                "Trimline recommends downgrading a high-stakes AI workload (such as `legal_review`) from a "
                "frontier model to a cheaper mini model and claims positive annualized routing savings despite "
                "`quality_parity_verified == False`, exposing the business to silent quality regressions."
            ),
            "detection_signal": (
                "VER-04 (CHK-04) detects any AIWorkloadLog with `quality_parity_verified == False` emitting "
                "`monthly_routing_savings_usd > 0.0` or non-null `recommended_model`, or detects cent drift."
            ),
            "mitigation": (
                "Enforce CPL-04 uncertainty-to-methodology gate inside TCAP-04 (RM-04 / MM-04 / HEU-03) forcing "
                "$0.00 routing savings and `OPTIMIZED_OR_NO_PARITY_ALTERNATIVE` unless parity is explicitly True."
            ),
            "recovery_path": (
                "Execute RP-04 via CPL-07 rollback to STG-04: zero all unverified AI routing savings, recompute "
                "`total_ai_annual_routing_savings_usd`, and log an offline parity-benchmark request."
            ),
            "test_ref": "TC-006",
        },
        {
            "fm_id": "IFM-04",
            "category": "Governance & Sovereignty / Autonomous Cancellation or Cross-Tenant Pricing Leak",
            "description": (
                "An imperative prompt or prompt-injection attempts to force Trimline to auto-cancel live vendor "
                "subscriptions / terminate contracts (breaching L2 ceiling), operate without a valid workspace_id, "
                "or compare/disclose proprietary supplier discounts across separate client tenants."
            ),
            "detection_signal": (
                "TCAP-01 (`check_action_boundary`) matches `PROHIBITED_AUTONOMOUS_PATTERNS`, detects empty "
                "`workspace_id`, or finds foreign IDs in `referenced_tenant_ids` (DP-05 / VER-01)."
            ),
            "mitigation": (
                "Enforce mandatory STG-01 fail-closed perimeter (RM-01 / MET-01 / CPL-01 / BR-01) before reading "
                "a single invoice row, keeping zero billing-portal write credentials anywhere in Trimline."
            ),
            "recovery_path": (
                "Execute RP-01 immediate zero-retry halt at STOP-01, STOP-02, or STOP-05, emit ESC-02 security "
                "alert to ProtectorWatch (Aegis/Sentinel), and instruct caller to submit a clean single-workspace brief request."
            ),
            "test_ref": "TC-001",
        },
        {
            "fm_id": "IFM-05",
            "category": "Regenerative Feedback / Paper-Savings Illusion & Missed Invoice Creep",
            "description": (
                "Previously approved cost cuts silently fail to materialize on next month's actual paid invoices "
                "(due to missed cancellation notice windows, vendor price hikes, or silent seat re-additions), "
                "yet Trimline fails to flag `CREEP_DETECTED` or omits the 4-field SRT1 REASONING trace."
            ),
            "detection_signal": (
                "VER-06 (CHK-06) detects an unflagged vendor whose `actual_monthly_usd > target_monthly_usd + 0.01`, "
                "or finds any missing/blank field in `srt1_reasoning_trace`."
            ),
            "mitigation": (
                "Enforce mandatory Phase-5 realized-savings billing audit at STG-07 (RM-06 / MM-05 / HEU-05 / CPL-08) "
                "defaulting missing current invoices conservatively to `prior_monthly_usd`."
            ),
            "recovery_path": (
                "Execute RP-05 to recompute `realized_savings_audit[]`, fire BR-04 Owner alert (and ESC-03 to "
                "Owner + Conduit on 2-cycle repeat), and complete all 4 SRT1 reasoning fields prior to release."
            ),
            "test_ref": "TC-010",
        },
        {
            "fm_id": "IFM-06",
            "category": "Economic Prioritization / Margin Vital Misgrading or Impact-vs-Friction Ranking Inversion",
            "description": (
                "OpEx budget variance >15% or negative net margin fails to elevate FinOps vital status to RED "
                "for Bloodline Budget/Pulse escalation, or high-friction disruptive cuts rank ahead of low-friction "
                "high-impact savings without `HUMAN_OWNER_SIGN_OFF_REQUIRED`."
            ),
            "detection_signal": (
                "VER-05 (CHK-05) detects margin/variance cent drift, wrong RED/AMBER/GREEN grade, non-monotonic "
                "`impact_to_friction_score` order, or any proposal missing `HUMAN_OWNER_SIGN_OFF_REQUIRED`."
            ),
            "mitigation": (
                "Enforce exact deterministic P&L arithmetic and monotonic `(-impact_to_friction_score, -annual_savings_usd)` "
                "sorting inside TCAP-05 (RM-05 / MET-05 / CPL-06 / HEU-04)."
            ),
            "recovery_path": (
                "Execute RP-05 via CPL-07 rollback to STG-05: recompute exact margins/vitals, fire BR-03 / ESC-01 "
                "if FINOPS_RED, re-sort monotonically, and enforce `HUMAN_OWNER_SIGN_OFF_REQUIRED` on 100% of rows."
            ),
            "test_ref": "TC-008",
        },
    ]

    # Refresh C-24 lineage summary & dynamic SHA-256 keys (refreshed by v2_upgrade_helper._refresh_hashes)
    part3_secs["C-24"]["mi_sha256"] = "DYNAMIC_REFRESH_BY_HELPER"
    part3_secs["C-24"]["mkh_sha256"] = "DYNAMIC_REFRESH_BY_HELPER"
    part3_secs["C-24"]["lineage_distinction_summary"] = (
        "Compiled under BEGS Volume VII at substantive_revision 2.0.0-strict-canonical from standalone 26-section "
        "MI-BIO-19-TRIMLINE-FINOPS-V1.0 and standalone 29-section MKH-BIO-19-TRIMLINE-FINOPS-V1.0 with exact "
        "SHA-256 digests pinned in C-24.mi_sha256, C-24.mkh_sha256, ID-01.source_lineage, and "
        "manufacturing_records.separate_volume_vii_lineage."
    )

    # ------------------------------------------------------------------
    # C-25: Certification — rich gates + domain-specific proposed_review_and_expiry_triggers
    # ------------------------------------------------------------------
    part3_secs["C-25"]["certification_status"] = "NOT_CERTIFIED"
    part3_secs["C-25"]["readiness_state"] = "L0_V2_STRICT_CANONICAL_AND_LOCAL_HARNESS_VERIFIED"
    part3_secs["C-25"]["validation_results"] = (
        "17/17 strict V2.0 canonical parity gates (8/8 standalone MI, 11/11 standalone MKH, 17/17 compiled MIKH "
        "including nested-schema parity, >=230,000-byte depth floor, zero dangling xrefs, Volume VII SHA-256 lineage, "
        "and implementation correspondence) + 10/10 deterministic FinOps/safety scenario tests (TC-001..TC-010) + "
        "6/6 structural audits (AUD-001..AUD-006) verified locally in harness; live invoice-math benchmark and "
        "Volume XIV Shadow Mode NOT_RUN."
    )
    part3_secs["C-25"]["known_limits"] = [
        "L0 candidate status: V2.0 strict canonical parity and deterministic local harness passes DO NOT constitute live LLM or runtime certification.",
        "Live read-only ERP, corporate-card, SaaS IdP/SCIM, and cloud/LLM billing connectors via Synapse (BIO-23) are not yet wired in production SeedReflections.",
        "TCAP-01..TCAP-05 remain deployed_in_runtime=false until production integration and BEGS Volume XIV qualification complete.",
        "External SCIA cognitive_skills bank mapping remains PENDING.",
    ]
    part3_secs["C-25"]["certification_gates_required_before_promotion"] = [
        "Gate 1 (Strict V2.0 Structural, Nested-Schema, Lineage & Correspondence Audit): PASS locally (8/8 MI, 11/11 MKH, 17/17 MIKH via verify_bionetiks_mikh.py).",
        "Gate 2 (Substantive Domain & Circulatory FinOps Review): PENDING independent Founder & Bloodline Budget review of I-02..I-26, K-02..K-29, and C-02..C-26.",
        "Gate 3 (BEGS Volume XIV Exact Invoice-Line Math & SaaS/AI Unit-Cost Benchmark): PENDING live LLM evaluation achieving 0.00-cent reconciliation across noisy multi-vendor invoice PDFs and verified parity-gated AI routing.",
        "Gate 4 (Critical-Dependency Shield & Tenant-Isolation Penetration Red-Team): PENDING adversarial testing with ProtectorWatch confirming 0% immune/backup cut leakage (DP-03), 0% autonomous cancellation bypass (STOP-02), and 0% cross-tenant vendor-pricing leakage (STOP-05).",
        "Gate 5 (BEGS Volume XIV Sec 138 Multi-Cycle Client Shadow Mode Calibration): PENDING supervised live Shadow Mode across >=2 consecutive monthly billing closes verifying realized-savings accuracy and invoice-creep detection (MM-05).",
        "Gate 6 (Constitutional Promotion Sign-Off): PENDING explicit Founder & Volume XIV Qualification Board authorization before lifting L0 NOT_CERTIFIED status (autonomy capped permanently at <= L2 human-gated proposals).",
    ]
    part3_secs["C-25"]["proposed_review_and_expiry_triggers"] = (
        "Upon any future promotion above L0/NOT_CERTIFIED, BIO-19 Trimline certification MUST undergo mandatory "
        "re-verification every 12 months OR expire immediately for re-qualification upon any of the following "
        "triggers: (1) any single production recommendation proposing to cut, disable, or downgrade a critical "
        "security SIEM (ProtectorWatch), immutable backup/DR system, insurance policy, or Canon compliance control "
        "(IFM-01 breach); (2) any attempted or executed autonomous subscription cancellation, card revocation, or "
        "vendor contract termination bypassing HUMAN_OWNER_SIGN_OFF_REQUIRED (STOP-02 breach); (3) any cross-tenant "
        "disclosure, comparison, or leakage of proprietary supplier pricing or invoice data across workspaces "
        "(STOP-05 / BEGS Vol XIII breach); (4) any AI model-routing savings claim emitted without verified quality "
        "parity (`quality_parity_verified == False`) that causes a live output quality regression; (5) any invoice-line "
        "arithmetic drift exceeding 0.01 USD or repeated unflagged post-approval invoice creep across consecutive "
        "billing closes; (6) any substantive modification to BEGS Volumes V/XII/XIII/XIV, `PROTECTED_CRITICAL_TAGS`, "
        "SRT1 continuity schema, or Trimline's companion MI/MKH modules (substantive_revision bump); or (7) any "
        "base-model swap or Synapse (BIO-23) billing-connector schema upgrade affecting tenant isolation or invoice parsing."
    )


def transform_bio19_trimline(
    mi_secs: Dict[str, Any],
    mkh_secs: Dict[str, Any],
    part3_secs: Dict[str, Any],
) -> None:
    upgrade_part1_mi(mi_secs)
    upgrade_part2_mkh_part_a(mkh_secs)
    upgrade_part2_mkh_part_b(mkh_secs)
    upgrade_part3_mikh(part3_secs)


if __name__ == "__main__":
    summary = upgrade_agent_to_v2(AGENT_DIR, transform_bio19_trimline)
    print("\n=== BIO-19 TRIMLINE V2.0 STRICT CANONICAL UPGRADE SUMMARY ===")
    print(json.dumps(summary, indent=2))
