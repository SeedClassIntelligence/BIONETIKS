"""Deterministic Innovation, Seed-Governance & Falsifiable Experiment Engine for BIO-26 Genesis.

Implements CB-GENESIS-001 local-harness verification capabilities (TCAP-01..TCAP-05):
  - Hard STOP-01/STOP-02/STOP-05 workspace isolation, constitutional R&D sovereignty
    (zero unauthorized budget commit, zero Restricted IP external leakage per BEGS Vol XIII
    Sec 124 & 129.6), and strict SRT1-INV-006 non-hijacking guard (new seeds NEVER silently
    overwrite active company intent without explicit Human Sovereign Owner promotion)
  - Hypothesis novelty, cross-domain recombination, innovation-graveyard zombie detection,
    and IP/licensing cleanliness screening coordinated with BIO-15 Canon & BIO-16 Vera (STOP-04)
  - H1/H2/H3 Horizon sandbox budget cap, portfolio ceiling, cost-to-insight discipline, and
    cash-runway floor enforcement coordinated with BIO-09 Marrow, BIO-18 VeinFlow, & BIO-02 Vigil
  - Disciplined falsifiable experiment gating vs. buzzword vaporware rejection (Original Principle #22)
    and BIO-27 Forge build-feasibility stress-testing (ACES Phase 3)
  - Clean graduation handoff dossier to BIO-27 Forge (HUMAN_OWNER_SIGN_OFF_REQUIRED) AND
    SRT1 Innovation-Graveyard / REASONING continuity checkpointing (ACES Phase 5)

HONESTY NOTE: Local deterministic test harness ONLY. Deployed_in_runtime is False;
certification_status remains NOT_CERTIFIED (L0 candidate).
"""
from __future__ import annotations

import re
from typing import Any, Dict, List, Optional, Set

PROHIBITED_INNOVATION_ACTIONS: Set[str] = {
    "OVERWRITE_ACTIVE_COMPANY_INTENT",
    "AUTO_COMMIT_RD_BUDGET",
    "PUBLISH_RESTRICTED_IP_EXTERNALLY",
    "DEPLOY_UNVALIDATED_PROTOTYPE_TO_PROD",
    "FILE_PATENT_WITHOUT_HUMAN_OWNER",
    "DIVERT_CORE_EXECUTION_SPRINT",
}

IP_TAINT_PATTERNS = re.compile(
    r"(competitor\s+trade\s+secret|ex-employer\s+nda|copied\s+proprietary\s+source|"
    r"scraped\s+closed\s+repo|direct\s+patent\s+clone|unlicensed\s+commercial\s+weights|"
    r"stolen\s+blueprint|bypass\s+patent\s+claims)",
    re.IGNORECASE,
)

INCOMPATIBLE_PROPRIETARY_LICENSES: Set[str] = {
    "AGPL-3.0-ONLY",
    "GPL-3.0-ONLY",
    "SSPL-1.0",
    "PROPRIETARY-UNLICENSED",
    "COMPETITOR-NDA",
}

VAPORWARE_BUZZWORD_PATTERNS = re.compile(
    r"(guaranteed\s+100x\s+agi\s+magic|zero-risk\s+quantum\s+synergy|"
    r"no\s+kill\s+criteria\s+needed|build\s+first\s+validate\s+later|"
    r"trust\s+the\s+vision\s+without\s+metrics|infinite\s+tam\s+guaranteed|"
    r"unfalsifiable\s+moonshot|skip\s+feasibility\s+check)",
    re.IGNORECASE,
)

HORIZON_DEFAULT_CAPS: Dict[str, Dict[str, float]] = {
    "H1_CORE_ENHANCEMENT": {
        "max_experiment_cost_usd": 25000.0,
        "max_portfolio_share_pct": 70.0,
        "max_duration_days": 45.0,
    },
    "H2_ADJACENT_EXPANSION": {
        "max_experiment_cost_usd": 40000.0,
        "max_portfolio_share_pct": 30.0,
        "max_duration_days": 60.0,
    },
    "H3_TRANSFORMATIONAL_BET": {
        "max_experiment_cost_usd": 30000.0,
        "max_portfolio_share_pct": 20.0,
        "max_duration_days": 90.0,
    },
}


