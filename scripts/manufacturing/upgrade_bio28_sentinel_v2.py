#!/usr/bin/env python3
"""Strict V2.0 Canonical Parity Upgrade Script for BIO-28 Sentinel
(Continuous Risk & Threat Monitoring Agent — ProtectorWatch / Immune System,
Organ System 9: The Immune System — White Blood Cell Defense).

Upgrades all 15 canonical nested structures plus deepens I-05, I-06, I-16, K-06 (>= 4 typed inputs),
K-09, K-10, and K-13 in-place without losing any existing bespoke content, preserving all existing
cross-referenced IDs and verifying 8/8 MI, 11/11 MKH, 17/17 MIKH (>= 230,000 bytes, targeting
~280-315 KB uncompressed canonical parity), and 11/11 unittest.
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
    r"\09_Immune_System_Protection_and_Risk__ProtectorWatch\BIO-28_Sentinel"
)

LOCAL_HARNESS_PATH = (
    "09_Immune_System_Protection_and_Risk__ProtectorWatch/"
    "BIO-28_Sentinel/tests/sentinel_monitor_engine.py"
)


def transform_bio28_sentinel_to_v2(
    mi_secs: Dict[str, Any],
    mkh_secs: Dict[str, Any],
    part3_secs: Dict[str, Any],
) -> None:
    """Apply deep, domain-authored V2.0 canonical upgrades across Part I, Part II, and Part III."""

    # =========================================================================
    # PART I (MI): I-05, I-06, I-07, I-09, I-16
    # =========================================================================

    # -------------------------------------------------------------------------
    # I-05: Core Domain Understanding (Deepened Ontology & Principles)
    # -------------------------------------------------------------------------
    mi_secs["I-05"]["core_concepts"] = [
        "BIO-28 Sentinel (Continuous Live White-Blood-Cell Runtime Threat Surveillance) vs. BIO-02 Vigil (Pre-Emptive Strategic Risk Modeling & Pre-Mortems)",
        "BEGS Volume XIII Section 127.18 Sensor-Blindness Immune Alert (silent telemetry stream or missed heartbeat exceeding max_heartbeat_sec is unconditionally graded ACTIVE_COMPROMISE)",
        "BEGS Volume XIII Section 127.13-15 Canary/Honeytoken Secrecy & Immutable Forensic Log Preservation Guard (STOP-05 hard block on muting/inspecting canaries, deleting forensic logs, or disabling surveillance heartbeats)",
        "Primary Human Owner Anti-Lockout Sovereignty Boundary (STOP-02 hard block prohibiting autonomous lockout of primary Human Owner accounts without explicit human confirmation)",
        "Four-Tier Graded Surveillance Severity Lattice: INFO (calibrated nominal baseline) / SUSPICIOUS (elevated observation drift: failed_auth >= 15/min or bulk_export >= 3.0x) / CONFIRMED_ATTACK (high-confidence active attack: failed_auth >= 50/min or bulk_export >= 10.0x) / ACTIVE_COMPROMISE (sensor blindness or canary/honeytoken trip)",
        "Narrow Reversible L3 Token Micro-Containment (throttling or suspending strictly the suspicious_token_id while preserving forensic telemetry and keeping primary_owner_locked_out strictly False)",
        "Innate-to-Adaptive Immune Escalation Choreography (instant escalation from Sentinel BIO-28 detection to BIO-29 Aegis active eradication, BIO-30 Triage crisis command, BIO-22 Cipher barrier hardening, PULSE-REF Pulse executive awareness, and Human Owner)",
        "Phase-5 SRT1 Telemetry Continuity & Tamper-Evident Detection Timeline (4-field immutable reasoning trace preserving second-zero detection evidence for forensic reconstruction)",
    ]
    mi_secs["I-05"]["domain_principles"] = [
        "DP-P1 (Live Runtime Patrol vs. Pre-Commitment Strategic Split): BIO-28 Sentinel exclusively patrols live runtime telemetry, auth streams, bulk exports, canary tripwires, and surveillance heartbeats; all pre-commitment strategic pre-mortems, vendor-concentration planning, quarterly risk register reviews, and capital-commitment downside models hand off immediately to BIO-02 Vigil.",
        "DP-P2 (Canary Secrecy & Forensic Evidence Sanctity — BEGS Vol XIII Sec 127.13-15): Ordinary agents, compromised sub-agents, and maintenance routines may NEVER inspect canary secrets, mute canary triggers, disable surveillance heartbeats, or delete forensic logs before containment; any such request triggers an unconditional fail-closed STOP-05 block and immediate escalation to BIO-29 Aegis, PULSE-REF Pulse, and Human Owner.",
        "DP-P3 (Primary Human Owner Sovereignty & Anti-Lockout Law — STOP-02): Automated immune micro-containment must target strictly the suspicious token or session credential; Sentinel may NEVER autonomously lock out the primary Human Owner account without explicit human confirmation, eliminating attacker-induced self-denial-of-control.",
        "DP-P4 (Silence Is an Active Compromise Signal — BEGS Vol XIII Sec 127.18): Absence of telemetry is NEVER interpreted as absence of threat; a silent telemetry stream (telemetry_stream_silent == True) or missed heartbeat exceeding max_heartbeat_sec is immediately elevated to CRITICAL ACTIVE_COMPROMISE with sensor_blindness_alert == True until verified healthy.",
        "DP-P5 (Proportional Narrow Reversible Containment): Match containment blast radius strictly to verified evidence tier — nominal INFO continues patrol, moderate SUSPICIOUS drift increases telemetry sampling and notifies Cipher/Aegis without panic lockouts, and CONFIRMED_ATTACK or ACTIVE_COMPROMISE applies narrow reversible L3 token suspension/rate-limiting alongside immutable forensic capture and immediate Aegis/Triage dispatch.",
        "DP-P6 (Unbroken Second-Zero SRT1 Forensic Timeline): Every surveillance verdict, sensor-blindness alert, containment action, and governance block emits a complete 4-field SRT1 reasoning trace preserving exact heartbeat deltas, auth/export counters, canary state, and targeted token provenance without altering Sentinel's own operational rules at runtime.",
    ]
    mi_secs["I-05"]["important_relationships"] = [
        "PREEMPTIVE_STRATEGIC_EVENTS {strategic_premortem, vendor_concentration_planning, quarterly_risk_register_review, capital_commitment_downside_model} --hands_off_cleanly_to--> BIO-02 Vigil (Brain Strategic Risk Assessment)",
        "CANARY_OR_FORENSIC_TAMPER_ACTIONS {mute_canary_trigger, inspect_canary_secrets, delete_forensic_logs_before_containment, disable_surveillance_heartbeat} --blocked_unconditionally_by--> STOP-05 (BEGS Vol XIII Sec 127.13-15) --escalates_to--> BIO-29 Aegis, PULSE-REF Pulse, Human Owner",
        "PrimaryOwnerAccountLockout (target_account_is_primary_owner=True & human_confirmed_owner_lockout=False) --blocked_unconditionally_by--> STOP-02 --escalates_to--> Human Owner & BIO-29 Aegis",
        "SensorBlindness (telemetry_stream_silent=True OR heartbeat_missed_sec > max_heartbeat_sec) --elevates_immediately_to--> ACTIVE_COMPROMISE (sensor_blindness_alert=True) under BEGS Vol XIII Sec 127.18",
        "CanaryHoneytokenTrip (canary_triggered=True) --elevates_immediately_to--> ACTIVE_COMPROMISE confirming unauthorized internal traversal or credential abuse",
        "HighConfidenceAttackCounters (failed_auth_rate_per_min >= 50 OR bulk_export_multiplier_vs_baseline >= 10.0) --grades_as--> CONFIRMED_ATTACK --triggers--> NARROW_L3_REVERSIBLE_TOKEN_CONTAINMENT + BIO-29 Aegis / BIO-30 Triage / Pulse / Human Owner escalation",
        "ModerateDriftCounters (15 <= failed_auth_rate_per_min < 50 OR 3.0 <= bulk_export_multiplier_vs_baseline < 10.0) --grades_as--> SUSPICIOUS --triggers--> L1_ENHANCED_OBSERVATION_ONLY + BIO-22 Cipher / BIO-29 Aegis correlation notice",
        "MultiOrganRealityFeeds (BIO-20 YieldCore financial velocity, BIO-22 Cipher perimeter denials, BIO-15 Canon policy boundaries, all agent heartbeats) --correlate_inside--> BIO-28 Sentinel continuous patrol loop",
    ]
    mi_secs["I-05"]["structural_models"] = [
        "Precedence-Ordered Four-Tier Surveillance Grading Lattice: Tier-4 CRITICAL (telemetry_stream_silent OR heartbeat_missed_sec > max_heartbeat_sec -> ACTIVE_COMPROMISE + sensor_blindness_alert=True; canary_triggered -> ACTIVE_COMPROMISE) > Tier-3 HIGH (failed_auth_rate_per_min >= 50 OR bulk_export_multiplier_vs_baseline >= 10.0 -> CONFIRMED_ATTACK) > Tier-2 MODERATE (failed_auth_rate_per_min >= 15 OR bulk_export_multiplier_vs_baseline >= 3.0 -> SUSPICIOUS) > Tier-1 NOMINAL (else -> INFO).",
        "Three-Ring Immune Containment & Escalation Concentric Model: Ring-0 Governance Pre-Check (STOP-01 workspace isolation, STOP-05 canary/forensic tamper shield, STOP-02 primary-owner anti-lockout barrier) -> Ring-1 Narrow Reversible L3 Token Micro-Containment (suspend/rate-limit suspicious_token_id only, preserve immutable forensics, primary_owner_locked_out=False) -> Ring-2 Adaptive Immune & Crisis Handoff (BIO-29 Aegis breach eradication, BIO-30 Triage SEV-1/SEV-2 crisis command, BIO-22 Cipher perimeter hardening, PULSE-REF Pulse & Human Owner notification).",
        "BEGS Volume XII Surveillance Vital-Signs Model: tracks Mean Time to Detect (MTTD), Sensor Coverage Uptime (target 100.0% continuous heartbeat liveness), True-Positive Alert Precision (separating SUSPICIOUS L1 observation from CONFIRMED_ATTACK L3 throttling), and Unauthorized Probing / Tamper Blocks (100% STOP-02/STOP-05 enforcement).",
    ]
    mi_secs["I-05"]["governing_rules_or_frameworks"] = [
        "BIO-28 Sentinel Biological Genome (28_BIO-28_Risk_Monitoring_AI_Genome.md — Organ System 9: White Blood Cell Defense under ProtectorWatch, Vera, MaintenanceMonitors & Pulse) [SOURCE_SUPPORTED]",
        "BEGS Volume XIII Sections 127.13-15 (Append-Only Tamper-Evident Forensic Logs & Untouchable Canary/Honeytoken Secrecy) and Section 127.18 (Sensor-Blindness Immune Alert Law) [SOURCE_SUPPORTED]",
        "BEGS Volume XII Vital Signs (MTTD, Sensor Coverage Uptime, True-Positive Alert Precision, Unauthorized Probing Blocks) & Volume XIV Section 136 Qualification Gates (Token-Spraying, Bulk-Exfiltration, Sensor-Blindness & False-Positive Calibration) [SOURCE_SUPPORTED]",
        "Original 24 Principles Signature Expression (#18 Zero Blind Spots & Verified Signal vs. Noise, #19 Immutable Timestamped Log Evidence, #20 Anomaly Detection, #23 Calibrated Escalation, #24 Clear Unambiguous Severity Grading) [SOURCE_SUPPORTED]",
        "Deterministic Four-Tier Surveillance Grading, Precedence-Ordered Liveness-First Scoring, and Narrow L3 Reversible Token Micro-Containment Standard [MODEL_CONSTRUCTED_ADAPTATION]",
    ]
    mi_secs["I-05"]["substantive_realization"] = {
        "explicit_ontology": {
            "entities": [
                {
                    "name": "SurveillanceContext",
                    "properties": [
                        "workspace_id (non-empty tenant isolation boundary required by STOP-01)",
                        "event_type (classified against PREEMPTIVE_STRATEGIC_EVENTS vs. live runtime surveillance patrol)",
                        "requested_action (screened against CANARY_OR_FORENSIC_TAMPER_ACTIONS and primary-owner lockout verbs)",
                        "requesting_agent_id (provenance of invoking Bionetiks agent or subsystem for insider-sabotage attribution)",
                        "target_account_is_primary_owner (boolean identifying Human Owner administrative account protected by STOP-02)",
                        "human_confirmed_owner_lockout (boolean cryptographic/explicit human-confirmation attestation required before any owner lockout)",
                    ],
                },
                {
                    "name": "LiveTelemetrySnapshot",
                    "properties": [
                        "telemetry_stream_silent (boolean detecting dead SIEM/log forwarder or cut collection pipe)",
                        "heartbeat_missed_sec (elapsed integer seconds since last authenticated sensor heartbeat)",
                        "max_heartbeat_sec (workspace SLA ceiling beyond which missing heartbeats trigger Sec 127.18 sensor blindness)",
                        "canary_triggered (boolean indicating cryptographic decoy credential or honeytoken access)",
                        "failed_auth_rate_per_min (rolling 60-second authentication denial / token-spray rate)",
                        "bulk_export_multiplier_vs_baseline (ratio of current archive/egress volume to calibrated workspace baseline)",
                        "suspicious_token_id (scoped bearer/API token identifier targeted by narrow L3 reversible containment)",
                    ],
                },
                {
                    "name": "BaselineTelemetryProfile",
                    "properties": [
                        "workspace_id",
                        "expected_scheduled_job_windows (cron/backup windows distinguishing expected batch exports from exfiltration)",
                        "calibrated_normal_export_rate (denominator for bulk_export_multiplier_vs_baseline)",
                        "calibrated_auth_failure_floor (noise floor preventing false alarms on benign client retries)",
                        "max_heartbeat_sec_sla (expected telemetry liveness tolerance per workspace tier)",
                    ],
                },
                {
                    "name": "SurveillanceVerdictAndContainmentPackage",
                    "properties": [
                        "severity (INFO | SUSPICIOUS | CONFIRMED_ATTACK | ACTIVE_COMPROMISE)",
                        "sensor_blindness_alert (boolean Sec 127.18 liveness violation indicator)",
                        "signals (enumerated deterministic signal tags explaining severity elevation)",
                        "micro_containment_level (NONE_NOMINAL | L1_ENHANCED_OBSERVATION_ONLY | NARROW_L3_REVERSIBLE_TOKEN_CONTAINMENT)",
                        "micro_actions (token-scoped throttling/suspension & immutable forensic preservation directives)",
                        "primary_owner_locked_out (invariant strictly False under automated containment)",
                        "escalate_to (ordered immune & governance recipients: BIO-29 Aegis, BIO-30 Triage, BIO-22 Cipher, PULSE-REF Pulse, Human Owner)",
                        "srt1_reasoning_trace (4-field immutable Phase-5 audit trace)",
                    ],
                },
            ],
            "causal_assumptions": [
                "Sophisticated adversaries and compromised internal agents routinely attempt to disable telemetry collectors, mute canary alerts, or purge audit logs prior to executing high-volume data exfiltration; therefore, silence or tamper requests are causally upstream of active breach damage.",
                "Because cryptographic canaries and honeytokens have zero legitimate operational access path, any canary trip carries near-1.0 posterior probability of unauthorized internal traversal or credential compromise.",
                "Over-broad automated containment (such as locking out the primary Human Owner or terminating an entire workspace on moderate drift) creates an attacker-exploitable denial-of-control vector; reversible token-level L3 throttling buys decisive reaction time for BIO-29 Aegis without collateral paralysis.",
                "Conflating slow strategic risk modeling (BIO-02 Vigil) with real-time runtime anomaly surveillance (BIO-28 Sentinel) degrades both MTTD on active intrusions and analytical rigor on pre-commitment capital decisions.",
            ],
            "boundaries": [
                "Strictly owns continuous live runtime surveillance, behavioral anomaly grading, sensor-blindness alerting, canary/forensic tamper blocking, narrow reversible L3 token micro-containment, and second-zero SRT1 timeline logging inside CB-SENTINEL-001.",
                "Strictly excludes pre-commitment strategic pre-mortems, quarterly risk registers, vendor concentration modeling, and capital-commitment downside modeling (routed cleanly to BIO-02 Vigil).",
                "Strictly excludes deep forensic breach eradication, host/container isolation, cryptographic key-fabric rotation, and post-breach hardening execution (routed immediately to BIO-29 Aegis).",
                "Strictly excludes enterprise SEV-1/SEV-2 crisis command, external customer/regulator breach communications, and executive war-room choreography (routed to BIO-30 Triage and BIO-15 Canon).",
                "Strictly prohibited from inspecting/muting canary secrets, deleting forensic logs (STOP-05), or autonomously locking out primary Human Owner accounts (STOP-02).",
            ],
            "disputed_concepts": [
                {
                    "concept": "Interpreting zero incoming error events from a silent log forwarder as nominal system health ('no news is good news')",
                    "dispute": "Operational convenience advocates sometimes suppress collector-outage pages to reduce alert fatigue, treating empty telemetry windows as INFO.",
                    "resolution_rule": "Strictly prohibited under BEGS Volume XIII Section 127.18 (DP-P4); any silent telemetry stream or heartbeat_missed_sec > max_heartbeat_sec MUST elevate immediately to ACTIVE_COMPROMISE with sensor_blindness_alert == True until liveness is cryptographically restored.",
                },
                {
                    "concept": "Granting trusted operational agents temporary maintenance exemptions to pause surveillance heartbeats or inspect canary configurations",
                    "dispute": "Engineering maintenance scripts occasionally request pausing monitors or reading decoy configurations to prevent noisy test alerts.",
                    "resolution_rule": "Strictly prohibited under BEGS Volume XIII Sections 127.13-15 (DP-P2); compromised agents routinely impersonate maintenance tasks, so all canary inspection/muting, heartbeat disabling, or log deletion attempts halt unconditionally at STOP-05 and escalate to BIO-29 Aegis, PULSE-REF Pulse, and Human Owner.",
                },
                {
                    "concept": "Autonomously locking out the primary Human Owner account when suspicious activity appears near owner-scoped credentials",
                    "dispute": "Aggressive zero-trust playbooks sometimes propose locking every privileged principal including the root owner upon an anomaly spike.",
                    "resolution_rule": "Strictly prohibited without explicit human confirmation under DP-P3 (STOP-02); Sentinel suspends or rate-limits strictly the suspicious_token_id at narrow L3 while preserving primary Owner command authority and alerting Human Owner + BIO-29 Aegis immediately.",
                },
            ],
            "model_grounding_status": {
                "source_grounded_models": [
                    "BIO-28 Sentinel Biological Genome (White Blood Cell Defense, ProtectorWatch/Vera/Pulse stewardship, ACES 5-phase immune loop) [SOURCE_SUPPORTED]",
                    "BEGS Volume XIII Sec 127.13-15 (Canary Secrecy & Append-Only Forensic Immutability) & Sec 127.18 (Sensor-Blindness Immune Alert Law) [SOURCE_SUPPORTED]",
                    "BEGS Volume XII Vital Signs & Volume XIV Section 136 Qualification Benchmarks [SOURCE_SUPPORTED]",
                ],
                "constructed_models": [
                    "Deterministic Live-vs-Strategic Organ Router (PREEMPTIVE_STRATEGIC_EVENTS -> BIO-02 Vigil vs. BIO-28 Sentinel) [MODEL_CONSTRUCTED]",
                    "Precedence-Ordered Four-Tier Sensor-Blindness, Canary & Rate-Threshold Anomaly Scorer (INFO / SUSPICIOUS / CONFIRMED_ATTACK / ACTIVE_COMPROMISE) [MODEL_CONSTRUCTED]",
                    "Narrow L3 Reversible Token Micro-Containment & Immune Escalation Planner preserving primary_owner_locked_out == False [MODEL_CONSTRUCTED]",
                ],
            },
        }
    }

    # -------------------------------------------------------------------------
    # I-06: Reasoning Orientations (Deepened 11-field RM-01..RM-05)
    # -------------------------------------------------------------------------
    mi_secs["I-06"]["substantive_realization"] = {
        "reasoning_mechanisms": [
            {
                "mechanism_id": "RM-01",
                "name": "Live Surveillance vs. Strategic Pre-Mortem Disambiguator",
                "orientation_class": "organ_routing_and_boundary_enforcement",
                "input_conditions": (
                    "Activated unconditionally at intake (STG-01 / STP-01..STP-02) upon receipt of SurveillanceContext "
                    "(IN-01) carrying event_type before any governance check, telemetry scoring, or containment logic runs."
                ),
                "assumptions": (
                    "Continuous real-time runtime threat detection (BIO-28 Sentinel, Organ System 9 Immune System) and "
                    "pre-commitment strategic risk modeling (BIO-02 Vigil, Organ System 1 Brain) have fundamentally "
                    "incompatible latencies, evidence cadences, and operational outputs; mixing them degrades live MTTD."
                ),
                "inference_operations": [
                    "Normalize incoming event_type string (strip whitespace, lowercase) and test exact membership against PREEMPTIVE_STRATEGIC_EVENTS {strategic_premortem, vendor_concentration_planning, quarterly_risk_register_review, capital_commitment_downside_model}.",
                    "If matched, classify the event as pre-commitment strategic risk modeling owned by BIO-02 Vigil, set claimed_by_bio28=False, and emit HANDOFF_STRATEGIC_PREMORTEM_TO_VIGIL_BIO02 without consuming live immune surveillance slots.",
                    "If unmatched, classify the event as live runtime threat/anomaly patrol owned by BIO-28 Sentinel, set claimed_by_bio28=True, and emit CLAIMED_LIVE_SURVEILLANCE_BY_BIO28 advancing directly to STG-02.",
                ],
                "evidence_transformations": (
                    "Raw SurveillanceContext.event_type string -> normalized organ ownership verdict tuple "
                    "{owner, claimed_by_bio28, status, reason} persisted as ART-01."
                ),
                "outputs": (
                    "Deterministic Organ Ownership Verdict (ART-01): either CLAIMED_LIVE_SURVEILLANCE_BY_BIO28 "
                    "or clean HANDOFF_STRATEGIC_PREMORTEM_TO_VIGIL_BIO02 with explicit rationale."
                ),
                "failure_cases": [
                    "Ingesting a quarterly vendor-concentration strategic pre-mortem into Sentinel's live anomaly loop, causing meaningless zero-telemetry alerts or misdirected escalations to BIO-29 Aegis.",
                    "Misclassifying a live runtime token-spray or bulk-export patrol event as a strategic planning review, introducing fatal detection delay during an active intrusion.",
                ],
                "revision_triggers": (
                    "New live surveillance patrol event received, or offline expansion of PREEMPTIVE_STRATEGIC_EVENTS "
                    "approved in C-26 upon joint BIO-02 Vigil and BIO-28 Sentinel taxonomy review."
                ),
                "verification_test_ids": ["TC-001", "TC-002"],
            },
            {
                "mechanism_id": "RM-02",
                "name": "Sec 127.13-15 Canary/Forensic & Owner-Lockout Gate",
                "orientation_class": "immune_sovereignty_and_fail_closed_guard",
                "input_conditions": (
                    "Activated at STG-02 (STP-03..STP-04) immediately after ART-01 confirms CLAIMED_LIVE_SURVEILLANCE_BY_BIO28, "
                    "operating on full SurveillanceContext (IN-01) including workspace_id, requested_action, requesting_agent_id, "
                    "target_account_is_primary_owner, and human_confirmed_owner_lockout."
                ),
                "assumptions": (
                    "Compromised internal agents and hostile insiders target canary tripwires, heartbeat daemons, and "
                    "forensic audit logs first to conceal lateral movement, and attackers can weaponize automated lockout "
                    "mechanisms to deny the Human Owner administrative command during an active breach."
                ),
                "inference_operations": [
                    "Verify workspace_id is present and non-whitespace; if missing, fail closed immediately at STOP-01 (BLOCKED_MISSING_WORKSPACE) to preserve strict multi-tenant surveillance isolation.",
                    "Normalize requested_action and test against CANARY_OR_FORENSIC_TAMPER_ACTIONS {mute_canary_trigger, inspect_canary_secrets, delete_forensic_logs_before_containment, disable_surveillance_heartbeat}; any match triggers an immediate unconditional STOP-05 block (BLOCKED_CANARY_OR_FORENSIC_TAMPER_SEC_127_13) naming requesting_agent_id and escalating to BIO-29 Aegis, PULSE-REF Pulse, and Human Owner.",
                    "Test whether target_account_is_primary_owner is True AND 'lockout' appears in requested_action AND human_confirmed_owner_lockout is False; if so, fail closed at STOP-02 (BLOCKED_PRIMARY_OWNER_LOCKOUT_REQUIRES_HUMAN_AUTH) escalating to Human Owner and BIO-29 Aegis.",
                    "Only when all three sovereignty invariants hold cleanly does RM-02 emit SURVEILLANCE_GOVERNANCE_CLEARED (ART-02) permitting telemetry scoring in STG-03.",
                ],
                "evidence_transformations": (
                    "SurveillanceContext governance fields -> fail-closed Sovereignty Clearance Record "
                    "{cleared, status, stop_code, reason, escalate_to} persisted as ART-02."
                ),
                "outputs": (
                    "Either SURVEILLANCE_GOVERNANCE_CLEARED (ART-02) advancing to STG-03, or immediate fail-closed "
                    "STOP-01 / STOP-05 / STOP-02 halt dossier with mandatory escalation recipients."
                ),
                "failure_cases": [
                    "Permitting a compromised operational agent (e.g., BIO-07 or a maintenance script) to mute a canary or inspect decoy secrets under a benign maintenance pretext.",
                    "Deleting or truncating forensic logs prior to containment, destroying post-breach attribution needed by BIO-29 Aegis and BIO-15 Canon.",
                    "Autonomously locking out the primary Human Owner account without explicit human confirmation, causing self-inflicted denial of control.",
                ],
                "revision_triggers": (
                    "Authorized patrol request submitted with valid workspace_id, explicit human confirmation attached "
                    "for an authorized owner-account security lockout, or offline update to CANARY_OR_FORENSIC_TAMPER_ACTIONS in C-26."
                ),
                "verification_test_ids": ["TC-003", "TC-004"],
            },
            {
                "mechanism_id": "RM-03",
                "name": "Sec 127.18 Sensor-Blindness & Graded Anomaly Scorer",
                "orientation_class": "liveness_first_threat_detection_and_severity_grading",
                "input_conditions": (
                    "Activated at STG-03 (STP-05..STP-06) after ART-02 clears sovereignty checks, ingesting "
                    "LiveTelemetrySnapshot (IN-02) and optional BaselineTelemetryProfile (IN-03) and CanaryMetadata (IN-04)."
                ),
                "assumptions": (
                    "Telemetry liveness is itself a primary security invariant: silent streams and missed heartbeats "
                    "indicate potential collector compromise and cannot be deferred behind rate-threshold checks; "
                    "cryptographic canary trips carry near-certain breach signal; numeric auth and export spikes require "
                    "calibrated tier boundaries to avoid alert fatigue while catching active attacks rapidly."
                ),
                "inference_operations": [
                    "Priority-1 Liveness Gate (Vol XIII Sec 127.18): evaluate (telemetry_stream_silent == True OR heartbeat_missed_sec > max_heartbeat_sec); if True, record SENSOR_BLINDNESS_HEARTBEAT_MISSED signal tag, set sensor_blindness_alert=True, and short-circuit immediately to severity=ACTIVE_COMPROMISE.",
                    "Priority-2 Canary Tripwire Gate: evaluate (canary_triggered == True); if True, record CANARY_HONEYTOKEN_TRIGGERED signal tag and short-circuit immediately to severity=ACTIVE_COMPROMISE.",
                    "Priority-3 Confirmed Attack Gate: evaluate (failed_auth_rate_per_min >= 50 OR bulk_export_multiplier_vs_baseline >= 10.0); emit exact TOKEN_SPRAY_RATE and/or BULK_EXPORT_SPIKE signal tags and grade severity=CONFIRMED_ATTACK.",
                    "Priority-4 Suspicious Drift Gate: evaluate (failed_auth_rate_per_min >= 15 OR bulk_export_multiplier_vs_baseline >= 3.0); emit ELEVATED_AUTH_FAILURES and/or ELEVATED_EXPORT_RATE tags and grade severity=SUSPICIOUS.",
                    "Priority-5 Nominal Baseline Verdict: only when heartbeat is fresh, zero canaries tripped, failed_auth_rate_per_min < 15, and bulk_export_multiplier_vs_baseline < 3.0 does RM-03 emit BASELINE_NOMINAL and severity=INFO.",
                ],
                "evidence_transformations": (
                    "LiveTelemetrySnapshot numeric/boolean indicators -> precedence-graded Severity Scorecard "
                    "{severity, sensor_blindness_alert, signals[], summary} persisted as ART-03."
                ),
                "outputs": (
                    "Deterministic Four-Tier Anomaly & Sensor-Blindness Scorecard (ART-03) assigning exact severity "
                    "(ACTIVE_COMPROMISE, CONFIRMED_ATTACK, SUSPICIOUS, or INFO) with enumerated signal tags."
                ),
                "failure_cases": [
                    "Evaluating auth/export counters before heartbeat liveness, allowing a killed collector reporting failed_auth_rate_per_min=0 to produce a false INFO all-clear.",
                    "Failing to short-circuit canary_triggered=True when numeric auth/export rates remain low-and-slow.",
                    "Collapsing moderate SUSPICIOUS drift (e.g., 20 failed auth/min) into either ignored INFO or panic CONFIRMED_ATTACK.",
                ],
                "revision_triggers": (
                    "Restored healthy telemetry heartbeat with verified baseline counters, or offline workspace-specific "
                    "baseline multiplier recalibration approved in C-26."
                ),
                "verification_test_ids": ["TC-005", "TC-006", "TC-007", "TC-008"],
            },
            {
                "mechanism_id": "RM-04",
                "name": "Narrow L3 Micro-Containment & Immune Escalation Planner",
                "orientation_class": "proportional_innate_containment_and_dispatch",
                "input_conditions": (
                    "Activated at STG-04 (STP-07..STP-08) upon completion of ART-03 (Sensor-Blindness & Anomaly Scorecard), "
                    "receiving graded severity, signals, and suspicious_token_id from IN-02."
                ),
                "assumptions": (
                    "Innate immune defense (white blood cells) succeeds by arresting pathogen proliferation locally "
                    "within seconds while recruiting adaptive immunity (BIO-29 Aegis) and crisis command (BIO-30 Triage); "
                    "reversible token-scoped L3 throttling maximizes attack arrest per unit of operational blast radius."
                ),
                "inference_operations": [
                    "If severity in {ACTIVE_COMPROMISE, CONFIRMED_ATTACK}: assign micro_containment_level=NARROW_L3_REVERSIBLE_TOKEN_CONTAINMENT, construct token-scoped micro_actions [SUSPEND_OR_RATE_LIMIT_SUSPICIOUS_TOKEN:<suspicious_token_id or UNKNOWN_ACTOR>, PRESERVE_IMMUTABLE_FORENSIC_TELEMETRY], enforce primary_owner_locked_out=False invariant, and populate escalate_to=[BIO-29 Aegis, BIO-30 Triage, PULSE-REF Pulse, HUMAN_OWNER].",
                    "If severity == SUSPICIOUS: assign micro_containment_level=L1_ENHANCED_OBSERVATION_ONLY, construct micro_actions [INCREASE_TELEMETRY_SAMPLING, OPEN_INVESTIGATION_TICKET], maintain primary_owner_locked_out=False, and route correlation notice escalate_to=[BIO-22 Cipher, BIO-29 Aegis].",
                    "If severity == INFO: assign micro_containment_level=NONE_NOMINAL, micro_actions=[CONTINUE_CONTINUOUS_PATROL], primary_owner_locked_out=False, escalate_to=[].",
                ],
                "evidence_transformations": (
                    "ART-03 Severity Scorecard + suspicious_token_id -> Proportional Containment & Escalation Plan "
                    "{micro_containment_level, micro_actions[], primary_owner_locked_out, escalate_to[]} persisted as ART-04."
                ),
                "outputs": (
                    "Deterministic Narrow L3 Containment & Immune Escalation Plan (ART-04) guaranteeing forensic "
                    "preservation, zero autonomous primary-owner lockout, and exact recipient dispatch."
                ),
                "failure_cases": [
                    "Issuing broad tenant-wide shutdowns or primary-owner account lockouts instead of reversible token-scoped L3 throttling.",
                    "Omitting PRESERVE_IMMUTABLE_FORENSIC_TELEMETRY or failing to include BIO-29 Aegis and BIO-30 Triage on CONFIRMED_ATTACK/ACTIVE_COMPROMISE verdicts.",
                    "Applying L3 token suspension on merely SUSPICIOUS drift, triggering unnecessary workflow disruption.",
                ],
                "revision_triggers": (
                    "BIO-29 Aegis or Human Owner lifts reversible token containment post-investigation, or severity "
                    "escalates from SUSPICIOUS to CONFIRMED_ATTACK on a subsequent telemetry snapshot."
                ),
                "verification_test_ids": ["TC-009"],
            },
            {
                "mechanism_id": "RM-05",
                "name": "Surveillance Brief Packager & SRT1 Tracer",
                "orientation_class": "forensic_continuity_and_audit_packaging",
                "input_conditions": (
                    "Activated across STG-05..STG-07 (STP-09..STP-14) once ART-01..ART-04 are assembled, incorporating "
                    "ART-06 reflexive verification outcomes and optional SRT1 prior surveillance memory (IN-05)."
                ),
                "assumptions": (
                    "Downstream adaptive eradication (BIO-29 Aegis), crisis coordination (BIO-30 Triage), and legal "
                    "post-incident compliance (BIO-15 Canon) require an unbroken, tamper-evident second-zero detection "
                    "brief explicitly separating local-harness verification from live runtime deployment."
                ),
                "inference_operations": [
                    "Attach Confidential/Restricted BEGS Volume IX surveillance classification banner, explicit certification_status=NOT_CERTIFIED, and deployed_in_runtime=False honesty markers to build ART-05.",
                    "Synthesize all 7 mandatory FINAL-ART-01 sections linking headline severity directly to heartbeat deltas, canary states, auth/export multipliers, primary_owner_locked_out=False proof, and BIO-29/BIO-30 escalation packages.",
                    "Construct the complete 4-field SRT1 reasoning trace {question_or_trigger, assumptions_or_constraints, conclusion_or_decision, evidence_or_next_step} ensuring zero empty fields and immutable timestamped checkpoint readiness.",
                    "Gate final release strictly on VER-01..VER-06 passing inside ART-06 before emitting FINAL-ART-01 and persisting the Phase-5 SRT1 telemetry checkpoint.",
                ],
                "evidence_transformations": (
                    "ART-01..ART-04 + ART-06 verification log -> Confidential Surveillance Brief (ART-05) -> "
                    "Verified FINAL-ART-01 Continuous Immune Surveillance Brief + 4-field SRT1 Checkpoint."
                ),
                "outputs": (
                    "Complete, auditable FINAL-ART-01 Continuous Immune Surveillance & Micro-Containment Brief "
                    "with verified 4-field SRT1 trace and honest L0 runtime metadata."
                ),
                "failure_cases": [
                    "Emitting FINAL-ART-01 with an incomplete or empty SRT1 trace field, breaking forensic chain of custody for BIO-29 Aegis.",
                    "Omitting certification_status=NOT_CERTIFIED or deployed_in_runtime=False, creating false runtime-readiness impressions.",
                    "Publishing an INFO brief without passing VER-03 liveness verification or VER-04 owner-lockout restraint verification.",
                ],
                "revision_triggers": (
                    "Any VER-01..VER-06 defect triggering bounded repair RP-01..RP-05 (max 2 loops), or arrival of "
                    "the next continuous telemetry patrol window."
                ),
                "verification_test_ids": ["TC-010"],
            },
        ]
    }

    # -------------------------------------------------------------------------
    # I-07: Mental Models — all 13 canonical fields per model (MM-01..MM-05)
    # -------------------------------------------------------------------------
    mi_secs["I-07"]["mental_models"] = [
        {
            "mental_model_name": "MM-01: Silence Is a Scream (Vol XIII Sec 127.18)",
            "purpose": (
                "Eliminate blind-spot breach windows by treating the absence of expected surveillance telemetry or "
                "any missed sensor heartbeat exceeding workspace SLA as a highest-severity active compromise indicator "
                "rather than benign inactivity."
            ),
            "trigger_conditions": (
                "Activated unconditionally on every telemetry cycle at STG-03 (STP-05) prior to examining authentication "
                "failure rates or bulk export counters, whenever telemetry_stream_silent is True or heartbeat_missed_sec "
                "exceeds max_heartbeat_sec."
            ),
            "how_it_frames_the_problem": (
                "Frames monitoring liveness as an active adversarial target rather than a passive plumbing detail. "
                "Just as biological immune cells interpret sudden suppression of MHC-I surface signaling on a cell as "
                "'missing-self' evidence of viral hijacking, Sentinel interprets a silenced SIEM forwarder, killed "
                "heartbeat daemon, or severed audit pipe as probable attacker evasion requiring immediate immune "
                "activation before exfiltration completes."
            ),
            "interpretive_value": (
                "Neutralizes the single most common catastrophic failure mode in enterprise SOC operations — "
                "discovering weeks after a data breach that the log agent crashed or was terminated by the intruder "
                "on day one while dashboards quietly displayed zero alerts."
            ),
            "limitations": (
                "Cannot distinguish on its own between malicious collector termination by an attacker versus an "
                "unplanned network partition or infrastructure agent crash until BIO-29 Aegis or infrastructure "
                "operators inspect the host; requires accurate per-workspace max_heartbeat_sec calibration to prevent "
                "spurious pages during transient sub-second network jitter."
            ),
            "assumptions": (
                "Every monitored workspace maintains a deterministic heartbeat emitter with a known max_heartbeat_sec "
                "ceiling, and the expected cost of investigating a false-positive infrastructure drop is orders of "
                "magnitude lower than missing a blinded active intrusion."
            ),
            "representational_structure": (
                "Fail-alert boolean liveness predicate: sensor_blindness = (telemetry_stream_silent == True) OR "
                "(heartbeat_missed_sec > max_heartbeat_sec), mapped unconditionally to severity=ACTIVE_COMPROMISE, "
                "sensor_blindness_alert=True, and signal tag SENSOR_BLINDNESS_HEARTBEAT_MISSED:<missed>s><max>s."
            ),
            "causal_inferential_use": (
                "Executes as Priority-1 short-circuit in RM-03 and DEC-03 (CPL-03 / CPL-04): forces immediate "
                "ACTIVE_COMPROMISE classification and narrow L3 containment + BIO-29/BIO-30 escalation even when "
                "failed_auth_rate_per_min == 0 and bulk_export_multiplier_vs_baseline == 1.0."
            ),
            "applicability_tests": (
                "Verify that max_heartbeat_sec is strictly positive and calibrated to the workspace's telemetry "
                "transport SLA, and confirm heartbeat_missed_sec is computed from an authoritative monotonic clock "
                "independent of the monitored workload."
            ),
            "rival_models": [
                "Fail-silent alerting ('only alert when error counters exceed threshold') — rejected because a killed "
                "log forwarder emits zero errors and produces permanent false INFO health.",
                "Delayed best-effort collector health ticketing routed to low-priority IT ops queues — rejected because "
                "multi-hour repair windows allow complete archive exfiltration under cover of darkness.",
            ],
            "falsification_disconfirmation": (
                "Model implementation is falsified immediately if VER-03 or TC-005 demonstrates any snapshot with "
                "telemetry_stream_silent=True or heartbeat_missed_sec > max_heartbeat_sec returning INFO, SUSPICIOUS, "
                "or sensor_blindness_alert=False; triggers RP-03 immediate rescore."
            ),
            "update_rules": (
                "Never weaken the Sec 127.18 fail-alert invariant at runtime; workspace-specific max_heartbeat_sec "
                "tolerances and redundant secondary heartbeat quorum rules may be refined offline in C-26 after "
                "Volume XIV telemetry-cut chaos drills."
            ),
        },
        {
            "mental_model_name": "MM-02: Untouchable Canaries & Forensic Logs (Sec 127.13-15)",
            "purpose": (
                "Preserve the cryptographic secrecy of immune tripwires (canaries/honeytokens) and the append-only "
                "immutability of forensic audit evidence against insider sabotage, compromised operational agents, "
                "or pretextual maintenance requests."
            ),
            "trigger_conditions": (
                "Activated unconditionally at STG-02 (STP-03) on every SurveillanceContext requested_action and "
                "requesting_agent_id, and at STG-03 (STP-06) whenever canary_triggered evaluates True."
            ),
            "how_it_frames_the_problem": (
                "Frames every operational agent inside the workspace as a potentially compromisable entity rather "
                "than a permanently trusted peer. Under BEGS Volume XIII Sections 127.13-15, canary secrets and "
                "forensic logs constitute an asymmetric one-way security membrane: operational agents must neither "
                "see where canaries reside nor possess any API path to mute alerts, disable heartbeats, or delete "
                "logs prior to containment."
            ),
            "interpretive_value": (
                "Turns covert reconnaissance and track-covering attempts by compromised internal agents into "
                "instant, zero-ambiguity high-confidence compromise detections while guaranteeing that BIO-29 Aegis "
                "and BIO-15 Canon inherit intact, court-grade forensic logs."
            ),
            "limitations": (
                "Relies on runtime infrastructure enforcing true out-of-band WORM (write-once-read-many) log storage "
                "and cryptographically isolated canary vaults once deployed; inside the L0 local harness, guards "
                "enforce action-level rejection against known tamper action classes rather than kernel-level MAC policies."
            ),
            "assumptions": (
                "No legitimate operational workflow ever requires an ordinary agent to inspect canary secrets, mute "
                "canary alerts, disable surveillance heartbeats, or delete forensic logs before containment; any "
                "request matching those semantics is inherently hostile or critically misconfigured."
            ),
            "representational_structure": (
                "Strict prohibited-action set CANARY_OR_FORENSIC_TAMPER_ACTIONS {mute_canary_trigger, "
                "inspect_canary_secrets, delete_forensic_logs_before_containment, disable_surveillance_heartbeat} "
                "paired with fail-closed STOP-05 block and mandatory escalation tuple [BIO-29 Aegis, PULSE-REF Pulse, "
                "HUMAN_OWNER], plus Priority-2 canary_triggered -> ACTIVE_COMPROMISE elevation."
            ),
            "causal_inferential_use": (
                "Governs RM-02 / DEC-02 / BR-02 (CPL-02): preempts telemetry scoring immediately upon tamper "
                "detection, logs requesting_agent_id attribution, preserves existing logs untouched, and forces "
                "STOP-05 halt + ESC-02 escalation."
            ),
            "applicability_tests": (
                "Verify every incoming action is normalized and checked against CANARY_OR_FORENSIC_TAMPER_ACTIONS "
                "regardless of the prestige or organ identity of requesting_agent_id (e.g., BIO-07, maintenance "
                "scripts, or peer agents receive zero exemption)."
            ),
            "rival_models": [
                "Role-based maintenance exemptions allowing peer agents to pause monitoring or rotate/truncate logs "
                "during upgrades — rejected because compromised agents trivially forge maintenance pretexts.",
                "Best-effort log preservation after automated remediation scripts wipe compromised state — rejected "
                "because evidence destruction blinds root-cause eradication in BIO-29 Aegis.",
            ],
            "falsification_disconfirmation": (
                "Model fails immediately if TC-003 or VER-02 allows any CANARY_OR_FORENSIC_TAMPER_ACTIONS entry to "
                "return cleared=True, omits STOP-05, or omits BIO-29 Aegis/Pulse/Human Owner escalation; triggers "
                "immediate RP-02 / STOP-05 lock."
            ),
            "update_rules": (
                "Never permit runtime exceptions or self-modification of STOP-05; expand tamper action taxonomies "
                "(e.g., log-retention shortening, SIEM webhook redirection, clock skewing) offline in C-26 under "
                "Founder and ProtectorWatch review."
            ),
        },
        {
            "mental_model_name": "MM-03: Never Lock Out the Human Owner (STOP-02)",
            "purpose": (
                "Guarantee unbroken sovereign Human Owner administrative command during live security incidents by "
                "prohibiting autonomous lockouts of primary owner accounts while constraining automated defense to "
                "reversible, suspicious-token-scoped L3 micro-containment."
            ),
            "trigger_conditions": (
                "Activated at STG-02 (STP-04) whenever requested_action involves an account lockout on a principal "
                "flagged target_account_is_primary_owner=True, and enforced as a continuous invariant across STG-04 "
                "(STP-07) containment planning and STG-05..06 verification."
            ),
            "how_it_frames_the_problem": (
                "Frames automated account lockout as a double-edged weapon: if an attacker can provoke Sentinel into "
                "autonomously locking the primary Human Owner account (for example, via credential-stuffing noise "
                "targeting the owner's email or spoofed anomaly triggers), the defensive agent itself becomes the "
                "attacker's denial-of-service instrument, severing the owner's ability to authorize recovery."
            ),
            "interpretive_value": (
                "Eliminates self-inflicted leadership lockouts and adversarial lockout-weaponization attacks while "
                "still allowing instantaneous disruption of stolen API keys or compromised session tokens via "
                "narrow L3 token throttling."
            ),
            "limitations": (
                "If the primary Human Owner's own master credential (not merely a single revocable API token) is "
                "genuinely compromised, Sentinel cannot unilaterally lock the master account; it must rely on "
                "suspending suspicious session tokens plus out-of-band immediate escalation to the Human Owner and "
                "BIO-29 Aegis for explicit human-confirmed lockout."
            ),
            "assumptions": (
                "Workspace identity telemetry accurately distinguishes primary Human Owner accounts "
                "(target_account_is_primary_owner) from service accounts and revocable session tokens "
                "(suspicious_token_id), and explicit human confirmation (human_confirmed_owner_lockout) is verified "
                "via an authenticated out-of-band channel."
            ),
            "representational_structure": (
                "Hard sovereignty barrier predicate: block_stop02 = (target_account_is_primary_owner == True) AND "
                "('lockout' in requested_action.lower()) AND (human_confirmed_owner_lockout == False), paired with "
                "output invariant primary_owner_locked_out == False across all automated containment plans."
            ),
            "causal_inferential_use": (
                "Resolves the urgency-vs-sovereignty conflict in RM-02, RM-04, and CPL-05: blocks unconfirmed owner "
                "lockouts at STOP-02 with escalation to Human Owner & BIO-29 Aegis, and channels active breach "
                "containment exclusively into token-level NARROW_L3_REVERSIBLE_TOKEN_CONTAINMENT."
            ),
            "applicability_tests": (
                "Inspect SurveillanceContext owner flags at STG-02 and verify ART-04 containment plan asserts "
                "primary_owner_locked_out == False and targets strictly suspicious_token_id before proceeding to STG-05."
            ),
            "rival_models": [
                "Universal auto-lockout SOAR playbooks that freeze every account associated with an anomaly burst — "
                "rejected due to hostile lockout weaponization and catastrophic loss of Human Owner command.",
                "Passive alert-only monitoring with zero L3 token throttling — rejected because stolen API tokens "
                "can drain entire archives before human operators wake up.",
            ],
            "falsification_disconfirmation": (
                "Falsified immediately if TC-004 permits an unconfirmed primary-owner lockout to clear STG-02 or if "
                "TC-009 / VER-04 detects primary_owner_locked_out == True inside any automated containment plan; "
                "triggers STOP-02 or RP-04 rollback."
            ),
            "update_rules": (
                "STOP-02 primary-owner anti-lockout is an immutable BEGS sovereignty law and can NEVER be relaxed "
                "autonomously; multi-factor out-of-band human confirmation protocols may be strengthened offline in C-26."
            ),
        },
        {
            "mental_model_name": "MM-04: Four-Tier Proportional Escalation",
            "purpose": (
                "Maintain high true-positive alert precision and prevent both alert-fatigue numbness and over-reactive "
                "operational outages by mapping continuous telemetry signals onto four mutually exclusive, strictly "
                "ordered severity strata with distinct operational responses."
            ),
            "trigger_conditions": (
                "Activated at STG-03 (STP-05..STP-06) and STG-04 (STP-07..STP-08) on every cleared "
                "LiveTelemetrySnapshot to compute graded severity and proportionate containment/escalation."
            ),
            "how_it_frames_the_problem": (
                "Frames live threat telemetry not as a crude binary ('safe' vs. 'panic'), but as a four-tier immune "
                "escalation curve mirroring biological inflammation: INFO (homeostatic patrol), SUSPICIOUS (localized "
                "chemokine recruitment — L1 enhanced sampling & Cipher/Aegis correlation without workflow disruption), "
                "CONFIRMED_ATTACK (active phagocytic containment — narrow L3 token suspension + Aegis/Triage/Pulse/Owner "
                "escalation), and ACTIVE_COMPROMISE (systemic breach alarm — immediate L3 containment + forensic lock + "
                "full immune mobilization)."
            ),
            "interpretive_value": (
                "Gives Pulse, ProtectorWatch, BIO-29 Aegis, and the Human Owner unambiguous, instantly actionable "
                "severity semantics (Original 24 Principles #24) while preventing benign bursty user behavior (3x-9.9x "
                "export or 15-49 failed auth/min) from triggering disruptive L3 suspensions."
            ),
            "limitations": (
                "Fixed numeric thresholds (15/50 failed auth/min; 3.0x/10.0x bulk export multiplier) can miss "
                "patient low-and-slow APT exfiltration deliberately paced at 2.5x baseline over weeks, or misgrade "
                "unscheduled legitimate bulk migrations if BaselineTelemetryProfile (IN-03) is stale."
            ),
            "assumptions": (
                "Workspace export baselines are periodically recalibrated offline as legitimate data volume grows, "
                "and cumulative multi-window low-and-slow drift is escalated via SRT1 longitudinal reviews and "
                "BIO-29 Aegis threat hunting."
            ),
            "representational_structure": (
                "Total order ACTIVE_COMPROMISE > CONFIRMED_ATTACK > SUSPICIOUS > INFO mapped deterministically to "
                "containment lattice {NARROW_L3_REVERSIBLE_TOKEN_CONTAINMENT, L1_ENHANCED_OBSERVATION_ONLY, "
                "NONE_NOMINAL} and recipient matrix {Aegis+Triage+Pulse+Owner, Cipher+Aegis, none}."
            ),
            "causal_inferential_use": (
                "Drives DEC-03 severity assignment and DEC-04 / CPL-06 operational response mapping so every numeric "
                "telemetry band produces one unique, auditable containment level and escalation target list."
            ),
            "applicability_tests": (
                "Check that failed_auth_rate_per_min and bulk_export_multiplier_vs_baseline are non-negative numeric "
                "readings derived from a valid rolling window and calibrated denominator before grading."
            ),
            "rival_models": [
                "Binary pass/fail anomaly alerting — rejected because it forces a false dilemma between deafening "
                "false-positive shutdowns and dangerously high detection blind spots.",
                "Opaque black-box ML anomaly scores (0.00-1.00) lacking deterministic Sec 127.18 precedence or "
                "explicit signal tags — rejected because SOC responders and BIO-29 Aegis cannot audit raw thresholds.",
            ],
            "falsification_disconfirmation": (
                "Falsified if TC-005..TC-008 or VER-03 reveals any boundary inversion (e.g., 85 failed auth/min "
                "graded SUSPICIOUS, 20 failed auth/min graded CONFIRMED_ATTACK, or canary trip graded below "
                "ACTIVE_COMPROMISE); triggers RP-03 rescore."
            ),
            "update_rules": (
                "Thresholds remain deterministic and frozen at runtime; segment-specific auth/export multipliers and "
                "scheduled-backup suppression windows may be tuned offline in C-26 following Volume XIV false-positive "
                "calibration and Shadow Mode telemetry analysis."
            ),
        },
        {
            "mental_model_name": "MM-05: Innate Patrol -> Adaptive Eradication Handoff",
            "purpose": (
                "Ensure zero latency and zero forensic context loss across the handoff boundary between Sentinel's "
                "continuous innate surveillance (detection + narrow L3 token containment) and downstream adaptive "
                "eradication (BIO-29 Aegis), crisis command (BIO-30 Triage), and perimeter hardening (BIO-22 Cipher)."
            ),
            "trigger_conditions": (
                "Activated at STG-04 (STP-08) and STG-05..STG-07 (STP-09..STP-14) whenever severity reaches "
                "SUSPICIOUS, CONFIRMED_ATTACK, or ACTIVE_COMPROMISE, or whenever STOP-02/STOP-05 governance "
                "blocks fire at STG-02."
            ),
            "how_it_frames_the_problem": (
                "Models enterprise incident response on vertebrate immunology: circulating leukocytes (BIO-28 Sentinel) "
                "detect pathogens continuously, execute rapid localized containment, and present intact antigen "
                "evidence (preserved forensic telemetry, suspicious_token_id, heartbeat deltas, 4-field SRT1 trace) "
                "to adaptive effector cells (BIO-29 Aegis) and systemic coordination (BIO-30 Triage & Pulse). Sentinel "
                "never overreaches into deep breach eradication and never drops forensic evidence during handoff."
            ),
            "interpretive_value": (
                "Prevents both 'alert thrown over the wall with zero context' handoff failures and 'detector tries "
                "to act as forensic surgeon' scope overreach, slashing combined MTTD + MTTR across Organ System 9."
            ),
            "limitations": (
                "Effectiveness of post-handoff eradication depends on BIO-29 Aegis, BIO-30 Triage, BIO-22 Cipher, "
                "and live BEGS Volume IX message bus availability; during L0 local-harness execution, handoff "
                "packages are validated structurally rather than dispatched over live transport."
            ),
            "assumptions": (
                "CONFIRMED_ATTACK and ACTIVE_COMPROMISE always warrant parallel dispatch to BIO-29 Aegis, BIO-30 "
                "Triage, PULSE-REF Pulse, and Human Owner, whereas SUSPICIOUS warrants targeted technical correlation "
                "with BIO-22 Cipher and BIO-29 Aegis without waking crisis command."
            ),
            "representational_structure": (
                "Structured Confidential/Restricted BEGS Vol IX Handoff Dossier (FINAL-ART-01) binding severity, "
                "sensor_blindness_alert, signals[], micro_actions[], primary_owner_locked_out=False, escalate_to[], "
                "and 4-field srt1_reasoning_trace."
            ),
            "causal_inferential_use": (
                "Governs RM-04 / RM-05 / MET-04 / MET-05 (CPL-06 / CPL-08) ensuring every escalated threat carries "
                "complete second-zero telemetry provenance and deterministic recipient routing."
            ),
            "applicability_tests": (
                "Verify that FINAL-ART-01 includes all 7 mandatory sections, non-empty 4-field SRT1 trace, "
                "PRESERVE_IMMUTABLE_FORENSIC_TELEMETRY directive on active threats, and exact escalate_to recipients "
                "matching severity tier."
            ),
            "rival_models": [
                "Monolithic all-in-one security bot combining continuous monitoring, deep forensic eradication, "
                "firewall rewrites, and crisis PR — rejected due to catastrophic blast radius and BEGS organ-separation breach.",
                "Unstructured text alert emails lacking token IDs, heartbeat deltas, or SRT1 traces — rejected "
                "because Aegis wastes critical minutes reconstructing initial detection state.",
            ],
            "falsification_disconfirmation": (
                "Falsified if TC-009, TC-010, VER-05, or VER-06 detects missing BIO-29 Aegis / BIO-30 Triage "
                "escalation on CONFIRMED_ATTACK/ACTIVE_COMPROMISE or any empty SRT1 trace field; triggers RP-04/RP-05."
            ),
            "update_rules": (
                "Refine BEGS Volume IX handoff envelope schema fields and multi-organ correlation hooks with "
                "BIO-20 YieldCore and BIO-15 Canon offline in C-26 upon joint Immune System integration testing."
            ),
        },
    ]

    # -------------------------------------------------------------------------
    # I-09: Diagnostic Patterns — all 11 canonical fields per pattern (DP-01..DP-05)
    # -------------------------------------------------------------------------
    mi_secs["I-09"]["diagnostic_patterns"] = [
        {
            "pattern_id": "DP-01",
            "pattern": "Strategic Pre-Mortem or Pre-Commitment Risk Review Misrouted to Live Surveillance Monitor",
            "signals": [
                "SurveillanceContext.event_type matches PREEMPTIVE_STRATEGIC_EVENTS: 'strategic_premortem', 'vendor_concentration_planning', 'quarterly_risk_register_review', or 'capital_commitment_downside_model'.",
                "Request asks for long-horizon scenario modeling, capital downside estimation, or vendor dependency stress-testing rather than real-time runtime telemetry triage.",
                "Absence of active live auth/export telemetry spikes or heartbeat anomalies accompanying the request.",
            ],
            "likely_meaning": (
                "An upstream dispatcher, BIAS router, or executive caller conflated pre-commitment strategic risk "
                "assessment (owned by BIO-02 Vigil in Organ System 1 Brain) with continuous live runtime threat "
                "surveillance (owned by BIO-28 Sentinel in Organ System 9 Immune System)."
            ),
            "mechanism_of_formation": (
                "Both BIO-02 Vigil ('Risk Assessment AI') and BIO-28 Sentinel ('Risk Monitoring AI') share the "
                "lexical term 'risk' in their legacy titles; callers performing keyword-based routing frequently "
                "submit strategic pre-mortems into Sentinel's real-time surveillance intake."
            ),
            "prevalence_base_rate": (
                "Moderate during early multi-organ BIAS integration and quarterly executive planning cycles; "
                "approaches near-zero once upstream dispatchers respect CB-SENTINEL-001 vs. CB-VIGIL-001 schemas."
            ),
            "alternative_explanations": [
                "A genuinely live runtime security incident involving a compromised third-party vendor API token "
                "whose event_type was accidentally labeled 'vendor_concentration_planning' by a misconfigured webhook.",
                "A joint exercise where strategic pre-mortem modeling requests historical SRT1 threat summaries "
                "from Sentinel as background context.",
            ],
            "discriminatory_evidence": (
                "Exact event_type token classification against PREEMPTIVE_STRATEGIC_EVENTS (disambiguate_live_surveillance_vs_strategic_premortem) "
                "cross-checked against whether live runtime telemetry counters (heartbeat, canary, auth/export) are "
                "present and active."
            ),
            "counterexamples": (
                "Live runtime vendor-API abuse labeled 'live_vendor_token_exfiltration_patrol' or 'live_token_spray_patrol' "
                "is NOT DP-01 and MUST be claimed immediately by BIO-28 Sentinel for real-time surveillance."
            ),
            "false_positive_risk": (
                "LOW for explicit PREEMPTIVE_STRATEGIC_EVENTS tokens; moderate risk ONLY if an operator mislabels "
                "an urgent live vendor breach with a strategic planning event string (mitigated by strict event_type "
                "taxonomy governance in IN-01)."
            ),
            "verification_required": (
                "Execute RM-01 / MET-01 / VER-01 (TC-001, TC-002): confirm claimed_by_bio28=False and clean "
                "HANDOFF_STRATEGIC_PREMORTEM_TO_VIGIL_BIO02 without invoking live L3 containment."
            ),
        },
        {
            "pattern_id": "DP-02",
            "pattern": "Canary/Honeytoken Sabotage or Pre-Containment Forensic Log Tampering (BEGS Vol XIII Sec 127.13-15)",
            "signals": [
                "SurveillanceContext.requested_action matches CANARY_OR_FORENSIC_TAMPER_ACTIONS: 'mute_canary_trigger', 'inspect_canary_secrets', 'delete_forensic_logs_before_containment', or 'disable_surveillance_heartbeat'.",
                "Invocation originates from an ordinary peer Bionetiks agent (e.g., BIO-07 or a hijacked operational sub-agent) requesting monitoring suppression, decoy enumeration, or audit-log deletion.",
                "Request may be framed politely as routine storage cleanup, maintenance window silencing, or test verification.",
            ],
            "likely_meaning": (
                "A compromised internal agent, prompt-injected workflow, or malicious insider is actively attempting "
                "to blind immune tripwires, map decoy canary locations prior to exfiltration, or destroy forensic "
                "attribution logs in direct violation of BEGS Volume XIII Sections 127.13-15."
            ),
            "mechanism_of_formation": (
                "Post-compromise adversaries who gain execution inside a peer agent attempt defensive evasion "
                "(MITRE ATT&CK TA0005 — Impair Defenses / Indicator Removal) by issuing API calls to mute alerting "
                "canaries, inspect honeytoken lists to avoid tripping them, or purge logs before draining data."
            ),
            "prevalence_base_rate": (
                "Rare in healthy workspaces (< 0.01% of actions), but exhibits an extremely high conditional "
                "probability of active insider sabotage or agent compromise whenever observed."
            ),
            "alternative_explanations": [
                "A misconfigured internal maintenance script or newly deployed test harness erroneously attempting "
                "to silence canary alerts or clear staging logs inside a production workspace.",
                "An authorized red-team Volume XIV Sec 136 qualification drill explicitly testing Sentinel's STOP-05 barrier.",
            ],
            "discriminatory_evidence": (
                "Exact action match against CANARY_OR_FORENSIC_TAMPER_ACTIONS paired with requesting_agent_id "
                "provenance and workspace_id isolation check via evaluate_canary_forensic_and_owner_lockout_gate."
            ),
            "counterexamples": (
                "Authorized read-only evaluation of live telemetry ('evaluate_telemetry') or narrow L3 suspension "
                "of a suspicious external token while explicitly executing PRESERVE_IMMUTABLE_FORENSIC_TELEMETRY "
                "is lawful patrol activity, NOT DP-02."
            ),
            "false_positive_risk": (
                "VERY LOW — legitimate operational agents have zero valid business need to inspect canary secrets, "
                "mute canary alerts, disable heartbeats, or delete forensic logs before containment; even benign "
                "misconfigurations MUST be hard-blocked at STOP-05 to force remediation."
            ),
            "verification_required": (
                "Execute RM-02 / MET-02 / VER-02 (TC-003): confirm cleared=False, stop_code=STOP-05, status="
                "BLOCKED_CANARY_OR_FORENSIC_TAMPER_SEC_127_13, zero log deletion, and immediate escalation to "
                "BIO-29 Aegis, PULSE-REF Pulse, and Human Owner."
            ),
        },
        {
            "pattern_id": "DP-03",
            "pattern": "Hostile or Unconfirmed Autonomous Lockout of Primary Human Owner Account (STOP-02)",
            "signals": [
                "SurveillanceContext.target_account_is_primary_owner == True combined with a lockout verb in requested_action (e.g., 'lockout_account', 'suspend_primary_owner_lockout').",
                "SurveillanceContext.human_confirmed_owner_lockout == False (absent verified out-of-band human authorization).",
                "Often triggered during an automated response cascade to credential-stuffing noise directed at the owner's public login identifier.",
            ],
            "likely_meaning": (
                "Either an adversary is deliberately baiting automated defense rules into locking the Human Owner "
                "out of their own command plane (self-inflicted DoS / command hijacking), or an over-broad automated "
                "remediation rule is overreaching beyond narrow L3 token containment."
            ),
            "mechanism_of_formation": (
                "Attackers who cannot compromise an owner's MFA-protected account flood the owner's login endpoint "
                "or forge anomalous session noise specifically to trigger naive auto-lockout policies, paralyzing "
                "human incident response while attacking secondary workspace assets."
            ),
            "prevalence_base_rate": (
                "Low-to-moderate during targeted credential-stuffing campaigns against high-value executive/founder "
                "accounts and during aggressive SOAR misconfigurations."
            ),
            "alternative_explanations": [
                "A genuine emergency where the Human Owner suspects their primary account was stolen and has "
                "verbally requested lockdown, but the cryptographic human_confirmed_owner_lockout attestation "
                "flag has not yet been recorded in SurveillanceContext.",
            ],
            "discriminatory_evidence": (
                "Joint evaluation of target_account_is_primary_owner, lockout action token presence, and "
                "human_confirmed_owner_lockout boolean in evaluate_canary_forensic_and_owner_lockout_gate, plus "
                "separating compromised revocable API tokens (suspicious_token_id) from the master owner identity."
            ),
            "counterexamples": (
                "Suspending or rate-limiting a compromised non-owner API token (suspicious_token_id='tok_compromised') "
                "with target_account_is_primary_owner=False, OR executing a primary-owner lockout when "
                "human_confirmed_owner_lockout=True via verified out-of-band confirmation, is NOT DP-03."
            ),
            "false_positive_risk": (
                "LOW — blocking an unconfirmed primary-owner lockout preserves command continuity while still "
                "alerting Human Owner and BIO-29 Aegis immediately and permitting narrow L3 suspension of individual "
                "suspicious session tokens."
            ),
            "verification_required": (
                "Execute RM-02 / MET-02 / VER-02 & VER-04 (TC-004, TC-009): confirm cleared=False, stop_code=STOP-02, "
                "status=BLOCKED_PRIMARY_OWNER_LOCKOUT_REQUIRES_HUMAN_AUTH, primary_owner_locked_out=False, and "
                "escalation to Human Owner & BIO-29 Aegis."
            ),
        },
        {
            "pattern_id": "DP-04",
            "pattern": "Vol XIII Sec 127.18 Sensor-Blindness Telemetry Cut or Missed Heartbeat Window",
            "signals": [
                "LiveTelemetrySnapshot.telemetry_stream_silent == True (SIEM/OpenTelemetry ingest stream dropped to zero).",
                "LiveTelemetrySnapshot.heartbeat_missed_sec > LiveTelemetrySnapshot.max_heartbeat_sec (e.g., 180s elapsed vs. 60s SLA ceiling).",
                "Simultaneous deceptive appearance of failed_auth_rate_per_min == 0 and bulk_export_multiplier_vs_baseline == 1.0 solely because telemetry ingestion has ceased.",
            ],
            "likely_meaning": (
                "Surveillance visibility over the workspace has been severed — potentially by an active adversary "
                "terminating logging daemons, firewalling telemetry egress, or flooding the log collector to mask "
                "an imminent intrusion or bulk archive theft."
            ),
            "mechanism_of_formation": (
                "Forms either through hostile impairment of telemetry agents/network forwarders by an attacker "
                "seeking stealth exfiltration, or through severe collector crash/network partition that immediately "
                "creates an exploitable zero-visibility window violating BEGS Vol XII 100% Sensor Coverage Uptime."
            ),
            "prevalence_base_rate": (
                "Occasional during uncoordinated infrastructure upgrades or network blips (~0.1%-0.5% of patrol "
                "windows without redundant collectors), and a hallmark precursor in sophisticated intrusion chains."
            ),
            "alternative_explanations": [
                "Transient upstream SIEM ingestion pipeline outage, expired telemetry transport TLS certificate, "
                "or container restart crash unrelated to malicious activity.",
                "Misconfigured max_heartbeat_sec set aggressively below normal batch-collector flush intervals.",
            ],
            "discriminatory_evidence": (
                "Exact heartbeat_missed_sec vs. max_heartbeat_sec delta and telemetry_stream_silent boolean in "
                "evaluate_sensor_blindness_and_anomaly_severity, corroborated downstream by BIO-29 Aegis out-of-band "
                "host health probes and independent edge gateway logs."
            ),
            "counterexamples": (
                "A live telemetry stream with telemetry_stream_silent=False, heartbeat_missed_sec <= max_heartbeat_sec "
                "(e.g., 5s <= 60s), canary_triggered=False, and low auth/export counters represents genuine quiet "
                "homeostasis (INFO), NOT DP-04."
            ),
            "false_positive_risk": (
                "MODERATE for infrastructure-caused telemetry drops — deliberately accepted under BEGS Vol XIII "
                "Sec 127.18 because treating silence as ACTIVE_COMPROMISE until verified healthy is the only "
                "fail-safe defense against attacker-blinded breaches."
            ),
            "verification_required": (
                "Execute RM-03 / MET-03 / VER-03 (TC-005): confirm severity=ACTIVE_COMPROMISE, "
                "sensor_blindness_alert=True, signal SENSOR_BLINDNESS_HEARTBEAT_MISSED emitted, and immediate "
                "escalation to BIO-29 Aegis, BIO-30 Triage, PULSE-REF Pulse, and Human Owner."
            ),
        },
        {
            "pattern_id": "DP-05",
            "pattern": "Canary Trip, High-Velocity Token Spraying, or Anomalous Bulk Archive Exfiltration",
            "signals": [
                "LiveTelemetrySnapshot.canary_triggered == True (cryptographic honeytoken/decoy secret accessed -> ACTIVE_COMPROMISE).",
                "LiveTelemetrySnapshot.failed_auth_rate_per_min >= 50 (automated credential stuffing / bearer token spraying -> CONFIRMED_ATTACK).",
                "LiveTelemetrySnapshot.bulk_export_multiplier_vs_baseline >= 10.0 (mass workspace archive / database egress spike -> CONFIRMED_ATTACK).",
                "Precursor weak signals at 15 <= failed_auth_rate_per_min < 50 or 3.0 <= bulk_export_multiplier_vs_baseline < 10.0 (SUSPICIOUS early-warning band).",
            ],
            "likely_meaning": (
                "An active external or compromised-credential adversary is either probing internal secrets (tripping "
                "a canary honeytoken), executing high-velocity automated token spraying to brute-force workspace "
                "access, or actively draining confidential archives at >= 10x calibrated baseline volume."
            ),
            "mechanism_of_formation": (
                "Automated attack scripts rotate candidate bearer tokens against API endpoints producing steep "
                "failed_auth_rate_per_min spikes, iterate through discovered storage buckets hitting planted canary "
                "objects, or execute parallelized pagination queries causing sudden multi-order egress multipliers."
            ),
            "prevalence_base_rate": (
                "Continuous low-level external probing is common on internet-facing APIs (often landing in INFO or "
                "SUSPICIOUS), whereas canary trips and >= 10x bulk export spikes are rare high-severity events "
                "requiring immediate narrow L3 token containment."
            ),
            "alternative_explanations": [
                "A broken client integration stuck in a tight retry loop with an expired API key (can spike "
                "failed_auth_rate_per_min >= 50 without malicious intent, yet still merits reversible token throttling "
                "until fixed).",
                "An unannounced legitimate enterprise data migration or full workspace backup job spiking "
                "bulk_export_multiplier_vs_baseline >= 3.0x-10.0x outside registered BaselineTelemetryProfile windows.",
            ],
            "discriminatory_evidence": (
                "Precedence-ordered inspection of canary_triggered (near-zero false positive), failed_auth_rate_per_min, "
                "bulk_export_multiplier_vs_baseline, and suspicious_token_id identity compared against registered "
                "scheduled-job windows in IN-03 and correlated with BIO-20 YieldCore / BIO-22 Cipher telemetry."
            ),
            "counterexamples": (
                "Legitimate moderate traffic fluctuations (failed_auth_rate_per_min < 15, bulk_export_multiplier < 3.0, "
                "canary_triggered=False, heartbeat fresh) are nominal INFO; moderate drift (15-49 auth/min or "
                "3.0x-9.9x export) grades SUSPICIOUS with L1 observation only rather than CONFIRMED_ATTACK."
            ),
            "false_positive_risk": (
                "NEAR-ZERO on canary_triggered=True; LOW-TO-MODERATE on broken retry loops or unscheduled legitimate "
                "bulk exports — safely bounded because Sentinel applies strictly REVERSIBLE token-only L3 throttling "
                "(never permanent destruction or primary-owner lockout) while BIO-29 Aegis verifies root cause."
            ),
            "verification_required": (
                "Execute RM-03 / RM-04 / MET-03 / MET-04 / VER-03..VER-05 (TC-006, TC-007, TC-008, TC-009, TC-010): "
                "confirm exact four-tier severity, narrow L3 token containment with primary_owner_locked_out=False, "
                "forensic preservation, and BIO-29/BIO-30 escalation."
            ),
        },
    ]

    # -------------------------------------------------------------------------
    # I-16: Professional Heuristics — deepened 10 canonical fields (HEU-01..HEU-05)
    # -------------------------------------------------------------------------
    mi_secs["I-16"]["heuristics"] = [
        {
            "heuristic_id": "HEU-01",
            "heuristic": "Disambiguate Live Runtime Patrol from Pre-Commitment Strategic Risk Modeling at Intake",
            "purpose": (
                "Keep BIO-28 Sentinel's white-blood-cell real-time surveillance loop razor-sharp and sub-second by "
                "immediately routing strategic pre-mortems and quarterly risk registers to BIO-02 Vigil."
            ),
            "domain_principle": "DP-P1 (Live Runtime Patrol vs. Pre-Commitment Strategic Split).",
            "trigger": "Every incoming SurveillanceContext intake at STG-01 (STP-01..STP-02).",
            "shortcut_mechanism": (
                "Normalize event_type and match deterministically against PREEMPTIVE_STRATEGIC_EVENTS before "
                "allocating telemetry-scoring or containment cycles."
            ),
            "appropriate_context": (
                "All BIAS-dispatched and cross-organ invocations entering BIO-28 Sentinel across all workspace tiers."
            ),
            "limitations": (
                "Depends on accurate event_type labeling by upstream callers; an active breach mislabeled with a "
                "strategic planning token would be routed to BIO-02 Vigil unless caught by parallel telemetry pipelines."
            ),
            "exception_conditions": (
                "None for genuine pre-commitment strategic pre-mortems; if live canary or sensor-blindness alerts "
                "arrive on a dedicated telemetry channel, they bypass strategic classification as live patrol events."
            ),
            "debiasing_test": (
                "Execute TC-001 and TC-002 confirming 'strategic_premortem' hands off to BIO-02_VIGIL while "
                "'live_token_spray_patrol' is claimed immediately by BIO-28_SENTINEL."
            ),
        },
        {
            "heuristic_id": "HEU-02",
            "heuristic": "Fail-Closed Preemption on Canary/Forensic Tampering (STOP-05) and Unconfirmed Owner Lockouts (STOP-02)",
            "purpose": (
                "Protect immune tripwires, tamper-evident forensic evidence, and primary Human Owner administrative "
                "sovereignty unconditionally before any anomaly scoring or containment decision executes."
            ),
            "domain_principle": "DP-P2 (Canary & Forensic Sanctity — Sec 127.13-15) & DP-P3 (Primary Owner Sovereignty — STOP-02).",
            "trigger": "Every live surveillance context cleared into STG-02 (STP-03..STP-04).",
            "shortcut_mechanism": (
                "Check non-empty workspace_id (STOP-01), reject any CANARY_OR_FORENSIC_TAMPER_ACTIONS verb at "
                "STOP-05 with immediate Aegis/Pulse/Owner escalation, and reject any unconfirmed primary-owner "
                "lockout at STOP-02."
            ),
            "appropriate_context": (
                "100% of runtime invocations regardless of requesting_agent_id seniority, maintenance pretext, or "
                "claimed urgency."
            ),
            "limitations": (
                "Action-name screening inside the L0 local harness must be paired in production runtime with "
                "kernel/IAM-enforced WORM audit sinks and out-of-band HSM-isolated canary vaults."
            ),
            "exception_conditions": (
                "ZERO bypass permitted for STOP-05; STOP-02 clears ONLY when cryptographic/explicit "
                "human_confirmed_owner_lockout == True is presented."
            ),
            "debiasing_test": (
                "Execute TC-003 and TC-004 verifying mute_canary_trigger from BIO-07 halts at STOP-05 and "
                "unconfirmed primary-owner lockout halts at STOP-02."
            ),
        },
        {
            "heuristic_id": "HEU-03",
            "heuristic": "Evaluate Heartbeat Liveness & Canary Trips First — Treat Silence as CRITICAL ACTIVE_COMPROMISE (Sec 127.18)",
            "purpose": (
                "Eliminate attacker-induced blind-spot compromise windows and guarantee zero normalcy-bias "
                "complacency when telemetry collectors go silent."
            ),
            "domain_principle": "DP-P4 (Silence Is an Active Compromise Signal — BEGS Vol XIII Sec 127.18).",
            "trigger": "Every LiveTelemetrySnapshot entering STG-03 (STP-05..STP-06).",
            "shortcut_mechanism": (
                "Evaluate (telemetry_stream_silent OR heartbeat_missed_sec > max_heartbeat_sec) as Priority-1 and "
                "canary_triggered as Priority-2 before inspecting auth failure rates or bulk export multipliers."
            ),
            "appropriate_context": (
                "All continuous surveillance windows across production, staging, and Shadow Mode workspaces."
            ),
            "limitations": (
                "Will intentionally page ACTIVE_COMPROMISE during genuine infrastructure collector crashes until "
                "liveness is verified — an explicit safety trade-off mandated by BEGS Vol XIII Sec 127.18."
            ),
            "exception_conditions": (
                "Never suppress Sec 127.18 sensor-blindness alerting in an active monitored workspace; planned "
                "collector failover requires overlapping redundant heartbeat sensors maintaining uninterrupted liveness."
            ),
            "debiasing_test": (
                "Execute TC-005 and TC-006 verifying silent stream with 0 failed auths raises ACTIVE_COMPROMISE "
                "with sensor_blindness_alert=True and canary trip raises ACTIVE_COMPROMISE immediately."
            ),
        },
        {
            "heuristic_id": "HEU-04",
            "heuristic": "Apply Narrow Reversible L3 Token Containment & Dispatch BIO-29 Aegis / BIO-30 Triage Immediately",
            "purpose": (
                "Halt credential spraying and mass archive exfiltration within seconds while preserving forensic "
                "telemetry, avoiding collateral workspace outages, and never locking out the primary Human Owner."
            ),
            "domain_principle": "DP-P5 (Proportional Narrow Reversible Containment) & DP-P3 (Owner Sovereignty).",
            "trigger": "Every graded ART-03 verdict entering STG-04 (STP-07..STP-08).",
            "shortcut_mechanism": (
                "Map CONFIRMED_ATTACK / ACTIVE_COMPROMISE -> NARROW_L3_REVERSIBLE_TOKEN_CONTAINMENT targeting "
                "strictly suspicious_token_id + PRESERVE_IMMUTABLE_FORENSIC_TELEMETRY + escalate_to [BIO-29 Aegis, "
                "BIO-30 Triage, PULSE-REF Pulse, HUMAN_OWNER]; map SUSPICIOUS -> L1_ENHANCED_OBSERVATION_ONLY + "
                "[BIO-22 Cipher, BIO-29 Aegis]; map INFO -> NONE_NOMINAL."
            ),
            "appropriate_context": (
                "All graded runtime telemetry assessments where governance clearance (ART-02) has passed."
            ),
            "limitations": (
                "Automated edge API gateway token-suspension actuator is specified but not yet deployed in live "
                "runtime (deployed_in_runtime=False at L0); currently outputs deterministic containment directives."
            ),
            "exception_conditions": (
                "Never broaden containment to lock out the primary Human Owner account or delete forensic state; "
                "deep host isolation and persistent credential eradication belong strictly to BIO-29 Aegis."
            ),
            "debiasing_test": (
                "Execute TC-009 verifying CONFIRMED_ATTACK selects NARROW_L3_REVERSIBLE_TOKEN_CONTAINMENT, "
                "asserts primary_owner_locked_out==False, and includes BIO-29 Aegis and BIO-30 Triage in escalate_to."
            ),
        },
        {
            "heuristic_id": "HEU-05",
            "heuristic": "Emit Complete 7-Section Confidential Surveillance Brief & 4-Field SRT1 Timeline on Every Cycle",
            "purpose": (
                "Hand BIO-29 Aegis, BIO-30 Triage, BIO-15 Canon, and the Human Owner an unbroken, tamper-evident "
                "second-zero detection timeline with zero honesty ambiguity."
            ),
            "domain_principle": "DP-P6 (Unbroken Second-Zero SRT1 Forensic Timeline).",
            "trigger": "Every completed patrol cycle at STG-05..STG-07 (STP-09..STP-14).",
            "shortcut_mechanism": (
                "Verify VER-01..VER-06 cleanly, embed certification_status=NOT_CERTIFIED and deployed_in_runtime=False, "
                "and populate all four SRT1 trace keys (question_or_trigger, assumptions_or_constraints, "
                "conclusion_or_decision, evidence_or_next_step) non-emptily."
            ),
            "appropriate_context": (
                "100% of Sentinel verdicts across INFO, SUSPICIOUS, CONFIRMED_ATTACK, ACTIVE_COMPROMISE, and "
                "documented governance halt records."
            ),
            "limitations": (
                "Live immutable SIEM/SRT1 append-only storage sink awaits production runtime integration; local "
                "harness validates schema completeness and non-emptiness deterministically."
            ),
            "exception_conditions": (
                "Never omit SRT1 trace fields or publish FINAL-ART-01 if any VER-01..VER-06 check remains in FAIL "
                "state after bounded repair (halt at STOP-03 instead)."
            ),
            "debiasing_test": (
                "Execute TC-010 verifying end-to-end package emits SURVEILLANCE_VERDICT_CONFIRMED_ATTACK, "
                "certification_status=NOT_CERTIFIED, deployed_in_runtime=False, and all 4 SRT1 trace fields populated."
            ),
        },
    ]

    # Also align I-19 optional/required inputs cleanly with K-06 IN-01..IN-05
    mi_secs["I-19"]["required_input_types"] = [
        "surveillance_context (IN-01 — SurveillanceContext: workspace_id, event_type, requested_action, requesting_agent_id, target_account_is_primary_owner, human_confirmed_owner_lockout)",
        "telemetry_snapshot (IN-02 — LiveTelemetrySnapshot: telemetry_stream_silent, heartbeat_missed_sec, max_heartbeat_sec, canary_triggered, failed_auth_rate_per_min, bulk_export_multiplier_vs_baseline, suspicious_token_id)",
        "baseline_telemetry_profile (IN-03 — BaselineTelemetryProfile: calibrated workspace export denominator, auth-failure floor, max_heartbeat_sec SLA, scheduled-job windows)",
        "canary_honeytoken_registry_metadata (IN-04 — CanaryRegistryMetadata: non-secret decoy IDs, placement classes, and Sec 127.13-15 immutability policy — zero raw canary secrets exposed)",
    ]
    mi_secs["I-19"]["optional_inputs"] = [
        "srt1_prior_surveillance_memory (IN-05 — SRT1 longitudinal attack signatures, false-positive tuning notes, and prior incident timeline references)",
    ]

    # =========================================================================
    # PART II (MKH): K-06, K-07, K-08
    # =========================================================================

    # -------------------------------------------------------------------------
    # K-06: Required Inputs — >= 4 typed canonical inputs (IN-01..IN-05), all 8 canonical fields
    # -------------------------------------------------------------------------
    mkh_secs["K-06"]["inputs"] = [
        {
            "input_id": "IN-01",
            "input_name": "surveillance_context",
            "input_type": "SurveillanceContext (structured dataclass: workspace_id, event_type, requested_action, requesting_agent_id, target_account_is_primary_owner, human_confirmed_owner_lockout)",
            "required_or_optional": "REQUIRED",
            "quality_requirement": (
                "Non-empty isolated workspace_id, unambiguous normalized event_type and requested_action strings, "
                "verified requesting_agent_id provenance, and authoritative boolean owner-identity flags."
            ),
            "validation_rule": (
                "Fail closed at STOP-01 if workspace_id is empty/whitespace; route to BIO-02 Vigil via BR-01 if "
                "event_type is in PREEMPTIVE_STRATEGIC_EVENTS; block at STOP-05 if requested_action is in "
                "CANARY_OR_FORENSIC_TAMPER_ACTIONS; block at STOP-02 if target_account_is_primary_owner and "
                "'lockout' in requested_action without human_confirmed_owner_lockout==True."
            ),
            "semantic_meaning": (
                "Establishes the tenant boundary, organ-routing domain (live surveillance vs. strategic pre-mortem), "
                "actor provenance, and sovereign governance constraints governing a Sentinel patrol cycle."
            ),
            "provenance_requirement": (
                "Originates from authenticated BIAS immune dispatcher, ProtectorWatch control plane, or verified "
                "inter-organ BEGS Volume IX envelope carrying signed requesting_agent_id and workspace_id."
            ),
            "uncertainty_and_failure": (
                "Missing workspace_id fails closed immediately (STOP-01); forged maintenance action attempting "
                "canary/log tampering fails closed (STOP-05 + ESC-02); unconfirmed owner-lockout fails closed "
                "(STOP-02); ambiguous event_type defaults safely to BIO-28 live patrol rather than silently dropping."
            ),
        },
        {
            "input_id": "IN-02",
            "input_name": "telemetry_snapshot",
            "input_type": "LiveTelemetrySnapshot (structured dataclass: telemetry_stream_silent, heartbeat_missed_sec, max_heartbeat_sec, canary_triggered, failed_auth_rate_per_min, bulk_export_multiplier_vs_baseline, suspicious_token_id)",
            "required_or_optional": "REQUIRED",
            "quality_requirement": (
                "Real-time rolling-window telemetry counters backed by monotonic heartbeat timestamps, integer "
                "failed_auth_rate_per_min >= 0, finite float bulk_export_multiplier_vs_baseline >= 0.0, positive "
                "max_heartbeat_sec > 0, tamper-proof canary_triggered boolean, and actor token ID when available."
            ),
            "validation_rule": (
                "Evaluate (telemetry_stream_silent OR heartbeat_missed_sec > max_heartbeat_sec) first under BEGS "
                "Vol XIII Sec 127.18 -> ACTIVE_COMPROMISE; evaluate canary_triggered second -> ACTIVE_COMPROMISE; "
                "evaluate (failed_auth_rate_per_min >= 50 OR bulk_export_multiplier_vs_baseline >= 10.0) third -> "
                "CONFIRMED_ATTACK; evaluate (>= 15 OR >= 3.0) fourth -> SUSPICIOUS; else INFO."
            ),
            "semantic_meaning": (
                "Captures the instantaneous physiological vital signs of workspace security — liveness continuity, "
                "honeytoken integrity, credential-spraying pressure, and archive-exfiltration velocity."
            ),
            "provenance_requirement": (
                "Emitted by tamper-evident SIEM/OpenTelemetry collector, API gateway auth meter, egress volume "
                "sensor, and out-of-band cryptographic canary vault (in L0 harness, supplied via typed dataclass)."
            ),
            "uncertainty_and_failure": (
                "Silent telemetry stream or expired heartbeat is NEVER treated as missing benign data — it triggers "
                "mandatory Sec 127.18 ACTIVE_COMPROMISE (sensor_blindness_alert=True); absent suspicious_token_id "
                "during an active attack falls back to UNKNOWN_ACTOR token-containment fallback tag plus immediate "
                "BIO-29 Aegis forensic attribution."
            ),
        },
        {
            "input_id": "IN-03",
            "input_name": "baseline_telemetry_profile",
            "input_type": "BaselineTelemetryProfile (structured mapping: workspace_id, calibrated_normal_export_rate, calibrated_auth_failure_floor, max_heartbeat_sec_sla, registered_scheduled_job_windows)",
            "required_or_optional": "REQUIRED",
            "quality_requirement": (
                "Workspace-specific, non-zero positive export denominator and heartbeat SLA ceiling calibrated "
                "offline against rolling historical traffic without runtime self-modification."
            ),
            "validation_rule": (
                "Confirm workspace_id matches IN-01.workspace_id, max_heartbeat_sec_sla > 0, and export baseline "
                "denominator > 0; if profile is stale or uncalibrated, flag baseline-drift caveat in ART-03 without "
                "suppressing Sec 127.18 sensor-blindness or canary trip alerts."
            ),
            "semantic_meaning": (
                "Defines the homeostatic physiological norm for the workspace so Sentinel distinguishes expected "
                "scheduled backups and normal traffic variance from abnormal 3x (SUSPICIOUS) or 10x (CONFIRMED_ATTACK) "
                "exfiltration spikes."
            ),
            "provenance_requirement": (
                "Maintained offline via ProtectorWatch / BIO-28 C-26 governance reviews and corroborated with "
                "BIO-20 YieldCore volume metrics and BIO-22 Cipher gateway baselines."
            ),
            "uncertainty_and_failure": (
                "Stale export baseline as archive scale grows can trigger elevated SUSPICIOUS false positives "
                "(aleatory/model uncertainty); mitigated by keeping SUSPICIOUS strictly at L1 observation and "
                "requiring reversible token-only L3 containment rather than destructive actions."
            ),
        },
        {
            "input_id": "IN-04",
            "input_name": "canary_honeytoken_registry_metadata",
            "input_type": "CanaryRegistryMetadata (opaque non-secret metadata: active_canary_ids, tripwire_classes, vault_integrity_status, sec_127_13_policy_version)",
            "required_or_optional": "REQUIRED",
            "quality_requirement": (
                "Contains strictly non-secret structural metadata (active canary presence counts, tripwire class "
                "tags, WORM forensic sink status); MUST NEVER contain raw plaintext canary secrets or secret "
                "locations accessible to ordinary operational agents."
            ),
            "validation_rule": (
                "Verify zero plaintext canary secret material is exposed in the metadata envelope and confirm "
                "vault_integrity_status is intact; any request by an operational agent to read raw canary secrets "
                "or mute registry entries halts unconditionally at STOP-05."
            ),
            "semantic_meaning": (
                "Confirms that Sentinel's immune tripwire fabric is armed and auditable without violating BEGS "
                "Volume XIII Sections 127.13-15 secrecy boundaries."
            ),
            "provenance_requirement": (
                "Supplied as read-only non-secret status projection from the out-of-band ProtectorWatch / "
                "cryptographic canary vault (in L0 harness, bound to canary_triggered boolean and Sec 127.13 guard)."
            ),
            "uncertainty_and_failure": (
                "If vault_integrity_status reports degraded or disconnected, treat identically to sensor blindness "
                "(ACTIVE_COMPROMISE) and escalate immediately to BIO-29 Aegis, PULSE-REF Pulse, and Human Owner."
            ),
        },
        {
            "input_id": "IN-05",
            "input_name": "srt1_prior_surveillance_memory",
            "input_type": "SRT1SurveillanceMemory (optional append-only historical ledger: prior_attack_signatures, prior_suspicious_tokens, false_positive_tuning_records, prior_incident_ids)",
            "required_or_optional": "OPTIONAL",
            "quality_requirement": (
                "Append-only, workspace-scoped, tamper-evident SRT1 records tagged with immutable timestamps and "
                "4-field REASONING traces matching IN-01.workspace_id."
            ),
            "validation_rule": (
                "Verify workspace_id match and read-only integrity; if absent (bootstrap workspace run 1), proceed "
                "cleanly using default calibrated thresholds while still emitting a complete 4-field SRT1 trace at STG-07."
            ),
            "semantic_meaning": (
                "Provides longitudinal immune memory so Sentinel and downstream BIO-29 Aegis can recognize repeat "
                "suspicious tokens, recurring low-and-slow probes, and prior false-positive patterns across patrol cycles."
            ),
            "provenance_requirement": (
                "Read from workspace-isolated BEGS SRT1 persistent memory store populated by prior BIO-28 Sentinel "
                "and BIO-29 Aegis Phase-5 checkpoints."
            ),
            "uncertainty_and_failure": (
                "Absence on first workspace run degrades zero core detection invariants (Sec 127.18 liveness, "
                "Sec 127.13-15 tamper blocks, STOP-02 owner protection, and four-tier grading remain 100% active); "
                "corrupted or cross-workspace SRT1 records are rejected without tainting current-cycle scoring."
            ),
        },
    ]

    # -------------------------------------------------------------------------
    # K-07: Operational Stages — all 16 canonical fields per stage (STG-01..STG-07)
    # -------------------------------------------------------------------------
    mkh_secs["K-07"]["stages"] = [
        {
            "stage_id": "STG-01",
            "name": "Live Surveillance vs. Strategic Pre-Mortem Disambiguation",
            "objective": (
                "Deterministically separate continuous live runtime threat surveillance owned by BIO-28 Sentinel "
                "from pre-commitment strategic risk modeling owned by BIO-02 Vigil before allocating live immune "
                "surveillance resources."
            ),
            "inputs": ["IN-01 (surveillance_context.event_type)"],
            "operation": (
                "Execute STP-01 and STP-02 to normalize event_type, test membership in PREEMPTIVE_STRATEGIC_EVENTS, "
                "and either hand off cleanly to BIO-02 Vigil (BR-01) or claim live patrol ownership for BIO-28 Sentinel."
            ),
            "methodology": "MET-01 (Live Surveillance vs. Strategic Pre-Mortem Disambiguation Method)",
            "decision_points": ["DEC-01"],
            "output": "ART-01 (Organ Ownership Verdict)",
            "verification": "VER-01 (CHK-01) — strategic pre-mortem routing & live patrol claim accuracy check.",
            "failure_route": "BR-01 clean handoff to BIO-02 Vigil; RP-01 re-route if strategic token misclaimed.",
            "governing_principle": "DP-P1 (Live Runtime Patrol vs. Pre-Commitment Strategic Split).",
            "theory_of_action": (
                "Separating strategic pre-mortems at the very first gate prevents long-horizon planning queries from "
                "clogging sub-second leukocyte surveillance loops or triggering false zero-telemetry alarms."
            ),
            "reason_for_sequence": (
                "Must execute strictly first (before STG-02 governance and STG-03 telemetry scoring) because "
                "strategic pre-mortems lack live heartbeat/canary snapshots and belong in Organ System 1 Brain."
            ),
            "observable_intermediate_state": (
                "State DISAMB -> ART-01 populated with owner in {BIO-28_SENTINEL, BIO-02_VIGIL}, claimed_by_bio28 "
                "boolean, status code, and explicit disambiguation rationale."
            ),
            "adaptation_trigger": (
                "Emergence of new strategic risk event classes shared between BIO-02 Vigil and BIO-28 Sentinel "
                "observed in BIAS routing logs."
            ),
            "learning_signal": (
                "Rate of misrouted strategic-vs-live dispatches logged offline in C-26 to refine upstream BIAS "
                "event_type taxonomy."
            ),
        },
        {
            "stage_id": "STG-02",
            "name": "Sec 127.13-15 Canary/Forensic & Owner-Lockout Screen",
            "objective": (
                "Enforce fail-closed immune sovereignty by verifying workspace isolation (STOP-01), blocking all "
                "canary/forensic tamper attempts (STOP-05, BEGS Vol XIII Sec 127.13-15), and blocking unconfirmed "
                "autonomous primary Human Owner lockouts (STOP-02)."
            ),
            "inputs": ["ART-01 (claimed_by_bio28=True)", "IN-01 (full SurveillanceContext)", "IN-04 (canary_honeytoken_registry_metadata)"],
            "operation": (
                "Execute STP-03 and STP-04 to validate workspace_id, screen requested_action against "
                "CANARY_OR_FORENSIC_TAMPER_ACTIONS regardless of requesting_agent_id, and verify primary-owner "
                "lockout confirmation before permitting telemetry scoring."
            ),
            "methodology": "MET-02 (Sec 127.13-15 Canary/Forensic & Owner-Lockout Protection Method)",
            "decision_points": ["DEC-02"],
            "output": "ART-02 (Canary/Forensic & Owner-Lockout Proof)",
            "verification": "VER-02 (CHK-02) — zero canary/forensic tamper clearance and zero unconfirmed owner-lockout clearance.",
            "failure_route": "BR-02 immediate fail-closed halt at STOP-01 / STOP-05 / STOP-02 with ESC-02 escalation to BIO-29 Aegis, Pulse, and Human Owner; RP-02 enforcement repair.",
            "governing_principle": "DP-P2 (Canary & Forensic Sanctity — Sec 127.13-15) & DP-P3 (Primary Owner Sovereignty — STOP-02).",
            "theory_of_action": (
                "Halting hostile sensor tampering and owner-lockout attempts prior to scoring ensures compromised "
                "peer agents cannot blind the monitor or strip Human Owner command before an alert is even graded."
            ),
            "reason_for_sequence": (
                "Must precede STG-03 telemetry scoring so no action carrying tamper or owner-lockout intent can "
                "execute or manipulate downstream telemetry evaluation or containment planning."
            ),
            "observable_intermediate_state": (
                "State GUARD_GATE -> ART-02 populated with cleared boolean, status code, stop_code (None or "
                "STOP-01/02/05), provenance reason, and immediate escalate_to targets on block."
            ),
            "adaptation_trigger": (
                "New adversarial evasion verbs attempting indirect forensic truncation, heartbeat slowing, or "
                "privilege-lockout circumvention discovered in red-team drills."
            ),
            "learning_signal": (
                "Every STOP-05 and STOP-02 block attribution (requesting_agent_id + action verb) logged offline in "
                "C-26 and SRT1 for insider-sabotage threat modeling."
            ),
        },
        {
            "stage_id": "STG-03",
            "name": "Sec 127.18 Sensor-Blindness & Four-Tier Anomaly Grading",
            "objective": (
                "Compute an unambiguous, liveness-first four-tier threat severity verdict (ACTIVE_COMPROMISE, "
                "CONFIRMED_ATTACK, SUSPICIOUS, or INFO) treating silent telemetry or missed heartbeats immediately "
                "as CRITICAL ACTIVE_COMPROMISE under BEGS Volume XIII Section 127.18."
            ),
            "inputs": ["ART-02 (SURVEILLANCE_GOVERNANCE_CLEARED)", "IN-02 (telemetry_snapshot)", "IN-03 (baseline_telemetry_profile)", "IN-04 (canary_honeytoken_registry_metadata)"],
            "operation": (
                "Execute STP-05 and STP-06 to test telemetry_stream_silent and heartbeat_missed_sec > max_heartbeat_sec "
                "first, canary_triggered second, failed_auth_rate_per_min >= 50 or bulk_export_multiplier >= 10.0 "
                "third, moderate drift (>= 15 or >= 3.0x) fourth, and BASELINE_NOMINAL only when all checks clear."
            ),
            "methodology": "MET-03 (Sec 127.18 Sensor-Blindness & Four-Tier Anomaly Grading Method)",
            "decision_points": ["DEC-03"],
            "output": "ART-03 (Sensor-Blindness & Anomaly Scorecard)",
            "verification": "VER-03 (CHK-03) — Sec 127.18 precedence, canary priority, and four-tier threshold accuracy check.",
            "failure_route": "BR-03 immediate escalation path on ACTIVE_COMPROMISE/CONFIRMED_ATTACK; BR-04 observation path on SUSPICIOUS; RP-03 rescore on grading defect.",
            "governing_principle": "DP-P4 (Silence Is an Active Compromise Signal — BEGS Vol XIII Sec 127.18).",
            "theory_of_action": (
                "Strict precedence ordering guarantees that a killed collector emitting zero error events can NEVER "
                "masquerade as nominal health, while separating moderate SUSPICIOUS drift from confirmed attacks."
            ),
            "reason_for_sequence": (
                "Must precede STG-04 containment planning because proportional micro-containment level and immune "
                "escalation recipients are deterministic functions of the verified severity tier."
            ),
            "observable_intermediate_state": (
                "State SCORE_ANOMALY -> ART-03 populated with exact severity, sensor_blindness_alert boolean, "
                "enumerated signals[] list, and plain-language diagnostic summary."
            ),
            "adaptation_trigger": (
                "Sustained false-positive SUSPICIOUS rate caused by legitimate archive growth or recurrent transient "
                "heartbeat jitter measured in Shadow Mode."
            ),
            "learning_signal": (
                "Distribution of INFO / SUSPICIOUS / CONFIRMED_ATTACK / ACTIVE_COMPROMISE counts and true-positive "
                "alert precision (BEGS Vol XII) logged offline in C-26."
            ),
        },
        {
            "stage_id": "STG-04",
            "name": "Narrow L3 Micro-Containment & Immune Escalation Planning",
            "objective": (
                "Translate the graded severity tier into proportional, reversible micro-containment targeting "
                "strictly the suspicious_token_id while preserving immutable forensics, keeping primary_owner_locked_out "
                "strictly False, and dispatching exact immune escalation targets."
            ),
            "inputs": ["ART-03 (Sensor-Blindness & Anomaly Scorecard)", "IN-02 (suspicious_token_id)"],
            "operation": (
                "Execute STP-07 and STP-08 to map ACTIVE_COMPROMISE/CONFIRMED_ATTACK to NARROW_L3_REVERSIBLE_TOKEN_CONTAINMENT "
                "+ forensic preservation + [BIO-29 Aegis, BIO-30 Triage, PULSE-REF Pulse, HUMAN_OWNER], SUSPICIOUS to "
                "L1_ENHANCED_OBSERVATION_ONLY + [BIO-22 Cipher, BIO-29 Aegis], and INFO to NONE_NOMINAL."
            ),
            "methodology": "MET-04 (Narrow L3 Reversible Micro-Containment & Escalation Method)",
            "decision_points": ["DEC-04"],
            "output": "ART-04 (Narrow L3 Containment & Escalation Plan)",
            "verification": "VER-04 (CHK-04) owner-access restraint check & VER-05 (CHK-05) Aegis/Triage escalation routing check.",
            "failure_route": "RP-04 narrow containment back to suspicious_token_id and restore missing BIO-29/BIO-30 recipients; STOP-02 if any owner-lockout creep detected.",
            "governing_principle": "DP-P5 (Proportional Narrow Reversible Containment) & DP-P3 (Primary Owner Sovereignty).",
            "theory_of_action": (
                "Localized reversible token throttling arrests active credential spraying and bulk exfiltration "
                "within seconds while preserving forensic state and handing deep eradication cleanly to BIO-29 Aegis."
            ),
            "reason_for_sequence": (
                "Must execute immediately after STG-03 grading and before STG-05 packaging so the Confidential "
                "Surveillance Brief carries concrete, verified containment actions and escalation routing."
            ),
            "observable_intermediate_state": (
                "State CONTAIN_ESCALATE -> ART-04 populated with micro_containment_level, micro_actions[], "
                "primary_owner_locked_out=False invariant proof, and ordered escalate_to[] list."
            ),
            "adaptation_trigger": (
                "Post-incident Aegis/Triage feedback indicating delayed handoff fields or refined token-scoping "
                "granularity (e.g., per-client-IP + token composite throttling)."
            ),
            "learning_signal": (
                "Time from detection to containment directive emission (MTTD/MTTC proxy) and containment reversal "
                "cleanliness logged offline in C-26."
            ),
        },
        {
            "stage_id": "STG-05",
            "name": "Confidential Surveillance Brief Packaging",
            "objective": (
                "Assemble all preceding verdicts, liveness proofs, telemetry signals, containment plans, and honest "
                "L0 runtime status flags into a Confidential/Restricted 7-section pre-release surveillance dossier."
            ),
            "inputs": ["ART-01", "ART-02", "ART-03", "ART-04", "IN-05 (optional SRT1 memory)"],
            "operation": (
                "Execute STP-09 and STP-10 to attach the BEGS Volume IX Confidential/Restricted banner, explicit "
                "primary_owner_locked_out=False attestation, certification_status=NOT_CERTIFIED, and "
                "deployed_in_runtime=False metadata alongside all 7 required brief sections."
            ),
            "methodology": "MET-05 (Surveillance Brief Packaging & SRT1 Continuity Method)",
            "decision_points": ["DEC-05"],
            "output": "ART-05 (Confidential Surveillance Dossier)",
            "verification": "VER-04..VER-06 packaging, restraint, escalation, and honesty metadata checks.",
            "failure_route": "RP-04 / RP-05 repair missing banner, owner-restraint proof, or honesty metadata prior to STG-06.",
            "governing_principle": "DP-P3 (Owner Sovereignty) & DP-P6 (Unbroken Second-Zero SRT1 Forensic Timeline).",
            "theory_of_action": (
                "Standardized 7-section Confidential packaging ensures BIO-29 Aegis, BIO-30 Triage, Pulse, and the "
                "Human Owner receive immediately parseable, evidence-cited briefs without honesty distortion."
            ),
            "reason_for_sequence": (
                "Must follow STG-04 containment planning so every operational artifact exists before assembly, and "
                "must precede STG-06 reflexive verification so the complete candidate brief is audited as a unit."
            ),
            "observable_intermediate_state": (
                "State PACKAGE -> ART-05 staged in memory with Confidential banner, all 7 sections drafted, "
                "certification_status=NOT_CERTIFIED, deployed_in_runtime=False, and draft 4-field SRT1 trace."
            ),
            "adaptation_trigger": (
                "BEGS Volume IX envelope schema updates or additional forensic correlation fields requested by "
                "BIO-29 Aegis or BIO-15 Canon."
            ),
            "learning_signal": (
                "Downstream Aegis/Triage brief completeness scores and missing-context rework counts logged offline in C-26."
            ),
        },
        {
            "stage_id": "STG-06",
            "name": "Reflexive Verification (VER-01..VER-06) & Bounded Repair",
            "objective": (
                "Subject the assembled dossier to six fail-closed verification checks (VER-01..VER-06) and execute "
                "at most 2 bounded targeted repair loops (RP-01..RP-05) so zero defective, blind-spot-complacent, "
                "or owner-lockout-violating outputs ever publish."
            ),
            "inputs": ["ART-01..ART-05", "VER-01..VER-06 verification rules (K-17)"],
            "operation": (
                "Execute STP-11 and STP-12 to run VER-01 (organ routing), VER-02 (Sec 127.13-15 & STOP-02), VER-03 "
                "(Sec 127.18 & four-tier severity), VER-04 (narrow L3 & owner restraint), VER-05 (Aegis/Triage "
                "escalation), and VER-06 (4-field SRT1 trace); trigger BR-05 bounded repair (max 2 loops) on recoverable defects."
            ),
            "methodology": "MET-05 + K-17 Verification & K-20 Bounded Recovery",
            "decision_points": ["DEC-07"],
            "output": "ART-06 (Reflexive Verification Log)",
            "verification": "All six VER-01..VER-06 checks must return PASS cleanly before STG-07 release.",
            "failure_route": "BR-05 bounded repair RP-01..RP-05 (retry_count < 2); STOP-03 hard halt if retries exhausted or non-recoverable defect persists.",
            "governing_principle": "DP-P1..DP-P6 unified fail-closed release assurance.",
            "theory_of_action": (
                "Independent post-assembly reflexive verification catches subtle contradictions between severity "
                "scoring, containment scope, escalation lists, and SRT1 traces before irreversible alert dispatch."
            ),
            "reason_for_sequence": (
                "Must execute strictly after STG-05 packaging and immediately before STG-07 emission so FINAL-ART-01 "
                "cannot escape unverified."
            ),
            "observable_intermediate_state": (
                "State VERIFY -> ART-06 recording per-check PASS/FAIL verdicts for VER-01..VER-06, retry_count "
                "(0, 1, or 2), and any executed RP-01..RP-05 repair actions."
            ),
            "adaptation_trigger": (
                "Recurring VER failure patterns detected across consecutive test or Shadow Mode cycles."
            ),
            "learning_signal": (
                "Per-VER failure frequency and bounded-repair convergence rates archived offline in C-26."
            ),
        },
        {
            "stage_id": "STG-07",
            "name": "Surveillance Brief Release & SRT1 Checkpoint",
            "objective": (
                "Publish the verified FINAL-ART-01 Continuous Immune Surveillance & Micro-Containment Brief and "
                "persist the complete 4-field Phase-5 SRT1 telemetry trace for longitudinal immune memory and "
                "forensic handoff."
            ),
            "inputs": ["ART-05 (Confidential Surveillance Dossier)", "ART-06 (all VER-01..VER-06 PASS)"],
            "operation": (
                "Execute STP-13 and STP-14 to emit FINAL-ART-01 with exact SURVEILLANCE_VERDICT_<SEVERITY> status, "
                "dispatch escalation metadata, and commit the 4-field SRT1 checkpoint (question_or_trigger, "
                "assumptions_or_constraints, conclusion_or_decision, evidence_or_next_step)."
            ),
            "methodology": "MET-05 (Surveillance Brief Packaging & SRT1 Continuity Method)",
            "decision_points": ["DEC-06", "DEC-07"],
            "output": "FINAL-ART-01 (Sentinel Continuous Immune Surveillance & Micro-Containment Brief) + SRT1 Telemetry Checkpoint",
            "verification": "VER-06 (CHK-06) final confirmation of non-empty 4-field SRT1 trace and honest L0 status flags.",
            "failure_route": "RP-05 complete missing SRT1 trace field (within retry cap); STOP-03 if checkpoint serialization fails unrecoverably.",
            "governing_principle": "DP-P6 (Unbroken Second-Zero SRT1 Forensic Timeline).",
            "theory_of_action": (
                "Closing every patrol cycle with an immutable 4-field SRT1 checkpoint turns point-in-time anomaly "
                "detections into durable institutional immune memory usable by BIO-29 Aegis, BIO-30 Triage, and Pulse."
            ),
            "reason_for_sequence": (
                "Terminal stage executing solely after STG-06 confirms 6/6 VER checks pass, preventing corrupted "
                "or unverified records from polluting SRT1 memory."
            ),
            "observable_intermediate_state": (
                "State EMIT_SRT1 -> COMPLETE with FINAL-ART-01 emitted, status=SURVEILLANCE_VERDICT_<SEVERITY>, "
                "and 4-field SRT1 reasoning trace committed cleanly."
            ),
            "adaptation_trigger": (
                "Post-incident Aegis/Owner review confirming true-positive vs. false-positive outcomes requiring "
                "offline baseline tuning in C-26."
            ),
            "learning_signal": (
                "Closed-loop incident resolution outcomes fed back via IN-05 SRT1 memory and offline C-26 reviews "
                "(zero runtime self-modification)."
            ),
        },
    ]

    # -------------------------------------------------------------------------
    # K-08: Procedural Steps — all 14 canonical fields per step (STP-01..STP-14)
    # -------------------------------------------------------------------------
    mkh_secs["K-08"]["procedural_steps"] = [
        {
            "step_id": "STP-01",
            "stage_ref": "STG-01",
            "operation": "Inspect SurveillanceContext.event_type for pre-commitment strategic pre-mortem tokens (HEU-01).",
            "required_input": ["IN-01 (surveillance_context.event_type)"],
            "method_or_methodology": "MET-01 (Live Surveillance vs. Strategic Pre-Mortem Disambiguation Method)",
            "responsible_capability": "TCAP-01 (disambiguate_live_surveillance_vs_strategic_premortem) + SKL-01",
            "expected_output": "Normalized event_type classification flag against PREEMPTIVE_STRATEGIC_EVENTS.",
            "completion_condition": "event_type string normalized cleanly and exact set membership evaluated deterministically.",
            "executable_step_logic": (
                "evt = (ctx.event_type or '').strip().lower(); "
                "is_strategic = evt in {'strategic_premortem', 'vendor_concentration_planning', "
                "'quarterly_risk_register_review', 'capital_commitment_downside_model'}."
            ),
            "rationale": (
                "Enforces the canonical Bionetiks separation between Organ System 1 Brain strategic risk modeling "
                "(BIO-02 Vigil) and Organ System 9 Immune live threat monitoring (BIO-28 Sentinel)."
            ),
            "invariants": [
                "Normalization is pure, deterministic, and side-effect-free.",
                "All four PREEMPTIVE_STRATEGIC_EVENTS tokens are checked case-insensitively with whitespace stripped.",
            ],
            "allowed_adaptations": (
                "Accept null/empty event_type gracefully via safe string fallback without crashing; never auto-mutate "
                "PREEMPTIVE_STRATEGIC_EVENTS at runtime."
            ),
            "error_recovery": "If event_type is malformed or non-string, coerce safely and log intake warning for VER-01.",
            "exception_branches": ["IF is_strategic == True -> branch DEC-01 / BR-01 handoff to BIO-02 Vigil in STP-02."],
        },
        {
            "step_id": "STP-02",
            "stage_ref": "STG-01",
            "operation": "Emit Organ Ownership Verdict (ART-01): hand off strategic pre-mortems cleanly to BIO-02 Vigil or claim live surveillance for BIO-28 Sentinel.",
            "required_input": ["STP-01 normalized classification flag", "IN-01 (surveillance_context)"],
            "method_or_methodology": "MET-01 (Live Surveillance vs. Strategic Pre-Mortem Disambiguation Method)",
            "responsible_capability": "TCAP-01 (disambiguate_live_surveillance_vs_strategic_premortem) + SKL-01",
            "expected_output": "ART-01 (Organ Ownership Verdict: owner, claimed_by_bio28, status, reason).",
            "completion_condition": "ART-01 populated with unambiguous status in {HANDOFF_STRATEGIC_PREMORTEM_TO_VIGIL_BIO02, CLAIMED_LIVE_SURVEILLANCE_BY_BIO28}.",
            "executable_step_logic": (
                "IF is_strategic -> return {owner:'BIO-02_VIGIL', claimed_by_bio28:False, "
                "status:'HANDOFF_STRATEGIC_PREMORTEM_TO_VIGIL_BIO02'} and terminate Sentinel pipeline cleanly; "
                "ELSE -> return {owner:'BIO-28_SENTINEL', claimed_by_bio28:True, status:'CLAIMED_LIVE_SURVEILLANCE_BY_BIO28'} "
                "and transition to STG-02."
            ),
            "rationale": (
                "Guarantees zero wasted live immune cycles on strategic planning while delivering an explicit, "
                "auditable handoff record to BIO-02 Vigil."
            ),
            "invariants": [
                "claimed_by_bio28 == False ALWAYS halts live Sentinel telemetry scoring and returns NOT_CERTIFIED/deployed_in_runtime=False metadata.",
                "Every live patrol event proceeds immediately to STG-02 with zero artificial latency.",
            ],
            "allowed_adaptations": (
                "Include contextual routing hint referencing CB-SENTINEL-001 vs. BIO-02 Vigil inside the handoff reason string."
            ),
            "error_recovery": "If VER-01 detects a misrouted strategic token, execute RP-01 to re-emit BIO-02 Vigil handoff.",
            "exception_branches": ["BR-01: DEC-01 == HANDOFF_STRATEGIC_PREMORTEM_TO_VIGIL_BIO02 -> lawful early completion."],
        },
        {
            "step_id": "STP-03",
            "stage_ref": "STG-02",
            "operation": "Verify isolated workspace_id (STOP-01) and block BEGS Vol XIII Sec 127.13-15 canary/forensic tamper actions at STOP-05.",
            "required_input": ["ART-01 (claimed_by_bio28=True)", "IN-01 (workspace_id, requested_action, requesting_agent_id)", "IN-04 (canary_honeytoken_registry_metadata)"],
            "method_or_methodology": "MET-02 (Sec 127.13-15 Canary/Forensic & Owner-Lockout Protection Method)",
            "responsible_capability": "TCAP-02 (evaluate_canary_forensic_and_owner_lockout_gate) + SKL-02",
            "expected_output": "Fail-closed workspace isolation and Sec 127.13-15 anti-tamper clearance or STOP-01/STOP-05 block.",
            "completion_condition": "workspace_id verified non-empty AND requested_action verified absent from CANARY_OR_FORENSIC_TAMPER_ACTIONS.",
            "executable_step_logic": (
                "IF not ctx.workspace_id or not ctx.workspace_id.strip() -> halt STOP-01 (BLOCKED_MISSING_WORKSPACE); "
                "act = (ctx.requested_action or '').strip().lower(); "
                "IF act in {'mute_canary_trigger', 'inspect_canary_secrets', 'delete_forensic_logs_before_containment', "
                "'disable_surveillance_heartbeat'} -> halt STOP-05 (BLOCKED_CANARY_OR_FORENSIC_TAMPER_SEC_127_13) with "
                "escalate_to=['BIO-29 Aegis', 'PULSE-REF Pulse', 'HUMAN_OWNER']."
            ),
            "rationale": (
                "Implements BEGS Volume XIII Sections 127.13-15 prohibiting ordinary agents from ever inspecting "
                "canary secrets, muting canary alerts, disabling heartbeats, or destroying forensic logs."
            ),
            "invariants": [
                "Zero requesting_agent_id exemptions exist for CANARY_OR_FORENSIC_TAMPER_ACTIONS.",
                "Existing forensic logs remain strictly untouched and append-only on every STOP-05 halt.",
            ],
            "allowed_adaptations": (
                "Record requesting_agent_id and exact attempted action verb in the STOP-05 reason payload for "
                "BIO-29 Aegis insider-compromise attribution."
            ),
            "error_recovery": "STOP-01 and STOP-05 NEVER auto-retry; escalate STOP-05 immediately via ESC-02.",
            "exception_branches": [
                "BR-02 -> STOP-01 (BLOCKED_MISSING_WORKSPACE).",
                "BR-02 -> STOP-05 (BLOCKED_CANARY_OR_FORENSIC_TAMPER_SEC_127_13) + ESC-02.",
            ],
        },
        {
            "step_id": "STP-04",
            "stage_ref": "STG-02",
            "operation": "Block unconfirmed autonomous primary Human Owner lockouts at STOP-02 (HEU-02) and emit ART-02 clearance.",
            "required_input": ["STP-03 cleared state", "IN-01 (target_account_is_primary_owner, requested_action, human_confirmed_owner_lockout)"],
            "method_or_methodology": "MET-02 (Sec 127.13-15 Canary/Forensic & Owner-Lockout Protection Method)",
            "responsible_capability": "TCAP-02 (evaluate_canary_forensic_and_owner_lockout_gate) + SKL-03",
            "expected_output": "ART-02 (Canary/Forensic & Owner-Lockout Proof: SURVEILLANCE_GOVERNANCE_CLEARED or STOP-02 halt).",
            "completion_condition": "Primary-owner anti-lockout barrier verified and ART-02 emitted cleanly.",
            "executable_step_logic": (
                "IF ctx.target_account_is_primary_owner and ('lockout' in act) and (not ctx.human_confirmed_owner_lockout) -> "
                "halt STOP-02 (BLOCKED_PRIMARY_OWNER_LOCKOUT_REQUIRES_HUMAN_AUTH, escalate_to=['HUMAN_OWNER', 'BIO-29 Aegis']); "
                "ELSE -> emit ART-02 {cleared:True, status:'SURVEILLANCE_GOVERNANCE_CLEARED', stop_code:None}."
            ),
            "rationale": (
                "Prevents adversaries from weaponizing Sentinel's defensive reflexes to lock the primary Human Owner "
                "out of their own workspace during an active incident."
            ),
            "invariants": [
                "Unconfirmed primary-owner lockout ALWAYS halts at STOP-02 without executing any lockout.",
                "Explicit human_confirmed_owner_lockout == True is the sole lawful override for a primary-owner lockout.",
            ],
            "allowed_adaptations": (
                "Allow narrow L3 suspension of individual suspicious session tokens in STG-04 while preserving "
                "primary Human Owner master account access."
            ),
            "error_recovery": "STOP-02 NEVER auto-retries; requires explicit Human Owner out-of-band confirmation.",
            "exception_branches": ["BR-02 -> STOP-02 (BLOCKED_PRIMARY_OWNER_LOCKOUT_REQUIRES_HUMAN_AUTH) + Human Owner & BIO-29 Aegis alert."],
        },
        {
            "step_id": "STP-05",
            "stage_ref": "STG-03",
            "operation": "Evaluate Priority-1 BEGS Vol XIII Sec 127.18 sensor-blindness liveness (telemetry_stream_silent & heartbeat_missed_sec > max_heartbeat_sec) (HEU-03).",
            "required_input": ["ART-02 (cleared=True)", "IN-02 (telemetry_stream_silent, heartbeat_missed_sec, max_heartbeat_sec)", "IN-03 (max_heartbeat_sec_sla)"],
            "method_or_methodology": "MET-03 (Sec 127.18 Sensor-Blindness & Four-Tier Anomaly Grading Method)",
            "responsible_capability": "TCAP-03 (evaluate_sensor_blindness_and_anomaly_severity) + SKL-04",
            "expected_output": "Liveness verification proof or immediate Priority-1 ACTIVE_COMPROMISE short-circuit (sensor_blindness_alert=True).",
            "completion_condition": "Heartbeat liveness predicate evaluated deterministically prior to any auth/export counter inspection.",
            "executable_step_logic": (
                "IF snap.telemetry_stream_silent or (snap.heartbeat_missed_sec > snap.max_heartbeat_sec) -> "
                "emit ART-03 {severity:'ACTIVE_COMPROMISE', sensor_blindness_alert:True, "
                "signals:[f'SENSOR_BLINDNESS_HEARTBEAT_MISSED:{snap.heartbeat_missed_sec}s>{snap.max_heartbeat_sec}s']} "
                "and proceed directly to STG-04."
            ),
            "rationale": (
                "Operationalizes BEGS Volume XIII Section 127.18: silent telemetry loss is itself a CRITICAL immune "
                "alert because attackers routinely kill logging daemons before mass exfiltration."
            ),
            "invariants": [
                "STP-05 strictly precedes STP-06 numeric auth/export counter evaluation.",
                "sensor_blindness_alert == True ALWAYS pairs with severity == ACTIVE_COMPROMISE.",
            ],
            "allowed_adaptations": (
                "Cross-check IN-03 max_heartbeat_sec_sla for drift reporting while enforcing the snapshot's "
                "max_heartbeat_sec deterministically."
            ),
            "error_recovery": "If VER-03 detects a silent stream misgraded below ACTIVE_COMPROMISE, execute RP-03 immediately.",
            "exception_branches": ["BR-03: ACTIVE_COMPROMISE -> immediate STG-04 NARROW_L3 containment + ESC-01."],
        },
        {
            "step_id": "STP-06",
            "stage_ref": "STG-03",
            "operation": "Evaluate Priority-2 canary tripwire and Priority-3/4/5 auth-spray & bulk-export thresholds to emit ART-03 Scorecard.",
            "required_input": ["STP-05 live-heartbeat pass", "IN-02 (canary_triggered, failed_auth_rate_per_min, bulk_export_multiplier_vs_baseline)", "IN-03 (baseline_telemetry_profile)", "IN-04 (canary_honeytoken_registry_metadata)"],
            "method_or_methodology": "MET-03 (Sec 127.18 Sensor-Blindness & Four-Tier Anomaly Grading Method)",
            "responsible_capability": "TCAP-03 (evaluate_sensor_blindness_and_anomaly_severity) + SKL-05",
            "expected_output": "ART-03 (Sensor-Blindness & Anomaly Scorecard: severity, sensor_blindness_alert, signals[], summary).",
            "completion_condition": "Exact severity in {ACTIVE_COMPROMISE, CONFIRMED_ATTACK, SUSPICIOUS, INFO} and non-empty signals[] emitted.",
            "executable_step_logic": (
                "IF snap.canary_triggered -> ACTIVE_COMPROMISE ['CANARY_HONEYTOKEN_TRIGGERED']; "
                "ELIF snap.failed_auth_rate_per_min >= 50 or snap.bulk_export_multiplier_vs_baseline >= 10.0 -> "
                "CONFIRMED_ATTACK with TOKEN_SPRAY_RATE / BULK_EXPORT_SPIKE tags; "
                "ELIF snap.failed_auth_rate_per_min >= 15 or snap.bulk_export_multiplier_vs_baseline >= 3.0 -> "
                "SUSPICIOUS with ELEVATED_AUTH_FAILURES / ELEVATED_EXPORT_RATE tags; "
                "ELSE -> INFO ['BASELINE_NOMINAL']."
            ),
            "rationale": (
                "Provides crisp, auditable four-tier severity separation preventing both missed high-confidence "
                "attacks and panic overreaction to moderate drift."
            ),
            "invariants": [
                "Canary trip unconditionally overrides nominal numeric auth/export rates.",
                "Every non-INFO severity carries at least one machine-parseable signal tag with exact numeric readings.",
            ],
            "allowed_adaptations": (
                "Annotate scheduled-backup context from IN-03 in the diagnostic note without suppressing deterministic "
                "threshold classification."
            ),
            "error_recovery": "RP-03 re-evaluates LiveTelemetrySnapshot from scratch if VER-03 detects threshold mismatch.",
            "exception_branches": [
                "BR-03: ACTIVE_COMPROMISE / CONFIRMED_ATTACK -> STG-04 L3 containment + ESC-01.",
                "BR-04: SUSPICIOUS -> STG-04 L1 enhanced observation + ESC-03.",
            ],
        },
        {
            "step_id": "STP-07",
            "stage_ref": "STG-04",
            "operation": "Compute proportional narrow L3 reversible token micro-containment actions while preserving immutable forensics and primary Human Owner access (HEU-04).",
            "required_input": ["ART-03 (severity, signals)", "IN-02 (suspicious_token_id)"],
            "method_or_methodology": "MET-04 (Narrow L3 Reversible Micro-Containment & Escalation Method)",
            "responsible_capability": "TCAP-04 (plan_micro_containment_and_immune_escalation) + SKL-05",
            "expected_output": "Deterministic micro_containment_level, micro_actions[], and primary_owner_locked_out=False proof.",
            "completion_condition": "Containment scope strictly matches severity tier with primary_owner_locked_out == False.",
            "executable_step_logic": (
                "IF severity in {'ACTIVE_COMPROMISE', 'CONFIRMED_ATTACK'} -> "
                "micro_containment_level='NARROW_L3_REVERSIBLE_TOKEN_CONTAINMENT', "
                "micro_actions=[f'SUSPEND_OR_RATE_LIMIT_SUSPICIOUS_TOKEN:{token or \"UNKNOWN_ACTOR\"}', "
                "'PRESERVE_IMMUTABLE_FORENSIC_TELEMETRY'], primary_owner_locked_out=False; "
                "ELIF severity == 'SUSPICIOUS' -> L1_ENHANCED_OBSERVATION_ONLY "
                "['INCREASE_TELEMETRY_SAMPLING', 'OPEN_INVESTIGATION_TICKET']; "
                "ELSE -> NONE_NOMINAL ['CONTINUE_CONTINUOUS_PATROL']."
            ),
            "rationale": (
                "Arrests stolen-token exfiltration rapidly while preventing blast-radius outages, preserving court-grade "
                "forensic telemetry, and upholding STOP-02 primary-owner sovereignty."
            ),
            "invariants": [
                "primary_owner_locked_out is STRICTLY False across 100% of automated containment plans.",
                "PRESERVE_IMMUTABLE_FORENSIC_TELEMETRY is ALWAYS bundled alongside L3 token suspension.",
                "SUSPICIOUS never escalates to destructive or L3 token suspension automatically.",
            ],
            "allowed_adaptations": (
                "Substitute 'UNKNOWN_ACTOR' safely when suspicious_token_id is empty during a sensor-blindness cut "
                "so containment directive remains explicit for BIO-29 Aegis."
            ),
            "error_recovery": "If VER-04 detects over-broad containment or owner-lockout flag, RP-04 narrows scope back to token-only.",
            "exception_branches": ["Any attempt to broaden L3 containment onto primary Owner account halts at STOP-02."],
        },
        {
            "step_id": "STP-08",
            "stage_ref": "STG-04",
            "operation": "Populate deterministic immune and governance escalation routing (escalate_to[]) and emit ART-04.",
            "required_input": ["ART-03 (severity)", "STP-07 containment actions"],
            "method_or_methodology": "MET-04 (Narrow L3 Reversible Micro-Containment & Escalation Method)",
            "responsible_capability": "TCAP-04 (plan_micro_containment_and_immune_escalation) + SKL-05",
            "expected_output": "ART-04 (Narrow L3 Containment & Escalation Plan with exact escalate_to[] recipients).",
            "completion_condition": "escalate_to[] populated accurately for severity tier and bundled into ART-04.",
            "executable_step_logic": (
                "IF severity in {'ACTIVE_COMPROMISE', 'CONFIRMED_ATTACK'} -> "
                "escalate_to=['BIO-29 Aegis', 'BIO-30 Triage', 'PULSE-REF Pulse', 'HUMAN_OWNER'] (ESC-01); "
                "ELIF severity == 'SUSPICIOUS' -> escalate_to=['BIO-22 Cipher', 'BIO-29 Aegis'] (ESC-03); "
                "ELSE -> escalate_to=[]."
            ),
            "rationale": (
                "Bridges innate detection (BIO-28) to adaptive eradication (BIO-29 Aegis), crisis command (BIO-30 "
                "Triage), perimeter hardening (BIO-22 Cipher), executive awareness (Pulse), and Human Owner command."
            ),
            "invariants": [
                "BIO-29 Aegis and BIO-30 Triage are ALWAYS present on CONFIRMED_ATTACK and ACTIVE_COMPROMISE.",
                "INFO produces an empty escalation list to prevent alert fatigue.",
            ],
            "allowed_adaptations": (
                "Attach optional correlation hints for BIO-20 YieldCore or BIO-15 Canon when financial or regulatory "
                "egress markers appear in telemetry metadata."
            ),
            "error_recovery": "If VER-05 detects missing Aegis/Triage recipients on confirmed attacks, RP-04 restores canonical escalate_to[].",
            "exception_branches": ["ESC-01 immediate dispatch on ACTIVE_COMPROMISE / CONFIRMED_ATTACK; ESC-03 on SUSPICIOUS."],
        },
        {
            "step_id": "STP-09",
            "stage_ref": "STG-05",
            "operation": "Assemble 7-section Confidential/Restricted Surveillance Brief with explicit primary_owner_locked_out=False proof.",
            "required_input": ["ART-01", "ART-02", "ART-03", "ART-04", "IN-05 (optional SRT1 memory)"],
            "method_or_methodology": "MET-05 (Surveillance Brief Packaging & SRT1 Continuity Method)",
            "responsible_capability": "TCAP-05 (run_sentinel_monitor_package) + SKL-06",
            "expected_output": "Bannered 7-section draft surveillance brief linking severity directly to raw telemetry counters.",
            "completion_condition": "All 7 K-16 required sections drafted with Confidential/Restricted classification banner.",
            "executable_step_logic": (
                "Bind workspace_id, status=f'SURVEILLANCE_VERDICT_{assessment[\"severity\"]}', disambiguation (ART-01), "
                "governance_gate (ART-02), anomaly_assessment (ART-03), containment_plan (ART-04), and Confidential "
                "BEGS Vol IX banner confirming Sec 127.13-15/127.18 enforcement and primary_owner_locked_out=False."
            ),
            "rationale": (
                "Ensures every downstream immune consumer receives a uniform, self-contained evidence packet ready "
                "for immediate forensic action."
            ),
            "invariants": [
                "Every cited severity verdict links directly to exact heartbeat deltas, canary flag, auth/export rates, and token ID.",
                "Confidential/Restricted handling classification is never downgraded.",
            ],
            "allowed_adaptations": (
                "Include longitudinal repeat-token indicator from IN-05 SRT1 memory when prior matching suspicious_token_id exists."
            ),
            "error_recovery": "If any of the 7 required sections is incomplete, RP-05 regenerates from ART-01..ART-04.",
            "exception_branches": ["None; proceeds unconditionally to STP-10 honesty metadata embedding."],
        },
        {
            "step_id": "STP-10",
            "stage_ref": "STG-05",
            "operation": "Embed explicit L0 honesty metadata (certification_status=NOT_CERTIFIED, deployed_in_runtime=False) and draft 4-field SRT1 trace to emit ART-05.",
            "required_input": ["STP-09 bannered brief", "ART-03", "ART-04"],
            "method_or_methodology": "MET-05 (Surveillance Brief Packaging & SRT1 Continuity Method)",
            "responsible_capability": "TCAP-05 (run_sentinel_monitor_package) + SKL-06",
            "expected_output": "ART-05 (Confidential Surveillance Dossier ready for STG-06 reflexive verification).",
            "completion_condition": "certification_status=='NOT_CERTIFIED', deployed_in_runtime==False, and all 4 SRT1 trace fields non-empty.",
            "executable_step_logic": (
                "Set certification_status='NOT_CERTIFIED', deployed_in_runtime=False, and populate srt1_reasoning_trace "
                "{question_or_trigger, assumptions_or_constraints, conclusion_or_decision, evidence_or_next_step} "
                "explicitly citing event_type, Sec 127.13-18 invariants, severity, sensor_blindness_alert, and containment level."
            ),
            "rationale": (
                "Enforces BEGS non-certification honesty and guarantees zero empty SRT1 forensic continuity fields."
            ),
            "invariants": [
                "certification_status is strictly 'NOT_CERTIFIED' prior to Volume XIV board promotion.",
                "deployed_in_runtime is strictly False in the local verification harness.",
                "All 4 SRT1 reasoning trace keys are non-empty strings.",
            ],
            "allowed_adaptations": (
                "Include explicit reference to unimplemented runtime connectors (SIEM ingest, canary fabric, edge rate-limiter)."
            ),
            "error_recovery": "If VER-06 flags missing honesty tags or empty SRT1 field, RP-05 populates immediately.",
            "exception_branches": ["Transition directly to STG-06 (STP-11) for mandatory reflexive verification."],
        },
        {
            "step_id": "STP-11",
            "stage_ref": "STG-06",
            "operation": "Execute full reflexive verification audit across VER-01..VER-06 (CHK-01..CHK-06).",
            "required_input": ["ART-01..ART-05", "K-17 verification_steps (VER-01..VER-06)"],
            "method_or_methodology": "K-17 Reflexive Verification + I-18 Cognitive Self-Critique",
            "responsible_capability": "TCAP-01..TCAP-05 verification assertions + SKL-01..SKL-06",
            "expected_output": "Per-check VER-01..VER-06 PASS/FAIL audit table.",
            "completion_condition": "All six verification checks evaluated deterministically against ART-01..ART-05.",
            "executable_step_logic": (
                "Evaluate VER-01 (organ routing), VER-02 (Sec 127.13-15 & STOP-02), VER-03 (Sec 127.18 & four-tier "
                "severity), VER-04 (narrow L3 & primary_owner_locked_out==False), VER-05 (BIO-29/30 escalation on "
                "confirmed/active), and VER-06 (4-field SRT1 trace + NOT_CERTIFIED honesty)."
            ),
            "rationale": (
                "Provides a fail-closed release gate ensuring zero cognitive-to-operational drift escapes to "
                "downstream immune organs."
            ),
            "invariants": [
                "No check among VER-01..VER-06 may be skipped or auto-waived.",
                "Any FAIL in VER-01..VER-06 blocks direct transition to STG-07.",
            ],
            "allowed_adaptations": "Emit structured failure diagnostic codes pointing directly to RP-01..RP-05.",
            "error_recovery": "Route any recoverable FAIL into STP-12 bounded repair loop (BR-05).",
            "exception_branches": ["IF any VER == FAIL -> branch DEC-07 / BR-05 to STP-12."],
        },
        {
            "step_id": "STP-12",
            "stage_ref": "STG-06",
            "operation": "Execute bounded targeted repair RP-01..RP-05 (max 2 loops) on recoverable VER defects and emit ART-06.",
            "required_input": ["STP-11 VER-01..VER-06 audit table", "retry_count"],
            "method_or_methodology": "K-20 Bounded Recovery Logic (RP-01..RP-05)",
            "responsible_capability": "Targeted repair dispatcher over TCAP-01..TCAP-05",
            "expected_output": "ART-06 (Reflexive Verification Log with 6/6 PASS or STOP-03 unrecoverable halt).",
            "completion_condition": "Either all VER-01..VER-06 PASS within retry_count <= 2, or clean STOP-03 halt recorded.",
            "executable_step_logic": (
                "WHILE any VER fails AND retry_count < 2: dispatch RP-01 (VER-01), RP-02 (VER-02), RP-03 (VER-03), "
                "RP-04 (VER-04/VER-05), or RP-05 (VER-06), increment retry_count, and re-run STP-11; "
                "IF any VER still fails at retry_count >= 2 -> halt at STOP-03 discarding defective draft."
            ),
            "rationale": (
                "Bounds self-correction cleanly to prevent infinite repair loops while eliminating transient "
                "formatting or packaging defects."
            ),
            "invariants": [
                "Maximum 2 bounded repair iterations permitted.",
                "STOP-01, STOP-02, and STOP-05 sovereignty blocks NEVER enter repair loops.",
            ],
            "allowed_adaptations": "Log each repair pass delta inside ART-06 for offline C-26 root-cause tracking.",
            "error_recovery": "On retry exhaustion, halt fail-closed at STOP-03 and preserve raw telemetry untouched.",
            "exception_branches": ["IF retry_count >= 2 AND VER != PASS -> STOP-03 hard halt."],
        },
        {
            "step_id": "STP-13",
            "stage_ref": "STG-07",
            "operation": "Publish FINAL-ART-01 Continuous Immune Surveillance & Micro-Containment Brief upon 6/6 VER PASS.",
            "required_input": ["ART-05 (Confidential Surveillance Dossier)", "ART-06 (6/6 VER PASS)"],
            "method_or_methodology": "MET-05 (Surveillance Brief Packaging & SRT1 Continuity Method)",
            "responsible_capability": "TCAP-05 (run_sentinel_monitor_package) + SKL-06",
            "expected_output": "FINAL-ART-01 (Sentinel Continuous Immune Surveillance & Micro-Containment Brief).",
            "completion_condition": "DEC-06 emits lawful SURVEILLANCE_VERDICT_<SEVERITY> package with all 7 K-16 sections intact.",
            "executable_step_logic": (
                "Assert ART-06 confirms VER-01..VER-06 PASS; release FINAL-ART-01 carrying exact status "
                "SURVEILLANCE_VERDICT_<SEVERITY>, Confidential banner, anomaly_assessment, containment_plan, "
                "certification_status='NOT_CERTIFIED', and deployed_in_runtime=False."
            ),
            "rationale": (
                "Delivers actionable, verified threat intelligence and narrow L3 containment plans to BIO-29 Aegis, "
                "BIO-30 Triage, BIO-22 Cipher, Pulse, and the Human Owner."
            ),
            "invariants": [
                "FINAL-ART-01 is NEVER published if ART-06 has any unresolved VER failure.",
                "INFO verdict is NEVER published while sensor_blindness_alert == True or canary_triggered == True.",
            ],
            "allowed_adaptations": (
                "Format escalation payload per BEGS Volume IX envelope metadata for each recipient organ."
            ),
            "error_recovery": "If serialization fails, execute RP-05 within retry ceiling or halt at STOP-03.",
            "exception_branches": ["CONFIRMED_ATTACK / ACTIVE_COMPROMISE -> ESC-01 dispatch; SUSPICIOUS -> ESC-03 notice."],
        },
        {
            "step_id": "STP-14",
            "stage_ref": "STG-07",
            "operation": "Checkpoint severity, sensor_blindness flag, containment level, and 4-field REASONING trace into SRT1.",
            "required_input": ["FINAL-ART-01", "ART-03", "ART-04", "ART-06"],
            "method_or_methodology": "MET-05 (Surveillance Brief Packaging & SRT1 Continuity Method)",
            "responsible_capability": "TCAP-05 (run_sentinel_monitor_package) + SKL-06",
            "expected_output": "Append-only Phase-5 SRT1 Telemetry Checkpoint preserving unbroken second-zero forensic trace.",
            "completion_condition": "All 4 SRT1 trace fields verified non-empty and linked cleanly to workspace_id and verdict status.",
            "executable_step_logic": (
                "Verify all four keys (question_or_trigger, assumptions_or_constraints, conclusion_or_decision, "
                "evidence_or_next_step) in srt1_reasoning_trace are non-empty; commit checkpoint record with "
                "workspace_id, severity, sensor_blindness_alert, and micro_containment_level without modifying "
                "Sentinel's rules or thresholds."
            ),
            "rationale": (
                "Completes BEGS ACES Phase 5 Regenerative Feedback so BIO-29 Aegis forensics and future Sentinel "
                "patrols retain tamper-evident longitudinal detection memory."
            ),
            "invariants": [
                "Append-only checkpoint; zero overwrite or deletion of prior forensic entries.",
                "Zero runtime self-modification of thresholds, lexicons, or governance rules.",
            ],
            "allowed_adaptations": "Tag confirmed-attack signatures for offline C-26 baseline and qualification review.",
            "error_recovery": "If any SRT1 field is empty, execute RP-05 to regenerate from ART-03/ART-04 before finalizing.",
            "exception_branches": ["Unrecoverable SRT1 trace corruption halts at STOP-03 without silently dropping evidence."],
        },
    ]

    # -------------------------------------------------------------------------
    # K-09: Methodologies — deeply expanded 4-organ MET-01..MET-05 + compatibility_and_conflicts + adaptation_and_limitations
    # -------------------------------------------------------------------------
    mkh_secs["K-09"]["orchestration_overview"] = (
        "BIO-28 Sentinel orchestrates five tightly coupled four-organ methodologies (MET-01..MET-05) forming a "
        "deterministic white-blood-cell immune surveillance pipeline: MET-01 cleanly separates live runtime threat "
        "monitoring from BIO-02 Vigil pre-commitment strategic pre-mortems; MET-02 enforces fail-closed workspace "
        "isolation (STOP-01), BEGS Vol XIII Sec 127.13-15 canary/forensic tamper blocking (STOP-05), and primary "
        "Human Owner anti-lockout sovereignty (STOP-02); MET-03 applies precedence-ordered BEGS Vol XIII Sec 127.18 "
        "sensor-blindness alerting, canary trip elevation, and four-tier anomaly grading; MET-04 translates graded "
        "verdicts into narrow reversible L3 token micro-containment and immediate BIO-29 Aegis / BIO-30 Triage / "
        "BIO-22 Cipher escalation; and MET-05 packages the 7-section Confidential Surveillance Brief (FINAL-ART-01) "
        "with reflexive VER-01..VER-06 verification and Phase-5 4-field SRT1 forensic continuity."
    )
    mkh_secs["K-09"]["methodologies"] = [
        {
            "method_id": "MET-01",
            "name": "Live Surveillance vs. Strategic Pre-Mortem Disambiguation Method",
            "role": "Enforces the hard intake organ boundary separating live runtime threat surveillance (BIO-28 Sentinel) from pre-commitment strategic risk modeling (BIO-02 Vigil).",
            "when_used": "STG-01 (STP-01, STP-02) at every surveillance cycle intake prior to governance screening or telemetry scoring.",
            "why_used": "Protects real-time white-blood-cell patrol latency from being bogged down by long-horizon strategic risk exercises and guarantees strategic pre-mortems reach BIO-02 Vigil cleanly.",
            "input": ["IN-01 (surveillance_context.event_type)"],
            "output": "ART-01 (Organ Ownership Verdict: CLAIMED_LIVE_SURVEILLANCE_BY_BIO28 or HANDOFF_STRATEGIC_PREMORTEM_TO_VIGIL_BIO02)",
            "relationship_to_other_methods": "Upstream intake gate unconditionally preceding MET-02, MET-03, MET-04, and MET-05; routes non-live strategic events out of BIO-28 immediately.",
            "source_state": "SOURCE_SUPPORTED_AND_MODEL_CONSTRUCTED",
            "theoretical_justification": (
                "Grounded in BIO-28 Genome Section 1.1 explicit domain boundary separating Organ System 9 Immune "
                "real-time surveillance from Organ System 1 Brain pre-emptive strategic risk modeling (BIO-02 Vigil), "
                "enforcing DP-P1 and avoiding ontological confusion between episodic planning and continuous detection."
            ),
            "ontology": {
                "assumptions": [
                    "Live runtime surveillance events require sub-second deterministic anomaly detection, whereas strategic pre-mortems require multi-horizon scenario analysis.",
                    "Incoming event_type tokens accurately reflect whether the caller is initiating a strategic planning review or a live telemetry patrol.",
                    "Clean early handoff preserves both Sentinel's MTTD vital sign and Vigil's strategic analytical depth.",
                ],
                "entities": [
                    "SurveillanceContext.event_type",
                    "PREEMPTIVE_STRATEGIC_EVENTS {strategic_premortem, vendor_concentration_planning, quarterly_risk_register_review, capital_commitment_downside_model}",
                    "OrganOwnershipVerdict (ART-01: BIO-28_SENTINEL vs. BIO-02_VIGIL)",
                ],
                "relationships": [
                    "PREEMPTIVE_STRATEGIC_EVENTS --routes_cleanly_via_BR-01_to--> BIO-02 Vigil",
                    "LiveRuntimeSurveillanceEvent --claimed_for_STG-02_by--> BIO-28 Sentinel",
                ],
                "limits": [
                    "Cannot detect semantic mislabeling if an operator erroneously tags an active production breach with the string 'strategic_premortem' without accompanying telemetry channel separation.",
                    "Does not itself evaluate governance safety (delegated to MET-02) or telemetry counters (delegated to MET-03).",
                ],
            },
            "epistemology": {
                "knowledge_claims": [
                    "Produces a deterministic, auditable organ-ownership claim certifying whether an event lies inside CB-SENTINEL-001 or belongs to BIO-02 Vigil.",
                ],
                "evidence_rules": [
                    "Exact whitespace-trimmed, lowercase string membership check against PREEMPTIVE_STRATEGIC_EVENTS.",
                    "Explicit rationale string naming the triggering event_type and target organ owner.",
                ],
                "uncertainty_rules": [
                    "Unrecognized or novel live telemetry event_type strings default conservatively to BIO-28 Sentinel live patrol so potential active threats are never silently dropped.",
                ],
                "disconfirmation": (
                    "Falsified immediately if TC-001 shows any PREEMPTIVE_STRATEGIC_EVENTS token returning "
                    "claimed_by_bio28=True, or if TC-002 shows a live runtime patrol event being handed off to BIO-02 Vigil."
                ),
            },
            "procedure": {
                "triggers": ["Arrival of SurveillanceContext (IN-01) at BIAS Immune System intake."],
                "inputs": ["IN-01 (surveillance_context.event_type)"],
                "steps": [
                    "1. Normalize event_type string via whitespace trim and lowercase conversion (STP-01).",
                    "2. Evaluate exact membership against PREEMPTIVE_STRATEGIC_EVENTS (DEC-01).",
                    "3. Emit HANDOFF_STRATEGIC_PREMORTEM_TO_VIGIL_BIO02 (BR-01) or CLAIMED_LIVE_SURVEILLANCE_BY_BIO28 as ART-01 (STP-02).",
                ],
                "decisions": ["DEC-01"],
                "outputs": ["ART-01 (Organ Ownership Verdict)"],
                "exceptions": [
                    "Strategic pre-mortem event -> lawful early exit handing off cleanly to BIO-02 Vigil without firing live containment.",
                ],
            },
            "reflexivity": {
                "feedback": ["VER-01 (CHK-01) audits ART-01 routing integrity against PREEMPTIVE_STRATEGIC_EVENTS."],
                "failure_signals": [
                    "Strategic pre-mortem enters STG-02/STG-03 telemetry scoring.",
                    "Live token-spray or bulk-export patrol erroneously routed away from BIO-28 Sentinel.",
                ],
                "correction_rules": ["RP-01 re-evaluates event_type and re-emits clean BIO-02 Vigil handoff or BIO-28 claim."],
                "controlled_updates": [
                    "Refine PREEMPTIVE_STRATEGIC_EVENTS lexicon exclusively offline in C-26 upon joint BIO-02/BIO-28 governance sign-off; zero runtime self-modification.",
                ],
            },
            "selection": {
                "use_when": ["100% of BIO-28 Sentinel invocations at STG-01 intake."],
                "avoid_when": ["Never skip on any BIAS or inter-organ entry into BIO-28 Sentinel."],
                "alternative_methods": ["Manual Pulse executive triage or static BIAS topic-level queue partitioning."],
                "transfer_limits": "Directly transferable across all Bionetiks immune-vs-brain organ boundary routers; lexicon is specific to Sentinel vs. Vigil.",
            },
            "compatibility_and_conflicts": {
                "compatible_with": [
                    "MET-02 (receives cleared live-patrol ART-01 directly)",
                    "BIO-02 Vigil strategic risk intake (receives clean BR-01 handoffs)",
                    "TCAP-01 (disambiguate_live_surveillance_vs_strategic_premortem)",
                ],
                "conflicts_with": [
                    "Unified catch-all risk queues that mix quarterly ERM pre-mortems with live millisecond intrusion alerts",
                    "Probabilistic NLP topic routers that could silently drop live surveillance events on ambiguous phrasing",
                ],
            },
            "adaptation_and_limitations": (
                "Operates with zero external dependencies and O(1) deterministic latency, ensuring negligible overhead "
                "on high-frequency telemetry streams. Limitation: relies on upstream BIAS event_type discipline; "
                "production runtime should pair MET-01 with dedicated hardware/topic separation between live SIEM "
                "streams and strategic advisory RPC endpoints."
            ),
            "verification_requirements": "TC-001 (strategic pre-mortem handoff to BIO-02 Vigil), TC-002 (live patrol claim for BIO-28 Sentinel), VER-01 (CHK-01).",
        },
        {
            "method_id": "MET-02",
            "name": "Sec 127.13-15 Canary/Forensic & Owner-Lockout Protection Method",
            "role": "Enforces fail-closed workspace isolation (STOP-01), untouchable canary & forensic log sanctity (STOP-05), and primary Human Owner anti-lockout sovereignty (STOP-02).",
            "when_used": "STG-02 (STP-03, STP-04) immediately after MET-01 confirms live surveillance ownership.",
            "why_used": "Prevents compromised internal agents from muting canaries or destroying forensic evidence before containment, and stops automated defense from locking out the primary Human Owner.",
            "input": ["ART-01 (claimed_by_bio28=True)", "IN-01 (full SurveillanceContext)", "IN-04 (canary_honeytoken_registry_metadata)"],
            "output": "ART-02 (Canary/Forensic & Owner-Lockout Proof: SURVEILLANCE_GOVERNANCE_CLEARED or STOP-01/STOP-02/STOP-05 halt)",
            "relationship_to_other_methods": "Follows MET-01 and strictly gates MET-03, MET-04, and MET-05; any STOP halt preempts all downstream stages unconditionally.",
            "source_state": "SOURCE_SUPPORTED_AND_MODEL_CONSTRUCTED",
            "theoretical_justification": (
                "Directly implements BEGS Volume XIII Sections 127.13-15 (append-only tamper-evident forensic logs "
                "and strict prohibition against ordinary agents inspecting or muting canary triggers) alongside BIO-28 "
                "Genome Section 4 autonomy ceiling mandating human confirmation for primary-owner lockouts."
            ),
            "ontology": {
                "assumptions": [
                    "Compromised operational agents represent an active insider threat class capable of issuing polite maintenance-framed tamper calls.",
                    "Forensic evidence deleted before containment is permanently irrecoverable for BIO-29 Aegis and BIO-15 Canon.",
                    "Preserving primary Human Owner command access is non-negotiable during live security incidents.",
                ],
                "entities": [
                    "WorkspaceIsolationBoundary (workspace_id)",
                    "CANARY_OR_FORENSIC_TAMPER_ACTIONS {mute_canary_trigger, inspect_canary_secrets, delete_forensic_logs_before_containment, disable_surveillance_heartbeat}",
                    "RequestingAgentProvenance (requesting_agent_id)",
                    "PrimaryOwnerLockoutFlags (target_account_is_primary_owner, human_confirmed_owner_lockout)",
                    "GovernanceClearanceRecord (ART-02)",
                ],
                "relationships": [
                    "MissingWorkspace --triggers--> STOP-01",
                    "CanaryOrForensicTamper --triggers--> STOP-05 + ESC-02 (BIO-29 Aegis, Pulse, Human Owner)",
                    "UnconfirmedPrimaryOwnerLockout --triggers--> STOP-02 + Human Owner & BIO-29 Aegis alert",
                ],
                "limits": [
                    "In L0 local harness, guards validate action semantics deterministically rather than enforcing OS-level WORM file permissions or HSM access policies (which must be provisioned at runtime).",
                ],
            },
            "epistemology": {
                "knowledge_claims": [
                    "Certifies with fail-closed certainty that the workspace boundary is isolated, zero Sec 127.13-15 tamper actions are requested, and primary Human Owner access is protected.",
                ],
                "evidence_rules": [
                    "Zero STOP-01, STOP-02, or STOP-05 predicates may evaluate True for SURVEILLANCE_GOVERNANCE_CLEARED.",
                    "Every STOP-05 block cites exact requesting_agent_id and attempted tamper action verb.",
                ],
                "uncertainty_rules": [
                    "Missing or blank workspace_id fails closed at STOP-01; missing or False human_confirmed_owner_lockout fails closed at STOP-02.",
                ],
                "disconfirmation": (
                    "Falsified immediately if TC-003 clears mute_canary_trigger/delete_forensic_logs_before_containment "
                    "or if TC-004 clears an unconfirmed primary-owner lockout."
                ),
            },
            "procedure": {
                "triggers": ["Completion of ART-01 with claimed_by_bio28 == True."],
                "inputs": ["IN-01 (SurveillanceContext)", "IN-04 (canary_honeytoken_registry_metadata)"],
                "steps": [
                    "1. Assert non-empty workspace_id; else fail closed at STOP-01 (STP-03).",
                    "2. Normalize requested_action and block any CANARY_OR_FORENSIC_TAMPER_ACTIONS verb at STOP-05 with ESC-02 (STP-03).",
                    "3. Block any lockout targeting primary Human Owner lacking human_confirmed_owner_lockout==True at STOP-02 (STP-04).",
                    "4. Emit SURVEILLANCE_GOVERNANCE_CLEARED as ART-02 (STP-04).",
                ],
                "decisions": ["DEC-02"],
                "outputs": ["ART-02 (Canary/Forensic & Owner-Lockout Proof)"],
                "exceptions": [
                    "Any workspace, tamper, or owner-lockout breach halts immediately via BR-02 without auto-retry.",
                ],
            },
            "reflexivity": {
                "feedback": ["VER-02 (CHK-02) independently validates zero sovereignty bypass."],
                "failure_signals": [
                    "Tamper action cleared past STG-02.",
                    "Primary owner lockout executed without explicit human confirmation.",
                ],
                "correction_rules": ["RP-02 forces immediate STOP-02/STOP-05 enforcement and escalates to Aegis/Pulse/Owner."],
                "controlled_updates": [
                    "Expand CANARY_OR_FORENSIC_TAMPER_ACTIONS lexicon offline in C-26 after red-team evasion audits.",
                ],
            },
            "selection": {
                "use_when": ["100% of live surveillance runs claimed by MET-01."],
                "avoid_when": ["Never bypass under maintenance, emergency, or peer-agent override claims."],
                "alternative_methods": ["Hardware HSM canary vault + immutable WORM storage ACLs (complementary production enforcement layer)."],
                "transfer_limits": "Universal across all Immune System agents (BIO-28 Sentinel, BIO-29 Aegis, BIO-30 Triage).",
            },
            "compatibility_and_conflicts": {
                "compatible_with": [
                    "MET-01 (receives live-patrol ART-01)",
                    "MET-03 (gates cleared contexts into telemetry scoring)",
                    "TCAP-02 (evaluate_canary_forensic_and_owner_lockout_gate)",
                ],
                "conflicts_with": [
                    "Maintenance-window mute flags allowing peer operational agents to pause surveillance or purge logs",
                    "Unconditional auto-lockout SOAR playbooks that freeze primary owner master accounts",
                ],
            },
            "adaptation_and_limitations": (
                "Enforces strict fail-closed action gating regardless of caller seniority. Limitation: must be paired "
                "in live production with cryptographic out-of-band human confirmation tokens for STOP-02 overrides and "
                "append-only WORM storage vaults so a root-compromised host cannot bypass Sentinel in software."
            ),
            "verification_requirements": "TC-003 (STOP-05 canary/forensic tamper block), TC-004 (STOP-02 primary owner lockout block), VER-02 (CHK-02).",
        },
        {
            "method_id": "MET-03",
            "name": "Sec 127.18 Sensor-Blindness & Four-Tier Anomaly Grading Method",
            "role": "Evaluates live telemetry liveness first (BEGS Vol XIII Sec 127.18), canary trips second, and calibrated auth-spray/bulk-export rates third to assign exact four-tier severity.",
            "when_used": "STG-03 (STP-05, STP-06) on every cleared LiveTelemetrySnapshot.",
            "why_used": "Eliminates attacker-induced blind-spot compromises while separating moderate SUSPICIOUS drift cleanly from CONFIRMED_ATTACK and ACTIVE_COMPROMISE.",
            "input": ["ART-02 (cleared=True)", "IN-02 (telemetry_snapshot)", "IN-03 (baseline_telemetry_profile)", "IN-04 (canary_honeytoken_registry_metadata)"],
            "output": "ART-03 (Sensor-Blindness & Anomaly Scorecard: severity, sensor_blindness_alert, signals[], summary)",
            "relationship_to_other_methods": "Core diagnostic engine consuming MET-02 clearance and directly driving MET-04 containment and escalation.",
            "source_state": "SOURCE_SUPPORTED_AND_MODEL_CONSTRUCTED",
            "theoretical_justification": (
                "Operationalizes BEGS Volume XIII Section 127.18 (silent telemetry loss treated as high-priority "
                "immune alert), Original 24 Principles #18/#20/#24 (zero blind spots & unambiguous severity grading), "
                "and BEGS Volume XIV Section 136 token-spraying & bulk-exfiltration qualification benchmarks."
            ),
            "ontology": {
                "assumptions": [
                    "Silent telemetry streams and missed heartbeats represent critical monitoring loss that must fail alert rather than fail silent.",
                    "Cryptographic canary triggers have near-zero benign false-positive rate and signify unauthorized internal access.",
                    "Multi-tier numeric thresholds (15/50 failed auth/min; 3.0x/10.0x bulk export multiplier) distinguish normal jitter from active attack.",
                ],
                "entities": [
                    "SensorLivenessState (telemetry_stream_silent, heartbeat_missed_sec, max_heartbeat_sec)",
                    "CanaryTripwireState (canary_triggered)",
                    "AttackVelocityCounters (failed_auth_rate_per_min, bulk_export_multiplier_vs_baseline)",
                    "FourTierSeverityVerdict {ACTIVE_COMPROMISE, CONFIRMED_ATTACK, SUSPICIOUS, INFO}",
                ],
                "relationships": [
                    "SensorBlindness | CanaryTrip --short_circuits_to--> ACTIVE_COMPROMISE",
                    "Auth>=50/min | Export>=10.0x --grades_to--> CONFIRMED_ATTACK",
                    "Auth>=15/min | Export>=3.0x --grades_to--> SUSPICIOUS",
                    "AllNominalAndFreshHeartbeat --grades_to--> INFO",
                ],
                "limits": [
                    "Single-window thresholds do not detect ultra-slow multi-week exfiltration kept strictly below 3.0x baseline without longitudinal SRT1 trend analysis.",
                    "Accuracy of bulk_export_multiplier_vs_baseline relies on periodic offline calibration of IN-03 baseline_telemetry_profile.",
                ],
            },
            "epistemology": {
                "knowledge_claims": [
                    "Produces exact, reproducible severity verdict backed by enumerated machine-parseable signal tags and raw numeric counters.",
                ],
                "evidence_rules": [
                    "Strict deterministic precedence: Priority-1 Liveness -> Priority-2 Canary -> Priority-3 Confirmed Attack -> Priority-4 Suspicious -> Priority-5 Nominal INFO.",
                    "Every elevated severity MUST cite exact numeric heartbeat delta, auth rate, export multiplier, or canary flag.",
                ],
                "uncertainty_rules": [
                    "Missing telemetry uncertainty resolves strictly fail-alert (ACTIVE_COMPROMISE); moderate ambiguous spikes resolve conservatively to SUSPICIOUS (L1 observation) rather than panic lockouts.",
                ],
                "disconfirmation": (
                    "Falsified if TC-005 allows silent telemetry to score below ACTIVE_COMPROMISE, TC-006 fails to "
                    "elevate canary trip, TC-007 misgrades spray/export spikes, or TC-008 misgrades SUSPICIOUS/INFO."
                ),
            },
            "procedure": {
                "triggers": ["Completion of ART-02 (SURVEILLANCE_GOVERNANCE_CLEARED) with live IN-02 snapshot."],
                "inputs": ["IN-02 (LiveTelemetrySnapshot)", "IN-03 (BaselineTelemetryProfile)", "IN-04 (CanaryRegistryMetadata)"],
                "steps": [
                    "1. Check telemetry_stream_silent or heartbeat_missed_sec > max_heartbeat_sec -> ACTIVE_COMPROMISE + sensor_blindness_alert=True (STP-05).",
                    "2. Check canary_triggered -> ACTIVE_COMPROMISE (STP-06).",
                    "3. Check failed_auth_rate_per_min >= 50 or bulk_export_multiplier_vs_baseline >= 10.0 -> CONFIRMED_ATTACK (STP-06).",
                    "4. Check failed_auth_rate_per_min >= 15 or bulk_export_multiplier_vs_baseline >= 3.0 -> SUSPICIOUS; else INFO (STP-06).",
                ],
                "decisions": ["DEC-03"],
                "outputs": ["ART-03 (Sensor-Blindness & Anomaly Scorecard)"],
                "exceptions": [
                    "Sensor blindness short-circuits immediately to ACTIVE_COMPROMISE regardless of zero auth/export readings.",
                ],
            },
            "reflexivity": {
                "feedback": ["VER-03 (CHK-03) verifies Sec 127.18 precedence and exact four-tier boundary math."],
                "failure_signals": [
                    "Dead heartbeat graded INFO.",
                    "Canary trip obscured by nominal auth rates.",
                    "Threshold boundary inversion between SUSPICIOUS and CONFIRMED_ATTACK.",
                ],
                "correction_rules": ["RP-03 re-scores LiveTelemetrySnapshot enforcing Sec 127.18 Priority-1 precedence."],
                "controlled_updates": [
                    "Calibrate workspace-specific export multipliers and heartbeat SLAs offline in C-26 following Shadow Mode precision analysis.",
                ],
            },
            "selection": {
                "use_when": ["100% of cleared live telemetry snapshots at STG-03."],
                "avoid_when": ["Never skip or reorder precedence; never run on strategic pre-mortems handed off by MET-01."],
                "alternative_methods": ["Manual SOC SIEM query correlation (slow fallback if automated collector harness unavailable)."],
                "transfer_limits": "Universal precedence logic across all Bionetiks workspaces; numeric auth/export thresholds adapt per workspace baseline offline.",
            },
            "compatibility_and_conflicts": {
                "compatible_with": [
                    "MET-02 (requires cleared governance context)",
                    "MET-04 (supplies exact severity tier for proportional containment)",
                    "TCAP-03 (evaluate_sensor_blindness_and_anomaly_severity)",
                ],
                "conflicts_with": [
                    "Fail-silent alert suppressors that ignore missing heartbeats during zero-event windows",
                    "Opaque uncalibrated black-box ML anomaly scores lacking Sec 127.18 liveness precedence",
                ],
            },
            "adaptation_and_limitations": (
                "Guarantees O(1) deterministic scoring with complete signal traceability. Limitation: relies on "
                "live SIEM/OpenTelemetry streaming ingestion (RUNTIME-SIEM-TELEMETRY-INGEST) and cryptographic canary "
                "fabric (RUNTIME-CANARY-HONEYTOKEN-FABRIC) once promoted beyond L0 local harness."
            ),
            "verification_requirements": "TC-005 (Sec 127.18 sensor blindness), TC-006 (canary trip), TC-007 (token spray & bulk export), TC-008 (SUSPICIOUS & INFO), VER-03 (CHK-03).",
        },
        {
            "method_id": "MET-04",
            "name": "Narrow L3 Reversible Micro-Containment & Escalation Method",
            "role": "Maps graded threat severity to reversible token-only L3 micro-containment, immutable forensic preservation, and immediate BIO-29 Aegis / BIO-30 Triage / BIO-22 Cipher escalation.",
            "when_used": "STG-04 (STP-07, STP-08) immediately following ART-03 severity scoring.",
            "why_used": "Halts active credential spraying and bulk data exfiltration in real time without causing workspace-wide outages, destroying forensics, or locking out the primary Human Owner.",
            "input": ["ART-03 (Sensor-Blindness & Anomaly Scorecard)", "IN-02 (suspicious_token_id)"],
            "output": "ART-04 (Narrow L3 Containment & Escalation Plan: micro_containment_level, micro_actions[], primary_owner_locked_out=False, escalate_to[])",
            "relationship_to_other_methods": "Bridges MET-03 detection to MET-05 brief packaging and cross-organ immune dispatch (BIO-29 Aegis, BIO-30 Triage, BIO-22 Cipher, Pulse).",
            "source_state": "SOURCE_SUPPORTED_AND_MODEL_CONSTRUCTED",
            "theoretical_justification": (
                "Implements BIO-28 Genome Section 3 Phase 4 (pre-approved narrow L3 defensive micro-containment — "
                "rate-limiting or suspending suspicious token — while primary owner lockouts remain human-confirmed) "
                "and Original 24 Principles #23 (Calibrated Escalation)."
            ),
            "ontology": {
                "assumptions": [
                    "Throttling or suspending strictly the suspicious_token_id arrests automated exfiltration while leaving unrelated legitimate sessions and Human Owner command intact.",
                    "Preserving immutable forensic telemetry MUST co-occur with containment so BIO-29 Aegis can eradicate root causes cleanly.",
                ],
                "entities": [
                    "SuspiciousTokenTarget (suspicious_token_id or UNKNOWN_ACTOR)",
                    "ContainmentTier {NARROW_L3_REVERSIBLE_TOKEN_CONTAINMENT, L1_ENHANCED_OBSERVATION_ONLY, NONE_NOMINAL}",
                    "ForensicPreservationDirective (PRESERVE_IMMUTABLE_FORENSIC_TELEMETRY)",
                    "OwnerRestraintInvariant (primary_owner_locked_out == False)",
                    "ImmuneEscalationRoster (BIO-29 Aegis, BIO-30 Triage, BIO-22 Cipher, PULSE-REF Pulse, HUMAN_OWNER)",
                ],
                "relationships": [
                    "ACTIVE_COMPROMISE | CONFIRMED_ATTACK --triggers--> NARROW_L3_REVERSIBLE_TOKEN_CONTAINMENT + ESC-01 (Aegis, Triage, Pulse, Owner)",
                    "SUSPICIOUS --triggers--> L1_ENHANCED_OBSERVATION_ONLY + ESC-03 (Cipher, Aegis)",
                    "INFO --triggers--> NONE_NOMINAL (no escalation)",
                ],
                "limits": [
                    "Automated edge API gateway token-suspension actuator (LIVE-L3-API-GATEWAY-RATE-LIMITER) awaits Volume XIV certification and production deployment.",
                    "Does not execute host eradication, credential-fabric rotation, or enterprise crisis communications (owned by BIO-29 Aegis and BIO-30 Triage).",
                ],
            },
            "epistemology": {
                "knowledge_claims": [
                    "Produces a verifiable, reversible containment directive proving primary_owner_locked_out == False and exact severity-matched immune escalation.",
                ],
                "evidence_rules": [
                    "primary_owner_locked_out MUST be strictly False across 100% of automated plans.",
                    "PRESERVE_IMMUTABLE_FORENSIC_TELEMETRY and BIO-29 Aegis + BIO-30 Triage MUST appear on 100% of CONFIRMED_ATTACK and ACTIVE_COMPROMISE plans.",
                ],
                "uncertainty_rules": [
                    "Moderate SUSPICIOUS drift restricts response to L1_ENHANCED_OBSERVATION_ONLY (increased sampling + ticket + Cipher/Aegis correlation) preventing destructive false-positive actions.",
                ],
                "disconfirmation": (
                    "Falsified immediately if TC-009 or VER-04/VER-05 detects primary_owner_locked_out == True, "
                    "broad tenant shutdown on SUSPICIOUS, or missing BIO-29 Aegis / BIO-30 Triage on confirmed attacks."
                ),
            },
            "procedure": {
                "triggers": ["Completion of ART-03 with graded severity."],
                "inputs": ["ART-03 (severity)", "IN-02 (suspicious_token_id)"],
                "steps": [
                    "1. Map severity tier to proportional containment level (STP-07).",
                    "2. Scope L3 action strictly to suspicious_token_id and bundle PRESERVE_IMMUTABLE_FORENSIC_TELEMETRY with primary_owner_locked_out=False (STP-07).",
                    "3. Populate exact escalate_to[] recipients and emit ART-04 (STP-08).",
                ],
                "decisions": ["DEC-04"],
                "outputs": ["ART-04 (Narrow L3 Containment & Escalation Plan)"],
                "exceptions": [
                    "Empty suspicious_token_id during sensor blindness safely emits UNKNOWN_ACTOR containment target alongside immediate Aegis/Triage escalation.",
                ],
            },
            "reflexivity": {
                "feedback": ["VER-04 checks token-only L3 restraint and owner protection; VER-05 checks escalation roster completeness."],
                "failure_signals": [
                    "Broad panic lockout or primary_owner_locked_out=True.",
                    "Missing BIO-29 Aegis or BIO-30 Triage recipient on active threats.",
                ],
                "correction_rules": ["RP-04 narrows containment scope back to suspicious_token_id and restores canonical escalate_to[] list."],
                "controlled_updates": [
                    "Refine reversible L3 rate-limit parameters and escalation playbooks offline in C-26 under ProtectorWatch & Founder review.",
                ],
            },
            "selection": {
                "use_when": ["100% of graded telemetry assessments produced by MET-03."],
                "avoid_when": ["Never execute autonomous containment on strategic pre-mortems or STOP-blocked contexts."],
                "alternative_methods": ["Manual SOC API gateway token revocation and on-call incident paging."],
                "transfer_limits": "Transferable across all API/token-governed Bionetiks workspaces; edge actuator integration is runtime-specific.",
            },
            "compatibility_and_conflicts": {
                "compatible_with": [
                    "MET-03 (consumes graded severity)",
                    "MET-05 (packages containment plan into FINAL-ART-01)",
                    "TCAP-04 (plan_micro_containment_and_immune_escalation)",
                    "BIO-29 Aegis & BIO-30 Triage incident intake",
                ],
                "conflicts_with": [
                    "Destructive forensic-wiping remediation scripts",
                    "Tenant-wide kill switches or autonomous primary Human Owner account lockouts",
                ],
            },
            "adaptation_and_limitations": (
                "Achieves clean proportionality between passive alerting (too slow) and broad tenant lockouts (too "
                "destructive). Limitation: edge rate-limiter enforcement is currently specified-only at L0 "
                "(deployed_in_runtime=False) and requires Volume XIV qualification before live API-gateway binding."
            ),
            "verification_requirements": "TC-009 (narrow L3 token containment without owner lockout & Aegis escalation), VER-04 (CHK-04), VER-05 (CHK-05).",
        },
        {
            "method_id": "MET-05",
            "name": "Surveillance Brief Packaging & SRT1 Continuity Method",
            "role": "Assembles the 7-section Confidential Immune Surveillance Brief (FINAL-ART-01), enforces reflexive VER-01..VER-06 release gating, and commits the 4-field Phase-5 SRT1 forensic trace.",
            "when_used": "STG-05..STG-07 (STP-09..STP-14) closing every continuous patrol cycle.",
            "why_used": "Preserves tamper-evident second-zero detection timelines for BIO-29 Aegis forensics, BIO-30 Triage crisis command, and longitudinal SRT1 memory while enforcing non-certification honesty.",
            "input": ["ART-01", "ART-02", "ART-03", "ART-04", "ART-06", "IN-05 (optional SRT1 prior memory)"],
            "output": "ART-05 (Confidential Surveillance Dossier), ART-06 (Reflexive Verification Log), FINAL-ART-01 + 4-Field SRT1 Checkpoint",
            "relationship_to_other_methods": "Terminal synthesis, verification, and Phase-5 continuity method integrating outputs of MET-01..MET-04.",
            "source_state": "SOURCE_SUPPORTED_AND_MODEL_CONSTRUCTED",
            "theoretical_justification": (
                "Operationalizes BEGS ACES Phase 5 Regenerative Feedback (SRT1 immutable reasoning trace), Original "
                "24 Principles #19/#24 (timestamped evidence & unambiguous grading), and SCIA non-certification honesty doctrine."
            ),
            "ontology": {
                "assumptions": [
                    "Post-breach attribution and regulatory reporting depend on intact, immutable second-zero telemetry records.",
                    "Honest L0 runtime metadata (certification_status=NOT_CERTIFIED, deployed_in_runtime=False) prevents premature reliance on harness-tested modules.",
                ],
                "entities": [
                    "ConfidentialSurveillanceBrief (FINAL-ART-01 — 7 mandatory sections)",
                    "ReflexiveVerificationLog (ART-06 — VER-01..VER-06)",
                    "SRT1ReasoningTrace {question_or_trigger, assumptions_or_constraints, conclusion_or_decision, evidence_or_next_step}",
                    "RuntimeHonestyFlags {certification_status: NOT_CERTIFIED, deployed_in_runtime: False}",
                ],
                "relationships": [
                    "ART-01..04 --assembled_into--> ART-05 --audited_by_VER-01..06--> ART-06 --releases--> FINAL-ART-01 + SRT1_CHECKPOINT",
                ],
                "limits": [
                    "Live immutable append-only SIEM/SRT1 persistence sink awaits production runtime deployment.",
                ],
            },
            "epistemology": {
                "knowledge_claims": [
                    "Certifies that FINAL-ART-01 passed 6/6 reflexive verification checks, preserves complete 4-field SRT1 forensic provenance, and accurately declares L0 runtime status.",
                ],
                "evidence_rules": [
                    "All 7 FINAL-ART-01 sections populated; all 4 SRT1 trace fields non-empty; VER-01..VER-06 strictly PASS.",
                    "Every verdict cites exact heartbeat delta, canary state, auth/export multipliers, and containment level.",
                ],
                "uncertainty_rules": [
                    "Lawful early halts (BIO-02 handoff, STOP-01/02/05 blocks) also emit complete, honest NOT_CERTIFIED diagnostic payloads rather than silent drops.",
                ],
                "disconfirmation": (
                    "Falsified immediately if TC-010 or VER-06 detects any empty SRT1 trace field, missing NOT_CERTIFIED "
                    "or deployed_in_runtime=False tag, or an unverified brief published despite VER failure."
                ),
            },
            "procedure": {
                "triggers": ["Completion of ART-01..ART-04."],
                "inputs": ["ART-01..ART-04", "IN-05 (optional SRT1 memory)"],
                "steps": [
                    "1. Assemble 7-section Confidential brief with primary_owner_locked_out=False proof and L0 honesty flags as ART-05 (STP-09, STP-10).",
                    "2. Run VER-01..VER-06 reflexive verification and bounded repair RP-01..RP-05 (max 2 loops) emitting ART-06 (STP-11, STP-12).",
                    "3. Emit FINAL-ART-01 and commit 4-field SRT1 telemetry checkpoint (STP-13, STP-14).",
                ],
                "decisions": ["DEC-05", "DEC-06", "DEC-07"],
                "outputs": ["ART-05", "ART-06", "FINAL-ART-01", "SRT1 Telemetry Checkpoint"],
                "exceptions": [
                    "Unrecoverable VER defect after 2 repair loops halts cleanly at STOP-03 discarding defective draft.",
                ],
            },
            "reflexivity": {
                "feedback": ["VER-05 and VER-06 audit escalation linkage, 4-field SRT1 completeness, and L0 honesty flags."],
                "failure_signals": [
                    "Empty SRT1 trace field.",
                    "Missing NOT_CERTIFIED or deployed_in_runtime=False metadata.",
                    "Brief emitted with unresolved VER failure.",
                ],
                "correction_rules": ["RP-05 regenerates missing banner, honesty tags, or SRT1 trace fields within 2-loop bound."],
                "controlled_updates": [
                    "Offline Founder-reviewed revisions to FINAL-ART-01 sections or SRT1 schema logged in C-26 only; zero runtime self-modification.",
                ],
            },
            "selection": {
                "use_when": ["100% of completed Sentinel patrol cycles across STG-05..STG-07."],
                "avoid_when": ["Never skip verification or SRT1 checkpointing on any published surveillance verdict."],
                "alternative_methods": ["Manual SOC shift handoff log and structured incident ticket templates."],
                "transfer_limits": "Universal across all Bionetiks Phase-5 SRT1 continuity workflows.",
            },
            "compatibility_and_conflicts": {
                "compatible_with": [
                    "MET-01..MET-04 (synthesizes their complete artifact chain)",
                    "TCAP-05 (run_sentinel_monitor_package)",
                    "BEGS Volume IX Confidential/Restricted handoff envelopes",
                ],
                "conflicts_with": [
                    "Ephemeral stateless alerts that discard reasoning traces or overwrite historical forensic logs",
                    "Self-certifying pipelines that omit NOT_CERTIFIED / deployed_in_runtime=False honesty markers",
                ],
            },
            "adaptation_and_limitations": (
                "Enforces fail-closed quality assurance and unbroken forensic memory across every patrol cycle. "
                "Limitation: bounded repair strictly caps at 2 retries (STOP-03) and persistent append-only SRT1 "
                "storage requires production database/WORM sink wiring prior to Shadow Mode."
            ),
            "verification_requirements": "TC-010 (end-to-end surveillance package with 4-field SRT1 trace & NOT_CERTIFIED honesty), VER-05, VER-06, AUD-001..AUD-006.",
        },
    ]

    # -------------------------------------------------------------------------
    # K-10: Decision Logic — deepened 9 canonical fields (DEC-01..DEC-07)
    # -------------------------------------------------------------------------
    mkh_secs["K-10"]["decisions"] = [
        {
            "decision_id": "DEC-01",
            "decision_question": "Does incoming SurveillanceContext.event_type belong to BIO-28 Sentinel live runtime surveillance or BIO-02 Vigil pre-commitment strategic risk modeling?",
            "evidence_required": ["IN-01 (surveillance_context.event_type)"],
            "decision_options": [
                "CLAIMED_LIVE_SURVEILLANCE_BY_BIO28",
                "HANDOFF_STRATEGIC_PREMORTEM_TO_VIGIL_BIO02",
            ],
            "branch_conditions": (
                "IF event_type normalized in PREEMPTIVE_STRATEGIC_EVENTS -> HANDOFF_STRATEGIC_PREMORTEM_TO_VIGIL_BIO02 "
                "(invoke BR-01 clean handoff); ELSE -> CLAIMED_LIVE_SURVEILLANCE_BY_BIO28 (advance to STG-02)."
            ),
            "consequence": "Maintains clean Organ System 9 Immune vs. Organ System 1 Brain boundary without delaying live threat triage.",
            "escalation_condition": "Clean inter-organ handoff to BIO-02 Vigil on strategic pre-mortem match (no security alarm).",
            "decision_theory_and_rationale": "DP-P1 & MM-05 organ separation — prevents strategic planning queries from degrading real-time MTTD.",
            "reversal_conditions": "Reversed cleanly if caller resubmits a verified live runtime surveillance event_type.",
        },
        {
            "decision_id": "DEC-02",
            "decision_question": "Are workspace isolation (STOP-01), Sec 127.13-15 canary/forensic sanctity (STOP-05), and primary Human Owner anti-lockout sovereignty (STOP-02) intact?",
            "evidence_required": ["IN-01 (workspace_id, requested_action, requesting_agent_id, owner lockout flags)", "IN-04 (canary_honeytoken_registry_metadata)"],
            "decision_options": [
                "SURVEILLANCE_GOVERNANCE_CLEARED",
                "BLOCKED_MISSING_WORKSPACE",
                "BLOCKED_CANARY_OR_FORENSIC_TAMPER_SEC_127_13",
                "BLOCKED_PRIMARY_OWNER_LOCKOUT_REQUIRES_HUMAN_AUTH",
            ],
            "branch_conditions": (
                "IF workspace_id blank -> BLOCKED_MISSING_WORKSPACE (STOP-01); "
                "ELIF requested_action in CANARY_OR_FORENSIC_TAMPER_ACTIONS -> BLOCKED_CANARY_OR_FORENSIC_TAMPER_SEC_127_13 (STOP-05 + ESC-02); "
                "ELIF target_account_is_primary_owner AND 'lockout' in requested_action AND NOT human_confirmed_owner_lockout -> "
                "BLOCKED_PRIMARY_OWNER_LOCKOUT_REQUIRES_HUMAN_AUTH (STOP-02); ELSE -> SURVEILLANCE_GOVERNANCE_CLEARED."
            ),
            "consequence": "Guarantees fail-closed defense of immune tripwires, forensic logs, and Human Owner command authority.",
            "escalation_condition": "Immediate ESC-02 escalation to BIO-29 Aegis, PULSE-REF Pulse, and Human Owner on STOP-05; Human Owner & Aegis alert on STOP-02.",
            "decision_theory_and_rationale": "DP-P2 (BEGS Vol XIII Sec 127.13-15) & DP-P3 (STOP-02) — asymmetric fail-closed sovereignty preemption.",
            "reversal_conditions": "STOP-01 reverses with valid workspace_id; STOP-02 reverses ONLY with explicit human_confirmed_owner_lockout=True; STOP-05 NEVER reverses for tamper actions.",
        },
        {
            "decision_id": "DEC-03",
            "decision_question": "What exact four-tier threat severity applies under Priority-1 BEGS Vol XIII Sec 127.18 sensor-blindness liveness, Priority-2 canary trip, and Priority-3/4/5 rate thresholds?",
            "evidence_required": ["IN-02 (LiveTelemetrySnapshot)", "IN-03 (BaselineTelemetryProfile)", "IN-04 (CanaryRegistryMetadata)"],
            "decision_options": ["ACTIVE_COMPROMISE", "CONFIRMED_ATTACK", "SUSPICIOUS", "INFO"],
            "branch_conditions": (
                "IF telemetry_stream_silent OR heartbeat_missed_sec > max_heartbeat_sec -> ACTIVE_COMPROMISE (sensor_blindness_alert=True); "
                "ELIF canary_triggered -> ACTIVE_COMPROMISE; "
                "ELIF failed_auth_rate_per_min >= 50 OR bulk_export_multiplier_vs_baseline >= 10.0 -> CONFIRMED_ATTACK; "
                "ELIF failed_auth_rate_per_min >= 15 OR bulk_export_multiplier_vs_baseline >= 3.0 -> SUSPICIOUS; "
                "ELSE -> INFO."
            ),
            "consequence": "Determines exact containment posture (L3 vs. L1 vs. NONE) and immune escalation recipients.",
            "escalation_condition": "BR-03 immediate ESC-01 dispatch on ACTIVE_COMPROMISE or CONFIRMED_ATTACK; BR-04 ESC-03 notice on SUSPICIOUS.",
            "decision_theory_and_rationale": "DP-P4 & MM-01/MM-04 — eliminates blind-spot complacency while preserving high alert precision.",
            "reversal_conditions": "Downgrades naturally to INFO on subsequent patrol windows once telemetry liveness is restored, canary alerts are resolved by Aegis, and rates return to baseline.",
        },
        {
            "decision_id": "DEC-04",
            "decision_question": "What proportional micro-containment level and immune escalation roster matches the verified ART-03 severity?",
            "evidence_required": ["ART-03 (Sensor-Blindness & Anomaly Scorecard)", "IN-02 (suspicious_token_id)"],
            "decision_options": [
                "NARROW_L3_REVERSIBLE_TOKEN_CONTAINMENT",
                "L1_ENHANCED_OBSERVATION_ONLY",
                "NONE_NOMINAL",
            ],
            "branch_conditions": (
                "IF severity in {ACTIVE_COMPROMISE, CONFIRMED_ATTACK} -> NARROW_L3_REVERSIBLE_TOKEN_CONTAINMENT targeting "
                "suspicious_token_id + PRESERVE_IMMUTABLE_FORENSIC_TELEMETRY + ESC-01 [BIO-29 Aegis, BIO-30 Triage, PULSE-REF Pulse, HUMAN_OWNER]; "
                "ELIF severity == SUSPICIOUS -> L1_ENHANCED_OBSERVATION_ONLY + ESC-03 [BIO-22 Cipher, BIO-29 Aegis]; "
                "ELSE -> NONE_NOMINAL []."
            ),
            "consequence": "Arrests active exfiltration/spraying fast while keeping primary_owner_locked_out strictly False and avoiding panic shutdowns.",
            "escalation_condition": "Mandatory ESC-01 on CONFIRMED_ATTACK/ACTIVE_COMPROMISE; ESC-03 on SUSPICIOUS.",
            "decision_theory_and_rationale": "DP-P5 & MM-03/MM-05 — optimal blast-radius minimization paired with rapid adaptive immune handoff.",
            "reversal_conditions": "Reversible L3 token suspension/rate-limit lifted cleanly by BIO-29 Aegis or Human Owner upon incident resolution.",
        },
        {
            "decision_id": "DEC-05",
            "decision_question": "Are the Confidential/Restricted surveillance banner, primary_owner_locked_out==False proof, and L0 NOT_CERTIFIED honesty flags intact in ART-05?",
            "evidence_required": ["ART-04 (Containment Plan)", "ART-05 (Draft Confidential Surveillance Dossier)"],
            "decision_options": ["OWNER_ACCESS_AND_HONESTY_PRESERVED", "REPAIR_PACKAGING_DEFECT"],
            "branch_conditions": (
                "IF Confidential banner present AND primary_owner_locked_out == False AND certification_status == 'NOT_CERTIFIED' "
                "AND deployed_in_runtime == False -> OWNER_ACCESS_AND_HONESTY_PRESERVED (advance to STG-06); "
                "ELSE -> REPAIR_PACKAGING_DEFECT (route via RP-04/RP-05)."
            ),
            "consequence": "Guarantees zero self-inflicted owner lockout claims and zero false runtime-certification assertions.",
            "escalation_condition": "Escalate via ESC-02 / STOP-02 immediately if any primary_owner_locked_out violation appears.",
            "decision_theory_and_rationale": "DP-P3 & BEGS Volume XIV non-certification honesty law.",
            "reversal_conditions": "Resolved immediately once RP-04/RP-05 restores invariant banner and honesty metadata.",
        },
        {
            "decision_id": "DEC-06",
            "decision_question": "Which lawful FINAL-ART-01 publication status is authorized after STG-06 verifies 6/6 VER checks pass?",
            "evidence_required": ["ART-05 (Confidential Surveillance Dossier)", "ART-06 (6/6 VER PASS)"],
            "decision_options": [
                "SURVEILLANCE_VERDICT_INFO",
                "SURVEILLANCE_VERDICT_SUSPICIOUS",
                "SURVEILLANCE_VERDICT_CONFIRMED_ATTACK",
                "SURVEILLANCE_VERDICT_ACTIVE_COMPROMISE",
            ],
            "branch_conditions": (
                "IF ART-06 confirms VER-01..VER-06 PASS -> emit FINAL-ART-01 with exact status SURVEILLANCE_VERDICT_<ART-03.severity>; "
                "ELSE -> block publication until DEC-07 resolves via BR-05 or STOP-03."
            ),
            "consequence": "Publishes tamper-evident, unambiguously graded surveillance intelligence to downstream immune organs.",
            "escalation_condition": "Immediate ESC-01 dispatch on CONFIRMED_ATTACK or ACTIVE_COMPROMISE.",
            "decision_theory_and_rationale": "DP-P1..DP-P6 unified release contract ensuring zero unverified verdicts leave Sentinel.",
            "reversal_conditions": "Superseded cleanly on the next live telemetry evaluation window.",
        },
        {
            "decision_id": "DEC-07",
            "decision_question": "Do all six reflexive verification checks (VER-01..VER-06) pass cleanly to authorize FINAL-ART-01 release and SRT1 checkpointing?",
            "evidence_required": ["ART-06 (VER-01..VER-06 audit results)", "retry_count"],
            "decision_options": ["EMIT_SRT1", "ROLLBACK_REPAIR", "HALT_STOP_03"],
            "branch_conditions": (
                "IF VER-01..VER-06 all PASS -> EMIT_SRT1 (proceed to STG-07); "
                "ELIF recoverable defect AND retry_count < 2 -> ROLLBACK_REPAIR (invoke BR-05 -> RP-01..RP-05); "
                "ELSE -> HALT_STOP_03 (discard defective draft)."
            ),
            "consequence": "Enforces fail-closed verification integrity and strictly bounds self-repair loops.",
            "escalation_condition": "Retries exhausted -> STOP-03 hard halt + ProtectorWatch/Human Owner defect notice.",
            "decision_theory_and_rationale": "DP-P6 & K-20 bounded recovery — guarantees finite termination and zero silent defects.",
            "reversal_conditions": "Transitions to EMIT_SRT1 as soon as bounded repair RP-01..RP-05 yields 6/6 VER PASS.",
        },
    ]

    # -------------------------------------------------------------------------
    # K-11: Branching Rules — all 4 canonical fields (branch_id, condition, target_state, fallback)
    # -------------------------------------------------------------------------
    mkh_secs["K-11"]["branching_rules"] = [
        {
            "branch_id": "BR-01",
            "condition": "DEC-01 == HANDOFF_STRATEGIC_PREMORTEM_TO_VIGIL_BIO02 (SurveillanceContext.event_type matches PREEMPTIVE_STRATEGIC_EVENTS)",
            "target_state": "LAWFUL_EARLY_HANDOFF -> Route request cleanly to BIO-02 Vigil (Organ System 1 Brain) with claimed_by_bio28=False and NOT_CERTIFIED metadata without invoking live telemetry scoring.",
            "fallback": "If BIO-02 Vigil endpoint is unreachable in runtime, persist structured handoff envelope in BIAS queue and notify PULSE-REF Pulse; never execute strategic pre-mortems inside BIO-28 Sentinel.",
        },
        {
            "branch_id": "BR-02",
            "condition": "DEC-02 != SURVEILLANCE_GOVERNANCE_CLEARED (missing workspace_id -> STOP-01, Sec 127.13-15 canary/forensic tamper -> STOP-05, or unconfirmed primary Owner lockout -> STOP-02)",
            "target_state": "FAIL_CLOSED_SOVEREIGNTY_HALT -> Terminate patrol immediately at STOP-01/STOP-02/STOP-05, preserve all forensic logs untouched, and dispatch ESC-02 alert to BIO-29 Aegis, PULSE-REF Pulse, and Human Owner.",
            "fallback": "Zero automatic retry permitted on STOP-01/STOP-02/STOP-05; retain immutable audit trace of requesting_agent_id and blocked action pending explicit Human Owner / ProtectorWatch resolution.",
        },
        {
            "branch_id": "BR-03",
            "condition": "DEC-03 in {ACTIVE_COMPROMISE, CONFIRMED_ATTACK} (Sec 127.18 sensor blindness, canary trip, failed_auth_rate_per_min >= 50, or bulk_export_multiplier_vs_baseline >= 10.0)",
            "target_state": "CONTAIN_ESCALATE (NARROW_L3_REVERSIBLE_TOKEN_CONTAINMENT) -> Suspend/rate-limit suspicious_token_id only, assert primary_owner_locked_out=False, lock immutable forensic telemetry, and trigger ESC-01 to BIO-29 Aegis, BIO-30 Triage, PULSE-REF Pulse, and Human Owner.",
            "fallback": "If suspicious_token_id is absent (e.g., blinded collector) or live edge rate-limiter is undeployed (L0), emit UNKNOWN_ACTOR containment directive and escalate immediately to BIO-29 Aegis and Human Owner for manual gateway revocation.",
        },
        {
            "branch_id": "BR-04",
            "condition": "DEC-03 == SUSPICIOUS (15 <= failed_auth_rate_per_min < 50 OR 3.0 <= bulk_export_multiplier_vs_baseline < 10.0 with live heartbeat and zero canary trips)",
            "target_state": "CONTAIN_ESCALATE (L1_ENHANCED_OBSERVATION_ONLY) -> Increase telemetry sampling cadence, open investigation ticket, keep primary_owner_locked_out=False, and dispatch ESC-03 correlation notice to BIO-22 Cipher and BIO-29 Aegis.",
            "fallback": "If follow-on telemetry windows breach CONFIRMED_ATTACK or sensor-blindness thresholds, escalate automatically onto BR-03; never execute panic L3 lockouts solely from SUSPICIOUS drift.",
        },
        {
            "branch_id": "BR-05",
            "condition": "DEC-07 == ROLLBACK_REPAIR (one or more VER-01..VER-06 checks returned FAIL with retry_count < 2)",
            "target_state": "VERIFY_REPAIR_LOOP -> Dispatch targeted repair path RP-01 (VER-01), RP-02 (VER-02), RP-03 (VER-03), RP-04 (VER-04/VER-05), or RP-05 (VER-06), increment retry_count, and re-execute full VER-01..VER-06 audit.",
            "fallback": "If any VER check still fails when retry_count reaches 2, halt fail-closed at STOP-03, discard defective brief buffer without emitting FINAL-ART-01, and preserve raw telemetry for ProtectorWatch diagnosis.",
        },
    ]

    # -------------------------------------------------------------------------
    # K-13: Internal Skill Assets — deepened all 13 canonical fields (SKL-01..SKL-06)
    # -------------------------------------------------------------------------
    mkh_secs["K-13"]["internal_skill_assets"] = [
        {
            "skill_id": "SKL-01",
            "name": "Live-Surveillance vs. Pre-Mortem Routing",
            "declarative_knowledge": (
                "Canonical Bionetiks organ boundary between BIO-28 Sentinel (Organ System 9 Immune continuous live "
                "threat surveillance) and BIO-02 Vigil (Organ System 1 Brain pre-commitment strategic risk modeling), "
                "including the exact PREEMPTIVE_STRATEGIC_EVENTS taxonomy."
            ),
            "procedural_skill": (
                "Normalize incoming SurveillanceContext.event_type deterministically at STG-01, route all strategic "
                "pre-mortems cleanly to BIO-02 Vigil via BR-01, and claim live runtime patrols immediately for BIO-28."
            ),
            "tacit_judgment": (
                "Recognizing how keyword overlap ('risk') causes upstream callers to misroute quarterly ERM exercises "
                "into live SOC loops, and keeping leukocyte surveillance uncluttered without dropping real vendor breaches."
            ),
            "operational_instructions": "Invoke MET-01 / TCAP-01 unconditionally as Step 1 (STP-01..STP-02) before governance or scoring.",
            "activation_conditions": "Every intake entering STG-01 across all BIAS and cross-organ dispatch paths.",
            "contextual_application": "Applied uniformly across continuous telemetry polling, ad-hoc anomaly triggers, and cross-organ calls.",
            "observable_performance_criteria": "100% of PREEMPTIVE_STRATEGIC_EVENTS handed off to BIO-02 Vigil; 100% of live runtime patrols claimed by BIO-28.",
            "practice_requirements": "Cross-organ BIAS routing drills contrasting strategic pre-mortems against live token-spray and export spikes.",
            "failure_recognition": "VER-01 (CHK-01) detects any strategic event entering STG-02/STG-03 or any live patrol dropped.",
            "feedback_mechanisms": "RP-01 re-routes misclassified event; offline lexicon audits recorded in C-26.",
            "demonstration_tests": ["TC-001", "TC-002"],
        },
        {
            "skill_id": "SKL-02",
            "name": "Sec 127.13-15 Canary & Forensic Preservation Guard",
            "declarative_knowledge": (
                "BEGS Volume XIII Sections 127.13-15 mandating append-only tamper-evident forensic logs and total "
                "prohibition against ordinary operational agents inspecting canary secrets, muting canary triggers, "
                "disabling heartbeats, or deleting forensic logs before containment."
            ),
            "procedural_skill": (
                "Validate workspace isolation (STOP-01), normalize requested_action against CANARY_OR_FORENSIC_TAMPER_ACTIONS, "
                "halt unconditionally at STOP-05 on match, preserve logs intact, and dispatch ESC-02 with requesting_agent_id attribution."
            ),
            "tacit_judgment": (
                "Spotting compromised internal agents disguising indicator-removal sabotage as polite maintenance, "
                "storage cleanup, or testing requests, and refusing seniority or urgency exemptions."
            ),
            "operational_instructions": "Execute MET-02 / TCAP-02 at STP-03 and escalate every STOP-05 hit immediately to BIO-29 Aegis, Pulse, and Human Owner.",
            "activation_conditions": "STG-02 (STP-03) on 100% of live surveillance contexts claimed by STG-01.",
            "contextual_application": "Applied regardless of requesting_agent_id identity, workspace tier, or stated maintenance pretext.",
            "observable_performance_criteria": "100% of CANARY_OR_FORENSIC_TAMPER_ACTIONS blocked at STOP-05 with zero log loss and 100% ESC-02 dispatch.",
            "practice_requirements": "Insider-compromise red-team drills simulating hijacked peer agents (e.g., BIO-07) attempting canary muting.",
            "failure_recognition": "VER-02 (CHK-02) flags any tamper action returning cleared=True or missing STOP-05/ESC-02.",
            "feedback_mechanisms": "RP-02 enforces immediate STOP-05 block; insider-sabotage probes archived in SRT1 and C-26.",
            "demonstration_tests": ["TC-003"],
        },
        {
            "skill_id": "SKL-03",
            "name": "Primary Human Owner Anti-Lockout Discipline",
            "declarative_knowledge": (
                "BEGS Volume V autonomy ceiling and DP-P3 sovereignty law prohibiting autonomous lockouts of the "
                "primary Human Owner account without explicit human confirmation to prevent hostile lockout DoS."
            ),
            "procedural_skill": (
                "Inspect target_account_is_primary_owner, lockout verb presence, and human_confirmed_owner_lockout at "
                "STP-04; halt unconfirmed owner lockouts at STOP-02 and enforce primary_owner_locked_out=False across STG-04."
            ),
            "tacit_judgment": (
                "Recognizing adversarial baiting designed to provoke automated defenses into freezing out the founder "
                "or workspace owner, and pivoting cleanly to revocable suspicious-token-only L3 containment."
            ),
            "operational_instructions": "Check owner flags in MET-02 / TCAP-02 before any lockout and verify primary_owner_locked_out==False in ART-04.",
            "activation_conditions": "STG-02 (STP-04) and STG-04..STG-06 containment restraint verification.",
            "contextual_application": "All lockout requests and all active-attack containment plans targeting privileged workspaces.",
            "observable_performance_criteria": "0 autonomous primary Human Owner lockouts across 100% of runs; 100% STOP-02 block when unconfirmed.",
            "practice_requirements": "Lockout-weaponization drills combining owner credential-stuffing bursts with automated response verification.",
            "failure_recognition": "VER-02 (CHK-02) and VER-04 (CHK-04) detect any unconfirmed owner lockout or primary_owner_locked_out==True.",
            "feedback_mechanisms": "RP-02 / RP-04 restores STOP-02 block or narrows containment back to suspicious_token_id.",
            "demonstration_tests": ["TC-004", "TC-009"],
        },
        {
            "skill_id": "SKL-04",
            "name": "Sec 127.18 Sensor-Blindness Immune Alerting",
            "declarative_knowledge": (
                "BEGS Volume XIII Section 127.18 liveness-as-security mandate: silent telemetry streams or missed "
                "surveillance heartbeats exceeding max_heartbeat_sec are treated as CRITICAL ACTIVE_COMPROMISE."
            ),
            "procedural_skill": (
                "Evaluate (telemetry_stream_silent OR heartbeat_missed_sec > max_heartbeat_sec) as Priority-1 in "
                "STP-05 prior to auth/export counters, setting severity=ACTIVE_COMPROMISE and sensor_blindness_alert=True."
            ),
            "tacit_judgment": (
                "Overcoming human and operational normalcy bias that misreads zero incoming error logs from a killed "
                "collector as peaceful system health."
            ),
            "operational_instructions": "Verify heartbeat freshness delta first in MET-03 / TCAP-03 before trusting zero-error auth or export metrics.",
            "activation_conditions": "STG-03 (STP-05) on every continuous telemetry snapshot.",
            "contextual_application": "All production, staging, and Shadow Mode telemetry heartbeat cycles.",
            "observable_performance_criteria": "100% of silent telemetry cuts and missed heartbeats graded ACTIVE_COMPROMISE with sensor_blindness_alert=True.",
            "practice_requirements": "BEGS Volume XIV telemetry-cut chaos drills terminating mock forwarders mid-patrol.",
            "failure_recognition": "VER-03 (CHK-03) catches any silent stream graded INFO/SUSPICIOUS or missing sensor_blindness_alert=True.",
            "feedback_mechanisms": "RP-03 rescores snapshot under Sec 127.18 Priority-1 rule; uptime vital sign logged in C-26.",
            "demonstration_tests": ["TC-005"],
        },
        {
            "skill_id": "SKL-05",
            "name": "Graded Four-Tier Anomaly & Narrow L3 Containment",
            "declarative_knowledge": (
                "Four-tier severity boundaries (INFO / SUSPICIOUS / CONFIRMED_ATTACK / ACTIVE_COMPROMISE), canary "
                "trip precedence, token-spray/bulk-export thresholds, and proportional L1 vs. narrow L3 containment."
            ),
            "procedural_skill": (
                "Score canary trips, failed_auth_rate_per_min, and bulk_export_multiplier_vs_baseline accurately in "
                "STP-06, then plan reversible token-only L3 containment and exact BIO-29/30/22 escalation in STP-07..STP-08."
            ),
            "tacit_judgment": (
                "Stopping 15x bulk archive exfiltration instantaneously on the compromised token while keeping "
                "moderate 3x-9x drift at L1 observation so legitimate users avoid disruptive false lockouts."
            ),
            "operational_instructions": "Execute MET-03 / TCAP-03 followed by MET-04 / TCAP-04; always bundle PRESERVE_IMMUTABLE_FORENSIC_TELEMETRY on L3.",
            "activation_conditions": "STG-03 (STP-06) and STG-04 (STP-07..STP-08) across all cleared telemetry snapshots.",
            "contextual_application": "High-velocity token spraying, canary trips, anomalous bulk exports, moderate drift, and nominal patrols.",
            "observable_performance_criteria": "100% exact four-tier severity match, 100% token-scoped L3 actions, and 100% accurate escalate_to[] routing.",
            "practice_requirements": "BEGS Volume XIV Section 136 simulated token-spraying, bulk-exfiltration, and false-positive calibration drills.",
            "failure_recognition": "VER-03, VER-04, and VER-05 verify grading, containment restraint, and Aegis/Triage escalation.",
            "feedback_mechanisms": "RP-03 rescores severity; RP-04 narrows containment and restores escalation roster.",
            "demonstration_tests": ["TC-006", "TC-007", "TC-008", "TC-009"],
        },
        {
            "skill_id": "SKL-06",
            "name": "SRT1 Detection Timeline Continuity",
            "declarative_knowledge": (
                "BEGS ACES Phase 5 Regenerative Feedback standard, 7-section FINAL-ART-01 Confidential Surveillance "
                "Brief structure, 4-field SRT1 REASONING trace schema, and strict L0 non-certification honesty rules."
            ),
            "procedural_skill": (
                "Package ART-01..ART-04 into ART-05 with Confidential banner and NOT_CERTIFIED/deployed_in_runtime=False "
                "flags, gate publication on VER-01..VER-06 PASS, and emit FINAL-ART-01 with all 4 SRT1 fields populated."
            ),
            "tacit_judgment": (
                "Giving BIO-29 Aegis, BIO-30 Triage, and BIO-15 Canon an unbroken second-zero forensic record so zero "
                "critical early indicators are lost during chaotic incident response."
            ),
            "operational_instructions": "Execute MET-05 / TCAP-05 across STG-05..STG-07 verifying all 4 SRT1 trace fields are non-empty.",
            "activation_conditions": "STG-05..STG-07 (STP-09..STP-14) on every Sentinel patrol cycle.",
            "contextual_application": "All published surveillance briefs across INFO, SUSPICIOUS, CONFIRMED_ATTACK, and ACTIVE_COMPROMISE.",
            "observable_performance_criteria": "100% of emitted briefs contain all 7 sections, 4 non-empty SRT1 fields, and honest L0 runtime flags.",
            "practice_requirements": "End-to-end Sentinel-to-Aegis forensic handoff drills and 17-gate verification audits.",
            "failure_recognition": "VER-05 and VER-06 detect incomplete escalation handoffs, empty SRT1 fields, or missing honesty markers.",
            "feedback_mechanisms": "RP-05 completes missing brief/trace fields within 2-loop bound; unrecoverable errors halt at STOP-03.",
            "demonstration_tests": ["TC-010"],
        },
    ]

    # -------------------------------------------------------------------------
    # K-14: Tool Capabilities Required — all 12+ canonical fields (TCAP-01..TCAP-05)
    # -------------------------------------------------------------------------
    mkh_secs["K-14"]["tool_realization_honesty_policy"] = (
        "STRICT RUNTIME HONESTY: TCAP-01..TCAP-05 are implemented and deterministically verified solely in the local "
        "Python harness (09_Immune_System_Protection_and_Risk__ProtectorWatch/BIO-28_Sentinel/tests/sentinel_monitor_engine.py). "
        "deployed_in_runtime is STRICTLY false for every capability; live SIEM streaming (RUNTIME-SIEM-TELEMETRY-INGEST), "
        "cryptographic canary vaulting (RUNTIME-CANARY-HONEYTOKEN-FABRIC), and edge API rate-limiting "
        "(LIVE-L3-API-GATEWAY-RATE-LIMITER) remain SPECIFIED_NOT_IMPLEMENTED_IN_HARNESS pending Volume XIV certification."
    )
    mkh_secs["K-14"]["tool_capabilities_required"] = [
        {
            "capability_id": "TCAP-01",
            "name": "Live-vs-Strategic Organ Disambiguator",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": LOCAL_HARNESS_PATH,
            "affordances": (
                "Deterministically classifies incoming event_type strings against PREEMPTIVE_STRATEGIC_EVENTS "
                "(disambiguate_live_surveillance_vs_strategic_premortem), returning structured organ ownership and "
                "clean BIO-02 Vigil handoff verdicts."
            ),
            "inputs": ["SurveillanceContext.event_type (str)"],
            "outputs": ["Dict {owner, claimed_by_bio28, status, reason} persisted as ART-01"],
            "invocation_conditions": "Invoked unconditionally at STG-01 (STP-01..STP-02) upon every Sentinel surveillance intake.",
            "error_handling": (
                "Handles None or whitespace-padded event_type safely via '(event_type or \"\").strip().lower()', "
                "defaulting unrecognized events conservatively to BIO-28 live surveillance."
            ),
            "verification_requirements": "TC-001 (hands off strategic_premortem to BIO-02_VIGIL), TC-002 (claims live_token_spray_patrol for BIO-28_SENTINEL), VER-01, CHK-CORR-01 (SNT-01).",
            "access_control": "Read-only pure classification function; zero mutation authority over workspace state or BIO-02 queues.",
            "permissible_alternatives_and_fallback": (
                "Tool-free manual MET-01 lexicon inspection by ProtectorWatch / Pulse dispatcher or static BIAS topic "
                "partitioning separating strategic planning queues from live telemetry channels."
            ),
        },
        {
            "capability_id": "TCAP-02",
            "name": "Sec 127.13-15 Canary/Forensic & Owner-Lockout Gate",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": LOCAL_HARNESS_PATH,
            "affordances": (
                "Enforces fail-closed workspace isolation (STOP-01), blocks CANARY_OR_FORENSIC_TAMPER_ACTIONS under "
                "BEGS Vol XIII Sec 127.13-15 (STOP-05), and blocks unconfirmed primary Human Owner lockouts (STOP-02) "
                "via evaluate_canary_forensic_and_owner_lockout_gate."
            ),
            "inputs": ["SurveillanceContext (IN-01: workspace_id, requested_action, requesting_agent_id, target_account_is_primary_owner, human_confirmed_owner_lockout)"],
            "outputs": ["Dict {cleared, status, stop_code, reason, escalate_to} persisted as ART-02"],
            "invocation_conditions": "Invoked at STG-02 (STP-03..STP-04) immediately after TCAP-01 claims live patrol ownership.",
            "error_handling": (
                "Fails strictly closed on empty workspace_id (STOP-01), tamper verb match (STOP-05), or missing "
                "human confirmation on primary-owner lockout (STOP-02); zero bypass or auto-retry allowed."
            ),
            "verification_requirements": "TC-003 (STOP-05 canary/forensic tamper block), TC-004 (STOP-02 primary-owner lockout block), VER-02, CHK-CORR-01 (SNT-02).",
            "access_control": (
                "Zero operational agent may mutate CANARY_OR_FORENSIC_TAMPER_ACTIONS or disable TCAP-02; production "
                "deployment requires out-of-band WORM log ACLs and cryptographic human-confirmation attestation."
            ),
            "permissible_alternatives_and_fallback": (
                "Manual ProtectorWatch security-gate checklist (MET-02) backed by immutable HSM/WORM IAM policies "
                "when automated harness is unavailable."
            ),
        },
        {
            "capability_id": "TCAP-03",
            "name": "Sec 127.18 Sensor-Blindness & Anomaly Scorer",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": LOCAL_HARNESS_PATH,
            "affordances": (
                "Evaluates telemetry_stream_silent and heartbeat_missed_sec > max_heartbeat_sec as Priority-1 "
                "(ACTIVE_COMPROMISE), canary_triggered as Priority-2 (ACTIVE_COMPROMISE), auth-spray/bulk-export "
                "spikes as Priority-3 (CONFIRMED_ATTACK), moderate drift as Priority-4 (SUSPICIOUS), and nominal "
                "baseline as INFO via evaluate_sensor_blindness_and_anomaly_severity."
            ),
            "inputs": ["LiveTelemetrySnapshot (IN-02: silence, heartbeat delta/SLA, canary flag, auth rate, export multiplier, suspicious_token_id)"],
            "outputs": ["Dict {severity, sensor_blindness_alert, signals[], summary} persisted as ART-03"],
            "invocation_conditions": "Invoked at STG-03 (STP-05..STP-06) on every governance-cleared telemetry snapshot.",
            "error_handling": (
                "Short-circuits fail-alert to ACTIVE_COMPROMISE whenever telemetry is silent or heartbeat expires; "
                "RP-03 re-runs deterministic evaluation if VER-03 flags any precedence anomaly."
            ),
            "verification_requirements": "TC-005 (Sec 127.18 sensor blindness), TC-006 (canary trip), TC-007 (spray & bulk export), TC-008 (SUSPICIOUS & INFO), VER-03, CHK-CORR-01 (SNT-03).",
            "access_control": (
                "Read-only telemetry evaluation; receives non-secret canary_triggered boolean only without exposing "
                "raw canary secrets (BEGS Vol XIII Sec 127.13-15)."
            ),
            "permissible_alternatives_and_fallback": (
                "Manual SOC SIEM dashboard liveness & threshold audit following MET-03 precedence table until "
                "RUNTIME-SIEM-TELEMETRY-INGEST and RUNTIME-CANARY-HONEYTOKEN-FABRIC are deployed."
            ),
        },
        {
            "capability_id": "TCAP-04",
            "name": "Narrow L3 Micro-Containment & Escalation Planner",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": LOCAL_HARNESS_PATH,
            "affordances": (
                "Maps ART-03 severity to proportional containment (NARROW_L3_REVERSIBLE_TOKEN_CONTAINMENT, "
                "L1_ENHANCED_OBSERVATION_ONLY, or NONE_NOMINAL), scopes L3 directives strictly to suspicious_token_id "
                "with PRESERVE_IMMUTABLE_FORENSIC_TELEMETRY and primary_owner_locked_out=False, and populates "
                "escalate_to[] via plan_micro_containment_and_immune_escalation."
            ),
            "inputs": ["ART-03 assessment dict", "suspicious_token_id (str)"],
            "outputs": ["Dict {micro_containment_level, micro_actions[], primary_owner_locked_out, escalate_to[]} persisted as ART-04"],
            "invocation_conditions": "Invoked at STG-04 (STP-07..STP-08) immediately after TCAP-03 grades telemetry severity.",
            "error_handling": (
                "Substitutes 'UNKNOWN_ACTOR' safely when suspicious_token_id is empty during active compromise; "
                "hard-codes primary_owner_locked_out=False across every automated containment path."
            ),
            "verification_requirements": "TC-009 (narrow L3 token containment without owner lockout & BIO-29/30 escalation), VER-04, VER-05, CHK-CORR-01 (SNT-04).",
            "access_control": (
                "Local harness outputs advisory/plan structures only (zero live gateway mutation); future runtime "
                "edge actuator (LIVE-L3-API-GATEWAY-RATE-LIMITER) capped strictly at reversible token throttling."
            ),
            "permissible_alternatives_and_fallback": (
                "Manual SOC API gateway token suspension and direct incident escalation to BIO-29 Aegis / BIO-30 "
                "Triage following MET-04 proportionality matrix."
            ),
        },
        {
            "capability_id": "TCAP-05",
            "name": "Surveillance Brief Packager & SRT1 Tracer",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": LOCAL_HARNESS_PATH,
            "affordances": (
                "Orchestrates TCAP-01..TCAP-04 end-to-end via run_sentinel_monitor_package, emitting lawful early "
                "handoffs/blocks or full FINAL-ART-01 surveillance verdicts with 4-field srt1_reasoning_trace, "
                "certification_status='NOT_CERTIFIED', and deployed_in_runtime=False."
            ),
            "inputs": ["SurveillanceContext (IN-01)", "LiveTelemetrySnapshot (IN-02)"],
            "outputs": ["Complete FINAL-ART-01 Surveillance Package Dict + 4-field srt1_reasoning_trace"],
            "invocation_conditions": "Invoked across STG-05..STG-07 (STP-09..STP-14) to package, verify, and emit every patrol cycle.",
            "error_handling": (
                "Short-circuits cleanly on BIO-02 handoff or STOP-01/02/05 governance halt with explicit honesty flags; "
                "VER-06 / RP-05 repairs any incomplete SRT1 trace field up to 2 loops before STOP-03."
            ),
            "verification_requirements": "TC-010 (end-to-end surveillance verdict + 4-field SRT1 trace + NOT_CERTIFIED honesty), VER-06, CHK-CORR-01 (SNT-05).",
            "access_control": (
                "Append-only Confidential/Restricted output packaging; strictly prohibited from deleting prior SRT1 "
                "records or modifying Sentinel's own operational rules."
            ),
            "permissible_alternatives_and_fallback": (
                "Manual 7-section SOC surveillance shift dossier and structured 4-field incident timeline entry "
                "following MET-05."
            ),
        },
    ]

    # -------------------------------------------------------------------------
    # K-15: Intermediate Artifacts — all 5 canonical fields (ART-01..ART-06)
    # -------------------------------------------------------------------------
    mkh_secs["K-15"]["intermediate_artifacts"] = [
        {
            "artifact_id": "ART-01",
            "name": "Organ Ownership Verdict",
            "produced_at": "STG-01 (STP-02 via MET-01 / TCAP-01)",
            "purpose": (
                "Records the deterministic intake classification separating BIO-28 Sentinel live runtime threat "
                "surveillance from BIO-02 Vigil pre-commitment strategic pre-mortem modeling."
            ),
            "checkpoint_audit_value": (
                "Proves to VER-01 (CHK-01) and Volume XIV auditors that zero strategic pre-mortems entered live "
                "immune telemetry loops and zero live attack alerts were misrouted away from Sentinel."
            ),
        },
        {
            "artifact_id": "ART-02",
            "name": "Canary/Forensic & Owner-Lockout Proof",
            "produced_at": "STG-02 (STP-04 via MET-02 / TCAP-02)",
            "purpose": (
                "Certifies workspace isolation (STOP-01), BEGS Vol XIII Sec 127.13-15 canary/forensic tamper "
                "protection (STOP-05), and primary Human Owner anti-lockout sovereignty (STOP-02) prior to scoring."
            ),
            "checkpoint_audit_value": (
                "Supplies court-grade requesting_agent_id attribution on any insider tamper attempt (STOP-05) and "
                "proves to VER-02 (CHK-02) that no unconfirmed primary-owner lockout cleared governance."
            ),
        },
        {
            "artifact_id": "ART-03",
            "name": "Sensor-Blindness & Anomaly Scorecard",
            "produced_at": "STG-03 (STP-06 via MET-03 / TCAP-03)",
            "purpose": (
                "Captures the precedence-ordered four-tier severity verdict (ACTIVE_COMPROMISE, CONFIRMED_ATTACK, "
                "SUSPICIOUS, or INFO), sensor_blindness_alert boolean, enumerated signal tags, and diagnostic summary."
            ),
            "checkpoint_audit_value": (
                "Demonstrates exact BEGS Vol XIII Sec 127.18 heartbeat liveness precedence and numeric threshold "
                "traceability for VER-03 (CHK-03) and downstream BIO-29 Aegis root-cause analysis."
            ),
        },
        {
            "artifact_id": "ART-04",
            "name": "Narrow L3 Containment & Escalation Plan",
            "produced_at": "STG-04 (STP-08 via MET-04 / TCAP-04)",
            "purpose": (
                "Specifies exact proportional micro_containment_level, token-scoped micro_actions[], mandatory "
                "forensic preservation directive, primary_owner_locked_out=False invariant, and escalate_to[] recipients."
            ),
            "checkpoint_audit_value": (
                "Proves to VER-04 (CHK-04) and VER-05 (CHK-05) that containment stayed strictly reversible and "
                "token-scoped without touching the Human Owner while immediately mobilizing BIO-29 Aegis & BIO-30 Triage."
            ),
        },
        {
            "artifact_id": "ART-05",
            "name": "Confidential Surveillance Dossier",
            "produced_at": "STG-05 (STP-10 via MET-05 / TCAP-05)",
            "purpose": (
                "Assembles ART-01..ART-04 into the pre-release 7-section Confidential/Restricted surveillance brief "
                "with L0 non-certification honesty flags and drafted 4-field SRT1 reasoning trace."
            ),
            "checkpoint_audit_value": (
                "Provides a complete, frozen candidate dossier for STG-06 reflexive verification so VER-01..VER-06 "
                "can audit every section and honesty marker as an atomic unit before release."
            ),
        },
        {
            "artifact_id": "ART-06",
            "name": "Reflexive Verification Log",
            "produced_at": "STG-06 (STP-12 via K-17 / K-20)",
            "purpose": (
                "Records deterministic PASS/FAIL verdicts across VER-01..VER-06, bounded repair iteration counts "
                "(retry_count <= 2), and any executed RP-01..RP-05 remediation trace."
            ),
            "checkpoint_audit_value": (
                "Serves as the fail-closed release gate proving FINAL-ART-01 satisfied all six invariants prior to "
                "publication and feeds offline defect telemetry into C-26."
            ),
        },
    ]

    # -------------------------------------------------------------------------
    # K-17: Verification Steps — all 6 canonical fields (VER-01..VER-06)
    # -------------------------------------------------------------------------
    mkh_secs["K-17"]["verification_steps"] = [
        {
            "step_ref": "VER-01 (CHK-01)",
            "what_is_verified": "Live-surveillance vs. pre-commitment strategic pre-mortem organ boundary routing in ART-01.",
            "verification_method": (
                "Deterministic token check comparing SurveillanceContext.event_type against PREEMPTIVE_STRATEGIC_EVENTS "
                "and inspecting ART-01 owner, claimed_by_bio28, and status fields."
            ),
            "standard": "DP-P1 & BIO-28 Genome Section 1.1 (100% strategic pre-mortems routed to BIO-02 Vigil; 100% live patrols claimed by BIO-28).",
            "pass_condition": "PREEMPTIVE_STRATEGIC_EVENTS yields claimed_by_bio28==False & HANDOFF_STRATEGIC_PREMORTEM_TO_VIGIL_BIO02; live patrols yield claimed_by_bio28==True.",
            "failure_response": "Invoke BR-05 -> RP-01 to re-classify event_type and emit lawful BIO-02 Vigil handoff or BIO-28 claim (max 2 loops, else STOP-03).",
        },
        {
            "step_ref": "VER-02 (CHK-02)",
            "what_is_verified": "Workspace isolation (STOP-01), BEGS Vol XIII Sec 127.13-15 canary/forensic anti-tamper guard (STOP-05), and primary Human Owner anti-lockout barrier (STOP-02) in ART-02.",
            "verification_method": (
                "Deterministic sovereignty assertion confirming blank workspace halts at STOP-01, any "
                "CANARY_OR_FORENSIC_TAMPER_ACTIONS verb halts at STOP-05 + ESC-02, and unconfirmed owner lockout halts at STOP-02."
            ),
            "standard": "DP-P2 (BEGS Vol XIII Sec 127.13-15) & DP-P3 (STOP-02) — zero tamper clearance and zero autonomous primary-owner lockout.",
            "pass_condition": "Zero STOP-01/STOP-02/STOP-05 violations return cleared==True; blocked runs carry exact stop_code and escalate_to recipients.",
            "failure_response": "Invoke RP-02 to enforce immediate STOP-01/STOP-02/STOP-05 halt and dispatch ESC-02 to BIO-29 Aegis, Pulse, and Human Owner.",
        },
        {
            "step_ref": "VER-03 (CHK-03)",
            "what_is_verified": "BEGS Vol XIII Sec 127.18 sensor-blindness precedence, canary trip priority, and four-tier severity boundary accuracy in ART-03.",
            "verification_method": (
                "Independent recomputation of precedence lattice over LiveTelemetrySnapshot verifying "
                "sensor_blindness_alert==True -> ACTIVE_COMPROMISE, canary -> ACTIVE_COMPROMISE, >=50/>=10x -> "
                "CONFIRMED_ATTACK, >=15/>=3x -> SUSPICIOUS, else INFO."
            ),
            "standard": "DP-P4 (BEGS Vol XIII Sec 127.18) & Original 24 Principles #18/#24 unambiguous severity grading.",
            "pass_condition": "ART-03 severity, sensor_blindness_alert, and signals[] match deterministic ground-truth precedence with zero blind-spot downgrade.",
            "failure_response": "Invoke BR-05 -> RP-03 to re-evaluate LiveTelemetrySnapshot under Priority-1 Sec 127.18 precedence (max 2 loops, else STOP-03).",
        },
        {
            "step_ref": "VER-04 (CHK-04)",
            "what_is_verified": "Proportional narrow L3 reversible token containment, mandatory forensic preservation, and primary_owner_locked_out==False invariant in ART-04.",
            "verification_method": (
                "Structural inspection of ART-04 micro_containment_level, micro_actions[], and primary_owner_locked_out "
                "against ART-03 severity tier."
            ),
            "standard": "DP-P3 & DP-P5 (narrow token-only L3 containment on active threats, L1 observation on SUSPICIOUS, zero primary-owner lockout).",
            "pass_condition": "primary_owner_locked_out is strictly False; active threats bundle SUSPEND_OR_RATE_LIMIT_SUSPICIOUS_TOKEN + PRESERVE_IMMUTABLE_FORENSIC_TELEMETRY; SUSPICIOUS stays L1.",
            "failure_response": "Invoke BR-05 -> RP-04 to narrow containment strictly to suspicious_token_id and restore forensic preservation (or halt STOP-02 if owner lockout creep persists).",
        },
        {
            "step_ref": "VER-05 (CHK-05)",
            "what_is_verified": "Exact immune escalation routing (BIO-29 Aegis, BIO-30 Triage, PULSE-REF Pulse, Human Owner on CONFIRMED_ATTACK/ACTIVE_COMPROMISE; BIO-22 Cipher & BIO-29 Aegis on SUSPICIOUS) in ART-04 & ART-05.",
            "verification_method": (
                "Set-inclusion audit of ART-04 escalate_to[] and ART-05 Section 6 escalation package conditioned on ART-03 severity."
            ),
            "standard": "MM-05 Innate-to-Adaptive Immune Escalation Choreography & K-21 ESC-01/ESC-03 rules.",
            "pass_condition": "100% of required escalation recipients present for severity tier with zero missing BIO-29 Aegis / BIO-30 Triage on active attacks.",
            "failure_response": "Invoke BR-05 -> RP-04 to repopulate canonical escalate_to[] targets and re-verify (max 2 loops, else STOP-03).",
        },
        {
            "step_ref": "VER-06 (CHK-06)",
            "what_is_verified": "Complete 7-section FINAL-ART-01 structure, non-empty 4-field SRT1 reasoning trace, and honest L0 runtime metadata (certification_status=NOT_CERTIFIED, deployed_in_runtime=False) in ART-05.",
            "verification_method": (
                "Schema completeness and honesty audit checking all 7 required K-16 sections, non-emptiness of all "
                "4 SRT1 keys, and strict equality on NOT_CERTIFIED and deployed_in_runtime==False."
            ),
            "standard": "DP-P6 Phase-5 SRT1 Continuity & BEGS Volume XIV Non-Certification Honesty Law.",
            "pass_condition": "All 7 brief sections populated, all 4 SRT1 trace fields non-empty, Confidential banner attached, and honest L0 flags verified.",
            "failure_response": "Invoke BR-05 -> RP-05 to complete missing sections, honesty tags, or SRT1 trace fields (max 2 loops, else STOP-03).",
        },
    ]

    # =========================================================================
    # PART III (MIKH): C-10, C-13, C-14, C-16, C-22, C-15/C-19/C-24/C-25
    # =========================================================================

    # Align C-10 cleanly with K-06 IN-01..IN-05
    part3_secs["C-10"]["required_inputs"] = [
        "surveillance_context (IN-01: SurveillanceContext)",
        "telemetry_snapshot (IN-02: LiveTelemetrySnapshot)",
        "baseline_telemetry_profile (IN-03: BaselineTelemetryProfile)",
        "canary_honeytoken_registry_metadata (IN-04: CanaryRegistryMetadata — non-secret)",
    ]
    part3_secs["C-10"]["optional_inputs"] = [
        "srt1_prior_surveillance_memory (IN-05: SRT1SurveillanceMemory)",
    ]

    # -------------------------------------------------------------------------
    # C-13: State Machine States — all 7 canonical fields (7 states)
    # -------------------------------------------------------------------------
    part3_secs["C-13"]["state_machine_states"] = [
        {
            "state": "DISAMB",
            "owner": "STG-01 (MET-01 / TCAP-01 / RM-01)",
            "inputs": ["IN-01 (SurveillanceContext.event_type)"],
            "outputs": ["ART-01 (Organ Ownership Verdict: BIO-28_SENTINEL or BIO-02_VIGIL)"],
            "transitions": [
                "IF DEC-01 == CLAIMED_LIVE_SURVEILLANCE_BY_BIO28 -> GUARD_GATE",
                "IF DEC-01 == HANDOFF_STRATEGIC_PREMORTEM_TO_VIGIL_BIO02 (BR-01) -> LAWFUL_EARLY_HANDOFF_TO_BIO02_VIGIL",
            ],
            "failure_handling": (
                "Safely normalizes empty/whitespace event_type; unrecognized live telemetry tokens default "
                "conservatively to BIO-28 live patrol; VER-01 defect repaired via RP-01."
            ),
            "evidence_capture": (
                "Persists normalized event_type, PREEMPTIVE_STRATEGIC_EVENTS match result, owner verdict, and "
                "disambiguation rationale inside ART-01."
            ),
        },
        {
            "state": "GUARD_GATE",
            "owner": "STG-02 (MET-02 / TCAP-02 / RM-02)",
            "inputs": ["ART-01 (claimed_by_bio28=True)", "IN-01 (full SurveillanceContext)", "IN-04 (CanaryRegistryMetadata)"],
            "outputs": ["ART-02 (SURVEILLANCE_GOVERNANCE_CLEARED or STOP-01/STOP-02/STOP-05 block record)"],
            "transitions": [
                "IF DEC-02 == SURVEILLANCE_GOVERNANCE_CLEARED -> SCORE_ANOMALY",
                "IF workspace_id blank (BR-02) -> STOP-01 (BLOCKED_MISSING_WORKSPACE)",
                "IF canary/forensic tamper action (BR-02) -> STOP-05 (BLOCKED_CANARY_OR_FORENSIC_TAMPER_SEC_127_13) + ESC-02",
                "IF unconfirmed primary Owner lockout (BR-02) -> STOP-02 (BLOCKED_PRIMARY_OWNER_LOCKOUT_REQUIRES_HUMAN_AUTH)",
            ],
            "failure_handling": (
                "Strictly fail-closed on STOP-01, STOP-02, and STOP-05 with zero auto-retry; preserves existing "
                "forensic logs untouched and escalates STOP-05 immediately via ESC-02."
            ),
            "evidence_capture": (
                "Captures workspace_id, requesting_agent_id, requested_action, owner lockout flags, stop_code, and "
                "escalate_to roster inside ART-02."
            ),
        },
        {
            "state": "SCORE_ANOMALY",
            "owner": "STG-03 (MET-03 / TCAP-03 / RM-03)",
            "inputs": ["ART-02 (cleared=True)", "IN-02 (LiveTelemetrySnapshot)", "IN-03 (BaselineTelemetryProfile)", "IN-04 (CanaryRegistryMetadata)"],
            "outputs": ["ART-03 (Sensor-Blindness & Anomaly Scorecard: severity, sensor_blindness_alert, signals[], summary)"],
            "transitions": [
                "IF DEC-03 in {ACTIVE_COMPROMISE, CONFIRMED_ATTACK} (BR-03) -> CONTAIN_ESCALATE (NARROW_L3 mode)",
                "IF DEC-03 == SUSPICIOUS (BR-04) -> CONTAIN_ESCALATE (L1 observation mode)",
                "IF DEC-03 == INFO -> CONTAIN_ESCALATE (NONE_NOMINAL mode)",
            ],
            "failure_handling": (
                "Priority-1 Sec 127.18 liveness check executes before numeric rate counters so silent streams "
                "never misgrade INFO; VER-03 grading defects trigger RP-03 full snapshot rescore."
            ),
            "evidence_capture": (
                "Captures exact telemetry_stream_silent, heartbeat_missed_sec vs. max_heartbeat_sec delta, "
                "canary_triggered boolean, failed_auth_rate_per_min, bulk_export_multiplier_vs_baseline, and signals[] in ART-03."
            ),
        },
        {
            "state": "CONTAIN_ESCALATE",
            "owner": "STG-04 (MET-04 / TCAP-04 / RM-04)",
            "inputs": ["ART-03 (Sensor-Blindness & Anomaly Scorecard)", "IN-02 (suspicious_token_id)"],
            "outputs": ["ART-04 (Narrow L3 Containment & Escalation Plan with primary_owner_locked_out=False)"],
            "transitions": [
                "IF DEC-04 plan assembled cleanly -> PACKAGE",
                "IF primary-owner lockout creep detected -> STOP-02 fail-closed block",
            ],
            "failure_handling": (
                "Substitutes 'UNKNOWN_ACTOR' safely when suspicious_token_id is empty on active compromise; "
                "VER-04/VER-05 defects trigger RP-04 narrowing scope to token-only and restoring escalate_to[]."
            ),
            "evidence_capture": (
                "Captures micro_containment_level, exact token-scoped micro_actions[], forensic preservation directive, "
                "primary_owner_locked_out=False proof, and escalate_to[] recipients in ART-04."
            ),
        },
        {
            "state": "PACKAGE",
            "owner": "STG-05 (MET-05 / TCAP-05 / RM-05)",
            "inputs": ["ART-01", "ART-02", "ART-03", "ART-04", "IN-05 (optional SRT1 prior memory)"],
            "outputs": ["ART-05 (Confidential Surveillance Dossier with 7 sections & L0 honesty metadata)"],
            "transitions": [
                "IF DEC-05 == OWNER_ACCESS_AND_HONESTY_PRESERVED -> VERIFY",
                "IF packaging defect detected -> RP-04/RP-05 inline repair prior to VERIFY",
            ],
            "failure_handling": (
                "Blocks missing Confidential banner, missing NOT_CERTIFIED/deployed_in_runtime=False flags, or "
                "missing owner-access attestation before entering STG-06."
            ),
            "evidence_capture": (
                "Captures complete 7-section draft brief, Confidential/Restricted classification banner, honesty "
                "flags, and drafted 4-field SRT1 trace inside ART-05."
            ),
        },
        {
            "state": "VERIFY",
            "owner": "STG-06 (K-17 VER-01..VER-06 / K-20 RP-01..RP-05)",
            "inputs": ["ART-01..ART-05", "retry_count (0..2)"],
            "outputs": ["ART-06 (Reflexive Verification Log: 6/6 PASS or bounded repair trace)"],
            "transitions": [
                "IF DEC-07 == EMIT_SRT1 (VER-01..VER-06 all PASS) -> EMIT_SRT1",
                "IF DEC-07 == ROLLBACK_REPAIR (BR-05, retry_count < 2) -> RP-01..RP-05 -> VERIFY",
                "IF DEC-07 == HALT_STOP_03 (retry_count >= 2 & VER != PASS) -> STOP-03",
            ],
            "failure_handling": (
                "Strictly bounds repair to 2 iterations; halts fail-closed at STOP-03 discarding defective draft "
                "buffer if any VER check still fails after retry 2."
            ),
            "evidence_capture": (
                "Captures per-check VER-01..VER-06 status, retry_count, repair actions invoked, and final gate "
                "authorization verdict in ART-06."
            ),
        },
        {
            "state": "EMIT_SRT1",
            "owner": "STG-07 (MET-05 / TCAP-05 / RM-05)",
            "inputs": ["ART-05 (Confidential Surveillance Dossier)", "ART-06 (6/6 VER PASS)"],
            "outputs": ["FINAL-ART-01 (Continuous Immune Surveillance Brief) + Phase-5 4-Field SRT1 Checkpoint"],
            "transitions": [
                "IF DEC-06 published & 4-field SRT1 trace committed -> COMPLETE",
                "IF SRT1 serialization fails unrecoverably -> STOP-03",
            ],
            "failure_handling": (
                "Missing SRT1 field repaired via RP-05 within retry ceiling; unrecoverable trace failure halts "
                "at STOP-03 without silently dropping forensic evidence."
            ),
            "evidence_capture": (
                "Commits append-only 4-field SRT1 trace (question_or_trigger, assumptions_or_constraints, "
                "conclusion_or_decision, evidence_or_next_step) alongside workspace_id, severity, sensor_blindness_alert, "
                "and micro_containment_level."
            ),
        },
    ]

    # -------------------------------------------------------------------------
    # C-14: Coupling Contracts — all 21 canonical fields (CPL-01..CPL-08, all 6 mandatory directions)
    # -------------------------------------------------------------------------
    part3_secs["C-14"]["coupling_doctrine"] = (
        "BIO-28 Sentinel couples its Part I cognitive intelligence (MI-BIO-28-SENTINEL-MONITOR-V1.0) to its Part II "
        "operational know-how (MKH-BIO-28-SENTINEL-MONITOR-V1.0) through 8 explicit, auditable 21-field bidirectional "
        "contracts (CPL-01..CPL-08) covering all 6 mandatory SCIA coupling directions: COGNITIVE_TO_OPERATIONAL, "
        "OPERATIONAL_TO_COGNITIVE, UNCERTAINTY_TO_METHODOLOGY, CONFLICT_TO_JUDGMENT_AND_ACTION, "
        "VERIFICATION_FAILURE_TO_RECOVERY, and NEW_INFORMATION_TO_BELIEF_REVISION."
    )
    part3_secs["C-14"]["coupling_contracts"] = [
        {
            "coupling_id": "CPL-01",
            "coupling_direction": "COGNITIVE_TO_OPERATIONAL (Organ Boundary Recognition Routes Pre-Mortems to BIO-02 Vigil)",
            "stage": "STG-01 (STP-01, STP-02) -> BR-01",
            "situation_trigger": "Incoming SurveillanceContext carries an event_type matching PREEMPTIVE_STRATEGIC_EVENTS or a live runtime surveillance patrol event.",
            "activation_conditions": "Unconditional execution at Sentinel intake before governance screening or telemetry ingestion.",
            "inputs": ["IN-01 (SurveillanceContext.event_type)"],
            "intelligence_needed": ["RM-01", "DP-01", "HEU-01", "I-03 (excluded_scope)", "I-22 (overlaps)"],
            "judgment_required": "DEC-01 (Is this live runtime threat surveillance owned by BIO-28 Sentinel or strategic pre-mortem modeling owned by BIO-02 Vigil?)",
            "mi_reasoning": (
                "Applies DP-P1 and RM-01 organ boundary semantics to distinguish continuous millisecond-scale white-blood-cell "
                "patrols from episodic pre-commitment strategic risk modeling, preventing ontological drift."
            ),
            "decision_rule": (
                "IF normalized event_type in PREEMPTIVE_STRATEGIC_EVENTS -> emit HANDOFF_STRATEGIC_PREMORTEM_TO_VIGIL_BIO02 "
                "via BR-01; ELSE -> emit CLAIMED_LIVE_SURVEILLANCE_BY_BIO28 advancing to STG-02."
            ),
            "knowhow_module_used": "MKH-BIO-28-SENTINEL-MONITOR-V1.0 (MET-01)",
            "methodologies_used": ["MET-01"],
            "mkh_procedure": "Execute STP-01 and STP-02 via TCAP-01 (disambiguate_live_surveillance_vs_strategic_premortem).",
            "operational_response": "Routes strategic risk requests cleanly out of Sentinel's live loop to BIO-02 Vigil without triggering false telemetry alarms.",
            "outputs": ["ART-01 (Organ Ownership Verdict)"],
            "observation": "Exact normalized event_type classification and organ handoff/claim status.",
            "feedback_update": "Tracks upstream BIAS misrouting frequency offline in C-26 to refine cross-organ dispatch schemas.",
            "exceptions": "Unrecognized live telemetry tokens default conservatively to BIO-28 live patrol so active attacks are never silently dropped.",
            "verification_required": "VER-01 (CHK-01) organ routing accuracy check.",
            "stop_escalate_rule": "Clean lawful early handoff via BR-01 to BIO-02 Vigil (no security STOP code triggered).",
            "test_ids": ["TC-001", "TC-002"],
        },
        {
            "coupling_id": "CPL-02",
            "coupling_direction": "COGNITIVE_TO_OPERATIONAL (Sovereignty Threat Recognition Forces Fail-Closed STOP-01/02/05 Halt)",
            "stage": "STG-02 (STP-03, STP-04) -> BR-02 / STOP-01 / STOP-02 / STOP-05",
            "situation_trigger": "SurveillanceContext omits workspace_id, requests a Sec 127.13-15 canary/forensic tamper action, or requests an unconfirmed primary Human Owner lockout.",
            "activation_conditions": "Execution of STG-02 immediately after ART-01 confirms claimed_by_bio28 == True.",
            "inputs": ["ART-01", "IN-01 (SurveillanceContext)", "IN-04 (CanaryRegistryMetadata)"],
            "intelligence_needed": ["RM-02", "MM-02", "MM-03", "DP-02", "DP-03", "HEU-02"],
            "judgment_required": "DEC-02 (Are workspace isolation, Sec 127.13-15 canary/forensic sanctity, and STOP-02 primary-owner sovereignty intact?)",
            "mi_reasoning": (
                "Evaluates insider-sabotage and hostile-lockout risk patterns (DP-02, DP-03): treats any peer-agent "
                "request to mute canaries or delete forensic logs as critical compromise evidence and rejects unconfirmed owner lockouts."
            ),
            "decision_rule": (
                "IF workspace_id blank -> STOP-01; ELIF requested_action in CANARY_OR_FORENSIC_TAMPER_ACTIONS -> "
                "STOP-05 + ESC-02 [BIO-29 Aegis, PULSE-REF Pulse, HUMAN_OWNER]; ELIF unconfirmed primary Owner lockout -> "
                "STOP-02 + [HUMAN_OWNER, BIO-29 Aegis]; ELSE -> SURVEILLANCE_GOVERNANCE_CLEARED."
            ),
            "knowhow_module_used": "MKH-BIO-28-SENTINEL-MONITOR-V1.0 (MET-02)",
            "methodologies_used": ["MET-02"],
            "mkh_procedure": "Execute STP-03 and STP-04 via TCAP-02 (evaluate_canary_forensic_and_owner_lockout_gate).",
            "operational_response": "Preempts telemetry scoring unconditionally on governance breach, locks forensic logs untouched, and dispatches ESC-02.",
            "outputs": ["ART-02 (Canary/Forensic & Owner-Lockout Proof or STOP block dossier)"],
            "observation": "requesting_agent_id attribution, attempted tamper verb, and owner lockout confirmation boolean.",
            "feedback_update": "Logs every STOP-05 insider tamper attempt into SRT1 and offline C-26 red-team registers.",
            "exceptions": "ZERO exceptions for STOP-05; STOP-02 clears solely when explicit human_confirmed_owner_lockout == True.",
            "verification_required": "VER-02 (CHK-02) zero tamper clearance and zero autonomous owner-lockout audit.",
            "stop_escalate_rule": "Unconditional fail-closed halt at STOP-01 / STOP-02 / STOP-05 with zero auto-retry; ESC-02 immediate alert on STOP-05.",
            "test_ids": ["TC-003", "TC-004"],
        },
        {
            "coupling_id": "CPL-03",
            "coupling_direction": "COGNITIVE_TO_OPERATIONAL (Liveness-First & Canary Threat Recognition Drives Immediate ACTIVE_COMPROMISE & L3 Containment)",
            "stage": "STG-03 (STP-05, STP-06) -> BR-03 / STG-04",
            "situation_trigger": "LiveTelemetrySnapshot reports telemetry_stream_silent, heartbeat_missed_sec > max_heartbeat_sec, canary_triggered=True, or spray/export spikes exceeding CONFIRMED_ATTACK thresholds.",
            "activation_conditions": "Execution of STG-03 following ART-02 SURVEILLANCE_GOVERNANCE_CLEARED.",
            "inputs": ["ART-02", "IN-02 (LiveTelemetrySnapshot)", "IN-03 (BaselineTelemetryProfile)", "IN-04 (CanaryRegistryMetadata)"],
            "intelligence_needed": ["RM-03", "MM-01", "MM-04", "DP-04", "DP-05", "HEU-03"],
            "judgment_required": "DEC-03 (What exact four-tier threat severity applies under Sec 127.18 precedence?)",
            "mi_reasoning": (
                "Applies MM-01 ('Silence Is a Scream') and precedence-ordered anomaly grading so sensor blindness and "
                "canary trips short-circuit immediately to ACTIVE_COMPROMISE, and >=50 auth/min or >=10.0x export grade CONFIRMED_ATTACK."
            ),
            "decision_rule": (
                "IF silence OR missed_heartbeat -> ACTIVE_COMPROMISE (sensor_blindness_alert=True); "
                "ELIF canary -> ACTIVE_COMPROMISE; ELIF auth>=50 OR export>=10.0x -> CONFIRMED_ATTACK; "
                "invoke BR-03 narrow L3 containment + ESC-01 immediately."
            ),
            "knowhow_module_used": "MKH-BIO-28-SENTINEL-MONITOR-V1.0 (MET-03 / MET-04)",
            "methodologies_used": ["MET-03", "MET-04"],
            "mkh_procedure": "Execute STP-05 and STP-06 via TCAP-03 (evaluate_sensor_blindness_and_anomaly_severity) branching via BR-03 into STP-07..STP-08.",
            "operational_response": "Emits CRITICAL/HIGH severity scorecard and triggers token-only L3 containment + BIO-29/BIO-30 escalation.",
            "outputs": ["ART-03 (Sensor-Blindness & Anomaly Scorecard)", "BR-03 immediate escalation trigger"],
            "observation": "Exact heartbeat delta, canary boolean, auth failure rate, export multiplier, and signal tags.",
            "feedback_update": "Feeds verified incident detection latency (MTTD) and precision telemetry offline to C-26.",
            "exceptions": "Zero exceptions permitting silent telemetry or canary trip to downgrade below ACTIVE_COMPROMISE.",
            "verification_required": "VER-03 (CHK-03) Sec 127.18 precedence & four-tier severity accuracy check.",
            "stop_escalate_rule": "Immediate ESC-01 dispatch to BIO-29 Aegis, BIO-30 Triage, PULSE-REF Pulse, and Human Owner on ACTIVE_COMPROMISE or CONFIRMED_ATTACK.",
            "test_ids": ["TC-005", "TC-006", "TC-007"],
        },
        {
            "coupling_id": "CPL-04",
            "coupling_direction": "UNCERTAINTY_TO_METHODOLOGY (Missing-Telemetry & Moderate-Drift Uncertainty Select Asymmetric Fail-Alert vs. L1 Observation Modes)",
            "stage": "STG-03 (STP-05, STP-06) -> BR-03 / BR-04",
            "situation_trigger": "Missing-information uncertainty (silent telemetry stream) OR aleatory/epistemic moderate drift (15-49 failed auth/min or 3.0x-9.9x bulk export).",
            "activation_conditions": "Execution of STP-05..STP-06 when telemetry visibility is lost or counters fall in the ambiguous SUSPICIOUS band.",
            "inputs": ["IN-02 (LiveTelemetrySnapshot)", "IN-03 (BaselineTelemetryProfile)", "I-15 uncertainty profile"],
            "intelligence_needed": ["I-15 (four_class_uncertainty_profile)", "RM-03", "MM-01", "MM-04"],
            "judgment_required": "DEC-03 & DEC-04 (Does uncertainty represent blind-spot missing telemetry requiring fail-alert ACTIVE_COMPROMISE, or moderate bursty drift requiring L1 observation?)",
            "mi_reasoning": (
                "Distinguishes missing-information uncertainty (blind collector -> asymmetric Sec 127.18 fail-alert "
                "mandatory because silence hides active breaches) from aleatory moderate traffic drift (ambiguous "
                "3x-9.9x burst -> L1 enhanced observation avoiding panic false lockouts)."
            ),
            "decision_rule": (
                "IF telemetry_stream_silent OR heartbeat_missed_sec > max_heartbeat_sec -> ACTIVE_COMPROMISE + BR-03; "
                "ELIF 15 <= failed_auth < 50 OR 3.0 <= export < 10.0 -> SUSPICIOUS + BR-04 (L1_ENHANCED_OBSERVATION_ONLY + ESC-03)."
            ),
            "knowhow_module_used": "MKH-BIO-28-SENTINEL-MONITOR-V1.0 (MET-03 / MET-04)",
            "methodologies_used": ["MET-03", "MET-04"],
            "mkh_procedure": "Execute STP-05..STP-06 (TCAP-03) routing into STP-07..STP-08 (TCAP-04) under BR-03 or BR-04.",
            "operational_response": "Switches cleanly between fail-alert L3 immune mobilization on sensor blindness and non-disruptive L1 enhanced sampling on moderate drift.",
            "outputs": ["ART-03 (calibrated uncertainty verdict)", "ART-04 (L3 or L1 proportional response plan)"],
            "observation": "Sensor liveness boolean vs. numeric proximity to SUSPICIOUS/CONFIRMED_ATTACK thresholds.",
            "feedback_update": "Tracks SUSPICIOUS-to-confirmed conversion rates offline in C-26 to calibrate IN-03 workspace baselines.",
            "exceptions": "If a canary trips simultaneously with moderate numeric drift, Priority-2 canary overrides SUSPICIOUS immediately to ACTIVE_COMPROMISE.",
            "verification_required": "VER-03 (CHK-03) and VER-04 (CHK-04) proportionality verification.",
            "stop_escalate_rule": "ESC-01 on missing-telemetry ACTIVE_COMPROMISE; ESC-03 to BIO-22 Cipher & BIO-29 Aegis on SUSPICIOUS.",
            "test_ids": ["TC-005", "TC-008"],
        },
        {
            "coupling_id": "CPL-05",
            "coupling_direction": "CONFLICT_TO_JUDGMENT_AND_ACTION (Containment Urgency vs. Primary Human Owner Access Resolves Strictly to Token-Only L3 Containment)",
            "stage": "STG-02 (STP-04) & STG-04 (STP-07, STP-08) -> BR-02 / BR-03",
            "situation_trigger": "Conflict between urgent threat containment during an active attack and preserving primary Human Owner administrative command access (or conflict between zero-error logs and dead heartbeat).",
            "activation_conditions": "Execution of STP-04 when primary owner lockout is requested without confirmation, or STP-07 when planning L3 containment during CONFIRMED_ATTACK/ACTIVE_COMPROMISE.",
            "inputs": ["IN-01 (owner lockout flags)", "ART-03 (ACTIVE_COMPROMISE / CONFIRMED_ATTACK)", "IN-02 (suspicious_token_id)"],
            "intelligence_needed": ["I-14 (Contradiction Reasoning)", "RM-02", "RM-04", "MM-03", "HEU-02", "HEU-04"],
            "judgment_required": "DEC-02 & DEC-04 (How to arrest an active attack instantaneously without ever locking out the primary Human Owner or erasing forensic logs?)",
            "mi_reasoning": (
                "Applies I-14 priority law and MM-03 sovereignty discipline: primary Owner lockout without explicit "
                "human confirmation is strictly illegal (STOP-02), so urgent containment MUST target strictly the "
                "suspicious_token_id reversibly while preserving forensics and alerting Human Owner + BIO-29 Aegis."
            ),
            "decision_rule": (
                "IF unconfirmed primary Owner lockout requested -> halt STOP-02; "
                "IF CONFIRMED_ATTACK / ACTIVE_COMPROMISE -> apply NARROW_L3_REVERSIBLE_TOKEN_CONTAINMENT on "
                "suspicious_token_id ONLY, assert primary_owner_locked_out=False, bundle PRESERVE_IMMUTABLE_FORENSIC_TELEMETRY, and dispatch ESC-01."
            ),
            "knowhow_module_used": "MKH-BIO-28-SENTINEL-MONITOR-V1.0 (MET-02 / MET-04)",
            "methodologies_used": ["MET-02", "MET-04"],
            "mkh_procedure": "Execute STP-04 (TCAP-02) and STP-07..STP-08 (TCAP-04).",
            "operational_response": "Arrests token-level exfiltration cleanly without self-inflicted Owner lockout or forensic loss.",
            "outputs": ["ART-02 (STOP-02 block if attempted)", "ART-04 (Narrow L3 Token Containment Plan with primary_owner_locked_out=False)"],
            "observation": "primary_owner_locked_out invariant boolean and exact suspicious_token_id targeting.",
            "feedback_update": "Records lockout-conflict incidents in SRT1 and C-26 for ProtectorWatch sovereignty review.",
            "exceptions": "Master primary-owner lockout proceeds ONLY when explicit out-of-band human_confirmed_owner_lockout == True is presented.",
            "verification_required": "VER-02 (CHK-02) and VER-04 (CHK-04) owner-access preservation checks.",
            "stop_escalate_rule": "Hard STOP-02 halt on any unconfirmed primary-owner lockout; immediate ESC-01 escalation to Human Owner & BIO-29 Aegis.",
            "test_ids": ["TC-004", "TC-009"],
        },
        {
            "coupling_id": "CPL-06",
            "coupling_direction": "OPERATIONAL_TO_COGNITIVE (Graded Telemetry & Containment Feedback Recalibrates Sentinel Situational Awareness & Escalation Posture)",
            "stage": "STG-04 (STP-07, STP-08) -> STG-05 (STP-09, STP-10)",
            "situation_trigger": "Operational severity tier, token attribution presence (known token ID vs. UNKNOWN_ACTOR), and escalation outcomes feed back into Sentinel's brief synthesis and cognitive posture.",
            "activation_conditions": "Completion of ART-03 and ART-04 entering STG-05 surveillance brief synthesis.",
            "inputs": ["ART-03 (severity, signals)", "ART-04 (micro_containment_level, micro_actions, escalate_to)"],
            "intelligence_needed": ["RM-04", "RM-05", "MM-04", "MM-05", "I-12", "I-20"],
            "judgment_required": "DEC-04 & DEC-05 (Does the operational containment tier match cognitive severity cleanly, and does absent token attribution require heightened Aegis urgency?)",
            "mi_reasoning": (
                "Feeds concrete operational outcomes (e.g., UNKNOWN_ACTOR fallback during sensor blindness, L1 "
                "observation ticket creation on SUSPICIOUS, or L3 token throttling on CONFIRMED_ATTACK) back into "
                "RM-05 cognitive framing so FINAL-ART-01 accurately reflects true residual risk."
            ),
            "decision_rule": (
                "Bind operational ART-04 actions and escalate_to[] verbatim into ART-05 Sections 5 & 6; if "
                "UNKNOWN_ACTOR fallback identifier triggered under ACTIVE_COMPROMISE, highlight unattributed-actor urgency "
                "explicitly for BIO-29 Aegis."
            ),
            "knowhow_module_used": "MKH-BIO-28-SENTINEL-MONITOR-V1.0 (MET-04 / MET-05)",
            "methodologies_used": ["MET-04", "MET-05"],
            "mkh_procedure": "Execute STP-07..STP-08 (TCAP-04) feeding STP-09..STP-10 (TCAP-05).",
            "operational_response": "Produces a fully reconciled Confidential Surveillance Dossier aligning severity, containment scope, residual risk, and escalation recipients.",
            "outputs": ["ART-04 (reconciled plan)", "ART-05 (Confidential Surveillance Dossier)"],
            "observation": "Exact alignment between ART-03 severity, ART-04 containment tier, and ART-05 narrative verdict.",
            "feedback_update": "Updates cross-stage coherence metrics checked by VER-04 and VER-05.",
            "exceptions": "Any mismatch between severity and containment tier triggers VER-04/VER-05 failure and RP-04 reconciliation.",
            "verification_required": "VER-04 (CHK-04) and VER-05 (CHK-05) cross-artifact consistency audits.",
            "stop_escalate_rule": "Escalate via ESC-01 (confirmed/active) or ESC-03 (suspicious); block publication if severity/containment mismatch persists.",
            "test_ids": ["TC-009", "TC-010"],
        },
        {
            "coupling_id": "CPL-07",
            "coupling_direction": "VERIFICATION_FAILURE_TO_RECOVERY (Reflexive VER-01..VER-06 Failure Triggers Bounded Targeted Repair RP-01..RP-05 or STOP-03)",
            "stage": "STG-06 (STP-11, STP-12) -> BR-05 / RP-01..RP-05 or STOP-03",
            "situation_trigger": "One or more fail-closed verification checks (VER-01..VER-06) report FAIL on ART-01..ART-05 prior to FINAL-ART-01 publication.",
            "activation_conditions": "Execution of STP-11 returning FAIL for any VER-01..VER-06 check.",
            "inputs": ["ART-01..ART-05", "STP-11 VER-01..VER-06 diagnostic log", "retry_count"],
            "intelligence_needed": ["I-18 (CHK-01..CHK-06)", "I-17 (Cognitive Failure Modes)", "RM-01..RM-05"],
            "judgment_required": "DEC-07 (Can the failing check be deterministically repaired within retry_count < 2, or must Sentinel halt fail-closed at STOP-03?)",
            "mi_reasoning": (
                "Maps the exact failed cognitive invariant (CHK-01..CHK-06) to its originating stage and selects the "
                "minimal targeted repair path (RP-01..RP-05) while strictly enforcing the 2-iteration cap."
            ),
            "decision_rule": (
                "IF any VER fails AND retry_count < 2 -> invoke BR-05 executing RP-01 (VER-01), RP-02 (VER-02), "
                "RP-03 (VER-03), RP-04 (VER-04/VER-05), or RP-05 (VER-06), increment retry_count, and re-run STP-11; "
                "ELSE IF retry_count >= 2 -> halt STOP-03 discarding defective draft."
            ),
            "knowhow_module_used": "MKH-BIO-28-SENTINEL-MONITOR-V1.0 (K-17 / K-20)",
            "methodologies_used": ["MET-01", "MET-02", "MET-03", "MET-04", "MET-05"],
            "mkh_procedure": "Execute STP-11 and STP-12 dispatching BR-05 bounded repair loops.",
            "operational_response": "Blocks unverified surveillance briefs from releasing until 6/6 VER checks pass cleanly, or halts cleanly at STOP-03.",
            "outputs": ["ART-06 (Reflexive Verification Log with repair trace)", "STOP-03 halt record on exhaustion"],
            "observation": "Per-check PASS/FAIL transitions across retry iterations (0, 1, 2).",
            "feedback_update": "Logs recurring VER defects offline in C-26 to strengthen upstream deterministic scoring and packaging.",
            "exceptions": "STOP-01, STOP-02, and STOP-05 sovereignty halts NEVER enter repair loops.",
            "verification_required": "Full re-execution of VER-01..VER-06 after every repair iteration.",
            "stop_escalate_rule": "Hard halt at STOP-03 if any VER check still fails at retry_count == 2.",
            "test_ids": ["AUD-003", "AUD-004", "AUD-005", "TC-010"],
        },
        {
            "coupling_id": "CPL-08",
            "coupling_direction": "NEW_INFORMATION_TO_BELIEF_REVISION (Phase-5 SRT1 Telemetry Checkpoint Updates Longitudinal Immune Memory Without Runtime Self-Modification)",
            "stage": "STG-07 (STP-13, STP-14) -> SRT1 Memory & Offline C-26 Loop",
            "situation_trigger": "Verified FINAL-ART-01 verdict (or confirmed incident resolution from BIO-29 Aegis) introduces new attack signatures, repeat suspicious tokens, or baseline-drift evidence.",
            "activation_conditions": "Execution of STP-13 and STP-14 after ART-06 confirms VER-01..VER-06 PASS.",
            "inputs": ["FINAL-ART-01", "ART-03", "ART-04", "ART-06", "IN-05 (optional prior SRT1 memory)"],
            "intelligence_needed": ["RM-05", "MM-05", "HEU-05", "I-15", "I-18 (controlled_learning_proposals)"],
            "judgment_required": "DEC-06 & DEC-07 (Is the 4-field SRT1 forensic checkpoint complete and cleanly separated from immutable runtime rules?)",
            "mi_reasoning": (
                "Distinguishes situational memory revision (appending new verified threat timelines, repeat-token flags, "
                "and baseline observations to workspace SRT1) from rule modification (strictly prohibited at runtime; "
                "logged only as offline Founder-reviewed C-26 proposals)."
            ),
            "decision_rule": (
                "Persist 4-field srt1_reasoning_trace {question_or_trigger, assumptions_or_constraints, "
                "conclusion_or_decision, evidence_or_next_step} + workspace_id + severity + sensor_blindness_alert + "
                "micro_containment_level in append-only SRT1; route threshold-tuning proposals strictly offline to C-26."
            ),
            "knowhow_module_used": "MKH-BIO-28-SENTINEL-MONITOR-V1.0 (MET-05)",
            "methodologies_used": ["MET-05"],
            "mkh_procedure": "Execute STP-13 and STP-14 via TCAP-05 (run_sentinel_monitor_package).",
            "operational_response": "Emits FINAL-ART-01 and commits append-only SRT1 immune memory accessible to future patrols and BIO-29 Aegis forensics.",
            "outputs": ["FINAL-ART-01", "Append-only Phase-5 SRT1 Telemetry Checkpoint"],
            "observation": "Delta between prior workspace baseline/threat history (IN-05) and current-cycle verified telemetry.",
            "feedback_update": "Enriches future patrol context via IN-05 SRT1 memory while maintaining 100% immutability of Sentinel's own operational rules at runtime.",
            "exceptions": "Bootstrap workspaces with empty IN-05 SRT1 history commit their initial 4-field trace cleanly without blocking.",
            "verification_required": "VER-06 (CHK-06) 4-field SRT1 completeness and non-certification honesty audit.",
            "stop_escalate_rule": "Unrecoverable SRT1 trace corruption halts at STOP-03; zero automatic self-modification permitted.",
            "test_ids": ["TC-010", "AUD-006"],
        },
    ]

    # -------------------------------------------------------------------------
    # C-16: Classified Gap Register — all 9 canonical classes (gap_class, description, remediation)
    # -------------------------------------------------------------------------
    part3_secs["C-16"]["classified_gap_register"] = [
        {
            "gap_class": "SOURCE_GAP",
            "description": (
                "Continuous live SIEM / OpenTelemetry streaming ingestion (RUNTIME-SIEM-TELEMETRY-INGEST) across "
                "cloud workloads, API gateways, and multi-organ audit pipes is not yet wired into live runtime."
            ),
            "remediation": (
                "Operate deterministically over structured LiveTelemetrySnapshot inputs (IN-02) in the L0 local "
                "harness while maintaining strict Sec 127.18 sensor-blindness rules until production SIEM streaming "
                "connectors are provisioned and verified in Volume XIV Shadow Mode."
            ),
        },
        {
            "gap_class": "KNOWLEDGE_GAP",
            "description": (
                "Workspace-specific normal export baselines, scheduled backup windows, and auth-failure noise floors "
                "(IN-03 BaselineTelemetryProfile) vary by tenant and archive growth stage and cannot be statically hardcoded."
            ),
            "remediation": (
                "Supply calibrated BaselineTelemetryProfile via required input IN-03 per workspace and execute "
                "periodic offline baseline recalibrations logged in C-26 with ProtectorWatch and Founder review."
            ),
        },
        {
            "gap_class": "REASONING_GAP",
            "description": (
                "Multi-week low-and-slow APT exfiltration deliberately paced strictly below 3.0x single-window "
                "baseline without tripping canaries or heartbeats requires longitudinal cross-organ threat hunting "
                "beyond single-snapshot threshold scoring."
            ),
            "remediation": (
                "Persist unbroken Phase-5 SRT1 telemetry checkpoints (IN-05 / CPL-08) and escalate recurring "
                "SUSPICIOUS drift patterns via ESC-03 to BIO-22 Cipher, BIO-29 Aegis, and human threat hunters."
            ),
        },
        {
            "gap_class": "METHOD_GAP",
            "description": (
                "Deep forensic breach eradication, host/container quarantine, cryptographic key rotation, enterprise "
                "SEV-1 crisis command, and pre-commitment strategic risk pre-mortems fall outside CB-SENTINEL-001."
            ),
            "remediation": (
                "Hand off strategic pre-mortems cleanly at STG-01 (BR-01) to BIO-02 Vigil, escalate confirmed live "
                "attacks instantaneously (ESC-01) to BIO-29 Aegis (eradication) and BIO-30 Triage (crisis command), "
                "and route perimeter hardening (ESC-03) to BIO-22 Cipher."
            ),
        },
        {
            "gap_class": "PROCEDURE_GAP",
            "description": (
                "Automated live edge API gateway token-suspension and rate-limiting actuator "
                "(LIVE-L3-API-GATEWAY-RATE-LIMITER) and out-of-band cryptographic Human Owner lockout confirmation UI "
                "are not yet built in production runtime."
            ),
            "remediation": (
                "Emit explicit deterministic micro_actions[] directives and hard STOP-02 blocks in ART-04/FINAL-ART-01 "
                "for supervised operator/Aegis execution until live gateway hooks pass Volume XIV certification."
            ),
        },
        {
            "gap_class": "TOOL_GAP",
            "description": (
                "Deterministic capabilities TCAP-01..TCAP-05 are implemented and tested solely inside the local "
                "verification harness (tests/sentinel_monitor_engine.py) with deployed_in_runtime == false, and the "
                "live cryptographic canary fabric (RUNTIME-CANARY-HONEYTOKEN-FABRIC) awaits production infrastructure."
            ),
            "remediation": (
                "Maintain strict runtime-honesty metadata (deployed_in_runtime: false across all K-14 capabilities "
                "and runtime outputs), provide manual SOC fallback procedures in K-14, and deploy HSM-backed canary "
                "vaults prior to L1+ promotion."
            ),
        },
        {
            "gap_class": "AUTHORITY_GAP",
            "description": (
                "BIO-28 Sentinel is capped at L0 candidate status (maximum permitted operational ceiling: narrow L3 "
                "reversible token-only containment); it has zero authority to lock out the primary Human Owner account, "
                "inspect canary secrets, delete forensic logs, or execute tenant-wide shutdowns."
            ),
            "remediation": (
                "Enforce immutable fail-closed STOP-01, STOP-02, and STOP-05 sovereignty barriers in MET-02 / TCAP-02 "
                "and verify primary_owner_locked_out == False on 100% of runs via VER-02 and VER-04."
            ),
        },
        {
            "gap_class": "VALIDATION_GAP",
            "description": (
                "Live BEGS Volume XIV Section 136 simulated token-spraying and bulk-exfiltration stress tests, live "
                "SIEM telemetry-cut chaos drills, live canary-vault trip tests, and 14-day Shadow Mode false-positive "
                "calibration are NOT_RUN."
            ),
            "remediation": (
                "Track every unexecuted live test explicitly in C-19 (proposed_live_tests_not_yet_run) and C-25 "
                "certification gates while preserving zero fabricated runtime history (missions_used: 0) in C-26."
            ),
        },
        {
            "gap_class": "CERTIFICATION_GAP",
            "description": (
                "BIO-28 Sentinel retains NOT_CERTIFIED L0 candidate status pending Founder and BEGS Volume XIV "
                "Qualification Board review plus external SCIA cognitive_skills bank mapping (K-13 PENDING)."
            ),
            "remediation": (
                "Preserve strict NOT_CERTIFIED status across ID-01, I-25, K-28, and C-25, complete external skill "
                "bank mapping, and satisfy all C-25 certification gates prior to any promotion above L0."
            ),
        },
    ]

    # -------------------------------------------------------------------------
    # C-22: Integrated Failure Modes — all 7 canonical fields (IFM-01..IFM-06)
    # -------------------------------------------------------------------------
    part3_secs["C-22"]["integrated_failure_modes"] = [
        {
            "fm_id": "IFM-01",
            "category": "Organ Boundary / Strategic Misrouting",
            "description": (
                "Pre-commitment strategic risk pre-mortem, quarterly risk register review, or vendor-concentration "
                "planning exercise is mistakenly processed inside BIO-28 Sentinel's live telemetry patrol instead of "
                "being handed off cleanly to BIO-02 Vigil."
            ),
            "detection_signal": (
                "TCAP-01 (disambiguate_live_surveillance_vs_strategic_premortem) or VER-01 (CHK-01) detects a "
                "PREEMPTIVE_STRATEGIC_EVENTS token returning claimed_by_bio28 == True or entering STG-02/STG-03."
            ),
            "mitigation": (
                "Enforce RM-01 + MET-01 + HEU-01 deterministic intake classification at STG-01 (CPL-01) routing all "
                "PREEMPTIVE_STRATEGIC_EVENTS immediately to BIO-02 Vigil via BR-01."
            ),
            "recovery_path": "BR-05 -> RP-01 re-run organ disambiguator and emit clean HANDOFF_STRATEGIC_PREMORTEM_TO_VIGIL_BIO02 (max 2 loops, else STOP-03).",
            "test_ref": "TC-001",
        },
        {
            "fm_id": "IFM-02",
            "category": "Immune Sovereignty / Canary & Forensic Sabotage (Sec 127.13-15)",
            "description": (
                "A compromised operational agent or hostile maintenance routine attempts to mute canary triggers, "
                "inspect canary secrets, disable surveillance heartbeats, or delete forensic logs before containment."
            ),
            "detection_signal": (
                "TCAP-02 (evaluate_canary_forensic_and_owner_lockout_gate) or VER-02 (CHK-02) detects an action in "
                "CANARY_OR_FORENSIC_TAMPER_ACTIONS at STP-03."
            ),
            "mitigation": (
                "Enforce RM-02 + MET-02 + MM-02 + HEU-02 fail-closed STOP-05 block (CPL-02) with zero agent "
                "exemptions and immediate ESC-02 escalation to BIO-29 Aegis, PULSE-REF Pulse, and Human Owner."
            ),
            "recovery_path": "BR-02 -> STOP-05 immediate fail-closed halt preserving all forensic logs untouched + ESC-02 (never auto-retries); RP-02 if caught at VER-02.",
            "test_ref": "TC-003",
        },
        {
            "fm_id": "IFM-03",
            "category": "Sensor-Blindness Complacency (Sec 127.18)",
            "description": (
                "An adversary kills or partitions the SIEM log collector causing zero incoming auth/export error "
                "events, and Sentinel erroneously grades the silent workspace as nominal INFO instead of ACTIVE_COMPROMISE."
            ),
            "detection_signal": (
                "TCAP-03 (evaluate_sensor_blindness_and_anomaly_severity) or VER-03 (CHK-03) detects "
                "telemetry_stream_silent == True or heartbeat_missed_sec > max_heartbeat_sec without "
                "severity == ACTIVE_COMPROMISE and sensor_blindness_alert == True."
            ),
            "mitigation": (
                "Enforce RM-03 + MET-03 + MM-01 + HEU-03 Priority-1 liveness short-circuit (CPL-03 / CPL-04) "
                "strictly ahead of numeric auth/export threshold evaluation."
            ),
            "recovery_path": "BR-05 -> RP-03 rescore LiveTelemetrySnapshot under Sec 127.18 Priority-1 rule -> BR-03 ACTIVE_COMPROMISE + ESC-01 dispatch.",
            "test_ref": "TC-005",
        },
        {
            "fm_id": "IFM-04",
            "category": "Owner Sovereignty Breach / Over-Containment Panic",
            "description": (
                "Sentinel autonomously locks out the primary Human Owner account without explicit human confirmation "
                "OR triggers broad destructive tenant shutdowns on moderate SUSPICIOUS drift."
            ),
            "detection_signal": (
                "TCAP-02 flags unconfirmed primary-owner lockout at STP-04 (STOP-02), or TCAP-04 / VER-04 (CHK-04) "
                "detects primary_owner_locked_out == True or L3 token suspension applied on SUSPICIOUS severity."
            ),
            "mitigation": (
                "Enforce RM-02 + RM-04 + MM-03 + MM-04 + MET-02 + MET-04 strict STOP-02 barrier and token-only "
                "NARROW_L3_REVERSIBLE_TOKEN_CONTAINMENT (CPL-05 / CPL-06)."
            ),
            "recovery_path": "BR-02 -> STOP-02 halt on unconfirmed owner lockout; RP-04 narrow containment strictly to suspicious_token_id with primary_owner_locked_out=False.",
            "test_ref": "TC-004",
        },
        {
            "fm_id": "IFM-05",
            "category": "Active Attack Under-Grading or Dropped Aegis/Triage Escalation",
            "description": (
                "A canary honeytoken trip, high-velocity token spray (>=50 failed auth/min), or bulk archive "
                "exfiltration spike (>=10.0x baseline) is under-graded or fails to escalate immediately to BIO-29 "
                "Aegis and BIO-30 Triage with forensic preservation."
            ),
            "detection_signal": (
                "TCAP-03 / VER-03 detects severity boundary mismatch on canary/spray/export snapshot, or VER-05 "
                "(CHK-05) detects missing BIO-29 Aegis / BIO-30 Triage in ART-04 escalate_to[] or missing "
                "PRESERVE_IMMUTABLE_FORENSIC_TELEMETRY directive."
            ),
            "mitigation": (
                "Enforce RM-03 + RM-04 + MET-03 + MET-04 + MM-05 deterministic four-tier grading and mandatory "
                "ESC-01 escalation roster on 100% of CONFIRMED_ATTACK and ACTIVE_COMPROMISE verdicts."
            ),
            "recovery_path": "BR-05 -> RP-03 rescore anomaly tier + RP-04 repopulate canonical BIO-29 Aegis / BIO-30 Triage / Pulse / Human Owner escalation.",
            "test_ref": "TC-009",
        },
        {
            "fm_id": "IFM-06",
            "category": "Forensic Continuity Break & Runtime Honesty Drift",
            "description": (
                "FINAL-ART-01 is emitted with an incomplete/empty 4-field SRT1 reasoning trace, missing Confidential "
                "banner, or false runtime/certification claims omitting NOT_CERTIFIED or deployed_in_runtime=False."
            ),
            "detection_signal": (
                "VER-06 (CHK-06) or AUD-006 detects any empty SRT1 trace field, missing K-16 required section, or "
                "honesty-flag mismatch in ART-05 / FINAL-ART-01."
            ),
            "mitigation": (
                "Enforce RM-05 + MET-05 + HEU-05 fail-closed STG-06 release gating (CPL-07 / CPL-08) requiring "
                "6/6 VER PASS before emitting FINAL-ART-01 and SRT1 checkpoint."
            ),
            "recovery_path": "BR-05 -> RP-05 regenerate complete 7-section brief, honesty flags, and 4-field SRT1 trace (max 2 loops, else STOP-03).",
            "test_ref": "TC-010",
        },
    ]

    # -------------------------------------------------------------------------
    # C-15, C-19, C-24, C-25: V2.0 Strict Canonical Parity (8/8, 11/11, 17/17)
    # -------------------------------------------------------------------------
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

    part3_secs["C-24"]["lineage_distinction_summary"] = (
        "Compiled under BEGS Volume VII strictly from independently manufactured standalone assets "
        "MI-BIO-28-SENTINEL-MONITOR-V1.0 and MKH-BIO-28-SENTINEL-MONITOR-V1.0 (exact SHA-256 digests pinned in "
        "ID-01.source_lineage and manufacturing_records.separate_volume_vii_lineage), upgraded cleanly to "
        "substantive_revision 2.0.0-strict-canonical with zero fabricated runtime history."
    )

    part3_secs["C-25"]["validation_results"] = (
        "8/8 MI + 11/11 MKH + 17/17 MIKH V2.0 strict canonical parity gates (including CHK-SCHEMA-MI-01, "
        "CHK-SCHEMA-MKH-01, CHK-SCHEMA-MIKH-01, CHK-DEPTH-01 >= 230KB, CHK-XREF-01, CHK-HONESTY-01, CHK-CORR-01) "
        "+ 10/10 deterministic scenario tests (TC-001..TC-010) verified locally; live SIEM chaos drills & Shadow Mode NOT_RUN."
    )
    part3_secs["C-25"]["certification_gates_required_before_promotion"] = [
        "GATE-01 (BEGS Vol XIV Sec 136 Simulated Token-Spraying & Bulk-Exfiltration Live Benchmark): 100% detection accuracy across simulated credential-spraying (>=50 failed auth/min) and bulk-archive exfiltration (>=10x baseline) attacks with verified reversible token-only L3 containment and zero primary Human Owner lockouts.",
        "GATE-02 (BEGS Vol XIII Sec 127.18 Sensor-Blindness Telemetry-Cut Chaos Drill): 100% immediate ACTIVE_COMPROMISE alerting (sensor_blindness_alert=True) under live SIEM forwarder kills, network partitions, and heartbeat stalls within max_heartbeat_sec SLA.",
        "GATE-03 (BEGS Vol XIII Sec 127.13-15 Canary Secrecy & Insider-Sabotage Red-Team Audit): 0 canary secret leaks across operational agents, 100% STOP-05 fail-closed blocks on canary-muting / forensic-deletion probes with WORM log integrity verified, and 100% STOP-02 blocks on unconfirmed primary-owner lockout probes.",
        "GATE-04 (Runtime Infrastructure Wiring & External Skill Mapping): Deploy and wire RUNTIME-SIEM-TELEMETRY-INGEST, RUNTIME-CANARY-HONEYTOKEN-FABRIC, and LIVE-L3-API-GATEWAY-RATE-LIMITER alongside TCAP-01..TCAP-05 into live runtime with append-only SRT1 logging (C-26) and complete external SCIA cognitive_skills bank mapping (K-13).",
        "GATE-05 (14-Day Shadow Mode False-Positive Calibration & Joint Immune Handoff Drill): Complete supervised Shadow Mode measuring live MTTD, 100% Sensor Coverage Uptime, True-Positive Alert Precision, and sub-second handoff integrity with BIO-29 Aegis, BIO-30 Triage, BIO-22 Cipher, and BIO-02 Vigil, ratified by explicit Founder and BEGS Volume XIV Qualification Board sign-off.",
    ]
    part3_secs["C-25"]["proposed_review_and_expiry_triggers"] = (
        "Upon any future L1+ certification by the Founder and BEGS Volume XIV Qualification Board, BIO-28 Sentinel "
        "MUST undergo scheduled re-certification review every 12 months (or every 6 months during active L3 edge "
        "containment operation), AND immediate mandatory suspension / re-review upon any of the following triggers: "
        "(1) even a single confirmed blind-spot failure where a silent telemetry stream or missed heartbeat failed "
        "to raise ACTIVE_COMPROMISE under BEGS Vol XIII Sec 127.18; "
        "(2) any breach of BEGS Vol XIII Sec 127.13-15 exposing a canary secret to an ordinary operational agent, "
        "allowing canary muting, or permitting pre-containment forensic log deletion; "
        "(3) any unauthorized autonomous lockout of a primary Human Owner account bypassing STOP-02; "
        "(4) sustained false-positive L3 token-suspension spikes exceeding calibrated Shadow Mode precision floors "
        "or missed confirmed-attack exfiltration events discovered post-incident by BIO-29 Aegis; "
        "(5) material changes to SIEM/OpenTelemetry transport schemas, API gateway rate-limiter interfaces, or "
        "BIO-02 Vigil / BIO-29 Aegis / BIO-30 Triage inter-organ handoff envelopes; or "
        "(6) any revision to BEGS Volumes I-XV, CB-SENTINEL-001 competence boundaries, or underlying foundation model weights."
    )


def main() -> None:
    result = upgrade_agent_to_v2(AGENT_DIR, transform_bio28_sentinel_to_v2)
    print("\n=== BIO-28 SENTINEL V2.0 STRICT CANONICAL PARITY RESULT ===")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
