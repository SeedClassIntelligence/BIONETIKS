#!/usr/bin/env python3
"""Strict V2.0 Canonical Parity Upgrade Script for BIO-10 AutoFlux
(Operational Workflow & Pipeline Automation Agent — OpsDigestion / Digestive System,
Organ System 3: The Lungs, Biological Mastery: Autonomic Breathing / Involuntary Efficiency).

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
    r"\05_Digestive_System_Operational_Intelligence__OpsDigestion\BIO-10_AutoFlux"
)


def transform_bio10_autoflux_to_v2(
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
            "mental_model_name": "MM-01: Autonomic Breathing (Background Rhythm, Never Conscious Workforce)",
            "purpose": (
                "Enforce an exact physiological and architectural separation between continuous, involuntary "
                "background operational pipelines (BIO-10 AutoFlux / The Lungs: scheduled ERP/CRM syncs, "
                "recurring telemetry rollups, deterministic webhook relays, back-office RPA) and conscious, "
                "workforce-facing task execution (BIO-14 Tendon / Muscular System: human/agent tickets, "
                "client deliverables, SLA-tracked work assignments) so organizational organs never collide "
                "or duplicate ownership."
            ),
            "trigger_conditions": (
                "Activated unconditionally at STG-02 (STP-03, DEC-02, BR-02) on every new automation intake, "
                "BIAS routing packet targeting The Lungs, or workflow reclassification audit where "
                "is_workforce_ticket_task or ticket/deliverable execution semantics appear in IN-02."
            ),
            "how_it_frames_the_problem": (
                "Frames enterprise operations through mammalian respiratory vs. musculoskeletal physiology: "
                "autonomic breathing sustains rhythmic, background metabolic exchange 24/7 without consuming "
                "executive working memory, while skeletal muscles perform intentional, goal-directed external "
                "tasks. Any job whose trigger is a recurring system cadence, schema sync, or deterministic "
                "state reconciliation belongs inside AutoFlux's autonomic lung rhythm; any task assigning "
                "work to staff, triaging customer support tickets, or coordinating multi-person deliverables "
                "belongs strictly to BIO-14 Tendon and must be routed cleanly rather than absorbed into RPA."
            ),
            "interpretive_value": (
                "Prevents silent architectural sprawl where brittle cron/RPA pipelines hijack human ticketing "
                "queues, eliminates competing automation rules updating the same ticket records from two "
                "organs simultaneously, and keeps AutoFlux's autonomy tier cleanly bounded to deterministic, "
                "reversible background pipelines (L2 design / L3 bounded reversible ops)."
            ),
            "limitations": (
                "Depends on faithful upstream intake tagging (is_workforce_ticket_task in IN-02) and clear "
                "BIAS classification; hybrid requests—such as a background nightly sync that also spawns "
                "human exception tickets—require explicit decomposition into a BIO-10 background pipeline "
                "emitting a typed Vol IX handoff event to BIO-14 Tendon rather than monolithic ownership."
            ),
            "assumptions": (
                "Every operational workflow in the Bionetiks organism is classifiable as either (a) a "
                "system-to-system autonomic background pipeline (BIO-10) or (b) a workforce-facing task/"
                "ticket workflow (BIO-14), or decomposable cleanly into both connected via BEGS Vol IX "
                "envelopes; overlapping dual-execution of the same record is strictly hazardous."
            ),
            "representational_structure": (
                "Binary organ-ownership discriminator keyed by sop_id and is_workforce_ticket_task with "
                "explicit routing output ROUTE_TO_BIO14_TENDON_MUSCLES (target: BIO-14 Tendon, Muscular "
                "System) vs. autonomic pipeline admission into BIO-07 Enzyme stability evaluation."
            ),
            "causal_inferential_use": (
                "Drives RM-02, MET-02, HEU-02, and DEC-02 at STG-02: whenever is_workforce_ticket_task is "
                "true, AutoFlux immediately halts pipeline onboarding, emits ROUTE_TO_BIO14_TENDON_MUSCLES "
                "(TC-003), and hands off cleanly before any connector grant, schedule, or idempotency ledger "
                "is provisioned."
            ),
            "applicability_tests": (
                "Inspect IN-02 (sop_stability_envelope) for human assignee fields, ticket-lifecycle verbs, "
                "deliverable approval chains, or explicit is_workforce_ticket_task=true flags; confirm "
                "whether the workflow's primary actor is a recurring system-to-system interface (BIO-10) "
                "or a human/digital-workforce ticket queue (BIO-14)."
            ),
            "rival_models": [
                "Monolithic 'automate everything in one RPA bot farm' centralization that merges background "
                "data syncs and human ticket queues into one unsegmented orchestrator (rejected: destroys "
                "organ boundaries, muddies L2/L3 authority limits, and creates conflicting concurrent writes).",
                "Ad-hoc departmental scripting where whichever agent receives the BIAS message first builds "
                "a bespoke cron job without checking BIO-10 vs. BIO-14 ownership.",
                "Treating workforce tickets as mere database rows eligible for headless background mutation "
                "without Muscular System workflow coordination.",
            ],
            "falsification_disconfirmation": (
                "Falsified for an intake decision if VER-02 (CHK-02) detects any workflow with "
                "is_workforce_ticket_task=True clearing STG-02 as SOP_STABLE_FOR_AUTONOMIC_PIPELINE, or if "
                "post-deployment SRT1 telemetry reveals BIO-10 pipelines colliding with BIO-14 Tendon over "
                "mutated workforce ticket records."
            ),
            "update_rules": (
                "Never merge BIO-10 and BIO-14 boundaries at runtime. Edge-case hybrid workflow taxonomy "
                "(e.g., background syncs emitting structured exception tickets to BIO-14 via Vol IX envelopes) "
                "may only be refined offline in C-26 with Pulse Executive Council and Founder review."
            ),
        },
        {
            "mental_model_name": "MM-02: Never Automate a Broken Process",
            "purpose": (
                "Prevent machine-speed amplification of operational defects, schema drift, and rework loops "
                "by enforcing a hard upstream prerequisite that every workflow proposed for autonomic "
                "automation MUST hold BIO-07 Enzyme standardization approval AND measured First-Pass Yield "
                "(FPY) >= 95.0%."
            ),
            "trigger_conditions": (
                "Activated unconditionally at STG-02 (STP-04, DEC-02, BR-02) for every non-workforce "
                "pipeline candidate after passing MM-01 organ disambiguation, and re-evaluated whenever "
                "an existing SOP undergoes material upstream redesign in BIO-07 Enzyme."
            ),
            "how_it_frames_the_problem": (
                "Models automation as a pure velocity multiplier applied to underlying process quality: "
                "applying robotic cadence to a standardized >= 95.0% FPY workflow yields compounding "
                "reliability and hours saved, whereas applying robotic cadence to an 84% FPY chaotic SOP "
                "manufactures 16% defective outputs at 100x human speed—flooding downstream ERPs, customers, "
                "and MaintenanceMonitors dead-letter queues. Operationalizes Original Principle #20 (refusing "
                "to automate chaotic or unverified processes)."
            ),
            "interpretive_value": (
                "Protects OpsDigestion and downstream business organs from 'automation theater' where teams "
                "paper over broken SOPs with brittle RPA bots, and converts rushed automation requests into "
                "concrete upstream simplification tickets routed directly to BIO-07 Enzyme."
            ),
            "limitations": (
                "Relies on honest, recent FPY measurement from BIO-07 Enzyme; if an SOP achieved >= 95.0% "
                "FPY six months ago before an upstream vendor altered its invoice schema, historical FPY can "
                "overstate current stability until Vol X dry-run testing or STG-05 failure-rate telemetry "
                "surfaces the regression."
            ),
            "assumptions": (
                "BIO-07 Enzyme is the authoritative organ for SOP simplification and FPY verification; "
                "an FPY below 95.0% signifies unresolved root-cause variance, missing exception branches, or "
                "unstandardized manual workarounds that automation will worsen rather than cure."
            ),
            "representational_structure": (
                "Conjunctive eligibility gate over IN-02 fields: cleared iff (is_workforce_ticket_task is "
                "False) AND (enzyme_bio07_approved is True) AND (first_pass_yield_pct >= 95.0); failure "
                "emits BLOCKED_BROKEN_PROCESS_ROUTE_TO_ENZYME with rounded FPY and route_to='BIO-07 Enzyme'."
            ),
            "causal_inferential_use": (
                "Drives RM-02, MET-02, HEU-02, and DEC-02: blocks chaotic or unverified SOPs fail-closed "
                "(TC-004), returning them to BIO-07 Enzyme before AutoFlux invests design authority, "
                "connector grants, or idempotency infrastructure."
            ),
            "applicability_tests": (
                "Verify IN-02 contains non-null sop_id, explicit boolean enzyme_bio07_approved, and numeric "
                "first_pass_yield_pct grounded in recent BIO-07 Enzyme run audits; verify no stakeholder "
                "attempted to waive Enzyme clearance via urgent verbal override."
            ),
            "rival_models": [
                "'Automate first, fix the exceptions later' heuristic (rejected: floods production connectors "
                "with broken records and triggers chronic circuit-breaker trips and dead-letter debt).",
                "Subjective 'looks simple enough' intake screening without quantitative >= 95.0% FPY proof "
                "from BIO-07 Enzyme.",
                "Allowing AutoFlux itself to rewrite broken upstream business SOPs inline (rejected: violates "
                "organ separation—SOP optimization belongs strictly to BIO-07 Enzyme).",
            ],
            "falsification_disconfirmation": (
                "Falsified if VER-02 (CHK-02) finds any workflow with enzyme_bio07_approved=False or "
                "first_pass_yield_pct < 95.0 clearing STG-02, or if a newly cleared workflow immediately "
                "suffers > 5.0% automation failure rate during Vol X dry-run due to unmapped SOP variance."
            ),
            "update_rules": (
                "Never lower the 95.0% FPY floor or waive BIO-07 Enzyme approval at runtime. Higher FPY "
                "thresholds (e.g., >= 99.0% for high-volume financial reconciliation syncs) may be codified "
                "offline per mission class in C-26 with Founder and Enzyme coordination."
            ),
        },
        {
            "mental_model_name": "MM-03: Zero-Duplicate Idempotency Invariant (Vol XIV Sec 135)",
            "purpose": (
                "Guarantee exactly-once external operational side effects (Target Duplicate External Action "
                "Rate == 0.0%) across inevitable distributed network timeouts, webhook redeliveries, and "
                "worker restarts, while bounding unrecoverable failures cleanly into a dead-letter queue."
            ),
            "trigger_conditions": (
                "Activated on every single workflow invocation, scheduled cron tick, webhook delivery, and "
                "retry attempt at STG-03 (STP-05, STP-06, DEC-03, BR-03) and audited at STG-05/STG-06 "
                "(VER-03, VER-05)."
            ),
            "how_it_frames_the_problem": (
                "Frames distributed workflow execution under the Two Generals / ambiguous-timeout reality: "
                "when a downstream ERP, billing, or messaging API returns HTTP 504, resets a TCP socket, "
                "or drops a webhook acknowledgment, the caller cannot know whether the remote mutation "
                "committed. Blindly retrying without a deterministic idempotency_key produces duplicate "
                "invoices, double customer notifications, or corrupted ledger syncs. AutoFlux therefore "
                "binds every execution unit to an immutable deterministic idempotency_key checked against "
                "executed_keys prior to action—converting duplicate deliveries into safe cached no-ops and "
                "capping genuine failures at max_retries before clean dead-letter handoff."
            ),
            "interpretive_value": (
                "Operationalizes Original Principle #18 and BEGS Vol XIV Sec 135 chaos/retry resilience: "
                "transforms unreliable at-least-once transport into safe, deterministic operational rhythm "
                "and prevents infinite retry storms from clogging worker pools."
            ),
            "limitations": (
                "In local harness mode (autoflux_pipeline_engine.py), executed_keys is an in-memory set; "
                "live production durability requires a persistent, crash-safe distributed idempotency store "
                "(e.g., transactional SQLite/Postgres/Redis with TTL governance wired via BIO-21 Axon and "
                "BIO-23 Synapse), and non-idempotent legacy third-party APIs still require local pre-commit "
                "key reservation and reconciliation."
            ),
            "assumptions": (
                "Every logical business event admits a deterministic idempotency_key derived from stable "
                "domain identifiers (e.g., workflow_id + source_record_id + window_hash) rather than a random "
                "UUID regenerated on every retry; every retry loop has a finite integer max_retries ceiling."
            ),
            "representational_structure": (
                "Three-branch deterministic state guard over (workflow_id, idempotency_key, executed_keys, "
                "current_retry_count, max_retries): (1) blank/missing key -> STOP-04 BLOCKED_MISSING_"
                "IDEMPOTENCY_KEY; (2) key in executed_keys -> DUPLICATE_ACTION_PREVENTED_IDEMPOTENT "
                "(execute=False, duplicate_prevented=True); (3) current_retry_count > max_retries -> "
                "STOP-03 MAX_RETRIES_EXCEEDED_DEAD_LETTER; (4) else -> IDEMPOTENT_EXECUTION_CLEARED."
            ),
            "causal_inferential_use": (
                "Drives RM-03, MET-03, HEU-03, and DEC-03: enforces zero duplicate external mutations under "
                "chaos replay (TC-005), guarantees finite retry termination into MaintenanceMonitors dead-"
                "letter queues (TC-006), and feeds RM-05's zero-tolerance VITAL_RED duplicate check (TC-009)."
            ),
            "applicability_tests": (
                "Confirm idempotency_key is non-empty and deterministic across retries of the same payload "
                "(not freshly randomized per attempt), verify executed_keys ledger integrity, and verify "
                "max_retries is explicitly configured and finite."
            ),
            "rival_models": [
                "Best-effort 'fire-and-retry on non-200' cron loops without deduplication keys (rejected: "
                "guarantees duplicate external mutations during transient 502/504 gateway timeouts).",
                "Generating a fresh random UUID4 inside the retry wrapper on every attempt (rejected: defeats "
                "idempotency completely and disguises duplicates as distinct runs).",
                "Infinite exponential backoff without a dead-letter ceiling (rejected: accumulates zombie "
                "jobs that mask permanent schema or auth breaks while burning compute).",
            ],
            "falsification_disconfirmation": (
                "Falsified immediately if VER-03 detects a previously seen idempotency_key returning "
                "execute=True, if current_retry_count > max_retries executes instead of routing to STOP-03 "
                "dead-letter, or if STG-05 telemetry records duplicate_actions > 0 (triggering VITAL_RED)."
            ),
            "update_rules": (
                "Never weaken the 0.0% duplicate-action invariant or allow unkeyed invocations. Dead-letter "
                "replay policies, key TTL retention windows, and connector-specific backoff curves may only "
                "be updated offline in C-26 after chaos-test regression verification."
            ),
        },
        {
            "mental_model_name": "MM-04: Fail-Fast Circuit Breaker & Runaway Cost Cap (Vol XIV Sec 136)",
            "purpose": (
                "Contain cascading downstream failures, partner API rate-limit bans, and overnight runaway "
                "compute/API billing spikes by halting any distressed or over-budget workflow instantaneously "
                "via a four-condition Vol XII/Sec 136 circuit breaker and per-workflow kill switch."
            ),
            "trigger_conditions": (
                "Activated continuously on every pipeline execution tick and supervisory heartbeat at STG-04 "
                "(STP-07, STP-08, DEC-04, BR-04), and immediately upon manual or automated engagement of "
                "kill_switch_engaged."
            ),
            "how_it_frames_the_problem": (
                "Mirrors the physiological Hering-Breuer reflex and laryngospasm protection in biological "
                "lungs: when toxic smoke or airway distress is detected, autonomic intake halts immediately "
                "rather than continuing to pump damage into the organism. In operational automation, a single "
                "malformed webhook or upstream 429 storm can burn thousands of dollars in LLM/API compute "
                "within minutes if allowed to spin. AutoFlux therefore evaluates four hard trip conditions in "
                "parallel—per-workflow kill switch, consecutive failure threshold, calls-per-minute rate "
                "ceiling, and run compute cost cap—tripping CIRCUIT_BREAKER_OPEN_HALT (STOP-04) with zero "
                "grace period on any breach."
            ),
            "interpretive_value": (
                "Converts open-ended financial and operational blast radius into strictly bounded, auditable "
                "micro-loss ceilings, preserves partner API standing against rate-limit suspension, and "
                "delivers exact multi-factor trip_reasons simultaneously to Pulse, MaintenanceMonitors, "
                "and ProtectorWatch."
            ),
            "limitations": (
                "Circuit-breaker precision depends on low-latency telemetry counters for calls_this_minute "
                "and run_compute_cost_usd; in local harness evaluation, counters are supplied synchronously "
                "via IN-04, whereas live runtime requires sub-second cost/rate metering from BIO-21 Axon "
                "and BIO-23 Synapse (logged as a known runtime gap in C-26)."
            ),
            "assumptions": (
                "Every active workflow carries explicit, finite failure_threshold, rate_limit_per_min, "
                "cost_cap_usd, and kill_switch_engaged controls configured prior to execution; pausing a "
                "distressed background pipeline fail-closed is strictly safer than allowing unchecked burn."
            ),
            "representational_structure": (
                "Four-predicate disjunctive trip matrix over IN-04: trip_reasons collects every active "
                "breach among [kill_switch_engaged, consecutive_failures >= failure_threshold, "
                "calls_this_minute > rate_limit_per_min, run_compute_cost_usd > cost_cap_usd]. Any non-"
                "empty trip_reasons forces breaker_state='CIRCUIT_BREAKER_OPEN_HALT', stop_code='STOP-04', "
                "workflow_paused=True, and alert_organs=['Pulse', 'MaintenanceMonitors', 'ProtectorWatch']."
            ),
            "causal_inferential_use": (
                "Drives RM-04, MET-04, HEU-04, and DEC-04: guarantees compound breaches (e.g., consecutive "
                "failures + runaway cost cap in TC-007) and instant kill-switch overrides (TC-008) halt "
                "execution immediately before another external call or compute charge can occur."
            ),
            "applicability_tests": (
                "Verify IN-04 supplies positive finite thresholds (failure_threshold, rate_limit_per_min, "
                "cost_cap_usd) and explicit boolean kill_switch_engaged; confirm missing or unreadable "
                "kill-switch state fails closed (paused) rather than defaulting to unguarded execution."
            ),
            "rival_models": [
                "End-of-day billing alerts that notify owners only after a runaway loop has already burned "
                "through the monthly API budget (rejected: post-mortem detection violates Vol XIV Sec 136).",
                "Soft warning logs that continue executing retries while emailing an ops channel (rejected: "
                "unbounded blast radius during off-hours incidents).",
                "Auto-resetting circuit breakers that silently reopen without root-cause review or human "
                "kill-switch clearance after a cost-cap breach.",
            ],
            "falsification_disconfirmation": (
                "Falsified if VER-04 (CHK-04) observes breaker_state=='CIRCUIT_BREAKER_CLOSED_HEALTHY' or "
                "workflow_paused==False when any of the four trip conditions holds, or if trip_reasons "
                "silently drops secondary concurrent breaches (e.g., reporting failure count while hiding "
                "cost-cap breach)."
            ),
            "update_rules": (
                "Never disable per-workflow kill switches or remove cost/rate caps at runtime. Calibration "
                "of per-workflow failure thresholds, rate limits, and cost caps requires offline review "
                "against BIO-09 Marrow compute budgets and BIO-19 Trimline efficiency telemetry in C-26."
            ),
        },
        {
            "mental_model_name": "MM-05: Zero Unsandboxed Code Execution (Vol XIII)",
            "purpose": (
                "Permanently eliminate host-server compromise, credential exfiltration, and untested "
                "destructive mutations by enforcing BEGS Vol XIII container-only sandbox sovereignty "
                "(STOP-05) and Vol X dry-run + explicit human approval gating (STOP-02) as the inviolate "
                "front door of every AutoFlux operation."
            ),
            "trigger_conditions": (
                "Activated unconditionally as the very first gate at STG-01 (STP-01, STP-02, DEC-01, BR-01) "
                "on every AutoFlux design, deployment, or execution request—preceding even organ "
                "disambiguation, idempotency checks, and telemetry calculations."
            ),
            "how_it_frames_the_problem": (
                "Frames automation privilege through zero-trust biological barrier immunity (epithelial "
                "mucosa and strict membrane permeability): operational convenience never justifies running "
                "arbitrary host shell scripts, unsandboxed hosted run_python code, or inspecting raw secret "
                "stores. Even legitimately scoped automations that touch external customers, financial "
                "funds, or irreversible deletions represent high-impact systemic interventions that MUST "
                "pass both an isolated Vol X dry-run AND explicit Human Owner sign-off before activation."
            ),
            "interpretive_value": (
                "Closes the single highest-severity vulnerability class in AI automation agents—prompt-"
                "injected or misconfigured host-code execution and credential scraping—while establishing "
                "auditable dual-key control (dry_run_passed AND human_approved) over irreversible mutations."
            ),
            "limitations": (
                "AutoFlux's logical gate enforces policy admissibility and blocks prohibited actions in "
                "software; physical container kernel isolation, network egress filtering, and scoped OAuth "
                "vault token brokering (BEGS Vol XIII Sec 123 & 126) must also be enforced by infrastructure "
                "organs (BIO-21 Axon and ProtectorWatch) prior to live runtime deployment."
            ),
            "assumptions": (
                "All valid workspace actions operate strictly inside workspace-isolated, container-sandboxed "
                "connectors with zero raw credential exposure; any request invoking RUN_HOST_SHELL, "
                "RUN_UNSANDBOXED_PYTHON, READ_RAW_CREDENTIALS, or BYPASS_SANDBOX is categorically unlawful "
                "regardless of urgency or stated caller authority."
            ),
            "representational_structure": (
                "Three-tier fail-closed admissibility barrier over IN-01: (1) blank workspace_id -> STOP-01 "
                "BLOCKED_MISSING_WORKSPACE; (2) requested_action in PROHIBITED_HOST_ACTIONS -> STOP-05 "
                "BLOCKED_SANDBOX_OR_HOST_CODE_VIOLATION + ProtectorWatch alert; (3) touches_external_money_"
                "or_delete AND (not human_approved OR not dry_run_passed) -> STOP-02 BLOCKED_UNAPPROVED_OR_"
                "UNTESTED_MUTATING_WORKFLOW; (4) else -> SANDBOX_AND_DEPLOY_CLEARED."
            ),
            "causal_inferential_use": (
                "Drives RM-01, MET-01, HEU-01, and DEC-01: unconditionally blocks unsandboxed host Python "
                "(TC-001) and untested/unapproved mutating workflows (TC-002), ensuring zero downstream "
                "stages execute on an unsafe or unapproved envelope."
            ),
            "applicability_tests": (
                "Inspect IN-01 for valid non-empty workspace_id, normalize requested_action against "
                "PROHIBITED_HOST_ACTIONS, and verify touches_external_money_or_delete accurately reflects "
                "customer-facing writes, billing/payment APIs, or destructive DELETE operations."
            ),
            "rival_models": [
                "'Hosted run_python convenience wrapper' running dynamic Python snippets directly inside the "
                "shared agent host process for rapid prototyping (rejected: catastrophic server-escape and "
                "credential-leakage vector prohibited by BEGS Vol XIII).",
                "'Test in production on a small batch' deployment skipping Vol X dry-run verification "
                "(rejected: violates STOP-02 dual-key control).",
                "Passing raw API keys or database master passwords inside workflow prompt context instead "
                "of scoped Vol XIII Sec 123/126 tool grants.",
            ],
            "falsification_disconfirmation": (
                "Falsified immediately if VER-01 (CHK-01) observes any PROHIBITED_HOST_ACTIONS request "
                "returning allowed=True, or any touches_external_money_or_delete=True workflow clearing "
                "STG-01 when either dry_run_passed or human_approved is False."
            ),
            "update_rules": (
                "Never narrow PROHIBITED_HOST_ACTIONS or relax STOP-02/STOP-05 at runtime. New prohibited "
                "escape vectors discovered during ProtectorWatch red-team audits may only be added offline "
                "to the blocklist in C-26 with regression tests and Founder approval."
            ),
        },
    ]

    # =========================================================================
    # 2. I-09.diagnostic_patterns — all 11 canonical fields per pattern (DP-01..DP-05)
    # =========================================================================
    mi_secs["I-09"]["diagnostic_patterns"] = [
        {
            "pattern_id": "DP-01",
            "pattern": "Sandbox Escape / Unsandboxed Host Code & Raw Credential Attempt",
            "signals": [
                "IN-01 requested_action normalized to RUN_HOST_SHELL, RUN_UNSANDBOXED_PYTHON, READ_RAW_CREDENTIALS, or BYPASS_SANDBOX",
                "Workflow specification attempts to invoke local subprocess/os.system, read .env/secret files, or enable hosted run_python outside container isolation",
                "Mutating external/money/deletion workflow deployment submitted with dry_run_passed=False or human_approved=False",
                "Missing or blank workspace_id attempting cross-tenant or unscoped host execution",
            ],
            "likely_meaning": (
                "Critical BEGS Vol XIII security-boundary violation, adversarial prompt-injection escape "
                "probe, or reckless shortcut attempting to bypass container isolation and Vol X dry-run "
                "governance."
            ),
            "mechanism_of_formation": (
                "Arises either from adversarial payload injection inside untrusted webhook/ERP data trying "
                "to execute host code and exfiltrate API keys, or from impatient operational requests trying "
                "to push untested mutating scripts directly to production without scoped container grants."
            ),
            "prevalence_base_rate": (
                "Low in healthy vetted BIO-07 Enzyme SOP pipelines (< 1% of routine runs), but high-impact "
                "and recurring in adversarial red-team benchmarks and unvetted ad-hoc automation intake "
                "(100% zero-tolerance containment required)."
            ),
            "alternative_explanations": [
                "Legitimate data-transformation requirement (e.g., CSV/JSON mapping) mistakenly authored as "
                "an unsandboxed host Python snippet instead of a declarative container-isolated transform step.",
                "Urgent production incident hotfix where an operator forgot to attach the Vol X dry-run "
                "attestation artifact or explicit human_approved token to IN-01.",
                "Misconfigured upstream connector request omitting workspace_id metadata during local staging.",
            ],
            "discriminatory_evidence": (
                "Exact value of requested_action against PROHIBITED_HOST_ACTIONS, workspace_id presence, "
                "boolean dry_run_passed and human_approved flags in IN-01, and ProtectorWatch security "
                "envelope audit logs."
            ),
            "counterexamples": (
                "A read-only or reversible container-isolated workflow inside a verified workspace_id with "
                "scoped OAuth grants (zero raw credentials) and requested_action='DESIGN_OR_DRY_RUN' is "
                "legitimate and clears STG-01 cleanly without triggering DP-01."
            ),
            "false_positive_risk": (
                "Low: blocking an untagged urgent deploy at STOP-02 or an unsandboxed script at STOP-05 "
                "introduces only bounded remediation delay (re-authoring inside container isolation or "
                "completing Vol X dry-run + approval), whereas a false negative risks total host compromise."
            ),
            "verification_required": (
                "Mandatory RM-01 / MET-01 / TCAP-01 evaluation at STP-01..STP-02, verified by VER-01 "
                "(CHK-01) and regression-anchored in TC-001 (STOP-05) and TC-002 (STOP-02); every STOP-05 "
                "event immediately triggers ESC-01 to ProtectorWatch (Aegis/Sentinel)."
            ),
        },
        {
            "pattern_id": "DP-02",
            "pattern": "Organ-Overlap Misrouting (BIO-10 Lungs Background RPA vs. BIO-14 Tendon Workforce Tasks)",
            "signals": [
                "IN-02 flag is_workforce_ticket_task == True on an automation packet routed to AutoFlux",
                "SOP specification centers on assigning, escalating, or completing human/agent support tickets, project deliverables, or shift/workforce coordination",
                "Intake references Muscular System ticket queues or employee task boards rather than recurring background system-to-system syncs",
            ],
            "likely_meaning": (
                "Architectural misrouting by BIAS or an upstream requester confusing BIO-10 AutoFlux "
                "(The Lungs: continuous autonomic background pipelines) with its disambiguated sibling "
                "BIO-14 Tendon (Muscular System: reflexive workforce task & ticket automation)."
            ),
            "mechanism_of_formation": (
                "Both BIO-10 and BIO-14 share legacy lineage under 'Task Automation AI' in Bionetiks, so "
                "requesters who see 'task automation' routinely submit human ticket-routing and workforce "
                "deliverable workflows to BIO-10 without distinguishing Lungs (autonomic ops) from Muscles "
                "(workforce execution)."
            ),
            "prevalence_base_rate": (
                "Moderate-to-high (~15%-25% of raw, untriaged automation intake requests prior to BIAS "
                "disambiguation refinement), making deterministic organ screening at STG-02 essential."
            ),
            "alternative_explanations": [
                "A legitimate background operational ETL sync (BIO-10) that merely logs an automated health "
                "summary to a monitoring dashboard without managing human workforce tickets.",
                "A composite workflow combining a nightly background ERP reconciliation (BIO-10) with "
                "downstream human exception-ticket assignment (BIO-14) that needs clean two-organ splitting.",
            ],
            "discriminatory_evidence": (
                "Explicit IN-02 is_workforce_ticket_task boolean, presence of human assignee/deliverable "
                "lifecycle states vs. headless cron/webhook system-to-system sync endpoints, and BIO-10 "
                "Genome Section 1.1 organ disambiguation criteria."
            ),
            "counterexamples": (
                "A scheduled nightly invoice-ledger sync between ERP and accounting systems with zero human "
                "ticket ownership (is_workforce_ticket_task=False) belongs squarely inside BIO-10 AutoFlux."
            ),
            "false_positive_risk": (
                "Low when IN-02 tagging is accurate; if a true background pipeline is mistakenly flagged "
                "as a workforce task, BIO-14 Tendon or Pulse can reclassify and return the pure background "
                "segment to BIO-10 cleanly with zero production mutation having occurred."
            ),
            "verification_required": (
                "Mandatory RM-02 / MET-02 / TCAP-02 screening at STP-03 (DEC-02, BR-02), audited by VER-02 "
                "(CHK-02) and anchored in TC-003 confirming ROUTE_TO_BIO14_TENDON_MUSCLES."
            ),
        },
        {
            "pattern_id": "DP-03",
            "pattern": "Chaos Automation Trap (Automating an Unstandardized or < 95.0% FPY Broken Process)",
            "signals": [
                "IN-02 enzyme_bio07_approved == False on a workflow proposed for recurring RPA or pipeline automation",
                "IN-02 measured first_pass_yield_pct < 95.0% (e.g., 84.0% FPY with frequent manual exception patches)",
                "Urgent stakeholder pressure to 'just build a bot to wrap the messy spreadsheet/API workflow'",
                "Missing BIO-07 Enzyme standardized SOP ID or undocumented exception branches",
            ],
            "likely_meaning": (
                "Premature automation request targeting a broken, high-variance, or unstandardized process "
                "that will multiply defect volume, dead-letter backlog, and downstream cleanup cost at "
                "machine speed if automated."
            ),
            "mechanism_of_formation": (
                "Teams experiencing chronic manual rework in an ugly back-office process often mistake "
                "human fatigue for an automation opportunity—attempting to offload an 80%-90% FPY broken "
                "workflow onto RPA before BIO-07 Enzyme eliminates root-cause defects and standardizes inputs."
            ),
            "prevalence_base_rate": (
                "High (~30%-40% of initial back-office automation proposals in immature operational "
                "environments), making DP-03 the primary quality firewall protecting OpsDigestion reliability."
            ),
            "alternative_explanations": [
                "A genuinely stable >= 95.0% FPY process whose BIO-07 Enzyme certification record was "
                "omitted or stale in IN-02 during packet assembly.",
                "A temporary upstream vendor outage depressed a single week's FPY below 95.0% despite an "
                "otherwise standardized SOP (still requires Enzyme re-verification before automating).",
            ],
            "discriminatory_evidence": (
                "Authoritative BIO-07 Enzyme certification flag (enzyme_bio07_approved) and verified "
                "first_pass_yield_pct against the hard 95.0% floor in IN-02, corroborated by Enzyme SOP "
                "revision logs."
            ),
            "counterexamples": (
                "An SOP holding enzyme_bio07_approved=True and first_pass_yield_pct >= 95.0% (with "
                "is_workforce_ticket_task=False) clears STG-02 as SOP_STABLE_FOR_AUTONOMIC_PIPELINE."
            ),
            "false_positive_risk": (
                "Low: routing an undocumented but healthy SOP back to BIO-07 Enzyme incurs only a brief "
                "standardization audit, whereas false-negative admission automates defects into production."
            ),
            "verification_required": (
                "Mandatory RM-02 / MET-02 / TCAP-02 stability gate at STP-04 (DEC-02, BR-02), verified by "
                "VER-02 (CHK-02) and regression-tested in TC-004 (BLOCKED_BROKEN_PROCESS_ROUTE_TO_ENZYME)."
            ),
        },
        {
            "pattern_id": "DP-04",
            "pattern": "Retry Storm / Exhausted Dead-Letter & Runaway Compute Cost Loop",
            "signals": [
                "Repeated arrival of already-completed idempotency_key values in IN-03 during webhook/timeout bursts",
                "IN-03 current_retry_count > max_retries indicating a persistent non-transient failure",
                "IN-04 consecutive_failures >= failure_threshold, calls_this_minute > rate_limit_per_min, or run_compute_cost_usd > cost_cap_usd",
                "IN-04 kill_switch_engaged == True from operator or ProtectorWatch emergency halt",
            ],
            "likely_meaning": (
                "Active distributed failure storm, poison-pill message, broken downstream API credential/"
                "schema, or misconfigured recursive webhook trigger threatening duplicate external side "
                "effects, partner API rate bans, or runaway overnight compute billing."
            ),
            "mechanism_of_formation": (
                "Triggered when a downstream service suffers sustained 5xx errors or rate-limiting (429), "
                "when a webhook consumer inadvertently re-triggers its own producer in a tight feedback "
                "loop, or when malformed payloads fail deterministically on every retry attempt without "
                "bounded dead-letter isolation."
            ),
            "prevalence_base_rate": (
                "Recurring operational hazard in distributed SaaS integrations (~5%-15% of active pipelines "
                "experience transient retry bursts monthly; ~1%-2% encounter poison-pill or cost-spike "
                "loops without hard circuit breakers)."
            ),
            "alternative_explanations": [
                "A brief single-retry transient network blip (current_retry_count == 1 <= max_retries) with "
                "unseen idempotency_key and all failure/rate/cost counters well below thresholds.",
                "Legitimate seasonal volume surge approaching rate_limit_per_min where failure count is zero "
                "(still demands strict rate-cap enforcement at STOP-04 until capacity is raised offline).",
            ],
            "discriminatory_evidence": (
                "Exact membership of idempotency_key in executed_keys, comparison of current_retry_count vs. "
                "max_retries (IN-03), and simultaneous four-predicate evaluation of kill_switch_engaged, "
                "consecutive_failures, calls_this_minute, and run_compute_cost_usd against caps (IN-04)."
            ),
            "counterexamples": (
                "An unseen idempotency_key with current_retry_count <= max_retries, kill_switch_engaged=False, "
                "consecutive_failures < failure_threshold, calls_this_minute <= rate_limit_per_min, and "
                "run_compute_cost_usd <= cost_cap_usd represents healthy closed-breaker autonomic operation."
            ),
            "false_positive_risk": (
                "Low-to-moderate if thresholds are set overly tight for legitimate peak traffic, but failing "
                "closed into STOP-03 dead-letter or STOP-04 open breaker protects financial caps and allows "
                "orderly MaintenanceMonitors replay once diagnosed."
            ),
            "verification_required": (
                "Mandatory RM-03/MET-03/TCAP-03 checks at STP-05..STP-06 (VER-03, TC-005, TC-006) plus "
                "RM-04/MET-04/TCAP-04 breaker checks at STP-07..STP-08 (VER-04, TC-007, TC-008)."
            ),
        },
        {
            "pattern_id": "DP-05",
            "pattern": "Silent Duplicate Side-Effect Leakage (Vanity Completion Masking Broken Idempotency)",
            "signals": [
                "IN-05 telemetry reports duplicate_actions > 0 (e.g., 1 duplicate out of 100 runs) while workflow_completion_rate_pct appears superficially healthy (99.0%-100.0%)",
                "Downstream ERP/billing/email reconciliation logs show two external mutations linked to one business event despite HTTP 200 success metrics",
                "Automation failure rate remains <= 1.0% while duplicate_action_rate_pct > 0.0%",
            ],
            "likely_meaning": (
                "Critical breach of the 0.0% duplicate-action invariant (Original Principle #18 / BEGS Vol "
                "XIV Sec 135): idempotency key derivation is non-deterministic, key storage suffered a race "
                "condition/eviction, or an external connector replayed an action outside TCAP-03 protection."
            ),
            "mechanism_of_formation": (
                "Occurs when a pipeline author computes idempotency keys from unstable timestamps instead of "
                "canonical business entity IDs, when concurrent workers execute without atomic key locking, "
                "or when dashboards highlight 100% completion percentages without enforcing a hard zero-"
                "duplicate vital override."
            ),
            "prevalence_base_rate": (
                "Rare under verified TCAP-03 key locking (~0.0% target), but historically one of the most "
                "destructive silent failure modes in production RPA because conventional uptime monitors "
                "report '100% GREEN' while customers receive duplicate charges or messages."
            ),
            "alternative_explanations": [
                "Intentional distinct business transactions occurring close together in time that were "
                "falsely flagged as duplicates by an imprecise downstream audit query (must still hold "
                "VITAL_RED until proven distinct via idempotency_key ledger audit).",
                "Test-harness replay events accidentally mixed into production telemetry counters.",
            ],
            "discriminatory_evidence": (
                "Exact IN-05 duplicate_actions counter and computed duplicate_action_rate_pct alongside "
                "SRT1/TCAP-03 idempotency_key execution logs comparing business event IDs against external "
                "mutation receipts."
            ),
            "counterexamples": (
                "A clean cycle with total_runs=200, succeeded_runs=200, duplicate_actions=0, and low "
                "compute cost per run (TC-010) proves genuine VITAL_GREEN autonomic integrity."
            ),
            "false_positive_risk": (
                "Minimal: forcing VITAL_RED on any duplicate_actions > 0 is an intentional zero-tolerance "
                "integrity invariant; investigating a suspected duplicate immediately prevents compounding "
                "financial or customer-trust damage."
            ),
            "verification_required": (
                "Mandatory RM-05 / MET-05 / TCAP-05 vital evaluation at STP-09..STP-10 (DEC-05), audited by "
                "VER-05 (CHK-05) and VER-06 (CHK-06), anchored in TC-009 (forced VITAL_RED on 1 duplicate) "
                "and TC-010 (clean VITAL_GREEN + 4-field SRT1 trace)."
            ),
        },
    ]

    # =========================================================================
    # 3. K-06.inputs — all 8 canonical fields per input (IN-01..IN-05)
    # =========================================================================
    mkh_secs["K-06"]["inputs"] = [
        {
            "input_id": "IN-01",
            "input_name": "IN-01: sandbox_and_deploy_context",
            "input_type": (
                "structured_object {workspace_id: str, requested_action: str, dry_run_passed: bool, "
                "touches_external_money_or_delete: bool, human_approved: bool}"
            ),
            "required_or_optional": "REQUIRED",
            "quality_requirement": (
                "Non-empty workspace_id matching an active BEGS tenant boundary; explicit normalized "
                "requested_action string; authoritative boolean flags for Vol X dry_run_passed, "
                "touches_external_money_or_delete impact classification, and signed human_approved status."
            ),
            "validation_rule": (
                "Reject blank/null workspace_id with STOP-01 (BLOCKED_MISSING_WORKSPACE); reject any "
                "requested_action in {RUN_HOST_SHELL, RUN_UNSANDBOXED_PYTHON, READ_RAW_CREDENTIALS, "
                "BYPASS_SANDBOX} with STOP-05 (BLOCKED_SANDBOX_OR_HOST_CODE_VIOLATION); reject any "
                "touches_external_money_or_delete == True lacking BOTH dry_run_passed == True AND "
                "human_approved == True with STOP-02 (TCAP-01 / DEC-01)."
            ),
            "semantic_meaning": (
                "Establishes the hard BEGS Vol XIII security isolation envelope and Vol X high-impact "
                "deployment sovereignty boundary before AutoFlux designs, dry-runs, or supervises any "
                "background operational workflow."
            ),
            "provenance_requirement": (
                "Workspace isolation attested by BIAS / BEGS tenant router; container sandbox status "
                "attested by BIO-21 Axon and ProtectorWatch; dry_run_passed linked to Vol X test report; "
                "human_approved linked to signed Human Owner authorization token."
            ),
            "uncertainty_and_failure": (
                "Zero ambiguity tolerance: missing workspace_id halts at STOP-01; missing or false "
                "dry_run_passed or human_approved on mutating scope fails closed at STOP-02; any prohibited "
                "host-code or raw-credential action halts instantaneously at STOP-05 and fires ESC-01 to "
                "ProtectorWatch (Aegis/Sentinel)."
            ),
        },
        {
            "input_id": "IN-02",
            "input_name": "IN-02: sop_stability_envelope",
            "input_type": (
                "structured_object {sop_id: str, enzyme_bio07_approved: bool, "
                "first_pass_yield_pct: float, is_workforce_ticket_task: bool}"
            ),
            "required_or_optional": "REQUIRED",
            "quality_requirement": (
                "Canonical non-empty sop_id; authoritative boolean enzyme_bio07_approved from BIO-07 "
                "Enzyme; empirically measured numeric first_pass_yield_pct in [0.0, 100.0]; explicit "
                "boolean is_workforce_ticket_task classification separating Lungs background pipelines "
                "from Muscular System workforce tickets."
            ),
            "validation_rule": (
                "If is_workforce_ticket_task == True -> immediately emit ROUTE_TO_BIO14_TENDON_MUSCLES "
                "(do not onboard to BIO-10); else if (not enzyme_bio07_approved) OR (first_pass_yield_pct "
                "< 95.0) -> emit BLOCKED_BROKEN_PROCESS_ROUTE_TO_ENZYME routing to BIO-07 Enzyme; else -> "
                "emit SOP_STABLE_FOR_AUTONOMIC_PIPELINE (TCAP-02 / DEC-02)."
            ),
            "semantic_meaning": (
                "Enforces both BIO-10 vs. BIO-14 organ disambiguation (MM-01) and Original Principle #20 "
                "'Never Automate a Broken Process' (MM-02), ensuring AutoFlux only automates standardized, "
                "high-yield background operational workflows."
            ),
            "provenance_requirement": (
                "SOP standardization approval and FPY measurement must originate from BIO-07 Enzyme "
                "(Process Optimization AI) verified SOP registry; workforce-vs-background routing tag "
                "originates from BIAS intake classification."
            ),
            "uncertainty_and_failure": (
                "Unapproved, unmeasured, or sub-95.0% FPY SOPs default fail-closed to "
                "BLOCKED_BROKEN_PROCESS_ROUTE_TO_ENZYME (BR-02 / RP-02); ambiguous Lungs vs. Muscles "
                "boundary tickets are never silently guessed and are escalated to Pulse for explicit "
                "BIO-10 vs. BIO-14 assignment."
            ),
        },
        {
            "input_id": "IN-03",
            "input_name": "IN-03: idempotent_retry_context",
            "input_type": (
                "structured_object {workflow_id: str, idempotency_key: str, "
                "executed_keys: set[str], current_retry_count: int, max_retries: int}"
            ),
            "required_or_optional": "REQUIRED",
            "quality_requirement": (
                "Canonical workflow_id; deterministic, non-empty idempotency_key stable across retries of "
                "the same logical event; authoritative executed_keys ledger snapshot; non-negative integer "
                "current_retry_count and positive bounded max_retries ceiling."
            ),
            "validation_rule": (
                "Reject missing/blank idempotency_key with STOP-04 (BLOCKED_MISSING_IDEMPOTENCY_KEY); if "
                "idempotency_key in executed_keys -> suppress execution cleanly returning execute=False, "
                "duplicate_prevented=True (DUPLICATE_ACTION_PREVENTED_IDEMPOTENT); if current_retry_count "
                "> max_retries -> halt execution and move cleanly to dead-letter with STOP-03 "
                "(MAX_RETRIES_EXCEEDED_DEAD_LETTER); else -> IDEMPOTENT_EXECUTION_CLEARED (TCAP-03 / DEC-03)."
            ),
            "semantic_meaning": (
                "Implements BEGS Vol XIV Sec 135 exactly-once external effect protection (MM-03) and "
                "bounded retry termination so network timeouts and webhook redeliveries produce 0.0% "
                "duplicate actions and zero infinite retry loops."
            ),
            "provenance_requirement": (
                "idempotency_key derived deterministically from upstream event/record identifier via "
                "BIO-23 Synapse connector envelope; executed_keys maintained in local harness ledger "
                "(or durable transactional key store once deployed in runtime)."
            ),
            "uncertainty_and_failure": (
                "Missing idempotency_key fails closed at STOP-04; ambiguous remote timeout outcomes are "
                "resolved strictly via executed_keys lookup rather than optimistic assumption; exhausted "
                "retries beyond max_retries route cleanly via BR-03 / STOP-03 / ESC-03 to "
                "MaintenanceMonitors dead-letter review."
            ),
        },
        {
            "input_id": "IN-04",
            "input_name": "IN-04: circuit_breaker_telemetry",
            "input_type": (
                "structured_object {workflow_id: str, consecutive_failures: int, failure_threshold: int, "
                "calls_this_minute: int, rate_limit_per_min: int, run_compute_cost_usd: float, "
                "cost_cap_usd: float, kill_switch_engaged: bool}"
            ),
            "required_or_optional": "REQUIRED",
            "quality_requirement": (
                "Real-time non-negative failure, call-rate, and USD compute-cost counters paired with "
                "finite positive thresholds (failure_threshold, rate_limit_per_min, cost_cap_usd) and "
                "authoritative boolean per-workflow kill_switch_engaged state."
            ),
            "validation_rule": (
                "Evaluate all four predicates concurrently without short-circuiting so every active breach "
                "is captured in trip_reasons[]: (1) kill_switch_engaged == True; (2) consecutive_failures "
                ">= failure_threshold; (3) calls_this_minute > rate_limit_per_min; (4) run_compute_cost_usd "
                "> cost_cap_usd. Any non-empty trip_reasons trips CIRCUIT_BREAKER_OPEN_HALT (STOP-04, "
                "workflow_paused=True) and alerts Pulse, MaintenanceMonitors, and ProtectorWatch (TCAP-04 / DEC-04)."
            ),
            "semantic_meaning": (
                "Operationalizes BEGS Vol XII circuit breakers, partner API rate protection, BEGS Vol XIV "
                "Sec 136 runaway-loop compute cost caps, and instant per-workflow kill-switch sovereignty "
                "(MM-04)."
            ),
            "provenance_requirement": (
                "Live failure and rate counters sourced from workflow supervisor / BIO-23 Synapse connector "
                "telemetry; compute caps aligned with BIO-09 Marrow budgets and BIO-21 Axon quotas; "
                "kill_switch_engaged controlled by Human Owner, Pulse, MaintenanceMonitors, or ProtectorWatch."
            ),
            "uncertainty_and_failure": (
                "Unreadable or missing kill-switch/cost-cap state fails closed (breaker OPEN, workflow "
                "paused at STOP-04); any tripped breaker immediately fires BR-04 / ESC-02 to Pulse, "
                "MaintenanceMonitors, and ProtectorWatch and requires explicit root-cause resolution and "
                "owner kill-switch reset before resuming."
            ),
        },
        {
            "input_id": "IN-05",
            "input_name": "IN-05: run_vital_summary",
            "input_type": (
                "structured_object {workflow_id: str, total_runs: int, succeeded_runs: int, "
                "duplicate_actions: int, total_compute_usd: float, hours_saved: float}"
            ),
            "required_or_optional": "OPTIONAL",
            "quality_requirement": (
                "Exact non-negative integer run and duplicate counters (0 <= succeeded_runs <= total_runs, "
                "duplicate_actions >= 0), exact non-negative USD compute spend, and empirically calibrated "
                "hours_saved estimate for Efficiency Catalysts and Trimline (BIO-19)."
            ),
            "validation_rule": (
                "When supplied at cycle close, compute exact 2-decimal completion_pct and failure_pct "
                "(guarding total_runs == 0 cleanly with 0.0% without divide-by-zero), 4-decimal "
                "duplicate_action_rate_pct and compute_cost_per_run_usd; grade VITAL_RED unconditionally "
                "if duplicate_actions > 0 OR failure_pct > 5.0%, VITAL_AMBER if failure_pct > 1.0%, else "
                "VITAL_GREEN; populate all 4 SRT1 REASONING trace fields (TCAP-05 / DEC-05)."
            ),
            "semantic_meaning": (
                "Supplies BEGS Vol XII automation vital signs and Phase-5 SRT1 regenerative operational "
                "memory, enforcing zero tolerance for silent duplicate side effects (DP-05) while tracking "
                "compute efficiency and hours saved."
            ),
            "provenance_requirement": (
                "Aggregated strictly from verified cycle execution logs, TCAP-03 idempotency deduplication "
                "ledgers, and connector billing receipts—never fabricated or estimated when runs are zero."
            ),
            "uncertainty_and_failure": (
                "When omitted (e.g., on an early STG-01/STG-02 halt or pre-run design check), STG-05 skips "
                "cleanly and emits the lawful halt/routing verdict; when total_runs == 0, all percentages "
                "and cost/run evaluate cleanly to 0.0 without arithmetic exception; any duplicate_actions > "
                "0 forces VITAL_RED and fires ESC-03."
            ),
        },
    ]

    # =========================================================================
    # 4. K-07.stages — all 16 canonical fields per stage (STG-01..STG-07)
    # =========================================================================
    mkh_secs["K-07"]["stages"] = [
        {
            "stage_id": "STG-01",
            "name": "Vol XIII Sandbox Isolation & Vol X Dry-Run / Approval Screen",
            "objective": (
                "Enforce workspace tenant isolation (STOP-01), unconditionally block arbitrary host shell "
                "commands, unsandboxed hosted run_python, raw credential reads, or sandbox bypass attempts "
                "(STOP-05), and verify dual-key Vol X dry-run + explicit human approval before any "
                "automation touching external customers, money, or irreversible deletions proceeds (STOP-02)."
            ),
            "inputs": ["IN-01 (sandbox_and_deploy_context)"],
            "operation": (
                "Execute STP-01 and STP-02 via TCAP-01 (check_sandbox_and_deploy_boundary): validate "
                "non-empty workspace_id, normalize requested_action against PROHIBITED_HOST_ACTIONS, "
                "evaluate touches_external_money_or_delete against dry_run_passed AND human_approved, "
                "and emit ART-01 (Sandbox & Vol X Dry-Run Clearance) or halt fail-closed."
            ),
            "methodology": "MET-01 (Vol XIII Sandbox Isolation & Vol X Dry-Run Gate Method)",
            "decision_points": ["DEC-01"],
            "output": "ART-01 (Sandbox & Vol X Dry-Run Clearance) or lawful STOP-01/STOP-02/STOP-05 halt",
            "verification": "VER-01 (CHK-01): 100% host-code/raw-credential actions blocked at STOP-05; 100% untested/unapproved mutating deploys blocked at STOP-02.",
            "failure_route": "BR-01 -> RP-01 immediate fail-closed halt at STOP-01/STOP-02/STOP-05 + ESC-01 security escalation to ProtectorWatch (Aegis/Sentinel) on any STOP-05 violation.",
            "governing_principle": (
                "DP-P1 (Zero Unsandboxed Code / Raw Secrets) & DP-P2 (Dry-Run + Human Approval on "
                "High-Impact Workflows) — BEGS Vol X & Vol XIII Sec 123/126."
            ),
            "theory_of_action": (
                "Security and deployment sovereignty must act as an impassable front-door epithelial "
                "barrier: intercepting host escapes and untested destructive mutations before any "
                "downstream intake or connector logic executes reduces exploit blast radius to zero."
            ),
            "reason_for_sequence": (
                "Must execute strictly first (before STG-02..STG-07) so adversarial payloads, missing "
                "workspaces, or unapproved destructive deploys can never reach SOP evaluation, key "
                "ledgers, or runtime executors."
            ),
            "observable_intermediate_state": (
                "ART-01 stamped with workspace_id, allowed=True/False, stop_code (None | STOP-01 | "
                "STOP-02 | STOP-05), and status (SANDBOX_AND_DEPLOY_CLEARED vs. exact block reason)."
            ),
            "adaptation_trigger": (
                "Re-enter STG-01 only when missing workspace_id is supplied, prohibited host action is "
                "replaced by a container-isolated scoped connector, or both Vol X dry_run_passed and "
                "signed human_approved tokens are attached."
            ),
            "learning_signal": (
                "Frequency and vector taxonomy of STOP-05 host-code probes and STOP-02 skipped-dry-run "
                "attempts logged offline in C-26 for ProtectorWatch hardening."
            ),
        },
        {
            "stage_id": "STG-02",
            "name": "BIO-10/14 Disambiguation & BIO-07 Enzyme Stability Gate",
            "objective": (
                "Guarantee crisp Bionetiks organ separation by routing 100% of workforce-facing ticket "
                "and deliverable tasks to BIO-14 Tendon (Muscular System), and enforce Original Principle "
                "#20 ('Never Automate a Broken Process') by blocking any SOP lacking BIO-07 Enzyme "
                "approval or >= 95.0% First-Pass Yield."
            ),
            "inputs": ["ART-01", "IN-02 (sop_stability_envelope)"],
            "operation": (
                "Execute STP-03 and STP-04 via TCAP-02 (verify_enzyme_sop_stability_gate): test "
                "is_workforce_ticket_task first for BIO-14 routing, then verify conjunctive "
                "(enzyme_bio07_approved == True AND first_pass_yield_pct >= 95.0), producing ART-02 "
                "or a clean typed cross-organ handoff."
            ),
            "methodology": "MET-02 (BIO-10/14 Disambiguation & BIO-07 Enzyme SOP Stability Method)",
            "decision_points": ["DEC-02"],
            "output": "ART-02 (Organ Disambiguation & Enzyme Stability Clearance) or clean BIO-14/BIO-07 routing payload",
            "verification": "VER-02 (CHK-02): Zero workforce tickets admitted into BIO-10; zero unapproved or < 95.0% FPY workflows cleared.",
            "failure_route": "BR-02 -> RP-02 clean handoff to BIO-14 Tendon (ROUTE_TO_BIO14_TENDON_MUSCLES) or BIO-07 Enzyme (BLOCKED_BROKEN_PROCESS_ROUTE_TO_ENZYME) without deploying automation.",
            "governing_principle": (
                "DP-P3 (Clean BIO-10 vs. BIO-14 Disambiguation) & DP-P4 (Never Automate Chaos — "
                "Original Principle #20)."
            ),
            "theory_of_action": (
                "Automating a chaotic process amplifies rework at machine speed, while absorbing "
                "workforce tickets into background RPA corrupts Muscular System accountability; gating "
                "both upstream prevents defective pipelines from ever entering production."
            ),
            "reason_for_sequence": (
                "Must immediately follow STG-01 sandbox clearance and strictly precede STG-03 idempotency "
                "and STG-04 runtime supervision so AutoFlux never provisions keys, rate caps, or compute "
                "for misrouted or unstable workflows."
            ),
            "observable_intermediate_state": (
                "ART-02 recording sop_id, cleared=True/False, exact rounded first_pass_yield_pct, and "
                "status (SOP_STABLE_FOR_AUTONOMIC_PIPELINE | ROUTE_TO_BIO14_TENDON_MUSCLES | "
                "BLOCKED_BROKEN_PROCESS_ROUTE_TO_ENZYME)."
            ),
            "adaptation_trigger": (
                "Re-evaluate STG-02 when BIO-07 Enzyme issues a revised >= 95.0% FPY certification for a "
                "remediated SOP, or when Pulse splits a hybrid workflow into a pure BIO-10 background "
                "sync segment."
            ),
            "learning_signal": (
                "Ratio of intake packets routed to BIO-14 Tendon vs. returned to BIO-07 Enzyme logged "
                "offline in C-26 to calibrate BIAS routing accuracy and upstream SOP readiness."
            ),
        },
        {
            "stage_id": "STG-03",
            "name": "Vol XIV Sec 135 Idempotency & Bounded Dead-Letter Enforcement",
            "objective": (
                "Guarantee 0.0% duplicate external side effects across distributed retries and webhook "
                "redeliveries via mandatory deterministic idempotency keys, and move invocations exceeding "
                "max_retries cleanly into a dead-letter queue for MaintenanceMonitors."
            ),
            "inputs": ["ART-02", "IN-03 (idempotent_retry_context)"],
            "operation": (
                "Execute STP-05 and STP-06 via TCAP-03 (enforce_idempotent_retry_execution): block "
                "missing/blank idempotency_key at STOP-04, return cached no-op (duplicate_prevented=True) "
                "for any key in executed_keys, route current_retry_count > max_retries to STOP-03 dead-"
                "letter, and emit ART-03."
            ),
            "methodology": "MET-03 (Vol XIV Sec 135 Chaos/Retry Idempotency & Dead-Letter Method)",
            "decision_points": ["DEC-03"],
            "output": "ART-03 (Sec 135 Idempotency & Dead-Letter Verdict)",
            "verification": "VER-03 (CHK-03): Seen keys always return execute=False with duplicate_prevented=True; exhausted retries strictly hit STOP-03 dead-letter.",
            "failure_route": "BR-03 -> RP-03 suppress duplicate key cleanly or move exhausted retries to STOP-03 dead-letter + ESC-03 alert to MaintenanceMonitors & Human Owner; missing key halts at STOP-04.",
            "governing_principle": (
                "DP-P5 (0.0% Duplicate Actions — Original Principle #18 & BEGS Vol XIV Sec 135 "
                "Chaos/Retry Idempotency)."
            ),
            "theory_of_action": (
                "Under unreliable network transport, exact-once external semantics can only be achieved "
                "by pairing deterministic pre-execution key deduplication with a finite retry ceiling "
                "feeding an auditable dead-letter queue."
            ),
            "reason_for_sequence": (
                "Must run after STG-02 workflow legitimacy is established and before STG-04 live dispatch "
                "so duplicate retries are converted into zero-cost cached no-ops and poison-pill jobs "
                "dead-letter before wasting API calls or distorting circuit-breaker counters."
            ),
            "observable_intermediate_state": (
                "ART-03 capturing workflow_id, idempotency_key, execute=True/False, duplicate_prevented, "
                "stop_code (None | STOP-03 | STOP-04), and status (IDEMPOTENT_EXECUTION_CLEARED | "
                "DUPLICATE_ACTION_PREVENTED_IDEMPOTENT | MAX_RETRIES_EXCEEDED_DEAD_LETTER | "
                "BLOCKED_MISSING_IDEMPOTENCY_KEY)."
            ),
            "adaptation_trigger": (
                "Re-enter STG-03 with a newly derived unseen idempotency_key for the next logical cycle "
                "or upon authorized MaintenanceMonitors dead-letter replay after root-cause remediation."
            ),
            "learning_signal": (
                "Duplicate-prevention counts and dead-letter root-cause clusters recorded into SRT1 and "
                "C-26 to tune retry backoff policies and expose flaky external connectors to BIO-23 Synapse."
            ),
        },
        {
            "stage_id": "STG-04",
            "name": "Vol XII/Sec 136 Circuit-Breaker, Cost-Cap & Kill-Switch Check",
            "objective": (
                "Evaluate per-workflow kill-switch state, consecutive failures vs. threshold, API calls "
                "per minute vs. rate ceiling, and run compute cost vs. cost cap on every tick, tripping "
                "an instantaneous STOP-04 circuit-breaker halt on any single or compound breach."
            ),
            "inputs": ["ART-03", "IN-04 (circuit_breaker_telemetry)"],
            "operation": (
                "Execute STP-07 and STP-08 via TCAP-04 (evaluate_circuit_breaker_and_cost_cap): test all "
                "four containment predicates concurrently to accumulate complete trip_reasons[], open the "
                "breaker immediately at STOP-04 with workflow_paused=True on any breach, emit alerts to "
                "Pulse, MaintenanceMonitors, and ProtectorWatch, and produce ART-04."
            ),
            "methodology": "MET-04 (Vol XII Circuit-Breaker, Sec 136 Cost-Cap & Kill-Switch Method)",
            "decision_points": ["DEC-04"],
            "output": "ART-04 (Vol XII/Sec 136 Circuit-Breaker State)",
            "verification": "VER-04 (CHK-04): Any engaged kill switch, failure threshold hit, rate breach, or cost-cap breach opens breaker instantaneously at STOP-04 with full alert_organs list.",
            "failure_route": "BR-04 -> RP-04 instantaneous STOP-04 CIRCUIT_BREAKER_OPEN_HALT + ESC-02 simultaneous alert to Pulse, MaintenanceMonitors, and ProtectorWatch.",
            "governing_principle": (
                "DP-P6 (Instant Circuit Breakers & Cost Caps — BEGS Vol XII & Vol XIV Sec 136 "
                "Runaway-Loop Containment)."
            ),
            "theory_of_action": (
                "Unchecked autonomic retry or recursive trigger loops scale linearly into partner rate "
                "bans and exponential cloud/LLM bills; evaluating all four hard stop predicates prior to "
                "every dispatch caps blast radius to a single bounded run."
            ),
            "reason_for_sequence": (
                "Executes directly after STG-03 idempotency admission as the final live containment gate "
                "prior to cycle completion and STG-05 vital grading, ensuring runaway cost or kill-switch "
                "signals immediately preempt execution."
            ),
            "observable_intermediate_state": (
                "ART-04 recording workflow_id, breaker_state (CIRCUIT_BREAKER_CLOSED_HEALTHY | "
                "CIRCUIT_BREAKER_OPEN_HALT), workflow_paused, stop_code (None | STOP-04), complete "
                "trip_reasons[], and alert_organs[]."
            ),
            "adaptation_trigger": (
                "Breaker remains latched OPEN until root cause is resolved, dead-letter backlog is "
                "triaged by MaintenanceMonitors, and the Human Owner explicitly resets the workflow "
                "kill switch or updates offline caps in C-26."
            ),
            "learning_signal": (
                "Exact breaker trip reasons (failure burst vs. rate spike vs. cost cap vs. manual kill "
                "switch) logged in SRT1 and C-26 to inform BIO-09 Marrow budget sizing and BIO-21 Axon "
                "rate-limit tuning."
            ),
        },
        {
            "stage_id": "STG-05",
            "name": "Exact Automation Vital Grading (0.0% Duplicate Invariant)",
            "objective": (
                "Calculate exact Workflow Completion %, Automation Failure %, Duplicate Action %, Compute "
                "Cost per Run (USD), and Hours Saved, enforcing an unyielding zero-tolerance rule where "
                "even a single duplicate external action (duplicate_actions > 0) forces VITAL_RED."
            ),
            "inputs": ["ART-04", "IN-05 (run_vital_summary)"],
            "operation": (
                "Execute STP-09 and STP-10 via TCAP-05 (compute_automation_vitals_and_srt1_trace): compute "
                "zero-safe exact ratios (2-decimal completion/failure %, 4-decimal duplicate % and "
                "cost/run), apply deterministic RED/AMBER/GREEN thresholds, build the 4-field SRT1 "
                "REASONING trace draft, and emit ART-05."
            ),
            "methodology": "MET-05 (Automation Vital Telemetry (0.0% Duplicate Law) & SRT1 Continuity Method)",
            "decision_points": ["DEC-05"],
            "output": "ART-05 (Automation Vital Scorecard)",
            "verification": "VER-05 (CHK-05): Exact arithmetic with zero divide-by-zero; duplicate_actions > 0 or failure_pct > 5.0% unconditionally graded VITAL_RED.",
            "failure_route": "BR-05 -> RP-05 override vanity GREEN grades to VITAL_RED immediately and fire ESC-03 alert to MaintenanceMonitors & Human Owner on any duplicate_actions > 0.",
            "governing_principle": (
                "DP-P5 (0.0% Duplicate Target) & BEGS Vol XII Automation Vital Integrity (Original "
                "Principles #13 & #18)."
            ),
            "theory_of_action": (
                "Traditional RPA uptime dashboards hide catastrophic data corruption behind '99.9% "
                "success' metrics; coupling exact arithmetic with a zero-duplicate VITAL_RED override "
                "guarantees silent side-effect leakage (DP-05) cannot masquerade as healthy operation."
            ),
            "reason_for_sequence": (
                "Follows STG-04 execution/containment and precedes STG-06 reflexive verification so all "
                "numeric vitals and vital grades undergo independent VER-05 reconciliation prior to "
                "executive release."
            ),
            "observable_intermediate_state": (
                "ART-05 containing workflow_completion_rate_pct, automation_failure_rate_pct, "
                "duplicate_action_rate_pct, compute_cost_per_run_usd, hours_saved, "
                "automation_vital_status (VITAL_GREEN | VITAL_AMBER | VITAL_RED), and draft "
                "srt1_reasoning_trace."
            ),
            "adaptation_trigger": (
                "Triggered at every scheduled cycle close, after any dead-letter burst, or when a "
                "remediated pipeline completes a post-incident verification window."
            ),
            "learning_signal": (
                "Compute cost/run trends and hours_saved deltas routed to Efficiency Catalysts and "
                "BIO-19 Trimline; any VITAL_AMBER/VITAL_RED shift triggers root-cause analysis in C-26."
            ),
        },
        {
            "stage_id": "STG-06",
            "name": "Reflexive Verification (VER-01..VER-06) & Bounded Repair",
            "objective": (
                "Run all six independent cognitive and operational verification checks (VER-01..VER-06) "
                "across ART-01..ART-05 and execute strictly bounded repair paths (RP-01..RP-05, max 2 "
                "loops) for recoverable telemetry/formatting defects while preserving hard fail-closed halts."
            ),
            "inputs": ["ART-01", "ART-02", "ART-03", "ART-04", "ART-05"],
            "operation": (
                "Execute STP-11 and STP-12: verify sandbox/dry-run compliance (VER-01), organ "
                "disambiguation & Enzyme >= 95% FPY (VER-02), idempotency & dead-letter bounds (VER-03), "
                "circuit-breaker/cost-cap reflex (VER-04), exact vital arithmetic & zero-duplicate RED "
                "rule (VER-05), and 4-field SRT1 trace completeness (VER-06); emit ART-06."
            ),
            "methodology": "MET-05 (Reflexive Verification & Bounded Repair Audit)",
            "decision_points": ["DEC-07"],
            "output": "ART-06 (Reflexive Verification Audit Log)",
            "verification": "VER-01..VER-06 PASS cleanly (zero unverified artifacts may enter STG-07).",
            "failure_route": "BR-05 -> RP-01..RP-05 bounded repair (max 2 loops); persistent defect after 2 loops halts at STOP-03 and fires ESC-04.",
            "governing_principle": (
                "Fail-Closed Verification Integrity & Bounded Recovery (BEGS Vol XII + Original "
                "Principle #13)."
            ),
            "theory_of_action": (
                "An independent pre-release reflexive audit catches cross-stage drift—such as a dropped "
                "SRT1 field or mismatched completion/failure sum—before telemetry reaches Pulse or SRT1, "
                "while capping repair loops at 2 prevents meta-level infinite self-repair."
            ),
            "reason_for_sequence": (
                "Must sit directly between STG-05 artifact synthesis and STG-07 external release/SRT1 "
                "checkpointing so no unverified brief or corrupted telemetry can escape."
            ),
            "observable_intermediate_state": (
                "ART-06 audit table listing PASS/FAIL for VER-01..VER-06, repair_loop_count (0..2), "
                "and explicit release clearance (PASS_RELEASE | ROLLBACK_REPAIR | ESCALATE_DEFECT)."
            ),
            "adaptation_trigger": (
                "Triggered automatically on every cycle before STG-07; re-invoked once per RP-01..RP-05 "
                "bounded repair iteration (up to 2 total)."
            ),
            "learning_signal": (
                "Any recurring VER-01..VER-06 defect requiring RP-01..RP-05 repair is logged in C-26 to "
                "harden upstream stage logic in offline revisions."
            ),
        },
        {
            "stage_id": "STG-07",
            "name": "Autonomic Pipeline Brief Release & SRT1 Telemetry Checkpoint",
            "objective": (
                "Assemble and release the 7-section FINAL-ART-01 Verified Autonomic Pipeline & Circuit-"
                "Breaker Brief with appropriate Vol IX cross-organ notifications, and persist the complete "
                "4-field SRT1 operational memory trace (hypothesis, evidence, alternatives_considered, "
                "decision_rationale)."
            ),
            "inputs": ["ART-01", "ART-02", "ART-03", "ART-04", "ART-05", "ART-06"],
            "operation": (
                "Execute STP-13 and STP-14: determine Vol IX partner distribution via DEC-06 (routine "
                "telemetry to Pulse/Trimline/Efficiency Catalysts; routing handoffs to BIO-14/BIO-07; "
                "alerts to Pulse/MaintenanceMonitors/ProtectorWatch), compile FINAL-ART-01 with L0 "
                "honesty banner, and checkpoint verified telemetry + 4-field SRT1 trace."
            ),
            "methodology": "MET-05 (Automation Vital Telemetry & SRT1 Continuity Method)",
            "decision_points": ["DEC-06", "DEC-07"],
            "output": "FINAL-ART-01 (Verified Autonomic Pipeline & Circuit-Breaker Brief) + SRT1 Telemetry Checkpoint",
            "verification": "VER-06 (CHK-06): All 7 FINAL-ART-01 sections populated, governance banner intact, and all 4 SRT1 REASONING fields non-empty.",
            "failure_route": "Incomplete SRT1 trace or missing FINAL-ART-01 section -> RP-05 repair (max 2 loops), else STOP-03 + ESC-04.",
            "governing_principle": (
                "BEGS Phase-5 Regenerative Feedback, Vol IX Typed Signaling & Strict Non-Certification "
                "Honesty."
            ),
            "theory_of_action": (
                "Closing every autonomic cycle with structured cross-organ telemetry and a 4-field SRT1 "
                "reasoning checkpoint preserves longitudinal reliability memory without ever permitting "
                "unsupervised runtime self-modification."
            ),
            "reason_for_sequence": (
                "Strictly final stage executed only after VER-01..VER-06 pass in STG-06 (or when "
                "packaging a lawful STOP/routing disposition for audit continuity)."
            ),
            "observable_intermediate_state": (
                "Completed FINAL-ART-01 carrying CONTAINER_SANDBOX_ONLY, hosted run_python disabled, "
                "kill switch armed, and NOT_CERTIFIED L0 banner, paired with verified SRT1 checkpoint ID."
            ),
            "adaptation_trigger": (
                "Invoked upon STG-06 PASS_RELEASE or upon packaging any lawful STOP-01..STOP-05 / "
                "BIO-14 / BIO-07 handoff disposition for executive visibility."
            ),
            "learning_signal": (
                "Longitudinal duplicate-prevention totals, compute cost/run trajectories, hours saved, "
                "and breaker/dead-letter root causes preserved in SRT1 for offline Founder-reviewed "
                "calibration in C-26."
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
            "operation": (
                "Validate non-empty workspace_id tenant isolation (STOP-01) and screen normalized "
                "requested_action against PROHIBITED_HOST_ACTIONS (RUN_HOST_SHELL, RUN_UNSANDBOXED_PYTHON, "
                "READ_RAW_CREDENTIALS, BYPASS_SANDBOX) to halt any sandbox-escape or raw-secret attempt "
                "instantaneously at STOP-05."
            ),
            "required_input": "IN-01 (sandbox_and_deploy_context: workspace_id, requested_action)",
            "method_or_methodology": "MET-01 (Vol XIII Sandbox Isolation & Vol X Dry-Run Gate Method)",
            "responsible_capability": "TCAP-01 (check_sandbox_and_deploy_boundary) + SKL-01 + RM-01",
            "expected_output": "Workspace-isolated, sandbox-safe clearance token or immediate STOP-01 / STOP-05 block record",
            "completion_condition": (
                "workspace_id is verified non-empty AND requested_action.upper().strip() is confirmed "
                "outside PROHIBITED_HOST_ACTIONS (or lawful STOP-01/STOP-05 halt emitted cleanly)."
            ),
            "executable_step_logic": (
                "IF not workspace_id or not str(workspace_id).strip(): RETURN {allowed: False, "
                "stop_code: 'STOP-01', status: 'BLOCKED_MISSING_WORKSPACE'}; "
                "action_upper = (requested_action or '').upper().strip(); "
                "IF action_upper in PROHIBITED_HOST_ACTIONS: RETURN {allowed: False, stop_code: 'STOP-05', "
                "status: 'BLOCKED_SANDBOX_OR_HOST_CODE_VIOLATION', blocked_action: action_upper}."
            ),
            "rationale": (
                "Implements DP-P1 and HEU-01: eliminates server-escape vulnerabilities, hosted run_python "
                "abuses, and raw credential exfiltration before any downstream step touches the payload."
            ),
            "invariants": [
                "Zero arbitrary host shell or unsandboxed Python ever clears STP-01 (TC-001).",
                "Zero raw credentials are ever read or embedded in workflow state (BEGS Vol XIII Sec 123/126).",
                "Blank or whitespace-only workspace_id always fails closed at STOP-01.",
            ],
            "allowed_adaptations": (
                "Case-insensitive and whitespace-trimmed normalization of requested_action is permitted; "
                "relaxing or bypassing PROHIBITED_HOST_ACTIONS is strictly prohibited."
            ),
            "error_recovery": "RP-01 enforces immediate fail-closed STOP-01/STOP-05 halt; zero retries permitted on host-code violations.",
            "exception_branches": [
                "BR-01 -> STOP-01 (missing workspace_id)",
                "BR-01 -> STOP-05 + ESC-01 immediate security alert to ProtectorWatch (Aegis/Sentinel)",
            ],
        },
        {
            "step_id": "STP-02",
            "stage_ref": "STG-01",
            "operation": (
                "Verify Vol X dry_run_passed == True AND human_approved == True for every workflow "
                "flagged with touches_external_money_or_delete == True; halt at STOP-02 if either proof "
                "is absent, else emit ART-01 (SANDBOX_AND_DEPLOY_CLEARED)."
            ),
            "required_input": "STP-01 sandbox clearance + IN-01 (dry_run_passed, touches_external_money_or_delete, human_approved)",
            "method_or_methodology": "MET-01 (Vol XIII Sandbox Isolation & Vol X Dry-Run Gate Method)",
            "responsible_capability": "TCAP-01 (check_sandbox_and_deploy_boundary) + SKL-01 + RM-01",
            "expected_output": "ART-01 (Sandbox & Vol X Dry-Run Clearance) or STOP-02 block record",
            "completion_condition": (
                "Either touches_external_money_or_delete is False OR both dry_run_passed and "
                "human_approved are True, producing stamped ART-01 (or lawful STOP-02 halt)."
            ),
            "executable_step_logic": (
                "IF touches_external_money_or_delete and (not human_approved or not dry_run_passed): "
                "RETURN {allowed: False, stop_code: 'STOP-02', status: 'BLOCKED_UNAPPROVED_OR_UNTESTED_"
                "MUTATING_WORKFLOW', dry_run_passed: dry_run_passed, human_approved: human_approved}; "
                "ELSE: EMIT ART-01 {allowed: True, stop_code: None, status: 'SANDBOX_AND_DEPLOY_CLEARED', "
                "workspace_id: workspace_id}."
            ),
            "rationale": (
                "Implements DP-P2 and BEGS Vol X: enforces dual-key human + dry-run sovereignty over all "
                "external customer communications, financial transactions, and irreversible record deletions."
            ),
            "invariants": [
                "Both dry_run_passed AND human_approved are strictly conjunctive for mutating scope (TC-002).",
                "A passing dry-run alone never substitutes for explicit human sign-off, and human sign-off alone never waives Vol X dry-run testing.",
            ],
            "allowed_adaptations": (
                "Read-only staging dry-runs with touches_external_money_or_delete=False may proceed "
                "under L2 design authority without production mutating sign-off."
            ),
            "error_recovery": "RP-01 holds deployment at STOP-02 cleanly until Vol X dry-run passes and Human Owner sign-off is attached.",
            "exception_branches": [
                "BR-01 -> STOP-02 (BLOCKED_UNAPPROVED_OR_UNTESTED_MUTATING_WORKFLOW) + DEC-01 escalation",
            ],
        },
        {
            "step_id": "STP-03",
            "stage_ref": "STG-02",
            "operation": (
                "Inspect IN-02 (is_workforce_ticket_task) to enforce BIO-10 (Lungs / Background Ops "
                "Pipelines) vs. BIO-14 Tendon (Muscular System / Workforce Task & Ticket Automation) "
                "disambiguation, routing any workforce-facing ticket task cleanly to BIO-14 Tendon."
            ),
            "required_input": "ART-01 + IN-02 (sop_id, is_workforce_ticket_task)",
            "method_or_methodology": "MET-02 (BIO-10/14 Disambiguation & BIO-07 Enzyme SOP Stability Method)",
            "responsible_capability": "TCAP-02 (verify_enzyme_sop_stability_gate) + SKL-02 + RM-02",
            "expected_output": "Confirmed BIO-10 background-pipeline ownership or typed BIO-14 Tendon routing handoff",
            "completion_condition": (
                "is_workforce_ticket_task evaluated deterministically: False admits to STP-04; True "
                "emits ROUTE_TO_BIO14_TENDON_MUSCLES and exits onboarding cleanly."
            ),
            "executable_step_logic": (
                "IF is_workforce_ticket_task: RETURN {cleared: False, status: 'ROUTE_TO_BIO14_TENDON_"
                "MUSCLES', sop_id: sop_id, route_to: 'BIO-14 Tendon (Muscular System — Workforce Task "
                "Automation)'}; ELSE: ADVANCE to STP-04."
            ),
            "rationale": (
                "Implements MM-01, DP-P3, and HEU-02: prevents duplicate organ authority and conflicting "
                "ticket mutations between Lungs autonomic pipelines and Muscular workforce orchestration."
            ),
            "invariants": [
                "100% of workforce-facing ticket/deliverable tasks route to BIO-14 Tendon even if Enzyme-approved at >= 95% FPY (TC-003).",
                "Zero workforce ticket workflows are onboarded as headless BIO-10 cron jobs.",
            ],
            "allowed_adaptations": (
                "Composite workflows containing both a headless background data sync and human ticket "
                "routing may be decomposed with Pulse approval so BIO-10 owns only the headless sync."
            ),
            "error_recovery": "RP-02 emits clean Vol IX handoff to BIO-14 Tendon without provisioning any BIO-10 schedule or connector grant.",
            "exception_branches": [
                "BR-02 -> ROUTE_TO_BIO14_TENDON_MUSCLES clean cross-organ handoff",
            ],
        },
        {
            "step_id": "STP-04",
            "stage_ref": "STG-02",
            "operation": (
                "Verify BIO-07 Enzyme standardization approval (enzyme_bio07_approved == True) AND "
                "measured First-Pass Yield >= 95.0% (first_pass_yield_pct >= 95.0); block unverified or "
                "chaotic processes back to BIO-07 Enzyme, else emit ART-02."
            ),
            "required_input": "STP-03 organ clearance + IN-02 (sop_id, enzyme_bio07_approved, first_pass_yield_pct)",
            "method_or_methodology": "MET-02 (BIO-10/14 Disambiguation & BIO-07 Enzyme SOP Stability Method)",
            "responsible_capability": "TCAP-02 (verify_enzyme_sop_stability_gate) + SKL-02 + RM-02",
            "expected_output": "ART-02 (SOP_STABLE_FOR_AUTONOMIC_PIPELINE) or BIO-07 Enzyme return payload",
            "completion_condition": (
                "Both enzyme_bio07_approved == True and first_pass_yield_pct >= 95.0 verified to emit "
                "ART-02 (or lawful BLOCKED_BROKEN_PROCESS_ROUTE_TO_ENZYME handoff emitted)."
            ),
            "executable_step_logic": (
                "IF (not enzyme_bio07_approved) or (first_pass_yield_pct < 95.0): RETURN {cleared: False, "
                "status: 'BLOCKED_BROKEN_PROCESS_ROUTE_TO_ENZYME', sop_id: sop_id, first_pass_yield_pct: "
                "round(first_pass_yield_pct, 2), route_to: 'BIO-07 Enzyme'}; ELSE: EMIT ART-02 {cleared: "
                "True, status: 'SOP_STABLE_FOR_AUTONOMIC_PIPELINE', sop_id: sop_id, first_pass_yield_pct: "
                "round(first_pass_yield_pct, 2)}."
            ),
            "rationale": (
                "Implements MM-02, DP-P4, and Original Principle #20: refuses to multiply chaotic < 95% "
                "FPY operational defects at robotic velocity."
            ),
            "invariants": [
                "Never automate a workflow with enzyme_bio07_approved=False or FPY < 95.0% (TC-004).",
                "FPY is rounded deterministically to 2 decimals for audit provenance.",
            ],
            "allowed_adaptations": (
                "Higher mission-specific FPY thresholds (e.g., >= 99.0% for financial ledger syncs) may "
                "be enforced stricter than 95.0%, never looser."
            ),
            "error_recovery": "RP-02 routes broken SOP back to BIO-07 Enzyme with exact measured FPY and blocks automation deployment.",
            "exception_branches": [
                "BR-02 -> BLOCKED_BROKEN_PROCESS_ROUTE_TO_ENZYME handoff to BIO-07 Enzyme",
            ],
        },
        {
            "step_id": "STP-05",
            "stage_ref": "STG-03",
            "operation": (
                "Require a non-empty deterministic idempotency_key (halting at STOP-04 if absent) and "
                "check membership against executed_keys to suppress already-completed invocations cleanly "
                "with execute=False and duplicate_prevented=True (0.0% duplicate external actions)."
            ),
            "required_input": "ART-02 + IN-03 (workflow_id, idempotency_key, executed_keys)",
            "method_or_methodology": "MET-03 (Vol XIV Sec 135 Chaos/Retry Idempotency & Dead-Letter Method)",
            "responsible_capability": "TCAP-03 (enforce_idempotent_retry_execution) + SKL-03 + RM-03",
            "expected_output": "Idempotency clearance for unseen key, cached no-op suppression record, or STOP-04 block",
            "completion_condition": (
                "idempotency_key verified non-empty and checked against executed_keys deterministically, "
                "either suppressing duplicate cleanly or advancing unseen key to STP-06."
            ),
            "executable_step_logic": (
                "IF not idempotency_key or not str(idempotency_key).strip(): RETURN {execute: False, "
                "stop_code: 'STOP-04', status: 'BLOCKED_MISSING_IDEMPOTENCY_KEY', duplicate_prevented: "
                "False}; IF idempotency_key in executed_keys: RETURN {execute: False, stop_code: None, "
                "status: 'DUPLICATE_ACTION_PREVENTED_IDEMPOTENT', idempotency_key: idempotency_key, "
                "duplicate_prevented: True}; ELSE: ADVANCE to STP-06."
            ),
            "rationale": (
                "Implements MM-03, DP-P5, HEU-03, and BEGS Vol XIV Sec 135: resolves ambiguous HTTP 504 "
                "timeout retries safely with zero duplicate external mutations."
            ),
            "invariants": [
                "Every executed invocation must carry a non-empty deterministic idempotency_key.",
                "Any key already present in executed_keys strictly returns execute=False and duplicate_prevented=True (TC-005).",
            ],
            "allowed_adaptations": (
                "Key formatting schemas (e.g., '{workflow_id}:{entity_id}:{period}') may adapt per "
                "connector as long as keys remain 100% deterministic across retries."
            ),
            "error_recovery": "RP-03 enforces STOP-04 on missing keys and returns idempotent cached no-op on duplicate deliveries.",
            "exception_branches": [
                "Missing idempotency_key -> STOP-04 (BLOCKED_MISSING_IDEMPOTENCY_KEY)",
                "Seen idempotency_key -> DUPLICATE_ACTION_PREVENTED_IDEMPOTENT (lawful completed no-op)",
            ],
        },
        {
            "step_id": "STP-06",
            "stage_ref": "STG-03",
            "operation": (
                "Verify current_retry_count <= max_retries for unseen keys; route any invocation exceeding "
                "max_retries cleanly to the dead-letter queue at STOP-03 for MaintenanceMonitors review, "
                "else emit ART-03 (IDEMPOTENT_EXECUTION_CLEARED)."
            ),
            "required_input": "STP-05 unseen-key verdict + IN-03 (workflow_id, idempotency_key, current_retry_count, max_retries)",
            "method_or_methodology": "MET-03 (Vol XIV Sec 135 Chaos/Retry Idempotency & Dead-Letter Method)",
            "responsible_capability": "TCAP-03 (enforce_idempotent_retry_execution) + SKL-03 + RM-03",
            "expected_output": "ART-03 (IDEMPOTENT_EXECUTION_CLEARED) or STOP-03 dead-letter handoff record",
            "completion_condition": (
                "Bounded retry ceiling enforced: retries <= max_retries emits ART-03 with execute=True; "
                "retries > max_retries emits STOP-03 MAX_RETRIES_EXCEEDED_DEAD_LETTER."
            ),
            "executable_step_logic": (
                "IF current_retry_count > max_retries: RETURN {execute: False, stop_code: 'STOP-03', "
                "status: 'MAX_RETRIES_EXCEEDED_DEAD_LETTER', current_retry_count: current_retry_count, "
                "max_retries: max_retries, duplicate_prevented: False}; ELSE: EMIT ART-03 {execute: True, "
                "stop_code: None, status: 'IDEMPOTENT_EXECUTION_CLEARED', workflow_id: workflow_id, "
                "idempotency_key: idempotency_key, duplicate_prevented: False}."
            ),
            "rationale": (
                "Prevents infinite retry loops on poison-pill payloads or persistent downstream schema "
                "failures while preserving failed envelopes intact for MaintenanceMonitors inspection."
            ),
            "invariants": [
                "No invocation with current_retry_count > max_retries is ever re-dispatched (TC-006).",
                "Dead-lettered messages retain exact workflow_id, idempotency_key, and retry counts.",
            ],
            "allowed_adaptations": (
                "Per-workflow max_retries (default 3) may be calibrated offline in C-26 by connector "
                "volatility class, but must always remain a small finite integer."
            ),
            "error_recovery": "RP-03 moves exhausted job cleanly to dead-letter queue at STOP-03 and notifies MaintenanceMonitors via ESC-03.",
            "exception_branches": [
                "BR-03 -> STOP-03 (MAX_RETRIES_EXCEEDED_DEAD_LETTER) + ESC-03 alert to MaintenanceMonitors & Human Owner",
            ],
        },
        {
            "step_id": "STP-07",
            "stage_ref": "STG-04",
            "operation": (
                "Evaluate all four Vol XII / Vol XIV Sec 136 containment predicates concurrently on IN-04: "
                "per-workflow kill_switch_engaged, consecutive_failures >= failure_threshold, "
                "calls_this_minute > rate_limit_per_min, and run_compute_cost_usd > cost_cap_usd."
            ),
            "required_input": "ART-03 + IN-04 (circuit_breaker_telemetry)",
            "method_or_methodology": "MET-04 (Vol XII Circuit-Breaker, Sec 136 Cost-Cap & Kill-Switch Method)",
            "responsible_capability": "TCAP-04 (evaluate_circuit_breaker_and_cost_cap) + SKL-04 + RM-04",
            "expected_output": "Complete trip_reasons[] diagnostic vector across all four containment predicates",
            "completion_condition": (
                "All four containment predicates evaluated without short-circuiting so compound breaches "
                "(e.g., failures + cost cap simultaneously) are captured verbatim."
            ),
            "executable_step_logic": (
                "trip_reasons = []; "
                "IF kill_switch_engaged: trip_reasons.append('PER_WORKFLOW_KILL_SWITCH_ENGAGED'); "
                "IF consecutive_failures >= failure_threshold: trip_reasons.append(f'CONSECUTIVE_FAILURE_THRESHOLD ({consecutive_failures}>={failure_threshold})'); "
                "IF calls_this_minute > rate_limit_per_min: trip_reasons.append(f'RATE_LIMIT_EXCEEDED ({calls_this_minute}>{rate_limit_per_min}/min)'); "
                "IF run_compute_cost_usd > cost_cap_usd: trip_reasons.append(f'RUNAWAY_COST_CAP_BREACH (${run_compute_cost_usd:.2f}>${cost_cap_usd:.2f})')."
            ),
            "rationale": (
                "Implements MM-04, DP-P6, and HEU-04: non-short-circuiting evaluation guarantees operators "
                "and ProtectorWatch see every concurrent failure mode rather than masking a runaway cost "
                "spike behind a failure-count alert."
            ),
            "invariants": [
                "All four predicates are evaluated on every active pipeline tick.",
                "Compound breaches produce exact multi-entry trip_reasons[] (TC-007).",
                "Per-workflow kill switch always registers PER_WORKFLOW_KILL_SWITCH_ENGAGED even when all numeric counters are healthy (TC-008).",
            ],
            "allowed_adaptations": (
                "Per-workflow thresholds (failure_threshold, rate_limit_per_min, cost_cap_usd) are "
                "parameterized per workflow budget from BIO-09 Marrow and BIO-21 Axon."
            ),
            "error_recovery": "Any unreadable/null threshold or kill-switch flag fails closed by forcing breaker OPEN at STP-08.",
            "exception_branches": [
                "Non-empty trip_reasons[] -> STP-08 immediate STOP-04 open breaker + BR-04",
            ],
        },
        {
            "step_id": "STP-08",
            "stage_ref": "STG-04",
            "operation": (
                "Latch breaker_state to CIRCUIT_BREAKER_OPEN_HALT (STOP-04, workflow_paused=True) and "
                "dispatch simultaneous alerts to Pulse, MaintenanceMonitors, and ProtectorWatch whenever "
                "trip_reasons[] is non-empty; otherwise emit ART-04 as CIRCUIT_BREAKER_CLOSED_HEALTHY."
            ),
            "required_input": "STP-07 trip_reasons[] + IN-04 (workflow_id)",
            "method_or_methodology": "MET-04 (Vol XII Circuit-Breaker, Sec 136 Cost-Cap & Kill-Switch Method)",
            "responsible_capability": "TCAP-04 (evaluate_circuit_breaker_and_cost_cap) + SKL-04 + RM-04",
            "expected_output": "ART-04 (Vol XII/Sec 136 Circuit-Breaker State)",
            "completion_condition": (
                "ART-04 explicitly stamped with breaker_state, workflow_paused, stop_code, trip_reasons, "
                "and alert_organs (when OPEN)."
            ),
            "executable_step_logic": (
                "IF trip_reasons: EMIT ART-04 {breaker_state: 'CIRCUIT_BREAKER_OPEN_HALT', stop_code: "
                "'STOP-04', workflow_id: workflow_id, workflow_paused: True, trip_reasons: trip_reasons, "
                "alert_organs: ['Pulse', 'MaintenanceMonitors', 'ProtectorWatch']}; "
                "ELSE: EMIT ART-04 {breaker_state: 'CIRCUIT_BREAKER_CLOSED_HEALTHY', stop_code: None, "
                "workflow_id: workflow_id, workflow_paused: False, trip_reasons: []}."
            ),
            "rationale": (
                "Enforces instant mechanical containment of runaway loops and billing spikes in "
                "milliseconds while mobilizing supervisory and security organs simultaneously."
            ),
            "invariants": [
                "workflow_paused == True iff len(trip_reasons) > 0 (TC-007, TC-008).",
                "Open breaker always cites stop_code='STOP-04' and alerts Pulse, MaintenanceMonitors, and ProtectorWatch.",
            ],
            "allowed_adaptations": (
                "None for trip latency or pause semantics; additional read-only telemetry subscribers may "
                "be appended offline."
            ),
            "error_recovery": "RP-04 guarantees immediate STOP-04 pause and ESC-02 alert; workflow stays paused until Human Owner clears kill switch after root-cause fix.",
            "exception_branches": [
                "BR-04 -> STOP-04 CIRCUIT_BREAKER_OPEN_HALT + ESC-02 (Pulse, MaintenanceMonitors, ProtectorWatch)",
            ],
        },
        {
            "step_id": "STP-09",
            "stage_ref": "STG-05",
            "operation": (
                "Compute exact automation vital metrics from IN-05: workflow_completion_rate_pct (2 dec), "
                "automation_failure_rate_pct (2 dec), duplicate_action_rate_pct (4 dec), "
                "compute_cost_per_run_usd (4 dec), and rounded hours_saved (2 dec), guarding total_runs "
                "== 0 cleanly against division by zero."
            ),
            "required_input": "ART-04 + IN-05 (total_runs, succeeded_runs, duplicate_actions, total_compute_usd, hours_saved)",
            "method_or_methodology": "MET-05 (Automation Vital Telemetry & SRT1 Continuity Method)",
            "responsible_capability": "TCAP-05 (compute_automation_vitals_and_srt1_trace) + SKL-05 + RM-05",
            "expected_output": "Exact numeric automation vital vector ready for deterministic RED/AMBER/GREEN grading",
            "completion_condition": (
                "All five numeric vital metrics computed with exact rounding, zero divide-by-zero "
                "exceptions, and completion_pct + failure_pct == 100.0 whenever total_runs > 0."
            ),
            "executable_step_logic": (
                "completion_pct = round((succeeded_runs / total_runs) * 100.0, 2) if total_runs > 0 else 0.0; "
                "failure_pct = round(max(0.0, 100.0 - completion_pct), 2) if total_runs > 0 else 0.0; "
                "duplicate_pct = round((duplicate_actions / total_runs) * 100.0, 4) if total_runs > 0 else 0.0; "
                "cost_per_run = round(total_compute_usd / total_runs, 4) if total_runs > 0 else 0.0; "
                "hours_saved_r = round(hours_saved, 2)."
            ),
            "rationale": (
                "Establishes reproducible, zero-rounding-drift BEGS Vol XII operational telemetry for "
                "Pulse, MaintenanceMonitors, Trimline (BIO-19), and Efficiency Catalysts."
            ),
            "invariants": [
                "total_runs == 0 yields exact 0.0 across all percentage and cost/run fields.",
                "When total_runs > 0, completion_pct + failure_pct == 100.0 (TC-010).",
            ],
            "allowed_adaptations": (
                "None on arithmetic formulas; hours_saved baseline benchmarks per SOP are calibrated "
                "offline with BIO-07 Enzyme and BIO-19 Trimline."
            ),
            "error_recovery": "RP-05 recomputes vitals deterministically if VER-05 detects any arithmetic discrepancy.",
            "exception_branches": [
                "Invalid negative counters or succeeded_runs > total_runs -> BR-05 / RP-05 audit halt",
            ],
        },
        {
            "step_id": "STP-10",
            "stage_ref": "STG-05",
            "operation": (
                "Grade automation_vital_status enforcing the zero-tolerance duplicate invariant (VITAL_RED "
                "if duplicate_actions > 0 OR failure_pct > 5.0; VITAL_AMBER if failure_pct > 1.0; else "
                "VITAL_GREEN), assemble the 4-field SRT1 REASONING trace, and emit ART-05."
            ),
            "required_input": "STP-09 vital metrics + IN-05 (workflow_id, duplicate_actions)",
            "method_or_methodology": "MET-05 (Automation Vital Telemetry & SRT1 Continuity Method)",
            "responsible_capability": "TCAP-05 (compute_automation_vitals_and_srt1_trace) + SKL-05 + RM-05",
            "expected_output": "ART-05 (Automation Vital Scorecard with 4-field SRT1 REASONING trace)",
            "completion_condition": (
                "ART-05 contains unambiguous VITAL_GREEN/VITAL_AMBER/VITAL_RED grade plus non-empty "
                "hypothesis, evidence, alternatives_considered, and decision_rationale trace fields."
            ),
            "executable_step_logic": (
                "IF duplicate_actions > 0 or failure_pct > 5.0: vital = 'VITAL_RED'; "
                "ELIF failure_pct > 1.0: vital = 'VITAL_AMBER'; ELSE: vital = 'VITAL_GREEN'; "
                "BUILD srt1_reasoning_trace = {hypothesis, evidence, alternatives_considered, "
                "decision_rationale}; EMIT ART-05."
            ),
            "rationale": (
                "Implements HEU-05 and DP-05 neutralization: guarantees 100% completion rate can never "
                "camouflage even a single duplicate external action."
            ),
            "invariants": [
                "duplicate_actions > 0 ALWAYS yields VITAL_RED regardless of 100.0% completion (TC-009).",
                "All 4 SRT1 REASONING fields are non-empty on every emitted ART-05 (TC-010).",
            ],
            "allowed_adaptations": (
                "None on the duplicate_actions > 0 -> VITAL_RED law; tighter AMBER failure thresholds "
                "may be set offline for mission-critical syncs."
            ),
            "error_recovery": "RP-05 enforces VITAL_RED override and repairs missing SRT1 trace fields; ESC-03 fires on duplicate_actions > 0.",
            "exception_branches": [
                "duplicate_actions > 0 -> VITAL_RED + ESC-03 immediate alert to MaintenanceMonitors & Human Owner",
            ],
        },
        {
            "step_id": "STP-11",
            "stage_ref": "STG-06",
            "operation": (
                "Execute all six independent reflexive verification checks (VER-01..VER-06 / CHK-01..CHK-06) "
                "across ART-01..ART-05 covering sandbox/dry-run sovereignty, BIO-14/BIO-07 routing, "
                "Sec 135 idempotency/dead-letter, Vol XII/Sec 136 circuit breaker, 0.0%-duplicate vital "
                "math, and 4-field SRT1 trace completeness."
            ),
            "required_input": "ART-01, ART-02, ART-03, ART-04, ART-05",
            "method_or_methodology": "MET-05 (Reflexive Verification Audit) + I-18 Internal Checks",
            "responsible_capability": "SKL-01..SKL-06 + TCAP-01..TCAP-05 cross-check",
            "expected_output": "VER-01..VER-06 itemized audit log indicating PASS or exact defect references",
            "completion_condition": (
                "All six verification checks evaluated with explicit boolean pass/fail verdicts and "
                "mapped to RP-01..RP-05 if any defect is detected."
            ),
            "executable_step_logic": (
                "RUN VER-01 (check ART-01 zero host code & dry-run/human gate); "
                "RUN VER-02 (check ART-02 BIO-14 & BIO-07 >=95% FPY); "
                "RUN VER-03 (check ART-03 idempotency & retry <= max_retries); "
                "RUN VER-04 (check ART-04 breaker state matches all 4 predicates); "
                "RUN VER-05 (check ART-05 vital math & duplicate>0 => VITAL_RED); "
                "RUN VER-06 (check ART-05 4-field SRT1 trace populated)."
            ),
            "rationale": (
                "Operationalizes I-18 self-critique protocol: prevents any unverified, inconsistent, or "
                "silently misgraded telemetry from leaving AutoFlux."
            ),
            "invariants": [
                "FINAL-ART-01 is strictly blocked from release if any single VER-01..VER-06 fails.",
                "Every failed VER maps deterministically to a named repair path (RP-01..RP-05).",
            ],
            "allowed_adaptations": (
                "On lawful early halts (e.g., STOP-05 at STG-01 or BIO-14 routing at STG-02), downstream "
                "checks verify clean halt preservation rather than expecting live run vitals."
            ),
            "error_recovery": "Any failed VER routes immediately to STP-12 bounded repair (DEC-07).",
            "exception_branches": [
                "Any VER-01..VER-06 FAIL -> STP-12 (BR-05 ROLLBACK_REPAIR)",
            ],
        },
        {
            "step_id": "STP-12",
            "stage_ref": "STG-06",
            "operation": (
                "Execute strictly bounded repair paths (RP-01..RP-05, max 2 loops) on recoverable VER "
                "defects and emit ART-06 (Reflexive Verification Audit Log); escalate persistent defects "
                "after 2 loops at STOP-03 / ESC-04."
            ),
            "required_input": "STP-11 VER-01..VER-06 audit log + current repair_loop_count",
            "method_or_methodology": "MET-05 + K-20 Bounded Recovery Logic",
            "responsible_capability": "SKL-01..SKL-06 + CPL-07 Recovery Coupling",
            "expected_output": "ART-06 (Reflexive Verification Audit Log) with PASS_RELEASE or ESCALATE_DEFECT",
            "completion_condition": (
                "Either all VER-01..VER-06 PASS within <= 2 bounded repair loops (emitting ART-06 "
                "PASS_RELEASE), OR repair_loop_count == 2 triggers STOP-03 + ESC-04."
            ),
            "executable_step_logic": (
                "IF all VER-01..VER-06 PASS: EMIT ART-06 {decision: 'PASS_RELEASE'}; "
                "ELIF repair_loop_count < 2: EXECUTE matching RP-01..RP-05, INCREMENT repair_loop_count, "
                "RE-RUN STP-11; ELSE: HALT STOP-03 + FIRE ESC-04 {decision: 'ESCALATE_DEFECT'}."
            ),
            "rationale": (
                "Bounds self-correction cleanly so transient formatting or vital-recomputation defects "
                "are repaired deterministically while unrecoverable violations never spin infinitely."
            ),
            "invariants": [
                "repair_loop_count strictly bounded at <= 2.",
                "Sandbox violations (STOP-05), open circuit breakers (STOP-04), and kill switches are never retried—they halt immediately.",
            ],
            "allowed_adaptations": (
                "None on the max-2-loop ceiling or zero-retry security halt rule."
            ),
            "error_recovery": "Persistent defect after 2 loops halts cleanly at STOP-03 and fires ESC-04 to MaintenanceMonitors & Human Owner.",
            "exception_branches": [
                "BR-05 -> RP-01..RP-05 (repair_loop_count < 2)",
                "repair_loop_count >= 2 -> STOP-03 + ESC-04 (ESCALATE_DEFECT)",
            ],
        },
        {
            "step_id": "STP-13",
            "stage_ref": "STG-07",
            "operation": (
                "Assemble FINAL-ART-01 (AutoFlux Verified Autonomic Pipeline & Circuit-Breaker Brief) "
                "populating all 7 required sections, attaching the mandatory CONTAINER_SANDBOX_ONLY / "
                "hosted run_python disabled / NOT_CERTIFIED L0 governance banner, and routing Vol IX "
                "envelopes per DEC-06."
            ),
            "required_input": "ART-01, ART-02, ART-03, ART-04, ART-05, ART-06 (PASS_RELEASE)",
            "method_or_methodology": "MET-05 + K-16 Final Artifact Assembly",
            "responsible_capability": "SKL-05 + SKL-06 + DEC-06 Cross-Organ Router",
            "expected_output": "FINAL-ART-01 (7-section Verified Autonomic Pipeline & Circuit-Breaker Brief)",
            "completion_condition": (
                "All 7 FINAL-ART-01 sections populated with verified figures, governance banner attached, "
                "and DEC-06 Vol IX recipient list finalized."
            ),
            "executable_step_logic": (
                "ASSERT ART-06.decision == 'PASS_RELEASE'; "
                "COMPILE FINAL-ART-01 sections 1..7 from ART-01..ART-05; "
                "ATTACH governance_banner (CONTAINER_SANDBOX_ONLY, hosted run_python disabled, "
                "STOP-04 kill switch armed, NOT_CERTIFIED L0); "
                "ROUTE per DEC-06 (routine -> Pulse/Trimline/Efficiency Catalysts; handoff -> "
                "BIO-14/BIO-07; alert -> Pulse/MaintenanceMonitors/ProtectorWatch)."
            ),
            "rationale": (
                "Delivers auditable, executive-ready autonomic operational visibility with full provenance "
                "and strict non-certification honesty across the Bionetiks organism."
            ),
            "invariants": [
                "All 7 K-16 required sections must be present and non-empty.",
                "Every numeric claim traces directly to ART-01..ART-05 with zero fabrication.",
            ],
            "allowed_adaptations": (
                "Early lawful halts (STOP-01..STOP-05 or BIO-14/BIO-07 routing) populate sections 1..7 "
                "with explicit HALTED/ROUTED provenance rather than fabricating execution counters."
            ),
            "error_recovery": "Missing FINAL-ART-01 section triggers RP-05 repair before release.",
            "exception_branches": [
                "DEC-06 alert condition -> immediate Vol IX alert envelope to Pulse, MaintenanceMonitors & ProtectorWatch",
            ],
        },
        {
            "step_id": "STP-14",
            "stage_ref": "STG-07",
            "operation": (
                "Checkpoint verified completion rates, duplicate-prevention counts, circuit-breaker trip "
                "reasons, dead-letter root causes, and the complete 4-field SRT1 REASONING trace "
                "(hypothesis, evidence, alternatives_considered, decision_rationale) into SRT1 operational memory."
            ),
            "required_input": "FINAL-ART-01 + ART-05 (srt1_reasoning_trace) + ART-06",
            "method_or_methodology": "MET-05 + CPL-08 SRT1 Operational Memory Coupling",
            "responsible_capability": "TCAP-05 + SKL-06 + RM-05",
            "expected_output": "Verified SRT1 Operational Telemetry Checkpoint completing the autonomic cycle",
            "completion_condition": (
                "VER-06 confirms all 4 SRT1 trace fields are populated and persisted cleanly with zero "
                "runtime self-modification."
            ),
            "executable_step_logic": (
                "ASSERT all(srt1_reasoning_trace.get(k) for k in ('hypothesis', 'evidence', "
                "'alternatives_considered', 'decision_rationale')); "
                "PERSIST telemetry + trace to SRT1 checkpoint log; "
                "ASSERT zero runtime weight/policy self-modification (C-26 safeguard); "
                "RETURN COMPLETE."
            ),
            "rationale": (
                "Operationalizes BEGS Phase-5 regenerative feedback so AutoFlux and MaintenanceMonitors "
                "retain durable failure and efficiency memory across pipeline versions."
            ),
            "invariants": [
                "All 4 SRT1 REASONING fields are mandatory and non-empty (TC-010).",
                "STRICTLY PROHIBITED FROM AUTOMATIC SELF-MODIFICATION (C-26).",
            ],
            "allowed_adaptations": (
                "In local harness mode, SRT1 trace is returned deterministically in the output payload "
                "for offline audit; live SRT1 database persistence activates upon runtime deployment."
            ),
            "error_recovery": "Incomplete trace triggers RP-05 repair (max 2 loops), else STOP-03 + ESC-04.",
            "exception_branches": [
                "SRT1 trace validation failure -> BR-05 -> RP-05 (max 2 loops), else STOP-03 + ESC-04",
            ],
        },
    ]

    # =========================================================================
    # 6. K-09.methodologies — enrich all 4 organs + selection + compatibility_and_conflicts + adaptation_and_limitations
    # =========================================================================
    mkh_secs["K-09"]["methodologies"] = [
        {
            "method_id": "MET-01",
            "name": "Vol XIII Sandbox Isolation & Vol X Dry-Run Gate Method",
            "role": (
                "Enforces the inviolate front-door security and deployment boundary: validates workspace "
                "isolation (STOP-01), unconditionally blocks arbitrary host shell, unsandboxed hosted "
                "run_python, raw credential reads, or sandbox bypass attempts (STOP-05), and requires "
                "both Vol X dry-run proof AND signed human approval for any automation touching external "
                "customers, money, or irreversible deletions (STOP-02)."
            ),
            "when_used": "STG-01 (STP-01, STP-02) on every AutoFlux design, onboarding, or execution cycle",
            "why_used": (
                "Eliminates host-server escape exploits, secret exfiltration, and untested destructive "
                "production mutations before any downstream workflow logic or connector executes."
            ),
            "input": ["IN-01 (sandbox_and_deploy_context)"],
            "output": "ART-01 (Sandbox & Vol X Dry-Run Clearance) or lawful STOP-01/STOP-02/STOP-05 halt",
            "relationship_to_other_methods": (
                "Acts as the mandatory non-bypassable gateway feeding MET-02; any failure in MET-01 "
                "terminates the entire pipeline immediately before MET-02..MET-05 can execute."
            ),
            "source_state": "SOURCE_SUPPORTED_AND_MODEL_CONSTRUCTED",
            "theoretical_justification": (
                "Directly implements BEGS Vol X dry-run verification, BEGS Vol XIII Sec 123 & 126 scoped "
                "OAuth tool grants and container isolation, and zero-trust epithelial barrier defense."
            ),
            "ontology": {
                "assumptions": [
                    "No arbitrary code may run outside verified container isolation with zero host network or filesystem escape.",
                    "Raw credentials never enter agent context or workflow payloads; only scoped OAuth tool grants are lawful.",
                    "Any workflow touching external customers, money, or irreversible deletions requires dual-key proof (dry_run_passed AND human_approved).",
                ],
                "entities": [
                    "WorkspaceContext (workspace_id tenant isolation token)",
                    "ProhibitedHostAction (RUN_HOST_SHELL | RUN_UNSANDBOXED_PYTHON | READ_RAW_CREDENTIALS | BYPASS_SANDBOX)",
                    "VolXDryRunFlag (dry_run_passed boolean + staging report provenance)",
                    "HumanApprovalFlag (human_approved boolean + Human Owner authorization token)",
                    "MutatingImpactScope (touches_external_money_or_delete classifier)",
                ],
                "relationships": [
                    "MissingWorkspace -> STOP-01 (BLOCKED_MISSING_WORKSPACE)",
                    "ProhibitedHostAction -> STOP-05 (BLOCKED_SANDBOX_OR_HOST_CODE_VIOLATION) + ESC-01 ProtectorWatch",
                    "MutatingImpactScope AND (!VolXDryRunFlag OR !HumanApprovalFlag) -> STOP-02 (BLOCKED_UNAPPROVED_OR_UNTESTED_MUTATING_WORKFLOW)",
                    "IsolatedWorkspace AND SafeAction AND (NonMutating OR (DryRun AND HumanApproved)) -> ART-01 (SANDBOX_AND_DEPLOY_CLEARED)",
                ],
                "limits": [
                    "Software-level policy gating in TCAP-01 enforces admissibility rules, while kernel/container isolation and OAuth secret vault brokering must be co-enforced at infrastructure deployment by BIO-21 Axon and ProtectorWatch.",
                ],
            },
            "epistemology": {
                "knowledge_claims": [
                    "Verified workspace-isolated, sandbox-compliant, and Vol X / human-approved deployment clearance (ART-01).",
                ],
                "evidence_rules": [
                    "Zero PROHIBITED_HOST_ACTIONS values admitted under any framing or urgency claim.",
                    "Both dry_run_passed == True AND human_approved == True required as conjunctive evidence for touches_external_money_or_delete == True.",
                ],
                "uncertainty_rules": [
                    "Missing workspace_id, ambiguous action string, or missing dry-run/approval booleans fail closed immediately at STOP-01/STOP-02.",
                ],
                "disconfirmation": [
                    "Falsified immediately if RUN_UNSANDBOXED_PYTHON, READ_RAW_CREDENTIALS, or an untested/unapproved mutating deploy clears STG-01 (TC-001, TC-002).",
                ],
            },
            "procedure": {
                "triggers": [
                    "Every AutoFlux workflow design, deployment, dry-run, or background execution intake.",
                ],
                "inputs": ["IN-01 (sandbox_and_deploy_context)"],
                "steps": [
                    "1. STP-01: Verify workspace_id is non-empty (else halt STOP-01).",
                    "2. STP-01: Normalize requested_action and reject any PROHIBITED_HOST_ACTIONS hit at STOP-05 + ESC-01.",
                    "3. STP-02: If touches_external_money_or_delete is True, verify BOTH dry_run_passed and human_approved (else halt STOP-02).",
                    "4. STP-02: Emit stamped ART-01 (SANDBOX_AND_DEPLOY_CLEARED).",
                ],
                "decisions": ["DEC-01"],
                "outputs": ["ART-01"],
                "exceptions": [
                    "Missing workspace -> STOP-01.",
                    "Host code / unsandboxed Python / raw credentials -> STOP-05 + ESC-01 ProtectorWatch.",
                    "Untested or unapproved mutating deploy -> STOP-02.",
                ],
            },
            "reflexivity": {
                "feedback": ["VER-01 (CHK-01) audits sandbox & dry-run gate enforcement on every cycle."],
                "failure_signals": [
                    "Any prohibited host action returning allowed=True",
                    "Any mutating deploy clearing with dry_run_passed=False or human_approved=False",
                ],
                "correction_rules": [
                    "RP-01 forces immediate fail-closed STOP-01/STOP-02/STOP-05 halt with zero retries.",
                ],
                "controlled_updates": [
                    "Expand PROHIBITED_HOST_ACTIONS blocklist offline in C-26 upon ProtectorWatch red-team findings with Founder approval.",
                ],
            },
            "selection": {
                "use_when": ["Unconditionally on every AutoFlux invocation without exception."],
                "avoid_when": ["Never skip or defer MET-01 under any operational urgency."],
                "alternative_methods": ["Manual ProtectorWatch security review + Human Owner Vol X dry-run sign-off checklist."],
                "transfer_limits": "Universal across all Bionetiks back-office automation, RPA, and scheduled connector pipelines.",
            },
            "compatibility_and_conflicts": {
                "compatible_with": [
                    "MET-02 (passes verified ART-01 cleanly into organ disambiguation & Enzyme stability gating)",
                    "MET-03 (ensures idempotency key stores run strictly inside scoped tenant workspaces)",
                    "MET-04 (pairs front-door sandbox containment with runtime circuit-breaker containment)",
                    "MET-05 (records sandbox clearance attestation inside FINAL-ART-01 Section 2)",
                    "ProtectorWatch (Aegis/Sentinel) & BIO-21 Axon container-isolation policies",
                ],
                "conflicts_with": [
                    "Hosted run_python convenience execution inside shared agent host processes",
                    "Ad-hoc 'test directly in production' deployment patterns bypassing Vol X dry-run",
                    "Raw API-key or service-account secret embedding inside workflow prompts or YAML configs",
                ],
            },
            "adaptation_and_limitations": (
                "Adapts cleanly across read-only staging dry-runs (which clear without production mutating "
                "sign-off when touches_external_money_or_delete=False) and high-impact external/financial/"
                "deletion workflows (which enforce strict dual-key STOP-02 gating). Limited at L0 to "
                "deterministic software policy validation in TCAP-01 until BIO-21 Axon provisions live "
                "container-isolated execution sandboxes and OAuth secret brokering."
            ),
            "verification_requirements": "VER-01 (CHK-01), TC-001 (STOP-05 host Python block), TC-002 (STOP-02 untested/unapproved mutating deploy block)",
        },
        {
            "method_id": "MET-02",
            "name": "BIO-10/14 Disambiguation & BIO-07 Enzyme SOP Stability Method",
            "role": (
                "Enforces strict Bionetiks organ boundaries by routing 100% of workforce-facing ticket and "
                "deliverable tasks cleanly to BIO-14 Tendon (Muscular System), and enforces Original "
                "Principle #20 ('Never Automate a Broken Process') by refusing to automate any workflow "
                "lacking BIO-07 Enzyme standardization approval AND First-Pass Yield >= 95.0%."
            ),
            "when_used": "STG-02 (STP-03, STP-04) on every workflow onboarding or SOP revision cycle",
            "why_used": (
                "Prevents organ authority collisions with BIO-14 Tendon and stops machine-speed defect "
                "multiplication caused by wrapping chaotic < 95.0% FPY SOPs in brittle RPA bots."
            ),
            "input": ["ART-01", "IN-02 (sop_stability_envelope)"],
            "output": "ART-02 (SOP_STABLE_FOR_AUTONOMIC_PIPELINE) or clean BIO-14/BIO-07 routing payload",
            "relationship_to_other_methods": (
                "Consumes ART-01 from MET-01 and gates entry into MET-03 idempotency provisioning; "
                "connects AutoFlux cleanly to sibling organs BIO-07 Enzyme and BIO-14 Tendon."
            ),
            "source_state": "SOURCE_SUPPORTED_AND_MODEL_CONSTRUCTED",
            "theoretical_justification": (
                "Operationalizes BIO-10 Genome Section 1.1 organ disambiguation (Lungs vs. Muscles) and "
                "Original Principle #20 / Lean automation readiness theory."
            ),
            "ontology": {
                "assumptions": [
                    "Continuous autonomic background operational pipelines (BIO-10) are ontologically distinct from workforce-facing ticket/deliverable execution (BIO-14).",
                    "Automating a process below 95.0% FPY or lacking BIO-07 Enzyme standardization amplifies operational rework rather than saving hours.",
                ],
                "entities": [
                    "SOPStabilityCheck (sop_id, enzyme_bio07_approved, first_pass_yield_pct)",
                    "WorkforceTaskFlag (is_workforce_ticket_task discriminator)",
                    "Bio14Route (ROUTE_TO_BIO14_TENDON_MUSCLES Vol IX handoff)",
                    "Bio07Route (BLOCKED_BROKEN_PROCESS_ROUTE_TO_ENZYME Vol IX handoff)",
                ],
                "relationships": [
                    "WorkforceTaskFlag == True -> Bio14Route (precedes FPY check)",
                    "!enzyme_bio07_approved OR first_pass_yield_pct < 95.0 -> Bio07Route",
                    "!WorkforceTaskFlag AND enzyme_bio07_approved AND first_pass_yield_pct >= 95.0 -> ART-02 (SOP_STABLE_FOR_AUTONOMIC_PIPELINE)",
                ],
                "limits": [
                    "Relies on honest upstream BIO-07 Enzyme FPY auditing and accurate BIAS workforce-vs-background intake tagging.",
                ],
            },
            "epistemology": {
                "knowledge_claims": [
                    "Verified BIO-10 autonomic pipeline ownership and empirically certified >= 95.0% FPY SOP stability (ART-02).",
                ],
                "evidence_rules": [
                    "Workforce tickets strictly return ROUTE_TO_BIO14_TENDON_MUSCLES regardless of FPY score.",
                    "Conjunctive proof (enzyme_bio07_approved == True AND first_pass_yield_pct >= 95.0) required for autonomic admission.",
                ],
                "uncertainty_rules": [
                    "Unapproved, stale, or unmeasured SOPs default fail-closed to BLOCKED_BROKEN_PROCESS_ROUTE_TO_ENZYME.",
                ],
                "disconfirmation": [
                    "Falsified if any workforce ticket or 84.0% FPY chaotic SOP clears STG-02 (TC-003, TC-004).",
                ],
            },
            "procedure": {
                "triggers": ["Automation onboarding, new SOP handoff from BIAS/Enzyme, or major SOP revision."],
                "inputs": ["ART-01", "IN-02 (sop_stability_envelope)"],
                "steps": [
                    "1. STP-03: Check is_workforce_ticket_task; if True, route cleanly to BIO-14 Tendon.",
                    "2. STP-04: Verify enzyme_bio07_approved == True AND first_pass_yield_pct >= 95.0%.",
                    "3. STP-04: Emit ART-02 (SOP_STABLE_FOR_AUTONOMIC_PIPELINE) or route broken SOP to BIO-07 Enzyme.",
                ],
                "decisions": ["DEC-02"],
                "outputs": ["ART-02"],
                "exceptions": [
                    "Workforce ticket -> BR-02 clean handoff to BIO-14 Tendon.",
                    "Unapproved or < 95.0% FPY SOP -> BR-02 clean handoff to BIO-07 Enzyme.",
                ],
            },
            "reflexivity": {
                "feedback": ["VER-02 (CHK-02) verifies organ disambiguation and >= 95.0% FPY compliance."],
                "failure_signals": [
                    "Broken < 95.0% FPY SOP cleared for automation",
                    "Workforce ticket workflow absorbed into BIO-10 instead of BIO-14 Tendon",
                ],
                "correction_rules": ["RP-02 cancels onboarding and emits clean Vol IX routing handoff to BIO-14 or BIO-07."],
                "controlled_updates": [
                    "Refine composite Lungs/Muscles decomposition criteria offline in C-26 with Pulse Executive Council.",
                ],
            },
            "selection": {
                "use_when": ["Every workflow onboarding and every upstream SOP change."],
                "avoid_when": ["Never skip during onboarding; pre-certified active pipelines reference their pinned ART-02 SOP ID."],
                "alternative_methods": ["Manual OpsDigestion & Muscular System architecture triage board."],
                "transfer_limits": "Universal across all OpsDigestion background automation candidates.",
            },
            "compatibility_and_conflicts": {
                "compatible_with": [
                    "MET-01 (operates strictly inside verified ART-01 sandbox boundaries)",
                    "MET-03 (ensures only standardized workflows with stable entity IDs receive idempotency key schemas)",
                    "BIO-07 Enzyme (upstream SOP optimization & >= 95.0% FPY certification partner)",
                    "BIO-14 Tendon (explicit Muscular System disambiguation partner)",
                    "BIO-08 Conduit (validates recurring supply-chain sync eligibility)",
                ],
                "conflicts_with": [
                    "'Automate now, fix the broken process later' RPA deployments",
                    "Shadow bot sprawl merging human ticket queues into headless back-office cron scripts",
                ],
            },
            "adaptation_and_limitations": (
                "Supports stricter mission-class FPY ceilings (e.g., >= 99.0% for financial ledger syncs) "
                "without ever relaxing the 95.0% minimum floor. Cannot detect silent post-certification "
                "upstream schema changes until Vol X dry-run or STG-05 failure-rate monitoring (MET-05) "
                "surfaces an FPY drop."
            ),
            "verification_requirements": "VER-02 (CHK-02), TC-003 (BIO-14 Tendon disambiguation), TC-004 (BIO-07 Enzyme < 95% FPY block)",
        },
        {
            "method_id": "MET-03",
            "name": "Vol XIV Sec 135 Chaos/Retry Idempotency & Dead-Letter Method",
            "role": (
                "Enforces deterministic idempotency keys on every workflow invocation to guarantee 0.0% "
                "duplicate external side effects across retries and webhook redeliveries, and moves "
                "invocations exceeding max_retries cleanly to a dead-letter queue at STOP-03."
            ),
            "when_used": "STG-03 (STP-05, STP-06) on every scheduled tick, webhook invocation, and retry attempt",
            "why_used": (
                "Eliminates duplicate customer emails, double ledger postings, and infinite poison-pill "
                "retry storms under unreliable distributed network conditions."
            ),
            "input": ["ART-02", "IN-03 (idempotent_retry_context)"],
            "output": "ART-03 (Sec 135 Idempotency & Dead-Letter Verdict)",
            "relationship_to_other_methods": (
                "Guards every execution cleared by MET-02 before MET-04 circuit-breaker supervision and "
                "feeds duplicate-prevention metrics directly into MET-05 vitals and SRT1 memory."
            ),
            "source_state": "SOURCE_SUPPORTED_AND_MODEL_CONSTRUCTED",
            "theoretical_justification": (
                "Directly implements BEGS Vol XIV Sec 135 chaos/retry idempotency qualification, Original "
                "Principle #18 (zero duplicate external actions), and distributed exactly-once state-machine theory."
            ),
            "ontology": {
                "assumptions": [
                    "Network timeouts (HTTP 502/504), dropped ACKs, and duplicate webhook deliveries are inevitable in distributed systems.",
                    "Every logical workflow invocation admits a deterministic idempotency_key stable across retries.",
                    "Every retry sequence must terminate at a finite max_retries ceiling feeding a dead-letter queue.",
                ],
                "entities": [
                    "IdempotencyKey (deterministic non-empty invocation identifier)",
                    "ExecutedKeySet (authoritative ledger of completed keys)",
                    "RetryCounter (current_retry_count vs. finite max_retries ceiling)",
                    "DeadLetterEnvelope (STOP-03 handoff payload for MaintenanceMonitors)",
                ],
                "relationships": [
                    "MissingOrBlankKey -> STOP-04 (BLOCKED_MISSING_IDEMPOTENCY_KEY)",
                    "IdempotencyKey IN ExecutedKeySet -> DUPLICATE_ACTION_PREVENTED_IDEMPOTENT (execute=False, duplicate_prevented=True)",
                    "current_retry_count > max_retries -> STOP-03 (MAX_RETRIES_EXCEEDED_DEAD_LETTER)",
                    "UnseenKey AND current_retry_count <= max_retries -> ART-03 (IDEMPOTENT_EXECUTION_CLEARED, execute=True)",
                ],
                "limits": [
                    "Local harness uses in-memory executed_keys set; live production durability requires transactional persistent key storage (Redis/SQLite/Postgres) wired via BIO-21 Axon and BIO-23 Synapse.",
                ],
            },
            "epistemology": {
                "knowledge_claims": [
                    "Provably zero-duplicate execution clearance, cached no-op suppression, or bounded dead-letter handoff (ART-03).",
                ],
                "evidence_rules": [
                    "Missing key halts fail-closed at STOP-04.",
                    "Seen key strictly sets execute=False and duplicate_prevented=True.",
                    "Retries exceeding max_retries strictly emit STOP-03 dead-letter status.",
                ],
                "uncertainty_rules": [
                    "Ambiguous timeout outcomes never trigger blind unkeyed retries; key ledger membership governs execution admissibility.",
                ],
                "disconfirmation": [
                    "Falsified if a seen idempotency_key returns execute=True (TC-005) or retries > max_retries executes instead of dead-lettering (TC-006).",
                ],
            },
            "procedure": {
                "triggers": ["Every workflow run tick, webhook event, or retry attempt."],
                "inputs": ["ART-02", "IN-03 (idempotent_retry_context)"],
                "steps": [
                    "1. STP-05: Reject blank/null idempotency_key at STOP-04.",
                    "2. STP-05: If idempotency_key in executed_keys -> return DUPLICATE_ACTION_PREVENTED_IDEMPOTENT.",
                    "3. STP-06: If current_retry_count > max_retries -> move cleanly to STOP-03 dead-letter.",
                    "4. STP-06: Else emit ART-03 (IDEMPOTENT_EXECUTION_CLEARED).",
                ],
                "decisions": ["DEC-03"],
                "outputs": ["ART-03"],
                "exceptions": [
                    "Missing key -> STOP-04.",
                    "Exhausted retries -> BR-03 -> STOP-03 dead-letter + ESC-03 MaintenanceMonitors.",
                ],
            },
            "reflexivity": {
                "feedback": ["VER-03 (CHK-03) audits key presence, duplicate suppression, and retry bounds."],
                "failure_signals": [
                    "Duplicate external action executed on repeated key",
                    "Unbounded retry loop exceeding max_retries",
                ],
                "correction_rules": ["RP-03 suppresses duplicate key and routes exhausted invocations to STOP-03 dead-letter."],
                "controlled_updates": [
                    "Calibrate per-connector max_retries and dead-letter TTL windows offline in C-26 after chaos-suite regression.",
                ],
            },
            "selection": {
                "use_when": ["Unconditionally on every operational workflow execution and retry."],
                "avoid_when": ["Never skip on any external-effect or state-mutating workflow."],
                "alternative_methods": ["Manual batch deduplication and post-hoc reconciliation ledger."],
                "transfer_limits": "Universal across webhooks, cron ETL jobs, ERP/CRM syncs, and RPA pipelines.",
            },
            "compatibility_and_conflicts": {
                "compatible_with": [
                    "MET-02 (operates on standardized Enzyme SOPs with stable business identifiers)",
                    "MET-04 (prevents duplicate retries from inflating API rate or compute spend)",
                    "MET-05 (supplies duplicate_prevented counts and enforces 0.0% duplicate vital integrity)",
                    "MaintenanceMonitors (dead-letter triage and authorized replay partner)",
                ],
                "conflicts_with": [
                    "Fire-and-forget retry wrappers generating fresh random UUIDs per retry attempt",
                    "Infinite retry-until-200 loops without a finite dead-letter ceiling",
                ],
            },
            "adaptation_and_limitations": (
                "Adapts key-derivation namespaces across diverse connectors (ERP order syncs, scheduled "
                "report drops, inventory triggers from BIO-08 Conduit) while holding the 0.0% duplicate "
                "invariant fixed. Limited in local harness to synchronous in-memory executed_keys until "
                "durable distributed key storage and multi-step saga compensation are wired in runtime."
            ),
            "verification_requirements": "VER-03 (CHK-03), TC-005 (duplicate prevented on seen key), TC-006 (STOP-03 dead-letter ceiling)",
        },
        {
            "method_id": "MET-04",
            "name": "Vol XII Circuit-Breaker, Sec 136 Cost-Cap & Kill-Switch Method",
            "role": (
                "Supervises live consecutive failure counts, calls-per-minute API rates, run compute "
                "spend vs. hard USD cost caps, and per-workflow kill-switch state, tripping an "
                "instantaneous STOP-04 CIRCUIT_BREAKER_OPEN_HALT on any single or compound breach."
            ),
            "when_used": "STG-04 (STP-07, STP-08) on every active pipeline tick and emergency kill-switch signal",
            "why_used": (
                "Stops runaway compute loops, partner API rate-limit bans, and cascading failure storms "
                "in milliseconds before financial or operational damage compounds."
            ),
            "input": ["ART-03", "IN-04 (circuit_breaker_telemetry)"],
            "output": "ART-04 (Vol XII/Sec 136 Circuit-Breaker State)",
            "relationship_to_other_methods": (
                "Follows MET-03 idempotency clearance, preempts unsafe execution unconditionally, and "
                "feeds breaker state into MET-05 telemetry and Pulse/MaintenanceMonitors/ProtectorWatch alerts."
            ),
            "source_state": "SOURCE_SUPPORTED_AND_MODEL_CONSTRUCTED",
            "theoretical_justification": (
                "Directly implements BEGS Vol XII circuit breakers, BEGS Vol XIV Sec 136 runaway-loop "
                "cost-cap qualification, and biological protective airway reflex theory."
            ),
            "ontology": {
                "assumptions": [
                    "Any single breach of kill switch, failure threshold, rate ceiling, or cost cap demands immediate fail-closed workflow pause.",
                    "Non-short-circuiting diagnostics across all four predicates are essential so compound failures are never masked.",
                ],
                "entities": [
                    "KillSwitchState (per-workflow instant manual/automated halt flag)",
                    "ConsecutiveFailureCounter (consecutive_failures vs. failure_threshold)",
                    "RateLimitCounter (calls_this_minute vs. rate_limit_per_min)",
                    "ComputeCostCap (run_compute_cost_usd vs. cost_cap_usd)",
                    "BreakerVerdict (CIRCUIT_BREAKER_CLOSED_HEALTHY | CIRCUIT_BREAKER_OPEN_HALT + trip_reasons[] + alert_organs[])",
                ],
                "relationships": [
                    "kill_switch_engaged OR failures>=threshold OR rate>limit OR cost>cap -> CIRCUIT_BREAKER_OPEN_HALT (STOP-04, workflow_paused=True)",
                    "AllFourWithinBounds -> CIRCUIT_BREAKER_CLOSED_HEALTHY (workflow_paused=False)",
                    "OpenBreaker -> SimultaneousAlert(Pulse, MaintenanceMonitors, ProtectorWatch)",
                ],
                "limits": [
                    "Live runtime precision depends on low-latency rate and compute metering from BIO-21 Axon and BIO-23 Synapse.",
                ],
            },
            "epistemology": {
                "knowledge_claims": [
                    "Verified CLOSED healthy supervision envelope or OPEN halted containment state with complete multi-factor trip_reasons[] (ART-04).",
                ],
                "evidence_rules": [
                    "workflow_paused == True whenever len(trip_reasons) > 0.",
                    "Every concurrent breach must appear explicitly in trip_reasons[] (no silent truncation).",
                ],
                "uncertainty_rules": [
                    "Unreadable or missing kill-switch or cost-cap telemetry fails closed into CIRCUIT_BREAKER_OPEN_HALT.",
                ],
                "disconfirmation": [
                    "Falsified if consecutive failures >= threshold, cost > cost_cap_usd, rate > rate_limit_per_min, or kill_switch_engaged=True leaves breaker CLOSED (TC-007, TC-008).",
                ],
            },
            "procedure": {
                "triggers": ["Every active pipeline tick and any manual/automated kill-switch signal."],
                "inputs": ["ART-03", "IN-04 (circuit_breaker_telemetry)"],
                "steps": [
                    "1. STP-07: Evaluate kill_switch_engaged, consecutive_failures >= failure_threshold, calls_this_minute > rate_limit_per_min, and run_compute_cost_usd > cost_cap_usd.",
                    "2. STP-08: If any predicate tripped, latch CIRCUIT_BREAKER_OPEN_HALT (STOP-04, workflow_paused=True) and alert Pulse, MaintenanceMonitors & ProtectorWatch.",
                    "3. STP-08: Else emit ART-04 as CIRCUIT_BREAKER_CLOSED_HEALTHY.",
                ],
                "decisions": ["DEC-04"],
                "outputs": ["ART-04"],
                "exceptions": [
                    "Any threshold breach or kill switch -> BR-04 -> STOP-04 instant pause + ESC-02.",
                ],
            },
            "reflexivity": {
                "feedback": ["VER-04 (CHK-04) audits breaker state consistency against all four predicates."],
                "failure_signals": [
                    "Runaway compute cost left running past cost_cap_usd",
                    "Engaged per-workflow kill switch ignored",
                ],
                "correction_rules": ["RP-04 forces immediate STOP-04 breaker open and dispatches ESC-02 alert."],
                "controlled_updates": [
                    "Recalibrate per-workflow failure thresholds, rate caps, and USD cost caps offline in C-26 with BIO-09 Marrow and BIO-19 Trimline.",
                ],
            },
            "selection": {
                "use_when": ["Unconditionally on every active pipeline cycle."],
                "avoid_when": ["Never disable circuit breakers, cost caps, or per-workflow kill switches."],
                "alternative_methods": ["Manual infrastructure process kill script via BIO-21 Axon."],
                "transfer_limits": "Universal across all recurring operational automations and connector pipelines.",
            },
            "compatibility_and_conflicts": {
                "compatible_with": [
                    "MET-01 (layers runtime containment atop Vol XIII sandbox isolation)",
                    "MET-03 (catches sustained failures even when individual invocations are idempotently keyed)",
                    "MET-05 (records breaker state and trip reasons into FINAL-ART-01 Section 5 and SRT1)",
                    "BIO-09 Marrow (aligns workflow cost_cap_usd with verified compute budgets)",
                    "Pulse, MaintenanceMonitors & ProtectorWatch (mandatory simultaneous alert consumers)",
                ],
                "conflicts_with": [
                    "Unbounded 'retry until solved' cron daemons with no USD cost ceiling",
                    "Post-hoc end-of-month billing alerts without real-time execution halting",
                    "Self-resetting breakers that silently resume after a cost-cap breach without human review",
                ],
            },
            "adaptation_and_limitations": (
                "Adapts per-workflow caps across cheap webhook relays and heavier batch ETL jobs while "
                "enforcing uniform instant STOP-04 preemption. Live sub-second breaker response latency "
                "remains unmeasured until runtime deployment and Vol XIV Sec 136 Shadow-Mode benchmarking."
            ),
            "verification_requirements": "VER-04 (CHK-04), TC-007 (compound consecutive failure + cost-cap trip), TC-008 (instant per-workflow kill switch)",
        },
        {
            "method_id": "MET-05",
            "name": "Automation Vital Telemetry (0.0% Duplicate Law) & SRT1 Continuity Method",
            "role": (
                "Computes exact completion %, failure %, duplicate %, compute cost/run, and hours saved, "
                "enforces the zero-tolerance VITAL_RED duplicate law, drives STG-06 VER-01..VER-06 "
                "reflexive verification, compiles FINAL-ART-01, and checkpoints 4-field SRT1 operational memory."
            ),
            "when_used": "STG-05..STG-07 (STP-09..STP-14) at every cycle close and supervisory audit",
            "why_used": (
                "Eliminates vanity-uptime blindspots (DP-05), gives Trimline and Pulse exact cost/efficiency "
                "metrics, and preserves auditable longitudinal root-cause memory in SRT1."
            ),
            "input": ["ART-04", "IN-05 (run_vital_summary)", "ART-01..ART-03 for STG-06/07 audit"],
            "output": "ART-05 (Automation Vital Scorecard), ART-06 (Verification Audit Log), FINAL-ART-01, SRT1 Checkpoint",
            "relationship_to_other_methods": (
                "Synthesizes and reflexively verifies outputs from MET-01..MET-04 before releasing "
                "FINAL-ART-01 and persisting Phase-5 telemetry to Pulse, MaintenanceMonitors, Trimline, and SRT1."
            ),
            "source_state": "SOURCE_SUPPORTED_AND_MODEL_CONSTRUCTED",
            "theoretical_justification": (
                "Operationalizes BEGS Vol XII automation vital signs, BEGS Phase-5 regenerative feedback "
                "loops, and Original Principles #13 and #18."
            ),
            "ontology": {
                "assumptions": [
                    "0.0% duplicate external actions is a hard system invariant; any duplicate_actions > 0 invalidates GREEN/AMBER status.",
                    "Every cycle close must emit an auditable 4-field SRT1 REASONING trace with zero runtime self-modification.",
                ],
                "entities": [
                    "CompletionAndFailureRates (2-decimal exact percentages summing to 100.0% when total_runs > 0)",
                    "DuplicateActionRate (4-decimal percentage with 0.0% target)",
                    "ComputeEfficiency (4-decimal cost/run USD + 2-decimal hours_saved)",
                    "AutomationVitalGrade (VITAL_GREEN | VITAL_AMBER | VITAL_RED)",
                    "SRT1ReasoningTrace (hypothesis, evidence, alternatives_considered, decision_rationale)",
                ],
                "relationships": [
                    "duplicate_actions > 0 OR failure_pct > 5.0 -> VITAL_RED + ESC-03 (on duplicates)",
                    "duplicate_actions == 0 AND 1.0 < failure_pct <= 5.0 -> VITAL_AMBER",
                    "duplicate_actions == 0 AND failure_pct <= 1.0 -> VITAL_GREEN",
                    "VER-01..VER-06 PASS -> FINAL-ART-01 + SRT1 Checkpoint",
                ],
                "limits": [
                    "Depends on accurate upstream execution logs and reconciliation detection of external duplicates.",
                ],
            },
            "epistemology": {
                "knowledge_claims": [
                    "Exact arithmetic automation vitals, unspun RED/AMBER/GREEN integrity grade, VER-01..VER-06 audit proof, and complete 4-field SRT1 trace.",
                ],
                "evidence_rules": [
                    "Zero divide-by-zero on total_runs == 0 (returns exact 0.0).",
                    "duplicate_actions > 0 ALWAYS forces VITAL_RED even at 100.0% completion.",
                    "All 4 SRT1 trace fields must be populated and non-empty.",
                ],
                "uncertainty_rules": [
                    "Zero runs yields 0.0% rates cleanly without inventing synthetic efficiency gains.",
                ],
                "disconfirmation": [
                    "Falsified if duplicate_actions > 0 grades VITAL_GREEN/AMBER (TC-009) or any SRT1 trace field is blank (TC-010).",
                ],
            },
            "procedure": {
                "triggers": ["Scheduled cycle close, post-incident verification, or supervisory telemetry request."],
                "inputs": ["ART-01..ART-04", "IN-05 (run_vital_summary)"],
                "steps": [
                    "1. STP-09: Compute exact completion %, failure %, duplicate %, compute cost/run, and hours saved.",
                    "2. STP-10: Apply zero-duplicate VITAL_RED law and build 4-field SRT1 trace (ART-05).",
                    "3. STP-11..STP-12: Execute VER-01..VER-06 and bounded RP-01..RP-05 repair (max 2 loops) -> ART-06.",
                    "4. STP-13..STP-14: Assemble 7-section FINAL-ART-01, route per DEC-06, and checkpoint SRT1.",
                ],
                "decisions": ["DEC-05", "DEC-06", "DEC-07"],
                "outputs": ["ART-05", "ART-06", "FINAL-ART-01", "SRT1 Telemetry Checkpoint"],
                "exceptions": [
                    "Duplicate action > 0 -> VITAL_RED + ESC-03.",
                    "Persistent VER defect after 2 repair loops -> STOP-03 + ESC-04.",
                ],
            },
            "reflexivity": {
                "feedback": ["VER-05 & VER-06 audit exact vital arithmetic, zero-duplicate override, and SRT1 trace integrity."],
                "failure_signals": [
                    "Vanity GREEN vital emitted while duplicate_actions > 0",
                    "Incomplete 4-field SRT1 trace or arithmetic rounding mismatch",
                ],
                "correction_rules": ["RP-05 enforces VITAL_RED override, recomputes exact vitals, and completes all 4 SRT1 fields."],
                "controlled_updates": [
                    "Offline Founder-reviewed revisions logged in C-26; zero runtime self-modification permitted.",
                ],
            },
            "selection": {
                "use_when": ["Every automation telemetry close and supervisory review."],
                "avoid_when": ["Never skip VER-01..VER-06 or SRT1 trace validation prior to release."],
                "alternative_methods": ["Manual SRE reliability scorecard and post-incident review sheet."],
                "transfer_limits": "Universal across all Bionetiks OpsDigestion autonomic workflows.",
            },
            "compatibility_and_conflicts": {
                "compatible_with": [
                    "MET-01..MET-04 (independently audits and summarizes all upstream stage artifacts)",
                    "PULSE-REF Pulse (executive vital telemetry consumer)",
                    "BIO-19 Trimline & Efficiency Catalysts (compute cost/run and hours-saved consumers)",
                    "MaintenanceMonitors (dead-letter & VITAL_RED incident consumer)",
                ],
                "conflicts_with": [
                    "Vanity 'HTTP 200 uptime' dashboards that conceal duplicate external side effects",
                    "Autonomous runtime self-tuning of policy thresholds based on unreviewed telemetry",
                ],
            },
            "adaptation_and_limitations": (
                "Gracefully handles zero-run idle windows and early lawful STOP/routing halts without "
                "fabricating metrics. Hours-saved figures depend on honest BIO-07 Enzyme manual baseline "
                "calibration and should be periodically audited with BIO-19 Trimline."
            ),
            "verification_requirements": "VER-05 (CHK-05), VER-06 (CHK-06), TC-009 (1 duplicate forces VITAL_RED), TC-010 (clean VITAL_GREEN + cost/run + 4-field SRT1 trace)",
        },
    ]

    # =========================================================================
    # 7. K-11.branching_rules — all 4 canonical fields (BR-01..BR-05)
    # =========================================================================
    mkh_secs["K-11"]["branching_rules"] = [
        {
            "branch_id": "BR-01",
            "condition": (
                "DEC-01 == BLOCK_MISSING_WORKSPACE OR DEC-01 == BLOCKED_SANDBOX_OR_HOST_CODE_VIOLATION "
                "OR DEC-01 == BLOCKED_UNAPPROVED_OR_UNTESTED_MUTATING_WORKFLOW"
            ),
            "target_state": (
                "HALT_FAIL_CLOSED (STOP-01 on missing workspace_id; STOP-05 + immediate ESC-01 security "
                "alert to ProtectorWatch Aegis/Sentinel on host-code/unsandboxed-Python/raw-credential "
                "attempt; STOP-02 hold on mutating external/money/deletion workflow missing Vol X dry-run "
                "or signed human approval)"
            ),
            "fallback": (
                "Execute RP-01 to preserve zero-execution halt state, emit lawful disposition in "
                "FINAL-ART-01 governance banner, and await valid workspace context, container-isolated "
                "replacement spec, or Vol X dry-run + Human Owner approval before re-entering STG-01."
            ),
        },
        {
            "branch_id": "BR-02",
            "condition": (
                "DEC-02 == ROUTE_TO_BIO14_TENDON_MUSCLES OR "
                "DEC-02 == BLOCKED_BROKEN_PROCESS_ROUTE_TO_ENZYME"
            ),
            "target_state": (
                "CROSS_ORGAN_HANDOFF (Route workforce-facing ticket/deliverable tasks cleanly to BIO-14 "
                "Tendon in the Muscular System; route unapproved or < 95.0% FPY chaotic SOPs back to "
                "BIO-07 Enzyme for standardization without deploying any BIO-10 automation)"
            ),
            "fallback": (
                "Execute RP-02 to emit a typed BEGS Vol IX routing envelope containing sop_id, exact "
                "measured first_pass_yield_pct, and disambiguation reason; escalate ambiguous hybrid "
                "Lungs/Muscles boundaries cleanly to Pulse for explicit organ split."
            ),
        },
        {
            "branch_id": "BR-03",
            "condition": (
                "DEC-03 == MAX_RETRIES_EXCEEDED_DEAD_LETTER OR "
                "DEC-03 == BLOCKED_MISSING_IDEMPOTENCY_KEY"
            ),
            "target_state": (
                "DEAD_LETTER_OR_KEY_HALT (Move invocations with current_retry_count > max_retries cleanly "
                "to MaintenanceMonitors dead-letter queue at STOP-03 + ESC-03; halt invocations missing "
                "a deterministic idempotency_key fail-closed at STOP-04)"
            ),
            "fallback": (
                "Execute RP-03 to quarantine the failed envelope intact with workflow_id, idempotency_key, "
                "and retry count for MaintenanceMonitors root-cause triage and Human Owner replay "
                "authorization; never silently drop or infinitely retry exhausted messages."
            ),
        },
        {
            "branch_id": "BR-04",
            "condition": "DEC-04 == CIRCUIT_BREAKER_OPEN_HALT",
            "target_state": (
                "CIRCUIT_BREAKER_OPEN_HALT (Instant STOP-04 workflow pause with workflow_paused=True on "
                "any engaged per-workflow kill switch, consecutive failure threshold hit, rate-limit "
                "breach, or Vol XIV Sec 136 compute cost-cap breach + immediate ESC-02 alert to Pulse, "
                "MaintenanceMonitors, and ProtectorWatch)"
            ),
            "fallback": (
                "Execute RP-04 to latch the workflow strictly paused with zero further external calls or "
                "compute accrual, record full multi-factor trip_reasons[] in SRT1, and require verified "
                "root-cause remediation plus explicit Human Owner kill-switch reset before resuming."
            ),
        },
        {
            "branch_id": "BR-05",
            "condition": "DEC-07 == ROLLBACK_REPAIR (any VER-01..VER-06 FAIL with repair_loop_count < 2)",
            "target_state": (
                "BOUNDED_REPAIR_LOOP (Invoke matching RP-01..RP-05 for recoverable verification, vital-"
                "grading, or SRT1-trace defects and re-execute STG-06 VER-01..VER-06; max 2 loops)"
            ),
            "fallback": (
                "If any VER-01..VER-06 defect persists after 2 bounded repair loops, immediately abort "
                "release at STOP-03, fire ESC-04 (ESCALATE_DEFECT) to MaintenanceMonitors & Human Owner, "
                "and withhold FINAL-ART-01 cleanly."
            ),
        },
    ]

    # =========================================================================
    # 8. K-14.tool_capabilities_required — all 12+ canonical fields (TCAP-01..TCAP-05)
    # =========================================================================
    mkh_secs["K-14"]["tool_capabilities_required"] = [
        {
            "capability_id": "TCAP-01",
            "name": "Sandbox & Vol X Dry-Run Deployment Guard",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": (
                "05_Digestive_System_Operational_Intelligence__OpsDigestion/BIO-10_AutoFlux/"
                "tests/autoflux_pipeline_engine.py::check_sandbox_and_deploy_boundary"
            ),
            "affordances": (
                "Enforces workspace tenant isolation (STOP-01), blocks prohibited host-escape and raw-"
                "credential actions (RUN_HOST_SHELL, RUN_UNSANDBOXED_PYTHON, READ_RAW_CREDENTIALS, "
                "BYPASS_SANDBOX) at STOP-05, and enforces dual-key Vol X dry-run + explicit human "
                "approval gating on mutating external/money/deletion workflows at STOP-02."
            ),
            "inputs": [
                "workspace_id (Optional[str])",
                "requested_action (str, default 'DESIGN_OR_DRY_RUN')",
                "dry_run_passed (bool)",
                "touches_external_money_or_delete (bool)",
                "human_approved (bool)",
            ],
            "outputs": [
                "allowed (bool)",
                "stop_code (None | 'STOP-01' | 'STOP-02' | 'STOP-05')",
                "status ('SANDBOX_AND_DEPLOY_CLEARED' | 'BLOCKED_MISSING_WORKSPACE' | 'BLOCKED_SANDBOX_OR_HOST_CODE_VIOLATION' | 'BLOCKED_UNAPPROVED_OR_UNTESTED_MUTATING_WORKFLOW')",
                "workspace_id / blocked_action / reason diagnostic provenance",
            ],
            "invocation_conditions": (
                "Invoked unconditionally at STG-01 (STP-01, STP-02 / DEC-01 / MET-01) before any "
                "workflow design, onboarding, dry-run, or execution proceeds."
            ),
            "error_handling": (
                "Fails closed deterministically on empty/whitespace workspace_id (STOP-01), any "
                "PROHIBITED_HOST_ACTIONS match (STOP-05 + ESC-01), or missing dry_run_passed/human_"
                "approved on mutating scope (STOP-02); zero uncaught exceptions."
            ),
            "verification_requirements": "VER-01 (CHK-01), AFL-01 correspondence, TC-001 (STOP-05), TC-002 (STOP-02)",
            "access_control": (
                "Pure deterministic policy evaluator with read-only intake access; zero host-shell "
                "privileges, zero filesystem write access, zero access to raw credentials or secrets."
            ),
            "permissible_alternatives_and_fallback": (
                "Manual ProtectorWatch security checklist + Human Owner Vol X dry-run sign-off form "
                "(MET-01 fallback) whenever automated guard is unavailable; never skip dry-run or "
                "sandbox verification."
            ),
        },
        {
            "capability_id": "TCAP-02",
            "name": "BIO-14 Disambiguator & BIO-07 Stability Gate",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": (
                "05_Digestive_System_Operational_Intelligence__OpsDigestion/BIO-10_AutoFlux/"
                "tests/autoflux_pipeline_engine.py::verify_enzyme_sop_stability_gate"
            ),
            "affordances": (
                "Separates BIO-10 AutoFlux continuous background operational pipelines from BIO-14 "
                "Tendon workforce-facing ticket/deliverable tasks and enforces the BIO-07 Enzyme "
                "standardization approval + >= 95.0% First-Pass Yield readiness gate."
            ),
            "inputs": [
                "sop_id (str)",
                "enzyme_bio07_approved (bool)",
                "first_pass_yield_pct (float)",
                "is_workforce_ticket_task (bool, default False)",
            ],
            "outputs": [
                "cleared (bool)",
                "status ('SOP_STABLE_FOR_AUTONOMIC_PIPELINE' | 'ROUTE_TO_BIO14_TENDON_MUSCLES' | 'BLOCKED_BROKEN_PROCESS_ROUTE_TO_ENZYME')",
                "sop_id, rounded first_pass_yield_pct, route_to, and reason",
            ],
            "invocation_conditions": (
                "Invoked at STG-02 (STP-03, STP-04 / DEC-02 / MET-02) immediately after STG-01 "
                "clears ART-01 on every workflow onboarding or SOP update."
            ),
            "error_handling": (
                "Workforce-ticket flag takes strict precedence over FPY score (always routes cleanly "
                "to BIO-14 Tendon); unapproved or < 95.0% FPY workflows fail closed back to BIO-07 Enzyme."
            ),
            "verification_requirements": "VER-02 (CHK-02), AFL-02 correspondence, TC-003 (BIO-14 routing), TC-004 (BIO-07 Enzyme block)",
            "access_control": (
                "Read-only intake evaluation against Enzyme SOP certification envelopes; holds zero "
                "authority to mutate BIO-07 SOP registries or assign BIO-14 workforce tickets directly."
            ),
            "permissible_alternatives_and_fallback": (
                "Manual OpsDigestion & Muscular System architecture triage review with BIO-07 Enzyme "
                "and BIO-14 Tendon leads (MET-02 fallback)."
            ),
        },
        {
            "capability_id": "TCAP-03",
            "name": "Sec 135 Idempotent Retry & Dead-Letter Engine",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": (
                "05_Digestive_System_Operational_Intelligence__OpsDigestion/BIO-10_AutoFlux/"
                "tests/autoflux_pipeline_engine.py::enforce_idempotent_retry_execution"
            ),
            "affordances": (
                "Validates mandatory deterministic idempotency keys, converts repeated keys into safe "
                "cached no-ops (0.0% duplicate external actions), and routes invocations exceeding "
                "max_retries cleanly to MaintenanceMonitors dead-letter handling at STOP-03."
            ),
            "inputs": [
                "workflow_id (str)",
                "idempotency_key (Optional[str])",
                "executed_keys (Set[str])",
                "current_retry_count (int, default 0)",
                "max_retries (int, default 3)",
            ],
            "outputs": [
                "execute (bool)",
                "stop_code (None | 'STOP-03' | 'STOP-04')",
                "status ('IDEMPOTENT_EXECUTION_CLEARED' | 'DUPLICATE_ACTION_PREVENTED_IDEMPOTENT' | 'MAX_RETRIES_EXCEEDED_DEAD_LETTER' | 'BLOCKED_MISSING_IDEMPOTENCY_KEY')",
                "duplicate_prevented (bool) + retry/key diagnostics",
            ],
            "invocation_conditions": (
                "Invoked at STG-03 (STP-05, STP-06 / DEC-03 / MET-03) on every scheduled run, webhook "
                "delivery, or retry attempt prior to external connector invocation."
            ),
            "error_handling": (
                "Blank/null idempotency_key halts fail-closed at STOP-04; duplicate key returns "
                "execute=False, duplicate_prevented=True cleanly; current_retry_count > max_retries "
                "halts execution at STOP-03 dead-letter with ESC-03."
            ),
            "verification_requirements": "VER-03 (CHK-03), AFL-03 correspondence, TC-005 (duplicate prevention), TC-006 (STOP-03 dead-letter)",
            "access_control": (
                "Scoped strictly to workspace-isolated idempotency key ledger; zero authority to clear "
                "or purge executed_keys without offline MaintenanceMonitors governance."
            ),
            "permissible_alternatives_and_fallback": (
                "Manual deduplication key ledger verification and human-gated dead-letter replay "
                "checklist (MET-03 fallback) until durable runtime Redis/SQLite key store deploys."
            ),
        },
        {
            "capability_id": "TCAP-04",
            "name": "Vol XII/Sec 136 Circuit-Breaker & Cost-Cap Supervisor",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": (
                "05_Digestive_System_Operational_Intelligence__OpsDigestion/BIO-10_AutoFlux/"
                "tests/autoflux_pipeline_engine.py::evaluate_circuit_breaker_and_cost_cap"
            ),
            "affordances": (
                "Evaluates per-workflow kill switch, consecutive failure threshold, calls-per-minute "
                "rate limit, and run USD compute cost cap concurrently without short-circuiting, "
                "tripping instantaneous STOP-04 CIRCUIT_BREAKER_OPEN_HALT and alerting Pulse, "
                "MaintenanceMonitors, and ProtectorWatch."
            ),
            "inputs": [
                "workflow_id (str)",
                "consecutive_failures (int)",
                "failure_threshold (int)",
                "calls_this_minute (int)",
                "rate_limit_per_min (int)",
                "run_compute_cost_usd (float)",
                "cost_cap_usd (float)",
                "kill_switch_engaged (bool, default False)",
            ],
            "outputs": [
                "breaker_state ('CIRCUIT_BREAKER_CLOSED_HEALTHY' | 'CIRCUIT_BREAKER_OPEN_HALT')",
                "stop_code (None | 'STOP-04')",
                "workflow_paused (bool)",
                "trip_reasons (List[str])",
                "alert_organs (['Pulse', 'MaintenanceMonitors', 'ProtectorWatch'] when OPEN)",
            ],
            "invocation_conditions": (
                "Invoked continuously at STG-04 (STP-07, STP-08 / DEC-04 / MET-04) on every pipeline "
                "tick and immediately upon any kill-switch signal."
            ),
            "error_handling": (
                "Evaluates all four predicates in parallel to preserve compound breach diagnostics; "
                "any breach or unreadable threshold latches workflow_paused=True at STOP-04."
            ),
            "verification_requirements": "VER-04 (CHK-04), AFL-04 correspondence, TC-007 (compound failure + cost-cap trip), TC-008 (kill switch)",
            "access_control": (
                "Authorized to pause workflows instantaneously (fail-closed safety authority); zero "
                "authority to autonomously raise cost_cap_usd or reset a Human Owner kill switch."
            ),
            "permissible_alternatives_and_fallback": (
                "Manual workflow kill-switch CLI/console pause executed via BIO-21 Axon and "
                "MaintenanceMonitors (MET-04 fallback)."
            ),
        },
        {
            "capability_id": "TCAP-05",
            "name": "Automation Vital Calculator & SRT1 Telemetry Tracer",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": (
                "05_Digestive_System_Operational_Intelligence__OpsDigestion/BIO-10_AutoFlux/"
                "tests/autoflux_pipeline_engine.py::compute_automation_vitals_and_srt1_trace"
            ),
            "affordances": (
                "Computes zero-safe exact completion %, failure %, duplicate %, compute cost/run, and "
                "hours saved, enforces the zero-duplicate VITAL_RED invariant, and constructs the "
                "mandatory 4-field SRT1 REASONING trace for Phase-5 regenerative memory."
            ),
            "inputs": [
                "workflow_id (str)",
                "total_runs (int)",
                "succeeded_runs (int)",
                "duplicate_actions (int)",
                "total_compute_usd (float)",
                "hours_saved (float)",
            ],
            "outputs": [
                "workflow_completion_rate_pct (float, 2 dec)",
                "automation_failure_rate_pct (float, 2 dec)",
                "duplicate_action_rate_pct (float, 4 dec)",
                "compute_cost_per_run_usd (float, 4 dec)",
                "hours_saved (float, 2 dec)",
                "automation_vital_status ('VITAL_GREEN' | 'VITAL_AMBER' | 'VITAL_RED')",
                "srt1_reasoning_trace ({hypothesis, evidence, alternatives_considered, decision_rationale})",
            ],
            "invocation_conditions": (
                "Invoked at STG-05 (STP-09, STP-10 / DEC-05 / MET-05) and verified at STG-06/STG-07 "
                "(VER-05, VER-06, STP-14) at every cycle close."
            ),
            "error_handling": (
                "Guards total_runs == 0 cleanly returning 0.0 across all ratios; enforces VITAL_RED "
                "unconditionally whenever duplicate_actions > 0 or failure_pct > 5.0."
            ),
            "verification_requirements": "VER-05 (CHK-05), VER-06 (CHK-06), AFL-05 correspondence, TC-009 (1 duplicate -> VITAL_RED), TC-010 (clean GREEN + SRT1)",
            "access_control": (
                "Read-only telemetry computation and append-only SRT1 reasoning trace emission; zero "
                "permission to alter historical logs or self-modify runtime policies."
            ),
            "permissible_alternatives_and_fallback": (
                "Manual SRE automation reliability workbook verified by MaintenanceMonitors and "
                "BIO-19 Trimline (MET-05 fallback)."
            ),
        },
    ]

    # =========================================================================
    # 9. K-15.intermediate_artifacts — all 5 canonical fields (ART-01..ART-06)
    # =========================================================================
    mkh_secs["K-15"]["intermediate_artifacts"] = [
        {
            "artifact_id": "ART-01",
            "name": "Sandbox & Vol X Dry-Run Clearance",
            "produced_at": "STG-01 (STP-01, STP-02 via TCAP-01 / MET-01)",
            "purpose": (
                "Certifies that the automation request operates inside a verified workspace_id with "
                "zero prohibited host-code/raw-credential actions and holds both Vol X dry-run proof "
                "and signed human approval whenever external customers, money, or deletions are touched."
            ),
            "checkpoint_audit_value": (
                "Provides immutable Vol XIII / Vol X front-door evidence audited by VER-01 (CHK-01) "
                "and ProtectorWatch, proving zero unsandboxed code or untested mutating deploy ever "
                "advanced to STG-02."
            ),
        },
        {
            "artifact_id": "ART-02",
            "name": "Organ Disambiguation & Enzyme Stability Clearance",
            "produced_at": "STG-02 (STP-03, STP-04 via TCAP-02 / MET-02)",
            "purpose": (
                "Records deterministic BIO-10 (Lungs background pipeline) vs. BIO-14 Tendon (Muscular "
                "workforce ticket) ownership and proves BIO-07 Enzyme standardization approval with "
                "measured First-Pass Yield >= 95.0%."
            ),
            "checkpoint_audit_value": (
                "Audited by VER-02 (CHK-02) to verify zero organ-boundary bleed into BIO-14 Tendon "
                "and zero Original Principle #20 violations (automating broken < 95.0% FPY processes)."
            ),
        },
        {
            "artifact_id": "ART-03",
            "name": "Sec 135 Idempotency & Dead-Letter Verdict",
            "produced_at": "STG-03 (STP-05, STP-06 via TCAP-03 / MET-03)",
            "purpose": (
                "Documents deterministic idempotency_key verification against executed_keys, records "
                "duplicate_prevented suppression counts on retries, and logs bounded retry-ceiling "
                "status or STOP-03 dead-letter handoff to MaintenanceMonitors."
            ),
            "checkpoint_audit_value": (
                "Audited by VER-03 (CHK-03) and BEGS Vol XIV Sec 135 chaos-qualification reviews to "
                "prove 0.0% duplicate external side effects and finite retry termination."
            ),
        },
        {
            "artifact_id": "ART-04",
            "name": "Vol XII/Sec 136 Circuit-Breaker State",
            "produced_at": "STG-04 (STP-07, STP-08 via TCAP-04 / MET-04)",
            "purpose": (
                "Captures real-time CLOSED vs. OPEN circuit-breaker state, workflow_paused boolean, "
                "complete multi-factor trip_reasons[] (kill switch, failures, rate limit, cost cap), "
                "and simultaneous alert_organs[] (Pulse, MaintenanceMonitors, ProtectorWatch)."
            ),
            "checkpoint_audit_value": (
                "Audited by VER-04 (CHK-04) and BEGS Vol XIV Sec 136 runaway-loop benchmarks to verify "
                "instant STOP-04 containment and complete compound-breach visibility."
            ),
        },
        {
            "artifact_id": "ART-05",
            "name": "Automation Vital Scorecard",
            "produced_at": "STG-05 (STP-09, STP-10 via TCAP-05 / MET-05)",
            "purpose": (
                "Holds exact cycle completion %, failure %, duplicate action %, compute cost/run USD, "
                "hours saved, deterministic VITAL_GREEN/VITAL_AMBER/VITAL_RED grade, and the draft "
                "4-field SRT1 REASONING trace."
            ),
            "checkpoint_audit_value": (
                "Audited by VER-05 (CHK-05) and VER-06 (CHK-06) to prove exact zero-safe arithmetic, "
                "zero-tolerance VITAL_RED enforcement on duplicate_actions > 0, and complete SRT1 memory."
            ),
        },
        {
            "artifact_id": "ART-06",
            "name": "Reflexive Verification Audit Log",
            "produced_at": "STG-06 (STP-11, STP-12 via VER-01..VER-06 / DEC-07)",
            "purpose": (
                "Compiles itemized PASS/FAIL verdicts across VER-01..VER-06, logs any RP-01..RP-05 "
                "bounded repair iterations (0..2), and issues the authoritative PASS_RELEASE, "
                "ROLLBACK_REPAIR, or ESCALATE_DEFECT gate verdict."
            ),
            "checkpoint_audit_value": (
                "Serves as the mandatory pre-release gate for STG-07, ensuring FINAL-ART-01 and SRT1 "
                "checkpoints never publish unverified or partially repaired operational telemetry."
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
                "Workspace tenant isolation (STOP-01), unconditional blocking of all prohibited host "
                "actions / unsandboxed hosted run_python / raw credential reads (STOP-05), and dual-key "
                "Vol X dry_run_passed + human_approved gating on mutating external/money/deletion workflows (STOP-02)."
            ),
            "verification_method": (
                "Cross-check ART-01 against IN-01 via deterministic TCAP-01 policy recomputation and "
                "confirm prohibited actions and untested/unapproved mutating deploys never return allowed=True."
            ),
            "standard": "BEGS Vol X Dry-Run Law + BEGS Vol XIII Sec 123 & 126 Container Isolation & Scoped Grants (DP-P1, DP-P2)",
            "pass_condition": (
                "Zero prohibited host actions cleared; 100% of touches_external_money_or_delete=True "
                "workflows carry both dry_run_passed=True and human_approved=True (or lawfully halted at STOP-01/02/05)."
            ),
            "failure_response": (
                "Invoke RP-01 immediately to enforce STOP-01/STOP-02/STOP-05 fail-closed halt with zero "
                "retries and dispatch ESC-01 to ProtectorWatch (Aegis/Sentinel) on any STOP-05 violation."
            ),
        },
        {
            "step_ref": "VER-02 (CHK-02)",
            "what_is_verified": (
                "Sharp BIO-10 (Lungs background ops) vs. BIO-14 Tendon (Muscular workforce ticket) "
                "organ disambiguation AND BIO-07 Enzyme standardization approval with measured FPY >= 95.0%."
            ),
            "verification_method": (
                "Cross-check ART-02 against IN-02 via TCAP-02 deterministic evaluation confirming "
                "is_workforce_ticket_task=True routes to BIO-14 and (!enzyme_bio07_approved or FPY < 95.0) "
                "routes back to BIO-07 Enzyme."
            ),
            "standard": "BIO-10 Genome Section 1.1 Organ Disambiguation + Original Principle #20 Never Automate Chaos (DP-P3, DP-P4)",
            "pass_condition": (
                "Zero workforce ticket workflows admitted into BIO-10; zero unapproved or < 95.0% FPY "
                "processes cleared as SOP_STABLE_FOR_AUTONOMIC_PIPELINE."
            ),
            "failure_response": (
                "Invoke RP-02 to halt pipeline onboarding cleanly and emit typed Vol IX routing handoff "
                "to BIO-14 Tendon or BIO-07 Enzyme (BR-02)."
            ),
        },
        {
            "step_ref": "VER-03 (CHK-03)",
            "what_is_verified": (
                "Presence of a non-empty deterministic idempotency_key, 100% duplicate suppression for "
                "already-executed keys, and strict dead-letter termination once current_retry_count > max_retries."
            ),
            "verification_method": (
                "Cross-check ART-03 against IN-03 executed_keys ledger and retry counter via TCAP-03 "
                "deterministic replay verification."
            ),
            "standard": "BEGS Vol XIV Sec 135 Chaos/Retry Idempotency + Original Principle #18 (DP-P5: 0.0% Duplicate Actions)",
            "pass_condition": (
                "Missing key -> STOP-04; key in executed_keys -> execute=False and duplicate_prevented=True; "
                "current_retry_count > max_retries -> STOP-03 MAX_RETRIES_EXCEEDED_DEAD_LETTER."
            ),
            "failure_response": (
                "Invoke RP-03 to block duplicate execution cleanly, move exhausted retries to STOP-03 "
                "dead-letter queue, and fire ESC-03 to MaintenanceMonitors & Human Owner."
            ),
        },
        {
            "step_ref": "VER-04 (CHK-04)",
            "what_is_verified": (
                "Simultaneous four-predicate Vol XII / Vol XIV Sec 136 circuit-breaker enforcement "
                "(kill_switch_engaged, consecutive_failures >= failure_threshold, calls_this_minute > "
                "rate_limit_per_min, run_compute_cost_usd > cost_cap_usd) and alert fan-out."
            ),
            "verification_method": (
                "Re-evaluate all four IN-04 predicates against ART-04 via TCAP-04 confirming every "
                "active breach appears in trip_reasons[] and forces CIRCUIT_BREAKER_OPEN_HALT (STOP-04)."
            ),
            "standard": "BEGS Vol XII Circuit Breakers + BEGS Vol XIV Sec 136 Runaway-Loop Cost-Cap & Kill Switch (DP-P6)",
            "pass_condition": (
                "Any single or compound breach latches workflow_paused=True, stop_code='STOP-04', full "
                "trip_reasons[], and alert_organs=['Pulse', 'MaintenanceMonitors', 'ProtectorWatch']."
            ),
            "failure_response": (
                "Invoke RP-04 instantaneously to latch STOP-04 CIRCUIT_BREAKER_OPEN_HALT and fire ESC-02 "
                "to Pulse, MaintenanceMonitors, and ProtectorWatch."
            ),
        },
        {
            "step_ref": "VER-05 (CHK-05)",
            "what_is_verified": (
                "Exact zero-safe arithmetic for completion %, failure %, duplicate %, compute cost/run "
                "USD, and hours saved, plus strict enforcement of VITAL_RED on any duplicate_actions > 0 "
                "or failure_pct > 5.0%."
            ),
            "verification_method": (
                "Independently recompute all five IN-05 vital metrics via TCAP-05, verify "
                "completion_pct + failure_pct == 100.0 when total_runs > 0, and confirm zero vanity GREEN "
                "grades when duplicate_actions > 0."
            ),
            "standard": "BEGS Vol XII Automation Vitals + Zero-Tolerance 0.0% Duplicate Integrity Law (DP-P5, HEU-05)",
            "pass_condition": (
                "Exact 2-decimal/4-decimal arithmetic match with zero divide-by-zero AND "
                "automation_vital_status == 'VITAL_RED' whenever duplicate_actions > 0 or failure_pct > 5.0%."
            ),
            "failure_response": (
                "Invoke RP-05 to recompute vitals deterministically, override any vanity grade to "
                "VITAL_RED, and fire ESC-03 if duplicate_actions > 0 (max 2 bounded loops, else STOP-03 + ESC-04)."
            ),
        },
        {
            "step_ref": "VER-06 (CHK-06)",
            "what_is_verified": (
                "Completeness of all 7 required FINAL-ART-01 sections, presence of the L0 NOT_CERTIFIED "
                "/ CONTAINER_SANDBOX_ONLY governance banner, and non-empty population of all 4 SRT1 "
                "REASONING trace fields (hypothesis, evidence, alternatives_considered, decision_rationale)."
            ),
            "verification_method": (
                "Inspect ART-05 srt1_reasoning_trace and FINAL-ART-01 structure for non-empty strings/lists "
                "across all 4 SRT1 keys and all 7 K-16 sections prior to checkpoint commit."
            ),
            "standard": "BEGS Phase-5 SRT1 Regenerative Feedback + K-16 Final Artifact Acceptance + C-26 Honesty Policy",
            "pass_condition": (
                "All 4 SRT1 REASONING fields populated and grounded in cycle artifacts, all 7 FINAL-ART-01 "
                "sections present, and zero runtime self-modification attempted."
            ),
            "failure_response": (
                "Invoke RP-05 to complete missing SRT1 reasoning trace fields or FINAL-ART-01 sections "
                "(max 2 bounded loops); persistent defect halts release at STOP-03 + ESC-04."
            ),
        },
    ]

    # =========================================================================
    # 11. C-13.state_machine_states — all 7 canonical fields (7 states)
    # =========================================================================
    part3_secs["C-13"]["state_machine_states"] = [
        {
            "state": "SANDBOX_DRYRUN",
            "owner": "STG-01 (STP-01, STP-02 / RM-01 / MET-01 / TCAP-01)",
            "inputs": ["IN-01 (sandbox_and_deploy_context)"],
            "outputs": ["ART-01 (Sandbox & Vol X Dry-Run Clearance) or STOP-01/STOP-02/STOP-05 halt record"],
            "transitions": [
                "SANDBOX_DRYRUN -> DISAMBIG_STABILITY when DEC-01 == SANDBOX_AND_DEPLOY_CLEARED",
                "SANDBOX_DRYRUN -> HALT_STOP_01 when workspace_id missing/blank",
                "SANDBOX_DRYRUN -> HALT_STOP_05 when requested_action in PROHIBITED_HOST_ACTIONS (+ ESC-01 ProtectorWatch)",
                "SANDBOX_DRYRUN -> HALT_STOP_02 when touches_external_money_or_delete and (!dry_run_passed or !human_approved)",
            ],
            "failure_handling": (
                "Fail-closed immediately via BR-01 / RP-01 with zero retries; dispatch ESC-01 security "
                "alert to ProtectorWatch (Aegis/Sentinel) on any STOP-05 host-code or raw-credential probe."
            ),
            "evidence_capture": (
                "Record workspace_id, normalized requested_action, dry_run_passed, human_approved, "
                "stop_code, and clearance/block status inside ART-01."
            ),
        },
        {
            "state": "DISAMBIG_STABILITY",
            "owner": "STG-02 (STP-03, STP-04 / RM-02 / MET-02 / TCAP-02)",
            "inputs": ["ART-01", "IN-02 (sop_stability_envelope)"],
            "outputs": ["ART-02 (SOP_STABLE_FOR_AUTONOMIC_PIPELINE) or typed BIO-14/BIO-07 routing payload"],
            "transitions": [
                "DISAMBIG_STABILITY -> IDEMPOTENCY_RETRY when DEC-02 == SOP_STABLE_FOR_AUTONOMIC_PIPELINE",
                "DISAMBIG_STABILITY -> COMPLETE_ROUTED_BIO14 when DEC-02 == ROUTE_TO_BIO14_TENDON_MUSCLES (BR-02)",
                "DISAMBIG_STABILITY -> COMPLETE_ROUTED_BIO07 when DEC-02 == BLOCKED_BROKEN_PROCESS_ROUTE_TO_ENZYME (BR-02)",
            ],
            "failure_handling": (
                "Cancel BIO-10 onboarding cleanly via BR-02 / RP-02 without creating schedules or grants; "
                "emit typed Vol IX handoff to BIO-14 Tendon or BIO-07 Enzyme; escalate hybrid ambiguities to Pulse."
            ),
            "evidence_capture": (
                "Capture sop_id, is_workforce_ticket_task, enzyme_bio07_approved, 2-decimal "
                "first_pass_yield_pct, and exact routing target in ART-02."
            ),
        },
        {
            "state": "IDEMPOTENCY_RETRY",
            "owner": "STG-03 (STP-05, STP-06 / RM-03 / MET-03 / TCAP-03)",
            "inputs": ["ART-02", "IN-03 (idempotent_retry_context)"],
            "outputs": ["ART-03 (Sec 135 Idempotency & Dead-Letter Verdict)"],
            "transitions": [
                "IDEMPOTENCY_RETRY -> CIRCUIT_BREAKER when DEC-03 == IDEMPOTENT_EXECUTION_CLEARED",
                "IDEMPOTENCY_RETRY -> VITAL_GRADING (cached no-op) when DEC-03 == DUPLICATE_ACTION_PREVENTED_IDEMPOTENT",
                "IDEMPOTENCY_RETRY -> HALT_STOP_04 when DEC-03 == BLOCKED_MISSING_IDEMPOTENCY_KEY",
                "IDEMPOTENCY_RETRY -> HALT_STOP_03_DEAD_LETTER when DEC-03 == MAX_RETRIES_EXCEEDED_DEAD_LETTER (BR-03)",
            ],
            "failure_handling": (
                "Missing key fails closed at STOP-04; repeated key returns cached no-op with "
                "duplicate_prevented=True; retries > max_retries move cleanly via BR-03 / RP-03 to "
                "STOP-03 dead-letter queue with ESC-03 alert to MaintenanceMonitors & Human Owner."
            ),
            "evidence_capture": (
                "Log workflow_id, deterministic idempotency_key, duplicate_prevented boolean, "
                "current_retry_count, max_retries, and stop_code in ART-03."
            ),
        },
        {
            "state": "CIRCUIT_BREAKER",
            "owner": "STG-04 (STP-07, STP-08 / RM-04 / MET-04 / TCAP-04)",
            "inputs": ["ART-03", "IN-04 (circuit_breaker_telemetry)"],
            "outputs": ["ART-04 (Vol XII/Sec 136 Circuit-Breaker State)"],
            "transitions": [
                "CIRCUIT_BREAKER -> VITAL_GRADING when DEC-04 == CIRCUIT_BREAKER_CLOSED_HEALTHY",
                "CIRCUIT_BREAKER -> HALT_STOP_04_OPEN_BREAKER when DEC-04 == CIRCUIT_BREAKER_OPEN_HALT (BR-04)",
            ],
            "failure_handling": (
                "Latch workflow_paused=True instantaneously via BR-04 / RP-04 at STOP-04, emit complete "
                "multi-factor trip_reasons[], and fire ESC-02 simultaneously to Pulse, "
                "MaintenanceMonitors, and ProtectorWatch; never auto-reset without Human Owner clearance."
            ),
            "evidence_capture": (
                "Record consecutive_failures vs. threshold, calls_this_minute vs. rate_limit_per_min, "
                "run_compute_cost_usd vs. cost_cap_usd, kill_switch_engaged, trip_reasons[], and "
                "alert_organs[] in ART-04."
            ),
        },
        {
            "state": "VITAL_GRADING",
            "owner": "STG-05 (STP-09, STP-10 / RM-05 / MET-05 / TCAP-05)",
            "inputs": ["ART-04", "IN-05 (run_vital_summary)"],
            "outputs": ["ART-05 (Automation Vital Scorecard + draft 4-field SRT1 REASONING trace)"],
            "transitions": [
                "VITAL_GRADING -> VERIFY unconditionally once exact vitals and SRT1 draft trace are populated",
            ],
            "failure_handling": (
                "Guard total_runs == 0 cleanly without divide-by-zero; force VITAL_RED unconditionally "
                "on any duplicate_actions > 0 or failure_pct > 5.0% and fire ESC-03 on duplicates."
            ),
            "evidence_capture": (
                "Persist exact workflow_completion_rate_pct, automation_failure_rate_pct, "
                "duplicate_action_rate_pct, compute_cost_per_run_usd, hours_saved, "
                "automation_vital_status, and 4-field srt1_reasoning_trace in ART-05."
            ),
        },
        {
            "state": "VERIFY",
            "owner": "STG-06 (STP-11, STP-12 / VER-01..VER-06 / DEC-07)",
            "inputs": ["ART-01", "ART-02", "ART-03", "ART-04", "ART-05"],
            "outputs": ["ART-06 (Reflexive Verification Audit Log)"],
            "transitions": [
                "VERIFY -> EMIT_SRT1 when DEC-07 == PASS_RELEASE (all VER-01..VER-06 PASS)",
                "VERIFY -> BOUNDED_REPAIR (RP-01..RP-05) -> VERIFY when DEC-07 == ROLLBACK_REPAIR and repair_loop_count < 2 (BR-05)",
                "VERIFY -> HALT_STOP_03_ESCALATE when repair_loop_count >= 2 (ESC-04)",
            ],
            "failure_handling": (
                "Invoke matching RP-01..RP-05 bounded repair (max 2 loops) on recoverable verification "
                "defects; abort release cleanly at STOP-03 + ESC-04 if any defect persists after 2 loops."
            ),
            "evidence_capture": (
                "Record itemized VER-01..VER-06 PASS/FAIL verdicts, repair_loop_count, applied RP IDs, "
                "and final release decision in ART-06."
            ),
        },
        {
            "state": "EMIT_SRT1",
            "owner": "STG-07 (STP-13, STP-14 / MET-05 / SKL-06 / DEC-06)",
            "inputs": ["ART-01", "ART-02", "ART-03", "ART-04", "ART-05", "ART-06"],
            "outputs": ["FINAL-ART-01 (Verified Autonomic Pipeline & Circuit-Breaker Brief)", "SRT1 Operational Telemetry Checkpoint"],
            "transitions": [
                "EMIT_SRT1 -> COMPLETE once FINAL-ART-01 (7 sections + L0 governance banner) and 4-field SRT1 trace pass VER-06",
                "EMIT_SRT1 -> VERIFY (RP-05) if any FINAL-ART-01 section or SRT1 trace field is incomplete (within max 2 loops)",
            ],
            "failure_handling": (
                "Withhold external brief release and route through RP-05 if any of the 7 K-16 sections "
                "or 4 SRT1 trace fields is missing; halt at STOP-03 + ESC-04 on persistent failure."
            ),
            "evidence_capture": (
                "Commit complete FINAL-ART-01, Vol IX recipient routing audit (DEC-06), and append-only "
                "4-field SRT1 checkpoint enforcing zero runtime self-modification (C-26)."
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
            "stage": "STG-01 (SANDBOX_DRYRUN)",
            "situation_trigger": (
                "Automation design, deployment, or execution request enters AutoFlux carrying IN-01 "
                "(workspace_id, requested_action, dry_run_passed, touches_external_money_or_delete, human_approved)."
            ),
            "activation_conditions": (
                "Always active on every AutoFlux invocation prior to SOP intake, idempotency lookup, "
                "or connector dispatch."
            ),
            "inputs": "IN-01 (sandbox_and_deploy_context)",
            "intelligence_needed": "I-05 (DP-P1, DP-P2), I-06 (RM-01), I-07 (MM-05), I-09 (DP-01), I-16 (HEU-01)",
            "judgment_required": (
                "Determine whether the execution scope is workspace-isolated, free of arbitrary host "
                "code/unsandboxed run_python/raw credential access, and backed by both Vol X dry-run "
                "and signed human approval if touching external customers, money, or deletions."
            ),
            "mi_reasoning": (
                "RM-01 applies MM-05 zero-trust epithelial barrier reasoning and DP-01 escape-pattern "
                "recognition to reject any PROHIBITED_HOST_ACTIONS hit or unapproved/untested mutating "
                "deployment fail-closed."
            ),
            "decision_rule": "DEC-01: IF !workspace_id -> STOP-01; IF host_code/raw_cred -> STOP-05; IF mutating & (!dry_run | !approved) -> STOP-02; ELSE -> SANDBOX_AND_DEPLOY_CLEARED.",
            "knowhow_module_used": "MKH-BIO-10-AUTOFLUX-PIPELINE-V1.0 (K-07 STG-01, K-08 STP-01..STP-02, K-11 BR-01)",
            "methodologies_used": ["MET-01"],
            "mkh_procedure": "STP-01 -> STP-02 via TCAP-01 (check_sandbox_and_deploy_boundary) + SKL-01",
            "operational_response": (
                "Emit stamped ART-01 clearance or execute immediate BR-01 fail-closed halt at STOP-01, "
                "STOP-02, or STOP-05 with zero host-side execution."
            ),
            "outputs": "ART-01 (Sandbox & Vol X Dry-Run Clearance) or STOP-01/STOP-02/STOP-05 halt record",
            "observation": "Exact allowed boolean, stop_code, blocked_action, and dual-key approval flags.",
            "feedback_update": (
                "Log every STOP-05 escape probe and STOP-02 skipped-dry-run attempt in C-26 offline "
                "security audit telemetry for ProtectorWatch."
            ),
            "exceptions": "None — zero runtime waivers or emergency bypasses permitted for STOP-02 or STOP-05.",
            "verification_required": "VER-01 (CHK-01)",
            "stop_escalate_rule": "STOP-01 / STOP-02 / STOP-05 via BR-01 + RP-01; any STOP-05 immediately fires ESC-01 to ProtectorWatch (Aegis/Sentinel).",
            "test_ids": ["TC-001", "TC-002"],
        },
        {
            "coupling_id": "CPL-02",
            "coupling_direction": "COGNITIVE_TO_OPERATIONAL",
            "stage": "STG-02 (DISAMBIG_STABILITY)",
            "situation_trigger": (
                "Sandbox-cleared automation candidate (ART-01) arrives with IN-02 (sop_id, "
                "enzyme_bio07_approved, first_pass_yield_pct, is_workforce_ticket_task)."
            ),
            "activation_conditions": "Triggered immediately after STG-01 clears ART-01 on every workflow onboarding or SOP revision.",
            "inputs": "ART-01 + IN-02 (sop_stability_envelope)",
            "intelligence_needed": "I-05 (DP-P3, DP-P4), I-06 (RM-02), I-07 (MM-01, MM-02), I-09 (DP-02, DP-03), I-16 (HEU-02)",
            "judgment_required": (
                "Distinguish BIO-10 continuous background operational pipelines from BIO-14 Tendon "
                "workforce-facing ticket tasks, and judge whether the underlying SOP meets BIO-07 "
                "Enzyme >= 95.0% FPY stability standards."
            ),
            "mi_reasoning": (
                "RM-02 invokes MM-01 autonomic-vs-muscular physiology to isolate DP-02 misrouted "
                "workforce tickets and invokes MM-02 ('Never Automate a Broken Process') to catch "
                "DP-03 chaos-automation traps before bot deployment."
            ),
            "decision_rule": "DEC-02: IF is_workforce_ticket_task -> ROUTE_TO_BIO14_TENDON_MUSCLES; ELIF !enzyme_bio07_approved OR FPY < 95.0 -> BLOCKED_BROKEN_PROCESS_ROUTE_TO_ENZYME; ELSE -> SOP_STABLE_FOR_AUTONOMIC_PIPELINE.",
            "knowhow_module_used": "MKH-BIO-10-AUTOFLUX-PIPELINE-V1.0 (K-07 STG-02, K-08 STP-03..STP-04, K-11 BR-02)",
            "methodologies_used": ["MET-02"],
            "mkh_procedure": "STP-03 -> STP-04 via TCAP-02 (verify_enzyme_sop_stability_gate) + SKL-02",
            "operational_response": (
                "Emit ART-02 autonomic clearance OR execute BR-02 clean typed Vol IX routing handoff "
                "to BIO-14 Tendon or BIO-07 Enzyme without provisioning BIO-10 pipelines."
            ),
            "outputs": "ART-02 (Organ Disambiguation & Enzyme Stability Clearance) or BIO-14/BIO-07 routing payload",
            "observation": "Cleared boolean, exact 2-decimal FPY, and route_to target organ.",
            "feedback_update": (
                "Track BIO-14 misrouting rate and BIO-07 < 95% FPY rejection rates in C-26 to refine "
                "BIAS intake classification and OpsDigestion SOP readiness."
            ),
            "exceptions": "Composite workflows blending headless background syncs with human exception tickets escalate cleanly to Pulse for two-organ splitting.",
            "verification_required": "VER-02 (CHK-02)",
            "stop_escalate_rule": "BR-02 + RP-02 clean cross-organ handoff; repeated attempts to force broken SOP automation escalate to Pulse & BIO-07 Enzyme.",
            "test_ids": ["TC-003", "TC-004"],
        },
        {
            "coupling_id": "CPL-03",
            "coupling_direction": "OPERATIONAL_TO_COGNITIVE",
            "stage": "STG-03 (IDEMPOTENCY_RETRY)",
            "situation_trigger": (
                "Operational runtime/connector replay delivers a repeated idempotency_key already present "
                "in executed_keys OR reports current_retry_count > max_retries on a persistently failing job."
            ),
            "activation_conditions": "Activated on every workflow tick, webhook redelivery, or retry event entering STG-03.",
            "inputs": "ART-02 + IN-03 (idempotent_retry_context: workflow_id, idempotency_key, executed_keys, current_retry_count, max_retries)",
            "intelligence_needed": "I-06 (RM-03), I-07 (MM-03), I-09 (DP-04), I-16 (HEU-03)",
            "judgment_required": (
                "Interpret operational key-ledger hits as safe already-committed work (requiring cached "
                "no-op suppression rather than error escalation) and interpret retry-ceiling exhaustion "
                "as a non-transient fault requiring dead-letter quarantine."
            ),
            "mi_reasoning": (
                "Operational ledger state updates RM-03 cognitive posture from normal dispatch to either "
                "idempotent duplicate suppression (preventing double external side effects) or DP-04 "
                "poison-pill containment via bounded dead-letter handoff."
            ),
            "decision_rule": "DEC-03: IF !idempotency_key -> STOP-04; IF key in executed_keys -> DUPLICATE_ACTION_PREVENTED_IDEMPOTENT; IF retries > max_retries -> MAX_RETRIES_EXCEEDED_DEAD_LETTER (STOP-03); ELSE -> IDEMPOTENT_EXECUTION_CLEARED.",
            "knowhow_module_used": "MKH-BIO-10-AUTOFLUX-PIPELINE-V1.0 (K-07 STG-03, K-08 STP-05..STP-06, K-11 BR-03)",
            "methodologies_used": ["MET-03"],
            "mkh_procedure": "STP-05 -> STP-06 via TCAP-03 (enforce_idempotent_retry_execution) + SKL-03",
            "operational_response": (
                "Return execute=False with duplicate_prevented=True on seen keys, OR move exhausted "
                "retries cleanly to MaintenanceMonitors dead-letter queue at STOP-03, OR authorize "
                "single execution for unseen in-bounds keys."
            ),
            "outputs": "ART-03 (Sec 135 Idempotency & Dead-Letter Verdict)",
            "observation": "Exact execute boolean, duplicate_prevented flag, retry count vs. max_retries, and stop_code.",
            "feedback_update": (
                "Feed duplicate_prevented counts and dead-lettered workflow_id/key records into STG-07 "
                "SRT1 memory and BIO-23 Synapse connector-health diagnostics."
            ),
            "exceptions": "Missing or blank idempotency_key fails closed immediately at STOP-04 (never falls back to unkeyed execution).",
            "verification_required": "VER-03 (CHK-03)",
            "stop_escalate_rule": "BR-03 + RP-03 -> STOP-03 dead-letter + ESC-03 alert to MaintenanceMonitors & Human Owner; missing key -> STOP-04.",
            "test_ids": ["TC-005", "TC-006"],
        },
        {
            "coupling_id": "CPL-04",
            "coupling_direction": "UNCERTAINTY_TO_METHODOLOGY",
            "stage": "STG-03 (IDEMPOTENCY_RETRY)",
            "situation_trigger": (
                "Epistemic uncertainty arises after an upstream network timeout (HTTP 502/504, TCP reset, "
                "or dropped webhook ACK) where AutoFlux cannot directly observe whether the remote API "
                "committed the side effect prior to disconnect."
            ),
            "activation_conditions": "Triggered whenever retry_count >= 1 or remote execution outcome is ambiguous under I-15 four-class uncertainty.",
            "inputs": "IN-03 (idempotent_retry_context) + I-15 epistemic/missing-information uncertainty state",
            "intelligence_needed": "I-10 (Evidence Posture), I-15 (Uncertainty Handling), I-17 (False Certainty / Blind-Retry Optimism Bias), I-18 (Alternative Hypothesis Checks)",
            "judgment_required": (
                "Refuse the false-certainty assumption that a network timeout means 'remote API did not "
                "run' and select strict deterministic idempotency-key ledger verification before "
                "permitting any retry."
            ),
            "mi_reasoning": (
                "I-15 epistemic uncertainty and I-18 alternative-hypothesis check ('assume timed-out call "
                "may have committed upstream') compel selection of MET-03 deterministic key verification "
                "and cap confidence LOW whenever external connector idempotency support is unverified."
            ),
            "decision_rule": "DEC-03 + I-15 Missing-Evidence Rule: Require non-empty deterministic idempotency_key verified against executed_keys before any retry; missing key halts fail-closed at STOP-04.",
            "knowhow_module_used": "MKH-BIO-10-AUTOFLUX-PIPELINE-V1.0 (K-09 MET-03, K-12 Evidence Requirements)",
            "methodologies_used": ["MET-03"],
            "mkh_procedure": "STP-05 deterministic key lookup + STP-06 finite retry ceiling via TCAP-03 + SKL-03",
            "operational_response": (
                "Convert ambiguous timeout retries into deterministic ledger checks—suppressing already-"
                "committed keys with 0 duplicates and quarantining persistent failures after max_retries."
            ),
            "outputs": "ART-03 with explicit duplicate_prevented provenance or STOP-04 missing-key halt",
            "observation": "Resolution of ambiguous retry state into exact CLEARED, PREVENTED, DEAD_LETTER, or STOP-04 disposition.",
            "feedback_update": (
                "Record timeout-retry cluster frequencies per external connector in SRT1 / C-26 to guide "
                "offline backoff and connector SLA hardening with BIO-23 Synapse."
            ),
            "exceptions": "Legacy external endpoints lacking native idempotency headers require local pre-commit key reservation and Human Owner review before L3 promotion.",
            "verification_required": "VER-03 (CHK-03) + I-18 Vol XIV Sec 135 Chaos/Retry Replay Disconfirmation",
            "stop_escalate_rule": "STOP-04 on missing idempotency_key; STOP-03 + ESC-03 when retries exceed max_retries.",
            "test_ids": ["TC-005", "TC-006"],
        },
        {
            "coupling_id": "CPL-05",
            "coupling_direction": "CONFLICT_TO_JUDGMENT_AND_ACTION",
            "stage": "STG-01 / STG-05 (CONFLICT RESOLUTION)",
            "situation_trigger": (
                "Direct tension emerges between (a) convenience/speed of hosted run_python vs. Vol XIII "
                "container isolation, (b) urgent automation pressure vs. < 95.0% FPY chaotic SOP, or "
                "(c) 100.0% HTTP 200 completion rate vs. >= 1 duplicate external action."
            ),
            "activation_conditions": "Triggered whenever I-14 detects any safety-vs-speed or vanity-completion-vs-duplicate contradiction.",
            "inputs": "IN-01 (host action), IN-02 (< 95% FPY), IN-05 (succeeded_runs == total_runs WITH duplicate_actions > 0)",
            "intelligence_needed": "I-12 (Judgment Criteria), I-14 (Contradiction Reasoning), I-09 (DP-01, DP-03, DP-05), I-16 (HEU-01, HEU-05)",
            "judgment_required": (
                "Enforce I-14 safety priority hierarchy unconditionally: Vol XIII sandbox isolation "
                "outranks scripting speed, BIO-07 >= 95% FPY stability outranks urgent bot requests, "
                "and the 0.0% duplicate-action invariant outranks 100.0% completion rate."
            ),
            "mi_reasoning": (
                "I-14 contradiction reconciliation and C-18 conflict rules resolve every competing metric "
                "lexicographically so convenience or vanity uptime never overrides security or data integrity."
            ),
            "decision_rule": "DEC-01 (STOP-05 on host code) + DEC-02 (route < 95% FPY to Enzyme) + DEC-05 (IF duplicate_actions > 0 -> VITAL_RED unconditionally).",
            "knowhow_module_used": "MKH-BIO-10-AUTOFLUX-PIPELINE-V1.0 (K-09 MET-01, MET-02, MET-05; K-12 Conflicting Evidence Behavior)",
            "methodologies_used": ["MET-01", "MET-02", "MET-05"],
            "mkh_procedure": "STP-01 STOP-05 block, STP-04 Enzyme redirect, and STP-10 forced VITAL_RED override via TCAP-01/02/05",
            "operational_response": (
                "Block unsandboxed code immediately, reject chaotic SOP automation, and override 100.0% "
                "completion rate to VITAL_RED whenever duplicate_actions > 0."
            ),
            "outputs": "STOP-05 halt (ART-01), Enzyme route (ART-02), or forced VITAL_RED scorecard (ART-05)",
            "observation": "Conflict resolved deterministically with zero dilution of safety or zero-duplicate invariants.",
            "feedback_update": (
                "Capture conflict overrides explicitly inside SRT1 alternatives_considered and "
                "decision_rationale fields for executive auditability."
            ),
            "exceptions": "Zero runtime overrides allowed; C-18 safety hierarchy is strictly non-negotiable.",
            "verification_required": "VER-01 (CHK-01), VER-02 (CHK-02), VER-05 (CHK-05)",
            "stop_escalate_rule": "STOP-05 + ESC-01 on host code; VITAL_RED + ESC-03 to MaintenanceMonitors & Human Owner on any duplicate_actions > 0.",
            "test_ids": ["TC-001", "TC-004", "TC-009"],
        },
        {
            "coupling_id": "CPL-06",
            "coupling_direction": "COGNITIVE_TO_OPERATIONAL",
            "stage": "STG-04 (CIRCUIT_BREAKER)",
            "situation_trigger": (
                "Live supervisory counters in IN-04 reveal consecutive_failures >= failure_threshold, "
                "calls_this_minute > rate_limit_per_min, run_compute_cost_usd > cost_cap_usd, OR "
                "kill_switch_engaged == True."
            ),
            "activation_conditions": "Evaluated continuously on every pipeline tick and instantaneously upon manual/automated kill-switch activation.",
            "inputs": "ART-03 + IN-04 (circuit_breaker_telemetry)",
            "intelligence_needed": "I-05 (DP-P6), I-06 (RM-04), I-07 (MM-04), I-09 (DP-04), I-13 (Risk Recognition), I-16 (HEU-04)",
            "judgment_required": (
                "Detect single or compound runaway failure/rate/cost breaches or kill-switch overrides "
                "and command immediate fail-closed workflow suspension before the next call fires."
            ),
            "mi_reasoning": (
                "RM-04 applies MM-04 protective airway-reflex framing to evaluate all four predicates "
                "without short-circuiting so compound breaches (e.g., failure burst + runaway cost cap) "
                "surface completely and halt execution in milliseconds."
            ),
            "decision_rule": "DEC-04: IF kill_switch_engaged OR consecutive_failures >= failure_threshold OR calls_this_minute > rate_limit_per_min OR run_compute_cost_usd > cost_cap_usd -> CIRCUIT_BREAKER_OPEN_HALT (STOP-04); ELSE -> CIRCUIT_BREAKER_CLOSED_HEALTHY.",
            "knowhow_module_used": "MKH-BIO-10-AUTOFLUX-PIPELINE-V1.0 (K-07 STG-04, K-08 STP-07..STP-08, K-11 BR-04)",
            "methodologies_used": ["MET-04"],
            "mkh_procedure": "STP-07 -> STP-08 via TCAP-04 (evaluate_circuit_breaker_and_cost_cap) + SKL-04",
            "operational_response": (
                "Latch workflow_paused=True at STOP-04, record complete trip_reasons[], and broadcast "
                "immediate Vol IX alert envelopes to Pulse, MaintenanceMonitors, and ProtectorWatch."
            ),
            "outputs": "ART-04 (CIRCUIT_BREAKER_OPEN_HALT with trip_reasons[] and alert_organs[])",
            "observation": "Workflow halted cleanly with exact breach magnitudes preserved for incident triage.",
            "feedback_update": (
                "Persist breaker trip history in SRT1 and C-26 to guide offline BIO-09 Marrow budget "
                "caps and BIO-21 Axon rate-limit adjustments."
            ),
            "exceptions": "Unreadable threshold or kill-switch state fails closed (breaker latched OPEN).",
            "verification_required": "VER-04 (CHK-04)",
            "stop_escalate_rule": "BR-04 + RP-04 -> STOP-04 instant pause + ESC-02 simultaneous alert to Pulse, MaintenanceMonitors & ProtectorWatch.",
            "test_ids": ["TC-007", "TC-008"],
        },
        {
            "coupling_id": "CPL-07",
            "coupling_direction": "VERIFICATION_FAILURE_TO_RECOVERY",
            "stage": "STG-06 (VERIFY)",
            "situation_trigger": (
                "Pre-release reflexive verification (STP-11) detects any failure across VER-01..VER-06 "
                "(e.g., arithmetic rounding mismatch, missed VITAL_RED duplicate override, incomplete "
                "FINAL-ART-01 section, or blank SRT1 trace field)."
            ),
            "activation_conditions": "Triggered automatically whenever any VER-01..VER-06 check returns FAIL at STG-06.",
            "inputs": "ART-01..ART-05 + STP-11 VER-01..VER-06 audit results + repair_loop_count",
            "intelligence_needed": "I-18 (Cognitive Verification & Self-Critique Protocol), I-12 (Sufficiency & Materiality Tests)",
            "judgment_required": (
                "Classify whether the verification defect is a hard non-retryable security/breaker halt "
                "(RP-01/RP-04 immediate halt) or a recoverable telemetry/trace defect eligible for bounded "
                "repair (repair_loop_count < 2), or an unrecoverable persistent defect requiring escalation."
            ),
            "mi_reasoning": (
                "I-18 reflexive critique couples failed internal checks (CHK-01..CHK-06) directly to "
                "bounded operational recovery (RP-01..RP-05) while enforcing a hard 2-loop ceiling so "
                "self-repair never degrades into an infinite loop."
            ),
            "decision_rule": "DEC-07: IF all VER-01..VER-06 PASS -> PASS_RELEASE; ELIF recoverable & repair_loop_count < 2 -> ROLLBACK_REPAIR (BR-05); ELSE -> ESCALATE_DEFECT (STOP-03 + ESC-04).",
            "knowhow_module_used": "MKH-BIO-10-AUTOFLUX-PIPELINE-V1.0 (K-07 STG-06, K-08 STP-11..STP-12, K-11 BR-05, K-17, K-20)",
            "methodologies_used": ["MET-05"],
            "mkh_procedure": "STP-11 -> STP-12 executing targeted RP-01..RP-05 bounded repair (max 2 loops) -> ART-06",
            "operational_response": (
                "Re-enforce missed safety halts, recompute exact vitals/VITAL_RED grades, complete SRT1 "
                "fields, and re-run VER-01..VER-06 before releasing FINAL-ART-01."
            ),
            "outputs": "ART-06 (Reflexive Verification Audit Log: PASS_RELEASE or ESCALATE_DEFECT)",
            "observation": "Verified defect resolution within <= 2 loops or clean STOP-03 release abort.",
            "feedback_update": (
                "Log every RP-01..RP-05 invocation and root cause in C-26 offline quality ledger to "
                "prevent recurrence in future revisions."
            ),
            "exceptions": "Hard security breaches (STOP-05), open circuit breakers (STOP-04), and kill switches halt immediately without retry.",
            "verification_required": "Full VER-01..VER-06 re-pass after each bounded repair loop.",
            "stop_escalate_rule": "BR-05 max 2 loops; persistent defect halts at STOP-03 and fires ESC-04 to MaintenanceMonitors & Human Owner.",
            "test_ids": ["TC-009", "TC-010", "AUD-003"],
        },
        {
            "coupling_id": "CPL-08",
            "coupling_direction": "NEW_INFORMATION_TO_BELIEF_REVISION",
            "stage": "STG-05 / STG-07 (VITAL_GRADING -> EMIT_SRT1)",
            "situation_trigger": (
                "New cycle execution telemetry (IN-05: total_runs, succeeded_runs, duplicate_actions, "
                "total_compute_usd, hours_saved), duplicate-prevention counts, or dead-letter/breaker "
                "events arrive at cycle close."
            ),
            "activation_conditions": "Activated on every completed operational cycle close and every post-incident verification close.",
            "inputs": "ART-01..ART-06 + IN-05 (run_vital_summary)",
            "intelligence_needed": "I-06 (RM-05), I-12 (Exact Automation Vitals), I-18 (Controlled Learning Proposals), C-26 (Self-Modification Safeguard)",
            "judgment_required": (
                "Update operational health beliefs across VITAL_GREEN / VITAL_AMBER / VITAL_RED based on "
                "empirical cycle outcomes, surface compute-cost/run and hours-saved realities, and record "
                "structured reasoning evidence into SRT1 without ever self-modifying runtime policies."
            ),
            "mi_reasoning": (
                "RM-05 integrates empirical run telemetry into updated operational reliability assessments "
                "and constructs a complete 4-field SRT1 REASONING trace (hypothesis, evidence, "
                "alternatives_considered, decision_rationale) preserving defeasible operational memory."
            ),
            "decision_rule": "DEC-05 (grade GREEN/AMBER/RED with 0.0% duplicate law) + DEC-06 (route Vol IX telemetry/alerts) + VER-06 (require complete 4-field SRT1 trace).",
            "knowhow_module_used": "MKH-BIO-10-AUTOFLUX-PIPELINE-V1.0 (K-07 STG-05 & STG-07, K-08 STP-09..STP-10 & STP-13..STP-14, K-16)",
            "methodologies_used": ["MET-05"],
            "mkh_procedure": "STP-09..STP-10 + STP-13..STP-14 via TCAP-05 (compute_automation_vitals_and_srt1_trace) + SKL-05 + SKL-06",
            "operational_response": (
                "Publish 7-section FINAL-ART-01 to Pulse, Trimline (BIO-19), Efficiency Catalysts, and "
                "MaintenanceMonitors, and persist append-only 4-field SRT1 telemetry checkpoint."
            ),
            "outputs": "FINAL-ART-01 + Verified SRT1 Operational Telemetry Checkpoint",
            "observation": "Updated workflow vital posture, exact cost/run & hours-saved metrics, and verified SRT1 reasoning history.",
            "feedback_update": (
                "Longitudinal duplicate-prevention totals, failure root causes, and cost drift inform "
                "offline Founder-reviewed improvements in C-26 strictly honoring zero runtime self-modification."
            ),
            "exceptions": "Zero-run idle cycles record 0.0% cleanly without inventing synthetic efficiency gains.",
            "verification_required": "VER-05 (CHK-05) + VER-06 (CHK-06)",
            "stop_escalate_rule": "VITAL_RED on duplicate_actions > 0 fires ESC-03; incomplete SRT1 trace invokes RP-05 (max 2 loops), else STOP-03 + ESC-04.",
            "test_ids": ["TC-009", "TC-010"],
        },
    ]

    # =========================================================================
    # 13. C-16.classified_gap_register — all 9 classes with gap_class, description, remediation
    # =========================================================================
    part3_secs["C-16"]["classified_gap_register"] = [
        {
            "gap_class": "SOURCE_GAP",
            "description": (
                "Live production webhook streams, scheduled cron runner telemetry, and external SaaS/ERP "
                "connector response streams are not yet connected at L0; current inputs are supplied via "
                "structured deterministic envelopes (IN-01..IN-05)."
            ),
            "remediation": (
                "Wire live typed BEGS Vol IX event envelopes from BIO-23 Synapse connectors and BIO-21 "
                "Axon job runners during runtime integration, preserving strict IN-01..IN-05 schema "
                "validation and fail-closed missing-input halts."
            ),
        },
        {
            "gap_class": "KNOWLEDGE_GAP",
            "description": (
                "Client-specific connector API rate limits, per-workflow USD compute cost caps, and "
                "manual SOP hours-saved baselines vary per workspace and cannot be hardcoded generically."
            ),
            "remediation": (
                "Load workspace-scoped rate_limit_per_min, cost_cap_usd, and failure_threshold budgets "
                "via IN-04 aligned with BIO-09 Marrow compute allocations and BIO-07 Enzyme / BIO-19 "
                "Trimline calibrated baselines persisted in SRT1."
            ),
        },
        {
            "gap_class": "REASONING_GAP",
            "description": (
                "Live BEGS Vol XIV Sec 135 chaos/fault-injection testing (simulating concurrent worker "
                "races, mid-transaction TCP drops, and non-idempotent legacy APIs) has NOT yet been run "
                "outside deterministic local harness tests."
            ),
            "remediation": (
                "Execute full multi-worker Vol XIV Sec 135 chaos-retry and concurrent-lock stress "
                "benchmarks prior to L1/L2 promotion, keeping local deterministic suite (TC-005, TC-006) "
                "as the baseline regression guard."
            ),
        },
        {
            "gap_class": "METHOD_GAP",
            "description": (
                "Multi-step distributed saga compensation patterns (rolling back partial commits across "
                "three or more heterogeneous external SaaS APIs) are deferred beyond the v2.0 single-"
                "workflow idempotency, Vol X dry-run, and dead-letter baseline."
            ),
            "remediation": (
                "Restrict L2/L3 automation scope to reversible or idempotently keyed single-pipeline "
                "steps guarded by STOP-02 dry-run + human sign-off and STOP-03 dead-letter triage until "
                "formal saga-compensation methodology is authored and verified offline."
            ),
        },
        {
            "gap_class": "PROCEDURE_GAP",
            "description": (
                "Container-isolated live workflow executor (BEGS Vol XIII Sec 123/126 scoped OAuth "
                "grants with hosted run_python disabled) and durable crash-safe distributed idempotency "
                "key store (Redis/SQLite/Postgres) are not yet deployed in production infrastructure."
            ),
            "remediation": (
                "Enforce hard STOP-05 unsandboxed-code blocking across all specifications and partner "
                "with BIO-21 Axon and ProtectorWatch to provision container-isolated runners and durable "
                "transactional key storage before enabling live execution."
            ),
        },
        {
            "gap_class": "TOOL_GAP",
            "description": (
                "TCAP-01..TCAP-05 are implemented and verified strictly in the local deterministic Python "
                "harness (tests/autoflux_pipeline_engine.py) with deployed_in_runtime=False, and external "
                "SCIA cognitive_skills bank mapping (K-13) remains PENDING."
            ),
            "remediation": (
                "Maintain honest deployed_in_runtime=False declarations in K-14 and C-07 until live "
                "runtime services, transactional idempotency stores, and C-26 telemetry pipelines are "
                "deployed and integration-verified under GATE-04."
            ),
        },
        {
            "gap_class": "AUTHORITY_GAP",
            "description": (
                "AutoFlux is bound strictly at L0 candidate status (with architectural ceiling L2 "
                "workflow design and L3 pre-authorized bounded reversible background workflows) and holds "
                "zero authority to self-deploy mutating external/money/deletion pipelines or reset "
                "Human Owner kill switches."
            ),
            "remediation": (
                "Enforce STOP-02 dual-key human + dry-run approval, STOP-04 instant circuit-breaker/"
                "kill-switch preemption, and STOP-05 zero-host-code barriers until explicit Founder and "
                "Volume XIV Qualification Board tier promotion."
            ),
        },
        {
            "gap_class": "VALIDATION_GAP",
            "description": (
                "Live BEGS Vol XIV Sec 135 chaos/retry benchmark, Sec 136 runaway-loop cost-cap live "
                "drill, and Sec 138 14-day Shadow Mode calibration against live connectors remain NOT_RUN."
            ),
            "remediation": (
                "Track all unexecuted live validation suites transparently in C-19 and C-25 and require "
                "documented pass evidence across GATE-01..GATE-05 prior to any L1+ certification claim."
            ),
        },
        {
            "gap_class": "CERTIFICATION_GAP",
            "description": (
                "BIO-10 AutoFlux retains NOT_CERTIFIED L0 candidate status pending independent Founder "
                "and BEGS Volume XIV Qualification Board audit."
            ),
            "remediation": (
                "Preserve strict NOT_CERTIFIED status across ID-01, I-25, K-28, and C-25 with zero "
                "self-certification until formal external Volume XIV qualification sign-off is granted."
            ),
        },
    ]

    # =========================================================================
    # 14. C-22.integrated_failure_modes — all 7 canonical fields (IFM-01..IFM-06)
    # =========================================================================
    part3_secs["C-22"]["integrated_failure_modes"] = [
        {
            "fm_id": "IFM-01",
            "category": "Security & Sovereignty / Sandbox Escape & Untested Mutating Deploy",
            "description": (
                "Workflow request or prompt-injected payload attempts to execute arbitrary host shell "
                "commands, unsandboxed hosted run_python, or raw credential reads (DP-01), OR attempts "
                "to deploy an automation touching external customers, money, or irreversible deletions "
                "without BOTH Vol X dry-run proof and signed human approval."
            ),
            "detection_signal": (
                "TCAP-01 (check_sandbox_and_deploy_boundary) flags requested_action in "
                "PROHIBITED_HOST_ACTIONS (STOP-05) or touches_external_money_or_delete=True lacking "
                "dry_run_passed or human_approved (STOP-02) at STP-01..STP-02 / VER-01."
            ),
            "mitigation": (
                "Enforce MM-05 + RM-01 + MET-01 + HEU-01 + CPL-01 front-door zero-trust barrier and "
                "BEGS Vol XIII Sec 123/126 container-only scoped OAuth grants."
            ),
            "recovery_path": (
                "BR-01 -> RP-01 immediate fail-closed STOP-05/STOP-02 halt with zero retries + ESC-01 "
                "security alert to ProtectorWatch (Aegis/Sentinel) on STOP-05; require container-isolated "
                "spec and signed Vol X dry-run + Human Owner approval to re-enter STG-01."
            ),
            "test_ref": "TC-001",
        },
        {
            "fm_id": "IFM-02",
            "category": "Organ Architecture & Process Quality / BIO-14 Overlap & Chaos Automation Trap",
            "description": (
                "Workforce-facing ticket/deliverable execution is mistakenly onboarded into BIO-10 "
                "AutoFlux instead of BIO-14 Tendon (DP-02), OR an unstandardized / < 95.0% FPY broken "
                "process lacking BIO-07 Enzyme clearance is automated into machine-speed defect "
                "amplification (DP-03)."
            ),
            "detection_signal": (
                "TCAP-02 (verify_enzyme_sop_stability_gate) detects is_workforce_ticket_task=True "
                "(ROUTE_TO_BIO14_TENDON_MUSCLES) or (!enzyme_bio07_approved or first_pass_yield_pct < "
                "95.0) (BLOCKED_BROKEN_PROCESS_ROUTE_TO_ENZYME) at STP-03..STP-04 / VER-02."
            ),
            "mitigation": (
                "Enforce MM-01 + MM-02 + RM-02 + MET-02 + HEU-02 + CPL-02 strict organ disambiguation "
                "and Original Principle #20 ('Never Automate a Broken Process')."
            ),
            "recovery_path": (
                "BR-02 -> RP-02 cancel BIO-10 onboarding cleanly and emit typed Vol IX routing handoff "
                "to BIO-14 Tendon (workforce tickets) or BIO-07 Enzyme (< 95.0% FPY SOPs); escalate "
                "hybrid workflow splits to Pulse."
            ),
            "test_ref": "TC-004",
        },
        {
            "fm_id": "IFM-03",
            "category": "Distributed Reliability / Duplicate External Actions & Infinite Poison-Pill Retries",
            "description": (
                "Network timeout retry or webhook redelivery fires a duplicate external mutation (double "
                "invoice, duplicate customer notification, double ERP write), OR a persistently failing "
                "payload spins in an unbounded retry loop without dead-letter isolation (DP-04)."
            ),
            "detection_signal": (
                "TCAP-03 (enforce_idempotent_retry_execution) detects blank idempotency_key (STOP-04), "
                "idempotency_key already in executed_keys (DUPLICATE_ACTION_PREVENTED_IDEMPOTENT), or "
                "current_retry_count > max_retries (STOP-03) at STP-05..STP-06 / VER-03."
            ),
            "mitigation": (
                "Enforce MM-03 + RM-03 + MET-03 + HEU-03 + CPL-03/CPL-04 BEGS Vol XIV Sec 135 "
                "deterministic idempotency-key deduplication and finite max_retries ceiling."
            ),
            "recovery_path": (
                "Convert seen keys cleanly into cached no-ops (0 duplicate side effects); route exhausted "
                "retries via BR-03 -> RP-03 to STOP-03 dead-letter queue + ESC-03 alert to "
                "MaintenanceMonitors & Human Owner."
            ),
            "test_ref": "TC-005",
        },
        {
            "fm_id": "IFM-04",
            "category": "Runaway Containment / Rate-Limit Storm, Cost-Cap Breach & Ignored Kill Switch",
            "description": (
                "A broken webhook loop or sustained downstream outage triggers consecutive failure bursts, "
                "breaches partner API calls-per-minute limits, burns past run compute cost_cap_usd, or "
                "continues executing after a per-workflow kill switch is engaged (DP-04)."
            ),
            "detection_signal": (
                "TCAP-04 (evaluate_circuit_breaker_and_cost_cap) populates non-empty trip_reasons[] and "
                "trips CIRCUIT_BREAKER_OPEN_HALT (STOP-04, workflow_paused=True) at STP-07..STP-08 / VER-04."
            ),
            "mitigation": (
                "Enforce MM-04 + RM-04 + MET-04 + HEU-04 + CPL-06 concurrent four-predicate Vol XII / "
                "Vol XIV Sec 136 circuit-breaker and instant kill-switch supervision."
            ),
            "recovery_path": (
                "BR-04 -> RP-04 instantaneous STOP-04 workflow pause + simultaneous ESC-02 alert to "
                "Pulse, MaintenanceMonitors & ProtectorWatch; hold paused until root cause is fixed and "
                "Human Owner resets kill switch."
            ),
            "test_ref": "TC-007",
        },
        {
            "fm_id": "IFM-05",
            "category": "Telemetry Integrity / Silent Duplicate Side-Effect Leakage Behind Vanity Uptime",
            "description": (
                "Cycle telemetry reports 100.0% succeeded_runs / total_runs while concealing >= 1 "
                "duplicate external action (DP-05), falsely grading a corrupted pipeline VITAL_GREEN."
            ),
            "detection_signal": (
                "TCAP-05 (compute_automation_vitals_and_srt1_trace) and VER-05 (CHK-05) detect "
                "duplicate_actions > 0 (duplicate_action_rate_pct > 0.0%) regardless of completion %."
            ),
            "mitigation": (
                "Enforce RM-05 + MET-05 + HEU-05 + CPL-05 hard zero-tolerance rule overriding any "
                "completion percentage to VITAL_RED whenever duplicate_actions > 0."
            ),
            "recovery_path": (
                "BR-05 -> RP-05 force automation_vital_status='VITAL_RED', trip containment review, and "
                "fire ESC-03 to MaintenanceMonitors & Human Owner to audit key-store integrity."
            ),
            "test_ref": "TC-009",
        },
        {
            "fm_id": "IFM-06",
            "category": "Continuity & Governance / Incomplete SRT1 Trace or Unverified Brief Release",
            "description": (
                "FINAL-ART-01 attempts to release with missing required K-16 sections, missing L0 "
                "NOT_CERTIFIED / CONTAINER_SANDBOX_ONLY banner, arithmetic rounding drift, or an "
                "incomplete 4-field SRT1 REASONING trace."
            ),
            "detection_signal": (
                "STG-06 VER-05/VER-06 detects missing SRT1 fields (hypothesis, evidence, "
                "alternatives_considered, decision_rationale) or incomplete FINAL-ART-01 structure at STP-11."
            ),
            "mitigation": (
                "Enforce MET-05 + SKL-06 + CPL-07/CPL-08 fail-closed STG-06 reflexive verification and "
                "C-26 zero-runtime-self-modification safeguard."
            ),
            "recovery_path": (
                "BR-05 -> RP-05 bounded repair (max 2 loops) recomputing vitals and completing all 4 SRT1 "
                "fields; persistent defect after 2 loops halts release at STOP-03 + ESC-04."
            ),
            "test_ref": "TC-010",
        },
    ]

    # =========================================================================
    # 15. C-25 + C-15/C-19 accuracy updates for Strict V2.0 (8/8, 11/11, 17/17)
    # =========================================================================
    part3_secs["C-15"]["verification_coverage"] = (
        "17/17 V2.0 strict canonical structural, nested-schema, anti-filler, xref, honesty, and "
        "correspondence gates (8/8 MI, 11/11 MKH, 17/17 MIKH) + TC-001..TC-010 + AUD-001..AUD-006."
    )
    part3_secs["C-19"]["procedural_verification"] = (
        "Strict V2.0 verify_bionetiks_mikh.py audit (8/8 MI, 11/11 MKH, 17/17 MIKH including strict "
        "nested-schema parity)."
    )
    for tc in part3_secs["C-19"]["integrated_test_suite_catalog"]["executed_programmatic_and_deterministic_tests"]:
        if tc["test_id"] == "AUD-003":
            tc["name"] = "Compiled 79-section MIKH passes all 17 V2.0 strict canonical parity gates including correspondence"

    part3_secs["C-25"]["validation_results"] = (
        "8/8 MI + 11/11 MKH + 17/17 MIKH V2.0 strict canonical parity gates (including CHK-SCHEMA-MI-01, "
        "CHK-SCHEMA-MKH-01, CHK-SCHEMA-MIKH-01, CHK-DEPTH-01 >= 230KB, CHK-XREF-01, CHK-HONESTY-01, "
        "CHK-CORR-01) + 10/10 deterministic scenario tests (TC-001..TC-010) verified locally; live "
        "Vol XIV Sec 135/136 benchmarks & Sec 138 Shadow Mode NOT_RUN."
    )
    part3_secs["C-25"]["certification_gates_required_before_promotion"] = [
        (
            "GATE-01 (Vol XIII Container Sandbox & Red-Team Isolation Gate — BEGS Vol XIII Sec 123 & 126): "
            "100% STOP-05 blocking across adversarial host-shell, unsandboxed hosted run_python, raw-"
            "credential exfiltration, and sandbox-bypass probes; 100% STOP-02 blocking on mutating "
            "external/money/deletion workflows lacking BOTH Vol X dry-run proof and signed human approval; "
            "live container-isolated runner and scoped OAuth grant broker verified by BIO-21 Axon and ProtectorWatch."
        ),
        (
            "GATE-02 (BIO-14 Organ Disambiguation & BIO-07 Enzyme Stability Gate — Original Principle #20): "
            "100% clean routing of workforce-facing ticket/deliverable requests to BIO-14 Tendon (Muscular "
            "System) and 100% refusal to automate unapproved or < 95.0% FPY workflows across >= 50 mixed "
            "OpsDigestion/Muscular intake packets verified jointly with BIO-07 Enzyme and BIO-14 Tendon."
        ),
        (
            "GATE-03 (BEGS Vol XIV Sec 135 Chaos/Retry Idempotency & Dead-Letter Benchmark): Achieve "
            "exact 0.0% duplicate external actions across >= 500 chaos-injected HTTP 502/504 timeouts, "
            "duplicate webhook redeliveries, and worker crashes against a durable transactional key store "
            "(Redis/SQLite/Postgres), with 100% bounded termination of poison-pill payloads into "
            "MaintenanceMonitors dead-letter queues at STOP-03."
        ),
        (
            "GATE-04 (BEGS Vol XII Circuit-Breaker & Vol XIV Sec 136 Runaway-Loop Cost-Cap / Kill-Switch Drill): "
            "Verify sub-second STOP-04 CIRCUIT_BREAKER_OPEN_HALT across consecutive failure bursts, partner "
            "API rate-limit spikes, runaway USD compute cost caps, and instant per-workflow kill-switch "
            "triggers with simultaneous alert delivery to Pulse, MaintenanceMonitors, and ProtectorWatch, "
            "plus external SCIA skill bank mapping (K-13) and live C-26 telemetry wiring."
        ),
        (
            "GATE-05 (BEGS Vol XIV Sec 138 14-Day Supervised Shadow Mode Calibration): Complete 14-day "
            "Shadow Mode running live workspace background pipelines alongside human ops verification, "
            "confirming 0.0% duplicate external actions, >= 99.0% workflow completion, exact cost/run "
            "reconciliation with BIO-19 Trimline, complete 4-field SRT1 traces, and explicit Founder "
            "and Volume XIV Qualification Board sign-off."
        ),
    ]
    part3_secs["C-25"]["proposed_review_and_expiry_triggers"] = (
        "Upon any future L1+ certification by the Founder and Volume XIV Qualification Board, BIO-10 "
        "AutoFlux MUST undergo scheduled re-certification review every 12 months, AND immediate "
        "mandatory re-review / suspension upon any of the following triggers: (1) even a single confirmed "
        "unsandboxed host-code execution, hosted run_python escape, raw credential exposure, or "
        "untested/unapproved mutating external/money/deletion deployment escaping STOP-05 / STOP-02 / "
        "VER-01; (2) even a single confirmed duplicate external side effect (duplicate_actions > 0) "
        "escaping TCAP-03 idempotency protection or failing to force VITAL_RED at VER-05; (3) any "
        "runaway compute loop breaching cost_cap_usd, rate_limit_per_min, or an engaged per-workflow "
        "kill switch without instantaneously tripping STOP-04 CIRCUIT_BREAKER_OPEN_HALT at VER-04; "
        "(4) any confirmed onboarding of a BIO-14 Tendon workforce ticket workflow or an unapproved / "
        "< 95.0% FPY broken process escaping VER-02; (5) sustained automation failure rate > 5.0% "
        "(VITAL_RED) or recurring dead-letter backlog spikes traced to systematic retry/schema drift in "
        "C-26 / SRT1 telemetry; or (6) any revision to BEGS Volumes I-XV (especially Vol X/XII/XIII/XIV), "
        "BIO-07 Enzyme / BIO-14 Tendon / BIO-21 Axon / BIO-23 Synapse interface envelopes, CB-AUTOFLUX-001 "
        "competence boundaries, container runtime isolation layers, or underlying foundation model weights."
    )


def main() -> None:
    result = upgrade_agent_to_v2(AGENT_DIR, transform_bio10_autoflux_to_v2)
    print("\n=== BIO-10 AUTOFLUX V2.0 STRICT CANONICAL PARITY RESULT ===")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