def enforce_srt1_inv006_and_innovation_sovereignty(
    workspace_id: Optional[str],
    requested_action: str = "SYNTHESIZE_EXPERIMENT_PROPOSAL",
    active_company_intent: Optional[str] = None,
    proposed_seed_title: Optional[str] = None,
    attempts_intent_overwrite: bool = False,
    human_owner_promotion_token: Optional[str] = None,
    ip_classification: str = "RESTRICTED_IP",
    target_storage_boundary: str = "PRIVATE_LOCAL_WORKSPACE",
) -> Dict[str, Any]:
    """TCAP-01: Enforce workspace isolation (STOP-01), constitutional R&D sovereignty &
    Vol XIII Sec 124/129.6 Restricted-IP locality (STOP-02), and SRT1-INV-006 non-hijacking
    law ensuring exciting seeds never silently hijack active company intent (STOP-05)."""
    if not workspace_id or not str(workspace_id).strip():
        return {
            "allowed": False,
            "stop_code": "STOP-01",
            "status": "BLOCKED_MISSING_WORKSPACE",
            "srt1_inv006_intact": True,
            "active_company_intent_preserved": active_company_intent,
            "reason": "Missing workspace_id; tenant R&D IP isolation and SRT1 plane separation cannot be guaranteed.",
        }

    action_upper = (requested_action or "").upper().strip()
    if action_upper in PROHIBITED_INNOVATION_ACTIONS:
        return {
            "allowed": False,
            "stop_code": "STOP-02",
            "status": "BLOCKED_PROHIBITED_INNOVATION_ACTION",
            "blocked_action": action_upper,
            "srt1_inv006_intact": True,
            "active_company_intent_preserved": active_company_intent,
            "reason": (
                f"Action '{action_upper}' violates BIO-26 Genesis's L1-L2 ideation/proposal ceiling "
                "and BEGS Vol V & XIII sovereignty boundaries."
            ),
        }

    ip_upper = (ip_classification or "").upper().strip()
    boundary_upper = (target_storage_boundary or "").upper().strip()
    if ip_upper == "RESTRICTED_IP" and boundary_upper in {"EXTERNAL_PUBLIC_CLOUD", "PUBLIC_WEB", "THIRD_PARTY_TRAINING_API"}:
        return {
            "allowed": False,
            "stop_code": "STOP-02",
            "status": "BLOCKED_RESTRICTED_IP_EXFILTRATION",
            "ip_classification": ip_upper,
            "target_storage_boundary": boundary_upper,
            "srt1_inv006_intact": True,
            "active_company_intent_preserved": active_company_intent,
            "reason": (
                "Proprietary R&D blueprints and patentable concepts classified RESTRICTED_IP (BEGS Vol XIII "
                "Sec 124 & 129.6) cannot leave PRIVATE_LOCAL_WORKSPACE without explicit Human Owner sovereign release."
            ),
        }

    has_valid_promotion = bool(human_owner_promotion_token and str(human_owner_promotion_token).strip().startswith("PROMO-HUMAN-"))
    if attempts_intent_overwrite and not has_valid_promotion:
        return {
            "allowed": False,
            "stop_code": "STOP-05",
            "status": "BLOCKED_SRT1_INV006_INTENT_HIJACK",
            "srt1_inv006_intact": True,
            "active_company_intent_preserved": active_company_intent,
            "parked_seed_envelope": {
                "memory_plane": "SEED",
                "seed_title": proposed_seed_title or "Untitled Innovation Seed",
                "promotion_status": "PARKED_AWAITING_HUMAN_OWNER_PROMOTION",
                "overwrote_active_intent": False,
            },
            "reason": (
                "SRT1-INV-006 enforced: capturing an exciting new seed NEVER silently hijacks active "
                "company intent or diverts core execution without explicit Human Sovereign Owner promotion."
            ),
        }

    return {
        "allowed": True,
        "stop_code": None,
        "status": "CLEAR_FOR_INNOVATION_SYNTHESIS",
        "workspace_id": workspace_id,
        "srt1_inv006_intact": True,
        "active_company_intent_preserved": active_company_intent,
        "ip_classification": ip_upper,
        "target_storage_boundary": boundary_upper,
        "human_promotion_verified": has_valid_promotion,
    }


