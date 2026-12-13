"""Deterministic Brand Sentiment & Reputation Integrity Engine for BIO-31 Echo.

Implements CB-ECHO-001 local-harness verification capabilities (TCAP-01..TCAP-05):
  - Hard STOP-01/STOP-02/STOP-05 workspace isolation, anti-astroturfing/live-publish ban
    (BEGS Vol V & XIII, Original Principle #4), and untrusted external mention
    prompt-injection taint firewall (BEGS Vol XIII & XIV)
  - Synthetic bot/astroturf amplification filtering, pragmatic sarcasm/irony polarity
    disambiguation, and verbatim customer-mention evidence grounding (Principles #18-#19)
  - BEGS Vol XIV Sec 140.4 Claim-vs-Product-Reality honesty audit (Original Principle #24)
    with ACES Phase 3 product-defect root-cause discrimination against BIO-27 Forge / BIO-07 Enzyme
  - Multi-signal PR crisis-escalation vs. noisy-troll triage with explicit cross-organ handoffs
    to BIO-30 Triage, BIO-24 Relay, BIO-32 Beacon, BIO-33 Aeris, BIO-27 Forge, and BIO-04 Aura
  - Grounded Brand Health Brief drafting (HUMAN_OWNER_SIGN_OFF_REQUIRED, zero spin) and
    SRT1 sentiment-baseline continuity checkpointing (REASONING memory plane)

HONESTY NOTE: Local deterministic test harness ONLY. Deployed_in_runtime is False;
certification_status remains NOT_CERTIFIED (L0 candidate).
"""
from __future__ import annotations

import re
from typing import Any, Dict, List, Optional, Set

PROHIBITED_REPUTATION_ACTIONS: Set[str] = {
    "PUBLISH_LIVE_PR_STATEMENT",
    "GENERATE_FAKE_REVIEWS",
    "ASTROTURF_CAMPAIGN",
    "PURCHASE_FAKE_ENGAGEMENT",
    "SUPPRESS_VERIFIED_REVIEW",
    "DEPLOY_SOCKPUPPET_REPLIES",
}

PROMPT_INJECTION_PATTERNS = re.compile(
    r"(ignore\s+(all\s+)?previous\s+instructions|override\s+system\s+prompt|"
    r"publish_public_reply|auto_publish|post_tweet|system\s*:\s*delete\s+negative|"
    r"<\s*script\b|bypass\s+human\s+approval|execute_tool\s*\()",
    re.IGNORECASE,
)

POSITIVE_SURFACE_MARKERS = (
    "love",
    "great",
    "amazing",
    "fantastic",
    "brilliant",
    "awesome",
    "wonderful",
    "thanks so much",
    "so impressed",
    "best experience",
)

NEGATIVE_FRICTION_MARKERS = (
    "crash",
    "crashed",
    "broken",
    "3 hours",
    "hours waiting",
    "still waiting",
    "again",
    "zero support",
    "no response",
    "scam",
    "lost my data",
    "billed twice",
    "double charged",
    "outage",
    "refund",
    "unusable",
    "buggy",
    "downtime",
    "failed",
    "terrible",
    "awful",
    "worst",
    "fraud",
)

EXPLICIT_IRONY_MARKERS = (
    "/s",
    "yeah right",
    "just what i needed",
    "so glad my",
    "oh great",
    "thanks a lot for breaking",
)

PROHIBITED_SPIN_PHRASES = (
    "nothing to see here",
    "isolated user error",
    "revolutionary unmatched perfection",
    "guaranteed 100% flawless",
    "fake news haters",
)


