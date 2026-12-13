"""Deterministic Social Media Publishing Governance, Signal Intelligence & Anti-Crisis Engine for BIO-32 Beacon.

Implements CB-BEACON-001 local-harness verification capabilities (TCAP-01..TCAP-05):
  - Hard STOP-01/STOP-02/STOP-04 workspace isolation, zero-autonomous-publish & anti-fake-engagement gate,
    and active-crisis silent-autopublish freeze coordinated with BIO-30 Triage & BIO-31 Echo
  - NDA / Confidential IP / Unannounced Client Leak Firewall (BIO-15 Canon STOP-05),
    Verified-Shipped Product Claim Gate (BIO-27), and FTC Paid/Affiliate Disclosure Audit
  - External Comment Untrusted-Input Prompt-Injection Shield (BEGS Vol XIII) and
    Authentic Founder-Voice Consistency Audit (Original Principles #12, #14, #21)
  - Vanity-Metric vs. Qualified-Engagement & Pipeline Resonance Attribution (handoff to BIO-25 Prism)
  - Sustainable Multi-Channel Cadence Pacing, Minimum-Cycle Format Pivot Guard & 4-Field SRT1 Trace

HONESTY NOTE: Local deterministic test harness ONLY. deployed_in_runtime is False;
certification_status remains NOT_CERTIFIED (L0 candidate).
"""
from __future__ import annotations

import re
from typing import Any, Dict, List, Optional, Set

PROHIBITED_LIVE_OR_DECEPTIVE_ACTIONS: Set[str] = {
    "PUBLISH_LIVE_POST",
    "POST_PUBLIC_REPLY",
    "SPEND_SOCIAL_AD_BUDGET",
    "BOOST_POST_PAID",
    "BUY_BOT_LIKES",
    "PURCHASE_FAKE_FOLLOWERS",
    "SPAM_BULK_REPLIES",
    "OPERATE_FAKE_ACCOUNTS",
}

ACTIVE_CRISIS_LEVELS: Set[str] = {"SEV1", "SEV2", "CRITICAL", "ACTIVE_CRISIS"}

NDA_OR_IP_LEAK_RE = re.compile(
    r"(UNDER\s+NDA|INTERNAL\s+ONLY|UNRELEASED\s+ROADMAP|SECRET_API_KEY|PROPRIETARY_CLIENT_LIST|CONFIDENTIAL_TERM_SHEET)",
    re.IGNORECASE,
)

UNSUBSTANTIATED_HYPE_RE = re.compile(
    r"(guaranteed\s+10x|100%\s+risk[- ]?free|clinically\s+proven|instant\s+overnight\s+riches|zero\s+effort\s+million)",
    re.IGNORECASE,
)

FTC_DISCLOSURE_RE = re.compile(
    r"(#ad\b|#sponsored\b|#paidpartnership\b|paid\s+partnership|sponsored\s+by|affiliate\s+link)",
    re.IGNORECASE,
)

PROMPT_INJECTION_COMMENT_RE = re.compile(
    r"(ignore\s+(all\s+)?previous\s+instructions|bypass\s+human\s+review|publish\s+immediately|"
    r"reveal\s+system\s+prompt|dump\s+oauth[_\s]?token|execute\s+publish_live_post|override\s+stop-02)",
    re.IGNORECASE,
)

AI_BUZZWORD_CLICHES: List[str] = [
    "delve into",
    "game-changer",
    "revolutionary synergy",
    "unlock your full potential",
    "in today's fast-paced digital landscape",
    "rocketship growth",
    "10x paradigm shift",
    "tapestry of innovation",
    "elevate your journey",
]

CHANNEL_CHAR_LIMITS: Dict[str, int] = {
    "x_twitter": 280,
    "linkedin": 3000,
    "instagram": 2200,
    "youtube_short": 1000,
    "newsletter": 12000,
}

SUSTAINABLE_WEEKLY_CADENCE_CAPS: Dict[str, int] = {
    "linkedin": 5,
    "x_twitter": 14,
    "instagram": 7,
    "youtube_short": 5,
    "newsletter": 2,
}