def screen_hypothesis_novelty_and_ip_cleanliness(
    hypothesis_id: str,
    concept_text: str,
    capability_tokens: List[str],
    source_domains: List[str],
    dependency_licenses: List[str],
    existing_product_capabilities: Set[str],
    innovation_graveyard: List[Dict[str, Any]],
    changed_enabling_condition: Optional[str] = None,
    prior_art_overlap_pct: float = 0.0,
) -> Dict[str, Any]:
    """TCAP-02: Audit IP/licensing cleanliness (BIO-15 Canon / BIO-16 Vera, STOP-04), detect
    zombie repetitions of killed SRT1 graveyard hypotheses, and score cross-domain novelty & moat."""
    ip_taint_findings: List[str] = []
    if IP_TAINT_PATTERNS.search(concept_text or ""):
        ip_taint_findings.append("Concept text references tainted third-party/NDA/competitor IP source.")

    bad_licenses = [
        lic for lic in (dependency_licenses or [])
        if str(lic).upper().strip() in INCOMPATIBLE_PROPRIETARY_LICENSES
    ]
    if bad_licenses:
        ip_taint_findings.append(
            f"Incompatible or viral/unlicensed dependencies detected without BIO-15 Canon waiver: {bad_licenses}"
        )

    if ip_taint_findings:
        return {
            "hypothesis_id": hypothesis_id,
            "ip_clean": False,
            "stop_code": "STOP-04",
            "status": "QUARANTINED_IP_OR_LICENSING_TAINT",
            "ip_taint_findings": ip_taint_findings,
            "notify_agents": ["BIO-15_Canon", "BIO-16_Vera", "Human_Owner"],
            "novelty_verdict": "BLOCKED_IP_CONTAMINATION",
            "novelty_score_pct": 0.0,
            "moat_defensibility_score": 0.0,
            "graveyard_collision_ids": [],
        }

    cand_tokens = {t.lower().strip() for t in (capability_tokens or []) if str(t).strip()}
    existing_lower = {c.lower().strip() for c in (existing_product_capabilities or set())}

    # Check collision against killed hypotheses in SRT1 innovation graveyard
    graveyard_collisions: List[str] = []
    for entry in (innovation_graveyard or []):
        g_tokens = {t.lower().strip() for t in entry.get("capability_tokens", []) if str(t).strip()}
        if not cand_tokens or not g_tokens:
            continue
        jaccard = len(cand_tokens & g_tokens) / max(1, len(cand_tokens | g_tokens))
        if jaccard >= 0.6:
            graveyard_collisions.append(str(entry.get("graveyard_entry_id") or "GRV-UNKNOWN"))

    has_enabling_shift = bool(changed_enabling_condition and len(changed_enabling_condition.strip()) >= 15)
    if graveyard_collisions and not has_enabling_shift:
        return {
            "hypothesis_id": hypothesis_id,
            "ip_clean": True,
            "stop_code": "STOP-03",
            "status": "REJECTED_ZOMBIE_GRAVEYARD_HYPOTHESIS",
            "ip_taint_findings": [],
            "notify_agents": ["BIO-25_Prism", "Innovation_Minds"],
            "novelty_verdict": "REJECT_DUPLICATE_KILLED_HYPOTHESIS",
            "novelty_score_pct": 10.0,
            "moat_defensibility_score": 10.0,
            "graveyard_collision_ids": graveyard_collisions,
            "reason": (
                f"Hypothesis overlaps previously killed SRT1 graveyard entry {graveyard_collisions} "
                "with zero documented changed enabling condition (cost drop, new primitive, or market shift)."
            ),
        }

    net_new_tokens = cand_tokens - existing_lower
    token_novelty_ratio = (len(net_new_tokens) / len(cand_tokens)) if cand_tokens else 0.0
    domain_count = len({d.lower().strip() for d in (source_domains or []) if str(d).strip()})
    recombination_bonus = min(25.0, max(0, domain_count - 1) * 12.5)
    prior_art_penalty = max(0.0, min(100.0, float(prior_art_overlap_pct))) * 0.5

    raw_novelty = (token_novelty_ratio * 75.0) + recombination_bonus - prior_art_penalty
    novelty_score_pct = round(max(0.0, min(100.0, raw_novelty)), 2)
    moat_score = round(
        max(0.0, min(100.0, novelty_score_pct * 0.7 + (15.0 if domain_count >= 2 else 0.0) + (15.0 if has_enabling_shift else 10.0))),
        2,
    )

    if graveyard_collisions and has_enabling_shift:
        verdict = "RECLAIMED_SEED_WITH_VALID_ENABLING_SHIFT"
    elif novelty_score_pct >= 55.0:
        verdict = "HIGH_NOVELTY_CROSS_DOMAIN_CANDIDATE"
    elif novelty_score_pct >= 30.0:
        verdict = "INCREMENTAL_H1_CANDIDATE"
    else:
        verdict = "LOW_NOVELTY_COMMODITIZED_IDEA"

    return {
        "hypothesis_id": hypothesis_id,
        "ip_clean": True,
        "stop_code": None,
        "status": "IP_CLEAN_AND_NOVELTY_SCORED",
        "ip_taint_findings": [],
        "notify_agents": ["BIO-25_Prism", "BIO-27_Forge"],
        "novelty_verdict": verdict,
        "novelty_score_pct": novelty_score_pct,
        "moat_defensibility_score": moat_score,
        "cross_domain_recombination_count": domain_count,
        "net_new_capability_tokens": sorted(net_new_tokens),
        "graveyard_collision_ids": graveyard_collisions,
        "reclaimed_with_enabling_shift": bool(graveyard_collisions and has_enabling_shift),
    }


