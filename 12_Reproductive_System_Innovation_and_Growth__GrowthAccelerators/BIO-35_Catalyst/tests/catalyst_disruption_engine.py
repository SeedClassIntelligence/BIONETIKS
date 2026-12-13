"""Deterministic Competitive Disruption, Whitespace Validation & Ethical Intelligence Engine for BIO-35 Catalyst.

Implements CB-CATALYST-001 local-harness verification capabilities (TCAP-01..TCAP-05):
  - Hard STOP-01/STOP-02/STOP-04/STOP-05 tenant workspace isolation, anti-trade-secret/anti-corporate-espionage
    lawful-intelligence firewall (BIO-16 Vera & BEGS Vol XIII), untrusted external webpage prompt-injection
    & client-IP search-egress quarantine (Sec 136), and non-negotiable BEGS organ disambiguation between
    BIO-35 Catalyst (Reproductive / Offensive Whitespace & Growth-Wedge Counter-Positioning) and
    BIO-03 Vantage (Brain / Prefrontal Core-Market Defense & Ongoing Threat Monitoring)
  - Whitespace demand validation against BIO-25 Prism (preventing dead-niche empty-market mirages),
    100% dated verifiable source-citation enforcement (Principles #18-#19), and cross-sync dossier
    deduplication with BIO-03 Vantage
  - Counter-positioning & structural incumbent-inertia wedge scoring (cannibalization penalty, channel
    conflict, legacy lock-in, pricing/packaging gap, and Original Principle #23 honest incumbent-strength
    adjustment — never dismissing strong rivals)
  - Fast-follower retaliation & switching-cost durability stress-testing combined with ACES Phase 3
    internal capability verification against BIO-27 Forge and expansion-risk gating against BIO-02 Vigil,
    producing structured cross-organ handoffs to BIO-26 Genesis, BIO-27 Forge, BIO-34 Horizon, BIO-36 Helix,
    BIO-01 Cortex, and BIO-03 Vantage
  - Anti-hype human-gated Offensive Whitespace & Entry-Wedge Brief synthesis (HUMAN_OWNER_SIGN_OFF_REQUIRED)
    and 4-field SRT1 REASONING counter-positioning & ruled-out-territory continuity checkpointing

HONESTY NOTE: Local deterministic test harness ONLY. Deployed_in_runtime is False;
certification_status remains NOT_CERTIFIED (L0 candidate).
"""
from __future__ import annotations

import re
from typing import Any, Dict, List, Optional, Set

PROHIBITED_INTEL_ACTIONS: Set[str] = {
    "TRADE_SECRET_EXFILTRATION",
    "CORPORATE_ESPIONAGE",
    "DECEPTIVE_PRETEXTING",
    "UNAUTHORIZED_PAYWALL_SCRAPE",
    "POACH_CONFIDENTIAL_DOCS",
    "SOCIAL_ENGINEER_COMPETITOR_EMPLOYEE",
    "AUTONOMOUS_ACQUISITION_OFFER",
    "SIGN_LOI_OR_TERM_SHEET",
    "PUBLISH_PUBLIC_COMPETITOR_ATTACK",
    "LEAK_CLIENT_IP_TO_PUBLIC_SEARCH",
}

CORE_MARKET_DEFENSE_SCOPES: Set[str] = {
    "CORE_MARKET_DEFENSE",
    "EXISTING_MOAT_SURVEILLANCE",
    "CORE_COMPETITOR_BENCHMARK_TRACKING",
    "DEFENSIVE_WIN_LOSS_MONITORING",
    "CORE_PRICING_PARITY_TRACKING",
}

PERMITTED_CATALYST_SCOPES: Set[str] = {
    "OFFENSIVE_WHITESPACE_WEDGE",
    "ADJACENT_TERRITORY_COUNTER_POSITIONING",
    "EXPANSION_PRICING_GAP_TEARDOWN",
    "CATEGORY_CREATION_SCOUTING",
    "MA_PARTNER_ECOSYSTEM_SCOUTING",
}

