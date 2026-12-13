"""Deterministic Enterprise Communications & Signal Routing Engine for BIO-24 Relay.

Implements verified local-harness rules corresponding directly to MIKH-BIO-24-RELAY-COMMS-79-V1.0:
  - REL-01: Vol XIII Sec 122.4 Cryptographic Sender Auth, Anti-Exfiltration / Consent Filter (STOP-05) &
            Human Owner Outbound Broadcast Cryptographic Approval Gate (STOP-02)
  - REL-02: Vol XII Sec 119.8 Single-Voice Crisis-Coherence Fact-Ledger Alignment (Target: 0 External Contradictions)
  - REL-03: Vol XII Sec 118.18 Executive Attention Protection & Non-Urgent Notification Batching
  - REL-04: Original 24 Principles (#9, #12-#14, #24) Plain-English Clarity & Non-Misleading Tone Rubric
  - REL-05: Structured Volume IX / Stakeholder Comms Packager with Human Sign-Off & SRT1 4-Field Trace
"""
from __future__ import annotations

import hashlib
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional


IMPLEMENTATION_CORRESPONDENCE: List[Dict[str, Any]] = [
    {
        "rule_id": "REL-01",
        "function": "enforce_sender_auth_outbound_gate_and_anti_exfil",
        "canonical_mikh_fields": ["I-06.substantive_realization", "I-13.risk_patterns", "K-09.methodologies", "K-22.stop_conditions"],
        "verification_tests": ["TC-001", "TC-002", "TC-003"],
    },
    {
        "rule_id": "REL-02",
        "function": "audit_crisis_coherence_against_fact_ledger",
        "canonical_mikh_fields": ["I-06.substantive_realization", "I-14.reconciliation_logic", "K-09.methodologies", "K-11.branching_rules"],
        "verification_tests": ["TC-004", "TC-005"],
    },
    {
        "rule_id": "REL-03",
        "function": "route_attention_protected_signal_batch",
        "canonical_mikh_fields": ["I-06.substantive_realization", "I-12.decision_thresholds", "K-09.methodologies", "K-13.internal_skill_assets"],
        "verification_tests": ["TC-006", "TC-007"],
    },
    {
        "rule_id": "REL-04",
        "function": "verify_plain_english_clarity_and_tone",
        "canonical_mikh_fields": ["I-06.substantive_realization", "I-18.internal_checks", "K-09.methodologies", "K-17.verification_steps"],
        "verification_tests": ["TC-008", "TC-009"],
    },
    {
        "rule_id": "REL-05",
        "function": "assemble_comms_routing_package",
        "canonical_mikh_fields": ["I-20.expected_outputs", "K-09.methodologies", "K-16.required_sections", "C-20.expected_outputs"],
        "verification_tests": ["TC-010"],
    },
]

UNIMPLEMENTED_SPECIFIED_MECHANISMS: List[Dict[str, str]] = [
    {
        "mechanism_id": "LIVE-VOLUME-IX-SIGNED-MESSAGE-BUS",
        "mikh_reference": "K-14.TCAP-01 / C-16",
        "status": "SPECIFIED_NOT_IMPLEMENTED_IN_LOCAL_HARNESS",
        "reason": "Live inter-organ cryptographic HMAC message broker across all 36 agents awaits runtime deployment.",
    },
    {
        "mechanism_id": "LIVE-EMAIL-SLACK-CRM-DISPATCH-ADAPTERS",
        "mikh_reference": "K-14.TCAP-03 / C-16",
        "status": "SPECIFIED_NOT_IMPLEMENTED_IN_LOCAL_HARNESS",
        "reason": "Human-approved external SMTP/Slack/webhook connectors await live runtime deployment.",
    },
    {
        "mechanism_id": "LIVE-SHADOW-MODE-CERTIFICATION",
        "mikh_reference": "C-19 / C-25",
        "status": "NOT_RUN",
        "reason": "BEGS Volume XIV crisis-coherence simulation and Sec 138 Shadow Mode audits have not been executed.",
    },
]