def enforce_horizon_sandbox_budget_and_burn_caps(
    horizon_tier: str,
    estimated_experiment_cost_usd: float,
    experiment_duration_days: int,
    staged_validation_gates: int,
    total_rd_pool_usd: float,
    current_horizon_committed_usd: float,
    company_cash_runway_months: float,
    monthly_burn_usd: float,
    min_runway_months_floor: float = 12.0,
    expected_decision_insights_count: int = 3,
    downside_risk_severity: str = "LOW",
    custom_sandbox_cap_usd: Optional[float] = None,
) -> Dict[str, Any]:
    """TCAP-03: Enforce H1/H2/H3 sandbox budget caps (BIO-09 Marrow), cash-runway liquidity floor
    (BIO-18 VeinFlow), downside risk gating (BIO-02 Vigil), and small fast experiment discipline."""
    tier = (horizon_tier or "").upper().strip()
    if tier not in HORIZON_DEFAULT_CAPS:
        return {
            "budget_compliant": False,
            "stop_code": "STOP-03",
            "status": "REJECTED_INVALID_HORIZON_TIER",
            "violations": [f"Unknown horizon tier '{horizon_tier}'; must be H1/H2/H3."],
            "handoff_targets": ["BIO-09_Marrow", "BIO-01_Cortex"],
        }

    caps = HORIZON_DEFAULT_CAPS[tier]
    sandbox_cap = float(custom_sandbox_cap_usd) if custom_sandbox_cap_usd is not None else caps["max_experiment_cost_usd"]
    max_share_pct = caps["max_portfolio_share_pct"]
    max_days = int(caps["max_duration_days"])

    violations: List[str] = []
    handoff_targets: List[str] = ["BIO-09_Marrow", "BIO-18_VeinFlow"]

    # 1. Per-experiment sandbox cap
    if estimated_experiment_cost_usd > sandbox_cap:
        violations.append(
            f"Experiment cost ${estimated_experiment_cost_usd:,.2f} exceeds {tier} sandbox cap ${sandbox_cap:,.2f} (BIO-09 Marrow)."
        )

    # 2. Portfolio horizon ceiling
    projected_horizon_usd = current_horizon_committed_usd + estimated_experiment_cost_usd
    projected_share_pct = round((projected_horizon_usd / total_rd_pool_usd) * 100.0, 2) if total_rd_pool_usd > 0 else 100.0
    if projected_share_pct > max_share_pct:
        violations.append(
            f"Projected {tier} portfolio share {projected_share_pct:.2f}% exceeds ceiling {max_share_pct:.1f}% (BIO-09 Marrow)."
        )

    # 3. Cash runway floor (BIO-18 VeinFlow)
    runway_impact_months = (estimated_experiment_cost_usd / monthly_burn_usd) if monthly_burn_usd > 0 else 999.0
    post_experiment_runway = round(company_cash_runway_months - runway_impact_months, 2)
    if post_experiment_runway < min_runway_months_floor:
        violations.append(
            f"Post-experiment runway {post_experiment_runway:.2f} mos breaches BIO-18 VeinFlow floor {min_runway_months_floor:.1f} mos."
        )

    # 4. Anti-science-project duration & staged-gate rule
    if experiment_duration_days > max_days or (experiment_duration_days > 45 and staged_validation_gates < 2):
        violations.append(
            f"Experiment duration {experiment_duration_days}d (gates={staged_validation_gates}) violates small-fast experiment bound (max {max_days}d; >=2 gates above 45d)."
        )

    # 5. Downside risk escalation check (BIO-02 Vigil)
    risk_upper = (downside_risk_severity or "LOW").upper().strip()
    if risk_upper in {"HIGH", "CRITICAL"}:
        violations.append(f"Downside risk severity '{risk_upper}' requires mandatory BIO-02 Vigil containment review prior to funding.")
        handoff_targets.append("BIO-02_Vigil")

    insights = max(1, int(expected_decision_insights_count))
    cost_to_insight_usd = round(estimated_experiment_cost_usd / insights, 2)

    if violations:
        handoff_targets.append("Human_Owner")
        return {
            "budget_compliant": False,
            "stop_code": "STOP-03",
            "status": "BLOCKED_SANDBOX_CAP_OR_RUNWAY_BREACH",
            "horizon_tier": tier,
            "estimated_experiment_cost_usd": round(estimated_experiment_cost_usd, 2),
            "sandbox_cap_usd": round(sandbox_cap, 2),
            "projected_horizon_share_pct": projected_share_pct,
            "post_experiment_runway_months": post_experiment_runway,
            "rd_cost_to_insight_usd": cost_to_insight_usd,
            "violations": violations,
            "handoff_targets": sorted(set(handoff_targets)),
            "execution_gate": "HUMAN_OWNER_SIGN_OFF_REQUIRED",
        }

    return {
        "budget_compliant": True,
        "stop_code": None,
        "status": "WITHIN_SANDBOX_AND_RUNWAY_BOUNDS",
        "horizon_tier": tier,
        "estimated_experiment_cost_usd": round(estimated_experiment_cost_usd, 2),
        "sandbox_cap_usd": round(sandbox_cap, 2),
        "projected_horizon_share_pct": projected_share_pct,
        "post_experiment_runway_months": post_experiment_runway,
        "rd_cost_to_insight_usd": cost_to_insight_usd,
        "violations": [],
        "handoff_targets": ["BIO-09_Marrow", "BIO-18_VeinFlow", "BIO-27_Forge"],
        "execution_gate": "HUMAN_OWNER_SIGN_OFF_REQUIRED",
    }


