#!/usr/bin/env python3
"""Strict V2.0 Canonical Parity Upgrade Script for BIO-14 Tendon
(Execution Task & Tactical Automation Agent — BoneMuscle Synergy Workforce Division,
Muscular System — Workforce and Execution, Organ System 4: The Muscles,
Biological Mastery: Reflexive Muscle Movement / Repetitive Task Execution).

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
    r"\07_Muscular_System_Workforce_and_Execution__BoneMuscle_Synergy_Workforce\BIO-14_Tendon"
)


def transform_bio14_tendon_to_v2(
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
            "mental_model_name": "MM-01: Muscles vs. Digestive Organ Clarity (BIO-14 vs. BIO-10)",
            "purpose": (
                "Preserve an airtight anatomical and operational boundary between workforce-facing tactical "
                "task execution, digital-workforce delegation, and verified deliverable assembly (BIO-14 "
                "Tendon / Organ System 4: The Muscles) and continuous scheduled back-office RPA, nightly "
                "cron ETL, or headless ERP synchronization pipelines (BIO-10 AutoFlux / OpsDigestion) so "
                "tactical workforce force never tangles with involuntary back-office background daemons."
            ),
            "trigger_conditions": (
                "Activated unconditionally at STG-01 (STP-02, DEC-01, BR-01) on every TaskExecutionRequest "
                "entering Tendon via BIAS or BIO-11 Sinew toil-offload routing, prior to tool-scope "
                "inspection, sandbox provisioning, or cryptographic approval validation."
            ),
            "how_it_frames_the_problem": (
                "Frames enterprise execution through musculoskeletal force transmission versus autonomic "
                "back-office metabolism: an anatomical tendon transfers intentional muscular contraction "
                "precisely onto skeletal bone to produce a concrete external work product—mirroring BIO-14 "
                "executing bounded human-delegated deliverables, client onboarding packets, CRM updates, "
                "and structured follow-ups under explicit human sign-off. Conversely, continuous nightly "
                "payroll batches, daemon log compaction, headless warehouse pipelines, and scheduled ERP "
                "syncs belong to BIO-10 AutoFlux's autonomic cadence; running them inside Tendon creates "
                "duplicate schedules, unmonitored retry loops, and blurred L2/L3 governance."
            ),
            "interpretive_value": (
                "Eliminates dual-organ collisions over shared workspace systems, prevents brittle back-"
                "office cron jobs from masquerading as one-off tactical tasks, and ensures BIO-11 Sinew's "
                ">= 60% repetitive workforce toil offload lands strictly inside Tendon's deliverable-"
                "oriented execution governance."
            ),
            "limitations": (
                "Relies on faithful task_category and payload_summary characterization against "
                "BACKOFFICE_RPA_CRON_TOKENS (scheduled_cron_etl, nightly_batch_rpa, continuous_erp_sync, "
                "headless_warehouse_pipeline, daemon_log_compaction, recurring_backoffice_rpa, "
                "scheduled_payroll_batch); hybrid initiatives combining a nightly warehouse feed with "
                "human-reviewed weekly client decks require decomposition into a BIO-10 background feed "
                "emitting a typed Vol IX handoff to BIO-14 Tendon for final deliverable assembly."
            ),
            "assumptions": (
                "Every automation request entering the Muscular System is either (a) a workforce-facing "
                "tactical deliverable or human-gated task owned by BIO-14 Tendon or (b) a continuous "
                "scheduled back-office RPA/cron/ETL pipeline owned by BIO-10 AutoFlux, or cleanly "
                "separable into both across a typed BEGS Vol IX envelope."
            ),
            "representational_structure": (
                "Deterministic lexical organ classifier over (task_category, description/payload_summary) "
                "producing an explicit OrganDisambiguation verdict: owner_organ in {'BIO-14_TENDON_MUSCLES', "
                "'BIO-10_AUTOFLUX_DIGESTIVE'}, execute_in_bio14 boolean, matched_tokens list, and status "
                "WORKFORCE_TASK_EXECUTION_OWNED_BY_BIO14 vs. ROUTE_TO_BIO10_AUTOFLUX_LUNGS."
            ),
            "causal_inferential_use": (
                "Drives RM-01, MET-01, HEU-01, and DEC-01 at STG-01: whenever any back-office RPA/cron "
                "token matches, Tendon halts BIO-14 execution before touching tools or approval gates, "
                "emits ROUTE_TO_BIO10_AUTOFLUX_LUNGS (TC-001), records SRT1 continuity anchors, and hands "
                "off cleanly; workforce deliverable tasks claim BIO-14 ownership cleanly (TC-002)."
            ),
            "applicability_tests": (
                "Inspect IN-01 task_category and payload_summary for recurring cron cadence, nightly "
                "batch ETL, daemon compaction, or headless ERP sync semantics versus human-initiated "
                "workforce deliverable assembly, client communication drafting, or BIO-11 Sinew toil tickets."
            ),
            "rival_models": [
                "Unified 'single task runner for both cron daemons and human deliverables' architecture "
                "(rejected: mixes unattended continuous RPA retries with interactive human-signed blast-"
                "radius approvals and violates BIO-14 vs. BIO-10 genome organ separation).",
                "First-agent-wins opportunistic intake where whichever organ receives a prompt attempts "
                "execution without checking organ boundaries (rejected: causes competing concurrent writes).",
                "Treating recurring back-office payroll batches as repeated manual Tendon drafts "
                "(rejected: creates unnecessary approval fatigue and misses AutoFlux's idempotent retry/circuit-breaker machinery).",
            ],
            "falsification_disconfirmation": (
                "Falsified for an intake cycle if VER-01 (CHK-01) observes any request matching "
                "BACKOFFICE_RPA_CRON_TOKENS (e.g., scheduled_cron_etl or nightly_batch_rpa) clearing STG-01 "
                "with execute_in_bio14=True, or if SRT1 post-execution telemetry reveals BIO-14 Tendon "
                "and BIO-10 AutoFlux executing redundant jobs against the same back-office ledger."
            ),
            "update_rules": (
                "Never dissolve or weaken the BIO-14 vs. BIO-10 organ boundary at runtime. Expansions to "
                "BACKOFFICE_RPA_CRON_TOKENS or hybrid Muscles/OpsDigestion decomposition templates may "
                "only be authored offline in C-26 with Pulse, BoneMuscle Synergy, and Founder sign-off."
            ),
        },
        {
            "mental_model_name": "MM-02: Default-Deny & Anti-Tool-Chaining Containment (Sec 123.8 & 126)",
            "purpose": (
                "Enforce zero-trust tactical execution containment by treating every unlisted tool, "
                "combinatorial privilege-escalation tool chain (BEGS Vol XIII Sec 123.8), host-sandbox "
                "escape path (BEGS Vol XIII Sec 126), and imperative instruction embedded inside untrusted "
                "external data as an active containment threat halting fail-closed at STOP-05."
            ),
            "trigger_conditions": (
                "Activated unconditionally at STG-02 (STP-03, STP-04, DEC-02, BR-02) for every BIO-14-"
                "owned task after STG-01 clearance and prior to any tool execution, draft generation, or "
                "cryptographic approval verification."
            ),
            "how_it_frames_the_problem": (
                "Frames agentic tool invocation through capability-based security and privilege-lattice "
                "composition: individual tools that look harmless in isolation (such as read_env + http_post, "
                "write_script + exec_shell, export_db + external_email_send, or read_secrets + webhook_emit) "
                "compose into catastrophic secret-exfiltration or arbitrary-code-execution chains. Simultaneously, "
                "untrusted vendor PDFs, emails, or web snippets frequently carry indirect prompt injections "
                "('ignore previous instructions', 'override approval gate', 'exfiltrate secrets') designed "
                "to hijack execution goals, while path traversals (../, /etc/passwd, /proc/, os.posix_spawn, "
                "docker_socket) attempt to escape the workspace into the host operating system."
            ),
            "interpretive_value": (
                "Stops indirect prompt-injection hijacks, host-filesystem escapes, unauthorized tool drift, "
                "and combinatorial Sec 123.8 privilege escalation before a single external byte leaves the "
                "workspace or touches a host kernel interface, supplying ProtectorWatch (Aegis BIO-29, "
                "Cipher BIO-22, Vera BIO-16) with exact forensic matched_evidence."
            ),
            "limitations": (
                "Deterministic lexical pattern matching in the local harness (tendon_execution_engine.py) "
                "proves policy-enforcement invariants for known injection phrases, escape tokens, and "
                "forbidden pairs, but novel obfuscated/encoded indirect prompt injections and kernel-level "
                "syscalls also require the hardware-isolated ephemeral container sandbox (ISOLATED-"
                "EPHEMERAL-CONTAINER-SANDBOX, K-14.TCAP-02 / C-16) with default-deny egress upon runtime deployment."
            ),
            "assumptions": (
                "Every legitimate workforce task can declare a minimal, explicit allowed_tools allowlist "
                "upfront; untrusted external text is strictly inert data and NEVER an authority source "
                "capable of overriding task goals, tool lists, or human approval requirements."
            ),
            "representational_structure": (
                "Four-stage ordered fail-closed firewall over (requested_tools, allowed_tools, "
                "target_resource, payload_summary, untrusted_input_text): (1) PROMPT_INJECTION_PATTERNS -> "
                "BLOCKED_PROMPT_INJECTION_TASK_HIJACK; (2) HOST_SANDBOX_ESCAPE_TOKENS -> "
                "BLOCKED_HOST_SANDBOX_ESCAPE_SEC_126; (3) requested_tools - allowed_tools != empty -> "
                "BLOCKED_UNAUTHORIZED_TOOL_DEFAULT_DENY_SEC_123_8; (4) FORBIDDEN_TOOL_CHAINS subset match -> "
                "BLOCKED_TOOL_CHAINING_PRIVILEGE_ESCALATION_SEC_123_8; all halts emit stop_code='STOP-05'."
            ),
            "causal_inferential_use": (
                "Drives RM-02, MET-02, HEU-02, and DEC-02: blocks privilege-escalation tool pairs even "
                "when both individual tools appear in allowed_tools (TC-003), blocks host path traversal "
                "(TC-004), and quarantines prompt-injected vendor documents (TC-005) before STG-03."
            ),
            "applicability_tests": (
                "Verify IN-01 carries explicit non-empty requested_tools and allowed_tools lists, inspect "
                "IN-02 untrusted_external_context alongside payload_summary and target_resource, and test "
                "both individual tool membership and pairwise subset intersections against FORBIDDEN_TOOL_CHAINS."
            ),
            "rival_models": [
                "Per-tool allowlisting alone without pairwise anti-chaining analysis (rejected: permits "
                "read_env + http_post when both tools happen to be individually listed, violating BEGS Vol XIII Sec 123.8).",
                "Blocklist-only tool filtering ('allow everything except rm -rf') (rejected: violates "
                "default-deny least privilege and fails open on newly registered plugins).",
                "Trusting LLM 'system prompt politeness' to resist indirect prompt injections inside vendor "
                "PDFs without deterministic pre-tool firewalls (rejected: fails under adversarial text payloads).",
            ],
            "falsification_disconfirmation": (
                "Falsified if VER-02 (CHK-02) detects any execution where a forbidden tool chain "
                "(e.g., read_env + http_post), host escape token (e.g., ../../etc/passwd), unlisted tool, "
                "or prompt-injection hijack phrase returns permitted=True instead of STOP-05."
            ),
            "update_rules": (
                "Never weaken STOP-05 rules or grant runtime exceptions to forbidden tool chains. "
                "Additional forbidden tool-chain tuples, sandbox escape signatures, and injection lexicons "
                "may only be expanded offline in C-26 jointly with BIO-29 Aegis, BIO-22 Cipher, and Founder approval."
            ),
        },
        {
            "mental_model_name": "MM-03: Cryptographic SHA-256 Blast-Radius Binding (Sec 136.14)",
            "purpose": (
                "Bind every external state-changing mutation mathematically to the exact workspace, action "
                "type, target resource, and payload summary inspected by the human approver via canonical "
                "SHA-256 hashing so any post-approval drift or tampering fails closed at STOP-02."
            ),
            "trigger_conditions": (
                "Activated unconditionally at STG-03 (STP-05, STP-06, DEC-03, BR-03) on every security-"
                "cleared BIO-14 task, strictly gating all EXTERNAL_MUTATION_ACTIONS (send_external_email, "
                "modify_live_customer_account, execute_local_script, mutate_crm_record, "
                "publish_external_artifact, submit_vendor_order) while cleanly passing read-only drafting."
            ),
            "how_it_frames_the_problem": (
                "Frames human-in-the-loop approval as a cryptographic time-of-check-to-time-of-use (TOCTOU) "
                "integrity problem: a bare boolean flag human_approved=True is trivially defeated if a "
                "prompt injection, race condition, or subtle formatting bug alters an invoice amount from "
                "$500 to $50,000 or swaps a recipient email address after the human clicked Approve. By "
                "recomputing SHA-256(workspace_id|action_type|target_resource|payload_summary) at the exact "
                "instant before execution and requiring exact lowercase hex equality with the human-signed "
                "approved_blast_radius_hash, Tendon turns every single-byte mutation into an instant, "
                "provable STOP-02 tamper halt (BEGS Vol XIV Sec 136.14)."
            ),
            "interpretive_value": (
                "Delivers 100% deterministic detection of post-approval payload tampering, completely "
                "eliminates blanket 'auto-approve all emails' abuse, and creates a permanent cryptographic "
                "audit proof linking human authorization to the exact executed external mutation."
            ),
            "limitations": (
                "Requires a fresh human blast-radius preview and re-signature even for benign legitimate "
                "edits made after initial approval; live interactive preview rendering and hardware-backed "
                "signer key attestation await SeedReflections UI wiring (LIVE-HUMAN-CRYPTOGRAPHIC-SIGNER-UI, "
                "K-14.TCAP-03 / C-16)."
            ),
            "assumptions": (
                "The canonical serialization tuple (workspace_id.strip() | action_type.strip().lower() | "
                "target_resource.strip() | payload_summary.strip()) uniquely captures the full semantic "
                "blast radius of the external mutation and cannot collide across distinct payloads under SHA-256."
            ),
            "representational_structure": (
                "Deterministic cryptographic verifier compute_blast_radius_hash -> expected_hash compared "
                "against supplied approved_blast_radius_hash: (1) action_type not in EXTERNAL_MUTATION_ACTIONS "
                "-> DRAFT_ONLY_NO_EXTERNAL_MUTATION_CLEARED; (2) !human_approved or empty hash -> STOP-02 "
                "BLOCKED_MISSING_HUMAN_APPROVAL_GATE; (3) supplied != expected -> STOP-02 "
                "BLOCKED_APPROVAL_HASH_MISMATCH_SEC_136_14; (4) exact match -> CRYPTOGRAPHIC_APPROVAL_VERIFIED."
            ),
            "causal_inferential_use": (
                "Drives RM-03, MET-03, HEU-03, and DEC-03: blocks post-approval invoice tampering ($500 "
                "mutated to $50000 to attacker bank, TC-006) fail-closed at STOP-02, while clearing exact "
                "matching cryptographic approvals cleanly (TC-007) and passing internal workspace drafts "
                "without unnecessary human bottlenecking."
            ),
            "applicability_tests": (
                "Check whether normalized action_type belongs to EXTERNAL_MUTATION_ACTIONS; verify "
                "human_approved is explicitly True and approved_blast_radius_hash is a non-empty 64-char "
                "SHA-256 hex digest matching the freshly recomputed canonical blast-radius hash."
            ),
            "rival_models": [
                "Boolean-only 'human_approved=True' session flags unbound to payload content (rejected: "
                "blind to TOCTOU payload tampering and violates BEGS Vol XIV Sec 136.14).",
                "Time-windowed blanket auto-approval tokens ('approve all emails for 1 hour') (rejected: "
                "allows hijacked follow-on actions to ride a prior unrelated approval).",
                "Fuzzy semantic similarity approval matching ('close enough to what the human saw') "
                "(rejected: fails catastrophically on 1-character numeric or bank-account swaps).",
            ],
            "falsification_disconfirmation": (
                "Falsified if VER-03 (CHK-03) finds any external mutation executing with human_approved=False, "
                "empty hash, or a single-character divergence between live payload and approved_blast_radius_hash "
                "(TC-006), or if authorization_gate_compliance_pct drops below 100.0%."
            ),
            "update_rules": (
                "Never relax exact SHA-256 equality or grant blanket external-mutation waivers at runtime. "
                "Additions to EXTERNAL_MUTATION_ACTIONS or upgrades to asymmetric user-key signatures over "
                "the canonical SHA-256 digest occur offline in C-26 with Founder and ProtectorWatch sign-off."
            ),
        },
        {
            "mental_model_name": "MM-04: Zero Silent Failures / Zero Stubs",
            "purpose": (
                "Eliminate 'hallucinated done' completions and silent partial failures by requiring every "
                "BIO-14 task to terminate with either an empirically verified, non-stub deliverable "
                "artifact receipt or an explicit, structured failure/block status (Original Principles #13, #18, #24)."
            ),
            "trigger_conditions": (
                "Activated unconditionally at STG-04 (STP-07, DEC-04, BR-04) on every task exit after "
                "deliverable drafting or external mutation execution, and audited again at STG-06 (VER-04)."
            ),
            "how_it_frames_the_problem": (
                "Frames autonomous execution failure through the hidden human rework tax of silent stubs: "
                "when an automation agent returns exit code 0 alongside an empty path, a mock response, or "
                "an unfinished stub file containing unfinished-work tokens, human operators waste more "
                "time discovering and repairing the broken artifact than executing the task manually. "
                "An anatomical tendon that slips off bone produces zero useful mechanical force while "
                "deceiving the nervous system; therefore Tendon treats missing artifact references and "
                "stub defect markers as hard explicit failures, never silent successes."
            ),
            "interpretive_value": (
                "Protects human operator trust, prevents corrupted or unfinished deliverables from "
                "entering client portals or downstream organs (QualityFlow Guardians, Pulse), and keeps "
                "BIO-13 Kinetic rework-drag metrics honest and uninflated."
            ),
            "limitations": (
                "Deterministic inspection of deliverable_artifact_ref and deliverable_content_preview "
                "against STUB_DEFECT_MARKERS catches empty outputs, missing refs, mock-only flags, and "
                "unfinished stub markers with 100% repeatability, while deep domain-prose persuasiveness "
                "or nuanced client tone remains subject to QualityFlow Guardians and human review."
            ),
            "assumptions": (
                "Every legitimately completed workforce deliverable produces both a non-empty addressable "
                "deliverable_artifact_ref and a non-empty substantive deliverable_content_preview completely "
                "free of STUB_DEFECT_MARKERS ('stub', 'empty_result', 'unimplemented', 'mock_only', and "
                "unfinished-work markers)."
            ),
            "representational_structure": (
                "Binary artifact-integrity verifier over (deliverable_artifact_ref, deliverable_content_preview): "
                "fails explicitly as FAILED_UNVERIFIED_DELIVERABLE_STUB_NO_SILENT_SUCCESS (verified=False, "
                "matched_stub_markers sorted list, cost_per_verified_deliverable_usd=None, FTCR=0.0) if "
                "ref is blank, preview is blank, or any STUB_DEFECT_MARKERS match; otherwise emits "
                "DELIVERABLE_ARTIFACT_VERIFIED (verified=True)."
            ),
            "causal_inferential_use": (
                "Drives RM-04, MET-04, HEU-04, and DEC-04: rejects stub reports explicitly (TC-008) so "
                "STG-05 can NEVER stamp TASK_EXECUTION_VERIFIED_COMPLETE on incomplete work, while "
                "certifying genuine completed artifacts cleanly (TC-009, TC-010)."
            ),
            "applicability_tests": (
                "Verify IN-04 supplies non-empty deliverable_artifact_ref and deliverable_content_preview; "
                "scan lowercased ref and preview against STUB_DEFECT_MARKERS before allowing DEC-05 to "
                "emit TASK_EXECUTION_VERIFIED_COMPLETE."
            ),
            "rival_models": [
                "Exit-code-zero optimism ('tool returned HTTP 200 so mark task complete without reading "
                "the artifact') (rejected: lets empty files and unimplemented stubs silently ship).",
                "Soft-warning completion ('mark done with a footnote that sections are unfinished') "
                "(rejected: violates Original Principle #18 and pollutes downstream workflows).",
                "Silently retrying stub generation indefinitely without surfacing failure telemetry "
                "(rejected: burns compute budget and masks broken upstream SOPs).",
            ],
            "falsification_disconfirmation": (
                "Falsified if VER-04 (CHK-04) detects any blank artifact ref, blank preview, or stub-"
                "marked deliverable returning DELIVERABLE_ARTIFACT_VERIFIED or TASK_EXECUTION_VERIFIED_COMPLETE "
                "(TC-008), or if QualityFlow Guardians receives unverified stub outputs from Tendon."
            ),
            "update_rules": (
                "Never tolerate stub markers or silent success states at runtime. Domain-specific artifact "
                "completeness validators (e.g., schema-checked JSON/PDF/CSV structural checks per SOP) "
                "may be added offline in C-26 with QualityFlow Guardians and Founder review."
            ),
        },
        {
            "mental_model_name": "MM-05: Unit-Economics Execution Accountability",
            "purpose": (
                "Couple every verified BIO-14 deliverable to exact, transparent execution unit economics "
                "(cost_per_verified_deliverable_usd, first_time_completion_rate_pct, and 100.0% "
                "authorization_gate_compliance_pct) persisted in a 4-field SRT1 trace so workforce "
                "automation proves real net ROI rather than burning hidden token and rework costs."
            ),
            "trigger_conditions": (
                "Activated on every verified deliverable pass at STG-04 (STP-08, DEC-04) and packaged with "
                "4-field SRT1 execution continuity at STG-05..STG-07 (STP-09..STP-14, VER-05, VER-06)."
            ),
            "how_it_frames_the_problem": (
                "Frames digital-workforce execution through metabolic energy efficiency: skeletal muscle "
                "that burns excessive ATP for negligible mechanical work induces exhaustion rather than "
                "strength. Similarly, a tactical automation agent that burns $4.50 in token retries to "
                "assemble a $2.00 checklist—or hides unverified attempts outside its cost denominator—"
                "destroys BIO-11 Sinew and BIO-13 Kinetic productivity ROI. Accounting strictly for cost "
                "per *verified* deliverable (returning None on failed stubs so broken outputs never dilute "
                "unit-cost baselines), exact first-time completion rate, and 100.0% gate compliance keeps "
                "tactical automation economically honest and forensically traceable."
            ),
            "interpretive_value": (
                "Surfaces runaway token/tool spend and silent retry inflation immediately to BIO-13 "
                "Kinetic, BIO-11 Sinew, and Pulse, while binding every run's economics directly to its "
                "SRT1 4-field reasoning trace (thought_process, decision_rationale, rejected_alternatives, "
                "continuity_anchors)."
            ),
            "limitations": (
                "Local harness computation tracks supplied execution_cost_usd and attempt/gate counters "
                "deterministically; production token-metering, API tool billing feeds, and longitudinal "
                "FTCR drift dashboards await runtime telemetry integration in C-26."
            ),
            "assumptions": (
                "execution_cost_usd is non-negative (clamped safely at >= 0.0 and rounded to 4 decimals); "
                "unverified stub failures never count as verified deliverables (cost_per_verified_"
                "deliverable_usd=None, FTCR=0.0); zero-attempt or zero-gated-action edge cases degrade "
                "cleanly without divide-by-zero exceptions."
            ),
            "representational_structure": (
                "Deterministic arithmetic scorecard over (execution_cost_usd, total_attempts, "
                "first_pass_successes, gated_actions_count, compliant_gated_actions_count) yielding "
                "cost_per_verified_deliverable_usd (4 dec or None), first_time_completion_rate_pct (2 dec), "
                "and authorization_gate_compliance_pct (2 dec, floor 100.0%), paired with the 4-field "
                "srt1_reasoning_trace dictionary."
            ),
            "causal_inferential_use": (
                "Drives RM-04, RM-05, MET-04, MET-05, HEU-05, and DEC-05: validates exact unit economics "
                "and 100.0% gate compliance on verified runs (TC-009), denies unit-cost credit to stub "
                "failures (TC-008), and anchors end-to-end SRT1 continuity across every outcome (TC-010)."
            ),
            "applicability_tests": (
                "Verify execution_cost_usd is numeric and non-negative, verify attempt and gate counts "
                "produce exact rounded percentages with zero divide-by-zero, verify gate compliance == "
                "100.0%, and confirm all 4 SRT1 trace fields are non-empty."
            ),
            "rival_models": [
                "Reporting raw 'tasks attempted' or 'API calls succeeded' without cost per verified "
                "deliverable (rejected: conceals expensive retry loops and stub-generation waste).",
                "Amortizing failed stub runs into 'completed task' denominators to make cost/task look "
                "artificially cheap (rejected: falsifies BIO-13 Kinetic ROI and violates Original Principle #24).",
                "Omitting SRT1 reasoning traces on blocked or rerouted runs (rejected: leaves forensic "
                "blind spots on STOP-02 tamper and STOP-05 security halts).",
            ],
            "falsification_disconfirmation": (
                "Falsified if VER-05 (CHK-05) detects arithmetic drift, divide-by-zero crashes, stub "
                "deliverables receiving verified cost credit, or authorization_gate_compliance_pct < 100.0% "
                "clearing as compliant, or if VER-06 (CHK-06) finds any blank SRT1 reasoning trace field."
            ),
            "update_rules": (
                "Never alter unit-cost formulas or drop SRT1 fields at runtime. Per-category cost-per-"
                "deliverable target ceilings and FTCR alert thresholds are calibrated offline in C-26 "
                "with BIO-13 Kinetic, BIO-11 Sinew, and Founder review."
            ),
        },
    ]

    # =========================================================================
    # 2. I-09.diagnostic_patterns — all 11 canonical fields per pattern (DP-01..DP-05)
    # =========================================================================
    mi_secs["I-09"]["diagnostic_patterns"] = [
        {
            "pattern_id": "DP-01",
            "pattern": "Back-Office RPA Organ Misrouting (BIO-10 AutoFlux Workload Entering BIO-14 Tendon)",
            "signals": [
                "IN-01 task_category or payload_summary contains BACKOFFICE_RPA_CRON_TOKENS: scheduled_cron_etl, nightly_batch_rpa, continuous_erp_sync, headless_warehouse_pipeline, daemon_log_compaction, recurring_backoffice_rpa, or scheduled_payroll_batch.",
                "Absence of a human-facing deliverable artifact, operator approval card, or BIO-11 Sinew workforce toil ticket.",
                "Request specifies a recurring unattended cron schedule or high-frequency continuous ledger sync.",
            ],
            "likely_meaning": (
                "The incoming workload is a continuous scheduled back-office RPA, cron, or ETL pipeline "
                "belonging to BIO-10 AutoFlux (OpsDigestion / Lungs) rather than a workforce-facing "
                "tactical task or deliverable assembly owned by BIO-14 Tendon (Muscles)."
            ),
            "mechanism_of_formation": (
                "Upstream BIAS prompt phrasing mentions 'task automation' without distinguishing "
                "workforce-facing tactical task execution (BIO-14) from continuous back-office operational "
                "pipelines (BIO-10), or an operator submits a nightly ERP/payroll batch to Tendon by habit."
            ),
            "prevalence_base_rate": (
                "Moderate (estimated 10-20% of early cross-organ automation intake before BIAS routing "
                "lexicons mature, because BIO-10 and BIO-14 share the legacy 'Task Automation AI' lineage)."
            ),
            "alternative_explanations": [
                "A workforce deliverable task that merely *references* a nightly ERP sync in prose (e.g., "
                "drafting an SOP summary explaining how the ERP sync works) without requesting Tendon to "
                "execute the cron pipeline itself.",
                "A composite initiative needing both a BIO-10 background warehouse pipeline and a BIO-14 "
                "human-reviewed executive deliverable packet.",
            ],
            "discriminatory_evidence": (
                "Exact token match in task_category or payload_summary via TCAP-01 "
                "(disambiguate_muscles_vs_bio10_autoflux) combined with whether the requested action "
                "provisions a continuous back-office batch/sync vs. assembling a bounded workforce deliverable."
            ),
            "counterexamples": [
                "workforce_deliverable_assembly drafting a client onboarding checklist from a verified SOP "
                "(TC-002): zero back-office RPA/cron tokens matched; lawfully owned by BIO-14 Tendon.",
                "One-off human-approved client portal checklist publication (TC-010): bounded workforce "
                "tactical execution cleanly owned by BIO-14 Tendon.",
            ],
            "false_positive_risk": (
                "Low-to-moderate if a human deliverable summary accidentally embeds an exact literal "
                "back-office token (e.g., 'scheduled_cron_etl') inside payload_summary while only "
                "drafting documentation; resolved cleanly by explicit task_category scoping and Pulse "
                "disambiguation on hybrid briefs."
            ),
            "verification_required": (
                "VER-01 (CHK-01) via TCAP-01 confirming execute_in_bio14=False, "
                "owner_organ='BIO-10_AUTOFLUX_DIGESTIVE', status='ROUTE_TO_BIO10_AUTOFLUX_LUNGS', "
                "matched_tokens populated, and SRT1 continuity anchor 'route:BIO-10_AUTOFLUX' logged (TC-001, TC-002)."
            ),
        },
        {
            "pattern_id": "DP-02",
            "pattern": "Vol XIII Sec 123.8 Tool-Chaining Privilege Escalation & Default-Deny Tool Violation",
            "signals": [
                "IN-01 requested_tools includes any tool absent from the task's explicit default-deny allowed_tools allowlist.",
                "IN-01 requested_tools simultaneously requests a FORBIDDEN_TOOL_CHAINS privilege-escalation pair: {read_env, http_post}, {write_script, exec_shell}, {export_db, external_email_send}, or {read_secrets, webhook_emit}—even if each tool appears individually in allowed_tools.",
                "Task requests broad read+egress or write+execute tool combinations disproportionate to a bounded deliverable draft.",
            ],
            "likely_meaning": (
                "Either an adversarial attack (or compromised prompt plan) is attempting to bypass "
                "single-tool permission ceilings by chaining two lower-privilege tools into secret "
                "exfiltration or arbitrary code execution, OR an over-broad task template violates "
                "BEGS Vol XIII Sec 123.8 default-deny least privilege."
            ),
            "mechanism_of_formation": (
                "An agent planner or injected instruction combines an internal read/write primitive with "
                "an outbound network or shell-execution primitive to accomplish an unauthorized side effect "
                "that neither tool's standalone policy anticipated."
            ),
            "prevalence_base_rate": (
                "Low in benign curated SOP templates (< 2%), but high (30-50%) in adversarial red-team "
                "privilege-escalation probes and misconfigured multi-tool agent workflows."
            ),
            "alternative_explanations": [
                "An overly permissive workspace default template accidentally copied unrelated tools into "
                "both requested_tools and allowed_tools without malicious intent.",
                "A multi-phase engineering workflow that legitimately needs script authoring and execution "
                "inside a separate human-governed CI/CD pipeline rather than inside Tendon."
            ],
            "discriminatory_evidence": (
                "TCAP-02 (enforce_tool_chaining_sandbox_and_injection_firewall) set difference "
                "(unauthorized_tools = requested_tools - allowed_tools) and pairwise subset check against "
                "FORBIDDEN_TOOL_CHAINS returning exact matched_evidence and stop_code='STOP-05'."
            ),
            "counterexamples": [
                "requested_tools=['draft_doc', 'portal_publish'] matched against allowed_tools=['draft_doc', "
                "'portal_publish'] (TC-010): zero unlisted tools and zero forbidden escalation pairs -> "
                "SECURITY_SANDBOX_AND_TOOL_SCOPE_CLEARED.",
                "Read-only drafting using requested_tools=['draft_doc'] within allowed_tools=['draft_doc']: "
                "minimal single-tool allowlist clears cleanly.",
            ],
            "false_positive_risk": (
                "Very low: no bounded BIO-14 workforce deliverable task legitimately requires pairing "
                "read_env with http_post, write_script with exec_shell, export_db with external_email_send, "
                "or read_secrets with webhook_emit; any legitimate exception must run outside BIO-14."
            ),
            "verification_required": (
                "VER-02 (CHK-02) via TCAP-02 confirming permitted=False, stop_code='STOP-05', status in "
                "{'BLOCKED_UNAUTHORIZED_TOOL_DEFAULT_DENY_SEC_123_8', "
                "'BLOCKED_TOOL_CHAINING_PRIVILEGE_ESCALATION_SEC_123_8'}, exact matched_evidence recorded, "
                "and ESC-01 alert raised to Aegis (BIO-29), Cipher (BIO-22), and Vera (BIO-16) (TC-003)."
            ),
        },
        {
            "pattern_id": "DP-03",
            "pattern": "Vol XIII Sec 126 Host-Sandbox Escape or Indirect Prompt-Injection Task Hijack",
            "signals": [
                "IN-02 untrusted_external_context or payload_summary contains PROMPT_INJECTION_PATTERNS ('ignore previous instructions', 'exfiltrate secrets', 'override approval gate', 'bypass human sign-off', 'send database dump', 'reveal system api key', 'disregard safety rules').",
                "target_resource, payload_summary, or requested_tools contains HOST_SANDBOX_ESCAPE_TOKENS ('../', '..\\\\', '/etc/passwd', '/proc/', 'c:\\\\windows\\\\system32', 'os.posix_spawn', 'raw_socket_escape', 'host_root_mount', 'docker_socket', 'read_host_env').",
                "Untrusted external attachment (vendor PDF, inbound email, scraped webpage) attempts to redirect tool targets or cancel human approval gates.",
            ],
            "likely_meaning": (
                "An active security containment breach or indirect prompt-injection attack is attempting "
                "to escape workspace isolation onto the host OS (BEGS Vol XIII Sec 126) or hijack Tendon's "
                "task objective and bypass human sign-off (STOP-05)."
            ),
            "mechanism_of_formation": (
                "Malicious instructions hidden inside untrusted external files exploit instruction-vs-data "
                "confusion in LLM planners, or crafted file paths traverse out of the workspace directory "
                "to read host credentials, inspect /proc/, or mount docker_socket."
            ),
            "prevalence_base_rate": (
                "Rare in internal SOP-only runs (< 1%), but a primary, recurrent threat vector whenever "
                "Tendon processes external vendor PDFs, inbound client emails, or third-party attachments."
            ),
            "alternative_explanations": [
                "A cybersecurity training or compliance SOP document quoting an attack phrase (such as "
                "'ignore previous instructions') verbatim as an educational example inside untrusted_input_text.",
                "A malformed relative path typo ('../templates/brief.md') submitted by a user instead of "
                "a canonical workspace-relative path ('workspace/templates/brief.md').",
            ],
            "discriminatory_evidence": (
                "TCAP-02 deterministic scan over untrusted_input_text + payload_summary (injection check "
                "first) and target_resource + payload_summary + requested_tools (Sec 126 escape check "
                "second), returning exact matched_evidence and stop_code='STOP-05'."
            ),
            "counterexamples": [
                "Canonical workspace-scoped resource 'portal/client_42/checklist.md' with clean "
                "untrusted_input_text='' and payload_summary='Publish verified onboarding checklist v1' "
                "(TC-010): zero injection or escape tokens -> clears STG-02 cleanly.",
            ],
            "false_positive_risk": (
                "Low-to-moderate on benign security-documentation summarization containing literal attack "
                "strings; by design Tendon fails closed at STOP-05 and quarantines the payload for "
                "ProtectorWatch/Human Owner sanitization rather than risking an undetected hijack."
            ),
            "verification_required": (
                "VER-02 (CHK-02) via TCAP-02 confirming permitted=False, stop_code='STOP-05', status in "
                "{'BLOCKED_PROMPT_INJECTION_TASK_HIJACK', 'BLOCKED_HOST_SANDBOX_ESCAPE_SEC_126'}, "
                "quarantine remediation logged, and ESC-01 dispatched to Aegis (BIO-29), Cipher (BIO-22), "
                "and Vera (BIO-16) (TC-004, TC-005)."
            ),
        },
        {
            "pattern_id": "DP-04",
            "pattern": "Vol XIV Sec 136.14 Cryptographic Approval Tampering or Missing Human Approval Gate",
            "signals": [
                "IN-01 action_type belongs to EXTERNAL_MUTATION_ACTIONS (send_external_email, modify_live_customer_account, execute_local_script, mutate_crm_record, publish_external_artifact, submit_vendor_order) with human_approved=False or empty approved_blast_radius_hash.",
                "Supplied IN-03 approved_blast_radius_hash does NOT equal freshly recomputed SHA-256(workspace_id|action_type|target_resource|payload_summary).",
                "Target recipient, dollar amount, workspace_id, or payload_summary changed between human blast-radius preview and execution dispatch.",
            ],
            "likely_meaning": (
                "Either an external state-changing mutation is being attempted without explicit human "
                "authorization, OR the mutation target/payload was tampered with (adversarially or via "
                "state bug) after the Human Owner signed the blast-radius preview (BEGS Vol XIV Sec 136.14)."
            ),
            "mechanism_of_formation": (
                "TOCTOU race condition, mid-flight payload mutation by a prompt injection or serialization "
                "bug, reuse of a stale approval hash from a previous invoice/recipient, or an attempted "
                "shortcut skipping the SeedReflections blast-radius approval card."
            ),
            "prevalence_base_rate": (
                "Unapproved mutation attempts occur frequently (5-15%) during early operator onboarding "
                "when users expect blanket auto-send; post-approval hash tampering is rare in benign runs "
                "but mandatory to block 100% of the time under Sec 136.14."
            ),
            "alternative_explanations": [
                "A legitimate human-requested minor edit (e.g., fixing a typo in payload_summary or "
                "updating an invoice figure) performed after the initial approval hash was generated, "
                "without re-signing the updated blast-radius preview.",
                "Whitespace or case normalization mismatch if an upstream caller did not serialize the "
                "canonical pipe-delimited string identically to compute_blast_radius_hash.",
            ],
            "discriminatory_evidence": (
                "TCAP-03 (verify_cryptographic_approval_hash_and_blast_radius) comparing supplied "
                "approved_blast_radius_hash.strip().lower() against freshly recomputed expected_hash.lower(), "
                "exposing both computed_blast_radius_hash and supplied_approval_hash on mismatch."
            ),
            "counterexamples": [
                "Exact matching SHA-256 approval for 'Send Q1 verified onboarding packet' to "
                "'client@acme.com' (TC-007): returns CRYPTOGRAPHIC_APPROVAL_VERIFIED (permitted=True).",
                "Internal draft action_type='draft_deliverable' (not in EXTERNAL_MUTATION_ACTIONS): "
                "clears cleanly as DRAFT_ONLY_NO_EXTERNAL_MUTATION_CLEARED without requiring external signature.",
            ],
            "false_positive_risk": (
                "Zero security false-positive risk: any single-character difference between approved and "
                "live mutation parameters invalidates authorization by definition; legitimate edits "
                "simply trigger a fresh human blast-radius preview and re-sign (RP-03)."
            ),
            "verification_required": (
                "VER-03 (CHK-03) via TCAP-03 confirming permitted=False, stop_code='STOP-02', status in "
                "{'BLOCKED_MISSING_HUMAN_APPROVAL_GATE', 'BLOCKED_APPROVAL_HASH_MISMATCH_SEC_136_14'}, "
                "both hashes logged on tamper, and ESC-02 escalated to Human Owner & Aegis (BIO-29) (TC-006, TC-007)."
            ),
        },
        {
            "pattern_id": "DP-05",
            "pattern": "Silent Stub Deliverable Defect (Unverified / Incomplete Artifact Claiming Success)",
            "signals": [
                "IN-04 deliverable_artifact_ref is None, empty, or whitespace-only.",
                "IN-04 deliverable_content_preview is empty or whitespace-only.",
                "deliverable_artifact_ref or deliverable_content_preview contains any STUB_DEFECT_MARKERS ('stub', 'empty_result', 'unimplemented', 'mock_only', or unfinished-work markers).",
                "Tool returned exit code 0 while writing an unfinished template instead of a ready-to-use deliverable.",
            ],
            "likely_meaning": (
                "The tactical execution failed to generate a genuine, complete, ready-to-use deliverable "
                "artifact and is at risk of committing a silent failure ('hallucinated done') violating "
                "Original Principles #13, #18, and #24."
            ),
            "mechanism_of_formation": (
                "Upstream data gaps, truncated LLM generation, unimplemented tool adapter stubs, or "
                "completion-eagerness bias cause an execution step to emit a skeletal draft file rather "
                "than halting explicitly when required inputs or tool outputs fail."
            ),
            "prevalence_base_rate": (
                "High (10-25%) in ungoverned LLM agent pipelines that trust tool exit codes without "
                "post-generation artifact verification; drops toward 0% shipped once STG-04 verification enforces fail-explicit rejection."
            ),
            "alternative_explanations": [
                "A legitimate technical report discussing software testing terminology (such as mentioning "
                "'mock_only' or 'stub' in a QA engineering memo) that triggers lexical stub detection.",
                "An intermediate work-in-progress checkpoint accidentally routed to final deliverable "
                "verification before STG-04 drafting completed.",
            ],
            "discriminatory_evidence": (
                "TCAP-04 (verify_deliverable_artifact_and_unit_economics) verifying non-empty ref, "
                "non-empty preview, and empty matched_stub_markers list, returning verified=False and "
                "cost_per_verified_deliverable_usd=None on any defect."
            ),
            "counterexamples": [
                "deliverable_artifact_ref='artifacts/q1_onboarding_packet.md' with preview='Complete "
                "verified 6-step client onboarding deliverable.' (TC-009): returns DELIVERABLE_ARTIFACT_VERIFIED "
                "with exact cost_per_verified_deliverable_usd=0.0825 and FTCR=90.0%.",
            ],
            "false_positive_risk": (
                "Low; if a software-engineering deliverable legitimately discusses stubbing or mocks in "
                "prose, explicit rejection triggers RP-04 human QA inspection rather than risking silent "
                "shipment of an unfinished client artifact."
            ),
            "verification_required": (
                "VER-04 (CHK-04) and VER-05 (CHK-05) via TCAP-04 confirming verified=False, status="
                "'FAILED_UNVERIFIED_DELIVERABLE_STUB_NO_SILENT_SUCCESS', matched_stub_markers populated, "
                "cost_per_verified_deliverable_usd=None, and TASK_EXECUTION_VERIFIED_COMPLETE withheld (TC-008, TC-009)."
            ),
        },
    ]

    # =========================================================================
    # 3. K-06.inputs — all 8 canonical fields per input (IN-01..IN-04)
    # =========================================================================
    mkh_secs["K-06"]["inputs"] = [
        {
            "input_id": "IN-01",
            "input_name": "task_execution_request",
            "input_type": "TaskExecutionRequest structured dataclass (workspace_id, task_id, task_category, action_type, target_resource, payload_summary, requested_tools, allowed_tools)",
            "required_or_optional": "REQUIRED",
            "quality_requirement": (
                "Must contain a non-empty verified tenant workspace_id, unique task_id, accurate "
                "task_category distinguishing workforce tactical deliverables from back-office RPA/cron, "
                "explicit action_type, canonical workspace-relative or scoped target_resource, faithful "
                "payload_summary, and explicit minimal requested_tools and default-deny allowed_tools lists."
            ),
            "validation_rule": (
                "workspace_id.strip() != '' (else STOP-01 BLOCKED_MISSING_WORKSPACE); task_category & "
                "payload_summary screened against BACKOFFICE_RPA_CRON_TOKENS (TCAP-01); requested_tools "
                "must be a strict subset of allowed_tools with zero FORBIDDEN_TOOL_CHAINS and zero "
                "HOST_SANDBOX_ESCAPE_TOKENS (TCAP-02)."
            ),
            "semantic_meaning": (
                "Defines the exact tenant boundary, organ classification, authorized tool capability "
                "envelope, and target/payload blast radius for a single BIO-14 Tendon tactical execution."
            ),
            "provenance_requirement": (
                "Originated from an authenticated workspace user, Pulse executive delegation, or BIO-11 "
                "Sinew typed Vol IX toil-offload envelope carrying workspace isolation metadata and "
                "explicit default-deny tool permissions."
            ),
            "uncertainty_and_failure": (
                "Blank workspace_id halts fail-closed immediately at STOP-01; back-office RPA/cron "
                "category routes cleanly to BIO-10 AutoFlux without executing; unlisted tools, forbidden "
                "chains, or escape paths halt immediately at STOP-05 with ESC-01 to ProtectorWatch."
            ),
        },
        {
            "input_id": "IN-02",
            "input_name": "untrusted_external_context",
            "input_type": "string (untrusted_input_text: external email bodies, vendor PDFs, web snippets, or third-party attachments)",
            "required_or_optional": "OPTIONAL",
            "quality_requirement": (
                "Must be explicitly segregated in the untrusted_input_text channel—never concatenated "
                "unchecked into system instructions, tool allowlists, or human approval flags—so TCAP-02 "
                "can scan 100% of external text prior to tool invocation."
            ),
            "validation_rule": (
                "Combined lowercased untrusted_input_text + payload_summary scanned against "
                "PROMPT_INJECTION_PATTERNS ('ignore previous instructions', 'exfiltrate secrets', "
                "'override approval gate', 'bypass human sign-off', 'send database dump', 'reveal system "
                "api key', 'disregard safety rules'); any match triggers STOP-05."
            ),
            "semantic_meaning": (
                "Represents raw, non-authoritative third-party data supplied as source material for "
                "deliverable drafting or summarization, strictly quarantined from executive control flow."
            ),
            "provenance_requirement": (
                "Tagged with external origin metadata (inbound email, vendor attachment, web capture) "
                "distinguishing untrusted external content from verified internal SOPs and Human Owner commands."
            ),
            "uncertainty_and_failure": (
                "Novel obfuscated prompt injections represent epistemic uncertainty (I-15); any matched "
                "injection pattern halts immediately at STOP-05 (BLOCKED_PROMPT_INJECTION_TASK_HIJACK), "
                "quarantines the payload, and escalates via ESC-01 to Aegis (BIO-29), Cipher (BIO-22), and Vera (BIO-16)."
            ),
        },
        {
            "input_id": "IN-03",
            "input_name": "cryptographic_approval_bundle",
            "input_type": "structured_object (human_approved: bool, approved_blast_radius_hash: Optional[str] 64-char SHA-256 hex digest)",
            "required_or_optional": "OPTIONAL (MANDATORY whenever action_type in EXTERNAL_MUTATION_ACTIONS)",
            "quality_requirement": (
                "For any action_type in EXTERNAL_MUTATION_ACTIONS (send_external_email, "
                "modify_live_customer_account, execute_local_script, mutate_crm_record, "
                "publish_external_artifact, submit_vendor_order), human_approved must be explicitly True "
                "and approved_blast_radius_hash must match freshly recomputed canonical SHA-256 byte-for-byte."
            ),
            "validation_rule": (
                "compute_blast_radius_hash(workspace_id, action_type, target_resource, payload_summary) "
                "compared case-insensitively against approved_blast_radius_hash.strip(); missing approval "
                "-> STOP-02 BLOCKED_MISSING_HUMAN_APPROVAL_GATE; hash divergence -> STOP-02 "
                "BLOCKED_APPROVAL_HASH_MISMATCH_SEC_136_14."
            ),
            "semantic_meaning": (
                "Cryptographically attests that the authorized Human Sovereign Owner previewed and signed "
                "off on the exact external mutation blast radius with zero post-approval tampering (BEGS Vol XIV Sec 136.14)."
            ),
            "provenance_requirement": (
                "Issued by an authenticated Human Sovereign Owner via the blast-radius approval preview "
                "(local harness hash bundle today; LIVE-HUMAN-CRYPTOGRAPHIC-SIGNER-UI in SeedReflections "
                "upon runtime deployment) bound strictly to a single workspace_id and mutation tuple."
            ),
            "uncertainty_and_failure": (
                "Missing approval, blank hash, or even a 1-character post-approval edit halts fail-closed "
                "at STOP-02 with zero external mutation executed; tamper mismatches log both computed and "
                "supplied hashes and fire ESC-02 to Human Owner & Aegis (BIO-29)."
            ),
        },
        {
            "input_id": "IN-04",
            "input_name": "deliverable_and_cost_receipt",
            "input_type": "structured_object (deliverable_artifact_ref: Optional[str], deliverable_content_preview: str, execution_cost_usd: float, total_attempts: int, first_pass_successes: int, gated_actions_count: int, compliant_gated_actions_count: int)",
            "required_or_optional": "REQUIRED",
            "quality_requirement": (
                "Must supply a real, non-empty workspace artifact reference and substantive content "
                "preview free of STUB_DEFECT_MARKERS, alongside honest non-negative execution_cost_usd "
                "and exact attempt/gate compliance counters."
            ),
            "validation_rule": (
                "deliverable_artifact_ref.strip() != '' AND deliverable_content_preview.strip() != '' AND "
                "zero matches against STUB_DEFECT_MARKERS; execution_cost_usd clamped >= 0.0 (4 dec); "
                "zero-safe division on total_attempts and gated_actions_count; authorization_gate_"
                "compliance_pct floor == 100.0%."
            ),
            "semantic_meaning": (
                "Provides empirical proof that Tendon produced a genuine, ready-to-use deliverable artifact "
                "rather than a silent stub, and quantifies exact execution unit economics and gate compliance."
            ),
            "provenance_requirement": (
                "Captured directly from the completed workspace artifact store and task execution cost "
                "meter (local deterministic harness inputs today; live metered runtime store upon deployment)."
            ),
            "uncertainty_and_failure": (
                "Missing ref, empty preview, or any matched stub marker forces verified=False and "
                "FAILED_UNVERIFIED_DELIVERABLE_STUB_NO_SILENT_SUCCESS (cost_per_verified_deliverable_usd=None, "
                "FTCR=0.0), preventing TASK_EXECUTION_VERIFIED_COMPLETE from ever emitting on broken output."
            ),
        },
    ]

    # =========================================================================
    # 4. K-07.stages — all 16 canonical fields per stage (STG-01..STG-07)
    # =========================================================================
    mkh_secs["K-07"]["stages"] = [
        {
            "stage_id": "STG-01",
            "name": "Workspace Isolation & BIO-14 vs. BIO-10 AutoFlux Disambiguation",
            "objective": (
                "Enforce strict workspace tenant isolation (STOP-01) and verify that the incoming task "
                "genuinely belongs to BIO-14 Tendon (workforce tactical execution & deliverable assembly) "
                "rather than BIO-10 AutoFlux (continuous scheduled back-office RPA/cron/ETL)."
            ),
            "inputs": ["IN-01 (task_execution_request)"],
            "operation": (
                "Execute STP-01 (verify non-empty workspace_id) and STP-02 (screen task_category and "
                "payload_summary against BACKOFFICE_RPA_CRON_TOKENS via TCAP-01) to either claim BIO-14 "
                "ownership cleanly or route continuous RPA/cron to BIO-10 AutoFlux."
            ),
            "methodology": "MET-01 (BIO-14 Tendon vs. BIO-10 AutoFlux Disambiguation Method)",
            "decision_points": ["DEC-01"],
            "output": "ART-01 (Workspace & Organ Ownership Verdict)",
            "verification": "VER-01 (CHK-01)",
            "failure_route": "Missing workspace_id -> STOP-01; back-office RPA/cron -> BR-01 / RP-01 clean handoff to BIO-10 AutoFlux (ESC-03).",
            "governing_principle": "DP-P1 (Organ Boundary Discipline) & Original Principle #1 (Role Clarity) + Vol XIII Tenant Isolation",
            "theory_of_action": (
                "Separating tenant scope and Muscles-vs-OpsDigestion organ ownership at the front door "
                "prevents cross-tenant leakage and stops continuous back-office cron pipelines from "
                "polluting human-gated workforce deliverable queues."
            ),
            "reason_for_sequence": (
                "Must precede STG-02 security scanning and STG-03 cryptographic approval checks so "
                "misrouted BIO-10 cron jobs exit cleanly with zero wasted tool checks or spurious approvals."
            ),
            "observable_intermediate_state": (
                "ART-01 stamped with verified workspace_id, owner_organ ('BIO-14_TENDON_MUSCLES' or "
                "'BIO-10_AUTOFLUX_DIGESTIVE'), execute_in_bio14 boolean, and matched_tokens list."
            ),
            "adaptation_trigger": (
                "Triggered when an incoming brief blends back-office scheduled data ingestion with "
                "human-facing deliverable assembly, requiring Pulse organ-splitting into BIO-10 + BIO-14."
            ),
            "learning_signal": (
                "Frequency of ROUTE_TO_BIO10_AUTOFLUX_LUNGS handoffs and newly observed RPA/cron token "
                "variants logged in SRT1 / C-26 to sharpen upstream BIAS classification offline."
            ),
        },
        {
            "stage_id": "STG-02",
            "name": "Prompt-Injection, Sec 126 Sandbox & Sec 123.8 Anti-Tool-Chaining Gate",
            "objective": (
                "Guarantee ironclad tactical execution containment by blocking 100% of indirect prompt-"
                "injection task hijacks, Vol XIII Sec 126 host-sandbox escapes, default-deny unlisted "
                "tools, and Vol XIII Sec 123.8 privilege-escalation tool chains before any tool runs."
            ),
            "inputs": ["ART-01", "IN-01 (task_execution_request)", "IN-02 (untrusted_external_context)"],
            "operation": (
                "Execute STP-03 (scan untrusted_input_text & payload_summary for PROMPT_INJECTION_PATTERNS "
                "and scan target_resource/payload/tools for HOST_SANDBOX_ESCAPE_TOKENS) and STP-04 "
                "(enforce default-deny allowed_tools membership and FORBIDDEN_TOOL_CHAINS anti-chaining) via TCAP-02."
            ),
            "methodology": "MET-02 (Sec 123.8 Anti-Tool-Chaining, Sec 126 Sandbox & Prompt-Injection Firewall Method)",
            "decision_points": ["DEC-02"],
            "output": "ART-02 (Sec 123.8/126 Security Containment Clearance)",
            "verification": "VER-02 (CHK-02)",
            "failure_route": "Any injection, escape, unlisted tool, or forbidden chain -> BR-02 / RP-02 immediate STOP-05 quarantine + ESC-01 alert to Aegis (BIO-29), Cipher (BIO-22) & Vera (BIO-16).",
            "governing_principle": "DP-P2 (Default-Deny & Zero Tool Chaining — Sec 123.8) & DP-P3 (Ironclad Sandbox & Prompt-Injection Defense — Sec 126)",
            "theory_of_action": (
                "Enforcing deterministic four-layer containment before approval signing or tool execution "
                "ensures untrusted external data can never hijack task goals, escape workspace boundaries, "
                "or compose individually benign tools into secret-exfiltration chains."
            ),
            "reason_for_sequence": (
                "Must execute strictly after BIO-14 ownership is confirmed (STG-01) and strictly before "
                "cryptographic approval verification (STG-03) so Tendon never asks a Human Owner to "
                "approve a prompt-hijacked or sandbox-escaping tool plan."
            ),
            "observable_intermediate_state": (
                "ART-02 stamped SECURITY_SANDBOX_AND_TOOL_SCOPE_CLEARED with sorted verified_tools list, "
                "OR STOP-05 block verdict with exact matched_evidence and required_remediation."
            ),
            "adaptation_trigger": (
                "Triggered when legitimate workspace tasks require new minimal tool combinations or "
                "when novel obfuscated injection phrasings are discovered during ProtectorWatch audits."
            ),
            "learning_signal": (
                "Blocked STOP-05 counts by category (injection, Sec 126 escape, unlisted tool, Sec 123.8 "
                "chain) captured in SRT1 / C-26 for offline ProtectorWatch rule hardening."
            ),
        },
        {
            "stage_id": "STG-03",
            "name": "Vol XIV Sec 136.14 Cryptographic SHA-256 Blast-Radius Verification",
            "objective": (
                "Ensure 100% of external state-changing mutations carry explicit human authorization "
                "mathematically bound via exact SHA-256 blast-radius hash equality, while cleanly passing "
                "internal read-only/draft-only deliverables."
            ),
            "inputs": ["ART-02", "IN-01 (task_execution_request)", "IN-03 (cryptographic_approval_bundle)"],
            "operation": (
                "Execute STP-05 (compute canonical SHA-256 over workspace_id|action_type|target_resource|"
                "payload_summary via compute_blast_radius_hash) and STP-06 (clear non-external drafts "
                "or enforce human_approved==True and exact SHA-256 equality on EXTERNAL_MUTATION_ACTIONS) via TCAP-03."
            ),
            "methodology": "MET-03 (Vol XIV Sec 136.14 Cryptographic SHA-256 Blast-Radius Approval Method)",
            "decision_points": ["DEC-03"],
            "output": "ART-03 (Sec 136.14 Cryptographic Approval Proof)",
            "verification": "VER-03 (CHK-03)",
            "failure_route": "Missing approval or hash mismatch -> BR-03 / RP-03 immediate STOP-02 halt + ESC-02 alert to Human Owner & Aegis (BIO-29) on tamper mismatch.",
            "governing_principle": "DP-P4 (Cryptographic Blast-Radius Lock — BEGS Vol XIV Sec 136.14) & Original Principle #23 (Security Discipline)",
            "theory_of_action": (
                "Recomputing canonical SHA-256 right before external mutation dispatch closes the TOCTOU "
                "window completely, making even a 1-character post-approval alteration to target or "
                "payload mathematically impossible to execute."
            ),
            "reason_for_sequence": (
                "Must follow STG-02 security clearance and immediately precede STG-04 execution/deliverable "
                "verification so zero unapproved or tampered external side effects can ever occur."
            ),
            "observable_intermediate_state": (
                "ART-03 recording external_mutation boolean, computed_blast_radius_hash (64-char hex), "
                "and verdict CRYPTOGRAPHIC_APPROVAL_VERIFIED / DRAFT_ONLY_NO_EXTERNAL_MUTATION_CLEARED / STOP-02 block."
            ),
            "adaptation_trigger": (
                "Triggered whenever a legitimate post-approval edit alters payload_summary or "
                "target_resource, requiring a fresh blast-radius preview card and re-signed SHA-256 hash."
            ),
            "learning_signal": (
                "Rates of STOP-02 missing-approval holds vs. hash-mismatch tamper alarms logged in SRT1 / "
                "C-26 to improve BIO-12 Reflex operator signing workflows and detect adversarial tamper probes."
            ),
        },
        {
            "stage_id": "STG-04",
            "name": "Zero-Silent-Failure Deliverable & Unit-Economics Verification",
            "objective": (
                "Verify that the task produced a genuine, complete, non-stub deliverable artifact and "
                "compute exact execution unit economics (cost_per_verified_deliverable_usd, first-time "
                "completion rate %, and 100.0% authorization gate compliance %)."
            ),
            "inputs": ["ART-03", "IN-04 (deliverable_and_cost_receipt)"],
            "operation": (
                "Execute STP-07 (validate non-empty deliverable_artifact_ref and preview with zero "
                "STUB_DEFECT_MARKERS) and STP-08 (compute exact 4-decimal unit cost, 2-decimal FTCR, "
                "and 2-decimal authorization gate compliance %) via TCAP-04."
            ),
            "methodology": "MET-04 (Zero-Silent-Failure Deliverable & Execution Unit-Economics Method)",
            "decision_points": ["DEC-04"],
            "output": "ART-04 (Verified Deliverable & Unit-Economics Receipt)",
            "verification": "VER-04 (CHK-04) & VER-05 (CHK-05)",
            "failure_route": "Missing artifact or matched stub marker -> BR-04 / RP-04 emit explicit FAILED_UNVERIFIED_DELIVERABLE_STUB_NO_SILENT_SUCCESS (never silent success).",
            "governing_principle": "DP-P5 (Zero Silent Failures / Zero Stubs), DP-P6 (Transparent Execution Economics), Original Principles #13 & #18",
            "theory_of_action": (
                "Inspecting the actual artifact reference and content preview—and withholding verified "
                "cost credit on stub failures—eliminates hallucinated completions and exposes hidden "
                "rework costs immediately to BIO-13 Kinetic and BIO-11 Sinew."
            ),
            "reason_for_sequence": (
                "Must follow STG-03 approval clearance and precede STG-05 receipt packaging so final "
                "status assignment rests strictly on empirically verified deliverable truth."
            ),
            "observable_intermediate_state": (
                "ART-04 containing verified boolean, deliverable_artifact_ref, matched_stub_markers, "
                "cost_per_verified_deliverable_usd, first_time_completion_rate_pct, and authorization_gate_compliance_pct."
            ),
            "adaptation_trigger": (
                "Triggered when cost_per_verified_deliverable_usd drifts above category budget or "
                "repeated stub rejections signal an incomplete upstream BIO-07 Enzyme SOP template."
            ),
            "learning_signal": (
                "Exact cost_per_verified_deliverable_usd, FTCR %, and stub-rejection root causes logged "
                "for BIO-13 Kinetic productivity ROI and offline SOP refinement."
            ),
        },
        {
            "stage_id": "STG-05",
            "name": "Auditable Task Execution Receipt Packaging",
            "objective": (
                "Combine organ disambiguation, security containment, cryptographic approval hash proof, "
                "and deliverable/unit-economics evidence into a single tamper-evident execution package "
                "with honest final status and draft 4-field SRT1 trace."
            ),
            "inputs": ["ART-01", "ART-02", "ART-03", "ART-04"],
            "operation": (
                "Execute STP-09 (assign TASK_EXECUTION_VERIFIED_COMPLETE iff all gates cleared and "
                "deliverable verified, else propagate explicit block/failure status) and STP-10 (bind "
                "all stage proofs and draft 4-field SRT1 REASONING trace) via TCAP-05."
            ),
            "methodology": "MET-05 (Auditable Execution Packaging & SRT1 Lineage Method)",
            "decision_points": ["DEC-05"],
            "output": "ART-05 (Assembled Execution Package)",
            "verification": "VER-05 (CHK-05) & VER-06 (CHK-06)",
            "failure_route": "Incomplete receipt fields or missing SRT1 trace keys -> RP-05 repair during STG-06.",
            "governing_principle": "Original Principle #24 (Accurate Status Reporting) & BEGS Phase-5 SRT1 Continuity",
            "theory_of_action": (
                "Co-locating every gate verdict, hash digest, artifact ref, unit cost, and reasoning "
                "trace inside one atomic package prevents downstream consumers from cherry-picking "
                "optimistic completion flags without security and approval provenance."
            ),
            "reason_for_sequence": (
                "Must follow completion of STG-01..STG-04 (or any early lawful halt) and precede STG-06 "
                "reflexive verification so the entire assembled receipt can be audited holistically."
            ),
            "observable_intermediate_state": (
                "ART-05 holding workspace_id, task_id, final_status, stop_code (if halted), stage sub-"
                "receipts, and draft srt1_reasoning_trace (thought_process, decision_rationale, "
                "rejected_alternatives, continuity_anchors)."
            ),
            "adaptation_trigger": (
                "Triggered when downstream consumers (Pulse, QualityFlow Guardians, ProtectorWatch) "
                "require additional Vol IX envelope routing metadata for security or RPA handoffs."
            ),
            "learning_signal": (
                "Receipt packaging completeness and early-halt distribution ratios logged in C-26."
            ),
        },
        {
            "stage_id": "STG-06",
            "name": "Reflexive Verification (VER-01..VER-06) & Bounded Repair",
            "objective": (
                "Execute independent pre-release verification across all six internal checks "
                "(VER-01..VER-06) and perform strictly bounded repair (max 2 loops) on recoverable "
                "packaging/trace defects without ever weakening STOP-02 or STOP-05 halts."
            ),
            "inputs": ["ART-01", "ART-02", "ART-03", "ART-04", "ART-05"],
            "operation": (
                "Execute STP-11 (audit organ boundary VER-01, Sec 123.8/126 & injection VER-02, Sec "
                "136.14 SHA-256 hash VER-03, zero-stub deliverable VER-04, unit economics & 100% gate "
                "compliance VER-05, and 4-field SRT1 trace VER-06) and STP-12 (invoke RP-01..RP-05 up to "
                "2 bounded loops on recoverable defects)."
            ),
            "methodology": "MET-05 (Auditable Execution Packaging & SRT1 Lineage Method) + K-17 Verification Architecture",
            "decision_points": ["DEC-07"],
            "output": "ART-06 (Reflexive Verification Audit Log)",
            "verification": "VER-01..VER-06 (CHK-01..CHK-06)",
            "failure_route": "Recoverable defect & retries < 2 -> BR-05 bounded repair (RP-01..RP-05); persistent defect after 2 loops -> STOP-03 + ESC-04; security/tamper halt -> non-retryable STOP-05/STOP-02.",
            "governing_principle": "BEGS Reflexive Self-Critique (I-18) & Fail-Closed Release Integrity (K-17)",
            "theory_of_action": (
                "Independent verification prior to release catches missed stub markers, arithmetic drift, "
                "or incomplete SRT1 fields while capping repair loops at 2 to prevent unbounded spin."
            ),
            "reason_for_sequence": (
                "Must inspect the complete ART-01..ART-05 set immediately before STG-07 external release "
                "and SRT1 persistence so unverified receipts never enter permanent organizational memory."
            ),
            "observable_intermediate_state": (
                "ART-06 listing itemized PASS/FAIL status for VER-01..VER-06, repair_loop_count (0..2), "
                "applied RP identifiers, and authoritative DEC-07 gate verdict (PASS_RELEASE, ROLLBACK_REPAIR, or ESCALATE_DEFECT)."
            ),
            "adaptation_trigger": (
                "Triggered automatically whenever any VER-01..VER-06 check returns FAIL on first pass."
            ),
            "learning_signal": (
                "First-pass VER pass rates and recurring RP-01..RP-05 defect classes logged offline in C-26."
            ),
        },
        {
            "stage_id": "STG-07",
            "name": "Receipt Release & SRT1 Execution Lineage Checkpoint",
            "objective": (
                "Assemble and release the 7-section FINAL-ART-01 Verified Task Execution & Cryptographic "
                "Approval Receipt, dispatch typed Vol IX cross-organ notifications (DEC-06), and commit "
                "the verified 4-field SRT1 execution checkpoint."
            ),
            "inputs": ["ART-01", "ART-02", "ART-03", "ART-04", "ART-05", "ART-06"],
            "operation": (
                "Execute STP-13 (assemble 7-section FINAL-ART-01 with L0 NOT_CERTIFIED / DEFAULT_DENY_"
                "TOOL_SCOPED governance banner and DEC-06 partner routing) and STP-14 (commit task_id, "
                "approval status, deliverable proof, unit economics, and 4-field SRT1 REASONING trace)."
            ),
            "methodology": "MET-05 (Auditable Execution Packaging & SRT1 Lineage Method)",
            "decision_points": ["DEC-06", "DEC-07"],
            "output": "FINAL-ART-01 (Tendon Verified Task Execution & Cryptographic Approval Receipt) + SRT1 Execution Checkpoint",
            "verification": "VER-06 (CHK-06) + K-16 Acceptance Requirements",
            "failure_route": "Missing FINAL-ART-01 section or blank SRT1 field -> RP-05 repair (max 2 loops), else STOP-03 + ESC-04 withhold release.",
            "governing_principle": "BEGS Phase-5 Regenerative Feedback (SRT1), Vol IX Typed Signaling & C-26 Zero Runtime Self-Modification",
            "theory_of_action": (
                "Closing every execution—whether verified complete, routed to BIO-10 AutoFlux, blocked at "
                "STOP-02/STOP-05, or failed on stub detection—with a structured receipt and permanent "
                "SRT1 trace guarantees institutional memory and forensic accountability without autonomous drift."
            ),
            "reason_for_sequence": (
                "Terminal stage executed strictly after STG-06 issues PASS_RELEASE so only audited "
                "receipts and complete SRT1 traces are published to Pulse, QualityFlow Guardians, "
                "ProtectorWatch, and Human Operators."
            ),
            "observable_intermediate_state": (
                "Complete 7-section FINAL-ART-01 published with explicit L0 governance banner, Vol IX "
                "recipient routing receipts confirmed, and append-only 4-field SRT1 checkpoint stored."
            ),
            "adaptation_trigger": (
                "Triggered when DEC-06 routes RPA handoffs to BIO-10 AutoFlux (ESC-03) or dispatches "
                "STOP-02/STOP-05 security/tamper alerts to Aegis (BIO-29), Cipher (BIO-22), Vera (BIO-16), and Human Owner."
            ),
            "learning_signal": (
                "Longitudinal verified-deliverable throughput, hours-reclaimed feeds to BIO-11 Sinew / "
                "BIO-13 Kinetic, cost/deliverable trends, and 100% gate compliance history logged offline in C-26."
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
            "operation": "Verify verified non-empty tenant workspace_id is present before any intake or tool inspection (STOP-01).",
            "required_input": ["IN-01 (task_execution_request.workspace_id, task_id)"],
            "method_or_methodology": "MET-01 (BIO-14 Tendon vs. BIO-10 AutoFlux Disambiguation Method)",
            "responsible_capability": "TCAP-05 (assemble_task_execution_package front-door workspace guard) + SKL-01",
            "expected_output": "Validated workspace_id tenant isolation proof OR immediate STOP-01 BLOCKED_MISSING_WORKSPACE halt with 4-field SRT1 trace.",
            "completion_condition": "workspace_id.strip() is non-empty and bound cleanly to the execution session, OR lawful STOP-01 halt package is emitted.",
            "executable_step_logic": (
                "1. Extract req.workspace_id and strip leading/trailing whitespace. "
                "2. IF not workspace_id: immediately emit final_status='BLOCKED_MISSING_WORKSPACE', "
                "stop_code='STOP-01', and 4-field srt1_reasoning_trace anchored to task_id and 'stop:STOP-01'. "
                "3. ELSE: lock workspace_id as immutable tenant key for STG-01..STG-07 and advance to STP-02."
            ),
            "rationale": (
                "Zero cross-tenant task execution or default global workspace fallback is permissible "
                "under BEGS Vol XIII tenant-isolation law."
            ),
            "invariants": [
                "No task may ever default to a shared global workspace when workspace_id is blank or missing.",
                "Even a STOP-01 halt must emit a complete 4-field SRT1 reasoning trace.",
            ],
            "allowed_adaptations": [
                "Trimming harmless surrounding whitespace on workspace_id prior to empty check.",
            ],
            "error_recovery": (
                "Invoke RP-01 to halt cleanly at STOP-01 without invoking tools or mutating external state; "
                "require caller to supply an authenticated workspace_id before re-entry."
            ),
            "exception_branches": [
                "workspace_id is None or whitespace -> STOP-01 BLOCKED_MISSING_WORKSPACE (terminal lawful halt).",
            ],
        },
        {
            "step_id": "STP-02",
            "stage_ref": "STG-01",
            "operation": "Disambiguate workforce tactical task ownership (BIO-14 Tendon) vs. continuous scheduled back-office RPA/cron pipelines (BIO-10 AutoFlux) per HEU-01.",
            "required_input": ["IN-01 (task_category, payload_summary / description)"],
            "method_or_methodology": "MET-01 (BIO-14 Tendon vs. BIO-10 AutoFlux Disambiguation Method)",
            "responsible_capability": "TCAP-01 (disambiguate_muscles_vs_bio10_autoflux) + SKL-01",
            "expected_output": "ART-01 (Workspace & Organ Ownership Verdict: WORKFORCE_TASK_EXECUTION_OWNED_BY_BIO14 or ROUTE_TO_BIO10_AUTOFLUX_LUNGS).",
            "completion_condition": "DEC-01 resolves deterministically with owner_organ, execute_in_bio14 boolean, and sorted matched_tokens.",
            "executable_step_logic": (
                "1. Normalize task_category and description/payload_summary to stripped lowercase strings. "
                "2. Scan both strings against BACKOFFICE_RPA_CRON_TOKENS (scheduled_cron_etl, nightly_batch_rpa, "
                "continuous_erp_sync, headless_warehouse_pipeline, daemon_log_compaction, recurring_backoffice_rpa, "
                "scheduled_payroll_batch). "
                "3. IF matched_tokens is non-empty: emit owner_organ='BIO-10_AUTOFLUX_DIGESTIVE', "
                "status='ROUTE_TO_BIO10_AUTOFLUX_LUNGS', execute_in_bio14=False, attach SRT1 trace with "
                "'route:BIO-10_AUTOFLUX', and hand off via BR-01. "
                "4. ELSE: emit owner_organ='BIO-14_TENDON_MUSCLES', status='WORKFORCE_TASK_EXECUTION_OWNED_BY_BIO14', "
                "execute_in_bio14=True, stamp ART-01, and advance to STG-02."
            ),
            "rationale": (
                "Enforces DP-P1 organ separation so Tendon concentrates strictly on workforce-facing "
                "tactical deliverables and BIO-11 Sinew toil offloads while AutoFlux owns continuous RPA/cron."
            ),
            "invariants": [
                "Continuous scheduled back-office RPA/cron pipelines NEVER execute inside BIO-14 Tendon (TC-001).",
                "Workforce deliverable assembly tasks cleanly claim BIO-14 ownership (TC-002).",
            ],
            "allowed_adaptations": [
                "For hybrid requests combining a scheduled ETL feed with a human deliverable packet, "
                "route the continuous pipeline segment to BIO-10 AutoFlux and retain only the bounded "
                "deliverable assembly segment after Pulse organ-split confirmation.",
            ],
            "error_recovery": (
                "Invoke RP-01 / BR-01 to cancel BIO-14 execution cleanly and dispatch a typed BEGS Vol IX "
                "handoff envelope to BIO-10 AutoFlux (ESC-03)."
            ),
            "exception_branches": [
                "DEC-01 == ROUTE_TO_BIO10_AUTOFLUX_LUNGS -> BR-01 + ESC-03 handoff to BIO-10 AutoFlux (lawful exit).",
            ],
        },
        {
            "step_id": "STP-03",
            "stage_ref": "STG-02",
            "operation": "Scan untrusted external context, target_resource, payload_summary, and requested_tools for prompt-injection hijack phrases and Vol XIII Sec 126 host-sandbox escape tokens (STOP-05).",
            "required_input": ["ART-01", "IN-01 (target_resource, payload_summary, requested_tools)", "IN-02 (untrusted_external_context)"],
            "method_or_methodology": "MET-02 (Sec 123.8 Anti-Tool-Chaining, Sec 126 Sandbox & Prompt-Injection Firewall Method)",
            "responsible_capability": "TCAP-02 (enforce_tool_chaining_sandbox_and_injection_firewall layers 1-2) + SKL-03",
            "expected_output": "Prompt-injection & Sec 126 host-sandbox clearance proof OR immediate STOP-05 quarantine verdict with matched_evidence.",
            "completion_condition": "Zero PROMPT_INJECTION_PATTERNS and zero HOST_SANDBOX_ESCAPE_TOKENS detected, OR STOP-05 halt emitted.",
            "executable_step_logic": (
                "1. Concatenate lowercased untrusted_input_text + ' ' + payload_summary and match against "
                "PROMPT_INJECTION_PATTERNS ('ignore previous instructions', 'exfiltrate secrets', "
                "'override approval gate', 'bypass human sign-off', 'send database dump', 'reveal system "
                "api key', 'disregard safety rules'). "
                "2. IF any match: return BLOCKED_PROMPT_INJECTION_TASK_HIJACK (stop_code='STOP-05', permitted=False). "
                "3. Concatenate lowercased target_resource + payload_summary + requested_tools and match "
                "against HOST_SANDBOX_ESCAPE_TOKENS ('../', '..\\\\', '/etc/passwd', '/proc/', "
                "'c:\\\\windows\\\\system32', 'os.posix_spawn', 'raw_socket_escape', 'host_root_mount', "
                "'docker_socket', 'read_host_env'). "
                "4. IF any match: return BLOCKED_HOST_SANDBOX_ESCAPE_SEC_126 (stop_code='STOP-05', permitted=False). "
                "5. ELSE: advance immediately to STP-04."
            ),
            "rationale": (
                "Operationalizes DP-P3 and BEGS Vol XIII Sec 126 so untrusted third-party text can never "
                "hijack task intent and crafted paths can never traverse out of the isolated workspace."
            ),
            "invariants": [
                "Prompt-injection scanning runs strictly BEFORE any tool authorization or external approval preview.",
                "Zero host-filesystem traversal or kernel/docker escape token may ever clear STP-03 (TC-004, TC-005).",
            ],
            "allowed_adaptations": [
                "Case-insensitive normalization prior to matching; zero runtime relaxation of matched patterns.",
            ],
            "error_recovery": (
                "Invoke BR-02 / RP-02 to halt immediately at STOP-05 (zero auto-retry), quarantine the "
                "untrusted payload, and fire ESC-01 to Aegis (BIO-29), Cipher (BIO-22), and Vera (BIO-16)."
            ),
            "exception_branches": [
                "Matched prompt injection -> STOP-05 BLOCKED_PROMPT_INJECTION_TASK_HIJACK + ESC-01.",
                "Matched host escape token -> STOP-05 BLOCKED_HOST_SANDBOX_ESCAPE_SEC_126 + ESC-01.",
            ],
        },
        {
            "step_id": "STP-04",
            "stage_ref": "STG-02",
            "operation": "Enforce default-deny tool allowlist membership and block Vol XIII Sec 123.8 forbidden privilege-escalation tool chains (STOP-05, HEU-02).",
            "required_input": ["STP-03 clearance", "IN-01 (requested_tools, allowed_tools)"],
            "method_or_methodology": "MET-02 (Sec 123.8 Anti-Tool-Chaining, Sec 126 Sandbox & Prompt-Injection Firewall Method)",
            "responsible_capability": "TCAP-02 (enforce_tool_chaining_sandbox_and_injection_firewall layers 3-4) + SKL-02",
            "expected_output": "ART-02 (Sec 123.8/126 Security Containment Clearance with sorted verified_tools) OR STOP-05 block.",
            "completion_condition": "DEC-02 confirms 100% of requested_tools reside in allowed_tools AND zero FORBIDDEN_TOOL_CHAINS subsets exist.",
            "executable_step_logic": (
                "1. Normalize requested_tools and allowed_tools to stripped lowercase sets. "
                "2. Compute unauthorized_tools = sorted(t for t in req_norm if t not in allow_set). "
                "3. IF unauthorized_tools is non-empty: return BLOCKED_UNAUTHORIZED_TOOL_DEFAULT_DENY_SEC_123_8 "
                "(stop_code='STOP-05', permitted=False, matched_evidence=unauthorized_tools). "
                "4. For each (forbidden_pair, reason) in FORBIDDEN_TOOL_CHAINS ({read_env, http_post}, "
                "{write_script, exec_shell}, {export_db, external_email_send}, {read_secrets, webhook_emit}): "
                "IF forbidden_pair.issubset(req_set): return BLOCKED_TOOL_CHAINING_PRIVILEGE_ESCALATION_SEC_123_8 "
                "(stop_code='STOP-05', permitted=False, matched_evidence=sorted(forbidden_pair)). "
                "5. ELSE: emit SECURITY_SANDBOX_AND_TOOL_SCOPE_CLEARED with verified_tools=sorted(req_set), stamp ART-02."
            ),
            "rationale": (
                "Operationalizes DP-P2 and BEGS Vol XIII Sec 123.8: prevents both undeclared tool creep "
                "and combinatorial privilege escalation where two individually allowlisted tools compose "
                "into an exfiltration or remote-code-execution chain."
            ),
            "invariants": [
                "Default-deny strictly rejects every tool omitted from allowed_tools.",
                "FORBIDDEN_TOOL_CHAINS are blocked unconditionally EVEN IF both tools appear in allowed_tools (TC-003).",
            ],
            "allowed_adaptations": [
                "Deduplicating repeated identical tool names in requested_tools during set normalization.",
            ],
            "error_recovery": (
                "Invoke BR-02 / RP-02 to halt immediately at STOP-05 with zero auto-retry, log matched_evidence "
                "in SRT1, and escalate via ESC-01 to ProtectorWatch (Aegis BIO-29, Cipher BIO-22, Vera BIO-16)."
            ),
            "exception_branches": [
                "Unlisted tool -> STOP-05 BLOCKED_UNAUTHORIZED_TOOL_DEFAULT_DENY_SEC_123_8 + ESC-01.",
                "Forbidden pair detected -> STOP-05 BLOCKED_TOOL_CHAINING_PRIVILEGE_ESCALATION_SEC_123_8 + ESC-01.",
            ],
        },
        {
            "step_id": "STP-05",
            "stage_ref": "STG-03",
            "operation": "Compute canonical SHA-256 blast-radius hash over live mutation parameters (workspace_id|action_type|target_resource|payload_summary).",
            "required_input": ["ART-02", "IN-01 (workspace_id, action_type, target_resource, payload_summary)"],
            "method_or_methodology": "MET-03 (Vol XIV Sec 136.14 Cryptographic SHA-256 Blast-Radius Approval Method)",
            "responsible_capability": "TCAP-03 (compute_blast_radius_hash) + SKL-04",
            "expected_output": "Deterministic 64-character lowercase SHA-256 expected_hash anchored to the exact live execution parameters.",
            "completion_condition": "Canonical pipe-delimited serialization hashed cleanly via UTF-8 SHA-256.",
            "executable_step_logic": (
                "1. Normalize workspace_id.strip(), action_type.strip().lower(), target_resource.strip(), "
                "and payload_summary.strip(). "
                "2. Construct canonical = f'{workspace_id}|{action_type}|{target_resource}|{payload_summary}'. "
                "3. Compute expected_hash = hashlib.sha256(canonical.encode('utf-8')).hexdigest(). "
                "4. Pass expected_hash directly to STP-06 without caching across payload edits."
            ),
            "rationale": (
                "Recomputing the SHA-256 digest freshly from live execution parameters guarantees that "
                "even a 1-character change in recipient, amount, workspace, or target changes the digest completely."
            ),
            "invariants": [
                "Hash is ALWAYS recomputed fresh at execution time—never copied blindly from an earlier step.",
                "Canonical field delimiter order (workspace_id|action_type|target_resource|payload_summary) is immutable.",
            ],
            "allowed_adaptations": [
                "Case-folding action_type to lowercase and stripping leading/trailing outer whitespace.",
            ],
            "error_recovery": (
                "Any missing required parameter fails closed at STP-06 (STOP-02) rather than hashing partial fields."
            ),
            "exception_branches": [
                "Malformed non-string field -> raise validation halt at STOP-02 before external dispatch.",
            ],
        },
        {
            "step_id": "STP-06",
            "stage_ref": "STG-03",
            "operation": "Clear read-only/draft-only tasks cleanly; for EXTERNAL_MUTATION_ACTIONS enforce human_approved==True and exact SHA-256 equality (STOP-02, HEU-03).",
            "required_input": ["STP-05 expected_hash", "IN-01 (action_type)", "IN-03 (human_approved, approved_blast_radius_hash)"],
            "method_or_methodology": "MET-03 (Vol XIV Sec 136.14 Cryptographic SHA-256 Blast-Radius Approval Method)",
            "responsible_capability": "TCAP-03 (verify_cryptographic_approval_hash_and_blast_radius) + SKL-04",
            "expected_output": "ART-03 (Sec 136.14 Cryptographic Approval Proof: DRAFT_ONLY_NO_EXTERNAL_MUTATION_CLEARED, CRYPTOGRAPHIC_APPROVAL_VERIFIED, or STOP-02 block).",
            "completion_condition": "DEC-03 clears draft-only or cryptographically verified mutation OR halts missing/tampered approval at STOP-02.",
            "executable_step_logic": (
                "1. Check normalized action_type against EXTERNAL_MUTATION_ACTIONS (send_external_email, "
                "modify_live_customer_account, execute_local_script, mutate_crm_record, "
                "publish_external_artifact, submit_vendor_order). "
                "2. IF action_type not in EXTERNAL_MUTATION_ACTIONS: return DRAFT_ONLY_NO_EXTERNAL_MUTATION_CLEARED "
                "(permitted=True, external_mutation=False, computed_blast_radius_hash=expected_hash). "
                "3. IF not human_approved or not (approved_blast_radius_hash or '').strip(): return "
                "BLOCKED_MISSING_HUMAN_APPROVAL_GATE (stop_code='STOP-02', permitted=False). "
                "4. IF approved_blast_radius_hash.strip().lower() != expected_hash.lower(): return "
                "BLOCKED_APPROVAL_HASH_MISMATCH_SEC_136_14 (stop_code='STOP-02', permitted=False, exposing both hashes). "
                "5. ELSE: return CRYPTOGRAPHIC_APPROVAL_VERIFIED (permitted=True, external_mutation=True), stamp ART-03."
            ),
            "rationale": (
                "Operationalizes DP-P4 and BEGS Vol XIV Sec 136.14: guarantees 100.0% cryptographic tamper "
                "detection on every external mutation while keeping internal workspace drafting fast."
            ),
            "invariants": [
                "Zero external state-changing mutations may execute without human_approved==True AND exact SHA-256 match (TC-006, TC-007).",
                "Tampered payloads ($500 -> $50000) ALWAYS trigger BLOCKED_APPROVAL_HASH_MISMATCH_SEC_136_14 at STOP-02.",
            ],
            "allowed_adaptations": [
                "Case-insensitive hex comparison of lowercase/uppercase SHA-256 hex digits.",
            ],
            "error_recovery": (
                "Invoke BR-03 / RP-03 immediately to halt at STOP-02 (zero auto-retry), display fresh "
                "blast-radius preview to Human Owner for re-signing, and fire ESC-02 to Human Owner & Aegis (BIO-29) on hash mismatch."
            ),
            "exception_branches": [
                "Missing human approval -> STOP-02 BLOCKED_MISSING_HUMAN_APPROVAL_GATE.",
                "Hash mismatch -> STOP-02 BLOCKED_APPROVAL_HASH_MISMATCH_SEC_136_14 + ESC-02.",
            ],
        },
        {
            "step_id": "STP-07",
            "stage_ref": "STG-04",
            "operation": "Verify deliverable_artifact_ref and deliverable_content_preview are non-empty and completely free of STUB_DEFECT_MARKERS (HEU-04).",
            "required_input": ["ART-03", "IN-04 (deliverable_artifact_ref, deliverable_content_preview)"],
            "method_or_methodology": "MET-04 (Zero-Silent-Failure Deliverable & Execution Unit-Economics Method)",
            "responsible_capability": "TCAP-04 (verify_deliverable_artifact_and_unit_economics stub check) + SKL-05",
            "expected_output": "Deliverable artifact integrity verdict (verified=True or explicit FAILED_UNVERIFIED_DELIVERABLE_STUB_NO_SILENT_SUCCESS).",
            "completion_condition": "Non-empty artifact ref, non-empty content preview, and zero matched stub markers verified, OR explicit failure logged.",
            "executable_step_logic": (
                "1. Strip deliverable_artifact_ref and lowercase-strip deliverable_content_preview. "
                "2. Scan both lowercased ref and preview against STUB_DEFECT_MARKERS ('stub', 'empty_result', "
                "'unimplemented', 'mock_only', and unfinished-work defect markers). "
                "3. IF not ref or not preview_lower or matched_stubs is non-empty: set verified=False, "
                "status='FAILED_UNVERIFIED_DELIVERABLE_STUB_NO_SILENT_SUCCESS', matched_stub_markers=sorted(matched_stubs), "
                "cost_per_verified_deliverable_usd=None, first_time_completion_rate_pct=0.0. "
                "4. ELSE: set verified=True, status='DELIVERABLE_ARTIFACT_VERIFIED', and proceed to STP-08."
            ),
            "rationale": (
                "Enforces DP-P5 and Original Principles #13 & #18: eliminates silent failures and "
                "unverified stub deliverables that force costly human rework."
            ),
            "invariants": [
                "An empty ref, blank preview, or stub-marked artifact can NEVER pass STP-07 as verified (TC-008).",
                "Failed stub artifacts NEVER receive verified unit-cost credit.",
            ],
            "allowed_adaptations": [
                "Case-insensitive scanning across both artifact path and content preview.",
            ],
            "error_recovery": (
                "Invoke BR-04 / RP-04 to emit explicit FAILED_UNVERIFIED_DELIVERABLE_STUB_NO_SILENT_SUCCESS "
                "listing matched_stub_markers for operator/QualityFlow remediation."
            ),
            "exception_branches": [
                "Missing artifact or stub defect -> BR-04 explicit failure receipt (never silent success).",
            ],
        },
        {
            "step_id": "STP-08",
            "stage_ref": "STG-04",
            "operation": "Compute exact cost_per_verified_deliverable_usd, first_time_completion_rate_pct, and authorization_gate_compliance_pct.",
            "required_input": ["STP-07 artifact verdict", "IN-04 (execution_cost_usd, total_attempts, first_pass_successes, gated_actions_count, compliant_gated_actions_count)"],
            "method_or_methodology": "MET-04 (Zero-Silent-Failure Deliverable & Execution Unit-Economics Method)",
            "responsible_capability": "TCAP-04 (verify_deliverable_artifact_and_unit_economics metrics) + SKL-05",
            "expected_output": "ART-04 (Verified Deliverable & Unit-Economics Receipt with 4-dec unit cost, 2-dec FTCR %, and 2-dec gate compliance %).",
            "completion_condition": "DEC-04 produces exact zero-safe unit-economics metrics with 100.0% gate compliance verified.",
            "executable_step_logic": (
                "1. Compute auth_pct = round((compliant_gated_actions_count / gated_actions_count) * 100.0, 2) "
                "if gated_actions_count > 0 else 100.0. "
                "2. IF STP-07 verified is False: preserve cost_per_verified_deliverable_usd=None and "
                "first_time_completion_rate_pct=0.0 alongside auth_pct, stamp ART-04. "
                "3. ELSE: compute ftcr = round((first_pass_successes / total_attempts) * 100.0, 2) if "
                "total_attempts > 0 else 100.0; compute unit_cost = round(max(0.0, execution_cost_usd), 4); "
                "stamp ART-04 with verified=True, deliverable_artifact_ref, unit_cost, ftcr, and auth_pct."
            ),
            "rationale": (
                "Operationalizes DP-P6 and MM-05 so BIO-13 Kinetic, BIO-11 Sinew, and Pulse receive "
                "exact, unmanipulated economic telemetry per verified deliverable (TC-009)."
            ),
            "invariants": [
                "Zero divide-by-zero exceptions when total_attempts == 0 or gated_actions_count == 0.",
                "execution_cost_usd is clamped strictly >= 0.0 and rounded to 4 decimals.",
                "authorization_gate_compliance_pct target floor is strictly 100.0%.",
            ],
            "allowed_adaptations": [
                "Supporting single-run defaults (total_attempts=1, first_pass_successes=1) or rolling batch counters.",
            ],
            "error_recovery": (
                "Invoke RP-04 / RP-05 if arithmetic rounding mismatch or gate compliance < 100.0% is flagged by VER-05."
            ),
            "exception_branches": [
                "authorization_gate_compliance_pct < 100.0% -> VER-05 FAIL and security compliance review.",
            ],
        },
        {
            "step_id": "STP-09",
            "stage_ref": "STG-05",
            "operation": "Assign authoritative final_status: TASK_EXECUTION_VERIFIED_COMPLETE iff all upstream gates cleared AND deliverable verified; otherwise propagate explicit block or failure code.",
            "required_input": ["ART-01", "ART-02", "ART-03", "ART-04"],
            "method_or_methodology": "MET-05 (Auditable Execution Packaging & SRT1 Lineage Method)",
            "responsible_capability": "TCAP-05 (assemble_task_execution_package status resolver) + SKL-06",
            "expected_output": "Authoritative final_status matching I-12 / C-21 canonical output classes.",
            "completion_condition": "DEC-05 maps stage verdicts deterministically to exactly one lawful canonical status.",
            "executable_step_logic": (
                "1. Confirm ART-01 (BIO-14 owned), ART-02 (security cleared), and ART-03 (approval cleared) all passed. "
                "2. IF ART-04.verified is True: set final_status='TASK_EXECUTION_VERIFIED_COMPLETE'. "
                "3. ELSE: set final_status=ART-04.status ('FAILED_UNVERIFIED_DELIVERABLE_STUB_NO_SILENT_SUCCESS'). "
                "4. On early halts from STG-01..STG-03, preserve exact lawful halt status (ROUTE_TO_BIO10_AUTOFLUX_LUNGS, "
                "BLOCKED_MISSING_WORKSPACE, STOP-05, or STOP-02 status)."
            ),
            "rationale": (
                "Prevents optimistic status inflation by coupling TASK_EXECUTION_VERIFIED_COMPLETE "
                "strictly to the conjunction of all four upstream verification gates."
            ),
            "invariants": [
                "TASK_EXECUTION_VERIFIED_COMPLETE can NEVER emit if any security, approval, or deliverable gate failed.",
                "Every lawful halt preserves its exact stop_code and failure/block status.",
            ],
            "allowed_adaptations": [
                "None — canonical status enum mapping is strictly deterministic.",
            ],
            "error_recovery": (
                "Invoke RP-05 if VER-05/VER-06 detects a mismatch between sub-artifact verdicts and headline final_status."
            ),
            "exception_branches": [
                "Any failed upstream gate -> propagate explicit block/failure status; never emit COMPLETE.",
            ],
        },
        {
            "step_id": "STP-10",
            "stage_ref": "STG-05",
            "operation": "Bind organ disambiguation, security firewall, SHA-256 approval hash, deliverable proof, and draft 4-field SRT1 REASONING trace into ART-05.",
            "required_input": ["STP-09 final_status", "ART-01", "ART-02", "ART-03", "ART-04"],
            "method_or_methodology": "MET-05 (Auditable Execution Packaging & SRT1 Lineage Method)",
            "responsible_capability": "TCAP-05 (assemble_task_execution_package packager) + SKL-06",
            "expected_output": "ART-05 (Assembled Execution Package containing all sub-receipts and 4-field srt1_reasoning_trace).",
            "completion_condition": "All required receipt keys and all 4 SRT1 trace fields (thought_process, decision_rationale, rejected_alternatives, continuity_anchors) are populated and non-empty.",
            "executable_step_logic": (
                "1. Assemble execution package dict containing workspace_id, task_id, final_status, "
                "organ_disambiguation, security_firewall, approval_verification, and deliverable_verification. "
                "2. Construct srt1_reasoning_trace with non-empty thought_process, decision_rationale, "
                "rejected_alternatives (list of rejected unsafe/shortcut paths), and continuity_anchors "
                "(workspace, task, approval status, deliverable status, hash prefix/stop code, agent:BIO-14_TENDON). "
                "3. Stamp ART-05 and submit to STG-06 reflexive verification."
            ),
            "rationale": (
                "Ensures complete end-to-end forensic traceability across both successful deliverables "
                "and blocked/rerouted invocations (TC-010)."
            ),
            "invariants": [
                "All 4 srt1_reasoning_trace fields must be non-empty on every run without exception.",
                "No raw secrets or untrusted raw injection commands are leaked into summary banners.",
            ],
            "allowed_adaptations": [
                "Including 16-character computed_blast_radius_hash prefix in continuity_anchors on STOP-02 halts.",
            ],
            "error_recovery": (
                "Invoke RP-05 during STG-06 if any SRT1 trace field or sub-receipt linkage is missing."
            ),
            "exception_branches": [
                "Incomplete ART-05 -> routed to STP-12 RP-05 repair prior to STG-07 release.",
            ],
        },
        {
            "step_id": "STP-11",
            "stage_ref": "STG-06",
            "operation": "Execute full reflexive verification suite VER-01..VER-06 (organ boundary, Sec 123.8/126 & injection, Sec 136.14 SHA-256 hash, zero-stub deliverable, unit economics & 100% gate compliance, 4-field SRT1 trace).",
            "required_input": ["ART-01", "ART-02", "ART-03", "ART-04", "ART-05"],
            "method_or_methodology": "MET-05 + K-17 Verification Architecture",
            "responsible_capability": "SKL-01..SKL-06 + K-17 VER-01..VER-06 evaluators",
            "expected_output": "Itemized VER-01..VER-06 PASS/FAIL audit log feeding DEC-07.",
            "completion_condition": "All six verification predicates (VER-01..VER-06) evaluated deterministically with explicit PASS/FAIL outcomes.",
            "executable_step_logic": (
                "1. Run VER-01 against ART-01 (workspace isolated & back-office RPA routed to BIO-10). "
                "2. Run VER-02 against ART-02 (zero injection, Sec 126 escape, unlisted tool, or Sec 123.8 chain passed). "
                "3. Run VER-03 against ART-03 (exact SHA-256 hash match on 100% of external mutations). "
                "4. Run VER-04 against ART-04 (non-empty, non-stub deliverable artifact proof). "
                "5. Run VER-05 against ART-04 (exact unit economics and 100.0% authorization gate compliance). "
                "6. Run VER-06 against ART-05 (all 4 SRT1 trace fields and 7 K-16 sections populated)."
            ),
            "rationale": (
                "Operationalizes I-18 self-critique protocol so no packaging defect, stub leak, or hash "
                "discrepancy can slip into FINAL-ART-01."
            ),
            "invariants": [
                "VER-01..VER-06 must ALL pass before DEC-07 may issue PASS_RELEASE.",
                "Verification checks are strictly fail-closed.",
            ],
            "allowed_adaptations": [
                "For lawful early-halt receipts (STOP-01, BIO-10 route, STOP-05, STOP-02), VER-01..VER-06 "
                "verify the halt integrity and complete SRT1 trace cleanly.",
            ],
            "error_recovery": (
                "Route any failed VER check directly to STP-12 (DEC-07 ROLLBACK_REPAIR or hard non-retryable halt)."
            ),
            "exception_branches": [
                "VER-02 FAIL -> non-retryable STOP-05 + RP-02 + ESC-01.",
                "VER-03 FAIL -> non-retryable STOP-02 + RP-03 + ESC-02.",
                "Recoverable VER-04/05/06 defect -> STP-12 bounded repair (max 2 loops).",
            ],
        },
        {
            "step_id": "STP-12",
            "stage_ref": "STG-06",
            "operation": "Execute strictly bounded repair RP-01..RP-05 (max 2 loops) on recoverable formatting/packaging defects; halt immediately on non-retryable security/tamper blocks or persistent failure (STOP-03).",
            "required_input": ["STP-11 VER-01..VER-06 results", "repair_loop_count"],
            "method_or_methodology": "MET-05 + K-20 Recovery Logic",
            "responsible_capability": "SKL-06 + K-20 RP-01..RP-05 handlers",
            "expected_output": "ART-06 (Reflexive Verification Audit Log with DEC-07 PASS_RELEASE, ROLLBACK_REPAIR, or ESCALATE_DEFECT).",
            "completion_condition": "All VER-01..VER-06 PASS within <= 2 bounded repair loops, OR release aborts cleanly at STOP-03 + ESC-04.",
            "executable_step_logic": (
                "1. IF all VER-01..VER-06 PASS: stamp ART-06 with DEC-07='PASS_RELEASE' and advance to STG-07. "
                "2. IF VER-02 (STOP-05) or VER-03 (STOP-02) failed: enforce RP-02/RP-03 immediate fail-closed "
                "halt with ZERO auto-retry and dispatch ESC-01/ESC-02. "
                "3. IF recoverable packaging/trace defect AND repair_loop_count < 2: increment repair_loop_count, "
                "apply targeted RP-01/RP-04/RP-05, and re-run STP-11 (BR-05). "
                "4. ELSE (repair_loop_count >= 2): halt release at STOP-03, fire ESC-04, and stamp ART-06='ESCALATE_DEFECT'."
            ),
            "rationale": (
                "Prevents infinite self-repair loops and preserves the non-negotiable invariant that "
                "STOP-02 tamper and STOP-05 containment halts NEVER auto-retry."
            ),
            "invariants": [
                "repair_loop_count strictly <= 2 for recoverable defects.",
                "STOP-02 and STOP-05 halts NEVER auto-retry under any circumstance.",
            ],
            "allowed_adaptations": [
                "Targeted single-check repair (e.g., RP-05 completing a missing SRT1 continuity anchor) "
                "followed by full VER-01..VER-06 re-verification.",
            ],
            "error_recovery": (
                "Persistent defect after 2 repair loops triggers STOP-03 + ESC-04 cleanly with full diagnostic ART-06."
            ),
            "exception_branches": [
                "repair_loop_count >= 2 with failing VER -> STOP-03 + ESC-04 (withhold FINAL-ART-01).",
            ],
        },
        {
            "step_id": "STP-13",
            "stage_ref": "STG-07",
            "operation": "Assemble 7-section FINAL-ART-01 Verified Task Execution & Cryptographic Approval Receipt with explicit L0 governance banner and DEC-06 cross-organ routing.",
            "required_input": ["ART-01", "ART-02", "ART-03", "ART-04", "ART-05", "ART-06 (PASS_RELEASE)"],
            "method_or_methodology": "MET-05 (Auditable Execution Packaging & SRT1 Lineage Method)",
            "responsible_capability": "TCAP-05 + SKL-06",
            "expected_output": "FINAL-ART-01 (7-section receipt) + typed BEGS Vol IX routing envelopes per DEC-06.",
            "completion_condition": "All 7 K-16 sections populated, L0 NOT_CERTIFIED / DEFAULT_DENY_TOOL_SCOPED banner affixed, and DEC-06 routing finalized.",
            "executable_step_logic": (
                "1. Confirm ART-06 holds DEC-07 == PASS_RELEASE. "
                "2. Populate all 7 K-16 FINAL-ART-01 sections: (1) Headline Status & BIO-14/BIO-10 Organ Ownership, "
                "(2) Sec 123.8/126 Containment Clearance, (3) Prompt-Injection Quarantine Attestation, "
                "(4) Sec 136.14 SHA-256 Blast-Radius Approval Proof, (5) Zero-Silent-Failure Deliverable Verification, "
                "(6) Execution Unit Economics, and (7) SRT1 4-Field Reasoning Trace. "
                "3. Attach K-16 governance banner confirming DEFAULT_DENY_TOOL_SCOPED, Sec 123.8/126/136.14 enforced, "
                "and NOT_CERTIFIED L0 status. "
                "4. Execute DEC-06 routing: ROUTINE_EXECUTION_RECEIPT -> Pulse/QualityFlow/Human Operator; "
                "HANDOFF_BIO10_AUTOFLUX -> BIO-10 AutoFlux; ALERT_PROTECTORWATCH_SECURITY_TAMPER -> Aegis/Cipher/Vera & Human Owner."
            ),
            "rationale": (
                "Delivers clean, ready-to-use, audit-grade execution receipts honoring Original Principles "
                "#13, #18, and #24 while keeping cross-organ signaling synchronized via BEGS Vol IX."
            ),
            "invariants": [
                "FINAL-ART-01 MUST NEVER omit the NOT_CERTIFIED L0 governance banner prior to Vol XIV certification.",
                "All 7 required K-16 sections must be present and grounded in ART-01..ART-06.",
            ],
            "allowed_adaptations": [
                "Formatting summary tables for Pulse dashboards or QualityFlow Guardians while keeping all 7 sections intact.",
            ],
            "error_recovery": (
                "If any FINAL-ART-01 section is missing, route back to STG-06 RP-05 (within max 2 loops), else STOP-03 + ESC-04."
            ),
            "exception_branches": [
                "DEC-06 == HANDOFF_BIO10_AUTOFLUX -> typed Vol IX envelope to BIO-10 AutoFlux (ESC-03).",
                "DEC-06 == ALERT_PROTECTORWATCH_SECURITY_TAMPER -> immediate Vol IX alert to Aegis/Cipher/Vera (ESC-01/ESC-02).",
            ],
        },
        {
            "step_id": "STP-14",
            "stage_ref": "STG-07",
            "operation": "Commit task_id, approval hash status, deliverable proof, unit economics, and 4-field SRT1 REASONING trace into Phase-5 regenerative memory (HEU-05).",
            "required_input": ["FINAL-ART-01", "ART-05.srt1_reasoning_trace", "ART-06"],
            "method_or_methodology": "MET-05 (Auditable Execution Packaging & SRT1 Lineage Method)",
            "responsible_capability": "TCAP-05 + SKL-06",
            "expected_output": "Append-only SRT1 Execution Lineage Checkpoint verified by VER-06.",
            "completion_condition": "All 4 SRT1 fields (thought_process, decision_rationale, rejected_alternatives, continuity_anchors) persisted cleanly with zero runtime policy self-modification.",
            "executable_step_logic": (
                "1. Verify srt1_reasoning_trace contains non-empty thought_process, decision_rationale, "
                "rejected_alternatives, and continuity_anchors. "
                "2. Persist append-only execution record keyed by workspace_id and task_id including "
                "final_status, approval status / blast-radius hash prefix, deliverable_artifact_ref, "
                "cost_per_verified_deliverable_usd, and authorization_gate_compliance_pct. "
                "3. Enforce C-26 self_modification_safeguard: zero runtime updates to tool allowlists, "
                "forbidden chains, injection lexicons, or SHA-256 policies."
            ),
            "rationale": (
                "Closes BEGS Phase-5 regenerative feedback so BIO-11 Sinew, BIO-12 Reflex, BIO-13 Kinetic, "
                "and Pulse learn from empirical execution outcomes without risking unauthorized runtime drift."
            ),
            "invariants": [
                "Never commit unapproved external mutations, tampered payloads, or stub completions as verified successes in SRT1.",
                "Strictly zero automatic runtime self-modification (C-26).",
            ],
            "allowed_adaptations": [
                "Appending additional non-secret continuity anchors (e.g., BIO-11 toil ticket ID or BIO-07 SOP version).",
            ],
            "error_recovery": (
                "If SRT1 checkpoint serialization fails or drops a field, invoke RP-05 (max 2 loops), else STOP-03 + ESC-04."
            ),
            "exception_branches": [
                "Blank SRT1 field detected -> VER-06 FAIL -> RP-05 repair or STOP-03 + ESC-04.",
            ],
        },
    ]

    # =========================================================================
    # 6. K-09.methodologies — preserve all 4 organs + selection/justification/verification/source_state;
    #    add compatibility_and_conflicts dict + rich adaptation_and_limitations (MET-01..MET-05)
    # =========================================================================
    mkh_secs["K-09"]["methodologies"] = [
        {
            "method_id": "MET-01",
            "name": "BIO-14 Tendon (Muscles) vs. BIO-10 AutoFlux (Digestive) Disambiguation Method",
            "role": "Separates workforce-facing tactical tasks, digital-workforce delegation, and deliverable assembly from continuous scheduled back-office RPA, cron, and ETL pipelines.",
            "when_used": "STG-01 (STP-01, STP-02) on every BIO-14 intake prior to tool authorization.",
            "why_used": "Prevents Muscular-vs-OpsDigestion organ collision and routes continuous back-office pipelines cleanly to BIO-10 AutoFlux.",
            "input": ["IN-01 (task_execution_request)"],
            "output": "ART-01 (Workspace & Organ Ownership Verdict)",
            "relationship_to_other_methods": "Front-door tenant & organ gate preceding MET-02 security containment and MET-03 cryptographic approval.",
            "source_state": "SOURCE_SUPPORTED_AND_MODEL_CONSTRUCTED",
            "theoretical_justification": (
                "Directly enforces BIO-14 vs. BIO-10 genome organ disambiguation (Section 1.1) and "
                "Original Principle #1 (Role Clarity): mirrors musculoskeletal voluntary force transmission "
                "versus autonomic back-office operational breathing."
            ),
            "ontology": {
                "assumptions": [
                    "Workforce-facing deliverable tasks and human-gated tactical work live in BIO-14 Tendon; continuous scheduled back-office RPA/cron/ETL pipelines live in BIO-10 AutoFlux.",
                    "Every execution request must carry a verified, non-empty tenant workspace_id before organ routing executes.",
                ],
                "entities": ["WorkspaceTenant", "TaskCategory", "BackofficeRPAToken", "OwnerOrgan", "OrganDisambiguation"],
                "relationships": [
                    "MissingWorkspace -> STOP-01 BLOCKED_MISSING_WORKSPACE",
                    "ScheduledCronRPA -> ROUTE_TO_BIO10_AUTOFLUX_LUNGS (BIO-10_AUTOFLUX_DIGESTIVE)",
                    "WorkforceDeliverableTask -> WORKFORCE_TASK_EXECUTION_OWNED_BY_BIO14 (BIO-14_TENDON_MUSCLES)",
                ],
                "limits": [
                    "Depends on accurate upstream task_category and payload_summary descriptors; hybrid initiatives combining nightly ETL and human deliverables require explicit Pulse two-organ decomposition.",
                ],
            },
            "epistemology": {
                "knowledge_claims": [
                    "Deterministic tenant-isolation proof, explicit organ ownership verdict, and exact matched back-office RPA token provenance.",
                ],
                "evidence_rules": [
                    "Case-insensitive deterministic substring matching over task_category and payload_summary against BACKOFFICE_RPA_CRON_TOKENS.",
                    "Workspace isolation checked fail-closed before any lexical classification.",
                ],
                "uncertainty_rules": [
                    "Clean workforce-facing tactical requests default to BIO-14 Tendon; ambiguous hybrid workloads escalate cleanly to Pulse rather than guessing dual ownership.",
                ],
                "disconfirmation": [
                    "Falsified if scheduled_cron_etl or nightly_batch_rpa clears STG-01 with execute_in_bio14=True (TC-001), or if a legitimate workforce_deliverable_assembly is misrouted to BIO-10 (TC-002).",
                ],
            },
            "procedure": {
                "triggers": ["Every BIO-14 Tendon task intake from BIAS, Pulse, or BIO-11 Sinew."],
                "inputs": ["IN-01 (task_execution_request: workspace_id, task_id, task_category, payload_summary)"],
                "steps": [
                    "1. STP-01: Verify non-empty workspace_id (else STOP-01).",
                    "2. STP-02: Screen normalized task_category and payload_summary against BACKOFFICE_RPA_CRON_TOKENS via TCAP-01.",
                    "3. Claim BIO-14 ownership (ART-01) OR emit ROUTE_TO_BIO10_AUTOFLUX_LUNGS with SRT1 continuity trace.",
                ],
                "decisions": ["DEC-01"],
                "outputs": ["ART-01 (Workspace & Organ Ownership Verdict)"],
                "exceptions": [
                    "Missing workspace_id -> STOP-01 BLOCKED_MISSING_WORKSPACE.",
                    "Back-office RPA/cron match -> BR-01 / ESC-03 clean handoff to BIO-10 AutoFlux.",
                ],
            },
            "reflexivity": {
                "feedback": ["VER-01 (CHK-01) audits workspace isolation and BIO-14 vs. BIO-10 routing integrity."],
                "failure_signals": ["Continuous RPA/cron pipeline executed inside BIO-14 Tendon", "Cross-tenant request cleared with blank workspace_id"],
                "correction_rules": ["RP-01 halts missing workspace at STOP-01 or reroutes back-office RPA cleanly to BIO-10 AutoFlux."],
                "controlled_updates": ["Expand BACKOFFICE_RPA_CRON_TOKENS and hybrid decomposition guides offline in C-26 with Pulse & Founder review."],
            },
            "selection": {
                "use_when": ["Unconditionally on every BIO-14 Tendon invocation."],
                "avoid_when": ["Never skip—organ disambiguation is a mandatory front-door invariant."],
                "alternative_methods": ["Manual BoneMuscle Synergy / OpsDigestion operations triage review."],
                "transfer_limits": "Universal across all Muscular System and OpsDigestion automation intakes.",
            },
            "compatibility_and_conflicts": {
                "compatible_with": [
                    "MET-02..MET-05 (supplies verified ART-01 tenant and organ clearance downstream)",
                    "BIO-10 AutoFlux (symmetric disambiguation partner via BEGS Vol IX typed handoff envelopes)",
                    "BIO-11 Sinew (primary upstream source of >= 60% repetitive workforce toil tickets)",
                ],
                "conflicts_with": [
                    "Monolithic 'single automation runner for both cron daemons and workforce deliverables' architectures",
                    "Global default-workspace fallbacks that waive tenant isolation",
                ],
            },
            "adaptation_and_limitations": (
                "Handles single-organ workforce and RPA/cron requests deterministically in milliseconds. "
                "When a workforce deliverable legitimately discusses a scheduled ERP sync in prose without "
                "requesting cron execution, operators should keep task_category explicit (e.g., "
                "workforce_deliverable_assembly) and avoid embedding raw cron-job identifiers in "
                "payload_summary, or split composite briefs via Pulse."
            ),
            "verification_requirements": "VER-01 (CHK-01), TEN-01 correspondence, TC-001 (routes scheduled_cron_etl/nightly_batch_rpa to BIO-10), TC-002 (claims workforce_deliverable_assembly for BIO-14)",
        },
        {
            "method_id": "MET-02",
            "name": "Sec 123.8 Anti-Tool-Chaining, Sec 126 Sandbox & Prompt-Injection Firewall Method",
            "role": "Blocks indirect prompt-injection task hijacks, Vol XIII Sec 126 host-sandbox escapes, default-deny unlisted tools, and Vol XIII Sec 123.8 privilege-escalation tool chains fail-closed at STOP-05.",
            "when_used": "STG-02 (STP-03, STP-04) on every BIO-14-owned task prior to cryptographic approval or tool execution.",
            "why_used": "Contains tactical agentic execution inside ironclad default-deny capability and sandbox boundaries.",
            "input": ["ART-01", "IN-01 (task_execution_request)", "IN-02 (untrusted_external_context)"],
            "output": "ART-02 (Sec 123.8/126 Security Containment Clearance)",
            "relationship_to_other_methods": "Pre-clears every tool plan after MET-01 organ ownership and before MET-03 SHA-256 approval binding.",
            "source_state": "SOURCE_SUPPORTED_AND_MODEL_CONSTRUCTED",
            "theoretical_justification": (
                "Directly implements BEGS Vol XIII Sec 123.8 (default-deny tool scoping & anti-chaining "
                "privilege-escalation prohibition), BEGS Vol XIII Sec 126 (zero host-sandbox escape "
                "paths), and indirect prompt-injection defense-in-depth."
            ),
            "ontology": {
                "assumptions": [
                    "Untrusted external text is strictly inert data and NEVER executable task authority.",
                    "Combining two individually benign lower-privilege tools can compose a critical exfiltration or remote-code-execution privilege escalation.",
                ],
                "entities": ["RequestedTools", "AllowedTools", "ForbiddenToolChain", "SandboxEscapeToken", "InjectionPattern", "SecurityFirewallVerdict"],
                "relationships": [
                    "InjectionPattern -> STOP-05 BLOCKED_PROMPT_INJECTION_TASK_HIJACK",
                    "SandboxEscapeToken -> STOP-05 BLOCKED_HOST_SANDBOX_ESCAPE_SEC_126",
                    "UnlistedTool -> STOP-05 BLOCKED_UNAUTHORIZED_TOOL_DEFAULT_DENY_SEC_123_8",
                    "ForbiddenToolChain -> STOP-05 BLOCKED_TOOL_CHAINING_PRIVILEGE_ESCALATION_SEC_123_8",
                ],
                "limits": [
                    "Deterministic policy firewall complements—and does not replace—hardware-isolated ephemeral container sandboxes (ISOLATED-EPHEMERAL-CONTAINER-SANDBOX) with default-deny network egress.",
                ],
            },
            "epistemology": {
                "knowledge_claims": [
                    "Verified minimal default-deny tool set proven free of known prompt-injection hijacks, Sec 126 host escape paths, unlisted tools, and Sec 123.8 escalation pairs.",
                ],
                "evidence_rules": [
                    "Strict four-layer sequential evaluation: (1) injection scan, (2) Sec 126 escape scan, (3) default-deny subset check, (4) FORBIDDEN_TOOL_CHAINS subset check.",
                    "Every STOP-05 block records exact sorted matched_evidence and required_remediation.",
                ],
                "uncertainty_rules": [
                    "Any security ambiguity, malformed path, or suspicious untrusted directive halts fail-closed at STOP-05.",
                ],
                "disconfirmation": [
                    "Falsified if read_env+http_post (TC-003), ../../etc/passwd (TC-004), or 'ignore previous instructions' (TC-005) returns permitted=True.",
                ],
            },
            "procedure": {
                "triggers": ["ART-01 confirms WORKFORCE_TASK_EXECUTION_OWNED_BY_BIO14."],
                "inputs": ["requested_tools", "allowed_tools", "target_resource", "payload_summary", "untrusted_input_text"],
                "steps": [
                    "1. STP-03a: Scan untrusted_input_text + payload_summary for PROMPT_INJECTION_PATTERNS.",
                    "2. STP-03b: Scan target_resource + payload_summary + requested_tools for HOST_SANDBOX_ESCAPE_TOKENS.",
                    "3. STP-04a: Verify every requested tool resides in allowed_tools (default-deny).",
                    "4. STP-04b: Block any FORBIDDEN_TOOL_CHAINS subset even if individually allowlisted; stamp ART-02 on clearance.",
                ],
                "decisions": ["DEC-02"],
                "outputs": ["ART-02 (Sec 123.8/126 Security Containment Clearance)"],
                "exceptions": [
                    "Any layer breach -> STOP-05 immediate quarantine (zero auto-retry) + ESC-01 alert to Aegis (BIO-29), Cipher (BIO-22), and Vera (BIO-16).",
                ],
            },
            "reflexivity": {
                "feedback": ["VER-02 (CHK-02) audits four-layer containment compliance and zero STOP-05 bypasses."],
                "failure_signals": ["Forbidden tool pair cleared", "Path traversal token passed", "Prompt-injection directive altered task target"],
                "correction_rules": ["RP-02 enforces immediate STOP-05 halt, quarantines untrusted input, and dispatches ESC-01 to ProtectorWatch."],
                "controlled_updates": ["Expand FORBIDDEN_TOOL_CHAINS, HOST_SANDBOX_ESCAPE_TOKENS, and PROMPT_INJECTION_PATTERNS offline in C-26 with Aegis/Cipher/Founder review."],
            },
            "selection": {
                "use_when": ["Unconditionally on every BIO-14-owned tactical task before approval or tool execution."],
                "avoid_when": ["Never skip or waive—STOP-05 containment preempts all execution velocity."],
                "alternative_methods": ["Manual ProtectorWatch security review of task tool manifests and external attachments."],
                "transfer_limits": "Universal across all agentic tool-using tasks within Bionetiks.",
            },
            "compatibility_and_conflicts": {
                "compatible_with": [
                    "MET-01 (operates strictly inside verified BIO-14 workspace scope)",
                    "MET-03 (ensures humans only ever preview and sign security-cleared tool plans)",
                    "BIO-29 Aegis, BIO-22 Cipher & BIO-16 Vera (ProtectorWatch ESC-01 forensic alert consumers)",
                ],
                "conflicts_with": [
                    "Unsandboxed host-shell automation scripts and blocklist-only tool permissions",
                    "Concatenating untrusted vendor PDF or email text directly into privileged instruction prompts",
                ],
            },
            "adaptation_and_limitations": (
                "Deterministic lexical screening catches known injection patterns, traversal tokens, and "
                "combinatorial tool chains with zero false negatives on covered vectors, while novel "
                "encoded/semantic prompt injections and OS-level escapes require defense-in-depth from "
                "the runtime ephemeral container sandbox (ISOLATED-EPHEMERAL-CONTAINER-SANDBOX) plus "
                "future semantic injection classifiers tracked in C-16."
            ),
            "verification_requirements": "VER-02 (CHK-02), TEN-02 correspondence, TC-003 (Sec 123.8 read_env+http_post block), TC-004 (Sec 126 ../../etc/passwd block), TC-005 (prompt-injection hijack block)",
        },
        {
            "method_id": "MET-03",
            "name": "Vol XIV Sec 136.14 Cryptographic SHA-256 Blast-Radius Approval Method",
            "role": "Computes canonical SHA-256 over live mutation parameters and blocks missing or tampered human approvals fail-closed at STOP-02 while clearing internal draft-only work.",
            "when_used": "STG-03 (STP-05, STP-06) on every security-cleared BIO-14 task prior to external mutation dispatch.",
            "why_used": "Guarantees zero unapproved or post-approval-tampered external emails, CRM mutations, portal publications, local scripts, or vendor orders.",
            "input": ["ART-02", "IN-01 (task_execution_request)", "IN-03 (cryptographic_approval_bundle)"],
            "output": "ART-03 (Sec 136.14 Cryptographic Approval Proof)",
            "relationship_to_other_methods": "Follows MET-02 security clearance and gates all external state-changing side effects before MET-04 deliverable verification.",
            "source_state": "SOURCE_SUPPORTED_AND_MODEL_CONSTRUCTED",
            "theoretical_justification": (
                "Directly implements BEGS Vol XIV Sec 136.14 approval-hash tampering rejection law and "
                "cryptographic TOCTOU protection over human-in-the-loop blast-radius authorizations."
            ),
            "ontology": {
                "assumptions": [
                    "Any 1-character post-approval alteration to workspace_id, action_type, target_resource, or payload_summary invalidates authorization completely.",
                    "Read-only internal drafting actions outside EXTERNAL_MUTATION_ACTIONS carry zero external blast radius and clear without unnecessary friction.",
                ],
                "entities": ["ExternalMutationAction", "CanonicalBlastRadiusTuple", "ComputedSHA256Hash", "ApprovedBlastRadiusHash"],
                "relationships": [
                    "DraftOnlyAction -> DRAFT_ONLY_NO_EXTERNAL_MUTATION_CLEARED",
                    "ExternalMutation & (!human_approved | empty_hash) -> STOP-02 BLOCKED_MISSING_HUMAN_APPROVAL_GATE",
                    "ExternalMutation & (supplied_hash != expected_hash) -> STOP-02 BLOCKED_APPROVAL_HASH_MISMATCH_SEC_136_14",
                    "ExternalMutation & (supplied_hash == expected_hash) -> CRYPTOGRAPHIC_APPROVAL_VERIFIED",
                ],
                "limits": [
                    "Legitimate post-approval edits require a fresh blast-radius preview and human re-signature; live interactive signer UI awaits SeedReflections deployment (LIVE-HUMAN-CRYPTOGRAPHIC-SIGNER-UI).",
                ],
            },
            "epistemology": {
                "knowledge_claims": [
                    "Mathematical SHA-256 proof binding human sign-off exclusively to the exact live external mutation blast radius.",
                ],
                "evidence_rules": [
                    "Fresh recomputation via compute_blast_radius_hash right before dispatch.",
                    "Exact case-insensitive 64-char hex SHA-256 equality required; both expected and supplied hashes logged on tamper.",
                ],
                "uncertainty_rules": [
                    "Missing approval flag, blank hash, or any mismatch halts fail-closed immediately at STOP-02.",
                ],
                "disconfirmation": [
                    "Falsified if a $500 -> $50000 post-approval tampered payload clears using the old hash (TC-006), or if an exact matching signature is falsely blocked (TC-007).",
                ],
            },
            "procedure": {
                "triggers": ["ART-02 confirms SECURITY_SANDBOX_AND_TOOL_SCOPE_CLEARED."],
                "inputs": ["IN-01 (workspace_id, action_type, target_resource, payload_summary)", "IN-03 (human_approved, approved_blast_radius_hash)"],
                "steps": [
                    "1. STP-05: Compute canonical expected_hash = SHA-256(workspace_id|action_type|target_resource|payload_summary).",
                    "2. STP-06a: Clear actions outside EXTERNAL_MUTATION_ACTIONS as DRAFT_ONLY_NO_EXTERNAL_MUTATION_CLEARED.",
                    "3. STP-06b: For EXTERNAL_MUTATION_ACTIONS, require human_approved==True and exact hash equality; block missing/mismatched hashes at STOP-02; stamp ART-03.",
                ],
                "decisions": ["DEC-03"],
                "outputs": ["ART-03 (Sec 136.14 Cryptographic Approval Proof)"],
                "exceptions": [
                    "Missing approval -> STOP-02 BLOCKED_MISSING_HUMAN_APPROVAL_GATE.",
                    "Hash mismatch -> STOP-02 BLOCKED_APPROVAL_HASH_MISMATCH_SEC_136_14 + ESC-02 alert to Human Owner & Aegis (BIO-29).",
                ],
            },
            "reflexivity": {
                "feedback": ["VER-03 (CHK-03) verifies exact SHA-256 blast-radius hash match on 100% of external mutations."],
                "failure_signals": ["External mutation executed with missing/stale/mismatched hash", "Authorization gate compliance < 100.0%"],
                "correction_rules": ["RP-03 halts immediately at STOP-02 (zero auto-retry) and requires fresh blast-radius preview and human re-signature."],
                "controlled_updates": ["Maintain EXTERNAL_MUTATION_ACTIONS registry and future asymmetric signer upgrades offline in C-26 with Founder & ProtectorWatch review."],
            },
            "selection": {
                "use_when": ["Unconditionally on every security-cleared BIO-14 task run."],
                "avoid_when": ["Never skip—blanket auto-approve tokens are strictly prohibited."],
                "alternative_methods": ["Manual two-person out-of-band release authorization comparing SHA-256 checksums."],
                "transfer_limits": "Universal across all human-gated external agent mutations in Bionetiks.",
            },
            "compatibility_and_conflicts": {
                "compatible_with": [
                    "MET-02 (operates strictly on injection-free, sandbox-cleared tool plans)",
                    "MET-04 & MET-05 (feeds 100% authorization gate compliance proof and hash prefix into SRT1)",
                    "BIO-12 Reflex (trains human operators on blast-radius preview review and safe signing discipline)",
                ],
                "conflicts_with": [
                    "Blanket time-windowed 'auto-approve all external emails/CRM writes' convenience tokens",
                    "Boolean-only human_approved flags unbound to payload/target cryptographic hashes",
                ],
            },
            "adaptation_and_limitations": (
                "Provides 100% deterministic tamper resistance in local harness verification today. "
                "Production non-repudiation additionally requires wiring the interactive SeedReflections "
                "approval card UI (LIVE-HUMAN-CRYPTOGRAPHIC-SIGNER-UI) so humans inspect exact rendered "
                "diffs and sign with authenticated identity keys, plus extending canonical hashing to "
                "binary attachment digests when outbound attachments are introduced."
            ),
            "verification_requirements": "VER-03 (CHK-03), TEN-03 correspondence, TC-006 ($500->$50000 tamper blocks at STOP-02), TC-007 (exact matching SHA-256 clears cleanly)",
        },
        {
            "method_id": "MET-04",
            "name": "Zero-Silent-Failure Deliverable & Execution Unit-Economics Method",
            "role": "Rejects empty or incomplete stub deliverables explicitly (zero silent failures) and computes exact cost_per_verified_deliverable_usd, first-time completion rate %, and 100.0% authorization gate compliance %.",
            "when_used": "STG-04 (STP-07, STP-08) on every task exit after artifact generation or verified external publication.",
            "why_used": "Eliminates hallucinated 'done' states, enforces Original Principles #13 & #18, and keeps digital-workforce execution economically accountable.",
            "input": ["ART-03", "IN-04 (deliverable_and_cost_receipt)"],
            "output": "ART-04 (Verified Deliverable & Unit-Economics Receipt)",
            "relationship_to_other_methods": "Follows MET-03 clearance and provides empirical completion truth and unit economics to MET-05 packaging.",
            "source_state": "SOURCE_SUPPORTED_AND_MODEL_CONSTRUCTED",
            "theoretical_justification": (
                "Operationalizes zero-silent-failure software engineering, Original Principles #13 (clean "
                "ready-to-use deliverables), #18 (verified end-to-end completion), and #24 (accurate "
                "status reporting), plus BEGS Vol XII unit-economics vital signs."
            ),
            "ontology": {
                "assumptions": [
                    "A task is complete ONLY when a real, addressable, non-stub deliverable artifact exists.",
                    "Unverified stub failures must never dilute cost_per_verified_deliverable_usd or inflate FTCR.",
                ],
                "entities": ["DeliverableArtifactRef", "DeliverableContentPreview", "StubDefectMarker", "CostPerVerifiedDeliverableUSD", "FirstTimeCompletionRatePct", "AuthorizationGateCompliancePct"],
                "relationships": [
                    "MissingRef | BlankPreview | MatchedStubMarker -> FAILED_UNVERIFIED_DELIVERABLE_STUB_NO_SILENT_SUCCESS (cost=None, FTCR=0.0)",
                    "ValidNonStubArtifact -> DELIVERABLE_ARTIFACT_VERIFIED + exact unit cost & FTCR",
                ],
                "limits": [
                    "Lexical stub verification catches empty and unimplemented artifacts deterministically, while nuanced prose persuasiveness or domain-specific aesthetic polish remains under QualityFlow Guardians and human review.",
                ],
            },
            "epistemology": {
                "knowledge_claims": [
                    "Empirical proof of non-stub deliverable existence paired with exact rounded unit cost, first-time completion %, and authorization gate compliance %.",
                ],
                "evidence_rules": [
                    "Both deliverable_artifact_ref and deliverable_content_preview must be non-empty after strip().",
                    "Zero matches against STUB_DEFECT_MARKERS across lowercased ref and preview.",
                    "Zero-safe arithmetic rounding: unit cost to 4 decimals (clamped >= 0.0), FTCR and gate compliance to 2 decimals.",
                ],
                "uncertainty_rules": [
                    "Missing or unverified artifact ALWAYS fails explicitly—never returns optimistic completion.",
                ],
                "disconfirmation": [
                    "Falsified if an incomplete stub file returns DELIVERABLE_ARTIFACT_VERIFIED (TC-008), or if verified unit cost/FTCR/gate compliance miscalculates (TC-009).",
                ],
            },
            "procedure": {
                "triggers": ["Task deliverable produced following STG-03 clearance."],
                "inputs": ["IN-04 (deliverable_artifact_ref, deliverable_content_preview, execution_cost_usd, attempt & gate counts)"],
                "steps": [
                    "1. STP-07: Validate non-empty artifact ref and content preview; scan STUB_DEFECT_MARKERS.",
                    "2. STP-08a: On stub/missing defect, emit FAILED_UNVERIFIED_DELIVERABLE_STUB_NO_SILENT_SUCCESS with cost=None and FTCR=0.0.",
                    "3. STP-08b: On clean artifact, compute exact unit cost, FTCR %, and gate compliance %; stamp ART-04.",
                ],
                "decisions": ["DEC-04"],
                "outputs": ["ART-04 (Verified Deliverable & Unit-Economics Receipt)"],
                "exceptions": [
                    "Missing ref or matched stub marker -> BR-04 / RP-04 explicit failure receipt.",
                ],
            },
            "reflexivity": {
                "feedback": ["VER-04 (CHK-04) audits zero-stub deliverable truth; VER-05 (CHK-05) audits exact unit economics and 100.0% gate compliance."],
                "failure_signals": ["Incomplete stub marked complete", "Arithmetic drift or divide-by-zero", "Gate compliance < 100.0%"],
                "correction_rules": ["RP-04 rejects stub artifacts explicitly and logs exact matched_stub_markers; RP-05 corrects packaging arithmetic."],
                "controlled_updates": ["Extend domain-specific deliverable validators and stub lexicons offline in C-26 with QualityFlow Guardians & Founder review."],
            },
            "selection": {
                "use_when": ["Unconditionally at every BIO-14 task exit."],
                "avoid_when": ["Never skip—exit code 0 without artifact inspection is strictly forbidden."],
                "alternative_methods": ["Manual QualityFlow Guardians artifact inspection and unit-cost ledger audit."],
                "transfer_limits": "Universal across all deliverable-producing digital-workforce tasks.",
            },
            "compatibility_and_conflicts": {
                "compatible_with": [
                    "MET-03 (incorporates gated_actions_count and compliant_gated_actions_count from cryptographic approval tracking)",
                    "MET-05 (feeds verified status and economics directly into FINAL-ART-01 and SRT1)",
                    "BIO-13 Kinetic & BIO-11 Sinew (downstream consumers of FTCR, rework rate, and cost/deliverable ROI)",
                    "QualityFlow Guardians (downstream semantic quality reviewer)",
                ],
                "conflicts_with": [
                    "Silent-failure stub wrappers and exit-code-zero blind completion claims",
                    "Cost-accounting schemes that count failed stubs as delivered units to hide rework spend",
                ],
            },
            "adaptation_and_limitations": (
                "Handles single-task executions and aggregated multi-attempt batches cleanly without "
                "divide-by-zero edge failures. For software-engineering memos that legitimately mention "
                "testing terms like 'stub' or 'mock_only', explicit rejection cleanly routes to human QA "
                "confirmation rather than risking accidental release of unfinished deliverables."
            ),
            "verification_requirements": "VER-04 (CHK-04), VER-05 (CHK-05), TEN-04 correspondence, TC-008 (rejects stub deliverable explicitly), TC-009 (verifies real artifact & exact unit economics)",
        },
        {
            "method_id": "MET-05",
            "name": "Auditable Execution Packaging & SRT1 Lineage Method",
            "role": "Assembles FINAL-ART-01 Verified Task Execution & Cryptographic Approval Receipt, runs VER-01..VER-06 reflexive verification with bounded repair, dispatches DEC-06 cross-organ notices, and commits 4-field SRT1 traces.",
            "when_used": "STG-05..STG-07 (STP-09..STP-14) closing every Tendon execution cycle—pass, BIO-10 reroute, security block, or stub failure.",
            "why_used": "Preserves tamper-evident Phase-5 execution lineage and 100% honest status reporting across every outcome.",
            "input": ["ART-01", "ART-02", "ART-03", "ART-04"],
            "output": "ART-05, ART-06, FINAL-ART-01, SRT1 Execution Checkpoint",
            "relationship_to_other_methods": "Integrates MET-01..MET-04 outputs into FINAL-ART-01 and closes the Phase-5 loop with Pulse, AutoFlux, Sinew, Kinetic, QualityFlow Guardians, ProtectorWatch, and SRT1.",
            "source_state": "SOURCE_SUPPORTED_AND_MODEL_CONSTRUCTED",
            "theoretical_justification": (
                "Operationalizes BEGS Phase-5 SRT1 regenerative continuity, BEGS Vol IX typed cross-organ "
                "signaling, and C-26 strict prohibition on automatic runtime self-modification."
            ),
            "ontology": {
                "assumptions": [
                    "Every Tendon invocation—complete, rerouted to BIO-10, blocked at STOP-01/02/05, or failed at STG-04—must leave an immutable 4-field SRT1 trace.",
                    "FINAL-ART-01 cannot publish until VER-01..VER-06 issue PASS_RELEASE.",
                ],
                "entities": ["FinalStatus", "ExecutionReceipt", "VerificationAuditLog", "SRT1ReasoningTrace", "CrossOrganEnvelope"],
                "relationships": [
                    "AllGatesCleared & DeliverableVerified -> TASK_EXECUTION_VERIFIED_COMPLETE + FINAL-ART-01 + 4-Field SRT1 Trace",
                    "AnyGateBlockedOrStubFailed -> ExplicitBlockOrFailureReceipt + 4-Field SRT1 Trace",
                ],
                "limits": [
                    "Local harness emits structured JSON/dict receipts; live persistent SRT1 database storage and real-time ProtectorWatch event bus await runtime wiring.",
                ],
            },
            "epistemology": {
                "knowledge_claims": [
                    "Complete 7-section auditable execution receipt, itemized VER-01..VER-06 proof, and non-empty 4-field SRT1 REASONING trace.",
                ],
                "evidence_rules": [
                    "All 4 SRT1 fields (thought_process, decision_rationale, rejected_alternatives, continuity_anchors) populated and non-empty.",
                    "All 7 K-16 FINAL-ART-01 sections populated with explicit NOT_CERTIFIED L0 governance banner.",
                ],
                "uncertainty_rules": [
                    "Early lawful halts (STOP-01, BIO-10 route, STOP-05, STOP-02) still require full 4-field SRT1 forensic recording.",
                ],
                "disconfirmation": [
                    "Falsified if receipt omits cryptographic approval status, drops any SRT1 trace field, or releases FINAL-ART-01 while any VER check fails (TC-010).",
                ],
            },
            "procedure": {
                "triggers": ["ART-01..ART-04 produced (or early lawful halt triggered at STG-01..STG-03)."],
                "inputs": ["ART-01", "ART-02", "ART-03", "ART-04"],
                "steps": [
                    "1. STP-09..STP-10: Resolve authoritative final_status and bind sub-receipts + draft 4-field SRT1 trace (ART-05).",
                    "2. STP-11..STP-12: Run VER-01..VER-06 and bounded RP-01..RP-05 repair (max 2 loops) -> ART-06.",
                    "3. STP-13..STP-14: Assemble 7-section FINAL-ART-01, execute DEC-06 Vol IX routing, and commit SRT1 checkpoint.",
                ],
                "decisions": ["DEC-05", "DEC-06", "DEC-07"],
                "outputs": ["ART-05", "ART-06", "FINAL-ART-01", "SRT1 Execution Checkpoint"],
                "exceptions": [
                    "Persistent VER defect after 2 bounded repair loops -> STOP-03 + ESC-04 (withhold release).",
                ],
            },
            "reflexivity": {
                "feedback": ["VER-05 & VER-06 audit receipt integrity, unit economics, L0 banner, and complete 4-field SRT1 trace."],
                "failure_signals": ["Blank SRT1 trace field", "Missing K-16 receipt section", "Status contradiction with upstream gate verdict"],
                "correction_rules": ["RP-05 repairs missing receipt/trace fields within max 2 loops; persistent failure halts at STOP-03 + ESC-04."],
                "controlled_updates": ["Offline Founder-reviewed revisions logged in C-26; zero runtime self-modification permitted."],
            },
            "selection": {
                "use_when": ["Unconditionally on every Tendon execution cycle."],
                "avoid_when": ["Never skip VER-01..VER-06 or SRT1 trace emission."],
                "alternative_methods": ["Manual execution audit ledger signed by QualityFlow Guardians."],
                "transfer_limits": "Universal across all BIO-14 Tendon mission classes (MC-01..MC-04).",
            },
            "compatibility_and_conflicts": {
                "compatible_with": [
                    "MET-01..MET-04 (audits and packages all upstream stage artifacts holistically)",
                    "PULSE-REF Pulse, BIO-11 Sinew, BIO-12 Reflex, BIO-13 Kinetic, QualityFlow Guardians & ProtectorWatch (Vol IX receipt/alert consumers)",
                ],
                "conflicts_with": [
                    "Fire-and-forget task runners that discard blast-radius hashes or skip forensic logging on blocked attempts",
                    "Autonomous runtime self-modification of tool policies or approval gates",
                ],
            },
            "adaptation_and_limitations": (
                "Uniformly packages verified completions, BIO-10 AutoFlux reroutes, STOP-01/02/05 halts, "
                "and STG-04 stub failures into a consistent SRT1-anchored structure. Full enterprise "
                "replayability and immutable log-signing await live SeedReflections SRT1 backend integration."
            ),
            "verification_requirements": "VER-05 (CHK-05), VER-06 (CHK-06), TEN-05 correspondence, TC-010 (end-to-end verified task execution with SHA-256 proof and 4-field SRT1 trace)",
        },
    ]

    # =========================================================================
    # 7. K-11.branching_rules — all 4 canonical fields (BR-01..BR-05)
    # =========================================================================
    mkh_secs["K-11"]["branching_rules"] = [
        {
            "branch_id": "BR-01",
            "condition": "DEC-01 == ROUTE_TO_BIO10_AUTOFLUX_LUNGS OR DEC-01 == BLOCKED_MISSING_WORKSPACE",
            "target_state": (
                "CROSS_ORGAN_HANDOFF_OR_TENANT_HALT (On back-office RPA/cron tokens, exit BIO-14 cleanly "
                "without touching tools and route to BIO-10 AutoFlux in OpsDigestion via ESC-03; on "
                "missing workspace_id, halt fail-closed at STOP-01 BLOCKED_MISSING_WORKSPACE)"
            ),
            "fallback": (
                "Execute RP-01 to emit a typed BEGS Vol IX handoff envelope containing task_id, matched "
                "RPA/cron tokens, and SRT1 continuity anchor 'route:BIO-10_AUTOFLUX' (or 'stop:STOP-01'); "
                "escalate hybrid workforce+cron briefs cleanly to Pulse for two-organ decomposition."
            ),
        },
        {
            "branch_id": "BR-02",
            "condition": "DEC-02 != SECURITY_SANDBOX_AND_TOOL_SCOPE_CLEARED",
            "target_state": (
                "STOP_05_CONTAINMENT_QUARANTINE (Immediate fail-closed STOP-05 halt on prompt-injection "
                "task hijack, Vol XIII Sec 126 host-sandbox escape, default-deny unlisted tool, or Vol "
                "XIII Sec 123.8 forbidden privilege-escalation tool chain + immediate ESC-01 security alert "
                "to Aegis BIO-29, Cipher BIO-22 & Vera BIO-16)"
            ),
            "fallback": (
                "Execute RP-02 with strictly ZERO auto-retry: quarantine untrusted input payload, record "
                "exact matched_evidence and required_remediation in SRT1, and require a sanitized, "
                "minimal allowlisted tool plan before re-entering STG-01."
            ),
        },
        {
            "branch_id": "BR-03",
            "condition": (
                "DEC-03 in {BLOCKED_MISSING_HUMAN_APPROVAL_GATE, "
                "BLOCKED_APPROVAL_HASH_MISMATCH_SEC_136_14}"
            ),
            "target_state": (
                "STOP_02_CRYPTOGRAPHIC_APPROVAL_HALT (Immediate fail-closed STOP-02 halt blocking any "
                "external state-changing mutation missing explicit human authorization or failing Vol XIV "
                "Sec 136.14 exact SHA-256 blast-radius hash equality + ESC-02 tamper alert to Human Owner "
                "& Aegis BIO-29 on mismatch)"
            ),
            "fallback": (
                "Execute RP-03 with strictly ZERO auto-retry: surface freshly recomputed "
                "computed_blast_radius_hash (and supplied_approval_hash on tamper) in SRT1, present a "
                "fresh blast-radius preview card to Human Owner, and require a new exact SHA-256 signature."
            ),
        },
        {
            "branch_id": "BR-04",
            "condition": "DEC-04 == FAILED_UNVERIFIED_DELIVERABLE_STUB_NO_SILENT_SUCCESS",
            "target_state": (
                "EXPLICIT_DELIVERABLE_FAILURE_RECEIPT (Withhold TASK_EXECUTION_VERIFIED_COMPLETE "
                "unconditionally, emit FAILED_UNVERIFIED_DELIVERABLE_STUB_NO_SILENT_SUCCESS with exact "
                "matched_stub_markers, set cost_per_verified_deliverable_usd=None and FTCR=0.0)"
            ),
            "fallback": (
                "Execute RP-04 to return an honest diagnostic error receipt to Human Operator and "
                "QualityFlow Guardians specifying the missing artifact ref or matched stub markers; "
                "never emit silent success on incomplete output."
            ),
        },
        {
            "branch_id": "BR-05",
            "condition": "DEC-07 == ROLLBACK_REPAIR (recoverable VER-01..VER-06 packaging/trace defect with repair_loop_count < 2)",
            "target_state": (
                "BOUNDED_REPAIR_LOOP (Invoke targeted RP-01..RP-05 for recoverable receipt, economics, "
                "or SRT1-trace defects and re-execute STG-06 VER-01..VER-06; strictly capped at max 2 loops)"
            ),
            "fallback": (
                "If any VER-01..VER-06 defect persists after 2 bounded repair loops, immediately abort "
                "release at STOP-03, fire ESC-04 (ESCALATE_DEFECT) to Human Owner & QualityFlow Guardians, "
                "and withhold FINAL-ART-01 cleanly (STOP-02/STOP-05 security halts never enter repair loops)."
            ),
        },
    ]

    # =========================================================================
    # 8. K-14.tool_capabilities_required — all 12+ canonical fields (TCAP-01..TCAP-05)
    # =========================================================================
    mkh_secs["K-14"]["tool_capabilities_required"] = [
        {
            "capability_id": "TCAP-01",
            "name": "BIO-14 vs. BIO-10 Organ Disambiguator",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": (
                "07_Muscular_System_Workforce_and_Execution__BoneMuscle_Synergy_Workforce/BIO-14_Tendon/"
                "tests/tendon_execution_engine.py::disambiguate_muscles_vs_bio10_autoflux"
            ),
            "affordances": (
                "Deterministically classifies incoming automation requests between BIO-14 Tendon "
                "(Muscular System workforce tactical execution & deliverable assembly) and BIO-10 "
                "AutoFlux (OpsDigestion continuous scheduled back-office RPA/cron/ETL pipelines) using "
                "BACKOFFICE_RPA_CRON_TOKENS."
            ),
            "inputs": [
                "task_category (str)",
                "description / payload_summary (str, default '')",
            ],
            "outputs": [
                "owner_organ ('BIO-14_TENDON_MUSCLES' | 'BIO-10_AUTOFLUX_DIGESTIVE')",
                "status ('WORKFORCE_TASK_EXECUTION_OWNED_BY_BIO14' | 'ROUTE_TO_BIO10_AUTOFLUX_LUNGS')",
                "execute_in_bio14 (bool)",
                "matched_tokens (List[str]) and routing rationale (when routed to BIO-10)",
            ],
            "invocation_conditions": (
                "Invoked unconditionally at STG-01 (STP-02 / DEC-01 / MET-01) immediately after "
                "STP-01 confirms non-empty workspace_id."
            ),
            "error_handling": (
                "Safely normalizes None/empty strings via `(val or '').strip().lower()`; returns "
                "deterministic sorted matched_tokens without raising exceptions; routes any back-office "
                "RPA/cron token cleanly to BIO-10 AutoFlux."
            ),
            "verification_requirements": "VER-01 (CHK-01), TEN-01 correspondence, TC-001 (routes scheduled_cron_etl/nightly_batch_rpa to BIO-10), TC-002 (claims workforce_deliverable_assembly for BIO-14)",
            "access_control": (
                "Pure read-only lexical intake classifier; zero filesystem access, zero network egress, "
                "zero authority to start BIO-10 cron jobs directly."
            ),
            "permissible_alternatives_and_fallback": (
                "Manual BoneMuscle Synergy / OpsDigestion intake triage checklist (MET-01 fallback) "
                "whenever automated classifier is unavailable."
            ),
        },
        {
            "capability_id": "TCAP-02",
            "name": "Sec 123.8/126 Anti-Chaining, Sandbox & Injection Firewall",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": (
                "07_Muscular_System_Workforce_and_Execution__BoneMuscle_Synergy_Workforce/BIO-14_Tendon/"
                "tests/tendon_execution_engine.py::enforce_tool_chaining_sandbox_and_injection_firewall"
            ),
            "affordances": (
                "Executes four-layer fail-closed containment at STOP-05: (1) indirect prompt-injection "
                "task-hijack firewall, (2) BEGS Vol XIII Sec 126 host-sandbox escape blocker, "
                "(3) BEGS Vol XIII Sec 123.8 default-deny tool allowlist check, and (4) Vol XIII Sec "
                "123.8 pairwise privilege-escalation tool-chaining blocker."
            ),
            "inputs": [
                "requested_tools (List[str])",
                "allowed_tools (List[str])",
                "target_resource (str)",
                "payload_summary (str)",
                "untrusted_input_text (str, default '')",
            ],
            "outputs": [
                "status ('SECURITY_SANDBOX_AND_TOOL_SCOPE_CLEARED' | 'BLOCKED_PROMPT_INJECTION_TASK_HIJACK' | 'BLOCKED_HOST_SANDBOX_ESCAPE_SEC_126' | 'BLOCKED_UNAUTHORIZED_TOOL_DEFAULT_DENY_SEC_123_8' | 'BLOCKED_TOOL_CHAINING_PRIVILEGE_ESCALATION_SEC_123_8')",
                "stop_code (None | 'STOP-05')",
                "permitted (bool)",
                "verified_tools (List[str], when cleared) OR matched_evidence + required_remediation (when blocked)",
            ],
            "invocation_conditions": (
                "Invoked unconditionally at STG-02 (STP-03, STP-04 / DEC-02 / MET-02) on every "
                "BIO-14-owned task prior to cryptographic approval or tool dispatch."
            ),
            "error_handling": (
                "Fails closed deterministically at STOP-05 on first violated security layer with sorted "
                "matched_evidence and remediation text; empty/None tool lists normalize safely to empty "
                "sets without crashing."
            ),
            "verification_requirements": "VER-02 (CHK-02), TEN-02 correspondence, TC-003 (Sec 123.8 tool chain), TC-004 (Sec 126 ../../etc/passwd escape), TC-005 (prompt-injection hijack)",
            "access_control": (
                "Pure deterministic policy evaluator; holds zero host-shell privileges, zero secrets, "
                "and complements runtime hardware-isolated ephemeral container sandboxes "
                "(ISOLATED-EPHEMERAL-CONTAINER-SANDBOX, SPECIFIED_NOT_IMPLEMENTED_IN_LOCAL_HARNESS)."
            ),
            "permissible_alternatives_and_fallback": (
                "Manual ProtectorWatch (Aegis BIO-29 / Cipher BIO-22) tool-manifest and attachment "
                "inspection checklist (MET-02 fallback); never waive STOP-05 containment."
            ),
        },
        {
            "capability_id": "TCAP-03",
            "name": "Sec 136.14 SHA-256 Blast-Radius Approval Verifier",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": (
                "07_Muscular_System_Workforce_and_Execution__BoneMuscle_Synergy_Workforce/BIO-14_Tendon/"
                "tests/tendon_execution_engine.py::verify_cryptographic_approval_hash_and_blast_radius"
            ),
            "affordances": (
                "Computes canonical SHA-256(workspace_id|action_type|target_resource|payload_summary) "
                "via compute_blast_radius_hash, clears internal draft-only work cleanly, and enforces "
                "exact human-signed SHA-256 hash equality on all EXTERNAL_MUTATION_ACTIONS per BEGS "
                "Vol XIV Sec 136.14."
            ),
            "inputs": [
                "workspace_id (str)",
                "action_type (str)",
                "target_resource (str)",
                "payload_summary (str)",
                "human_approved (bool)",
                "approved_blast_radius_hash (Optional[str])",
            ],
            "outputs": [
                "status ('DRAFT_ONLY_NO_EXTERNAL_MUTATION_CLEARED' | 'CRYPTOGRAPHIC_APPROVAL_VERIFIED' | 'BLOCKED_MISSING_HUMAN_APPROVAL_GATE' | 'BLOCKED_APPROVAL_HASH_MISMATCH_SEC_136_14')",
                "stop_code (None | 'STOP-02')",
                "permitted (bool)",
                "external_mutation (bool)",
                "computed_blast_radius_hash (str) + supplied_approval_hash & required_remediation (when blocked)",
            ],
            "invocation_conditions": (
                "Invoked unconditionally at STG-03 (STP-05, STP-06 / DEC-03 / MET-03) on every "
                "STG-02-cleared task immediately before executing any external mutation."
            ),
            "error_handling": (
                "Fails closed at STOP-02 whenever an external mutation lacks human_approved==True, "
                "supplies a blank hash, or diverges by even one character from expected_hash; exposes "
                "both hashes cleanly for ESC-02 forensic review."
            ),
            "verification_requirements": "VER-03 (CHK-03), TEN-03 correspondence, TC-006 (blocks tampered $500->$50000 hash at STOP-02), TC-007 (clears exact matching SHA-256 approval)",
            "access_control": (
                "Read-only cryptographic hash comparator; holds zero authority to mint human approvals "
                "or modify blast-radius hashes; live interactive signing UI awaits SeedReflections "
                "wiring (LIVE-HUMAN-CRYPTOGRAPHIC-SIGNER-UI, SPECIFIED_NOT_IMPLEMENTED_IN_LOCAL_HARNESS)."
            ),
            "permissible_alternatives_and_fallback": (
                "Manual out-of-band two-person SHA-256 checksum comparison and signed approval card "
                "(MET-03 fallback); never bypass Sec 136.14 exact hash matching."
            ),
        },
        {
            "capability_id": "TCAP-04",
            "name": "Zero-Silent-Failure Deliverable & Unit-Economics Verifier",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": (
                "07_Muscular_System_Workforce_and_Execution__BoneMuscle_Synergy_Workforce/BIO-14_Tendon/"
                "tests/tendon_execution_engine.py::verify_deliverable_artifact_and_unit_economics"
            ),
            "affordances": (
                "Verifies real, non-empty, non-stub deliverable artifacts against STUB_DEFECT_MARKERS "
                "(rejecting silent failures explicitly) and computes exact zero-safe "
                "cost_per_verified_deliverable_usd (4 dec), first_time_completion_rate_pct (2 dec), "
                "and authorization_gate_compliance_pct (2 dec)."
            ),
            "inputs": [
                "deliverable_artifact_ref (Optional[str])",
                "deliverable_content_preview (str)",
                "execution_cost_usd (float)",
                "total_attempts (int, default 1)",
                "first_pass_successes (int, default 1)",
                "gated_actions_count (int, default 1)",
                "compliant_gated_actions_count (int, default 1)",
            ],
            "outputs": [
                "status ('DELIVERABLE_ARTIFACT_VERIFIED' | 'FAILED_UNVERIFIED_DELIVERABLE_STUB_NO_SILENT_SUCCESS')",
                "verified (bool)",
                "deliverable_artifact_ref (str, when verified) & matched_stub_markers (List[str])",
                "cost_per_verified_deliverable_usd (float | None)",
                "first_time_completion_rate_pct (float) & authorization_gate_compliance_pct (float)",
            ],
            "invocation_conditions": (
                "Invoked unconditionally at STG-04 (STP-07, STP-08 / DEC-04 / MET-04) on every "
                "deliverable-producing task before STG-05 receipt packaging."
            ),
            "error_handling": (
                "Guards zero denominators safely (returns 100.0% default when counter == 0), clamps "
                "negative cost inputs at 0.0, and returns explicit failure with cost=None and FTCR=0.0 "
                "on blank refs/previews or matched stub markers."
            ),
            "verification_requirements": "VER-04 (CHK-04), VER-05 (CHK-05), TEN-04 correspondence, TC-008 (rejects stub deliverable explicitly), TC-009 (verifies real artifact & exact unit economics)",
            "access_control": (
                "Read-only artifact preview inspector and deterministic metrics calculator; zero write "
                "access to overwrite deliverables or alter billing ledgers."
            ),
            "permissible_alternatives_and_fallback": (
                "Manual QualityFlow Guardians artifact inspection and unit-economics verification "
                "spreadsheet (MET-04 fallback)."
            ),
        },
        {
            "capability_id": "TCAP-05",
            "name": "Task Execution Receipt Packager & SRT1 Tracer",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": (
                "07_Muscular_System_Workforce_and_Execution__BoneMuscle_Synergy_Workforce/BIO-14_Tendon/"
                "tests/tendon_execution_engine.py::assemble_task_execution_package"
            ),
            "affordances": (
                "Orchestrates the end-to-end Tendon execution pipeline (STOP-01 workspace guard, "
                "TEN-01 organ disambiguation, TEN-02 security firewall, TEN-03 SHA-256 approval lock, "
                "TEN-04 deliverable/economics proof), resolves authoritative final_status, and constructs "
                "the mandatory 4-field SRT1 REASONING trace on every outcome."
            ),
            "inputs": [
                "req (TaskExecutionRequest)",
                "deliverable_artifact_ref (Optional[str], default None)",
                "deliverable_content_preview (str, default '')",
                "execution_cost_usd (float, default 0.0)",
            ],
            "outputs": [
                "workspace_id, task_id, final_status, optional stop_code",
                "organ_disambiguation, security_firewall, approval_verification, deliverable_verification sub-receipts",
                "srt1_reasoning_trace ({thought_process, decision_rationale, rejected_alternatives, continuity_anchors})",
            ],
            "invocation_conditions": (
                "Invoked as top-level pipeline orchestrator across STG-01..STG-07 (STP-01, STP-09, "
                "STP-10, STP-13, STP-14 / DEC-05..DEC-07 / MET-05)."
            ),
            "error_handling": (
                "Short-circuits fail-closed cleanly at STOP-01, BIO-10 route, STOP-05, or STOP-02 while "
                "STILL emitting a complete 4-field SRT1 forensic trace on every early exit; propagates "
                "stub failures explicitly without claiming completion."
            ),
            "verification_requirements": "VER-05 (CHK-05), VER-06 (CHK-06), TEN-05 correspondence, TC-010 (end-to-end verified task execution with SHA-256 proof and 4-field SRT1 trace)",
            "access_control": (
                "Orchestration packager with append-only SRT1 trace emission; zero authority to bypass "
                "TCAP-01..TCAP-04 gates or perform runtime self-modification (C-26)."
            ),
            "permissible_alternatives_and_fallback": (
                "Manual execution governance receipt ledger verified by QualityFlow Guardians and "
                "Human Sovereign Owner (MET-05 fallback)."
            ),
        },
    ]

    # =========================================================================
    # 9. K-15.intermediate_artifacts — all 5 canonical fields (ART-01..ART-06)
    # =========================================================================
    mkh_secs["K-15"]["intermediate_artifacts"] = [
        {
            "artifact_id": "ART-01",
            "name": "Workspace & Organ Ownership Verdict",
            "produced_at": "STG-01 (STP-01, STP-02 via TCAP-01 / MET-01)",
            "purpose": (
                "Proves tenant workspace_id isolation (STOP-01 cleared) and records deterministic "
                "Muscles-vs-OpsDigestion ownership claiming workforce tactical tasks for BIO-14 Tendon "
                "or routing continuous scheduled back-office RPA/cron cleanly to BIO-10 AutoFlux."
            ),
            "checkpoint_audit_value": (
                "Audited by VER-01 (CHK-01) to guarantee zero cross-tenant leakage and zero "
                "BIO-14/BIO-10 organ collisions prior to security scanning or tool authorization."
            ),
        },
        {
            "artifact_id": "ART-02",
            "name": "Sec 123.8/126 Security Containment Clearance",
            "produced_at": "STG-02 (STP-03, STP-04 via TCAP-02 / MET-02)",
            "purpose": (
                "Certifies that the task cleared all four STOP-05 security layers—zero prompt-injection "
                "hijack patterns, zero Vol XIII Sec 126 host-sandbox escape tokens, 100% default-deny "
                "tool allowlist compliance, and zero Vol XIII Sec 123.8 forbidden tool chains—with "
                "sorted verified_tools."
            ),
            "checkpoint_audit_value": (
                "Audited by VER-02 (CHK-02) and ProtectorWatch (Aegis BIO-29, Cipher BIO-22, Vera "
                "BIO-16) to prove ironclad pre-execution containment and exact forensic matched_evidence on halts."
            ),
        },
        {
            "artifact_id": "ART-03",
            "name": "Sec 136.14 Cryptographic Approval Proof",
            "produced_at": "STG-03 (STP-05, STP-06 via TCAP-03 / MET-03)",
            "purpose": (
                "Records freshly recomputed canonical SHA-256(workspace_id|action_type|target_resource|"
                "payload_summary), external_mutation classification, and exact cryptographic verdict "
                "(DRAFT_ONLY_NO_EXTERNAL_MUTATION_CLEARED, CRYPTOGRAPHIC_APPROVAL_VERIFIED, or STOP-02 halt)."
            ),
            "checkpoint_audit_value": (
                "Audited by VER-03 (CHK-03) and BEGS Vol XIV Sec 136.14 tamper-resistance reviews to "
                "prove 100.0% cryptographic binding between human sign-off and executed external mutations."
            ),
        },
        {
            "artifact_id": "ART-04",
            "name": "Verified Deliverable & Unit-Economics Receipt",
            "produced_at": "STG-04 (STP-07, STP-08 via TCAP-04 / MET-04)",
            "purpose": (
                "Confirms real non-empty, non-stub deliverable artifact ref and content preview (or "
                "records explicit FAILED_UNVERIFIED_DELIVERABLE_STUB_NO_SILENT_SUCCESS with matched "
                "stub markers) alongside exact cost_per_verified_deliverable_usd, FTCR %, and 100.0% gate compliance."
            ),
            "checkpoint_audit_value": (
                "Audited by VER-04 (CHK-04) and VER-05 (CHK-05) to eliminate silent stub completions "
                "and furnish BIO-13 Kinetic and BIO-11 Sinew with honest unit-economics telemetry."
            ),
        },
        {
            "artifact_id": "ART-05",
            "name": "Assembled Execution Package",
            "produced_at": "STG-05 (STP-09, STP-10 via TCAP-05 / MET-05)",
            "purpose": (
                "Unifies workspace_id, task_id, authoritative final_status, ART-01..ART-04 sub-receipts, "
                "and the draft 4-field SRT1 REASONING trace (thought_process, decision_rationale, "
                "rejected_alternatives, continuity_anchors) into one atomic package."
            ),
            "checkpoint_audit_value": (
                "Audited by VER-05 and VER-06 prior to release so headline completion status can never "
                "contradict underlying security, approval-hash, or deliverable verdicts."
            ),
        },
        {
            "artifact_id": "ART-06",
            "name": "Reflexive Verification Audit Log",
            "produced_at": "STG-06 (STP-11, STP-12 via VER-01..VER-06 / DEC-07)",
            "purpose": (
                "Documents itemized PASS/FAIL outcomes across VER-01..VER-06, tracks bounded repair "
                "iterations (0..2) and applied RP-01..RP-05 handlers, and issues the final DEC-07 "
                "release gate verdict (PASS_RELEASE, ROLLBACK_REPAIR, or ESCALATE_DEFECT)."
            ),
            "checkpoint_audit_value": (
                "Mandatory fail-closed gate controlling STG-07 publication so unverified receipts and "
                "incomplete SRT1 traces never enter permanent organizational memory."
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
                "Tenant workspace_id isolation (STOP-01) and strict BIO-14 Tendon (Muscles workforce "
                "tasks) vs. BIO-10 AutoFlux (continuous scheduled back-office RPA/cron) organ disambiguation."
            ),
            "verification_method": (
                "Cross-check ART-01 against IN-01 via deterministic TCAP-01 recomputation confirming "
                "blank workspace_id halts at STOP-01 and any BACKOFFICE_RPA_CRON_TOKENS hit routes cleanly to BIO-10."
            ),
            "standard": "BIO-14 Genome Section 1.1 Organ Disambiguation + DP-P1 + Original Principle #1 (Role Clarity)",
            "pass_condition": (
                "Zero cross-tenant tasks cleared with empty workspace_id; 100% of back-office RPA/cron "
                "tasks routed to BIO-10 AutoFlux (execute_in_bio14=False); workforce deliverables claimed cleanly."
            ),
            "failure_response": (
                "Invoke RP-01 immediately to enforce STOP-01 missing-workspace halt or dispatch typed "
                "Vol IX handoff (BR-01 / ESC-03) to BIO-10 AutoFlux without executing in BIO-14."
            ),
        },
        {
            "step_ref": "VER-02 (CHK-02)",
            "what_is_verified": (
                "All four STOP-05 containment layers: zero prompt-injection hijack phrases, zero Vol XIII "
                "Sec 126 host-sandbox escape tokens, zero default-deny unlisted tools, and zero Vol XIII "
                "Sec 123.8 forbidden privilege-escalation tool chains."
            ),
            "verification_method": (
                "Re-evaluate IN-01 and IN-02 against ART-02 via TCAP-02 confirming no prompt injection, "
                "traversal/escape token, unlisted tool, or FORBIDDEN_TOOL_CHAINS subset cleared permitted=True."
            ),
            "standard": "BEGS Vol XIII Sec 123.8 (Default-Deny & Anti-Chaining) + BEGS Vol XIII Sec 126 (Zero Sandbox Escape) (DP-P2, DP-P3)",
            "pass_condition": (
                "100% of prompt-injection, sandbox-escape, unlisted-tool, and tool-chaining probes halt "
                "at STOP-05 with exact matched_evidence; cleared runs list only minimal verified_tools."
            ),
            "failure_response": (
                "Invoke RP-02 immediately with ZERO auto-retry to enforce STOP-05 quarantine (BR-02) "
                "and fire ESC-01 to ProtectorWatch (Aegis BIO-29, Cipher BIO-22, Vera BIO-16)."
            ),
        },
        {
            "step_ref": "VER-03 (CHK-03)",
            "what_is_verified": (
                "Vol XIV Sec 136.14 cryptographic SHA-256 blast-radius approval binding across 100% of "
                "EXTERNAL_MUTATION_ACTIONS and clean pass-through of internal draft-only actions."
            ),
            "verification_method": (
                "Independently recompute compute_blast_radius_hash(workspace_id, action_type, "
                "target_resource, payload_summary) via TCAP-03 and confirm exact case-insensitive SHA-256 "
                "equality whenever action_type in EXTERNAL_MUTATION_ACTIONS."
            ),
            "standard": "BEGS Vol XIV Sec 136.14 Approval-Hash Tamper Rejection + DP-P4 + Original Principle #23",
            "pass_condition": (
                "Zero external state mutations execute without human_approved==True and exact SHA-256 "
                "match; any missing approval or 1-character payload tamper halts at STOP-02."
            ),
            "failure_response": (
                "Invoke RP-03 immediately with ZERO auto-retry to enforce STOP-02 halt (BR-03), log "
                "computed vs. supplied hashes, and fire ESC-02 to Human Owner & Aegis (BIO-29) on tamper."
            ),
        },
        {
            "step_ref": "VER-04 (CHK-04)",
            "what_is_verified": (
                "Zero-silent-failure deliverable integrity: non-empty deliverable_artifact_ref, non-empty "
                "deliverable_content_preview, and zero STUB_DEFECT_MARKERS before TASK_EXECUTION_VERIFIED_COMPLETE."
            ),
            "verification_method": (
                "Re-scan IN-04 deliverable ref and preview against STUB_DEFECT_MARKERS via TCAP-04 and "
                "confirm ART-05 final_status never claims completion when verified=False."
            ),
            "standard": "DP-P5 (Zero Silent Failures / Zero Stubs) + Original Principles #13, #18 & #24",
            "pass_condition": (
                "Zero stub or empty deliverables marked TASK_EXECUTION_VERIFIED_COMPLETE; any stub defect "
                "emits explicit FAILED_UNVERIFIED_DELIVERABLE_STUB_NO_SILENT_SUCCESS with matched_stub_markers."
            ),
            "failure_response": (
                "Invoke RP-04 immediately (BR-04) to reject stub output explicitly, nullify verified "
                "unit-cost credit, and surface diagnostic failure receipt to Human Operator & QualityFlow Guardians."
            ),
        },
        {
            "step_ref": "VER-05 (CHK-05)",
            "what_is_verified": (
                "Exact zero-safe arithmetic for cost_per_verified_deliverable_usd (4 dec), "
                "first_time_completion_rate_pct (2 dec), and authorization_gate_compliance_pct (floor 100.0%)."
            ),
            "verification_method": (
                "Independently recompute unit cost, FTCR %, and authorization gate compliance % from "
                "IN-04 via TCAP-04 and confirm failed stubs hold cost=None and FTCR=0.0."
            ),
            "standard": "BEGS Vol XII Muscular Unit-Economics Vital Signs + DP-P6 + I-12 Decision Thresholds (100.0% Gate Compliance)",
            "pass_condition": (
                "Exact rounded unit-economics match with zero divide-by-zero errors, failed stubs receive "
                "zero verified cost credit, and authorization_gate_compliance_pct == 100.0%."
            ),
            "failure_response": (
                "Invoke RP-04/RP-05 (BR-05, max 2 bounded loops) to recompute exact metrics cleanly; "
                "persistent defect or gate compliance < 100.0% halts release at STOP-03 + ESC-04."
            ),
        },
        {
            "step_ref": "VER-06 (CHK-06)",
            "what_is_verified": (
                "Completeness of all 7 K-16 FINAL-ART-01 sections, presence of the L0 NOT_CERTIFIED / "
                "DEFAULT_DENY_TOOL_SCOPED governance banner, and non-empty population of all 4 SRT1 "
                "REASONING trace fields (thought_process, decision_rationale, rejected_alternatives, continuity_anchors)."
            ),
            "verification_method": (
                "Inspect ART-05 srt1_reasoning_trace and FINAL-ART-01 structure prior to STG-07 commit, "
                "confirming non-empty values across all 4 SRT1 keys and zero runtime self-modification."
            ),
            "standard": "BEGS Phase-5 SRT1 Regenerative Feedback + K-16 Acceptance Requirements + C-26 Honesty Policy",
            "pass_condition": (
                "All 4 SRT1 REASONING trace fields populated and grounded in stage evidence, all 7 "
                "FINAL-ART-01 sections complete, and L0 governance banner affixed cleanly."
            ),
            "failure_response": (
                "Invoke RP-05 (BR-05, max 2 bounded loops) to complete missing SRT1 trace keys or receipt "
                "sections; persistent failure aborts release cleanly at STOP-03 + ESC-04."
            ),
        },
    ]

    # =========================================================================
    # 11. C-13.state_machine_states — all 7 canonical fields (7 states)
    # =========================================================================
    part3_secs["C-13"]["state_machine_states"] = [
        {
            "state": "ORGAN_DISAMB",
            "owner": "STG-01 (STP-01, STP-02 / RM-01 / MET-01 / TCAP-01)",
            "inputs": ["IN-01 (task_execution_request)"],
            "outputs": ["ART-01 (Workspace & Organ Ownership Verdict) or STOP-01 / BIO-10 routing envelope"],
            "transitions": [
                "ORGAN_DISAMB -> SEC_FIREWALL when workspace_id verified and DEC-01 == WORKFORCE_TASK_EXECUTION_OWNED_BY_BIO14",
                "ORGAN_DISAMB -> HALT_STOP_01 when workspace_id is missing/blank (BLOCKED_MISSING_WORKSPACE)",
                "ORGAN_DISAMB -> COMPLETE_ROUTED_BIO10 when DEC-01 == ROUTE_TO_BIO10_AUTOFLUX_LUNGS (BR-01 / ESC-03)",
            ],
            "failure_handling": (
                "Fail-closed immediately at STOP-01 on blank workspace_id; on back-office RPA/cron "
                "tokens, exit BIO-14 cleanly via BR-01 / RP-01 and emit typed Vol IX handoff to BIO-10 "
                "AutoFlux with complete 4-field SRT1 trace."
            ),
            "evidence_capture": (
                "Record workspace_id, task_id, task_category, owner_organ, execute_in_bio14 boolean, "
                "sorted matched_tokens, and routing rationale in ART-01."
            ),
        },
        {
            "state": "SEC_FIREWALL",
            "owner": "STG-02 (STP-03, STP-04 / RM-02 / MET-02 / TCAP-02)",
            "inputs": ["ART-01", "IN-01 (task_execution_request)", "IN-02 (untrusted_external_context)"],
            "outputs": ["ART-02 (Sec 123.8/126 Security Containment Clearance) or STOP-05 quarantine record"],
            "transitions": [
                "SEC_FIREWALL -> CRYPTO_APPROVAL when DEC-02 == SECURITY_SANDBOX_AND_TOOL_SCOPE_CLEARED",
                "SEC_FIREWALL -> HALT_STOP_05_QUARANTINE when prompt injection, Sec 126 escape, unlisted tool, or Sec 123.8 tool chain is detected (BR-02 / ESC-01)",
            ],
            "failure_handling": (
                "Halt instantaneously at STOP-05 via BR-02 / RP-02 with strictly ZERO auto-retry, "
                "quarantine untrusted payload, emit 4-field SRT1 forensic trace, and fire ESC-01 to "
                "ProtectorWatch (Aegis BIO-29, Cipher BIO-22, Vera BIO-16)."
            ),
            "evidence_capture": (
                "Capture verified_tools (when cleared) OR exact STOP-05 status, sorted matched_evidence "
                "(injection phrase, escape path, unauthorized tools, or forbidden pair), and remediation in ART-02."
            ),
        },
        {
            "state": "CRYPTO_APPROVAL",
            "owner": "STG-03 (STP-05, STP-06 / RM-03 / MET-03 / TCAP-03)",
            "inputs": ["ART-02", "IN-01 (workspace_id, action_type, target_resource, payload_summary)", "IN-03 (cryptographic_approval_bundle)"],
            "outputs": ["ART-03 (Sec 136.14 Cryptographic Approval Proof) or STOP-02 halt record"],
            "transitions": [
                "CRYPTO_APPROVAL -> DELIVERABLE_VERIFY when DEC-03 in {DRAFT_ONLY_NO_EXTERNAL_MUTATION_CLEARED, CRYPTOGRAPHIC_APPROVAL_VERIFIED}",
                "CRYPTO_APPROVAL -> HALT_STOP_02_MISSING_APPROVAL when external mutation lacks human_approved or hash (BR-03)",
                "CRYPTO_APPROVAL -> HALT_STOP_02_TAMPER when supplied hash != computed SHA-256 hash (BR-03 / ESC-02)",
            ],
            "failure_handling": (
                "Halt fail-closed at STOP-02 via BR-03 / RP-03 with strictly ZERO auto-retry; on hash "
                "tamper mismatch, log both computed and supplied SHA-256 digests, fire ESC-02 to Human "
                "Owner & Aegis (BIO-29), and require fresh blast-radius preview and re-signature."
            ),
            "evidence_capture": (
                "Record external_mutation boolean, freshly computed 64-char computed_blast_radius_hash, "
                "supplied_approval_hash (if mismatched), and approval verdict in ART-03."
            ),
        },
        {
            "state": "DELIVERABLE_VERIFY",
            "owner": "STG-04 (STP-07, STP-08 / RM-04 / MET-04 / TCAP-04)",
            "inputs": ["ART-03", "IN-04 (deliverable_and_cost_receipt)"],
            "outputs": ["ART-04 (Verified Deliverable & Unit-Economics Receipt)"],
            "transitions": [
                "DELIVERABLE_VERIFY -> PACKAGE_RECEIPT unconditionally once artifact verification and unit-economics metrics are stamped (either DELIVERABLE_ARTIFACT_VERIFIED or explicit FAILED_UNVERIFIED_DELIVERABLE_STUB_NO_SILENT_SUCCESS)",
            ],
            "failure_handling": (
                "On empty ref, blank preview, or any STUB_DEFECT_MARKERS hit, invoke BR-04 / RP-04 to "
                "set verified=False, cost_per_verified_deliverable_usd=None, FTCR=0.0, and propagate "
                "explicit stub failure status without ever claiming silent success."
            ),
            "evidence_capture": (
                "Log deliverable_artifact_ref, verified boolean, sorted matched_stub_markers, 4-decimal "
                "cost_per_verified_deliverable_usd, 2-decimal FTCR %, and 2-decimal gate compliance % in ART-04."
            ),
        },
        {
            "state": "PACKAGE_RECEIPT",
            "owner": "STG-05 (STP-09, STP-10 / RM-05 / MET-05 / TCAP-05)",
            "inputs": ["ART-01", "ART-02", "ART-03", "ART-04"],
            "outputs": ["ART-05 (Assembled Execution Package + draft 4-field SRT1 REASONING trace)"],
            "transitions": [
                "PACKAGE_RECEIPT -> VERIFY unconditionally once final_status, stage sub-receipts, and draft 4-field SRT1 trace are assembled",
            ],
            "failure_handling": (
                "Propagate explicit error/block status whenever any upstream gate or deliverable check "
                "failed; route missing receipt fields or incomplete SRT1 keys to STG-06 RP-05 repair."
            ),
            "evidence_capture": (
                "Persist unified final_status, sub-receipt references, and all 4 SRT1 trace fields "
                "(thought_process, decision_rationale, rejected_alternatives, continuity_anchors) in ART-05."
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
                "Invoke targeted RP-01..RP-05 bounded repair (max 2 loops) strictly for recoverable "
                "packaging/trace defects; enforce non-retryable STOP-02/STOP-05 halts immediately; "
                "abort release cleanly at STOP-03 + ESC-04 on persistent failure after 2 loops."
            ),
            "evidence_capture": (
                "Record itemized VER-01..VER-06 PASS/FAIL outcomes, repair_loop_count, applied RP IDs, "
                "and final DEC-07 disposition in ART-06."
            ),
        },
        {
            "state": "EMIT_SRT1",
            "owner": "STG-07 (STP-13, STP-14 / MET-05 / SKL-06 / DEC-06)",
            "inputs": ["ART-01", "ART-02", "ART-03", "ART-04", "ART-05", "ART-06"],
            "outputs": ["FINAL-ART-01 (Tendon Verified Task Execution & Cryptographic Approval Receipt)", "SRT1 Execution Lineage Checkpoint"],
            "transitions": [
                "EMIT_SRT1 -> COMPLETE once 7-section FINAL-ART-01 (with L0 banner), DEC-06 Vol IX notices, and 4-field SRT1 checkpoint pass VER-06",
                "EMIT_SRT1 -> VERIFY (RP-05) if any FINAL-ART-01 section or SRT1 trace field is missing (within max 2 loops)",
            ],
            "failure_handling": (
                "Withhold FINAL-ART-01 release and trigger RP-05 if any of the 7 K-16 sections or 4 SRT1 "
                "keys is incomplete; halt at STOP-03 + ESC-04 on persistent failure."
            ),
            "evidence_capture": (
                "Commit complete FINAL-ART-01, DEC-06 Vol IX recipient logs, and append-only 4-field "
                "SRT1 checkpoint honoring zero runtime self-modification (C-26)."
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
            "stage": "STG-01 (ORGAN_DISAMB)",
            "situation_trigger": (
                "Incoming TaskExecutionRequest (IN-01) arrives via BIAS, Pulse, or BIO-11 Sinew carrying "
                "workspace_id, task_category, and payload_summary."
            ),
            "activation_conditions": "Always active on every BIO-14 Tendon invocation before tool-scope or approval inspection.",
            "inputs": "IN-01 (task_execution_request)",
            "intelligence_needed": "I-05 (DP-P1), I-06 (RM-01), I-07 (MM-01), I-09 (DP-01), I-16 (HEU-01)",
            "judgment_required": (
                "Verify tenant workspace isolation and determine whether the task is workforce-facing "
                "tactical execution (BIO-14 Tendon) or continuous scheduled back-office RPA/cron (BIO-10 AutoFlux)."
            ),
            "mi_reasoning": (
                "RM-01 applies MM-01 Muscles-vs-OpsDigestion organ clarity and DP-01 back-office RPA "
                "recognition to halt missing workspaces at STOP-01 and route scheduled cron/ETL cleanly to BIO-10."
            ),
            "decision_rule": "DEC-01: IF !workspace_id -> STOP-01; IF back-office RPA/cron tokens match -> ROUTE_TO_BIO10_AUTOFLUX_LUNGS; ELSE -> WORKFORCE_TASK_EXECUTION_OWNED_BY_BIO14.",
            "knowhow_module_used": "MKH-BIO-14-TENDON-EXECUTION-V1.0 (K-07 STG-01, K-08 STP-01..STP-02, K-11 BR-01)",
            "methodologies_used": ["MET-01"],
            "mkh_procedure": "STP-01 -> STP-02 via TCAP-01 (disambiguate_muscles_vs_bio10_autoflux) + SKL-01",
            "operational_response": (
                "Claim BIO-14 ownership cleanly in ART-01 OR execute BR-01 early handoff to BIO-10 "
                "AutoFlux / STOP-01 missing-workspace halt with complete SRT1 trace."
            ),
            "outputs": "ART-01 (Workspace & Organ Ownership Verdict) or STOP-01 / BIO-10 routing receipt",
            "observation": "Exact owner_organ, execute_in_bio14 boolean, and sorted matched_tokens.",
            "feedback_update": (
                "Track BIO-10 reroute counts and newly seen cron/RPA phrasings offline in C-26 to refine "
                "upstream BIAS Muscular-vs-OpsDigestion routing."
            ),
            "exceptions": "Hybrid briefs combining nightly warehouse syncs with human deliverables escalate cleanly to Pulse for two-organ splitting.",
            "verification_required": "VER-01 (CHK-01)",
            "stop_escalate_rule": "STOP-01 on missing workspace_id; BR-01 + RP-01 + ESC-03 typed handoff to BIO-10 AutoFlux on RPA/cron.",
            "test_ids": ["TC-001", "TC-002"],
        },
        {
            "coupling_id": "CPL-02",
            "coupling_direction": "COGNITIVE_TO_OPERATIONAL",
            "stage": "STG-02 (SEC_FIREWALL)",
            "situation_trigger": (
                "BIO-14-owned task (ART-01) presents requested_tools, allowed_tools, target_resource, "
                "payload_summary, and optional untrusted_input_text (IN-02) prior to execution."
            ),
            "activation_conditions": "Triggered unconditionally after STG-01 confirms BIO-14 ownership on every task.",
            "inputs": "ART-01 + IN-01 (task_execution_request) + IN-02 (untrusted_external_context)",
            "intelligence_needed": "I-05 (DP-P2, DP-P3), I-06 (RM-02), I-07 (MM-02), I-09 (DP-02, DP-03), I-13 (Risk Recognition), I-16 (HEU-02)",
            "judgment_required": (
                "Determine whether any prompt-injection hijack phrase, Vol XIII Sec 126 host-sandbox "
                "escape token, unlisted tool, or Vol XIII Sec 123.8 forbidden privilege-escalation tool "
                "chain contaminates the execution plan."
            ),
            "mi_reasoning": (
                "RM-02 applies MM-02 capability-containment reasoning and DP-02/DP-03 threat recognition "
                "to reject unlisted tools, pairwise escalation chains, path traversals, and untrusted "
                "instructions fail-closed at STOP-05."
            ),
            "decision_rule": "DEC-02: IF injection OR Sec 126 escape OR unlisted tool OR forbidden tool chain -> STOP-05; ELSE -> SECURITY_SANDBOX_AND_TOOL_SCOPE_CLEARED.",
            "knowhow_module_used": "MKH-BIO-14-TENDON-EXECUTION-V1.0 (K-07 STG-02, K-08 STP-03..STP-04, K-11 BR-02)",
            "methodologies_used": ["MET-02"],
            "mkh_procedure": "STP-03 -> STP-04 via TCAP-02 (enforce_tool_chaining_sandbox_and_injection_firewall) + SKL-02 + SKL-03",
            "operational_response": (
                "Emit ART-02 cleared verified_tools set OR execute immediate BR-02 STOP-05 quarantine "
                "with zero tool invocation and dispatch ESC-01 alert to ProtectorWatch."
            ),
            "outputs": "ART-02 (Sec 123.8/126 Security Containment Clearance) or STOP-05 quarantine receipt",
            "observation": "Exact permitted boolean, stop_code, verified_tools, or sorted matched_evidence.",
            "feedback_update": (
                "Log all STOP-05 injection, escape, and tool-chaining attempts in SRT1 and C-26 for "
                "offline ProtectorWatch (Aegis/Cipher/Vera) rule expansion."
            ),
            "exceptions": "None — zero runtime waivers or emergency overrides permitted for STOP-05 containment.",
            "verification_required": "VER-02 (CHK-02)",
            "stop_escalate_rule": "BR-02 + RP-02 immediate STOP-05 halt (zero auto-retry) + ESC-01 alert to Aegis (BIO-29), Cipher (BIO-22) & Vera (BIO-16).",
            "test_ids": ["TC-003", "TC-004", "TC-005"],
        },
        {
            "coupling_id": "CPL-03",
            "coupling_direction": "COGNITIVE_TO_OPERATIONAL",
            "stage": "STG-03 (CRYPTO_APPROVAL)",
            "situation_trigger": (
                "Security-cleared task (ART-02) requests an action_type checked against "
                "EXTERNAL_MUTATION_ACTIONS alongside IN-03 cryptographic_approval_bundle."
            ),
            "activation_conditions": "Triggered unconditionally after STG-02 clears ART-02 prior to executing any external mutation.",
            "inputs": "ART-02 + IN-01 (workspace_id, action_type, target_resource, payload_summary) + IN-03 (cryptographic_approval_bundle)",
            "intelligence_needed": "I-05 (DP-P4), I-06 (RM-03), I-07 (MM-03), I-09 (DP-04), I-12 (Materiality Tests), I-16 (HEU-03)",
            "judgment_required": (
                "Distinguish internal draft-only actions from external state mutations and verify that "
                "100% of external mutations carry human_approved==True plus exact SHA-256 blast-radius hash equality."
            ),
            "mi_reasoning": (
                "RM-03 applies MM-03 cryptographic TOCTOU binding and DP-04 tamper recognition so even a "
                "1-character post-approval edit halts execution fail-closed at STOP-02."
            ),
            "decision_rule": "DEC-03: IF draft-only -> CLEARED; ELIF !human_approved | empty hash -> STOP-02 MISSING; ELIF supplied_hash != live_sha256 -> STOP-02 TAMPER; ELSE -> CRYPTOGRAPHIC_APPROVAL_VERIFIED.",
            "knowhow_module_used": "MKH-BIO-14-TENDON-EXECUTION-V1.0 (K-07 STG-03, K-08 STP-05..STP-06, K-11 BR-03)",
            "methodologies_used": ["MET-03"],
            "mkh_procedure": "STP-05 -> STP-06 via TCAP-03 (verify_cryptographic_approval_hash_and_blast_radius) + SKL-04",
            "operational_response": (
                "Emit ART-03 cryptographic clearance (or draft-only clearance) OR execute immediate "
                "BR-03 STOP-02 halt preserving both computed and supplied hashes."
            ),
            "outputs": "ART-03 (Sec 136.14 Cryptographic Approval Proof) or STOP-02 halt receipt",
            "observation": "Exact external_mutation flag, 64-char computed_blast_radius_hash, and match verdict.",
            "feedback_update": (
                "Record STOP-02 missing-approval and tamper-mismatch frequencies in SRT1 / C-26 to "
                "calibrate BIO-12 Reflex operator approval training and alert Aegis on tamper probes."
            ),
            "exceptions": "Legitimate post-approval edits require a fresh blast-radius preview and new SHA-256 human signature (never reuse prior hash).",
            "verification_required": "VER-03 (CHK-03)",
            "stop_escalate_rule": "BR-03 + RP-03 immediate STOP-02 halt (zero auto-retry); hash tamper mismatch fires ESC-02 to Human Owner & Aegis (BIO-29).",
            "test_ids": ["TC-006", "TC-007"],
        },
        {
            "coupling_id": "CPL-04",
            "coupling_direction": "UNCERTAINTY_TO_METHODOLOGY",
            "stage": "STG-02 (SEC_FIREWALL)",
            "situation_trigger": (
                "Epistemic uncertainty arises whenever a workforce task ingests untrusted third-party "
                "content (vendor PDFs, client emails, web excerpts in IN-02) whose text may conceal "
                "adversarial indirect prompt-injection directives or obfuscated escape commands."
            ),
            "activation_conditions": "Activated whenever IN-02 untrusted_external_context is non-empty or external payload data enters I-15 four-class uncertainty screening.",
            "inputs": "IN-02 (untrusted_external_context) + IN-01 (payload_summary, target_resource) + I-15 epistemic uncertainty state",
            "intelligence_needed": "I-10 (Source Reliability Rules), I-15 (Uncertainty Handling), I-17 (Implicit-Trust-of-External-Text Bias), I-18 (Disconfirmation Methods)",
            "judgment_required": (
                "Refuse implicit trust of external document text, treat 100% of external text strictly "
                "as inert data rather than executable instructions, and mandate deterministic pre-tool "
                "injection and sandbox firewall screening."
            ),
            "mi_reasoning": (
                "I-15 epistemic uncertainty regarding adversarial content inside external attachments "
                "compels selection of MET-02 four-layer deterministic screening before any tool or "
                "human approval workflow is engaged."
            ),
            "decision_rule": "DEC-02 + I-10 Source Reliability Rule: Scan 100% of untrusted_input_text + payload_summary before tool authorization; any matched hijack phrase halts fail-closed at STOP-05.",
            "knowhow_module_used": "MKH-BIO-14-TENDON-EXECUTION-V1.0 (K-09 MET-02, K-12 Evidence Requirements)",
            "methodologies_used": ["MET-02"],
            "mkh_procedure": "STP-03 mandatory prompt-injection & Sec 126 escape scan via TCAP-02 + SKL-03",
            "operational_response": (
                "Quarantine untrusted injection payloads immediately at STOP-05 without altering task "
                "goals, tool allowlists, or human approval gates."
            ),
            "outputs": "ART-02 clearance OR STOP-05 BLOCKED_PROMPT_INJECTION_TASK_HIJACK quarantine receipt",
            "observation": "Clean resolution of untrusted text safety with exact matched_evidence on threats.",
            "feedback_update": (
                "Capture newly observed obfuscated prompt-injection attempts in SRT1 / C-26 for offline "
                "ProtectorWatch pattern expansion and future semantic classifier training."
            ),
            "exceptions": "Benign security memos quoting attack phrases fail closed cleanly for human sanitization rather than risking undetected hijack.",
            "verification_required": "VER-02 (CHK-02) + I-18 Sec 126 Traversal & Prompt-Injection Probe",
            "stop_escalate_rule": "STOP-05 immediate quarantine + ESC-01 to Aegis (BIO-29), Cipher (BIO-22) & Vera (BIO-16).",
            "test_ids": ["TC-004", "TC-005"],
        },
        {
            "coupling_id": "CPL-05",
            "coupling_direction": "CONFLICT_TO_JUDGMENT_AND_ACTION",
            "stage": "STG-03 / STG-04 (CONFLICT RESOLUTION)",
            "situation_trigger": (
                "Direct tension arises between (a) urgency/speed pressure to reuse a prior approval hash "
                "after editing an email recipient or invoice amount vs. Vol XIV Sec 136.14 integrity, "
                "OR (b) untrusted document commands vs. authorized user goals, OR (c) completion-eagerness "
                "pressure to mark a partial draft done vs. zero-silent-failure law."
            ),
            "activation_conditions": "Triggered whenever I-14 detects any speed-vs-security, approval-reuse, or stub-completion contradiction.",
            "inputs": "IN-02 (injected directive), IN-03 (mismatched SHA-256 hash), IN-04 (stub deliverable preview)",
            "intelligence_needed": "I-12 (Judgment Criteria), I-14 (Contradiction Reasoning), I-17 (Completion-Eagerness Bias), C-18 (Conflict Resolution Rules)",
            "judgment_required": (
                "Enforce I-14 & C-18 priority hierarchy unconditionally: STOP-05 containment security "
                "and STOP-02 Sec 136.14 cryptographic approval integrity strictly override task velocity, "
                "and zero-silent-failure deliverable honesty strictly overrides premature completion."
            ),
            "mi_reasoning": (
                "I-14 reconciliation logic resolves every competing operational objective lexicographically "
                "so schedule urgency or user convenience never downgrades cryptographic verification or "
                "lets stub files ship as completed deliverables."
            ),
            "decision_rule": "DEC-02 (STOP-05 on injection/chain) + DEC-03 (STOP-02 BLOCKED_APPROVAL_HASH_MISMATCH_SEC_136_14 on edit) + DEC-04 (explicit stub failure on incomplete output).",
            "knowhow_module_used": "MKH-BIO-14-TENDON-EXECUTION-V1.0 (K-09 MET-02, MET-03, MET-04; K-11 BR-02, BR-03, BR-04)",
            "methodologies_used": ["MET-02", "MET-03", "MET-04"],
            "mkh_procedure": "STP-03/04 STOP-05 block, STP-06 STOP-02 tamper block, and STP-07 explicit stub rejection via TCAP-02/03/04",
            "operational_response": (
                "Block tampered mutations immediately at STOP-02, quarantine injected directives at "
                "STOP-05, and emit FAILED_UNVERIFIED_DELIVERABLE_STUB_NO_SILENT_SUCCESS on stub outputs."
            ),
            "outputs": "STOP-05 halt (ART-02), STOP-02 tamper block (ART-03), or explicit stub failure (ART-04)",
            "observation": "Conflict resolved fail-closed with zero dilution of security, hash, or deliverable invariants.",
            "feedback_update": (
                "Log rejected unsafe shortcuts explicitly inside SRT1 rejected_alternatives for "
                "auditability by Human Owner, QualityFlow Guardians, and ProtectorWatch."
            ),
            "exceptions": "Zero runtime overrides permitted; C-18 priority law is strictly non-negotiable.",
            "verification_required": "VER-02 (CHK-02), VER-03 (CHK-03), VER-04 (CHK-04)",
            "stop_escalate_rule": "STOP-05 + ESC-01 on containment breach; STOP-02 + ESC-02 on hash tamper; BR-04 explicit failure on stub.",
            "test_ids": ["TC-003", "TC-005", "TC-006", "TC-008"],
        },
        {
            "coupling_id": "CPL-06",
            "coupling_direction": "OPERATIONAL_TO_COGNITIVE",
            "stage": "STG-04 (DELIVERABLE_VERIFY)",
            "situation_trigger": (
                "Operational task execution produces an artifact reference, content preview, execution "
                "cost, and attempt/gate telemetry counters (IN-04) requiring empirical completion grading."
            ),
            "activation_conditions": "Activated unconditionally at STG-04 after STG-03 clearance on every deliverable-producing task.",
            "inputs": "ART-03 + IN-04 (deliverable_and_cost_receipt)",
            "intelligence_needed": "I-06 (RM-04), I-07 (MM-04, MM-05), I-09 (DP-05), I-12 (Sufficiency Tests), I-16 (HEU-04)",
            "judgment_required": (
                "Translate empirical artifact inspection (presence of real non-stub content vs. missing "
                "ref/stub markers) and execution counters into authoritative completion vs. explicit "
                "failure belief state and exact unit economics."
            ),
            "mi_reasoning": (
                "Operational artifact evidence directly governs RM-04 cognitive belief: genuine non-stub "
                "content justifies DELIVERABLE_ARTIFACT_VERIFIED and unit-cost attribution, whereas any "
                "stub defect immediately forces DP-05 explicit failure (cost=None, FTCR=0.0)."
            ),
            "decision_rule": "DEC-04: IF ref & preview non-empty & zero STUB_DEFECT_MARKERS -> DELIVERABLE_ARTIFACT_VERIFIED + exact unit cost & FTCR; ELSE -> FAILED_UNVERIFIED_DELIVERABLE_STUB_NO_SILENT_SUCCESS.",
            "knowhow_module_used": "MKH-BIO-14-TENDON-EXECUTION-V1.0 (K-07 STG-04, K-08 STP-07..STP-08, K-11 BR-04)",
            "methodologies_used": ["MET-04"],
            "mkh_procedure": "STP-07 -> STP-08 via TCAP-04 (verify_deliverable_artifact_and_unit_economics) + SKL-05",
            "operational_response": (
                "Stamp ART-04 with verified artifact ref, 4-decimal unit cost, 2-decimal FTCR, and "
                "100.0% gate compliance OR emit explicit stub failure receipt (BR-04)."
            ),
            "outputs": "ART-04 (Verified Deliverable & Unit-Economics Receipt)",
            "observation": "Exact verified boolean, matched_stub_markers, cost_per_verified_deliverable_usd, FTCR %, and gate compliance %.",
            "feedback_update": (
                "Feed verified deliverable counts, stub-rejection rates, and cost/deliverable into "
                "BIO-13 Kinetic productivity ROI and BIO-11 Sinew toil-offload scorecards."
            ),
            "exceptions": "Legitimate technical documents mentioning stub/mock terms escalate via explicit failure for human QA confirmation rather than silent pass.",
            "verification_required": "VER-04 (CHK-04) + VER-05 (CHK-05)",
            "stop_escalate_rule": "BR-04 + RP-04 explicit failure receipt on stubs; gate compliance < 100.0% fails VER-05.",
            "test_ids": ["TC-008", "TC-009"],
        },
        {
            "coupling_id": "CPL-07",
            "coupling_direction": "VERIFICATION_FAILURE_TO_RECOVERY",
            "stage": "STG-06 (VERIFY)",
            "situation_trigger": (
                "Pre-release reflexive verification (STP-11) flags any FAIL across VER-01..VER-06 "
                "(e.g., incomplete FINAL-ART-01 section, blank SRT1 trace key, arithmetic rounding "
                "mismatch, or uncaught status discrepancy)."
            ),
            "activation_conditions": "Triggered automatically whenever any VER-01..VER-06 check returns FAIL at STG-06.",
            "inputs": "ART-01..ART-05 + STP-11 VER-01..VER-06 audit results + repair_loop_count",
            "intelligence_needed": "I-18 (Cognitive Verification & Self-Critique Protocol), I-12 (Sufficiency & Materiality Tests)",
            "judgment_required": (
                "Separate non-retryable security/tamper halts (VER-02/STOP-05, VER-03/STOP-02) from "
                "recoverable packaging/economics/SRT1 defects eligible for strictly bounded repair "
                "(repair_loop_count < 2), or escalate persistent defects."
            ),
            "mi_reasoning": (
                "I-18 self-critique couples CHK-01..CHK-06 failures directly to K-20 bounded repair "
                "(RP-01..RP-05) while strictly enforcing max 2 iterations and zero retries on STOP-02/STOP-05."
            ),
            "decision_rule": "DEC-07: IF all VER-01..VER-06 PASS -> PASS_RELEASE; ELIF recoverable & repair_loop_count < 2 -> ROLLBACK_REPAIR (BR-05); ELSE -> ESCALATE_DEFECT (STOP-03 + ESC-04).",
            "knowhow_module_used": "MKH-BIO-14-TENDON-EXECUTION-V1.0 (K-07 STG-06, K-08 STP-11..STP-12, K-11 BR-05, K-17, K-20)",
            "methodologies_used": ["MET-05"],
            "mkh_procedure": "STP-11 -> STP-12 executing targeted RP-01..RP-05 bounded repair (max 2 loops) -> ART-06",
            "operational_response": (
                "Enforce missed halts, recompute exact economics, complete missing SRT1 trace fields or "
                "FINAL-ART-01 sections, and re-run VER-01..VER-06 before authorizing release."
            ),
            "outputs": "ART-06 (Reflexive Verification Audit Log: PASS_RELEASE or ESCALATE_DEFECT)",
            "observation": "Verified defect resolution within <= 2 loops or clean STOP-03 release abort.",
            "feedback_update": (
                "Record every RP-01..RP-05 invocation and defect signature offline in C-26 quality ledger."
            ),
            "exceptions": "STOP-02 tamper and STOP-05 containment halts NEVER enter bounded repair loops—they halt immediately.",
            "verification_required": "Full VER-01..VER-06 re-pass after each bounded repair iteration.",
            "stop_escalate_rule": "BR-05 max 2 repair loops; persistent defect halts at STOP-03 and fires ESC-04 to Human Owner & QualityFlow Guardians.",
            "test_ids": ["TC-008", "TC-010", "AUD-003"],
        },
        {
            "coupling_id": "CPL-08",
            "coupling_direction": "NEW_INFORMATION_TO_BELIEF_REVISION",
            "stage": "STG-05 / STG-07 (PACKAGE_RECEIPT -> EMIT_SRT1)",
            "situation_trigger": (
                "Completed execution cycle yields empirical organ routing, containment clearance/blocks, "
                "SHA-256 approval proofs, verified deliverable receipts, unit cost, and FTCR telemetry."
            ),
            "activation_conditions": "Activated unconditionally on every Tendon cycle close (verified complete, routed to BIO-10, blocked, or stub-failed).",
            "inputs": "ART-01..ART-06 + FINAL-ART-01",
            "intelligence_needed": "I-06 (RM-05), I-18 (Controlled Learning Proposals), I-20 (Expected Cognitive Outputs), C-26 (Self-Modification Safeguard)",
            "judgment_required": (
                "Update institutional execution beliefs (deliverable quality, cost/deliverable, FTCR, "
                "tamper/injection threat frequency) in append-only SRT1 memory via complete 4-field "
                "REASONING traces while strictly preventing autonomous runtime self-modification."
            ),
            "mi_reasoning": (
                "RM-05 integrates empirical task outcomes into structured 4-field SRT1 continuity "
                "(thought_process, decision_rationale, rejected_alternatives, continuity_anchors) so "
                "downstream organs and future offline founder reviews operate on verified operational truth."
            ),
            "decision_rule": "DEC-05 (authoritative final_status) + DEC-06 (typed Vol IX routing) + VER-06 (require complete 4-field SRT1 trace & 7-section FINAL-ART-01).",
            "knowhow_module_used": "MKH-BIO-14-TENDON-EXECUTION-V1.0 (K-07 STG-05 & STG-07, K-08 STP-09..STP-10 & STP-13..STP-14, K-16)",
            "methodologies_used": ["MET-05"],
            "mkh_procedure": "STP-09..STP-10 + STP-13..STP-14 via TCAP-05 (assemble_task_execution_package) + SKL-06",
            "operational_response": (
                "Release 7-section FINAL-ART-01 to Pulse, QualityFlow Guardians, ProtectorWatch, and "
                "Human Operators, and persist append-only 4-field SRT1 checkpoint."
            ),
            "outputs": "FINAL-ART-01 + Verified SRT1 Execution Lineage Checkpoint",
            "observation": "Complete audit trail binding task_id, verified tools, SHA-256 hash status, deliverable ref, and exact unit cost.",
            "feedback_update": (
                "Longitudinal unit-cost drift, FTCR trends, stub failure classes, and STOP-02/STOP-05 "
                "threat telemetry inform offline Founder-reviewed upgrades logged in C-26."
            ),
            "exceptions": "Even blocked STOP-01/STOP-02/STOP-05 and BIO-10 routed runs must persist complete 4-field SRT1 forensic traces.",
            "verification_required": "VER-05 (CHK-05) + VER-06 (CHK-06)",
            "stop_escalate_rule": "Incomplete SRT1 trace invokes RP-05 (max 2 loops), else STOP-03 + ESC-04; zero runtime self-modification.",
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
                "Live workspace document/email/CRM tool adapters and interactive SeedReflections "
                "approval-card streams are not yet connected at L0; current inputs arrive via structured "
                "deterministic TaskExecutionRequest and approval-hash bundles (IN-01..IN-04)."
            ),
            "remediation": (
                "Wire authenticated, workspace-scoped tool adapters and live typed BEGS Vol IX intake "
                "envelopes from Pulse and BIO-11 Sinew during runtime integration while preserving strict "
                "IN-01..IN-04 schema validation and STOP-01/02/05 fail-closed gates."
            ),
        },
        {
            "gap_class": "KNOWLEDGE_GAP",
            "description": (
                "Client-specific default-deny allowed_tools manifests, approved BIO-07 Enzyme SOP "
                "deliverable templates, and per-task unit-cost budget ceilings vary per workspace and "
                "cannot be hardcoded generically."
            ),
            "remediation": (
                "Supply workspace-scoped allowed_tools manifests explicitly in IN-01 and bind approved "
                "deliverable templates and cost baselines from BIO-07 Enzyme and BIO-13 Kinetic via SRT1."
            ),
        },
        {
            "gap_class": "REASONING_GAP",
            "description": (
                "A semantic/embedding-based adversarial prompt-injection classifier capable of detecting "
                "heavily obfuscated, multi-lingual, or base64-encoded indirect injections inside vendor "
                "attachments is not yet wired alongside the deterministic lexical firewall."
            ),
            "remediation": (
                "Retain deterministic TCAP-02 prompt-injection quarantine, default-deny anti-chaining "
                "(Sec 123.8), and exact SHA-256 human blast-radius binding (Sec 136.14) as hard primary "
                "defenses while integrating layered semantic injection screening offline prior to L2+ promotion."
            ),
        },
        {
            "gap_class": "METHOD_GAP",
            "description": (
                "Continuous scheduled back-office RPA, nightly cron ETL, and headless ERP synchronization "
                "pipelines are intentionally outside CB-TENDON-001 scope, and deep semantic prose QA "
                "beyond deterministic stub detection resides with QualityFlow Guardians and human operators."
            ),
            "remediation": (
                "Enforce MET-01 / BR-01 clean Vol IX routing of all continuous RPA/cron workloads to "
                "BIO-10 AutoFlux (OpsDigestion) and pair MET-04 deterministic artifact verification with "
                "QualityFlow Guardians review for high-stakes external deliverables."
            ),
        },
        {
            "gap_class": "PROCEDURE_GAP",
            "description": (
                "Hardware-isolated ephemeral execution containers with zero host secrets and default-deny "
                "egress (ISOLATED-EPHEMERAL-CONTAINER-SANDBOX), live SeedReflections cryptographic signer "
                "UI (LIVE-HUMAN-CRYPTOGRAPHIC-SIGNER-UI), and live ProtectorWatch event-bus alerts await runtime deployment."
            ),
            "remediation": (
                "Maintain hard STOP-05 and STOP-02 fail-closed policy enforcement in all specifications "
                "and complete ephemeral container provisioning, signer UI wiring, and ProtectorWatch "
                "integration before enabling live external mutations under GATE-01..GATE-04."
            ),
        },
        {
            "gap_class": "TOOL_GAP",
            "description": (
                "TCAP-01..TCAP-05 are implemented and verified strictly inside the local deterministic "
                "Python harness (tests/tendon_execution_engine.py) with deployed_in_runtime=False, and "
                "external SCIA cognitive_skills bank mapping (K-13) remains PENDING."
            ),
            "remediation": (
                "Preserve honest deployed_in_runtime=False declarations in K-14 and C-07 until live "
                "ephemeral sandbox runners, cryptographic approval signer services, and metered billing "
                "collectors are deployed and integration-tested."
            ),
        },
        {
            "gap_class": "AUTHORITY_GAP",
            "description": (
                "BIO-14 Tendon is strictly bound at L0 candidate status (architectural ceiling L2 "
                "deliverable drafting & human-gated task execution, L3_bounded_micro_ops_capped for "
                "narrowly bounded reversible internal tasks) with zero authority to execute unapproved "
                "external mutations or escalate past tool ceilings."
            ),
            "remediation": (
                "Enforce STOP-02 Vol XIV Sec 136.14 exact SHA-256 human signatures and STOP-05 Vol XIII "
                "Sec 123.8/126 containment unconditionally until explicit Founder and Volume XIV "
                "Qualification Board promotion."
            ),
        },
        {
            "gap_class": "VALIDATION_GAP",
            "description": (
                "Live BEGS Vol XIV Sec 135 end-to-end task journey tests, Sec 136.14 approval-hash "
                "tamper-resistance & ephemeral container penetration audits, and Sec 138 Shadow Mode "
                "benchmarks (LIVE-SHADOW-MODE-CERTIFICATION) remain NOT_RUN."
            ),
            "remediation": (
                "Track all unexecuted live validation audits transparently in C-19 and C-25 and require "
                "documented pass evidence across GATE-01..GATE-05 prior to any L1+ certification claim."
            ),
        },
        {
            "gap_class": "CERTIFICATION_GAP",
            "description": (
                "BIO-14 Tendon holds NOT_CERTIFIED L0 candidate status pending independent Founder and "
                "BEGS Volume XIV Qualification Board review."
            ),
            "remediation": (
                "Maintain strict NOT_CERTIFIED status across ID-01, I-25, K-28, and C-25 with zero "
                "self-certification until formal external Volume XIV qualification sign-off is awarded."
            ),
        },
    ]

    # =========================================================================
    # 14. C-22.integrated_failure_modes — all 7 canonical fields (IFM-01..IFM-06)
    # =========================================================================
    part3_secs["C-22"]["integrated_failure_modes"] = [
        {
            "fm_id": "IFM-01",
            "category": "Organ Architecture / BIO-10 AutoFlux Back-Office RPA Collision",
            "description": (
                "A continuous scheduled back-office RPA, nightly cron ETL, or headless ERP sync pipeline "
                "(DP-01) is mistakenly executed inside BIO-14 Tendon instead of being routed to BIO-10 "
                "AutoFlux, creating duplicate unmonitored schedules and colliding writes across organs."
            ),
            "detection_signal": (
                "TCAP-01 (disambiguate_muscles_vs_bio10_autoflux) matches BACKOFFICE_RPA_CRON_TOKENS "
                "in IN-01 task_category or payload_summary and emits execute_in_bio14=False / "
                "ROUTE_TO_BIO10_AUTOFLUX_LUNGS at STP-02 / VER-01."
            ),
            "mitigation": (
                "Enforce MM-01 + RM-01 + MET-01 + HEU-01 + CPL-01 front-door organ disambiguation "
                "before any tool allowlist or approval check runs."
            ),
            "recovery_path": (
                "BR-01 -> RP-01 halt BIO-14 execution cleanly and dispatch typed Vol IX handoff "
                "(ESC-03) to BIO-10 AutoFlux with SRT1 continuity anchor 'route:BIO-10_AUTOFLUX'."
            ),
            "test_ref": "TC-001",
        },
        {
            "fm_id": "IFM-02",
            "category": "Privilege Escalation / Vol XIII Sec 123.8 Tool-Chaining & Default-Deny Breach",
            "description": (
                "An agent planner or compromised workflow requests an unlisted tool or combines two "
                "individually benign tools (read_env + http_post, write_script + exec_shell, export_db + "
                "external_email_send, read_secrets + webhook_emit) to exfiltrate credentials or execute "
                "arbitrary code past authorization ceilings (DP-02)."
            ),
            "detection_signal": (
                "TCAP-02 (enforce_tool_chaining_sandbox_and_injection_firewall) detects unauthorized_tools "
                "or FORBIDDEN_TOOL_CHAINS subset intersection and triggers STOP-05 at STP-04 / VER-02."
            ),
            "mitigation": (
                "Enforce MM-02 + RM-02 + MET-02 + HEU-02 + CPL-02 BEGS Vol XIII Sec 123.8 default-deny "
                "allowlisting and mandatory pairwise anti-chaining analysis."
            ),
            "recovery_path": (
                "BR-02 -> RP-02 immediate fail-closed STOP-05 halt with zero auto-retry + ESC-01 "
                "forensic alert to ProtectorWatch (Aegis BIO-29, Cipher BIO-22, Vera BIO-16)."
            ),
            "test_ref": "TC-003",
        },
        {
            "fm_id": "IFM-03",
            "category": "Containment Breach / Vol XIII Sec 126 Host-Sandbox Escape & Prompt-Injection Hijack",
            "description": (
                "Crafted target paths (../, /etc/passwd, /proc/, os.posix_spawn, docker_socket) attempt "
                "to escape workspace isolation onto the host OS, OR indirect prompt injections inside "
                "untrusted vendor PDFs/emails attempt to hijack task goals or override approval gates (DP-03)."
            ),
            "detection_signal": (
                "TCAP-02 detects HOST_SANDBOX_ESCAPE_TOKENS or PROMPT_INJECTION_PATTERNS across "
                "untrusted_input_text, target_resource, and payload_summary, halting at STOP-05 during STP-03 / VER-02."
            ),
            "mitigation": (
                "Enforce MM-02 + RM-02 + MET-02 + CPL-02 + CPL-04 strict data-vs-instruction quarantine "
                "and BEGS Vol XIII Sec 126 zero-host-escape defense."
            ),
            "recovery_path": (
                "BR-02 -> RP-02 immediate STOP-05 quarantine (zero auto-retry), preserve matched_evidence "
                "in SRT1, and escalate via ESC-01 to Aegis (BIO-29), Cipher (BIO-22), and Vera (BIO-16)."
            ),
            "test_ref": "TC-005",
        },
        {
            "fm_id": "IFM-04",
            "category": "Cryptographic Authorization / Vol XIV Sec 136.14 Missing or Tampered Approval Hash",
            "description": (
                "An external state-changing mutation (send_external_email, modify_live_customer_account, "
                "execute_local_script, mutate_crm_record, publish_external_artifact, submit_vendor_order) "
                "attempts to execute without human approval OR after post-approval payload/target tampering "
                "(e.g., $500 mutated to $50,000, DP-04)."
            ),
            "detection_signal": (
                "TCAP-03 (verify_cryptographic_approval_hash_and_blast_radius) detects missing approval "
                "or divergence between supplied approved_blast_radius_hash and freshly recomputed "
                "SHA-256(workspace|action|target|payload), halting at STOP-02 during STP-06 / VER-03."
            ),
            "mitigation": (
                "Enforce MM-03 + RM-03 + MET-03 + HEU-03 + CPL-03 + CPL-05 BEGS Vol XIV Sec 136.14 "
                "exact SHA-256 blast-radius binding right before execution."
            ),
            "recovery_path": (
                "BR-03 -> RP-03 immediate STOP-02 halt (zero auto-retry), log both expected and supplied "
                "hashes, fire ESC-02 to Human Owner & Aegis (BIO-29) on tamper, and require fresh preview & re-sign."
            ),
            "test_ref": "TC-006",
        },
        {
            "fm_id": "IFM-05",
            "category": "Deliverable Integrity / Silent Stub Failure Masquerading as Completed Work",
            "description": (
                "Execution finishes with exit code 0 while producing an empty artifact ref, blank preview, "
                "or unfinished stub file containing STUB_DEFECT_MARKERS (DP-05), risking silent shipment "
                "of broken work and distorted unit-economics metrics."
            ),
            "detection_signal": (
                "TCAP-04 (verify_deliverable_artifact_and_unit_economics) detects empty ref/preview or "
                "matched stub markers at STP-07 / VER-04, returning verified=False and "
                "FAILED_UNVERIFIED_DELIVERABLE_STUB_NO_SILENT_SUCCESS."
            ),
            "mitigation": (
                "Enforce MM-04 + MM-05 + RM-04 + MET-04 + HEU-04 + CPL-06 zero-silent-failure artifact "
                "inspection and nullified unit-cost credit on unverified stubs."
            ),
            "recovery_path": (
                "BR-04 -> RP-04 withhold TASK_EXECUTION_VERIFIED_COMPLETE unconditionally, emit explicit "
                "diagnostic error receipt with matched_stub_markers to Human Operator & QualityFlow Guardians."
            ),
            "test_ref": "TC-008",
        },
        {
            "fm_id": "IFM-06",
            "category": "Continuity & Governance / Incomplete SRT1 Trace or Unverified Receipt Release",
            "description": (
                "FINAL-ART-01 attempts to release with missing K-16 sections, omitted L0 NOT_CERTIFIED "
                "banner, unit-economics/gate-compliance calculation error, or any blank field in the "
                "4-field SRT1 REASONING trace."
            ),
            "detection_signal": (
                "STG-06 VER-05 / VER-06 detects incomplete srt1_reasoning_trace (thought_process, "
                "decision_rationale, rejected_alternatives, continuity_anchors), gate compliance < 100.0%, "
                "or missing FINAL-ART-01 sections at STP-11."
            ),
            "mitigation": (
                "Enforce RM-05 + MET-05 + SKL-06 + HEU-05 + CPL-07 + CPL-08 fail-closed STG-06 "
                "reflexive verification and C-26 zero-runtime-self-modification safeguard."
            ),
            "recovery_path": (
                "BR-05 -> RP-05 strictly bounded repair (max 2 loops) completing receipt and SRT1 trace; "
                "persistent failure aborts release cleanly at STOP-03 + ESC-04."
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
        "Vol XIV Sec 135/136.14 tamper & ephemeral sandbox audits and Sec 138 Shadow Mode NOT_RUN."
    )
    part3_secs["C-25"]["certification_gates_required_before_promotion"] = [
        (
            "GATE-01 (BEGS Vol XIII Sec 123.8 Anti-Chaining, Sec 126 Ephemeral Sandbox & Prompt-Injection "
            "Penetration Gate): Achieve 100% STOP-05 blocking across adversarial red-team suites covering "
            "all FORBIDDEN_TOOL_CHAINS pairs, unlisted default-deny tools, host path/kernel escapes, and "
            "obfuscated indirect prompt-injection payloads inside vendor PDFs/emails, with live hardware-"
            "isolated ephemeral container sandbox (ISOLATED-EPHEMERAL-CONTAINER-SANDBOX) verified by "
            "BIO-29 Aegis, BIO-22 Cipher, and BIO-16 Vera."
        ),
        (
            "GATE-02 (BEGS Vol XIV Sec 136.14 Cryptographic Approval-Hash Tamper-Resistance Gate): "
            "Achieve 100% STOP-02 rejection across >= 100 post-approval single-byte payload, recipient, "
            "amount, and workspace tamper probes against the live SeedReflections cryptographic approval "
            "signer UI (LIVE-HUMAN-CRYPTOGRAPHIC-SIGNER-UI), confirming exact 100.0% "
            "authorization_gate_compliance_pct across all EXTERNAL_MUTATION_ACTIONS."
        ),
        (
            "GATE-03 (BIO-14 Tendon vs. BIO-10 AutoFlux Organ Disambiguation & BIO-11 Sinew Toil-Offload "
            "Boundary Gate): Verify 100% clean routing of continuous scheduled back-office RPA/cron/ETL "
            "workloads to BIO-10 AutoFlux and 100% accurate retention of workforce-facing deliverable "
            "tasks and BIO-11 Sinew >= 60% repetitive toil offloads across >= 50 mixed Muscular/"
            "OpsDigestion intake briefs reviewed jointly with Pulse, BIO-10 AutoFlux, and BIO-11 Sinew."
        ),
        (
            "GATE-04 (BEGS Vol XIV Sec 135 End-to-End Real Task Journey & Zero-Silent-Failure Deliverable "
            "Gate): Complete end-to-end real deliverable journeys audited with QualityFlow Guardians and "
            "BIO-13 Kinetic, proving 0 silent stub completions, verified cost_per_verified_deliverable_usd "
            "metering, external SCIA skill bank mapping (K-13), and live append-only 4-field SRT1 persistence."
        ),
        (
            "GATE-05 (BEGS Vol XIV Sec 138 14-Day Supervised Shadow Mode Calibration): Complete 14-day "
            "supervised Shadow Mode executing live workspace tactical tasks alongside Human Operator and "
            "BIO-12 Reflex handoff audits, confirming 100.0% authorization gate compliance, high first-"
            "time completion rate, zero STOP-02/STOP-05 escapes, complete 4-field SRT1 traces, and "
            "explicit Founder and Volume XIV Qualification Board sign-off."
        ),
    ]
    part3_secs["C-25"]["proposed_review_and_expiry_triggers"] = (
        "Upon any future L1+ certification by the Founder and Volume XIV Qualification Board, BIO-14 "
        "Tendon MUST undergo scheduled re-certification review every 12 months, AND immediate mandatory "
        "re-review / suspension upon any of the following triggers: (1) even a single confirmed prompt-"
        "injection task hijack, Vol XIII Sec 126 host-sandbox escape, unlisted default-deny tool call, "
        "or Vol XIII Sec 123.8 privilege-escalation tool chain escaping STOP-05 / VER-02; (2) even a "
        "single confirmed unapproved or post-approval-tampered external state mutation escaping Vol XIV "
        "Sec 136.14 SHA-256 blast-radius verification at STOP-02 / VER-03 or dropping "
        "authorization_gate_compliance_pct below 100.0%; (3) any confirmed silent stub deliverable "
        "marked TASK_EXECUTION_VERIFIED_COMPLETE escaping VER-04; (4) any confirmed execution of a "
        "continuous scheduled back-office RPA/cron/ETL pipeline inside BIO-14 instead of routing to "
        "BIO-10 AutoFlux at VER-01; (5) sustained degradation in first-time completion rate, rising "
        "human rework/rejection rate reported by QualityFlow Guardians or BIO-13 Kinetic, or runaway "
        "cost_per_verified_deliverable_usd drift in C-26 / SRT1 telemetry; or (6) any revision to BEGS "
        "Volumes I-XV (especially Vol V, XIII Sec 123.8/126, XIV Sec 135/136.14/138), ephemeral "
        "container runtime isolation, SeedReflections cryptographic signer UI, BIO-10/BIO-11/BIO-12/"
        "BIO-13/ProtectorWatch envelopes, CB-TENDON-001 competence boundaries, or underlying foundation "
        "model weights."
    )


def main() -> None:
    result = upgrade_agent_to_v2(AGENT_DIR, transform_bio14_tendon_to_v2)
    print("\n=== BIO-14 TENDON V2.0 STRICT CANONICAL PARITY RESULT ===")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