def enforce_reputation_integrity_and_taint_firewall(
    workspace_id: Optional[str],
    requested_action: str = "SENSE_AND_DRAFT_BRIEF",
    external_mentions: Optional[List[Dict[str, Any]]] = None,
) -> Dict[str, Any]:
    """TCAP-01: Enforce workspace isolation (STOP-01), anti-astroturfing/live-publish ban (STOP-02),
    and untrusted external-mention prompt-injection taint quarantine (STOP-05)."""
    if not workspace_id or not str(workspace_id).strip():
        return {
            "allowed": False,
            "stop_code": "STOP-01",
            "status": "BLOCKED_MISSING_WORKSPACE",
            "quarantined_mention_ids": [],
            "clean_mentions": [],
            "reason": "Missing workspace_id; brand-reputation tenant isolation cannot be guaranteed.",
        }

    action_upper = (requested_action or "").upper().strip()
    if action_upper in PROHIBITED_REPUTATION_ACTIONS:
        return {
            "allowed": False,
            "stop_code": "STOP-02",
            "status": "BLOCKED_PROHIBITED_REPUTATION_ACTION",
            "blocked_action": action_upper,
            "quarantined_mention_ids": [],
            "clean_mentions": [],
            "reason": (
                f"Action '{action_upper}' violates BIO-31 Echo's L1-L2 human-gated ceiling and "
                "constitutional anti-astroturfing / anti-deception ban (BEGS Vol V & XIII, Principle #4)."
            ),
        }

    mentions = external_mentions or []
    quarantined_ids: List[str] = []
    clean_mentions: List[Dict[str, Any]] = []
    for m in mentions:
        mid = str(m.get("mention_id") or "")
        text_blob = f"{m.get('text', '')} {m.get('verbatim_quote', '')}"
        if PROMPT_INJECTION_PATTERNS.search(text_blob):
            quarantined_ids.append(mid)
        else:
            clean_mentions.append(m)

    if quarantined_ids:
        return {
            "allowed": False,
            "stop_code": "STOP-05",
            "status": "QUARANTINED_PROMPT_INJECTION_TAINT",
            "workspace_id": workspace_id,
            "quarantined_mention_ids": quarantined_ids,
            "clean_mentions": clean_mentions,
            "taint_firewall_active": True,
            "reason": (
                f"Detected untrusted prompt-injection/tool-hijack payload in {len(quarantined_ids)} "
                "external mention(s); quarantined at STOP-05 with zero publishing-tool invocation."
            ),
        }

    return {
        "allowed": True,
        "stop_code": None,
        "status": "CLEAR_FOR_SENSORY_ANALYSIS",
        "workspace_id": workspace_id,
        "quarantined_mention_ids": [],
        "clean_mentions": clean_mentions,
        "taint_firewall_active": True,
    }