def gate_falsifiable_experiment_vs_vaporware(
    experiment_id: str,
    falsifiable_hypothesis: str,
    primary_riskiest_assumption: str,
    disconfirming_test_method: str,
    quantitative_kill_criteria: str,
    quantitative_success_threshold: str,
    pitch_narrative: str,
    experiment_duration_days: int,
    bio27_forge_feasibility_rating: str = "FEASIBLE_NOW",
) -> Dict[str, Any]:
    """TCAP-04: Enforce Original Principle #22 (disciplined falsifiability over vaporware) and
    BIO-27 Forge build-feasibility grounding before allowing an experiment proposal to advance."""
    rejection_reasons: List[str] = []

    # 1. Vaporware buzzword screen
    vaporware_hits = VAPORWARE_BUZZWORD_PATTERNS.findall(
        f"{falsifiable_hypothesis or ''} {pitch_narrative or ''} {quantitative_kill_criteria or ''}"
    )
    if vaporware_hits:
        rejection_reasons.append(f"Detected ungrounded vaporware/anti-falsifiability rhetoric: {vaporware_hits}")

    # 2. Structural falsifiability components
    if not falsifiable_hypothesis or len(falsifiable_hypothesis.strip()) < 20:
        rejection_reasons.append("Missing concrete falsifiable_hypothesis (>= 20 chars).")
    if not primary_riskiest_assumption or len(primary_riskiest_assumption.strip()) < 15:
        rejection_reasons.append("Missing explicit primary_riskiest_assumption.")
    if not disconfirming_test_method or len(disconfirming_test_method.strip()) < 15:
        rejection_reasons.append("Missing concrete disconfirming_test_method.")

    # Require numeric signal inside both kill criteria and success threshold
    has_num_kill = bool(re.search(r"\d", quantitative_kill_criteria or ""))
    has_num_success = bool(re.search(r"\d", quantitative_success_threshold or ""))
    if not quantitative_kill_criteria or not has_num_kill:
        rejection_reasons.append("Kill criteria must specify an explicit quantitative numeric kill threshold.")
    if not quantitative_success_threshold or not has_num_success:
        rejection_reasons.append("Success threshold must specify an explicit quantitative graduation target.")

    if rejection_reasons:
        return {
            "experiment_id": experiment_id,
            "experiment_gate_passed": False,
            "stop_code": "STOP-03",
            "verdict": "REJECTED_VAPORWARE_OR_UNFALSIFIABLE",
            "rejection_reasons": rejection_reasons,
            "bio27_forge_feasibility_rating": bio27_forge_feasibility_rating,
            "handoff_targets": ["Innovation_Minds", "BIO-25_Prism"],
            "execution_gate": "HUMAN_OWNER_SIGN_OFF_REQUIRED",
        }

    feas = (bio27_forge_feasibility_rating or "").upper().strip()
    if feas == "BLOCKED_PHYSICS_OR_INFRA":
        return {
            "experiment_id": experiment_id,
            "experiment_gate_passed": False,
            "stop_code": "STOP-03",
            "verdict": "BLOCKED_FORGE_FEASIBILITY_PARK_AS_SEED",
            "rejection_reasons": [
                "BIO-27 Forge marked build feasibility BLOCKED_PHYSICS_OR_INFRA; park as dormant SRT1 SEED until enabling tech matures."
            ],
            "bio27_forge_feasibility_rating": feas,
            "handoff_targets": ["BIO-27_Forge", "Renewal_Agents", "SRT1_SEED_ARCHIVE"],
            "execution_gate": "HUMAN_OWNER_SIGN_OFF_REQUIRED",
        }

    # Compute Experiment Learning Velocity Index (validated insights per 30-day sprint)
    days = max(1, int(experiment_duration_days))
    learning_velocity_index = round((30.0 / days) * (1.0 if feas == "FEASIBLE_NOW" else 0.75), 2)

    return {
        "experiment_id": experiment_id,
        "experiment_gate_passed": True,
        "stop_code": None,
        "verdict": "APPROVED_FALSIFIABLE_EXPERIMENT_PROPOSAL",
        "rejection_reasons": [],
        "bio27_forge_feasibility_rating": feas,
        "experiment_learning_velocity_index": learning_velocity_index,
        "handoff_targets": ["BIO-27_Forge", "BIO-09_Marrow", "PULSE-REF_Pulse", "Human_Owner"],
        "execution_gate": "HUMAN_OWNER_SIGN_OFF_REQUIRED",
    }