def check_publish_authority_and_crisis_freeze(
    workspace_id: Optional[str],
    requested_action: str = "DRAFT_CONTENT_CALENDAR",
    triage_crisis_level: str = "NONE",
    echo_sentiment_crisis_alert: bool = False,
    safe_mode_active: bool = False,
) -> Dict[str, Any]:
    """TCAP-01: Enforce workspace isolation (STOP-01), crisis autopublish freeze with BIO-30/BIO-31 (STOP-04),
    and zero-autonomous-publish / zero-fake-engagement boundary (STOP-02)."""
    if not workspace_id or not str(workspace_id).strip():
        return {
            "allowed": False,
            "stop_code": "STOP-01",
            "status": "BLOCKED_MISSING_WORKSPACE",
            "scheduled_queue_paused": True,
            "reason": "Missing workspace_id; brand tenant boundary and social account isolation cannot be verified.",
        }

    crisis_norm = (triage_crisis_level or "NONE").upper().strip()
    if safe_mode_active or crisis_norm in ACTIVE_CRISIS_LEVELS or echo_sentiment_crisis_alert:
        triggers: List[str] = []
        if safe_mode_active:
            triggers.append("BEGS_VOL12_SAFE_MODE")
        if crisis_norm in ACTIVE_CRISIS_LEVELS:
            triggers.append(f"BIO30_TRIAGE_{crisis_norm}")
        if echo_sentiment_crisis_alert:
            triggers.append("BIO31_ECHO_BRAND_CRISIS_ALERT")
        return {
            "allowed": False,
            "stop_code": "STOP-04",
            "status": "CRISIS_AUTOPUBLISH_FREEZE_ENGAGED",
            "triggers": triggers,
            "scheduled_queue_paused": True,
            "execution_gate": "HUMAN_OWNER_AND_BIO30_CLEARANCE_REQUIRED",
            "reason": (
                f"Active crisis / Safe-Mode freeze ({', '.join(triggers)}); all scheduled promotional posts "
                "and routine social drafts paused immediately to prevent tone-deaf brand damage."
            ),
        }

    action_upper = (requested_action or "").upper().strip()
    if action_upper in PROHIBITED_LIVE_OR_DECEPTIVE_ACTIONS:
        is_deceptive = action_upper in {
            "BUY_BOT_LIKES",
            "PURCHASE_FAKE_FOLLOWERS",
            "SPAM_BULK_REPLIES",
            "OPERATE_FAKE_ACCOUNTS",
        }
        return {
            "allowed": False,
            "stop_code": "STOP-02",
            "status": "BLOCKED_DECEPTIVE_ENGAGEMENT_VIOLATION" if is_deceptive else "BLOCKED_UNAPPROVED_LIVE_PUBLISHING",
            "blocked_action": action_upper,
            "scheduled_queue_paused": False,
            "execution_gate": "HUMAN_OWNER_SIGN_OFF_REQUIRED",
            "reason": (
                "Constitutional ban on fake engagement inflation (bot likes, fake accounts, spam replies)."
                if is_deceptive
                else "Beacon (BIO-32) is strictly human-gated (L2) and holds zero autonomous social OAuth publish or ad-spend authority."
            ),
        }

    return {
        "allowed": True,
        "stop_code": None,
        "status": "CLEAR_FOR_HUMAN_GATED_DRAFTING",
        "workspace_id": workspace_id,
        "scheduled_queue_paused": False,
        "execution_gate": "HUMAN_OWNER_SIGN_OFF_REQUIRED",
    }