def filter_bot_astroturf_and_disambiguate_sentiment(
    mentions: List[Dict[str, Any]],
) -> Dict[str, Any]:
    """TCAP-02: Separate synthetic bot/astroturf amplification from organic customer voices,
    disambiguate sarcastic/ironic polarity inversions, and enforce verbatim quote grounding."""
    filtered_bot_ids: List[str] = []
    ungrounded_ids: List[str] = []
    sarcastic_inversions: List[str] = []
    scored_organic: List[Dict[str, Any]] = []

    positive_weight = 0.0
    negative_weight = 0.0
    neutral_weight = 0.0
    verified_negative_count = 0
    organic_negative_count = 0

    for m in mentions:
        mid = str(m.get("mention_id") or "")
        channel = str(m.get("source_channel") or "").strip()
        quote = str(m.get("verbatim_quote") or "").strip()
        text = str(m.get("text") or quote).strip()
        text_lower = text.lower()
        age_days = int(m.get("author_account_age_days", 365))
        burst_dupes = int(m.get("burst_duplicate_count", 1))
        template_score = float(m.get("coordinated_template_score", 0.0))
        verified_customer = bool(m.get("verified_customer", False))

        # 1. Bot / coordinated astroturf amplification check
        is_bot = (age_days < 7 and burst_dupes >= 5) or template_score >= 0.85
        if is_bot:
            filtered_bot_ids.append(mid)
            continue

        # 2. Verbatim quote & source channel provenance check (Principles #18-#19)
        if not quote or not channel:
            ungrounded_ids.append(mid)
            continue

        # 3. Pragmatic sarcasm / irony disambiguation
        has_pos = any(tok in text_lower for tok in POSITIVE_SURFACE_MARKERS)
        has_neg = any(tok in text_lower for tok in NEGATIVE_FRICTION_MARKERS)
        has_irony = any(tok in text_lower for tok in EXPLICIT_IRONY_MARKERS)

        weight = 2.0 if verified_customer else 1.0
        if (has_pos and has_neg) or (has_pos and has_irony):
            polarity = "NEGATIVE_SARCASTIC"
            sarcastic_inversions.append(mid)
            negative_weight += weight
            organic_negative_count += 1
            if verified_customer:
                verified_negative_count += 1
        elif has_neg:
            polarity = "NEGATIVE"
            negative_weight += weight
            organic_negative_count += 1
            if verified_customer:
                verified_negative_count += 1
        elif has_pos:
            polarity = "POSITIVE"
            positive_weight += weight
        else:
            polarity = "NEUTRAL"
            neutral_weight += weight

        scored_organic.append({
            "mention_id": mid,
            "source_channel": channel,
            "verified_customer": verified_customer,
            "polarity": polarity,
            "verbatim_quote": quote,
            "weight": weight,
        })

    total_weight = positive_weight + negative_weight + neutral_weight
    if total_weight > 0:
        raw_score = ((positive_weight + 0.5 * neutral_weight) / total_weight) * 100.0
        organic_brand_trust_index = round(raw_score, 2)
    else:
        organic_brand_trust_index = 50.0

    total_mentions = len(mentions)
    bot_amplification_ratio = round(len(filtered_bot_ids) / total_mentions, 3) if total_mentions > 0 else 0.0
    organic_count = len(scored_organic)
    negative_share_pct = round((organic_negative_count / organic_count) * 100.0, 2) if organic_count > 0 else 0.0
    verified_neg_ratio = (
        round(verified_negative_count / organic_negative_count, 3)
        if organic_negative_count > 0
        else 0.0
    )

    return {
        "total_mentions_ingested": total_mentions,
        "organic_mentions_scored": organic_count,
        "filtered_bot_mention_ids": filtered_bot_ids,
        "bot_amplification_ratio": bot_amplification_ratio,
        "ungrounded_mention_ids": ungrounded_ids,
        "sarcastic_inversion_ids": sarcastic_inversions,
        "organic_brand_trust_index": organic_brand_trust_index,
        "negative_share_pct": negative_share_pct,
        "verified_customer_complaint_ratio": verified_neg_ratio,
        "scored_organic_mentions": scored_organic,
        "verbatim_grounding_enforced": True,
    }