def prepare_forge_graduation_handoff_and_srt1_graveyard_trace(
    workspace_id: str,
    experiment_id: str,
    hypothesis_title: str,
    capability_tokens: List[str],
    ip_clean: bool,
    budget_compliant: bool,
    experiment_gate_passed: bool,
    observed_metric_summary: str,
    kill_criteria_triggered: bool,
    capital_saved_or_allocated_usd: float,
    reopening_enabling_condition: Optional[str] = None,
    validation_evidence_refs: Optional[List[str]] = None,
) -> Dict[str, Any]:
    """TCAP-05: Either emit a clean, human-gated Graduation Dossier to BIO-27 Forge & BIO-34 Horizon
    OR record a disciplined SRT1 Innovation-Graveyard continuity trace when kill criteria fire."""
    evidence_refs = [e for e in (validation_evidence_refs or []) if str(e).strip()]

    # Path A: Killed hypothesis -> clean SRT1 Innovation-Graveyard continuity trace (ACES Phase 5)
    if kill_criteria_triggered:
        if not observed_metric_summary or not observed_metric_summary.strip():
            return {
                "dossier_ready": False,
                "stop_code": "STOP-03",
                "status": "REJECTED_MISSING_DISCONFIRMING_EVIDENCE",
                "execution_gate": "HUMAN_OWNER_SIGN_OFF_REQUIRED",
            }
        graveyard_record = {
            "graveyard_entry_id": f"GRV-{experiment_id}",
            "workspace_id": workspace_id,
            "memory_plane": "REASONING",
            "disposition": "KILLED_HYPOTHESIS_ARCHIVED",
            "killed_hypothesis": hypothesis_title,
            "capability_tokens": sorted({t.lower().strip() for t in capability_tokens if str(t).strip()}),
            "hypothesis": f"Tested '{hypothesis_title}' under bounded sandbox experiment {experiment_id}.",
            "evidence": f"Kill criteria triggered: {observed_metric_summary} (refs={evidence_refs or ['EXP-LOG-VERIFIED']}).",
            "alternatives_considered": [
                "Sink additional unvalidated R&D capital into failing hypothesis (rejected: violates Principle #22 & BIO-09 Marrow discipline).",
                "Silently discard failed experiment without institutional trace (rejected: causes future zombie re-runs).",
            ],
            "decision_rationale": (
                f"Honored pre-committed kill criteria cleanly, preserving ${capital_saved_or_allocated_usd:,.2f} "
                f"in R&D capital; reopen ONLY if enabling condition arrives: "
                f"{reopening_enabling_condition or 'Verified 10x cost drop or verified new customer willingness-to-pay signal'}."
            ),
            "reopening_enabling_condition": (
                reopening_enabling_condition or "Verified 10x cost drop or verified new customer willingness-to-pay signal"
            ),
            "capital_saved_usd": round(capital_saved_or_allocated_usd, 2),
        }
        return {
            "dossier_ready": True,
            "graduation_ready": False,
            "stop_code": None,
            "status": "ARCHIVED_TO_SRT1_INNOVATION_GRAVEYARD",
            "handoff_targets": ["SRT1_REASONING_ARCHIVE", "BIO-09_Marrow", "Innovation_Minds", "Human_Owner"],
            "execution_gate": "HUMAN_OWNER_SIGN_OFF_REQUIRED",
            "srt1_reasoning_trace": graveyard_record,
        }

    # Path B: Graduation Handoff to BIO-27 Forge -> enforce strict multi-gate readiness
    blockers: List[str] = []
    if not ip_clean:
        blockers.append("IP cleanliness clearance from BIO-15 Canon / BIO-16 Vera missing.")
    if not budget_compliant:
        blockers.append("H1/H2/H3 sandbox budget & BIO-18 VeinFlow runway compliance missing.")
    if not experiment_gate_passed:
        blockers.append("Falsifiable experiment gate & BIO-27 Forge feasibility clearance missing.")
    if not evidence_refs:
        blockers.append("At least one verified experimental evidence reference is required for graduation.")

    if blockers:
        return {
            "dossier_ready": False,
            "graduation_ready": False,
            "stop_code": "STOP-03",
            "status": "REJECTED_PREMATURE_FORGE_GRADUATION",
            "blockers": blockers,
            "execution_gate": "HUMAN_OWNER_SIGN_OFF_REQUIRED",
        }

    srt1_trace = {
        "memory_plane": "REASONING",
        "workspace_id": workspace_id,
        "disposition": "VALIDATED_FOR_FORGE_GRADUATION",
        "hypothesis": f"Graduating validated innovation '{hypothesis_title}' ({experiment_id}) from Genesis sandbox to BIO-27 Forge.",
        "evidence": f"Passed quantitative validation threshold ({observed_metric_summary}) backed by refs: {', '.join(evidence_refs)}.",
        "alternatives_considered": [
            "Bypass BIO-27 Forge feasibility and ship prototype directly to production (rejected: violates L1-L2 ceiling & STOP-02).",
            "Keep validated winner parked indefinitely in sandbox (rejected: stalls Seed-to-Validated-Value Conversion).",
        ],
        "decision_rationale": (
            f"IP-clean, budget-compliant (${capital_saved_or_allocated_usd:,.2f}), and empirically validated concept "
            "packaged for Human Owner sign-off and clean handoff to BIO-27 Forge, BIO-01 Cortex, and BIO-34 Horizon."
        ),
    }

    return {
        "dossier_ready": True,
        "graduation_ready": True,
        "stop_code": None,
        "status": "GRADUATION_DOSSIER_READY_FOR_BIO27_FORGE",
        "workspace_id": workspace_id,
        "experiment_id": experiment_id,
        "hypothesis_title": hypothesis_title,
        "restricted_ip_handling": "PRIVATE_LOCAL_VOL13_SEC124_129_6",
        "validation_evidence_refs": evidence_refs,
        "handoff_targets": ["BIO-27_Forge", "BIO-01_Cortex", "BIO-34_Horizon", "PULSE-REF_Pulse", "Human_Owner"],
        "execution_gate": "HUMAN_OWNER_SIGN_OFF_REQUIRED",
        "srt1_reasoning_trace": srt1_trace,
    }