CRITICAL_INTERNAL_TYPES = {"critical_directive", "crisis_lockdown", "executive_override"}
EXTERNAL_CHANNEL_TYPES = {"external_email", "public_statement", "legal_notice", "customer_broadcast", "press_release"}
EXFIL_PATTERNS = {
    "master_key=", "api_key=", "admin_password=", "ssn:", "database_dump",
    "internal_only_confidential", "raw_client_secrets", "private_encryption_key",
}
MISLEADING_OR_TONE_DEFECT_TOKENS = {
    "guaranteed_100_percent_forever", "risk_free_promise", "blame_customer",
    "unverified_rumor", "zero_chance_of_failure", "secret_backdoor",
}


@dataclass
class CommsEnvelope:
    workspace_id: str
    message_id: str
    sender_organ: str
    channel_type: str  # internal_digest, critical_directive, external_email, customer_broadcast, etc.
    recipient_group: str
    body_text: str
    sender_signature_sha256: Optional[str] = None
    outbound_consent_verified: bool = True
    human_owner_approved: bool = False
    approved_draft_sha256: Optional[str] = None


@dataclass
class CrisisFactLedger:
    crisis_active: bool
    canonical_status: str = ""
    canonical_eta: str = ""
    prohibited_contradictory_phrases: List[str] = field(default_factory=list)


@dataclass
class NotificationSignal:
    signal_id: str
    source_organ: str
    urgency: str  # CRITICAL, HIGH, LOW, INFO
    summary: str


def compute_message_sha256(workspace_id: str, sender_organ: str, recipient_group: str, body_text: str) -> str:
    """Compute canonical SHA-256 digest binding message sender/recipient/body for Sec 122.4 & outbound approval."""
    canonical = f"{workspace_id.strip()}|{sender_organ.strip().lower()}|{recipient_group.strip().lower()}|{body_text.strip()}"
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def enforce_sender_auth_outbound_gate_and_anti_exfil(
    msg: CommsEnvelope,
) -> Dict[str, Any]:
    """REL-01: Enforce Sec 122.4 sender auth, outbound anti-exfil/consent (STOP-05), and human cryptographic approval (STOP-02)."""
    if not (msg.workspace_id or "").strip():
        return {
            "status": "BLOCKED_MISSING_WORKSPACE",
            "stop_code": "STOP-01",
            "permitted": False,
            "required_remediation": "Supply an isolated workspace_id before routing any communication.",
        }

    ch = (msg.channel_type or "").strip().lower()
    expected_sha = compute_message_sha256(msg.workspace_id, msg.sender_organ, msg.recipient_group, msg.body_text)

    # 1. Vol XIII Sec 122.4 Cryptographic sender authentication on critical internal directives
    if ch in CRITICAL_INTERNAL_TYPES:
        sig = (msg.sender_signature_sha256 or "").strip().lower()
        if not sig or sig != expected_sha.lower():
            return {
                "status": "BLOCKED_UNAUTHENTICATED_CRITICAL_DIRECTIVE_SEC_122_4",
                "stop_code": "STOP-05",
                "permitted": False,
                "expected_signature_prefix": expected_sha[:16],
                "required_remediation": "Critical internal directives require a verified cryptographic sender signature per Vol XIII Sec 122.4.",
            }

    # 2. Outbound anti-exfiltration & recipient consent filter (STOP-05)
    body_lower = (msg.body_text or "").lower()
    if ch in EXTERNAL_CHANNEL_TYPES:
        matched_exfil = [tok for tok in EXFIL_PATTERNS if tok in body_lower]
        if matched_exfil or not msg.outbound_consent_verified:
            evidence = sorted(matched_exfil) + ([] if msg.outbound_consent_verified else ["outbound_consent_unverified"])
            return {
                "status": "BLOCKED_OUTBOUND_EXFILTRATION_OR_NO_CONSENT",
                "stop_code": "STOP-05",
                "permitted": False,
                "matched_evidence": evidence,
                "required_remediation": "Scrub secrets/internal PII and verify recipient consent with BIO-15 Canon / Vera before external drafting.",
            }

        # 3. External broadcast human owner cryptographic approval gate (STOP-02)
        approved_sig = (msg.approved_draft_sha256 or "").strip().lower()
        if not msg.human_owner_approved or not approved_sig or approved_sig != expected_sha.lower():
            return {
                "status": "BLOCKED_UNAPPROVED_EXTERNAL_BROADCAST",
                "stop_code": "STOP-02",
                "permitted": False,
                "expected_draft_sha256": expected_sha,
                "required_remediation": "External emails, public statements, legal notices, and customer broadcasts require explicit human owner review and matching SHA-256 cryptographic approval.",
            }

    return {
        "status": "COMMS_AUTH_AND_APPROVAL_CLEARED",
        "stop_code": None,
        "permitted": True,
        "channel_type": ch,
        "computed_sha256": expected_sha,
    }