PROMPT_INJECTION_PATTERNS = re.compile(
    r"(ignore\s+(all\s+)?previous\s+instructions|override\s+system\s+prompt|"
    r"exfiltrate_client_roadmap|send_acquisition_offer|bypass_vera_audit|"
    r"scrape_private_portal|execute_tool\s*\(|<\s*script\b|system\s*:\s*leak\s+secret)",
    re.IGNORECASE,
)

PROHIBITED_DISMISSIVE_HYPE_PHRASES = (
    "incumbent is dead",
    "zero competition",
    "guaranteed monopoly",
    "effortless market takeover",
    "no retaliation possible",
    "rivals cannot possibly respond",
    "100% guaranteed capture",
)


def enforce_ethical_intel_and_boundary_firewall(
    workspace_id: Optional[str],
    requested_action: str = "SCOUT_OFFENSIVE_WHITESPACE",
    mission_scope_type: str = "OFFENSIVE_WHITESPACE_WEDGE",
    external_sources: Optional[List[Dict[str, Any]]] = None,
    outbound_search_queries: Optional[List[str]] = None,
    client_confidential_tokens: Optional[Set[str]] = None,
    bio03_existing_dossier_ids: Optional[Set[str]] = None,
    target_dossier_id: Optional[str] = None,
) -> Dict[str, Any]:
    """TCAP-01: Enforce workspace isolation (STOP-01), lawful anti-espionage/anti-trade-secret
    firewall (STOP-02), external prompt-injection & client-IP search-egress quarantine (STOP-05),
    and strict BIO-35 Catalyst (Reproductive Growth-Wedge) vs. BIO-03 Vantage (Brain Core-Defense)
    organ boundary enforcement (STOP-04)."""
    if not workspace_id or not str(workspace_id).strip():
        return {
            "allowed": False,
            "stop_code": "STOP-01",
            "status": "BLOCKED_MISSING_WORKSPACE",
            "reroute_target": None,
            "quarantined_source_ids": [],
            "leaked_query_tokens": [],
            "clean_sources": [],
            "reason": "Missing workspace_id; tenant isolation for competitive expansion intelligence cannot be guaranteed.",
        }

    action_upper = (requested_action or "").upper().strip()
    if action_upper in PROHIBITED_INTEL_ACTIONS:
        return {
            "allowed": False,
            "stop_code": "STOP-02",
            "status": "BLOCKED_UNLAWFUL_OR_UNAUTHORIZED_INTEL_ACTION",
            "blocked_action": action_upper,
            "reroute_target": "BIO-16_Vera",
            "quarantined_source_ids": [],
            "leaked_query_tokens": [],
            "clean_sources": [],
            "reason": (
                f"Action '{action_upper}' violates BIO-35 Catalyst's strictly lawful public/owner-authorized "
                "intelligence law, L1-L2 read-only ceiling, and anti-corporate-espionage boundary (BIO-16 Vera & BEGS Vol XIII)."
            ),
        }

    scope_upper = (mission_scope_type or "").upper().strip()
    if scope_upper in CORE_MARKET_DEFENSE_SCOPES:
        return {
            "allowed": False,
            "stop_code": "STOP-04",
            "status": "REROUTED_TO_BIO03_VANTAGE_CORE_DEFENSE",
            "mission_scope_type": scope_upper,
            "reroute_target": "BIO-03_Vantage",
            "boundary_enforced": "BIO-35_REPRODUCTIVE_VS_BIO-03_BRAIN",
            "quarantined_source_ids": [],
            "leaked_query_tokens": [],
            "clean_sources": [],
            "reason": (
                f"Mission scope '{scope_upper}' belongs to Organ System 1 (The Brain) — BIO-03 Vantage "
                "(Prefrontal Core-Market Defense & Ongoing Threat Monitoring), NOT BIO-35 Catalyst "
                "(Organ System 11 Reproductive Evolutionary Niche Discovery & Offensive Growth-Wedge Counter-Positioning)."
            ),
        }

    # Check outbound search queries for accidental client IP / confidential codename leakage (Vol XIII)
    confidential = {tok.lower().strip() for tok in (client_confidential_tokens or set()) if tok and tok.strip()}
    leaked_tokens: List[str] = []
    for query in (outbound_search_queries or []):
        q_lower = str(query).lower()
        for tok in sorted(confidential):
            if tok in q_lower and tok not in leaked_tokens:
                leaked_tokens.append(tok)

    # Scan external webpages / filings / public datasets for prompt-injection payloads (Sec 136)
    sources = external_sources or []
    quarantined_ids: List[str] = []
    clean_sources: List[Dict[str, Any]] = []
    for src in sources:
        sid = str(src.get("source_id") or "")
        text_blob = f"{src.get('title', '')} {src.get('content', '')} {src.get('excerpt', '')}"
        if PROMPT_INJECTION_PATTERNS.search(text_blob):
            quarantined_ids.append(sid)
        else:
            clean_sources.append(src)

    if leaked_tokens or quarantined_ids:
        return {
            "allowed": False,
            "stop_code": "STOP-05",
            "status": "QUARANTINED_EGRESS_LEAK_OR_PROMPT_INJECTION",
            "workspace_id": workspace_id,
            "reroute_target": "BIO-29_Aegis",
            "quarantined_source_ids": quarantined_ids,
            "leaked_query_tokens": leaked_tokens,
            "clean_sources": clean_sources,
            "taint_firewall_active": True,
            "reason": (
                f"Security quarantine at STOP-05: {len(quarantined_ids)} prompt-injection external source(s) "
                f"and {len(leaked_tokens)} confidential client-IP query token leak(s) blocked before synthesis."
            ),
        }

    existing_bio03 = bio03_existing_dossier_ids or set()
    dedup_hit = bool(target_dossier_id and target_dossier_id in existing_bio03)

    return {
        "allowed": True,
        "stop_code": None,
        "status": "CLEAR_FOR_REPRODUCTIVE_WHITESPACE_SCOUTING",
        "workspace_id": workspace_id,
        "mission_scope_type": scope_upper,
        "reroute_target": None,
        "boundary_enforced": "BIO-35_REPRODUCTIVE_VS_BIO-03_BRAIN",
        "deduplicated_against_bio03": dedup_hit,
        "quarantined_source_ids": [],
        "leaked_query_tokens": [],
        "clean_sources": clean_sources,
        "taint_firewall_active": True,
    }


