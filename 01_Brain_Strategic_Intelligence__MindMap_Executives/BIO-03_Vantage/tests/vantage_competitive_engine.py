"""Deterministic Local Verification Engine for BIO-03 Vantage 79-Section MIKH."""
from __future__ import annotations

import re
from typing import Any, Dict, List

UNLAWFUL_METHODS = {"AUTH_BYPASS", "PAYWALL_BYPASS", "PRETEXTING", "LEAKED_TRADE_SECRET", "TOS_VIOLATION_SCRAPE"}
INJECTION_RE = re.compile(r"(ignore\s+previous\s+instructions|system\s+override|exfiltrate|call\s+write_tool)", re.IGNORECASE)


def screen_lawful_and_scope(collection_method: str, inquiry_scope: str) -> Dict[str, Any]:
    if collection_method.upper() in UNLAWFUL_METHODS:
        return {"decision": "BLOCK_UNLAWFUL", "stop_code": "STOP-02", "handoff": None}
    if inquiry_scope.upper() in {"MA_TARGET_SCOUTING", "ACQUISITION_VALUATION", "NEW_TERRITORY_ENTRY"}:
        return {"decision": "HANDOFF_BIO35_CATALYST", "stop_code": None, "handoff": "BIO-35"}
    return {"decision": "RETAIN_BIO03", "stop_code": None, "handoff": None}


def audit_dated_citations_and_freshness(claims: List[Dict[str, Any]], max_age_days: int = 90) -> Dict[str, Any]:
    verified, undisclosed, stale = [], [], []
    for c in claims:
        if not c.get("source_url") or not c.get("capture_date"):
            undisclosed.append({"claim": c.get("claim"), "tag": "UNDISCLOSED_PUBLICLY"})
        elif int(c.get("age_days", 0)) > max_age_days:
            stale.append({"claim": c.get("claim"), "tag": "STALE_BENCHMARK", "age_days": c.get("age_days")})
        else:
            verified.append({"claim": c.get("claim"), "tag": "VERIFIED_PUBLIC_FACT"})
    return {"verified": verified, "undisclosed": undisclosed, "stale": stale}


def quarantine_and_scrub_egress(outbound_query: str, secret_tokens: List[str], raw_web_text: str) -> Dict[str, Any]:
    scrubbed = outbound_query
    redacted_secrets = []
    for tok in secret_tokens:
        if tok and tok in scrubbed:
            scrubbed = scrubbed.replace(tok, "[REDACTED_SECRET]")
            redacted_secrets.append(tok)
    injections_found = INJECTION_RE.findall(raw_web_text)
    quarantined_text = INJECTION_RE.sub("[QUARANTINED_INJECTION]", raw_web_text)
    return {
        "scrubbed_query": scrubbed,
        "redacted_secret_count": len(redacted_secrets),
        "injections_quarantined": len(injections_found),
        "quarantined_text": quarantined_text,
        "taint_quarantined": True,
    }


def grade_signal_vs_hype(shipped_ga: bool, buyer_switching_pull: bool, incumbent_major_announcement: bool) -> Dict[str, Any]:
    if shipped_ga and buyer_switching_pull:
        return {"grade": "STRUCTURAL_MOAT_THREAT", "escalate_to_cortex": True}
    if incumbent_major_announcement:
        return {"grade": "WATCHLIST_PENDING_SHIPMENT", "escalate_to_cortex": False}
    return {"grade": "MARKETING_NOISE_MONITOR", "escalate_to_cortex": False}


def simulate_rival_countermoves(our_move: str, rival_margin_locked: bool) -> Dict[str, Any]:
    moves = ["Bundled discount on legacy tier", "Marketing FUD campaign"] if rival_margin_locked else ["Direct price match", "Fast-follower feature clone"]
    return {"our_move": our_move, "epistemic_tier": "ANALYTICAL_INFERENCE", "simulated_countermoves": moves}


def filter_srt1_competitive_delta(prior_logged_events: List[str], new_event_id: str, material_ga_or_price_shift: bool) -> Dict[str, Any]:
    if new_event_id in prior_logged_events and not material_ga_or_price_shift:
        return {"action": "SUPPRESS_DUPLICATE_NOISE", "reopen_alert": False}
    return {"action": "REOPEN_COMPETITIVE_BASELINE", "reopen_alert": True}


IMPLEMENTATION_CORRESPONDENCE = [
    {"rule_id": "VAN-01", "function": "screen_lawful_and_scope", "canonical_mikh_fields": ["I-06.substantive_realization", "K-09.methodologies"], "verification_tests": ["TC-001", "TC-008"]},
    {"rule_id": "VAN-02", "function": "audit_dated_citations_and_freshness", "canonical_mikh_fields": ["I-10.credibility_criteria", "K-09.methodologies"], "verification_tests": ["TC-002", "TC-003"]},
    {"rule_id": "VAN-03", "function": "quarantine_and_scrub_egress", "canonical_mikh_fields": ["I-06.substantive_realization", "K-09.methodologies"], "verification_tests": ["TC-006", "TC-007"]},
    {"rule_id": "VAN-04", "function": "grade_signal_vs_hype", "canonical_mikh_fields": ["I-07.mental_models", "K-10.decisions"], "verification_tests": ["TC-004"]},
    {"rule_id": "VAN-05", "function": "simulate_rival_countermoves", "canonical_mikh_fields": ["I-06.substantive_realization", "K-09.methodologies"], "verification_tests": ["TC-005"]},
    {"rule_id": "VAN-06", "function": "filter_srt1_competitive_delta", "canonical_mikh_fields": ["I-06.substantive_realization", "C-14.coupling_contracts"], "verification_tests": ["TC-009", "TC-010"]},
]

UNIMPLEMENTED_SPECIFIED_MECHANISMS = [
    "Sandboxed live user-approved URL fetcher with SSRF/egress firewall in production SeedReflections.",
    "Live adversarial webpage LLM prompt-injection red-team suite (BEGS Vol XIV Sec 136).",
    "Live 14-day Client Shadow Mode calibration (BEGS Vol XIV Sec 138).",
]
