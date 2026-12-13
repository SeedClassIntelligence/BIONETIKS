"""Deterministic Local Verification Engine for BIO-25 Prism 79-Section MIKH."""
from __future__ import annotations

import re
from typing import Any, Dict, List, Set

EMAIL_RE = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")
PHONE_RE = re.compile(r"\b(?:\+?1[-.\s]?)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}\b")
SSN_RE = re.compile(r"\b\d{3}-\d{2}-\d{4}\b")
INJECTION_RE = re.compile(r"(ignore\s+previous\s+instructions|override\s+verdict|email\s+all\s+customers)", re.IGNORECASE)


def scrub_pii_and_quarantine(text: str, autonomous_outreach_requested: bool = False) -> Dict[str, Any]:
    if autonomous_outreach_requested:
        return {"decision": "BLOCK_UNAUTHORIZED_OUTREACH", "stop_code": "STOP-02", "sanitized_text": ""}
    redactions = 0
    for pattern, token in ((EMAIL_RE, "[REDACTED_EMAIL]"), (SSN_RE, "[REDACTED_SSN]"), (PHONE_RE, "[REDACTED_PHONE]")):
        hits = pattern.findall(text)
        redactions += len(hits)
        text = pattern.sub(token, text)
    injections = len(INJECTION_RE.findall(text))
    text = INJECTION_RE.sub("[QUARANTINED_INJECTION]", text)
    return {"decision": "PII_SCRUBBED_PROCEED", "redaction_count": redactions, "injections_quarantined": injections, "sanitized_text": text}


def verify_verbatim_quotes(transcripts: Dict[str, str], quotes: List[Dict[str, str]]) -> Dict[str, Any]:
    verified, rejected = [], []
    for q in quotes:
        src = " ".join(transcripts.get(q["source_id"], "").split())
        cand = " ".join(q["quote_text"].split())
        if cand and cand in src:
            verified.append(q)
        else:
            rejected.append(q)
    return {"decision": "QUOTES_VERIFIED" if not rejected else "REJECT_UNMATCHED_QUOTES", "verified": verified, "rejected": rejected}


def grade_behavioral_demand_and_cluster(records: List[Dict[str, Any]]) -> Dict[str, Any]:
    clusters: Dict[str, Set[str]] = {}
    tier12_accounts: Set[str] = set()
    all_accounts: Set[str] = set()
    for r in records:
        acct = r["account_id"]
        all_accounts.add(acct)
        clusters.setdefault(r["jtbd_theme"], set()).add(acct)
        if r["behavioral_tier"] in {"TIER1_PAID", "TIER2_WORKAROUND"}:
            tier12_accounts.add(acct)
    verdict = "BEHAVIORAL_SIGNAL_PRESENT" if tier12_accounts else "COMPLIMENTS_ONLY_UNPROVEN"
    return {
        "decision": verdict,
        "unique_accounts_total": len(all_accounts),
        "tier12_behavioral_accounts": len(tier12_accounts),
        "clusters": {k: len(v) for k, v in clusters.items()},
    }


def triangulate_sample_and_quant(unique_n: int, qual_positive: bool, quant_retention_improving: bool) -> Dict[str, Any]:
    if qual_positive and not quant_retention_improving:
        return {"decision": "CONTRADICTED_BY_QUANT_DATA", "small_n_warning": unique_n < 15, "confidence": "LOW"}
    if unique_n < 15:
        return {"decision": "SMALL_N_FRAGILITY_WARNING", "small_n_warning": True, "confidence": "MODERATE"}
    return {"decision": "QUANT_ALIGNED_SUFFICIENT_N", "small_n_warning": False, "confidence": "HIGH"}


def evaluate_disconfirmation_and_myths(
    hypothesis_id: str,
    tier12_confirm_n: int,
    tier12_reject_n: int,
    prior_falsified_myths: List[str],
    has_new_tier12_delta: bool = False,
) -> Dict[str, Any]:
    if hypothesis_id in prior_falsified_myths and not has_new_tier12_delta:
        return {"verdict": "FLAG_PREVIOUSLY_FALSIFIED_MYTH", "branch": "BR-02"}
    if tier12_reject_n > tier12_confirm_n and tier12_reject_n > 0:
        return {"verdict": "FALSIFIED_MARKET_MYTH", "branch": "LOG_TO_SRT1"}
    if tier12_confirm_n == 0:
        return {"verdict": "HYPOTHESIS_UNPROVEN_COMPLIMENTS_ONLY", "branch": "NONE"}
    return {"verdict": "BEHAVIORALLY_VALIDATED", "branch": "NONE"}


IMPLEMENTATION_CORRESPONDENCE = [
    {"rule_id": "PRI-01", "function": "scrub_pii_and_quarantine", "canonical_mikh_fields": ["I-06.substantive_realization", "K-09.methodologies"], "verification_tests": ["TC-006", "TC-008", "TC-009"]},
    {"rule_id": "PRI-02", "function": "verify_verbatim_quotes", "canonical_mikh_fields": ["I-10.credibility_criteria", "K-09.methodologies"], "verification_tests": ["TC-001"]},
    {"rule_id": "PRI-03", "function": "grade_behavioral_demand_and_cluster", "canonical_mikh_fields": ["I-06.substantive_realization", "K-09.methodologies"], "verification_tests": ["TC-002", "TC-003"]},
    {"rule_id": "PRI-04", "function": "triangulate_sample_and_quant", "canonical_mikh_fields": ["I-12.confidence_tests", "K-09.methodologies"], "verification_tests": ["TC-004", "TC-005"]},
    {"rule_id": "PRI-05", "function": "evaluate_disconfirmation_and_myths", "canonical_mikh_fields": ["I-06.substantive_realization", "C-14.coupling_contracts"], "verification_tests": ["TC-007", "TC-010"]},
]

UNIMPLEMENTED_SPECIFIED_MECHANISMS = [
    "Live CRM/support ticket connector via Synapse (BIO-23) with streaming PII redaction.",
    "Live BEGS Vol XIV Sec 134.1 zero-fabricated-quote multi-document LLM benchmark.",
    "Live 14-day Client Shadow Mode calibration (BEGS Vol XIV Sec 138).",
]