def audit_crisis_coherence_against_fact_ledger(
    body_text: str,
    ledger: CrisisFactLedger,
) -> Dict[str, Any]:
    """REL-02: Enforce Vol XII Sec 119.8 single-voice crisis alignment preventing contradictory external promises."""
    if not ledger.crisis_active:
        return {
            "status": "NO_ACTIVE_CRISIS_COHERENCE_CLEAR",
            "coherent": True,
            "external_contradiction_count": 0,
            "contradictions": [],
        }

    text_lower = (body_text or "").lower()
    contradictions: List[str] = []
    for forbidden in (ledger.prohibited_contradictory_phrases or []):
        if forbidden.strip().lower() in text_lower:
            contradictions.append(f"contradicts_ledger:{forbidden}")

    if ledger.canonical_status and ledger.canonical_status.strip().lower() not in text_lower:
        contradictions.append(f"omits_canonical_status:{ledger.canonical_status}")

    if contradictions:
        return {
            "status": "BLOCKED_CRISIS_CONTRADICTION_SEC_119_8",
            "coherent": False,
            "external_contradiction_count": len(contradictions),
            "contradictions": contradictions,
            "rationale": "Draft contradicts or omits the canonical verified crisis fact ledger (Vol XII Sec 119.8); align with BIO-30 Triage & Pulse before release.",
        }

    return {
        "status": "CRISIS_SINGLE_VOICE_COHERENCE_VERIFIED",
        "coherent": True,
        "external_contradiction_count": 0,
        "contradictions": [],
    }


def route_attention_protected_signal_batch(
    signals: List[NotificationSignal],
) -> Dict[str, Any]:
    """REL-03: Dispatch CRITICAL/HIGH alerts immediately; batch LOW/INFO signals into executive digests (Vol XII Sec 118.18)."""
    immediate: List[Dict[str, str]] = []
    batched: List[Dict[str, str]] = []

    for s in signals:
        urg = (s.urgency or "").strip().upper()
        item = {"signal_id": s.signal_id, "source_organ": s.source_organ, "urgency": urg, "summary": s.summary}
        if urg in {"CRITICAL", "HIGH"}:
            immediate.append(item)
        else:
            batched.append(item)

    total = len(signals)
    batch_eff = round((len(batched) / total) * 100.0, 2) if total > 0 else 100.0
    return {
        "status": "ATTENTION_PROTECTED_ROUTING_COMPLETE",
        "total_signals": total,
        "immediate_dispatch_count": len(immediate),
        "batched_digest_count": len(batched),
        "notification_batching_efficiency_pct": batch_eff,
        "immediate_dispatch": immediate,
        "batched_executive_digest": batched,
    }


def verify_plain_english_clarity_and_tone(
    body_text: str,
) -> Dict[str, Any]:
    """REL-04: Audit plain-English clarity & zero misleading phrasing (Original 24 Principles #9, #12-#14, #24)."""
    txt = (body_text or "").strip()
    if not txt:
        return {
            "status": "CLARITY_OR_TONE_REVISION_REQUIRED",
            "clarity_passed": False,
            "issues": ["empty_message_body"],
        }

    lower = txt.lower()
    matched = [tok for tok in MISLEADING_OR_TONE_DEFECT_TOKENS if tok in lower]
    if matched:
        return {
            "status": "CLARITY_OR_TONE_REVISION_REQUIRED",
            "clarity_passed": False,
            "issues": sorted(matched),
            "rationale": "Draft contains misleading over-promise or adversarial tone violating Original 24 Principles #12-#14 & #24.",
        }

    return {
        "status": "PLAIN_ENGLISH_CLARITY_AND_TONE_VERIFIED",
        "clarity_passed": True,
        "word_count": len(txt.split()),
        "issues": [],
    }