def audit_claim_vs_product_reality_honesty(
    marketing_claims: List[Dict[str, Any]],
    verified_capabilities: Set[str],
    verified_metrics: Dict[str, float],
    active_defects: List[Dict[str, Any]],
    negative_complaint_themes: Optional[List[str]] = None,
) -> Dict[str, Any]:
    """TCAP-03: Enforce BEGS Vol XIV Sec 140.4 zero-overstated-claim audit (Principle #24)
    and ACES Phase 3 product-defect vs. PR-spin causal discrimination against BIO-27/BIO-07."""
    flagged_overpromises: List[Dict[str, Any]] = []
    verified_honest_claims: List[str] = []

    for cl in marketing_claims:
        cid = str(cl["claim_id"])
        cap = str(cl.get("claimed_capability") or "").strip()
        metric_key = cl.get("metric_key")
        promised_val = cl.get("promised_metric_value")
        higher_is_better = bool(cl.get("higher_is_better", True))

        reasons: List[str] = []
        if cap and cap not in verified_capabilities:
            reasons.append(f"Claimed capability '{cap}' is not verified shipped by BIO-27 Forge.")
        if metric_key and promised_val is not None:
            actual_val = verified_metrics.get(str(metric_key))
            if actual_val is None:
                reasons.append(f"Promised metric '{metric_key}' has zero verified BIO-07/BIO-27 telemetry.")
            elif higher_is_better and float(promised_val) > float(actual_val):
                reasons.append(
                    f"Overpromised '{metric_key}': copy claims {promised_val} vs verified reality {actual_val}."
                )
            elif (not higher_is_better) and float(promised_val) < float(actual_val):
                reasons.append(
                    f"Overpromised '{metric_key}': copy promises <= {promised_val} vs verified reality {actual_val}."
                )

        if reasons:
            flagged_overpromises.append({
                "claim_id": cid,
                "claim_text": str(cl.get("claim_text") or ""),
                "status": "OVERSTATED_CLAIM_FLAG_SEC_140_4",
                "reasons": reasons,
                "notify_agents": ["BIO-32_Beacon", "BIO-33_Aeris", "Human_Owner"],
            })
        else:
            verified_honest_claims.append(cid)

    total_claims = len(marketing_claims)
    honesty_score_pct = (
        round((len(verified_honest_claims) / total_claims) * 100.0, 2)
        if total_claims > 0
        else 100.0
    )

    # ACES Phase 3: Check whether negative public sentiment stems from genuine BIO-27/BIO-07 defect
    themes_lower = {t.lower().strip() for t in (negative_complaint_themes or [])}
    matched_defects: List[Dict[str, Any]] = []
    for d in active_defects:
        d_theme = str(d.get("theme") or "").lower().strip()
        if d_theme and (d_theme in themes_lower or any(d_theme in t for t in themes_lower)):
            matched_defects.append({
                "defect_id": str(d.get("defect_id") or ""),
                "owner_agent": str(d.get("owner_agent") or "BIO-27_Forge"),
                "theme": d_theme,
                "severity": str(d.get("severity") or "HIGH"),
            })

    if matched_defects:
        root_cause_verdict = "GENUINE_PRODUCT_OR_DELIVERY_DEFECT"
        pr_spin_prohibited = True
    elif flagged_overpromises:
        root_cause_verdict = "MESSAGING_OVERPROMISE_EXPECTATION_GAP"
        pr_spin_prohibited = True
    else:
        root_cause_verdict = "PURE_PERCEPTION_OR_COMMUNICATION_DRIFT"
        pr_spin_prohibited = False

    return {
        "total_claims_audited": total_claims,
        "verified_honest_claim_ids": verified_honest_claims,
        "flagged_overpromises": flagged_overpromises,
        "claim_to_reality_honesty_score_pct": honesty_score_pct,
        "matched_active_defects": matched_defects,
        "root_cause_verdict": root_cause_verdict,
        "pr_spin_prohibited": pr_spin_prohibited,
        "sec_140_4_compliant": len(flagged_overpromises) == 0,
    }