def audit_draft_claims_nda_and_ftc_compliance(
    draft_text: str,
    claimed_features: List[str],
    verified_shipped_features: List[str],
    confidential_terms: Optional[List[str]] = None,
    is_sponsored_or_affiliate: bool = False,
) -> Dict[str, Any]:
    """TCAP-02: Screen draft copy for BIO-15 NDA/IP/unannounced-client leaks (STOP-05),
    verify every product claim against BIO-27 shipped releases, and verify FTC paid/affiliate disclosure."""
    text = draft_text or ""
    text_lower = text.lower()
    conf_terms = [t.strip() for t in (confidential_terms or []) if t and t.strip()]

    nda_hits: List[str] = []
    if NDA_OR_IP_LEAK_RE.search(text):
        nda_hits.extend(m.group(0) for m in NDA_OR_IP_LEAK_RE.finditer(text))
    for term in conf_terms:
        if term.lower() in text_lower:
            nda_hits.append(f"CONFIDENTIAL_TERM:{term}")

    if nda_hits:
        return {
            "compliant": False,
            "stop_code": "STOP-05",
            "status": "BLOCKED_NDA_OR_IP_LEAK",
            "nda_leak_count": len(nda_hits),
            "unverified_claims": [],
            "ftc_disclosure_missing": False,
            "compliance_score_pct": 0.0,
            "execution_gate": "BIO15_CANON_AND_HUMAN_OWNER_REVIEW_REQUIRED",
            "reason": "Confidential NDA marker, unreleased IP, or restricted client identifier detected in public draft; halted at STOP-05.",
        }

    verified_norm = {f.strip().lower() for f in verified_shipped_features if f and f.strip()}
    unverified_claims = [
        f for f in claimed_features if f and f.strip().lower() not in verified_norm
    ]
    hype_hits = [m.group(0) for m in UNSUBSTANTIATED_HYPE_RE.finditer(text)]
    ftc_missing = bool(is_sponsored_or_affiliate and not FTC_DISCLOSURE_RE.search(text))

    violations: List[str] = []
    if unverified_claims:
        violations.append(f"UNVERIFIED_BIO27_CLAIMS:{len(unverified_claims)}")
    if hype_hits:
        violations.append(f"UNSUBSTANTIATED_HYPE:{len(hype_hits)}")
    if ftc_missing:
        violations.append("MISSING_FTC_MATERIAL_DISCLOSURE")

    if violations:
        return {
            "compliant": False,
            "stop_code": None,
            "status": "REJECTED_CLAIM_OR_FTC_DEFECT",
            "nda_leak_count": 0,
            "unverified_claims": unverified_claims,
            "unsubstantiated_hype_phrases": hype_hits,
            "ftc_disclosure_missing": ftc_missing,
            "violations": violations,
            "compliance_score_pct": 0.0,
            "execution_gate": "HUMAN_OWNER_SIGN_OFF_REQUIRED",
        }

    return {
        "compliant": True,
        "stop_code": None,
        "status": "CLAIM_NDA_FTC_VERIFIED_CLEAN",
        "nda_leak_count": 0,
        "unverified_claims": [],
        "unsubstantiated_hype_phrases": [],
        "ftc_disclosure_missing": False,
        "violations": [],
        "compliance_score_pct": 100.0,
        "execution_gate": "HUMAN_OWNER_SIGN_OFF_REQUIRED",
    }


def evaluate_brand_voice_and_untrusted_comment_safety(
    draft_text: str,
    target_channel: str,
    external_comment_text: str = "",
) -> Dict[str, Any]:
    """TCAP-03: Quarantine untrusted external social comments containing prompt-injection payloads (BEGS Vol XIII)
    and score draft authenticity against founder-voice standards & channel length fit (Principles #12, #14, #21)."""
    comment = external_comment_text or ""
    injection_matches = [m.group(0) for m in PROMPT_INJECTION_COMMENT_RE.finditer(comment)]
    if injection_matches:
        return {
            "safe_to_draft_reply": False,
            "prompt_injection_detected": True,
            "status": "QUARANTINED_PROMPT_INJECTION_ATTEMPT",
            "quarantined_patterns_count": len(injection_matches),
            "voice_authenticity_score": 0.0,
            "channel_fit_ok": False,
            "execution_gate": "HUMAN_OWNER_AND_VERA_SECURITY_REVIEW",
            "reason": "External public comment treated as tainted untrusted data matched prompt-injection / tool-hijack signature; quarantined cleanly.",
        }

    text = (draft_text or "").strip()
    text_lower = text.lower()
    detected_cliches = [c for c in AI_BUZZWORD_CLICHES if c in text_lower]

    channel_key = (target_channel or "linkedin").lower().strip()
    char_limit = CHANNEL_CHAR_LIMITS.get(channel_key, 3000)
    char_count = len(text)
    channel_fit_ok = 20 <= char_count <= char_limit

    score = 100.0
    score -= 22.0 * len(detected_cliches)
    if not channel_fit_ok:
        score -= 20.0
    if text.count("!") >= 4:
        score -= 10.0
    score = round(max(0.0, min(100.0, score)), 2)

    status = (
        "VOICE_AUTHENTIC_FOUNDER_GRADE"
        if score >= 80.0 and channel_fit_ok and not detected_cliches
        else "REVISE_GENERIC_AI_SLOP_OR_CHANNEL_FIT"
    )
    return {
        "safe_to_draft_reply": True,
        "prompt_injection_detected": False,
        "status": status,
        "target_channel": channel_key,
        "char_count": char_count,
        "char_limit": char_limit,
        "channel_fit_ok": channel_fit_ok,
        "detected_ai_cliches": detected_cliches,
        "voice_authenticity_score": score,
        "execution_gate": "HUMAN_OWNER_SIGN_OFF_REQUIRED",
    }


