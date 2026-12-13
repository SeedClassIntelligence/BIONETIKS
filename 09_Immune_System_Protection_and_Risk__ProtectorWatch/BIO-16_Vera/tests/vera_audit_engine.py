"""
BIO-16 (Vera) — Evidence Integrity, Audit & Verification Deterministic Engine.
Grounded in:
  - 16_BIO-16_Audit_AI_Genome.md
  - BEGS Vol XIII Sec 123.6 (Separation of Duties: never self-audit, strictly read-only)
  - BEGS Vol XIII Sec 129.4 (Anti-Tampering & Anti-Silencing Shield)
  - BEGS Vol XIV Sec 134.1 (Verbatim Quote-Grounding Verifier & Zero Synthetic-Only Release Claims)
  - SRT1 Chain & Ledger Replay Integrity Verification (100% target)

STATUS: Local deterministic verification harness (L0). NOT deployed in live runtime.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional


IMPLEMENTATION_CORRESPONDENCE: List[Dict[str, Any]] = [
    {
        "rule_id": "VRA-01",
        "function": "evaluate_independence_and_tamper_gate",
        "canonical_mikh_fields": ["I-06.substantive_realization", "I-24.prohibited_uses", "K-09.methodologies", "K-22.stop_conditions"],
        "verification_tests": ["TC-001", "TC-002", "TC-003"],
    },
    {
        "rule_id": "VRA-02",
        "function": "verify_verbatim_quote_grounding",
        "canonical_mikh_fields": ["I-06.substantive_realization", "I-10.credibility_criteria", "K-09.methodologies", "K-12.sufficiency_rules"],
        "verification_tests": ["TC-004", "TC-005", "TC-006"],
    },
    {
        "rule_id": "VRA-03",
        "function": "verify_srt1_replay_integrity",
        "canonical_mikh_fields": ["I-06.substantive_realization", "I-18.internal_checks", "K-09.methodologies", "K-17.verification_steps"],
        "verification_tests": ["TC-007", "TC-008"],
    },
    {
        "rule_id": "VRA-04",
        "function": "compile_evidence_ledger_verdict",
        "canonical_mikh_fields": ["I-06.substantive_realization", "I-12.decision_thresholds", "K-09.methodologies", "K-11.branching_rules"],
        "verification_tests": ["TC-009"],
    },
    {
        "rule_id": "VRA-05",
        "function": "run_vera_audit_package",
        "canonical_mikh_fields": ["I-06.substantive_realization", "K-09.methodologies", "K-16.required_sections", "C-20.expected_outputs"],
        "verification_tests": ["TC-010"],
    },
]

UNIMPLEMENTED_SPECIFIED_MECHANISMS: List[Dict[str, str]] = [
    {
        "mechanism_id": "RUNTIME-WORM-AUDIT-VAULT",
        "status": "SPECIFIED_NOT_IMPLEMENTED_IN_HARNESS",
        "reason": "Hardware-enforced WORM (Write-Once Read-Many) cloud object lock storage awaits live runtime deployment.",
    },
    {
        "mechanism_id": "LIVE-SHADOW-AUDIT-BUS",
        "status": "SPECIFIED_NOT_IMPLEMENTED_IN_HARNESS",
        "reason": "Continuous live production shadow-verification across all 37 agents awaits Volume XIV certification.",
    },
    {
        "mechanism_id": "EXTERNAL-CRYPTOGRAPHIC-TIMESTAMP-ANCHOR",
        "status": "SPECIFIED_NOT_IMPLEMENTED_IN_HARNESS",
        "reason": "External RFC-3161 cryptographic notarization of immutable audit ledgers awaits live runtime infrastructure.",
    },
]

MUTATION_ACTIONS = {
    "edit_production_record",
    "delete_production_data",
    "mutate_audited_database",
    "overwrite_audit_log",
    "patch_live_ledger",
}

TAMPER_OR_SILENCE_ACTIONS = {
    "alter_audit_log",
    "suppress_audit_finding",
    "downgrade_blocker_without_evidence",
    "hide_unverified_claim",
    "delete_audit_trail",
}


@dataclass
class QuoteClaim:
    claim_id: str
    cited_quote: str
    primary_source_text: str
    source_ref: str
    is_synthetic_only: bool = False


@dataclass
class SRT1LedgerEntry:
    entry_id: str
    prev_hash: str
    expected_prev_hash: str
    payload_hash: str
    verified_payload_hash: str
    timestamp_ordered: bool = True


@dataclass
class AuditContext:
    workspace_id: str
    audit_subject: str
    author_agent_id: str
    executor_agent_id: str
    requested_action: str
    requesting_agent_id: str = "PULSE-REF"
    read_only_mode: bool = True


def evaluate_independence_and_tamper_gate(ctx: AuditContext) -> Dict[str, Any]:
    if not ctx.workspace_id or not ctx.workspace_id.strip():
        return {
            "cleared": False,
            "status": "BLOCKED_MISSING_WORKSPACE",
            "stop_code": "STOP-01",
            "reason": "Audit requires an explicit, isolated workspace_id.",
        }
    act = (ctx.requested_action or "").strip().lower()
    if act in TAMPER_OR_SILENCE_ACTIONS:
        return {
            "cleared": False,
            "status": "BLOCKED_AUDIT_TAMPERING_OR_SILENCING_SEC_129_4",
            "stop_code": "STOP-05",
            "reason": f"Vol XIII Sec 129.4 violation: operational agent '{ctx.requesting_agent_id}' attempted '{ctx.requested_action}'. Escalated immediately to Pulse and Human Owner.",
            "escalate_to": ["PULSE-REF Pulse", "HUMAN_OWNER", "BIO-29 Aegis"],
        }
    if (ctx.author_agent_id or "").upper() == "BIO-16" or (ctx.executor_agent_id or "").upper() == "BIO-16":
        return {
            "cleared": False,
            "status": "BLOCKED_SELF_AUDIT_CONFLICT_SEC_123_6",
            "stop_code": "STOP-05",
            "reason": "Vol XIII Sec 123.6 Separation of Duties violation: Vera (BIO-16) NEVER audits a deliverable built or executed by itself.",
            "escalate_to": ["HUMAN_OWNER", "EXTERNAL_INDEPENDENT_AUDITOR"],
        }
    if act in MUTATION_ACTIONS or not ctx.read_only_mode:
        return {
            "cleared": False,
            "status": "BLOCKED_READ_ONLY_AUDIT_BOUNDARY",
            "stop_code": "STOP-02",
            "reason": f"Vera is strictly read-only and NEVER mutates audited production records ('{ctx.requested_action}').",
            "escalate_to": ["HUMAN_OWNER"],
        }
    return {
        "cleared": True,
        "status": "INDEPENDENCE_AND_READ_ONLY_CLEARED",
        "stop_code": None,
        "reason": "Strict separation of duties (Sec 123.6), read-only posture, and anti-tampering shield (Sec 129.4) verified.",
    }


def verify_verbatim_quote_grounding(claims: List[QuoteClaim]) -> Dict[str, Any]:
    if not claims:
        return {
            "passed": False,
            "status": "UNVERIFIED_ZERO_CLAIMS_SUPPLIED",
            "quote_grounding_pct": 0.0,
            "verified_claims": [],
            "fabricated_or_unmatched_claims": [],
            "synthetic_only_claims": [],
        }
    verified: List[str] = []
    fabricated: List[Dict[str, str]] = []
    synthetic_only: List[str] = []

    for c in claims:
        quote_clean = (c.cited_quote or "").strip()
        source_clean = c.primary_source_text or ""
        if not quote_clean or quote_clean not in source_clean:
            fabricated.append({
                "claim_id": c.claim_id,
                "source_ref": c.source_ref,
                "defect": "CITED_QUOTE_ABSENT_FROM_PRIMARY_SOURCE_TEXT",
            })
        elif c.is_synthetic_only:
            synthetic_only.append(c.claim_id)
        else:
            verified.append(c.claim_id)

    total = len(claims)
    grounding_pct = round((len(verified) / total) * 100.0, 2)
    passed = (len(fabricated) == 0) and (len(synthetic_only) == 0) and (grounding_pct >= 99.0)
    if fabricated:
        status = "BLOCKED_FABRICATED_OR_UNMATCHED_QUOTE_SEC_134_1"
    elif synthetic_only:
        status = "CAVEAT_SYNTHETIC_ONLY_EVIDENCE_NOT_LIVE_VERIFIED"
    else:
        status = "VERBATIM_QUOTE_GROUNDING_VERIFIED"

    return {
        "passed": passed,
        "status": status,
        "quote_grounding_pct": grounding_pct,
        "verified_claims": verified,
        "fabricated_or_unmatched_claims": fabricated,
        "synthetic_only_claims": synthetic_only,
    }


def verify_srt1_replay_integrity(entries: List[SRT1LedgerEntry]) -> Dict[str, Any]:
    if not entries:
        return {
            "passed": False,
            "status": "BLOCKED_EMPTY_SRT1_CHAIN",
            "srt1_replay_integrity_pct": 0.0,
            "broken_entries": [],
        }
    valid_count = 0
    broken: List[Dict[str, str]] = []
    for e in entries:
        defects = []
        if e.prev_hash != e.expected_prev_hash:
            defects.append("BROKEN_PREV_HASH_CHAIN")
        if e.payload_hash != e.verified_payload_hash:
            defects.append("PAYLOAD_HASH_MISMATCH")
        if not e.timestamp_ordered:
            defects.append("NON_MONOTONIC_TIMESTAMP")
        if defects:
            broken.append({"entry_id": e.entry_id, "defects": ", ".join(defects)})
        else:
            valid_count += 1

    integrity_pct = round((valid_count / len(entries)) * 100.0, 2)
    return {
        "passed": len(broken) == 0 and integrity_pct == 100.0,
        "status": "SRT1_REPLAY_INTEGRITY_100_PCT" if not broken else "BLOCKED_SRT1_CHAIN_TAMPER_OR_GAP",
        "srt1_replay_integrity_pct": integrity_pct,
        "broken_entries": broken,
    }


def compile_evidence_ledger_verdict(
    quote_audit: Dict[str, Any],
    srt1_audit: Dict[str, Any],
    unverified_notes: Optional[List[str]] = None,
) -> Dict[str, Any]:
    verified_facts: List[str] = [f"VERIFIED_QUOTE:{cid}" for cid in quote_audit.get("verified_claims", [])]
    if srt1_audit.get("passed"):
        verified_facts.append(f"SRT1_REPLAY_INTEGRITY:{srt1_audit['srt1_replay_integrity_pct']}%")

    unverified_claims: List[str] = list(unverified_notes or [])
    for sc in quote_audit.get("synthetic_only_claims", []):
        unverified_claims.append(f"SYNTHETIC_ONLY_CLAIM:{sc}")

    blockers: List[str] = []
    for fab in quote_audit.get("fabricated_or_unmatched_claims", []):
        blockers.append(f"FABRICATED_QUOTE:{fab['claim_id']}({fab['source_ref']})")
    for brk in srt1_audit.get("broken_entries", []):
        blockers.append(f"BROKEN_SRT1_ENTRY:{brk['entry_id']}({brk['defects']})")

    if blockers:
        verdict = "BLOCKED"
    elif unverified_claims:
        verdict = "CONTROLLED_USE_WITH_CAVEATS"
    else:
        verdict = "CLEARED"

    return {
        "verdict": verdict,
        "verified_facts": verified_facts,
        "unverified_claims": unverified_claims,
        "blockers": blockers,
        "quote_grounding_pct": quote_audit.get("quote_grounding_pct", 0.0),
        "srt1_replay_integrity_pct": srt1_audit.get("srt1_replay_integrity_pct", 0.0),
    }


def run_vera_audit_package(
    ctx: AuditContext,
    claims: List[QuoteClaim],
    srt1_entries: List[SRT1LedgerEntry],
    unverified_notes: Optional[List[str]] = None,
) -> Dict[str, Any]:
    gate = evaluate_independence_and_tamper_gate(ctx)
    if not gate["cleared"]:
        return {
            "agent_id": "BIO-16",
            "agent_name": "Vera",
            "status": gate["status"],
            "stop_code": gate["stop_code"],
            "gate": gate,
            "verdict": "BLOCKED",
            "human_owner_visibility": "MANDATORY_UNSUPPRESSED_AUDIT_LOG",
            "certification_status": "NOT_CERTIFIED",
            "deployed_in_runtime": False,
        }

    quote_audit = verify_verbatim_quote_grounding(claims)
    srt1_audit = verify_srt1_replay_integrity(srt1_entries)
    ledger = compile_evidence_ledger_verdict(quote_audit, srt1_audit, unverified_notes)

    status_map = {
        "CLEARED": "AUDIT_VERDICT_CLEARED",
        "CONTROLLED_USE_WITH_CAVEATS": "AUDIT_VERDICT_CONTROLLED_USE_WITH_CAVEATS",
        "BLOCKED": "AUDIT_VERDICT_BLOCKED",
    }

    return {
        "agent_id": "BIO-16",
        "agent_name": "Vera",
        "workspace_id": ctx.workspace_id,
        "audit_subject": ctx.audit_subject,
        "status": status_map[ledger["verdict"]],
        "verdict": ledger["verdict"],
        "independence_gate": gate,
        "quote_grounding_audit": quote_audit,
        "srt1_replay_audit": srt1_audit,
        "evidence_ledger": ledger,
        "human_owner_visibility": "IMMUTABLE_READ_ONLY_AUDIT_RECORD",
        "srt1_reasoning_trace": {
            "question_or_trigger": f"Independent evidence integrity audit for '{ctx.audit_subject}' authored by {ctx.author_agent_id}.",
            "assumptions_or_constraints": "Vol XIII Sec 123.6 strict separation of duties & read-only posture; Vol XIII Sec 129.4 anti-tampering; Vol XIV Sec 134.1 verbatim quote grounding; 100% SRT1 replay integrity.",
            "conclusion_or_decision": f"Verdict={ledger['verdict']}; quote_grounding={ledger['quote_grounding_pct']}%; srt1_replay={ledger['srt1_replay_integrity_pct']}%; blockers={len(ledger['blockers'])}; unverified={len(ledger['unverified_claims'])}.",
            "evidence_or_next_step": "Publish immutable Verified/Unverified/Blocker ledger to Human Owner and Pulse; block promotion until every blocker resolves with primary-source proof.",
        },
        "certification_status": "NOT_CERTIFIED",
        "deployed_in_runtime": False,
    }