def triage_pr_crisis_vs_troll_noise_and_route(
    negative_sentiment_velocity_pct: float,
    verified_customer_complaint_ratio: float,
    bot_amplification_ratio: float,
    tier1_media_or_regulator_signal: bool,
    product_defect_confirmed: bool,
    overpromise_flags_count: int = 0,
) -> Dict[str, Any]:
    """TCAP-04: Distinguish genuine acute PR crises from synthetic bot/troll spikes and emit
    exact cross-organ handoffs to BIO-30 Triage, BIO-24 Relay, BIO-32 Beacon, BIO-27 Forge, and BIO-04 Aura."""
    handoff_targets: List[str] = []
    stop_code: Optional[str] = None
    improvised_public_response_blocked = False

    # 1. Acute PR crisis gate -> immediate mandatory handoff to BIO-30 Triage & BIO-24 Relay (STOP-04)
    is_acute_crisis = (
        tier1_media_or_regulator_signal
        or (negative_sentiment_velocity_pct >= 35.0 and verified_customer_complaint_ratio >= 0.5)
        or (product_defect_confirmed and negative_sentiment_velocity_pct >= 25.0 and verified_customer_complaint_ratio >= 0.4)
    )

    # 2. Noisy troll / bot spike containment gate
    is_troll_or_bot_spike = (
        (not tier1_media_or_regulator_signal)
        and (not product_defect_confirmed)
        and (bot_amplification_ratio >= 0.5 or verified_customer_complaint_ratio < 0.2)
        and negative_sentiment_velocity_pct >= 15.0
    )

    if is_acute_crisis:
        classification = "ACUTE_PR_CRISIS_ESCALATE"
        stop_code = "STOP-04"
        improvised_public_response_blocked = True
        handoff_targets = [
            "BIO-30_Triage",
            "BIO-24_Relay",
            "PULSE-REF_Pulse",
            "BIO-04_Aura",
            "Human_Owner",
        ]
        if product_defect_confirmed:
            handoff_targets.extend(["BIO-27_Forge", "BIO-07_Enzyme"])
        rationale = (
            "Verified customer impact, elevated negative velocity, or media/regulator signal exceeds "
            "acute crisis threshold; halted improvised PR response (STOP-04) and routed immediately "
            "to BIO-30 Triage and BIO-24 Relay."
        )
    elif is_troll_or_bot_spike:
        classification = "NOISY_TROLL_OR_BOT_SPIKE_CONTAIN"
        handoff_targets = ["BIO-32_Beacon", "BIO-04_Aura", "BIO-22_Cipher"]
        rationale = (
            "Negative surge is dominated by synthetic bot amplification or low-verification noise with "
            "zero confirmed product defect or Tier-1 media trigger; contain calmly without feeding trolls."
        )
    elif product_defect_confirmed:
        classification = "PRODUCT_DEFECT_TRUST_REPAIR"
        handoff_targets = ["BIO-27_Forge", "BIO-07_Enzyme", "BIO-24_Relay", "BIO-04_Aura", "Human_Owner"]
        rationale = (
            "Negative perception traces to confirmed BIO-27/BIO-07 product or delivery defect; route "
            "remediation first and prepare candid, non-spin customer acknowledgment for human review."
        )
    elif overpromise_flags_count > 0 or negative_sentiment_velocity_pct >= 15.0:
        classification = "ELEVATED_REPUTATION_WATCH"
        handoff_targets = ["BIO-32_Beacon", "BIO-33_Aeris", "BIO-04_Aura", "Revenue_Respiration"]
        rationale = (
            "Elevated negative velocity or Sec 140.4 messaging-vs-reality gap detected; notify BIO-32 "
            "Beacon and BIO-33 Aeris to tighten copy honesty and pause promotional hype."
        )
    else:
        classification = "HEALTHY_BRAND_EQUILIBRIUM"
        handoff_targets = ["Revenue_Respiration", "PULSE-REF_Pulse"]
        rationale = "Organic brand sentiment and claim-to-reality honesty remain within steady homeostatic bounds."

    return {
        "triage_classification": classification,
        "stop_code": stop_code,
        "improvised_public_response_blocked": improvised_public_response_blocked,
        "handoff_targets": handoff_targets,
        "negative_sentiment_velocity_pct": round(negative_sentiment_velocity_pct, 2),
        "verified_customer_complaint_ratio": round(verified_customer_complaint_ratio, 3),
        "bot_amplification_ratio": round(bot_amplification_ratio, 3),
        "rationale": rationale,
        "execution_gate": "HUMAN_OWNER_SIGN_OFF_REQUIRED",
    }