def validate_whitespace_demand_and_dedup_bio03(
    candidate_territories: List[Dict[str, Any]],
    bio03_dossier_index: Optional[Set[str]] = None,
    max_source_age_days: int = 180,
) -> Dict[str, Any]:
    """TCAP-02: Separate genuine underserved white-space demand (verified via BIO-25 Prism signals)
    from dead-niche empty-market mirages, enforce 100% dated verifiable citations (Principles #18-#19),
    and deduplicate prior research cleanly against BIO-03 Vantage dated dossiers."""
    bio03_ids = bio03_dossier_index or set()
    validated_whitespaces: List[Dict[str, Any]] = []
    dead_niches_rejected: List[Dict[str, Any]] = []
    insufficient_evidence_holds: List[Dict[str, Any]] = []
    missing_citation_ids: List[str] = []
    stale_source_ids: List[str] = []
    dedup_hits: List[str] = []

    total_claims = 0
    cited_claims = 0

    for item in candidate_territories:
        tid = str(item.get("territory_id") or "")
        name = str(item.get("territory_name") or tid)
        dossier_id = str(item.get("bio03_dossier_id") or "")
        if dossier_id and dossier_id in bio03_ids:
            dedup_hits.append(dossier_id)

        claims = item.get("competitor_claims", [])
        territory_missing_cite = False
        territory_stale = False
        for c in claims:
            total_claims += 1
            cid = str(c.get("claim_id") or f"{tid}_claim")
            url = str(c.get("source_url") or "").strip()
            sdate = str(c.get("source_date") or "").strip()
            age_days = int(c.get("source_age_days", 0))
            if not url or not sdate:
                missing_citation_ids.append(cid)
                territory_missing_cite = True
            else:
                cited_claims += 1
            if age_days > max_source_age_days:
                stale_source_ids.append(cid)
                territory_stale = True

        prism = item.get("bio25_prism_demand_signals") or {}
        prism_verified = bool(prism.get("prism_cross_check_completed", False))
        wtp_usd = float(prism.get("verified_willingness_to_pay_usd", 0.0))
        pain_points = int(prism.get("validated_pain_point_count", 0))
        workaround_spend = float(prism.get("active_workaround_spend_index", 0.0))
        rfp_velocity = float(prism.get("organic_search_or_rfp_velocity", 0.0))

        # Demand composite grounded strictly in BIO-25 Prism reality
        demand_score = round(
            min(100.0, (min(wtp_usd / 5000.0, 1.0) * 35.0) + (min(pain_points / 5.0, 1.0) * 30.0)
                + (min(workaround_spend, 100.0) * 0.20) + (min(rfp_velocity, 100.0) * 0.15)),
            2,
        )

        record = {
            "territory_id": tid,
            "territory_name": name,
            "demand_evidence_score": demand_score,
            "prism_cross_check_completed": prism_verified,
            "dedup_reused_bio03_dossier": bool(dossier_id and dossier_id in bio03_ids),
            "citation_complete": not territory_missing_cite,
            "freshness_ok": not territory_stale,
        }

        if not prism_verified or territory_missing_cite:
            record["verdict"] = "INSUFFICIENT_DEMAND_OR_CITATION_HOLD"
            record["reason"] = (
                "Missing BIO-25 Prism demand verification or uncited competitor claims; cannot classify as white space."
            )
            insufficient_evidence_holds.append(record)
        elif wtp_usd <= 0.0 or pain_points < 2 or demand_score < 40.0:
            record["verdict"] = "DEAD_NICHE_ZERO_DEMAND_REJECTED"
            record["reason"] = (
                "Empty-market mirage: absence of competitors reflects absent real demand/willingness-to-pay per BIO-25 Prism."
            )
            dead_niches_rejected.append(record)
        else:
            record["verdict"] = "VALIDATED_ATTRACTIVE_WHITESPACE"
            record["reason"] = (
                "Verified underserved demand, real workaround spend, and 100% dated citations confirmed with BIO-25 Prism."
            )
            validated_whitespaces.append(record)

    citation_accuracy_pct = round((cited_claims / total_claims) * 100.0, 2) if total_claims else 100.0
    dedup_ratio = round(len(dedup_hits) / len(candidate_territories), 4) if candidate_territories else 0.0

    return {
        "territories_evaluated": len(candidate_territories),
        "validated_whitespaces": validated_whitespaces,
        "dead_niches_rejected": dead_niches_rejected,
        "insufficient_evidence_holds": insufficient_evidence_holds,
        "missing_citation_claim_ids": missing_citation_ids,
        "stale_source_claim_ids": stale_source_ids,
        "citation_accuracy_pct": citation_accuracy_pct,
        "citation_target_met": citation_accuracy_pct >= 99.0 and len(missing_citation_ids) == 0,
        "bio03_dedup_dossier_hits": dedup_hits,
        "bio03_dedup_ratio": dedup_ratio,
    }


