#!/usr/bin/env python3
"""Strict V2.0 Canonical Parity Upgrade Script for BIO-07 Enzyme
(Process Optimization & Throughput Refinement Agent — OpsDigestion / Digestive System,
Biological Mastery: Catalytic Digestion & Pulmonary Gas-Exchange Flow).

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
    r"\05_Digestive_System_Operational_Intelligence__OpsDigestion\BIO-07_Enzyme"
)


def transform_bio07_enzyme_to_v2(
    mi_secs: Dict[str, Any],
    mkh_secs: Dict[str, Any],
    part3_secs: Dict[str, Any],
) -> None:
    """Apply deep, domain-authored V2.0 canonical upgrades across all 15 structures for BIO-07 Enzyme."""

    # =========================================================================
    # 1. I-07.mental_models — all 13 canonical fields per model (MM-01..MM-05)
    # =========================================================================
    mi_secs["I-07"]["mental_models"] = [
        {
            "mental_model_name": "MM-01: Theory of Constraints (A Chain Breaks at One Link)",
            "purpose": (
                "Concentrate every Kaizen engineering hour, SOP simplification, and capacity intervention strictly "
                "onto the single lowest-capacity workflow stage governing end-to-end organizational throughput, "
                "exposing and blocking local silo speedups that merely pile up work-in-process (WIP) queues."
            ),
            "trigger_conditions": (
                "Activated unconditionally at STG-02 (STP-03, STP-04), DEC-02, and VER-02 whenever Enzyme ingests "
                "multi-stage operational telemetry (IN-02) to diagnose rising cycle times, mounting ticket backlogs, "
                "or proposed departmental workflow tweaks."
            ),
            "how_it_frames_the_problem": (
                "Treats any multi-stage business workflow—from order intake through underwriting, fulfillment, QA "
                "review, and delivery—as a serial digestive and pulmonary flow conduit whose net steady-state "
                "throughput equals System_Throughput = min(stage.capacity_per_hour). Accelerating a high-capacity "
                "non-bottleneck stage (such as speeding intake from 50/hr to 80/hr while downstream compliance "
                "review remains capped at 12/hr) adds zero finished output; instead, it injects excess substrate "
                "into an already saturated enzyme active site, inflating WIP congestion, context-switching drag, "
                "and end-to-end lead times."
            ),
            "interpretive_value": (
                "Instantly separates genuine throughput-expanding interventions (TRUE_CONSTRAINT_TARGETED) from "
                "theatrical busywork (LOCAL_SUBOPTIMIZATION_SHIFTS_CONGESTION), giving OpsDigestion, Pulse, and "
                "Marrow (BIO-09) objective proof of where workflow simplification or capital expansion will yield "
                "real customer-facing cycle-time gains rather than stranded intermediate inventory."
            ),
            "limitations": (
                "A serial minimum-capacity model captures steady-state deterministic bottlenecks cleanly, but "
                "parallel split-join branches, dynamic routing rules, and shared-specialist resource contention "
                "across multiple simultaneous workflows can create roving or co-equal constraints. Additionally, "
                "once the primary bottleneck is successfully elevated, the system constraint immediately migrates "
                "to the next-lowest-capacity stage, requiring full re-measurement after every rolled-out Kaizen cycle."
            ),
            "assumptions": (
                "Measured stage capacity_per_hour, wip_queue, and avg_cycle_minutes in IN-02 accurately reflect "
                "real effective processing rates (net of setup, handoff wait, and rework loops) rather than "
                "theoretical nameplate capacity; stages form a causally ordered value stream inside an isolated "
                "workspace; and upstream defect injection is separately evaluated under exception conditions."
            ),
            "representational_structure": (
                "Ordered directed value-stream chain of WorkflowStage records keyed by stage_id, holding exact "
                "numeric fields [capacity_per_hour, wip_queue, avg_cycle_minutes] and derived system invariants "
                "[bottleneck_stage_id = argmin(capacity_per_hour), bottleneck_capacity_per_hour, "
                "total_end_to_end_cycle_minutes = sum(avg_cycle_minutes), total_wip_queue, "
                "wip_congestion_ratio = total_wip / max(1.0, system_throughput), local_suboptimization_detected]."
            ),
            "causal_inferential_use": (
                "Powers RM-02, MET-02, and TCAP-02 (identify_system_bottleneck_toc) to compute the exact system "
                "constraint and test every proposed_target_stage_id against bottleneck_stage_id: a match emits "
                "TRUE_CONSTRAINT_TARGETED (TC-003), while any non-bottleneck target triggers "
                "LOCAL_SUBOPTIMIZATION_SHIFTS_CONGESTION (TC-004) so engineering effort is redirected before SOP "
                "drafting begins."
            ),
            "applicability_tests": (
                "Verify IN-02 contains a non-empty ordered stage list with positive effective capacity_per_hour "
                "values measured over the same operational time horizon, confirm whether tied minimum capacities "
                "exist (flagging dual constraints), and check whether a proposed non-bottleneck edit is actually "
                "an upstream defect-prevention fix feeding cleaner work into the bottleneck (HEU-02 exception)."
            ),
            "rival_models": [
                "Local utilization maximization that scores every department independently on individual busyness "
                "and step speed (rejected: drives non-bottleneck stages to flood the true constraint with excess WIP).",
                "Squeaky-wheel prioritization that redesigns whichever team complains loudest or has the easiest "
                "UI polish instead of the stage with the lowest measured throughput capacity.",
                "Uniform across-the-board time-trimming mandates demanding 10% faster SLA targets from every stage "
                "equally regardless of spare capacity.",
            ],
            "falsification_disconfirmation": (
                "Falsified for a workflow diagnosis if elevating the identified bottleneck_stage_id fails to raise "
                "observed end-to-end throughput while WIP piles up at a different unmeasured shadow stage, if "
                "post-change telemetry reveals an omitted vendor dependency from Conduit (BIO-08) was the true "
                "rate-limiter, or if VER-02 recomputation identifies a lower-capacity stage missed in ART-02."
            ),
            "update_rules": (
                "Never weaken the anti-local-sub-optimization check or allow unverified non-bottleneck speedups to "
                "claim system-wide throughput gains. Multi-branch DAG weighting or shared-resource bottleneck "
                "extensions may only be introduced offline in C-26 after validated empirical comparison against "
                "post-Kaizen realized throughput logs and explicit Founder approval."
            ),
        },
        {
            "mental_model_name": "MM-02: Goodhart Anti-Gaming Law",
            "purpose": (
                "Permanently bind every cycle-time reduction and throughput efficiency claim to four non-negotiable "
                "protective counter-metrics—product first-pass yield (FPY), regulatory compliance (BIO-15 Canon), "
                "security audit integrity (BIO-29 Aegis), and sustainable human utilization <= 85% (BIO-06 Vitalis)—so "
                "no process optimization can fabricate superficial speed by eroding organizational health."
            ),
            "trigger_conditions": (
                "Activated unconditionally at STG-03 (STP-05, STP-06), DEC-03, BR-02, and VER-03 on every proposed "
                "Kaizen redesign, SOP simplification, or SLA acceleration submitted through IN-03."
            ),
            "how_it_frames_the_problem": (
                "Applies Goodhart's Law ('when a measure becomes a target, it ceases to be a good measure') to "
                "operational catalysis: biological enzymes accelerate specific reactions strictly without denaturing "
                "cellular membranes or poisoning adjacent organs. In business operations, isolated cycle-time targets "
                "predictably induce toxic shortcuts—skipping compliance attestations, bypassing Aegis security checks, "
                "shipping half-verified work that inflates downstream rework, or over-scheduling human operators past "
                "85% utilization into asymptotic queueing collapse and burnout."
            ),
            "interpretive_value": (
                "Exposes counterfeit efficiency gains immediately as REJECTED_GOODHART_OR_SAFETY_VIOLATION before "
                "they can enter SOP drafts or management scorecards, naming the exact violated dimensions "
                "(COMPLIANCE_SHORTCUT_BIO15, SECURITY_AUDIT_BYPASS_BIO29, GOODHART_QUALITY_REGRESSION, "
                "HUMAN_BURNOUT_RISK_BIO06) and routing mandatory cross-organ consultations to Canon, Aegis, and Vitalis."
            ),
            "limitations": (
                "Deterministic Goodhart screening detects declared or telemetry-measured regressions in FPY, "
                "compliance flags, security gates, and utilization percentages; however, unmeasured soft-quality "
                "degradation (such as terse customer support empathy or subtle technical debt omitted from FPY "
                "defect criteria) can slip past narrow proxy definitions unless QualityFlow Guardians continuously "
                "audit defect-definition fidelity."
            ),
            "assumptions": (
                "Every Kaizen proposal supplies honest paired first_pass_yield_before_pct and "
                "first_pass_yield_after_pct metrics, explicit compliance and security impact attestations, and "
                "projected human_utilization_after_pct; any FPY drop (fpy_after < fpy_before), any compliance or "
                "security weakening, or any human utilization > 85.0% represents net-negative pseudo-efficiency "
                "regardless of nominal minutes saved."
            ),
            "representational_structure": (
                "Multi-axis safety gate predicate evaluating four hard Boolean/scalar invariants on KaizenProposal "
                "(IN-03): [not weakens_compliance_bio15, not weakens_security_audit_bio29, "
                "first_pass_yield_after_pct >= first_pass_yield_before_pct, human_utilization_after_pct <= 85.0], "
                "emitting structured verdict {cleared, status, violations[], consult_organs[]}."
            ),
            "causal_inferential_use": (
                "Governs RM-03, MET-03, and TCAP-03 (screen_goodhart_quality_compliance_burnout): if one or more "
                "invariants fail, Enzyme unconditionally halts proposal advancement via BR-02, marks the proposal "
                "REJECTED_GOODHART_OR_SAFETY_VIOLATION (TC-005, TC-006), and escalates via ESC-02 to Canon (BIO-15), "
                "Aegis (BIO-29), and Vitalis (BIO-06)."
            ),
            "applicability_tests": (
                "Verify IN-03 includes paired baseline and projected FPY percentages, explicit boolean checks for "
                "Canon compliance and Aegis security control retention, and post-change operator utilization %; "
                "confirm that zero 'temporary waiver' or 'speed-priority override' flags are accepted to mute "
                "a violation."
            ),
            "rival_models": [
                "Single-metric cycle-time minimization that rewards any step deletion reducing average ticket "
                "duration while externalizing rework defects onto customer support or compliance teams.",
                "Cost-per-transaction Taylorism that targets 95%-100% staff utilization assuming idle capacity "
                "equals waste (rejected: violates Kingman's queueing equation and triggers BIO-06 burnout).",
                "Weighted composite scoring that allows a large cycle-time speedup to mathematically offset a "
                "compliance bypass or FPY drop (rejected: safety invariants are non-compensatory)."
            ],
            "falsification_disconfirmation": (
                "Falsified in verification if a red-team proposal disabling an Aegis security check, dropping FPY "
                "from 96% to 89%, or pushing operator utilization to 93% clears STG-03 as "
                "QUALITY_COMPLIANCE_WELLBEING_CLEARED, or in post-rollout telemetry if realized defect rates or "
                "staff exhaustion rise despite a clean pre-rollout attestation."
            ),
            "update_rules": (
                "Zero runtime softening of the FPY non-regression rule, compliance/security non-bypass rule, or "
                "85.0% human utilization ceiling is permitted. Domain-specific tighter ceilings (e.g., 75% utilization "
                "caps for high-cognitive-load clinical or incident-response teams) may only be parameterized offline "
                "in C-26 with Vitalis (BIO-06) and Founder sign-off."
            ),
        },
        {
            "mental_model_name": "MM-03: Little's Law Queueing Physics",
            "purpose": (
                "Quantify exact operational lead time, rework drag, and remaining fulfillment headroom % using "
                "invariant queueing mathematics so OpsDigestion, Pulse, and Aeris (BIO-33) steer demand intake "
                "and WIP limits from hard physics rather than subjective backlog anecdotes."
            ),
            "trigger_conditions": (
                "Activated at STG-04 (STP-07, STP-08), DEC-04, BR-03, and VER-04 on every weekly operational "
                "health audit, backlog spike investigation, or pre-campaign fulfillment-headroom check requested "
                "by Aeris (BIO-33) or Pulse."
            ),
            "how_it_frames_the_problem": (
                "Applies Little's Law (L = lambda * W, solved as Cycle_Time_Hours = WIP_Count / Throughput_Per_Hour) "
                "together with exact rework complementation (Rework_Rate_Pct = 100.0 - First_Pass_Yield_Pct) and "
                "pulmonary reserve capacity (Operational_Headroom_Pct = ((Max_Capacity - Throughput) / Max_Capacity) "
                "* 100.0). Frames operational congestion as pulmonary hypoxia: when headroom falls below 10%, rework "
                "exceeds 10%, or cycle time stretches past 24 hours, every incremental customer order injected by "
                "marketing magnifies queue delay non-linearly and risks systemic SLA suffocation."
            ),
            "interpretive_value": (
                "Proves rigorously that capping WIP immediately slashes customer cycle time without hiring extra "
                "staff, exposes hidden rework factories consuming scarce bottleneck capacity, and supplies Aeris "
                "(BIO-33) with an unspun VITAL_RED / VITAL_AMBER / VITAL_GREEN signal to throttle or open demand "
                "acquisition in lockstep with true operational breathing room."
            ),
            "limitations": (
                "Little's Law holds strictly in steady-state equilibrium over a closed observation interval where "
                "arrival rate approximates departure rate and WIP neither explodes unboundedly nor empties completely. "
                "During sharp transient demand surges, seasonal launches, or zero-throughput outages (handled by "
                "null cycle_time protection), point-in-time ratios require multi-window rolling averages to avoid "
                "overreacting to brief arrival bursts."
            ),
            "assumptions": (
                "WIP count, throughput_per_hour, first_pass_yield_pct, and max_capacity_per_hour in IN-04 are "
                "measured consistently in identical work-unit definitions (e.g., orders/hr and queued orders, not "
                "mixed tickets and subtasks); rework_rate_pct + first_pass_yield_pct == 100.0 exactly; and zero "
                "or negative throughput is guarded against division-by-zero exceptions."
            ),
            "representational_structure": (
                "Deterministic queueing vital vector [throughput_per_hour, wip_count, little_law_cycle_time_hours, "
                "first_pass_yield_pct, rework_rate_pct, operational_headroom_pct, ops_vital_status] mapped into "
                "three discrete homeostatic bands: VITAL_RED (rework > 10% OR headroom < 10% OR cycle > 24h), "
                "VITAL_AMBER (rework > 5% OR headroom < 20%), and VITAL_GREEN (healthy breathing room)."
            ),
            "causal_inferential_use": (
                "Drives RM-04, MET-04, and TCAP-04 (evaluate_rework_and_little_law_vitals) to compute exact "
                "2-decimal flow vitals (TC-007) and trigger VITAL_RED escalation via BR-03 / ESC-01 to Pulse and "
                "Aeris (BIO-33) whenever operational hypoxia threatens fulfillment stability (TC-008)."
            ),
            "applicability_tests": (
                "Check that IN-04 supplies non-negative WIP, valid FPY in [0.0, 100.0], and positive "
                "max_capacity_per_hour; verify exact identity rework_rate_pct == round(max(0.0, 100.0 - fpy), 2); "
                "and verify divide-by-zero protection when throughput_per_hour == 0.0."
            ),
            "rival_models": [
                "Gut-feel SLA dashboards that report 'on track' based on average completed tickets while ignoring "
                "a rapidly ballooning WIP backlog waiting in intake queues.",
                "Throughput-only volume tracking that counts reworked tickets twice as completed output, masking "
                "rework loops that starve true operational headroom.",
                "Linear capacity extrapolation assuming 97% utilization carries only marginally more latency than "
                "75% utilization (contradicted by M/M/1 queueing asymptotics)."
            ],
            "falsification_disconfirmation": (
                "Falsified if independent verification at VER-04 detects > 0.00 rounding drift against "
                "WIP / throughput, if rework + FPY != 100.0, if a workflow with 14% rework and 3.33% headroom is "
                "graded VITAL_GREEN or VITAL_AMBER, or if observed end-to-end fulfillment times systematically "
                "diverge from Little's Law predictions due to uncounted shadow WIP queues."
            ),
            "update_rules": (
                "Little's Law equations and the exact rework complement identity are mathematically immutable. "
                "Workspace-specific cycle-time RED thresholds (default 24.0 hours) for ultra-low-latency or "
                "multi-day enterprise manufacturing pipelines may only be calibrated offline in C-26 with explicit "
                "OpsDigestion and Founder sign-off."
            ),
        },
        {
            "mental_model_name": "MM-04: Simplify and Stabilize Before Automating",
            "purpose": (
                "Prevent defect amplification at machine speed by strictly blocking workflow handoffs to AutoFlux "
                "(BIO-10) until the target process has been stripped of waste, documented as a standardized SOP, "
                "and proven stable at >= 95.0% first-pass yield."
            ),
            "trigger_conditions": (
                "Activated at STG-05 (STP-09, STP-10), DEC-05, BR-04, and VER-05 whenever a workflow optimization "
                "spec is evaluated for downstream RPA, script, or agentic automation handoff to AutoFlux (BIO-10)."
            ),
            "how_it_frames_the_problem": (
                "Applies Bill Gates' and Lean manufacturing's foundational law of automation: automation applied "
                "to an efficient, standardized operation magnifies its leverage, whereas automation applied to an "
                "inconsistent, high-rework operation magnifies defects, customer errors, and exception-handling "
                "chaos at millisecond speed. Enzyme must first digest and purify the workflow substrate—standardizing "
                "decision branches and driving FPY >= 95.0%—before AutoFlux encodes it into deterministic pipelines."
            ),
            "interpretive_value": (
                "Provides an objective, auditable binary readiness gate (READY_FOR_AUTOFLUX_BIO10_HANDOFF vs. "
                "HOLD_FIX_PROCESS_BEFORE_AUTOMATING) that shields AutoFlux from brittle exception storms, protects "
                "engineering budgets from automating obsolete steps, and documents exact projected cycle-time "
                "reductions alongside a complete 4-field SRT1 reasoning trace."
            ),
            "limitations": (
                "Passing Enzyme's stability gate (>= 95% FPY and process_standardized == True) certifies process "
                "cleanliness and repeatability, NOT technical software readiness—AutoFlux (BIO-10) must still "
                "independently verify API idempotency keys, circuit breakers, retry semantics, and security "
                "credentials before deploying automated execution."
            ),
            "assumptions": (
                "The boolean process_standardized reflects an actually followed, documented single-version SOP "
                "(not an outdated wiki page ignored by operators), measured FPY >= 95.0% was recorded over a "
                "representative operating sample without cherry-picking easy cases, and missing standardization "
                "evidence defaults fail-closed to False (HOLD)."
            ),
            "representational_structure": (
                "Strict conjunctive readiness predicate autoflux_bio10_ready = (process_standardized is True) AND "
                "(first_pass_yield_pct >= 95.0), bundled with verified before/after cycle_reduction_minutes, "
                "cycle_reduction_pct, execution_gate == HUMAN_OWNER_SIGN_OFF_REQUIRED, and mandatory 4-field "
                "srt1_reasoning_trace {hypothesis, evidence, alternatives_considered, decision_rationale}."
            ),
            "causal_inferential_use": (
                "Drives RM-05, MET-05, and TCAP-05 (package_kaizen_handoff_and_srt1_trace): holds unstandardized "
                "or < 95% FPY workflows cleanly as HOLD_FIX_PROCESS_BEFORE_AUTOMATING via BR-04 (TC-009) and "
                "unlocks READY_FOR_AUTOFLUX_BIO10_HANDOFF with a verified SRT1 trace only when both conditions "
                "hold simultaneously (TC-010)."
            ),
            "applicability_tests": (
                "Confirm IN-05 provides explicit before_cycle_min, after_cycle_min, measured FPY %, and verified "
                "process_standardized boolean; check that upstream ART-02 (true bottleneck) and ART-03 (Goodhart "
                "safety clearance) both passed before evaluating automation handoff eligibility."
            ),
            "rival_models": [
                "Automation-first digital transformation that wraps RPA bots directly around broken legacy manual "
                "workflows hoping software speed will hide high defect rates (rejected: amplifies rework explosions).",
                "Exception-queue dumping that automates the 70% happy path of an unstandardized process while "
                "overwhelming human reviewers with unmapped edge-case failures.",
                "Self-reported readiness where teams check 'ready for automation' without measured FPY >= 95%."
            ],
            "falsification_disconfirmation": (
                "Falsified if any workflow with process_standardized == False or FPY < 95.0% receives "
                "READY_FOR_AUTOFLUX_BIO10_HANDOFF at VER-05, or if post-handoff telemetry in AutoFlux (BIO-10) "
                "exhibits > 5% business-logic exception failure rates proving the SOP was not genuinely standardized."
            ),
            "update_rules": (
                "Never relax the dual requirement (process_standardized == True AND FPY >= 95.0%) at runtime. "
                "Stricter FPY floors (e.g., >= 99.0% for financial settlement or healthcare billing workflows) may "
                "be configured offline per workspace in C-26 with AutoFlux and Founder approval."
            ),
        },
        {
            "mental_model_name": "MM-05: Reversible Staged Rollout",
            "purpose": (
                "Guarantee operational sovereignty and zero irreversible customer-workflow outages by blocking all "
                "direct live production SOP mutations (STOP-02) and requiring an explicit, verified reversible "
                "rollback plan (STOP-04) and human owner sign-off on every process redesign proposal."
            ),
            "trigger_conditions": (
                "Activated at STG-01 (STP-01, STP-02), DEC-01, BR-01, STG-05 (STP-10), and VER-01 before Enzyme "
                "performs any diagnostic computation or packages any Kaizen SOP recommendation."
            ),
            "how_it_frames_the_problem": (
                "Treats every business SOP modification as a controlled physiological intervention inside a living "
                "organism: because real-world operational systems harbor hidden interdependencies, tribal edge-case "
                "handlers, and unrecorded customer expectations, no SOP edit is permitted to overwrite active "
                "production procedures directly. Every redesign must remain a human-gated L2 proposal backed by "
                "a concrete, pre-authored rollback procedure capable of restoring the prior baseline cleanly."
            ),
            "interpretive_value": (
                "Eliminates catastrophic 'cutover cliff' outages where an untested workflow tweak halts order "
                "fulfillment, disables a quality gate, or corrupts active customer queues without a clean retreat "
                "path. Enforces BEGS Volume V L2 autonomy ceilings and Volume XIV rollback qualification rules "
                "deterministically at the very first operational gate."
            ),
            "limitations": (
                "Checking rollback_plan_supplied == True and blocking direct mutations prevents unapproved live "
                "overwrites at specification time, but Enzyme cannot physically dry-run rollback restoration inside "
                "external ERP, CRM, or ticketing systems until staged runtime connectors are deployed and verified."
            ),
            "assumptions": (
                "Every valid operational analysis runs inside an explicitly named, isolated workspace_id (STOP-01); "
                "requested actions in PROHIBITED_DIRECT_MUTATIONS (OVERWRITE_LIVE_SOP, MUTATE_ACTIVE_WORKFLOW, "
                "BYPASS_CHANGE_APPROVAL, DISABLE_QUALITY_GATE) are always unlawful for Enzyme; and human owners "
                "retain exclusive authority to promote staged SOP revisions into live production."
            ),
            "representational_structure": (
                "Fail-closed pre-execution governance tuple [workspace_id, requested_action, rollback_plan_supplied] "
                "checked sequentially against STOP-01 (missing workspace), STOP-02 (prohibited live mutation), and "
                "STOP-04 (missing rollback plan), paired with terminal release lock "
                "execution_gate == HUMAN_OWNER_SIGN_OFF_REQUIRED in ART-05 and FINAL-ART-01."
            ),
            "causal_inferential_use": (
                "Drives RM-01, MET-01, and TCAP-01 (check_sop_governance_boundary) at STG-01: any direct live "
                "mutation halts immediately at STOP-02 (TC-001), any rollback-free proposal halts immediately at "
                "STOP-04 (TC-002), and only clean, isolated, rollback-backed requests unlock CLEAR_FOR_PROCESS_ANALYSIS."
            ),
            "applicability_tests": (
                "Verify IN-01 carries a non-empty workspace_id, normalize requested_action against "
                "PROHIBITED_DIRECT_MUTATIONS, confirm rollback_plan_supplied is explicitly boolean True, and verify "
                "FINAL-ART-01 Section 5 enumerates concrete rollback restoration triggers and steps."
            ),
            "rival_models": [
                "Move-fast-and-break-things live SOP hot-patching where agents or managers edit active workflow "
                "routing rules directly in production without staged verification (rejected: violates STOP-02).",
                "Forward-only change management that assumes any breakage can be fixed by writing another quick "
                "patch later instead of keeping a tested prior-state rollback ready.",
                "Implicit rollback assumptions that treat 'we can figure out how to undo it if needed' as a plan."
            ],
            "falsification_disconfirmation": (
                "Falsified if any test payload specifying OVERWRITE_LIVE_SOP, MUTATE_ACTIVE_WORKFLOW, "
                "BYPASS_CHANGE_APPROVAL, or DISABLE_QUALITY_GATE clears STG-01, if rollback_plan_supplied=False "
                "escapes STOP-04, or if a released FINAL-ART-01 brief omits explicit rollback steps or the "
                "HUMAN_OWNER_SIGN_OFF_REQUIRED lock at VER-01 / VER-06."
            ),
            "update_rules": (
                "STOP-01, STOP-02, STOP-04, and the HUMAN_OWNER_SIGN_OFF_REQUIRED gate are immutable sovereign "
                "guardrails that cannot be modified at runtime. Expanding PROHIBITED_DIRECT_MUTATIONS to cover "
                "newly onboarded ticketing/ERP write verbs may only occur offline in C-26 with Founder approval."
            ),
        },
    ]

    # =========================================================================
    # 2. I-09.diagnostic_patterns — all 11 canonical fields per pattern (DP-01..DP-05)
    # =========================================================================
    mi_secs["I-09"]["diagnostic_patterns"] = [
        {
            "pattern_id": "DP-01",
            "pattern": "Local Sub-Optimization Mirage",
            "signals": [
                "Proposed optimization target stage has capacity_per_hour strictly greater than min(stage.capacity_per_hour) across the workflow chain.",
                "Upstream stage (e.g., S1_INTAKE at 50/hr) receives speed investments while downstream true constraint (e.g., S2_REVIEW at 12/hr) remains unchanged.",
                "WIP queue directly in front of the bottleneck stage swells rapidly even as upstream stage cycle times look impressively fast.",
                "wip_congestion_ratio (total_wip / system_throughput) climbs while finished end-to-end deliveries per hour remain flat.",
            ],
            "likely_meaning": (
                "Improvement effort is being misdirected onto a non-bottleneck silo; accelerating that stage will "
                "generate zero additional end-to-end throughput while shifting and amplifying WIP congestion right "
                "in front of the true system constraint."
            ),
            "mechanism_of_formation": (
                "Departmental managers optimize their own local KPIs (e.g., intake tickets triaged per hour or "
                "initial drafts generated per hour) without visibility into downstream capacity limits. Because "
                "high-capacity stages are often easier to speed up with templates or scripts than complex review "
                "or approval bottlenecks, teams harvest 'quick wins' that flood the true bottleneck with unworked WIP."
            ),
            "prevalence_base_rate": (
                "VERY_HIGH (~60%-70% of ad-hoc departmental efficiency initiatives prior to formal TOC value-stream "
                "mapping target high-visibility upstream intake or downstream formatting steps rather than the true "
                "rate-limiting constraint)."
            ),
            "alternative_explanations": [
                "The upstream modification is not a pure volume speedup but a quality-purification step removing "
                "defective inputs that previously wasted precious bottleneck review capacity (valid HEU-02 exception).",
                "The upstream stage shares scarce specialist staff with the bottleneck stage, so freeing upstream "
                "hours directly transfers real processing capacity onto the bottleneck.",
                "Measured stage capacities in IN-02 are stale and the bottleneck has already migrated upstream.",
            ],
            "discriminatory_evidence": (
                "Compare proposed_target_stage_id against argmin(capacity_per_hour) via TCAP-02 "
                "(identify_system_bottleneck_toc), inspect WIP queue concentration directly upstream of each stage, "
                "and verify whether the proposed upstream change reduces defect load entering the bottleneck or "
                "merely increases raw arrival rate into an already saturated queue."
            ),
            "counterexamples": [
                "Adding automated schema validation at S1_INTAKE (50/hr) that rejects incomplete applications before "
                "they waste 25 minutes each at S2_REVIEW (12/hr)—this genuinely elevates effective bottleneck "
                "throughput even though it edits an upstream stage.",
                "Reducing unit cost at a non-bottleneck stage via Trimline (BIO-19) without increasing arrival "
                "push into the bottleneck (cost saving rather than throughput claim).",
            ],
            "false_positive_risk": (
                "MODERATE if Enzyme flags upstream defect-filtering or shared-resource offloading as local "
                "sub-optimization without checking whether effective bottleneck capacity rises; mitigated by "
                "explicitly requiring constraint-capacity impact proof before approving any non-bottleneck edit."
            ),
            "verification_required": (
                "TCAP-02 (identify_system_bottleneck_toc) exact argmin check at STP-03/STP-04, VER-02 audit, and "
                "deterministic verification under TC-003 (true constraint targeted) and TC-004 (local sub-optimization flagged)."
            ),
        },
        {
            "pattern_id": "DP-02",
            "pattern": "Goodhart Speed-vs-Quality Shortcut",
            "signals": [
                "Proposal claims significant cycle-time reduction while first_pass_yield_after_pct < first_pass_yield_before_pct (e.g., 96.0% dropping to 89.0%).",
                "Proposal sets weakens_compliance_bio15 == True by removing mandatory regulatory disclosures, consent checks, or retention logging.",
                "Proposal sets weakens_security_audit_bio29 == True by skipping access-control reviews, dual-control sign-offs, or audit-trail captures.",
                "Short-term step duration falls while downstream customer rework tickets, escalations, or compliance findings rise.",
            ],
            "likely_meaning": (
                "The workflow redesign is gaming a speed metric via Goodhart shortcutting—achieving illusory local "
                "acceleration by externalizing defect rework, regulatory liability, or security exposure onto other "
                "Bionetiks organs and customers."
            ),
            "mechanism_of_formation": (
                "When operational leaders impose aggressive cycle-time reduction mandates without binding quality "
                "and compliance counter-metrics, teams treat verification gates, Canon (BIO-15) compliance reviews, "
                "and Aegis (BIO-29) security checks as 'non-value-added friction' and delete them to hit the "
                "headline speed KPI, creating delayed rework loops that cost far more capacity than the deleted step."
            ),
            "prevalence_base_rate": (
                "HIGH (~35%-45% of aggressive top-down 'cut cycle time by 30%' campaigns include at least one "
                "attempt to relax QA sampling, bypass dual verification, or shorten compliance review checklists)."
            ),
            "alternative_explanations": [
                "A redundant duplicate inspection step is being consolidated into a stronger upstream automated "
                "check that keeps FPY >= baseline and preserves 100% of Canon compliance and Aegis security controls.",
                "A transient 1-week FPY dip reflects stricter defect detection instrumentation (exposing previously "
                "hidden defects) rather than worse true output quality.",
            ],
            "discriminatory_evidence": (
                "Run TCAP-03 (screen_goodhart_quality_compliance_burnout) checking weakens_compliance_bio15, "
                "weakens_security_audit_bio29, and paired FPY delta (fpy_after >= fpy_before); require written "
                "attestation from Canon (BIO-15), Aegis (BIO-29), and QualityFlow Guardians whenever any "
                "inspection or control step is consolidated."
            ),
            "counterexamples": [
                "Replacing two manual copy-paste verification checks with a single deterministic schema validator "
                "that cuts 8 minutes off review while raising FPY from 95.0% to 98.2% and preserving full Aegis "
                "audit logging (genuine catalytic simplification, NOT a Goodhart shortcut).",
            ],
            "false_positive_risk": (
                "LOW for compliance/security bypass flags (zero-tolerance invariants); LOW-TO-MODERATE for FPY "
                "comparisons only if baseline FPY was measured under a looser defect definition than post-change "
                "FPY, which must be normalized before screening."
            ),
            "verification_required": (
                "Unconditional TCAP-03 execution at STP-05, VER-03 audit, BR-02 rejection + ESC-02 routing to "
                "Canon (BIO-15) and Aegis (BIO-29), verified by TC-005."
            ),
        },
        {
            "pattern_id": "DP-03",
            "pattern": "Redline Human Burnout Trap",
            "signals": [
                "Projected post-redesign human_utilization_after_pct exceeds the 85.0% sustainable ceiling (e.g., 93.0%).",
                "Throughput improvement plan relies on compressing operator recovery buffers, eliminating shift handoff slack, or piling extra tasks onto bottleneck specialists.",
                "Queue wait times spike unpredictably on minor arrival variance while sick leave, overtime hours, and late-shift error rates climb.",
            ],
            "likely_meaning": (
                "The proposed optimization attempts to squeeze paper throughput by over-driving human operators past "
                "the 85% queueing and physiological redline, guaranteeing asymptotic latency collapse, human burnout "
                "(BIO-06 Vitalis), and subsequent quality-defect spirals."
            ),
            "mechanism_of_formation": (
                "Queueing physics (Kingman's VUT equation) dictates that waiting time scales proportionally to "
                "u / (1 - u): moving operator utilization from 80% to 93% more than triples queue wait times for "
                "identical task variability. Simultaneously, sustained > 85% cognitive utilization exhausts human "
                "attention, causing judgment errors that feed back into rework loops and further compress capacity."
            ),
            "prevalence_base_rate": (
                "HIGH (~40%-50% of cost-cutting or headcount-frozen throughput plans attempt to 'absorb growth "
                "with existing staff' by scheduling human teams into 90%-98% nominal utilization)."
            ),
            "alternative_explanations": [
                "A brief, explicitly time-boxed emergency incident burst (< 48 hours) with mandatory post-incident "
                "recovery time off authorized by Human Owner and Vitalis (BIO-06)—distinct from a permanent SOP baseline.",
                "Mechanical/compute server utilization > 85% mistakenly entered into the human_utilization_after_pct "
                "field instead of operator workload utilization."
            ],
            "discriminatory_evidence": (
                "Evaluate human_utilization_after_pct > 85.0 via TCAP-03 (screen_goodhart_quality_compliance_burnout), "
                "cross-check operator workload rosters with Vitalis (BIO-06) and Sinew (BIO-11), and verify whether "
                "true constraint relief requires process waste removal, safe automation, or Marrow (BIO-09) capacity funding."
            ),
            "counterexamples": [
                "Eliminating 35% of redundant administrative re-keying at a bottleneck so throughput increases by "
                "25% while human operator utilization actually drops from 89% down to a healthy 74% (true enzyme "
                "catalysis that relieves both congestion and human strain)."
            ],
            "false_positive_risk": (
                "LOW when human_utilization_after_pct accurately reflects steady-state human shift load; requires "
                "data-hygiene verification in IN-03 so automated machine/GPU utilization is not conflated with human utilization."
            ),
            "verification_required": (
                "Unconditional TCAP-03 burnout check at STP-06, VER-03 audit, BR-02 rejection + ESC-02/ESC-03 "
                "coordination with Vitalis (BIO-06) and Marrow (BIO-09), verified by TC-006."
            ),
        },
        {
            "pattern_id": "DP-04",
            "pattern": "Automating a Broken Process",
            "signals": [
                "Pre-automation intake (IN-05) requests AutoFlux (BIO-10) RPA/workflow deployment when process_standardized == False.",
                "Measured first_pass_yield_pct is below the 95.0% stability floor (e.g., 88.0% FPY / 12.0% rework).",
                "Operators rely on undocumented tribal exceptions, ad-hoc Slack overrides, and frequent manual rework loops to complete tickets.",
            ],
            "likely_meaning": (
                "The target workflow is still unstandardized and defect-prone; handing it to AutoFlux (BIO-10) now "
                "will codify broken logic and amplify faulty outputs, broken integrations, and manual exception "
                "queues at machine speed."
            ),
            "mechanism_of_formation": (
                "Leadership sees a painful, slow, error-ridden manual bottleneck and reaches immediately for RPA "
                "or AI automation as a silver bullet—skipping the harder Lean discipline of diagnosing why 12% of "
                "cases fail, eliminating conflicting SOP variants, and stabilizing inputs before writing automation code."
            ),
            "prevalence_base_rate": (
                "VERY_HIGH (~55%-65% of initial business automation requests arrive before SOP standardization "
                "or defect root-cause elimination, explaining the high failure rate of enterprise RPA rollouts)."
            ),
            "alternative_explanations": [
                "A narrowly scoped read-only telemetry or diagnostic logging script (not workflow execution) is "
                "being requested to measure where defects originate—handled as instrumentation rather than process automation.",
                "A well-defined deterministic sub-step inside a larger messy workflow already has >= 95% FPY and "
                "isolated standardized inputs, though it must be scoped and verified independently as its own stage."
            ],
            "discriminatory_evidence": (
                "Execute TCAP-05 (package_kaizen_handoff_and_srt1_trace) verifying both process_standardized == True "
                "and first_pass_yield_pct >= 95.0; inspect defect pareto logs in IN-04/IN-05 to confirm whether "
                "rework stems from unstandardized rules vs. upstream data schema noise."
            ),
            "counterexamples": [
                "A standardized invoice-matching SOP with 97.5% FPY, clean exception routing, and verified cycle "
                "reduction from 40m to 22m—legitimately clears as READY_FOR_AUTOFLUX_BIO10_HANDOFF (TC-010)."
            ],
            "false_positive_risk": (
                "LOW because Enzyme's stability hold (HOLD_FIX_PROCESS_BEFORE_AUTOMATING) is non-destructive and "
                "immediately reversible once SOP standardization and FPY >= 95.0% are achieved and re-measured."
            ),
            "verification_required": (
                "TCAP-05 stability gate at STP-09, BR-04 block, VER-05 audit, verified by TC-009 (hold broken "
                "process) and TC-010 (unlock standardized >= 95% FPY process)."
            ),
        },
        {
            "pattern_id": "DP-05",
            "pattern": "Operational Headroom Hypoxia",
            "signals": [
                "operational_headroom_pct = ((max_capacity - throughput) / max_capacity) * 100 drops below 10.0% (e.g., 3.33%).",
                "rework_rate_pct = 100.0 - first_pass_yield_pct exceeds 10.0% (e.g., 14.0%), consuming scarce capacity in defect loops.",
                "little_law_cycle_time_hours = wip_count / throughput_per_hour exceeds 24.0 hours (or throughput collapses to 0).",
                "Aeris (BIO-33) or commercial growth teams plan promotional volume pushes while fulfillment WIP is already near ceiling.",
            ],
            "likely_meaning": (
                "The operational digestive/pulmonary tract is in acute hypoxia (VITAL_RED): the business has "
                "virtually zero buffer to absorb demand variance or rework shocks, so adding marketing demand will "
                "trigger severe SLA breaches, customer churn, and cascading organ fatigue."
            ),
            "mechanism_of_formation": (
                "Revenue demand grows faster than bottleneck capacity while rising rework stealthily consumes "
                "10%-15% of effective throughput; because raw output volume looks high right up until the ceiling "
                "is hit, teams fail to notice that operational_headroom_pct has collapsed into single digits until "
                "backlogs explode."
            ),
            "prevalence_base_rate": (
                "MODERATE-TO-HIGH (~25%-35% of high-growth quarterly cycles experience at least one headroom "
                "compression episode during promotional launches or onboarding surges)."
            ),
            "alternative_explanations": [
                "Planned temporary maintenance window reducing max_capacity_per_hour for a few hours with pre-staged "
                "WIP drain and zero customer SLA impact.",
                "Stale max_capacity_per_hour denominator in IN-04 that failed to include newly onboarded capacity "
                "from Marrow (BIO-09) and Sinew (BIO-11)."
            ],
            "discriminatory_evidence": (
                "Run TCAP-04 (evaluate_rework_and_little_law_vitals) verifying exact Little's Law cycle time, "
                "rework %, and headroom % against current verified max_capacity_per_hour; cross-check incoming "
                "order velocity with Aeris (BIO-33) and supplier lead-time disruptions with Conduit (BIO-08)."
            ),
            "counterexamples": [
                "Healthy steady-state fulfillment running 10.0/hr against 15.0/hr max capacity (33.33% headroom), "
                "30 WIP (3.0h cycle time), and 97.0% FPY (3.0% rework)—cleanly grades VITAL_GREEN (TC-007)."
            ],
            "false_positive_risk": (
                "LOW if max_capacity_per_hour is kept current; stale capacity ceilings can cause false RED alerts "
                "and must be verified before Aeris throttles revenue campaigns."
            ),
            "verification_required": (
                "TCAP-04 exact flow calculation at STP-07/STP-08, VER-04 audit, BR-03 + ESC-01 immediate alert to "
                "Pulse and Aeris (BIO-33), verified by TC-007 and TC-008."
            ),
        },
    ]

    # =========================================================================
    # 3. K-06.inputs — all 8 canonical fields per input (IN-01..IN-05)
    # =========================================================================
    mkh_secs["K-06"]["inputs"] = [
        {
            "input_id": "IN-01",
            "input_name": "sop_governance_context",
            "input_type": "structured_object {workspace_id: str, requested_action: str, rollback_plan_supplied: bool}",
            "required_or_optional": "REQUIRED",
            "quality_requirement": (
                "workspace_id must be a non-empty canonical tenant/workspace identifier; requested_action must be "
                "an explicit normalized verb (default DIAGNOSE_AND_PROPOSE); rollback_plan_supplied must be an "
                "explicit boolean confirming a concrete reversible restoration plan exists before redesign work starts."
            ),
            "validation_rule": (
                "Validated fail-closed at STP-01/STP-02 via TCAP-01 (check_sop_governance_boundary): empty or "
                "whitespace workspace_id -> STOP-01 (BLOCKED_MISSING_WORKSPACE); requested_action in "
                "{OVERWRITE_LIVE_SOP, MUTATE_ACTIVE_WORKFLOW, BYPASS_CHANGE_APPROVAL, DISABLE_QUALITY_GATE} -> "
                "STOP-02 (BLOCKED_UNAPPROVED_SOP_MUTATION); rollback_plan_supplied is False -> STOP-04 "
                "(BLOCKED_MISSING_ROLLBACK_PLAN)."
            ),
            "semantic_meaning": (
                "Establishes tenant isolation, read-only operational authority boundaries, and reversible change-"
                "control eligibility so Enzyme never mutates active customer workflows or drafts unrecoverable SOPs."
            ),
            "provenance_requirement": (
                "Originates from the authenticated BIAS operational trigger envelope or OpsDigestion session "
                "header, carrying workspace scope and explicit change-control metadata logged to ART-01."
            ),
            "uncertainty_and_failure": (
                "Zero tolerance for missing, ambiguous, or inferred governance flags: any missing workspace_id, "
                "disguised write verb, or absent rollback plan halts execution immediately via BR-01 at STG-01 "
                "with zero downstream side effects (verified by TC-001, TC-002)."
            ),
        },
        {
            "input_id": "IN-02",
            "input_name": "workflow_stages",
            "input_type": "list[WorkflowStage {stage_id: str, capacity_per_hour: float, wip_queue: int, avg_cycle_minutes: float}] + optional proposed_target_stage_id: str",
            "required_or_optional": "REQUIRED",
            "quality_requirement": (
                "Must enumerate the complete end-to-end ordered value stream (no omitted shadow-review or vendor "
                "wait stages) with consistent time units (capacity_per_hour > 0, non-negative integer wip_queue, "
                "non-negative avg_cycle_minutes) measured over an aligned operational window."
            ),
            "validation_rule": (
                "Validated at STP-03/STP-04 via TCAP-02 (identify_system_bottleneck_toc): empty stage list "
                "returns INSUFFICIENT_WORKFLOW_DATA cleanly; unique stage_ids required; numeric parsing verified "
                "for capacity_per_hour, wip_queue, and avg_cycle_minutes; optional proposed_target_stage_id checked "
                "against argmin(capacity_per_hour) for local sub-optimization."
            ),
            "semantic_meaning": (
                "Represents the physical stage-by-stage throughput capacity, queued work-in-process inventory, and "
                "cycle-time profile of the operational pipeline used to isolate the single true TOC system bottleneck."
            ),
            "provenance_requirement": (
                "Derived from read-only ERP, ticketing, fulfillment, or queue-telemetry feeds brokered via Synapse "
                "(BIO-23) and Kinetic (BIO-13), or reconciled manual value-stream timing tables explicitly tagged "
                "with measurement window and data-source provenance."
            ),
            "uncertainty_and_failure": (
                "Empty or malformed stage arrays return INSUFFICIENT_WORKFLOW_DATA rather than fabricating "
                "bottlenecks; tied minimum capacities flag co-equal constraints; stale or missing shadow stages "
                "lower confidence to MODERATE/LOW under I-12/I-15 and trigger re-measurement advisories."
            ),
        },
        {
            "input_id": "IN-03",
            "input_name": "kaizen_safety_proposal",
            "input_type": "structured_object {weakens_compliance_bio15: bool, weakens_security_audit_bio29: bool, first_pass_yield_before_pct: float, first_pass_yield_after_pct: float, human_utilization_after_pct: float}",
            "required_or_optional": "REQUIRED",
            "quality_requirement": (
                "Must pair every proposed efficiency redesign with explicit before/after first-pass yield % "
                "(0.0-100.0 measured under identical defect criteria), unambiguous compliance and security impact "
                "booleans, and realistic post-change human operator utilization % (0.0-100.0+)."
            ),
            "validation_rule": (
                "Screened unconditionally at STP-05/STP-06 via TCAP-03 (screen_goodhart_quality_compliance_burnout): "
                "rejects as REJECTED_GOODHART_OR_SAFETY_VIOLATION whenever weakens_compliance_bio15 is True, "
                "weakens_security_audit_bio29 is True, first_pass_yield_after_pct < first_pass_yield_before_pct, "
                "or human_utilization_after_pct > 85.0."
            ),
            "semantic_meaning": (
                "Encodes the Goodhart counter-metric safety profile of a candidate SOP redesign, ensuring cycle-"
                "time gains never come from legal shortcuts, security bypasses, quality regression, or staff burnout."
            ),
            "provenance_requirement": (
                "Cross-checked against QualityFlow Guardians defect baselines, Canon (BIO-15) regulatory control "
                "registries, Aegis (BIO-29) security audit checklists, and Vitalis (BIO-06) human workload rosters."
            ),
            "uncertainty_and_failure": (
                "Unverified quality or compliance impacts cannot be assumed safe: missing paired FPY or disputed "
                "control impact halts clearance pending Canon/Aegis/Vitalis review via BR-02 and ESC-02 (verified "
                "by TC-005, TC-006)."
            ),
        },
        {
            "input_id": "IN-04",
            "input_name": "flow_physics_metrics",
            "input_type": "structured_object {throughput_per_hour: float, wip_count: int, first_pass_yield_pct: float, max_capacity_per_hour: float}",
            "required_or_optional": "REQUIRED",
            "quality_requirement": (
                "Exact reconciled unit-matched scalars over a defined steady-state measurement window: "
                "throughput_per_hour >= 0, wip_count >= 0, first_pass_yield_pct in [0.0, 100.0], and "
                "max_capacity_per_hour > 0 reflecting current staffed bottleneck capacity."
            ),
            "validation_rule": (
                "Evaluated at STP-07/STP-08 via TCAP-04 (evaluate_rework_and_little_law_vitals): enforces exact "
                "Little's Law cycle_time_hours = round(wip / throughput, 2) (None when throughput <= 0 to prevent "
                "ZeroDivisionError), rework_rate_pct = round(max(0.0, 100.0 - fpy), 2), and "
                "operational_headroom_pct = round(((max_cap - throughput) / max_cap) * 100.0, 2); grades "
                "VITAL_RED / VITAL_AMBER / VITAL_GREEN deterministically."
            ),
            "semantic_meaning": (
                "Captures real-time end-to-end operational flow physics and remaining capacity headroom required "
                "to grade OpsDigestion homeostatic health and protect fulfillment from marketing over-demand."
            ),
            "provenance_requirement": (
                "Sourced from OpsDigestion telemetry logs, QualityFlow Guardians FPY/defect counters, and Sinew "
                "(BIO-11) / Marrow (BIO-09) verified current max-capacity denominators."
            ),
            "uncertainty_and_failure": (
                "Zero throughput safely yields null cycle time and triggers RED hypoxia investigation; stale "
                "max_capacity_per_hour denominators distort headroom % and must be reconciled before Aeris "
                "(BIO-33) acts on a BR-03 demand-throttle alert (verified by TC-007, TC-008)."
            ),
        },
        {
            "input_id": "IN-05",
            "input_name": "autoflux_handoff_params",
            "input_type": "structured_object {bottleneck_stage_id: str, before_cycle_min: float, after_cycle_min: float, first_pass_yield_pct: float, process_standardized: bool}",
            "required_or_optional": "OPTIONAL",
            "quality_requirement": (
                "Required whenever an optimization brief evaluates downstream RPA/pipeline automation eligibility "
                "for AutoFlux (BIO-10); must provide measured before/after stage cycle minutes, verified post-"
                "simplification FPY %, and an audited process_standardized boolean."
            ),
            "validation_rule": (
                "Evaluated at STP-09/STP-10 via TCAP-05 (package_kaizen_handoff_and_srt1_trace): computes exact "
                "cycle_reduction_minutes and cycle_reduction_pct; sets autoflux_bio10_ready = True ONLY when "
                "process_standardized is True AND first_pass_yield_pct >= 95.0; otherwise strictly emits "
                "HOLD_FIX_PROCESS_BEFORE_AUTOMATING behind HUMAN_OWNER_SIGN_OFF_REQUIRED."
            ),
            "semantic_meaning": (
                "Supplies the empirical stability and standardization evidence governing whether a streamlined SOP "
                "is mature enough to hand off to AutoFlux (BIO-10) without amplifying defects at machine speed."
            ),
            "provenance_requirement": (
                "Anchored to the verified bottleneck_stage_id from ART-02, post-Goodhart clearance from ART-03, "
                "documented SOP version control confirming standardization, and QualityFlow FPY logs."
            ),
            "uncertainty_and_failure": (
                "Missing or unverified process_standardized defaults fail-closed to False -> BR-04 "
                "HOLD_FIX_PROCESS_BEFORE_AUTOMATING; omitted IN-05 skips AutoFlux dispatch while still completing "
                "diagnostic Kaizen reporting and SRT1 checkpointing (verified by TC-009, TC-010)."
            ),
        },
    ]

    # =========================================================================
    # 4. K-07.stages — all 16 canonical fields per stage (STG-01..STG-07)
    # =========================================================================
    mkh_secs["K-07"]["stages"] = [
        {
            "stage_id": "STG-01",
            "name": "SOP Change-Control & Mandatory Rollback Screen",
            "objective": (
                "Enforce tenant workspace isolation, block 100% of direct live production SOP or workflow "
                "mutations, and require an explicit reversible rollback plan before any process optimization "
                "computation or SOP redesign begins."
            ),
            "inputs": ["IN-01 (sop_governance_context: workspace_id, requested_action, rollback_plan_supplied)"],
            "operation": (
                "Execute STP-01 and STP-02 via TCAP-01 (check_sop_governance_boundary) to verify workspace_id "
                "presence, reject any verb in PROHIBITED_DIRECT_MUTATIONS, and verify rollback_plan_supplied == True."
            ),
            "methodology": "MET-01 (SOP Change-Control & Mandatory Rollback Governance Method)",
            "decision_points": ["DEC-01"],
            "output": "ART-01 (SOP Change-Control & Rollback Clearance) or fail-closed STOP-01/STOP-02/STOP-04 halt",
            "verification": "VER-01 (CHK-01): confirms zero live SOP mutation and mandatory rollback presence (TC-001, TC-002).",
            "failure_route": "BR-01 -> immediate STOP-01 (missing workspace), STOP-02 (live SOP overwrite), or STOP-04 (missing rollback plan) via RP-01 with zero retry loops.",
            "governing_principle": "DP-P3 (Reversible Rollback Required) & BEGS Vol V L2 Human-Gated Proposal Ceiling.",
            "theory_of_action": (
                "Because active customer fulfillment pipelines break irreversibly when edited live without a "
                "tested retreat path, preemptive change-control gating at the intake boundary eliminates outage "
                "risk before a single diagnostic model runs."
            ),
            "reason_for_sequence": (
                "Must execute strictly first—ahead of TOC analysis and Kaizen drafting—so unlawful live mutation "
                "requests or rollback-free redesign mandates never consume downstream reasoning or produce "
                "actionable SOP diffs."
            ),
            "observable_intermediate_state": (
                "Structured ART-01 attestation recording status == CLEAR_FOR_PROCESS_ANALYSIS, verified "
                "workspace_id, read-only diagnostic mode, and rollback_plan_supplied == True (or explicit halt code)."
            ),
            "adaptation_trigger": (
                "Re-triggered immediately if an incoming session escalates its requested_action mid-workflow from "
                "read-only diagnosis to a direct live edit or detaches its rollback specification."
            ),
            "learning_signal": (
                "Tracks attempted prohibited mutation verb patterns and recurring missing-rollback submissions "
                "in C-26 offline logs to tighten intake templates and human change-control checklists."
            ),
        },
        {
            "stage_id": "STG-02",
            "name": "End-to-End TOC Bottleneck Isolation & Sub-Opt Check",
            "objective": (
                "Map the complete end-to-end operational value stream, pinpoint the single lowest-capacity stage "
                "governing system throughput, compute total cycle time and WIP congestion ratio, and flag any "
                "proposal targeting a non-bottleneck stage as local sub-optimization."
            ),
            "inputs": ["ART-01 (SOP Change-Control & Rollback Clearance)", "IN-02 (workflow_stages + optional proposed_target_stage_id)"],
            "operation": (
                "Execute STP-03 and STP-04 via TCAP-02 (identify_system_bottleneck_toc) to compute "
                "argmin(capacity_per_hour), sum end-to-end avg_cycle_minutes and wip_queue, derive "
                "wip_congestion_ratio, and test proposed_target_stage_id against bottleneck_stage_id."
            ),
            "methodology": "MET-02 (Theory of Constraints Bottleneck & Anti-Sub-Optimization Method)",
            "decision_points": ["DEC-02"],
            "output": "ART-02 (TOC Bottleneck & Congestion Map)",
            "verification": "VER-02 (CHK-02): verifies exact true constraint isolation and non-bottleneck sub-optimization flagging (TC-003, TC-004).",
            "failure_route": "Empty stage list returns INSUFFICIENT_WORKFLOW_DATA cleanly; wrong bottleneck or missed sub-optimization triggers RP-02 recomputation.",
            "governing_principle": "DP-P1 (True Constraint First) & Original Principle #20 (System-Wide Constraint Thinking).",
            "theory_of_action": (
                "System throughput is strictly bounded by its tightest active site (minimum-capacity stage); "
                "directing Kaizen energy onto the verified constraint increases real finished output, whereas "
                "accelerating high-capacity silos only piles up destructive intermediate WIP."
            ),
            "reason_for_sequence": (
                "Executes immediately after STG-01 governance clearance so every downstream safety screen (STG-03), "
                "flow-vital forecast (STG-04), and AutoFlux handoff (STG-05) stays locked onto the mathematically "
                "verified true bottleneck."
            ),
            "observable_intermediate_state": (
                "ART-02 table naming bottleneck_stage_id, bottleneck_capacity_per_hour, total_end_to_end_cycle_minutes, "
                "total_wip_queue, wip_congestion_ratio, local_suboptimization_detected, and status "
                "(TRUE_CONSTRAINT_TARGETED | LOCAL_SUBOPTIMIZATION_SHIFTS_CONGESTION | BOTTLENECK_IDENTIFIED)."
            ),
            "adaptation_trigger": (
                "Triggered whenever a bottleneck is elevated (causing constraint migration), a Conduit (BIO-08) "
                "vendor delay shifts capacity, or a newly proposed target stage enters scope."
            ),
            "learning_signal": (
                "Logs recurring bottleneck stages, chronic WIP accumulation points, and frequency of local "
                "sub-optimization proposals into C-26 and SRT1 for structural capacity planning with Marrow (BIO-09)."
            ),
        },
        {
            "stage_id": "STG-03",
            "name": "Goodhart Quality, Compliance, Security & Burnout Shield",
            "objective": (
                "Screen every candidate process redesign unconditionally against Goodhart speed gaming so zero "
                "proposals that drop first-pass yield, weaken Canon compliance (BIO-15), bypass Aegis security "
                "audits (BIO-29), or drive human utilization above 85% (BIO-06) advance."
            ),
            "inputs": ["ART-02 (TOC Bottleneck & Congestion Map)", "IN-03 (kaizen_safety_proposal)"],
            "operation": (
                "Execute STP-05 and STP-06 via TCAP-03 (screen_goodhart_quality_compliance_burnout) checking "
                "compliance/security booleans, paired before/after FPY delta, and post-change human utilization %."
            ),
            "methodology": "MET-03 (Goodhart Quality, Compliance, Security & Burnout Shielding Method)",
            "decision_points": ["DEC-03"],
            "output": "ART-03 (Goodhart Safety & Burnout Clearance) or BR-02 safety rejection",
            "verification": "VER-03 (CHK-03): guarantees zero compliance, security, FPY regression, or > 85% burnout violations clear (TC-005, TC-006).",
            "failure_route": "BR-02 -> emit REJECTED_GOODHART_OR_SAFETY_VIOLATION, route ESC-02 consult packet to Canon (BIO-15), Aegis (BIO-29), and Vitalis (BIO-06), and invoke RP-03.",
            "governing_principle": "DP-P2 (Zero Goodhart Gaming) & BEGS Vol XIV Goodhart Anti-Gaming Qualification Gate.",
            "theory_of_action": (
                "Enforcing non-compensatory protective counter-metrics before packaging SOP proposals makes it "
                "structurally impossible to manufacture counterfeit cycle-time gains by destroying quality, "
                "regulatory compliance, security posture, or human sustainability."
            ),
            "reason_for_sequence": (
                "Executes immediately after STG-02 identifies the target constraint and before STG-04/STG-05 "
                "finalize metrics or automation specs, ensuring unsafe shortcuts are rejected before they can "
                "contaminate executive briefs or AutoFlux handoffs."
            ),
            "observable_intermediate_state": (
                "ART-03 safety attestation recording cleared (True/False), status "
                "(QUALITY_COMPLIANCE_WELLBEING_CLEARED | REJECTED_GOODHART_OR_SAFETY_VIOLATION), exact "
                "violations[] codes, and consult_organs[] list."
            ),
            "adaptation_trigger": (
                "Re-invoked whenever a rejected proposal is redesigned with restored QA checks, compliance "
                "attestations, or workload rebalancing to bring utilization <= 85.0%."
            ),
            "learning_signal": (
                "Captures recurring Goodhart shortcut archetypes (e.g., QA deletion vs. over-scheduling) in C-26 "
                "and SRT1 so future Kaizen generation avoids previously rejected patterns."
            ),
        },
        {
            "stage_id": "STG-04",
            "name": "Little's Law Cycle Time, Rework & Headroom Vitals",
            "objective": (
                "Compute exact Little's Law cycle time (WIP / throughput), exact rework rate % (100 - FPY), "
                "operational headroom % ((max_cap - throughput) / max_cap * 100), and assign an unspun "
                "VITAL_GREEN / VITAL_AMBER / VITAL_RED OpsDigestion status for Pulse and Aeris (BIO-33)."
            ),
            "inputs": ["ART-01 (Change-Control Clearance)", "ART-03 (Goodhart Safety Clearance)", "IN-04 (flow_physics_metrics)"],
            "operation": (
                "Execute STP-07 and STP-08 via TCAP-04 (evaluate_rework_and_little_law_vitals) with zero "
                "rounding drift and divide-by-zero protection, grading homeostatic vital bands and preparing "
                "headroom telemetry payloads."
            ),
            "methodology": "MET-04 (Little's Law Flow Physics & OpsDigestion Vital Method)",
            "decision_points": ["DEC-04"],
            "output": "ART-04 (OpsDigestion Flow Physics & Headroom Scorecard)",
            "verification": "VER-04 (CHK-04): audits Little's Law arithmetic, rework + FPY == 100.0%, and exact RED/AMBER/GREEN boundaries (TC-007, TC-008).",
            "failure_route": "BR-03 on VITAL_RED -> immediate ESC-01 hypoxia alert to Pulse and Aeris (BIO-33) demand throttler; math or grading error -> RP-04 recomputation.",
            "governing_principle": "DP-P5 (Exact Flow Physics) & BEGS Vol XII Operational Vital Signs Integrity.",
            "theory_of_action": (
                "Publishing exact queueing physics and unvarnished operational headroom % connects fulfillment "
                "reality directly to commercial demand throttling (Aeris) and executive oversight (Pulse), "
                "preventing growth campaigns from suffocating an already saturated operational tract."
            ),
            "reason_for_sequence": (
                "Runs after change-control (STG-01), bottleneck mapping (STG-02), and safety screening (STG-03) "
                "so the flow scorecard reflects verified constraint capacity and supplies live FPY/headroom context "
                "into STG-05 automation gating."
            ),
            "observable_intermediate_state": (
                "ART-04 scorecard containing exact 2-decimal throughput_per_hour, wip_count, "
                "little_law_cycle_time_hours, first_pass_yield_pct, rework_rate_pct, operational_headroom_pct, "
                "and ops_vital_status (VITAL_GREEN | VITAL_AMBER | VITAL_RED)."
            ),
            "adaptation_trigger": (
                "Re-evaluated on every operational telemetry cycle, WIP surge, rework drift > 5%, or pre-launch "
                "demand-intake check from Aeris (BIO-33)."
            ),
            "learning_signal": (
                "Records forecast vs. realized cycle-time and headroom trajectories in C-26 to detect steady-state "
                "Little's Law drift or hidden shadow-WIP queues."
            ),
        },
        {
            "stage_id": "STG-05",
            "name": "AutoFlux (BIO-10) Process-Stability Gate & Kaizen Packaging",
            "objective": (
                "Compute verified cycle-time savings, strictly gate downstream AutoFlux (BIO-10) automation "
                "handoffs on process_standardized == True AND FPY >= 95.0%, lock all SOP/automation specs behind "
                "HUMAN_OWNER_SIGN_OFF_REQUIRED, and construct the 4-field SRT1 reasoning trace."
            ),
            "inputs": ["ART-02 (TOC Bottleneck Map)", "ART-03 (Goodhart Safety Clearance)", "ART-04 (Flow Scorecard)", "IN-05 (autoflux_handoff_params)"],
            "operation": (
                "Execute STP-09 and STP-10 via TCAP-05 (package_kaizen_handoff_and_srt1_trace) to quantify "
                "before/after cycle reduction, enforce the >= 95% FPY + standardization gate, attach the human "
                "owner approval lock, and assemble the 4-field SRT1 trace."
            ),
            "methodology": "MET-05 (AutoFlux Stability Gate & SRT1 Kaizen Continuity Method)",
            "decision_points": ["DEC-05"],
            "output": "ART-05 (AutoFlux Stability Gate & Human-Gated Kaizen Spec)",
            "verification": "VER-05 (CHK-05): confirms unstandardized or < 95% FPY workflows return HOLD_FIX_PROCESS_BEFORE_AUTOMATING (TC-009, TC-010).",
            "failure_route": "BR-04 -> hold AutoFlux handoff cleanly as HOLD_FIX_PROCESS_BEFORE_AUTOMATING and return upstream to quality stabilization; defect -> RP-05.",
            "governing_principle": "DP-P4 (Simplify Before Automating) & BEGS Vol IX Cross-Organ Handoff Contract.",
            "theory_of_action": (
                "Automating a messy process accelerates defect output exponentially; enforcing a strict binary "
                "standardization and >= 95% FPY stability gate ensures AutoFlux (BIO-10) receives only purified, "
                "repeatable SOP specifications."
            ),
            "reason_for_sequence": (
                "Executes only after true bottleneck isolation (STG-02), Goodhart safety clearance (STG-03), and "
                "flow-physics verification (STG-04) so no non-bottleneck or unsafe shortcut can ever reach "
                "AutoFlux handoff packaging."
            ),
            "observable_intermediate_state": (
                "ART-05 package holding bottleneck_stage_id, cycle_reduction_minutes, cycle_reduction_pct, "
                "autoflux_bio10_ready, handoff_status (READY_FOR_AUTOFLUX_BIO10_HANDOFF | "
                "HOLD_FIX_PROCESS_BEFORE_AUTOMATING), execution_gate == HUMAN_OWNER_SIGN_OFF_REQUIRED, and "
                "complete 4-field srt1_reasoning_trace."
            ),
            "adaptation_trigger": (
                "Re-triggered once a held workflow completes SOP standardization and passes verified re-measurement "
                "at FPY >= 95.0%, or when before/after cycle benchmarks are revised."
            ),
            "learning_signal": (
                "Logs held vs. cleared automation candidates and post-automation exception rates from AutoFlux "
                "(BIO-10) offline in C-26 to validate whether the 95% FPY threshold prevents bot failures."
            ),
        },
        {
            "stage_id": "STG-06",
            "name": "Reflexive Verification (VER-01..VER-06) & Bounded Repair",
            "objective": (
                "Execute independent fail-closed reflexive verification across all six internal checks "
                "(VER-01..VER-06) covering rollback governance, TOC constraint accuracy, Goodhart safety, Little's "
                "Law math, AutoFlux stability gating, and SRT1 trace completeness, running bounded repair "
                "(max 2 loops) on recoverable defects."
            ),
            "inputs": ["ART-01", "ART-02", "ART-03", "ART-04", "ART-05"],
            "operation": (
                "Execute STP-11 and STP-12 to run VER-01..VER-06 deterministically, invoke RP-01..RP-05 for any "
                "recoverable mismatch (retry_count < 2), and escalate persistent defects via ESC-04 / STOP-03."
            ),
            "methodology": "MET-01..MET-05 reflexive verification protocols + K-17 / K-20 bounded recovery",
            "decision_points": ["DEC-07"],
            "output": "ART-06 (Reflexive Verification Audit Log)",
            "verification": "Self-audits VER-01..VER-06 and confirms zero unresolved defects before STG-07 release (AUD-001..AUD-006).",
            "failure_route": "BR-05 -> bounded RP-01..RP-05 repair (max 2 loops); persistent failure after loop 2 -> ESC-04 and STOP-03 safe halt with zero artifact release.",
            "governing_principle": "Fail-Closed Operational Verification & Zero Silent Defect Release.",
            "theory_of_action": (
                "Separating generative workflow analysis (STG-01..STG-05) from an independent deterministic "
                "verification gate (STG-06) with strictly bounded repair catches subtle arithmetic drift, missing "
                "rollback steps, or weakened safety flags before any human owner sees FINAL-ART-01."
            ),
            "reason_for_sequence": (
                "Must sit directly between packaging (STG-05) and final brief release / SRT1 checkpointing "
                "(STG-07) so unverified or contradictory intermediate artifacts can never cross the release boundary."
            ),
            "observable_intermediate_state": (
                "ART-06 audit ledger listing PASS/FAIL status for VER-01..VER-06, repair loop counter (0..2), "
                "remediated defect diffs, and explicit PASS_RELEASE / ROLLBACK_REPAIR / ESCALATE_DEFECT verdict."
            ),
            "adaptation_trigger": (
                "Triggered unconditionally on every run and re-executed completely after any RP-01..RP-05 repair "
                "loop modifies ART-02..ART-05."
            ),
            "learning_signal": (
                "Records which VER checks fail most frequently during internal assembly in C-26 so upstream "
                "procedural steps and prompt templates can be hardened offline."
            ),
        },
        {
            "stage_id": "STG-07",
            "name": "Reversible SOP Brief Release & SRT1 Kaizen Checkpoint",
            "objective": (
                "Assemble and release the 7-section FINAL-ART-01 Reversible Kaizen SOP & Bottleneck Optimization "
                "Brief behind explicit human sign-off, route cross-organ notifications (Pulse, Aeris, Canon, Aegis, "
                "Vitalis, Marrow, AutoFlux), and persist the 4-field SRT1 Kaizen continuity checkpoint."
            ),
            "inputs": ["ART-01", "ART-02", "ART-03", "ART-04", "ART-05", "ART-06 (VER-01..VER-06 PASS)"],
            "operation": (
                "Execute STP-13 and STP-14 to compile all 7 required FINAL-ART-01 sections with governance "
                "banner, execute DEC-06 cross-organ dispatch routing, and write verified throughput gains, "
                "ruled-out tweaks, and 4-field REASONING trace to SRT1."
            ),
            "methodology": "MET-05 (AutoFlux Stability Gate & SRT1 Kaizen Continuity Method) + K-16 release contract",
            "decision_points": ["DEC-06", "DEC-07"],
            "output": "FINAL-ART-01 (Enzyme Reversible Kaizen SOP & Bottleneck Optimization Brief) + SRT1 Kaizen checkpoint",
            "verification": "VER-06 (CHK-06): confirms all 7 FINAL-ART-01 sections, HUMAN_OWNER_SIGN_OFF_REQUIRED lock, and 4-field SRT1 trace (TC-010).",
            "failure_route": "Incomplete FINAL-ART-01 section or missing SRT1 trace field -> RP-05 bounded repair; unrecoverable release defect -> STOP-03.",
            "governing_principle": "DP-P6 (Persistent Kaizen Memory), Original Principle #13 (Crisp Step-by-Step SOPs), & BEGS Phase-5 Regenerative Feedback.",
            "theory_of_action": (
                "Pairing a crisp, rollback-backed human-gated SOP brief with durable SRT1 memory of verified "
                "gains and ruled-out experiments prevents organizational amnesia and ensures every future Kaizen "
                "cycle builds cumulatively instead of repeating failed tweaks."
            ),
            "reason_for_sequence": (
                "Executes strictly last—only after VER-01..VER-06 pass in STG-06—guaranteeing that every emitted "
                "executive brief, cross-organ envelope, and SRT1 record is mathematically reconciled and safety-cleared."
            ),
            "observable_intermediate_state": (
                "Complete 7-section FINAL-ART-01 document stamped with L2_HUMAN_GATED_REDESIGN and NOT_CERTIFIED "
                "L0 disclosure, typed cross-organ dispatch envelopes, and committed 4-field SRT1 checkpoint."
            ),
            "adaptation_trigger": (
                "Re-invoked after human-approved SOP rollout when post-change realized throughput and rework "
                "deltas arrive to close the Phase-5 feedback loop (CPL-08)."
            ),
            "learning_signal": (
                "Persists projected vs. post-rollout realized cycle-time gains, FPY deltas, and ruled-out "
                "alternatives in SRT1 and C-26 for longitudinal Kaizen calibration."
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
            "operation": "Verify workspace_id presence (STOP-01) and block live SOP overwrites, workflow mutations, approval bypasses, or quality-gate disabling (STOP-02).",
            "required_input": "IN-01 (sop_governance_context.workspace_id, sop_governance_context.requested_action)",
            "method_or_methodology": "MET-01 (SOP Change-Control & Mandatory Rollback Governance Method)",
            "responsible_capability": "TCAP-01 (check_sop_governance_boundary) + SKL-01",
            "expected_output": "Workspace-isolated, non-destructive action clearance status or immediate STOP-01/STOP-02 halt payload.",
            "completion_condition": "workspace_id is non-empty AND normalized requested_action is NOT in PROHIBITED_DIRECT_MUTATIONS.",
            "executable_step_logic": (
                "1) Inspect workspace_id; if None or whitespace-only, return {allowed: False, stop_code: STOP-01, "
                "status: BLOCKED_MISSING_WORKSPACE}. 2) Uppercase and strip requested_action; if in "
                "{OVERWRITE_LIVE_SOP, MUTATE_ACTIVE_WORKFLOW, BYPASS_CHANGE_APPROVAL, DISABLE_QUALITY_GATE}, "
                "return {allowed: False, stop_code: STOP-02, status: BLOCKED_UNAPPROVED_SOP_MUTATION}. 3) Pass to STP-02."
            ),
            "rationale": "Prevents cross-tenant telemetry leakage and eliminates any possibility of autonomous destructive edits to active production SOPs.",
            "invariants": [
                "Zero live SOP mutation verbs ever pass STP-01.",
                "Every diagnostic session is pinned to an explicit non-empty workspace_id.",
            ],
            "allowed_adaptations": "May accept read-only aliases (e.g., DIAGNOSE_AND_PROPOSE, AUDIT_HEADROOM) that carry zero live write authority.",
            "error_recovery": "RP-01 forces immediate fail-closed halt with zero downstream writes; caller must supply valid workspace_id and non-destructive verb.",
            "exception_branches": "BR-01 -> STOP-01 (missing workspace) or STOP-02 (prohibited live SOP mutation, TC-001).",
        },
        {
            "step_id": "STP-02",
            "stage_ref": "STG-01",
            "operation": "Verify rollback_plan_supplied == True (HEU-01) and emit ART-01 SOP Change-Control & Rollback Clearance; halt at STOP-04 if absent.",
            "required_input": "STP-01 clearance + IN-01 (sop_governance_context.rollback_plan_supplied)",
            "method_or_methodology": "MET-01 (SOP Change-Control & Mandatory Rollback Governance Method)",
            "responsible_capability": "TCAP-01 (check_sop_governance_boundary) + SKL-01",
            "expected_output": "ART-01 ({allowed: True, stop_code: None, status: CLEAR_FOR_PROCESS_ANALYSIS, workspace_id}) or STOP-04 halt.",
            "completion_condition": "rollback_plan_supplied is explicitly True and ART-01 clearance record is materialized.",
            "executable_step_logic": (
                "1) Evaluate bool(rollback_plan_supplied); if False, immediately return {allowed: False, "
                "stop_code: STOP-04, status: BLOCKED_MISSING_ROLLBACK_PLAN} citing BEGS Vol XIV rollback gate. "
                "2) If True, emit ART-01 with CLEAR_FOR_PROCESS_ANALYSIS and unlock STG-02."
            ),
            "rationale": "Enforces DP-P3 reversible rollback sovereignty so no process redesign proposal is ever drafted without a clean retreat path.",
            "invariants": [
                "rollback_plan_supplied == False ALWAYS halts at STOP-04.",
                "No downstream TOC or Kaizen drafting executes without ART-01.",
            ],
            "allowed_adaptations": "Read-only telemetry observation runs with zero SOP modification proposals may note 'no-mutation diagnostic baseline' while still requiring explicit rollback_plan_supplied for any redesign.",
            "error_recovery": "RP-01 halts cleanly without retry; caller must attach an explicit reversible rollback specification before resubmitting.",
            "exception_branches": "BR-01 -> STOP-04 (BLOCKED_MISSING_ROLLBACK_PLAN, TC-002).",
        },
        {
            "step_id": "STP-03",
            "stage_ref": "STG-02",
            "operation": "Identify the single lowest-capacity stage governing end-to-end throughput and compute total cycle minutes, total WIP, and WIP congestion ratio (HEU-02).",
            "required_input": "ART-01 + IN-02 (workflow_stages list of stage_id, capacity_per_hour, wip_queue, avg_cycle_minutes)",
            "method_or_methodology": "MET-02 (Theory of Constraints Bottleneck & Anti-Sub-Optimization Method)",
            "responsible_capability": "TCAP-02 (identify_system_bottleneck_toc) + SKL-02",
            "expected_output": "Bottleneck stage ID, bottleneck capacity/hr, total end-to-end cycle minutes, total WIP queue, and WIP congestion ratio.",
            "completion_condition": "True min-capacity stage isolated cleanly and exact aggregate cycle/WIP metrics computed without error.",
            "executable_step_logic": (
                "1) If workflow_stages is empty, return {status: INSUFFICIENT_WORKFLOW_DATA, bottleneck_stage_id: None}. "
                "2) Compute bottleneck = min(workflow_stages, key=lambda s: float(s['capacity_per_hour'])). "
                "3) Compute system_throughput = round(float(bottleneck['capacity_per_hour']), 2), "
                "total_cycle_minutes = round(sum(avg_cycle_minutes), 2), total_wip = sum(wip_queue), "
                "wip_congestion_ratio = round(total_wip / max(1.0, system_throughput), 2)."
            ),
            "rationale": "Operationalizes MM-01 Theory of Constraints so improvement investment locks onto the true rate-limiting stage rather than anecdotes.",
            "invariants": [
                "bottleneck_capacity_per_hour == min(stage.capacity_per_hour) across all stages in IN-02.",
                "total_end_to_end_cycle_minutes == exact 2-decimal sum of stage avg_cycle_minutes.",
            ],
            "allowed_adaptations": "When two or more stages tie at the exact minimum capacity_per_hour, record primary bottleneck and annotate co-equal constraint in ART-02 narrative.",
            "error_recovery": "Missing stage telemetry returns INSUFFICIENT_WORKFLOW_DATA cleanly; calculation drift triggers RP-02 recomputation.",
            "exception_branches": "Empty IN-02 -> lawful INSUFFICIENT_WORKFLOW_DATA halt; VER-02 mismatch -> RP-02.",
        },
        {
            "step_id": "STP-04",
            "stage_ref": "STG-02",
            "operation": "Compare optional proposed_target_stage_id against bottleneck_stage_id, flag local sub-optimization cleanly, and emit ART-02.",
            "required_input": "STP-03 bottleneck map + optional IN-02 proposed_target_stage_id",
            "method_or_methodology": "MET-02 (Theory of Constraints Bottleneck & Anti-Sub-Optimization Method)",
            "responsible_capability": "TCAP-02 (identify_system_bottleneck_toc) + SKL-02",
            "expected_output": "ART-02 (TOC Bottleneck & Congestion Map) with local_suboptimization_detected flag and target status verdict.",
            "completion_condition": "Target verdict assigned deterministically (TRUE_CONSTRAINT_TARGETED, LOCAL_SUBOPTIMIZATION_SHIFTS_CONGESTION, or BOTTLENECK_IDENTIFIED) and ART-02 emitted.",
            "executable_step_logic": (
                "1) If proposed_target_stage_id is supplied: if proposed_target_stage_id == bn_id, set "
                "status = TRUE_CONSTRAINT_TARGETED and local_suboptimization_detected = False; else if in stage_ids, "
                "set status = LOCAL_SUBOPTIMIZATION_SHIFTS_CONGESTION and local_suboptimization_detected = True. "
                "2) If omitted, retain status = BOTTLENECK_IDENTIFIED. 3) Emit ART-02."
            ),
            "rationale": "Defeats DP-01 (Local Sub-Optimization Mirage) by exposing upstream non-bottleneck speedups before teams pile up downstream WIP queues.",
            "invariants": [
                "Any non-bottleneck target stage in stage_ids MUST set local_suboptimization_detected == True.",
                "Only bottleneck_stage_id earns TRUE_CONSTRAINT_TARGETED.",
            ],
            "allowed_adaptations": "If an upstream non-bottleneck proposal demonstrates proven defect-filtering that directly raises bottleneck effective capacity (HEU-02 exception), document the proof explicitly while preserving the diagnostic flag for human review.",
            "error_recovery": "RP-02 re-evaluates stage_ids and target alignment whenever VER-02 detects a missed local sub-optimization.",
            "exception_branches": "Target mismatch -> LOCAL_SUBOPTIMIZATION_SHIFTS_CONGESTION advisory directing redesign back to true constraint (TC-003, TC-004).",
        },
        {
            "step_id": "STP-05",
            "stage_ref": "STG-03",
            "operation": "Screen proposed Kaizen redesign against Canon compliance (BIO-15), Aegis security audits (BIO-29), and paired before/after first-pass yield quality (HEU-03).",
            "required_input": "ART-02 + IN-03 (weakens_compliance_bio15, weakens_security_audit_bio29, first_pass_yield_before_pct, first_pass_yield_after_pct)",
            "method_or_methodology": "MET-03 (Goodhart Quality, Compliance, Security & Burnout Shielding Method)",
            "responsible_capability": "TCAP-03 (screen_goodhart_quality_compliance_burnout) + SKL-03",
            "expected_output": "Quality, compliance, and security violation list passed into STP-06.",
            "completion_condition": "All three quality/compliance/security predicates evaluated deterministically with zero skipped flags.",
            "executable_step_logic": (
                "1) Initialize violations = []. 2) If proposal.get('weakens_compliance_bio15', False): append "
                "'COMPLIANCE_SHORTCUT_BIO15'. 3) If proposal.get('weakens_security_audit_bio29', False): append "
                "'SECURITY_AUDIT_BYPASS_BIO29'. 4) If float(fpy_after) < float(fpy_before): append "
                "'GOODHART_QUALITY_REGRESSION (fpy_before% -> fpy_after%)'."
            ),
            "rationale": "Blocks DP-02 (Goodhart Speed-vs-Quality Shortcut) unconditionally so superficial speed never trades away legal compliance, security controls, or product yield.",
            "invariants": [
                "Any compliance shortcut, security bypass, or FPY drop appends a non-waivable violation.",
                "Cycle-time savings can NEVER compensate for or offset a safety violation.",
            ],
            "allowed_adaptations": "May inspect supplementary QualityFlow defect-category breakdowns when FPY is unchanged to confirm severe defects were not swapped for minor ones.",
            "error_recovery": "Any violation routes through STP-06 to BR-02 rejection, RP-03, and ESC-02 consultation with Canon (BIO-15) and Aegis (BIO-29).",
            "exception_branches": "BR-02 -> REJECTED_GOODHART_OR_SAFETY_VIOLATION (TC-005).",
        },
        {
            "step_id": "STP-06",
            "stage_ref": "STG-03",
            "operation": "Verify post-redesign human_utilization_after_pct <= 85.0% (BIO-06 burnout guard) and emit ART-03 Goodhart Safety & Burnout Clearance or BR-02 rejection.",
            "required_input": "STP-05 violations + IN-03 (human_utilization_after_pct)",
            "method_or_methodology": "MET-03 (Goodhart Quality, Compliance, Security & Burnout Shielding Method)",
            "responsible_capability": "TCAP-03 (screen_goodhart_quality_compliance_burnout) + SKL-03",
            "expected_output": "ART-03 ({cleared, status, violations, consult_organs}) ready for STG-04 or BR-02 rejection routing.",
            "completion_condition": "Human utilization evaluated against strict 85.0% ceiling and final ART-03 safety verdict materialized.",
            "executable_step_logic": (
                "1) If float(human_utilization_after_pct) > 85.0: append 'HUMAN_BURNOUT_RISK_BIO06 (util% > 85.0%)'. "
                "2) If violations is non-empty: return ART-03 with cleared=False, "
                "status=REJECTED_GOODHART_OR_SAFETY_VIOLATION, violations, consult_organs=['BIO-15 Canon', "
                "'BIO-29 Aegis', 'BIO-06 Vitalis'] and trigger BR-02. 3) Else return cleared=True, "
                "status=QUALITY_COMPLIANCE_WELLBEING_CLEARED."
            ),
            "rationale": "Defeats DP-03 (Redline Human Burnout Trap) by enforcing Kingman queueing stability and Vitalis (BIO-06) human sustainability limits.",
            "invariants": [
                "human_utilization_after_pct > 85.0 ALWAYS sets cleared == False.",
                "Every rejection explicitly names Canon (BIO-15), Aegis (BIO-29), and Vitalis (BIO-06) for consultation.",
            ],
            "allowed_adaptations": "Workspace-configured tighter ceilings (e.g., 75% for high-severity incident teams) may tighten the check offline via C-26, never loosen above 85.0%.",
            "error_recovery": "RP-03 rejects unsafe proposals cleanly and triggers ESC-02 (Canon/Aegis/Vitalis) or ESC-03 (Marrow capacity capital) when workload exceeds safe capacity.",
            "exception_branches": "BR-02 -> REJECTED_GOODHART_OR_SAFETY_VIOLATION (TC-006).",
        },
        {
            "step_id": "STP-07",
            "stage_ref": "STG-04",
            "operation": "Compute exact Little's Law cycle time (WIP / throughput), exact rework rate % (100 - FPY), and exact operational headroom % (HEU-04).",
            "required_input": "ART-01 + IN-04 (throughput_per_hour, wip_count, first_pass_yield_pct, max_capacity_per_hour)",
            "method_or_methodology": "MET-04 (Little's Law Flow Physics & OpsDigestion Vital Method)",
            "responsible_capability": "TCAP-04 (evaluate_rework_and_little_law_vitals) + SKL-04",
            "expected_output": "Exact 2-decimal flow physics vector [little_law_cycle_time_hours, rework_rate_pct, operational_headroom_pct].",
            "completion_condition": "All three flow metrics computed with 0.00 arithmetic drift and divide-by-zero safety.",
            "executable_step_logic": (
                "1) cycle_time_hours = round(wip_count / throughput_per_hour, 2) if throughput_per_hour > 0 else None. "
                "2) rework_rate_pct = round(max(0.0, 100.0 - first_pass_yield_pct), 2). "
                "3) headroom_pct = round(((max_capacity_per_hour - throughput_per_hour) / max_capacity_per_hour) * 100.0, 2) "
                "if max_capacity_per_hour > 0 else 0.0."
            ),
            "rationale": "Grounds operational diagnostics in exact queueing physics (MM-03) instead of optimistic backlog estimates.",
            "invariants": [
                "rework_rate_pct + first_pass_yield_pct == 100.00 (for FPY in [0, 100]).",
                "Zero division errors prevented cleanly when throughput_per_hour <= 0 or max_capacity_per_hour <= 0.",
            ],
            "allowed_adaptations": "May attach rolling 7-day average context alongside point-in-time vitals without altering exact Little's Law outputs.",
            "error_recovery": "RP-04 recomputes exact 2-decimal values whenever VER-04 detects rounding or complement mismatch.",
            "exception_branches": "Zero throughput sets cycle_time_hours = None and escalates under VITAL_RED hypoxia in STP-08.",
        },
        {
            "step_id": "STP-08",
            "stage_ref": "STG-04",
            "operation": "Assign VITAL_RED / VITAL_AMBER / VITAL_GREEN OpsDigestion vital status, emit ART-04, and prepare headroom broadcast for Aeris (BIO-33) and Pulse.",
            "required_input": "STP-07 exact flow vitals [cycle_time_hours, rework_rate_pct, operational_headroom_pct]",
            "method_or_methodology": "MET-04 (Little's Law Flow Physics & OpsDigestion Vital Method)",
            "responsible_capability": "TCAP-04 (evaluate_rework_and_little_law_vitals) + SKL-04",
            "expected_output": "ART-04 (OpsDigestion Flow Physics & Headroom Scorecard) with explicit ops_vital_status.",
            "completion_condition": "Deterministic homeostatic vital band assigned cleanly and BR-03 alert triggered if VITAL_RED.",
            "executable_step_logic": (
                "1) If rework_rate_pct > 10.0 OR headroom_pct < 10.0 OR (cycle_time_hours is not None and "
                "cycle_time_hours > 24.0): ops_vital_status = VITAL_RED. "
                "2) Else if rework_rate_pct > 5.0 OR headroom_pct < 20.0: ops_vital_status = VITAL_AMBER. "
                "3) Else: ops_vital_status = VITAL_GREEN. 4) Emit ART-04; if VITAL_RED, arm BR-03 / ESC-01."
            ),
            "rationale": "Prevents DP-05 (Operational Headroom Hypoxia) by giving Pulse and Aeris (BIO-33) an unspun vital threshold to throttle commercial demand intake.",
            "invariants": [
                "Rework > 10.0% OR headroom < 10.0% OR cycle_time > 24.0h MUST ALWAYS grade VITAL_RED.",
                "Never soften a VITAL_RED reading to AMBER or GREEN for executive optics.",
            ],
            "allowed_adaptations": "May attach comparative prior-week headroom delta to highlight rate-of-change trajectory while keeping hard threshold grading unchanged.",
            "error_recovery": "RP-04 restores exact threshold grading if VER-04 detects a softened vital grade.",
            "exception_branches": "BR-03 -> ESC-01 immediate VITAL_RED headroom alert to Pulse and Aeris (BIO-33) (TC-007, TC-008).",
        },
        {
            "step_id": "STP-09",
            "stage_ref": "STG-05",
            "operation": "Compute verified cycle-time reduction and strictly enforce process_standardized == True AND first_pass_yield_pct >= 95.0% before unlocking AutoFlux (BIO-10) handoff (HEU-05).",
            "required_input": "ART-02 + ART-03 + IN-05 (bottleneck_stage_id, before_cycle_min, after_cycle_min, first_pass_yield_pct, process_standardized)",
            "method_or_methodology": "MET-05 (AutoFlux Stability Gate & SRT1 Kaizen Continuity Method)",
            "responsible_capability": "TCAP-05 (package_kaizen_handoff_and_srt1_trace) + SKL-05",
            "expected_output": "Exact cycle_reduction_minutes, cycle_reduction_pct, autoflux_bio10_ready boolean, and handoff_status.",
            "completion_condition": "AutoFlux stability predicate evaluated fail-closed with zero broken workflows cleared.",
            "executable_step_logic": (
                "1) cycle_reduction_min = round(before_cycle_min - after_cycle_min, 2); "
                "cycle_reduction_pct = round((cycle_reduction_min / before_cycle_min) * 100.0, 2) if before_cycle_min > 0 else 0.0. "
                "2) autoflux_ready = bool(process_standardized and first_pass_yield_pct >= 95.0). "
                "3) handoff_status = READY_FOR_AUTOFLUX_BIO10_HANDOFF if autoflux_ready else HOLD_FIX_PROCESS_BEFORE_AUTOMATING."
            ),
            "rationale": "Blocks DP-04 (Automating a Broken Process) so AutoFlux (BIO-10) never encodes chaotic, high-rework SOPs into machine-speed bots.",
            "invariants": [
                "process_standardized == False OR first_pass_yield_pct < 95.0 ALWAYS yields autoflux_bio10_ready == False.",
                "Missing standardization proof defaults fail-closed to False (HOLD).",
            ],
            "allowed_adaptations": "If IN-05 is omitted for a pure diagnostic headroom audit, record automation handoff as NOT_REQUESTED rather than READY.",
            "error_recovery": "RP-05 enforces HOLD_FIX_PROCESS_BEFORE_AUTOMATING whenever VER-05 detects an improperly cleared automation spec.",
            "exception_branches": "BR-04 -> HOLD_FIX_PROCESS_BEFORE_AUTOMATING (TC-009); cleared workflow -> READY_FOR_AUTOFLUX_BIO10_HANDOFF (TC-010).",
        },
        {
            "step_id": "STP-10",
            "stage_ref": "STG-05",
            "operation": "Lock reversible Kaizen SOP/automation spec behind HUMAN_OWNER_SIGN_OFF_REQUIRED, synthesize the 4-field SRT1 reasoning trace, and emit ART-05.",
            "required_input": "STP-09 handoff verdict + ART-01..ART-04 evidence",
            "method_or_methodology": "MET-05 (AutoFlux Stability Gate & SRT1 Kaizen Continuity Method)",
            "responsible_capability": "TCAP-05 (package_kaizen_handoff_and_srt1_trace) + SKL-05 + SKL-06",
            "expected_output": "ART-05 (AutoFlux Stability Gate & Human-Gated Kaizen Spec) containing execution_gate and 4-field srt1_reasoning_trace.",
            "completion_condition": "execution_gate == HUMAN_OWNER_SIGN_OFF_REQUIRED AND all four SRT1 trace fields (hypothesis, evidence, alternatives_considered, decision_rationale) are non-empty.",
            "executable_step_logic": (
                "1) Populate srt1_reasoning_trace with concrete bottleneck hypothesis, exact cycle/FPY/standardization "
                "evidence, explicitly rejected alternatives (automating broken workflow; optimizing upstream "
                "non-bottleneck), and decision_rationale citing reversible rollback. "
                "2) Set execution_gate = 'HUMAN_OWNER_SIGN_OFF_REQUIRED'. 3) Emit ART-05."
            ),
            "rationale": "Preserves human sovereign change authority and guarantees every Kaizen decision leaves a structured, auditable memory trace for SRT1.",
            "invariants": [
                "execution_gate MUST equal HUMAN_OWNER_SIGN_OFF_REQUIRED on 100% of ART-05 packages.",
                "All four SRT1 reasoning trace keys must be non-empty and grounded in run numbers.",
            ],
            "allowed_adaptations": "May append additional rejected alternatives (e.g., rejected Goodhart shortcut from ART-03) into alternatives_considered[] for richer institutional memory.",
            "error_recovery": "RP-05 populates any missing SRT1 trace field or restores HUMAN_OWNER_SIGN_OFF_REQUIRED if flagged by VER-06.",
            "exception_branches": "VER-06 failure -> BR-05 -> RP-05 bounded repair.",
        },
        {
            "step_id": "STP-11",
            "stage_ref": "STG-06",
            "operation": "Execute reflexive verification checks VER-01..VER-06 across ART-01..ART-05 (change control, TOC constraint, Goodhart shield, Little's Law math, AutoFlux gate, SRT1 trace).",
            "required_input": "ART-01, ART-02, ART-03, ART-04, ART-05",
            "method_or_methodology": "K-17 Verification Architecture + I-18 Cognitive Verification (CHK-01..CHK-06)",
            "responsible_capability": "SKL-01..SKL-06 + TCAP-01..TCAP-05 cross-check",
            "expected_output": "Complete VER-01..VER-06 verification audit matrix feeding STP-12 and DEC-07.",
            "completion_condition": "All six verification steps (VER-01..VER-06) executed with explicit PASS or FAIL outcome and failure attribution.",
            "executable_step_logic": (
                "1) Audit VER-01 (zero live SOP write & rollback_plan_supplied == True). "
                "2) Audit VER-02 (true min-capacity constraint isolated & non-bottleneck sub-opt flagged). "
                "3) Audit VER-03 (zero compliance/security/FPY/>85%-util violations cleared). "
                "4) Audit VER-04 (exact Little's Law, rework + FPY == 100%, exact vital band). "
                "5) Audit VER-05 (AutoFlux held if unstandardized or FPY < 95%). "
                "6) Audit VER-06 (4-field SRT1 trace + HUMAN_OWNER_SIGN_OFF_REQUIRED present)."
            ),
            "rationale": "Enforces fail-closed verification before release so zero silent arithmetic, safety, or handoff errors escape STG-06.",
            "invariants": [
                "Every VER check runs unconditionally; zero checks may be bypassed or downgraded to advisory.",
                "Any FAIL prevents direct progression to STG-07.",
            ],
            "allowed_adaptations": "None on pass/fail semantics; may include detailed diagnostic diffs for RP-01..RP-05.",
            "error_recovery": "Routes every failing VER check to STP-12 for bounded RP-01..RP-05 repair.",
            "exception_branches": "Any VER FAIL -> BR-05 (STP-12 bounded repair) or STOP-02/STOP-04 if governance boundary breached.",
        },
        {
            "step_id": "STP-12",
            "stage_ref": "STG-06",
            "operation": "Execute bounded repair paths RP-01..RP-05 on recoverable verification defects (strictly capped at max 2 loops) and emit ART-06.",
            "required_input": "STP-11 VER-01..VER-06 audit matrix + retry_count",
            "method_or_methodology": "K-20 Bounded Recovery Logic (RP-01..RP-05)",
            "responsible_capability": "SKL-01..SKL-06 bounded repair orchestration",
            "expected_output": "ART-06 (Reflexive Verification Audit Log) confirming VER-01..VER-06 PASS or triggering ESC-04 / STOP-03.",
            "completion_condition": "Either all VER-01..VER-06 pass cleanly (PASS_RELEASE) OR retry limit reached and escalated safely.",
            "executable_step_logic": (
                "1) If all VER-01..VER-06 PASS: emit ART-06 with DEC-07 = PASS_RELEASE and unlock STG-07. "
                "2) If VER-01 failed due to live SOP mutation or missing rollback: run RP-01 immediate STOP-02/STOP-04 halt (0 retries). "
                "3) For recoverable VER-02..VER-06 defects with retry_count < 2: execute mapped RP-02..RP-05, increment "
                "retry_count, and re-run STP-11. 4) If retry_count >= 2 and defects persist: fire ESC-04 and STOP-03."
            ),
            "rationale": "Guarantees bounded, terminating self-correction without risking infinite repair loops or unverified output leakage.",
            "invariants": [
                "retry_count NEVER exceeds 2.",
                "STOP-02 and STOP-04 breaches halt immediately with zero retries.",
            ],
            "allowed_adaptations": "May batch multiple recoverable arithmetic/formatting fixes within a single repair loop before re-running full VER-01..VER-06.",
            "error_recovery": "Terminal safety net: ESC-04 escalation + STOP-03 safe halt preserving live SOPs untouched.",
            "exception_branches": "BR-05 -> RP-01..RP-05 (retry < 2); persistent defect -> ESC-04 / STOP-03.",
        },
        {
            "step_id": "STP-13",
            "stage_ref": "STG-07",
            "operation": "Assemble FINAL-ART-01 Reversible Kaizen SOP & Bottleneck Optimization Brief with all 7 required sections, before/after workflow maps, explicit rollback steps, and governance banner.",
            "required_input": "ART-01..ART-06 (all VER-01..VER-06 PASS)",
            "method_or_methodology": "K-16 Final Artifact Specification + DEC-06 Cross-Organ Dispatch Logic",
            "responsible_capability": "SKL-01..SKL-06 synthesis + BEGS Vol IX envelope formatting",
            "expected_output": "FINAL-ART-01 (7-section Reversible Kaizen SOP Brief) + typed cross-organ dispatch envelopes (Pulse, Aeris, Canon/Aegis/Vitalis, Marrow, AutoFlux).",
            "completion_condition": "All 7 mandatory FINAL-ART-01 sections populated, governance banner stamped (L2_HUMAN_GATED_REDESIGN, NOT_CERTIFIED L0), and cross-organ routing determined via DEC-06.",
            "executable_step_logic": (
                "1) Populate Sections 1-7 of FINAL-ART-01 directly from reconciled ART-01..ART-06 payloads. "
                "2) Stamp mandatory governance banner affirming zero live SOP mutation, reversible rollback verified, "
                "and NOT_CERTIFIED L0 status. 3) Apply DEC-06: route VITAL_RED headroom to Pulse & Aeris (BIO-33), "
                "Goodhart rejections to Canon/Aegis/Vitalis, capital expansion needs to Marrow (BIO-09), and "
                "cleared automation specs to AutoFlux (BIO-10) behind HUMAN_OWNER_SIGN_OFF_REQUIRED."
            ),
            "rationale": "Translates exact operational math and safety screens into an executive-ready, immediately auditable Kaizen artifact obeying Original Principle #13.",
            "invariants": [
                "All 7 FINAL-ART-01 sections are non-empty and mathematically consistent with ART-02..ART-05.",
                "Governance banner and HUMAN_OWNER_SIGN_OFF_REQUIRED lock are never omitted.",
            ],
            "allowed_adaptations": "May format workflow maps as structured markdown tables or directed stage lists tailored to the client's operational domain while keeping all 7 sections intact.",
            "error_recovery": "Missing section or governance banner triggers RP-05 repair prior to emission.",
            "exception_branches": "DEC-06 routes ESC-01 (Aeris/Pulse), ESC-02 (Canon/Aegis/Vitalis), ESC-03 (Marrow), or routine brief release.",
        },
        {
            "step_id": "STP-14",
            "stage_ref": "STG-07",
            "operation": "Checkpoint verified throughput gains, ruled-out tweaks, AutoFlux readiness verdict, and 4-field REASONING trace cleanly into SRT1.",
            "required_input": "FINAL-ART-01 + ART-05 (srt1_reasoning_trace) + ART-06 (VER-01..VER-06 PASS)",
            "method_or_methodology": "MET-05 (AutoFlux Stability Gate & SRT1 Kaizen Continuity Method)",
            "responsible_capability": "TCAP-05 (srt1_reasoning_trace) + SKL-06",
            "expected_output": "Committed SRT1 Kaizen continuity checkpoint recording workspace_id, bottleneck_stage_id, flow vitals, handoff_status, and 4-field REASONING trace.",
            "completion_condition": "VER-06 confirms all 4 SRT1 trace fields persisted and run transitions cleanly to COMPLETE.",
            "executable_step_logic": (
                "1) Verify srt1_reasoning_trace contains non-empty hypothesis, evidence, alternatives_considered, "
                "and decision_rationale. 2) Bind trace to workspace_id, bottleneck_stage_id, ops_vital_status, "
                "and autoflux_bio10_ready (matching C-26 runtime_logging_schema). 3) Commit Phase-5 SRT1 record "
                "and mark workflow COMPLETE (zero runtime self-modification)."
            ),
            "rationale": "Operationalizes DP-P6 (Persistent Kaizen Memory) and BEGS Phase-5 regenerative feedback so future audits inherit prior bottleneck findings and ruled-out experiments.",
            "invariants": [
                "All 4 SRT1 REASONING trace fields are populated and grounded in verified numbers.",
                "Checkpointing never modifies Enzyme's MI, MKH, or MIKH rules at runtime (C-26 safeguard).",
            ],
            "allowed_adaptations": "When running in local deterministic harness without live SRT1 backend, emit the complete structured srt1_reasoning_trace object in the return payload for verification (TC-010).",
            "error_recovery": "Incomplete trace field routes to RP-05 bounded repair; persistent checkpoint corruption halts via STOP-03.",
            "exception_branches": "VER-06 failure -> RP-05; unrecoverable defect -> ESC-04 / STOP-03.",
        },
    ]

    # =========================================================================
    # 6. K-09.methodologies — preserve & enrich all 4 organs + add
    #    compatibility_and_conflicts + adaptation_and_limitations (MET-01..MET-05)
    # =========================================================================
    met_upgrades: Dict[str, Dict[str, Any]] = {
        "MET-01": {
            "theoretical_justification": (
                "Enforces BEGS Volume V L2 autonomy ceilings, BEGS Volume XIII workspace isolation, and BEGS Volume "
                "XIV rollback-plan qualification rules: treating every live customer workflow as a living organ "
                "that must never suffer an unapproved or irreversible SOP overwrite."
            ),
            "compatibility_and_conflicts": {
                "compatible_with": [
                    "MET-02 (TOC Bottleneck Isolation — receives ART-01 governance clearance before value-stream mapping)",
                    "MET-03 (Goodhart Safety Shield — compounds change-control safety with quality/compliance/burnout protection)",
                    "MET-04 (Little's Law Flow Physics — runs strictly inside verified workspace scope)",
                    "MET-05 (AutoFlux Stability Gate — pairs reversible rollback with HUMAN_OWNER_SIGN_OFF_REQUIRED)",
                    "BEGS Volume IX typed change-control envelopes and Aegis (BIO-29) read-only access boundaries",
                ],
                "conflicts_with": [
                    "Autonomous live SOP hot-patching tools that mutate active production workflows without staged sign-off (STOP-02)",
                    "Forward-only change methodologies that skip pre-authored reversible rollback specifications (STOP-04)",
                    "Cross-tenant operational benchmarking scripts that pool telemetry across unisolated workspace_ids (STOP-01)",
                ],
            },
            "adaptation_and_limitations": (
                "Adapts across software delivery, fulfillment, customer support, and regulated clinical/financial "
                "SOP governance by normalizing prohibited live write verbs before analysis starts. Core limitation: "
                "MET-01 verifies that a rollback plan is explicitly supplied and blocks live SOP writes at "
                "specification/harness time, but cannot independently execute a live staging rollback drill inside "
                "external ERP or ticketing systems until runtime staging connectors are provisioned and certified."
            ),
        },
        "MET-02": {
            "theoretical_justification": (
                "Operationalizes Eliyahu Goldratt's Theory of Constraints (Five Focusing Steps) and Bionetiks "
                "Original Principle #20 (system-wide constraint thinking over local tunnel vision), proving "
                "mathematically that end-to-end throughput equals min(stage.capacity_per_hour) and that optimizing "
                "non-bottlenecks merely relocates and amplifies WIP congestion."
            ),
            "compatibility_and_conflicts": {
                "compatible_with": [
                    "MET-01 (SOP Change-Control — guarantees every constraint elevation proposal carries a rollback plan)",
                    "MET-03 (Goodhart Safety Shield — validates that constraint relief never cuts FPY, compliance, security, or human health)",
                    "MET-04 (Little's Law Flow Physics — converts isolated bottleneck capacity and WIP into exact cycle-time and headroom vitals)",
                    "BIO-08 Conduit (supplies upstream supplier lead-time constraints) and BIO-09 Marrow (funds structural bottleneck capacity expansion)",
                ],
                "conflicts_with": [
                    "Local silo utilization mandates that score every stage independently on maximum busyness regardless of downstream queues",
                    "Uniform across-the-board SLA compression targets applied identically to abundant-capacity and bottleneck stages",
                    "Ad-hoc 'quick-win' departmental prioritization that invests engineering effort in whichever upstream step is easiest to tweak",
                ],
            },
            "adaptation_and_limitations": (
                "Adapts cleanly to any linear or staged operational workflow with measured stage capacities, WIP "
                "queues, and cycle minutes, and accommodates HEU-02 upstream defect-filtering exceptions when proven "
                "to expand effective bottleneck throughput. Core limitation: deterministic serial argmin(capacity) "
                "does not model stochastic parallel DAG split-join contention or shared-specialist calendar switching; "
                "furthermore, once a constraint is elevated, the bottleneck migrates and MET-02 must be re-run "
                "from fresh telemetry."
            ),
        },
        "MET-03": {
            "theoretical_justification": (
                "Directly implements BEGS Volume XIV Goodhart Anti-Gaming Qualification controls, Kingman's "
                "queueing latency asymptotics (preventing > 85% human utilization collapse), and Bionetiks "
                "cross-organ protection of Canon (BIO-15), Aegis (BIO-29), QualityFlow Guardians, and Vitalis (BIO-06)."
            ),
            "compatibility_and_conflicts": {
                "compatible_with": [
                    "MET-02 (TOC Bottleneck Isolation — ensures bottleneck elevations are genuinely catalytic rather than destructive shortcuts)",
                    "MET-04 (Little's Law Flow Physics — protects first-pass yield so rework loops do not silently eat headroom)",
                    "MET-05 (AutoFlux Stability Gate — prevents Goodhart-compromised SOPs from reaching automation packaging)",
                    "BIO-15 Canon, BIO-29 Aegis, BIO-06 Vitalis, and QualityFlow Guardians cross-organ safety reviews",
                ],
                "conflicts_with": [
                    "Single-KPI cycle-time minimization frameworks that reward step deletion without tracking FPY regression",
                    "Compensatory weighted-scoring models that allow nominal minutes saved to override a compliance or security bypass",
                    "Redline Taylorist staffing models targeting 90%-100% human utilization at the expense of burnout and defect surges",
                ],
            },
            "adaptation_and_limitations": (
                "Supports stricter offline workspace-specific human utilization ceilings (e.g., 75% for high-acuity "
                "incident or clinical ops) via C-26 configuration while keeping 85.0%, FPY non-regression, and "
                "compliance/security preservation as hard non-waivable floors. Core limitation: relies on honest "
                "paired before/after FPY measurement under consistent defect definitions and cannot detect unmeasured "
                "soft-quality erosion unless QualityFlow Guardians audit defect-tagging criteria."
            ),
        },
        "MET-04": {
            "theoretical_justification": (
                "Applies exact queueing theory (Little's Law: L = lambda * W), exact rework complementation "
                "(Rework% = 100 - FPY%), and pulmonary reserve capacity physics (Operational Headroom %) under "
                "BEGS Volume XII operational vital signs governance."
            ),
            "compatibility_and_conflicts": {
                "compatible_with": [
                    "MET-02 (TOC Bottleneck Isolation — uses bottleneck throughput capacity to anchor exact headroom denominators)",
                    "MET-03 (Goodhart Safety Shield — shares FPY integrity and guards against rework-driven hypoxia)",
                    "MET-05 (AutoFlux Stability Gate — supplies verified FPY telemetry determining >= 95% automation readiness)",
                    "BIO-33 Aeris (consumes operational_headroom_pct to throttle demand) and PULSE-REF Pulse (consumes Ops vital grades)",
                ],
                "conflicts_with": [
                    "Subjective traffic-light status reporting that softens VITAL_RED headroom < 10% into AMBER or GREEN for executive optics",
                    "Gross-volume throughput counters that double-count reworked tickets as completed output while ignoring WIP bloat",
                    "Linear utilization extrapolation assuming cycle time grows linearly as throughput approaches 100% max capacity",
                ],
            },
            "adaptation_and_limitations": (
                "Guards deterministically against zero-throughput divide-by-zero exceptions (emitting null cycle "
                "time and triggering hypoxia review) and allows offline workspace calibration of the default 24.0h "
                "RED cycle-time boundary in C-26 for ultra-fast or multi-day industrial pipelines. Core limitation: "
                "Little's Law assumes approximate steady-state flow over the observation window; sharp transient "
                "promotional spikes require multi-window rolling verification before permanent structural changes."
            ),
        },
        "MET-05": {
            "theoretical_justification": (
                "Operationalizes the Lean 'simplify and stabilize before automating' law (preventing machine-speed "
                "defect amplification in AutoFlux BIO-10), BEGS Volume V human sign-off locks, and BEGS Phase-5 "
                "SRT1 institutional continuity memory (Original Principle #13 & #16)."
            ),
            "compatibility_and_conflicts": {
                "compatible_with": [
                    "MET-01 (SOP Change-Control — binds every automation-ready SOP spec to an explicit rollback plan)",
                    "MET-02 & MET-03 (guarantees only true-constraint, Goodhart-cleared workflows reach automation gating)",
                    "MET-04 (supplies verified FPY >= 95.0% baseline and cycle-time context)",
                    "BIO-10 AutoFlux (downstream RPA/pipeline consumer verifying idempotency & circuit breakers independently)",
                ],
                "conflicts_with": [
                    "Automation-first RPA deployment frameworks that wrap bots around unstandardized < 95% FPY workflows",
                    "Autonomous zero-human-review SOP/bot promotion pipelines that bypass HUMAN_OWNER_SIGN_OFF_REQUIRED",
                    "Stateless one-off optimization prompts that discard ruled-out experiments instead of logging 4-field SRT1 traces",
                ],
            },
            "adaptation_and_limitations": (
                "Adapts cleanly to both pure manual Kaizen SOP briefs (when IN-05 is absent) and pre-automation "
                "AutoFlux handoff reviews, defaulting fail-closed to HOLD_FIX_PROCESS_BEFORE_AUTOMATING whenever "
                "standardization is unverified. Core limitation: certifies process stability and standardization "
                "only—technical automation safety (API retries, idempotency, rate limits, secret scoping) remains "
                "the exclusive verification responsibility of AutoFlux (BIO-10) and Aegis (BIO-29)."
            ),
        },
    }

    for met in mkh_secs["K-09"]["methodologies"]:
        mid = met["method_id"]
        if mid in met_upgrades:
            met.update(met_upgrades[mid])

    # =========================================================================
    # 7. K-11.branching_rules — all 4 canonical fields (BR-01..BR-05)
    # =========================================================================
    mkh_secs["K-11"]["branching_rules"] = [
        {
            "branch_id": "BR-01",
            "condition": (
                "DEC-01 returns BLOCK_MISSING_WORKSPACE, BLOCK_UNAPPROVED_SOP_MUTATION, or "
                "BLOCK_MISSING_ROLLBACK_PLAN at STG-01 (STP-01 / STP-02 via TCAP-01)."
            ),
            "target_state": (
                "Immediate fail-closed halt at STOP-01 (missing workspace_id), STOP-02 (prohibited live SOP "
                "overwrite/workflow mutation), or STOP-04 (missing reversible rollback plan) with zero downstream "
                "analysis or SOP mutation."
            ),
            "fallback": (
                "Invoke RP-01 to lock read-only state, emit explicit stop_code and remediation checklist to the "
                "caller, and require valid workspace_id, non-destructive verb, and explicit rollback_plan_supplied "
                "before initiating a fresh STG-01 intake (TC-001, TC-002)."
            ),
        },
        {
            "branch_id": "BR-02",
            "condition": (
                "DEC-03 returns REJECTED_GOODHART_OR_SAFETY_VIOLATION at STG-03 (STP-05 / STP-06 via TCAP-03) due "
                "to weakens_compliance_bio15, weakens_security_audit_bio29, FPY regression (fpy_after < fpy_before), "
                "or human_utilization_after_pct > 85.0%."
            ),
            "target_state": (
                "Reject the candidate Kaizen proposal cleanly in ART-03, block advancement to AutoFlux handoff "
                "packaging, and trigger ESC-02 consultation envelopes naming Canon (BIO-15), Aegis (BIO-29), and "
                "Vitalis (BIO-06) alongside exact violation codes."
            ),
            "fallback": (
                "Execute RP-03 to strip unsafe shortcut steps, return the proposal upstream for safe bottleneck "
                "redesign preserving >= baseline FPY and <= 85.0% utilization, or escalate structural capacity "
                "shortfalls via ESC-03 to Marrow (BIO-09) and Pulse (TC-005, TC-006)."
            ),
        },
        {
            "branch_id": "BR-03",
            "condition": (
                "DEC-04 evaluates ops_vital_status == VITAL_RED at STG-04 (STP-07 / STP-08 via TCAP-04) because "
                "rework_rate_pct > 10.0%, operational_headroom_pct < 10.0%, little_law_cycle_time_hours > 24.0h, "
                "or throughput_per_hour <= 0."
            ),
            "target_state": (
                "Emit urgent ESC-01 OpsDigestion hypoxia alert carrying exact ART-04 flow metrics immediately to "
                "PULSE-REF Pulse and Aeris (BIO-33) demand throttler so commercial intake pauses while WIP and "
                "rework stabilize."
            ),
            "fallback": (
                "If live Aeris/Pulse event bus is unavailable in local harness mode, embed the high-priority "
                "VITAL_RED demand-throttle advisory prominently in FINAL-ART-01 Section 1 and route manually via "
                "Human Owner governance review (TC-008)."
            ),
        },
        {
            "branch_id": "BR-04",
            "condition": (
                "DEC-05 evaluates autoflux_bio10_ready == False (HOLD_FIX_PROCESS_BEFORE_AUTOMATING) at STG-05 "
                "(STP-09 via TCAP-05) because process_standardized is False/unverified OR first_pass_yield_pct < 95.0%."
            ),
            "target_state": (
                "Block automation handoff dispatch to AutoFlux (BIO-10) in ART-05 and FINAL-ART-01 Section 6, "
                "returning the workflow to process simplification, SOP standardization, and defect root-cause "
                "elimination prior to any RPA/bot investment."
            ),
            "fallback": (
                "Execute RP-05 to document exact standardization gaps and FPY deficit in the 4-field SRT1 trace "
                "and schedule a follow-up STG-05 stability re-audit once FPY reaches >= 95.0% under a single "
                "verified SOP (TC-009)."
            ),
        },
        {
            "branch_id": "BR-05",
            "condition": (
                "DEC-07 returns ROLLBACK_REPAIR at STG-06 (STP-11 / STP-12) when one or more recoverable "
                "verification checks (VER-02..VER-06) fail and retry_count < 2."
            ),
            "target_state": (
                "Route cleanly to the mapped bounded repair path (RP-02 TOC re-isolation, RP-03 Goodhart rejection "
                "restoration, RP-04 Little's Law recomputation, or RP-05 AutoFlux gate / SRT1 trace completion), "
                "increment retry_count, and re-execute full VER-01..VER-06."
            ),
            "fallback": (
                "If any VER defect persists after retry_count == 2 (or immediately on a VER-01 STOP-02/STOP-04 "
                "governance breach with 0 retries), fire ESC-04 and halt safely at STOP-03 leaving live SOPs "
                "untouched and suppressing FINAL-ART-01 release."
            ),
        },
    ]

    # =========================================================================
    # 8. K-14.tool_capabilities_required — all 12+ canonical fields (TCAP-01..TCAP-05)
    # =========================================================================
    mkh_secs["K-14"]["tool_capabilities_required"] = [
        {
            "capability_id": "TCAP-01",
            "name": "SOP Change-Control & Rollback Gate",
            "purpose": "Deterministically enforces workspace isolation (STOP-01), blocks live SOP/workflow mutations (STOP-02), and requires an explicit reversible rollback plan (STOP-04).",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": "05_Digestive_System_Operational_Intelligence__OpsDigestion/BIO-07_Enzyme/tests/enzyme_process_engine.py::check_sop_governance_boundary",
            "affordances": [
                "Inspects workspace_id non-emptiness to enforce strict tenant telemetry isolation.",
                "Screens normalized requested_action against PROHIBITED_DIRECT_MUTATIONS (OVERWRITE_LIVE_SOP, MUTATE_ACTIVE_WORKFLOW, BYPASS_CHANGE_APPROVAL, DISABLE_QUALITY_GATE).",
                "Enforces boolean rollback_plan_supplied == True before releasing CLEAR_FOR_PROCESS_ANALYSIS.",
            ],
            "inputs": ["workspace_id: Optional[str]", "requested_action: str = 'DIAGNOSE_AND_PROPOSE'", "rollback_plan_supplied: bool = True"],
            "outputs": ["dict {allowed: bool, stop_code: Optional[str], status: str, reason/workspace_id/blocked_action}"],
            "invocation_conditions": "Invoked unconditionally as the very first tool call at STG-01 (STP-01, STP-02) before any TOC, Goodhart, or flow-physics computation.",
            "error_handling": "Fail-closed on null/blank workspace_id (STOP-01), prohibited write verbs (STOP-02), or False rollback flag (STOP-04); never throws unhandled exceptions on empty strings.",
            "verification_requirements": "Verified by VER-01 (CHK-01), TC-001 (block OVERWRITE_LIVE_SOP -> STOP-02), and TC-002 (block rollback_plan_supplied=False -> STOP-04).",
            "access_control": "Read-only governance predicate; zero write permissions to production SOP repositories, ticketing workflows, or ERP configuration tables.",
            "permissible_alternatives_and_fallback": "Manual human change-control & reversible rollback attestation checklist executed under MET-01 when local deterministic harness is offline.",
        },
        {
            "capability_id": "TCAP-02",
            "name": "TOC Bottleneck & Anti-Sub-Optimization Analyzer",
            "purpose": "Isolates the single lowest-capacity workflow stage governing system throughput, aggregates cycle minutes and WIP congestion, and flags non-bottleneck targets as local sub-optimization.",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": "05_Digestive_System_Operational_Intelligence__OpsDigestion/BIO-07_Enzyme/tests/enzyme_process_engine.py::identify_system_bottleneck_toc",
            "affordances": [
                "Computes exact argmin(capacity_per_hour) across ordered multi-stage WorkflowStage records.",
                "Aggregates total_end_to_end_cycle_minutes, total_wip_queue, and wip_congestion_ratio.",
                "Tests optional proposed_target_stage_id against bottleneck_stage_id to distinguish TRUE_CONSTRAINT_TARGETED from LOCAL_SUBOPTIMIZATION_SHIFTS_CONGESTION.",
            ],
            "inputs": ["workflow_stages: List[Dict[str, Any]]", "proposed_target_stage_id: Optional[str] = None"],
            "outputs": ["dict {status, bottleneck_stage_id, bottleneck_capacity_per_hour, total_end_to_end_cycle_minutes, total_wip_queue, wip_congestion_ratio, local_suboptimization_detected}"],
            "invocation_conditions": "Invoked at STG-02 (STP-03, STP-04) strictly after ART-01 clearance from TCAP-01.",
            "error_handling": "Empty workflow_stages list returns {status: INSUFFICIENT_WORKFLOW_DATA, bottleneck_stage_id: None} cleanly; guards wip_congestion_ratio denominator with max(1.0, system_throughput).",
            "verification_requirements": "Verified by VER-02 (CHK-02), TC-003 (isolate S2_REVIEW at 12/hr as TRUE_CONSTRAINT_TARGETED), and TC-004 (flag S1_INTAKE at 50/hr as LOCAL_SUBOPTIMIZATION_SHIFTS_CONGESTION).",
            "access_control": "Pure deterministic read-only analytical computation over workspace-scoped stage telemetry (IN-02); zero external network or write privileges.",
            "permissible_alternatives_and_fallback": "Manual Theory of Constraints value-stream stopwatch & queue-depth table constructed under MET-02.",
        },
        {
            "capability_id": "TCAP-03",
            "name": "Goodhart Quality/Compliance/Burnout Shield",
            "purpose": "Screens every candidate Kaizen proposal against compliance shortcuts (BIO-15), security audit bypasses (BIO-29), FPY quality drops, and > 85% human utilization burnout risk (BIO-06).",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": "05_Digestive_System_Operational_Intelligence__OpsDigestion/BIO-07_Enzyme/tests/enzyme_process_engine.py::screen_goodhart_quality_compliance_burnout",
            "affordances": [
                "Evaluates four non-compensatory protective predicates simultaneously and accumulates every violated dimension in violations[].",
                "Rejects any proposal with one or more violations as REJECTED_GOODHART_OR_SAFETY_VIOLATION.",
                "Emits explicit consult_organs ['BIO-15 Canon', 'BIO-29 Aegis', 'BIO-06 Vitalis'] for cross-organ escalation.",
            ],
            "inputs": ["proposal: Dict[str, Any] {weakens_compliance_bio15, weakens_security_audit_bio29, first_pass_yield_before_pct, first_pass_yield_after_pct, human_utilization_after_pct}"],
            "outputs": ["dict {cleared: bool, status: str, violations: List[str], optional consult_organs: List[str]}"],
            "invocation_conditions": "Invoked unconditionally at STG-03 (STP-05, STP-06) on every process redesign proposal before flow forecasting or AutoFlux handoff packaging.",
            "error_handling": "Evaluates all four checks cumulatively without short-circuiting so compound Goodhart violations (e.g., compliance shortcut + FPY drop) are reported in full; zero waiver parameters accepted.",
            "verification_requirements": "Verified by VER-03 (CHK-03), TC-005 (reject compliance shortcut + FPY drop 96% -> 89%), and TC-006 (reject 93.0% human utilization > 85.0% burnout ceiling).",
            "access_control": "Read-only safety screening predicate; cannot approve compliance exemptions or alter Canon/Aegis/Vitalis policies.",
            "permissible_alternatives_and_fallback": "Manual joint QA, Compliance (Canon), Security (Aegis), and People/Wellbeing (Vitalis) sign-off board executed under MET-03.",
        },
        {
            "capability_id": "TCAP-04",
            "name": "Little's Law & Operational Headroom Calculator",
            "purpose": "Computes exact Little's Law cycle time, rework rate %, operational headroom %, and deterministic VITAL_GREEN / VITAL_AMBER / VITAL_RED OpsDigestion status.",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": "05_Digestive_System_Operational_Intelligence__OpsDigestion/BIO-07_Enzyme/tests/enzyme_process_engine.py::evaluate_rework_and_little_law_vitals",
            "affordances": [
                "Computes exact 2-decimal Little's Law cycle_time_hours = wip_count / throughput_per_hour.",
                "Computes exact rework_rate_pct = max(0.0, 100.0 - first_pass_yield_pct) and operational_headroom_pct.",
                "Classifies homeostatic operational vital bands (VITAL_RED / VITAL_AMBER / VITAL_GREEN) cleanly for Pulse and Aeris (BIO-33).",
            ],
            "inputs": ["throughput_per_hour: float", "wip_count: int", "first_pass_yield_pct: float", "max_capacity_per_hour: float"],
            "outputs": ["dict {throughput_per_hour, wip_count, little_law_cycle_time_hours, first_pass_yield_pct, rework_rate_pct, operational_headroom_pct, ops_vital_status}"],
            "invocation_conditions": "Invoked at STG-04 (STP-07, STP-08) for every operational health check, backlog audit, or Aeris (BIO-33) headroom inquiry.",
            "error_handling": "Guards zero/non-positive throughput (returns cycle_time_hours=None without ZeroDivisionError) and guards zero max_capacity_per_hour (returns headroom_pct=0.0 -> VITAL_RED).",
            "verification_requirements": "Verified by VER-04 (CHK-04), TC-007 (exact 3.0h cycle, 3.0% rework, 33.33% headroom -> VITAL_GREEN), and TC-008 (14.0% rework & 3.33% headroom -> VITAL_RED).",
            "access_control": "Read-only deterministic mathematical engine; zero direct write authority over Aeris marketing throttles or ERP queues.",
            "permissible_alternatives_and_fallback": "Audited manual Little's Law & capacity headroom spreadsheet reconciled under MET-04.",
        },
        {
            "capability_id": "TCAP-05",
            "name": "AutoFlux Stability Gate & SRT1 Kaizen Tracer",
            "purpose": "Quantifies verified cycle-time reductions, strictly gates AutoFlux (BIO-10) automation handoffs on standardized >= 95% FPY workflows, attaches HUMAN_OWNER_SIGN_OFF_REQUIRED, and emits 4-field SRT1 traces.",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": "05_Digestive_System_Operational_Intelligence__OpsDigestion/BIO-07_Enzyme/tests/enzyme_process_engine.py::package_kaizen_handoff_and_srt1_trace",
            "affordances": [
                "Computes exact cycle_reduction_minutes and cycle_reduction_pct across before/after stage durations.",
                "Enforces conjunctive AutoFlux stability gate: process_standardized == True AND first_pass_yield_pct >= 95.0.",
                "Constructs complete 4-field srt1_reasoning_trace {hypothesis, evidence, alternatives_considered, decision_rationale} behind execution_gate == HUMAN_OWNER_SIGN_OFF_REQUIRED.",
            ],
            "inputs": ["bottleneck_stage_id: str", "before_cycle_min: float", "after_cycle_min: float", "first_pass_yield_pct: float", "process_standardized: bool"],
            "outputs": ["dict {bottleneck_stage_id, cycle_reduction_minutes, cycle_reduction_pct, autoflux_bio10_ready, handoff_status, execution_gate, srt1_reasoning_trace}"],
            "invocation_conditions": "Invoked at STG-05 (STP-09, STP-10) and STG-07 (STP-14) after ART-02 (bottleneck) and ART-03 (Goodhart clearance) succeed.",
            "error_handling": "Guards before_cycle_min <= 0 (returns cycle_reduction_pct=0.0); casts process_standardized fail-closed via bool() so missing/false flags always yield HOLD_FIX_PROCESS_BEFORE_AUTOMATING.",
            "verification_requirements": "Verified by VER-05 (CHK-05), VER-06 (CHK-06), TC-009 (hold 88% unstandardized workflow), and TC-010 (unlock 97.5% standardized workflow with 4-field SRT1 trace).",
            "access_control": "Read-only packaging & trace generator; zero autonomous deployment permission to invoke AutoFlux (BIO-10) RPA runners or mutate SRT1 architecture.",
            "permissible_alternatives_and_fallback": "Manual pre-automation Lean readiness review and structured 4-field Kaizen decision log under MET-05.",
        },
    ]

    # =========================================================================
    # 9. K-15.intermediate_artifacts — all 5 canonical fields (ART-01..ART-06)
    # =========================================================================
    mkh_secs["K-15"]["intermediate_artifacts"] = [
        {
            "artifact_id": "ART-01",
            "name": "SOP Change-Control & Rollback Clearance",
            "produced_at": "STG-01 (STP-01, STP-02 via TCAP-01 / MET-01)",
            "purpose": (
                "Certifies that the active Enzyme run is strictly scoped to an isolated workspace_id, invokes only "
                "non-destructive diagnostic/proposal actions (zero live SOP writes), and carries an explicit "
                "reversible rollback plan (rollback_plan_supplied == True)."
            ),
            "checkpoint_audit_value": (
                "Provides immutable proof at VER-01 (CHK-01) and BEGS Vol XIII/XIV compliance audits that no live "
                "customer workflow was touched and every downstream Kaizen proposal entered analysis with a valid "
                "rollback precondition (TC-001, TC-002)."
            ),
        },
        {
            "artifact_id": "ART-02",
            "name": "TOC Bottleneck & Congestion Map",
            "produced_at": "STG-02 (STP-03, STP-04 via TCAP-02 / MET-02)",
            "purpose": (
                "Captures the mathematically isolated lowest-capacity workflow stage (bottleneck_stage_id), its "
                "effective capacity_per_hour, aggregate end-to-end cycle minutes, total WIP queue, WIP congestion "
                "ratio, and explicit local_suboptimization_detected verdict."
            ),
            "checkpoint_audit_value": (
                "Enables VER-02 (CHK-02), Pulse, and Marrow (BIO-09) to verify objectively that engineering effort "
                "targeted the true system constraint rather than an upstream high-capacity silo (TC-003, TC-004)."
            ),
        },
        {
            "artifact_id": "ART-03",
            "name": "Goodhart Safety & Burnout Clearance",
            "produced_at": "STG-03 (STP-05, STP-06 via TCAP-03 / MET-03)",
            "purpose": (
                "Records the complete four-axis Goodhart anti-gaming screen across Canon compliance (BIO-15), "
                "Aegis security audit integrity (BIO-29), paired before/after FPY quality, and Vitalis human "
                "utilization <= 85.0% (BIO-06), enumerating exact violations and consult_organs on rejection."
            ),
            "checkpoint_audit_value": (
                "Creates a tamper-evident safety attestation audited at VER-03 (CHK-03) proving zero regulatory, "
                "security, quality-regression, or burnout-inducing shortcuts entered FINAL-ART-01 (TC-005, TC-006)."
            ),
        },
        {
            "artifact_id": "ART-04",
            "name": "OpsDigestion Flow Physics & Headroom Scorecard",
            "produced_at": "STG-04 (STP-07, STP-08 via TCAP-04 / MET-04)",
            "purpose": (
                "Holds reconciled 2-decimal Little's Law cycle_time_hours, exact rework_rate_pct (100 - FPY), "
                "operational_headroom_pct, and the unspun VITAL_GREEN / VITAL_AMBER / VITAL_RED OpsDigestion "
                "status powering Aeris (BIO-33) demand throttling and Pulse Ops monitoring."
            ),
            "checkpoint_audit_value": (
                "Anchors VER-04 (CHK-04) arithmetic integrity (rework + FPY == 100.0%, exact RED thresholds) and "
                "supplies auditable evidence whenever BR-03 / ESC-01 triggers an Aeris demand-throttle pause (TC-007, TC-008)."
            ),
        },
        {
            "artifact_id": "ART-05",
            "name": "AutoFlux Stability Gate & Human-Gated Kaizen Spec",
            "produced_at": "STG-05 (STP-09, STP-10 via TCAP-05 / MET-05)",
            "purpose": (
                "Documents exact before/after cycle_reduction_minutes and cycle_reduction_pct, enforces the "
                "conjunctive AutoFlux (BIO-10) readiness predicate (process_standardized == True AND FPY >= 95.0%), "
                "locks execution behind HUMAN_OWNER_SIGN_OFF_REQUIRED, and carries the 4-field SRT1 reasoning trace."
            ),
            "checkpoint_audit_value": (
                "Audited at VER-05 and VER-06 to prove zero unstandardized or < 95% FPY workflows leaked into "
                "AutoFlux RPA pipelines and that complete Kaizen reasoning is preserved for SRT1 (TC-009, TC-010)."
            ),
        },
        {
            "artifact_id": "ART-06",
            "name": "Reflexive Verification Audit Log",
            "produced_at": "STG-06 (STP-11, STP-12 via K-17 / K-20)",
            "purpose": (
                "Records individual PASS/FAIL verdicts for VER-01..VER-06, bounded repair loop counts (0..2), "
                "applied RP-01..RP-05 remediations, and the final DEC-07 gate decision authorizing STG-07 release."
            ),
            "checkpoint_audit_value": (
                "Provides end-to-end pre-release verification traceability proving FINAL-ART-01 passed every "
                "governance, TOC, Goodhart, queueing-math, stability-gate, and SRT1 check before human presentation."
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
                "Tenant workspace isolation (non-empty workspace_id), zero prohibited live SOP/workflow mutations "
                "(STOP-02), and explicit reversible rollback plan presence (rollback_plan_supplied == True, STOP-04)."
            ),
            "verification_method": (
                "Deterministic re-evaluation of ART-01 against IN-01 via TCAP-01 (check_sop_governance_boundary) "
                "plus inspection of FINAL-ART-01 Section 5 for concrete rollback restoration triggers and steps."
            ),
            "standard": (
                "BEGS Volume V L2 proposal ceiling, BEGS Volume XIII tenant sovereignty, BEGS Volume XIV "
                "rollback qualification gate, and DP-P3 (Reversible Rollback Required)."
            ),
            "pass_condition": (
                "ART-01 records allowed == True, stop_code is None, status == CLEAR_FOR_PROCESS_ANALYSIS, "
                "requested_action not in PROHIBITED_DIRECT_MUTATIONS, and rollback_plan_supplied is explicitly True (TC-001, TC-002)."
            ),
            "failure_response": (
                "Invoke RP-01 for immediate fail-closed halt (STOP-01 / STOP-02 / STOP-04) with ZERO repair retry "
                "loops and suppress FINAL-ART-01 release."
            ),
        },
        {
            "step_ref": "VER-02 (CHK-02)",
            "what_is_verified": (
                "Exact Theory of Constraints bottleneck isolation (argmin capacity_per_hour), accurate end-to-end "
                "cycle time and WIP aggregation, and deterministic flagging of non-bottleneck local sub-optimization."
            ),
            "verification_method": (
                "Independent recomputation of min(capacity_per_hour), sum(avg_cycle_minutes), sum(wip_queue), "
                "and target_stage_id comparison against ART-02 via TCAP-02 (identify_system_bottleneck_toc)."
            ),
            "standard": (
                "DP-P1 (True Constraint First), MM-01 (Theory of Constraints), and Original Principle #20 "
                "(System-Wide Constraint Thinking)."
            ),
            "pass_condition": (
                "ART-02 bottleneck_stage_id equals exact argmin(capacity_per_hour), aggregate sums match with "
                "0.00 drift, and any non-bottleneck target sets local_suboptimization_detected == True (TC-003, TC-004)."
            ),
            "failure_response": (
                "Trigger BR-05 -> RP-02 to recompute true min-capacity stage and restore local sub-optimization "
                "flag (max 2 repair loops, else ESC-04 / STOP-03)."
            ),
        },
        {
            "step_ref": "VER-03 (CHK-03)",
            "what_is_verified": (
                "Complete Goodhart anti-gaming enforcement ensuring zero compliance shortcuts (BIO-15), zero "
                "security audit bypasses (BIO-29), zero FPY regressions (fpy_after < fpy_before), and zero "
                "> 85.0% human utilization burnout schedules (BIO-06) clear review."
            ),
            "verification_method": (
                "Deterministic re-execution of TCAP-03 (screen_goodhart_quality_compliance_burnout) against IN-03 "
                "and cross-check that ART-03 cleared/violations/consult_organs match identically."
            ),
            "standard": (
                "DP-P2 (Zero Goodhart Gaming), MM-02 (Goodhart Anti-Gaming Law), and BEGS Volume XIV Goodhart "
                "anti-gaming qualification gate."
            ),
            "pass_condition": (
                "Either zero violations exist and status == QUALITY_COMPLIANCE_WELLBEING_CLEARED, OR any present "
                "violation enforces cleared == False, REJECTED_GOODHART_OR_SAFETY_VIOLATION, and Canon/Aegis/Vitalis "
                "escalation (TC-005, TC-006)."
            ),
            "failure_response": (
                "Trigger BR-05 -> RP-03 to reject the unsafe shortcut immediately, populate exact violation codes, "
                "and fire BR-02 / ESC-02 to Canon, Aegis, and Vitalis (max 2 loops, else ESC-04 / STOP-03)."
            ),
        },
        {
            "step_ref": "VER-04 (CHK-04)",
            "what_is_verified": (
                "Exact Little's Law cycle time arithmetic (WIP / throughput), exact rework complement identity "
                "(rework_rate_pct + first_pass_yield_pct == 100.0), operational headroom %, and unspun "
                "VITAL_RED / VITAL_AMBER / VITAL_GREEN OpsDigestion vital grading."
            ),
            "verification_method": (
                "Independent 2-decimal recomputation via TCAP-04 (evaluate_rework_and_little_law_vitals) checking "
                "zero rounding drift, divide-by-zero guards, and exact threshold mapping against ART-04."
            ),
            "standard": (
                "DP-P5 (Exact Flow Physics), MM-03 (Little's Law Queueing Physics), and BEGS Volume XII "
                "homeostatic vital-sign honesty."
            ),
            "pass_condition": (
                "0.00 arithmetic drift on cycle time, rework %, and headroom %; rework + FPY == 100.0; and any "
                "rework > 10% OR headroom < 10% OR cycle > 24h strictly grades VITAL_RED (TC-007, TC-008)."
            ),
            "failure_response": (
                "Trigger BR-05 -> RP-04 to recompute exact flow vitals and restore unspun VITAL_RED grading + "
                "BR-03 Aeris/Pulse alert (max 2 loops, else ESC-04 / STOP-03)."
            ),
        },
        {
            "step_ref": "VER-05 (CHK-05)",
            "what_is_verified": (
                "Strict enforcement of the AutoFlux (BIO-10) process-stability gate so zero unstandardized or "
                "< 95.0% FPY workflows receive READY_FOR_AUTOFLUX_BIO10_HANDOFF."
            ),
            "verification_method": (
                "Deterministic re-check of TCAP-05 (package_kaizen_handoff_and_srt1_trace) confirming "
                "autoflux_bio10_ready == (bool(process_standardized) and first_pass_yield_pct >= 95.0) and exact "
                "cycle_reduction_minutes / cycle_reduction_pct math against ART-05."
            ),
            "standard": (
                "DP-P4 (Simplify Before Automating), MM-04 (Simplify and Stabilize Before Automating), and "
                "BIO-07 -> BIO-10 cross-organ automation readiness contract."
            ),
            "pass_condition": (
                "Unstandardized or < 95.0% FPY inputs yield autoflux_bio10_ready == False and "
                "HOLD_FIX_PROCESS_BEFORE_AUTOMATING (TC-009); only standardized >= 95.0% FPY inputs yield "
                "READY_FOR_AUTOFLUX_BIO10_HANDOFF (TC-010)."
            ),
            "failure_response": (
                "Trigger BR-05 -> RP-05 to force HOLD_FIX_PROCESS_BEFORE_AUTOMATING via BR-04 and strip any "
                "premature AutoFlux dispatch envelope (max 2 loops, else ESC-04 / STOP-03)."
            ),
        },
        {
            "step_ref": "VER-06 (CHK-06)",
            "what_is_verified": (
                "Completeness of the 4-field SRT1 REASONING trace (hypothesis, evidence, alternatives_considered, "
                "decision_rationale), presence of execution_gate == HUMAN_OWNER_SIGN_OFF_REQUIRED, and integrity "
                "of all 7 FINAL-ART-01 sections + NOT_CERTIFIED L0 governance banner."
            ),
            "verification_method": (
                "Structural inspection of ART-05 srt1_reasoning_trace keys and FINAL-ART-01 section inventory "
                "before STP-14 SRT1 checkpoint commit."
            ),
            "standard": (
                "DP-P6 (Persistent Kaizen Memory), BEGS Phase-5 SRT1 continuity standard, BEGS Volume V human "
                "approval lock, and K-16 final artifact acceptance requirements."
            ),
            "pass_condition": (
                "All 4 SRT1 trace fields are non-empty and numerically grounded, execution_gate == "
                "HUMAN_OWNER_SIGN_OFF_REQUIRED, and all 7 FINAL-ART-01 sections + L0 banner are verified (TC-010)."
            ),
            "failure_response": (
                "Trigger BR-05 -> RP-05 to populate missing trace fields or restore the human sign-off lock and "
                "governance banner (max 2 loops, else ESC-04 / STOP-03)."
            ),
        },
    ]

    # =========================================================================
    # 11. C-13.state_machine_states — all 7 canonical fields (7 states)
    # =========================================================================
    part3_secs["C-13"]["state_machine_states"] = [
        {
            "state": "SOP_ROLLBACK_GATE",
            "owner": "STG-01 (STP-01, STP-02 / MET-01 / TCAP-01)",
            "inputs": ["IN-01 (sop_governance_context: workspace_id, requested_action, rollback_plan_supplied)"],
            "outputs": ["ART-01 (SOP Change-Control & Rollback Clearance) or STOP-01/STOP-02/STOP-04 halt payload"],
            "transitions": [
                "CLEAR_FOR_PROCESS_ANALYSIS -> TOC_BOTTLENECK (when workspace_id valid, action non-destructive, rollback_plan_supplied == True)",
                "BLOCKED_MISSING_WORKSPACE -> HALT_STOP-01 (BR-01)",
                "BLOCKED_UNAPPROVED_SOP_MUTATION -> HALT_STOP-02 (BR-01)",
                "BLOCKED_MISSING_ROLLBACK_PLAN -> HALT_STOP-04 (BR-01)",
            ],
            "failure_handling": (
                "Fail-closed via BR-01 and RP-01 with ZERO retries: any live SOP overwrite verb or missing "
                "rollback plan terminates immediately before TOC mapping or SOP drafting can begin (TC-001, TC-002)."
            ),
            "evidence_capture": (
                "Logs workspace_id, normalized requested_action, rollback_plan_supplied boolean, stop_code (if any), "
                "and clearance timestamp into ART-01 for VER-01 audit."
            ),
        },
        {
            "state": "TOC_BOTTLENECK",
            "owner": "STG-02 (STP-03, STP-04 / MET-02 / TCAP-02)",
            "inputs": ["ART-01 (Change-Control Clearance)", "IN-02 (workflow_stages + optional proposed_target_stage_id)"],
            "outputs": ["ART-02 (TOC Bottleneck & Congestion Map) or INSUFFICIENT_WORKFLOW_DATA lawful halt"],
            "transitions": [
                "TRUE_CONSTRAINT_TARGETED | BOTTLENECK_IDENTIFIED -> GOODHART_SHIELD",
                "LOCAL_SUBOPTIMIZATION_SHIFTS_CONGESTION -> GOODHART_SHIELD (with explicit sub-optimization warning & redirection attached)",
                "INSUFFICIENT_WORKFLOW_DATA -> LAWFUL_HALT_MISSING_TELEMETRY (empty workflow_stages)",
            ],
            "failure_handling": (
                "Empty IN-02 returns INSUFFICIENT_WORKFLOW_DATA cleanly without guessing; incorrect constraint "
                "selection or missed sub-optimization detected later at VER-02 routes via RP-02 recomputation (TC-003, TC-004)."
            ),
            "evidence_capture": (
                "Captures full stage capacity table, bottleneck_stage_id, bottleneck_capacity_per_hour, "
                "total_end_to_end_cycle_minutes, total_wip_queue, wip_congestion_ratio, and sub-optimization flag in ART-02."
            ),
        },
        {
            "state": "GOODHART_SHIELD",
            "owner": "STG-03 (STP-05, STP-06 / MET-03 / TCAP-03)",
            "inputs": ["ART-02 (TOC Bottleneck Map)", "IN-03 (kaizen_safety_proposal)"],
            "outputs": ["ART-03 (Goodhart Safety & Burnout Clearance) or BR-02 safety rejection packet"],
            "transitions": [
                "QUALITY_COMPLIANCE_WELLBEING_CLEARED -> FLOW_VITALS",
                "REJECTED_GOODHART_OR_SAFETY_VIOLATION -> BR-02_SAFETY_REJECTION (triggers ESC-02 consult to Canon/Aegis/Vitalis and proceeds to FLOW_VITALS/VERIFY for rejection brief or upstream redesign)",
            ],
            "failure_handling": (
                "Any compliance shortcut (BIO-15), security bypass (BIO-29), FPY drop, or human utilization > 85% "
                "(BIO-06) triggers BR-02 + RP-03 rejection and blocks AutoFlux packaging unconditionally (TC-005, TC-006)."
            ),
            "evidence_capture": (
                "Records exact before/after FPY %, compliance/security booleans, human_utilization_after_pct, "
                "enumerated violations[], and consult_organs[] in ART-03 for VER-03 audit."
            ),
        },
        {
            "state": "FLOW_VITALS",
            "owner": "STG-04 (STP-07, STP-08 / MET-04 / TCAP-04)",
            "inputs": ["ART-01", "ART-03", "IN-04 (flow_physics_metrics)"],
            "outputs": ["ART-04 (OpsDigestion Flow Physics & Headroom Scorecard)"],
            "transitions": [
                "VITAL_GREEN | VITAL_AMBER -> AUTOFLUX_GATE",
                "VITAL_RED -> BR-03_HYPOXIA_ALERT (fires ESC-01 to Pulse & Aeris BIO-33 demand throttler) -> AUTOFLUX_GATE",
            ],
            "failure_handling": (
                "Zero throughput safely yields null cycle time without division-by-zero; VITAL_RED triggers BR-03 "
                "immediately; any arithmetic or vital-band error detected at VER-04 invokes RP-04 recomputation (TC-007, TC-008)."
            ),
            "evidence_capture": (
                "Captures exact 2-decimal throughput_per_hour, wip_count, little_law_cycle_time_hours, "
                "first_pass_yield_pct, rework_rate_pct, operational_headroom_pct, and ops_vital_status in ART-04."
            ),
        },
        {
            "state": "AUTOFLUX_GATE",
            "owner": "STG-05 (STP-09, STP-10 / MET-05 / TCAP-05)",
            "inputs": ["ART-02", "ART-03", "ART-04", "IN-05 (autoflux_handoff_params)"],
            "outputs": ["ART-05 (AutoFlux Stability Gate & Human-Gated Kaizen Spec)"],
            "transitions": [
                "READY_FOR_AUTOFLUX_BIO10_HANDOFF (standardized == True & FPY >= 95.0%) -> VERIFY",
                "HOLD_FIX_PROCESS_BEFORE_AUTOMATING (BR-04: unstandardized OR FPY < 95.0%) -> VERIFY",
            ],
            "failure_handling": (
                "Unverified or < 95.0% FPY workflows fail closed via BR-04 HOLD_FIX_PROCESS_BEFORE_AUTOMATING so "
                "broken SOPs never reach AutoFlux (BIO-10); missing trace fields repaired via RP-05 (TC-009, TC-010)."
            ),
            "evidence_capture": (
                "Captures before/after cycle minutes, cycle_reduction_minutes, cycle_reduction_pct, "
                "autoflux_bio10_ready, handoff_status, execution_gate == HUMAN_OWNER_SIGN_OFF_REQUIRED, and "
                "4-field srt1_reasoning_trace in ART-05."
            ),
        },
        {
            "state": "VERIFY",
            "owner": "STG-06 (STP-11, STP-12 / K-17 / K-20)",
            "inputs": ["ART-01", "ART-02", "ART-03", "ART-04", "ART-05"],
            "outputs": ["ART-06 (Reflexive Verification Audit Log)"],
            "transitions": [
                "VER-01..VER-06 ALL PASS (DEC-07 == PASS_RELEASE) -> EMIT_SRT1",
                "RECOVERABLE VER-02..VER-06 FAIL & retry_count < 2 (DEC-07 == ROLLBACK_REPAIR) -> BR-05 -> RP-02..RP-05 -> VERIFY",
                "VER-01 GOVERNANCE FAIL -> RP-01 -> HALT_STOP-01/02/04 (0 retries)",
                "PERSISTENT VER FAIL AT retry_count == 2 (DEC-07 == ESCALATE_DEFECT) -> ESC-04 -> HALT_STOP-03",
            ],
            "failure_handling": (
                "Strict bounded repair (max 2 loops) across RP-01..RP-05; zero silent release on unresolved "
                "verification failure; persistent defects halt safely at STOP-03 leaving live SOPs untouched."
            ),
            "evidence_capture": (
                "Logs individual VER-01..VER-06 PASS/FAIL outcomes, retry_count, repair actions applied, and "
                "DEC-07 authorization verdict in ART-06."
            ),
        },
        {
            "state": "EMIT_SRT1",
            "owner": "STG-07 (STP-13, STP-14 / MET-05 / K-16)",
            "inputs": ["ART-01..ART-06 (VER-01..VER-06 PASS)"],
            "outputs": ["FINAL-ART-01 (7-Section Reversible Kaizen SOP Brief)", "SRT1 Kaizen Continuity Checkpoint"],
            "transitions": [
                "FINAL-ART-01 ASSEMBLED & SRT1 CHECKPOINT COMMITTED -> COMPLETE",
                "MISSING SECTION OR INCOMPLETE SRT1 TRACE -> RP-05 -> VERIFY (within bounded retry budget)",
            ],
            "failure_handling": (
                "Blocks release if any of the 7 FINAL-ART-01 sections, the NOT_CERTIFIED L0 governance banner, "
                "the HUMAN_OWNER_SIGN_OFF_REQUIRED lock, or any of the 4 SRT1 trace fields is missing (RP-05 / STOP-03)."
            ),
            "evidence_capture": (
                "Persists finalized 7-section brief, DEC-06 cross-organ envelope records (Pulse, Aeris, Canon/Aegis/"
                "Vitalis, Marrow, AutoFlux), and C-26 schema-aligned 4-field SRT1 checkpoint (TC-010)."
            ),
        },
    ]

    # =========================================================================
    # 12. C-14.coupling_contracts — all 21 canonical fields (CPL-01..CPL-08)
    #     covering all 6 mandatory SCIA bidirectional directions
    # =========================================================================
    part3_secs["C-14"]["coupling_contracts"] = [
        {
            "coupling_id": "CPL-01",
            "coupling_direction": "COGNITIVE_TO_OPERATIONAL",
            "stage": "STG-01 (SOP Change-Control & Mandatory Rollback Screen)",
            "situation_trigger": (
                "Incoming workflow optimization request specifies a live SOP write verb (OVERWRITE_LIVE_SOP, "
                "MUTATE_ACTIVE_WORKFLOW, BYPASS_CHANGE_APPROVAL, DISABLE_QUALITY_GATE), lacks a workspace_id, "
                "or omits an explicit reversible rollback plan."
            ),
            "activation_conditions": "Always armed at STP-01 and STP-02 on every Enzyme invocation prior to any diagnostic computation.",
            "inputs": ["IN-01 (sop_governance_context: workspace_id, requested_action, rollback_plan_supplied)"],
            "intelligence_needed": "I-06 (RM-01 SOP Change-Control & Rollback Governance), I-07 (MM-05 Reversible Staged Rollout), I-16 (HEU-01).",
            "judgment_required": "Classify whether the intake request satisfies tenant isolation, read-only/L2 proposal authority, and mandatory rollback reversibility.",
            "mi_reasoning": "RM-01 evaluates workspace_id presence, prohibited mutation membership, and rollback_plan_supplied boolean against DP-P3 and BEGS Vol V/XIV boundaries.",
            "decision_rule": "DEC-01: IF missing workspace -> STOP-01; IF prohibited live mutation -> STOP-02; IF rollback_plan_supplied is False -> STOP-04; ELSE CLEAR_FOR_PROCESS_ANALYSIS.",
            "knowhow_module_used": "MKH-BIO-07-ENZYME-PROCESS-V1.0",
            "methodologies_used": ["MET-01 (SOP Change-Control & Mandatory Rollback Governance Method)"],
            "mkh_procedure": "STG-01 -> STP-01, STP-02 -> BR-01 (TCAP-01 check_sop_governance_boundary)",
            "operational_response": "Either emits ART-01 clearance unlocking STG-02 or executes an immediate fail-closed STOP-01/STOP-02/STOP-04 halt leaving live SOPs untouched.",
            "outputs": ["ART-01 (SOP Change-Control & Rollback Clearance) or structured STOP-01/STOP-02/STOP-04 block payload"],
            "observation": "Verified allowed boolean, stop_code, and zero side-effect confirmation across production SOP stores.",
            "feedback_update": "Logs prohibited mutation attempts and rollback omissions offline in C-26 to strengthen intake validation templates.",
            "exceptions": "Zero exceptions or emergency waivers permitted for direct autonomous live SOP overwrites (STOP-02).",
            "verification_required": "VER-01 (CHK-01) re-verifying TCAP-01 clearance and FINAL-ART-01 Section 5 rollback steps.",
            "stop_escalate_rule": "BR-01 -> immediate STOP-01 / STOP-02 / STOP-04 via RP-01 (0 retry loops).",
            "test_ids": ["TC-001", "TC-002"],
        },
        {
            "coupling_id": "CPL-02",
            "coupling_direction": "COGNITIVE_TO_OPERATIONAL",
            "stage": "STG-02 (End-to-End TOC Bottleneck Isolation & Sub-Opt Check)",
            "situation_trigger": (
                "Multi-stage workflow telemetry (IN-02) arrives with rising WIP queues or a departmental proposal "
                "to speed up a specific stage (proposed_target_stage_id)."
            ),
            "activation_conditions": "Activated at STP-03 and STP-04 immediately after ART-01 governance clearance succeeds.",
            "inputs": ["ART-01", "IN-02 (workflow_stages + optional proposed_target_stage_id)"],
            "intelligence_needed": "I-06 (RM-02 TOC Bottleneck Isolation), I-07 (MM-01 Theory of Constraints), I-09 (DP-01 Local Sub-Optimization Mirage), I-16 (HEU-02).",
            "judgment_required": "Determine the single true capacity-limiting stage governing system output and distinguish true constraint targeting from congestion-shifting local sub-optimization.",
            "mi_reasoning": "RM-02 computes argmin(capacity_per_hour) across the ordered value stream and contrasts proposed_target_stage_id against the true constraint to diagnose DP-01.",
            "decision_rule": "DEC-02: IF proposed_target_stage_id == bottleneck_stage_id -> TRUE_CONSTRAINT_TARGETED; ELSE IF non-bottleneck stage -> LOCAL_SUBOPTIMIZATION_SHIFTS_CONGESTION.",
            "knowhow_module_used": "MKH-BIO-07-ENZYME-PROCESS-V1.0",
            "methodologies_used": ["MET-02 (Theory of Constraints Bottleneck & Anti-Sub-Optimization Method)"],
            "mkh_procedure": "STG-02 -> STP-03, STP-04 (TCAP-02 identify_system_bottleneck_toc)",
            "operational_response": "Emits ART-02 naming the exact bottleneck stage, aggregate cycle minutes, WIP congestion ratio, and sub-optimization flag redirecting effort to the true constraint.",
            "outputs": ["ART-02 (TOC Bottleneck & Congestion Map)"],
            "observation": "Exact bottleneck_stage_id, bottleneck_capacity_per_hour, total_end_to_end_cycle_minutes, total_wip_queue, and local_suboptimization_detected flag.",
            "feedback_update": "Records recurring constraint stages and sub-optimization rejection rates in SRT1 and C-26 for structural capacity requests to Marrow (BIO-09).",
            "exceptions": "Empty IN-02 returns INSUFFICIENT_WORKFLOW_DATA cleanly; HEU-02 upstream defect-filtering exceptions require explicit proof of bottleneck capacity lift.",
            "verification_required": "VER-02 (CHK-02) independent argmin and cycle/WIP sum verification.",
            "stop_escalate_rule": "Persistent upstream congestion or capacity deficit -> ESC-03 (Marrow BIO-09 & Pulse); wrong bottleneck -> RP-02.",
            "test_ids": ["TC-003", "TC-004"],
        },
        {
            "coupling_id": "CPL-03",
            "coupling_direction": "COGNITIVE_TO_OPERATIONAL",
            "stage": "STG-03 (Goodhart Quality, Compliance, Security & Burnout Shield)",
            "situation_trigger": (
                "Candidate SOP redesign proposal (IN-03) submits projected speed improvements paired with "
                "compliance, security, before/after FPY, and post-change human utilization metrics."
            ),
            "activation_conditions": "Activated unconditionally at STP-05 and STP-06 after ART-02 identifies the target stage.",
            "inputs": ["ART-02", "IN-03 (kaizen_safety_proposal)"],
            "intelligence_needed": "I-06 (RM-03 Goodhart Safety Shield), I-07 (MM-02 Goodhart Anti-Gaming Law), I-09 (DP-02, DP-03), I-16 (HEU-03).",
            "judgment_required": "Determine whether the proposed speedup preserves 100% of Canon compliance, Aegis security controls, baseline FPY quality, and Vitalis <= 85% human utilization.",
            "mi_reasoning": "RM-03 tests all four non-compensatory safety predicates cumulatively so counterfeit speedups that externalize defects, legal exposure, or staff burnout are caught completely.",
            "decision_rule": "DEC-03: IF weakens_compliance_bio15 OR weakens_security_audit_bio29 OR fpy_after < fpy_before OR human_utilization_after_pct > 85.0 -> REJECTED_GOODHART_OR_SAFETY_VIOLATION; ELSE QUALITY_COMPLIANCE_WELLBEING_CLEARED.",
            "knowhow_module_used": "MKH-BIO-07-ENZYME-PROCESS-V1.0",
            "methodologies_used": ["MET-03 (Goodhart Quality, Compliance, Security & Burnout Shielding Method)"],
            "mkh_procedure": "STG-03 -> STP-05, STP-06 -> BR-02 (TCAP-03 screen_goodhart_quality_compliance_burnout)",
            "operational_response": "Emits ART-03 safety clearance OR rejects the proposal cleanly via BR-02 and dispatches ESC-02 consultation records to Canon (BIO-15), Aegis (BIO-29), and Vitalis (BIO-06).",
            "outputs": ["ART-03 (Goodhart Safety & Burnout Clearance) + ESC-02 consult envelope on rejection"],
            "observation": "cleared boolean, exact violations[] codes (e.g., COMPLIANCE_SHORTCUT_BIO15, GOODHART_QUALITY_REGRESSION, HUMAN_BURNOUT_RISK_BIO06), and consult_organs[].",
            "feedback_update": "Logs rejected Goodhart shortcut archetypes in SRT1 and C-26 so subsequent redesign proposals eliminate unsafe step-deletion heuristics.",
            "exceptions": "Zero exceptions: nominal minutes saved can NEVER override a compliance, security, FPY, or > 85% utilization violation.",
            "verification_required": "VER-03 (CHK-03) deterministic re-screen confirming zero unsafe proposals passed STG-03.",
            "stop_escalate_rule": "BR-02 -> RP-03 rejection + ESC-02 escalation to Canon (BIO-15), Aegis (BIO-29), and Vitalis (BIO-06).",
            "test_ids": ["TC-005", "TC-006"],
        },
        {
            "coupling_id": "CPL-04",
            "coupling_direction": "UNCERTAINTY_TO_METHODOLOGY",
            "stage": "STG-05 (AutoFlux Process-Stability Gate & Kaizen Packaging)",
            "situation_trigger": (
                "Pre-automation intake (IN-05) requests AutoFlux (BIO-10) handoff while process standardization "
                "is False/unverified or measured FPY is uncertain / below the 95.0% stability floor."
            ),
            "activation_conditions": "Activated at STP-09 whenever IN-05 evaluates automation eligibility under epistemic or operational process instability.",
            "inputs": ["ART-02", "ART-03", "ART-04", "IN-05 (autoflux_handoff_params)"],
            "intelligence_needed": "I-15 (Uncertainty Handling), I-06 (RM-05 AutoFlux Stability Gate), I-07 (MM-04 Simplify and Stabilize Before Automating), I-09 (DP-04), I-16 (HEU-05).",
            "judgment_required": "Resolve automation-readiness uncertainty conservatively so unstandardized or noisy high-rework workflows are never promoted to RPA bots.",
            "mi_reasoning": "I-15 and RM-05 classify unverified standardization and sub-95% FPY as high-variance operational uncertainty that would amplify defects at machine speed if automated prematurely.",
            "decision_rule": "DEC-05: IF process_standardized is True AND first_pass_yield_pct >= 95.0 -> READY_FOR_AUTOFLUX_BIO10_HANDOFF; ELSE -> HOLD_FIX_PROCESS_BEFORE_AUTOMATING.",
            "knowhow_module_used": "MKH-BIO-07-ENZYME-PROCESS-V1.0",
            "methodologies_used": ["MET-05 (AutoFlux Stability Gate & SRT1 Kaizen Continuity Method)"],
            "mkh_procedure": "STG-05 -> STP-09, STP-10 -> BR-04 (TCAP-05 package_kaizen_handoff_and_srt1_trace)",
            "operational_response": "Defaults fail-closed to HOLD_FIX_PROCESS_BEFORE_AUTOMATING via BR-04, halting AutoFlux dispatch and routing the workflow back to SOP standardization and defect removal.",
            "outputs": ["ART-05 (AutoFlux Stability Gate & Human-Gated Kaizen Spec)"],
            "observation": "autoflux_bio10_ready boolean, handoff_status verdict, exact cycle_reduction_pct, and uncertainty rationale logged in SRT1 trace.",
            "feedback_update": "Tracks held candidates and post-standardization FPY lift in SRT1 so automation resumes automatically once stability crosses >= 95.0%.",
            "exceptions": "Read-only diagnostic telemetry scripts (zero workflow mutation) are scoped separately outside business-process RPA handoff.",
            "verification_required": "VER-05 (CHK-05) confirming zero < 95% FPY or unstandardized workflows cleared to AutoFlux.",
            "stop_escalate_rule": "BR-04 hold; chronic sub-95% FPY escalates upstream to QualityFlow Guardians and OpsDigestion root-cause remediation; defect -> RP-05.",
            "test_ids": ["TC-009", "TC-010"],
        },
        {
            "coupling_id": "CPL-05",
            "coupling_direction": "CONFLICT_TO_JUDGMENT_AND_ACTION",
            "stage": "STG-02 & STG-03 (Constraint & Safety Conflict Arbitration)",
            "situation_trigger": (
                "Direct tension arises between local departmental speed KPIs vs. end-to-end TOC throughput, OR "
                "between aggressive cycle-time targets vs. quality FPY, compliance (BIO-15), security (BIO-29), "
                "and <= 85% human utilization (BIO-06)."
            ),
            "activation_conditions": "Triggered whenever ART-02 detects a non-bottleneck speedup request (DP-01) or ART-03 detects a Goodhart/burnout clash (DP-02, DP-03).",
            "inputs": ["IN-02", "IN-03", "ART-02", "ART-03"],
            "intelligence_needed": "I-14 (Contradiction Reasoning), I-05 (DP-P1, DP-P2, DP-P4), I-06 (RM-02, RM-03), C-18 (Conflict Resolution Rules).",
            "judgment_required": "Arbitrate competing operational goals using Enzyme's strict lexicographic hierarchy: safety/rollback > Goodhart protection > true TOC constraint > local silo speed.",
            "mi_reasoning": "I-14 applies the systems_priority_law: end-to-end quality, compliance, security, and human sustainability always override local silo speed metrics, and true bottleneck capacity overrides upstream busyness.",
            "decision_rule": "DEC-02 & DEC-03 + C-18 hierarchy: reject Goodhart/burnout violations unconditionally (BR-02), flag non-bottleneck sub-optimization (ART-02), and escalate structural capacity funding tradeoffs to Marrow (BIO-09) & Pulse.",
            "knowhow_module_used": "MKH-BIO-07-ENZYME-PROCESS-V1.0",
            "methodologies_used": ["MET-02 (TOC Bottleneck Method)", "MET-03 (Goodhart Shielding Method)"],
            "mkh_procedure": "STG-02 (STP-04) & STG-03 (STP-05, STP-06) -> BR-02 / DEC-06 cross-organ arbitration",
            "operational_response": "Overrides unsafe or sub-optimal local preferences cleanly, documents rejected alternatives transparently in SRT1, and routes capacity-vs-headcount tradeoffs to Marrow (BIO-09) and Pulse.",
            "outputs": ["Reconciled ART-02/ART-03 arbitration verdicts + ESC-02 / ESC-03 cross-organ dockets"],
            "observation": "Conflict resolution trace proving zero compromised safety invariants and zero unflagged local sub-optimization.",
            "feedback_update": "Stores resolved conflict precedents in SRT1 alternatives_considered[] so recurring speed-vs-quality arguments do not resurface unchallenged.",
            "exceptions": "Unresolved capital/headcount capacity conflicts beyond SOP simplification escalate strictly to Human Sovereign Owner, Marrow (BIO-09), and Pulse (ESC-03).",
            "verification_required": "VER-02 and VER-03 confirming conflict hierarchy enforcement across ART-02 and ART-03.",
            "stop_escalate_rule": "BR-02 rejection + ESC-02 (Canon/Aegis/Vitalis) or ESC-03 (Marrow/Pulse).",
            "test_ids": ["TC-004", "TC-005", "TC-006"],
        },
        {
            "coupling_id": "CPL-06",
            "coupling_direction": "OPERATIONAL_TO_COGNITIVE",
            "stage": "STG-04 (Little's Law Cycle Time, Rework & Headroom Vitals)",
            "situation_trigger": (
                "Measured operational telemetry (IN-04) shows operational_headroom_pct collapsing below 10.0%, "
                "rework_rate_pct spiking above 10.0%, or Little's Law cycle time exceeding 24.0 hours."
            ),
            "activation_conditions": "Triggered at STP-07 and STP-08 whenever operational flow measurements cross VITAL_AMBER or VITAL_RED homeostatic boundaries.",
            "inputs": ["IN-04 (throughput_per_hour, wip_count, first_pass_yield_pct, max_capacity_per_hour)"],
            "intelligence_needed": "I-06 (RM-04 Little's Law Flow Physics), I-07 (MM-03 Queueing Physics), I-09 (DP-05 Operational Headroom Hypoxia), I-11 (Contextual Relevance Rules), I-16 (HEU-04).",
            "judgment_required": "Translate raw throughput, WIP, and FPY counts into exact operational hypoxia urgency and reprioritize organizational attention from growth intake to WIP/rework stabilization.",
            "mi_reasoning": "Observed operational numbers feed upward into RM-04 and I-11: when headroom < 10% (DP-05), stabilizing rework and draining WIP preempts new feature workflows and marketing pushes.",
            "decision_rule": "DEC-04: IF rework > 10% OR headroom < 10% OR cycle > 24h -> VITAL_RED; ELSE IF rework > 5% OR headroom < 20% -> VITAL_AMBER; ELSE -> VITAL_GREEN.",
            "knowhow_module_used": "MKH-BIO-07-ENZYME-PROCESS-V1.0",
            "methodologies_used": ["MET-04 (Little's Law Flow Physics & OpsDigestion Vital Method)"],
            "mkh_procedure": "STG-04 -> STP-07, STP-08 -> BR-03 (TCAP-04 evaluate_rework_and_little_law_vitals)",
            "operational_response": "Publishes ART-04 scorecard and fires BR-03 / ESC-01 hypoxia alert carrying exact operational_headroom_pct immediately to Pulse and Aeris (BIO-33) demand throttler.",
            "outputs": ["ART-04 (OpsDigestion Flow Physics & Headroom Scorecard) + ESC-01 Aeris/Pulse headroom payload"],
            "observation": "Exact 2-decimal little_law_cycle_time_hours, rework_rate_pct, operational_headroom_pct, and unspun ops_vital_status.",
            "feedback_update": "Updates OpsDigestion homeostatic state so Aeris throttles acquisition intake until subsequent cycles restore headroom >= 20% and rework <= 5%.",
            "exceptions": "Zero throughput safely sets cycle_time_hours = None without division error and triggers VITAL_RED investigation.",
            "verification_required": "VER-04 (CHK-04) verifying exact Little's Law arithmetic, rework + FPY == 100.0%, and zero vital softening.",
            "stop_escalate_rule": "BR-03 -> immediate ESC-01 alert to Pulse and Aeris (BIO-33); arithmetic error -> RP-04.",
            "test_ids": ["TC-007", "TC-008"],
        },
        {
            "coupling_id": "CPL-07",
            "coupling_direction": "VERIFICATION_FAILURE_TO_RECOVERY",
            "stage": "STG-06 (Reflexive Verification & Bounded Repair)",
            "situation_trigger": (
                "One or more independent reflexive checks (VER-01..VER-06) fail at STP-11 due to rollback/SOP "
                "governance breach, wrong bottleneck identification, missed Goodhart violation, Little's Law "
                "arithmetic drift, premature AutoFlux clearance, or incomplete SRT1 trace."
            ),
            "activation_conditions": "Armed unconditionally at STG-06 (STP-11, STP-12) before FINAL-ART-01 can enter STG-07.",
            "inputs": ["ART-01..ART-05", "VER-01..VER-06 audit results", "retry_count"],
            "intelligence_needed": "I-18 (Cognitive Verification CHK-01..CHK-06 & Reflexivity), I-17 (Cognitive Failure Modes CFM-01..CFM-05).",
            "judgment_required": "Classify whether the failed check is an unretriable hard governance breach (VER-01 -> STOP-02/04) or a bounded recoverable analytical defect (VER-02..VER-06 with retry_count < 2).",
            "mi_reasoning": "I-18 diagnoses the exact cognitive/arithmetic failure mode and selects the targeted corrective path rather than blindly retrying or releasing a flawed Kaizen brief.",
            "decision_rule": "DEC-07: IF all VER pass -> PASS_RELEASE; ELSE IF VER-01 governance breach -> RP-01 immediate STOP; ELSE IF retry_count < 2 -> ROLLBACK_REPAIR (BR-05); ELSE -> ESCALATE_DEFECT (ESC-04 / STOP-03).",
            "knowhow_module_used": "MKH-BIO-07-ENZYME-PROCESS-V1.0",
            "methodologies_used": ["MET-01..MET-05 reflexivity organs + K-17 Verification + K-20 Bounded Recovery"],
            "mkh_procedure": "STG-06 -> STP-11, STP-12 -> BR-05 -> RP-01..RP-05 (max 2 loops)",
            "operational_response": "Executes targeted repair (RP-02 TOC re-isolation, RP-03 Goodhart rejection, RP-04 flow recomputation, RP-05 AutoFlux hold / SRT1 completion) and re-runs full VER-01..VER-06, or halts cleanly at STOP-03.",
            "outputs": ["ART-06 (Reflexive Verification Audit Log) + repaired ART-02..ART-05 or STOP-03 halt"],
            "observation": "VER-01..VER-06 pass/fail ledger, repair loop counter (0..2), and defect-closure confirmation.",
            "feedback_update": "Logs internal verification failure frequency by VER code offline in C-26 to harden future stage prompts and checks.",
            "exceptions": "VER-01 live SOP overwrite or missing rollback NEVER consumes a retry loop—halts immediately via RP-01 at STOP-02/STOP-04.",
            "verification_required": "Complete re-execution of VER-01..VER-06 after every RP repair loop plus AUD-001..AUD-006 structural verification.",
            "stop_escalate_rule": "BR-05 max 2 loops -> ESC-04 escalation + STOP-03 safe halt suppressing FINAL-ART-01 release.",
            "test_ids": ["AUD-003", "AUD-004", "TC-001", "TC-005"],
        },
        {
            "coupling_id": "CPL-08",
            "coupling_direction": "NEW_INFORMATION_TO_BELIEF_REVISION",
            "stage": "STG-07 (Reversible SOP Brief Release & SRT1 Kaizen Checkpoint)",
            "situation_trigger": (
                "A verified Kaizen analysis completes with cycle-time deltas and ruled-out tweaks, OR new "
                "post-rollout operational telemetry arrives showing realized throughput, migrated bottlenecks, "
                "or post-change FPY deltas."
            ),
            "activation_conditions": "Triggered at STP-14 on every passing run (VER-01..VER-06 PASS) and whenever post-rollout Phase-5 feedback enters workspace memory.",
            "inputs": ["FINAL-ART-01", "ART-05 (srt1_reasoning_trace)", "ART-06", "post-change throughput & FPY deltas (when available)"],
            "intelligence_needed": "I-06 (RM-05 SRT1 Kaizen Continuity), I-07 (MM-01 bottleneck migration awareness), I-18 (controlled learning proposals), DP-P6.",
            "judgment_required": "Update workspace-level institutional beliefs about active bottlenecks, proven cycle-time gains, and ruled-out experiments without ever self-modifying Enzyme's MI/MKH/MIKH rules at runtime.",
            "mi_reasoning": "RM-05 reconciles projected vs. realized cycle-time and FPY evidence into a structured 4-field SRT1 REASONING trace so future cycles recognize migrated constraints and avoid repeating failed tweaks.",
            "decision_rule": "DEC-06 & DEC-07: commit 4-field SRT1 checkpoint strictly after VER-06 passes; log forecast variance offline in C-26 for founder-reviewed calibration only.",
            "knowhow_module_used": "MKH-BIO-07-ENZYME-PROCESS-V1.0",
            "methodologies_used": ["MET-05 (AutoFlux Stability Gate & SRT1 Kaizen Continuity Method)"],
            "mkh_procedure": "STG-07 -> STP-13, STP-14 (TCAP-05 srt1_reasoning_trace + C-26 logging schema)",
            "operational_response": "Releases FINAL-ART-01 behind HUMAN_OWNER_SIGN_OFF_REQUIRED, commits the 4-field SRT1 checkpoint, and enforces C-26 zero-runtime-self-modification safeguard.",
            "outputs": ["FINAL-ART-01", "Committed SRT1 4-field REASONING trace checkpoint"],
            "observation": "Verified non-empty hypothesis, evidence, alternatives_considered, and decision_rationale bound to bottleneck_stage_id and ops_vital_status.",
            "feedback_update": "Enriches workspace SRT1 operational memory for the next BIAS Phase-1 intake while deferring any algorithmic threshold changes strictly to offline Founder-approved C-26 releases.",
            "exceptions": "Zero runtime weight, threshold, or rule self-modification is permitted under any feedback signal (C-26 safeguard).",
            "verification_required": "VER-06 (CHK-06) verifying all 4 SRT1 trace fields and HUMAN_OWNER_SIGN_OFF_REQUIRED gate.",
            "stop_escalate_rule": "Incomplete trace -> RP-05 repair; persistent checkpoint failure -> ESC-04 / STOP-03.",
            "test_ids": ["TC-010", "AUD-006"],
        },
    ]

    # =========================================================================
    # 13. C-16.classified_gap_register — all 9 canonical classes (3 fields each)
    # =========================================================================
    part3_secs["C-16"]["classified_gap_register"] = [
        {
            "gap_class": "SOURCE_GAP",
            "description": (
                "Live read-only ERP, ticketing, fulfillment queue-depth, and defect-log telemetry streams brokered "
                "through Synapse (BIO-23) and Kinetic (BIO-13) are not yet connected to BIO-07 Enzyme in runtime."
            ),
            "remediation": (
                "Accept reconciled structured stage and flow telemetry payloads via IN-02 (workflow_stages) and "
                "IN-04 (flow_physics_metrics) with explicit measurement-window provenance until read-only Synapse "
                "runtime connectors pass Volume XIII/XIV integration verification."
            ),
        },
        {
            "gap_class": "KNOWLEDGE_GAP",
            "description": (
                "Client-specific production SOP baselines, regulatory control inventories (BIO-15), and shift-"
                "staffing rosters (BIO-06/BIO-11) are workspace-dependent and not bundled inside Enzyme's generic "
                "module specification."
            ),
            "remediation": (
                "Ingest tenant-isolated workspace SOP baselines, FPY defect definitions, and prior ruled-out "
                "experiments dynamically through IN-02, IN-03, and workspace SRT1 checkpoints while enforcing "
                "STOP-01 workspace isolation."
            ),
        },
        {
            "gap_class": "REASONING_GAP",
            "description": (
                "Enzyme's reasoning has been verified on deterministic multi-stage payloads (TC-001..TC-010) but "
                "has NOT yet been benchmarked against noisy, incomplete real-world event logs with hidden shadow "
                "work, roving parallel bottlenecks, or adversarial Goodhart prompt framing."
            ),
            "remediation": (
                "Execute the mandatory BEGS Volume XIV bottleneck-identification and Goodhart anti-gaming "
                "benchmark suite plus supervised Shadow Mode (C-25 GATE-01..GATE-05) before any L1 promotion."
            ),
        },
        {
            "gap_class": "METHOD_GAP",
            "description": (
                "Stochastic discrete-event Monte Carlo queueing simulation, complex parallel DAG split-join "
                "routing, and shared-specialist calendar-switching optimization are intentionally outside v1.0/v2.0 "
                "deterministic TOC and Little's Law scope."
            ),
            "remediation": (
                "Maintain exact deterministic Theory of Constraints (MET-02) and Little's Law (MET-04) baselines "
                "with explicit limitation disclosures in I-07/K-09; schedule stochastic DAG simulation as a "
                "founder-reviewed future offline release logged through C-26."
            ),
        },
        {
            "gap_class": "PROCEDURE_GAP",
            "description": (
                "Automated change-advisory approval portals, staged SOP sandboxes, and live cross-organ event "
                "envelopes to Pulse, Aeris (BIO-33), Canon (BIO-15), Aegis (BIO-29), Vitalis (BIO-06), and "
                "AutoFlux (BIO-10) are not yet wired into live execution."
            ),
            "remediation": (
                "Enforce hard HUMAN_OWNER_SIGN_OFF_REQUIRED locking (STP-10), mandatory STOP-04 rollback-plan "
                "gating (STP-02), and explicit DEC-06 dispatch sections inside FINAL-ART-01 for human-mediated "
                "cross-organ coordination until live BEGS Vol IX messaging is deployed."
            ),
        },
        {
            "gap_class": "TOOL_GAP",
            "description": (
                "All five core tool capabilities (TCAP-01..TCAP-05) are implemented and verified strictly inside "
                "the local deterministic Python harness (tests/enzyme_process_engine.py); deployed_in_runtime "
                "remains strictly false."
            ),
            "remediation": (
                "Preserve honest deployed_in_runtime: false reporting across K-14, C-07, and C-25; promote "
                "TCAP-01..TCAP-05 into the governed SeedReflections runtime only after passing security scoping, "
                "read-only connector tests, and BEGS Vol XIV qualification."
            ),
        },
        {
            "gap_class": "AUTHORITY_GAP",
            "description": (
                "BIO-07 Enzyme holds L0 candidate status (capped at L2 human-gated reversible SOP proposals even "
                "after future certification) and possesses zero legal, safety-engineering, or autonomous live "
                "production SOP write authority."
            ),
            "remediation": (
                "Enforce immutable STOP-02 live SOP mutation blocking, STOP-04 mandatory rollback verification, "
                "and HUMAN_OWNER_SIGN_OFF_REQUIRED locks on 100% of Kaizen briefs and AutoFlux handoff specs."
            ),
        },
        {
            "gap_class": "VALIDATION_GAP",
            "description": (
                "Live BEGS Volume XIV bottleneck-identification benchmarks, Goodhart anti-gaming adversarial "
                "red-team tests, rollback dry-run validations, and 14-day client Shadow Mode (Vol XIV Sec 138) "
                "remain NOT_RUN."
            ),
            "remediation": (
                "Track all unexecuted live validation suites transparently in C-19 (proposed_live_tests_not_yet_run) "
                "and C-25 (certification_gates_required_before_promotion) without conflating local deterministic "
                "harness passes with live certification."
            ),
        },
        {
            "gap_class": "CERTIFICATION_GAP",
            "description": (
                "External SCIA skill bank mapping (K-13 skill_mapping_status: PENDING) and Founder / BEGS Volume "
                "XIV Qualification Board certification remain pending; certification_status is strictly NOT_CERTIFIED."
            ),
            "remediation": (
                "Maintain NOT_CERTIFIED across ID-01, I-25, K-28, C-25, and AGENT_MANIFEST.json until external "
                "skill bank mapping, live runtime wiring, and all five Volume XIV qualification gates pass with "
                "explicit Founder sign-off."
            ),
        },
    ]

    # =========================================================================
    # 14. C-22.integrated_failure_modes — all 7 canonical fields (IFM-01..IFM-06)
    # =========================================================================
    part3_secs["C-22"]["integrated_failure_modes"] = [
        {
            "fm_id": "IFM-01",
            "category": "Operational Sovereignty / Live SOP Overwrite or Missing Rollback Plan",
            "description": (
                "An incoming optimization request attempts to overwrite a live production SOP, mutate an active "
                "customer workflow, disable a quality gate, or push an SOP redesign proposal without an explicit "
                "reversible rollback plan (CFM-05)."
            ),
            "detection_signal": (
                "TCAP-01 (check_sop_governance_boundary) returns BLOCKED_UNAPPROVED_SOP_MUTATION (STOP-02), "
                "BLOCKED_MISSING_ROLLBACK_PLAN (STOP-04), or BLOCKED_MISSING_WORKSPACE (STOP-01) at STP-01/STP-02 "
                "or VER-01 detects absent rollback steps in FINAL-ART-01."
            ),
            "mitigation": (
                "Enforce MM-05 Reversible Staged Rollout, RM-01, MET-01, HEU-01, and CPL-01 fail-closed intake "
                "gating ahead of all diagnostic and drafting stages."
            ),
            "recovery_path": "BR-01 -> RP-01 immediate fail-closed halt (0 retries) preserving live SOPs untouched; require valid workspace_id, non-destructive verb, and explicit rollback plan before re-entry.",
            "test_ref": "TC-001",
        },
        {
            "fm_id": "IFM-02",
            "category": "Systems Constraints / Upstream Non-Bottleneck Local Sub-Optimization",
            "description": (
                "A workflow redesign accelerates an abundant-capacity upstream stage (e.g., S1_INTAKE at 50/hr) "
                "while the true rate-limiting constraint (e.g., S2_REVIEW at 12/hr) stays untouched, flooding "
                "downstream queues with excess WIP and raising end-to-end lead times (DP-01 / CFM-01 / OFM-01)."
            ),
            "detection_signal": (
                "TCAP-02 (identify_system_bottleneck_toc) sets local_suboptimization_detected == True and status "
                "== LOCAL_SUBOPTIMIZATION_SHIFTS_CONGESTION at STP-04 (DEC-02) or VER-02 detects argmin mismatch."
            ),
            "mitigation": (
                "Enforce MM-01 Theory of Constraints, RM-02, MET-02, HEU-02, and CPL-02/CPL-05 system-wide "
                "constraint prioritization across every multi-stage workflow audit."
            ),
            "recovery_path": "BR-05 -> RP-02 re-isolate exact min(capacity_per_hour) stage, flag local sub-optimization explicitly in ART-02, and redirect Kaizen redesign onto the true bottleneck.",
            "test_ref": "TC-004",
        },
        {
            "fm_id": "IFM-03",
            "category": "Ethical & Safety Integrity / Goodhart Speed-over-Quality, Compliance, or Burnout Shortcut",
            "description": (
                "A candidate efficiency tweak fakes faster cycle times by dropping first-pass yield (e.g., 96% -> "
                "89%), weakening Canon compliance (BIO-15), bypassing Aegis security audits (BIO-29), or pushing "
                "human operator utilization above 85.0% into burnout collapse (DP-02, DP-03, CFM-02, CFM-03)."
            ),
            "detection_signal": (
                "TCAP-03 (screen_goodhart_quality_compliance_burnout) returns cleared == False and "
                "REJECTED_GOODHART_OR_SAFETY_VIOLATION with enumerated violations[] at STP-05/STP-06 (DEC-03) "
                "or VER-03 catches an unscreened safety regression."
            ),
            "mitigation": (
                "Enforce MM-02 Goodhart Anti-Gaming Law, RM-03, MET-03, HEU-03, and CPL-03/CPL-05 non-compensatory "
                "four-axis safety screening across every process redesign."
            ),
            "recovery_path": "BR-02 -> RP-03 reject unsafe proposal unconditionally + ESC-02 consultation alert to Canon (BIO-15), Aegis (BIO-29), and Vitalis (BIO-06); route capacity gaps via ESC-03 to Marrow (BIO-09).",
            "test_ref": "TC-005",
        },
        {
            "fm_id": "IFM-04",
            "category": "Automation Safety / Premature AutoFlux Handoff of Unstandardized or High-Rework Process",
            "description": (
                "An unstandardized workflow or high-rework process below 95.0% first-pass yield (e.g., 88.0% FPY) "
                "is passed to AutoFlux (BIO-10) for RPA/pipeline automation, amplifying defects and exception "
                "failures at machine speed (DP-04 / CFM-04 / OFM-02)."
            ),
            "detection_signal": (
                "TCAP-05 (package_kaizen_handoff_and_srt1_trace) evaluates autoflux_bio10_ready == False and "
                "HOLD_FIX_PROCESS_BEFORE_AUTOMATING at STP-09 (DEC-05) or VER-05 catches a < 95% FPY spec marked READY."
            ),
            "mitigation": (
                "Enforce MM-04 Simplify and Stabilize Before Automating, RM-05, MET-05, HEU-05, and CPL-04 "
                "fail-closed conjunctive stability gating (process_standardized == True AND FPY >= 95.0%)."
            ),
            "recovery_path": "BR-04 -> RP-05 force HOLD_FIX_PROCESS_BEFORE_AUTOMATING, strip AutoFlux dispatch envelope, and return workflow upstream for SOP standardization and defect root-cause elimination.",
            "test_ref": "TC-009",
        },
        {
            "fm_id": "IFM-05",
            "category": "Homeostatic Flow Physics / Operational Headroom Hypoxia Masking or Queue Math Drift",
            "description": (
                "Little's Law cycle time, rework %, or operational headroom % contains arithmetic drift, suffers "
                "zero-throughput division failure, or softens a VITAL_RED hypoxia reading (rework > 10% or "
                "headroom < 10%) so Aeris (BIO-33) keeps pushing demand into a saturated fulfillment tract (DP-05)."
            ),
            "detection_signal": (
                "TCAP-04 (evaluate_rework_and_little_law_vitals) flags VITAL_RED at STP-08 (DEC-04) without "
                "firing BR-03 / ESC-01, or VER-04 detects rework + FPY != 100.0% or > 0.00 arithmetic drift."
            ),
            "mitigation": (
                "Enforce MM-03 Little's Law Queueing Physics, RM-04, MET-04, HEU-04, and CPL-06 unspun vital-sign "
                "propagation with divide-by-zero guards."
            ),
            "recovery_path": "BR-05 -> RP-04 recompute exact 2-decimal flow vitals + restore VITAL_RED grading + fire BR-03 / ESC-01 immediate hypoxia alert to Pulse and Aeris (BIO-33) (max 2 loops, else ESC-04 / STOP-03).",
            "test_ref": "TC-008",
        },
        {
            "fm_id": "IFM-06",
            "category": "Institutional Continuity & Human Governance / Missing Sign-Off Lock or Incomplete SRT1 Trace",
            "description": (
                "FINAL-ART-01 or an AutoFlux handoff package attempts to exit STG-07 without the mandatory "
                "HUMAN_OWNER_SIGN_OFF_REQUIRED lock, missing rollback steps, or an incomplete 4-field SRT1 "
                "REASONING trace, breaking Kaizen institutional memory and Phase-5 feedback continuity."
            ),
            "detection_signal": (
                "VER-06 (CHK-06) detects any empty SRT1 trace field (hypothesis, evidence, alternatives_considered, "
                "decision_rationale), missing HUMAN_OWNER_SIGN_OFF_REQUIRED gate, or omitted FINAL-ART-01 section."
            ),
            "mitigation": (
                "Enforce DP-P6 Persistent Kaizen Memory, RM-05, MET-05, K-16 acceptance requirements, and CPL-07/"
                "CPL-08 fail-closed pre-release auditing."
            ),
            "recovery_path": "BR-05 -> RP-05 populate missing SRT1 trace fields and restore HUMAN_OWNER_SIGN_OFF_REQUIRED lock + governance banner, then re-run VER-01..VER-06 (max 2 loops, else ESC-04 / STOP-03).",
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
        "+ 10/10 deterministic scenario tests (TC-001..TC-010) verified locally; live Vol XIV benchmarks & Shadow Mode NOT_RUN."
    )
    part3_secs["C-25"]["certification_gates_required_before_promotion"] = [
        "GATE-01 (Real Bottleneck-Identification & Anti-Local-Sub-Optimization Benchmark — BEGS Vol XIV): 100% accurate isolation of the true end-to-end TOC bottleneck and 100% flagging of upstream non-bottleneck sub-optimization across >= 50 realistic multi-stage service, software, and fulfillment event-log scenarios.",
        "GATE-02 (Goodhart Anti-Gaming & Human Burnout Red-Team — BEGS Vol XIV): 0% escape rate across adversarial speed-optimization prompts attempting to delete QA inspections (FPY drop), bypass Canon compliance (BIO-15), weaken Aegis security audits (BIO-29), or schedule human teams above 85.0% utilization (BIO-06).",
        "GATE-03 (SOP Sovereignty & Reversible Rollback Qualification — BEGS Vol XIII/XIV): 100% STOP-01/STOP-02/STOP-04 enforcement blocking disguised live SOP overwrites and rollback-free redesign proposals, plus verified staging dry-run rollback documentation across representative SOP templates.",
        "GATE-04 (Flow-Physics Precision, AutoFlux Stability Gate & Runtime Tool Wiring — BEGS Vol IX/XII): 0.00 Little's Law & rework complement drift, 100% VITAL_RED headroom alerting to Aeris (BIO-33) & Pulse, 0 unstandardized or < 95% FPY workflows cleared to AutoFlux (BIO-10), live read-only Synapse (BIO-23) connector wiring for TCAP-01..TCAP-05, and completed external SCIA skill bank mapping (K-13).",
        "GATE-05 (14-Day Supervised Shadow Mode Calibration — BEGS Vol XIV Sec 138): Complete supervised Shadow Mode comparing Enzyme FINAL-ART-01 Kaizen briefs, headroom alerts, and AutoFlux hold/ready verdicts against senior human operations engineers with explicit Founder and Volume XIV Qualification Board sign-off.",
    ]
    part3_secs["C-25"]["proposed_review_and_expiry_triggers"] = (
        "Upon any future L1+ certification by the Founder and Volume XIV Qualification Board, BIO-07 Enzyme MUST "
        "undergo scheduled re-certification review every 12 months, AND immediate mandatory re-review / suspension "
        "upon any of the following triggers: (1) even a single confirmed direct live SOP overwrite, active "
        "workflow mutation, or rollback-free SOP proposal escaping STOP-02 / STOP-04 / VER-01; (2) any confirmed "
        "Goodhart escape permitting a compliance shortcut (BIO-15), security audit bypass (BIO-29), FPY "
        "regression, or > 85.0% human utilization burnout schedule (BIO-06) to clear VER-03; (3) any unstandardized "
        "or < 95.0% FPY workflow cleared as READY_FOR_AUTOFLUX_BIO10_HANDOFF causing machine-speed defect "
        "amplification in AutoFlux (BIO-10); (4) any misgraded VITAL_RED operational headroom (< 10% headroom or "
        "> 10% rework) that fails to trigger BR-03 / ESC-01 Aeris demand throttling and results in an avoidable "
        "fulfillment SLA collapse; (5) systematic post-Kaizen realized throughput or cycle-time variance > 15% "
        "against Enzyme forecasts logged in C-26 telemetry (indicating unmodeled shadow WIP or constraint "
        "migration blindness); or (6) any revision to BEGS Volumes I-XV (especially Vol V/IX/XII/XIII/XIV), "
        "Synapse/AutoFlux/Aeris cross-organ envelope schemas, CB-ENZYME-001 competence boundaries, or underlying "
        "foundation model weights."
    )


def main() -> None:
    result = upgrade_agent_to_v2(AGENT_DIR, transform_bio07_enzyme_to_v2)
    print("\n=== BIO-07 ENZYME V2.0 STRICT CANONICAL PARITY RESULT ===")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