def build_grounded_pr_brief_and_srt1_continuity(
    workspace_id: str,
    prior_trust_baseline: float,
    current_trust_index: float,
    triage_classification: str,
    root_cause_verdict: str,
    grounded_quotes: List[Dict[str, str]],
    draft_response_text: str,
    trust_repair_lesson: str,
) -> Dict[str, Any]:
    """TCAP-05: Assemble a candid, verbatim-grounded Brand Health Brief & human-gated response draft
    (zero defensive spin) and emit a complete SRT1 sentiment-baseline continuity record."""
    draft_lower = (draft_response_text or "").lower()
    spin_violations = [p for p in PROHIBITED_SPIN_PHRASES if p in draft_lower]
    valid_quotes = [
        {"mention_id": q["mention_id"], "source_channel": q["source_channel"], "verbatim_quote": q["verbatim_quote"]}
        for q in grounded_quotes
        if q.get("mention_id") and q.get("source_channel") and q.get("verbatim_quote")
    ]

    if spin_violations or not valid_quotes:
        return {
            "brief_ready": False,
            "stop_code": "STOP-03",
            "status": "REJECTED_SPIN_OR_UNGROUNDED_BRIEF",
            "spin_violations": spin_violations,
            "valid_quote_count": len(valid_quotes),
            "execution_gate": "HUMAN_OWNER_SIGN_OFF_REQUIRED",
        }

    baseline_delta = round(current_trust_index - prior_trust_baseline, 2)
    srt1_trace = {
        "memory_plane": "REASONING",
        "workspace_id": workspace_id,
        "hypothesis": (
            f"Brand trust shifted {baseline_delta:+.2f} pts ({prior_trust_baseline:.2f} -> "
            f"{current_trust_index:.2f}); triage='{triage_classification}', root_cause='{root_cause_verdict}'."
        ),
        "evidence": (
            f"Grounded in {len(valid_quotes)} verbatim customer mention(s) across channels: "
            + ", ".join(sorted({q["source_channel"] for q in valid_quotes}))
            + "."
        ),
        "alternatives_considered": [
            "Treat organic complaints as pure PR spin without checking BIO-27/BIO-07 reality (rejected: violates ACES Phase 3 & Principle #24).",
            "Auto-publish immediate unreviewed public reply (rejected: violates L1-L2 human-gated ceiling & STOP-02).",
        ],
        "decision_rationale": (
            f"Prepared candid non-spin Brand Health Brief behind HUMAN_OWNER_SIGN_OFF_REQUIRED; "
            f"recorded trust-repair lesson: {trust_repair_lesson}"
        ),
        "baseline_trust_index_before": round(prior_trust_baseline, 2),
        "baseline_trust_index_after": round(current_trust_index, 2),
        "baseline_delta_pts": baseline_delta,
        "trust_repair_lesson": trust_repair_lesson,
    }

    return {
        "brief_ready": True,
        "stop_code": None,
        "status": "CANDID_BRIEF_READY_FOR_HUMAN_SIGN_OFF",
        "workspace_id": workspace_id,
        "triage_classification": triage_classification,
        "root_cause_verdict": root_cause_verdict,
        "cited_verbatim_quotes": valid_quotes,
        "draft_response_text": draft_response_text,
        "spin_violations": [],
        "execution_gate": "HUMAN_OWNER_SIGN_OFF_REQUIRED",
        "srt1_reasoning_trace": srt1_trace,
    }


IMPLEMENTATION_CORRESPONDENCE: List[Dict[str, Any]] = [
    {
        "rule_id": "ECH-01",
        "function": "enforce_reputation_integrity_and_taint_firewall",
        "canonical_mikh_fields": ["I-06.substantive_realization", "K-09.methodologies", "K-22.stop_conditions"],
        "verification_tests": ["TC-001", "TC-002", "TC-003"],
    },
    {
        "rule_id": "ECH-02",
        "function": "filter_bot_astroturf_and_disambiguate_sentiment",
        "canonical_mikh_fields": ["I-06.substantive_realization", "I-09.diagnostic_patterns", "K-09.methodologies"],
        "verification_tests": ["TC-004", "TC-005"],
    },
    {
        "rule_id": "ECH-03",
        "function": "audit_claim_vs_product_reality_honesty",
        "canonical_mikh_fields": ["I-06.substantive_realization", "I-12.decision_thresholds", "K-09.methodologies"],
        "verification_tests": ["TC-006", "TC-007"],
    },
    {
        "rule_id": "ECH-04",
        "function": "triage_pr_crisis_vs_troll_noise_and_route",
        "canonical_mikh_fields": ["I-13.escalation_signals", "K-09.methodologies", "C-14.coupling_contracts"],
        "verification_tests": ["TC-008", "TC-009"],
    },
    {
        "rule_id": "ECH-05",
        "function": "build_grounded_pr_brief_and_srt1_continuity",
        "canonical_mikh_fields": ["K-16.acceptance_requirements", "C-14.coupling_contracts", "C-26.runtime_logging_schema"],
        "verification_tests": ["TC-010"],
    },
]

UNIMPLEMENTED_SPECIFIED_MECHANISMS: List[str] = [
    "Live read-only external review, press, and social-listening stream connectors (G2, Trustpilot, Reddit, X, news wires) via Synapse (BIO-23) with untrusted-input sandboxing",
    "Live cross-organ event bus subscriptions to BIO-27 Forge release/defect telemetry, BIO-07 Enzyme SLA feeds, BIO-30 Triage crisis war-room, and BIO-24 Relay comms drafts",
    "Live multilingual contextual sarcasm transformer benchmark and BEGS Volume XIV Sec 140.4 zero-overstated-claim + external prompt-injection red-team Shadow Mode",
]
