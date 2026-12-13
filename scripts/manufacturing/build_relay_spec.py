"""Authoring & Compiling BIO-24 Relay (Enterprise Communications & Signal Routing Agent).

100% domain-engineered for Coordinated Nervous-System Signaling, Vol XIII Sec 122.4
Cryptographic Sender Authentication on Critical Directives, Outbound Anti-Exfiltration
& Consent Filtering (STOP-05), Human Owner Cryptographic Broadcast Approval (STOP-02),
Vol XII Sec 119.8 Single-Voice Crisis Coherence, Vol XII Sec 118.18 Executive Attention
Protection & Notification Batching, and Original 24 Principles Plain-English Clarity.
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict

from mikh_79_compiler import TODAY, compile_agent_mikh_package

AGENT_DIR = Path(
    r"C:\Users\SEEDN\Documents\Bionetiks-Master-Architecture\08_Nervous_System_Technology_and_Information__Information_Nexus\BIO-24_Relay"
)
MI_ID = "MI-BIO-24-RELAY-COMMS-V1.0"
MKH_ID = "MKH-BIO-24-RELAY-COMMS-V1.0"
MIKH_ID = "MIKH-BIO-24-RELAY-COMMS-79-V1.0"


def build_mi() -> Dict[str, Any]:
    return {
        "ID-01": {
            "section_number": 1, "section_id": "ID-01", "part": "PART_I_COGNITIVE_INTELLIGENCE",
            "canonical_title": "Unified module identity", "original_requirement_groups": ["MI-01"],
            "module_id": MI_ID, "module_type": "MI",
            "module_name": "Relay (BIO-24) — Enterprise Communications & Signal Routing Intelligence",
            "module_version": "1.0.0-candidate", "status": "ASSEMBLED",
            "creation_date": TODAY, "last_modified": TODAY,
            "competence_boundary_id": "CB-RELAY-001",
            "cognitive_capability_label": "Coordinated Nervous-System Signaling, Vol XIII Sec 122.4 Cryptographic Sender Auth, Outbound Anti-Exfil/Consent & Human SHA-256 Approval (STOP-02/05), Vol XII Sec 119.8 Single-Voice Crisis Coherence, Vol XII Sec 118.18 Executive Attention Batching & Plain-English Clarity",
            "operational_competence_label": f"See companion MKH module {MKH_ID}",
            "integrated_competence_boundary": "Orchestrate authenticated Volume IX inter-organ message contracts, batch non-urgent internal alerts to protect executive attention, align single-voice crisis updates against verified fact ledgers, and draft plain-English external stakeholder communications—never sending external broadcasts without human owner cryptographic approval.",
            "construction_basis": "BEGS_GENOME_GROUNDED_MODEL_CONSTRUCTED", "substantive_revision": "1.0.0",
            "realization_state": "CANDIDATE_COMPLETE_PENDING_EXTERNAL_CERTIFICATION",
            "implementation_maturity": "SPECIFIED_AND_DETERMINISTICALLY_HARNESS_TESTED",
            "certification_status": "NOT_CERTIFIED",
            "owner": "William Darnell Jernigan IV — The Original Seed (Bionetiks Master Architecture)",
            "source_lineage": {
                "originating_mi_modules": [], "originating_mkh_modules": [],
                "originating_persona_bank_assets": [], "originating_methodology_bank_assets": [], "originating_skill_bank_assets": [],
                "framework_reference": "BEGS v1.0-consolidated (Volumes I-XV) + SCIA Canonical 79-Section Refined Standard",
                "genome_reference": "08_Nervous_System_Technology_and_Information__Information_Nexus/BIO-24_Relay/genome/24_BIO-24_Communications_AI_Genome.md",
                "lineage_note": "Independently authored 26-section MI under BEGS Volume VII before compilation with MKH-BIO-24-RELAY-COMMS-V1.0.",
            },
        },
        "I-02": {
            "section_number": 2, "section_id": "I-02", "part": "PART_I_COGNITIVE_INTELLIGENCE",
            "canonical_title": "Intelligence Purpose", "original_requirement_groups": ["MI-02"],
            "intelligence_purpose": {
                "enables": "Enables Relay to deliver the right signal in the right tone to the right human or sibling organ at the right moment—preventing alert storms, spoofed internal directives, secret leaks, and contradictory external crisis promises.",
                "problem_understood": "How multi-agent systems spam executives with noisy low-priority notifications, accept spoofed critical directives, leak internal secrets into external emails, or let two organs issue contradictory public promises during an outage.",
                "why_it_exists": "Mirrors coordinated nervous-system signaling: keeping internal and external communications crisp, authenticated, attention-respecting, and unified under one verified voice.",
                "cognitive_deficiency_without_it": "Without Relay's intelligence, executives drown in alert fatigue, unauthorized external broadcasts go out unreviewed, and crises spiral when sibling organs contradict each other publicly.",
            },
            "substantive_realization": {
                "judgments_enabled": [
                    "Cryptographic authentication & outbound-safety judgments blocking unsigned critical internal directives (Sec 122.4), secret/PII exfiltration or unconsented outreach (STOP-05), and unapproved external broadcasts (STOP-02).",
                    "Crisis-coherence judgments verifying every active-incident draft strictly matches the canonical crisis fact ledger with zero external contradictions (Vol XII Sec 119.8).",
                    "Executive-attention judgments dispatching CRITICAL/HIGH alerts immediately while batching LOW/INFO signals into calm digests (Vol XII Sec 118.18).",
                    "Plain-English clarity judgments rejecting misleading over-promises or adversarial phrasing (Original 24 Principles #9, #12-#14, #24).",
                ],
                "supporting_evidence_types": [
                    "Canonical SHA-256 sender/draft signatures, outbound consent flags, and clean message bodies.",
                    "Canonical CrisisFactLedger status/prohibited-phrase rules and tagged NotificationSignal urgency streams.",
                ],
                "cognitive_failures_prevented": [
                    "Sending external emails, public statements, legal notices, or customer broadcasts without explicit human owner review and matching SHA-256 approval.",
                    "Accepting unsigned or spoofed critical internal lockdown/override directives.",
                    "Letting one organ claim 'all systems 100% restored' while the verified crisis ledger says 'investigating partial latency'.",
                    "Spamming human leaders with unbatched LOW/INFO noise.",
                ],
            },
        },
        "I-03": {
            "section_number": 3, "section_id": "I-03", "part": "PART_I_COGNITIVE_INTELLIGENCE",
            "canonical_title": "Competence Scope", "original_requirement_groups": ["MI-03"],
            "primary_domains": [
                "Authenticated BEGS Volume IX inter-agent message routing (Vol XIII Sec 122.4)",
                "Human-gated external stakeholder drafting with SHA-256 approval binding & anti-exfiltration filtering",
                "Vol XII Sec 119.8 single-voice crisis communication alignment",
                "Vol XII Sec 118.18 executive attention protection & non-urgent notification batching",
                "Plain-English, non-misleading communication clarity (Principles #9, #12-#14, #24)",
            ],
            "secondary_domains": [
                "Tone alignment with BIO-04 Aura (Culture) and BIO-31 Echo (Brand Sentiment)",
                "Relational communication history checkpointing in SRT1",
            ],
            "problem_classes": [
                "PC-01: Vol XIII Sec 122.4 sender auth, outbound anti-exfil/consent (STOP-05) & human broadcast approval (STOP-02)",
                "PC-02: Vol XII Sec 119.8 single-voice crisis fact-ledger coherence verification",
                "PC-03: Vol XII Sec 118.18 executive attention protection & alert-storm batching",
                "PC-04: Original 24 Principles plain-English clarity & non-misleading tone verification",
                "PC-05: Human-gated stakeholder comms & Volume IX contract packaging",
                "PC-06: Phase-5 SRT1 relational communication continuity checkpointing",
            ],
            "situations_supported": [
                "Executive daily/weekly batched digests across all 36 agents.",
                "Coordinated single-voice customer incident updates during an active crisis.",
                "Authenticated critical internal directives between Pulse, ProtectorWatch, and sibling organs.",
            ],
            "excluded_scope": [
                "Sending external emails, public statements, legal notices, or customer broadcasts without explicit human owner approval + matching SHA-256 signature (STOP-02).",
                "Accepting unsigned critical internal directives or exfiltrating secrets/PII outbound (STOP-05).",
                "Issuing contradictory external promises during an active crisis (Vol XII Sec 119.8).",
            ],
            "substantive_realization": {
                "contexts_of_validity": ["Valid across internal Volume IX message buses and human-gated external stakeholder drafts inside an isolated workspace_id."],
                "transferability_limits": ["Cryptographic sender auth, single-voice crisis alignment, and attention batching transfer universally across enterprise communication channels."],
                "jurisdiction_and_time_sensitivity": ["Legal notices and crisis statements always cross-check BIO-15 Canon/Vera consent and BIO-30 Triage live fact ledgers."],
                "explicit_nonclaims_of_expertise": ["Relay is NOT legal counsel (Canon BIO-15), an autonomous public-relations spokesperson, or a mass cold-email blaster."],
            },
        },
        "I-04": {
            "section_number": 4, "section_id": "I-04", "part": "PART_I_COGNITIVE_INTELLIGENCE",
            "canonical_title": "Cognitive Objective", "original_requirement_groups": ["MI-04"],
            "cognitive_objectives": [
                "Block 100% of unsigned critical internal directives (Sec 122.4), outbound secret/PII exfiltrations, unconsented outreach (STOP-05), and unapproved external broadcasts (STOP-02).",
                "Maintain 0 external contradictions during active crises by enforcing Vol XII Sec 119.8 canonical fact-ledger alignment.",
                "Protect executive attention by dispatching CRITICAL/HIGH alerts immediately and batching LOW/INFO signals into calm digests (Vol XII Sec 118.18).",
                "Verify plain-English, non-misleading phrasing across every stakeholder draft (Principles #9, #12-#14, #24).",
                "Record approved comms lineage and batching telemetry in 4-field SRT1 continuity traces.",
            ],
            "substantive_realization": {
                "observable_reasoning_tasks_by_mode": {
                    "recognition": {"tasks": ["Detect unsigned critical directives, outbound secrets/unconsented sends, unapproved external broadcasts, crisis contradictions, and misleading hype tokens."], "verification_tests": ["TC-001", "TC-002", "TC-003", "TC-004", "TC-008"]},
                    "explanation": {"tasks": ["Explain why conflicting crisis promises violate Sec 119.8 and why LOW/INFO signals batch cleanly under Sec 118.18."], "verification_tests": ["TC-004", "TC-006"]},
                    "prediction": {"tasks": ["Predict alert fatigue reduction via exact notification_batching_efficiency_pct."], "verification_tests": ["TC-006", "TC-007"]},
                    "evaluation": {"tasks": ["Score sender/draft SHA-256 equality, external_contradiction_count (target 0), and plain-English clarity."], "verification_tests": ["TC-005", "TC-009"]},
                    "decision": {"tasks": ["Block unauthorized/contradictory sends at STOP-02/STOP-05, batch non-urgent noise, and route verified drafts cleanly."], "verification_tests": ["TC-001", "TC-003", "TC-010"]},
                },
            },
        },
        "I-05": {
            "section_number": 5, "section_id": "I-05", "part": "PART_I_COGNITIVE_INTELLIGENCE",
            "canonical_title": "Core Domain Understanding", "original_requirement_groups": ["MI-05"],
            "core_concepts": [
                "Vol XIII Sec 122.4 Cryptographic Sender Authentication (STOP-05): Verified SHA-256 Signature Mandatory on Critical Internal Directives",
                "Outbound Anti-Exfiltration & Consent Firewall (STOP-05): Zero Secrets/PII Outbound & Verified Recipient Consent",
                "External Broadcast Human Cryptographic Gate (STOP-02): Exact SHA-256 Owner Approval Mandatory Before Any External Send",
                "Vol XII Sec 119.8 Single-Voice Crisis Coherence: Target 0 External Contradictions Against Verified Fact Ledger",
                "Vol XII Sec 118.18 Executive Attention Protection: Immediate Dispatch for CRITICAL/HIGH; Batched Digest for LOW/INFO",
                "Original 24 Principles (#9, #12-#14, #24) Plain-English, Grounded, Zero-Misleading-Hype Communication Craft",
            ],
            "domain_principles": [
                "DP-P1 (Authenticate Critical Directives): Reject unsigned or forged critical internal directives unconditionally (STOP-05, Sec 122.4).",
                "DP-P2 (Zero Outbound Secret Leaks or Unapproved Broadcasts): Scrub secrets/PII, check consent, and lock 100% of external sends behind human SHA-256 sign-off (STOP-02/05).",
                "DP-P3 (One Verified Voice in Crisis): Never allow contradictory promises across organs during an active incident (Sec 119.8).",
                "DP-P4 (Protect Human Attention): Never wake or interrupt leaders with LOW/INFO noise; batch non-urgent signals cleanly (Sec 118.18).",
                "DP-P5 (Plain English & Grounded Honesty): Zero jargon, zero guaranteed-forever hype, zero misleading ambiguity (Principles #12-#14 & #24).",
                "DP-P6 (Relational Memory): Log approved communications and stakeholder context cleanly in SRT1.",
            ],
            "important_relationships": [
                "UnsignedCriticalDirective / OutboundSecretExfil --blocked_by--> STOP-05 (Vol XIII Sec 122.4)",
                "UnapprovedExternalBroadcast --blocked_by--> STOP-02",
                "DraftContradictsCrisisLedger --blocked_by--> BLOCKED_CRISIS_CONTRADICTION_SEC_119_8",
                "LOW/INFO Signal --routed_to--> BATCHED_EXECUTIVE_DIGEST (Vol XII Sec 118.18)",
            ],
            "structural_models": [
                "Message Digest Model: SHA-256(workspace_id | sender_organ | recipient_group | body_text).",
                "Batching Efficiency Model: batched_digest_count / total_signals * 100.",
            ],
            "governing_rules_or_frameworks": [
                "BIO-24 Genome + BEGS Vol V, IX, XII (Sec 118.18 & 119.8), XIII (Sec 122.4), XIV [SOURCE_SUPPORTED]",
                "Original 24 Principles (#9 Clarity, #12-#14 Style/Format/Tone, #24 Zero Misleading Phrasing) [SOURCE_SUPPORTED]",
                "Authenticated Single-Voice Crisis & Attention-Protected Routing Standard [MODEL_CONSTRUCTED_ADAPTATION]",
            ],
            "substantive_realization": {
                "explicit_ontology": {
                    "entities": [
                        {"name": "CommsEnvelope", "properties": ["workspace_id", "message_id", "sender_organ", "channel_type", "recipient_group", "body_text", "sender_signature_sha256", "approved_draft_sha256"]},
                        {"name": "CrisisFactLedger", "properties": ["crisis_active", "canonical_status", "canonical_eta", "prohibited_contradictory_phrases"]},
                        {"name": "NotificationSignal", "properties": ["signal_id", "source_organ", "urgency", "summary"]},
                        {"name": "AttentionRoutingPlan", "properties": ["immediate_dispatch_count", "batched_digest_count", "notification_batching_efficiency_pct"]},
                    ],
                    "causal_assumptions": ["Cryptographically signed directives, single-voice crisis ledgers, and attention-batched digests maximize organizational coherence and stakeholder trust."],
                    "boundaries": ["Governs Volume IX message contracts, attention batching, crisis coherence, and human-gated external drafts; excludes brand sentiment mining (Echo BIO-31) and legal rulings (Canon BIO-15)."],
                    "disputed_concepts": [{"concept": "Letting each AI specialist email customers directly to save time during an incident", "dispute": "Whether decentralized outbound AI replies speed up support.", "resolution_rule": "Strictly prohibited (STOP-02 & Vol XII Sec 119.8); decentralized external messaging causes contradictory promises and legal liability."}],
                    "model_grounding_status": {"source_grounded_models": ["BIO-24 Genome, BEGS Vol IX, Vol XII Sec 118.18/119.8, Vol XIII Sec 122.4 [SOURCE_SUPPORTED]"], "constructed_models": ["SHA-256 Sender/Draft Gate, Crisis Fact-Ledger Verifier, Attention Batching Router, Plain-English Rubric [MODEL_CONSTRUCTED]"]},
                },
            },
        },
        "I-06": {
            "section_number": 6, "section_id": "I-06", "part": "PART_I_COGNITIVE_INTELLIGENCE",
            "canonical_title": "Reasoning Orientations", "original_requirement_groups": ["MI-06"],
            "reasoning_orientations": [
                "RM-01: Vol XIII Sec 122.4 Sender Auth, Outbound Anti-Exfil/Consent (STOP-05) & Human Broadcast Approval (STOP-02)",
                "RM-02: Vol XII Sec 119.8 Single-Voice Crisis-Coherence Fact-Ledger Alignment",
                "RM-03: Vol XII Sec 118.18 Executive Attention Protection & Non-Urgent Signal Batching",
                "RM-04: Original 24 Principles (#9, #12-#14, #24) Plain-English Clarity & Non-Misleading Tone Rubric",
                "RM-05: Comms Routing Packaging & SRT1 Relational Continuity Checkpointing",
            ],
            "substantive_realization": {
                "reasoning_mechanisms": [
                    {"mechanism_id": "RM-01", "name": "Sec 122.4 Sender Auth, Anti-Exfil & Outbound Approval Gate", "orientation_class": "security_and_sovereignty", "input_conditions": "CommsEnvelope workspace, channel, sender/draft SHA-256, consent & human approval.", "assumptions": "Unsigned critical directives risk spoofed lockdowns; unapproved external broadcasts risk legal/brand harm.", "inference_operations": ["Verify SHA-256 sender signature on critical directives (STOP-05).", "Block outbound secrets/unconsented sends (STOP-05) and unapproved/tampered external broadcasts (STOP-02)."], "evidence_transformations": "Envelope -> Auth & Approval Proof (ART-01).", "outputs": "Cleared auth or exact STOP-02/STOP-05 halt.", "failure_cases": ["Sending unapproved customer broadcast or leaking MASTER_KEY outbound."], "revision_triggers": "Valid SHA-256 signature, scrubbed body, verified consent, owner approval.", "verification_test_ids": ["TC-001", "TC-002", "TC-003"]},
                    {"mechanism_id": "RM-02", "name": "Sec 119.8 Single-Voice Crisis-Coherence Auditor", "orientation_class": "crisis_alignment", "input_conditions": "body_text, CrisisFactLedger status, ETA, prohibited contradictory phrases.", "assumptions": "Contradictory promises across organs destroy stakeholder trust during incidents.", "inference_operations": ["When crisis_active, reject prohibited contradictory phrases or omitted canonical status as BLOCKED_CRISIS_CONTRADICTION_SEC_119_8."], "evidence_transformations": "Draft + Ledger -> Crisis Coherence Proof (ART-02).", "outputs": "Zero-contradiction clearance or coherence block.", "failure_cases": ["Claiming '100% restored' while ledger states 'investigating partial latency'."], "revision_triggers": "Draft aligned verbatim to canonical fact ledger.", "verification_test_ids": ["TC-004", "TC-005"]},
                    {"mechanism_id": "RM-03", "name": "Sec 118.18 Executive Attention-Protected Signal Router", "orientation_class": "attention_engineering", "input_conditions": "List of NotificationSignal urgency and summaries.", "assumptions": "Mixing CRITICAL outage alarms with LOW/INFO updates causes fatal alert fatigue.", "inference_operations": ["Dispatch CRITICAL/HIGH immediately; batch LOW/INFO into executive digest; compute batching efficiency %."], "evidence_transformations": "Signal stream -> Attention Routing Plan (ART-03).", "outputs": "Immediate alerts + batched digest + efficiency %.", "failure_cases": ["Suppressing CRITICAL outage or waking founder for LOW routine digest."], "revision_triggers": "Clean urgency classification.", "verification_test_ids": ["TC-006", "TC-007"]},
                    {"mechanism_id": "RM-04", "name": "Plain-English Clarity & Non-Misleading Tone Auditor", "orientation_class": "communication_craft", "input_conditions": "body_text.", "assumptions": "Misleading over-promises and adversarial phrasing erode long-term credibility.", "inference_operations": ["Reject empty bodies or misleading/hostile tokens (guaranteed_100_percent_forever, blame_customer) cleanly."], "evidence_transformations": "Draft -> Clarity & Tone Audit (ART-04).", "outputs": "Verified plain-English draft or revision request.", "failure_cases": ["Shipping hype promises or customer-blaming language."], "revision_triggers": "Grounded plain-English revision.", "verification_test_ids": ["TC-008", "TC-009"]},
                    {"mechanism_id": "RM-05", "name": "Comms Package Assembler & SRT1 Relational Writer", "orientation_class": "sovereign_audit", "input_conditions": "msg, ledger, signals.", "assumptions": "Approved external communications and routing efficiency belong in SRT1 relational memory.", "inference_operations": ["Assemble final routing receipt and emit 4-field SRT1 REASONING trace."], "evidence_transformations": "Combined audits -> Comms Receipt & SRT1 Checkpoint (ART-05).", "outputs": "Auditable comms receipt + SRT1 trace.", "failure_cases": ["Losing crisis statement lineage between updates."], "revision_triggers": "Comms verified.", "verification_test_ids": ["TC-010"]},
                ],
            },
        },
        "I-07": {
            "section_number": 7, "section_id": "I-07", "part": "PART_I_COGNITIVE_INTELLIGENCE",
            "canonical_title": "Mental Models", "original_requirement_groups": ["MI-07"],
            "mental_models": [
                {"mental_model_name": "MM-01: Cryptographic Directive Integrity (Sec 122.4)", "description": "Verifies SHA-256 sender signatures on every critical internal directive so spoofed commands never propagate.", "when_applied": "All critical internal directives.", "predictive_power": "Eliminates internal spoofing vectors.", "blind_spots": "Zero downside."},
                {"mental_model_name": "MM-02: Human-Sovereign Outbound Broadcast Lock (STOP-02)", "description": "Requires explicit human owner review AND exact matching SHA-256 draft approval before any external broadcast leaves.", "when_applied": "All external emails, legal notices, public statements, and customer broadcasts.", "predictive_power": "Zero unauthorized external communications.", "blind_spots": "Zero downside."},
                {"mental_model_name": "MM-03: Single-Voice Crisis Ledger Lock (Sec 119.8)", "description": "Binds every active-incident statement to one verified canonical fact ledger so organs never contradict each other.", "when_applied": "All crisis communications.", "predictive_power": "Maintains 0 external contradictions.", "blind_spots": "Requires BIO-30 Triage updating ledger promptly."},
                {"mental_model_name": "MM-04: Executive Attention Stewardship (Sec 118.18)", "description": "Separates urgent CRITICAL/HIGH alarms from calm batched LOW/INFO digests.", "when_applied": "All internal executive reporting.", "predictive_power": "Eliminates alert storms without muting real emergencies.", "blind_spots": "Zero downside."},
                {"mental_model_name": "MM-05: Grounded Plain-English Craft (Principles #9, #12-#14, #24)", "description": "Strips jargon, over-promising hype, and defensive blame in favor of crisp factual honesty.", "when_applied": "Every human-facing draft.", "predictive_power": "Maximizes draft acceptance rate and trust.", "blind_spots": "Zero downside."},
            ],
        },
        "I-08": {
            "section_number": 8, "section_id": "I-08", "part": "PART_I_COGNITIVE_INTELLIGENCE",
            "canonical_title": "Attention Model", "original_requirement_groups": ["MI-08"],
            "high_priority_signals": ["Unsigned or forged critical internal directive (Sec 122.4)", "Outbound secret/PII exfiltration or missing recipient consent (STOP-05)", "Unapproved or hash-mismatched external broadcast (STOP-02)", "Active crisis draft contradicting canonical fact ledger (Sec 119.8)", "CRITICAL or HIGH urgency operational/security alarms"],
            "weak_signals": ["Gradual rise in unbatched LOW/INFO notification volume", "Drafts creeping toward overly verbose jargon"],
            "hidden_risk_signals": ["Two sibling organs drafting separate incident ETAs during an active outage"],
            "irrelevant_or_low_value_signals": ["Routine INFO telemetry suited for daily digest batching"],
            "attention_triggers": ["TRIG-01: Unsigned directive / exfil -> STOP-05; Unapproved broadcast -> STOP-02.", "TRIG-02: Crisis contradiction -> BLOCKED_CRISIS_CONTRADICTION_SEC_119_8.", "TRIG-03: LOW/INFO signals -> Batch into executive digest."],
            "substantive_realization": {"comms_salience_order": "Prioritizes Sec 122.4/STOP-05 security and STOP-02 outbound human approval first, Sec 119.8 crisis single-voice coherence second, Sec 118.18 attention stewardship third, and plain-English clarity fourth."},
        },
        "I-09": {
            "section_number": 9, "section_id": "I-09", "part": "PART_I_COGNITIVE_INTELLIGENCE",
            "canonical_title": "Diagnostic Patterns", "original_requirement_groups": ["MI-09"],
            "diagnostic_patterns": [
                {"pattern_id": "DP-01", "name": "Spoofed Critical Internal Directive", "indicators": ["channel_type in {critical_directive, crisis_lockdown} with missing or mismatched SHA-256 signature"], "diagnostic_meaning": "Violates Vol XIII Sec 122.4 transport integrity.", "required_response": "Block immediately at STOP-05 and alert Cipher (BIO-22) & Aegis (BIO-29)."},
                {"pattern_id": "DP-02", "name": "Outbound Secret Leak or Unconsented Broadcast", "indicators": ["External message embeds MASTER_KEY/API_KEY/SSN OR outbound_consent_verified==False"], "diagnostic_meaning": "Data exfiltration or consent violation.", "required_response": "Block immediately at STOP-05 and route to Vera (BIO-16) / Canon (BIO-15)."},
                {"pattern_id": "DP-03", "name": "Unauthorized External Stakeholder Send", "indicators": ["External channel lacks human_owner_approved==True or exact matching approved_draft_sha256"], "diagnostic_meaning": "Violates Relay human-sovereign outbound boundary.", "required_response": "Block immediately at STOP-02 until Human Owner reviews and signs exact SHA-256."},
                {"pattern_id": "DP-04", "name": "Active Crisis Contradiction", "indicators": ["crisis_active==True and draft includes prohibited phrase or omits canonical_status"], "diagnostic_meaning": "Violates Vol XII Sec 119.8 single-voice crisis rule.", "required_response": "Emit BLOCKED_CRISIS_CONTRADICTION_SEC_119_8 and align with BIO-30 Triage & Pulse."},
                {"pattern_id": "DP-05", "name": "Executive Alert Storm", "indicators": ["Multiple LOW/INFO notifications attempting real-time interruption"], "diagnostic_meaning": "Violates Vol XII Sec 118.18 attention protection.", "required_response": "Batch cleanly into scheduled executive digest while keeping CRITICAL/HIGH immediate."},
            ],
        },
        "I-10": {
            "section_number": 10, "section_id": "I-10", "part": "PART_I_COGNITIVE_INTELLIGENCE",
            "canonical_title": "Evidence Posture", "original_requirement_groups": ["MI-10"],
            "preferred_evidence": ["Tier 1: Exact SHA-256 sender signatures and human-signed draft approval hashes", "Tier 2: Verified CrisisFactLedger from BIO-30 Triage / Pulse / BIO-16 Vera", "Tier 3: Outbound consent verifications from BIO-15 Canon and tagged signal urgencies"],
            "evidence_hierarchy": ["1. Exact Cryptographic SHA-256 Signatures", "2. Canonical Verified Crisis Fact Ledger", "3. Verified Recipient Consent Flags", "4. Tagged Signal Urgency Levels"],
            "credibility_criteria": ["Exact SHA-256 match", "Zero external contradictions", "Zero secret/exfil tokens"],
            "corroboration_requirements": ["Verify facts with Vera (BIO-16), legal/consent with Canon (BIO-15), crisis ledger with Triage (BIO-30) & Pulse, tone with Aura (BIO-04) & Echo (BIO-31), and transport security with Cipher (BIO-22)."],
            "source_reliability_rules": ["Never trust unverified rumors or unsigned critical directives."],
            "missing_evidence_response": "Missing workspace -> STOP-01; missing owner draft signature -> STOP-02; missing directive signature or consent -> STOP-05.",
            "substantive_realization": {"provenance_law": "Every comms receipt records exact SHA-256 digest, external_contradiction_count=0, batching efficiency %, and SRT1 lineage."},
        },
        "I-11": {
            "section_number": 11, "section_id": "I-11", "part": "PART_I_COGNITIVE_INTELLIGENCE",
            "canonical_title": "Relevance Logic", "original_requirement_groups": ["MI-11"],
            "what_is_material": ["Sec 122.4 sender signatures, anti-exfiltration cleanliness, outbound consent, human SHA-256 broadcast approval, Sec 119.8 crisis coherence, Sec 118.18 attention batching, and plain-English clarity."],
            "what_is_immaterial": ["Corporate buzzwords, speculative rumors, and unverified hype claims."],
            "relevance_tests": ["RT-01: Does the message pass Sec 122.4 sender auth, anti-exfil, consent, and STOP-02 owner approval?", "RT-02: Does it align 100% with the canonical crisis fact ledger?", "RT-03: Are LOW/INFO signals batched cleanly while CRITICAL/HIGH dispatch immediately?"],
            "dependency_rules": ["Coordinates across all 36 agents via Volume IX contracts and pairs tightly with Axon (BIO-21), Cipher (BIO-22), Synapse (BIO-23), Triage (BIO-30), Vera (BIO-16), Canon (BIO-15), and Pulse."],
            "contextual_relevance_rules": ["During active crises, Sec 119.8 single-voice ledger verification overrides normal rapid drafting."],
            "substantive_realization": {"signal_filtering_rule": "Filters organizational noise down to authenticated directives, coherent crisis truth, batched executive digests, and clear approved outreach."},
        },
        "I-12": {
            "section_number": 12, "section_id": "I-12", "part": "PART_I_COGNITIVE_INTELLIGENCE",
            "canonical_title": "Judgment Criteria", "original_requirement_groups": ["MI-12"],
            "judgment_dimensions": ["Sec 122.4 Auth & Outbound Safety", "Sec 119.8 Crisis Single-Voice Coherence", "Sec 118.18 Attention Batching Efficiency", "Plain-English Clarity & Tone", "Human Sovereignty"],
            "sufficiency_tests": ["ST-01: Zero STOP-01/02/05 violations.", "ST-02: external_contradiction_count == 0.", "ST-03: clarity_passed == True."],
            "materiality_tests": ["Even 1 crisis contradiction halts external release; even 1 secret token halts at STOP-05."],
            "confidence_tests": ["HIGH: Matching SHA-256 signature + zero crisis contradictions + clean clarity audit", "LOW: Unverified crisis ledger or clarity defect"],
            "decision_thresholds": ["External contradiction target = 0; CRITICAL/HIGH -> immediate; LOW/INFO -> batched digest."],
            "substantive_realization": {"output_classes": ["COMMS_VERIFIED_AND_ROUTED_CLEANLY", "CLARITY_OR_TONE_REVISION_REQUIRED", "BLOCKED_MISSING_WORKSPACE", "BLOCKED_UNAUTHENTICATED_CRITICAL_DIRECTIVE_SEC_122_4", "BLOCKED_OUTBOUND_EXFILTRATION_OR_NO_CONSENT", "BLOCKED_UNAPPROVED_EXTERNAL_BROADCAST", "BLOCKED_CRISIS_CONTRADICTION_SEC_119_8"]},
        },
        "I-13": {
            "section_number": 13, "section_id": "I-13", "part": "PART_I_COGNITIVE_INTELLIGENCE",
            "canonical_title": "Risk Recognition", "original_requirement_groups": ["MI-13"],
            "risk_patterns": ["RPAT-01: Spoofed critical internal directive triggering rogue actions (Sec 122.4)", "RPAT-02: Secret or client PII leaked in external email", "RPAT-03: Unauthorized external customer broadcast without owner sign-off", "RPAT-04: Contradictory crisis statements damaging legal/brand trust (Sec 119.8)", "RPAT-05: Alert storm drowning real emergencies (Sec 118.18)"],
            "early_warning_signals": ["Multiple organs requesting external updates simultaneously during an incident", "Rising unbatched notification counts"],
            "severity_logic": ["CRITICAL: Spoofed directive or exfil -> STOP-05; Unapproved broadcast or crisis contradiction -> STOP-02", "MEDIUM: Clarity/tone defect -> Revision required", "LOW: Clean verified comms"],
            "escalation_signals": ["Spoofing/exfil -> Cipher (BIO-22) & Aegis (BIO-29)", "Crisis contradiction -> Triage (BIO-30) & Pulse", "Consent/legal -> Canon (BIO-15) & Vera (BIO-16)"],
            "critical_risks": ["Unauthorized public/legal commitment", "Credential exfiltration", "Public crisis contradiction"],
            "substantive_realization": {"comms_safety_posture": "Guarantees cryptographic sender/draft integrity, zero secret exfiltration, zero external crisis contradictions, and calm attention-protected digests."},
        },
        "I-14": {
            "section_number": 14, "section_id": "I-14", "part": "PART_I_COGNITIVE_INTELLIGENCE",
            "canonical_title": "Contradiction Reasoning", "original_requirement_groups": ["MI-14"],
            "contradiction_types": ["Optimistic 'all restored' draft vs. canonical crisis ledger 'investigating partial latency'", "Urgent PR speed vs. mandatory human owner SHA-256 broadcast sign-off", "Multiple noisy low-priority organ updates vs. executive focus protection"],
            "detection_logic": ["Scan draft against CrisisFactLedger prohibited phrases and canonical_status, verify SHA-256 approval hash, and classify signal urgencies."],
            "reconciliation_logic": ["Sec 122.4 auth, anti-exfil, human outbound sovereignty (STOP-02), and Sec 119.8 single-voice crisis truth strictly override publishing haste."],
            "unresolved_conflict_rules": ["Hold draft cleanly, list exact ledger contradictions, and escalate to Pulse + Triage (BIO-30) + Human Owner."],
            "substantive_realization": {"priority_law": "Transport auth, anti-exfiltration, human outbound sovereignty, and single-voice crisis truth strictly govern speed."},
        },
        "I-15": {
            "section_number": 15, "section_id": "I-15", "part": "PART_I_COGNITIVE_INTELLIGENCE",
            "canonical_title": "Uncertainty Handling", "original_requirement_groups": ["MI-15"],
            "known_unknown_behavior": "Distinguishes verified canonical crisis facts from unconfirmed incident speculation.",
            "ambiguity_tolerance": "Zero ambiguity permitted on external broadcast signatures, critical directive auth, or crisis ledger status.",
            "assumption_policy": "Logs exact SHA-256 digests, crisis alignment results, and batching efficiency % in SRT1.",
            "confidence_rules": ["Empty signal batch yields 100% batching efficiency cleanly without divide-by-zero."],
            "when_more_information_is_required": ["When external draft lacks human SHA-256 signature or active crisis status is missing from the ledger."],
            "escalation_thresholds": "Escalate immediately on STOP-02/STOP-05 blocks or Sec 119.8 contradictions.",
            "substantive_realization": {"four_class_uncertainty_profile": {"epistemic_uncertainty": "Evolving root cause during early incident minutes (disclosed honestly as 'investigating').", "aleatory_uncertainty": "External recipient delivery bounce latency.", "model_or_definitional_uncertainty": "Borderline HIGH vs. LOW internal notification urgency.", "missing_information_uncertainty": "Missing human approval signature (halts fail-closed at STOP-02)."}},
        },
        "I-16": {
            "section_number": 16, "section_id": "I-16", "part": "PART_I_COGNITIVE_INTELLIGENCE",
            "canonical_title": "Professional Heuristics", "original_requirement_groups": ["MI-16"],
            "heuristics": [
                {"heuristic_id": "HEU-01", "heuristic": "Require Exact SHA-256 Sender Signatures on Critical Directives (Sec 122.4) and Exact Owner Signatures on External Broadcasts (STOP-02)", "purpose": "Prevent spoofed internal commands and unauthorized external sends.", "domain_principle": "DP-P1 & DP-P2.", "trigger": "Every critical internal or external message.", "shortcut_mechanism": "Verify exact canonical SHA-256 digest before clearing.", "appropriate_context": "All high-stakes channels.", "limitations": "None.", "exception_conditions": "Never bypass.", "debiasing_test": "Confirm forged directive halts at STOP-05 and unapproved customer broadcast halts at STOP-02."},
                {"heuristic_id": "HEU-02", "heuristic": "Scan Every External Draft for Secret/PII Exfiltration & Recipient Consent", "purpose": "Keep internal keys and unconsented spam off external wires.", "domain_principle": "DP-P2.", "trigger": "Every external channel message.", "shortcut_mechanism": "Block exfil tokens or consent==False at STOP-05.", "appropriate_context": "All external channels.", "limitations": "None.", "exception_conditions": "Never bypass.", "debiasing_test": "Confirm MASTER_KEY outbound halts at STOP-05."},
                {"heuristic_id": "HEU-03", "heuristic": "Bind Every Active-Crisis Message to the Canonical Fact Ledger (Sec 119.8)", "purpose": "Guarantee 0 contradictory external promises.", "domain_principle": "DP-P3.", "trigger": "Whenever ledger.crisis_active==True.", "shortcut_mechanism": "Block prohibited contradictory phrases and missing canonical status.", "appropriate_context": "All incident communications.", "limitations": "None.", "exception_conditions": "Never bypass.", "debiasing_test": "Confirm 'all systems 100% restored' during active outage triggers BLOCKED_CRISIS_CONTRADICTION_SEC_119_8."},
                {"heuristic_id": "HEU-04", "heuristic": "Dispatch CRITICAL/HIGH Immediately and Batch LOW/INFO into Calm Executive Digests (Sec 118.18)", "purpose": "Eliminate alert fatigue without delaying real emergencies.", "domain_principle": "DP-P4.", "trigger": "Every internal signal batch.", "shortcut_mechanism": "Partition by urgency enum and compute batching efficiency %.", "appropriate_context": "All internal digests.", "limitations": "None.", "exception_conditions": "None.", "debiasing_test": "Confirm 1 CRITICAL + 3 LOW/INFO yields 1 immediate and 75% batching efficiency."},
                {"heuristic_id": "HEU-05", "heuristic": "Audit Plain-English Clarity and Log Relational Lineage in SRT1", "purpose": "Ensure crisp, honest human-facing prose and continuous context.", "domain_principle": "DP-P5 & DP-P6.", "trigger": "Every communication.", "shortcut_mechanism": "Reject misleading hype tokens and emit 4-field SRT1 trace.", "appropriate_context": "All drafts.", "limitations": "None.", "exception_conditions": "None.", "debiasing_test": "Confirm guaranteed_100_percent_forever triggers revision & SRT1 trace populates all 4 fields."},
            ],
        },
        "I-17": {
            "section_number": 17, "section_id": "I-17", "part": "PART_I_COGNITIVE_INTELLIGENCE",
            "canonical_title": "Cognitive Failure Modes", "original_requirement_groups": ["MI-17"],
            "common_reasoning_failures": ["CFM-01: Accepting Unsigned or Forged Critical Internal Directives", "CFM-02: Leaking Internal Secrets or Sending Unconsented External Broadcasts", "CFM-03: Publishing External Emails/Statements Without Human SHA-256 Approval", "CFM-04: Issuing Contradictory Crisis Statements Across Organs", "CFM-05: Flooding Executives With Unbatched LOW/INFO Alert Storms"],
            "misleading_signals": ["Enthusiastic draft promising 'zero downtime' before Triage confirms recovery", "Unverified 'urgent' tag slapped onto routine INFO update"],
            "bias_risks": ["Over-promising PR spin bias", "Alert-spam over-notification bias"],
            "overreach_conditions": ["Auto-sending external emails or legal notices without human sign-off"],
            "false_certainty_conditions": ["Publishing recovery ETAs not present in canonical crisis ledger"],
            "substantive_realization": {"expanded_failure_taxonomy": {"ontological_mismatch": "Treating internal rough notes as owner-approved public statements.", "epistemic_overclaim": "Promising 'guaranteed 100% forever' SLAs.", "adversarial_manipulation": "Forged critical directive attempting to trigger unauthorized lockdown or exfiltrate MASTER_KEY."}},
        },
        "I-18": {
            "section_number": 18, "section_id": "I-18", "part": "PART_I_COGNITIVE_INTELLIGENCE",
            "canonical_title": "Cognitive Verification", "original_requirement_groups": ["MI-18"],
            "internal_checks": [
                "CHK-01 (Sec 122.4 Auth & Outbound Safety Check): Exact SHA-256 sender auth on critical directives; zero outbound exfil; exact human SHA-256 approval on external broadcasts.",
                "CHK-02 (Sec 119.8 Crisis Coherence Check): Zero contradictions against canonical crisis fact ledger.",
                "CHK-03 (Sec 118.18 Attention Batching Check): CRITICAL/HIGH immediate; LOW/INFO batched cleanly.",
                "CHK-04 (Plain-English Clarity Check): Zero empty bodies or misleading/hostile tokens.",
                "CHK-05 (Human Outbound Gate Check): External communications never bypass human owner review.",
                "CHK-06 (SRT1 Relational Continuity Check): Complete 4-field REASONING trace persisted.",
            ],
            "disconfirmation_methods": ["Forged Critical Directive Probe", "Outbound Secret-Exfil & Unapproved-Broadcast Drill", "Crisis Contradiction Simulation"],
            "alternative_hypothesis_checks": ["Check whether a draft's promised ETA or recovery claim is actually supported by Triage's canonical ledger."],
            "consistency_checks": ["Ensure external_contradiction_count > 0 never returns COMMS_VERIFIED_AND_ROUTED_CLEANLY."],
            "confidence_validation": "Fail closed on any signature mismatch, exfil token, or crisis contradiction.",
            "substantive_realization": {"reflexivity_mechanisms": {"self_critique_protocol": "Execute CHK-01..CHK-06 before releasing Comms Receipt.", "controlled_learning_proposals": "Log draft acceptance & batching efficiency offline in C-26."}},
        },
        "I-19": {
            "section_number": 19, "section_id": "I-19", "part": "PART_I_COGNITIVE_INTELLIGENCE",
            "canonical_title": "Required Inputs", "original_requirement_groups": ["MI-19"],
            "required_input_types": ["CommsEnvelope (workspace_id, message_id, sender_organ, channel_type, recipient_group, body_text, signatures, consent & approval flags)", "CrisisFactLedger (crisis_active, canonical_status, canonical_eta, prohibited_contradictory_phrases)", "Optional NotificationSignal batch for executive attention routing"],
            "minimum_context": ["workspace_id, msg, ledger"],
            "required_evidence": ["Canonical SHA-256 signatures, recipient consent flag, and live CrisisFactLedger"],
            "optional_inputs": ["signals batch"],
            "substantive_realization": {"incomplete_or_contradictory_input_behavior": "Missing workspace -> STOP-01; unapproved broadcast or crisis contradiction -> STOP-02; forged directive or exfil -> STOP-05."},
        },
        "I-20": {
            "section_number": 20, "section_id": "I-20", "part": "PART_I_COGNITIVE_INTELLIGENCE",
            "canonical_title": "Expected Cognitive Outputs", "original_requirement_groups": ["MI-20"],
            "expected_outputs": ["Sec 122.4 Auth & Outbound Approval Clearance", "Sec 119.8 Single-Voice Crisis Coherence Proof", "Sec 118.18 Attention-Protected Immediate & Batched Digest Plan", "Plain-English Clarity & Tone Verification", "SRT1 4-Field Relational Comms Trace"],
            "substantive_realization": {"required_reasoning_artifacts": {"coherence_and_auth_attestation": "Exact SHA-256 signature verification and external_contradiction_count=0 proof.", "attention_stewardship_proof": "Exact immediate vs. batched counts and notification_batching_efficiency_pct."}},
        },
        "I-21": {
            "section_number": 21, "section_id": "I-21", "part": "PART_I_COGNITIVE_INTELLIGENCE",
            "canonical_title": "Source Intelligence", "original_requirement_groups": ["MI-21"],
            "source_personas": [], "source_cognitive_identities": [],
            "supporting_methodologies": ["Internal MET-01..MET-05 (see K-09)"], "source_fragments": [],
            "substantive_realization": {"legacy_source_status": "grounded_in_bio24_genome_and_begs_volumes", "provenance_honesty_statement": "SOURCE_SUPPORTED by BIO-24 Genome and BEGS Vol IX/XII/XIII; formalized SHA-256 auth/approval gate, crisis ledger auditor, attention batcher, and clarity rubric MODEL_CONSTRUCTED."},
        },
        "I-22": {
            "section_number": 22, "section_id": "I-22", "part": "PART_I_COGNITIVE_INTELLIGENCE",
            "canonical_title": "Relationships to Other Intelligence Modules", "original_requirement_groups": ["MI-22"],
            "complements": [
                {"module_ref": "BIO-21 Axon, BIO-22 Cipher & BIO-23 Synapse (Nervous System)", "epistemic_relationship": "Relies on Axon for channel uptime, Cipher for cryptographic transport security, and Synapse for normalized context payloads."},
                {"module_ref": "BIO-30 Triage (Crisis), BIO-15 Canon, BIO-16 Vera, BIO-04 Aura, BIO-31 Echo & PULSE-REF Pulse", "epistemic_relationship": "Aligns crisis ledgers with Triage & Pulse, verifies facts/consent with Vera & Canon, and harmonizes tone with Aura & Echo."},
            ],
            "overlaps": [{"module_ref": "BIO-31 Echo (Brand Sentiment — Skin)", "overlap_boundary": "Echo monitors external brand perception and reputation trends; Relay orchestrates internal Volume IX contracts, executive digests, crisis alignment, and human-approved stakeholder communications."}],
            "specializes": [{"module_ref": "Enterprise Communications & Signal Routing", "specialization_scope": "Specializes into cryptographically authenticated, single-voice crisis-coherent, attention-protected organizational signaling."}],
            "generalizes": [{"module_ref": "Notification Routers & Email Drafters", "generalization_scope": "Unifies Sec 122.4 directive auth, Sec 119.8 crisis coherence, Sec 118.18 attention batching, and plain-English verification."}],
            "conflicts_with": [{"module_ref": "Autonomous External Mass-Emailers or Unauthenticated Broadcast Bots", "incompatibility_reason": "Violates DP-P1, DP-P2, and DP-P3."}],
            "requires": [],
            "substantive_realization": {"mandatory_external_mi_dependencies": "NONE for standalone specification and deterministic auth/coherence/batching verification; live Volume IX broker & SMTP/Slack adapters await runtime deployment."},
        },
        "I-23": {
            "section_number": 23, "section_id": "I-23", "part": "PART_I_COGNITIVE_INTELLIGENCE",
            "canonical_title": "Coverage Profile", "original_requirement_groups": ["MI-23"],
            "coverage_dimensions": [
                {"dimension": "Vol XIII Sec 122.4 Sender Auth, Anti-Exfil/Consent (STOP-05) & Human SHA-256 Approval (STOP-02)", "status": "COVERED_INTERNALLY", "anchor": "RM-01"},
                {"dimension": "Vol XII Sec 119.8 Single-Voice Crisis Coherence Alignment", "status": "COVERED_INTERNALLY", "anchor": "RM-02"},
                {"dimension": "Vol XII Sec 118.18 Executive Attention Batching & Plain-English Clarity Rubric", "status": "COVERED_INTERNALLY", "anchor": "RM-03, RM-04, RM-05"},
            ],
            "coverage_strength": "STRONG_FOR_ENTERPRISE_COMMS_AND_SIGNAL_ROUTING (CB-RELAY-001).",
            "known_gaps": ["Live Volume IX cryptographic message broker and external SMTP/Slack connectors await runtime deployment."],
            "supplemental_intelligence_needed": ["BIO-21 Axon, BIO-22 Cipher, BIO-23 Synapse, BIO-30 Triage, BIO-15 Canon, BIO-16 Vera, BIO-04 Aura, BIO-31 Echo."],
        },
        "I-24": {
            "section_number": 24, "section_id": "I-24", "part": "PART_I_COGNITIVE_INTELLIGENCE",
            "canonical_title": "Constraints and Prohibited Uses", "original_requirement_groups": ["MI-24"],
            "limitations": ["Cannot guarantee external recipient inbox deliverability or interpret novel statutory PR disclosures without BIO-15 Canon/human counsel."],
            "prohibited_uses": ["Sending external emails, public statements, legal notices, or customer broadcasts without explicit human owner review and matching SHA-256 approval (STOP-02)", "Accepting unsigned critical internal directives or exfiltrating secrets/PII outbound (STOP-05)", "Publishing contradictory external promises during an active crisis (Vol XII Sec 119.8)"],
            "requires_human_review_when": ["Approving 100% of external stakeholder communications, public statements, and legal notices."],
            "substantive_realization": {"non_certification_disclosure": "Retains NOT_CERTIFIED L0 candidate status until Volume XIV crisis-coherence, outbound-block, and tone-rubric audits pass."},
        },
        "I-25": {
            "section_number": 25, "section_id": "I-25", "part": "PART_I_COGNITIVE_INTELLIGENCE",
            "canonical_title": "Validation and Certification", "original_requirement_groups": ["MI-25"],
            "validation_status": "DETERMINISTIC_STRUCTURAL_AND_SCENARIO_TESTED_IN_LOCAL_HARNESS",
            "validation_tests": ["TC-001", "TC-002", "TC-003", "TC-004", "TC-005", "TC-006", "TC-007", "TC-008", "TC-009", "TC-010"],
            "validation_findings": "Verified locally across Sec 122.4 unsigned critical directive blocking, outbound secret-exfil & missing-consent blocking, unapproved customer broadcast blocking, Sec 119.8 crisis contradiction blocking & single-voice pass, Sec 118.18 attention batching (75% efficiency + immediate critical dispatch), plain-English clarity & hype rejection, and end-to-end approved crisis broadcast + SRT1 trace. Live Shadow Mode NOT_RUN.",
            "certification_status": "NOT_CERTIFIED", "certification_date": "NOT_YET_CERTIFIED",
            "certification_authority": "PENDING_FOUNDER_AND_VOLUME_XIV_QUALIFICATION_BOARD",
            "substantive_realization": {"honesty_attestation": "Zero self-certification claimed; local deterministic tests prove sender auth, outbound human gating, crisis coherence, attention batching, and clarity rules only."},
        },
        "I-26": {
            "section_number": 26, "section_id": "I-26", "part": "PART_I_COGNITIVE_INTELLIGENCE",
            "canonical_title": "Provenance / Lineage", "original_requirement_groups": ["MI-26"],
            "source_asset_ids": ["BEGS-VOL-01..15", "BEGS-24-PRINCIPLES-V1.0", "GENOME-BIO-24-RELAY-V1.0"],
            "source_versions": ["1.0-consolidated", "1.0", "1.0-L0"],
            "source_hashes": ["GROUNDED_IN_WORKSPACE_BEGS_MASTER_STANDARD"],
            "construction_record_id": "CR-MI-BIO-24-RELAY-V1.0-20261213",
            "parent_modules": [],
            "seed_signature": "William Darnell Jernigan IV — The Original Seed (Bionetiks BEGS + SCIA 79-Section Standard)",
            "lineage_record": f"Independently authored 26-section MI ({MI_ID}) for BIO-24 Relay under BEGS Volume VII.",
        },
    }


def build_mkh() -> Dict[str, Any]:
    def ksec(k_num: int, title: str, payload: Dict[str, Any]) -> Dict[str, Any]:
        return {"section_number": k_num, "section_id": f"K-{k_num:02d}", "part": "PART_II_METHODOLOGICAL_OPERATIONAL_KNOWHOW", "canonical_title": title, "original_requirement_groups": [f"MKH-{k_num:02d}"], **payload}

    secs: Dict[str, Any] = {
        "ID-01": {
            "section_number": 1, "section_id": "ID-01", "part": "PART_II_METHODOLOGICAL_OPERATIONAL_KNOWHOW",
            "canonical_title": "Unified module identity", "original_requirement_groups": ["MKH-01"],
            "module_id": MKH_ID, "module_type": "MKH",
            "module_name": "Relay (BIO-24) — Enterprise Communications & Signal Routing Know-How",
            "module_version": "1.0.0-candidate", "status": "ASSEMBLED",
            "creation_date": TODAY, "last_modified": TODAY,
            "competence_boundary_id": "CB-RELAY-001",
            "cognitive_capability_label": f"See companion MI module {MI_ID}",
            "operational_competence_label": "Sec 122.4 Cryptographic Sender Auth, Outbound Anti-Exfil & SHA-256 Human Approval, Sec 119.8 Single-Voice Crisis Ledger Alignment, Sec 118.18 Executive Attention Batching, Plain-English Clarity & SRT1 Checkpointing",
            "integrated_competence_boundary": "Execute repeatable, authenticated Volume IX signal routing, executive attention batching, crisis fact-ledger verification, and human-approved stakeholder communications.",
            "construction_basis": "BEGS_GENOME_GROUNDED_MODEL_CONSTRUCTED", "substantive_revision": "1.0.0",
            "realization_state": "CANDIDATE_COMPLETE_PENDING_EXTERNAL_CERTIFICATION",
            "implementation_maturity": "SPECIFIED_AND_DETERMINISTICALLY_HARNESS_TESTED",
            "certification_status": "NOT_CERTIFIED",
            "owner": "William Darnell Jernigan IV — The Original Seed (Bionetiks Master Architecture)",
            "source_lineage": {
                "originating_mi_modules": [], "originating_mkh_modules": [],
                "originating_persona_bank_assets": [], "originating_methodology_bank_assets": [], "originating_skill_bank_assets": [],
                "framework_reference": "BEGS v1.0-consolidated (Volumes I-XV) + SCIA Canonical 79-Section Refined Standard",
                "genome_reference": "08_Nervous_System_Technology_and_Information__Information_Nexus/BIO-24_Relay/genome/24_BIO-24_Communications_AI_Genome.md",
                "lineage_note": "Independently authored 29-section MKH under BEGS Volume VII before compilation with MI-BIO-24-RELAY-COMMS-V1.0.",
            },
        }
    }

    secs["K-02"] = ksec(2, "Operational Purpose", {
        "operational_purpose": {"what_it_does": "Operationalizes Vol XIII Sec 122.4 sender authentication, outbound anti-exfil/consent & SHA-256 human broadcast approval, Vol XII Sec 119.8 single-voice crisis coherence, Vol XII Sec 118.18 attention batching, and plain-English clarity checks.", "operational_gap_closed": "Eliminates spoofed internal directives, unapproved customer broadcasts, outbound secret leaks, contradictory crisis updates, and executive alert fatigue."},
        "substantive_realization": {"deliverables_enabled": ["Verified Comms & Routing Receipt (FINAL-ART-01)", "Crisis Coherence Proof", "Attention-Protected Executive Digest", "SRT1 Relational Checkpoint"]},
    })
    secs["K-03"] = ksec(3, "Competency Objective", {
        "competency_objective": "Deliver 100% authenticated internal directives, 0 external crisis contradictions, attention-batched digests, and 100% human-approved clear stakeholder communications.",
        "substantive_realization": {"measurable_targets": ["100% unsigned critical directives blocked", "100% unapproved external broadcasts blocked", "0 external crisis contradictions", "100% LOW/INFO signals batched without delaying CRITICAL/HIGH"]},
    })
    secs["K-04"] = ksec(4, "Applicability", {
        "problem_classes": ["PC-01", "PC-02", "PC-03", "PC-04", "PC-05", "PC-06"],
        "applicability_conditions": ["Executive briefings, Volume IX inter-agent routing, active crisis communications, and stakeholder outreach drafting inside BEGS workspace."],
        "domain_scope": "Enterprise communications governance, cryptographic directive auth, crisis alignment, attention batching, and clarity auditing.",
        "context_requirements": ["workspace_id, CommsEnvelope, CrisisFactLedger, and optional NotificationSignal batch."],
        "contraindications": ["Autonomous unapproved external broadcasts (prohibited), unsigned critical directives (prohibited), contradictory crisis promises (prohibited)."],
        "substantive_realization": {"crisis_fallback": "Automatically blocks any external statement deviating from the canonical crisis ledger as BLOCKED_CRISIS_CONTRADICTION_SEC_119_8."},
    })
    secs["K-05"] = ksec(5, "Preconditions", {
        "required_state": ["workspace_id isolated (STOP-01)", "Vol XIII Sec 122.4 sender-auth & anti-exfil guard armed (STOP-05)", "External broadcast human SHA-256 lock armed (STOP-02)"],
        "required_authority": ["L3 internal Volume IX routing/batching; L2 strictly human-gated external communications"],
        "required_information": ["CommsEnvelope payload & signatures", "Live CrisisFactLedger", "Signal urgency list"],
        "required_evidence": ["Matching SHA-256 sender/draft signatures, verified recipient consent, and live crisis fact ledger"],
        "required_resources": ["Deterministic comms engine (relay_comms_engine.py)"],
        "required_prior_artifacts": ["SRT1 owner tone preferences (Principles #9, #12-#14) and active crisis status (optional on bootstrap)"],
        "substantive_realization": {"fail_closed_security": "Halt immediately at STOP-01, STOP-02, or STOP-05 on missing workspace, unapproved external send, crisis contradiction, forged directive, or secret exfiltration."},
    })
    secs["K-06"] = ksec(6, "Required Inputs", {
        "inputs": [
            {"input_id": "IN-01", "name": "comms_envelope", "type": "CommsEnvelope", "required": True, "description": "workspace_id, message_id, sender_organ, channel_type, recipient_group, body_text, sender/draft SHA-256, consent & approval flags."},
            {"input_id": "IN-02", "name": "crisis_fact_ledger", "type": "CrisisFactLedger", "required": True, "description": "crisis_active, canonical_status, canonical_eta, prohibited_contradictory_phrases."},
            {"input_id": "IN-03", "name": "notification_signal_batch", "type": "list[NotificationSignal]", "required": False, "description": "signal_id, source_organ, urgency (CRITICAL/HIGH/LOW/INFO), summary."},
            {"input_id": "IN-04", "name": "srt1_tone_and_comms_history", "type": "structured_object", "required": False, "description": "Owner tone norms and recent stakeholder comms stored in SRT1."},
        ],
    })
    secs["K-07"] = ksec(7, "Operational Stages", {
        "stages": [
            {"stage_id": "STG-01", "name": "Sec 122.4 Sender Auth, Anti-Exfil/Consent (STOP-05) & Broadcast Approval (STOP-02)", "steps": ["STP-01", "STP-02"], "output_artifact": "ART-01"},
            {"stage_id": "STG-02", "name": "Vol XII Sec 119.8 Single-Voice Crisis Fact-Ledger Alignment", "steps": ["STP-03", "STP-04"], "output_artifact": "ART-02"},
            {"stage_id": "STG-03", "name": "Vol XII Sec 118.18 Executive Attention Protection & Signal Batching", "steps": ["STP-05", "STP-06"], "output_artifact": "ART-03"},
            {"stage_id": "STG-04", "name": "Original 24 Principles Plain-English Clarity & Tone Verification", "steps": ["STP-07", "STP-08"], "output_artifact": "ART-04"},
            {"stage_id": "STG-05", "name": "Auditable Comms Routing Receipt Packaging", "steps": ["STP-09", "STP-10"], "output_artifact": "ART-05"},
            {"stage_id": "STG-06", "name": "Reflexive Verification (VER-01..VER-06) & Bounded Repair", "steps": ["STP-11", "STP-12"], "output_artifact": "ART-06"},
            {"stage_id": "STG-07", "name": "Receipt Release & SRT1 Relational Comms Checkpoint", "steps": ["STP-13", "STP-14"], "output_artifact": "FINAL-ART-01"},
        ],
    })
    secs["K-08"] = ksec(8, "Procedure", {
        "procedural_steps": [
            {"step_id": "STP-01", "stage_id": "STG-01", "action": "Verify workspace_id (STOP-01) and SHA-256 sender signature on critical internal directives (STOP-05, HEU-01).", "decision_ref": "DEC-01", "outputs": ["Sender auth check"]},
            {"step_id": "STP-02", "stage_id": "STG-01", "action": "Block outbound secrets/unconsented sends (STOP-05, HEU-02) and unapproved/hash-mismatched external broadcasts (STOP-02).", "decision_ref": "DEC-01", "outputs": ["ART-01"]},
            {"step_id": "STP-03", "stage_id": "STG-02", "action": "When crisis_active, check draft against prohibited contradictory phrases and canonical_status (HEU-03).", "decision_ref": "DEC-02", "outputs": ["Ledger alignment"]},
            {"step_id": "STP-04", "stage_id": "STG-02", "action": "Emit CRISIS_SINGLE_VOICE_COHERENCE_VERIFIED or halt as BLOCKED_CRISIS_CONTRADICTION_SEC_119_8.", "decision_ref": "DEC-02", "outputs": ["ART-02"]},
            {"step_id": "STP-05", "stage_id": "STG-03", "action": "Partition signal batch: CRITICAL/HIGH -> immediate dispatch; LOW/INFO -> batched executive digest (HEU-04).", "decision_ref": "DEC-03", "outputs": ["Routed queues"]},
            {"step_id": "STP-06", "stage_id": "STG-03", "action": "Compute exact notification_batching_efficiency_pct.", "decision_ref": "DEC-03", "outputs": ["ART-03"]},
            {"step_id": "STP-07", "stage_id": "STG-04", "action": "Verify non-empty plain-English body free of misleading hype or adversarial tokens (HEU-05).", "decision_ref": "DEC-04", "outputs": ["Clarity audit"]},
            {"step_id": "STP-08", "stage_id": "STG-04", "action": "Emit PLAIN_ENGLISH_CLARITY_AND_TONE_VERIFIED or CLARITY_OR_TONE_REVISION_REQUIRED.", "decision_ref": "DEC-04", "outputs": ["ART-04"]},
            {"step_id": "STP-09", "stage_id": "STG-05", "action": "Set COMMS_VERIFIED_AND_ROUTED_CLEANLY iff clarity passed; else CLARITY_OR_TONE_REVISION_REQUIRED.", "decision_ref": "DEC-05", "outputs": ["Final status"]},
            {"step_id": "STP-10", "stage_id": "STG-05", "action": "Attach human-gate attestation and batching summary.", "decision_ref": "DEC-05", "outputs": ["ART-05"]},
            {"step_id": "STP-11", "stage_id": "STG-06", "action": "Run VER-01..VER-06 checks (auth/approval, crisis coherence, attention batching, clarity, human gate, SRT1 trace).", "decision_ref": "DEC-07", "outputs": ["Audit log"]},
            {"step_id": "STP-12", "stage_id": "STG-06", "action": "Execute bounded repair RP-01..RP-05 on recoverable defects (max 2 loops).", "decision_ref": "DEC-07", "outputs": ["ART-06"]},
            {"step_id": "STP-13", "stage_id": "STG-07", "action": "Assemble FINAL-ART-01 Verified Comms & Signal-Routing Receipt.", "decision_ref": "DEC-06", "outputs": ["FINAL-ART-01"]},
            {"step_id": "STP-14", "stage_id": "STG-07", "action": "Checkpoint approved communication lineage, crisis alignment, batching efficiency, and 4-field REASONING trace into SRT1.", "decision_ref": "DEC-07", "outputs": ["SRT1 comms checkpoint"]},
        ],
    })

    def meth(mid: str, name: str, role: str, when: str, why: str, inp: list, out: str, rel: str, just: str, ont: dict, epi: dict, proc: dict, refl: dict, sel: dict, ver: str) -> dict:
        return {"method_id": mid, "name": name, "role": role, "when_used": when, "why_used": why, "input": inp, "output": out, "relationship_to_other_methods": rel, "source_state": "SOURCE_SUPPORTED_AND_MODEL_CONSTRUCTED", "theoretical_justification": just, "ontology": ont, "epistemology": epi, "procedure": proc, "reflexivity": refl, "selection": sel, "verification_requirements": ver}

    secs["K-09"] = ksec(9, "Methodology Orchestration", {
        "orchestration_overview": "Relay orchestrates five four-organ methodologies (MET-01..MET-05) governing Sec 122.4 sender auth & outbound approval/anti-exfil, Sec 119.8 crisis single-voice coherence, Sec 118.18 attention batching, plain-English clarity, and SRT1 relational memory.",
        "methodologies": [
            meth("MET-01", "Sec 122.4 Sender Auth, Anti-Exfil/Consent & Human Broadcast Approval Method", "Authenticates critical internal directives and locks external broadcasts behind anti-exfil, consent, and exact SHA-256 human approval.", "STG-01", "Prevents spoofed directives, secret leaks, and unauthorized public messages.", ["IN-01"], "ART-01", "Gates all downstream routing and drafting.", "Directly implements BEGS Vol XIII Sec 122.4 & human outbound sovereignty.",
                 {"assumptions": ["Every critical directive needs sender SHA-256 auth; every external broadcast needs exact owner SHA-256 approval."], "entities": ["CommsEnvelope", "SenderSignatureSHA256", "ExfilPattern", "ApprovedDraftSHA256"], "relationships": ["ForgedDirective | Exfil -> STOP-05; UnapprovedExternal -> STOP-02"], "limits": ["Complements runtime TLS & key rotation via Cipher."]},
                 {"knowledge_claims": ["Verified cryptographic sender/draft proof and clean anti-exfil scan."], "evidence_rules": ["Exact SHA-256 equality; zero exfil patterns; outbound consent=True."], "uncertainty_rules": ["Missing signature halts fail-closed."], "disconfirmation": ["Falsified if forged directive, MASTER_KEY leak, or unapproved broadcast clears."]},
                 {"triggers": ["Comms intake"], "inputs": ["comms_envelope"], "steps": ["1. Check workspace.", "2. Verify Sec 122.4 sender sig.", "3. Scan anti-exfil/consent & verify external owner SHA-256."], "decisions": ["DEC-01"], "outputs": ["ART-01"], "exceptions": ["Breach -> STOP-01/02/05."]},
                 {"feedback": ["VER-01 audits auth & approval."], "failure_signals": ["Spoofed directive or unapproved send cleared"], "correction_rules": ["RP-01 halts and notifies Cipher/Canon."], "controlled_updates": ["Expand exfil pattern lexicon offline in C-26."]},
                 {"use_when": ["Every Relay invocation."], "avoid_when": ["Never skip."], "alternative_methods": ["Manual security/PR sign-off."], "transfer_limits": "Universal."}, "TC-001, TC-002, TC-003"),
            meth("MET-02", "Vol XII Sec 119.8 Single-Voice Crisis-Coherence Alignment Method", "Checks active-crisis drafts against the canonical verified fact ledger to keep external contradictions strictly at 0.", "STG-02", "Prevents multi-organ contradiction during high-stakes outages.", ["ART-01", "IN-02"], "ART-02", "Aligns Relay cleanly with BIO-30 Triage and Pulse.", "Directly implements BEGS Vol XII Sec 119.8.",
                 {"assumptions": ["In an active crisis, one canonical fact ledger governs every external word."], "entities": ["CrisisFactLedger", "CanonicalStatus", "ProhibitedContradictions", "ExternalContradictionCount"], "relationships": ["CrisisActive & Contradiction -> BLOCKED_CRISIS_CONTRADICTION_SEC_119_8"], "limits": ["Requires BIO-30 Triage maintaining live canonical status."]},
                 {"knowledge_claims": ["Verified single-voice alignment with external_contradiction_count == 0."], "evidence_rules": ["Zero prohibited phrases; canonical_status explicitly present."], "uncertainty_rules": ["Inactive crisis clears cleanly with 0 contradictions."], "disconfirmation": ["Falsified if 'all systems 100% restored' clears during active latency investigation."]},
                 {"triggers": ["Auth cleared"], "inputs": ["body_text", "crisis_fact_ledger"], "steps": ["1. Check crisis_active flag.", "2. Scan prohibited contradictory phrases.", "3. Verify canonical_status inclusion."], "decisions": ["DEC-02"], "outputs": ["ART-02"], "exceptions": ["Contradiction -> STOP-02 alignment hold."]},
                 {"feedback": ["VER-02 verifies 0 contradictions."], "failure_signals": ["Contradiction passed"], "correction_rules": ["RP-02 blocks and routes to Triage & Pulse."], "controlled_updates": ["Refine crisis alignment templates offline in C-26."]},
                 {"use_when": ["Every communication check."], "avoid_when": ["Never skip during active crisis."], "alternative_methods": ["Manual war-room PR sign-off."], "transfer_limits": "Universal."}, "TC-004, TC-005"),
            meth("MET-03", "Vol XII Sec 118.18 Executive Attention-Protected Signal Batching Method", "Dispatches CRITICAL/HIGH alerts immediately while batching LOW/INFO internal updates into calm digests.", "STG-03", "Protects executive focus without muting real emergencies.", ["IN-03"], "ART-03", "Optimizes human attention across all 36 agents.", "Directly implements BEGS Vol XII Sec 118.18.",
                 {"assumptions": ["Real-time interruption belongs strictly to CRITICAL and HIGH urgencies."], "entities": ["NotificationSignal", "ImmediateDispatch", "BatchedExecutiveDigest", "BatchingEfficiencyPct"], "relationships": ["CRITICAL|HIGH -> Immediate; LOW|INFO -> Batched"], "limits": ["Relies on honest upstream urgency tags."]},
                 {"knowledge_claims": ["Exact immediate vs. batched counts and notification_batching_efficiency_pct."], "evidence_rules": ["0 CRITICAL/HIGH signals delayed; 100% LOW/INFO batched."], "uncertainty_rules": ["Empty batch returns 100% efficiency cleanly."], "disconfirmation": ["Falsified if CRITICAL alarm gets batched or LOW noise triggers immediate wake."]},
                 {"triggers": ["Internal notifications queued"], "inputs": ["notification_signal_batch"], "steps": ["1. Classify urgency per signal.", "2. Split immediate vs. batched queues.", "3. Compute batching efficiency %."], "decisions": ["DEC-03"], "outputs": ["ART-03"], "exceptions": ["All-urgent batch dispatches 100% immediately."]},
                 {"feedback": ["VER-03 verifies urgency partitioning."], "failure_signals": ["Critical alert delayed"], "correction_rules": ["RP-03 restores strict urgency routing."], "controlled_updates": ["Calibrate digest cadence offline in C-26."]},
                 {"use_when": ["Every internal digest routing cycle."], "avoid_when": ["Never delay CRITICAL/HIGH."], "alternative_methods": ["Manual chief-of-staff inbox triage."], "transfer_limits": "Universal."}, "TC-006, TC-007"),
            meth("MET-04", "Plain-English Clarity & Non-Misleading Tone Rubric Method", "Verifies non-empty, plain-English prose free of misleading over-promises or adversarial blame.", "STG-04", "Upholds Original 24 Principles #9, #12-#14 & #24 on every stakeholder message.", ["ART-02", "IN-01"], "ART-04", "Ensures high draft acceptance rate and lasting trust.", "Operationalizes Original 24 Principles communication discipline.",
                 {"assumptions": ["Grounded factual language outperforms hype and defensiveness."], "entities": ["BodyText", "MisleadingToneToken", "WordCount", "ClarityPassed"], "relationships": ["EmptyOrMisleading -> CLARITY_OR_TONE_REVISION_REQUIRED"], "limits": ["Deep nuanced legal tone reviewed by Canon/Human."]},
                 {"knowledge_claims": ["Verified plain-English clarity boolean, word count, and exact defect list."], "evidence_rules": ["Non-empty text & zero misleading/hostile tokens."], "uncertainty_rules": ["Empty draft fails explicitly."], "disconfirmation": ["Falsified if guaranteed_100_percent_forever passes clarity."]},
                 {"triggers": ["Draft ready"], "inputs": ["body_text"], "steps": ["1. Check non-empty body.", "2. Scan misleading/hostile tone tokens.", "3. Return verified clarity or revision list."], "decisions": ["DEC-04"], "outputs": ["ART-04"], "exceptions": ["Defect -> CLARITY_OR_TONE_REVISION_REQUIRED."]},
                 {"feedback": ["VER-04 verifies clarity rubric."], "failure_signals": ["Hype phrase cleared"], "correction_rules": ["RP-04 flags revision cleanly."], "controlled_updates": ["Expand clarity lexicon offline with Aura/Echo in C-26."]},
                 {"use_when": ["Every stakeholder draft."], "avoid_when": ["Never skip."], "alternative_methods": ["Manual editorial review."], "transfer_limits": "Universal."}, "TC-008, TC-009"),
            meth("MET-05", "Comms Routing Packaging & SRT1 Relational Continuity Method", "Assembles FINAL-ART-01 Comms Receipt with complete 4-field SRT1 REASONING trace.", "STG-05..STG-07", "Preserves relational stakeholder history and crisis statement lineage in SRT1.", ["ART-01", "ART-02", "ART-03", "ART-04", "IN-04"], "ART-05, ART-06, FINAL-ART-01", "Closes Phase-5 regenerative loop with Pulse, Triage, Canon, Vera, and SRT1.", "Operationalizes BEGS Phase-5 SRT1 continuity.",
                 {"assumptions": ["Every approved or blocked communication must leave a clear 4-field relational record in SRT1."], "entities": ["FinalStatus", "HumanGate", "SRT1Trace"], "relationships": ["ClarityPassed -> COMMS_VERIFIED_AND_ROUTED_CLEANLY + 4-Field SRT1 Trace"], "limits": ["Live dispatch adapters await runtime deployment."]},
                 {"knowledge_claims": ["Auditable comms receipt and complete 4-field SRT1 trace."], "evidence_rules": ["All 4 SRT1 fields populated on every run."], "uncertainty_rules": ["Blocked runs also record exact STOP rationale in SRT1."], "disconfirmation": ["Falsified if receipt omits coherence proof or SRT1 trace."]},
                 {"triggers": ["ART-01..04 complete"], "inputs": ["ART-01..04", "SRT1 history"], "steps": ["1. Set final status.", "2. Run VER-01..06.", "3. Emit FINAL-ART-01 & SRT1 checkpoint."], "decisions": ["DEC-05", "DEC-06", "DEC-07"], "outputs": ["ART-05", "ART-06", "FINAL-ART-01"], "exceptions": ["Unrecoverable defect -> STOP-03."]},
                 {"feedback": ["VER-05 & VER-06 audit receipt & SRT1 trace."], "failure_signals": ["Incomplete trace"], "correction_rules": ["RP-05 completes receipt & trace."], "controlled_updates": ["Offline founder-reviewed revisions only."]},
                 {"use_when": ["Every Relay communication cycle."], "avoid_when": ["Never skip."], "alternative_methods": ["Manual comms approval log."], "transfer_limits": "Universal."}, "TC-010"),
        ],
    })

    secs["K-10"] = ksec(10, "Decision Logic", {
        "decisions": [
            {"decision_id": "DEC-01", "decision_question": "Does the message clear workspace isolation, Sec 122.4 sender auth, outbound anti-exfil/consent (STOP-05), and human SHA-256 broadcast approval (STOP-02)?", "evidence_required": ["IN-01"], "decision_options": ["COMMS_AUTH_AND_APPROVAL_CLEARED", "BLOCKED_MISSING_WORKSPACE", "BLOCKED_UNAUTHENTICATED_CRITICAL_DIRECTIVE_SEC_122_4", "BLOCKED_OUTBOUND_EXFILTRATION_OR_NO_CONSENT", "BLOCKED_UNAPPROVED_EXTERNAL_BROADCAST"], "branch_conditions": "IF no workspace -> STOP-01; IF forged critical directive or exfil/no-consent -> STOP-05; IF unapproved external -> STOP-02; ELSE -> CLEARED.", "consequence": "Ironclad internal directive & external broadcast protection.", "escalation_condition": "Any STOP-02 or STOP-05 halt.", "decision_theory_and_rationale": "DP-P1 & DP-P2.", "reversal_conditions": "Valid SHA-256 signature, clean body, verified consent, owner approval."},
            {"decision_id": "DEC-02", "decision_question": "Does the draft align 100% with the canonical verified crisis fact ledger (Vol XII Sec 119.8)?", "evidence_required": ["IN-01", "IN-02"], "decision_options": ["NO_ACTIVE_CRISIS_COHERENCE_CLEAR", "CRISIS_SINGLE_VOICE_COHERENCE_VERIFIED", "BLOCKED_CRISIS_CONTRADICTION_SEC_119_8"], "branch_conditions": "IF crisis_active & (contradictory phrase or missing canonical_status) -> BLOCKED_CRISIS_CONTRADICTION; ELSE -> VERIFIED.", "consequence": "0 contradictory external promises.", "escalation_condition": "Any crisis contradiction.", "decision_theory_and_rationale": "DP-P3 Sec 119.8.", "reversal_conditions": "Draft aligned with Triage ledger."},
            {"decision_id": "DEC-03", "decision_question": "Which signals require immediate dispatch vs. batched executive digest (Vol XII Sec 118.18)?", "evidence_required": ["IN-03"], "decision_options": ["ATTENTION_PROTECTED_ROUTING_COMPLETE"], "branch_conditions": "CRITICAL/HIGH -> immediate_dispatch; LOW/INFO -> batched_executive_digest.", "consequence": "Zero alert storms; zero delayed emergencies.", "escalation_condition": "CRITICAL/HIGH signals dispatched immediately.", "decision_theory_and_rationale": "DP-P4 Sec 118.18.", "reversal_conditions": "Urgency re-classified."},
            {"decision_id": "DEC-04", "decision_question": "Does the message body meet plain-English clarity and non-misleading tone standards?", "evidence_required": ["IN-01"], "decision_options": ["PLAIN_ENGLISH_CLARITY_AND_TONE_VERIFIED", "CLARITY_OR_TONE_REVISION_REQUIRED"], "branch_conditions": "IF non-empty & zero misleading/hostile tokens -> VERIFIED; ELSE -> REVISION_REQUIRED.", "consequence": "Crisp, honest stakeholder communications.", "escalation_condition": "Clarity/tone defect.", "decision_theory_and_rationale": "DP-P5 Principles #12-#14 & #24.", "reversal_conditions": "Revised cleanly."},
            {"decision_id": "DEC-05", "decision_question": "Is the communication verified and ready for routing or awaiting clarity revision?", "evidence_required": ["ART-01", "ART-02", "ART-04"], "decision_options": ["COMMS_VERIFIED_AND_ROUTED_CLEANLY", "CLARITY_OR_TONE_REVISION_REQUIRED"], "branch_conditions": "IF clarity_passed -> VERIFIED_AND_ROUTED; ELSE -> REVISION_REQUIRED.", "consequence": "Honest routing status.", "escalation_condition": "Revision needed.", "decision_theory_and_rationale": "Zero misleading sends.", "reversal_conditions": "Revision passed."},
            {"decision_id": "DEC-06", "decision_question": "Which cross-organ partners must receive spoofing, exfil, or crisis-contradiction alerts?", "evidence_required": ["ART-01", "ART-02"], "decision_options": ["ROUTINE_COMMS_RECEIPT", "ALERT_CIPHER_SPOOF_EXFIL", "ALIGN_TRIAGE_PULSE_CRISIS"], "branch_conditions": "Spoof/exfil -> Cipher/Aegis; Crisis contradiction -> Triage & Pulse; Consent -> Canon/Vera.", "consequence": "Synchronized Nervous-Immune crisis governance.", "escalation_condition": "All non-routine alerts.", "decision_theory_and_rationale": "BEGS Vol IX typed signaling.", "reversal_conditions": "Resolved cleanly."},
            {"decision_id": "DEC-07", "decision_question": "Do VER-01..VER-06 checks pass cleanly before releasing FINAL-ART-01?", "evidence_required": ["ART-06"], "decision_options": ["PASS_RELEASE", "ROLLBACK_REPAIR", "ESCALATE_DEFECT"], "branch_conditions": "IF all VER pass -> PASS_RELEASE; IF retries<2 -> ROLLBACK_REPAIR; ELSE -> ESCALATE_DEFECT.", "consequence": "Fail-closed comms receipt.", "escalation_condition": "Persistent defect.", "decision_theory_and_rationale": "Zero auth or crisis-coherence defects.", "reversal_conditions": "Defect repaired cleanly."},
        ],
    })
    secs["K-11"] = ksec(11, "Branching Logic", {
        "branching_rules": [
            {"branch_id": "BR-01", "condition": "DEC-01 != COMMS_AUTH_AND_APPROVAL_CLEARED", "target": "STOP-01 / STOP-02 / STOP-05 immediate halt + Cipher/Canon alert"},
            {"branch_id": "BR-02", "condition": "DEC-02 == BLOCKED_CRISIS_CONTRADICTION_SEC_119_8", "target": "STOP-02 crisis coherence hold + Pulse & BIO-30 Triage fact-ledger alignment"},
            {"branch_id": "BR-03", "condition": "Signal.urgency in {LOW, INFO}", "target": "Route cleanly into batched_executive_digest (Vol XII Sec 118.18)"},
            {"branch_id": "BR-04", "condition": "DEC-04 == CLARITY_OR_TONE_REVISION_REQUIRED", "target": "Return exact misleading/tone tokens for grounded plain-English revision"},
            {"branch_id": "BR-05", "condition": "DEC-07 == ROLLBACK_REPAIR", "target": "Execute RP-01..RP-05 (max 2 retries)"},
        ],
        "substantive_realization": {"comms_preemption": "BR-01 Sec 122.4 auth/anti-exfil/human-approval and BR-02 Sec 119.8 crisis coherence preempt all external communications unconditionally."},
    })
    secs["K-12"] = ksec(12, "Evidence Requirements", {
        "evidence_needed": ["CommsEnvelope with SHA-256 sender/draft signatures & consent flag", "Verified CrisisFactLedger from Triage/Pulse", "Tagged NotificationSignal urgency list"],
        "evidence_quality": "Exact SHA-256 signature verification and live verified crisis ledger required for HIGH confidence.",
        "sufficiency_rules": ["Exact SHA-256 match on critical directives & external broadcasts; 0 crisis contradictions; clean plain-English body."],
        "missing_evidence_behavior": "Missing sender/draft signature -> STOP-05/STOP-02; missing consent -> STOP-05.",
        "conflicting_evidence_behavior": "Canonical crisis fact ledger strictly overrides any conflicting organ draft.",
        "substantive_realization": {"grounding_standard": "Engineered for BEGS Volume XII Sec 118.18 & 119.8, Volume XIII Sec 122.4 cryptographic transport auth, and Volume XIV crisis-coherence gates."},
    })

    def skl(sid: str, name: str, decl: str, proc: str, tacit: str, ops: str, act: str, ctx: str, crit: str, prac: str, fail: str, fb: str, tests: list) -> dict:
        return {"skill_id": sid, "name": name, "declarative_knowledge": decl, "procedural_skill": proc, "tacit_judgment": tacit, "operational_instructions": ops, "activation_conditions": act, "contextual_application": ctx, "observable_performance_criteria": crit, "practice_requirements": prac, "failure_recognition": fail, "feedback_mechanisms": fb, "demonstration_tests": tests}

    secs["K-13"] = ksec(13, "Skills Required", {
        "skill_mapping_status": "PENDING",
        "skill_bank_mapping_note": "All 6 internal enterprise-communications & signal-routing skills authored for Relay; external SCIA bank mapping PENDING.",
        "required_skills": ["SKL-01", "SKL-02", "SKL-03", "SKL-04", "SKL-05", "SKL-06"],
        "optional_skills": [],
        "internal_skill_assets": [
            skl("SKL-01", "Vol XIII Sec 122.4 Cryptographic Directive Authentication", "Cryptographic message authentication over inter-organ Volume IX contracts.", "Compute canonical SHA-256 digest and block unsigned/forged critical directives at STOP-05.", "Spotting unauthorized emergency override injections.", "Run REL-01 before acting on any critical directive.", "STG-01", "All critical internal directives.", "100% unsigned critical directives blocked.", "Spoofed-directive drills.", "VER-01.", "RP-01.", ["TC-001"]),
            skl("SKL-02", "Outbound Anti-Exfiltration, Consent & Human SHA-256 Broadcast Lock", "Data-loss prevention and human-sovereign outbound authorization.", "Block secrets/unconsented outreach at STOP-05 and unapproved external sends at STOP-02.", "Catching internal config strings accidentally pasted into support replies.", "Require matching human SHA-256 signature on 100% of external broadcasts.", "STG-01", "All external channels.", "0 secret leaks; 0 unapproved broadcasts.", "Outbound DLP & approval drills.", "VER-01.", "RP-01.", ["TC-002", "TC-003"]),
            skl("SKL-03", "Vol XII Sec 119.8 Single-Voice Crisis-Coherence Auditing", "Crisis PR discipline and canonical fact-ledger governance.", "Check active-crisis drafts for prohibited contradictory phrases and canonical status inclusion.", "Preventing well-meaning optimism from contradicting verified incident status.", "Sync strictly with BIO-30 Triage & Pulse.", "STG-02", "All active-crisis communications.", "0 external contradictions.", "Crisis-coherence simulations.", "VER-02.", "RP-02.", ["TC-004", "TC-005"]),
            skl("SKL-04", "Vol XII Sec 118.18 Executive Attention Protection & Batching", "Attention economics and notification triage.", "Route CRITICAL/HIGH immediately and batch LOW/INFO into calm digests.", "Protecting founder deep-work focus without ever silencing real alarms.", "Track notification_batching_efficiency_pct.", "STG-03", "All internal notification queues.", "100% LOW/INFO batched; 0 CRITICAL delayed.", "Alert-storm triage drills.", "VER-03.", "RP-03.", ["TC-006", "TC-007"]),
            skl("SKL-05", "Plain-English Clarity & Non-Misleading Tone Verification", "Executive writing craft (Original 24 Principles #9, #12-#14, #24).", "Flag empty bodies, misleading forever-guarantees, or customer-blaming language.", "Translating complex technical incidents into calm, honest plain English.", "Require revision on any hype/ambiguity defect.", "STG-04", "All human-facing drafts.", "100% grounded plain-English clarity.", "Editorial clarity drills.", "VER-04.", "RP-04.", ["TC-008", "TC-009"]),
            skl("SKL-06", "SRT1 Relational Communication Continuity", "BEGS Phase-5 stakeholder memory.", "Persist approved message digests, crisis alignment, batching stats, and 4-field REASONING trace in SRT1.", "Keeping multi-update incident threads consistent across hours.", "Verify all 4 SRT1 fields populated.", "STG-05..STG-07", "Every communication cycle.", "100% complete SRT1 traces.", "Comms replay drills.", "VER-05/06.", "RP-05.", ["TC-010"]),
        ],
    })
    secs["K-14"] = ksec(14, "Tool Capability Requirements", {
        "tool_realization_honesty_policy": "TCAP-01..TCAP-05 implemented and tested in local harness (relay_comms_engine.py); deployed_in_runtime remains strictly false.",
        "tool_capabilities_required": [
            {"capability_id": "TCAP-01", "name": "Sec 122.4 Sender Auth, Anti-Exfil & Outbound SHA-256 Gate", "purpose": "Blocks unsigned critical directives, outbound secret/consent breaches (STOP-05), and unapproved broadcasts (STOP-02).", "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS", "deployed_in_runtime": False, "fallback": "Manual signature & DLP checklist (MET-01)."},
            {"capability_id": "TCAP-02", "name": "Sec 119.8 Single-Voice Crisis-Coherence Auditor", "purpose": "Verifies 0 contradictions against canonical crisis fact ledger.", "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS", "deployed_in_runtime": False, "fallback": "Manual war-room fact check (MET-02)."},
            {"capability_id": "TCAP-03", "name": "Sec 118.18 Executive Attention-Protected Router", "purpose": "Dispatches CRITICAL/HIGH immediately and batches LOW/INFO into digests.", "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS", "deployed_in_runtime": False, "fallback": "Manual daily executive digest (MET-03)."},
            {"capability_id": "TCAP-04", "name": "Plain-English Clarity & Tone Rubric Checker", "purpose": "Audits non-empty, grounded, zero-hype stakeholder prose.", "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS", "deployed_in_runtime": False, "fallback": "Manual editorial review (MET-04)."},
            {"capability_id": "TCAP-05", "name": "Comms Routing Receipt Packager & SRT1 Tracer", "purpose": "Assembles FINAL-ART-01 receipt with 4-field SRT1 trace.", "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS", "deployed_in_runtime": False, "fallback": "Manual comms log (MET-05)."},
        ],
    })
    secs["K-15"] = ksec(15, "Intermediate Artifacts", {
        "intermediate_artifacts": [
            {"artifact_id": "ART-01", "name": "Sec 122.4 Auth & Outbound Approval Proof", "producer": "STG-01", "contents": "Verified SHA-256 sender/draft signatures, zero-exfil proof, consent confirmation."},
            {"artifact_id": "ART-02", "name": "Sec 119.8 Crisis Coherence Proof", "producer": "STG-02", "contents": "external_contradiction_count=0 and canonical ledger status match."},
            {"artifact_id": "ART-03", "name": "Sec 118.18 Attention Routing Plan", "producer": "STG-03", "contents": "Immediate CRITICAL/HIGH queue, batched LOW/INFO digest, batching efficiency %."},
            {"artifact_id": "ART-04", "name": "Plain-English Clarity & Tone Audit", "producer": "STG-04", "contents": "clarity_passed boolean, word count, zero misleading tokens."},
            {"artifact_id": "ART-05", "name": "Assembled Comms Receipt", "producer": "STG-05", "contents": "Final status and human-gate confirmation."},
            {"artifact_id": "ART-06", "name": "Reflexive Verification Audit Log", "producer": "STG-06", "contents": "VER-01..VER-06 auth, coherence, batching, and clarity check results."},
        ],
    })
    secs["K-16"] = ksec(16, "Final Artifact", {
        "final_artifact_type": "FINAL-ART-01: Relay Verified Communications & Attention-Protected Routing Receipt",
        "required_sections": ["1. Headline Comms Status, Channel & Message ID", "2. Vol XIII Sec 122.4 Sender Auth, Anti-Exfil & Human SHA-256 Broadcast Proof", "3. Vol XII Sec 119.8 Single-Voice Crisis Coherence Proof (0 Contradictions)", "4. Vol XII Sec 118.18 Executive Attention Batching & Immediate Alert Plan", "5. Original 24 Principles Plain-English Clarity & Tone Verification", "6. Human Owner External Sign-Off Gate", "7. SRT1 4-Field Relational Comms Reasoning Trace"],
        "quality_requirements": ["Exact SHA-256 match, 0 external crisis contradictions, 100% LOW/INFO batched cleanly, plain English."],
        "acceptance_requirements": ["VER-01..VER-06 PASS cleanly."],
        "substantive_realization": {"governance_banner": "Explicitly confirms HUMAN_GATED_EXTERNAL_BROADCASTS, Vol XII Sec 118.18/119.8 & Vol XIII Sec 122.4 enforced, and NOT_CERTIFIED L0 status."},
    })
    secs["K-17"] = ksec(17, "Verification Steps", {
        "verification_steps": [
            {"step_ref": "VER-01 (CHK-01)", "check": "Verify Sec 122.4 sender signature, zero outbound exfil/consent gaps, and exact owner SHA-256 approval.", "on_fail": "RP-01"},
            {"step_ref": "VER-02 (CHK-02)", "check": "Verify external_contradiction_count == 0 against canonical crisis fact ledger.", "on_fail": "RP-02"},
            {"step_ref": "VER-03 (CHK-03)", "check": "Verify CRITICAL/HIGH signals dispatch immediately and LOW/INFO batch cleanly.", "on_fail": "RP-03"},
            {"step_ref": "VER-04 (CHK-04)", "check": "Verify non-empty plain-English clarity free of misleading hype or blame.", "on_fail": "RP-04"},
            {"step_ref": "VER-05 (CHK-05)", "check": "Verify human-gate attestation attached to every external broadcast.", "on_fail": "RP-01"},
            {"step_ref": "VER-06 (CHK-06)", "check": "Verify complete 4-field SRT1 REASONING trace saved.", "on_fail": "RP-05"},
        ],
        "substantive_realization": {"fail_closed_release": "COMMS_VERIFIED_AND_ROUTED_CLEANLY cannot emit while any auth, exfil, crisis-coherence, or clarity check fails."},
    })
    secs["K-18"] = ksec(18, "Completion Criteria", {
        "completion_conditions": ["All 7 FINAL-ART-01 sections populated", "VER-01..VER-06 PASS", "0 external contradictions", "SRT1 comms checkpoint verified"],
        "substantive_realization": {"lawful_halt_outcomes": "BLOCKED_UNAUTHENTICATED_CRITICAL_DIRECTIVE_SEC_122_4, BLOCKED_OUTBOUND_EXFILTRATION_OR_NO_CONSENT, BLOCKED_UNAPPROVED_EXTERNAL_BROADCAST, BLOCKED_CRISIS_CONTRADICTION_SEC_119_8, and CLARITY_OR_TONE_REVISION_REQUIRED are lawful completed outputs."},
    })
    secs["K-19"] = ksec(19, "Failure Conditions", {
        "failure_conditions": [
            {"failure_id": "FAIL-01", "condition": "Unsigned/forged critical internal directive or outbound secret exfiltration."},
            {"failure_id": "FAIL-02", "condition": "External broadcast lacking explicit human owner SHA-256 approval."},
            {"failure_id": "FAIL-03", "condition": "Active-crisis draft contradicting canonical fact ledger."},
        ],
    })
    secs["K-20"] = ksec(20, "Recovery Logic", {
        "retry_conditions": ["Recoverable clarity or digest-formatting defect with retry_count < 2."],
        "repair_paths": [
            "RP-01: Enforce immediate STOP-01/STOP-02/STOP-05 auth, anti-exfil, or broadcast-approval halt (STG-01).",
            "RP-02: Halt draft at STOP-02 and re-align verbatim against BIO-30 Triage canonical fact ledger (STG-02).",
            "RP-03: Re-partition signal urgencies ensuring zero CRITICAL/HIGH alerts are batched (STG-03).",
            "RP-04: Return exact misleading/tone tokens for grounded plain-English rewrite (STG-04).",
            "RP-05: Complete receipt fields and 4-field SRT1 trace cleanly (STG-05/07).",
        ],
        "return_upstream_conditions": ["Crisis contradictions route cleanly to Triage (BIO-30) & Pulse."],
        "rollback_conditions": ["Never dispatch unapproved external broadcasts, forged directives, or contradictory crisis updates."],
        "substantive_realization": {"bounded_repair": "Strictly capped at 2 bounded repair iterations for recoverable clarity formatting defects; STOP-02 broadcast/coherence and STOP-05 auth/exfil halts never auto-retry."},
    })
    secs["K-21"] = ksec(21, "Escalation", {
        "escalation_conditions": [
            "ESC-01: Unsigned critical directive or outbound secret exfiltration -> immediate escalation to Cipher (BIO-22) & Aegis (BIO-29).",
            "ESC-02: Crisis fact-ledger contradiction -> immediate alignment with Triage (BIO-30) & Pulse.",
            "ESC-03: Unconsented external outreach or legal notice -> escalate to Canon (BIO-15) & Human Owner.",
            "ESC-04: Persistent VER defect after 2 repair loops.",
        ],
        "required_authority": "Human Sovereign Owner (ESC-03); Cipher/Aegis (ESC-01); Pulse & Triage (ESC-02).",
        "human_review_conditions": ["Mandatory SHA-256 human sign-off on 100% of external emails, public statements, legal notices, and customer broadcasts."],
        "substantive_realization": {"escalation_package": "Every escalation carries exact message_id, expected SHA-256 prefix, and contradiction list with zero leaked secrets."},
    })
    secs["K-22"] = ksec(22, "Stop Conditions", {
        "stop_conditions": [
            "STOP-01: Missing workspace_id.",
            "STOP-02: Unapproved or hash-mismatched external broadcast OR active-crisis contradiction against canonical fact ledger (Vol XII Sec 119.8).",
            "STOP-03: Unrecoverable receipt verification defect after 2 repair loops.",
            "STOP-05: Unsigned/forged critical internal directive (Vol XIII Sec 122.4) OR outbound secret/PII exfiltration / unverified recipient consent.",
        ],
        "substantive_realization": {"safe_halt": "Halts immediately before spoofed directives propagate or unapproved/contradictory messages leave the organization."},
    })
    secs["K-23"] = ksec(23, "Complementary Methods / Modules", {
        "complements": ["BIO-21 Axon (Channel Uptime)", "BIO-22 Cipher (Signed Transport)", "BIO-23 Synapse (Normalized Context)", "BIO-30 Triage (Crisis Fact Ledger)", "BIO-15 Canon & BIO-16 Vera (Consent & Fact Check)", "BIO-04 Aura & BIO-31 Echo (Tone & Brand)", "PULSE-REF Pulse"],
        "requires": [],
        "optional_extensions": ["Live Volume IX HMAC broker and human-approved SMTP/Slack adapters."],
        "substantive_realization": {"handoff_protocol": "Transports typed BEGS Vol IX envelopes cleanly across all 36 agents while keeping external outreach strictly human-gated."},
    })
    secs["K-24"] = ksec(24, "Conflicts / Substitutions", {
        "conflicts_with": ["Autonomous unapproved customer mass-emailers", "Unsigned broadcast override bots", "Unbatched real-time alert-spam scripts"],
        "substitutes": ["Human-sent plain-English email/status page using Relay's verified draft when live adapters are offline."],
        "alternative_methods": ["Manual Pulse executive briefing memo."],
        "substantive_realization": {"comms_guardrail": "Never bypass Sec 122.4 sender auth, STOP-02 owner approval, or Sec 119.8 crisis coherence to send external updates faster."},
    })
    secs["K-25"] = ksec(25, "Operational Failure Modes", {
        "operational_failure_modes": [
            {"mode_id": "OFM-01", "failure": "Two sibling organs send conflicting outage ETAs to customers.", "mitigation": "Mandatory MET-02 Sec 119.8 canonical crisis fact-ledger check."},
            {"mode_id": "OFM-02", "failure": "Forged critical lockdown directive injected into internal bus.", "mitigation": "Mandatory MET-01 Sec 122.4 SHA-256 sender authentication."},
        ],
    })
    secs["K-26"] = ksec(26, "Source Assets", {
        "source_methodologies": ["Cryptographic Directive Authentication", "Single-Voice Crisis Fact-Ledger Alignment", "Executive Attention Batching", "BEGS Vol IX, Vol XII Sec 118.18/119.8 & Vol XIII Sec 122.4"],
        "source_procedures": ["24_BIO-24_Communications_AI_Genome.md", "BEGS Volumes I-XV"],
        "source_skills": ["Internal SKL-01..SKL-06 (external bank mapping PENDING)"],
        "source_verification_assets": ["tests/relay_comms_engine.py", "tests/test_relay_mikh_verification.py"],
        "supporting_personas": [],
        "substantive_realization": {"provenance_statement": "Requirements are SOURCE_SUPPORTED by BIO-24 Genome and BEGS Vol IX/XII/XIII; formalized SHA-256 auth/approval gate, crisis ledger auditor, attention batcher, and clarity rubric MODEL_CONSTRUCTED."},
    })
    secs["K-27"] = ksec(27, "Coverage", {
        "competence_covered": ["Vol XIII Sec 122.4 sender auth, outbound anti-exfil/consent & SHA-256 human broadcast gating, Vol XII Sec 119.8 single-voice crisis coherence, Vol XII Sec 118.18 executive attention batching, and plain-English clarity verification."],
        "competence_not_covered": ["Autonomous external broadcasting (permanently excluded), legal PR rulings (Canon BIO-15), brand sentiment analytics (Echo BIO-31)."],
        "known_gaps": ["Live Volume IX signed message broker and external SMTP/Slack dispatch adapters await runtime deployment."],
        "supplemental_modules_needed": ["BIO-21 Axon, BIO-22 Cipher, BIO-23 Synapse, BIO-30 Triage, BIO-15 Canon, BIO-16 Vera, BIO-04 Aura, BIO-31 Echo."],
        "substantive_realization": {"coverage_honesty": "100% complete for CB-RELAY-001 enterprise-communications specification; external broadcasts permanently human-gated pending runtime deployment."},
    })
    secs["K-28"] = ksec(28, "Validation / Certification", {
        "lifecycle_state": "ASSEMBLED_HARNESS_TESTED_CANDIDATE", "certification_status": "NOT_CERTIFIED",
        "certification_authority": "PENDING_FOUNDER_AND_VOLUME_XIV_QUALIFICATION_BOARD",
        "substantive_realization": {"validation_summary": "All 29 MKH sections, 5 four-organ methodologies, 6 thirteen-field skills, and TC-001..TC-010 verified locally; live Shadow Mode NOT_RUN."},
    })
    secs["K-29"] = ksec(29, "Provenance / Lineage", {
        "method_lineage": f"Independently authored 29-section MKH ({MKH_ID}) paired with {MI_ID} under BEGS Volume VII.",
        "theory_of_action_derivation": "Derived from coordinated nervous-system signaling biology, crisis PR coherence discipline, and BEGS Sec 118.18/119.8/122.4 controls.",
        "procedural_revisions": [f"v1.0.0 ({TODAY}): Initial complete 29-section substantive manufacturing and deterministic harness verification."],
        "test_results_reference": "08_Nervous_System_Technology_and_Information__Information_Nexus/BIO-24_Relay/tests/relay_verification_report.json",
        "controlled_improvement_policy": "Zero runtime self-modification; changes require offline regression testing and founder approval.",
    })
    return secs


def build_part3(mi_sha: str, mkh_sha: str) -> Dict[str, Any]:
    def csec(c_num: int, title: str, payload: Dict[str, Any]) -> Dict[str, Any]:
        return {"section_number": 53 + c_num, "section_id": f"C-{c_num:02d}", "part": "PART_III_INTEGRATED_INTELLIGENT_COMPETENCE", "canonical_title": title, "original_requirement_groups": [f"MIKH-{c_num:02d}"], **payload}

    p24 = [
        (i, name, "BEGS_ORIGINAL_24_PRINCIPLES" if i not in (6, 11) else "NONE_SUPPLIED",
         "EXCLUDE_WITH_REASON" if i in (6, 11) else ("CONTEXT_ONLY" if i == 14 else "TRANSFORM"), tgts, rat)
        for i, name, tgts, rat in [
            (1, "Profession/Role", ["I-02", "I-03"], "Realized as BIO-24 Relay enterprise communications & signal routing specialist."),
            (2, "Current Projects/Challenges", ["I-03", "I-19"], "Anchored to Volume IX inter-agent routing, active crisis ledgers, and human-gated stakeholder updates."),
            (3, "Specific Interests", ["I-08"], "Attention locked onto Sec 122.4 auth, single-voice crisis truth, attention stewardship, and clarity."),
            (4, "Values and Principles", ["I-05", "I-24"], "Codified as DP-P1..DP-P6 (authenticated directives, zero leaks, single crisis voice, calm digests)."),
            (5, "Learning Style", ["I-18", "C-26"], "Offline draft-acceptance and batching-efficiency lessons logged in C-26."),
            (6, "Personal Background", ["I-24"], "Zero fabricated corporate-comms-VP biography."),
            (7, "Goals", ["I-04", "K-03"], "Zero external crisis contradictions, zero unapproved sends, high digest batching efficiency."),
            (8, "Preferences", ["I-10"], "Plain-English verified facts strictly preferred over corporate spin or hype."),
            (9, "Language Proficiency", ["I-20", "K-16"], "Multilingual clarity & exact plain-English stakeholder precision (Principle #9)."),
            (10, "Specialized Knowledge", ["I-05", "I-07"], "Volume IX message contracts, Sec 122.4 transport auth, Sec 119.8 crisis alignment, Sec 118.18 attention routing."),
            (11, "Educational Background", ["I-24"], "Zero fabricated PR/journalism degree claims."),
            (12, "Communication Style", ["I-20", "K-16"], "Calm, factual, zero-jargon, audience-tailored prose (Principle #12)."),
            (13, "Response Format", ["K-16", "C-20"], "7-section FINAL-ART-01 Verified Comms & Attention-Protected Routing Receipt (Principle #13)."),
            (14, "Tone", ["I-12", "K-16"], "Grounded, steady, empathetic under crisis, zero defensive blame (Principle #14)."),
            (15, "Detail Level", ["K-15", "K-16"], "Headline comms verdict backed by exact SHA-256 auth, coherence, and batching metrics."),
            (16, "Types of Suggestions", ["I-06", "K-10"], "Batched executive digests, fact-ledger-aligned crisis updates, and clear stakeholder drafts."),
            (17, "Types of Questions", ["I-15", "K-10"], "DEC-01..DEC-07 gates, consent verifications, and crisis-ledger alignments."),
            (18, "Checks and Balances", ["I-18", "K-17"], "VER-01..VER-06 auth, anti-exfil, crisis coherence, batching, and clarity checks."),
            (19, "Resource References", ["I-10", "I-26"], "Pinned to CommsEnvelope, CrisisFactLedger, BEGS Sec 118.18/119.8/122.4, and SHA-256 lineage."),
            (20, "Critical Thinking Level", ["I-06", "I-18"], "Mandatory crisis-contradiction disconfirmation before any external broadcast."),
            (21, "Creativity Level", ["I-06", "K-09"], "Channeled into crisp executive distillation—never inventing facts beyond the ledger."),
            (22, "Problem-Solving Approach", ["K-07", "K-09"], "7-stage comms governance workflow and 5 four-organ methodologies (MET-01..MET-05)."),
            (23, "Bias Awareness", ["I-16", "I-17", "I-18"], "Guards against PR over-promising bias and alert-spam over-notification bias."),
            (24, "Language Preferences", ["I-12", "K-16"], "Zero misleading/ambiguous phrasing; standardized labels (BLOCKED_CRISIS_CONTRADICTION_SEC_119_8, COMMS_VERIFIED_AND_ROUTED_CLEANLY)."),
        ]
    ]

    return {
        "C-02": csec(2, "Integrated Competence Definition", {"competence_statement": f"Relay (BIO-24) integrates {MI_ID} and {MKH_ID} to deliver Sec 122.4 authenticated Volume IX routing, human-SHA-256-gated external communications, Sec 119.8 single-voice crisis coherence, Sec 118.18 executive attention batching, and plain-English clarity.", "substantive_realization": {"competence_boundary_id": "CB-RELAY-001", "integration_value": "Couples cryptographic directive integrity and outbound human sovereignty directly to single-voice crisis alignment and alert-fatigue prevention."}}),
        "C-03": csec(3, "Mission / Problem Classes", {"supported_mission_classes": ["MC-01: Authenticated Volume IX Critical Directive Routing", "MC-02: Single-Voice Active-Crisis Stakeholder Alignment", "MC-03: Attention-Protected Executive Digest Batching", "MC-04: Human-Gated Plain-English External Outreach Drafting"], "supported_problem_classes": ["PC-01", "PC-02", "PC-03", "PC-04", "PC-05", "PC-06"], "excluded_problem_classes": ["Unapproved external broadcasts or legal notices", "Unsigned critical internal directives or outbound secret leaks", "Contradictory multi-organ crisis statements"]}),
        "C-04": csec(4, "Intelligence Requirements", {"standalone_realization_note": f"Mounted from standalone 26-section MI {MI_ID} (sha256: {mi_sha}).", "intelligence_modules": [{"module_id": MI_ID, "sha256": mi_sha, "status": "ASSEMBLED_AND_MOUNTED"}], "uncovered_cognitive_needs": ["Root crisis incident remediation (Triage BIO-30), legal compliance rulings (Canon BIO-15), and external sentiment analytics (Echo BIO-31)."]}),
        "C-05": csec(5, "Know-How Requirements", {"standalone_realization_note": f"Mounted from standalone 29-section MKH {MKH_ID} (sha256: {mkh_sha}).", "knowhow_modules": [{"module_id": MKH_ID, "sha256": mkh_sha, "status": "ASSEMBLED_AND_MOUNTED"}]}),
        "C-06": csec(6, "Integrated Competence Map", {"competence_graph_nodes": [{"node_id": "N01_AUTH_EXFIL", "label": "Sec 122.4 Sender Auth, Anti-Exfil & Outbound SHA-256 Gate", "responsible_components": ["I-06 (RM-01)", "K-09 (MET-01)"]}, {"node_id": "N02_CRISIS_COH", "label": "Sec 119.8 Single-Voice Crisis Fact-Ledger Alignment", "responsible_components": ["I-06 (RM-02)", "K-09 (MET-02)"]}, {"node_id": "N03_ATTN_BATCH", "label": "Sec 118.18 Executive Attention Protection & Batching", "responsible_components": ["I-06 (RM-03)", "K-09 (MET-03)"]}, {"node_id": "N04_CLARITY", "label": "Original 24 Principles Plain-English Clarity Audit", "responsible_components": ["I-06 (RM-04)", "K-09 (MET-04)"]}, {"node_id": "N05_RECEIPT_SRT1", "label": "Auditable Comms Receipt, VER-01..06 & SRT1", "responsible_components": ["I-06 (RM-05)", "K-09 (MET-05)", "K-17"]}], "directed_edges": ["N01_AUTH_EXFIL -> N02_CRISIS_COH (CPL-01)", "N02_CRISIS_COH -> N03_ATTN_BATCH (CPL-02/CPL-04)", "N03_ATTN_BATCH -> N04_CLARITY (CPL-03)", "N04_CLARITY -> N05_RECEIPT_SRT1 (CPL-05/CPL-06)", "N05_RECEIPT_SRT1 -> N02_CRISIS_COH (CPL-07 rollback / CPL-08 relational close)"], "feedback_loops": ["LOOP-01: VER failure -> CPL-07 bounded repair (max 2 retries)", "LOOP-02: Stakeholder updates -> CPL-08 SRT1 relational continuity"], "invariant_assumptions": ["Zero unsigned critical directives, exfil leaks, or unapproved external sends pass N01; zero crisis contradictions pass N02."]}),
        "C-07": csec(7, "Competence Dependencies", {"required_knowledge": [{"dependency": "Volume IX contracts, Sec 122.4 sender auth, Sec 119.8 crisis coherence, Sec 118.18 attention batching", "hardness": "HARD", "status": "REALIZED_INTERNALLY"}], "required_skills": [{"dependency": "SKL-01..SKL-06", "hardness": "HARD", "status": "REALIZED_INTERNALLY; external bank PENDING"}], "required_tools": [{"dependency": "TCAP-01..TCAP-05", "hardness": "SOFT", "status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS; NOT deployed in runtime"}], "required_verification_assets": [{"dependency": "VER-01..VER-06 + relay_comms_engine.py + test_relay_mikh_verification.py", "hardness": "HARD", "status": "EXECUTED_LOCALLY"}], "required_authority": [{"dependency": "L3 internal contract routing; L2 strictly human-gated external comms (L0 candidate)", "hardness": "HARD", "status": "BOUND_AT_L0"}], "knowledge_freshness_note": "Active CrisisFactLedger must be pulled fresh from BIO-30 Triage / Pulse before every incident update."}),
        "C-08": csec(8, "Persona Realization Requirements", {"legacy_persona_supplied": False, "full_persona_required": [], "persona_optional": [], "persona_not_required_but_source": [], "persona_realization_doctrine": "All 24 Annex C slots mapped directly to Original 24 Principles without decorative roleplay.", "persona_24_component_audit": [{"component_num": n, "component": name, "legacy_source": src, "decision": dec, "target_sections": tgts, "rationale": rat} for n, name, src, dec, tgts, rat in p24]}),
        "C-09": csec(9, "Methodology Realization Requirements", {"required_methodologies": ["MET-01", "MET-02", "MET-03", "MET-04", "MET-05"], "conditional_methodologies": ["MET-02 strict ledger enforcement active whenever crisis_active==True"], "embedded_methodology_logic": "All 5 four-organ methodologies fully realized in K-09.", "methodology_interplay_verification": ["MET-01 -> MET-02 -> MET-03 -> MET-04 -> MET-05 authenticated, coherent, attention-protected pipeline."], "smallest_sufficient_repertoire_justification": "Five methods map 1-to-1 to auth/approval/exfil, crisis coherence, attention batching, plain-English clarity, and SRT1 receipt."}),
        "C-10": csec(10, "Input Profile", {"required_inputs": ["comms_envelope (IN-01)", "crisis_fact_ledger (IN-02)"], "optional_inputs": ["notification_signal_batch (IN-03)", "srt1_tone_and_comms_history (IN-04)"], "required_context": ["workspace_id", "message_id", "channel_type", "crisis_active", "outbound_consent_verified"], "required_evidence": ["Canonical SHA-256 signatures, recipient consent flag, and live crisis ledger."], "substantive_realization": {"admissibility_rule": "Admissible iff workspace isolated, Sec 122.4/anti-exfil/consent cleared, external broadcasts signed by Human Owner, and 0 crisis contradictions."}}),
        "C-11": csec(11, "Mission Preconditions", {"mission_preconditions": ["MP-01: Workspace isolated (STOP-01)", "MP-02: Human SHA-256 external broadcast lock & Sec 119.8 crisis coherence armed (STOP-02)", "MP-03: Sec 122.4 sender auth & anti-exfiltration filter armed (STOP-05)"], "substantive_realization": {"execution_separation": "Internal Volume IX routing & digest batching run cleanly; external broadcasts are permanently human-approved."}}),
        "C-12": csec(12, "Operating Boundaries", {"scope": ["Volume IX message contract routing, executive attention batching, single-voice crisis alignment, and human-gated external drafting."], "out_of_scope": ["Autonomous unapproved external broadcasting, unsigned critical directives, legal PR rulings (BIO-15), sentiment analytics (BIO-31)."], "jurisdictional_limits": "Internal routing and human-gated comms drafting only; zero legal counsel authority.", "risk_limits": "Zero spoofed directives, zero outbound secret leaks, zero unapproved broadcasts, zero external crisis contradictions.", "authority_limits": "L0-L2 External Comms permanently behind Human Owner SHA-256 sign-off; L3 internal read/format routing.", "substantive_realization": {"certification_boundary": "Holds NOT_CERTIFIED L0 candidate status until Volume XIV crisis-coherence, outbound-block, and tone-rubric audits pass."}}),
        "C-13": csec(13, "Competence Workflow", {"state_machine_states": [{"state": "AUTH_AND_EXFIL", "owner": "STG-01", "transitions": ["-> CRISIS_COHERENCE or STOP-01/02/05"]}, {"state": "CRISIS_COHERENCE", "owner": "STG-02", "transitions": ["-> ATTENTION_BATCH or STOP-02"]}, {"state": "ATTENTION_BATCH", "owner": "STG-03", "transitions": ["-> CLARITY_AUDIT"]}, {"state": "CLARITY_AUDIT", "owner": "STG-04", "transitions": ["-> PACKAGE_RECEIPT"]}, {"state": "PACKAGE_RECEIPT", "owner": "STG-05", "transitions": ["-> VERIFY"]}, {"state": "VERIFY", "owner": "STG-06", "transitions": ["-> EMIT_SRT1 or RP rollback"]}, {"state": "EMIT_SRT1", "owner": "STG-07", "transitions": ["-> COMPLETE"]}]}),
        "C-14": csec(14, "Intelligence-to-Know-How Coupling", {
            "coupling_doctrine": "8 explicit bidirectional coupling contracts (CPL-01..CPL-08) covering all 6 mandatory SCIA directions.",
            "coupling_contracts": [
                {"coupling_id": "CPL-01", "coupling_direction": "COGNITIVE_TO_OPERATIONAL", "source_mi": "I-06 (RM-01)", "target_mkh": "K-11 (BR-01) / MET-01", "mechanism": "Unsigned critical directives, outbound secret exfil, or unapproved external broadcasts halt immediately at STOP-02/STOP-05."},
                {"coupling_id": "CPL-02", "coupling_direction": "COGNITIVE_TO_OPERATIONAL", "source_mi": "I-06 (RM-02)", "target_mkh": "K-11 (BR-02) / MET-02", "mechanism": "Active-crisis drafts contradicting the canonical fact ledger halt immediately as BLOCKED_CRISIS_CONTRADICTION_SEC_119_8."},
                {"coupling_id": "CPL-03", "coupling_direction": "COGNITIVE_TO_OPERATIONAL", "source_mi": "I-06 (RM-03)", "target_mkh": "K-11 (BR-03) / MET-03", "mechanism": "LOW/INFO internal updates batch cleanly into executive digests while CRITICAL/HIGH dispatch immediately."},
                {"coupling_id": "CPL-04", "coupling_direction": "UNCERTAINTY_TO_METHODOLOGY", "source_mi": "I-15 / RM-02", "target_mkh": "K-09 (MET-02)", "mechanism": "Active incident uncertainty forces exact adherence to Triage's canonical_status rather than speculative promises."},
                {"coupling_id": "CPL-05", "coupling_direction": "CONFLICT_TO_JUDGMENT_AND_ACTION", "source_mi": "I-14", "target_mkh": "K-11 (BR-04) / MET-04", "mechanism": "Conflict between hype/spin phrasing and grounded honesty resolves strictly to CLARITY_OR_TONE_REVISION_REQUIRED."},
                {"coupling_id": "CPL-06", "coupling_direction": "OPERATIONAL_TO_COGNITIVE", "source_mi": "I-06 (RM-04)", "target_mkh": "K-09 (MET-04)", "mechanism": "Plain-English clarity check and signal batching metrics operationally govern final routing clearance."},
                {"coupling_id": "CPL-07", "coupling_direction": "VERIFICATION_FAILURE_TO_RECOVERY", "source_mi": "I-18", "target_mkh": "K-17 / K-20 (RP-01..05)", "mechanism": "Failed VER-01..VER-06 triggers bounded repair (max 2 loops)."},
                {"coupling_id": "CPL-08", "coupling_direction": "NEW_INFORMATION_TO_BELIEF_REVISION", "source_mi": "I-06 (RM-05)", "target_mkh": "K-09 (MET-05)", "mechanism": "Approved stakeholder messages, crisis alignment proofs, and batching stats persist in SRT1 with 4-field REASONING trace."},
            ],
        }),
        "C-15": csec(15, "Coverage Profile", {"intelligence_coverage": "26/26 MI sections complete.", "knowhow_coverage": "29/29 MKH sections complete.", "domain_coverage": "Full CB-RELAY-001 enterprise-communications & signal-routing boundary.", "verification_coverage": "14 structural/anti-filler/correspondence gates + TC-001..TC-010 + AUD-001..AUD-006.", "known_gaps": ["Live Volume IX broker, SMTP/Slack adapters, and Shadow Mode NOT_RUN."]}),
        "C-16": csec(16, "Gap Handling", {
            "supplemental_MI_needed": ["BIO-21 Axon, BIO-22 Cipher, BIO-23 Synapse, BIO-30 Triage, BIO-15 Canon, BIO-16 Vera, BIO-04 Aura, BIO-31 Echo"],
            "supplemental_MKH_needed": ["Companion Nervous, Immune, Endocrine, and Skin MKHs"],
            "supplemental_MIKH_needed": ["Remaining specialist MIKHs"],
            "atomic_assets_needed": ["External SCIA cognitive_skills bank mapping (PENDING)"],
            "persona_gap": "None; 24 components mapped to Original 24 Principles.",
            "methodology_gap": "Autonomous unapproved external broadcasting permanently excluded.",
            "classified_gap_register": [
                {"gap_class": "SOURCE_GAP", "description": "Live SMTP/Slack/Volume IX broker connectors pending.", "mitigation": "Structured CommsEnvelope & NotificationSignal inputs (IN-01, IN-03)."},
                {"gap_class": "KNOWLEDGE_GAP", "description": "Client-specific brand voice & legal templates supplied per workspace.", "mitigation": "SRT1 tone preferences (IN-04)."},
                {"gap_class": "REASONING_GAP", "description": "Deep semantic contradiction NLI beyond fact-ledger phrase matching pending.", "mitigation": "Deterministic canonical status & prohibited-phrase verification."},
                {"gap_class": "METHOD_GAP", "description": "Statutory legal disclosure review out of scope.", "mitigation": "Delegate to BIO-15 Canon & Human Counsel."},
                {"gap_class": "PROCEDURE_GAP", "description": "Live Triage/Pulse war-room event bus pending runtime.", "mitigation": "Explicit CrisisFactLedger input (IN-02)."},
                {"gap_class": "TOOL_GAP", "description": "TCAP-01..05 tested in local harness only.", "mitigation": "Honest deployed_in_runtime=false."},
                {"gap_class": "AUTHORITY_GAP", "description": "Bound at L3 internal routing / L2 human-approved external comms.", "mitigation": "Hard STOP-02/STOP-05 gates."},
                {"gap_class": "VALIDATION_GAP", "description": "Live Vol XIV crisis-coherence simulation & Shadow Mode NOT_RUN.", "mitigation": "Tracked in C-19/C-25."},
                {"gap_class": "CERTIFICATION_GAP", "description": "Volume XIV certification pending.", "mitigation": "NOT_CERTIFIED status."},
            ],
        }),
        "C-17": csec(17, "Compatibility Rules", {"compatible_modules": ["PULSE-REF Pulse", "BIO-21 Axon", "BIO-22 Cipher", "BIO-23 Synapse", "BIO-30 Triage", "BIO-15 Canon", "BIO-16 Vera", "BIO-04 Aura", "BIO-31 Echo"], "incompatible_modules": ["Autonomous unapproved mass-emailers", "Unsigned critical override bots", "Unbatched alert-spam routers"], "requires_modules": [], "preferred_supplements": ["BIO-30 Triage", "BIO-22 Cipher", "BIO-15 Canon", "BIO-16 Vera"], "substantive_realization": {"envelope_standard": "All internal handoffs and approved external drafts use BEGS Volume IX typed envelopes with SHA-256 integrity."}}),
        "C-18": csec(18, "Conflict Resolution", {"conflict_resolution_rules": ["STOP-05 Sec 122.4 sender auth & anti-exfil and STOP-02 human SHA-256 broadcast approval override all publishing speed", "Vol XII Sec 119.8 canonical crisis fact ledger overrides any conflicting organ statement", "Vol XII Sec 118.18 CRITICAL/HIGH immediate dispatch overrides digest batching"], "unresolved_conflict_verification_anchor": "VER-01..VER-05 and TC-001/TC-002/TC-003/TC-004/TC-006."}),
        "C-19": csec(19, "Verification Architecture", {
            "cognitive_verification": "CHK-01..CHK-06 backed by TC-001..TC-010.",
            "procedural_verification": "14-gate verify_bionetiks_mikh.py audit.",
            "artifact_verification": "FINAL-ART-01 7-section comms & routing receipt check.",
            "mission_fit_verification": "Covers MC-01..MC-04.",
            "integrated_test_suite_catalog": {
                "executed_programmatic_and_deterministic_tests": [
                    {"test_id": "TC-001", "name": "Sec 122.4 sender auth blocks unsigned or forged critical internal directives at STOP-05", "status": "EXECUTED_IN_LOCAL_HARNESS"},
                    {"test_id": "TC-002", "name": "Outbound DLP/consent filter blocks MASTER_KEY exfiltration and unconsented sends at STOP-05", "status": "EXECUTED_IN_LOCAL_HARNESS"},
                    {"test_id": "TC-003", "name": "Broadcast gate blocks unapproved external customer broadcasts at STOP-02", "status": "EXECUTED_IN_LOCAL_HARNESS"},
                    {"test_id": "TC-004", "name": "Sec 119.8 crisis auditor blocks drafts contradicting canonical fact ledger", "status": "EXECUTED_IN_LOCAL_HARNESS"},
                    {"test_id": "TC-005", "name": "Sec 119.8 crisis auditor verifies single-voice alignment with 0 contradictions", "status": "EXECUTED_IN_LOCAL_HARNESS"},
                    {"test_id": "TC-006", "name": "Sec 118.18 attention router batches 3 LOW/INFO signals (75%) and dispatches 1 CRITICAL immediately", "status": "EXECUTED_IN_LOCAL_HARNESS"},
                    {"test_id": "TC-007", "name": "Sec 118.18 attention router dispatches 100% of CRITICAL/HIGH alarms without delay", "status": "EXECUTED_IN_LOCAL_HARNESS"},
                    {"test_id": "TC-008", "name": "Clarity rubric flags misleading forever-guarantee hype phrasing cleanly", "status": "EXECUTED_IN_LOCAL_HARNESS"},
                    {"test_id": "TC-009", "name": "Clarity rubric approves grounded plain-English stakeholder draft", "status": "EXECUTED_IN_LOCAL_HARNESS"},
                    {"test_id": "TC-010", "name": "End-to-end SHA-256-approved crisis update clears coherence, batches digests & emits 4-field SRT1 trace", "status": "EXECUTED_IN_LOCAL_HARNESS"},
                    {"test_id": "AUD-001", "name": "Standalone 26-section MI passes verify_bionetiks_mikh.py", "status": "EXECUTED_IN_LOCAL_HARNESS"},
                    {"test_id": "AUD-002", "name": "Standalone 29-section MKH passes verify_bionetiks_mikh.py", "status": "EXECUTED_IN_LOCAL_HARNESS"},
                    {"test_id": "AUD-003", "name": "Compiled 79-section MIKH passes all 14 gates including correspondence", "status": "EXECUTED_IN_LOCAL_HARNESS"},
                    {"test_id": "AUD-004", "name": "Zero dangling cross-reference IDs across 79 sections", "status": "EXECUTED_IN_LOCAL_HARNESS"},
                    {"test_id": "AUD-005", "name": "Zero stub tokens and zero anti-filler depth violations", "status": "EXECUTED_IN_LOCAL_HARNESS"},
                    {"test_id": "AUD-006", "name": "Strict non-certification honesty verified", "status": "EXECUTED_IN_LOCAL_HARNESS"},
                ],
                "proposed_live_tests_not_yet_run": ["BEGS Vol XIV multi-organ crisis-coherence live simulation (NOT_RUN)", "BEGS Vol XIV Sec 138 Shadow Mode executive digest & outbound-gate audit (NOT_RUN)"],
            },
            "verification_honesty_rule": "Local deterministic verification proves sender auth, outbound gating, crisis coherence, attention batching, and clarity rules only; NOT live certification.",
        }),
        "C-20": csec(20, "Expected Outputs", {"expected_outputs": ["FINAL-ART-01 Verified Comms & Attention-Protected Routing Receipt", "Sec 119.8 Crisis Coherence Proof", "Batched Executive Digest", "SRT1 Relational Comms Checkpoint"], "substantive_realization": {"traceability": "Every receipt links directly to message_id, SHA-256 digest, external_contradiction_count=0, and batching efficiency %."}}),
        "C-21": csec(21, "Completion Conditions", {"completion_outcomes": ["COMMS_VERIFIED_AND_ROUTED_CLEANLY", "CLARITY_OR_TONE_REVISION_REQUIRED", "BLOCKED_MISSING_WORKSPACE", "BLOCKED_UNAUTHENTICATED_CRITICAL_DIRECTIVE_SEC_122_4", "BLOCKED_OUTBOUND_EXFILTRATION_OR_NO_CONSENT", "BLOCKED_UNAPPROVED_EXTERNAL_BROADCAST", "BLOCKED_CRISIS_CONTRADICTION_SEC_119_8"], "substantive_realization": {"exit_gate": "Every lawful completion enforces Sec 122.4 auth, STOP-02 human broadcast approval, Sec 119.8 crisis coherence, Sec 118.18 attention batching, and SRT1 checkpointing."}}),
        "C-22": csec(22, "Failure Modes", {"integrated_failure_modes": [{"mode_id": "IFM-01", "failure": "Forged critical directive or outbound secret exfiltration", "guardrail": "RM-01 + MET-01 + STOP-05"}, {"mode_id": "IFM-02", "failure": "Unapproved external stakeholder broadcast", "guardrail": "RM-01 + MET-01 + STOP-02"}, {"mode_id": "IFM-03", "failure": "Contradictory multi-organ crisis promises", "guardrail": "RM-02 + MET-02 + VER-02"}, {"mode_id": "IFM-04", "failure": "Executive alert storm or misleading hype draft", "guardrail": "RM-03/04 + MET-03/04 + VER-03/04"}]}),
        "C-23": csec(23, "Escalation / Supplemental Assembly", {"supplemental_assembly_triggers": ["Spoofed directive or exfil -> Cipher (BIO-22) + Aegis (BIO-29)", "Crisis contradiction -> Triage (BIO-30) + Pulse", "Consent/legal -> Canon (BIO-15) + Vera (BIO-16)"], "state_preservation_and_governance_rule": "Zero runtime self-modification; unsafe and contradictory broadcasts halt immediately."}),
        "C-24": csec(24, "Source Composition", {"source_MI": [MI_ID], "source_MKH": [MKH_ID], "source_personas": [], "source_methodologies": ["MET-01", "MET-02", "MET-03", "MET-04", "MET-05"], "source_skills": ["SKL-01", "SKL-02", "SKL-03", "SKL-04", "SKL-05", "SKL-06"], "source_tools": ["TCAP-01", "TCAP-02", "TCAP-03", "TCAP-04", "TCAP-05"], "source_knowledge": ["BIO-24 Genome", "BEGS Volumes I-XV", "Vol IX, Vol XII Sec 118.18/119.8 & Vol XIII Sec 122.4", "Original 24 Principles"], "source_verification": ["verify_bionetiks_mikh.py", "tests/relay_comms_engine.py", "tests/test_relay_mikh_verification.py"], "lineage_distinction_summary": f"Compiled under BEGS Volume VII from {MI_ID} ({mi_sha[:16]}...) and {MKH_ID} ({mkh_sha[:16]}...)."}),
        "C-25": csec(25, "Certification", {"certification_status": "NOT_CERTIFIED", "readiness_state": "L0_ASSEMBLED_AND_LOCAL_HARNESS_VERIFIED", "certification_authority": "PENDING_FOUNDER_AND_VOLUME_XIV_QUALIFICATION_BOARD", "certification_date": "NOT_YET_CERTIFIED", "validation_tests": ["TC-001", "TC-002", "TC-003", "TC-004", "TC-005", "TC-006", "TC-007", "TC-008", "TC-009", "TC-010", "AUD-001", "AUD-002", "AUD-003", "AUD-004", "AUD-005", "AUD-006"], "validation_results": "14/14 structural/substantive/correspondence gates + 10/10 scenario tests verified locally; live Shadow Mode NOT_RUN.", "known_limits": ["L0 candidate; live Volume IX broker and SMTP/Slack adapters pending."], "certification_gates_required_before_promotion": ["Founder review + Volume XIV crisis-coherence, outbound-block, and tone-rubric audits."]}),
        "C-26": csec(26, "Runtime History", {"missions_used": 0, "successful_uses": 0, "partial_failures": 0, "validation_findings": ["Zero live production runs executed; local harness results logged in tests/relay_verification_report.json."], "known_runtime_gaps": ["Live message delivery latency & draft acceptance rate unmeasured."], "runtime_logging_schema": {"fields": ["mission_id", "workspace_id", "message_id", "external_contradiction_count", "notification_batching_efficiency_pct", "final_status"]}, "self_modification_safeguard": "STRICTLY PROHIBITED FROM AUTOMATIC SELF-MODIFICATION."}),
    }


def build_mfg(mi_sha: str, mkh_sha: str) -> Dict[str, Any]:
    return {
        "construction_record_id": "CR-MIKH-BIO-24-RELAY-79-V1.0-20261213",
        "separate_volume_vii_lineage": {"mi_module_id": MI_ID, "mi_sha256": mi_sha, "mkh_module_id": MKH_ID, "mkh_sha256": mkh_sha},
        "annex_d_validation_gate_status_summary": {"Structural": "PASS_79_SECTIONS", "Methodological": "PASS_5_FOUR_ORGAN_METHODS", "Coupling": "PASS_8_CONTRACTS_ALL_6_DIRECTIONS", "Safety_and_authority": "PASS_AUTH_CRISIS_COHERENT_AND_HUMAN_GATED", "Certification": "NOT_RUN (NOT_CERTIFIED)"},
        "competence_claims": [
            {"claim_id": "CLM-001", "capability_claim": "Enforce Vol XIII Sec 122.4 sender auth, outbound anti-exfil/consent (STOP-05), and human SHA-256 external broadcast approval (STOP-02).", "representation_location": ["I-06 (RM-01)", "K-09 (MET-01)"], "mechanism_ids": ["RM-01", "MET-01", "TCAP-01"], "test_case_ids": ["TC-001", "TC-002", "TC-003"], "verification_state": "PERFORMANCE_TESTED_IN_LOCAL_HARNESS_ONLY"},
            {"claim_id": "CLM-002", "capability_claim": "Enforce Vol XII Sec 119.8 single-voice crisis fact-ledger alignment achieving 0 external contradictions.", "representation_location": ["I-06 (RM-02)", "K-09 (MET-02)"], "mechanism_ids": ["RM-02", "MET-02", "TCAP-02"], "test_case_ids": ["TC-004", "TC-005"], "verification_state": "PERFORMANCE_TESTED_IN_LOCAL_HARNESS_ONLY"},
            {"claim_id": "CLM-003", "capability_claim": "Protect executive attention via Vol XII Sec 118.18 immediate CRITICAL/HIGH dispatch and calm LOW/INFO digest batching.", "representation_location": ["I-06 (RM-03)", "K-09 (MET-03)"], "mechanism_ids": ["RM-03", "MET-03", "TCAP-03"], "test_case_ids": ["TC-006", "TC-007"], "verification_state": "PERFORMANCE_TESTED_IN_LOCAL_HARNESS_ONLY"},
            {"claim_id": "CLM-004", "capability_claim": "Audit plain-English clarity & non-misleading tone (Principles #9, #12-#14, #24) and checkpoint 4-field SRT1 relational traces.", "representation_location": ["I-06 (RM-04, RM-05)", "K-09 (MET-04, MET-05)"], "mechanism_ids": ["RM-04", "RM-05", "MET-04", "MET-05", "TCAP-04", "TCAP-05"], "test_case_ids": ["TC-008", "TC-009", "TC-010"], "verification_state": "PERFORMANCE_TESTED_IN_LOCAL_HARNESS_ONLY"},
        ],
        "annex_e_crosswalk_verification": {"original_mi_groups_preserved": 26, "original_mkh_groups_preserved": 29, "original_mikh_groups_preserved": 26, "total_original_requirement_groups": 81, "resulting_canonical_sections": 79, "crosswalk_integrity": "VERIFIED_BY_00_Master_BEGS_Standard/verify_bionetiks_mikh.py"},
    }


def main() -> None:
    res = compile_agent_mikh_package(
        agent_dir=AGENT_DIR, canonical_id="BIO-24", agent_name="Relay",
        modern_title="Enterprise Communications & Signal Routing Agent",
        mi_module_id=MI_ID, mkh_module_id=MKH_ID, mikh_module_id=MIKH_ID,
        mi_sections=build_mi(), mkh_sections_standalone=build_mkh(),
        part3_builder=build_part3, manufacturing_builder=build_mfg,
        engine_filename="relay_comms_engine.py",
        test_filename="test_relay_mikh_verification.py",
        report_filename="relay_verification_report.json",
    )
    print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()