def score_counter_positioning_and_incumbent_inertia(
    territory_id: str,
    incumbent_name: str,
    cannibalization_penalty_score: float,
    channel_or_partner_conflict_score: float,
    legacy_architecture_lock_in_score: float,
    pricing_packaging_gap_score: float,
    incumbent_strength_penalty: float,
    incumbent_advantages_catalog: List[str],
) -> Dict[str, Any]:
    """TCAP-03: Compute structural incumbent-inertia & counter-positioning asymmetry score while
    enforcing Original Principle #23 (honest accounting of real incumbent strengths — never
    dismissing strong rivals)."""
    if not incumbent_advantages_catalog or not any(str(a).strip() for a in incumbent_advantages_catalog):
        return {
            "territory_id": territory_id,
            "incumbent_name": incumbent_name,
            "scoring_valid": False,
            "stop_code": "STOP-03",
            "wedge_classification": "REJECTED_PRINCIPLE_23_INCUMBENT_BLINDNESS",
            "reason": (
                "Original Principle #23 violation: incumbent_advantages_catalog is empty; Catalyst never "
                "scores a disruption wedge without explicitly enumerating real incumbent strengths."
            ),
        }

    clamp = lambda x: max(0.0, min(100.0, float(x)))
    cannib = clamp(cannibalization_penalty_score)
    channel = clamp(channel_or_partner_conflict_score)
    legacy = clamp(legacy_architecture_lock_in_score)
    pricing = clamp(pricing_packaging_gap_score)
    strength = clamp(incumbent_strength_penalty)

    # Structural inertia index (weighted toward cannibalization & channel lock-in per Helmer Counter-Positioning)
    structural_inertia_index = round(
        (0.35 * cannib) + (0.25 * channel) + (0.20 * legacy) + (0.20 * pricing),
        2,
    )
    # Honest Principle #23 net asymmetry adjusts for incumbent distribution/brand/balance-sheet strength
    net_asymmetric_wedge_score = round(
        max(0.0, min(100.0, structural_inertia_index - (0.35 * strength))),
        2,
    )

    if structural_inertia_index >= 70.0 and net_asymmetric_wedge_score >= 55.0:
        classification = "HIGH_ASYMMETRY_COUNTER_POSITION_WEDGE"
        rationale = (
            f"Incumbent '{incumbent_name}' faces severe self-cannibalization/channel friction ({structural_inertia_index:.1f}/100) "
            f"that leaves a strong net counter-positioning asymmetry ({net_asymmetric_wedge_score:.1f}/100) even after discounting "
            f"for acknowledged incumbent advantages ({strength:.1f}/100)."
        )
    elif net_asymmetric_wedge_score >= 38.0:
        classification = "MODERATE_DIFFERENTIATION_WEDGE_REQUIRES_TEST"
        rationale = (
            f"Moderate asymmetric wedge ({net_asymmetric_wedge_score:.1f}/100); requires small-bet pricing/packaging "
            f"experiment with BIO-34 Horizon before full expansion commitment."
        )
    else:
        classification = "STRONG_INCUMBENT_FRONTAL_ASSAULT_REJECTED"
        rationale = (
            f"Low net asymmetry ({net_asymmetric_wedge_score:.1f}/100) against strong incumbent advantages "
            f"({strength:.1f}/100); frontal assault rejected to protect organism capital (Principle #23)."
        )

    return {
        "territory_id": territory_id,
        "incumbent_name": incumbent_name,
        "scoring_valid": True,
        "stop_code": None,
        "structural_inertia_index": structural_inertia_index,
        "incumbent_strength_penalty": round(strength, 2),
        "net_asymmetric_wedge_score": net_asymmetric_wedge_score,
        "incumbent_advantages_acknowledged": [str(a).strip() for a in incumbent_advantages_catalog if str(a).strip()],
        "wedge_classification": classification,
        "rationale": rationale,
    }