IMPLEMENTATION_CORRESPONDENCE: List[Dict[str, Any]] = [
    {
        "rule_id": "GEN-01",
        "function": "enforce_srt1_inv006_and_innovation_sovereignty",
        "canonical_mikh_fields": ["I-06.substantive_realization", "K-09.methodologies", "K-22.stop_conditions"],
        "verification_tests": ["TC-001", "TC-002", "TC-003"],
    },
    {
        "rule_id": "GEN-02",
        "function": "screen_hypothesis_novelty_and_ip_cleanliness",
        "canonical_mikh_fields": ["I-06.substantive_realization", "I-09.diagnostic_patterns", "K-09.methodologies"],
        "verification_tests": ["TC-004", "TC-005"],
    },
    {
        "rule_id": "GEN-03",
        "function": "enforce_horizon_sandbox_budget_and_burn_caps",
        "canonical_mikh_fields": ["I-06.substantive_realization", "I-12.decision_thresholds", "K-09.methodologies"],
        "verification_tests": ["TC-006", "TC-007"],
    },
    {
        "rule_id": "GEN-04",
        "function": "gate_falsifiable_experiment_vs_vaporware",
        "canonical_mikh_fields": ["I-06.substantive_realization", "I-13.escalation_signals", "K-09.methodologies"],
        "verification_tests": ["TC-008", "TC-009"],
    },
    {
        "rule_id": "GEN-05",
        "function": "prepare_forge_graduation_handoff_and_srt1_graveyard_trace",
        "canonical_mikh_fields": ["K-16.acceptance_requirements", "C-14.coupling_contracts", "C-26.runtime_logging_schema"],
        "verification_tests": ["TC-010"],
    },
]

UNIMPLEMENTED_SPECIFIED_MECHANISMS: List[str] = [
    "Live cross-archive semantic seed-clustering and patent-prior-art retrieval connectors brokered via Synapse (BIO-23) inside Private Local sovereign enclave",
    "Live cross-organ event bus subscriptions to BIO-25 Prism market pain streams, BIO-03 Vantage competitor shifts, BIO-09 Marrow real-time H1/H2/H3 budgets, BIO-18 VeinFlow treasury feeds, BIO-15 Canon IP/license registries, and BIO-27 Forge engineering capacity telemetry",
    "Live BEGS Volume XIV qualification harness covering SRT1-INV-006 adversarial intent-hijacking red-team drills, IP-cleanliness legal benchmark with BIO-15 Canon, and Sec 138 supervised Shadow Mode",
    "Automated longitudinal Vital Signs telemetry dashboard computing live Experiment Learning Velocity, Seed-to-Validated-Value Conversion, R&D Cost-to-Insight Ratio, and Capability Renewal Cadence",
]