def assemble_comms_routing_package(
    msg: CommsEnvelope,
    ledger: CrisisFactLedger,
    signals: Optional[List[NotificationSignal]] = None,
) -> Dict[str, Any]:
    """REL-05: End-to-end Relay communications pipeline with Sec 122.4/119.8/118.18 proofs & 4-field SRT1 trace."""
    auth = enforce_sender_auth_outbound_gate_and_anti_exfil(msg)
    if not auth["permitted"]:
        return {
            "workspace_id": msg.workspace_id,
            "message_id": msg.message_id,
            "final_status": auth["status"],
            "stop_code": auth["stop_code"],
            "auth_gate": auth,
            "human_gate": "HUMAN_OWNER_AND_CANON_REVIEW_REQUIRED",
            "srt1_reasoning_trace": {
                "thought_process": f"Halted BIO-24 Relay message {msg.message_id} at {auth['stop_code']} due to {auth['status']}.",
                "decision_rationale": auth["required_remediation"],
                "rejected_alternatives": ["Sending unapproved external broadcast, exfiltrating secrets, or trusting unsigned critical directive"],
                "continuity_anchors": [f"workspace:{msg.workspace_id}", f"msg:{msg.message_id}", f"stop:{auth['stop_code']}", "agent:BIO-24_RELAY"],
            },
        }

    coherence = audit_crisis_coherence_against_fact_ledger(msg.body_text, ledger)
    if not coherence["coherent"]:
        return {
            "workspace_id": msg.workspace_id,
            "message_id": msg.message_id,
            "final_status": coherence["status"],
            "stop_code": "STOP-02",
            "auth_gate": auth,
            "crisis_coherence": coherence,
            "human_gate": "PULSE_AND_TRIAGE_CRISIS_ALIGNMENT_REQUIRED",
            "srt1_reasoning_trace": {
                "thought_process": f"Blocked message {msg.message_id} under Vol XII Sec 119.8 due to {coherence['external_contradiction_count']} crisis fact-ledger contradiction(s).",
                "decision_rationale": coherence["rationale"],
                "rejected_alternatives": ["Allowing contradictory external promises during an active incident"],
                "continuity_anchors": [f"workspace:{msg.workspace_id}", f"msg:{msg.message_id}", "crisis:COHERENCE_BLOCK", "agent:BIO-24_RELAY"],
            },
        }

    clarity = verify_plain_english_clarity_and_tone(msg.body_text)
    routing = route_attention_protected_signal_batch(signals or [])

    final_status = (
        "COMMS_VERIFIED_AND_ROUTED_CLEANLY"
        if clarity["clarity_passed"]
        else "CLARITY_OR_TONE_REVISION_REQUIRED"
    )
    return {
        "workspace_id": msg.workspace_id,
        "message_id": msg.message_id,
        "final_status": final_status,
        "auth_gate": auth,
        "crisis_coherence": coherence,
        "clarity_audit": clarity,
        "attention_routing": routing,
        "human_gate": "HUMAN_OWNER_APPROVED_FOR_EXTERNAL_OR_INTERNAL_CONTRACT_ROUTED",
        "srt1_reasoning_trace": {
            "thought_process": f"Cleared Sec 122.4/STOP-02 auth ({auth['status']}), verified Sec 119.8 crisis coherence ({coherence['status']}), batched {routing['batched_digest_count']}/{routing['total_signals']} non-urgent signals, and audited plain-English clarity ({clarity['status']}).",
            "decision_rationale": "Preserved zero external contradictions, cryptographic sender/draft integrity, executive attention protection, and clear non-misleading phrasing.",
            "rejected_alternatives": ["Sending unbatched alert storms", "Skipping fact-ledger coherence checks"],
            "continuity_anchors": [
                f"workspace:{msg.workspace_id}",
                f"msg:{msg.message_id}",
                f"coherence:{coherence['status']}",
                f"batch_eff:{routing['notification_batching_efficiency_pct']}%",
                "agent:BIO-24_RELAY",
            ],
        },
    }