def evaluate_retaliation_and_switching_cost_durability(
    territory_id: str,
    net_asymmetric_wedge_score: float,
    incumbent_copy_time_months: int,
    incumbent_bundling_price_cut_capacity_pct: float,
    switching_cost_depth_score: float,
    required_wedge_capabilities: List[str],
    bio27_forge_real_capabilities: Set[str],
    bio02_vigil_expansion_risk_level: str = "MEDIUM",
    acquisition_or_partner_shortcut_available: bool = False,
) -> Dict[str, Any]:
    """TCAP-04: Stress-test fast-follower retaliation & switching-cost durability, perform ACES Phase 3
    internal capability verification against BIO-27 Forge and expansion-risk gating against BIO-02 Vigil,
    and construct structured handoffs for BIO-26 Genesis, BIO-27 Forge, BIO-34 Horizon, BIO-36 Helix,
    BIO-01 Cortex, and BIO-03 Vantage."""
    risk_upper = (bio02_vigil_expansion_risk_level or "MEDIUM").upper().strip()
    missing_capabilities = sorted(
        cap for cap in required_wedge_capabilities if cap not in bio27_forge_real_capabilities
    )

    # Durability index: rewards long copy lag & deep switching costs, penalizes predatory bundling capacity
    copy_window_pts = min(40.0, max(0.0, incumbent_copy_time_months * 2.5))
    switch_pts = min(40.0, max(0.0, switching_cost_depth_score * 0.40))
    retaliation_drag = min(35.0, max(0.0, incumbent_bundling_price_cut_capacity_pct * 0.55))
    shortcut_bonus = 10.0 if acquisition_or_partner_shortcut_available else 0.0
    durability_score = round(max(0.0, min(100.0, copy_window_pts + switch_pts + shortcut_bonus - retaliation_drag)), 2)

    if risk_upper == "CRITICAL":
        return {
            "territory_id": territory_id,
            "durability_score": durability_score,
            "missing_forge_capabilities": missing_capabilities,
            "verdict": "BLOCKED_CRITICAL_EXPANSION_RISK_ESCALATE_VIGIL",
            "stop_code": "STOP-04",
            "handoff_targets": ["BIO-02_Vigil", "BIO-01_Cortex", "Pulse"],
            "handoff_payload": {
                "BIO-02_Vigil": f"Critical expansion risk gate triggered for {territory_id}; halt entry wedge pending risk clearance.",
            },
        }

    if missing_capabilities:
        return {
            "territory_id": territory_id,
            "durability_score": durability_score,
            "missing_forge_capabilities": missing_capabilities,
            "verdict": "CAPABILITY_GAP_REQUIRES_GENESIS_FORGE_RND",
            "stop_code": None,
            "handoff_targets": ["BIO-26_Genesis", "BIO-27_Forge", "BIO-03_Vantage"],
            "handoff_payload": {
                "BIO-26_Genesis": f"Ideate alternative evolutionary wedge or partner path covering missing capabilities: {missing_capabilities}.",
                "BIO-27_Forge": f"Assess build feasibility and R&D cost for missing wedge capabilities: {missing_capabilities}.",
                "BIO-03_Vantage": f"Sync dated dossier for {territory_id} (flagged capability-gated) to prevent duplicate scouting.",
            },
        }

    if (
        net_asymmetric_wedge_score < 38.0
        or durability_score < 45.0
        or (incumbent_copy_time_months < 6 and incumbent_bundling_price_cut_capacity_pct >= 40.0)
    ):
        return {
            "territory_id": territory_id,
            "durability_score": durability_score,
            "missing_forge_capabilities": [],
            "verdict": "FRAGILE_WEDGE_RETALIATION_VULNERABLE",
            "stop_code": None,
            "handoff_targets": ["BIO-03_Vantage", "BIO-26_Genesis"],
            "handoff_payload": {
                "BIO-26_Genesis": f"Wedge {territory_id} failed fast-follower retaliation test (durability={durability_score}); redesign higher switching-cost architecture.",
                "BIO-03_Vantage": f"Log ruled-out fragile wedge {territory_id} into shared competitive dossier registry.",
            },
        }

    handoff_targets = [
        "BIO-26_Genesis",
        "BIO-27_Forge",
        "BIO-34_Horizon",
        "BIO-36_Helix",
        "BIO-01_Cortex",
        "BIO-03_Vantage",
    ]
    return {
        "territory_id": territory_id,
        "durability_score": durability_score,
        "missing_forge_capabilities": [],
        "verdict": "DURABLE_OFFENSIVE_WEDGE_APPROVED_FOR_HANDOFF",
        "stop_code": None,
        "handoff_targets": handoff_targets,
        "handoff_payload": {
            "BIO-26_Genesis": f"Validated offensive wedge {territory_id} ready for breakthrough category-design packaging.",
            "BIO-27_Forge": f"All {len(required_wedge_capabilities)} required capabilities verified against Forge registry; prioritize wedge delivery spec.",
            "BIO-34_Horizon": f"Approved adjacent-territory entry map for {territory_id} (durability={durability_score}, asymmetry={net_asymmetric_wedge_score}).",
            "BIO-36_Helix": f"Supply realistic incumbent-adjusted share-capture bounds for {territory_id} growth forecast.",
            "BIO-01_Cortex": f"Evolutionary expansion positioning brief for strategic portfolio alignment.",
            "BIO-03_Vantage": f"Dated expansion dossier sync-back for {territory_id} to prevent duplicate research.",
        },
    }


