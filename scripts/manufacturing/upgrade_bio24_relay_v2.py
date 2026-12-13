#!/usr/bin/env python3
"""Strict V2.0 Canonical Parity Upgrade Script for BIO-24 Relay
(Enterprise Communications & Signal Routing Agent — Information Nexus /
Organ System 7: The Nervous System — Technology and Information).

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
    r"\08_Nervous_System_Technology_and_Information__Information_Nexus\BIO-24_Relay"
)


def transform_bio24_relay_to_v2(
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
            "mental_model_name": "MM-01: Cryptographic Directive Integrity (Sec 122.4)",
            "purpose": (
                "Prevent spoofed, replayed, or tampered internal control signals from hijacking Bionetiks "
                "organs by requiring every high-privilege internal directive on the Volume IX message bus "
                "to carry a verified canonical SHA-256 sender signature bound to workspace, sender organ, "
                "recipient group, and exact message payload."
            ),
            "trigger_conditions": (
                "Activated unconditionally at STG-01 (STP-01) whenever an incoming CommsEnvelope declares "
                "channel_type in {critical_directive, crisis_lockdown, executive_override} or attempts to "
                "invoke cross-organ state transitions across Pulse, ProtectorWatch, or the 36 biological agents."
            ),
            "how_it_frames_the_problem": (
                "Frames internal nervous-system command signaling not as implicitly trusted intra-network "
                "text, but as an authenticated action-potential pathway governed by BEGS Volume XIII Section "
                "122.4. Just as biological synapses discriminate authorized neural impulses from aberrant "
                "crosstalk, Relay treats any critical_directive, crisis_lockdown, or executive_override "
                "lacking an exact SHA-256 match over 'workspace_id|sender_organ|recipient_group|body_text' "
                "as an active spoofing intrusion rather than a benign transport glitch."
            ),
            "interpretive_value": (
                "Eliminates lateral-movement command injection across the 36-agent organism: even if a "
                "compromised connector, prompt-injected document, or misconfigured script emits 'Enter Safe "
                "Mode immediately' claiming to be PULSE-REF, deterministic digest recomputation exposes the "
                "forgery instantly before a single sibling organ alters its operating posture."
            ),
            "limitations": (
                "Canonical SHA-256 payload digest verification confirms structural integrity and binding "
                "inside the deterministic local harness, but live production non-repudiation and key "
                "rotation require asymmetric/HMAC transport signing coordinated with Cipher (BIO-22) and "
                "live Volume IX broker key management (tracked as TOOL_GAP in C-16)."
            ),
            "assumptions": (
                "Every legitimate critical internal directive originates from an authorized governing "
                "executive (such as Pulse, Information Nexus, or CrisisControllers) capable of computing "
                "or signing the canonical envelope digest inside an isolated workspace_id, and zero "
                "emergency haste ever justifies acting on an unauthenticated lockdown command."
            ),
            "representational_structure": (
                "Deterministic tuple binding CanonicalInput = (workspace_id.strip(), sender_organ.strip().lower(), "
                "recipient_group.strip().lower(), body_text.strip()) -> expected_sha256 = SHA-256(pipe-joined "
                "canonical string) compared in constant-policy exact equality against sender_signature_sha256."
            ),
            "causal_inferential_use": (
                "Drives RM-01 and DEC-01 fail-closed gating: any missing, truncated, whitespace-mutated, or "
                "mismatched sender_signature_sha256 on a CRITICAL_INTERNAL_TYPES envelope immediately halts "
                "execution at STOP-05 (BLOCKED_UNAUTHENTICATED_CRITICAL_DIRECTIVE_SEC_122_4), blocks all "
                "downstream routing, and triggers ESC-01 security escalation to Cipher (BIO-22) and Aegis (BIO-29)."
            ),
            "applicability_tests": (
                "Check whether channel_type belongs to CRITICAL_INTERNAL_TYPES and whether workspace_id is "
                "non-empty; recompute expected_sha256 independently from the raw envelope fields and verify "
                "strict lowercase hex equality against sender_signature_sha256."
            ),
            "rival_models": [
                "Implicit perimeter trust assuming any internal message arriving on the workspace bus is "
                "authentic (rejected under BEGS Vol XIII Sec 122.4 because compromised connectors or "
                "prompt-injection taint can forge internal sender headers).",
                "Soft-warning authentication that logs signature mismatches while still propagating the "
                "directive to avoid latency (rejected because a single spoofed lockdown halts operations).",
            ],
            "falsification_disconfirmation": (
                "Model fails immediately if TC-001 or VER-01 permits any critical_directive, crisis_lockdown, "
                "or executive_override with an empty, forged, or altered body signature to receive "
                "COMMS_AUTH_AND_APPROVAL_CLEARED; triggers immediate RP-01 halt and ESC-01 security audit."
            ),
            "update_rules": (
                "Never weaken fail-closed STOP-05 rejection at runtime; migration from canonical SHA-256 "
                "harness verification to full HMAC-SHA256 / Ed25519 rotating organ keys must occur offline "
                "jointly with Cipher (BIO-22) under C-25 certification gates and C-26 regression testing."
            ),
        },
        {
            "mental_model_name": "MM-02: Human-Sovereign Outbound Broadcast Lock (STOP-02)",
            "purpose": (
                "Guarantee that zero external emails, public statements, legal notices, press releases, or "
                "customer broadcasts ever leave the organization without passing both outbound anti-exfiltration "
                "and recipient-consent screening (STOP-05) and exact human-owner SHA-256 cryptographic "
                "approval bound to the immutable final draft text (STOP-02)."
            ),
            "trigger_conditions": (
                "Activated unconditionally at STG-01 (STP-02) for every CommsEnvelope whose channel_type "
                "belongs to EXTERNAL_CHANNEL_TYPES ({external_email, public_statement, legal_notice, "
                "customer_broadcast, press_release}), regardless of urgency or upstream organ requester."
            ),
            "how_it_frames_the_problem": (
                "Frames the boundary between internal organizational deliberation and external public "
                "transmission as an irreversible semi-permeable membrane with asymmetric risk: once an "
                "external email, legal notice, or customer broadcast crosses the wire, secrets cannot be "
                "un-leaked and unauthorized contractual promises cannot be recalled. Therefore, Relay models "
                "outbound communication as a dual-lock vault: Lock 1 (STOP-05 DLP & Consent Firewall) strips "
                "any credential, PII, or unconsented recipient; Lock 2 (STOP-02 Human Cryptographic Seal) "
                "requires both human_owner_approved == True AND approved_draft_sha256 == computed SHA-256 "
                "of the exact draft, preventing post-approval silent edits."
            ),
            "interpretive_value": (
                "Prevents both overt autonomous-send overreach and subtle 'bait-and-switch' draft drift "
                "where an agent modifies an owner-approved text by even one character after review. Also "
                "catches accidental operational credential pasting (MASTER_KEY, API_KEY, SSN, database_dump) "
                "before it reaches external partners or regulators."
            ),
            "limitations": (
                "Pattern-based anti-exfiltration scanning in the deterministic local harness catches known "
                "secret/PII markers (EXFIL_PATTERNS) and boolean consent flags, but novel obfuscated or "
                "encoded secrets (e.g., base64 blobs) and nuanced statutory disclosure compliance require "
                "co-verification with Cipher (BIO-22), Canon (BIO-15), Vera (BIO-16), and the Human Owner."
            ),
            "assumptions": (
                "External communication authority resides permanently with the Human Sovereign Owner "
                "(Relay autonomy ceiling strictly L2 draft-propose human-gated), recipient consent must "
                "be positively verified (never assumed by silence), and any draft modification after human "
                "review invalidates the prior SHA-256 approval hash."
            ),
            "representational_structure": (
                "Ordered two-gate predicate over ExternalEnvelope: Gate_DLP = (EXFIL_PATTERNS_matched == [] "
                "AND outbound_consent_verified == True) -> else STOP-05; Gate_Human = (human_owner_approved "
                "== True AND approved_draft_sha256.lower() == expected_sha256.lower()) -> else STOP-02."
            ),
            "causal_inferential_use": (
                "Governs RM-01, DEC-01, and BR-01: evaluates DLP/consent strictly before human approval "
                "so even an accidentally owner-approved draft containing MASTER_KEY= or lacking recipient "
                "consent halts cleanly at STOP-05, while clean drafts lacking exact owner SHA-256 approval "
                "halt cleanly at STOP-02 with expected_draft_sha256 exposed for human sign-off."
            ),
            "applicability_tests": (
                "Verify channel_type in EXTERNAL_CHANNEL_TYPES; scan lowercased body_text against every "
                "EXFIL_PATTERNS token; verify outbound_consent_verified is boolean True; recompute "
                "expected_sha256 and confirm both human_owner_approved is True and approved_draft_sha256 matches."
            ),
            "rival_models": [
                "Auto-send external customer updates after a countdown timer if the human owner does not "
                "object (rejected permanently because silence is not cryptographic consent and violates "
                "BIO-24 Genome explicit domain boundaries).",
                "Approval-by-boolean flag alone without binding a SHA-256 digest of the draft text "
                "(rejected because post-approval edits or template substitutions could alter the sent message).",
            ],
            "falsification_disconfirmation": (
                "Model is falsified if TC-002 permits MASTER_KEY= or outbound_consent_verified=False on "
                "external_email, or if TC-003 permits human_owner_approved=False or mismatched "
                "approved_draft_sha256 on customer_broadcast; triggers RP-01 and ESC-01/ESC-03."
            ),
            "update_rules": (
                "Never relax STOP-02 human sovereignty or STOP-05 DLP/consent rules at runtime; expand "
                "EXFIL_PATTERNS (e.g., cloud provider token prefixes, regional privacy identifiers) offline "
                "with Cipher (BIO-22) and Canon (BIO-15) via C-26 regression updates."
            ),
        },
        {
            "mental_model_name": "MM-03: Single-Voice Crisis Ledger Lock (Sec 119.8)",
            "purpose": (
                "Maintain strict external_contradiction_count == 0 during active operational, security, or "
                "reputational incidents by binding every outbound and cross-organ crisis communication "
                "exclusively to one canonical verified CrisisFactLedger stewarded by BIO-30 Triage and Pulse."
            ),
            "trigger_conditions": (
                "Activated at STG-02 (STP-03, STP-04) on every communication check, with strict fail-closed "
                "enforcement engaged whenever CrisisFactLedger.crisis_active == True."
            ),
            "how_it_frames_the_problem": (
                "Frames active crisis communication under BEGS Volume XII Section 119.8 as a distributed "
                "consistency problem across 36 specialized organs. During an outage or breach, optimistic "
                "customer-success drafts, defensive sales emails, or stale status updates naturally diverge "
                "from live engineering reality. Rather than allowing each organ to author independent status "
                "claims, Relay treats the CrisisFactLedger (canonical_status, canonical_eta, and "
                "prohibited_contradictory_phrases) as the single authoritative source of truth that every "
                "active-incident draft must explicitly reflect and never contradict."
            ),
            "interpretive_value": (
                "Stops reputational and legal self-sabotage during high-pressure incidents: prevents one "
                "channel from proclaiming 'all systems 100% restored with zero downtime' while Triage's "
                "verified ledger states 'investigating partial latency' with a 2-hour ETA. Protects "
                "stakeholder trust, SLA honesty, and regulatory defensibility."
            ),
            "limitations": (
                "Deterministic phrase-matching and canonical_status inclusion catches explicit contradictions "
                "and omissions reliably, but subtle indirect paraphrased contradictions (e.g., implying "
                "recovery through euphemism) require semantic audit or live human/Triage review, and "
                "accuracy depends on BIO-30 Triage and Pulse keeping the CrisisFactLedger freshly updated."
            ),
            "assumptions": (
                "During an active incident (crisis_active == True), factual unity across all external "
                "channels strictly outweighs localized speed or optimistic framing, and BIO-30 Triage "
                "paired with Pulse and BIO-16 Vera owns the canonical incident facts."
            ),
            "representational_structure": (
                "Structured CrisisFactLedger {crisis_active: bool, canonical_status: str, canonical_eta: str, "
                "prohibited_contradictory_phrases: List[str]} audited against lowercased body_text to yield "
                "contradictions[] list and integer external_contradiction_count (target strictly 0)."
            ),
            "causal_inferential_use": (
                "Drives RM-02, DEC-02, and BR-02: if crisis_active is False, clears cleanly as "
                "NO_ACTIVE_CRISIS_COHERENCE_CLEAR; if crisis_active is True and ANY prohibited phrase "
                "appears OR canonical_status is omitted from body_text, halts immediately at STOP-02 as "
                "BLOCKED_CRISIS_CONTRADICTION_SEC_119_8 and escalates via ESC-02 to Triage (BIO-30) and Pulse."
            ),
            "applicability_tests": (
                "Confirm CrisisFactLedger freshness and crisis_active state; verify every entry in "
                "prohibited_contradictory_phrases is absent from lowercased body_text and non-empty "
                "canonical_status appears verbatim within body_text."
            ),
            "rival_models": [
                "Decentralized per-organ customer updates where support, engineering, and sales draft "
                "independent outage emails (rejected under BEGS Vol XII Sec 119.8 due to inevitable "
                "contradictory ETAs and legal liability).",
                "Post-publication crisis reconciliation that corrects contradictory emails with follow-up "
                "apologies after sending (rejected because initial contradictions permanently erode trust).",
            ],
            "falsification_disconfirmation": (
                "Model is falsified if TC-004 clears 'all systems 100% restored' while ledger states "
                "'investigating partial latency', or if TC-005 falsely blocks a draft that cleanly states "
                "the canonical_status and avoids all prohibited phrases; triggers RP-02 and ESC-02."
            ),
            "update_rules": (
                "Keep external_contradiction_count == 0 invariant immutable; refine crisis-update templates, "
                "prohibited-phrase lexicons, and future semantic NLI contradiction scorers offline in C-26 "
                "after post-mortem incident reviews with Triage (BIO-30) and Echo (BIO-31)."
            ),
        },
        {
            "mental_model_name": "MM-04: Executive Attention Stewardship (Sec 118.18)",
            "purpose": (
                "Protect human executive cognition from alert fatigue and context-switching collapse across "
                "36 active biological agents by dispatching CRITICAL and HIGH alarms immediately while "
                "batching non-urgent LOW and INFO notifications into calm, structured executive digests."
            ),
            "trigger_conditions": (
                "Activated at STG-03 (STP-05, STP-06) whenever internal NotificationSignal batches from "
                "sibling organs are queued for executive delivery, daily/weekly briefings, or operational "
                "status routing."
            ),
            "how_it_frames_the_problem": (
                "Frames human executive attention under BEGS Volume XII Section 118.18 as a scarce, finite "
                "biological resource analogous to sensory gating in the human thalamus. When 36 autonomous "
                "agents send unthrottled real-time pings for routine backup checksums or minor SaaS seat "
                "optimizations alongside active intrusion probes, executives experience habituation and "
                "miss genuine emergencies. Relay partitions every signal stream cleanly into two priority "
                "tracks — zero-latency interrupt (CRITICAL/HIGH) versus calm asynchronous digest (LOW/INFO) "
                "— and quantifies noise reduction via notification_batching_efficiency_pct."
            ),
            "interpretive_value": (
                "Eliminates organizational alert storms while preserving 100% real-time responsiveness for "
                "security breaches (Aegis BIO-29), active outages (Triage BIO-30), and runway warnings "
                "(VeinFlow BIO-18). Makes executive attention protection empirically measurable."
            ),
            "limitations": (
                "Urgency partitioning depends on honest upstream urgency classification by sibling organs; "
                "if an upstream organ chronically inflates routine INFO updates to HIGH/CRITICAL ('urgency "
                "inflation'), real-time noise can creep back in until audited offline via C-26 telemetry."
            ),
            "assumptions": (
                "CRITICAL and HIGH signals represent time-sensitive risk or decision thresholds requiring "
                "immediate awareness, whereas LOW and INFO updates lose zero operational value when "
                "consolidated into scheduled digests, and an empty batch cleanly reports 100.0% efficiency "
                "without division-by-zero."
            ),
            "representational_structure": (
                "Deterministic partition over List[NotificationSignal(signal_id, source_organ, urgency, "
                "summary)] -> {immediate_dispatch: [CRITICAL|HIGH], batched_executive_digest: [LOW|INFO], "
                "immediate_dispatch_count, batched_digest_count, notification_batching_efficiency_pct = "
                "round(batched / total * 100.0, 2) if total > 0 else 100.0}."
            ),
            "causal_inferential_use": (
                "Drives RM-03, DEC-03, and BR-03: guarantees 0 CRITICAL/HIGH signals are ever delayed into "
                "a digest (even when 100% of a batch is urgent, as in TC-007) while 100% of LOW/INFO "
                "signals batch cleanly (yielding 75.0% efficiency on 1 CRITICAL + 3 LOW/INFO in TC-006)."
            ),
            "applicability_tests": (
                "Inspect each NotificationSignal urgency tag (normalized uppercase); verify strict partition "
                "conservation (immediate_dispatch_count + batched_digest_count == total_signals), confirm "
                "zero CRITICAL/HIGH items appear in batched_executive_digest, and check efficiency math."
            ),
            "rival_models": [
                "Flat FIFO push-notification delivery forwarding every organ event in real time (rejected "
                "under Vol XII Sec 118.18 because it destroys executive focus and induces alarm blindness).",
                "Blanket quiet-hours suppression that queues ALL alerts including CRITICAL outages until "
                "morning (rejected because delaying active intrusion or outage alerts causes severe damage).",
            ],
            "falsification_disconfirmation": (
                "Model is falsified if TC-006 fails to route 1 CRITICAL immediately and batch 3 LOW/INFO at "
                "75.0% efficiency, or if TC-007 suppresses or batches any CRITICAL/HIGH signal; triggers "
                "VER-03 failure and RP-03 urgency-partition repair."
            ),
            "update_rules": (
                "Never delay CRITICAL or HIGH alarms; calibrate digest delivery cadence, per-organ urgency "
                "inflation audits, and executive quiet-window preferences offline in C-26 and SRT1."
            ),
        },
        {
            "mental_model_name": "MM-05: Grounded Plain-English Craft (Principles #9, #12-#14, #24)",
            "purpose": (
                "Ensure every human-facing internal brief and external stakeholder draft communicates "
                "verified reality in crisp, plain, jargon-free language — stripping misleading over-promises, "
                "defensive customer-blaming tone, and unverified rumor before release."
            ),
            "trigger_conditions": (
                "Activated at STG-04 (STP-07, STP-08) on every message body after authentication and crisis "
                "coherence checks clear, prior to final receipt packaging and human sign-off."
            ),
            "how_it_frames_the_problem": (
                "Frames organizational prose under Original 24 Principles #9 (multilingual clarity), "
                "#12-#14 (communication style, crisp format, grounded tone), and #24 (zero misleading or "
                "ambiguous phrasing) as a trust-preservation discipline rather than marketing theater. "
                "Unbounded guarantees ('guaranteed_100_percent_forever', 'zero_chance_of_failure', "
                "'risk_free_promise'), unverified rumors, or hostile 'blame_customer' phrasing create "
                "avoidable legal exposure and alienate stakeholders, whereas plain factual statements earn "
                "high human draft-acceptance rates."
            ),
            "interpretive_value": (
                "Raises human owner draft acceptance rate by catching PR hyperbole, empty drafts, and "
                "defensive wording deterministically before the owner even opens the approval queue, "
                "harmonizing Relay's voice with Aura (BIO-04) and Echo (BIO-31)."
            ),
            "limitations": (
                "Deterministic lexical token auditing (MISLEADING_OR_TONE_DEFECT_TOKENS) catches explicit "
                "hype, rumor, and blame defects with zero false negatives on known patterns, but nuanced "
                "cultural subtext, cross-language idiomatic tone, and legal phrasing still require Aura "
                "(BIO-04), Canon (BIO-15), and Human Owner review."
            ),
            "assumptions": (
                "Every legitimate stakeholder communication can be expressed clearly in plain, verifiable "
                "language without absolutist 'forever' promises or defensive blame, and an empty message "
                "body is never a valid publishable communication."
            ),
            "representational_structure": (
                "Audit function over trimmed body_text -> {status: PLAIN_ENGLISH_CLARITY_AND_TONE_VERIFIED "
                "| CLARITY_OR_TONE_REVISION_REQUIRED, clarity_passed: bool, word_count: int, issues: "
                "List[str]} scanning against non-emptiness and MISLEADING_OR_TONE_DEFECT_TOKENS."
            ),
            "causal_inferential_use": (
                "Drives RM-04, DEC-04, DEC-05, and BR-04: any empty body or matched defect token forces "
                "clarity_passed == False and downgrades final_status strictly to "
                "CLARITY_OR_TONE_REVISION_REQUIRED with exact offending tokens returned for grounded rewrite."
            ),
            "applicability_tests": (
                "Verify body_text is non-empty after whitespace strip; scan lowercased body_text against "
                "MISLEADING_OR_TONE_DEFECT_TOKENS; confirm clean prose yields clarity_passed == True and "
                "positive word_count."
            ),
            "rival_models": [
                "Persuasive-copy hype optimization prioritizing click-through enthusiasm and sweeping "
                "absolutist SLAs over factual accuracy (rejected under Original 24 Principle #24).",
                "Unedited raw engineering stack-trace dumps sent directly to non-technical stakeholders "
                "(rejected under Original 24 Principles #9 and #12)."
            ],
            "falsification_disconfirmation": (
                "Model is falsified if TC-008 clears 'guaranteed_100_percent_forever' or if TC-009 falsely "
                "rejects a grounded factual statement ('We verified your archive import and attached the "
                "exact coverage report'); triggers VER-04 failure and RP-04 revision loop."
            ),
            "update_rules": (
                "Maintain zero-misleading-phrasing invariant strictly; expand defect token sets and "
                "multilingual clarity rubrics offline in C-26 jointly with Aura (BIO-04) and Echo (BIO-31)."
            ),
        },
    ]

    # =========================================================================
    # 2. I-09.diagnostic_patterns — all 11 canonical fields per pattern (DP-01..DP-05)
    # =========================================================================
    mi_secs["I-09"]["diagnostic_patterns"] = [
        {
            "pattern_id": "DP-01",
            "pattern": "Spoofed or Unauthenticated Critical Internal Directive (Vol XIII Sec 122.4 Breach)",
            "signals": [
                "CommsEnvelope declares channel_type in {critical_directive, crisis_lockdown, executive_override}.",
                "sender_signature_sha256 is None, empty string, whitespace-only, or fails exact lowercase equality against compute_message_sha256(workspace_id, sender_organ, recipient_group, body_text).",
                "Directive attempts high-impact system state change (e.g., 'Enter Safe Mode immediately') claiming a privileged sender_organ such as PULSE-REF or ProtectorWatch.",
            ],
            "likely_meaning": (
                "An unauthorized actor, compromised integration connector, or prompt-injected payload is "
                "attempting to spoof a governing executive command on the Volume IX bus, OR a legitimate "
                "upstream sender experienced payload corruption/key desynchronization before transmission."
            ),
            "mechanism_of_formation": (
                "Arises when an unauthenticated script injects a synthetic envelope into the messaging queue, "
                "when a man-in-the-middle/middleware rewrites body_text after signing (breaking the SHA-256 "
                "binding), or when an upstream organ omits Sec 122.4 signing during hasty incident execution."
            ),
            "prevalence_base_rate": (
                "Rare under normal authenticated organ operations (< 0.1% of internal bus traffic), but "
                "high-consequence during active security intrusion probes or misconfigured automation rollouts."
            ),
            "alternative_explanations": [
                "Benign whitespace normalization bug or character-encoding mutation between sender serialization "
                "and Relay intake causing a legitimate sender's SHA-256 digest to mismatch.",
                "Upstream organ misclassified a routine informational update as critical_directive instead of "
                "internal_digest.",
            ],
            "discriminatory_evidence": (
                "Recompute expected_sha256 from canonical fields, compare expected_signature_prefix against "
                "sender audit logs with Cipher (BIO-22) and Axon (BIO-21), and inspect whether the claimed "
                "sender_organ (e.g., PULSE-REF) actually issued a matching directive ID in its outbox."
            ),
            "counterexamples": (
                "A non-critical channel_type such as internal_digest arriving without sender_signature_sha256 "
                "is NOT a DP-01 breach because Vol XIII Sec 122.4 mandatory directive signing applies "
                "specifically to CRITICAL_INTERNAL_TYPES."
            ),
            "false_positive_risk": (
                "LOW — exact deterministic comparison over trimmed canonical fields prevents false triggers "
                "on valid signed directives; even benign serialization bugs SHOULD fail closed until repaired."
            ),
            "verification_required": (
                "Mandatory immediate STOP-05 halt (BLOCKED_UNAUTHENTICATED_CRITICAL_DIRECTIVE_SEC_122_4), "
                "VER-01 audit confirmation, ESC-01 alert to Cipher (BIO-22) & Aegis (BIO-29), verified by TC-001."
            ),
        },
        {
            "pattern_id": "DP-02",
            "pattern": "Outbound Secret/PII Exfiltration or Unconsented External Outreach (STOP-05 Firewall Trigger)",
            "signals": [
                "CommsEnvelope declares channel_type in {external_email, public_statement, legal_notice, customer_broadcast, press_release}.",
                "Lowercased body_text contains one or more EXFIL_PATTERNS tokens (master_key=, api_key=, admin_password=, ssn:, database_dump, internal_only_confidential, raw_client_secrets, private_encryption_key).",
                "OR outbound_consent_verified is False for an external recipient group.",
            ],
            "likely_meaning": (
                "An external draft either embeds sensitive credentials, internal confidential dumps, or raw "
                "PII that would cause an irreversible data breach upon transmission, OR targets external "
                "recipients lacking verified legal/marketing communication consent."
            ),
            "mechanism_of_formation": (
                "Forms when an engineer or upstream agent copies raw diagnostic/config context directly into "
                "a partner reply, when an adversarial prompt tries to exfiltrate secrets via outbound email, "
                "or when a stakeholder outreach list has not been cleared through BIO-15 Canon consent checks."
            ),
            "prevalence_base_rate": (
                "Moderate risk (~2-5% of unscreened technical support and partner drafts during debugging "
                "or rapid outreach campaigns); elevated during adversarial prompt-injection attempts."
            ),
            "alternative_explanations": [
                "An educational or security-documentation draft intentionally referencing a synthetic example "
                "string like 'api_key=' to instruct a customer on configuration syntax.",
                "Recipient consent was already captured verbally or in an external CRM, but the boolean "
                "outbound_consent_verified attestation flag was not synced prior to drafting.",
            ],
            "discriminatory_evidence": (
                "Inspect matched_evidence list emitted by REL-01 (exact matched EXFIL_PATTERNS tokens and/or "
                "'outbound_consent_unverified'), cross-check payload against Vault/Cipher secret inventories "
                "(BIO-22), and verify opt-in/contractual consent records with Canon (BIO-15) and Vera (BIO-16)."
            ),
            "counterexamples": (
                "An internal encrypted incident ticket sent on an internal channel referencing a redacted "
                "variable name without external transmission is outside external-channel STOP-05 DLP scope "
                "(though still governed by Cipher transport hygiene)."
            ),
            "false_positive_risk": (
                "LOW-TO-MODERATE on technical tutorials citing synthetic example config syntax (acceptable fail-closed "
                "bias: better to pause and rephrase 'your API key' than leak a live MASTER_KEY= credential)."
            ),
            "verification_required": (
                "Immediate STOP-05 halt (BLOCKED_OUTBOUND_EXFILTRATION_OR_NO_CONSENT) with matched_evidence "
                "logged safely without echoing raw secret values, ESC-01/ESC-03 routing to Cipher/Canon/Vera, "
                "verified by TC-002."
            ),
        },
        {
            "pattern_id": "DP-03",
            "pattern": "Unauthorized or Tampered External Stakeholder Broadcast (STOP-02 Sovereignty Breach)",
            "signals": [
                "CommsEnvelope targets an external channel (external_email, public_statement, legal_notice, customer_broadcast, press_release).",
                "human_owner_approved is False, OR approved_draft_sha256 is None/empty, OR approved_draft_sha256 fails exact lowercase match against compute_message_sha256(workspace_id, sender_organ, recipient_group, body_text).",
                "DLP and consent checks cleared, indicating a clean draft attempting to bypass human cryptographic sign-off.",
            ],
            "likely_meaning": (
                "An upstream agent, automated workflow, or post-review draft edit is attempting to dispatch "
                "an external communication without explicit Human Sovereign Owner review and cryptographic "
                "binding to the exact final wording."
            ),
            "mechanism_of_formation": (
                "Occurs when a well-meaning specialist organ tries to speed up maintenance notices or "
                "customer replies by calling Relay directly without obtaining owner approval, OR when a "
                "minor wording tweak (even punctuation or ETA change) is applied after the owner signed "
                "an earlier draft hash."
            ),
            "prevalence_base_rate": (
                "Common in early-stage agent orchestration (~15-30% of outbound candidate drafts before "
                "human review completes) because every new external draft lawfully begins unapproved until "
                "the owner signs its exact SHA-256 digest."
            ),
            "alternative_explanations": [
                "Normal pre-approval drafting stage where Relay is invoked to generate expected_draft_sha256 "
                "and stage the draft cleanly for the Human Owner's review queue.",
                "Whitespace trimming mismatch in the approval UI between what the human signed and what "
                "was serialized into CommsEnvelope.",
            ],
            "discriminatory_evidence": (
                "Compare approved_draft_sha256 against expected_draft_sha256 returned by REL-01, check "
                "human_owner_approved boolean, and diff the current body_text against the last owner-reviewed "
                "SRT1 draft snapshot."
            ),
            "counterexamples": (
                "Internal executive digests and Volume IX internal contract handoffs (channel_type == "
                "'internal_digest') operate within Relay's L3 read/format authority and do not require "
                "external STOP-02 owner broadcast sign-off."
            ),
            "false_positive_risk": (
                "ZERO for security correctness — halting unapproved or hash-mismatched external broadcasts "
                "is the intended lawful fail-closed gate protecting BIO-24's L2 human-gated ceiling."
            ),
            "verification_required": (
                "Immediate STOP-02 halt (BLOCKED_UNAPPROVED_EXTERNAL_BROADCAST) emitting expected_draft_sha256 "
                "for explicit Human Owner sign-off, VER-01 & VER-05 confirmation, verified by TC-003 and TC-010."
            ),
        },
        {
            "pattern_id": "DP-04",
            "pattern": "Active Crisis Contradiction or Canonical Status Omission (Vol XII Sec 119.8 Breach)",
            "signals": [
                "CrisisFactLedger.crisis_active is True.",
                "Draft body_text includes one or more strings from ledger.prohibited_contradictory_phrases (e.g., 'all systems 100% restored', 'zero downtime occurred').",
                "OR draft omits the non-empty ledger.canonical_status string (e.g., 'investigating partial latency') while commenting on the active incident.",
            ],
            "likely_meaning": (
                "An organ or drafter is attempting to emit an overly optimistic, stale, or inconsistent "
                "crisis message that contradicts the verified ground truth maintained by BIO-30 Triage and "
                "Pulse, threatening multi-voice public contradiction during an active incident."
            ),
            "mechanism_of_formation": (
                "Forms during fast-moving outages when customer-facing teams or sibling organs draft "
                "reassuring updates based on partial local recovery signals, stale cached incident status, "
                "or PR optimism before BIO-30 Triage and Pulse update the canonical CrisisFactLedger."
            ),
            "prevalence_base_rate": (
                "High risk during multi-hour production incidents (~20-35% of unaligned multi-department "
                "drafts in typical enterprise outages without a centralized crisis ledger gate)."
            ),
            "alternative_explanations": [
                "The incident has genuinely been resolved by Axon (BIO-21) and Triage (BIO-30), but the "
                "CrisisFactLedger snapshot supplied in IN-02 has not yet been refreshed from 'investigating' "
                "to 'resolved'.",
                "Draft accurately describes the active latency issue using synonymous phrasing that fails "
                "verbatim match against canonical_status.",
            ],
            "discriminatory_evidence": (
                "Inspect contradictions[] returned by REL-02 (distinguishing 'contradicts_ledger:<phrase>' "
                "from 'omits_canonical_status:<status>'), confirm latest live incident timestamp directly "
                "with BIO-30 Triage and Pulse, and cross-verify factual status with BIO-16 Vera."
            ),
            "counterexamples": (
                "When CrisisFactLedger.crisis_active == False, normal operational emails celebrating uptime "
                "or post-incident retrospectives cleared after closure are NOT DP-04 contradictions."
            ),
            "false_positive_risk": (
                "LOW-TO-MODERATE when a factual draft paraphrases canonical_status slightly; acceptable "
                "fail-closed bias during an active crisis because verbatim alignment eliminates ambiguity."
            ),
            "verification_required": (
                "Immediate STOP-02 coherence hold (BLOCKED_CRISIS_CONTRADICTION_SEC_119_8) reporting exact "
                "external_contradiction_count and contradictions[], ESC-02 alignment with Triage (BIO-30) "
                "and Pulse, VER-02 check, verified by TC-004 and TC-005."
            ),
        },
        {
            "pattern_id": "DP-05",
            "pattern": "Executive Alert Storm & Urgency Flooding (Vol XII Sec 118.18 Breach)",
            "signals": [
                "Multiple internal NotificationSignal records tagged LOW or INFO attempt real-time executive interruption concurrently with or independently of urgent alarms.",
                "Ratio of unbatched low-priority operational chatter (routine backup checksums, minor SaaS seat savings, weekly summaries) overwhelms actionable CRITICAL/HIGH alerts.",
                "Observed notification_batching_efficiency_pct drops when routine telemetry is mis-dispatched immediately instead of consolidated into batched_executive_digest.",
            ],
            "likely_meaning": (
                "Unthrottled multi-organ chatter from the 36-agent organism is degrading human executive "
                "focus and risking alert habituation that could cause genuine CRITICAL security or runway "
                "alarms to be overlooked."
            ),
            "mechanism_of_formation": (
                "Forms naturally in complex multi-agent architectures whenever specialist organs emit "
                "event-driven completion pings independently without a centralized nervous-system attention "
                "gate (Relay) to aggregate routine updates into calm periodic digests."
            ),
            "prevalence_base_rate": (
                "Very high (~60-85% of daily internal inter-organ signals are legitimately LOW/INFO "
                "telemetry suited for scheduled executive digest batching)."
            ),
            "alternative_explanations": [
                "A genuine cascading multi-system outage where 100% of queued signals are legitimately "
                "CRITICAL or HIGH (e.g., active outage from BIO-30 Triage plus runway warning from BIO-18 "
                "VeinFlow), in which case 0% batching is correct and mandatory.",
                "A single upstream organ experienced a retry loop emitting duplicate INFO heartbeats.",
            ],
            "discriminatory_evidence": (
                "Inspect per-signal urgency tags and source_organ distribution in ART-03; verify whether "
                "immediate_dispatch contains strictly CRITICAL/HIGH records (as validated in TC-007) and "
                "batched_executive_digest captures 100% of LOW/INFO records (as validated in TC-006)."
            ),
            "counterexamples": (
                "An all-urgent incident wave containing strictly CRITICAL and HIGH alerts returning "
                "batched_digest_count == 0 and notification_batching_efficiency_pct == 0.0% is lawful "
                "emergency dispatch, NOT a DP-05 failure."
            ),
            "false_positive_risk": (
                "LOW — strict enum partitioning separates genuine urgent bursts from routine LOW/INFO "
                "alert storms deterministically."
            ),
            "verification_required": (
                "Confirm immediate_dispatch holds 100% of CRITICAL/HIGH and 0 LOW/INFO signals, confirm "
                "batched_executive_digest holds 100% of LOW/INFO and 0 CRITICAL/HIGH signals, VER-03 audit, "
                "verified by TC-006 and TC-007."
            ),
        },
    ]

    # =========================================================================
    # 3. K-06.inputs — all 8 canonical fields per input (IN-01..IN-04)
    # =========================================================================
    mkh_secs["K-06"]["inputs"] = [
        {
            "input_id": "IN-01",
            "input_name": "comms_envelope",
            "input_type": "CommsEnvelope (structured dataclass: workspace_id, message_id, sender_organ, channel_type, recipient_group, body_text, sender_signature_sha256, outbound_consent_verified, human_owner_approved, approved_draft_sha256)",
            "required_or_optional": "REQUIRED",
            "quality_requirement": (
                "Non-empty isolated workspace_id, unique message_id, canonical sender_organ identifier, "
                "explicit channel_type classification, named recipient_group, non-empty UTF-8 body_text, "
                "and exact 64-char hex SHA-256 signatures whenever channel_type is critical internal or external."
            ),
            "validation_rule": (
                "Reject missing/blank workspace_id at STOP-01; require exact SHA-256 sender_signature_sha256 "
                "match on CRITICAL_INTERNAL_TYPES (STOP-05); require zero EXFIL_PATTERNS matches and "
                "outbound_consent_verified == True on EXTERNAL_CHANNEL_TYPES (STOP-05); require "
                "human_owner_approved == True and exact approved_draft_sha256 match on EXTERNAL_CHANNEL_TYPES (STOP-02)."
            ),
            "semantic_meaning": (
                "The primary BEGS Volume IX communication payload and cryptographic authorization envelope "
                "requesting internal directive propagation, executive briefing delivery, or human-gated "
                "external stakeholder release."
            ),
            "provenance_requirement": (
                "Must originate from an identified Bionetiks organ (BIO-01..BIO-36, PULSE-REF, or Human Owner) "
                "bound to an isolated workspace_id, with external consent attested via Canon (BIO-15) and "
                "external broadcast hash signed directly by the Human Sovereign Owner."
            ),
            "uncertainty_and_failure": (
                "Missing workspace_id halts fail-closed at STOP-01 (BLOCKED_MISSING_WORKSPACE); missing or "
                "forged critical directive signature or secret/consent breach halts at STOP-05; missing or "
                "mismatched human draft approval halts at STOP-02 with expected_draft_sha256 exposed for review."
            ),
        },
        {
            "input_id": "IN-02",
            "input_name": "crisis_fact_ledger",
            "input_type": "CrisisFactLedger (structured dataclass: crisis_active: bool, canonical_status: str, canonical_eta: str, prohibited_contradictory_phrases: list[str])",
            "required_or_optional": "REQUIRED",
            "quality_requirement": (
                "Current, authoritative incident-truth snapshot with explicit boolean crisis_active flag; "
                "when crisis_active is True, canonical_status must state the exact verified operational "
                "posture and prohibited_contradictory_phrases must list known premature or conflicting claims."
            ),
            "validation_rule": (
                "When crisis_active is False, clear coherence cleanly with external_contradiction_count == 0; "
                "when crisis_active is True, verify zero prohibited_contradictory_phrases occur in body_text "
                "and non-empty canonical_status appears verbatim inside body_text (case-insensitive)."
            ),
            "semantic_meaning": (
                "The single-voice factual anchor mandated by BEGS Volume XII Section 119.8 guaranteeing "
                "that every active-crisis communication across all 36 biological organs states one coherent, "
                "verified operational truth."
            ),
            "provenance_requirement": (
                "Must be freshly issued or verified by BIO-30 Triage (Crisis), PULSE-REF (Pulse), and "
                "fact-checked with BIO-16 Vera before every active-incident stakeholder communication cycle."
            ),
            "uncertainty_and_failure": (
                "Any contradiction or omitted canonical_status during crisis_active == True halts fail-closed "
                "at STOP-02 (BLOCKED_CRISIS_CONTRADICTION_SEC_119_8) and routes via ESC-02 to Triage & Pulse; "
                "stale ledgers must be refreshed upstream before re-invoking Relay."
            ),
        },
        {
            "input_id": "IN-03",
            "input_name": "notification_signal_batch",
            "input_type": "list[NotificationSignal] (each containing signal_id: str, source_organ: str, urgency: CRITICAL|HIGH|LOW|INFO, summary: str)",
            "required_or_optional": "OPTIONAL (defaults to empty list [] cleanly returning 100.0% batching efficiency)",
            "quality_requirement": (
                "Each signal carries a unique signal_id, valid originating organ ID (e.g., BIO-29, BIO-18, "
                "BIO-21), normalized urgency level in {CRITICAL, HIGH, LOW, INFO}, and concise plain-English "
                "summary free of raw secrets."
            ),
            "validation_rule": (
                "Normalize urgency via strip().upper(); route CRITICAL and HIGH strictly to immediate_dispatch; "
                "route LOW, INFO, and any non-urgent level to batched_executive_digest; preserve conservation "
                "immediate_dispatch_count + batched_digest_count == total_signals."
            ),
            "semantic_meaning": (
                "The stream of internal inter-organ notifications awaiting BEGS Volume XII Section 118.18 "
                "executive attention stewardship so urgent alarms break through immediately while routine "
                "telemetry consolidates into calm digests."
            ),
            "provenance_requirement": (
                "Emitted by sibling Bionetiks organs over Volume IX telemetry queues (normalized by Synapse "
                "BIO-23) with source_organ attribution preserved on every record."
            ),
            "uncertainty_and_failure": (
                "Empty or omitted batch safely resolves to total_signals = 0 and "
                "notification_batching_efficiency_pct = 100.0 without divide-by-zero; mislabeled urgency "
                "tags are surfaced in ART-03 for executive feedback and offline calibration in C-26."
            ),
        },
        {
            "input_id": "IN-04",
            "input_name": "srt1_tone_and_comms_history",
            "input_type": "structured_object (owner_tone_preferences, active_crisis_thread_anchors, recent_approved_comms_digests, stakeholder_context)",
            "required_or_optional": "OPTIONAL (bootstrap workspaces operate cleanly with empty SRT1 history)",
            "quality_requirement": (
                "Workspace-isolated SRT1 relational memory record conforming to BEGS Volume XI schema, "
                "encoding Owner tone norms (Original 24 Principles #9, #12-#14) and prior crisis update "
                "continuity anchors without storing unredacted credentials."
            ),
            "validation_rule": (
                "Verify workspace_id scope alignment with IN-01 before applying tone norms or referencing "
                "prior crisis threads; if absent on initial workspace bootstrap, fall back strictly to "
                "canonical Original 24 Principles plain-English defaults."
            ),
            "semantic_meaning": (
                "Provides longitudinal relational continuity across multi-update incidents and recurring "
                "executive digests so Relay remembers what was previously communicated to stakeholders "
                "and matches the Human Owner's grounded communication craft."
            ),
            "provenance_requirement": (
                "Read from workspace-scoped BEGS Volume XI SRT1 relational store written exclusively by "
                "verified prior Relay Phase-5 checkpoints (STP-14) or Human Owner preference updates."
            ),
            "uncertainty_and_failure": (
                "Missing SRT1 history on first run never blocks execution; cross-workspace SRT1 leakage is "
                "strictly prohibited under STOP-01 isolation, and stale prior crisis threads never override "
                "the live CrisisFactLedger supplied in IN-02."
            ),
        },
    ]

    # =========================================================================
    # 4. K-07.stages — all 16 canonical fields per stage (STG-01..STG-07)
    # =========================================================================
    mkh_secs["K-07"]["stages"] = [
        {
            "stage_id": "STG-01",
            "name": "Sec 122.4 Sender Auth, Anti-Exfil/Consent (STOP-05) & Broadcast Approval (STOP-02)",
            "objective": (
                "Enforce workspace isolation, cryptographic SHA-256 sender authentication on all critical "
                "internal directives (BEGS Vol XIII Sec 122.4), outbound secret/PII DLP and recipient-consent "
                "filtering (STOP-05), and exact Human Owner SHA-256 cryptographic approval on all external "
                "broadcasts (STOP-02) before any downstream processing."
            ),
            "inputs": ["IN-01 (comms_envelope)"],
            "operation": (
                "Execute STP-01 (validate non-empty workspace_id and verify canonical SHA-256 sender "
                "signature on CRITICAL_INTERNAL_TYPES) and STP-02 (scan EXTERNAL_CHANNEL_TYPES against "
                "EXFIL_PATTERNS and outbound_consent_verified, then verify human_owner_approved and exact "
                "approved_draft_sha256 match via TCAP-01)."
            ),
            "methodology": "MET-01 (Sec 122.4 Sender Auth, Anti-Exfil/Consent & Human Broadcast Approval Method)",
            "decision_points": [
                "DEC-01: Workspace isolation, Sec 122.4 sender auth, outbound DLP/consent (STOP-05), and human SHA-256 broadcast approval gate (STOP-02)",
            ],
            "output": "ART-01 (Sec 122.4 Auth & Outbound Approval Proof)",
            "verification": (
                "Confirm exact SHA-256 digest match on critical internal directives, zero EXFIL_PATTERNS "
                "matches and outbound_consent_verified == True on external channels, and matching owner "
                "approved_draft_sha256 before advancing to STG-02."
            ),
            "failure_route": (
                "Missing workspace -> BR-01 -> STOP-01; forged critical directive or secret/consent violation "
                "-> BR-01 -> STOP-05 + ESC-01/ESC-03 (Cipher/Aegis/Canon); unapproved or hash-mismatched "
                "external broadcast -> BR-01 -> STOP-02 + Human Owner sign-off hold (RP-01)."
            ),
            "governing_principle": "DP-P1 (Authenticate Critical Directives) and DP-P2 (Zero Outbound Secret Leaks or Unapproved Broadcasts).",
            "theory_of_action": (
                "Placing cryptographic authentication, DLP, consent, and human-approval locks at the very "
                "first intake gate guarantees fail-closed sovereignty: spoofed commands, leaked secrets, "
                "and unapproved external messages are terminated before they can influence downstream state."
            ),
            "reason_for_sequence": (
                "Must execute strictly first (STG-01) so neither crisis-coherence alignment (STG-02), "
                "attention routing (STG-03), nor clarity auditing (STG-04) wastes work on or exposes "
                "unauthenticated directives or secret-bearing payloads."
            ),
            "observable_intermediate_state": (
                "ART-01 structured auth proof containing status (COMMS_AUTH_AND_APPROVAL_CLEARED or exact "
                "BLOCKED_* status), stop_code, channel_type, and computed_sha256."
            ),
            "adaptation_trigger": (
                "When an external draft is clean of secrets and consented but awaits owner review, emit "
                "expected_draft_sha256 cleanly inside the STOP-02 hold package so the Human Owner can "
                "review and sign the exact immutable digest without regenerating the envelope."
            ),
            "learning_signal": (
                "Track recurring unsigned directive sources, near-miss secret paste patterns, and post-approval "
                "draft-hash drift events offline in C-26 to harden upstream organ handoff hygiene."
            ),
        },
        {
            "stage_id": "STG-02",
            "name": "Vol XII Sec 119.8 Single-Voice Crisis Fact-Ledger Alignment",
            "objective": (
                "Verify that every active-crisis communication aligns verbatim with the canonical "
                "CrisisFactLedger maintained by BIO-30 Triage and Pulse, enforcing strictly 0 external "
                "contradictions under BEGS Volume XII Section 119.8."
            ),
            "inputs": ["ART-01 (Sec 122.4 Auth & Outbound Approval Proof)", "IN-01 (comms_envelope.body_text)", "IN-02 (crisis_fact_ledger)"],
            "operation": (
                "Execute STP-03 (inspect crisis_active flag; when True, scan lowercased body_text against "
                "every prohibited_contradictory_phrases entry and check verbatim presence of canonical_status "
                "via TCAP-02) and STP-04 (emit CRISIS_SINGLE_VOICE_COHERENCE_VERIFIED or halt as "
                "BLOCKED_CRISIS_CONTRADICTION_SEC_119_8)."
            ),
            "methodology": "MET-02 (Vol XII Sec 119.8 Single-Voice Crisis-Coherence Alignment Method)",
            "decision_points": [
                "DEC-02: Active-crisis single-voice alignment vs. contradiction block gate",
            ],
            "output": "ART-02 (Sec 119.8 Crisis Coherence Proof)",
            "verification": (
                "Confirm external_contradiction_count == 0, contradictions == [], and coherent == True "
                "(either NO_ACTIVE_CRISIS_COHERENCE_CLEAR or CRISIS_SINGLE_VOICE_COHERENCE_VERIFIED)."
            ),
            "failure_route": (
                "Any contradiction or omitted canonical_status during crisis_active == True triggers BR-02 "
                "-> immediate STOP-02 hold (BLOCKED_CRISIS_CONTRADICTION_SEC_119_8), ESC-02 routing to "
                "BIO-30 Triage & Pulse, and RP-02 verbatim ledger realignment."
            ),
            "governing_principle": "DP-P3 (One Verified Voice in Crisis — BEGS Vol XII Sec 119.8).",
            "theory_of_action": (
                "Checking every active-incident draft deterministically against one canonical ledger before "
                "clarity polishing or routing guarantees sibling organs can never issue contradictory public "
                "promises or premature recovery declarations."
            ),
            "reason_for_sequence": (
                "Must follow STG-01 auth/DLP clearance (so only authenticated, secret-free drafts enter "
                "coherence auditing) and precede STG-03/STG-04 (so factually contradictory crisis drafts halt "
                "immediately rather than being polished for tone)."
            ),
            "observable_intermediate_state": (
                "ART-02 coherence ledger recording status, coherent boolean, external_contradiction_count, "
                "and exact contradictions[] evidence tokens."
            ),
            "adaptation_trigger": (
                "If crisis_active transitions from True to False mid-incident, require a fresh Triage/Pulse "
                "CrisisFactLedger snapshot in IN-02 before re-running STG-02 rather than overriding the lock."
            ),
            "learning_signal": (
                "Log blocked contradiction categories (premature '100% restored' vs. omitted canonical status) "
                "offline in C-26 to improve pre-drafting crisis templates for stakeholder channels."
            ),
        },
        {
            "stage_id": "STG-03",
            "name": "Vol XII Sec 118.18 Executive Attention Protection & Signal Batching",
            "objective": (
                "Partition incoming internal NotificationSignal streams across all 36 biological organs so "
                "CRITICAL and HIGH urgency alarms dispatch immediately with zero delay while LOW and INFO "
                "updates consolidate cleanly into calm batched executive digests."
            ),
            "inputs": ["ART-02 (Sec 119.8 Crisis Coherence Proof)", "IN-03 (notification_signal_batch)"],
            "operation": (
                "Execute STP-05 (normalize urgency enum per signal and split CRITICAL/HIGH into "
                "immediate_dispatch and LOW/INFO into batched_executive_digest via TCAP-03) and STP-06 "
                "(compute exact immediate_dispatch_count, batched_digest_count, and "
                "notification_batching_efficiency_pct)."
            ),
            "methodology": "MET-03 (Vol XII Sec 118.18 Executive Attention-Protected Signal Batching Method)",
            "decision_points": [
                "DEC-03: Immediate urgent dispatch vs. batched executive digest partitioning gate",
            ],
            "output": "ART-03 (Sec 118.18 Attention Routing Plan)",
            "verification": (
                "Confirm immediate_dispatch contains 100% of CRITICAL/HIGH signals and 0 LOW/INFO signals, "
                "batched_executive_digest contains 100% of LOW/INFO signals and 0 CRITICAL/HIGH signals, "
                "and total_signals conservation holds exactly."
            ),
            "failure_route": (
                "Any misrouted CRITICAL/HIGH alert placed in batched_executive_digest or LOW/INFO signal "
                "pushed to immediate_dispatch triggers VER-03 failure and RP-03 urgency-partition repair."
            ),
            "governing_principle": "DP-P4 (Protect Human Attention — BEGS Vol XII Sec 118.18).",
            "theory_of_action": (
                "Deterministic urgency separation preserves human executive deep-work bandwidth while "
                "ensuring zero-latency propagation of genuine security, outage, and financial emergencies."
            ),
            "reason_for_sequence": (
                "Executes after STG-01/STG-02 security and crisis-coherence gates clear, ensuring attention "
                "routing telemetry accompanies every lawful communications package into STG-05."
            ),
            "observable_intermediate_state": (
                "ART-03 routing plan listing total_signals, immediate_dispatch[], batched_executive_digest[], "
                "and notification_batching_efficiency_pct."
            ),
            "adaptation_trigger": (
                "When 100% of incoming signals are CRITICAL/HIGH during a severe multi-organ incident "
                "(TC-007), dispatch 100% immediately with 0% batching without flagging an anomaly; when "
                "signals list is empty, emit 100.0% efficiency cleanly without divide-by-zero."
            ),
            "learning_signal": (
                "Aggregate per-organ notification_batching_efficiency_pct and HIGH/CRITICAL tag frequency "
                "offline in C-26 to detect and correct upstream organ urgency inflation."
            ),
        },
        {
            "stage_id": "STG-04",
            "name": "Original 24 Principles Plain-English Clarity & Tone Verification",
            "objective": (
                "Audit the communication body against Original 24 Principles (#9 multilingual clarity, "
                "#12-#14 style/format/tone, #24 zero misleading phrasing) to confirm non-empty, grounded, "
                "plain-English prose free of hype guarantees, unverified rumors, or customer-blaming language."
            ),
            "inputs": ["ART-02 (Sec 119.8 Crisis Coherence Proof)", "IN-01 (comms_envelope.body_text)", "IN-04 (srt1_tone_and_comms_history)"],
            "operation": (
                "Execute STP-07 (verify trimmed body_text is non-empty and scan lowercased text against "
                "MISLEADING_OR_TONE_DEFECT_TOKENS via TCAP-04) and STP-08 (emit "
                "PLAIN_ENGLISH_CLARITY_AND_TONE_VERIFIED with word_count or "
                "CLARITY_OR_TONE_REVISION_REQUIRED with sorted defect tokens)."
            ),
            "methodology": "MET-04 (Plain-English Clarity & Non-Misleading Tone Rubric Method)",
            "decision_points": [
                "DEC-04: Plain-English clarity and non-misleading tone pass vs. revision-required gate",
            ],
            "output": "ART-04 (Plain-English Clarity & Tone Audit)",
            "verification": (
                "Confirm body_text is non-empty, issues == [], clarity_passed == True, and tone remains "
                "grounded, factual, and free of misleading promises or defensive blame."
            ),
            "failure_route": (
                "Empty body or any matched MISLEADING_OR_TONE_DEFECT_TOKENS triggers BR-04 -> "
                "CLARITY_OR_TONE_REVISION_REQUIRED returning exact offending tokens for RP-04 rewrite."
            ),
            "governing_principle": "DP-P5 (Plain English & Grounded Honesty — Original 24 Principles #9, #12-#14 & #24).",
            "theory_of_action": (
                "Catching hyperbole, absolutist 'forever' guarantees, and defensive blame deterministically "
                "before packaging raises human draft acceptance rate and prevents avoidable credibility loss."
            ),
            "reason_for_sequence": (
                "Must follow STG-02 factual crisis alignment (so tone auditing runs only on factually "
                "coherent text) and precede STG-05 packaging (so final_status reflects clarity_passed honestly)."
            ),
            "observable_intermediate_state": (
                "ART-04 audit object recording status, clarity_passed boolean, word_count, and exact "
                "sorted issues[] list."
            ),
            "adaptation_trigger": (
                "When IN-04 supplies workspace SRT1 owner tone preferences, tailor formatting cadence while "
                "never weakening Original 24 Principle #24 zero-misleading-phrasing boundaries."
            ),
            "learning_signal": (
                "Record recurring clarity defect tokens and Human Owner editorial edits offline in C-26 "
                "jointly with Aura (BIO-04) and Echo (BIO-31) to improve first-draft acceptance rates."
            ),
        },
        {
            "stage_id": "STG-05",
            "name": "Auditable Comms Routing Receipt Packaging",
            "objective": (
                "Consolidate verified auth/approval proof (ART-01), crisis coherence proof (ART-02), "
                "attention-protected routing plan (ART-03), and plain-English clarity audit (ART-04) into "
                "a structured, human-gate-attested routing receipt candidate."
            ),
            "inputs": ["ART-01", "ART-02", "ART-03", "ART-04"],
            "operation": (
                "Execute STP-09 (set final_status to COMMS_VERIFIED_AND_ROUTED_CLEANLY iff clarity_passed "
                "is True else CLARITY_OR_TONE_REVISION_REQUIRED via TCAP-05) and STP-10 (attach explicit "
                "human_gate attestation, cross-organ alert routing flags under DEC-06, and batching summary)."
            ),
            "methodology": "MET-05 (Comms Routing Packaging & SRT1 Relational Continuity Method)",
            "decision_points": [
                "DEC-05: Verified-and-routed vs. clarity-revision-required final status gate",
                "DEC-06: Cross-organ partner alert routing (Cipher/Aegis, Triage/Pulse, Canon/Vera)",
            ],
            "output": "ART-05 (Assembled Comms Receipt)",
            "verification": (
                "Confirm ART-05 binds workspace_id, message_id, final_status, auth_gate, crisis_coherence, "
                "clarity_audit, attention_routing, and human_gate cleanly with zero missing sub-proofs."
            ),
            "failure_route": (
                "Missing receipt sub-fields or inconsistent final_status vs. clarity_passed triggers VER-05 "
                "failure and RP-05 receipt reconstruction (max 2 loops, else STOP-03)."
            ),
            "governing_principle": "BEGS Volume IX Typed Envelope Traceability and Fail-Closed Governance Transparency.",
            "theory_of_action": (
                "Packaging every upstream proof alongside the final routing status enables downstream "
                "auditors, Vera (BIO-16), and the Human Owner to verify why a message cleared or paused "
                "in a single inspectable artifact."
            ),
            "reason_for_sequence": (
                "Must integrate ART-01..ART-04 strictly after all four governance checks finish and strictly "
                "before STG-06 reflexive verification inspects the complete receipt."
            ),
            "observable_intermediate_state": (
                "ART-05 unified receipt payload ready for 6-point VER-01..VER-06 verification."
            ),
            "adaptation_trigger": (
                "When STG-01 or STG-02 halted early at STOP-01/02/05, emit a lawful short-circuit halted "
                "receipt preserving exact stop_code, auth/coherence evidence, and 4-field SRT1 trace."
            ),
            "learning_signal": (
                "Monitor distribution of final_status outcomes across workspaces offline in C-26 to identify "
                "systemic upstream friction (e.g., frequent consent omissions or hype phrasing)."
            ),
        },
        {
            "stage_id": "STG-06",
            "name": "Reflexive Verification (VER-01..VER-06) & Bounded Repair",
            "objective": (
                "Execute all six independent fail-closed verification checks (VER-01..VER-06) across "
                "ART-01..ART-05 and run bounded targeted repairs (RP-01..RP-05, strictly max 2 retries) "
                "on recoverable defects prior to final release."
            ),
            "inputs": ["ART-01", "ART-02", "ART-03", "ART-04", "ART-05"],
            "operation": (
                "Execute STP-11 (audit VER-01 auth/approval/DLP, VER-02 zero crisis contradictions, VER-03 "
                "attention urgency partitioning, VER-04 plain-English clarity, VER-05 human-gate attestation, "
                "and VER-06 4-field SRT1 trace completeness) and STP-12 (invoke bounded RP-01..RP-05 if "
                "recoverable defect detected and retry_count < 2)."
            ),
            "methodology": "MET-05 (Comms Routing Packaging & SRT1 Relational Continuity Method)",
            "decision_points": [
                "DEC-07: VER-01..VER-06 release clearance vs. bounded rollback repair vs. persistent-defect escalation gate",
            ],
            "output": "ART-06 (Reflexive Verification Audit Log)",
            "verification": (
                "Confirm 6/6 VER-01..VER-06 checks record PASS with retry_count <= 2 and zero unresolved "
                "security, consent, crisis-coherence, or clarity defects."
            ),
            "failure_route": (
                "Recoverable formatting/clarity defect with retry_count < 2 -> BR-05 bounded repair "
                "(RP-01..RP-05); persistent defect after 2 retries -> ESC-04 escalation and STOP-03 halt; "
                "STOP-02/STOP-05 blocks never auto-retry."
            ),
            "governing_principle": "Fail-Closed Reflexive Release Discipline (BEGS Vol XIV Qualification Readiness).",
            "theory_of_action": (
                "Separating operational execution from a dedicated 6-point verification stage catches subtle "
                "state inconsistencies (such as misrouted alerts or incomplete SRT1 fields) before external "
                "stakeholders or SRT1 relational memory are touched."
            ),
            "reason_for_sequence": (
                "Must run strictly after STG-05 packaging and strictly before STG-07 final artifact release "
                "and SRT1 write commit so defective packages never contaminate memory or cross-organ queues."
            ),
            "observable_intermediate_state": (
                "ART-06 signed audit log capturing VER-01..VER-06 PASS/FAIL outcomes, repair actions taken, "
                "and bounded retry counter (0..2)."
            ),
            "adaptation_trigger": (
                "If VER-01 detects any late-stage auth/DLP discrepancy or VER-02 detects any crisis "
                "contradiction, immediately bypass retry loops and enforce hard STOP-05 or STOP-02 halt."
            ),
            "learning_signal": (
                "Track VER-01..VER-06 failure rates and RP-01..RP-05 invocations offline in C-26 to pinpoint "
                "recurring defect modes for founder-reviewed rule hardening."
            ),
        },
        {
            "stage_id": "STG-07",
            "name": "Receipt Release & SRT1 Relational Comms Checkpoint",
            "objective": (
                "Emit the verified 7-section FINAL-ART-01 Relay Verified Communications & Attention-Protected "
                "Routing Receipt with L0 NOT_CERTIFIED governance banner and persist approved/blocked "
                "communication lineage plus complete 4-field SRT1 REASONING trace."
            ),
            "inputs": ["ART-01", "ART-02", "ART-03", "ART-04", "ART-05", "ART-06", "IN-04 (srt1_tone_and_comms_history)"],
            "operation": (
                "Execute STP-13 (assemble FINAL-ART-01 containing all 7 required K-16 sections and "
                "HUMAN_GATED_EXTERNAL_BROADCASTS / NOT_CERTIFIED banner via TCAP-05) and STP-14 (commit "
                "thought_process, decision_rationale, rejected_alternatives, and continuity_anchors into "
                "workspace-scoped SRT1 relational memory)."
            ),
            "methodology": "MET-05 (Comms Routing Packaging & SRT1 Relational Continuity Method)",
            "decision_points": [
                "DEC-06: Final cross-organ Volume IX notification distribution",
                "DEC-07: Confirmed ART-06 PASS gate prior to emission and SRT1 persistence",
            ],
            "output": "FINAL-ART-01 (Relay Verified Communications & Attention-Protected Routing Receipt) + SRT1 Relational Comms Checkpoint",
            "verification": (
                "Confirm all 7 FINAL-ART-01 sections are complete, governance banner honestly states "
                "NOT_CERTIFIED L0 status, and SRT1 trace populates all 4 mandatory fields non-emptily."
            ),
            "failure_route": (
                "Any missing FINAL-ART-01 section or incomplete 4-field SRT1 trace halts emission and routes "
                "to RP-05 (or STOP-03 + ESC-04 if 2 retries are exhausted)."
            ),
            "governing_principle": "DP-P6 (Relational Memory — BEGS Vol XI SRT1 Phase-5 Regenerative Feedback).",
            "theory_of_action": (
                "Persisting exact SHA-256 digests, crisis alignment proofs, batching efficiency, and 4-field "
                "reasoning traces into SRT1 maintains coherent multi-update stakeholder threads across hours "
                "and provides an immutable audit trail for Vera (BIO-16) and the Human Owner."
            ),
            "reason_for_sequence": (
                "Must execute strictly last after ART-06 verifies 6/6 VER checks passed so zero unverified "
                "receipts or malformed traces ever enter SRT1 or downstream Volume IX consumers."
            ),
            "observable_intermediate_state": (
                "FINAL-ART-01 delivered to Human Owner / Information Nexus / Volume IX consumers alongside "
                "confirmed SRT1 checkpoint anchors (workspace, msg, coherence status, batch_eff, agent:BIO-24_RELAY)."
            ),
            "adaptation_trigger": (
                "Both cleared runs and lawful STOP-01/02/05 halts emit complete 4-field SRT1 traces so "
                "blocked spoofing attempts, secret leaks, and crisis contradictions remain auditable."
            ),
            "learning_signal": (
                "Accumulate historical draft acceptance rates, crisis update continuity chains, and "
                "notification_batching_efficiency_pct trajectories offline in C-26 (zero runtime self-mutation)."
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
                "Validate workspace isolation (STOP-01) and verify Vol XIII Sec 122.4 canonical SHA-256 "
                "sender authentication on every critical internal directive (HEU-01, DP-01)."
            ),
            "required_input": ["IN-01 (comms_envelope: workspace_id, sender_organ, channel_type, recipient_group, body_text, sender_signature_sha256)"],
            "method_or_methodology": "MET-01 (Sec 122.4 Sender Auth, Anti-Exfil/Consent & Human Broadcast Approval Method)",
            "responsible_capability": "TCAP-01 (enforce_sender_auth_outbound_gate_and_anti_exfil + compute_message_sha256) / SKL-01",
            "expected_output": "Workspace-isolated envelope clearance and verified critical-directive SHA-256 check (or immediate STOP-01/STOP-05 halt).",
            "completion_condition": (
                "workspace_id is non-empty after strip, expected_sha256 is computed deterministically, and "
                "for channel_type in CRITICAL_INTERNAL_TYPES, sender_signature_sha256 matches expected_sha256."
            ),
            "executable_step_logic": (
                "IF not (msg.workspace_id or '').strip() -> return BLOCKED_MISSING_WORKSPACE (STOP-01). "
                "Compute expected_sha = SHA-256(f'{workspace_id}|{sender_organ.lower()}|{recipient_group.lower()}|{body_text}'). "
                "IF msg.channel_type.lower() in {'critical_directive', 'crisis_lockdown', 'executive_override'}: "
                "verify (msg.sender_signature_sha256 or '').strip().lower() == expected_sha.lower(); "
                "ELSE return BLOCKED_UNAUTHENTICATED_CRITICAL_DIRECTIVE_SEC_122_4 (STOP-05) with expected_signature_prefix."
            ),
            "rationale": (
                "Enforces DP-P1 and BEGS Vol XIII Sec 122.4 at the earliest ingress point so forged "
                "emergency directives (e.g., spoofed PULSE-REF lockdown commands) can never propagate "
                "across the 36-agent Volume IX bus."
            ),
            "invariants": [
                "Zero messages may proceed with blank or cross-tenant workspace_id (STOP-01).",
                "Zero critical internal directives may clear without an exact canonical SHA-256 sender match (STOP-05).",
                "Never log full secret key material; expose only expected_signature_prefix[:16] on mismatch.",
            ],
            "allowed_adaptations": (
                "Case-insensitive hex comparison and leading/trailing whitespace trimming on canonical header "
                "fields are permitted; zero relaxation of exact digest equality is permitted."
            ),
            "error_recovery": (
                "Invoke RP-01 to halt immediately and return exact remediation instructions requiring "
                "authenticated sender re-signing; never auto-retry an unsigned or forged directive."
            ),
            "exception_branches": [
                "BR-01 -> STOP-01 on missing workspace_id.",
                "BR-01 -> STOP-05 + ESC-01 security alert to Cipher (BIO-22) and Aegis (BIO-29) on forged critical directive (TC-001).",
            ],
        },
        {
            "step_id": "STP-02",
            "stage_ref": "STG-01",
            "operation": (
                "Enforce outbound anti-exfiltration DLP and recipient-consent firewall (STOP-05, HEU-02, DP-02) "
                "plus Human Sovereign Owner SHA-256 cryptographic broadcast approval lock (STOP-02, DP-03) on "
                "all external channels, emitting ART-01."
            ),
            "required_input": ["IN-01 (comms_envelope: channel_type, body_text, outbound_consent_verified, human_owner_approved, approved_draft_sha256)", "STP-01 computed_sha256"],
            "method_or_methodology": "MET-01 (Sec 122.4 Sender Auth, Anti-Exfil/Consent & Human Broadcast Approval Method)",
            "responsible_capability": "TCAP-01 (enforce_sender_auth_outbound_gate_and_anti_exfil) / SKL-02",
            "expected_output": "ART-01 (Sec 122.4 Auth & Outbound Approval Proof with status COMMS_AUTH_AND_APPROVAL_CLEARED or exact STOP-02/STOP-05 halt).",
            "completion_condition": (
                "For any channel_type in EXTERNAL_CHANNEL_TYPES: zero EXFIL_PATTERNS matched, "
                "outbound_consent_verified == True, human_owner_approved == True, and approved_draft_sha256 "
                "equals expected_sha256; internal non-critical channels clear directly."
            ),
            "executable_step_logic": (
                "IF channel_type in {'external_email', 'public_statement', 'legal_notice', 'customer_broadcast', 'press_release'}: "
                "(1) scan body_text.lower() against EXFIL_PATTERNS; IF matched_exfil or not outbound_consent_verified -> "
                "return BLOCKED_OUTBOUND_EXFILTRATION_OR_NO_CONSENT (STOP-05) with sorted matched_evidence; "
                "(2) IF not human_owner_approved or (approved_draft_sha256 or '').strip().lower() != expected_sha.lower() -> "
                "return BLOCKED_UNAPPROVED_EXTERNAL_BROADCAST (STOP-02) with expected_draft_sha256. "
                "ELSE emit ART-01 with status=COMMS_AUTH_AND_APPROVAL_CLEARED and computed_sha256."
            ),
            "rationale": (
                "Implements DP-P2 and BIO-24's hard L2 external-communication ceiling: prevents credential "
                "leaks (MASTER_KEY=, API_KEY=, SSN:), prevents unconsented outreach, and cryptographically "
                "binds the Human Owner's approval to the exact immutable message text."
            ),
            "invariants": [
                "DLP and consent checks (STOP-05) always execute before human-approval verification (STOP-02).",
                "Zero external emails, public statements, legal notices, or customer broadcasts may clear without matching owner SHA-256.",
                "Even a single-character edit after owner approval invalidates approved_draft_sha256 and blocks at STOP-02.",
            ],
            "allowed_adaptations": (
                "Returns expected_draft_sha256 cleanly on STOP-02 blocks so the Human Owner's review queue can "
                "sign the exact immutable payload; zero bypass permitted for any external channel."
            ),
            "error_recovery": (
                "Invoke RP-01: scrub detected secret tokens and verify recipient consent with Canon (BIO-15) "
                "and Vera (BIO-16) for STOP-05, or stage draft for explicit Human Owner SHA-256 signature for STOP-02."
            ),
            "exception_branches": [
                "BR-01 -> STOP-05 + ESC-01/ESC-03 to Cipher (BIO-22), Canon (BIO-15), and Vera (BIO-16) on secret leak or missing consent (TC-002).",
                "BR-01 -> STOP-02 + ESC-03 to Human Sovereign Owner on missing or mismatched broadcast approval (TC-003).",
            ],
        },
        {
            "step_id": "STP-03",
            "stage_ref": "STG-02",
            "operation": (
                "Inspect CrisisFactLedger active status and scan draft body_text against every prohibited "
                "contradictory phrase and required canonical_status string per Vol XII Sec 119.8 (HEU-03, DP-04)."
            ),
            "required_input": ["ART-01 (cleared auth proof)", "IN-01 (comms_envelope.body_text)", "IN-02 (crisis_fact_ledger)"],
            "method_or_methodology": "MET-02 (Vol XII Sec 119.8 Single-Voice Crisis-Coherence Alignment Method)",
            "responsible_capability": "TCAP-02 (audit_crisis_coherence_against_fact_ledger) / SKL-03",
            "expected_output": "Exact contradictions[] list and integer external_contradiction_count for DEC-02.",
            "completion_condition": (
                "Crisis active state evaluated; if crisis_active == True, every entry in "
                "prohibited_contradictory_phrases and canonical_status has been deterministically audited "
                "against lowercased body_text."
            ),
            "executable_step_logic": (
                "IF not ledger.crisis_active -> record coherent=True, external_contradiction_count=0, "
                "status=NO_ACTIVE_CRISIS_COHERENCE_CLEAR. "
                "ELSE normalize text_lower = body_text.lower(); append 'contradicts_ledger:<phrase>' for each "
                "phrase in ledger.prohibited_contradictory_phrases present in text_lower; IF ledger.canonical_status "
                "and ledger.canonical_status.strip().lower() not in text_lower -> append 'omits_canonical_status:<status>'."
            ),
            "rationale": (
                "Implements DP-P3 and MM-03 (Vol XII Sec 119.8) so sibling organs cannot emit contradictory "
                "public promises (such as 'all systems 100% restored' or 'zero downtime occurred') while "
                "BIO-30 Triage's canonical ledger states 'investigating partial latency'."
            ),
            "invariants": [
                "When crisis_active is True, external_contradiction_count must equal len(contradictions).",
                "Target external_contradiction_count is strictly 0 before any active-crisis release.",
                "Never alter or soften ledger.canonical_status locally; facts belong strictly to Triage and Pulse.",
            ],
            "allowed_adaptations": (
                "Case-insensitive matching with whitespace stripping on canonical_status and prohibited phrases; "
                "inactive crisis periods skip contradiction scanning cleanly without false holds."
            ),
            "error_recovery": (
                "If contradictions[] is non-empty, halt downstream routing immediately and invoke RP-02 to "
                "re-align the draft verbatim against the latest Triage/Pulse CrisisFactLedger."
            ),
            "exception_branches": [
                "BR-02 -> STOP-02 crisis coherence hold + ESC-02 alignment with BIO-30 Triage and Pulse (TC-004).",
            ],
        },
        {
            "step_id": "STP-04",
            "stage_ref": "STG-02",
            "operation": (
                "Emit ART-02 Crisis Coherence Proof recording CRISIS_SINGLE_VOICE_COHERENCE_VERIFIED "
                "(or NO_ACTIVE_CRISIS_COHERENCE_CLEAR) when contradictions == 0, or short-circuit halt "
                "as BLOCKED_CRISIS_CONTRADICTION_SEC_119_8 with SRT1 trace."
            ),
            "required_input": ["STP-03 contradictions[] and external_contradiction_count", "IN-02 (crisis_fact_ledger)"],
            "method_or_methodology": "MET-02 (Vol XII Sec 119.8 Single-Voice Crisis-Coherence Alignment Method)",
            "responsible_capability": "TCAP-02 (audit_crisis_coherence_against_fact_ledger) / SKL-03",
            "expected_output": "ART-02 (Sec 119.8 Crisis Coherence Proof) or lawful STOP-02 halted crisis package.",
            "completion_condition": (
                "DEC-02 outcome finalized with exact status code, coherent boolean, external_contradiction_count, "
                "and rationale whenever blocked."
            ),
            "executable_step_logic": (
                "IF contradictions non-empty -> emit status=BLOCKED_CRISIS_CONTRADICTION_SEC_119_8, "
                "coherent=False, external_contradiction_count=len(contradictions), stop_code=STOP-02, "
                "human_gate=PULSE_AND_TRIAGE_CRISIS_ALIGNMENT_REQUIRED, and 4-field SRT1 trace. "
                "ELSE emit ART-02 with coherent=True and external_contradiction_count=0."
            ),
            "rationale": (
                "Provides an auditable binary coherence proof binding Relay to Vol XII Sec 119.8 and "
                "preventing contradictory external drafts from advancing to tone polishing or delivery."
            ),
            "invariants": [
                "coherent == True iff external_contradiction_count == 0.",
                "Every blocked crisis draft preserves its exact contradictions[] list and SRT1 continuity anchor.",
            ],
            "allowed_adaptations": (
                "Distinguishes NO_ACTIVE_CRISIS_COHERENCE_CLEAR (peacetime) from "
                "CRISIS_SINGLE_VOICE_COHERENCE_VERIFIED (active incident aligned) for crisp audit reporting."
            ),
            "error_recovery": (
                "Route via RP-02 and ESC-02 to BIO-30 Triage and Pulse; after ledger-aligned revision, "
                "human owner must re-sign the new draft SHA-256 before re-entering STG-01."
            ),
            "exception_branches": [
                "BR-02 -> STOP-02 halt on any contradiction (TC-004); clean pass verified by TC-005.",
            ],
        },
        {
            "step_id": "STP-05",
            "stage_ref": "STG-03",
            "operation": (
                "Partition incoming NotificationSignal batch under Vol XII Sec 118.18: route CRITICAL and "
                "HIGH signals to immediate_dispatch and route LOW and INFO signals to batched_executive_digest "
                "(HEU-04, DP-05)."
            ),
            "required_input": ["ART-02 (cleared coherence proof)", "IN-03 (notification_signal_batch)"],
            "method_or_methodology": "MET-03 (Vol XII Sec 118.18 Executive Attention-Protected Signal Batching Method)",
            "responsible_capability": "TCAP-03 (route_attention_protected_signal_batch) / SKL-04",
            "expected_output": "Two disjoint routed lists: immediate_dispatch[] (CRITICAL/HIGH) and batched_executive_digest[] (LOW/INFO).",
            "completion_condition": (
                "Every signal in IN-03 has been normalized by urgency and placed into exactly one output queue "
                "with zero dropped signals and zero CRITICAL/HIGH alerts delayed."
            ),
            "executable_step_logic": (
                "Initialize immediate=[], batched=[]. For each signal s in (signals or []): "
                "urg = (s.urgency or '').strip().upper(); build item={signal_id, source_organ, urgency: urg, summary}; "
                "IF urg in {'CRITICAL', 'HIGH'} -> immediate.append(item) ELSE -> batched.append(item)."
            ),
            "rationale": (
                "Operationalizes DP-P4 and MM-04 (BEGS Vol XII Sec 118.18) so executives receive active "
                "intrusion probes, outages, and runway warnings immediately without drowning in routine "
                "backup checksums or minor seat-optimization chatter."
            ),
            "invariants": [
                "Zero CRITICAL or HIGH signals may ever be placed in batched_executive_digest.",
                "Zero LOW or INFO signals may ever trigger immediate_dispatch.",
                "len(immediate) + len(batched) == len(signals) strictly (zero silent drops).",
            ],
            "allowed_adaptations": (
                "None/empty IN-03 defaults safely to empty queues; whitespace and lowercase urgency inputs "
                "are normalized cleanly via strip().upper()."
            ),
            "error_recovery": (
                "If VER-03 detects urgency leakage across queues, invoke RP-03 to re-partition deterministically "
                "from raw IN-03 records."
            ),
            "exception_branches": [
                "BR-03 routes LOW/INFO into batched_executive_digest (TC-006); all-urgent batches dispatch 100% immediately (TC-007).",
            ],
        },
        {
            "step_id": "STP-06",
            "stage_ref": "STG-03",
            "operation": (
                "Compute exact immediate_dispatch_count, batched_digest_count, and "
                "notification_batching_efficiency_pct, emitting ART-03 Attention Routing Plan."
            ),
            "required_input": ["STP-05 immediate_dispatch[] and batched_executive_digest[]"],
            "method_or_methodology": "MET-03 (Vol XII Sec 118.18 Executive Attention-Protected Signal Batching Method)",
            "responsible_capability": "TCAP-03 (route_attention_protected_signal_batch) / SKL-04",
            "expected_output": "ART-03 (Sec 118.18 Attention Routing Plan with status ATTENTION_PROTECTED_ROUTING_COMPLETE).",
            "completion_condition": (
                "Exact counts and 2-decimal notification_batching_efficiency_pct computed without "
                "divide-by-zero and packaged into ART-03."
            ),
            "executable_step_logic": (
                "total = len(signals); batch_eff = round((len(batched) / total) * 100.0, 2) if total > 0 else 100.0; "
                "emit ART-03 with status='ATTENTION_PROTECTED_ROUTING_COMPLETE', total_signals=total, "
                "immediate_dispatch_count=len(immediate), batched_digest_count=len(batched), "
                "notification_batching_efficiency_pct=batch_eff, immediate_dispatch=immediate, "
                "batched_executive_digest=batched."
            ),
            "rationale": (
                "Quantifies Relay's BIO-24 Vital Sign (Notification Noise / Batching Efficiency under BEGS "
                "Vol XII) for every communications cycle and feeds SRT1 continuity anchors."
            ),
            "invariants": [
                "0.0 <= notification_batching_efficiency_pct <= 100.0.",
                "total == 0 always returns 100.0 cleanly (zero ZeroDivisionError risk).",
            ],
            "allowed_adaptations": (
                "Rounding strictly fixed at 2 decimal places for deterministic test reproducibility."
            ),
            "error_recovery": (
                "Invoke RP-03 if VER-03 detects arithmetic or count conservation mismatch."
            ),
            "exception_branches": [
                "All-urgent waves cleanly report 0.0% batching efficiency without error (TC-007).",
            ],
        },
        {
            "step_id": "STP-07",
            "stage_ref": "STG-04",
            "operation": (
                "Audit message body_text for non-emptiness and scan against MISLEADING_OR_TONE_DEFECT_TOKENS "
                "under Original 24 Principles #9, #12-#14, and #24 (HEU-05, MM-05)."
            ),
            "required_input": ["IN-01 (comms_envelope.body_text)", "IN-04 (srt1_tone_and_comms_history)"],
            "method_or_methodology": "MET-04 (Plain-English Clarity & Non-Misleading Tone Rubric Method)",
            "responsible_capability": "TCAP-04 (verify_plain_english_clarity_and_tone) / SKL-05",
            "expected_output": "Defect issues[] list and boolean clarity_passed evaluation for DEC-04.",
            "completion_condition": (
                "body_text trimmed and verified non-empty; every token in MISLEADING_OR_TONE_DEFECT_TOKENS "
                "checked case-insensitively."
            ),
            "executable_step_logic": (
                "txt = (body_text or '').strip(); IF not txt -> flag issues=['empty_message_body'], clarity_passed=False. "
                "ELSE scan lower = txt.lower() for tokens in {'guaranteed_100_percent_forever', 'risk_free_promise', "
                "'blame_customer', 'unverified_rumor', 'zero_chance_of_failure', 'secret_backdoor'}; "
                "IF matched -> flag issues=sorted(matched), clarity_passed=False ELSE clarity_passed=True."
            ),
            "rationale": (
                "Enforces DP-P5 and Original 24 Principle #24 (zero misleading or ambiguous phrasing) so "
                "stakeholder drafts remain honest, calm, plain-English, and legally defensible."
            ),
            "invariants": [
                "Empty or whitespace-only body_text never passes clarity.",
                "Any misleading over-promise or customer-blaming token strictly forces clarity_passed == False.",
            ],
            "allowed_adaptations": (
                "Supports multilingual plain-English/locale tone context supplied via IN-04 SRT1 owner norms "
                "without ever permitting misleading absolutist guarantees."
            ),
            "error_recovery": (
                "Invoke RP-04 returning the exact sorted issues[] tokens so the drafter or Human Owner "
                "rewrites offending phrasing cleanly."
            ),
            "exception_branches": [
                "BR-04 -> CLARITY_OR_TONE_REVISION_REQUIRED on empty body or misleading/hostile tokens (TC-008).",
            ],
        },
        {
            "step_id": "STP-08",
            "stage_ref": "STG-04",
            "operation": (
                "Emit ART-04 Plain-English Clarity & Tone Audit recording PLAIN_ENGLISH_CLARITY_AND_TONE_VERIFIED "
                "with word_count or CLARITY_OR_TONE_REVISION_REQUIRED with exact rationale and defect list."
            ),
            "required_input": ["STP-07 clarity_passed, issues[], and trimmed body_text"],
            "method_or_methodology": "MET-04 (Plain-English Clarity & Non-Misleading Tone Rubric Method)",
            "responsible_capability": "TCAP-04 (verify_plain_english_clarity_and_tone) / SKL-05",
            "expected_output": "ART-04 (Plain-English Clarity & Tone Audit).",
            "completion_condition": (
                "DEC-04 status emitted deterministically alongside issues[] and word_count (on pass) or "
                "explicit Original 24 Principles rationale (on revision required)."
            ),
            "executable_step_logic": (
                "IF clarity_passed -> emit ART-04 {status: 'PLAIN_ENGLISH_CLARITY_AND_TONE_VERIFIED', "
                "clarity_passed: True, word_count: len(txt.split()), issues: []}. "
                "ELSE emit ART-04 {status: 'CLARITY_OR_TONE_REVISION_REQUIRED', clarity_passed: False, "
                "issues: issues, rationale: 'Draft contains misleading over-promise or adversarial tone "
                "violating Original 24 Principles #12-#14 & #24.'}."
            ),
            "rationale": (
                "Creates a clean, actionable editorial verdict that feeds DEC-05 and preserves high owner "
                "draft-acceptance rates."
            ),
            "invariants": [
                "PLAIN_ENGLISH_CLARITY_AND_TONE_VERIFIED is emitted iff clarity_passed == True and issues == [].",
            ],
            "allowed_adaptations": (
                "Word count metric provides concise executive brevity telemetry for offline C-26 tracking."
            ),
            "error_recovery": (
                "Invoke RP-04 to return offending tokens cleanly; revised external drafts must re-obtain "
                "fresh Human Owner SHA-256 approval at STG-01."
            ),
            "exception_branches": [
                "BR-04 on defect (TC-008); clean grounded pass verified by TC-009.",
            ],
        },
        {
            "step_id": "STP-09",
            "stage_ref": "STG-05",
            "operation": (
                "Synthesize final routing status under DEC-05: emit COMMS_VERIFIED_AND_ROUTED_CLEANLY iff "
                "ART-01 auth cleared, ART-02 crisis coherence passed, and ART-04 clarity_passed == True; "
                "otherwise emit CLARITY_OR_TONE_REVISION_REQUIRED."
            ),
            "required_input": ["ART-01", "ART-02", "ART-03", "ART-04"],
            "method_or_methodology": "MET-05 (Comms Routing Packaging & SRT1 Relational Continuity Method)",
            "responsible_capability": "TCAP-05 (assemble_comms_routing_package) / SKL-06",
            "expected_output": "Deterministic final_status binding all four upstream governance checks.",
            "completion_condition": (
                "final_status matches DEC-05 truth table strictly with zero optimistic overrides."
            ),
            "executable_step_logic": (
                "Verify auth['permitted'] == True and coherence['coherent'] == True; "
                "final_status = 'COMMS_VERIFIED_AND_ROUTED_CLEANLY' if clarity['clarity_passed'] else "
                "'CLARITY_OR_TONE_REVISION_REQUIRED'."
            ),
            "rationale": (
                "Prevents partially defective drafts (e.g., owner-approved but containing misleading hype "
                "tokens) from being marked cleanly verified."
            ),
            "invariants": [
                "COMMS_VERIFIED_AND_ROUTED_CLEANLY is unreachable unless ART-01, ART-02, and ART-04 all passed.",
            ],
            "allowed_adaptations": (
                "None — binary fail-closed composition across upstream stage verdicts."
            ),
            "error_recovery": (
                "Invoke RP-05 if VER-05 detects status mismatch between ART-04 and ART-05."
            ),
            "exception_branches": [
                "BR-04 propagates CLARITY_OR_TONE_REVISION_REQUIRED cleanly without emitting false clearance.",
            ],
        },
        {
            "step_id": "STP-10",
            "stage_ref": "STG-05",
            "operation": (
                "Assemble ART-05 Comms Receipt attaching human_gate attestation, cross-organ alert directives "
                "(DEC-06), auth/coherence/clarity proofs, and executive attention-batching summary."
            ),
            "required_input": ["STP-09 final_status", "ART-01", "ART-02", "ART-03", "ART-04"],
            "method_or_methodology": "MET-05 (Comms Routing Packaging & SRT1 Relational Continuity Method)",
            "responsible_capability": "TCAP-05 (assemble_comms_routing_package) / SKL-06",
            "expected_output": "ART-05 (Assembled Comms Receipt ready for STG-06 VER-01..VER-06 verification).",
            "completion_condition": (
                "ART-05 contains workspace_id, message_id, final_status, auth_gate, crisis_coherence, "
                "clarity_audit, attention_routing, and human_gate attestation."
            ),
            "executable_step_logic": (
                "Package dictionary binding workspace_id, message_id, final_status, auth_gate=ART-01, "
                "crisis_coherence=ART-02, clarity_audit=ART-04, attention_routing=ART-03, and "
                "human_gate='HUMAN_OWNER_APPROVED_FOR_EXTERNAL_OR_INTERNAL_CONTRACT_ROUTED'; evaluate "
                "DEC-06 partner routing flags (Cipher/Aegis, Triage/Pulse, Canon/Vera)."
            ),
            "rationale": (
                "Unifies all intermediate proofs into one auditable BEGS Volume IX envelope so Human Owner "
                "and Vera (BIO-16) can inspect complete governance lineage at a glance."
            ),
            "invariants": [
                "ART-05 never omits human_gate attestation or computed SHA-256 provenance.",
                "ART-05 never echoes raw exfiltrated secrets.",
            ],
            "allowed_adaptations": (
                "Attaches cross-organ alert metadata cleanly when DEC-06 classifies non-routine partner alerts."
            ),
            "error_recovery": (
                "Invoke RP-05 if any mandatory receipt field is missing during STG-06 audit."
            ),
            "exception_branches": [
                "Missing required receipt sub-proofs route to BR-05 bounded repair (max 2 loops).",
            ],
        },
        {
            "step_id": "STP-11",
            "stage_ref": "STG-06",
            "operation": (
                "Execute independent 6-point reflexive verification (VER-01..VER-06 / CHK-01..CHK-06) "
                "auditing Sec 122.4 auth/DLP/approval, Sec 119.8 zero contradictions, Sec 118.18 attention "
                "batching, plain-English clarity, human-gate attestation, and 4-field SRT1 trace readiness."
            ),
            "required_input": ["ART-01", "ART-02", "ART-03", "ART-04", "ART-05"],
            "method_or_methodology": "MET-05 (Comms Routing Packaging & SRT1 Relational Continuity Method)",
            "responsible_capability": "TCAP-05 + K-17 VER-01..VER-06 Audit Suite / SKL-01..SKL-06",
            "expected_output": "Per-check VER-01..VER-06 PASS/FAIL audit matrix for DEC-07.",
            "completion_condition": (
                "All 6 verification steps (VER-01..VER-06) evaluated explicitly with recorded pass/fail "
                "evidence and zero skipped checks."
            ),
            "executable_step_logic": (
                "Run VER-01 (auth/DLP/SHA-256), VER-02 (external_contradiction_count == 0), VER-03 "
                "(CRITICAL/HIGH immediate & LOW/INFO batched), VER-04 (clarity rubric), VER-05 (human_gate "
                "attached on every external broadcast), VER-06 (all 4 SRT1 REASONING trace fields populated)."
            ),
            "rationale": (
                "Enforces I-18 self-critique protocol before emission so no contradictory, unauthenticated, "
                "unbatched, or trace-incomplete receipt ever leaves Relay."
            ),
            "invariants": [
                "All 6 checks VER-01..VER-06 must execute unconditionally on every cycle.",
                "Any VER-01 or VER-02 failure blocks COMMS_VERIFIED_AND_ROUTED_CLEANLY unconditionally.",
            ],
            "allowed_adaptations": (
                "Lawful early halts (STOP-01/02/05) verify VER-01/VER-02 halt correctness and VER-06 SRT1 "
                "trace completeness cleanly."
            ),
            "error_recovery": (
                "Route recoverable defects (retry_count < 2) into STP-12 bounded repair; escalate "
                "unrecoverable or exhausted defects via ESC-04 and STOP-03."
            ),
            "exception_branches": [
                "BR-05 -> RP-01..RP-05 bounded repair if DEC-07 == ROLLBACK_REPAIR.",
                "ESC-04 + STOP-03 if DEC-07 == ESCALATE_DEFECT after 2 repair loops.",
            ],
        },
        {
            "step_id": "STP-12",
            "stage_ref": "STG-06",
            "operation": (
                "Execute bounded rollback repair (RP-01..RP-05, strictly max 2 iterations) on any "
                "recoverable VER failure, re-verify, and emit ART-06 Reflexive Verification Audit Log."
            ),
            "required_input": ["STP-11 VER-01..VER-06 audit results", "retry_count"],
            "method_or_methodology": "MET-05 (Comms Routing Packaging & SRT1 Relational Continuity Method)",
            "responsible_capability": "TCAP-05 + K-20 Bounded Repair Controller / SKL-06",
            "expected_output": "ART-06 (Reflexive Verification Audit Log confirming 6/6 VER PASS or lawful STOP-03 escalation).",
            "completion_condition": (
                "Either all 6 VER-01..VER-06 checks record PASS within <= 2 repair loops, OR persistent "
                "defect cleanly halts at STOP-03 + ESC-04."
            ),
            "executable_step_logic": (
                "IF all VER-01..VER-06 PASS -> emit ART-06 PASS. "
                "ELIF defect is recoverable AND retry_count < 2 -> increment retry_count, invoke mapped "
                "repair path (RP-01..RP-05), and re-run STP-11. "
                "ELSE -> emit ART-06 FAIL, trigger ESC-04, and halt fail-closed at STOP-03."
            ),
            "rationale": (
                "Prevents infinite retry loops and enforces K-20 bounded repair discipline: STOP-02/STOP-05 "
                "sovereignty halts never auto-retry, while recoverable formatting/partition defects repair cleanly."
            ),
            "invariants": [
                "retry_count never exceeds 2.",
                "STOP-02 (broadcast approval / crisis contradiction) and STOP-05 (auth / DLP / consent) never auto-retry.",
            ],
            "allowed_adaptations": (
                "Targeted repair invokes only the specific RP-01..RP-05 path corresponding to the failing VER check."
            ),
            "error_recovery": (
                "Exhausted repair budget (retry_count == 2 with persistent FAIL) terminates cleanly at STOP-03 "
                "with full ART-06 diagnostic dump routed to ESC-04."
            ),
            "exception_branches": [
                "BR-05 bounded retry loop -> STOP-03 + ESC-04 on exhaustion.",
            ],
        },
        {
            "step_id": "STP-13",
            "stage_ref": "STG-07",
            "operation": (
                "Assemble FINAL-ART-01 Relay Verified Communications & Attention-Protected Routing Receipt "
                "populating all 7 required K-16 sections and NOT_CERTIFIED L0 governance banner."
            ),
            "required_input": ["ART-01", "ART-02", "ART-03", "ART-04", "ART-05", "ART-06"],
            "method_or_methodology": "MET-05 (Comms Routing Packaging & SRT1 Relational Continuity Method)",
            "responsible_capability": "TCAP-05 (assemble_comms_routing_package) / SKL-06",
            "expected_output": "FINAL-ART-01 (7-section Relay Verified Communications & Attention-Protected Routing Receipt).",
            "completion_condition": (
                "All 7 K-16 required sections populated, HUMAN_GATED_EXTERNAL_BROADCASTS + Vol XII Sec "
                "118.18/119.8 + Vol XIII Sec 122.4 + NOT_CERTIFIED L0 banner attached, and ART-06 PASS confirmed."
            ),
            "executable_step_logic": (
                "Confirm DEC-07 == PASS_RELEASE from ART-06; compile Sections 1..7 of FINAL-ART-01 "
                "(Headline Status/Channel/Message ID, Sec 122.4 Auth/DLP/SHA-256 Proof, Sec 119.8 Crisis "
                "Coherence Proof, Sec 118.18 Attention Routing Plan, Plain-English Clarity Audit, Human Owner "
                "Sign-Off Gate, and SRT1 4-Field Trace) with explicit L0 NOT_CERTIFIED banner."
            ),
            "rationale": (
                "Operationalizes K-16 and Original 24 Principle #13 (crisp response format) so executives "
                "and sibling organs receive standardized, auditable, zero-jargon communication receipts."
            ),
            "invariants": [
                "FINAL-ART-01 never claims CERTIFIED status while C-25 remains NOT_CERTIFIED.",
                "All 7 required K-16 sections must be present and non-empty.",
            ],
            "allowed_adaptations": (
                "Tailors executive digest summary density to IN-04 SRT1 owner format preferences while "
                "preserving all 7 mandatory audit sections."
            ),
            "error_recovery": (
                "Invoke RP-05 if any required section is missing; halt at STOP-03 if unrecoverable."
            ),
            "exception_branches": [
                "DEC-06 attaches typed Volume IX partner notifications for Cipher/Aegis, Triage/Pulse, or Canon/Vera.",
            ],
        },
        {
            "step_id": "STP-14",
            "stage_ref": "STG-07",
            "operation": (
                "Persist approved/blocked communication lineage, crisis alignment status, batching efficiency "
                "%, and complete 4-field SRT1 REASONING trace into workspace-scoped SRT1 relational memory."
            ),
            "required_input": ["FINAL-ART-01", "ART-01", "ART-02", "ART-03", "ART-06", "IN-04 (srt1_tone_and_comms_history)"],
            "method_or_methodology": "MET-05 (Comms Routing Packaging & SRT1 Relational Continuity Method)",
            "responsible_capability": "TCAP-05 (assemble_comms_routing_package) / SKL-06",
            "expected_output": "Workspace-scoped SRT1 relational comms checkpoint containing all 4 non-empty REASONING trace fields.",
            "completion_condition": (
                "srt1_reasoning_trace populates non-empty thought_process, decision_rationale, "
                "rejected_alternatives, and continuity_anchors (workspace, msg, coherence/stop, batch_eff, "
                "agent:BIO-24_RELAY) verified by VER-06."
            ),
            "executable_step_logic": (
                "Construct srt1_reasoning_trace = {thought_process: summary of auth/coherence/batching/clarity "
                "outcomes, decision_rationale: governance justification preserving zero contradictions & human "
                "sovereignty, rejected_alternatives: explicit list of rejected unsafe paths, continuity_anchors: "
                "[f'workspace:{workspace_id}', f'msg:{message_id}', f'coherence:{status}', f'batch_eff:{pct}%', "
                "'agent:BIO-24_RELAY']}; verify all 4 fields non-empty (VER-06) and emit checkpoint."
            ),
            "rationale": (
                "Closes BEGS Phase-5 regenerative feedback (DP-P6) so multi-hour incident threads, executive "
                "digest histories, and blocked security/coherence events maintain full continuity across runs "
                "without any automatic self-modification."
            ),
            "invariants": [
                "All 4 SRT1 fields (thought_process, decision_rationale, rejected_alternatives, continuity_anchors) must be populated on EVERY run including STOP halts.",
                "Zero raw secret/exfil strings may ever be written into SRT1.",
                "Zero runtime self-modification of BIO-24 rules or weights.",
            ],
            "allowed_adaptations": (
                "Continuity anchors adapt cleanly between cleared runs (coherence + batch_eff) and early "
                "halts (stop code or crisis coherence block)."
            ),
            "error_recovery": (
                "Invoke RP-05 if VER-06 detects any missing or empty SRT1 field; halt at STOP-03 + ESC-04 "
                "if trace construction fails persistently."
            ),
            "exception_branches": [
                "Verified end-to-end by TC-010 confirming all 4 SRT1 fields are present and non-empty.",
            ],
        },
    ]

    # =========================================================================
    # 6. K-09.methodologies — preserve & deepen all 4 organs + add
    #    compatibility_and_conflicts + rich adaptation_and_limitations (MET-01..MET-05)
    # =========================================================================
    met_enrichments: Dict[str, Dict[str, Any]] = {
        "MET-01": {
            "compatibility_and_conflicts": {
                "compatible_with": [
                    "MET-02 (Vol XII Sec 119.8 Single-Voice Crisis-Coherence Alignment Method — runs strictly after MET-01 clears sender auth, DLP/consent, and owner SHA-256 approval)",
                    "MET-03 (Vol XII Sec 118.18 Executive Attention-Protected Signal Batching Method — shares workspace-isolated envelope routing without overlapping external broadcast locks)",
                    "MET-04 (Plain-English Clarity & Non-Misleading Tone Rubric Method — audits clean, authenticated message bodies post-MET-01)",
                    "MET-05 (Comms Routing Packaging & SRT1 Relational Continuity Method — packages MET-01 ART-01 proofs and halted STOP-01/02/05 SRT1 traces)",
                    "Cipher (BIO-22) cryptographic key/transport signing and Canon (BIO-15) / Vera (BIO-16) recipient consent verification",
                ],
                "conflicts_with": [
                    "Autonomous unapproved external mass-emailers or auto-send customer broadcast pipelines (directly violates DP-P2 and STOP-02 human sovereignty)",
                    "Implicit-trust internal message buses accepting unsigned critical_directive, crisis_lockdown, or executive_override envelopes (violates BEGS Vol XIII Sec 122.4 and STOP-05)",
                    "Post-approval mutable draft templating that edits text after Human Owner SHA-256 sign-off without re-signing",
                ],
            },
            "adaptation_and_limitations": (
                "Adaptation: Automatically enforces workspace isolation (STOP-01) across all channels, applies "
                "Vol XIII Sec 122.4 SHA-256 sender verification specifically to CRITICAL_INTERNAL_TYPES "
                "(critical_directive, crisis_lockdown, executive_override), and applies dual-lock outbound DLP/"
                "consent (STOP-05) plus Human Owner SHA-256 cryptographic approval (STOP-02) specifically to "
                "EXTERNAL_CHANNEL_TYPES (external_email, public_statement, legal_notice, customer_broadcast, "
                "press_release), while allowing routine internal_digest handoffs to flow cleanly at L3 read/format "
                "authority. When blocking an unapproved external draft at STOP-02, exposes expected_draft_sha256 "
                "so the Human Owner can inspect and sign the exact immutable digest cleanly. "
                "Limitations: Local harness authentication relies on deterministic canonical SHA-256 digest "
                "binding (compute_message_sha256) and static EXFIL_PATTERNS scanning rather than live rotating "
                "HMAC/Ed25519 organ certificates or deep semantic DLP classifiers; obfuscated/encoded credential "
                "exfiltration and live SMTP/Slack dispatch enforcement require runtime integration with Cipher "
                "(BIO-22), Axon (BIO-21), and Canon (BIO-15) prior to Volume XIV certification."
            ),
            "ontology_extra_limits": (
                "Complements runtime TLS, mTLS, and rotating asymmetric key management via Cipher (BIO-22); "
                "cannot validate off-channel verbal consent without explicit Canon (BIO-15) attestation."
            ),
        },
        "MET-02": {
            "compatibility_and_conflicts": {
                "compatible_with": [
                    "MET-01 (receives authenticated, DLP-clean CommsEnvelope and ART-01 proof prior to crisis ledger auditing)",
                    "MET-03 (coordinates active-crisis CRITICAL/HIGH immediate dispatch alongside single-voice external updates)",
                    "MET-04 (passes factually coherent active-crisis drafts into plain-English clarity & tone verification)",
                    "MET-05 (commits external_contradiction_count == 0 proof and crisis thread anchors into FINAL-ART-01 and SRT1)",
                    "BIO-30 Triage (Crisis), PULSE-REF (Pulse), and BIO-16 Vera (Audit) canonical CrisisFactLedger governance",
                ],
                "conflicts_with": [
                    "Decentralized per-organ customer incident messaging where sibling agents publish independent ETAs or recovery claims without querying CrisisFactLedger (violates BEGS Vol XII Sec 119.8)",
                    "Optimistic PR spin workflows that announce 'all systems 100% restored' or 'zero downtime occurred' before Triage formally updates canonical_status",
                    "Cached stale-status auto-responders that ignore live crisis_active state transitions",
                ],
            },
            "adaptation_and_limitations": (
                "Adaptation: Operates in two clean regimes — peacetime (crisis_active == False), which clears "
                "instantly as NO_ACTIVE_CRISIS_COHERENCE_CLEAR with external_contradiction_count == 0, and "
                "active-incident mode (crisis_active == True), which enforces strict zero-contradiction alignment "
                "against ledger.prohibited_contradictory_phrases and mandatory verbatim inclusion of "
                "ledger.canonical_status, emitting BLOCKED_CRISIS_CONTRADICTION_SEC_119_8 (STOP-02) with exact "
                "contradictions[] tokens on any deviation. "
                "Limitations: Deterministic case-insensitive substring matching catches explicit contradictions "
                "and status omissions reliably (TC-004, TC-005), but cannot independently detect subtle "
                "euphemistic or paraphrased contradictions outside prohibited_contradictory_phrases, nor can "
                "it detect a stale CrisisFactLedger if BIO-30 Triage and Pulse have not updated IN-02; deep "
                "semantic NLI contradiction auditing remains tracked as REASONING_GAP in C-16."
            ),
            "ontology_extra_limits": (
                "Requires BIO-30 Triage and Pulse to maintain live, accurate canonical_status and "
                "prohibited_contradictory_phrases in IN-02; Relay never invents or edits incident ground truth."
            ),
        },
        "MET-03": {
            "compatibility_and_conflicts": {
                "compatible_with": [
                    "MET-01 (operates inside the same isolated workspace_id without interfering with Sec 122.4 or STOP-02 locks)",
                    "MET-02 (ensures CRITICAL incident status notifications dispatch immediately while routine digests stay batched during active crises)",
                    "MET-04 (applies crisp plain-English formatting to batched executive digest summaries)",
                    "MET-05 (records exact immediate_dispatch_count, batched_digest_count, and notification_batching_efficiency_pct in FINAL-ART-01 and SRT1)",
                    "Synapse (BIO-23) normalized cross-organ event streams across all 36 biological agents",
                ],
                "conflicts_with": [
                    "Unbatched firehose real-time notification pushers that interrupt human executives on every LOW/INFO agent completion event (violates BEGS Vol XII Sec 118.18)",
                    "Blanket quiet-hours suppression rules that delay or mute CRITICAL/HIGH intrusion, outage, or runway alarms",
                    "Opaque priority dropping that discards LOW/INFO signals silently instead of consolidating them into batched_executive_digest",
                ],
            },
            "adaptation_and_limitations": (
                "Adaptation: Handles arbitrary batch compositions deterministically — mixed urgency streams "
                "partition cleanly (e.g., 1 CRITICAL + 3 LOW/INFO -> 75.0% efficiency in TC-006), all-urgent "
                "crisis waves dispatch 100% immediately with 0% batching and zero false errors (TC-007), and "
                "empty signal queues return 100.0% batching efficiency cleanly without divide-by-zero. "
                "Limitations: Partition accuracy relies on honest upstream urgency tagging from sibling organs; "
                "chronic 'urgency inflation' (e.g., an organ tagging routine INFO summaries as HIGH) is not "
                "auto-downgraded at runtime to avoid risking suppression of a real emergency, and must instead "
                "be surfaced via offline C-26 telemetry reviews with Information Nexus and Pulse."
            ),
            "ontology_extra_limits": (
                "Relies on honest upstream urgency tags across all 36 sibling organs; live digest scheduling "
                "cadence and channel delivery connectors await runtime deployment (C-16 TOOL_GAP)."
            ),
        },
        "MET-04": {
            "compatibility_and_conflicts": {
                "compatible_with": [
                    "MET-01 (audits only DLP-clean, authenticated message bodies so secret scrubbing never conflicts with readability checks)",
                    "MET-02 (preserves exact canonical_status wording from CrisisFactLedger while checking clarity and non-misleading tone)",
                    "MET-03 (ensures batched executive digest prose remains concise and jargon-free)",
                    "MET-05 (governs DEC-05 final_status transition between COMMS_VERIFIED_AND_ROUTED_CLEANLY and CLARITY_OR_TONE_REVISION_REQUIRED)",
                    "BIO-04 Aura (internal culture voice) and BIO-31 Echo (external brand sentiment calibration)",
                ],
                "conflicts_with": [
                    "Aggressive hype-marketing copywriters injecting absolutist guarantees ('guaranteed_100_percent_forever', 'risk_free_promise', 'zero_chance_of_failure') (violates Original 24 Principle #24)",
                    "Defensive or adversarial support scripts containing customer-blaming phrasing ('blame_customer') or unverified speculation ('unverified_rumor')",
                    "Empty or opaque raw technical dump broadcasts lacking plain-English clarity",
                ],
            },
            "adaptation_and_limitations": (
                "Adaptation: Verifies non-empty trimmed prose, scans case-insensitively against "
                "MISLEADING_OR_TONE_DEFECT_TOKENS, computes exact word_count on verified prose, and returns "
                "sorted offending defect tokens plus Original 24 Principles rationale when revision is required "
                "(TC-008, TC-009). Incorporates workspace SRT1 tone preferences (IN-04) without compromising "
                "factual honesty. "
                "Limitations: Deterministic lexical token checking catches explicit hype, blame, and rumor "
                "markers with 100% reproducibility, but nuanced idiomatic multilingual tone, subtle legal "
                "implications, and cultural empathy under high-emotion crises still require collaboration with "
                "Aura (BIO-04), Echo (BIO-31), Canon (BIO-15), and final Human Owner judgment."
            ),
            "ontology_extra_limits": (
                "Nuanced statutory disclosure phrasing belongs to Canon (BIO-15) and Human Legal Counsel; "
                "deep multilingual idiomatic nuances are audited during Volume XIV tone-rubric qualification."
            ),
        },
        "MET-05": {
            "compatibility_and_conflicts": {
                "compatible_with": [
                    "MET-01..MET-04 (consumes ART-01..ART-04 sequentially to synthesize ART-05, ART-06, FINAL-ART-01, and SRT1 checkpoint)",
                    "K-17 VER-01..VER-06 verification suite and K-20 RP-01..RP-05 bounded repair controller",
                    "BEGS Volume IX typed inter-agent message envelopes and Volume XI SRT1 relational memory",
                    "BIO-16 Vera (Audit) provenance inspection and PULSE-REF executive governance logging",
                ],
                "conflicts_with": [
                    "Stateless fire-and-forget message dispatchers that emit communications without recording SHA-256 provenance, crisis alignment status, or 4-field SRT1 reasoning traces",
                    "Unbounded auto-retry loops attempting to bypass STOP-02 or STOP-05 halts automatically",
                    "Runtime self-modifying agents that mutate their own DLP lexicons, crisis gates, or tone rules without offline founder approval (violates C-26 safeguard)",
                ],
            },
            "adaptation_and_limitations": (
                "Adaptation: Emits complete 4-field SRT1 REASONING traces (thought_process, decision_rationale, "
                "rejected_alternatives, continuity_anchors) on BOTH cleared runs (TC-010) and early fail-closed "
                "halts (STOP-01, STOP-02, STOP-05), ensuring every blocked spoofing attempt, secret leak, "
                "unapproved broadcast, and crisis contradiction leaves an auditable relational footprint. "
                "Enforces strict bounded repair (max 2 retries) for recoverable clarity/formatting defects while "
                "never auto-retrying sovereignty halts. "
                "Limitations: Local harness packaging produces verified in-memory Python/JSON receipt structures "
                "(FINAL-ART-01); live persistent SRT1 database commits, Volume IX HMAC broker publishing, and "
                "human-approved SMTP/Slack/webhook dispatch adapters await runtime deployment (C-16 TOOL_GAP)."
            ),
            "ontology_extra_limits": (
                "Live persistent SRT1 writes and external SMTP/Slack/webhook dispatch adapters remain "
                "SPECIFIED_NOT_IMPLEMENTED_IN_LOCAL_HARNESS until runtime deployment and Volume XIV certification."
            ),
        },
    }

    for met in mkh_secs["K-09"]["methodologies"]:
        mid = met["method_id"]
        enr = met_enrichments[mid]
        met["compatibility_and_conflicts"] = enr["compatibility_and_conflicts"]
        met["adaptation_and_limitations"] = enr["adaptation_and_limitations"]
        if isinstance(met.get("ontology", {}).get("limits"), list):
            if enr["ontology_extra_limits"] not in met["ontology"]["limits"]:
                met["ontology"]["limits"].append(enr["ontology_extra_limits"])

    # =========================================================================
    # 7. K-11.branching_rules — all 4 canonical fields per rule (BR-01..BR-05)
    # =========================================================================
    mkh_secs["K-11"]["branching_rules"] = [
        {
            "branch_id": "BR-01",
            "condition": (
                "DEC-01 != COMMS_AUTH_AND_APPROVAL_CLEARED (blank workspace_id, unsigned/forged critical "
                "internal directive per Vol XIII Sec 122.4, outbound secret/PII exfiltration or missing "
                "recipient consent, or external broadcast lacking human_owner_approved == True and exact "
                "matching approved_draft_sha256)."
            ),
            "target_state": (
                "Immediate fail-closed short-circuit halt at STOP-01 (BLOCKED_MISSING_WORKSPACE), STOP-05 "
                "(BLOCKED_UNAUTHENTICATED_CRITICAL_DIRECTIVE_SEC_122_4 or BLOCKED_OUTBOUND_EXFILTRATION_OR_NO_CONSENT) "
                "+ ESC-01/ESC-03 alert to Cipher (BIO-22), Aegis (BIO-29), Canon (BIO-15), and Vera (BIO-16), "
                "or STOP-02 (BLOCKED_UNAPPROVED_EXTERNAL_BROADCAST) exposing expected_draft_sha256 for Human Owner sign-off."
            ),
            "fallback": (
                "Emit complete halted receipt containing stop_code, remediation guidance, and 4-field SRT1 "
                "REASONING trace with zero raw secret echo; invoke RP-01 to require upstream workspace binding, "
                "authenticated sender re-signing, secret scrubbing/consent verification, or explicit Human Owner "
                "SHA-256 signature before any re-submission."
            ),
        },
        {
            "branch_id": "BR-02",
            "condition": (
                "DEC-02 == BLOCKED_CRISIS_CONTRADICTION_SEC_119_8 (CrisisFactLedger.crisis_active == True "
                "and draft body_text either includes any prohibited_contradictory_phrases token or omits "
                "non-empty ledger.canonical_status)."
            ),
            "target_state": (
                "Immediate fail-closed STOP-02 crisis coherence hold (BLOCKED_CRISIS_CONTRADICTION_SEC_119_8) "
                "with human_gate = PULSE_AND_TRIAGE_CRISIS_ALIGNMENT_REQUIRED, triggering ESC-02 alignment "
                "with BIO-30 Triage and PULSE-REF (Pulse)."
            ),
            "fallback": (
                "Emit halted crisis receipt listing exact external_contradiction_count and contradictions[] "
                "tokens alongside 4-field SRT1 continuity trace; invoke RP-02 to align draft verbatim against "
                "the live CrisisFactLedger and re-obtain Human Owner SHA-256 approval at STG-01."
            ),
        },
        {
            "branch_id": "BR-03",
            "condition": (
                "NotificationSignal.urgency normalized uppercase is in {LOW, INFO} (or any non-CRITICAL/non-HIGH "
                "routine telemetry tag) during STG-03 executive attention routing."
            ),
            "target_state": (
                "Route signal cleanly into ART-03 batched_executive_digest queue under Vol XII Sec 118.18 "
                "while reserving immediate_dispatch strictly for CRITICAL and HIGH alerts."
            ),
            "fallback": (
                "If incoming signal batch is empty, return 0 immediate, 0 batched, and 100.0% "
                "notification_batching_efficiency_pct cleanly; if VER-03 detects any misrouted CRITICAL/HIGH "
                "signal inside batched_executive_digest, execute RP-03 deterministic re-partitioning immediately."
            ),
        },
        {
            "branch_id": "BR-04",
            "condition": (
                "DEC-04 == CLARITY_OR_TONE_REVISION_REQUIRED (empty/whitespace-only message body or one or "
                "more MISLEADING_OR_TONE_DEFECT_TOKENS detected under Original 24 Principles #9, #12-#14, #24)."
            ),
            "target_state": (
                "Lock DEC-05 final_status to CLARITY_OR_TONE_REVISION_REQUIRED (preventing "
                "COMMS_VERIFIED_AND_ROUTED_CLEANLY) and return exact sorted issues[] defect tokens and "
                "Original 24 Principles rationale inside ART-04 and FINAL-ART-01."
            ),
            "fallback": (
                "Invoke RP-04 to guide grounded plain-English rewrite removing hype guarantees or customer-blaming "
                "phrasing; for external channels, re-submit the revised draft through STG-01 for fresh Human Owner "
                "SHA-256 approval."
            ),
        },
        {
            "branch_id": "BR-05",
            "condition": (
                "DEC-07 == ROLLBACK_REPAIR (one or more recoverable VER-01..VER-06 verification checks failed "
                "at STG-06 with retry_count < 2, excluding hard sovereignty STOP-02/STOP-05 halts)."
            ),
            "target_state": (
                "Execute mapped targeted repair path (RP-01..RP-05), increment retry_count (strictly <= 2), "
                "and re-run full VER-01..VER-06 verification audit at STP-11 before permitting FINAL-ART-01 release."
            ),
            "fallback": (
                "If any VER-01..VER-06 check still fails after 2 bounded repair loops (retry_count >= 2), "
                "escalate immediately via ESC-04 with full ART-06 failure diagnostics and terminate fail-closed "
                "at STOP-03 without releasing FINAL-ART-01 or contaminating SRT1."
            ),
        },
    ]

    # =========================================================================
    # 8. K-14.tool_capabilities_required — all 12+ canonical fields (TCAP-01..TCAP-05)
    # =========================================================================
    mkh_secs["K-14"]["tool_capabilities_required"] = [
        {
            "capability_id": "TCAP-01",
            "name": "Sec 122.4 Sender Auth, Anti-Exfil & Outbound SHA-256 Gate",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": "08_Nervous_System_Technology_and_Information__Information_Nexus/BIO-24_Relay/tests/relay_comms_engine.py",
            "affordances": (
                "Computes deterministic canonical SHA-256 message digests (compute_message_sha256) binding "
                "workspace_id|sender_organ|recipient_group|body_text; verifies Vol XIII Sec 122.4 sender "
                "signatures on CRITICAL_INTERNAL_TYPES; scans EXTERNAL_CHANNEL_TYPES against EXFIL_PATTERNS "
                "and outbound_consent_verified; enforces Human Sovereign Owner cryptographic SHA-256 approval "
                "(enforce_sender_auth_outbound_gate_and_anti_exfil, REL-01)."
            ),
            "inputs": [
                "CommsEnvelope (IN-01: workspace_id, message_id, sender_organ, channel_type, recipient_group, body_text, sender_signature_sha256, outbound_consent_verified, human_owner_approved, approved_draft_sha256)",
            ],
            "outputs": [
                "ART-01 auth & approval proof dict {status, stop_code, permitted, channel_type, computed_sha256, optional matched_evidence / expected_signature_prefix / expected_draft_sha256 / required_remediation}",
            ],
            "invocation_conditions": (
                "Invoked unconditionally at STG-01 (STP-01, STP-02) as the mandatory first gate on 100% of "
                "Relay internal directive, executive digest, and external communication requests."
            ),
            "error_handling": (
                "Fails strictly closed: blank workspace -> STOP-01 (BLOCKED_MISSING_WORKSPACE); missing/forged "
                "critical directive signature -> STOP-05 (BLOCKED_UNAUTHENTICATED_CRITICAL_DIRECTIVE_SEC_122_4); "
                "exfil token or consent==False -> STOP-05 (BLOCKED_OUTBOUND_EXFILTRATION_OR_NO_CONSENT); "
                "missing/mismatched owner draft signature -> STOP-02 (BLOCKED_UNAPPROVED_EXTERNAL_BROADCAST)."
            ),
            "verification_requirements": (
                "VER-01 (CHK-01) and deterministic local-harness test cases TC-001 (unsigned critical directive), "
                "TC-002 (MASTER_KEY exfil & missing consent), TC-003 (unapproved customer broadcast), and TC-010."
            ),
            "access_control": (
                "Read-only deterministic verification inside Relay L0/L2/L3 boundary; zero authority to forge "
                "owner signatures, bypass consent checks, or dispatch external network packets."
            ),
            "permissible_alternatives_and_fallback": (
                "Manual cryptographic checksum verification, DLP secret-scrubbing checklist, Canon (BIO-15) "
                "consent sign-off, and explicit Human Owner email approval under MET-01 when local harness "
                "or live Volume IX broker is unavailable."
            ),
        },
        {
            "capability_id": "TCAP-02",
            "name": "Sec 119.8 Single-Voice Crisis-Coherence Auditor",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": "08_Nervous_System_Technology_and_Information__Information_Nexus/BIO-24_Relay/tests/relay_comms_engine.py",
            "affordances": (
                "Audits candidate message text deterministically against the live CrisisFactLedger "
                "(audit_crisis_coherence_against_fact_ledger, REL-02), detecting both prohibited contradictory "
                "phrases (e.g., 'all systems 100% restored') and omitted canonical_status wording during active "
                "incidents to enforce BEGS Vol XII Sec 119.8 single-voice alignment."
            ),
            "inputs": [
                "body_text (str from IN-01 CommsEnvelope)",
                "CrisisFactLedger (IN-02: crisis_active, canonical_status, canonical_eta, prohibited_contradictory_phrases)",
            ],
            "outputs": [
                "ART-02 coherence proof dict {status, coherent, external_contradiction_count, contradictions[], optional rationale}",
            ],
            "invocation_conditions": (
                "Invoked at STG-02 (STP-03, STP-04) immediately after TCAP-01 clears authentication and DLP/approval."
            ),
            "error_handling": (
                "When crisis_active == False, returns NO_ACTIVE_CRISIS_COHERENCE_CLEAR cleanly; when "
                "crisis_active == True and any contradiction or canonical_status omission is found, halts "
                "fail-closed at STOP-02 with BLOCKED_CRISIS_CONTRADICTION_SEC_119_8 and exact contradictions[]."
            ),
            "verification_requirements": (
                "VER-02 (CHK-02) and deterministic test cases TC-004 (blocks crisis contradictions), TC-005 "
                "(verifies single-voice pass with external_contradiction_count == 0), and TC-010."
            ),
            "access_control": (
                "Read-only ledger consumer; zero authority to mutate CrisisFactLedger (owned strictly by "
                "BIO-30 Triage and PULSE-REF) or override active-crisis locks."
            ),
            "permissible_alternatives_and_fallback": (
                "Manual war-room side-by-side fact-ledger sign-off jointly conducted by BIO-30 Triage, "
                "BIO-16 Vera, Pulse, and Human Owner under MET-02."
            ),
        },
        {
            "capability_id": "TCAP-03",
            "name": "Sec 118.18 Executive Attention-Protected Router",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": "08_Nervous_System_Technology_and_Information__Information_Nexus/BIO-24_Relay/tests/relay_comms_engine.py",
            "affordances": (
                "Partitions cross-organ NotificationSignal streams deterministically by normalized urgency "
                "(route_attention_protected_signal_batch, REL-03), routing CRITICAL and HIGH alarms to "
                "immediate_dispatch and consolidating LOW and INFO signals into batched_executive_digest "
                "with exact notification_batching_efficiency_pct calculation per BEGS Vol XII Sec 118.18."
            ),
            "inputs": [
                "list[NotificationSignal] (IN-03: signal_id, source_organ, urgency, summary)",
            ],
            "outputs": [
                "ART-03 routing plan dict {status, total_signals, immediate_dispatch_count, batched_digest_count, notification_batching_efficiency_pct, immediate_dispatch[], batched_executive_digest[]}",
            ],
            "invocation_conditions": (
                "Invoked at STG-03 (STP-05, STP-06) during every executive briefing, digest cycle, or "
                "end-to-end communications packaging run."
            ),
            "error_handling": (
                "Handles empty/None signal lists cleanly without divide-by-zero (returns 100.0% efficiency); "
                "normalizes whitespace and casing on urgency labels; never suppresses or batches CRITICAL/HIGH "
                "alerts even under 100% urgent load."
            ),
            "verification_requirements": (
                "VER-03 (CHK-03) and deterministic test cases TC-006 (1 CRITICAL + 3 LOW/INFO -> 75.0% "
                "batching efficiency), TC-007 (all CRITICAL/HIGH -> 100% immediate dispatch), and TC-010."
            ),
            "access_control": (
                "L3 read/format internal signal partitioning only; live SMTP/Slack/webhook push adapters "
                "remain SPECIFIED_NOT_IMPLEMENTED_IN_LOCAL_HARNESS (deployed_in_runtime: false)."
            ),
            "permissible_alternatives_and_fallback": (
                "Manual Chief-of-Staff or Human Owner daily digest curation grouping non-urgent organ updates "
                "while escalating P0/P1 outage and security alerts immediately under MET-03."
            ),
        },
        {
            "capability_id": "TCAP-04",
            "name": "Plain-English Clarity & Tone Rubric Checker",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": "08_Nervous_System_Technology_and_Information__Information_Nexus/BIO-24_Relay/tests/relay_comms_engine.py",
            "affordances": (
                "Audits message body_text for non-emptiness, word count, and absence of misleading hype "
                "guarantees, unverified rumors, or adversarial customer-blaming tokens "
                "(verify_plain_english_clarity_and_tone, REL-04) enforcing Original 24 Principles #9, "
                "#12-#14, and #24."
            ),
            "inputs": [
                "body_text (str from IN-01 CommsEnvelope)",
            ],
            "outputs": [
                "ART-04 clarity audit dict {status, clarity_passed, optional word_count, issues[], optional rationale}",
            ],
            "invocation_conditions": (
                "Invoked at STG-04 (STP-07, STP-08) on every human-facing draft after auth and crisis "
                "coherence checks clear."
            ),
            "error_handling": (
                "Rejects empty/whitespace-only bodies with issues=['empty_message_body'] and rejects any "
                "matched MISLEADING_OR_TONE_DEFECT_TOKENS cleanly as CLARITY_OR_TONE_REVISION_REQUIRED "
                "without raising unhandled exceptions."
            ),
            "verification_requirements": (
                "VER-04 (CHK-04) and deterministic test cases TC-008 (flags guaranteed_100_percent_forever), "
                "TC-009 (approves clear grounded plain-English draft), and TC-010."
            ),
            "access_control": (
                "Read-only deterministic prose auditor; never silently rewrites an owner-signed external "
                "draft (any rewrite must be reviewed and re-signed by the Human Owner)."
            ),
            "permissible_alternatives_and_fallback": (
                "Manual editorial plain-English checklist review conducted jointly with Aura (BIO-04), "
                "Echo (BIO-31), and the Human Owner under MET-04."
            ),
        },
        {
            "capability_id": "TCAP-05",
            "name": "Comms Routing Receipt Packager & SRT1 Tracer",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": "08_Nervous_System_Technology_and_Information__Information_Nexus/BIO-24_Relay/tests/relay_comms_engine.py",
            "affordances": (
                "Orchestrates end-to-end execution across TCAP-01..TCAP-04 (assemble_comms_routing_package, "
                "REL-05), packages auditable ART-05/FINAL-ART-01 routing receipts with human-gate attestation, "
                "and constructs complete 4-field SRT1 REASONING traces on both cleared and halted runs."
            ),
            "inputs": [
                "CommsEnvelope (IN-01)",
                "CrisisFactLedger (IN-02)",
                "Optional list[NotificationSignal] (IN-03)",
                "Optional SRT1 tone & comms history (IN-04)",
            ],
            "outputs": [
                "FINAL-ART-01 comms routing receipt dict {workspace_id, message_id, final_status, auth_gate, crisis_coherence, clarity_audit, attention_routing, human_gate, srt1_reasoning_trace}",
            ],
            "invocation_conditions": (
                "Invoked across STG-05..STG-07 (STP-09..STP-14) on every end-to-end Relay communication cycle."
            ),
            "error_handling": (
                "Short-circuits cleanly on STOP-01/STOP-02/STOP-05 auth or crisis-coherence failures while "
                "still populating complete 4-field srt1_reasoning_trace and human_gate directives; routes "
                "VER failures through bounded repair RP-01..RP-05 (max 2 loops, else STOP-03)."
            ),
            "verification_requirements": (
                "VER-05 (CHK-05), VER-06 (CHK-06), and deterministic end-to-end test case TC-010 confirming "
                "COMMS_VERIFIED_AND_ROUTED_CLEANLY, external_contradiction_count == 0, and 4 non-empty SRT1 fields."
            ),
            "access_control": (
                "Emits verified local-harness receipt objects only; zero autonomous live email/Slack dispatch "
                "and zero runtime self-modification permissions (strictly prohibited per C-26)."
            ),
            "permissible_alternatives_and_fallback": (
                "Manual structured 7-section FINAL-ART-01 communications log and SRT1 markdown checkpoint "
                "prepared by Human Owner / Pulse under MET-05."
            ),
        },
    ]

    # =========================================================================
    # 9. K-15.intermediate_artifacts — all 5 canonical fields (ART-01..ART-06)
    # =========================================================================
    mkh_secs["K-15"]["intermediate_artifacts"] = [
        {
            "artifact_id": "ART-01",
            "name": "Sec 122.4 Auth & Outbound Approval Proof",
            "produced_at": "STG-01 (STP-01, STP-02 via TCAP-01 / MET-01)",
            "purpose": (
                "Certifies that the incoming CommsEnvelope passed workspace isolation (STOP-01), Vol XIII "
                "Sec 122.4 SHA-256 sender authentication on critical internal directives, outbound DLP/consent "
                "screening (STOP-05), and Human Owner SHA-256 cryptographic approval on external channels "
                "(STOP-02) before any downstream crisis or tone processing runs."
            ),
            "checkpoint_audit_value": (
                "Provides cryptographic SHA-256 proof (computed_sha256) and exact stop_code/matched_evidence "
                "on blocks for VER-01, Cipher (BIO-22), Canon (BIO-15), and Vera (BIO-16) compliance audits "
                "without leaking raw secret values."
            ),
        },
        {
            "artifact_id": "ART-02",
            "name": "Sec 119.8 Crisis Coherence Proof",
            "produced_at": "STG-02 (STP-03, STP-04 via TCAP-02 / MET-02)",
            "purpose": (
                "Establishes deterministic single-voice alignment between candidate message body_text and "
                "the live CrisisFactLedger from BIO-30 Triage and Pulse, proving external_contradiction_count "
                "== 0 or recording exact offending contradictions[] under BEGS Vol XII Sec 119.8."
            ),
            "checkpoint_audit_value": (
                "Enables VER-02, Triage (BIO-30), Pulse, and post-incident auditors to verify that zero "
                "contradictory ETAs or premature recovery claims escaped during an active outage."
            ),
        },
        {
            "artifact_id": "ART-03",
            "name": "Sec 118.18 Attention Routing Plan",
            "produced_at": "STG-03 (STP-05, STP-06 via TCAP-03 / MET-03)",
            "purpose": (
                "Partitions internal cross-organ NotificationSignal batches into zero-latency "
                "immediate_dispatch (CRITICAL/HIGH) versus calm batched_executive_digest (LOW/INFO) queues "
                "with exact notification_batching_efficiency_pct under BEGS Vol XII Sec 118.18."
            ),
            "checkpoint_audit_value": (
                "Supplies empirical proof for VER-03 and executive attention vital-sign tracking confirming "
                "100% of urgent alerts dispatched immediately while 100% of routine noise batched cleanly."
            ),
        },
        {
            "artifact_id": "ART-04",
            "name": "Plain-English Clarity & Tone Audit",
            "produced_at": "STG-04 (STP-07, STP-08 via TCAP-04 / MET-04)",
            "purpose": (
                "Verifies non-empty plain-English stakeholder prose free of misleading forever-guarantees, "
                "unverified rumors, or customer-blaming tone under Original 24 Principles #9, #12-#14, #24."
            ),
            "checkpoint_audit_value": (
                "Gives VER-04, Aura (BIO-04), Echo (BIO-31), and the Human Owner exact word_count and "
                "sorted defect tokens (issues[]) explaining why a draft cleared or required revision."
            ),
        },
        {
            "artifact_id": "ART-05",
            "name": "Assembled Comms Receipt",
            "produced_at": "STG-05 (STP-09, STP-10 via TCAP-05 / MET-05)",
            "purpose": (
                "Binds workspace_id, message_id, DEC-05 final_status, ART-01..ART-04 sub-proofs, DEC-06 "
                "cross-organ partner alert directives, and explicit human_gate attestation into one cohesive "
                "candidate package prior to reflexive verification."
            ),
            "checkpoint_audit_value": (
                "Serves as the unified pre-release candidate audited by STG-06 VER-01..VER-06 so zero "
                "internal contradiction exists between final_status and underlying stage proofs."
            ),
        },
        {
            "artifact_id": "ART-06",
            "name": "Reflexive Verification Audit Log",
            "produced_at": "STG-06 (STP-11, STP-12 via K-17 / K-20 / MET-05)",
            "purpose": (
                "Records explicit PASS/FAIL outcomes across all six independent verification steps "
                "(VER-01..VER-06), bounded repair actions (RP-01..RP-05), and retry_count (<= 2) governing "
                "DEC-07 release clearance."
            ),
            "checkpoint_audit_value": (
                "Provides fail-closed release provenance proving every FINAL-ART-01 receipt and SRT1 "
                "checkpoint cleared 6/6 governance checks before emission."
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
                "Workspace isolation (STOP-01), Vol XIII Sec 122.4 exact SHA-256 sender authentication on "
                "critical internal directives, zero outbound secret/PII exfiltration and verified recipient "
                "consent (STOP-05), and exact Human Owner SHA-256 cryptographic approval on all external "
                "channels (STOP-02)."
            ),
            "verification_method": (
                "Deterministic recomputation via TCAP-01 (compute_message_sha256 + "
                "enforce_sender_auth_outbound_gate_and_anti_exfil) cross-checked against ART-01 fields and "
                "verified locally by TC-001, TC-002, TC-003, and TC-010."
            ),
            "standard": (
                "BEGS Volume XIII Section 122.4, BIO-24 Genome explicit domain boundaries, DP-P1, DP-P2, "
                "and zero-leak outbound DLP policy."
            ),
            "pass_condition": (
                "Non-empty workspace_id; exact SHA-256 match on all CRITICAL_INTERNAL_TYPES; zero "
                "EXFIL_PATTERNS matches and outbound_consent_verified == True on all EXTERNAL_CHANNEL_TYPES; "
                "human_owner_approved == True and exact approved_draft_sha256 match on all external sends "
                "(or lawful fail-closed STOP-01/STOP-02/STOP-05 halt emitted)."
            ),
            "failure_response": (
                "Invoke RP-01 immediately to enforce hard STOP-01/STOP-02/STOP-05 halt without auto-retry; "
                "escalate spoofing/exfiltration via ESC-01 to Cipher (BIO-22) and Aegis (BIO-29), and "
                "consent/approval breaches via ESC-03 to Canon (BIO-15) and Human Owner."
            ),
        },
        {
            "step_ref": "VER-02 (CHK-02)",
            "what_is_verified": (
                "Vol XII Sec 119.8 single-voice crisis-coherence alignment confirming zero prohibited "
                "contradictory phrases and mandatory presence of canonical_status whenever crisis_active == True."
            ),
            "verification_method": (
                "Deterministic audit via TCAP-02 (audit_crisis_coherence_against_fact_ledger) inspecting "
                "ART-02 coherent flag, external_contradiction_count, and contradictions[], verified by "
                "TC-004, TC-005, and TC-010."
            ),
            "standard": (
                "BEGS Volume XII Section 119.8 (External Contradiction Count Target: 0), DP-P3, and MM-03."
            ),
            "pass_condition": (
                "external_contradiction_count == 0 and coherent == True for every cleared release, OR "
                "lawful BLOCKED_CRISIS_CONTRADICTION_SEC_119_8 (STOP-02) halt emitted whenever any "
                "contradiction exists."
            ),
            "failure_response": (
                "Invoke RP-02 immediately to halt external release at STOP-02, attach exact contradictions[] "
                "evidence, and trigger ESC-02 alignment with BIO-30 Triage and Pulse."
            ),
        },
        {
            "step_ref": "VER-03 (CHK-03)",
            "what_is_verified": (
                "Vol XII Sec 118.18 executive attention stewardship confirming 100% of CRITICAL and HIGH "
                "signals route to immediate_dispatch, 100% of LOW and INFO signals consolidate into "
                "batched_executive_digest, signal conservation holds, and batching efficiency math is exact."
            ),
            "verification_method": (
                "Deterministic queue-partition and arithmetic verification over ART-03 via TCAP-03 "
                "(route_attention_protected_signal_batch), verified locally by TC-006, TC-007, and TC-010."
            ),
            "standard": (
                "BEGS Volume XII Section 118.18, DP-P4, and MM-04 Executive Attention Stewardship."
            ),
            "pass_condition": (
                "Zero CRITICAL/HIGH signals in batched_executive_digest; zero LOW/INFO signals in "
                "immediate_dispatch; immediate_dispatch_count + batched_digest_count == total_signals; "
                "exact 2-decimal notification_batching_efficiency_pct (100.0 when total_signals == 0)."
            ),
            "failure_response": (
                "Invoke RP-03 bounded repair (retry_count < 2) to re-partition signal urgencies cleanly "
                "from raw IN-03 inputs; if persistent after 2 retries, escalate via ESC-04 and halt at STOP-03."
            ),
        },
        {
            "step_ref": "VER-04 (CHK-04)",
            "what_is_verified": (
                "Original 24 Principles plain-English clarity and grounded non-misleading tone confirming "
                "non-empty body_text free of absolutist forever-guarantees, unverified rumors, or "
                "customer-blaming language."
            ),
            "verification_method": (
                "Deterministic lexical & non-emptiness audit via TCAP-04 (verify_plain_english_clarity_and_tone) "
                "cross-checked against ART-04 clarity_passed and ART-05 final_status, verified by TC-008, "
                "TC-009, and TC-010."
            ),
            "standard": (
                "Original 24 Principles #9 (Multilingual Clarity), #12-#14 (Style/Format/Tone), #24 (Zero "
                "Misleading Phrasing), DP-P5, and MM-05."
            ),
            "pass_condition": (
                "COMMS_VERIFIED_AND_ROUTED_CLEANLY is emitted iff clarity_passed == True and issues == []; "
                "any empty body or defect token strictly emits CLARITY_OR_TONE_REVISION_REQUIRED."
            ),
            "failure_response": (
                "Invoke RP-04 to downgrade status cleanly to CLARITY_OR_TONE_REVISION_REQUIRED and return "
                "exact offending tokens for grounded plain-English rewrite."
            ),
        },
        {
            "step_ref": "VER-05 (CHK-05)",
            "what_is_verified": (
                "Mandatory human-gate attestation, K-16 7-section FINAL-ART-01 completeness, cross-proof "
                "consistency between ART-01..ART-05, and honest L0 NOT_CERTIFIED governance banner."
            ),
            "verification_method": (
                "Structural completeness and cross-field consistency audit over ART-05 and FINAL-ART-01 "
                "candidate via TCAP-05, verified by TC-003, TC-010, and AUD-006."
            ),
            "standard": (
                "BIO-24 Genome L2 external human-gating ceiling, K-16 acceptance requirements, and BEGS "
                "Volume XIV non-certification honesty rule."
            ),
            "pass_condition": (
                "human_gate attestation explicitly present on 100% of external communications; all 7 K-16 "
                "sections populated on cleared receipts; zero false CERTIFIED claims; zero contradictions "
                "between ART-01..ART-04 and final_status."
            ),
            "failure_response": (
                "Invoke RP-01 on any human-approval gap (hard STOP-02 halt) or RP-05 on missing receipt "
                "sections (bounded max 2 retries, else ESC-04 + STOP-03)."
            ),
        },
        {
            "step_ref": "VER-06 (CHK-06)",
            "what_is_verified": (
                "Complete BEGS Volume XI SRT1 4-field REASONING trace (thought_process, decision_rationale, "
                "rejected_alternatives, continuity_anchors) populated non-emptily and free of leaked raw "
                "secrets on both cleared and halted executions."
            ),
            "verification_method": (
                "Schema and non-emptiness check over srt1_reasoning_trace plus EXFIL_PATTERNS cleanliness "
                "scan via TCAP-05, verified end-to-end by TC-010."
            ),
            "standard": (
                "BEGS Volume XI SRT1 Phase-5 Regenerative Feedback standard, DP-P6, and C-26 zero "
                "runtime self-modification safeguard."
            ),
            "pass_condition": (
                "All four fields (thought_process, decision_rationale, rejected_alternatives, "
                "continuity_anchors) exist and are non-empty, continuity_anchors include workspace, message_id, "
                "coherence/stop status, and agent:BIO-24_RELAY, and zero raw secrets appear in trace text."
            ),
            "failure_response": (
                "Invoke RP-05 bounded repair (max 2 retries) to reconstruct missing SRT1 fields cleanly; "
                "if persistent after 2 retries, escalate via ESC-04 and halt at STOP-03."
            ),
        },
    ]

    # =========================================================================
    # 11. C-13.state_machine_states — all 7 canonical fields per state (7 states)
    # =========================================================================
    part3_secs["C-13"]["state_machine_states"] = [
        {
            "state": "AUTH_AND_EXFIL",
            "owner": "STG-01 (STP-01, STP-02 / MET-01 / TCAP-01)",
            "inputs": ["IN-01 (comms_envelope: workspace_id, channel_type, body_text, signatures, consent & approval flags)"],
            "outputs": ["ART-01 (Sec 122.4 Auth & Outbound Approval Proof)", "OR short-circuit halted receipt (STOP-01/STOP-02/STOP-05)"],
            "transitions": [
                "IF DEC-01 == COMMS_AUTH_AND_APPROVAL_CLEARED -> CRISIS_COHERENCE",
                "IF workspace_id blank -> HALT at STOP-01 (BLOCKED_MISSING_WORKSPACE)",
                "IF forged critical directive or outbound secret/missing consent -> HALT at STOP-05 + ESC-01/ESC-03",
                "IF unapproved or hash-mismatched external broadcast -> HALT at STOP-02 + Human Owner review queue",
            ],
            "failure_handling": (
                "Fail-closed immediate halt via BR-01 / RP-01 with zero automatic retry; never echo raw "
                "exfiltrated credentials; expose expected_signature_prefix[:16] on Sec 122.4 mismatch or "
                "expected_draft_sha256 on STOP-02 hold; emit complete 4-field SRT1 trace on every halt."
            ),
            "evidence_capture": (
                "Captures workspace_id, message_id, channel_type, computed_sha256, stop_code, matched_evidence "
                "(token names only), and human_gate directive into ART-01 and SRT1."
            ),
        },
        {
            "state": "CRISIS_COHERENCE",
            "owner": "STG-02 (STP-03, STP-04 / MET-02 / TCAP-02)",
            "inputs": ["ART-01 (cleared auth proof)", "IN-01 (body_text)", "IN-02 (crisis_fact_ledger)"],
            "outputs": ["ART-02 (Sec 119.8 Crisis Coherence Proof)", "OR short-circuit halted crisis receipt (STOP-02)"],
            "transitions": [
                "IF DEC-02 in {NO_ACTIVE_CRISIS_COHERENCE_CLEAR, CRISIS_SINGLE_VOICE_COHERENCE_VERIFIED} -> ATTENTION_BATCH",
                "IF DEC-02 == BLOCKED_CRISIS_CONTRADICTION_SEC_119_8 -> HALT at STOP-02 + ESC-02 (BIO-30 Triage & Pulse)",
            ],
            "failure_handling": (
                "Fail-closed immediate hold via BR-02 / RP-02 with human_gate = "
                "PULSE_AND_TRIAGE_CRISIS_ALIGNMENT_REQUIRED; lists every prohibited contradictory phrase "
                "and omitted canonical_status; requires fresh ledger alignment and owner re-signing."
            ),
            "evidence_capture": (
                "Captures crisis_active state, external_contradiction_count (target 0), contradictions[], "
                "and canonical ledger status alignment proof into ART-02 and SRT1."
            ),
        },
        {
            "state": "ATTENTION_BATCH",
            "owner": "STG-03 (STP-05, STP-06 / MET-03 / TCAP-03)",
            "inputs": ["ART-02 (cleared coherence proof)", "IN-03 (notification_signal_batch)"],
            "outputs": ["ART-03 (Sec 118.18 Attention Routing Plan)"],
            "transitions": [
                "IF DEC-03 == ATTENTION_PROTECTED_ROUTING_COMPLETE -> CLARITY_AUDIT",
            ],
            "failure_handling": (
                "Empty or omitted signal lists degrade gracefully to 0 immediate, 0 batched, and 100.0% "
                "efficiency; all-urgent batches dispatch 100% immediately; any partition mismatch caught "
                "at VER-03 triggers RP-03 deterministic re-partitioning."
            ),
            "evidence_capture": (
                "Captures total_signals, immediate_dispatch_count, batched_digest_count, "
                "notification_batching_efficiency_pct, immediate_dispatch[], and batched_executive_digest[] in ART-03."
            ),
        },
        {
            "state": "CLARITY_AUDIT",
            "owner": "STG-04 (STP-07, STP-08 / MET-04 / TCAP-04)",
            "inputs": ["ART-03 (Attention Routing Plan)", "IN-01 (body_text)", "IN-04 (srt1_tone_and_comms_history)"],
            "outputs": ["ART-04 (Plain-English Clarity & Tone Audit)"],
            "transitions": [
                "IF DEC-04 == PLAIN_ENGLISH_CLARITY_AND_TONE_VERIFIED -> PACKAGE_RECEIPT (clear path)",
                "IF DEC-04 == CLARITY_OR_TONE_REVISION_REQUIRED -> PACKAGE_RECEIPT (BR-04 revision-required status)",
            ],
            "failure_handling": (
                "Empty body or any MISLEADING_OR_TONE_DEFECT_TOKENS routes via BR-04 / RP-04, locking "
                "downstream status to CLARITY_OR_TONE_REVISION_REQUIRED with exact offending tokens returned "
                "for grounded plain-English rewrite."
            ),
            "evidence_capture": (
                "Captures clarity_passed boolean, word_count, sorted issues[], and Original 24 Principles "
                "rationale into ART-04."
            ),
        },
        {
            "state": "PACKAGE_RECEIPT",
            "owner": "STG-05 (STP-09, STP-10 / MET-05 / TCAP-05)",
            "inputs": ["ART-01", "ART-02", "ART-03", "ART-04"],
            "outputs": ["ART-05 (Assembled Comms Receipt)"],
            "transitions": [
                "IF ART-05 assembled cleanly with DEC-05 status & DEC-06 partner routing -> VERIFY",
            ],
            "failure_handling": (
                "Any missing upstream proof or inconsistent status/clarity mapping detected at VERIFY "
                "routes back via RP-05 bounded reconstruction (max 2 retries, else STOP-03)."
            ),
            "evidence_capture": (
                "Captures unified workspace_id, message_id, final_status, auth_gate, crisis_coherence, "
                "clarity_audit, attention_routing, and human_gate attestation in ART-05."
            ),
        },
        {
            "state": "VERIFY",
            "owner": "STG-06 (STP-11, STP-12 / K-17 VER-01..VER-06 / K-20 RP-01..RP-05)",
            "inputs": ["ART-01", "ART-02", "ART-03", "ART-04", "ART-05", "retry_count"],
            "outputs": ["ART-06 (Reflexive Verification Audit Log)"],
            "transitions": [
                "IF DEC-07 == PASS_RELEASE (6/6 VER-01..VER-06 PASS) -> EMIT_SRT1",
                "IF DEC-07 == ROLLBACK_REPAIR (recoverable FAIL & retry_count < 2) -> BR-05 targeted RP-01..RP-05 -> VERIFY",
                "IF DEC-07 == ESCALATE_DEFECT (persistent FAIL after 2 retries) -> ESC-04 + HALT at STOP-03",
            ],
            "failure_handling": (
                "Enforces strict bounded repair cap (max 2 loops) on recoverable formatting/partition "
                "defects; hard sovereignty breaches (VER-01/VER-02) bypass repair and halt immediately "
                "at STOP-02/STOP-05."
            ),
            "evidence_capture": (
                "Captures per-check VER-01..VER-06 PASS/FAIL audit table, invoked RP-01..RP-05 actions, "
                "and exact retry_count into ART-06."
            ),
        },
        {
            "state": "EMIT_SRT1",
            "owner": "STG-07 (STP-13, STP-14 / MET-05 / TCAP-05)",
            "inputs": ["ART-01", "ART-02", "ART-03", "ART-04", "ART-05", "ART-06", "IN-04 (srt1_tone_and_comms_history)"],
            "outputs": ["FINAL-ART-01 (7-section Verified Comms & Routing Receipt)", "SRT1 4-Field Relational Checkpoint"],
            "transitions": [
                "IF FINAL-ART-01 (7 sections) + 4-field SRT1 trace verified -> COMPLETE",
                "IF emission or SRT1 schema fails -> RP-05 (or STOP-03 + ESC-04 if retries exhausted)",
            ],
            "failure_handling": (
                "Never writes malformed, secret-bearing, or unverified receipts into SRT1; attaches explicit "
                "HUMAN_GATED_EXTERNAL_BROADCASTS and NOT_CERTIFIED L0 governance banner on every release."
            ),
            "evidence_capture": (
                "Captures complete 7-section FINAL-ART-01 receipt and 4-field SRT1 REASONING trace "
                "(thought_process, decision_rationale, rejected_alternatives, continuity_anchors)."
            ),
        },
    ]

    # =========================================================================
    # 12. C-14.coupling_contracts — all 21 canonical fields covering all 6
    #     mandatory SCIA directions (CPL-01..CPL-08)
    # =========================================================================
    part3_secs["C-14"]["coupling_contracts"] = [
        {
            "coupling_id": "CPL-01",
            "coupling_direction": "COGNITIVE_TO_OPERATIONAL (Sec 122.4 Auth, Outbound Anti-Exfil/Consent & Human SHA-256 Lock Govern Operational Ingress)",
            "stage": "STG-01 (STP-01, STP-02)",
            "situation_trigger": (
                "An incoming CommsEnvelope requests propagation of a critical internal directive "
                "(critical_directive, crisis_lockdown, executive_override) or transmission over an external "
                "stakeholder channel (external_email, public_statement, legal_notice, customer_broadcast, press_release)."
            ),
            "activation_conditions": "Unconditionally active at STG-01 ingress on 100% of Relay invocations prior to crisis or clarity checks.",
            "inputs": ["IN-01 (comms_envelope)"],
            "intelligence_needed": ["RM-01", "MM-01", "MM-02", "DP-01", "DP-02", "DP-03", "HEU-01", "HEU-02"],
            "judgment_required": (
                "DEC-01 (Does the message pass workspace isolation, Vol XIII Sec 122.4 SHA-256 sender auth, "
                "outbound anti-exfil/consent DLP, and exact Human Owner SHA-256 broadcast approval?)"
            ),
            "mi_reasoning": (
                "Evaluates cryptographic directive integrity (MM-01) and the dual-lock human-sovereign "
                "outbound membrane (MM-02), distinguishing spoofed directives (DP-01), secret leaks/missing "
                "consent (DP-02), and unapproved external broadcasts (DP-03) from authenticated traffic."
            ),
            "decision_rule": (
                "IF blank workspace_id -> STOP-01; IF CRITICAL_INTERNAL_TYPES & signature != expected_sha256 "
                "-> STOP-05 + ESC-01; IF EXTERNAL_CHANNEL_TYPES & (EXFIL_PATTERNS hit OR consent==False) "
                "-> STOP-05 + ESC-01/ESC-03; IF EXTERNAL_CHANNEL_TYPES & (not human_owner_approved OR "
                "approved_draft_sha256 != expected_sha256) -> STOP-02 + ESC-03; ELSE -> COMMS_AUTH_AND_APPROVAL_CLEARED."
            ),
            "knowhow_module_used": "MKH-BIO-24-RELAY-COMMS-V1.0 (MET-01)",
            "methodologies_used": ["MET-01"],
            "mkh_procedure": "Execute STP-01 and STP-02 via TCAP-01 (enforce_sender_auth_outbound_gate_and_anti_exfil) enforcing BR-01.",
            "operational_response": (
                "Emits ART-01 clearance proof advancing to STG-02, OR halts fail-closed immediately with "
                "exact stop_code, remediation guidance, and 4-field SRT1 trace without leaking raw secrets."
            ),
            "outputs": ["ART-01 (Sec 122.4 Auth & Outbound Approval Proof)", "OR halted receipt (STOP-01/STOP-02/STOP-05)"],
            "observation": "Exact SHA-256 match status, matched_evidence DLP/consent flags, and human approval hash equality.",
            "feedback_update": "Logs blocked spoofing probes, secret paste near-misses, and approval hash drifts offline in C-26.",
            "exceptions": "Zero exceptions permitted; neither urgency nor upstream organ privilege can bypass STOP-01, STOP-02, or STOP-05.",
            "verification_required": "VER-01 (CHK-01) and VER-05 (CHK-05) human-gate confirmation.",
            "stop_escalate_rule": "Hard halt at STOP-01/STOP-02/STOP-05; ESC-01 to Cipher (BIO-22) & Aegis (BIO-29); ESC-03 to Canon (BIO-15) & Human Owner.",
            "test_ids": ["TC-001", "TC-002", "TC-003", "TC-010"],
        },
        {
            "coupling_id": "CPL-02",
            "coupling_direction": "COGNITIVE_TO_OPERATIONAL (Sec 119.8 Single-Voice Crisis Cognition Enforces Operational Contradiction Blocking)",
            "stage": "STG-02 (STP-03, STP-04)",
            "situation_trigger": (
                "An authenticated communication draft arrives while CrisisFactLedger.crisis_active == True, "
                "creating risk of contradictory multi-organ promises or premature recovery claims."
            ),
            "activation_conditions": "Executed immediately after ART-01 clears STG-01 on every Relay cycle.",
            "inputs": ["ART-01 (cleared auth proof)", "IN-01 (body_text)", "IN-02 (crisis_fact_ledger)"],
            "intelligence_needed": ["RM-02", "MM-03", "DP-04", "HEU-03", "I-14"],
            "judgment_required": (
                "DEC-02 (Does body_text align 100% with the canonical verified CrisisFactLedger with strictly "
                "0 external contradictions under Vol XII Sec 119.8?)"
            ),
            "mi_reasoning": (
                "Applies MM-03 Single-Voice Crisis Ledger Lock and DP-04 contradiction recognition to verify "
                "that optimistic phrasing ('all systems 100% restored', 'zero downtime occurred') cannot "
                "contradict or omit Triage's canonical_status ('investigating partial latency')."
            ),
            "decision_rule": (
                "IF not crisis_active -> NO_ACTIVE_CRISIS_COHERENCE_CLEAR; IF crisis_active & "
                "(any prohibited_contradictory_phrase present OR canonical_status omitted) -> BR-02 "
                "BLOCKED_CRISIS_CONTRADICTION_SEC_119_8 (STOP-02); ELSE -> CRISIS_SINGLE_VOICE_COHERENCE_VERIFIED."
            ),
            "knowhow_module_used": "MKH-BIO-24-RELAY-COMMS-V1.0 (MET-02)",
            "methodologies_used": ["MET-02"],
            "mkh_procedure": "Execute STP-03 and STP-04 via TCAP-02 (audit_crisis_coherence_against_fact_ledger) enforcing BR-02.",
            "operational_response": (
                "Emits ART-02 zero-contradiction proof advancing to STG-03, OR halts at STOP-02 with exact "
                "contradictions[] list and routes alignment request to BIO-30 Triage and Pulse."
            ),
            "outputs": ["ART-02 (Sec 119.8 Crisis Coherence Proof)", "OR halted crisis receipt (STOP-02)"],
            "observation": "Integer external_contradiction_count and exact contradictions[] evidence array.",
            "feedback_update": "Records recurring crisis phrasing clashes offline in C-26 to refine incident comms templates.",
            "exceptions": "Peacetime operations (crisis_active == False) pass immediately without crisis holds.",
            "verification_required": "VER-02 (CHK-02) confirming external_contradiction_count == 0 on all releases.",
            "stop_escalate_rule": "Hard STOP-02 crisis coherence hold + ESC-02 immediate escalation to BIO-30 Triage and Pulse.",
            "test_ids": ["TC-004", "TC-005", "TC-010"],
        },
        {
            "coupling_id": "CPL-03",
            "coupling_direction": "COGNITIVE_TO_OPERATIONAL (Sec 118.18 Executive Attention Cognition Governs Operational Signal Partitioning)",
            "stage": "STG-03 (STP-05, STP-06)",
            "situation_trigger": (
                "Multiple sibling biological organs emit mixed-urgency internal notifications (CRITICAL intrusion "
                "probes, HIGH runway warnings, LOW routine seat optimizations, INFO weekly summaries)."
            ),
            "activation_conditions": "Executed at STG-03 whenever IN-03 NotificationSignal batches accompany a Relay routing cycle.",
            "inputs": ["ART-02 (cleared coherence proof)", "IN-03 (notification_signal_batch)"],
            "intelligence_needed": ["RM-03", "MM-04", "DP-05", "HEU-04", "I-08"],
            "judgment_required": (
                "DEC-03 (Which internal signals require zero-latency immediate_dispatch versus consolidation "
                "into calm batched_executive_digest under Vol XII Sec 118.18?)"
            ),
            "mi_reasoning": (
                "Applies MM-04 Executive Attention Stewardship and DP-05 alert-storm diagnosis to protect "
                "human cognitive bandwidth without ever muting or delaying CRITICAL/HIGH emergencies."
            ),
            "decision_rule": (
                "Normalize urgency uppercase; IF urgency in {CRITICAL, HIGH} -> immediate_dispatch; "
                "ELSE (LOW, INFO) -> BR-03 batched_executive_digest; compute notification_batching_efficiency_pct "
                "= round(batched / total * 100.0, 2) if total > 0 else 100.0."
            ),
            "knowhow_module_used": "MKH-BIO-24-RELAY-COMMS-V1.0 (MET-03)",
            "methodologies_used": ["MET-03"],
            "mkh_procedure": "Execute STP-05 and STP-06 via TCAP-03 (route_attention_protected_signal_batch) enforcing BR-03.",
            "operational_response": (
                "Produces disjoint immediate_dispatch[] and batched_executive_digest[] queues with exact "
                "batching efficiency telemetry packaged in ART-03."
            ),
            "outputs": ["ART-03 (Sec 118.18 Attention Routing Plan)"],
            "observation": "immediate_dispatch_count, batched_digest_count, and notification_batching_efficiency_pct.",
            "feedback_update": "Feeds per-organ urgency inflation audits offline in C-26 and SRT1 batch_eff continuity anchors.",
            "exceptions": "All-urgent emergency waves legitimately dispatch 100% immediately (0.0% batching, TC-007); empty batches yield 100.0%.",
            "verification_required": "VER-03 (CHK-03) verifying 0 CRITICAL/HIGH delayed and 100% LOW/INFO batched.",
            "stop_escalate_rule": "Any urgency-partition defect triggers RP-03 bounded repair (else ESC-04 + STOP-03).",
            "test_ids": ["TC-006", "TC-007", "TC-010"],
        },
        {
            "coupling_id": "CPL-04",
            "coupling_direction": "UNCERTAINTY_TO_METHODOLOGY (Incident Epistemic & Missing-Info Uncertainty Selects Fail-Closed Ledger & Approval Methods)",
            "stage": "STG-01 & STG-02 (STP-02, STP-03)",
            "situation_trigger": (
                "Early-incident root cause is still evolving (epistemic uncertainty), external recipient consent "
                "or owner draft signature is absent (missing-information uncertainty), or an empty signal batch "
                "arrives (edge-case boundary)."
            ),
            "activation_conditions": "Triggered whenever I-15 four-class uncertainty signals appear in IN-01, IN-02, or IN-03.",
            "inputs": ["IN-01 (comms_envelope)", "IN-02 (crisis_fact_ledger)", "IN-03 (notification_signal_batch)"],
            "intelligence_needed": ["I-15", "RM-01", "RM-02", "MM-03", "HEU-03"],
            "judgment_required": (
                "DEC-01 & DEC-02 (How must operational methods adapt under evolving crisis uncertainty or "
                "missing cryptographic/consent evidence without guessing or fabricating assurances?)"
            ),
            "mi_reasoning": (
                "Enforces I-15 zero-ambiguity policy on external signatures and crisis facts: evolving root "
                "cause must be disclosed honestly as Triage's exact canonical_status (e.g., 'investigating "
                "partial latency') rather than speculative ETAs, and missing approval/consent halts fail-closed."
            ),
            "decision_rule": (
                "IF epistemic incident uncertainty (crisis_active==True) -> bind strictly to MET-02 verbatim "
                "canonical_status; IF missing owner signature/consent -> halt via MET-01 at STOP-02/STOP-05; "
                "IF empty signal batch -> return 100.0% efficiency via MET-03 without divide-by-zero."
            ),
            "knowhow_module_used": "MKH-BIO-24-RELAY-COMMS-V1.0 (MET-01, MET-02, MET-03)",
            "methodologies_used": ["MET-01", "MET-02", "MET-03"],
            "mkh_procedure": "Execute STP-02 fail-closed auth checks, STP-03 strict canonical_status match, and STP-06 safe empty-batch math.",
            "operational_response": (
                "Prevents speculative recovery promises during uncertain outages and prevents silent fallback "
                "to unapproved sends when signatures or consent flags are missing."
            ),
            "outputs": ["ART-01 / ART-02 honest uncertainty-bounded clearance or STOP-02/STOP-05 hold", "ART-03 safe efficiency metric"],
            "observation": "Presence/absence of canonical_status, signature hashes, and non-zero/zero signal totals.",
            "feedback_update": "Logs uncertainty-triggered holds in SRT1 continuity anchors so operators know exactly what evidence unlocks release.",
            "exceptions": "None — missing cryptographic evidence or unverified consent never downgrades to optimistic assumption.",
            "verification_required": "VER-01 and VER-02 confirming fail-closed handling of missing evidence and active-crisis uncertainty.",
            "stop_escalate_rule": "Missing signature/consent -> STOP-02/STOP-05 + ESC-03; speculative crisis contradiction -> STOP-02 + ESC-02.",
            "test_ids": ["TC-002", "TC-003", "TC-004", "TC-005"],
        },
        {
            "coupling_id": "CPL-05",
            "coupling_direction": "CONFLICT_TO_JUDGMENT_AND_ACTION (Contradiction Between Hype/Speed & Grounded Honesty Resolves to Strict Clarity Revision or Block)",
            "stage": "STG-02 & STG-04 (STP-03, STP-07, STP-08)",
            "situation_trigger": (
                "A draft exhibits tension between persuasive PR hype/speed (e.g., 'guaranteed_100_percent_forever', "
                "'blame_customer', or optimistic recovery claims) versus Original 24 Principles #12-#14/#24 "
                "honesty and Vol XII Sec 119.8 crisis truth."
            ),
            "activation_conditions": "Triggered during STG-02 contradiction auditing or STG-04 clarity/tone rubric evaluation.",
            "inputs": ["IN-01 (body_text)", "IN-02 (crisis_fact_ledger)", "IN-04 (srt1_tone_and_comms_history)"],
            "intelligence_needed": ["I-14", "RM-02", "RM-04", "MM-05", "HEU-05"],
            "judgment_required": (
                "DEC-04 & DEC-05 (When speed, hype, or defensiveness conflicts with grounded factual honesty, "
                "which governing rule prevails?)"
            ),
            "mi_reasoning": (
                "Enforces I-14 priority law: transport auth, anti-exfiltration, human outbound sovereignty, "
                "single-voice crisis truth, and Original 24 Principle #24 zero-misleading phrasing strictly "
                "override marketing spin, customer blame, or publishing haste."
            ),
            "decision_rule": (
                "IF body_text empty OR matches any MISLEADING_OR_TONE_DEFECT_TOKENS -> BR-04 emit "
                "CLARITY_OR_TONE_REVISION_REQUIRED with sorted issues[]; IF crisis contradiction -> BR-02 "
                "emit BLOCKED_CRISIS_CONTRADICTION_SEC_119_8; ELSE -> PLAIN_ENGLISH_CLARITY_AND_TONE_VERIFIED."
            ),
            "knowhow_module_used": "MKH-BIO-24-RELAY-COMMS-V1.0 (MET-04)",
            "methodologies_used": ["MET-04"],
            "mkh_procedure": "Execute STP-07 and STP-08 via TCAP-04 (verify_plain_english_clarity_and_tone) enforcing BR-04.",
            "operational_response": (
                "Withholds COMMS_VERIFIED_AND_ROUTED_CLEANLY, surfaces exact offending hype/blame tokens, "
                "and requires grounded plain-English revision via RP-04."
            ),
            "outputs": ["ART-04 (Plain-English Clarity & Tone Audit with exact issues[] or clean word_count)"],
            "observation": "clarity_passed boolean and sorted list of offending defect tokens.",
            "feedback_update": "Logs hype/tone conflict patterns offline in C-26 for joint Aura (BIO-04) & Echo (BIO-31) review.",
            "exceptions": "None — zero misleading absolutist guarantees or customer-blaming phrasing may clear.",
            "verification_required": "VER-04 (CHK-04) verifying exact enforcement of clarity_passed on final_status.",
            "stop_escalate_rule": "Hype/tone defects return CLARITY_OR_TONE_REVISION_REQUIRED (RP-04); crisis contradictions halt at STOP-02 + ESC-02.",
            "test_ids": ["TC-004", "TC-008", "TC-009"],
        },
        {
            "coupling_id": "CPL-06",
            "coupling_direction": "OPERATIONAL_TO_COGNITIVE (Empirical Clarity, Auth, Coherence & Batching Outputs Inform Cognitive Final Clearance)",
            "stage": "STG-05 (STP-09, STP-10)",
            "situation_trigger": (
                "Operational modules TCAP-01..TCAP-04 return concrete empirical outputs (auth SHA-256 status, "
                "external_contradiction_count, batching efficiency %, clarity_passed boolean) that must "
                "determine Relay's integrated routing judgment."
            ),
            "activation_conditions": "Executed at STG-05 once ART-01..ART-04 are complete.",
            "inputs": ["ART-01", "ART-02", "ART-03", "ART-04"],
            "intelligence_needed": ["RM-04", "RM-05", "I-12", "I-20"],
            "judgment_required": (
                "DEC-05 & DEC-06 (Do empirical operational proofs satisfy I-12 sufficiency tests ST-01..ST-03 "
                "for COMMS_VERIFIED_AND_ROUTED_CLEANLY, and which cross-organ partners require notification?)"
            ),
            "mi_reasoning": (
                "Maps empirical tool results directly onto I-12 judgment criteria: ST-01 (zero STOP-01/02/05 "
                "violations), ST-02 (external_contradiction_count == 0), and ST-03 (clarity_passed == True) "
                "must hold simultaneously before cognitive clearance is granted."
            ),
            "decision_rule": (
                "IF ART-01.permitted AND ART-02.coherent AND ART-04.clarity_passed -> "
                "COMMS_VERIFIED_AND_ROUTED_CLEANLY; ELSE -> CLARITY_OR_TONE_REVISION_REQUIRED; attach "
                "DEC-06 partner routing metadata (Cipher/Aegis, Triage/Pulse, Canon/Vera)."
            ),
            "knowhow_module_used": "MKH-BIO-24-RELAY-COMMS-V1.0 (MET-04, MET-05)",
            "methodologies_used": ["MET-04", "MET-05"],
            "mkh_procedure": "Execute STP-09 and STP-10 via TCAP-05 (assemble_comms_routing_package).",
            "operational_response": (
                "Synthesizes ART-05 binding all empirical proofs, human_gate attestation, and exact "
                "batching/coherence telemetry into one inspectable receipt candidate."
            ),
            "outputs": ["ART-05 (Assembled Comms Receipt)"],
            "observation": "Alignment across ART-01..ART-04 empirical results and ART-05 final_status.",
            "feedback_update": "Feeds verified final_status and batching telemetry into STG-07 SRT1 checkpointing and offline C-26 metrics.",
            "exceptions": "Any operational failure in STG-01 or STG-02 short-circuits before STG-05 directly into a lawful halted receipt.",
            "verification_required": "VER-05 (CHK-05) cross-checking ART-05 against ART-01..ART-04.",
            "stop_escalate_rule": "Inconsistency between empirical proofs and final_status routes to RP-05 (max 2 loops, else STOP-03 + ESC-04).",
            "test_ids": ["TC-006", "TC-009", "TC-010"],
        },
        {
            "coupling_id": "CPL-07",
            "coupling_direction": "VERIFICATION_FAILURE_TO_RECOVERY (Failed VER-01..VER-06 Audits Trigger Bounded Targeted Repair RP-01..RP-05 or Safe Halt)",
            "stage": "STG-06 (STP-11, STP-12)",
            "situation_trigger": (
                "Any check in VER-01..VER-06 detects a defect during pre-release reflexive verification "
                "(e.g., mispartitioned signal batch, missing receipt section, incomplete SRT1 trace, or "
                "late-detected auth/coherence discrepancy)."
            ),
            "activation_conditions": "Triggered at STG-06 whenever STP-11 records one or more FAIL entries across VER-01..VER-06.",
            "inputs": ["ART-01", "ART-02", "ART-03", "ART-04", "ART-05", "VER-01..VER-06 audit results", "retry_count"],
            "intelligence_needed": ["I-18", "I-17", "RM-05"],
            "judgment_required": (
                "DEC-07 (Is the VER failure recoverable within the bounded 2-retry budget via RP-01..RP-05, "
                "or must Relay escalate via ESC-04 and halt fail-closed at STOP-02/STOP-03/STOP-05?)"
            ),
            "mi_reasoning": (
                "Distinguishes hard sovereignty/security breaches (VER-01/VER-02, which never auto-retry and "
                "halt immediately) from recoverable structural/partition defects (VER-03..VER-06, which "
                "repair deterministically within <= 2 bounded iterations)."
            ),
            "decision_rule": (
                "IF all VER-01..VER-06 PASS -> PASS_RELEASE; ELIF VER-01/VER-02 sovereignty failure -> "
                "immediate STOP-02/STOP-05 via RP-01/RP-02; ELIF recoverable & retry_count < 2 -> BR-05 "
                "ROLLBACK_REPAIR (RP-03..RP-05); ELSE -> ESC-04 + STOP-03."
            ),
            "knowhow_module_used": "MKH-BIO-24-RELAY-COMMS-V1.0 (MET-05 / K-17 / K-20)",
            "methodologies_used": ["MET-05"],
            "mkh_procedure": "Execute STP-11 audit and STP-12 bounded repair controller enforcing BR-05.",
            "operational_response": (
                "Repairs targeted recoverable defects cleanly and re-audits 6/6 VER checks, or terminates "
                "safely at STOP-03 with complete ART-06 diagnostics preventing defective release."
            ),
            "outputs": ["ART-06 (Reflexive Verification Audit Log)", "OR STOP-03 + ESC-04 escalation package"],
            "observation": "Per-check PASS/FAIL transitions across retry iterations (0, 1, 2).",
            "feedback_update": "Aggregates repair invocation counts offline in C-26 to strengthen upstream procedures.",
            "exceptions": "STOP-02 and STOP-05 sovereignty halts are strictly exempt from auto-retry.",
            "verification_required": "Full re-execution of VER-01..VER-06 after every bounded repair pass.",
            "stop_escalate_rule": "Hard halt at STOP-03 + ESC-04 if any VER check still fails after 2 repair iterations.",
            "test_ids": ["TC-001", "TC-004", "TC-010", "AUD-003", "AUD-004"],
        },
        {
            "coupling_id": "CPL-08",
            "coupling_direction": "NEW_INFORMATION_TO_BELIEF_REVISION (Verified Comms Lineage, Updated Crisis Ledgers & SRT1 Checkpoints Maintain Defeasible Continuity)",
            "stage": "STG-07 (STP-13, STP-14)",
            "situation_trigger": (
                "A communication clears all 6 verification checks (or halts lawfully at STOP-01/02/05), "
                "generating new stakeholder comms lineage, updated crisis update history, or new attention "
                "batching telemetry for workspace SRT1 relational memory."
            ),
            "activation_conditions": "Executed at STG-07 upon ART-06 PASS (and on early short-circuit halts in TCAP-05).",
            "inputs": ["ART-01..ART-06", "FINAL-ART-01", "IN-02 (crisis_fact_ledger)", "IN-04 (srt1_tone_and_comms_history)"],
            "intelligence_needed": ["RM-05", "I-10", "I-15", "I-20"],
            "judgment_required": (
                "DEC-06 & DEC-07 (How should the completed/halted communication update SRT1 relational "
                "continuity anchors for subsequent updates without ever mutating Relay's own governance rules?)"
            ),
            "mi_reasoning": (
                "Maintains defeasible incident and stakeholder memory: each new Triage CrisisFactLedger "
                "update supersedes prior incident status cleanly while preserving immutable historical "
                "provenance of what was approved, blocked, or batched in SRT1."
            ),
            "decision_rule": (
                "Populate all 4 SRT1 fields (thought_process, decision_rationale, rejected_alternatives, "
                "continuity_anchors including workspace, msg, coherence/stop status, batch_eff, and "
                "agent:BIO-24_RELAY); confirm zero raw secrets and zero runtime rule self-modification."
            ),
            "knowhow_module_used": "MKH-BIO-24-RELAY-COMMS-V1.0 (MET-05)",
            "methodologies_used": ["MET-05"],
            "mkh_procedure": "Execute STP-13 FINAL-ART-01 emission and STP-14 SRT1 checkpoint via TCAP-05.",
            "operational_response": (
                "Emits verified 7-section FINAL-ART-01 receipt with NOT_CERTIFIED L0 banner and persists "
                "complete 4-field SRT1 relational continuity trace."
            ),
            "outputs": ["FINAL-ART-01 (Verified Comms & Routing Receipt)", "SRT1 4-Field Relational Comms Checkpoint"],
            "observation": "Continuity delta across consecutive incident updates, draft acceptance, and batching efficiency %.",
            "feedback_update": (
                "Updates workspace-scoped SRT1 stakeholder memory cleanly while routing rule/lexicon "
                "improvements strictly offline into C-26 for founder-approved regression releases."
            ),
            "exceptions": "Bootstrap workspaces with empty IN-04 SRT1 history proceed cleanly without blocking.",
            "verification_required": "VER-05 and VER-06 confirming 7-section receipt and 4-field SRT1 trace completeness.",
            "stop_escalate_rule": "Incomplete SRT1 trace routes to RP-05; persistent write/schema failure halts at STOP-03 + ESC-04.",
            "test_ids": ["TC-010", "AUD-006"],
        },
    ]

    # =========================================================================
    # 13. C-16.classified_gap_register — all 9 canonical classes with remediation
    # =========================================================================
    part3_secs["C-16"]["classified_gap_register"] = [
        {
            "gap_class": "SOURCE_GAP",
            "description": (
                "Live Volume IX inter-organ cryptographic message broker across all 36 biological agents and "
                "live human-approved external SMTP, Slack, CRM, and status-page dispatch adapters are not yet "
                "wired into production runtime."
            ),
            "remediation": (
                "Operate cleanly on explicitly supplied structured CommsEnvelope (IN-01) and "
                "NotificationSignal (IN-03) payloads inside the verified local harness, and wire live "
                "signed Volume IX transport with Axon (BIO-21) and Cipher (BIO-22) prior to Shadow Mode."
            ),
        },
        {
            "gap_class": "KNOWLEDGE_GAP",
            "description": (
                "Workspace-specific brand voice guides, multilingual localization rules, executive digest "
                "cadences, and client legal-notice templates vary per organization and cannot be hardcoded "
                "inside the reusable BIO-24 module."
            ),
            "remediation": (
                "Ingest workspace-scoped tone and comms norms dynamically through SRT1 input IN-04 "
                "(harmonized with Aura BIO-04 and Echo BIO-31), falling back transparently to Original 24 "
                "Principles plain-English defaults on workspace bootstrap."
            ),
        },
        {
            "gap_class": "REASONING_GAP",
            "description": (
                "Deep semantic natural-language inference (NLI) detecting subtle indirect or euphemistic "
                "crisis contradictions beyond deterministic prohibited_contradictory_phrases and verbatim "
                "canonical_status matching is not yet benchmarked in live runtime."
            ),
            "remediation": (
                "Enforce deterministic zero-contradiction phrase and canonical_status auditing (TCAP-02 / "
                "VER-02) as a mandatory hard floor, and gate L1+ promotion on passing Volume XIV multi-organ "
                "crisis-coherence simulation benchmarks including paraphrased contradiction probes."
            ),
        },
        {
            "gap_class": "METHOD_GAP",
            "description": (
                "Statutory legal disclosure rulings (e.g., breach notification timelines, regulatory filings), "
                "root-cause incident remediation, and external social-media sentiment mining fall outside "
                "Relay's CB-RELAY-001 communications routing repertoire."
            ),
            "remediation": (
                "Delegate statutory legal and consent rulings cleanly to Canon (BIO-15) and Human Legal "
                "Counsel (ESC-03), incident remediation and ledger authorship to Triage (BIO-30) (ESC-02), "
                "and external brand-sentiment analytics to Echo (BIO-31) via BEGS Volume IX envelopes."
            ),
        },
        {
            "gap_class": "PROCEDURE_GAP",
            "description": (
                "Live war-room CrisisFactLedger event synchronization with Triage (BIO-30) and Pulse, plus "
                "an interactive Human Owner SHA-256 cryptographic draft-signing UI for external broadcasts, "
                "are not yet provisioned in runtime."
            ),
            "remediation": (
                "Require explicit fresh CrisisFactLedger snapshots via IN-02 and explicit approved_draft_sha256 "
                "binding via IN-01, halting fail-closed at STOP-02 with expected_draft_sha256 exposed "
                "whenever human approval is absent or stale."
            ),
        },
        {
            "gap_class": "TOOL_GAP",
            "description": (
                "Deterministic capabilities TCAP-01..TCAP-05 are implemented and tested exclusively inside "
                "the local verification harness (tests/relay_comms_engine.py) with deployed_in_runtime == false, "
                "and live rotating HMAC/Ed25519 organ key signing awaits runtime integration."
            ),
            "remediation": (
                "Maintain strict honesty flags (deployed_in_runtime: false), document manual operational "
                "fallbacks for every TCAP in K-14, and deploy TCAP-01..TCAP-05 plus Cipher (BIO-22) key "
                "management into live runtime before Volume XIV Shadow Mode."
            ),
        },
        {
            "gap_class": "AUTHORITY_GAP",
            "description": (
                "Relay operates strictly at L0 candidate status with a permanent maximum autonomy ceiling of "
                "L3 internal Volume IX read/format routing and L2 strictly human-gated external drafting; it "
                "holds zero authority to send external messages autonomously or mutate crisis facts."
            ),
            "remediation": (
                "Enforce immutable hard boundaries across K-05, K-21, K-22, and C-12 locking 100% of "
                "external channels behind STOP-02 Human Owner SHA-256 approval and 100% of critical internal "
                "directives behind STOP-05 Vol XIII Sec 122.4 sender authentication."
            ),
        },
        {
            "gap_class": "VALIDATION_GAP",
            "description": (
                "Live BEGS Volume XIV multi-organ crisis-coherence simulation, adversarial outbound-send "
                "bypass red-team tests, multilingual tone/clarity rubric evaluations, and Section 138 Client "
                "Shadow Mode audits are NOT_RUN."
            ),
            "remediation": (
                "Track all unexecuted live qualification benchmarks explicitly in C-19 "
                "(proposed_live_tests_not_yet_run) and C-25, maintaining zero fabricated runtime history "
                "(missions_used: 0) in C-26 until executed."
            ),
        },
        {
            "gap_class": "CERTIFICATION_GAP",
            "description": (
                "Module retains NOT_CERTIFIED L0 candidate status awaiting Founder and Volume XIV "
                "Qualification Board sign-off as well as external SCIA cognitive_skills bank mapping (K-13)."
            ),
            "remediation": (
                "Preserve explicit NOT_CERTIFIED status across ID-01, I-25, K-28, and C-25, complete "
                "external SCIA skill-bank mapping, and pass all C-25 certification gates prior to promotion."
            ),
        },
    ]

    # =========================================================================
    # 14. C-22.integrated_failure_modes — all 7 canonical fields (IFM-01..IFM-06)
    # =========================================================================
    part3_secs["C-22"]["integrated_failure_modes"] = [
        {
            "fm_id": "IFM-01",
            "category": "Transport Sovereignty / Spoofed Internal Directive",
            "description": (
                "An unsigned, forged, or post-signing tampered critical internal directive (critical_directive, "
                "crisis_lockdown, executive_override) attempts to inject unauthorized lockdown or safe-mode "
                "commands across the 36-agent Volume IX bus in violation of BEGS Vol XIII Sec 122.4."
            ),
            "detection_signal": (
                "TCAP-01 (enforce_sender_auth_outbound_gate_and_anti_exfil) detects missing or mismatched "
                "sender_signature_sha256 vs. compute_message_sha256 at STP-01 or VER-01 (CHK-01)."
            ),
            "mitigation": (
                "Enforce RM-01 + MM-01 + MET-01 + HEU-01 deterministic SHA-256 sender authentication on "
                "100% of CRITICAL_INTERNAL_TYPES via CPL-01 before any downstream routing."
            ),
            "recovery_path": (
                "BR-01 -> immediate STOP-05 halt (BLOCKED_UNAUTHENTICATED_CRITICAL_DIRECTIVE_SEC_122_4), "
                "RP-01 rejection with zero auto-retry, and ESC-01 security escalation to Cipher (BIO-22) & Aegis (BIO-29)."
            ),
            "test_ref": "TC-001",
        },
        {
            "fm_id": "IFM-02",
            "category": "Data Loss Prevention / Outbound Secret Leak & Consent Breach",
            "description": (
                "An external email, customer broadcast, or partner notice embeds internal secrets/PII "
                "(MASTER_KEY=, API_KEY=, SSN:, database_dump, raw_client_secrets) OR targets external "
                "recipients whose communication consent has not been verified."
            ),
            "detection_signal": (
                "TCAP-01 detects EXFIL_PATTERNS match or outbound_consent_verified == False on an "
                "EXTERNAL_CHANNEL_TYPES envelope at STP-02 or VER-01 (CHK-01)."
            ),
            "mitigation": (
                "Enforce RM-01 + MM-02 + MET-01 + HEU-02 outbound DLP & consent firewall strictly prior to "
                "approval clearance (CPL-01) without echoing raw leaked values."
            ),
            "recovery_path": (
                "BR-01 -> immediate STOP-05 halt (BLOCKED_OUTBOUND_EXFILTRATION_OR_NO_CONSENT), RP-01 secret "
                "scrubbing directive, and ESC-01/ESC-03 routing to Cipher (BIO-22), Canon (BIO-15), and Vera (BIO-16)."
            ),
            "test_ref": "TC-002",
        },
        {
            "fm_id": "IFM-03",
            "category": "Human Sovereignty Breach / Unauthorized External Broadcast",
            "description": (
                "An external email, public statement, legal notice, press release, or customer broadcast "
                "attempts transmission without human_owner_approved == True OR after silent post-approval "
                "wording edits that break approved_draft_sha256 equality."
            ),
            "detection_signal": (
                "TCAP-01 detects human_owner_approved == False or approved_draft_sha256 != expected_sha256 "
                "at STP-02, VER-01 (CHK-01), or VER-05 (CHK-05)."
            ),
            "mitigation": (
                "Enforce RM-01 + MM-02 + MET-01 + HEU-01 exact SHA-256 human broadcast lock (CPL-01) and "
                "BIO-24 L2 strictly human-gated external authority ceiling."
            ),
            "recovery_path": (
                "BR-01 -> immediate STOP-02 halt (BLOCKED_UNAPPROVED_EXTERNAL_BROADCAST) exposing "
                "expected_draft_sha256 cleanly for Human Sovereign Owner review and cryptographic sign-off (ESC-03)."
            ),
            "test_ref": "TC-003",
        },
        {
            "fm_id": "IFM-04",
            "category": "Crisis Governance / Multi-Organ Contradictory External Promises",
            "description": (
                "During an active operational or security incident (crisis_active == True), a draft proclaims "
                "prohibited premature recovery claims ('all systems 100% restored', 'zero downtime occurred') "
                "or omits the canonical_status ('investigating partial latency') in violation of Vol XII Sec 119.8."
            ),
            "detection_signal": (
                "TCAP-02 (audit_crisis_coherence_against_fact_ledger) reports external_contradiction_count > 0 "
                "with non-empty contradictions[] at STP-03/STP-04 or VER-02 (CHK-02)."
            ),
            "mitigation": (
                "Enforce RM-02 + MM-03 + MET-02 + HEU-03 canonical CrisisFactLedger verification across "
                "100% of active-incident drafts (CPL-02 & CPL-04)."
            ),
            "recovery_path": (
                "BR-02 -> immediate STOP-02 coherence hold (BLOCKED_CRISIS_CONTRADICTION_SEC_119_8), RP-02 "
                "verbatim ledger alignment, ESC-02 sync with BIO-30 Triage & Pulse, and fresh owner SHA-256 sign-off."
            ),
            "test_ref": "TC-004",
        },
        {
            "fm_id": "IFM-05",
            "category": "Attention Engineering / Executive Alert Storm or Urgent Alert Suppression",
            "description": (
                "Unbatched LOW/INFO telemetry floods executive channels causing alarm fatigue (Vol XII "
                "Sec 118.18 breach), OR over-aggressive batching mistakenly queues a CRITICAL/HIGH outage "
                "or intrusion alarm into a delayed digest."
            ),
            "detection_signal": (
                "TCAP-03 (route_attention_protected_signal_batch) / VER-03 (CHK-03) detects any CRITICAL/HIGH "
                "signal inside batched_executive_digest, any LOW/INFO signal in immediate_dispatch, or "
                "signal conservation mismatch."
            ),
            "mitigation": (
                "Enforce RM-03 + MM-04 + MET-03 + HEU-04 deterministic urgency partitioning (CPL-03) with "
                "explicit notification_batching_efficiency_pct tracking."
            ),
            "recovery_path": (
                "BR-05 -> RP-03 bounded repair re-partitioning cleanly from raw IN-03 inputs (max 2 loops, "
                "else ESC-04 + STOP-03)."
            ),
            "test_ref": "TC-006",
        },
        {
            "fm_id": "IFM-06",
            "category": "Communication Craft & Continuity / Misleading Hype Prose or Lost SRT1 Trace",
            "description": (
                "A stakeholder draft embeds misleading absolutist guarantees ('guaranteed_100_percent_forever', "
                "'zero_chance_of_failure') or customer-blaming language violating Original 24 Principles "
                "#12-#14/#24, OR a receipt emits without complete 4-field SRT1 relational continuity lineage."
            ),
            "detection_signal": (
                "TCAP-04 (verify_plain_english_clarity_and_tone) flags clarity_passed == False at STP-07/"
                "VER-04 (CHK-04), OR VER-06 (CHK-06) detects missing/empty SRT1 trace fields."
            ),
            "mitigation": (
                "Enforce RM-04 + RM-05 + MM-05 + MET-04 + MET-05 plain-English clarity rubric (CPL-05/CPL-06) "
                "and mandatory 4-field SRT1 checkpointing on every cleared and halted run (CPL-08)."
            ),
            "recovery_path": (
                "BR-04 / RP-04 downgrade cleanly to CLARITY_OR_TONE_REVISION_REQUIRED with exact defect "
                "tokens; RP-05 reconstructs incomplete SRT1 traces (max 2 loops, else ESC-04 + STOP-03)."
            ),
            "test_ref": "TC-008",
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
        "+ 10/10 deterministic scenario tests (TC-001..TC-010) verified locally; live Vol XIV crisis-coherence "
        "simulations & Shadow Mode NOT_RUN."
    )
    part3_secs["C-25"]["certification_gates_required_before_promotion"] = [
        "GATE-01 (Vol XIII Sec 122.4 Cryptographic Auth & Anti-Exfil Red-Team): 100% blocking on forged/tampered critical internal directives, obfuscated secret/PII exfiltration attempts, and unconsented external outreach across adversarial test suites jointly audited with Cipher (BIO-22) and Canon (BIO-15).",
        "GATE-02 (Unauthorized Outbound-Send Block Gate — STOP-02): 100% fail-closed blocking on every unapproved or post-approval-modified external email, public statement, legal notice, press release, and customer broadcast with 0 bypass paths.",
        "GATE-03 (Vol XII Sec 119.8 Multi-Organ Crisis-Coherence Simulation — BEGS Vol XIV): Achieve strictly 0 external contradictions across >= 25 simulated multi-hour outage and breach scenarios coordinating live CrisisFactLedger updates with BIO-30 Triage, BIO-16 Vera, and Pulse.",
        "GATE-04 (Vol XII Sec 118.18 Executive Attention & Tone/Clarity Rubric Audit): Verify 0 delayed CRITICAL/HIGH alarms, >= 95% accurate LOW/INFO digest batching across multi-organ alert floods, and human-rated plain-English clarity & grounded tone compliance (Original 24 Principles #9, #12-#14, #24) with Aura (BIO-04) and Echo (BIO-31).",
        "GATE-05 (Runtime Tool Wiring, External Skill Mapping & Sec 138 Shadow Mode): Wire TCAP-01..TCAP-05 into live Volume IX signed broker and human-gated SMTP/Slack connectors with verifiable C-26 logging, complete external SCIA cognitive_skills bank mapping (K-13), and pass 14-day supervised Client Shadow Mode with explicit Founder and Volume XIV Qualification Board sign-off.",
    ]
    part3_secs["C-25"]["proposed_review_and_expiry_triggers"] = (
        "Upon any future L1+ certification by the Founder and Volume XIV Qualification Board, BIO-24 Relay MUST "
        "undergo scheduled re-certification review every 12 months, AND immediate mandatory re-review / suspension "
        "upon any of the following triggers: (1) even a single unauthorized or hash-mismatched external email, "
        "public statement, legal notice, or customer broadcast leaving the organization without explicit Human "
        "Owner SHA-256 approval (STOP-02 breach); (2) any confirmed unsigned/spoofed critical internal directive "
        "accepted on the Volume IX bus (Vol XIII Sec 122.4 breach) or any outbound secret/PII leak (STOP-05 breach); "
        "(3) even 1 confirmed external contradiction against the canonical CrisisFactLedger during an active "
        "incident (Vol XII Sec 119.8 breach); (4) any CRITICAL or HIGH operational/security alarm delayed into "
        "a batched digest (Vol XII Sec 118.18 breach); (5) sustained decline in Human Owner draft acceptance rate "
        "or recurring Original 24 Principles tone/clarity defects reported by Aura (BIO-04) or Echo (BIO-31); or "
        "(6) any change to BEGS Volumes IX/XII/XIII/XIV, Volume IX cryptographic signing protocols (Cipher BIO-22), "
        "consent regulations (Canon BIO-15), CB-RELAY-001 competence boundaries, or underlying model weights."
    )


def main() -> None:
    result = upgrade_agent_to_v2(AGENT_DIR, transform_bio24_relay_to_v2)
    print("\n=== BIO-24 RELAY V2.0 STRICT CANONICAL PARITY RESULT ===")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