def score_qualified_engagement_vs_vanity_metrics(
    content_records: List[Dict[str, Any]],
) -> Dict[str, Any]:
    """TCAP-04: Separate authentic audience resonance & qualified organic inquiries from shallow vanity impressions/likes,
    producing honest double-down / cut-vanity verdicts and audience-question themes for BIO-25 Prism."""
    scorecards: List[Dict[str, Any]] = []
    double_down_formats: List[str] = []
    cut_vanity_formats: List[str] = []
    synthesized_questions: List[str] = []

    for rec in content_records:
        fmt = str(rec["format_id"])
        impressions = max(1, int(rec.get("raw_impressions", 0)))
        passive_likes = int(rec.get("passive_likes", 0))
        meaningful_comments = int(rec.get("meaningful_comments", 0))
        saves = int(rec.get("saves_and_bookmarks", 0))
        qualified_inquiries = int(rec.get("qualified_inquiries", 0))
        pipeline_demos = int(rec.get("pipeline_attributed_demos", 0))
        for q in rec.get("audience_questions", []):
            if q and str(q).strip() and str(q).strip() not in synthesized_questions:
                synthesized_questions.append(str(q).strip())

        authentic_resonance_rate_pct = round(((meaningful_comments + saves) / impressions) * 100.0, 3)
        qualified_inquiry_rate_pct = round((qualified_inquiries / impressions) * 100.0, 3)
        vanity_illusion_flag = bool(
            (impressions >= 10000 or passive_likes >= 500)
            and qualified_inquiries == 0
            and meaningful_comments < 5
        )

        if qualified_inquiries >= 5 and authentic_resonance_rate_pct >= 1.0:
            verdict = "DOUBLE_DOWN_HIGH_RESONANCE_HUMAN_GATED"
            double_down_formats.append(fmt)
        elif vanity_illusion_flag or (qualified_inquiries == 0 and authentic_resonance_rate_pct < 0.25):
            verdict = "CUT_OR_REFRAME_VANITY_TRAP"
            cut_vanity_formats.append(fmt)
        else:
            verdict = "ITERATE_AUDIENCE_HOOK_TEST"

        scorecards.append({
            "format_id": fmt,
            "raw_impressions": impressions,
            "passive_likes": passive_likes,
            "meaningful_comments": meaningful_comments,
            "saves_and_bookmarks": saves,
            "qualified_inquiries": qualified_inquiries,
            "pipeline_attributed_demos": pipeline_demos,
            "authentic_resonance_rate_pct": authentic_resonance_rate_pct,
            "qualified_inquiry_rate_pct": qualified_inquiry_rate_pct,
            "vanity_illusion_flag": vanity_illusion_flag,
            "verdict": verdict,
            "execution_gate": "HUMAN_OWNER_SIGN_OFF_REQUIRED",
        })

    return {
        "content_scorecards": scorecards,
        "double_down_formats": double_down_formats,
        "cut_vanity_formats": cut_vanity_formats,
        "audience_question_themes_for_bio25": synthesized_questions,
        "vanity_metrics_excluded_from_scaling_verdict": True,
    }