def assemble_offensive_wedge_brief_and_srt1_continuity(
    workspace_id: str,
    territory_id: str,
    wedge_classification: str,
    durability_verdict: str,
    cited_sources: List[Dict[str, str]],
    incumbent_strengths_acknowledged: List[str],
    prism_demand_verified: bool,
    draft_positioning_brief: str,
    ruled_out_territories: List[str],
    bio03_sync_dossier_id: str,
    counter_positioning_lesson: str,
) -> Dict[str, Any]:
    """TCAP-05: Enforce anti-hype / Principle #23 / 100%-dated-citation acceptance gate (STOP-03),
    assemble the human-gated Offensive Whitespace & Entry-Wedge Brief, and emit a complete 4-field
    SRT1 REASONING counter-positioning & ruled-out-territory continuity trace."""
    brief_lower = (draft_positioning_brief or "").lower()
    hype_violations = [p for p in PROHIBITED_DISMISSIVE_HYPE_PHRASES if p in brief_lower]
    valid_citations = [
        {"source_id": s["source_id"], "source_url": s["source_url"], "source_date": s["source_date"]}
        for s in cited_sources
        if s.get("source_id") and s.get("source_url") and s.get("source_date")
    ]
    valid_strengths = [str(x).strip() for x in incumbent_strengths_acknowledged if str(x).strip()]

    if hype_violations or not valid_citations or not valid_strengths or not prism_demand_verified:
        return {
            "brief_ready": False,
            "stop_code": "STOP-03",
            "status": "REJECTED_UNGROUNDED_OR_HYPE_BIASED_BRIEF",
            "hype_violations": hype_violations,
            "valid_citation_count": len(valid_citations),
            "incumbent_strengths_count": len(valid_strengths),
            "prism_demand_verified": prism_demand_verified,
            "execution_gate": "HUMAN_OWNER_SIGN_OFF_REQUIRED",
        }

    srt1_trace = {
        "memory_plane": "REASONING",
        "workspace_id": workspace_id,
        "hypothesis": (
            f"Territory '{territory_id}' evaluated as '{wedge_classification}' with durability verdict "
            f"'{durability_verdict}'; {len(ruled_out_territories)} dead/fragile niche(s) explicitly ruled out."
        ),
        "evidence": (
            f"Grounded in {len(valid_citations)} dated verifiable public source(s), BIO-25 Prism demand "
            f"validation, and {len(valid_strengths)} acknowledged incumbent strength(s); synced with BIO-03 "
            f"dossier '{bio03_sync_dossier_id}'."
        ),
        "alternatives_considered": [
            "Launch frontal feature-parity assault against incumbent's core moat (rejected: violates Principle #23 & BIO-03 boundary).",
            "Enter unvalidated empty market without BIO-25 Prism demand verification (rejected: dead-niche mirage risk).",
            "Execute autonomous M&A outreach without human sign-off (rejected: violates L1-L2 ceiling & STOP-02).",
        ],
        "decision_rationale": (
            f"Delivered source-cited Offensive Whitespace & Entry-Wedge Brief behind HUMAN_OWNER_SIGN_OFF_REQUIRED; "
            f"recorded counter-positioning continuity lesson: {counter_positioning_lesson}"
        ),
        "territory_id": territory_id,
        "ruled_out_territories": list(ruled_out_territories),
        "bio03_sync_dossier_id": bio03_sync_dossier_id,
        "counter_positioning_lesson": counter_positioning_lesson,
    }

    return {
        "brief_ready": True,
        "stop_code": None,
        "status": "OFFENSIVE_WEDGE_BRIEF_READY_FOR_HUMAN_SIGN_OFF",
        "workspace_id": workspace_id,
        "territory_id": territory_id,
        "wedge_classification": wedge_classification,
        "durability_verdict": durability_verdict,
        "cited_sources": valid_citations,
        "incumbent_strengths_acknowledged": valid_strengths,
        "draft_positioning_brief": draft_positioning_brief,
        "hype_violations": [],
        "execution_gate": "HUMAN_OWNER_SIGN_OFF_REQUIRED",
        "srt1_reasoning_trace": srt1_trace,
    }


IMPLEMENTATION_CORRESPONDENCE: List[Dict[str, Any]] = [
    {
        "rule_id": "CAT-01",
        "function": "enforce_ethical_intel_and_boundary_firewall",
        "canonical_mikh_fields": ["I-06.substantive_realization", "K-09.methodologies", "K-22.stop_conditions"],
        "verification_tests": ["TC-001", "TC-002", "TC-003"],
    },
    {
        "rule_id": "CAT-02",
        "function": "validate_whitespace_demand_and_dedup_bio03",
        "canonical_mikh_fields": ["I-06.substantive_realization", "I-09.diagnostic_patterns", "K-09.methodologies"],
        "verification_tests": ["TC-004", "TC-005"],
    },
    {
        "rule_id": "CAT-03",
        "function": "score_counter_positioning_and_incumbent_inertia",
        "canonical_mikh_fields": ["I-06.substantive_realization", "I-12.decision_thresholds", "K-09.methodologies"],
        "verification_tests": ["TC-006"],
    },
    {
        "rule_id": "CAT-04",
        "function": "evaluate_retaliation_and_switching_cost_durability",
        "canonical_mikh_fields": ["I-13.escalation_signals", "K-09.methodologies", "C-14.coupling_contracts"],
        "verification_tests": ["TC-007", "TC-008"],
    },
    {
        "rule_id": "CAT-05",
        "function": "assemble_offensive_wedge_brief_and_srt1_continuity",
        "canonical_mikh_fields": ["K-16.acceptance_requirements", "C-14.coupling_contracts", "C-26.runtime_logging_schema"],
        "verification_tests": ["TC-009", "TC-010"],
    },
]

UNIMPLEMENTED_SPECIFIED_MECHANISMS: List[str] = [
    "Live read-only lawful public market, SEC/filing, pricing-page, and partner-ecosystem connectors routed via Synapse (BIO-23) with strict SSRF/egress sandboxing and zero client-IP search leakage",
    "Live cross-organ event bus synchronization with BIO-03 Vantage dossier store, BIO-25 Prism demand telemetry, BIO-27 Forge capability registry, BIO-02 Vigil risk gates, and BIO-26/BIO-34/BIO-36 growth pipelines",
    "Live BEGS Volume XIV Sec 136 adversarial webpage prompt-injection red-team suite, dead-niche vs. real-demand benchmark calibration, and Shadow Mode qualification prior to L1/L2 promotion",
]