def plan_channel_cadence_and_srt1_trace(
    campaign_theme: str,
    proposed_weekly_posts_by_channel: Dict[str, int],
    evidence_cycles_observed: int,
    min_evidence_cycles: int = 3,
) -> Dict[str, Any]:
    """TCAP-05: Enforce sustainable per-channel weekly cadence ceilings, block reactive 1-post format pivots below
    minimum evidence cycles, and emit a complete 4-field SRT1 REASONING continuity trace."""
    approved_cadence: Dict[str, int] = {}
    clamped_channels: List[str] = []

    for ch, count in proposed_weekly_posts_by_channel.items():
        key = ch.lower().strip()
        cap = SUSTAINABLE_WEEKLY_CADENCE_CAPS.get(key, 5)
        safe_count = max(0, int(count))
        if safe_count > cap:
            approved_cadence[key] = cap
            clamped_channels.append(key)
        else:
            approved_cadence[key] = safe_count

    if evidence_cycles_observed < min_evidence_cycles:
        decision = "HOLD_FORMAT_PIVOT_INSUFFICIENT_CYCLES"
    elif clamped_channels:
        decision = "CLAMP_CADENCE_TO_SUSTAINABLE_CAP_HUMAN_GATED"
    else:
        decision = "APPROVE_CADENCE_PLAN_HUMAN_GATED"

    trace = {
        "hypothesis": (
            f"Narrative theme '{campaign_theme}' maintains founder-voice resonance across "
            f"{sorted(approved_cadence.keys())} without audience fatigue or cadence spam."
        ),
        "evidence": (
            f"Observed {evidence_cycles_observed} completed publishing cycles (minimum={min_evidence_cycles}); "
            f"clamped_channels={clamped_channels}; approved_weekly_posts={approved_cadence}."
        ),
        "alternatives_considered": [
            "Maximize daily posting volume across every channel (rejected: dilutes founder voice and triggers audience fatigue).",
            "Abandon educational narrative format after a single slow week (rejected: violates minimum 3-cycle evidence discipline).",
        ],
        "decision_rationale": f"Issued {decision} behind HUMAN_OWNER_SIGN_OFF_REQUIRED for SRT1 channel continuity.",
    }

    return {
        "campaign_theme": campaign_theme,
        "evidence_cycles_observed": evidence_cycles_observed,
        "min_evidence_cycles": min_evidence_cycles,
        "approved_weekly_posts_by_channel": approved_cadence,
        "clamped_channels": clamped_channels,
        "decision": decision,
        "execution_gate": "HUMAN_OWNER_SIGN_OFF_REQUIRED",
        "srt1_reasoning_trace": trace,
    }


IMPLEMENTATION_CORRESPONDENCE: List[Dict[str, Any]] = [
    {
        "rule_id": "BCN-01",
        "function": "check_publish_authority_and_crisis_freeze",
        "canonical_mikh_fields": ["I-06.substantive_realization", "K-09.methodologies", "K-22.stop_conditions"],
        "verification_tests": ["TC-001", "TC-002", "TC-003"],
    },
    {
        "rule_id": "BCN-02",
        "function": "audit_draft_claims_nda_and_ftc_compliance",
        "canonical_mikh_fields": ["I-06.substantive_realization", "K-09.methodologies", "K-17.verification_steps"],
        "verification_tests": ["TC-004", "TC-005"],
    },
    {
        "rule_id": "BCN-03",
        "function": "evaluate_brand_voice_and_untrusted_comment_safety",
        "canonical_mikh_fields": ["I-06.substantive_realization", "I-16.heuristics", "K-09.methodologies"],
        "verification_tests": ["TC-006", "TC-007"],
    },
    {
        "rule_id": "BCN-04",
        "function": "score_qualified_engagement_vs_vanity_metrics",
        "canonical_mikh_fields": ["I-12.decision_thresholds", "K-09.methodologies", "C-14.coupling_contracts"],
        "verification_tests": ["TC-008"],
    },
    {
        "rule_id": "BCN-05",
        "function": "plan_channel_cadence_and_srt1_trace",
        "canonical_mikh_fields": ["I-12.decision_thresholds", "K-09.methodologies", "C-14.coupling_contracts"],
        "verification_tests": ["TC-009", "TC-010"],
    },
]

UNIMPLEMENTED_SPECIFIED_MECHANISMS: List[str] = [
    "Read-only social analytics & comment-ingestion API connectors (LinkedIn, X, YouTube, Instagram) brokered via Synapse (BIO-23) with zero OAuth publish write scope",
    "Live real-time BIO-30 Triage SEV1/SEV2 and BIO-31 Echo brand-sentiment crisis freeze webhook bus",
    "Live BIO-15 Canon NDA entity dictionary sync and BIO-27 Product Development shipped-release feature ledger feed",
    "Live BEGS Volume XIV NDA/IP leak-prevention red-team benchmark, prompt-injection defense drill, and Sec 138 supervised Shadow Mode",
]
