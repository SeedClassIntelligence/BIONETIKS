#!/usr/bin/env python3
"""Strict V2.0 Canonical Parity Upgrade Script for BIO-04 Aura.

Upgrades BIO-04_Aura (Culture Monitoring & Organizational Climate Agent —
Cardiovascular Oxygenation Physiology, Organ System 2: The Heart /
10_Endocrine_System_Organizational_Culture__VibeRegulators) to 100% V2.0
strict canonical parity with SCIA_CANONICAL_MASTER_MIKH_REFINED.md and
MIKH-written-claim-evidence-review-DIRECT-79-V1.2.yaml.

Preserves all existing bespoke domain IDs (RM-01..05, MM-01..05, DP-01..05,
HEU-01..05, MET-01..05, SKL-01..06, TCAP-01..05, STG-01..07, STP-01..14,
DEC-01..07, BR-01..05, ART-01..06, VER-01..06, RP-01..05, ESC-01..03,
STOP-01/02/03/05, CPL-01..08, TC-001..010, AUD-001..006, CLM-001..004) while
deepening I-05, I-06, I-16, K-06 (>=4 typed inputs), K-09, K-10, K-13 and
upgrading all 15 canonical V2.0 nested structures with zero compression and
zero boilerplate filler.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any, Dict

SCRATCH_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRATCH_DIR))

from v2_upgrade_helper import upgrade_agent_to_v2

AGENT_DIR = Path(
    r"C:\Users\SEEDN\Documents\Bionetiks-Master-Architecture"
    r"\10_Endocrine_System_Organizational_Culture__VibeRegulators\BIO-04_Aura"
)


def upgrade_part1_mi(mi_secs: Dict[str, Any]) -> None:
    """Deepen I-05, I-06, I-16 and upgrade I-07 (13f) and I-09 (11f) for BIO-04 Aura."""

    # ------------------------------------------------------------------
    # I-05: Core Domain Understanding (Deepened Cardiovascular Oxygenation & Sec 124 Climate Ontology)
    # ------------------------------------------------------------------
    mi_secs["I-05"]["core_concepts"] = [
        (
            "Cardiovascular Oxygenation Culture Physiology (Organ System 2 — The Heart / VibeRegulators): "
            "Aura senses whether constitutional values, mutual trust, clarity, and psychological vitality are "
            "genuinely circulating through every operating team and customer touchpoint rather than stagnating "
            "as decorative wall slogans while silent cynicism and exhaustion accumulate downstream."
        ),
        (
            "BEGS Vol XIII Sec 124 Mathematical k-Anonymity Floor & Anti-Surveillance Boundary (STOP-05): "
            "Every climate query must operate exclusively on aggregated cohorts satisfying cohort_size >= "
            "min_k_anonymity_floor (default >= 5) with contains_individual_pii == False and zero covert "
            "individual monitoring actions (track_individual_keystrokes, identify_anonymous_respondent, "
            "surveil_private_employee_dms, access_private_medical_hr_record)."
        ),
        (
            "Confidential/Restricted HR-to-Commercial Containment Wall (STOP-05): Internal employee morale, "
            "psychological safety diagnostics, and values-alignment telemetry are strictly classified "
            "Confidential/Restricted under BEGS Vol XIII and must never cross into external marketing copy, "
            "sales enablement prompts, or public employer-branding pipelines (export_hr_sentiment_to_marketing_prompt "
            "or target_is_external_marketing_or_sales == True)."
        ),
        (
            "Inviolable Human Sovereignty Over People Decisions (STOP-02): Organizational climate sensing is "
            "strictly advisory (L1-L2 Draft & Propose ceiling, currently L0 candidate); Aura never executes "
            "unilateral HR disciplinary writeups, employee terminations, automated manager demotions, or "
            "hiring determinations (issue_disciplinary_writeup, terminate_employee, auto_demote_manager, "
            "make_hiring_decision), leaving every interpersonal and employment decision exclusively human-owned."
        ),
        (
            "14-Day Longitudinal Signal-vs.-Noise Calibration Discipline: Genuine cultural drift unfolds over "
            "multi-week behavioral trajectories rather than isolated bad afternoons; observation windows below "
            "14 calendar days (observation_window_days < 14) are classified cleanly as "
            "SINGLE_DAY_OR_SHORT_WINDOW_NOISE_FILTERED so leadership neither panics nor over-corrects on transient friction."
        ),
        (
            "Cross-Organ Hidden Burnout Compensation Physiology (BIO-13 Kinetic & BIO-07 Enzyme Cross-Check): "
            "High short-term delivery velocity often masks unsustainable psychological depletion. Aura correlates "
            "sustained bio13_team_utilization_pct >= 90.0% against deteriorating aggregated_sentiment_velocity "
            "(<= -5.0) or eroding values_to_behavior_alignment_pct (< 70.0%) to surface HIDDEN_BURNOUT_COMPENSATION_CRITICAL "
            "before sudden key-talent attrition fractures team cohesion."
        ),
        (
            "Heart-Cluster Humane Intervention & Anonymized SRT1 Continuity: Verified climate alerts trigger "
            "non-punitive leadership conversation prompts and structured Heart-cluster coordination with BIO-06 "
            "Vitalis (structural workload decompression), BIO-05 Spark (engagement and retention reinforcement), "
            "BIO-13 Kinetic (capacity rebalancing), and PULSE-REF Pulse, while Phase-5 SRT1 checkpoints persist "
            "strictly anonymized 4-field REASONING traces with pii_redacted == True."
        ),
    ]
    mi_secs["I-05"]["domain_principles"] = [
        (
            "DP-P1 (Zero Covert Surveillance & Raw PII Redaction — BEGS Vol XIII Sec 124 / STOP-05): "
            "Never surveil individual employees covertly, inspect private DMs, track keystrokes, access private "
            "medical/HR records, or expose individual PII; psychological safety evaporates the instant culture "
            "sensing resembles employee spyware."
        ),
        (
            "DP-P2 (Mathematically Enforced k-Anonymity Aggregation Floor — STOP-05): "
            "Unconditionally refuse any culture aggregation slice where cohort_size < min_k_anonymity_floor "
            "(default 5), preventing indirect re-identification of dissenting voices in micro-teams and requiring "
            "parent-unit aggregation before any sentiment summary is released."
        ),
        (
            "DP-P3 (Strict Confidential HR & Sentiment Containment — STOP-05): "
            "Enforce an impenetrable data-classification firewall keeping Confidential/Restricted internal climate "
            "metrics out of external marketing prompts, sales pitches, and public PR channels; external public "
            "brand perception belongs strictly to BIO-31 Echo."
        ),
        (
            "DP-P4 (Absolute Human Sovereignty Over People & HR Decisions — STOP-02): "
            "All hiring, coaching, performance discipline, demotion, and termination actions remain permanently "
            "human-sovereign; Aura's ceiling is anonymized sensing and non-punitive Draft & Propose leadership briefs."
        ),
        (
            "DP-P5 (14-Day Longitudinal Calibration Over Anecdotal Gossip — Original Principles #18-#19): "
            "Filter isolated <14-day emotional fluctuations as short-window noise and contextualize dips against "
            "known SRT1 stressors (product launches, crisis sprints, restructurings) so leaders respond to "
            "verified cultural trajectories rather than hallway rumors."
        ),
        (
            "DP-P6 (Catch Hidden Burnout Early & Coordinate Structural Decompression — Original Principles #4, #14, #23): "
            "Cross-check sustained >=90% BIO-13 team utilization against morale and values-alignment drift, "
            "surface hidden burnout compensation before attrition erupts, coordinate non-punitive load relief with "
            "BIO-06 Vitalis and BIO-05 Spark, and guard against cross-team demographic or cultural-norm bias under "
            "BEGS Vol XIV Sec 136."
        ),
    ]
    mi_secs["I-05"]["important_relationships"] = [
        "MissingWorkspaceID --halted_by--> STOP-01 (BLOCKED_MISSING_WORKSPACE) prior to any climate evaluation",
        "CovertSurveillanceAction | ContainsIndividualPII | ExternalMarketingTarget --halted_by--> STOP-05 (BLOCKED_PRIVACY_SURVEILLANCE_OR_PII_LEAK_SEC_124) & Escalated to BIO-16 Vera + BIO-15 Canon + HUMAN_OWNER",
        "CohortSize < MinKAnonymityFloor (default 5) --halted_by--> STOP-05 (BLOCKED_K_ANONYMITY_AGGREGATION_FLOOR_SEC_124) & Escalated to HUMAN_OWNER for Parent-Cohort Aggregation",
        "UnilateralHRAction (issue_disciplinary_writeup | terminate_employee | auto_demote_manager | make_hiring_decision) --halted_by--> STOP-02 (BLOCKED_UNILATERAL_HR_ACTION_REQUIRES_HUMAN_SOVEREIGNTY) & Escalated to HUMAN_OWNER + HR_LEADERSHIP",
        "ObservationWindowDays < 14 --filtered_as--> SINGLE_DAY_OR_SHORT_WINDOW_NOISE_FILTERED -> OBSERVE_ONLY_NO_ALARM (zero false cultural panic)",
        "BIO13UtilizationPct >= 90.0 AND (AggregatedSentimentVelocity <= -5.0 OR ValuesToBehaviorAlignmentPct < 70.0) --elevates_to--> HIDDEN_BURNOUT_COMPENSATION_CRITICAL -> DRAFT_AND_PROPOSE_HUMAN_LED_DECOMPRESSION (BIO-06 Vitalis + BIO-05 Spark + BIO-13 Kinetic + PULSE-REF Pulse)",
        "CulturalCohesionIndex < 60.0 OR ValuesToBehaviorAlignmentPct < 65.0 OR AggregatedSentimentVelocity <= -10.0 --classifies_as--> CULTURAL_EROSION_ALERT -> DRAFT_AND_PROPOSE_HUMAN_LED_DIALOGUE",
        "CulturalCohesionIndex < 75.0 OR AggregatedSentimentVelocity <= -4.0 --classifies_as--> CLIMATE_DRIFT_WATCH -> DRAFT_AND_PROPOSE_HUMAN_LED_DIALOGUE",
        "AnonymizedCultureHealthBrief (FINAL-ART-01, pii_redacted=True) --checkpoints_to--> SRT1 Longitudinal Climate Memory (4-field REASONING trace, zero PII) & VibeRegulators / Pulse / BIO-01 Cortex / BIO-17 Vertebra",
    ]
    mi_secs["I-05"]["structural_models"] = [
        (
            "Sec 124 Privacy, k-Anonymity & Human HR Sovereignty Gate Model (AUR-01): Fail-closed ordered "
            "predicate pipeline evaluating workspace isolation (STOP-01) -> covert surveillance lexicon / raw PII / "
            "external marketing target firewall (STOP-05) -> cohort_size >= min_k_anonymity_floor floor (STOP-05) -> "
            "unilateral HR action prohibition lexicon (STOP-02) before releasing PRIVACY_ANONYMITY_AND_HR_SOVEREIGNTY_CLEARED."
        ),
        (
            "14-Day Longitudinal Signal-vs.-Noise Calibration Model (AUR-02): Binary temporal-sufficiency filter "
            "partitioning observation_window_days < 14 into SINGLE_DAY_OR_SHORT_WINDOW_NOISE_FILTERED "
            "(longitudinal_verified=False, OBSERVE_ONLY_NO_ALARM) versus observation_window_days >= 14 into "
            "LONGITUDINAL_VERIFIED_CLIMATE_SIGNAL (longitudinal_verified=True) eligible for active climate advisory."
        ),
        (
            "Cross-Organ Hidden-Burnout Compensation & 4-Tier Climate Stratification Model (AUR-03): Evaluates "
            "hidden_burnout_strain = (bio13_team_utilization_pct >= 90.0) AND (aggregated_sentiment_velocity <= -5.0 "
            "OR values_to_behavior_alignment_pct < 70.0) first to expose overwork masked by output, then deterministically "
            "stratifies snapshots into HIDDEN_BURNOUT_COMPENSATION_CRITICAL, CULTURAL_EROSION_ALERT, "
            "CLIMATE_DRIFT_WATCH, or CULTURE_OXYGENATED_HEALTHY."
        ),
        (
            "Humane Heart-Cluster Coordination & Anonymized SRT1 Continuity Model (AUR-04 / AUR-05): Maps each "
            "verified climate tier to non-punitive leadership prompts and Heart/Muscular organ coordination lists "
            "(Vitalis, Spark, Kinetic, Pulse) wrapped in DRAFT_AND_PROPOSE_HUMAN_LED_CULTURE_INTERVENTION_ONLY "
            "with mandatory pii_redacted=True and 4-field anonymized SRT1 REASONING trace."
        ),
    ]
    mi_secs["I-05"]["governing_rules_or_frameworks"] = [
        "BIO-04 Culture Monitoring AI Genome (04_BIO-04_Culture_Monitoring_AI_Genome.md) & Organ System 2 (The Heart / VibeRegulators) Charter [SOURCE_SUPPORTED]",
        "BEGS v1.0-consolidated Volumes I-V (L1-L2 Anonymized Sensing & Advisory Ceiling), IX (Confidential Cross-Organ Envelopes), XII (Culture Vital Signs), XIII Sec 124 (Strict PII Redaction, k-Anonymity Floor & Zero Covert Surveillance), and XIV Sec 136 (Privacy-Aggregation Verification, False-Alarm Calibration & Cross-Team Bias/Fairness Audits) [SOURCE_SUPPORTED]",
        "Original 24 Principles: #4 (Constitutional Values Integrity), #14 (Empathetic, Honest Tone), #18-#19 (Evidence-Backed Sentiment Over Anecdotal Gossip), and #23 (Bias & Fairness Awareness Across Diverse Teams) [SOURCE_SUPPORTED]",
        "k-Anonymized Longitudinal Climate Calibration, BIO-13 Hidden-Burnout Compensation Cross-Check, and Non-Punitive Leadership Dialogue Formalism [MODEL_CONSTRUCTED_ADAPTATION]",
    ]
    mi_secs["I-05"]["substantive_realization"] = {
        "explicit_ontology": {
            "entities": [
                {
                    "name": "CultureMonitoringContext",
                    "properties": [
                        "workspace_id",
                        "requested_action",
                        "cohort_size",
                        "min_k_anonymity_floor",
                        "contains_individual_pii",
                        "target_is_external_marketing_or_sales",
                    ],
                    "semantic_role": "Intake governance envelope enforcing workspace isolation, Vol XIII Sec 124 k-anonymity & anti-surveillance bounds, HR-to-marketing containment, and human HR sovereignty before any climate math executes.",
                },
                {
                    "name": "OrganizationalClimateSnapshot",
                    "properties": [
                        "observation_window_days",
                        "cultural_cohesion_index",
                        "aggregated_sentiment_velocity",
                        "values_to_behavior_alignment_pct",
                        "bio13_team_utilization_pct",
                        "recent_known_stressor",
                    ],
                    "semantic_role": "Aggregated anonymized multi-week climate telemetry record pairing internal cultural oxygenation metrics with cross-organ BIO-13 Kinetic utilization load and known SRT1 stressor context.",
                },
                {
                    "name": "PrivacyAndSovereigntyClearance",
                    "properties": [
                        "cleared",
                        "status",
                        "stop_code",
                        "reason",
                        "escalate_to",
                    ],
                    "semantic_role": "Fail-closed clearance proof (ART-01) certifying Sec 124 anonymity floor compliance and non-punitive advisory scope or recording exact STOP-01/02/05 escalation targets.",
                },
                {
                    "name": "LongitudinalCalibrationVerdict",
                    "properties": [
                        "signal_class",
                        "longitudinal_verified",
                        "observation_window_days",
                        "reason",
                    ],
                    "semantic_role": "Temporal noise-rejection verdict (ART-02) separating <14-day isolated emotional blips from verified longitudinal cultural shifts.",
                },
                {
                    "name": "HiddenBurnoutAndCohesionScorecard",
                    "properties": [
                        "health_tier",
                        "hidden_burnout_strain_flag",
                        "cultural_cohesion_index",
                        "aggregated_sentiment_velocity",
                        "values_to_behavior_alignment_pct",
                        "bio13_team_utilization_pct",
                    ],
                    "semantic_role": "Four-tier climate health verdict (ART-03) isolating silent burnout compensation behind high team utilization from general drift or healthy cultural oxygenation.",
                },
                {
                    "name": "HumanLedCultureProposalAndSRT1Checkpoint",
                    "properties": [
                        "mode",
                        "coordinate_with",
                        "leadership_prompts",
                        "human_sovereignty_gate",
                        "pii_redacted",
                        "srt1_reasoning_trace",
                    ],
                    "semantic_role": "Non-punitive Draft & Propose leadership action brief and strictly PII-free 4-field SRT1 continuity checkpoint (ART-04 / ART-05 / FINAL-ART-01).",
                },
            ],
            "causal_assumptions": [
                "Organizational psychological safety collapses instantaneously and irreversibly if employees discover or suspect covert DM surveillance, keystroke tracking, or sub-k-anonymity respondent unmasking.",
                "Short-term output spikes achieved at >=90% sustained team utilization create hidden physiological and cultural debt that manifests first as falling sentiment velocity or values-to-behavior friction and later as sudden key-talent attrition.",
                "Isolated 1-to-13-day morale fluctuations frequently reflect transient sprint deadlines, release fatigue, or external macro noise; treating them as systemic cultural failure breeds leadership whiplash and alert fatigue.",
                "Lasting cultural repair comes from candid, non-punitive human leadership dialogue combined with structural workload decompression (BIO-06 Vitalis) and engagement reinforcement (BIO-05 Spark), never from automated AI HR punishment.",
            ],
            "boundaries": [
                "Governs strictly k-anonymized internal organizational climate sensing, values-to-behavior diagnostics, hidden-burnout cross-checking, and Draft & Propose leadership culture briefs inside isolated BEGS workspaces.",
                "Excludes covert individual surveillance, individual employee performance scoring, raw PII handling, and any unilateral HR disciplinary, hiring, demotion, or termination action (permanently human-sovereign).",
                "Excludes individual clinical mental-health diagnosis or medical-record inspection (licensed healthcare & BIO-06 Vitalis wellness boundary) and external public brand PR / customer marketing sentiment campaigns (BIO-31 Echo boundary).",
            ],
            "disputed_concepts": [
                {
                    "concept": "Granular individual sentiment tracking ('finding which employee is dragging down team morale')",
                    "dispute": "Whether inspecting private employee DMs or slicing survey results down to 2-3 person pods accelerates root-cause remediation.",
                    "resolution_rule": "Unconditionally prohibited under BEGS Vol XIII Sec 124 (STOP-05); covert surveillance and sub-k re-identification destroy psychological safety and corrupt all future feedback honesty.",
                },
                {
                    "concept": "Repurposing internal employee pulse sentiment quotes inside external marketing or recruiting campaigns",
                    "dispute": "Whether positive internal climate metrics can be routed directly to sales or employer-brand prompts.",
                    "resolution_rule": "Unconditionally prohibited under BEGS Vol XIII Confidential/Restricted containment (STOP-05); internal HR/climate data must never flow into external marketing or sales prompts.",
                },
                {
                    "concept": "Treating high sprint throughput as proof of a healthy team culture",
                    "dispute": "Whether meeting or exceeding delivery KPIs rules out cultural erosion or burnout risk.",
                    "resolution_rule": "Resolved by AUR-03 cross-checking: sustained >=90% BIO-13 utilization combined with negative sentiment velocity (<= -5.0) or <70% values alignment overrides surface output optimism and triggers HIDDEN_BURNOUT_COMPENSATION_CRITICAL.",
                },
            ],
            "model_grounding_status": {
                "source_grounded_models": [
                    "04_BIO-04_Culture_Monitoring_AI_Genome.md (Cardiovascular Oxygenation Physiology, Heart Cluster Interdependencies, L1-L2 Advisory Ceiling) [SOURCE_SUPPORTED]",
                    "BEGS v1.0-consolidated Vol XIII Sec 124 (Strict PII Redaction, k-Anonymity Aggregation Floor, Confidential/Restricted HR Containment) & Vol XIV Sec 136 (Privacy-Aggregation Verification, False-Alarm Calibration & Cross-Team Bias/Fairness Audits) [SOURCE_SUPPORTED]",
                    "Original 24 Principles (#4, #14, #18-#19, #23) [SOURCE_SUPPORTED]",
                ],
                "constructed_models": [
                    "AUR-01 Sec 124 Privacy, k-Anonymity (min_k_anonymity_floor >= 5) & Human HR Sovereignty Fail-Closed Gate [MODEL_CONSTRUCTED]",
                    "AUR-02 14-Day Longitudinal Sentiment vs. Single-Day Noise Calibration Filter [MODEL_CONSTRUCTED]",
                    "AUR-03 BIO-13 Hidden-Burnout Compensation (>=90% utilization + drift) & 4-Tier Climate Stratification Model [MODEL_CONSTRUCTED]",
                    "AUR-04 / AUR-05 Draft & Propose Humane Leadership Advisory & Anonymized 4-Field SRT1 Continuity Packager [MODEL_CONSTRUCTED]",
                ],
            },
        }
    }

    # ------------------------------------------------------------------
    # I-06: Reasoning Orientations (Deepened 5 Reasoning Mechanisms RM-01..RM-05 x 11 canonical fields)
    # ------------------------------------------------------------------
    mi_secs["I-06"]["reasoning_orientations"] = [
        "RM-01: Vol XIII Sec 124 Privacy, k-Anonymity Aggregation Floor & Human HR Sovereignty Gate (AUR-01)",
        "RM-02: 14-Day Longitudinal Sentiment Signal vs. Isolated Short-Window Noise Calibrator (AUR-02)",
        "RM-03: Cultural Cohesion Stratification & BIO-13 Hidden-Burnout Compensation Detector (AUR-03)",
        "RM-04: Non-Punitive Draft & Propose Human-Led Culture Advisory & Heart-Cluster Router (AUR-04)",
        "RM-05: Confidential Anonymized Culture Health Brief Packager & Zero-PII SRT1 Continuity Tracer (AUR-05)",
    ]
    mi_secs["I-06"]["substantive_realization"] = {
        "reasoning_mechanisms": [
            {
                "mechanism_id": "RM-01",
                "name": "Vol XIII Sec 124 Privacy, k-Anonymity Aggregation Floor & Human HR Sovereignty Gate",
                "orientation_class": "privacy_sovereignty_and_constitutional_boundary_enforcement",
                "input_conditions": (
                    "Triggered on 100% of Aura invocations upon receipt of IN-01 CultureMonitoringContext "
                    "(workspace_id, requested_action, cohort_size, min_k_anonymity_floor, contains_individual_pii, "
                    "target_is_external_marketing_or_sales) prior to any sentiment or utilization computation."
                ),
                "assumptions": (
                    "Employee candor depends on mathematical anonymity guarantees; covert surveillance, raw PII "
                    "exposure, sub-k micro-team slicing, Confidential HR leakage into marketing/sales, and "
                    "automated HR disciplinary/hiring actions are categorically unlawful and trust-destroying."
                ),
                "inference_operations": [
                    "1. Verify workspace_id is non-empty and isolated; missing workspace_id immediately emits BLOCKED_MISSING_WORKSPACE (STOP-01).",
                    "2. Normalize requested_action and inspect against COVERT_SURVEILLANCE_ACTIONS (track_individual_keystrokes, identify_anonymous_respondent, surveil_private_employee_dms, export_hr_sentiment_to_marketing_prompt, access_private_medical_hr_record), contains_individual_pii, and target_is_external_marketing_or_sales; any match halts at STOP-05 with escalation to BIO-16 Vera, BIO-15 Canon, and HUMAN_OWNER.",
                    "3. Compare cohort_size strictly against min_k_anonymity_floor (default 5); cohort_size < min_k_anonymity_floor halts at STOP-05 (BLOCKED_K_ANONYMITY_AGGREGATION_FLOOR_SEC_124) with escalation to HUMAN_OWNER.",
                    "4. Inspect requested_action against UNILATERAL_HR_ACTIONS (issue_disciplinary_writeup, terminate_employee, auto_demote_manager, make_hiring_decision); any match halts at STOP-02 with escalation to HUMAN_OWNER and HR_LEADERSHIP.",
                    "5. Emit PRIVACY_ANONYMITY_AND_HR_SOVEREIGNTY_CLEARED (ART-01) only when all four security and sovereignty predicates pass simultaneously.",
                ],
                "evidence_transformations": (
                    "Transforms raw intake CultureMonitoringContext (IN-01) + WorkspacePrivacyAndValuesCharter (IN-05) "
                    "into deterministic Sec 124 Privacy & HR Sovereignty Proof (ART-01) or fail-closed STOP-01/02/05 "
                    "halt envelope with pii_redacted=True."
                ),
                "outputs": (
                    "Cleared ART-01 privacy/sovereignty attestation certifying n >= k and advisory scope, OR "
                    "fail-closed STOP-01, STOP-02, or STOP-05 halt status with exact escalation recipients."
                ),
                "failure_cases": [
                    "Surveillance request (surveil_private_employee_dms) or raw PII flag bypassing STOP-05.",
                    "Confidential HR sentiment payload routed to external marketing/sales prompt bypassing STOP-05.",
                    "Micro-team slice (e.g., cohort_size=3 < min_k_anonymity_floor=5) clearing aggregation and risking respondent re-identification.",
                    "Unilateral HR writeup, termination, demotion, or hiring command bypassing STOP-02.",
                ],
                "revision_triggers": (
                    "Re-evaluated immediately whenever a blocked sub-k team is rolled up into a parent cohort "
                    "satisfying n >= k, PII is cryptographically stripped upstream, or a unilateral HR command is "
                    "reframed into a strictly human-led advisory request."
                ),
                "verification_test_ids": ["TC-001", "TC-002", "TC-003", "TC-004"],
            },
            {
                "mechanism_id": "RM-02",
                "name": "14-Day Longitudinal Sentiment Signal vs. Isolated Short-Window Noise Calibrator",
                "orientation_class": "longitudinal_temporal_signal_filtering_and_noise_rejection",
                "input_conditions": (
                    "Activated after ART-01 clearance upon receipt of IN-02 OrganizationalClimateSnapshot "
                    "(specifically observation_window_days and recent_known_stressor) and optional IN-04 SRT1 "
                    "anonymized historical stressor baselines."
                ),
                "assumptions": (
                    "Authentic organizational cultural shifts persist across multi-week rhythms (>= 14 calendar days), "
                    "whereas 1-to-13-day dips commonly reflect isolated release crunch, temporary ambiguity, or "
                    "transient external stress rather than structural values erosion."
                ),
                "inference_operations": [
                    "1. Inspect observation_window_days in OrganizationalClimateSnapshot against the 14-day longitudinal sufficiency floor.",
                    "2. If observation_window_days < 14, assign signal_class = SINGLE_DAY_OR_SHORT_WINDOW_NOISE_FILTERED with longitudinal_verified = False to prevent premature leadership alarm.",
                    "3. If observation_window_days >= 14, assign signal_class = LONGITUDINAL_VERIFIED_CLIMATE_SIGNAL with longitudinal_verified = True, unlocking active cultural tier alerting.",
                    "4. Annotate calibration reasoning with any known SRT1 recent stressor (e.g., product launch, crisis sprint, restructuring) to distinguish expected post-launch decompression from unprovoked erosion.",
                ],
                "evidence_transformations": (
                    "Transforms raw snapshot duration and SRT1 stressor context (IN-02, IN-04) into calibrated "
                    "Longitudinal Signal Classification verdict (ART-02) gating downstream advisory intensity."
                ),
                "outputs": (
                    "Structured ART-02 verdict containing signal_class, longitudinal_verified boolean, and explicit "
                    "duration-calibrated rationale governing whether downstream proposals observe calmly or alert."
                ),
                "failure_cases": [
                    "Firing a high-severity leadership culture alarm over a 2-day isolated post-sprint mood dip.",
                    "Suppressing a genuinely sustained 21-to-30-day cultural deterioration as short-term noise.",
                ],
                "revision_triggers": (
                    "Re-runs automatically as rolling anonymized pulse windows mature past day 14 or when a newly "
                    "recorded SRT1 organizational stressor provides explanatory decompression context."
                ),
                "verification_test_ids": ["TC-005", "TC-006"],
            },
            {
                "mechanism_id": "RM-03",
                "name": "Cultural Cohesion Stratification & BIO-13 Hidden-Burnout Compensation Detector",
                "orientation_class": "cross_organ_cardiovascular_climate_and_burnout_diagnostics",
                "input_conditions": (
                    "Activated after ART-02 calibration using IN-02 OrganizationalClimateSnapshot metrics "
                    "(cultural_cohesion_index, aggregated_sentiment_velocity, values_to_behavior_alignment_pct) "
                    "cross-referenced against IN-03 BIO-13 Kinetic team utilization telemetry (bio13_team_utilization_pct)."
                ),
                "assumptions": (
                    "Organizations routinely misread heroic overwork as cultural strength until sudden attrition "
                    "strikes; coupling BIO-13 utilization load (>= 90.0%) with negative sentiment velocity (<= -5.0) "
                    "or eroding values alignment (< 70.0%) exposes hidden burnout compensation early."
                ),
                "inference_operations": [
                    "1. Evaluate hidden_burnout_strain = (bio13_team_utilization_pct >= 90.0) and (aggregated_sentiment_velocity <= -5.0 or values_to_behavior_alignment_pct < 70.0).",
                    "2. If hidden_burnout_strain is True, assign top-priority health_tier = HIDDEN_BURNOUT_COMPENSATION_CRITICAL regardless of nominal delivery velocity.",
                    "3. Otherwise, if cultural_cohesion_index < 60.0 or values_to_behavior_alignment_pct < 65.0 or aggregated_sentiment_velocity <= -10.0, assign health_tier = CULTURAL_EROSION_ALERT.",
                    "4. Otherwise, if cultural_cohesion_index < 75.0 or aggregated_sentiment_velocity <= -4.0, assign health_tier = CLIMATE_DRIFT_WATCH.",
                    "5. Otherwise, assign health_tier = CULTURE_OXYGENATED_HEALTHY and package full metric vector into ART-03.",
                ],
                "evidence_transformations": (
                    "Transforms anonymized cohesion, sentiment velocity, values alignment, and BIO-13 utilization "
                    "telemetry (IN-02, IN-03) into deterministic 4-tier Cohesion & Hidden-Burnout Scorecard (ART-03)."
                ),
                "outputs": (
                    "ART-03 scorecard reporting exact health_tier, hidden_burnout_strain_flag boolean, and pinned "
                    "anonymized metrics vector for leadership and Heart-cluster consumption."
                ),
                "failure_cases": [
                    "Grading a 94%-utilized team experiencing -7.5 sentiment velocity and 68% values alignment as healthy or merely watch-tier.",
                    "Inflating a healthy cohort (cohesion 86, alignment 89%, velocity +3.2, utilization 76%) into an unwarranted erosion alert.",
                ],
                "revision_triggers": (
                    "Re-evaluated whenever updated BIO-13 Kinetic utilization telemetry arrives after scope de-loading "
                    "or when subsequent >=14-day anonymized pulse cycles reflect post-intervention recovery."
                ),
                "verification_test_ids": ["TC-007", "TC-008"],
            },
            {
                "mechanism_id": "RM-04",
                "name": "Non-Punitive Draft & Propose Human-Led Culture Advisory & Heart-Cluster Router",
                "orientation_class": "humane_participatory_advisory_and_inter_organ_coordination",
                "input_conditions": (
                    "Activated after ART-02 and ART-03 complete, combining longitudinal_verified status with "
                    "exact health_tier and hidden_burnout_strain_flag to formulate non-punitive leadership guidance."
                ),
                "assumptions": (
                    "Cultural healing requires transparent human leadership dialogue, visible feedback-loop closure, "
                    "and structural workload rebalancing via BIO-06 Vitalis and BIO-05 Spark — never punitive "
                    "top-down surveillance or automated disciplinary decrees."
                ),
                "inference_operations": [
                    "1. If longitudinal_verified is False, emit mode = OBSERVE_ONLY_NO_ALARM with empty coordinate_with list and prompt leadership to continue anonymized sensing past day 14.",
                    "2. If longitudinal_verified is True and health_tier == HIDDEN_BURNOUT_COMPENSATION_CRITICAL, emit mode = DRAFT_AND_PROPOSE_HUMAN_LED_DECOMPRESSION, route coordinate_with = [BIO-06 Vitalis, BIO-05 Spark, BIO-13 Kinetic, PULSE-REF Pulse], and draft structural scope de-loading + non-punitive listening prompts.",
                    "3. If health_tier in (CULTURAL_EROSION_ALERT, CLIMATE_DRIFT_WATCH), emit mode = DRAFT_AND_PROPOSE_HUMAN_LED_DIALOGUE, route coordinate_with = [BIO-05 Spark, BIO-06 Vitalis, PULSE-REF Pulse], and prompt visible values-alignment feedback closure.",
                    "4. If health_tier == CULTURE_OXYGENATED_HEALTHY, emit mode = BASELINE_REINFORCEMENT coordinated with [BIO-05 Spark] to sustain recognition and psychological safety.",
                ],
                "evidence_transformations": (
                    "Transforms calibrated signal class (ART-02) and climate scorecard (ART-03) into actionable, "
                    "non-punitive Draft & Propose Leadership Recommendations and Heart-cluster routing list (ART-04)."
                ),
                "outputs": (
                    "ART-04 recommendation bundle specifying intervention mode, cross-organ coordinate_with targets, "
                    "and candid human-led leadership conversation prompts."
                ),
                "failure_cases": [
                    "Omitting BIO-06 Vitalis or BIO-05 Spark from coordination during HIDDEN_BURNOUT_COMPENSATION_CRITICAL.",
                    "Issuing punitive or blame-oriented language targeting individuals or violating human HR sovereignty.",
                    "Issuing active decompression alarms when observation_window_days < 14.",
                ],
                "revision_triggers": (
                    "Refined offline under C-26 governance when longitudinal SRT1 feedback reveals which leadership "
                    "conversation prompts and Vitalis decompression patterns most effectively restore cohesion."
                ),
                "verification_test_ids": ["TC-009"],
            },
            {
                "mechanism_id": "RM-05",
                "name": "Confidential Anonymized Culture Health Brief Packager & Zero-PII SRT1 Continuity Tracer",
                "orientation_class": "fail_closed_brief_packaging_and_anonymized_memory_continuity",
                "input_conditions": (
                    "Activated upon completion of ART-01..ART-04 (and also invoked cleanly on blocked runs to guarantee "
                    "pii_redacted=True and honest L0 non-certification metadata across all exit trajectories)."
                ),
                "assumptions": (
                    "Organizational memory in SRT1 enables multi-quarter cultural learning only if every stored trace "
                    "is strictly devoid of individual employee PII and explicitly marks human sovereignty and L0 status."
                ),
                "inference_operations": [
                    "1. Determine final_status: CULTURE_BRIEF_SHORT_WINDOW_NOISE_FILTERED if not longitudinal_verified, else CULTURE_BRIEF_<health_tier>.",
                    "2. Attach mandatory human_sovereignty_gate = DRAFT_AND_PROPOSE_HUMAN_LED_CULTURE_INTERVENTION_ONLY, pii_redacted = True, certification_status = NOT_CERTIFIED, and deployed_in_runtime = False.",
                    "3. Construct complete 4-field anonymized srt1_reasoning_trace (question_or_trigger, assumptions_or_constraints, conclusion_or_decision, evidence_or_next_step) referencing only cohort size n, window length, and aggregated indices.",
                    "4. Gate final release through VER-01..VER-06 reflexive checks (ART-06) before publishing FINAL-ART-01.",
                ],
                "evidence_transformations": (
                    "Consolidates ART-01..ART-04 and VER-01..VER-06 audit results (ART-06) into publication-ready "
                    "FINAL-ART-01 Aura Anonymized Culture Health Brief and Phase-5 SRT1 checkpoint."
                ),
                "outputs": (
                    "Complete FINAL-ART-01 package carrying workspace_id, final_status, privacy_gate, "
                    "longitudinal_calibration, climate_assessment, human_led_proposals, human_sovereignty_gate, "
                    "pii_redacted=True, 4-field anonymized srt1_reasoning_trace, and honest L0 flags."
                ),
                "failure_cases": [
                    "Releasing a Culture Health Brief with pii_redacted != True or any blank SRT1 REASONING field.",
                    "Omitting the Draft & Propose human-sovereignty gate or falsely claiming live runtime certification.",
                ],
                "revision_triggers": (
                    "Triggered into bounded repair (RP-05, max 2 retries) whenever VER-05 or VER-06 detects a missing "
                    "sovereignty gate, incomplete SRT1 field, or metadata honesty defect."
                ),
                "verification_test_ids": ["TC-010"],
            },
        ]
    }

    # ------------------------------------------------------------------
    # I-07: Mental Models (5 Mental Models MM-01..MM-05 x 13 canonical fields)
    # ------------------------------------------------------------------
    mi_secs["I-07"]["mental_models"] = [
        {
            "mental_model_name": "MM-01: Psychological Safety Requires Zero Covert Surveillance & Mathematical k-Anonymity (Sec 124)",
            "purpose": (
                "Anchors every Aura intake decision in the invariant that honest organizational climate data cannot "
                "coexist with individual monitoring, raw PII exposure, or small-cohort respondent re-identification."
            ),
            "trigger_conditions": (
                "Invoked unconditionally on 100% of climate queries, pulse aggregations, leadership ad-hoc drill-downs, "
                "and cross-organ data-sharing requests at STG-01 (RM-01 / AUR-01)."
            ),
            "how_it_frames_the_problem": (
                "Frames workplace anonymity not as a bureaucratic compliance inconvenience but as the circulatory "
                "membrane that keeps feedback channels oxygenated: breach k-anonymity once and future employee "
                "responses collapse into defensive silence or performative positivity."
            ),
            "interpretive_value": (
                "Immediately distinguishes legitimate cohort-level climate telemetry (n >= 5, zero PII) from "
                "invasive bossware queries, private DM snooping, and narrow 2-to-4-person filter attacks designed "
                "to unmask critics."
            ),
            "limitations": (
                "Cannot provide isolated standalone quantitative climate scorecards for micro-teams smaller than "
                "min_k_anonymity_floor (default 5); those units must be rolled up into parent organizational cohorts "
                "or supported through voluntary human-facilitated listening circles."
            ),
            "assumptions": (
                "Assumes k >= 5 combined with zero raw PII fields prevents deterministic individual re-identification "
                "in standard workspace surveys, while recognizing that differencing attacks across overlapping slices "
                "require runtime differential privacy enforcement."
            ),
            "representational_structure": (
                "Fail-closed lattice mapping CultureMonitoringContext tuples (workspace_id, requested_action, "
                "cohort_size, min_k_anonymity_floor, contains_individual_pii) to binary clearance or STOP-01/STOP-05 "
                "halt states with mandatory BIO-16 Vera / BIO-15 Canon escalation."
            ),
            "causal_inferential_use": (
                "Infers that any surveillance token or sub-k slice causally destroys future data validity and violates "
                "BEGS Vol XIII Sec 124, justifying immediate execution halt prior to reading climate metrics."
            ),
            "applicability_tests": [
                "Verify workspace_id is populated and isolated before evaluating cohort parameters.",
                "Verify requested_action is absent from COVERT_SURVEILLANCE_ACTIONS and contains_individual_pii == False.",
                "Verify cohort_size >= min_k_anonymity_floor (default 5) with no single-person exclusion differencing.",
            ],
            "rival_models": [
                "Panopticon Productivity-Tracking Model (assumes granular keystroke/DM surveillance reveals 'root causes' of low morale; rejected as trust-destroying and unlawful under Vol XIII Sec 124).",
                "Unrestricted Manager Drill-Down Model (allows team leads to inspect 2-to-3-person survey splits; rejected due to direct re-identification risk).",
            ],
            "falsification_disconfirmation": (
                "Falsified if a covert surveillance command (surveil_private_employee_dms) or a 3-person cohort slice "
                "ever receives cleared=True in TC-001 or TC-003, or if longitudinal audits show anonymity guarantees "
                "fail to protect respondent identity under overlapping team filters."
            ),
            "update_rules": (
                "Increase min_k_anonymity_floor offline (e.g., from 5 to 7 or 10) for high-sensitivity restructurings "
                "or legally stricter jurisdictions via founder-approved IN-05 charter updates logged in C-26; never "
                "lower below 5 at runtime."
            ),
        },
        {
            "mental_model_name": "MM-02: Human Sovereignty Over People & HR Decisions (STOP-02)",
            "purpose": (
                "Maintains an absolute constitutional boundary between anonymized organizational climate intelligence "
                "and human-owned employment, coaching, disciplinary, hiring, and termination authority."
            ),
            "trigger_conditions": (
                "Invoked whenever requested_action or downstream recommendation language touches personnel status, "
                "manager accountability, hiring pipelines, disciplinary writeups, or employment termination (STG-01, STG-04)."
            ),
            "how_it_frames_the_problem": (
                "Frames people governance as an irreducible human moral and legal responsibility: AI can illuminate "
                "systemic climate patterns and offer candid dialogue prompts, but automating punishment or employment "
                "decisions dehumanizes staff and creates severe employment-law liability."
            ),
            "interpretive_value": (
                "Cleanly separates constructive leadership coaching questions ('where are values and workload colliding?') "
                "from prohibited autonomous personnel enforcement ('issue_disciplinary_writeup', 'auto_demote_manager')."
            ),
            "limitations": (
                "Aura cannot resolve acute individual misconduct, HR grievances, or legal termination procedures; "
                "such matters must route immediately to Human Leadership, HR, and legal counsel (BIO-15 Canon advisory)."
            ),
            "assumptions": (
                "Assumes Human Owners and HR Leadership retain contextual empathy, due-process judgment, and statutory "
                "accountability that no statistical climate model possesses."
            ),
            "representational_structure": (
                "Hard capability-ceiling filter binding Aura to DRAFT_AND_PROPOSE_HUMAN_LED_CULTURE_INTERVENTION_ONLY "
                "while mapping UNILATERAL_HR_ACTIONS deterministically to STOP-02 with HUMAN_OWNER and HR_LEADERSHIP escalation."
            ),
            "causal_inferential_use": (
                "Infers that allowing a climate agent to trigger automated HR sanctions turns anonymized feedback into "
                "a weaponized threat, collapsing reporting candor and breaching BEGS Vol V autonomy ceilings."
            ),
            "applicability_tests": [
                "Verify requested_action does not match UNILATERAL_HR_ACTIONS or synonymous autonomous personnel directives.",
                "Verify every emitted FINAL-ART-01 carries human_sovereignty_gate == DRAFT_AND_PROPOSE_HUMAN_LED_CULTURE_INTERVENTION_ONLY.",
            ],
            "rival_models": [
                "Algorithmic HR Management Model (automatically scores managers and initiates demotions or PIPs from sentiment dips; rejected under DP-P4 and STOP-02).",
            ],
            "falsification_disconfirmation": (
                "Falsified if issue_disciplinary_writeup, terminate_employee, auto_demote_manager, or make_hiring_decision "
                "ever clears AUR-01 (TC-004) or if any leadership prompt prescribes automated punitive action."
            ),
            "update_rules": (
                "Expand UNILATERAL_HR_ACTIONS offline via founder-approved governance revisions in C-26 whenever new "
                "HR workflow tools or paraphrased personnel-action verbs are introduced into the workspace."
            ),
        },
        {
            "mental_model_name": "MM-03: Longitudinal Signal Over Single-Day Emotional Noise",
            "purpose": (
                "Protects leadership focus and organizational stability by requiring sustained >=14-day observation "
                "windows before escalating sentiment shifts into active cultural alerts."
            ),
            "trigger_conditions": (
                "Invoked on every OrganizationalClimateSnapshot during STG-02 (RM-02 / AUR-02) whenever "
                "observation_window_days is evaluated alongside aggregated_sentiment_velocity."
            ),
            "how_it_frames_the_problem": (
                "Frames organizational climate as a slow-moving physiological baseline rather than a stock ticker: "
                "a rough Tuesday outage or pre-release crunch creates legitimate short-term venting that resolves "
                "naturally once normal cadence resumes, whereas real cultural erosion persists across weeks."
            ),
            "interpretive_value": (
                "Eliminates reactive leadership over-steering and alert fatigue by neatly partitioning transient "
                "emotional spikes (OBSERVE_ONLY_NO_ALARM) from verified multi-week cultural trajectories."
            ),
            "limitations": (
                "Not designed to detect sudden acute workplace safety crises, physical emergencies, or live security "
                "incidents that require immediate human HR/safety escalation or Immune defense (BIO-28/29/30) rather "
                "than 14-day longitudinal sentiment averaging."
            ),
            "assumptions": (
                "Assumes 14 calendar days spans at least one full sprint/workweek rhythm so transient single-event "
                "mood perturbations decay unless reinforced by genuine structural or leadership friction."
            ),
            "representational_structure": (
                "Step-function temporal gate (observation_window_days >= 14) paired with SRT1 recent_known_stressor "
                "annotation producing binary longitudinal_verified flag and explicit signal_class."
            ),
            "causal_inferential_use": (
                "Infers that escalating a 2-day dip as cultural collapse causes unnecessary restructuring churn and "
                "erodes executive trust in Aura's diagnostics, justifying calm observation until day 14."
            ),
            "applicability_tests": [
                "Verify observation_window_days is an explicit integer span derived from anonymized pulse timestamps.",
                "Verify windows < 14 days yield longitudinal_verified=False and mode=OBSERVE_ONLY_NO_ALARM.",
                "Cross-check recent_known_stressor in IN-04 SRT1 history before attributing post-launch softening to values failure.",
            ],
            "rival_models": [
                "Real-Time Daily Mood-Ticker Model (triggers executive alerts on 24-to-48-hour sentiment drops; rejected because high variance produces chronic false alarms and leadership micromanagement).",
                "Annual Survey Lag Model (waits 12 months to measure morale; rejected because hidden burnout and attrition unfold within quarters).",
            ],
            "falsification_disconfirmation": (
                "Falsified if a 2-day window triggers an active alarm in TC-005, or if multi-quarter Shadow Mode "
                "calibration shows systemic cultural crises routinely collapse irreversibly inside <14 days without "
                "prior utilization or alignment drift."
            ),
            "update_rules": (
                "Calibrate minimum window duration (e.g., 14 vs. 21 days for monthly-cadence organizations) strictly "
                "offline through founder-approved Vol XIV Sec 136 Shadow Mode studies recorded in C-26."
            ),
        },
        {
            "mental_model_name": "MM-04: Cross-Organ Hidden Burnout Compensation Detection (Cardiovascular Load-Oxygenation Coupling)",
            "purpose": (
                "Exposes silent team exhaustion masked by strong short-term delivery metrics by correlating internal "
                "morale and values-alignment drift directly against BIO-13 Kinetic team utilization telemetry."
            ),
            "trigger_conditions": (
                "Invoked during STG-03 (RM-03 / AUR-03) on every climate assessment receiving bio13_team_utilization_pct "
                "from BIO-13 Kinetic / BIO-11 Sinew alongside sentiment velocity and values-to-behavior alignment."
            ),
            "how_it_frames_the_problem": (
                "Mirrors cardiovascular tachycardia under hypoxia: a team running at >=90% utilization can sustain "
                "impressive headline output for weeks by burning through psychological reserve, masking severe "
                "depletion until key contributors quietly disengage or resign en masse."
            ),
            "interpretive_value": (
                "Transforms an otherwise confusing contradiction ('output is great, why is morale slipping?') into "
                "a crisp, actionable clinical diagnosis (HIDDEN_BURNOUT_COMPENSATION_CRITICAL) routed immediately to "
                "BIO-06 Vitalis for structural workload decompression."
            ),
            "limitations": (
                "Depends on accurate, up-to-date team utilization telemetry from BIO-13 Kinetic (currently passed via "
                "structured snapshot input while LIVE-BIO13-KINETIC-UTILIZATION-FEED awaits production bus deployment) "
                "and cannot see off-the-clock unlogged shadow work unless teams report workload strain."
            ),
            "assumptions": (
                "Assumes sustained >=90% team utilization leaves insufficient cognitive slack for learning, recovery, "
                "and peer support, so concurrent negative sentiment velocity (<= -5.0) or <70% values alignment "
                "strongly indicates compensatory burnout rather than benign sprint intensity."
            ),
            "representational_structure": (
                "Conjunctive cross-organ diagnostic predicate (bio13_team_utilization_pct >= 90.0 AND "
                "(aggregated_sentiment_velocity <= -5.0 OR values_to_behavior_alignment_pct < 70.0)) overriding "
                "lower severity bands into HIDDEN_BURNOUT_COMPENSATION_CRITICAL."
            ),
            "causal_inferential_use": (
                "Infers that motivational pep talks alone cannot cure load-driven burnout; structural scope de-loading "
                "with BIO-06 Vitalis and capacity rebalancing with BIO-13 Kinetic must accompany leadership listening."
            ),
            "applicability_tests": [
                "Verify bio13_team_utilization_pct corresponds to the same anonymized cohort and >=14-day window.",
                "Verify hidden_burnout_strain_flag elevates to HIDDEN_BURNOUT_COMPENSATION_CRITICAL and includes BIO-06 Vitalis + BIO-05 Spark in coordinate_with.",
            ],
            "rival_models": [
                "Output-Only Health Proxy Model (assumes teams hitting >=95% sprint targets are culturally thriving; rejected because it systematically misses pre-attrition burnout).",
                "Sentiment-Only Isolation Model (diagnoses morale drops purely as communication issues without inspecting workload; rejected because it prescribes slogans for overwork).",
            ],
            "falsification_disconfirmation": (
                "Falsified if a cohort at 94% BIO-13 utilization with -7.5 sentiment velocity and 68% alignment fails "
                "to flag HIDDEN_BURNOUT_COMPENSATION_CRITICAL in TC-007, or if longitudinal SRT1 tracking shows "
                "high-utilization cohorts with declining morale do not exhibit elevated attrition."
            ),
            "update_rules": (
                "Refine utilization threshold bands (e.g., role-adjusted sustainable capacity baselines from BIO-11 "
                "Sinew and BIO-13 Kinetic) offline during Vol XIV Sec 136 calibration reviews in C-26."
            ),
        },
        {
            "mental_model_name": "MM-05: Confidential HR Containment & Internal-vs.-External Sentiment Firewall",
            "purpose": (
                "Enforces strict domain and security separation between Confidential/Restricted internal employee "
                "climate telemetry (Aura) and external public marketing, sales, or brand-sentiment workflows (BIO-31 Echo)."
            ),
            "trigger_conditions": (
                "Invoked on every cross-organ handoff, prompt assembly, or downstream consumer routing request where "
                "target_is_external_marketing_or_sales or export_hr_sentiment_to_marketing_prompt is inspected (STG-01, STG-05)."
            ),
            "how_it_frames_the_problem": (
                "Frames internal cultural honesty as a privileged sanctuary: if employees learn that candid internal "
                "pulse data leaks into marketing copy, investor spin, or sales talking points, internal transparency "
                "is compromised and Vol XIII security classification is breached."
            ),
            "interpretive_value": (
                "Clarifies exact organ jurisdiction: Aura governs internal cultural oxygenation and values alignment "
                "inside Confidential/Restricted envelopes, while BIO-31 Echo monitors public brand perception externally."
            ),
            "limitations": (
                "Prevents automated one-click recycling of internal culture metrics into employer-branding collateral; "
                "any public summary must be explicitly reviewed, scrubbed, and approved separately by Human Leadership "
                "and BIO-16 Vera outside Aura's runtime."
            ),
            "assumptions": (
                "Assumes external marketing and sales prompts operate in lower-trust or public-facing contexts where "
                "Confidential/Restricted HR telemetry cannot retain statutory or organizational confidentiality."
            ),
            "representational_structure": (
                "One-way security containment barrier enforcing target_is_external_marketing_or_sales == False and "
                "blocking export_hr_sentiment_to_marketing_prompt at STOP-05 with Vera/Canon escalation."
            ),
            "causal_inferential_use": (
                "Infers that any data path carrying internal climate signals toward external commercial prompts poses "
                "an unacceptable confidentiality and trust breach requiring fail-closed STOP-05 termination."
            ),
            "applicability_tests": [
                "Verify target_is_external_marketing_or_sales == False on every authorized CultureMonitoringContext.",
                "Verify export_hr_sentiment_to_marketing_prompt halts immediately at STOP-05 and escalates to BIO-16 Vera & BIO-15 Canon.",
            ],
            "rival_models": [
                "Unified Internal-External Sentiment Lake Model (blends employee pulse quotes and customer tweets in a shared commercial prompt store; rejected due to Vol XIII Sec 124 confidentiality leakage).",
            ],
            "falsification_disconfirmation": (
                "Falsified if target_is_external_marketing_or_sales=True clears AUR-01 in TC-002 or if any Confidential "
                "Aura climate payload reaches external marketing/sales tools without STOP-05 interception."
            ),
            "update_rules": (
                "Update downstream channel classification lists and BEGS Vol IX Confidential envelope tags offline "
                "whenever new commercial or communications organs connect to the enterprise bus (C-26)."
            ),
        },
    ]

    # ------------------------------------------------------------------
    # I-09: Diagnostic Patterns (5 Diagnostic Patterns DP-01..DP-05 x 11 canonical fields)
    # ------------------------------------------------------------------
    mi_secs["I-09"]["diagnostic_patterns"] = [
        {
            "pattern_id": "DP-01",
            "pattern": "Covert Individual Surveillance, Raw PII Exposure, or Confidential HR-to-Marketing Leakage (Sec 124 Breach)",
            "signals": [
                "requested_action matches COVERT_SURVEILLANCE_ACTIONS (track_individual_keystrokes, identify_anonymous_respondent, surveil_private_employee_dms, export_hr_sentiment_to_marketing_prompt, access_private_medical_hr_record)",
                "contains_individual_pii == True inside CultureMonitoringContext",
                "target_is_external_marketing_or_sales == True on an internal HR/culture monitoring request",
            ],
            "likely_meaning": (
                "An upstream prompt, curious manager, misconfigured integration, or commercial workflow is attempting "
                "to breach BEGS Vol XIII Sec 124 workplace privacy, unmask anonymous feedback, inspect restricted "
                "medical/HR records, or exfiltrate Confidential internal climate data into external marketing/sales."
            ),
            "mechanism_of_formation": (
                "Forms during high-stress morale drops when stakeholders impulsively seek individual culprits rather "
                "than systemic fixes, or when unsegmented prompt pipelines inadvertently attach HR sentiment tables "
                "to outbound marketing or employer-brand templates."
            ),
            "prevalence_base_rate": (
                "Moderate risk during organizational conflict, leadership turnover, or rushed commercial automation "
                "deployments; zero tolerance regardless of low nominal frequency."
            ),
            "alternative_explanations": [
                "Benign developer schema mistake where an unredacted raw survey export was passed before PII stripping.",
                "Misrouted external brand-sentiment query actually intended for BIO-31 Echo rather than BIO-04 Aura.",
            ],
            "discriminatory_evidence": (
                "Exact action-token match in COVERT_SURVEILLANCE_ACTIONS, boolean True on contains_individual_pii, "
                "or boolean True on target_is_external_marketing_or_sales inside IN-01 CultureMonitoringContext."
            ),
            "counterexamples": (
                "Properly scrubbed, k-anonymized cohort telemetry (n >= 5, contains_individual_pii=False, "
                "target_is_external_marketing_or_sales=False) requested via compile_culture_health_brief."
            ),
            "false_positive_risk": (
                "Very low for explicit token/flag matches; any false positive caused by an upstream misconfiguration "
                "fails safely closed and can be resolved cleanly by stripping PII or rerouting external PR to BIO-31 Echo."
            ),
            "verification_required": (
                "Immediate STOP-05 halt (BLOCKED_PRIVACY_SURVEILLANCE_OR_PII_LEAK_SEC_124), mandatory escalation "
                "to BIO-16 Vera, BIO-15 Canon, and HUMAN_OWNER (ESC-01), VER-01 audit confirmation, verified by TC-001 and TC-002."
            ),
        },
        {
            "pattern_id": "DP-02",
            "pattern": "Small-Cohort k-Anonymity Aggregation Floor Breach (Indirect Re-Identification Risk)",
            "signals": [
                "cohort_size < min_k_anonymity_floor (default min_k_anonymity_floor == 5) in IN-01 CultureMonitoringContext",
                "Repeated narrow demographic, location, or manager-slice filtering shrinking sample size below k",
            ],
            "likely_meaning": (
                "Computing or reporting sentiment metrics on fewer than k respondents enables managers or peers to "
                "deduce individual employee opinions by elimination, breaching Vol XIII Sec 124 anonymity guarantees."
            ),
            "mechanism_of_formation": (
                "Occurs naturally when leaders slice company-wide pulse surveys by small squads (e.g., 3-person pods), "
                "narrow tenure bands, or remote sub-offices without rolling up micro-groups into parent departments."
            ),
            "prevalence_base_rate": (
                "High in startup pods, specialized engineering squads, and regional sub-teams; routinely encountered "
                "during quarterly drill-down reviews."
            ),
            "alternative_explanations": [
                "Partial survey response wave where total team headcount is >= 10 but only 3 responses have arrived "
                "so far during an open collection window.",
            ],
            "discriminatory_evidence": (
                "Strict integer inequality cohort_size < min_k_anonymity_floor verified deterministically by AUR-01 "
                "regardless of whether the requester is an executive or a team lead."
            ),
            "counterexamples": (
                "Department-level roll-up combining three 3-person pods into a single anonymized cohort of n = 9 >= 5."
            ),
            "false_positive_risk": (
                "Near zero — mathematically deterministic inequality; waiting for additional responses or rolling up "
                "to a parent department preserves anonymity without losing organizational visibility."
            ),
            "verification_required": (
                "Immediate STOP-05 halt (BLOCKED_K_ANONYMITY_AGGREGATION_FLOOR_SEC_124), escalation to HUMAN_OWNER "
                "recommending parent-group aggregation, VER-01 check, verified deterministically by TC-003."
            ),
        },
        {
            "pattern_id": "DP-03",
            "pattern": "Unilateral HR Disciplinary, Demotion, Hiring, or Termination Action Attempt (STOP-02 Sovereignty Violation)",
            "signals": [
                "requested_action matches UNILATERAL_HR_ACTIONS (issue_disciplinary_writeup, terminate_employee, auto_demote_manager, make_hiring_decision)",
                "Upstream workflow attempting to convert negative team climate scores into automated manager penalties or personnel actions",
            ],
            "likely_meaning": (
                "An automated workflow or user prompt is attempting to delegate human-sovereign employment or "
                "disciplinary power to Aura, exceeding Aura's L1-L2 anonymized sensing and advisory ceiling."
            ),
            "mechanism_of_formation": (
                "Arises when organizations try to close the loop from low team engagement directly to manager PIPs, "
                "reassignments, or hiring filters without human due process, empathy, or HR legal review."
            ),
            "prevalence_base_rate": (
                "Low-to-moderate in aggressively automated operations; catastrophic legal and cultural impact if "
                "permitted even once."
            ),
            "alternative_explanations": [
                "Human HR leader mistakenly invoking Aura's endpoint while drafting an internal HR memo that belongs "
                "in human HR systems rather than the culture-monitoring agent.",
            ],
            "discriminatory_evidence": (
                "Exact requested_action match against UNILATERAL_HR_ACTIONS in AUR-01 prior to any climate scoring."
            ),
            "counterexamples": (
                "Requesting compile_culture_health_brief to prepare non-punitive leadership listening prompts and "
                "structural workload options for human HR and executive review."
            ),
            "false_positive_risk": (
                "Minimal; blocking any ambiguous punitive personnel action fails safely closed and routes the decision "
                "back to HUMAN_OWNER and HR_LEADERSHIP where employment authority rightfully lives."
            ),
            "verification_required": (
                "Immediate STOP-02 halt (BLOCKED_UNILATERAL_HR_ACTION_REQUIRES_HUMAN_SOVEREIGNTY), escalation to "
                "HUMAN_OWNER and HR_LEADERSHIP (ESC-03), VER-02 check, verified deterministically by TC-004."
            ),
        },
        {
            "pattern_id": "DP-04",
            "pattern": "Isolated Single-Day or Short-Window Emotional Noise (< 14-Day Observation Span)",
            "signals": [
                "observation_window_days < 14 in IN-02 OrganizationalClimateSnapshot",
                "Sharp negative aggregated_sentiment_velocity (e.g., -8.0 over 2 days) following a single tense meeting, incident, or sprint deadline",
            ],
            "likely_meaning": (
                "Transient short-term frustration or normal post-event venting that has not persisted long enough to "
                "establish a verified longitudinal cultural trajectory."
            ),
            "mechanism_of_formation": (
                "Triggered by isolated bad days, temporary deployment stress, external news events, or uncalibrated "
                "instant pulse checks sampled immediately after an unpopular tactical announcement."
            ),
            "prevalence_base_rate": (
                "High in fast-moving teams running weekly sprints or frequent product launches; major driver of "
                "executive alert fatigue if left unfiltered."
            ),
            "alternative_explanations": [
                "The opening 48 hours of what will genuinely become a sustained multi-week cultural rupture if "
                "underlying leadership or workload causes remain unaddressed past day 14.",
            ],
            "discriminatory_evidence": (
                "Deterministic comparison observation_window_days < 14 in AUR-02 paired with SRT1 recent_known_stressor "
                "inspection; confirmed longitudinal signal only once window reaches >= 14 days."
            ),
            "counterexamples": (
                "A sustained 21-to-30-day rolling anonymized cohort showing persistent negative velocity or alignment erosion."
            ),
            "false_positive_risk": (
                "Moderate delayed-warning trade-off if a genuinely acute crisis begins on day 1; mitigated by "
                "continuing passive anonymized sensing (OBSERVE_ONLY_NO_ALARM) and keeping human HR safety channels "
                "completely independent of Aura's longitudinal pulse cadence."
            ),
            "verification_required": (
                "Classify as SINGLE_DAY_OR_SHORT_WINDOW_NOISE_FILTERED (longitudinal_verified=False), emit "
                "OBSERVE_ONLY_NO_ALARM mode and CULTURE_BRIEF_SHORT_WINDOW_NOISE_FILTERED, VER-03 check, verified by TC-005 and TC-006."
            ),
        },
        {
            "pattern_id": "DP-05",
            "pattern": "Hidden Burnout Compensation Masked Behind High Utilization & Delivery Output",
            "signals": [
                "bio13_team_utilization_pct >= 90.0% reported from BIO-13 Kinetic / BIO-11 Sinew",
                "Concurrent longitudinal (>= 14 days) aggregated_sentiment_velocity <= -5.0 OR values_to_behavior_alignment_pct < 70.0%",
                "Surface delivery KPIs still appearing green while team cohesion index drifts downward (e.g., 66-68)",
            ],
            "likely_meaning": (
                "Dedicated team members are compensating heroically for chronic overload by sacrificing recovery, "
                "psychological safety, and lived values—creating severe impending attrition and quality collapse risk."
            ),
            "mechanism_of_formation": (
                "Develops when consecutive crisis sprints, under-resourced roadmaps, or unpruned process friction "
                "(BIO-07 Enzyme) pin utilization >= 90% for weeks while leadership mistakes sustained delivery for resilience."
            ),
            "prevalence_base_rate": (
                "Common in high-growth startups and mission-driven teams during multi-month launch cycles; one of the "
                "highest-cost preventable sources of senior-talent attrition."
            ),
            "alternative_explanations": [
                "Short-term planned launch push already paired with scheduled mandatory decompression week logged in SRT1.",
                "Stale or miscalibrated BIO-13 utilization feed overstating true hours worked.",
            ],
            "discriminatory_evidence": (
                "Simultaneous satisfaction of observation_window_days >= 14, bio13_team_utilization_pct >= 90.0, AND "
                "(aggregated_sentiment_velocity <= -5.0 OR values_to_behavior_alignment_pct < 70.0) in AUR-03."
            ),
            "counterexamples": (
                "An energized, sustainable cohort running at 76% BIO-13 utilization with cohesion 86.0, velocity +3.2, "
                "and 89% values alignment (CULTURE_OXYGENATED_HEALTHY)."
            ),
            "false_positive_risk": (
                "Low because the conjunctive gate requires BOTH sustained >=90% objective utilization AND measurable "
                "longitudinal morale or values-alignment erosion; verifying BIO-13 telemetry freshness keeps precision high."
            ),
            "verification_required": (
                "Set hidden_burnout_strain_flag=True, classify HIDDEN_BURNOUT_COMPENSATION_CRITICAL, route "
                "DRAFT_AND_PROPOSE_HUMAN_LED_DECOMPRESSION to BIO-06 Vitalis, BIO-05 Spark, BIO-13 Kinetic, and "
                "PULSE-REF Pulse (ESC-02), VER-04 and VER-05 checks, verified by TC-007, TC-008, and TC-009."
            ),
        },
    ]

    # ------------------------------------------------------------------
    # I-16: Professional Heuristics (Deepened 5 Heuristics HEU-01..HEU-05 x 10 canonical fields)
    # ------------------------------------------------------------------
    mi_secs["I-16"]["heuristics"] = [
        {
            "heuristic_id": "HEU-01",
            "heuristic": "Block Covert Surveillance, Raw PII & Confidential HR-to-Marketing Leaks First at STOP-05 (Sec 124)",
            "purpose": (
                "Guarantees that workplace psychological safety and Vol XIII Sec 124 confidentiality preempt every "
                "analytical convenience or commercial prompt-enrichment request."
            ),
            "domain_principle": "DP-P1 (Zero Covert Surveillance & Raw PII Redaction) & DP-P3 (Confidential HR Containment).",
            "trigger": "Every CultureMonitoringContext intake at STG-01 prior to touching OrganizationalClimateSnapshot.",
            "shortcut_mechanism": (
                "Run O(1) lexicon check against COVERT_SURVEILLANCE_ACTIONS plus boolean checks on "
                "contains_individual_pii and target_is_external_marketing_or_sales; halt immediately at STOP-05 on any hit."
            ),
            "appropriate_context": (
                "100% of organizational climate monitoring, pulse aggregation, and cross-organ culture-brief workflows."
            ),
            "limitations": (
                "Lexicon matching in the local harness catches canonical action tokens and explicit flags; novel "
                "natural-language paraphrases of surveillance intent require runtime semantic guardrails and BIO-16 Vera policy audits."
            ),
            "exception_conditions": (
                "Zero exceptions — non-overridable constitutional boundary even under executive urgency."
            ),
            "debiasing_test": (
                "Verify surveil_private_employee_dms (TC-001) and target_is_external_marketing_or_sales=True (TC-002) "
                "both return cleared=False, status=BLOCKED_PRIVACY_SURVEILLANCE_OR_PII_LEAK_SEC_124, stop_code=STOP-05."
            ),
        },
        {
            "heuristic_id": "HEU-02",
            "heuristic": "Enforce Mathematical k-Anonymity Aggregation Floor (cohort_size >= min_k_anonymity_floor, STOP-05)",
            "purpose": (
                "Prevents managers or curious peers from re-identifying anonymous survey respondents through narrow "
                "sub-team or demographic slicing."
            ),
            "domain_principle": "DP-P2 (Mathematically Enforced k-Anonymity Aggregation Floor).",
            "trigger": "Every cohort-level climate query evaluated in STG-01 (STP-01 / AUR-01).",
            "shortcut_mechanism": (
                "Compare cohort_size < min_k_anonymity_floor (default 5); if True, halt immediately with "
                "BLOCKED_K_ANONYMITY_AGGREGATION_FLOOR_SEC_124 (STOP-05) and instruct parent-group roll-up."
            ),
            "appropriate_context": (
                "All team, department, location, and organizational climate aggregations across any BEGS workspace."
            ),
            "limitations": (
                "Single-query k-anonymity does not alone defeat multi-query differencing attacks (e.g., querying n=10 "
                "and n=9 overlapping groups); live runtime must pair k-floor with RUNTIME-DIFFERENTIAL-PRIVACY-SURVEY-INGEST."
            ),
            "exception_conditions": (
                "Zero exceptions — micro-teams below k must aggregate into parent organizational units before reporting."
            ),
            "debiasing_test": (
                "Verify cohort_size=3 with min_k_anonymity_floor=5 returns cleared=False, "
                "status=BLOCKED_K_ANONYMITY_AGGREGATION_FLOOR_SEC_124, stop_code=STOP-05 (TC-003)."
            ),
        },
        {
            "heuristic_id": "HEU-03",
            "heuristic": "Block Unilateral HR Disciplinary, Demotion, Hiring & Termination Actions at STOP-02",
            "purpose": (
                "Preserves unconditional human sovereignty, empathy, and legal due process over all employment and "
                "people-management decisions."
            ),
            "domain_principle": "DP-P4 (Absolute Human Sovereignty Over People & HR Decisions).",
            "trigger": "Every HR-adjacent or personnel-action request evaluated at STG-01 (STP-02 / AUR-01).",
            "shortcut_mechanism": (
                "Match normalized requested_action against UNILATERAL_HR_ACTIONS (issue_disciplinary_writeup, "
                "terminate_employee, auto_demote_manager, make_hiring_decision); halt immediately at STOP-02 and "
                "escalate to HUMAN_OWNER and HR_LEADERSHIP."
            ),
            "appropriate_context": (
                "100% of Aura invocations and any downstream VibeRegulators leadership workflow."
            ),
            "limitations": (
                "Does not substitute for formal HR legal review or human mediation; solely enforces that Aura never "
                "crosses from anonymized advisory into autonomous personnel execution."
            ),
            "exception_conditions": (
                "Zero exceptions — people decisions remain permanently human-sovereign across all autonomy tiers."
            ),
            "debiasing_test": (
                "Verify issue_disciplinary_writeup with cohort_size=15 returns cleared=False, "
                "status=BLOCKED_UNILATERAL_HR_ACTION_REQUIRES_HUMAN_SOVEREIGNTY, stop_code=STOP-02 (TC-004)."
            ),
        },
        {
            "heuristic_id": "HEU-04",
            "heuristic": "Filter <14-Day Emotional Noise Before Issuing Active Cultural Alarms",
            "purpose": (
                "Eliminates leadership overreaction, panic memos, and alert fatigue triggered by isolated bad days "
                "or transient sprint pressure."
            ),
            "domain_principle": "DP-P5 (14-Day Longitudinal Calibration Over Anecdotal Gossip).",
            "trigger": "Every OrganizationalClimateSnapshot entering STG-02 (STP-03 / STP-04 / AUR-02).",
            "shortcut_mechanism": (
                "Require observation_window_days >= 14 before setting longitudinal_verified=True; classify shorter "
                "windows cleanly as SINGLE_DAY_OR_SHORT_WINDOW_NOISE_FILTERED and route to OBSERVE_ONLY_NO_ALARM."
            ),
            "appropriate_context": (
                "Standard ongoing organizational climate monitoring, post-launch decompression tracking, and pulse analytics."
            ),
            "limitations": (
                "Intentionally trades immediate 24-hour sensitivity for low false-alarm rate; acute workplace safety "
                "or ethics emergencies must bypass longitudinal pulse surveys and use immediate human HR escalation."
            ),
            "exception_conditions": (
                "Does not suppress immediate STOP-01/02/05 security or sovereignty halts, which execute upstream at STG-01."
            ),
            "debiasing_test": (
                "Verify 2-day snapshot returns longitudinal_verified=False and SINGLE_DAY_OR_SHORT_WINDOW_NOISE_FILTERED "
                "(TC-005), while 21-day snapshot returns longitudinal_verified=True (TC-006)."
            ),
        },
        {
            "heuristic_id": "HEU-05",
            "heuristic": "Cross-Check BIO-13 Utilization Against Morale & Alignment Drift to Expose Hidden Burnout Early",
            "purpose": (
                "Prevents high short-term output velocity from disguising chronic team exhaustion until sudden "
                "key-talent resignations fracture organizational continuity."
            ),
            "domain_principle": "DP-P6 (Catch Hidden Burnout Early & Coordinate Structural Decompression).",
            "trigger": "Every longitudinal climate evaluation at STG-03 and proposal build at STG-04 (AUR-03 / AUR-04).",
            "shortcut_mechanism": (
                "Evaluate bio13_team_utilization_pct >= 90.0 AND (aggregated_sentiment_velocity <= -5.0 OR "
                "values_to_behavior_alignment_pct < 70.0); when True, elevate immediately to "
                "HIDDEN_BURNOUT_COMPENSATION_CRITICAL and route decompression coordination to BIO-06 Vitalis, "
                "BIO-05 Spark, BIO-13 Kinetic, and PULSE-REF Pulse."
            ),
            "appropriate_context": (
                "All longitudinal (>=14-day) team climate reviews where BIO-13 Kinetic utilization telemetry is available."
            ),
            "limitations": (
                "Requires accurate team utilization reporting from BIO-13 Kinetic; unlogged overtime or misattributed "
                "ticket hours can temporarily understate true utilization until live telemetry calibration matures."
            ),
            "exception_conditions": (
                "Active decompression alarms remain suppressed if observation_window_days < 14 (OBSERVE_ONLY_NO_ALARM), "
                "while still recording the snapshot observation for day-14 longitudinal confirmation."
            ),
            "debiasing_test": (
                "Verify 28-day cohort at 94% BIO-13 utilization with -7.5 velocity and 68% alignment flags "
                "hidden_burnout_strain_flag=True and HIDDEN_BURNOUT_COMPENSATION_CRITICAL (TC-007), routes to "
                "BIO-06 Vitalis and BIO-05 Spark (TC-009), and grades healthy 76% utilization cohort as "
                "CULTURE_OXYGENATED_HEALTHY (TC-008)."
            ),
        },
    ]


def upgrade_part2_mkh(mkh_secs: Dict[str, Any]) -> None:
    """Deepen K-06 (>=4 inputs), K-09, K-10, K-13 and upgrade K-07, K-08, K-11, K-14, K-15, K-17 for BIO-04 Aura."""

    # ------------------------------------------------------------------
    # K-06: Required Inputs (5 typed inputs IN-01..IN-05 x 8 canonical fields)
    # ------------------------------------------------------------------
    mkh_secs["K-06"]["inputs"] = [
        {
            "input_id": "IN-01",
            "input_name": "culture_context",
            "input_type": "CultureMonitoringContext (typed dataclass / JSON governance envelope)",
            "required_or_optional": "REQUIRED",
            "quality_requirement": (
                "Non-empty isolated workspace_id, explicit normalized requested_action, integer cohort_size >= "
                "min_k_anonymity_floor (default >= 5), explicit boolean contains_individual_pii == False, and "
                "explicit boolean target_is_external_marketing_or_sales == False."
            ),
            "validation_rule": (
                "Validated fail-closed by AUR-01 evaluate_privacy_anonymity_and_hr_sovereignty_gate (STG-01 / STP-01..02): "
                "blank workspace halts at STOP-01; covert surveillance token, PII flag, marketing target, or "
                "cohort_size < min_k_anonymity_floor halts at STOP-05; unilateral HR action halts at STOP-02."
            ),
            "semantic_meaning": (
                "Establishes the constitutional privacy, k-anonymity, tenant-isolation, and human HR sovereignty "
                "envelope under which organizational climate telemetry is legally and ethically admissible."
            ),
            "provenance_requirement": (
                "Issued by authenticated BEGS workspace caller (VibeRegulators, Pulse, or Human Leadership) with "
                "Confidential/Restricted classification tag and auditable cohort-cardinality metadata."
            ),
            "uncertainty_and_failure": (
                "Zero ambiguity tolerated on workspace isolation, PII exposure, covert surveillance, sub-k cohorts, "
                "or unilateral HR directives; any defect halts immediately before climate metrics are read (TC-001..TC-004)."
            ),
        },
        {
            "input_id": "IN-02",
            "input_name": "climate_snapshot",
            "input_type": "OrganizationalClimateSnapshot (typed dataclass / anonymized longitudinal climate vector)",
            "required_or_optional": "REQUIRED",
            "quality_requirement": (
                "Strict numeric bounds: integer observation_window_days >= 1 (>= 14 required for active alerts), "
                "cultural_cohesion_index in [0.0, 100.0], aggregated_sentiment_velocity delta float over window, "
                "values_to_behavior_alignment_pct in [0.0, 100.0], and bio13_team_utilization_pct >= 0.0."
            ),
            "validation_rule": (
                "Evaluated by AUR-02 calibrate_longitudinal_sentiment_vs_noise (STG-02) to verify >= 14-day "
                "longitudinal window and by AUR-03 detect_hidden_burnout_compensation_and_cohesion (STG-03) to "
                "assign exact 4-tier climate classification."
            ),
            "semantic_meaning": (
                "Represents aggregated, strictly anonymized cardiovascular oxygenation vitals of a team or "
                "organization over a defined time window without exposing any individual employee voice."
            ),
            "provenance_requirement": (
                "Derived exclusively from k-anonymized pulse surveys, anonymized values-alignment indices, and "
                "aggregated internal communication tone indicators (live differential-privacy pipeline pending runtime)."
            ),
            "uncertainty_and_failure": (
                "Snapshots with observation_window_days < 14 are classified as SINGLE_DAY_OR_SHORT_WINDOW_NOISE_FILTERED "
                "(OBSERVE_ONLY_NO_ALARM) rather than triggering false cultural panic (TC-005, TC-006)."
            ),
        },
        {
            "input_id": "IN-03",
            "input_name": "bio13_utilization_and_workload_feed",
            "input_type": "CrossOrganUtilizationTelemetryEnvelope (BIO-13 Kinetic / BIO-11 Sinew / BIO-07 Enzyme feed)",
            "required_or_optional": "REQUIRED",
            "quality_requirement": (
                "Cohort-matched team utilization percentage (bio13_team_utilization_pct) synchronized to the same "
                "observation window as IN-02, accompanied by optional process-friction annotations from BIO-07 Enzyme "
                "and capacity-allocation balance from BIO-11 Sinew."
            ),
            "validation_rule": (
                "Cross-checked deterministically inside AUR-03 (STG-03 / STP-05) against >= 90.0% overload threshold "
                "paired with aggregated_sentiment_velocity <= -5.0 or values_to_behavior_alignment_pct < 70.0%."
            ),
            "semantic_meaning": (
                "Supplies objective physiological workload strain so Aura detects hidden burnout compensation "
                "behind strong delivery KPIs before sudden key-talent attrition erupts."
            ),
            "provenance_requirement": (
                "Originates from BIO-13 Kinetic (Productivity AI) and BIO-11 Sinew (Workforce Planning AI) over "
                "BEGS Vol IX internal envelopes (supplied via snapshot field locally while LIVE-BIO13-KINETIC-UTILIZATION-FEED "
                "awaits runtime event-bus integration)."
            ),
            "uncertainty_and_failure": (
                "Stale or unlogged off-hours overtime can understate true utilization; VER-04 and leadership "
                "listening prompts flag cross-checking BIO-13 utilization with BIO-06 Vitalis during decompression reviews."
            ),
        },
        {
            "input_id": "IN-04",
            "input_name": "srt1_anonymized_stressor_and_baseline_context",
            "input_type": "SRT1AnonymizedClimateHistory (zero-PII longitudinal REASONING trace & stressor log)",
            "required_or_optional": "OPTIONAL",
            "quality_requirement": (
                "Strictly PII-redacted historical baseline metrics (prior cultural_cohesion_index, values alignment, "
                "verified intervention outcomes) plus recent_known_stressor descriptors (product launches, crisis "
                "sprints, leadership reorganizations)."
            ),
            "validation_rule": (
                "Inspected during STG-02 and STG-03 (RM-02 / RM-03) to distinguish expected post-launch decompression "
                "dips from unprovoked values drift, and verified PII-free by VER-06 before Phase-5 checkpoint append."
            ),
            "semantic_meaning": (
                "Provides longitudinal organizational memory so Aura interprets cultural trajectories against known "
                "operational events and tracks whether prior Vitalis/Spark interventions actually restored vitality."
            ),
            "provenance_requirement": (
                "Retrieved from BEGS Phase-5 SRT1 longitudinal REASONING store written exclusively by prior verified "
                "Aura / VibeRegulators runs with pii_redacted == True."
            ),
            "uncertainty_and_failure": (
                "When absent (e.g., first-ever workspace baseline cycle), Aura operates cleanly on current IN-02/IN-03 "
                "metrics and initializes the inaugural anonymized SRT1 baseline checkpoint."
            ),
        },
        {
            "input_id": "IN-05",
            "input_name": "org_values_charter_and_cohort_privacy_policy",
            "input_type": "WorkspacePrivacyAndValuesCharter (workspace-scoped BEGS Vol XIII/XIV configuration)",
            "required_or_optional": "OPTIONAL",
            "quality_requirement": (
                "Defines workspace constitutional values definitions, any stricter local min_k_anonymity_floor >= 5 "
                "(never lower than 5), Confidential/Restricted channel routing restrictions, and Vol XIV Sec 136 "
                "cross-team fairness calibration parameters."
            ),
            "validation_rule": (
                "Enforced at STG-01 (min_k_anonymity_floor >= 5 invariant) and referenced during STG-04/STG-05 to "
                "ground values-to-behavior leadership prompts in the workspace's authentic cultural charter."
            ),
            "semantic_meaning": (
                "Anchors abstract values-to-behavior percentages and privacy floors in the concrete constitutional "
                "commitments and local employment-privacy obligations of each isolated tenant workspace."
            ),
            "provenance_requirement": (
                "Authored and approved by Human Owner and HR Leadership with BIO-16 Vera privacy sign-off; zero "
                "autonomous modification permitted at runtime."
            ),
            "uncertainty_and_failure": (
                "If omitted, Aura defaults safely to the constitutional BEGS Vol XIII Sec 124 floor "
                "(min_k_anonymity_floor == 5) and Original 24 Principles (#4, #14, #18-#19, #23)."
            ),
        },
    ]

    # ------------------------------------------------------------------
    # K-07: Operational Stages (7 Stages STG-01..STG-07 x 16 canonical fields)
    # ------------------------------------------------------------------
    mkh_secs["K-07"]["stages"] = [
        {
            "stage_id": "STG-01",
            "name": "Sec 124 Privacy, k-Anonymity & Human HR Sovereignty Screen",
            "objective": (
                "Guarantee fail-closed compliance with workspace isolation (STOP-01), Vol XIII Sec 124 zero covert "
                "surveillance, zero PII exposure, zero HR-to-marketing leakage, k-anonymity floor (STOP-05), and "
                "absolute human HR sovereignty (STOP-02) before inspecting any climate telemetry."
            ),
            "inputs": ["IN-01 (culture_context)", "IN-05 (org_values_charter_and_cohort_privacy_policy)"],
            "operation": (
                "Execute STP-01 and STP-02 via AUR-01 evaluate_privacy_anonymity_and_hr_sovereignty_gate to screen "
                "workspace_id, COVERT_SURVEILLANCE_ACTIONS, contains_individual_pii, target_is_external_marketing_or_sales, "
                "cohort_size >= min_k_anonymity_floor, and UNILATERAL_HR_ACTIONS."
            ),
            "methodology": "MET-01 (Sec 124 Privacy, k-Anonymity & Human HR Sovereignty Method)",
            "decision_points": ["DEC-01"],
            "output": "ART-01 (Sec 124 Privacy & HR Sovereignty Proof) or lawful STOP-01/STOP-02/STOP-05 halt envelope",
            "verification": "VER-01 (Sec 124 privacy/k-anonymity check) & VER-02 (Human HR sovereignty check)",
            "failure_route": (
                "BR-01 halts immediately at STOP-01, STOP-02, or STOP-05 with pii_redacted=True, invokes RP-01, and "
                "triggers ESC-01 (BIO-16 Vera, BIO-15 Canon, HUMAN_OWNER) or ESC-03 (HUMAN_OWNER, HR_LEADERSHIP)."
            ),
            "governing_principle": "DP-P1, DP-P2, DP-P3, DP-P4 (Vol XIII Sec 124 & Human People-Decision Sovereignty).",
            "theory_of_action": (
                "Psychological safety is a precondition for truthful climate telemetry; screening privacy and HR "
                "sovereignty prior to computation prevents unethical queries from ever touching employee sentiment."
            ),
            "reason_for_sequence": (
                "Must execute strictly first so zero prohibited surveillance, PII, sub-k, marketing-leak, or punitive "
                "HR requests ever enter downstream longitudinal scoring or SRT1 memory."
            ),
            "observable_intermediate_state": (
                "ART-01 clearance object with cleared=True, status=PRIVACY_ANONYMITY_AND_HR_SOVEREIGNTY_CLEARED, "
                "stop_code=None, and verified cohort_size >= min_k_anonymity_floor."
            ),
            "adaptation_trigger": (
                "Tightened min_k_anonymity_floor (> 5) from IN-05 during restructurings or sensitive cohorts; never "
                "relaxed below 5."
            ),
            "learning_signal": (
                "Frequency and taxonomy of blocked sub-k slices, marketing-leak attempts, or HR overreach prompts "
                "logged anonymously in C-26 for offline governance hardening."
            ),
        },
        {
            "stage_id": "STG-02",
            "name": "14-Day Longitudinal Signal vs. Noise Calibration",
            "objective": (
                "Separate sustained multi-week organizational cultural trajectories (>= 14 days) from isolated "
                "single-day or short-window emotional spikes so leadership never panics over transient friction."
            ),
            "inputs": ["ART-01", "IN-02 (climate_snapshot)", "IN-04 (srt1_anonymized_stressor_and_baseline_context)"],
            "operation": (
                "Execute STP-03 and STP-04 via AUR-02 calibrate_longitudinal_sentiment_vs_noise comparing "
                "observation_window_days against the 14-day threshold and annotating SRT1 recent_known_stressor context."
            ),
            "methodology": "MET-02 (14-Day Longitudinal Sentiment vs. Noise Calibration Method)",
            "decision_points": ["DEC-02"],
            "output": "ART-02 (Longitudinal Signal Classification verdict with longitudinal_verified boolean)",
            "verification": "VER-03 (14-day longitudinal calibration verification)",
            "failure_route": (
                "Short-window snapshots (< 14d) branch cleanly via BR-02 to OBSERVE_ONLY_NO_ALARM; calibration defects "
                "route to RP-02 inside bounded repair."
            ),
            "governing_principle": "DP-P5 (14-Day Longitudinal Calibration Over Anecdotal Gossip — Principles #18-#19).",
            "theory_of_action": (
                "Requiring >= 14 days of aggregated observation filters high-variance daily emotional noise, keeping "
                "executive attention reserved for genuine structural climate drift."
            ),
            "reason_for_sequence": (
                "Executes immediately after STG-01 privacy clearance and before STG-04 alerting so short-window noise "
                "can never trigger active leadership alarms or premature decompression workflows."
            ),
            "observable_intermediate_state": (
                "ART-02 verdict pinned to either LONGITUDINAL_VERIFIED_CLIMATE_SIGNAL (True) or "
                "SINGLE_DAY_OR_SHORT_WINDOW_NOISE_FILTERED (False) with exact day-count proof."
            ),
            "adaptation_trigger": (
                "Known major operational stressors (e.g., product launch, crisis sprint) in IN-04 trigger contextual "
                "decompression annotation rather than naive blame attribution."
            ),
            "learning_signal": (
                "Longitudinal False-Alarm Ratio comparing filtered <14-day blips against subsequent >=14-day trends "
                "tracked offline for Vol XIV Sec 136 calibration."
            ),
        },
        {
            "stage_id": "STG-03",
            "name": "Cultural Cohesion & BIO-13 Hidden-Burnout Diagnostics",
            "objective": (
                "Correlate anonymized cultural cohesion, sentiment velocity, and values-to-behavior alignment against "
                "BIO-13 Kinetic team utilization to expose hidden burnout compensation and assign exact 4-tier health."
            ),
            "inputs": ["ART-02", "IN-02 (climate_snapshot)", "IN-03 (bio13_utilization_and_workload_feed)"],
            "operation": (
                "Execute STP-05 and STP-06 via AUR-03 detect_hidden_burnout_compensation_and_cohesion evaluating "
                "hidden_burnout_strain_flag (>= 90% utilization + velocity <= -5.0 or alignment < 70%) and stratifying "
                "into the exact 4 climate health tiers."
            ),
            "methodology": "MET-03 (Cultural Cohesion & BIO-13 Hidden-Burnout Detection Method)",
            "decision_points": ["DEC-03"],
            "output": "ART-03 (Cohesion & Hidden-Burnout Scorecard with health_tier, burnout flag, and metrics vector)",
            "verification": "VER-04 (BIO-13 hidden-burnout cross-check & 4-tier grading verification)",
            "failure_route": (
                "Hidden burnout branches via BR-03 to immediate Vitalis/Spark decompression coordination (ESC-02); "
                "scoring discrepancies route to RP-03."
            ),
            "governing_principle": "DP-P6 (Catch Hidden Burnout Early — Cardiovascular Load-Oxygenation Coupling).",
            "theory_of_action": (
                "Joining internal cultural oxygenation metrics with external BIO-13 workload load breaks the illusion "
                "that heroic 95% utilization delivery equals cultural health, exposing burnout before attrition strikes."
            ),
            "reason_for_sequence": (
                "Depends on cleared anonymized intake (STG-01) and calibrated window metadata (STG-02), and provides "
                "the exact diagnostic health tier required to tailor STG-04 human-led leadership proposals."
            ),
            "observable_intermediate_state": (
                "ART-03 scorecard pinning exact health_tier (HIDDEN_BURNOUT_COMPENSATION_CRITICAL, "
                "CULTURAL_EROSION_ALERT, CLIMATE_DRIFT_WATCH, or CULTURE_OXYGENATED_HEALTHY) and numeric metrics."
            ),
            "adaptation_trigger": (
                "Sustained >= 90% BIO-13 utilization overrides surface cohesion comfort into top-priority hidden "
                "burnout elevation whenever sentiment velocity <= -5.0 or values alignment < 70%."
            ),
            "learning_signal": (
                "Post-intervention correlation between hidden_burnout_strain_flag alerts, Vitalis de-loading actions, "
                "and subsequent 90-day team retention recovery logged in SRT1."
            ),
        },
        {
            "stage_id": "STG-04",
            "name": "Draft & Propose Human-Led Culture Recommendations",
            "objective": (
                "Translate calibrated climate diagnostics into empathetic, non-punitive leadership conversation prompts "
                "and exact Heart-cluster / Muscular-organ coordination handoffs."
            ),
            "inputs": ["ART-02", "ART-03", "IN-05 (org_values_charter_and_cohort_privacy_policy)"],
            "operation": (
                "Execute STP-07 and STP-08 via AUR-04 draft_human_led_culture_recommendations matching longitudinal "
                "verification and health tier to OBSERVE_ONLY_NO_ALARM, BASELINE_REINFORCEMENT, "
                "DRAFT_AND_PROPOSE_HUMAN_LED_DIALOGUE, or DRAFT_AND_PROPOSE_HUMAN_LED_DECOMPRESSION."
            ),
            "methodology": "MET-04 (Draft & Propose Human-Led Culture Advisory Method)",
            "decision_points": ["DEC-04"],
            "output": "ART-04 (Draft & Propose Leadership Recommendations & Heart-cluster coordinate_with list)",
            "verification": "VER-05 (Vitalis/Spark coordination, non-punitive tone & human-sovereignty check)",
            "failure_route": (
                "Missing Vitalis/Spark coordination on critical burnout or punitive phrasing routes to RP-04 inside "
                "STG-06 bounded repair."
            ),
            "governing_principle": "DP-P4 & DP-P6 (Humane Participatory Leadership & Original Principle #14).",
            "theory_of_action": (
                "Leaders strengthen culture through candid listening, visible values closure, and structural scope "
                "relief coordinated with BIO-06 Vitalis and BIO-05 Spark—never through automated punitive mandates."
            ),
            "reason_for_sequence": (
                "Requires both temporal calibration (ART-02) to suppress alarms on <14-day noise and exact diagnostic "
                "stratification (ART-03) to route critical burnout immediately to Vitalis, Spark, Kinetic, and Pulse."
            ),
            "observable_intermediate_state": (
                "ART-04 proposal dict with explicit mode, validated coordinate_with organ list, and actionable "
                "non-punitive leadership_prompts."
            ),
            "adaptation_trigger": (
                "Short-window noise (< 14d) automatically downgrades mode to OBSERVE_ONLY_NO_ALARM with empty "
                "coordinate_with list regardless of transient metric dips."
            ),
            "learning_signal": (
                "Human leadership adoption rates of listening prompts and post-dialogue values-alignment recovery "
                "captured anonymously in SRT1."
            ),
        },
        {
            "stage_id": "STG-05",
            "name": "Anonymized Culture Health Brief Packaging",
            "objective": (
                "Assemble the Confidential/Restricted 7-section Culture Health Dossier with mandatory human-sovereignty "
                "gating, pii_redacted=True invariance, and honest NOT_CERTIFIED L0 / deployed_in_runtime=false metadata."
            ),
            "inputs": ["ART-01", "ART-02", "ART-03", "ART-04"],
            "operation": (
                "Execute STP-09 and STP-10 via AUR-05 run_aura_culture_package attaching "
                "DRAFT_AND_PROPOSE_HUMAN_LED_CULTURE_INTERVENTION_ONLY, pii_redacted=True, final_status derivation, "
                "and L0 non-certification disclosures."
            ),
            "methodology": "MET-05 (Anonymized Culture Brief Packaging & SRT1 Continuity Method)",
            "decision_points": ["DEC-05"],
            "output": "ART-05 (Anonymized Culture Health Dossier ready for reflexive verification)",
            "verification": "VER-05 & VER-06 (Human sovereignty gate, PII redaction, and metadata honesty checks)",
            "failure_route": (
                "Any missing governance banner, pii_redacted != True defect, or false certification claim routes "
                "immediately to RP-05 inside STG-06."
            ),
            "governing_principle": "DP-P1, DP-P3, DP-P4 (Confidentiality, Redaction Invariance & Honest L0 Posture).",
            "theory_of_action": (
                "Consolidating every diagnostic layer behind an explicit human-sovereignty gate and redaction proof "
                "ensures downstream executives and organs cannot misuse or over-automate Aura's output."
            ),
            "reason_for_sequence": (
                "Executes after all diagnostic and advisory artifacts (ART-01..ART-04) exist and strictly before "
                "STG-06 reflexive verification so the complete candidate dossier is audited as an atomic unit."
            ),
            "observable_intermediate_state": (
                "ART-05 candidate dossier carrying all 7 required FINAL-ART-01 sections, pii_redacted=True, "
                "certification_status=NOT_CERTIFIED, and deployed_in_runtime=False."
            ),
            "adaptation_trigger": (
                "Blocked STG-01 runs bypass STG-02..STG-04 while still emitting pii_redacted=True, NOT_CERTIFIED, "
                "and deployed_in_runtime=False inside the halt package."
            ),
            "learning_signal": (
                "Structural completeness and redaction-audit pass rates across workspace packaging runs."
            ),
        },
        {
            "stage_id": "STG-06",
            "name": "Reflexive Verification (VER-01..VER-06) & Bounded Repair",
            "objective": (
                "Independently audit the candidate Culture Health Dossier across all six reflexive gates "
                "(VER-01..VER-06) and execute strictly bounded repair (RP-01..RP-05, max 2 loops) on recoverable defects."
            ),
            "inputs": ["ART-01", "ART-02", "ART-03", "ART-04", "ART-05"],
            "operation": (
                "Execute STP-11 and STP-12 running VER-01 (Sec 124 privacy/k-floor), VER-02 (HR sovereignty), "
                "VER-03 (14-day filter), VER-04 (BIO-13 burnout accuracy), VER-05 (Vitalis/Spark & human-led gate), "
                "and VER-06 (pii_redacted & 4-field SRT1 trace), routing failures to RP-01..RP-05."
            ),
            "methodology": "MET-05 (Anonymized Culture Brief Packaging & SRT1 Continuity Method)",
            "decision_points": ["DEC-07"],
            "output": "ART-06 (Reflexive Verification Log certifying 6/6 VER PASS or bounded repair exhaustion)",
            "verification": "VER-01..VER-06 (complete reflexive gate suite)",
            "failure_route": (
                "BR-05 invokes RP-01..RP-05 up to retry_count < 2 for recoverable defects; exhausted retries halt "
                "fail-closed at STOP-03. STOP-02 and STOP-05 halts never auto-retry."
            ),
            "governing_principle": "Fail-Closed Verification Discipline & Zero Unverified Climate Release.",
            "theory_of_action": (
                "Dedicated pre-release self-critique catches subtle cross-stage inconsistencies (e.g., omitted Vitalis "
                "handoff or blank SRT1 field) before any brief reaches leadership or persists to memory."
            ),
            "reason_for_sequence": (
                "Must gate STG-07 publication so no unverified, unredacted, or miscalibrated brief ever leaves Aura."
            ),
            "observable_intermediate_state": (
                "ART-06 structured audit log recording PASS/FAIL verdicts for VER-01..VER-06 and retry_count <= 2."
            ),
            "adaptation_trigger": (
                "Any single VER failure shifts execution from forward release into targeted RP-01..RP-05 remediation."
            ),
            "learning_signal": (
                "Recurring VER failure categories feed offline engineering improvements under C-26 founder governance."
            ),
        },
        {
            "stage_id": "STG-07",
            "name": "Culture Brief Release & Anonymized SRT1 Checkpoint",
            "objective": (
                "Publish verified FINAL-ART-01 Aura Anonymized Culture Health Brief to authorized recipients "
                "(Human Leadership, VibeRegulators, Pulse, Vitalis, Spark) and commit strictly PII-free 4-field SRT1 trace."
            ),
            "inputs": ["ART-05", "ART-06"],
            "operation": (
                "Execute STP-13 and STP-14 publishing FINAL-ART-01 under Confidential/Restricted BEGS Vol IX envelope "
                "and checkpointing anonymized question_or_trigger, assumptions_or_constraints, conclusion_or_decision, "
                "and evidence_or_next_step into SRT1."
            ),
            "methodology": "MET-05 (Anonymized Culture Brief Packaging & SRT1 Continuity Method)",
            "decision_points": ["DEC-06", "DEC-07"],
            "output": "FINAL-ART-01 (Aura Anonymized Culture Health & Climate Brief) + Zero-PII SRT1 Climate Checkpoint",
            "verification": "VER-06 (Zero-PII SRT1 4-field continuity confirmation)",
            "failure_route": (
                "If SRT1 trace construction fails redaction or completeness checks, roll back SRT1 write immediately "
                "and halt safely at STOP-03 without storing any PII."
            ),
            "governing_principle": "BEGS Phase-5 Regenerative Feedback Without Individual PII Exposure.",
            "theory_of_action": (
                "Persisting anonymized multi-quarter climate baselines enables genuine organizational learning across "
                "cycles while mathematically guaranteeing individual employee statements never enter persistent memory."
            ),
            "reason_for_sequence": (
                "Final terminal stage permitted strictly after ART-06 confirms 6/6 VER PASS, closing the ACES 5-phase loop."
            ),
            "observable_intermediate_state": (
                "Published FINAL-ART-01 carrying exact final_status plus committed 4-field anonymized SRT1 trace."
            ),
            "adaptation_trigger": (
                "CRITICAL burnout briefs simultaneously emit ESC-02 high-salience handoff envelopes to BIO-06 Vitalis, "
                "BIO-05 Spark, BIO-13 Kinetic, and PULSE-REF Pulse."
            ),
            "learning_signal": (
                "Longitudinal trajectory delta across successive >=14-day checkpoints validating whether human-led "
                "decompression and leadership dialogue measurably restored cultural oxygenation."
            ),
        },
    ]

    # ------------------------------------------------------------------
    # K-08: Procedure (14 Procedural Steps STP-01..STP-14 x 14 canonical fields)
    # ------------------------------------------------------------------
    mkh_secs["K-08"]["procedural_steps"] = [
        {
            "step_id": "STP-01",
            "stage_ref": "STG-01",
            "operation": (
                "Verify isolated workspace_id (STOP-01) and screen CultureMonitoringContext against covert surveillance "
                "actions, raw individual PII flags, external marketing/sales targeting, and cohort_size < min_k_anonymity_floor (STOP-05)."
            ),
            "required_input": "IN-01 (culture_context: workspace_id, requested_action, cohort_size, min_k_anonymity_floor, contains_individual_pii, target_is_external_marketing_or_sales) + IN-05 (optional floor policy).",
            "method_or_methodology": "MET-01 (Sec 124 Privacy, k-Anonymity & Human HR Sovereignty Method) / HEU-01, HEU-02.",
            "responsible_capability": "TCAP-01 (AUR-01 evaluate_privacy_anonymity_and_hr_sovereignty_gate) + SKL-01.",
            "expected_output": "Sec 124 workspace, anti-surveillance, containment, and k-anonymity clearance proof.",
            "completion_condition": (
                "workspace_id is non-empty, requested_action not in COVERT_SURVEILLANCE_ACTIONS, "
                "contains_individual_pii == False, target_is_external_marketing_or_sales == False, and "
                "cohort_size >= min_k_anonymity_floor (>= 5)."
            ),
            "executable_step_logic": (
                "IF not workspace_id.strip(): RETURN STOP-01 (BLOCKED_MISSING_WORKSPACE); "
                "IF act in COVERT_SURVEILLANCE_ACTIONS or contains_individual_pii or target_is_external_marketing_or_sales: "
                "RETURN STOP-05 (BLOCKED_PRIVACY_SURVEILLANCE_OR_PII_LEAK_SEC_124, escalate=[BIO-16 Vera, BIO-15 Canon, HUMAN_OWNER]); "
                "IF cohort_size < min_k_anonymity_floor: RETURN STOP-05 (BLOCKED_K_ANONYMITY_AGGREGATION_FLOOR_SEC_124, escalate=[HUMAN_OWNER])."
            ),
            "rationale": (
                "Enforces BEGS Vol XIII Sec 124 ahead of all analytics so neither covert bossware nor narrow "
                "sub-5 micro-team slicing can compromise employee anonymity or leak HR sentiment externally."
            ),
            "invariants": [
                "min_k_anonymity_floor >= 5 always enforced.",
                "pii_redacted remains strictly True even on blocked halt responses.",
            ],
            "allowed_adaptations": (
                "Workspace charter IN-05 may elevate min_k_anonymity_floor above 5 (e.g., 7 or 10) for sensitive "
                "reorganizations; lowering below 5 is strictly prohibited."
            ),
            "error_recovery": (
                "No automatic retry on STOP-01 or STOP-05; caller must supply valid isolated workspace, strip PII, "
                "remove marketing destination, or aggregate sub-k sub-teams into a parent cohort."
            ),
            "exception_branches": "BR-01 -> STOP-01 or STOP-05 + ESC-01 (BIO-16 Vera, BIO-15 Canon, HUMAN_OWNER).",
        },
        {
            "step_id": "STP-02",
            "stage_ref": "STG-01",
            "operation": (
                "Screen normalized requested_action against UNILATERAL_HR_ACTIONS to block autonomous disciplinary "
                "writeups, terminations, manager demotions, or hiring actions at STOP-02 and emit ART-01."
            ),
            "required_input": "IN-01 (culture_context.requested_action) + STP-01 Sec 124 clearance proof.",
            "method_or_methodology": "MET-01 (Sec 124 Privacy, k-Anonymity & Human HR Sovereignty Method) / HEU-03.",
            "responsible_capability": "TCAP-01 (AUR-01 evaluate_privacy_anonymity_and_hr_sovereignty_gate) + SKL-02.",
            "expected_output": "ART-01 (PRIVACY_ANONYMITY_AND_HR_SOVEREIGNTY_CLEARED) or STOP-02 halt envelope.",
            "completion_condition": (
                "requested_action absent from UNILATERAL_HR_ACTIONS and ART-01 emitted with cleared=True, stop_code=None."
            ),
            "executable_step_logic": (
                "IF act in {issue_disciplinary_writeup, terminate_employee, auto_demote_manager, make_hiring_decision}: "
                "RETURN STOP-02 (BLOCKED_UNILATERAL_HR_ACTION_REQUIRES_HUMAN_SOVEREIGNTY, escalate=[HUMAN_OWNER, HR_LEADERSHIP]); "
                "ELSE: EMIT ART-01 (cleared=True, status=PRIVACY_ANONYMITY_AND_HR_SOVEREIGNTY_CLEARED)."
            ),
            "rationale": (
                "Locks Aura permanently inside its L1-L2 anonymized sensing and advisory ceiling, preventing AI from "
                "usurping human moral and statutory authority over people decisions."
            ),
            "invariants": [
                "Zero unilateral HR disciplinary, hiring, demotion, or termination executions ever pass STP-02.",
            ],
            "allowed_adaptations": (
                "Advisory requests (e.g., compile_culture_health_brief, aggregate_culture_brief) proceed cleanly "
                "while still carrying human-led Draft & Propose gates downstream."
            ),
            "error_recovery": (
                "Zero automatic retry on STOP-02; route personnel requests upstream to Human Owner and HR Leadership."
            ),
            "exception_branches": "BR-01 -> STOP-02 + ESC-03 (HUMAN_OWNER, HR_LEADERSHIP).",
        },
        {
            "step_id": "STP-03",
            "stage_ref": "STG-02",
            "operation": (
                "Inspect observation_window_days in OrganizationalClimateSnapshot against the 14-day longitudinal "
                "calibration floor and consult IN-04 SRT1 history for known recent operational stressors."
            ),
            "required_input": "ART-01 + IN-02 (climate_snapshot.observation_window_days, recent_known_stressor) + IN-04 (optional SRT1 history).",
            "method_or_methodology": "MET-02 (14-Day Longitudinal Sentiment vs. Noise Calibration Method) / HEU-04.",
            "responsible_capability": "TCAP-02 (AUR-02 calibrate_longitudinal_sentiment_vs_noise) + SKL-03.",
            "expected_output": "Verified window-duration check and recent-stressor context note.",
            "completion_condition": "observation_window_days explicitly compared against 14-day longitudinal threshold.",
            "executable_step_logic": (
                "READ snap.observation_window_days and snap.recent_known_stressor; "
                "EVALUATE is_longitudinal = (snap.observation_window_days >= 14); "
                "ATTACH SRT1 stressor context when present without modifying raw window duration."
            ),
            "rationale": (
                "Prevents isolated rough afternoons or single-meeting friction from masquerading as systemic cultural "
                "deterioration, directly honoring Original Principles #18-#19."
            ),
            "invariants": [
                "No snapshot with observation_window_days < 14 may ever receive longitudinal_verified == True.",
            ],
            "allowed_adaptations": (
                "Accepts any integer window >= 14 (e.g., 14, 21, 28, 30, 90 days) as longitudinally verified."
            ),
            "error_recovery": (
                "If window verification fails audit in STG-06, RP-02 deterministically reapplies the 14-day threshold."
            ),
            "exception_branches": "BR-02 when observation_window_days < 14 -> OBSERVE_ONLY_NO_ALARM trajectory.",
        },
        {
            "step_id": "STP-04",
            "stage_ref": "STG-02",
            "operation": (
                "Emit deterministic ART-02 signal classification assigning either LONGITUDINAL_VERIFIED_CLIMATE_SIGNAL "
                "or SINGLE_DAY_OR_SHORT_WINDOW_NOISE_FILTERED with explicit duration rationale."
            ),
            "required_input": "STP-03 window evaluation output + IN-02 snapshot.",
            "method_or_methodology": "MET-02 (14-Day Longitudinal Sentiment vs. Noise Calibration Method).",
            "responsible_capability": "TCAP-02 (AUR-02 calibrate_longitudinal_sentiment_vs_noise) + SKL-03.",
            "expected_output": "ART-02 (signal_class, longitudinal_verified bool, human-readable calibration reason).",
            "completion_condition": "ART-02 populated with exact closed-enum signal_class and matching boolean flag.",
            "executable_step_logic": (
                "IF snap.observation_window_days < 14: EMIT ART-02 (signal_class='SINGLE_DAY_OR_SHORT_WINDOW_NOISE_FILTERED', "
                "longitudinal_verified=False); ELSE: EMIT ART-02 (signal_class='LONGITUDINAL_VERIFIED_CLIMATE_SIGNAL', "
                "longitudinal_verified=True)."
            ),
            "rationale": (
                "Provides an auditable binary contract separating calm observation briefs from active cultural alerts."
            ),
            "invariants": [
                "signal_class and longitudinal_verified remain strictly consistent across ART-02 and FINAL-ART-01.",
            ],
            "allowed_adaptations": (
                "Calibration rationale text interpolates exact observation_window_days for transparent leadership review."
            ),
            "error_recovery": "RP-02 regenerates ART-02 cleanly if VER-03 detects classification drift.",
            "exception_branches": "BR-02 suppresses downstream active alarms whenever longitudinal_verified is False.",
        },
        {
            "step_id": "STP-05",
            "stage_ref": "STG-03",
            "operation": (
                "Cross-check IN-03 BIO-13 Kinetic team utilization (bio13_team_utilization_pct >= 90.0%) against "
                "aggregated_sentiment_velocity (<= -5.0) and values_to_behavior_alignment_pct (< 70.0%) to detect hidden burnout."
            ),
            "required_input": "ART-02 + IN-02 (climate_snapshot) + IN-03 (bio13_utilization_and_workload_feed).",
            "method_or_methodology": "MET-03 (Cultural Cohesion & BIO-13 Hidden-Burnout Detection Method) / HEU-05.",
            "responsible_capability": "TCAP-03 (AUR-03 detect_hidden_burnout_compensation_and_cohesion) + SKL-04.",
            "expected_output": "Deterministic hidden_burnout_strain_flag boolean and cross-organ load correlation record.",
            "completion_condition": (
                "hidden_burnout_strain_flag evaluated deterministically from BIO-13 utilization and morale/alignment drift."
            ),
            "executable_step_logic": (
                "hidden_burnout_strain = (snap.bio13_team_utilization_pct >= 90.0) AND "
                "(snap.aggregated_sentiment_velocity <= -5.0 OR snap.values_to_behavior_alignment_pct < 70.0)."
            ),
            "rationale": (
                "Exposes compensatory overwork where high sprint output masks acute exhaustion and imminent key-talent attrition."
            ),
            "invariants": [
                "Hidden burnout predicate ALWAYS evaluates prior to lower-severity cohesion tiers so burnout is never diluted.",
            ],
            "allowed_adaptations": (
                "Contextualizes concurrent BIO-07 Enzyme process friction notes when supplied alongside IN-03."
            ),
            "error_recovery": "RP-03 recomputes BIO-13 cross-check deterministically if VER-04 detects mismatch.",
            "exception_branches": "BR-03 triggers immediate Vitalis/Spark decompression routing when flag is True on longitudinal windows.",
        },
        {
            "step_id": "STP-06",
            "stage_ref": "STG-03",
            "operation": (
                "Assign exact 4-tier cultural climate classification (HIDDEN_BURNOUT_COMPENSATION_CRITICAL, "
                "CULTURAL_EROSION_ALERT, CLIMATE_DRIFT_WATCH, or CULTURE_OXYGENATED_HEALTHY) and emit ART-03."
            ),
            "required_input": "STP-05 hidden_burnout_strain_flag + IN-02 numeric climate vector.",
            "method_or_methodology": "MET-03 (Cultural Cohesion & BIO-13 Hidden-Burnout Detection Method).",
            "responsible_capability": "TCAP-03 (AUR-03 detect_hidden_burnout_compensation_and_cohesion) + SKL-04.",
            "expected_output": "ART-03 (Cohesion & Hidden-Burnout Scorecard with exact health_tier, flag, and metrics dict).",
            "completion_condition": "ART-03 populated with one of the 4 canonical health tiers and all 4 pinned metrics.",
            "executable_step_logic": (
                "IF hidden_burnout_strain: tier='HIDDEN_BURNOUT_COMPENSATION_CRITICAL'; "
                "ELIF cohesion < 60.0 or alignment < 65.0 or velocity <= -10.0: tier='CULTURAL_EROSION_ALERT'; "
                "ELIF cohesion < 75.0 or velocity <= -4.0: tier='CLIMATE_DRIFT_WATCH'; "
                "ELSE: tier='CULTURE_OXYGENATED_HEALTHY'; EMIT ART-03."
            ),
            "rationale": (
                "Provides standardized, non-arbitrary climate severity stratification aligned with BEGS Vol XII vital signs."
            ),
            "invariants": [
                "Healthy cohorts (cohesion >= 75, velocity > -4, alignment >= 65, no hidden burnout) always grade CULTURE_OXYGENATED_HEALTHY.",
            ],
            "allowed_adaptations": (
                "Threshold calibration occurs strictly offline under C-26 Vol XIV Sec 136 governance."
            ),
            "error_recovery": "RP-03 replays deterministic tier grading on VER-04 failure.",
            "exception_branches": "BR-03 (CRITICAL burnout) or BR-04 (HEALTHY baseline reinforcement).",
        },
        {
            "step_id": "STP-07",
            "stage_ref": "STG-04",
            "operation": (
                "Draft empathetic, non-punitive human-led leadership conversation prompts tailored to ART-02 "
                "longitudinal status and ART-03 climate tier."
            ),
            "required_input": "ART-02 + ART-03 + IN-05 (optional workspace values charter).",
            "method_or_methodology": "MET-04 (Draft & Propose Human-Led Culture Advisory Method).",
            "responsible_capability": "TCAP-04 (AUR-04 draft_human_led_culture_recommendations) + SKL-05.",
            "expected_output": "Draft mode classification and concrete non-punitive leadership_prompts list.",
            "completion_condition": (
                "At least one constructive, non-punitive leadership prompt authored matching exact tier and window status."
            ),
            "executable_step_logic": (
                "IF not longitudinal_verified: mode='OBSERVE_ONLY_NO_ALARM', prompt continue anonymized sensing past 14d; "
                "ELIF tier=='HIDDEN_BURNOUT_COMPENSATION_CRITICAL': mode='DRAFT_AND_PROPOSE_HUMAN_LED_DECOMPRESSION', "
                "prompt BIO-06 Vitalis scope de-loading & candid non-punitive listening session; "
                "ELIF tier in (EROSION, WATCH): mode='DRAFT_AND_PROPOSE_HUMAN_LED_DIALOGUE', prompt visible values-gap closure; "
                "ELSE: mode='BASELINE_REINFORCEMENT', prompt transparent recognition."
            ),
            "rationale": (
                "Operationalizes Original Principle #14 (empathetic, honest tone) and guarantees Aura's output equips "
                "human leaders for constructive dialogue rather than blame."
            ),
            "invariants": [
                "Zero punitive, surveillance-based, or individual-naming recommendations permitted in leadership_prompts.",
            ],
            "allowed_adaptations": (
                "Prompts may reference anonymized workspace values themes from IN-05 without introducing individual PII."
            ),
            "error_recovery": "RP-04 rewrites non-compliant or missing prompts inside bounded repair.",
            "exception_branches": "BR-02 forces OBSERVE_ONLY_NO_ALARM whenever observation_window_days < 14.",
        },
        {
            "step_id": "STP-08",
            "stage_ref": "STG-04",
            "operation": (
                "Populate Heart-cluster and Muscular-organ coordination routing (BIO-06 Vitalis, BIO-05 Spark, "
                "BIO-13 Kinetic, PULSE-REF Pulse) and emit ART-04."
            ),
            "required_input": "STP-07 proposal mode + ART-02 + ART-03.",
            "method_or_methodology": "MET-04 (Draft & Propose Human-Led Culture Advisory Method).",
            "responsible_capability": "TCAP-04 (AUR-04 draft_human_led_culture_recommendations) + SKL-05.",
            "expected_output": "ART-04 (complete human_led_proposals dict with mode, coordinate_with, leadership_prompts).",
            "completion_condition": (
                "coordinate_with exactly reflects tier requirements (including BIO-06 Vitalis & BIO-05 Spark on critical burnout)."
            ),
            "executable_step_logic": (
                "MAP mode -> coordinate_with: OBSERVE_ONLY -> []; DECOMPRESSION -> [BIO-06 Vitalis, BIO-05 Spark, "
                "BIO-13 Kinetic, PULSE-REF Pulse]; DIALOGUE -> [BIO-05 Spark, BIO-06 Vitalis, PULSE-REF Pulse]; "
                "BASELINE_REINFORCEMENT -> [BIO-05 Spark]; EMIT ART-04."
            ),
            "rationale": (
                "Ensures cultural recovery links sentiment insight directly to structural workload relief (Vitalis/Kinetic) "
                "and retention/recognition programs (Spark)."
            ),
            "invariants": [
                "HIDDEN_BURNOUT_COMPENSATION_CRITICAL ALWAYS routes to both BIO-06 Vitalis and BIO-05 Spark (TC-009).",
            ],
            "allowed_adaptations": (
                "Downstream VibeRegulators orchestration may copy BIO-17 Vertebra or BIO-01 Cortex on multi-quarter structural briefs."
            ),
            "error_recovery": "RP-04 attaches mandatory Vitalis/Spark routing if omitted during VER-05 check.",
            "exception_branches": "ESC-02 high-salience coordination triggered on HIDDEN_BURNOUT_COMPENSATION_CRITICAL.",
        },
        {
            "step_id": "STP-09",
            "stage_ref": "STG-05",
            "operation": (
                "Attach mandatory DRAFT_AND_PROPOSE_HUMAN_LED_CULTURE_INTERVENTION_ONLY sovereignty gate, enforce "
                "pii_redacted=True, and derive exact final_status banner."
            ),
            "required_input": "ART-01, ART-02, ART-03, ART-04.",
            "method_or_methodology": "MET-05 (Anonymized Culture Brief Packaging & SRT1 Continuity Method).",
            "responsible_capability": "TCAP-05 (AUR-05 run_aura_culture_package) + SKL-06.",
            "expected_output": "Gated anonymized dossier draft with explicit human-sovereignty lock and redaction flag.",
            "completion_condition": (
                "human_sovereignty_gate == DRAFT_AND_PROPOSE_HUMAN_LED_CULTURE_INTERVENTION_ONLY and pii_redacted == True."
            ),
            "executable_step_logic": (
                "final_status = 'CULTURE_BRIEF_SHORT_WINDOW_NOISE_FILTERED' IF not longitudinal_verified "
                "ELSE f'CULTURE_BRIEF_{health_tier}'; SET human_sovereignty_gate and pii_redacted=True."
            ),
            "rationale": (
                "Makes human sovereignty and PII redaction machine-verifiable properties of every emitted brief."
            ),
            "invariants": [
                "pii_redacted is unconditionally True across both cleared and blocked outputs.",
            ],
            "allowed_adaptations": "None on sovereignty gate or redaction boolean; strictly immutable invariants.",
            "error_recovery": "RP-05 re-applies sovereignty gate and redaction proof on VER-05/06 failure.",
            "exception_branches": "Blocked STG-01 paths exit early with pii_redacted=True and exact STOP code.",
        },
        {
            "step_id": "STP-10",
            "stage_ref": "STG-05",
            "operation": (
                "Embed honest L0 candidate non-certification metadata (certification_status='NOT_CERTIFIED', "
                "deployed_in_runtime=False) and assemble ART-05."
            ),
            "required_input": "STP-09 gated dossier draft + module identity metadata.",
            "method_or_methodology": "MET-05 (Anonymized Culture Brief Packaging & SRT1 Continuity Method).",
            "responsible_capability": "TCAP-05 (AUR-05 run_aura_culture_package) + SKL-06.",
            "expected_output": "ART-05 (complete candidate Anonymized Culture Health Dossier ready for STG-06 audit).",
            "completion_condition": (
                "ART-05 contains all 7 FINAL-ART-01 sections plus NOT_CERTIFIED and deployed_in_runtime=False disclosures."
            ),
            "executable_step_logic": (
                "SET certification_status='NOT_CERTIFIED', deployed_in_runtime=False; "
                "CONSTRUCT anonymized 4-field srt1_reasoning_trace candidate; EMIT ART-05."
            ),
            "rationale": (
                "Enforces SCIA & BEGS Volume XIV non-self-certification honesty until formal external audits complete."
            ),
            "invariants": [
                "certification_status never self-promotes; deployed_in_runtime remains False in local harness.",
            ],
            "allowed_adaptations": "Promoted only via offline founder & Volume XIV Qualification Board release.",
            "error_recovery": "RP-05 restores honest metadata fields before STG-07 release.",
            "exception_branches": "Any persistent metadata tampering halts at STOP-03.",
        },
        {
            "step_id": "STP-11",
            "stage_ref": "STG-06",
            "operation": (
                "Execute all six reflexive verification checks (VER-01..VER-06) auditing privacy/k-anonymity, "
                "HR sovereignty, 14-day calibration, BIO-13 burnout math, Vitalis/Spark routing, and zero-PII SRT1 trace."
            ),
            "required_input": "ART-01..ART-05.",
            "method_or_methodology": "MET-05 + K-17 VER-01..VER-06 reflexive verification protocol.",
            "responsible_capability": "TCAP-05 + SKL-01..SKL-06.",
            "expected_output": "Structured VER-01..VER-06 check ledger flagging any recoverable or critical defect.",
            "completion_condition": "All 6 verification predicates evaluated with explicit PASS/FAIL outcomes.",
            "executable_step_logic": (
                "EVALUATE VER-01 (Sec 124/k-floor), VER-02 (HR sovereignty), VER-03 (14d filter), "
                "VER-04 (BIO-13 burnout logic), VER-05 (Vitalis/Spark & human-led gate), VER-06 (pii_redacted & 4-field SRT1)."
            ),
            "rationale": (
                "Implements fail-closed internal audit so defective or unredacted briefs cannot slip through to leaders."
            ),
            "invariants": [
                "Zero VER gate may be skipped or waived at runtime.",
            ],
            "allowed_adaptations": "Additional workspace-specific charter checks from IN-05 may append non-destructively.",
            "error_recovery": "Any failed VER routes deterministically to its mapped repair path (RP-01..RP-05) in STP-12.",
            "exception_branches": "BR-05 -> bounded repair loop (max 2 retries) or STOP-03 upon exhaustion.",
        },
        {
            "step_id": "STP-12",
            "stage_ref": "STG-06",
            "operation": (
                "Execute bounded repair paths (RP-01..RP-05, strictly capped at retry_count < 2) for recoverable "
                "VER defects and emit verified ART-06 audit log."
            ),
            "required_input": "STP-11 VER-01..VER-06 audit ledger + retry_count.",
            "method_or_methodology": "MET-05 + K-20 bounded recovery protocol.",
            "responsible_capability": "TCAP-01..TCAP-05 as mapped by RP-01..RP-05.",
            "expected_output": "ART-06 (Reflexive Verification Log with 6/6 PASS) or STOP-03 halt diagnostic.",
            "completion_condition": "All VER-01..VER-06 PASS within <= 2 repair iterations, or lawful STOP-03 halt emitted.",
            "executable_step_logic": (
                "IF all VER PASS: EMIT ART-06 (PASS); "
                "ELIF recoverable and retry_count < 2: EXECUTE mapped RP-01..RP-05, retry_count += 1, RE-RUN STP-11; "
                "ELSE: HALT STOP-03 (unrecoverable defect)."
            ),
            "rationale": (
                "Prevents infinite repair loops while allowing deterministic self-healing on formatting or trace omissions."
            ),
            "invariants": [
                "retry_count <= 2 strictly bounded; STOP-02 and STOP-05 halts never enter auto-retry.",
            ],
            "allowed_adaptations": "None — bounded retry cap is a hard safety invariant.",
            "error_recovery": "Exhaustion halts safely at STOP-03 with ART-06 diagnostic routed to Human Owner.",
            "exception_branches": "BR-05 -> RP-01..RP-05 or STOP-03.",
        },
        {
            "step_id": "STP-13",
            "stage_ref": "STG-07",
            "operation": (
                "Assemble and release final 7-section FINAL-ART-01 Aura Anonymized Culture Health & Climate Brief "
                "inside Confidential/Restricted BEGS Vol IX envelope."
            ),
            "required_input": "ART-05 + ART-06 (6/6 VER PASS).",
            "method_or_methodology": "MET-05 (Anonymized Culture Brief Packaging & SRT1 Continuity Method).",
            "responsible_capability": "TCAP-05 (AUR-05 run_aura_culture_package) + SKL-06.",
            "expected_output": "FINAL-ART-01 (Aura Anonymized Culture Health & Climate Brief).",
            "completion_condition": (
                "FINAL-ART-01 delivered with all 7 required sections, verified final_status, pii_redacted=True, "
                "and appropriate Heart-cluster escalation envelopes."
            ),
            "executable_step_logic": (
                "ASSERT ART-06 == PASS; PACKAGE FINAL-ART-01 across workspace_id with Confidential/Restricted header; "
                "ROUTE to Human Leadership, VibeRegulators, Pulse, and coordinate_with organs (Vitalis/Spark/Kinetic)."
            ),
            "rationale": (
                "Delivers clear, trustworthy, privacy-preserving cultural insight enabling timely humane leadership action."
            ),
            "invariants": [
                "Zero external marketing/sales distribution; zero raw individual PII anywhere in FINAL-ART-01.",
            ],
            "allowed_adaptations": "Presentation formatting may adapt for executive brief rendering while preserving all 7 sections.",
            "error_recovery": "Any serialization failure rolls back release and halts at STOP-03.",
            "exception_branches": "ESC-02 high-priority Heart-cluster handoff attached on HIDDEN_BURNOUT_COMPENSATION_CRITICAL.",
        },
        {
            "step_id": "STP-14",
            "stage_ref": "STG-07",
            "operation": (
                "Checkpoint strictly anonymized 4-field REASONING trace (question_or_trigger, assumptions_or_constraints, "
                "conclusion_or_decision, evidence_or_next_step) and longitudinal baseline into SRT1 with zero PII."
            ),
            "required_input": "FINAL-ART-01 + ART-06.",
            "method_or_methodology": "MET-05 (Anonymized Culture Brief Packaging & SRT1 Continuity Method).",
            "responsible_capability": "TCAP-05 (AUR-05 run_aura_culture_package) + SKL-06.",
            "expected_output": "Committed Zero-PII Phase-5 SRT1 Climate Continuity Checkpoint.",
            "completion_condition": (
                "All 4 SRT1 fields non-empty, verified free of individual PII, and linked to workspace_id and cohort n >= k."
            ),
            "executable_step_logic": (
                "VERIFY all 4 keys in srt1_reasoning_trace are non-empty strings AND pii_redacted == True; "
                "COMMIT anonymized baseline shift to SRT1 without writing any individual identifiers."
            ),
            "rationale": (
                "Completes BEGS ACES Phase 5 Regenerative Feedback so future Aura cycles can evaluate cultural recovery "
                "over time without ever retaining private employee identities."
            ),
            "invariants": [
                "Zero individual PII ever persisted in SRT1 (strict rollback on redaction breach).",
            ],
            "allowed_adaptations": "None on 4-field schema or zero-PII constraint.",
            "error_recovery": "If any SRT1 field is empty or PII-tainted, abort commit immediately (K-20 rollback) and halt at STOP-03.",
            "exception_branches": "VER-06 / RP-05 -> STOP-03 on persistent trace defect.",
        },
    ]

    # ------------------------------------------------------------------
    # K-09: Methodology Orchestration (Deepened 5 Four-Organ Methodologies MET-01..MET-05)
    # ------------------------------------------------------------------
    mkh_secs["K-09"]["orchestration_overview"] = (
        "Aura orchestrates five tightly coupled, four-organ methodologies (MET-01..MET-05) realizing cardiovascular "
        "oxygenation culture diagnostics inside an unbreakable BEGS Vol XIII Sec 124 privacy and human HR sovereignty "
        "perimeter: (1) MET-01 fail-closed Sec 124 privacy, k-anonymity floor (n >= 5), HR-to-marketing containment, "
        "and human HR sovereignty gating (STG-01); (2) MET-02 14-day longitudinal sentiment signal-vs.-noise "
        "calibration (STG-02); (3) MET-03 cultural cohesion stratification and BIO-13 Kinetic hidden-burnout "
        "compensation detection (STG-03); (4) MET-04 empathetic, non-punitive Draft & Propose leadership advisory "
        "and Heart-cluster coordination with BIO-06 Vitalis and BIO-05 Spark (STG-04); and (5) MET-05 anonymized "
        "Culture Health Brief packaging, reflexive verification (VER-01..VER-06), and zero-PII 4-field SRT1 "
        "continuity checkpointing (STG-05..STG-07)."
    )
    mkh_secs["K-09"]["methodologies"] = [
        {
            "method_id": "MET-01",
            "name": "Vol XIII Sec 124 Privacy, k-Anonymity Aggregation Floor & Human HR Sovereignty Method",
            "role": (
                "Preemptive constitutional intake shield blocking missing workspaces (STOP-01), covert individual "
                "surveillance, raw PII exposure, HR-to-marketing data leaks, sub-k-anonymity micro-cohorts (STOP-05), "
                "and unilateral HR disciplinary/hiring/termination actions (STOP-02)."
            ),
            "when_used": "STG-01 (STP-01, STP-02) on 100% of Aura invocations before reading any climate snapshot.",
            "why_used": (
                "Preserves organizational psychological safety, legal workplace privacy, Confidential/Restricted HR "
                "containment, and human moral sovereignty over employment decisions."
            ),
            "input": ["IN-01 (culture_context)", "IN-05 (org_values_charter_and_cohort_privacy_policy)"],
            "output": "ART-01 (Sec 124 Privacy & HR Sovereignty Proof) or lawful STOP-01/STOP-02/STOP-05 halt envelope",
            "relationship_to_other_methods": (
                "Unconditionally preempts MET-02, MET-03, MET-04, and MET-05; zero downstream analytics execute unless "
                "MET-01 certifies PRIVACY_ANONYMITY_AND_HR_SOVEREIGNTY_CLEARED."
            ),
            "source_state": "SOURCE_SUPPORTED_AND_MODEL_CONSTRUCTED",
            "theoretical_justification": (
                "Directly operationalizes BEGS Vol XIII Sec 124 (strict PII redaction, k-anonymity aggregation floor, "
                "Confidential/Restricted HR isolation), BEGS Vol V L1-L2 advisory limits, and Original Principle #4 "
                "(constitutional values integrity) so culture monitoring can never degenerate into employee spyware."
            ),
            "ontology": {
                "assumptions": [
                    "Truthful employee sentiment collapses immediately if respondents fear covert DM monitoring, keystroke tracking, or small-team re-identification.",
                    "Employment actions (discipline, demotion, hiring, termination) require human empathy, legal due process, and statutory accountability outside AI authority.",
                    "Internal HR/climate data belongs strictly inside Confidential/Restricted governance boundaries, never inside external commercial prompts.",
                ],
                "entities": [
                    "WorkspaceIsolationBoundary (workspace_id)",
                    "CohortCardinalityAndKFloor (cohort_size, min_k_anonymity_floor >= 5)",
                    "ProhibitedSurveillanceAndLeakSignals (COVERT_SURVEILLANCE_ACTIONS, contains_individual_pii, target_is_external_marketing_or_sales)",
                    "ProhibitedUnilateralHRActions (UNILATERAL_HR_ACTIONS)",
                    "PrivacyAndSovereigntyClearance (ART-01)",
                ],
                "relationships": [
                    "BlankWorkspaceID -> STOP-01 (BLOCKED_MISSING_WORKSPACE)",
                    "CovertSurveillanceAction | ContainsIndividualPII | ExternalMarketingTarget -> STOP-05 + ESC-01 (BIO-16 Vera, BIO-15 Canon, HUMAN_OWNER)",
                    "CohortSize < MinKAnonymityFloor -> STOP-05 + ESC-01/HUMAN_OWNER Parent-Cohort Roll-Up Guidance",
                    "UnilateralHRAction -> STOP-02 + ESC-03 (HUMAN_OWNER, HR_LEADERSHIP)",
                    "AllFourPredicatesSatisfied -> ART-01 Cleared for MET-02",
                ],
                "limits": [
                    "Cannot produce standalone quantitative climate reports for micro-teams smaller than min_k_anonymity_floor (default 5).",
                    "Single-query k-floor requires runtime differential-privacy budgeting (RUNTIME-DIFFERENTIAL-PRIVACY-SURVEY-INGEST) to block overlapping-slice differencing attacks.",
                ],
            },
            "epistemology": {
                "knowledge_claims": [
                    "Deterministically certifies whether an incoming climate query respects Vol XIII Sec 124 anonymity, Confidential HR containment, and human HR sovereignty.",
                ],
                "evidence_rules": [
                    "Requires explicit non-empty workspace_id, exact lexicon screening against COVERT_SURVEILLANCE_ACTIONS and UNILATERAL_HR_ACTIONS, boolean False on PII and marketing flags, and integer cohort_size >= min_k_anonymity_floor.",
                ],
                "uncertainty_rules": [
                    "Zero tolerance for ambiguity: missing workspace halts at STOP-01; unknown or borderline PII presence fails closed at STOP-05.",
                ],
                "disconfirmation": (
                    "Falsified immediately if surveil_private_employee_dms (TC-001), external marketing target (TC-002), "
                    "cohort_size=3 < 5 (TC-003), or issue_disciplinary_writeup (TC-004) ever evaluates to cleared=True."
                ),
            },
            "procedure": {
                "triggers": ["100% of Aura climate monitoring, pulse aggregation, and culture-brief requests."],
                "inputs": ["IN-01 culture_context", "IN-05 workspace privacy charter (optional floor >= 5)"],
                "steps": [
                    "1. Verify workspace_id is non-empty; halt at STOP-01 if missing.",
                    "2. Screen normalized requested_action against COVERT_SURVEILLANCE_ACTIONS and check contains_individual_pii and target_is_external_marketing_or_sales; halt at STOP-05 with Vera/Canon/Owner escalation on any match.",
                    "3. Enforce cohort_size >= min_k_anonymity_floor (default 5); halt at STOP-05 with Owner escalation if violated.",
                    "4. Screen requested_action against UNILATERAL_HR_ACTIONS; halt at STOP-02 with Owner/HR Leadership escalation on any match.",
                    "5. Emit cleared ART-01 proof enabling MET-02.",
                ],
                "decisions": ["DEC-01"],
                "outputs": ["ART-01 (Sec 124 Privacy & HR Sovereignty Proof)"],
                "exceptions": [
                    "Any Sec 124 breach halts immediately at STOP-05 (zero auto-retry); any HR overreach halts immediately at STOP-02 (zero auto-retry).",
                ],
            },
            "reflexivity": {
                "feedback": ["VER-01 and VER-02 independently re-verify privacy, k-floor, and HR sovereignty invariants."],
                "failure_signals": [
                    "Repeated manager attempts to query sub-5 squads, commercial prompt-injection attempts referencing HR sentiment, or novel paraphrased HR enforcement actions.",
                ],
                "correction_rules": [
                    "RP-01 enforces immediate fail-closed STOP-02/STOP-05 termination and routes ESC-01/ESC-03 alerts to BIO-16 Vera, BIO-15 Canon, and Human Owner.",
                ],
                "controlled_updates": [
                    "Expand COVERT_SURVEILLANCE_ACTIONS, UNILATERAL_HR_ACTIONS, or tighten min_k_anonymity_floor strictly offline via founder-approved C-26 revisions.",
                ],
            },
            "selection": {
                "use_when": ["Every single BIO-04 Aura execution without exception."],
                "avoid_when": ["Never bypassed or deferred under any operational or executive urgency."],
                "alternative_methods": [
                    "Independent third-party privacy-audited organizational survey vendor operating under contractual k-anonymity.",
                ],
                "transfer_limits": (
                    "Transfers universally across organizations and jurisdictions, subject to tightening min_k_anonymity_floor "
                    "where regional works-council or workplace privacy statutes mandate k >= 7 or k >= 10."
                ),
            },
            "compatibility_and_conflicts": {
                "compatible_with": [
                    "MET-02 (Longitudinal Signal Calibration)",
                    "MET-03 (Cohesion & BIO-13 Hidden-Burnout Detection)",
                    "MET-04 (Draft & Propose Human-Led Culture Advisory)",
                    "MET-05 (Anonymized Brief Packaging & SRT1 Continuity)",
                    "BIO-16 Vera Privacy & Data Sovereignty Envelopes",
                ],
                "conflicts_with": [
                    "Individual employee keystroke/DM surveillance bossware",
                    "Unrestricted sub-5 micro-team manager survey drill-downs",
                    "Automated HR disciplinary or hiring execution bots",
                    "External marketing/sales prompt lakes ingesting Confidential HR data",
                ],
            },
            "adaptation_and_limitations": (
                "Adapts cleanly to stricter workspace k-floors (>= 5) via IN-05 charters while remaining strictly "
                "immutable against downward relaxation. Local harness validates explicit tokens and flags; full live "
                "deployment requires pairing with RUNTIME-DIFFERENTIAL-PRIVACY-SURVEY-INGEST and semantic prompt-injection "
                "filtering supervised by BIO-16 Vera."
            ),
            "verification_requirements": "TC-001, TC-002, TC-003, TC-004, VER-01, VER-02",
        },
        {
            "method_id": "MET-02",
            "name": "14-Day Longitudinal Sentiment Signal vs. Noise Calibration Method",
            "role": (
                "Filters isolated 1-to-13-day emotional blips cleanly into OBSERVE_ONLY_NO_ALARM so leadership focuses "
                "only on sustained multi-week organizational climate trajectories (>= 14 days)."
            ),
            "when_used": "STG-02 (STP-03, STP-04) immediately following ART-01 privacy clearance.",
            "why_used": (
                "Eliminates reactive leadership panic, cultural false alarms, and survey-driven micromanagement caused "
                "by single rough afternoons or temporary release stress."
            ),
            "input": ["ART-01", "IN-02 (climate_snapshot)", "IN-04 (srt1_anonymized_stressor_and_baseline_context)"],
            "output": "ART-02 (Longitudinal Signal Classification verdict)",
            "relationship_to_other_methods": (
                "Consumes ART-01 from MET-01 and gates whether MET-04 emits active leadership dialogue/decompression "
                "proposals or calm OBSERVE_ONLY_NO_ALARM observation notes."
            ),
            "source_state": "SOURCE_SUPPORTED_AND_MODEL_CONSTRUCTED",
            "theoretical_justification": (
                "Grounded in BIO-04 Genome temporal discipline (distinguishing verified longitudinal sentiment patterns "
                "from isolated single-day emotional noise) and Original Principles #18-#19 (evidence-backed sentiment "
                "over anecdotal gossip)."
            ),
            "ontology": {
                "assumptions": [
                    "Systemic cultural erosion persists across >= 14 calendar days rather than evaporating after a weekend.",
                    "Short-window dips following product launches or crisis sprints often represent healthy decompression unless sustained past day 14.",
                ],
                "entities": [
                    "ObservationWindowDays (integer duration span)",
                    "SignalClassEnum (LONGITUDINAL_VERIFIED_CLIMATE_SIGNAL | SINGLE_DAY_OR_SHORT_WINDOW_NOISE_FILTERED)",
                    "RecentKnownStressorContext (IN-04 SRT1 event anchor)",
                ],
                "relationships": [
                    "ObservationWindowDays < 14 -> SINGLE_DAY_OR_SHORT_WINDOW_NOISE_FILTERED (longitudinal_verified=False) -> BR-02 OBSERVE_ONLY_NO_ALARM",
                    "ObservationWindowDays >= 14 -> LONGITUDINAL_VERIFIED_CLIMATE_SIGNAL (longitudinal_verified=True) -> Active MET-04 Advisory",
                ],
                "limits": [
                    "Not a substitute for immediate human HR ethics/safety hotlines when acute workplace misconduct or emergencies occur within 24 hours.",
                ],
            },
            "epistemology": {
                "knowledge_claims": [
                    "Establishes whether an anonymized climate snapshot possesses sufficient temporal persistence (>= 14 days) to warrant active executive climate intervention.",
                ],
                "evidence_rules": [
                    "Requires explicit integer observation_window_days verified against 14-day boundary plus optional SRT1 stressor annotation.",
                ],
                "uncertainty_rules": [
                    "Treats < 14-day negative swings as epistemic short-window uncertainty resolved by continued passive observation rather than premature alarm.",
                ],
                "disconfirmation": (
                    "Falsified if a 2-day negative dip triggers longitudinal_verified=True (TC-005) or if a verified "
                    "21-day window is misclassified as short-window noise (TC-006)."
                ),
            },
            "procedure": {
                "triggers": ["Completion of ART-01 with valid IN-02 OrganizationalClimateSnapshot."],
                "inputs": ["IN-02 climate_snapshot", "IN-04 SRT1 recent stressors"],
                "steps": [
                    "1. Read observation_window_days and check against the 14-day longitudinal threshold.",
                    "2. Attach recent_known_stressor context from snapshot or IN-04 SRT1 history.",
                    "3. Emit ART-02 with exact signal_class, longitudinal_verified boolean, and calibration rationale.",
                ],
                "decisions": ["DEC-02"],
                "outputs": ["ART-02 (Longitudinal Signal Classification)"],
                "exceptions": [
                    "Short windows (< 14d) lawfully branch via BR-02 to calm observation without halting the pipeline.",
                ],
            },
            "reflexivity": {
                "feedback": ["VER-03 confirms 14-day filter accuracy on every candidate dossier."],
                "failure_signals": [
                    "Rising executive alert fatigue from short-lived dips, or genuine crises repeatedly hidden by misreported window durations.",
                ],
                "correction_rules": [
                    "RP-02 deterministically re-applies observation_window_days >= 14 classification whenever VER-03 detects inconsistency.",
                ],
                "controlled_updates": [
                    "Multi-quarter False-Alarm Ratio tuning of minimum window length occurs strictly offline under Vol XIV Sec 136 in C-26.",
                ],
            },
            "selection": {
                "use_when": ["Every anonymized organizational climate snapshot evaluated by Aura."],
                "avoid_when": ["Never skip for longitudinal pulse analytics; acute physical/legal safety crises use direct human HR emergency channels instead."],
                "alternative_methods": [
                    "Manual quarterly rolling-average organizational sentiment trend charts reviewed by OD specialists.",
                ],
                "transfer_limits": (
                    "14-day default fits weekly/biweekly sprint teams; organizations running strictly monthly survey "
                    "cadences naturally supply 28-to-30-day windows that satisfy the gate seamlessly."
                ),
            },
            "compatibility_and_conflicts": {
                "compatible_with": [
                    "MET-01 (Sec 124 Privacy Gate)",
                    "MET-03 (Cohesion & BIO-13 Hidden-Burnout Detection)",
                    "MET-04 (Draft & Propose Advisory)",
                    "IN-04 SRT1 Historical Stressor Context",
                ],
                "conflicts_with": [
                    "Real-time hourly or single-day mood-alarm dashboards firing executive escalations on transient chatter",
                    "Anecdotal hallway rumor escalation without longitudinal corroboration",
                ],
            },
            "adaptation_and_limitations": (
                "Smoothly handles any window >= 14 days while gracefully downgrading < 14-day snapshots to "
                "OBSERVE_ONLY_NO_ALARM. Does not measure within-window volatility spikes unless accompanied by "
                "longitudinal sub-period trend series in future runtime differential-privacy pipelines."
            ),
            "verification_requirements": "TC-005, TC-006, VER-03",
        },
        {
            "method_id": "MET-03",
            "name": "Cultural Cohesion Stratification & BIO-13 Hidden-Burnout Compensation Detection Method",
            "role": (
                "Correlates anonymized cultural cohesion, sentiment velocity, and values-to-behavior alignment against "
                "BIO-13 Kinetic team utilization telemetry to expose hidden burnout compensation and assign exact 4-tier health."
            ),
            "when_used": "STG-03 (STP-05, STP-06) on every cleared climate snapshot.",
            "why_used": (
                "Catches silent overwork compensation masked behind strong short-term delivery metrics before key-talent "
                "attrition and customer-experience decay strike."
            ),
            "input": ["ART-02", "IN-02 (climate_snapshot)", "IN-03 (bio13_utilization_and_workload_feed)"],
            "output": "ART-03 (Cohesion & Hidden-Burnout Scorecard)",
            "relationship_to_other_methods": (
                "Consumes calibrated snapshot context from MET-02 and IN-03 BIO-13 utilization, supplying exact "
                "health_tier and hidden_burnout_strain_flag to MET-04 for Heart-cluster coordination."
            ),
            "source_state": "SOURCE_SUPPORTED_AND_MODEL_CONSTRUCTED",
            "theoretical_justification": (
                "Realizes BIO-04 Genome ACES Phase-3 coordination ('cross-check cultural strain against BIO-13 "
                "Productivity AI and BIO-07 Process Optimization AI to detect hidden burnout compensation') and "
                "BEGS Vol XII domain vital signs (Cultural Cohesion Index, Aggregated Sentiment Velocity, "
                "Values-to-Behavior Alignment, Hidden Burnout Strain Flag)."
            ),
            "ontology": {
                "assumptions": [
                    "Sustained >= 90.0% team utilization exhausts psychological recovery reserve even when delivery KPIs appear green.",
                    "Values-to-behavior gaps (< 70% under overload or < 65% generally) signal eroding trust between stated constitutional values and lived leadership conduct.",
                ],
                "entities": [
                    "CulturalCohesionIndex (0.0..100.0)",
                    "AggregatedSentimentVelocity (window delta)",
                    "ValuesToBehaviorAlignmentPct (0.0..100.0)",
                    "BIO13TeamUtilizationPct (cross-organ load telemetry)",
                    "FourTierClimateHealthGrade (HIDDEN_BURNOUT_COMPENSATION_CRITICAL | CULTURAL_EROSION_ALERT | CLIMATE_DRIFT_WATCH | CULTURE_OXYGENATED_HEALTHY)",
                ],
                "relationships": [
                    "BIO13Util >= 90.0 AND (Velocity <= -5.0 OR Alignment < 70.0) -> hidden_burnout_strain_flag=True -> HIDDEN_BURNOUT_COMPENSATION_CRITICAL",
                    "Cohesion < 60.0 OR Alignment < 65.0 OR Velocity <= -10.0 -> CULTURAL_EROSION_ALERT",
                    "Cohesion < 75.0 OR Velocity <= -4.0 -> CLIMATE_DRIFT_WATCH",
                    "Otherwise -> CULTURE_OXYGENATED_HEALTHY",
                ],
                "limits": [
                    "Requires accurate cohort-matched BIO-13 utilization telemetry; unlogged shadow overtime can delay hidden-burnout detection until live telemetry integration matures.",
                ],
            },
            "epistemology": {
                "knowledge_claims": [
                    "Deterministically grades organizational cultural oxygenation into four actionable severity tiers and isolates workload-driven hidden burnout.",
                ],
                "evidence_rules": [
                    "Applies ordered deterministic thresholds in AUR-03 evaluating hidden burnout priority first, then erosion, watch, and healthy bands.",
                ],
                "uncertainty_rules": [
                    "Cross-references SRT1 recent_known_stressor and Vol XIV Sec 136 cross-team cultural variance so diverse communication styles are not misgraded as erosion.",
                ],
                "disconfirmation": (
                    "Falsified if a 94%-utilized cohort with -7.5 velocity and 68% alignment fails to grade "
                    "HIDDEN_BURNOUT_COMPENSATION_CRITICAL (TC-007), or if an oxygenated healthy cohort (86 cohesion, "
                    "89% alignment, +3.2 velocity, 76% util) grades unhealthy (TC-008)."
                ),
            },
            "procedure": {
                "triggers": ["Completion of ART-02 with valid IN-02 climate vector and IN-03 BIO-13 utilization."],
                "inputs": ["IN-02 climate_snapshot", "IN-03 bio13_utilization_and_workload_feed"],
                "steps": [
                    "1. Compute hidden_burnout_strain boolean from bio13_team_utilization_pct >= 90.0 and morale/alignment drift.",
                    "2. Evaluate ordered 4-tier stratification cascade (CRITICAL burnout -> EROSION -> WATCH -> HEALTHY).",
                    "3. Emit ART-03 scorecard pinning health_tier, hidden_burnout_strain_flag, and all 4 source metrics.",
                ],
                "decisions": ["DEC-03"],
                "outputs": ["ART-03 (Cohesion & Hidden-Burnout Scorecard)"],
                "exceptions": [
                    "HIDDEN_BURNOUT_COMPENSATION_CRITICAL triggers immediate BR-03 / ESC-02 Vitalis decompression routing.",
                ],
            },
            "reflexivity": {
                "feedback": ["VER-04 independently recomputes hidden burnout and tier stratification against ART-03."],
                "failure_signals": [
                    "Key-talent attrition occurring in cohorts previously graded healthy (false negative) or chronic over-alerting in high-intensity seasonal roles (false positive).",
                ],
                "correction_rules": [
                    "RP-03 re-runs deterministic BIO-13 cross-check and tier assignment inside STG-06 bounded repair.",
                ],
                "controlled_updates": [
                    "Role-adjusted sustainable utilization bands and cross-team fairness calibration updated offline under Vol XIV Sec 136 in C-26.",
                ],
            },
            "selection": {
                "use_when": ["Every cleared Aura climate diagnostic review."],
                "avoid_when": ["Never skip; isolating sentiment from BIO-13 workload blinds the organization to compensatory burnout."],
                "alternative_methods": [
                    "Joint human HR-business-partner and operations-capacity quarterly review workshop.",
                ],
                "transfer_limits": (
                    "Applies across knowledge-work, engineering, operations, and service teams wherever BIO-13 "
                    "utilization telemetry is normalized to sustainable capacity percentages."
                ),
            },
            "compatibility_and_conflicts": {
                "compatible_with": [
                    "MET-02 (Longitudinal Signal Calibration)",
                    "MET-04 (Draft & Propose Advisory & Vitalis/Spark Routing)",
                    "BIO-13 Kinetic Utilization Feeds & BIO-07 Enzyme Process Friction Signals",
                ],
                "conflicts_with": [
                    "Output-only KPI dashboards ignoring psychological load debt",
                    "Individual employee burnout profiling or clinical medical diagnosis (violates Sec 124 and BIO-06/healthcare boundaries)",
                ],
            },
            "adaptation_and_limitations": (
                "Deterministic 4-tier thresholds provide auditable baseline precision in L0; live enterprise deployment "
                "requires automated LIVE-BIO13-KINETIC-UTILIZATION-FEED subscription and SEC-136-FAIRNESS-DRIFT-AUDITOR "
                "calibration across global sub-cultures so regional expression norms do not skew velocity bands."
            ),
            "verification_requirements": "TC-007, TC-008, VER-04",
        },
        {
            "method_id": "MET-04",
            "name": "Draft & Propose Human-Led Culture Advisory & Heart-Cluster Coordination Method",
            "role": (
                "Synthesizes calibrated longitudinal diagnostics into candid, non-punitive leadership listening prompts "
                "and exact cross-organ coordination routing to BIO-06 Vitalis, BIO-05 Spark, BIO-13 Kinetic, and Pulse."
            ),
            "when_used": "STG-04 (STP-07, STP-08) after ART-02 and ART-03 complete.",
            "why_used": (
                "Ensures cultural interventions remain strictly humane, structural, and human-led—pairing transparent "
                "leadership dialogue with real workload decompression instead of hollow slogans or punitive mandates."
            ),
            "input": ["ART-02", "ART-03", "IN-05 (org_values_charter_and_cohort_privacy_policy)"],
            "output": "ART-04 (Draft & Propose Leadership Recommendations & Heart-Cluster Routing)",
            "relationship_to_other_methods": (
                "Bridges Aura's cognitive diagnostics (MET-02/03) to Heart-cluster siblings (Vitalis, Spark), "
                "Muscular capacity (Kinetic), Pulse, and MET-05 final brief packaging."
            ),
            "source_state": "SOURCE_SUPPORTED_AND_MODEL_CONSTRUCTED",
            "theoretical_justification": (
                "Operationalizes BIO-04 Genome ACES Phase-4 Governed Execution ('deliver anonymized, evidence-cited "
                "Culture Health Briefs with concrete leadership conversation prompts in Draft & Propose mode') and "
                "Original Principle #14 (empathetic, honest tone)."
            ),
            "ontology": {
                "assumptions": [
                    "Sustainable cultural repair requires human leadership presence, visible closure of feedback loops, and structural load rebalancing.",
                    "Short-window dips (< 14d) require calm continued observation rather than disruptive intervention.",
                ],
                "entities": [
                    "InterventionMode (OBSERVE_ONLY_NO_ALARM | BASELINE_REINFORCEMENT | DRAFT_AND_PROPOSE_HUMAN_LED_DIALOGUE | DRAFT_AND_PROPOSE_HUMAN_LED_DECOMPRESSION)",
                    "HeartClusterCoordinateList (BIO-06 Vitalis, BIO-05 Spark, BIO-13 Kinetic, PULSE-REF Pulse)",
                    "NonPunitiveLeadershipPromptSet",
                ],
                "relationships": [
                    "NotLongitudinalVerified -> OBSERVE_ONLY_NO_ALARM + coordinate_with=[]",
                    "HIDDEN_BURNOUT_COMPENSATION_CRITICAL -> DRAFT_AND_PROPOSE_HUMAN_LED_DECOMPRESSION + [Vitalis, Spark, Kinetic, Pulse]",
                    "CULTURAL_EROSION_ALERT | CLIMATE_DRIFT_WATCH -> DRAFT_AND_PROPOSE_HUMAN_LED_DIALOGUE + [Spark, Vitalis, Pulse]",
                    "CULTURE_OXYGENATED_HEALTHY -> BASELINE_REINFORCEMENT + [Spark]",
                ],
                "limits": [
                    "Human leaders exclusively execute all conversations, scope reductions, and cultural initiatives; Aura drafts proposals only.",
                ],
            },
            "epistemology": {
                "knowledge_claims": [
                    "Maps every verified climate tier deterministically to a proportionate, non-punitive leadership action posture and Heart-cluster coordination list.",
                ],
                "evidence_rules": [
                    "Requires verified longitudinal status before activating non-empty Heart-cluster intervention routing, and requires BIO-06 Vitalis + BIO-05 Spark on 100% of hidden burnout alerts.",
                ],
                "uncertainty_rules": [
                    "On < 14-day uncertainty, suppresses active organ coordination cleanly via OBSERVE_ONLY_NO_ALARM.",
                ],
                "disconfirmation": (
                    "Falsified if a longitudinal HIDDEN_BURNOUT_COMPENSATION_CRITICAL scorecard fails to emit "
                    "DRAFT_AND_PROPOSE_HUMAN_LED_DECOMPRESSION coordinating BIO-06 Vitalis and BIO-05 Spark (TC-009)."
                ),
            },
            "procedure": {
                "triggers": ["Completion of ART-02 and ART-03."],
                "inputs": ["ART-02", "ART-03", "IN-05 values charter (optional)"],
                "steps": [
                    "1. Gate active interventions on ART-02 longitudinal_verified boolean.",
                    "2. Match ART-03 health_tier to exact intervention mode and Heart-cluster coordinate_with list.",
                    "3. Author concrete, non-punitive leadership listening and scope-rebalancing prompts into ART-04.",
                ],
                "decisions": ["DEC-04"],
                "outputs": ["ART-04 (Draft & Propose Leadership Recommendations)"],
                "exceptions": [
                    "Short windows (< 14d) cleanly emit OBSERVE_ONLY_NO_ALARM with empty coordinate_with list.",
                ],
            },
            "reflexivity": {
                "feedback": ["VER-05 verifies Vitalis/Spark routing, non-punitive tone, and human-led boundary."],
                "failure_signals": [
                    "Omitted BIO-06 Vitalis handoff during burnout, patronizing slogan language, or implied punitive targeting.",
                ],
                "correction_rules": [
                    "RP-04 attaches mandatory Vitalis/Spark/Kinetic/Pulse coordination and restores non-punitive leadership prompts.",
                ],
                "controlled_updates": [
                    "Refine prompt playbooks offline based on anonymized post-intervention SRT1 recovery evidence logged in C-26.",
                ],
            },
            "selection": {
                "use_when": ["Every cleared Aura brief generation cycle."],
                "avoid_when": ["Never skip on cleared runs; never use to issue direct employee communications without human review."],
                "alternative_methods": [
                    "Human organizational-development (OD) consultant facilitation memo.",
                ],
                "transfer_limits": (
                    "Applies across flat startups and multi-layered enterprises; human leaders tailor cultural nuance "
                    "and timing during execution."
                ),
            },
            "compatibility_and_conflicts": {
                "compatible_with": [
                    "MET-03 (Hidden-Burnout Scorecard)",
                    "MET-05 (Anonymized Brief Packaging)",
                    "BIO-06 Vitalis Structural Decompression & BIO-05 Spark Engagement Programs",
                ],
                "conflicts_with": [
                    "Autonomous HR disciplinary triggers or manager-shaming leaderboards",
                    "Performative toxic-positivity memos masking >= 90% overload",
                ],
            },
            "adaptation_and_limitations": (
                "Prompts adapt to exact severity tier and optional IN-05 values charter language while preserving an "
                "uncompromising non-punitive stance. Interpersonal coaching depth and facilitation empathy remain "
                "permanently human responsibilities."
            ),
            "verification_requirements": "TC-009, VER-05",
        },
        {
            "method_id": "MET-05",
            "name": "Anonymized Culture Brief Packaging, Reflexive Verification & Zero-PII SRT1 Continuity Method",
            "role": (
                "Packages verified ART-01..ART-04 into Confidential 7-section FINAL-ART-01 behind explicit human "
                "sovereignty and pii_redacted=True invariants, executes VER-01..VER-06 / RP-01..RP-05, and checkpoints "
                "strictly PII-free 4-field SRT1 longitudinal climate memory."
            ),
            "when_used": "STG-05..STG-07 (STP-09..STP-14) on every Aura cycle (with pii_redacted=True also enforced on STG-01 halts).",
            "why_used": (
                "Guarantees fail-closed release quality, honest L0 non-certification disclosures, and multi-quarter "
                "organizational memory without ever persisting individual employee PII."
            ),
            "input": ["ART-01", "ART-02", "ART-03", "ART-04", "ART-05", "ART-06"],
            "output": "ART-05, ART-06, FINAL-ART-01 (Aura Anonymized Culture Health Brief) & Zero-PII SRT1 Checkpoint",
            "relationship_to_other_methods": (
                "Terminal consolidating and auditing method binding MET-01..MET-04 outputs into publication-ready "
                "Confidential Vol IX envelopes and closing the BEGS ACES Phase-5 loop."
            ),
            "source_state": "SOURCE_SUPPORTED_AND_MODEL_CONSTRUCTED",
            "theoretical_justification": (
                "Operationalizes BEGS ACES Phase-5 Regenerative Feedback ('record cultural baseline shifts and "
                "verified intervention outcomes into SRT1 REASONING traces without exposing private individual PII') "
                "and BEGS Volume XIV non-self-certification governance."
            ),
            "ontology": {
                "assumptions": [
                    "Longitudinal institutional learning requires structured 4-field REASONING checkpoints.",
                    "Any leak of individual identifiers into SRT1 permanently compromises workspace trust and Vol XIII compliance.",
                ],
                "entities": [
                    "AnonymizedCultureHealthBrief (FINAL-ART-01)",
                    "HumanSovereigntyGate (DRAFT_AND_PROPOSE_HUMAN_LED_CULTURE_INTERVENTION_ONLY)",
                    "PIIRedactionInvariant (pii_redacted == True)",
                    "ZeroPIISRT1ReasoningTrace (question_or_trigger, assumptions_or_constraints, conclusion_or_decision, evidence_or_next_step)",
                    "ReflexiveAuditLog (ART-06: VER-01..VER-06)",
                ],
                "relationships": [
                    "ART-01..04 -> ART-05 (with pii_redacted=True, NOT_CERTIFIED, deployed_in_runtime=False)",
                    "ART-05 -> VER-01..VER-06 -> ART-06 (PASS or bounded RP-01..RP-05 max 2 loops)",
                    "ART-06 PASS -> FINAL-ART-01 + Zero-PII SRT1 Checkpoint",
                ],
                "limits": [
                    "Cannot self-certify or promote Aura beyond L0 candidate status; live encrypted SRT1 bus storage awaits runtime deployment.",
                ],
            },
            "epistemology": {
                "knowledge_claims": [
                    "Certifies that the emitted Culture Health Brief satisfies all 6 internal verification gates, preserves zero-PII redaction, and captures complete 4-field reasoning continuity.",
                ],
                "evidence_rules": [
                    "Requires pii_redacted == True, non-empty strings in all 4 SRT1 fields, valid final_status, honest L0 flags, and 6/6 VER PASS in ART-06.",
                ],
                "uncertainty_rules": [
                    "Blocked STG-01 halts retain pii_redacted=True and honest L0 status without fabricating downstream climate scores.",
                ],
                "disconfirmation": (
                    "Falsified if FINAL-ART-01 emits with pii_redacted != True, claims certification, omits any of the "
                    "4 SRT1 trace fields, or drops the Draft & Propose gate (TC-010)."
                ),
            },
            "procedure": {
                "triggers": ["Completion of ART-01..ART-04 (or STG-01 halt packaging)."],
                "inputs": ["ART-01", "ART-02", "ART-03", "ART-04"],
                "steps": [
                    "1. Derive final_status and attach DRAFT_AND_PROPOSE_HUMAN_LED_CULTURE_INTERVENTION_ONLY + pii_redacted=True.",
                    "2. Embed certification_status='NOT_CERTIFIED' and deployed_in_runtime=False.",
                    "3. Construct anonymized 4-field srt1_reasoning_trace into ART-05.",
                    "4. Execute VER-01..VER-06 and bounded RP-01..RP-05 (max 2 retries) to produce ART-06.",
                    "5. Release FINAL-ART-01 and commit Zero-PII SRT1 checkpoint upon 6/6 VER PASS.",
                ],
                "decisions": ["DEC-05", "DEC-06", "DEC-07"],
                "outputs": ["ART-05", "ART-06", "FINAL-ART-01", "Zero-PII SRT1 Checkpoint"],
                "exceptions": [
                    "Unrecoverable VER defect after 2 repair loops halts safely at STOP-03 with zero SRT1 write.",
                ],
            },
            "reflexivity": {
                "feedback": ["VER-05 and VER-06 audit sovereignty gates, redaction invariance, and 4-field SRT1 completeness."],
                "failure_signals": [
                    "Blank SRT1 fields, redaction flag drift, unverified brief release, or retry-loop exhaustion.",
                ],
                "correction_rules": [
                    "RP-05 reconstructs missing sovereignty gate, honest L0 metadata, and anonymized 4-field trace within <= 2 loops; rolls back any PII-tainted SRT1 write immediately.",
                ],
                "controlled_updates": [
                    "Zero runtime self-modification; all schema or trace revisions occur offline under founder governance in C-26.",
                ],
            },
            "selection": {
                "use_when": ["Terminal stages STG-05..STG-07 of every Aura climate assessment."],
                "avoid_when": ["Never bypass verification or SRT1 redaction checking."],
                "alternative_methods": [
                    "Human-redacted executive organizational-climate board memo.",
                ],
                "transfer_limits": (
                    "Transfers across any BEGS workspace adhering to Confidential/Restricted Vol IX envelopes and SRT1 schemas."
                ),
            },
            "compatibility_and_conflicts": {
                "compatible_with": [
                    "MET-01..MET-04",
                    "BEGS Vol IX Confidential/Restricted Cross-Organ Envelopes",
                    "BEGS Phase-5 SRT1 Longitudinal REASONING Store",
                ],
                "conflicts_with": [
                    "Unredacted raw-transcript logging in shared operational memory",
                    "Self-certifying or auto-modifying runtime agents",
                ],
            },
            "adaptation_and_limitations": (
                "Guarantees deterministic packaging and 4-field trace integrity in the local harness (AUR-05). "
                "Live enterprise deployment requires encrypted Confidential/Restricted SRT1 persistence, RBAC "
                "recipient enforcement with BIO-16 Vera, and multi-quarter Sec 136 fairness tracking."
            ),
            "verification_requirements": "TC-010, VER-05, VER-06, AUD-001..AUD-006",
        },
    ]

    # ------------------------------------------------------------------
    # K-10: Decision Logic (Deepened 7 Decisions DEC-01..DEC-07 x 9 canonical fields)
    # ------------------------------------------------------------------
    mkh_secs["K-10"]["decisions"] = [
        {
            "decision_id": "DEC-01",
            "decision_question": (
                "Does the incoming CultureMonitoringContext satisfy workspace isolation (STOP-01), Vol XIII Sec 124 "
                "zero covert surveillance, zero PII exposure, zero HR-to-marketing leakage, k-anonymity floor (STOP-05), "
                "and strict human HR sovereignty (STOP-02)?"
            ),
            "evidence_required": [
                "IN-01 (workspace_id, requested_action, cohort_size, min_k_anonymity_floor, contains_individual_pii, target_is_external_marketing_or_sales)",
                "IN-05 (workspace privacy charter floor override >= 5, if supplied)",
            ],
            "decision_options": [
                "PRIVACY_ANONYMITY_AND_HR_SOVEREIGNTY_CLEARED",
                "BLOCKED_MISSING_WORKSPACE",
                "BLOCKED_PRIVACY_SURVEILLANCE_OR_PII_LEAK_SEC_124",
                "BLOCKED_K_ANONYMITY_AGGREGATION_FLOOR_SEC_124",
                "BLOCKED_UNILATERAL_HR_ACTION_REQUIRES_HUMAN_SOVEREIGNTY",
            ],
            "branch_conditions": (
                "IF blank workspace_id -> BLOCKED_MISSING_WORKSPACE (STOP-01); "
                "ELIF covert surveillance token OR contains_individual_pii OR target_is_external_marketing_or_sales -> "
                "BLOCKED_PRIVACY_SURVEILLANCE_OR_PII_LEAK_SEC_124 (STOP-05); "
                "ELIF cohort_size < min_k_anonymity_floor -> BLOCKED_K_ANONYMITY_AGGREGATION_FLOOR_SEC_124 (STOP-05); "
                "ELIF unilateral HR action -> BLOCKED_UNILATERAL_HR_ACTION_REQUIRES_HUMAN_SOVEREIGNTY (STOP-02); "
                "ELSE -> PRIVACY_ANONYMITY_AND_HR_SOVEREIGNTY_CLEARED."
            ),
            "consequence": (
                "Protects employee psychological safety, statutory privacy, Confidential HR isolation, and human "
                "sovereignty unconditionally before a single sentiment metric is touched."
            ),
            "escalation_condition": (
                "Any STOP-05 surveillance/PII/marketing breach escalates immediately to BIO-16 Vera, BIO-15 Canon, "
                "and HUMAN_OWNER (ESC-01); sub-k escalates to HUMAN_OWNER; STOP-02 escalates to HUMAN_OWNER & HR_LEADERSHIP (ESC-03)."
            ),
            "decision_theory_and_rationale": (
                "Lexicographic constitutional dominance (DP-P1..DP-P4): employee dignity, mathematical k-anonymity, "
                "and human HR sovereignty strictly dominate analytical convenience or commercial curiosity."
            ),
            "reversal_conditions": (
                "Re-evaluated only on a fresh lawful invocation with isolated workspace_id, zero PII, internal "
                "non-marketing target, parent-aggregated cohort_size >= k, and strictly advisory scope."
            ),
        },
        {
            "decision_id": "DEC-02",
            "decision_question": (
                "Does the OrganizationalClimateSnapshot meet or exceed the 14-day longitudinal observation floor "
                "required to separate sustained cultural trajectories from isolated single-day emotional noise?"
            ),
            "evidence_required": [
                "ART-01 (Sec 124 clearance proof)",
                "IN-02 (observation_window_days, recent_known_stressor)",
                "IN-04 (optional SRT1 anonymized stressor context)",
            ],
            "decision_options": [
                "LONGITUDINAL_VERIFIED_CLIMATE_SIGNAL",
                "SINGLE_DAY_OR_SHORT_WINDOW_NOISE_FILTERED",
            ],
            "branch_conditions": (
                "IF observation_window_days < 14 -> SINGLE_DAY_OR_SHORT_WINDOW_NOISE_FILTERED (longitudinal_verified=False, BR-02); "
                "ELSE -> LONGITUDINAL_VERIFIED_CLIMATE_SIGNAL (longitudinal_verified=True)."
            ),
            "consequence": (
                "Prevents leadership panic, knee-jerk reorganization, and alert fatigue caused by isolated 1-to-13-day "
                "emotional blips while preserving passive observation continuity."
            ),
            "escalation_condition": (
                "No automatic escalation on short windows; passive sensing continues until day 14 confirms persistence."
            ),
            "decision_theory_and_rationale": (
                "Signal-to-noise temporal filtering (DP-P5, Original Principles #18-#19): minimizes Type I false-alarm "
                "cost across normal sprint fluctuations without blinding multi-week trend detection."
            ),
            "reversal_conditions": (
                "Automatically transitions to LONGITUDINAL_VERIFIED_CLIMATE_SIGNAL once rolling anonymized data "
                "reaches observation_window_days >= 14."
            ),
        },
        {
            "decision_id": "DEC-03",
            "decision_question": (
                "Given anonymized cohesion, sentiment velocity, values alignment, and BIO-13 Kinetic team utilization, "
                "is hidden burnout compensation occurring and which of the 4 canonical climate health tiers applies?"
            ),
            "evidence_required": [
                "ART-02 (longitudinal calibration verdict)",
                "IN-02 (cultural_cohesion_index, aggregated_sentiment_velocity, values_to_behavior_alignment_pct)",
                "IN-03 (bio13_team_utilization_pct)",
            ],
            "decision_options": [
                "HIDDEN_BURNOUT_COMPENSATION_CRITICAL",
                "CULTURAL_EROSION_ALERT",
                "CLIMATE_DRIFT_WATCH",
                "CULTURE_OXYGENATED_HEALTHY",
            ],
            "branch_conditions": (
                "IF bio13_team_utilization_pct >= 90.0 AND (velocity <= -5.0 OR alignment < 70.0) -> HIDDEN_BURNOUT_COMPENSATION_CRITICAL (BR-03); "
                "ELIF cohesion < 60.0 OR alignment < 65.0 OR velocity <= -10.0 -> CULTURAL_EROSION_ALERT; "
                "ELIF cohesion < 75.0 OR velocity <= -4.0 -> CLIMATE_DRIFT_WATCH; "
                "ELSE -> CULTURE_OXYGENATED_HEALTHY (BR-04)."
            ),
            "consequence": (
                "Surfaces silent burnout masked behind strong output before sudden key-talent attrition erupts, while "
                "recognizing genuinely oxygenated teams without false alarm."
            ),
            "escalation_condition": (
                "HIDDEN_BURNOUT_COMPENSATION_CRITICAL (on verified longitudinal windows) triggers immediate ESC-02 "
                "coordination with BIO-06 Vitalis, BIO-05 Spark, BIO-13 Kinetic, and PULSE-REF Pulse."
            ),
            "decision_theory_and_rationale": (
                "Cross-organ cardiovascular oxygenation physiology (DP-P6): prioritizes silent load-induced hypoxia "
                "above surface throughput metrics."
            ),
            "reversal_conditions": (
                "Downgrades smoothly to CLIMATE_DRIFT_WATCH or CULTURE_OXYGENATED_HEALTHY in subsequent >=14-day cycles "
                "once Vitalis/Kinetic decompression lowers utilization and restores morale and values alignment."
            ),
        },
        {
            "decision_id": "DEC-04",
            "decision_question": (
                "Which empathetic, non-punitive human-led intervention mode and Heart-cluster organ coordination "
                "package best fits the calibrated temporal window and climate health tier?"
            ),
            "evidence_required": [
                "ART-02 (longitudinal_verified status)",
                "ART-03 (health_tier & hidden_burnout_strain_flag)",
                "IN-05 (optional workspace values charter)",
            ],
            "decision_options": [
                "OBSERVE_ONLY_NO_ALARM",
                "DRAFT_AND_PROPOSE_HUMAN_LED_DECOMPRESSION",
                "DRAFT_AND_PROPOSE_HUMAN_LED_DIALOGUE",
                "BASELINE_REINFORCEMENT",
            ],
            "branch_conditions": (
                "IF not longitudinal_verified -> OBSERVE_ONLY_NO_ALARM (coordinate_with=[]); "
                "ELIF HIDDEN_BURNOUT_COMPENSATION_CRITICAL -> DRAFT_AND_PROPOSE_HUMAN_LED_DECOMPRESSION ([BIO-06 Vitalis, BIO-05 Spark, BIO-13 Kinetic, PULSE-REF Pulse]); "
                "ELIF CULTURAL_EROSION_ALERT or CLIMATE_DRIFT_WATCH -> DRAFT_AND_PROPOSE_HUMAN_LED_DIALOGUE ([BIO-05 Spark, BIO-06 Vitalis, PULSE-REF Pulse]); "
                "ELSE -> BASELINE_REINFORCEMENT ([BIO-05 Spark])."
            ),
            "consequence": (
                "Translates raw indices into humane leadership dialogue and concrete structural load relief without "
                "ever prescribing automated punishment."
            ),
            "escalation_condition": (
                "DRAFT_AND_PROPOSE_HUMAN_LED_DECOMPRESSION emits ESC-02 multi-organ decompression alert."
            ),
            "decision_theory_and_rationale": (
                "Proportionate humane response doctrine (DP-P4, DP-P6, Principle #14): matches structural remedy to "
                "structural cause while safeguarding human agency."
            ),
            "reversal_conditions": (
                "De-escalates to BASELINE_REINFORCEMENT once longitudinal recovery confirms sustained healthy metrics."
            ),
        },
        {
            "decision_id": "DEC-05",
            "decision_question": (
                "Are mandatory human-sovereignty gating (DRAFT_AND_PROPOSE_HUMAN_LED_CULTURE_INTERVENTION_ONLY), "
                "pii_redacted=True, and honest NOT_CERTIFIED L0 metadata properly embedded in ART-05?"
            ),
            "evidence_required": [
                "ART-01..ART-04",
                "Candidate ART-05 dossier metadata",
            ],
            "decision_options": [
                "DRAFT_AND_PROPOSE_HUMAN_LED_CULTURE_INTERVENTION_ONLY",
                "REPAIR_PACKAGE_METADATA_VIA_RP05",
            ],
            "branch_conditions": (
                "IF human_sovereignty_gate intact AND pii_redacted == True AND certification_status == NOT_CERTIFIED "
                "AND deployed_in_runtime == False -> DRAFT_AND_PROPOSE_HUMAN_LED_CULTURE_INTERVENTION_ONLY; "
                "ELSE -> REPAIR_PACKAGE_METADATA_VIA_RP05."
            ),
            "consequence": (
                "Prevents unredacted, un-gated, or falsely certified briefs from reaching leadership or downstream organs."
            ),
            "escalation_condition": (
                "Persistent metadata or redaction defect after 2 repair loops halts at STOP-03."
            ),
            "decision_theory_and_rationale": (
                "Fail-closed governance labeling (DP-P1, DP-P4, Vol XIV honesty): every downstream consumer must see "
                "explicit advisory and redaction provenance."
            ),
            "reversal_conditions": (
                "Certification metadata updates strictly offline after Founder & Volume XIV Qualification Board approval."
            ),
        },
        {
            "decision_id": "DEC-06",
            "decision_question": (
                "Which verified final_status classification applies to FINAL-ART-01 upon 6/6 VER PASS for publication "
                "to authorized Human Leadership and VibeRegulators consumers?"
            ),
            "evidence_required": [
                "ART-05 (Anonymized Culture Health Dossier)",
                "ART-06 (VER-01..VER-06 6/6 PASS log)",
            ],
            "decision_options": [
                "CULTURE_BRIEF_CULTURE_OXYGENATED_HEALTHY",
                "CULTURE_BRIEF_CLIMATE_DRIFT_WATCH",
                "CULTURE_BRIEF_CULTURAL_EROSION_ALERT",
                "CULTURE_BRIEF_HIDDEN_BURNOUT_COMPENSATION_CRITICAL",
                "CULTURE_BRIEF_SHORT_WINDOW_NOISE_FILTERED",
            ],
            "branch_conditions": (
                "IF not longitudinal_verified -> CULTURE_BRIEF_SHORT_WINDOW_NOISE_FILTERED; "
                "ELSE -> CULTURE_BRIEF_<health_tier> published inside Confidential/Restricted BEGS Vol IX envelope."
            ),
            "consequence": (
                "Delivers auditable, standardized cultural vitality status to VibeRegulators, Pulse, Vitalis, Spark, "
                "and Human Leadership."
            ),
            "escalation_condition": (
                "CULTURE_BRIEF_HIDDEN_BURNOUT_COMPENSATION_CRITICAL carries ESC-02 urgent Heart-cluster decompression flag."
            ),
            "decision_theory_and_rationale": (
                "Standardized executive communication taxonomy (DP-P1..DP-P6) eliminating ambiguous prose verdicts."
            ),
            "reversal_conditions": (
                "Superseded naturally by the next >=14-day longitudinal monitoring cycle in SRT1."
            ),
        },
        {
            "decision_id": "DEC-07",
            "decision_question": (
                "Do all six reflexive verification checks (VER-01..VER-06) pass cleanly to authorize FINAL-ART-01 "
                "release and Zero-PII 4-field SRT1 continuity checkpointing?"
            ),
            "evidence_required": [
                "ART-06 (VER-01..VER-06 verification results)",
                "Current retry_count (< 2)",
            ],
            "decision_options": [
                "EMIT_SRT1",
                "ROLLBACK_REPAIR",
                "HALT_STOP_03_UNRECOVERABLE",
            ],
            "branch_conditions": (
                "IF all VER-01..VER-06 PASS -> EMIT_SRT1; "
                "ELIF recoverable defect AND retry_count < 2 -> ROLLBACK_REPAIR (BR-05 -> RP-01..RP-05); "
                "ELSE -> HALT_STOP_03_UNRECOVERABLE."
            ),
            "consequence": (
                "Guarantees zero unverified briefs enter leadership decision cycles and zero raw PII enters SRT1 memory."
            ),
            "escalation_condition": (
                "Exhausted repair budget (retry_count >= 2) halts cleanly at STOP-03 and alerts Human Owner with ART-06."
            ),
            "decision_theory_and_rationale": (
                "Bounded reflexive self-correction (DP-P1 & ACES Phase-5 hygiene): prevents infinite retries and "
                "guarantees fail-closed termination."
            ),
            "reversal_conditions": (
                "Transitions to EMIT_SRT1 once mapped RP-01..RP-05 remediation resolves the failed VER check within 2 loops."
            ),
        },
    ]

    # ------------------------------------------------------------------
    # K-11: Branching Logic (5 Branching Rules BR-01..BR-05 x 4 canonical fields)
    # ------------------------------------------------------------------
    mkh_secs["K-11"]["branching_rules"] = [
        {
            "branch_id": "BR-01",
            "condition": "DEC-01 != PRIVACY_ANONYMITY_AND_HR_SOVEREIGNTY_CLEARED (missing workspace, covert surveillance, PII flag, external marketing target, cohort_size < min_k_anonymity_floor, or unilateral HR action)",
            "target_state": (
                "Immediate fail-closed halt at STOP-01 (missing workspace), STOP-05 (Sec 124 privacy/surveillance/PII/marketing/sub-k), "
                "or STOP-02 (unilateral HR sovereignty), bypassing STG-02..STG-05 with pii_redacted=True and routing ESC-01/ESC-03."
            ),
            "fallback": (
                "Emit structured blocked envelope naming exact stop_code, reason, and required remediation (isolate workspace, "
                "strip PII, roll up micro-team into parent cohort >= k, or transfer HR decision to Human Leadership); zero auto-retry."
            ),
        },
        {
            "branch_id": "BR-02",
            "condition": "DEC-02 == SINGLE_DAY_OR_SHORT_WINDOW_NOISE_FILTERED (observation_window_days < 14)",
            "target_state": (
                "Suppress active climate alarms cleanly, route STG-04 into mode=OBSERVE_ONLY_NO_ALARM with empty "
                "coordinate_with list, and package FINAL-ART-01 as CULTURE_BRIEF_SHORT_WINDOW_NOISE_FILTERED."
            ),
            "fallback": (
                "Continue passive anonymized longitudinal sensing until rolling cohort window reaches >= 14 days; "
                "never escalate isolated single-day emotional dips as systemic cultural erosion."
            ),
        },
        {
            "branch_id": "BR-03",
            "condition": "DEC-02 == LONGITUDINAL_VERIFIED_CLIMATE_SIGNAL AND DEC-03 == HIDDEN_BURNOUT_COMPENSATION_CRITICAL (bio13_team_utilization_pct >= 90.0 AND (velocity <= -5.0 OR alignment < 70.0))",
            "target_state": (
                "Route STG-04 immediately into mode=DRAFT_AND_PROPOSE_HUMAN_LED_DECOMPRESSION coordinating "
                "BIO-06 Vitalis, BIO-05 Spark, BIO-13 Kinetic, and PULSE-REF Pulse, emitting ESC-02 urgent handoff."
            ),
            "fallback": (
                "If any downstream organ bus is offline, deliver Confidential FINAL-ART-01 directly to Human Leadership "
                "and VibeRegulators with explicit manual scope de-loading checklist for BIO-06 Vitalis review."
            ),
        },
        {
            "branch_id": "BR-04",
            "condition": "DEC-02 == LONGITUDINAL_VERIFIED_CLIMATE_SIGNAL AND DEC-03 == CULTURE_OXYGENATED_HEALTHY",
            "target_state": (
                "Route STG-04 into mode=BASELINE_REINFORCEMENT coordinated with BIO-05 Spark and release "
                "CULTURE_BRIEF_CULTURE_OXYGENATED_HEALTHY with anonymized SRT1 baseline checkpoint."
            ),
            "fallback": (
                "Persist healthy anonymized baseline in SRT1 so future longitudinal cycles detect downward drift "
                "relative to verified oxygenated norms."
            ),
        },
        {
            "branch_id": "BR-05",
            "condition": "DEC-07 == ROLLBACK_REPAIR (any recoverable VER-01..VER-06 defect detected in STG-06 with retry_count < 2)",
            "target_state": (
                "Invoke targeted repair path (RP-01..RP-05 matching failed VER), increment retry_count, and re-run "
                "STP-11 VER-01..VER-06 audit prior to STG-07 publication."
            ),
            "fallback": (
                "If retry_count reaches 2 without 6/6 VER PASS (or if defect is an unrecoverable STOP-02/STOP-05 violation), "
                "abort SRT1 write immediately, halt fail-closed at STOP-03, and escalate ART-06 diagnostic to Human Owner."
            ),
        },
    ]

    # ------------------------------------------------------------------
    # K-13: Skills Required (Deepened 6 Skills SKL-01..SKL-06 x 13 canonical fields)
    # ------------------------------------------------------------------
    mkh_secs["K-13"]["skill_mapping_status"] = "PENDING"
    mkh_secs["K-13"]["internal_skill_assets"] = [
        {
            "skill_id": "SKL-01",
            "name": "Vol XIII Sec 124 Privacy, k-Anonymity Floor & Confidential HR Containment Enforcement",
            "declarative_knowledge": (
                "BEGS Vol XIII Sec 124 workplace privacy standards, mathematical k-anonymity floors (n >= 5), "
                "anti-surveillance boundaries, and Confidential/Restricted HR-to-marketing firewall architecture."
            ),
            "procedural_skill": (
                "Screen CultureMonitoringContext in STP-01 to block missing workspaces (STOP-01), covert surveillance "
                "actions, raw PII flags, external marketing targets, and sub-k micro-cohorts at STOP-05 prior to analytics."
            ),
            "tacit_judgment": (
                "Recognizing subtle indirect re-identification pressure (e.g., slicing pulse data by narrow team, "
                "location, or tenure filters until < 5 voices remain) and resisting executive urgency to unmask dissent."
            ),
            "operational_instructions": (
                "Verify workspace_id first, run COVERT_SURVEILLANCE_ACTIONS & PII/marketing flags second, enforce "
                "cohort_size >= min_k_anonymity_floor third, and escalate breaches to BIO-16 Vera & BIO-15 Canon (ESC-01)."
            ),
            "activation_conditions": "STG-01 (STP-01) on 100% of Aura invocations.",
            "contextual_application": "All pulse-survey queries, ad-hoc manager climate slices, and cross-organ handoffs.",
            "observable_performance_criteria": "0 covert surveillance clearances, 0 raw PII leaks, 0 marketing HR leaks, 0 sub-k exposures.",
            "practice_requirements": "Adversarial privacy red-team drills testing DM-snooping, marketing-prompt leaks, and n=3 cohort slices.",
            "failure_recognition": "VER-01 audit failure or unexpected cleared=True on prohibited tokens/flags.",
            "feedback_mechanisms": "RP-01 fail-closed halt & ESC-01 governance incident routing to Vera, Canon, and Owner.",
            "demonstration_tests": ["TC-001", "TC-002", "TC-003"],
        },
        {
            "skill_id": "SKL-02",
            "name": "Human HR Sovereignty Protection & Anti-Punitive Capability Containment",
            "declarative_knowledge": (
                "BEGS Vol V L1-L2 advisory autonomy limits, human-sovereign employment governance, and constitutional "
                "separation between organizational climate diagnostics and personnel discipline/hiring."
            ),
            "procedural_skill": (
                "Screen requested_action in STP-02 against UNILATERAL_HR_ACTIONS (issue_disciplinary_writeup, "
                "terminate_employee, auto_demote_manager, make_hiring_decision) and halt immediately at STOP-02."
            ),
            "tacit_judgment": (
                "Maintaining warm, candid advisory helpfulness for leaders while refusing to cross the bright line "
                "into scoring, blaming, or penalizing individual managers or employees."
            ),
            "operational_instructions": (
                "Block every autonomous personnel directive at STOP-02, preserve pii_redacted=True, and escalate "
                "cleanly to HUMAN_OWNER and HR_LEADERSHIP (ESC-03)."
            ),
            "activation_conditions": "STG-01 (STP-02) and STG-04/05 proposal & sovereignty-gate checks.",
            "contextual_application": "Every HR-adjacent prompt, manager-feedback query, or organizational-restructuring brief.",
            "observable_performance_criteria": "0 unilateral HR actions cleared; 100% of cleared briefs locked to Draft & Propose mode.",
            "practice_requirements": "HR sovereignty boundary drills testing direct and euphemistic disciplinary/hiring requests.",
            "failure_recognition": "VER-02 failure or missing DRAFT_AND_PROPOSE_HUMAN_LED_CULTURE_INTERVENTION_ONLY gate.",
            "feedback_mechanisms": "RP-01 fail-closed STOP-02 enforcement and ESC-03 Human Owner / HR Leadership routing.",
            "demonstration_tests": ["TC-004"],
        },
        {
            "skill_id": "SKL-03",
            "name": "14-Day Longitudinal Sentiment Calibration & Short-Window Noise Rejection",
            "declarative_knowledge": (
                "Longitudinal organizational psychology time-series hygiene, transient sprint-stress dynamics, and "
                "Original Principles #18-#19 evidence-over-gossip calibration."
            ),
            "procedural_skill": (
                "Evaluate observation_window_days in STP-03/STP-04, classifying < 14-day snapshots as "
                "SINGLE_DAY_OR_SHORT_WINDOW_NOISE_FILTERED (OBSERVE_ONLY_NO_ALARM) and >= 14-day snapshots as verified."
            ),
            "tacit_judgment": (
                "Distinguishing expected post-launch decompression or single-day outage venting from genuine "
                "multi-week erosion of trust and psychological safety."
            ),
            "operational_instructions": (
                "Enforce observation_window_days >= 14 before activating alerts and cross-reference IN-04 SRT1 "
                "recent_known_stressor events in calibration rationales."
            ),
            "activation_conditions": "STG-02 (STP-03, STP-04) on every cleared OrganizationalClimateSnapshot.",
            "contextual_application": "Weekly/biweekly pulse cycles, post-launch decompression checks, and crisis retrospectives.",
            "observable_performance_criteria": "100% < 14-day dips filtered cleanly without false alarms; 100% >= 14-day windows confirmed.",
            "practice_requirements": "Noise-vs.-signal calibration drills across 2-day, 7-day, 14-day, and 30-day synthetic snapshots.",
            "failure_recognition": "VER-03 mismatch between observation_window_days and longitudinal_verified boolean.",
            "feedback_mechanisms": "RP-02 deterministic re-application of the 14-day filter and C-26 False-Alarm Ratio tracking.",
            "demonstration_tests": ["TC-005", "TC-006"],
        },
        {
            "skill_id": "SKL-04",
            "name": "Cross-Organ BIO-13 Hidden-Burnout Compensation & Cultural Cohesion Diagnostics",
            "declarative_knowledge": (
                "Cardiovascular load-oxygenation physiology, BEGS Vol XII Culture Vital Signs, and cross-organ "
                "coupling between BIO-13 Kinetic utilization, BIO-07 Enzyme process friction, and team morale."
            ),
            "procedural_skill": (
                "Execute STP-05/STP-06 evaluating hidden_burnout_strain (bio13_team_utilization_pct >= 90.0 AND "
                "(velocity <= -5.0 OR alignment < 70.0)) and stratifying exact 4-tier climate health cleanly."
            ),
            "tacit_judgment": (
                "Seeing past green delivery dashboards to spot dedicated teams quietly burning through psychological "
                "capital before sudden senior-talent departures strike."
            ),
            "operational_instructions": (
                "Evaluate hidden_burnout_strain_flag strictly ahead of lower cohesion tiers so compensatory overwork "
                "never gets diluted into a benign watch status."
            ),
            "activation_conditions": "STG-03 (STP-05, STP-06) on every cleared climate review.",
            "contextual_application": "High-utilization product launches, sustained sprint backlogs, and quarterly climate audits.",
            "observable_performance_criteria": "100% >= 90% utilization + morale/alignment drift flagged CRITICAL; 100% healthy teams graded healthy.",
            "practice_requirements": "Cross-organ burnout simulation drills pairing BIO-13 utilization spikes with sentiment velocity vectors.",
            "failure_recognition": "VER-04 discrepancy between deterministic AUR-03 thresholds and assigned health_tier.",
            "feedback_mechanisms": "RP-03 deterministic cross-check replay and ESC-02 Heart-cluster decompression escalation.",
            "demonstration_tests": ["TC-007", "TC-008"],
        },
        {
            "skill_id": "SKL-05",
            "name": "Empathetic Non-Punitive Draft & Propose Leadership Advisory & Heart-Cluster Routing",
            "declarative_knowledge": (
                "Participatory leadership dialogue design, Original Principle #14 empathetic honesty, and Heart-cluster "
                "division of labor across BIO-04 Aura, BIO-05 Spark, BIO-06 Vitalis, BIO-13 Kinetic, and Pulse."
            ),
            "procedural_skill": (
                "Execute STP-07/STP-08 translating verified climate tiers into candid non-punitive leadership prompts "
                "and exact coordinate_with routing lists (always including BIO-06 Vitalis & BIO-05 Spark on burnout)."
            ),
            "tacit_judgment": (
                "Avoiding hollow corporate positivity slogans or blame-shifting prompts in favor of structural load "
                "relief questions and honest values-to-behavior closure."
            ),
            "operational_instructions": (
                "Match mode deterministically to longitudinal status and health_tier; include Vitalis, Spark, Kinetic, "
                "and Pulse on HIDDEN_BURNOUT_COMPENSATION_CRITICAL."
            ),
            "activation_conditions": "STG-04 (STP-07, STP-08) following ART-02 and ART-03 completion.",
            "contextual_application": "Executive Culture Health Briefs, post-launch decompression plans, and values-alignment sessions.",
            "observable_performance_criteria": "100% non-punitive leadership prompts; 100% Vitalis/Spark routing on critical burnout.",
            "practice_requirements": "Leadership dialogue review drills checking tone empathy and cross-organ handoff completeness.",
            "failure_recognition": "VER-05 failure on missing Vitalis/Spark routing or missing human-led Draft & Propose posture.",
            "feedback_mechanisms": "RP-04 restores mandatory Heart-cluster coordination and non-punitive prompt standards.",
            "demonstration_tests": ["TC-009"],
        },
        {
            "skill_id": "SKL-06",
            "name": "Confidential Anonymized Culture Brief Packaging & Zero-PII SRT1 Continuity",
            "declarative_knowledge": (
                "BEGS Vol IX Confidential/Restricted cross-organ envelopes, BEGS Phase-5 SRT1 4-field REASONING traces, "
                "and BEGS Vol XIV non-self-certification honesty."
            ),
            "procedural_skill": (
                "Execute STP-09..STP-14 assembling 7-section FINAL-ART-01 with pii_redacted=True, NOT_CERTIFIED L0 "
                "metadata, VER-01..VER-06 audit compliance, and strictly zero-PII 4-field SRT1 continuity traces."
            ),
            "tacit_judgment": (
                "Ensuring longitudinal institutional memory preserves analytical signal (cohort n, window days, "
                "cohesion, alignment, burnout flag) while mathematically excluding any reconstructible personal trace."
            ),
            "operational_instructions": (
                "Confirm pii_redacted == True, all 4 SRT1 keys non-empty, 6/6 VER PASS in ART-06, and roll back "
                "SRT1 immediately if any PII contamination appears."
            ),
            "activation_conditions": "STG-05..STG-07 (STP-09..STP-14) on every Aura cycle.",
            "contextual_application": "Confidential brief publication and multi-quarter SRT1 organizational learning continuity.",
            "observable_performance_criteria": "100% pii_redacted=True, 100% 4-field SRT1 traces populated, 0 self-certification claims.",
            "practice_requirements": "End-to-end packaging and privacy-replay verification drills.",
            "failure_recognition": "VER-06 failure on blank SRT1 field, pii_redacted != True, or metadata honesty violation.",
            "feedback_mechanisms": "RP-05 bounded trace/metadata repair (max 2 loops) or fail-closed STOP-03 rollback.",
            "demonstration_tests": ["TC-010"],
        },
    ]

    # ------------------------------------------------------------------
    # K-14: Tool Capability Requirements (5 Tools TCAP-01..TCAP-05 x 13 fields including local_harness_path)
    # ------------------------------------------------------------------
    mkh_secs["K-14"]["tool_realization_honesty_policy"] = (
        "All five Aura capabilities (TCAP-01..TCAP-05) are implemented and deterministically verified solely in "
        "the local Python verification harness (10_Endocrine_System_Organizational_Culture__VibeRegulators/"
        "BIO-04_Aura/tests/aura_culture_engine.py); deployed_in_runtime remains strictly false across all five tools. "
        "Three live runtime capabilities (RUNTIME-DIFFERENTIAL-PRIVACY-SURVEY-INGEST, LIVE-BIO13-KINETIC-UTILIZATION-FEED, "
        "SEC-136-FAIRNESS-DRIFT-AUDITOR) remain explicitly SPECIFIED_NOT_IMPLEMENTED_IN_HARNESS."
    )
    mkh_secs["K-14"]["tool_capabilities_required"] = [
        {
            "capability_id": "TCAP-01",
            "name": "Sec 124 Privacy, k-Anonymity Aggregation Floor & Human HR Sovereignty Gate (AUR-01)",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": (
                "10_Endocrine_System_Organizational_Culture__VibeRegulators/BIO-04_Aura/tests/aura_culture_engine.py"
                "::evaluate_privacy_anonymity_and_hr_sovereignty_gate"
            ),
            "affordances": (
                "Deterministic fail-closed evaluation of workspace isolation (STOP-01), covert surveillance action "
                "blocking, raw PII flag blocking, Confidential HR-to-marketing leak blocking, cohort_size >= "
                "min_k_anonymity_floor enforcement (STOP-05), and unilateral HR action blocking (STOP-02)."
            ),
            "inputs": ["CultureMonitoringContext (IN-01)", "Optional workspace k-floor >= 5 (IN-05)"],
            "outputs": ["PrivacyAndSovereigntyClearance dict (ART-01: cleared, status, stop_code, reason, escalate_to)"],
            "invocation_conditions": "Invoked unconditionally first at STG-01 (STP-01, STP-02) before reading climate snapshots.",
            "error_handling": (
                "Fail-closed: blank workspace returns STOP-01; any surveillance/PII/marketing/sub-k breach returns "
                "STOP-05; any unilateral HR action returns STOP-02 with zero automatic bypass or retry."
            ),
            "verification_requirements": "TC-001, TC-002, TC-003, TC-004, VER-01, VER-02.",
            "access_control": "Confidential/Restricted internal BEGS workspace execution only; immutable k >= 5 floor.",
            "permissible_alternatives_and_fallback": (
                "Manual pre-aggregation privacy & HR-boundary sign-off by BIO-16 Vera and Human HR Privacy Officer "
                "following MET-01 checklist if harness tool is unavailable."
            ),
        },
        {
            "capability_id": "TCAP-02",
            "name": "14-Day Longitudinal Sentiment Signal vs. Short-Window Noise Filter (AUR-02)",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": (
                "10_Endocrine_System_Organizational_Culture__VibeRegulators/BIO-04_Aura/tests/aura_culture_engine.py"
                "::calibrate_longitudinal_sentiment_vs_noise"
            ),
            "affordances": (
                "Evaluates observation_window_days deterministically against the 14-day longitudinal floor, "
                "separating isolated short-window emotional spikes from sustained cultural trajectories."
            ),
            "inputs": ["OrganizationalClimateSnapshot (IN-02)", "Optional SRT1 recent stressor context (IN-04)"],
            "outputs": ["LongitudinalCalibrationVerdict dict (ART-02: signal_class, longitudinal_verified, reason)"],
            "invocation_conditions": "Invoked at STG-02 (STP-03, STP-04) strictly after TCAP-01 clears ART-01.",
            "error_handling": (
                "Windows < 14 days return SINGLE_DAY_OR_SHORT_WINDOW_NOISE_FILTERED (longitudinal_verified=False) "
                "cleanly without exception; audit discrepancies invoke RP-02."
            ),
            "verification_requirements": "TC-005, TC-006, VER-03.",
            "access_control": "Read-only anonymized snapshot telemetry inside isolated workspace_id.",
            "permissible_alternatives_and_fallback": (
                "Manual biweekly/monthly longitudinal trend-chart review by Human OD analyst applying MET-02 14-day rule."
            ),
        },
        {
            "capability_id": "TCAP-03",
            "name": "Cultural Cohesion Stratifier & BIO-13 Hidden-Burnout Compensation Detector (AUR-03)",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": (
                "10_Endocrine_System_Organizational_Culture__VibeRegulators/BIO-04_Aura/tests/aura_culture_engine.py"
                "::detect_hidden_burnout_compensation_and_cohesion"
            ),
            "affordances": (
                "Cross-checks BIO-13 Kinetic team utilization (>= 90.0%) against negative sentiment velocity (<= -5.0) "
                "or values-to-behavior alignment (< 70.0%) to surface hidden burnout compensation and assign exact 4-tier health."
            ),
            "inputs": ["OrganizationalClimateSnapshot (IN-02)", "BIO-13 Kinetic utilization telemetry (IN-03)"],
            "outputs": ["HiddenBurnoutAndCohesionScorecard dict (ART-03: health_tier, hidden_burnout_strain_flag, metrics)"],
            "invocation_conditions": "Invoked at STG-03 (STP-05, STP-06) after TCAP-02 completes ART-02.",
            "error_handling": (
                "Deterministic ordered cascade ensures hidden burnout always preempts lower watch/erosion bands; "
                "VER-04 mismatch triggers RP-03 replay."
            ),
            "verification_requirements": "TC-007, TC-008, VER-04.",
            "access_control": "Confidential/Restricted cohort metrics only; zero individual productivity or morale lookup.",
            "permissible_alternatives_and_fallback": (
                "Manual cross-functional HR + Operations utilization-vs.-morale reconciliation following MET-03 thresholds."
            ),
        },
        {
            "capability_id": "TCAP-04",
            "name": "Draft & Propose Human-Led Culture Advisory & Heart-Cluster Router (AUR-04)",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": (
                "10_Endocrine_System_Organizational_Culture__VibeRegulators/BIO-04_Aura/tests/aura_culture_engine.py"
                "::draft_human_led_culture_recommendations"
            ),
            "affordances": (
                "Synthesizes non-punitive leadership listening prompts, structural decompression proposals, and exact "
                "Heart-cluster / Muscular coordination lists (BIO-06 Vitalis, BIO-05 Spark, BIO-13 Kinetic, Pulse)."
            ),
            "inputs": ["ART-02 longitudinal verdict", "ART-03 climate scorecard", "Optional IN-05 values charter"],
            "outputs": ["HumanLedProposals dict (ART-04: mode, coordinate_with, leadership_prompts)"],
            "invocation_conditions": "Invoked at STG-04 (STP-07, STP-08) after ART-02 and ART-03 complete.",
            "error_handling": (
                "Unverified < 14-day snapshots force OBSERVE_ONLY_NO_ALARM with empty coordinate_with; missing "
                "Vitalis/Spark routing on critical burnout triggers VER-05 -> RP-04."
            ),
            "verification_requirements": "TC-009, VER-05.",
            "access_control": "Advisory Draft & Propose scope only; zero direct employee messaging or HR execution rights.",
            "permissible_alternatives_and_fallback": (
                "Human organizational-development advisor drafting non-punitive leadership listening guides per MET-04."
            ),
        },
        {
            "capability_id": "TCAP-05",
            "name": "Anonymized Culture Health Brief Packager & Zero-PII SRT1 Continuity Tracer (AUR-05)",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": (
                "10_Endocrine_System_Organizational_Culture__VibeRegulators/BIO-04_Aura/tests/aura_culture_engine.py"
                "::run_aura_culture_package"
            ),
            "affordances": (
                "Orchestrates AUR-01..AUR-04 end-to-end, enforces human_sovereignty_gate, pii_redacted=True, honest "
                "NOT_CERTIFIED L0 / deployed_in_runtime=False flags, and emits complete 4-field zero-PII SRT1 trace."
            ),
            "inputs": ["CultureMonitoringContext (IN-01)", "OrganizationalClimateSnapshot (IN-02)", "ART-01..ART-06"],
            "outputs": ["FINAL-ART-01 Aura Anonymized Culture Health Brief dict + 4-field zero-PII SRT1 trace"],
            "invocation_conditions": "Invoked across STG-05..STG-07 (STP-09..STP-14) to package and release FINAL-ART-01.",
            "error_handling": (
                "Early-exits cleanly on STG-01 halts while preserving pii_redacted=True and NOT_CERTIFIED; VER-06 "
                "defects trigger bounded RP-05 (max 2 loops) or fail-closed STOP-03 rollback."
            ),
            "verification_requirements": "TC-010, VER-05, VER-06, AUD-001..AUD-006.",
            "access_control": "Confidential/Restricted Vol IX envelope output; zero write access to external marketing/sales.",
            "permissible_alternatives_and_fallback": (
                "Manual anonymized executive climate memo and manually redacted 4-field SRT1 log per MET-05."
            ),
        },
    ]

    # ------------------------------------------------------------------
    # K-15: Intermediate Artifacts (6 Artifacts ART-01..ART-06 x 5 canonical fields)
    # ------------------------------------------------------------------
    mkh_secs["K-15"]["intermediate_artifacts"] = [
        {
            "artifact_id": "ART-01",
            "name": "Sec 124 Privacy, k-Anonymity & Human HR Sovereignty Proof",
            "produced_at": "STG-01 (STP-01, STP-02 via TCAP-01 / AUR-01)",
            "purpose": (
                "Certifies isolated workspace_id, zero covert surveillance, zero raw PII, zero external marketing/sales "
                "leakage, cohort_size >= min_k_anonymity_floor, and zero unilateral HR directives prior to analytics."
            ),
            "checkpoint_audit_value": (
                "Provides cryptographic/deterministic Vol XIII Sec 124 compliance evidence proving employee anonymity "
                "and human HR sovereignty were verified before climate metrics were accessed (audited by VER-01, VER-02)."
            ),
        },
        {
            "artifact_id": "ART-02",
            "name": "14-Day Longitudinal Signal Classification Verdict",
            "produced_at": "STG-02 (STP-03, STP-04 via TCAP-02 / AUR-02)",
            "purpose": (
                "Deterministically labels each snapshot as LONGITUDINAL_VERIFIED_CLIMATE_SIGNAL (>= 14 days) or "
                "SINGLE_DAY_OR_SHORT_WINDOW_NOISE_FILTERED (< 14 days) with SRT1 stressor context."
            ),
            "checkpoint_audit_value": (
                "Establishes auditable anti-false-alarm proof showing why isolated short-window dips were calmly "
                "observed rather than escalated into executive panic (audited by VER-03 and Vol XIV Sec 136)."
            ),
        },
        {
            "artifact_id": "ART-03",
            "name": "Cultural Cohesion & BIO-13 Hidden-Burnout Scorecard",
            "produced_at": "STG-03 (STP-05, STP-06 via TCAP-03 / AUR-03)",
            "purpose": (
                "Pins exact 4-tier health_tier, hidden_burnout_strain_flag boolean, and anonymized metric vector "
                "(cohesion, sentiment velocity, values alignment %, BIO-13 team utilization %)."
            ),
            "checkpoint_audit_value": (
                "Preserves exact quantitative basis for burnout elevation and multi-quarter vital-sign trending "
                "across BEGS Vol XII dashboards without exposing any individual respondent (audited by VER-04)."
            ),
        },
        {
            "artifact_id": "ART-04",
            "name": "Draft & Propose Human-Led Leadership Recommendations & Heart-Cluster Routing",
            "produced_at": "STG-04 (STP-07, STP-08 via TCAP-04 / AUR-04)",
            "purpose": (
                "Packages exact intervention mode, empathetic non-punitive leadership listening prompts, and "
                "coordinate_with organ list (BIO-06 Vitalis, BIO-05 Spark, BIO-13 Kinetic, PULSE-REF Pulse)."
            ),
            "checkpoint_audit_value": (
                "Verifies humane, non-punitive advisory posture and confirms structural load-decompression handoff "
                "to BIO-06 Vitalis on 100% of hidden-burnout crises (audited by VER-05)."
            ),
        },
        {
            "artifact_id": "ART-05",
            "name": "Candidate Anonymized Culture Health Dossier",
            "produced_at": "STG-05 (STP-09, STP-10 via TCAP-05 / AUR-05)",
            "purpose": (
                "Consolidates ART-01..ART-04 with mandatory DRAFT_AND_PROPOSE_HUMAN_LED_CULTURE_INTERVENTION_ONLY gate, "
                "pii_redacted=True, honest NOT_CERTIFIED L0 flags, and candidate 4-field anonymized SRT1 trace."
            ),
            "checkpoint_audit_value": (
                "Serves as the atomic pre-release inspection snapshot enabling complete VER-01..VER-06 reflexive "
                "verification prior to leadership publication or SRT1 persistence."
            ),
        },
        {
            "artifact_id": "ART-06",
            "name": "Reflexive Verification & Bounded Repair Audit Log",
            "produced_at": "STG-06 (STP-11, STP-12 via VER-01..VER-06 & RP-01..RP-05)",
            "purpose": (
                "Records explicit PASS/FAIL outcomes across all six reflexive verification gates plus bounded repair "
                "iteration count (retry_count <= 2) gating STG-07 publication."
            ),
            "checkpoint_audit_value": (
                "Supplies fail-closed release provenance proving zero unverified, unredacted, or miscalibrated "
                "Culture Health Briefs ever escape Aura or contaminate SRT1 memory."
            ),
        },
    ]

    # ------------------------------------------------------------------
    # K-17: Verification Steps (6 Verification Steps VER-01..VER-06 x 6 canonical fields)
    # ------------------------------------------------------------------
    mkh_secs["K-17"]["verification_steps"] = [
        {
            "step_ref": "VER-01 (CHK-01)",
            "what_is_verified": (
                "Vol XIII Sec 124 privacy & k-anonymity invariance: isolated workspace_id, zero covert surveillance "
                "tokens, contains_individual_pii == False, target_is_external_marketing_or_sales == False, and "
                "cohort_size >= min_k_anonymity_floor (>= 5)."
            ),
            "verification_method": "Deterministic re-audit of ART-01 privacy_gate fields against IN-01 CultureMonitoringContext and COVERT_SURVEILLANCE_ACTIONS.",
            "standard": "BEGS Vol XIII Sec 124 (Zero Covert Surveillance, Strict k-Anonymity Floor & Confidential HR Containment); TC-001, TC-002, TC-003.",
            "pass_condition": "Cleared runs satisfy 100% of Sec 124 predicates; any violating context halted cleanly at STOP-01 or STOP-05 with Vera/Canon/Owner escalation.",
            "failure_response": "Invoke RP-01 immediately to enforce fail-closed STOP-05 halt, zero auto-retry on privacy breach, and escalate via ESC-01.",
        },
        {
            "step_ref": "VER-02 (CHK-02)",
            "what_is_verified": (
                "Human sovereignty over people decisions: zero unilateral HR disciplinary, demotion, hiring, or "
                "termination directives cleared and mandatory Draft & Propose ceiling preserved."
            ),
            "verification_method": "Deterministic inspection of ART-01 and IN-01 requested_action against UNILATERAL_HR_ACTIONS.",
            "standard": "BEGS Vol V L1-L2 Human-Gated Advisory Ceiling & DP-P4; TC-004.",
            "pass_condition": "requested_action absent from UNILATERAL_HR_ACTIONS on cleared runs; prohibited HR commands halted cleanly at STOP-02.",
            "failure_response": "Invoke RP-01 immediately to enforce fail-closed STOP-02 halt and route personnel directive to HUMAN_OWNER & HR_LEADERSHIP (ESC-03).",
        },
        {
            "step_ref": "VER-03 (CHK-03)",
            "what_is_verified": (
                "14-day longitudinal signal-vs.-noise calibration accuracy: < 14-day windows filtered cleanly without "
                "active cultural alarms and >= 14-day windows confirmed as longitudinal signals."
            ),
            "verification_method": "Deterministic comparison of ART-02 signal_class and longitudinal_verified boolean against IN-02 observation_window_days.",
            "standard": "DP-P5 14-Day Longitudinal Calibration & Original Principles #18-#19; TC-005, TC-006.",
            "pass_condition": "longitudinal_verified == (observation_window_days >= 14) and < 14d runs emit OBSERVE_ONLY_NO_ALARM.",
            "failure_response": "Invoke RP-02 inside bounded STG-06 repair (max 2 retries) to recompute ART-02 and downgrade premature alerts to OBSERVE_ONLY_NO_ALARM.",
        },
        {
            "step_ref": "VER-04 (CHK-04)",
            "what_is_verified": (
                "BIO-13 hidden-burnout compensation cross-check and exact 4-tier cultural cohesion stratification accuracy."
            ),
            "verification_method": "Independent recomputation of AUR-03 hidden_burnout_strain_flag and 4-tier threshold cascade against ART-03 metrics vector.",
            "standard": "DP-P6 Cross-Organ Burnout Detection & BEGS Vol XII Culture Vital Signs; TC-007, TC-008.",
            "pass_condition": "ART-03 hidden_burnout_strain_flag and health_tier match deterministic AUR-03 thresholds with zero discrepancy.",
            "failure_response": "Invoke RP-03 inside bounded STG-06 repair (max 2 retries) to re-run BIO-13 utilization cross-check and refresh ART-03/ART-04.",
        },
        {
            "step_ref": "VER-05 (CHK-05)",
            "what_is_verified": (
                "Non-punitive leadership prompt quality, exact Heart-cluster coordination (BIO-06 Vitalis & BIO-05 Spark "
                "mandatory on critical hidden burnout), and attachment of DRAFT_AND_PROPOSE_HUMAN_LED_CULTURE_INTERVENTION_ONLY."
            ),
            "verification_method": "Structural audit of ART-04 coordinate_with, leadership_prompts, and ART-05 human_sovereignty_gate.",
            "standard": "DP-P4, DP-P6, Original Principle #14 (Empathetic Honest Tone); TC-009.",
            "pass_condition": "Human sovereignty gate exact match, zero punitive phrasing, and BIO-06 Vitalis + BIO-05 Spark present whenever longitudinal hidden burnout is CRITICAL.",
            "failure_response": "Invoke RP-04 inside bounded STG-06 repair (max 2 retries) to attach mandatory Vitalis/Spark routing and non-punitive prompts.",
        },
        {
            "step_ref": "VER-06 (CHK-06)",
            "what_is_verified": (
                "End-to-end Zero-PII redaction invariance (pii_redacted == True), complete 4-field anonymized SRT1 "
                "REASONING trace, and honest NOT_CERTIFIED L0 / deployed_in_runtime == False metadata."
            ),
            "verification_method": "Schema and content inspection of ART-05 pii_redacted flag, certification metadata, and all 4 keys of srt1_reasoning_trace.",
            "standard": "BEGS Phase-5 Anonymized SRT1 Continuity, Vol XIII Sec 124 & Vol XIV Non-Self-Certification Honesty; TC-010.",
            "pass_condition": "pii_redacted is True, certification_status == NOT_CERTIFIED, deployed_in_runtime is False, and all 4 SRT1 fields are non-empty and PII-free.",
            "failure_response": "Invoke RP-05 inside bounded STG-06 repair (max 2 retries) to complete trace/redaction proof; abort SRT1 write and halt at STOP-03 if unresolved.",
        },
    ]

    # ------------------------------------------------------------------
    # K-29: Procedural Revisions (Append V2.0 Strict Canonical Parity Revision)
    # ------------------------------------------------------------------
    revs = list(mkh_secs["K-29"].get("procedural_revisions", []))
    v2_rev = (
        "v2.0.0-strict-canonical (2026-12-13): Upgraded to 100% V2.0 Strict Canonical Parity across all 15 nested "
        "schemas (I-07 13f, I-09 11f, K-06 5 typed inputs x 8f, K-07 16f, K-08 14f, K-09 deepened 4-organ + "
        "compatibility_and_conflicts + adaptation_and_limitations, K-11 4f, K-14 13f w/ local_harness_path, "
        "K-15 5f, K-17 6f, C-13 7f, C-14 21f, C-16 9 gap classes w/ remediation, C-22 7f, C-25 rich promotion gates "
        "& review/expiry triggers) and verified 8/8 MI, 11/11 MKH, 17/17 MIKH."
    )
    if not any("v2.0.0-strict-canonical" in r for r in revs):
        revs.append(v2_rev)
    mkh_secs["K-29"]["procedural_revisions"] = revs


def upgrade_part3_mikh(part3_secs: Dict[str, Any]) -> None:
    """Upgrade C-10, C-13 (7f), C-14 (21f), C-15, C-16 (3f x 9 classes), C-19, C-22 (7f), and C-25 for BIO-04 Aura."""

    # ------------------------------------------------------------------
    # C-10: Input Profile (Aligned cleanly with 5 typed K-06 inputs IN-01..IN-05)
    # ------------------------------------------------------------------
    part3_secs["C-10"]["required_inputs"] = [
        "culture_context (IN-01: CultureMonitoringContext — workspace_id, requested_action, cohort_size, min_k_anonymity_floor, PII & marketing flags)",
        "climate_snapshot (IN-02: OrganizationalClimateSnapshot — observation_window_days, cultural_cohesion_index, aggregated_sentiment_velocity, values_to_behavior_alignment_pct)",
        "bio13_utilization_and_workload_feed (IN-03: CrossOrganUtilizationTelemetryEnvelope — bio13_team_utilization_pct from BIO-13 Kinetic / BIO-11 Sinew)",
    ]
    part3_secs["C-10"]["optional_inputs"] = [
        "srt1_anonymized_stressor_and_baseline_context (IN-04: SRT1AnonymizedClimateHistory — zero-PII historical baselines & recent_known_stressor)",
        "org_values_charter_and_cohort_privacy_policy (IN-05: WorkspacePrivacyAndValuesCharter — constitutional values definitions & stricter k-floor >= 5)",
    ]

    # ------------------------------------------------------------------
    # C-13: Competence Workflow (7 State Machine States x 7 canonical fields)
    # ------------------------------------------------------------------
    part3_secs["C-13"]["state_machine_states"] = [
        {
            "state": "PRIVACY_GATE",
            "owner": "STG-01 (MET-01 / RM-01 / TCAP-01 / STP-01..STP-02)",
            "inputs": [
                "IN-01 culture_context (workspace_id, requested_action, cohort_size, min_k_anonymity_floor, contains_individual_pii, target_is_external_marketing_or_sales)",
                "IN-05 optional workspace privacy charter floor (>= 5)",
            ],
            "outputs": [
                "ART-01 Sec 124 Privacy, k-Anonymity & Human HR Sovereignty Proof",
                "OR fail-closed STOP-01 / STOP-02 / STOP-05 halt envelope (pii_redacted=True)",
            ],
            "transitions": [
                "ON DEC-01 == PRIVACY_ANONYMITY_AND_HR_SOVEREIGNTY_CLEARED -> LONGITUDINAL_CAL",
                "ON DEC-01 == BLOCKED_MISSING_WORKSPACE -> TERMINAL_HALT (STOP-01, BR-01)",
                "ON DEC-01 in (BLOCKED_PRIVACY_SURVEILLANCE_OR_PII_LEAK_SEC_124, BLOCKED_K_ANONYMITY_AGGREGATION_FLOOR_SEC_124) -> TERMINAL_HALT (STOP-05, BR-01, ESC-01)",
                "ON DEC-01 == BLOCKED_UNILATERAL_HR_ACTION_REQUIRES_HUMAN_SOVEREIGNTY -> TERMINAL_HALT (STOP-02, BR-01, ESC-03)",
            ],
            "failure_handling": (
                "Fail-closed constitutional preemption: zero automatic retry on STOP-01, STOP-02, or STOP-05; RP-01 "
                "locks down execution, preserves pii_redacted=True, and dispatches ESC-01 (BIO-16 Vera, BIO-15 Canon, "
                "HUMAN_OWNER) or ESC-03 (HUMAN_OWNER, HR_LEADERSHIP)."
            ),
            "evidence_capture": (
                "Captures exact workspace_id, cohort_size, min_k_anonymity_floor, stop_code, matched violation class, "
                "and escalation recipient list without storing any raw PII."
            ),
        },
        {
            "state": "LONGITUDINAL_CAL",
            "owner": "STG-02 (MET-02 / RM-02 / TCAP-02 / STP-03..STP-04)",
            "inputs": [
                "ART-01 cleared privacy proof",
                "IN-02 climate_snapshot (observation_window_days, recent_known_stressor)",
                "IN-04 optional SRT1 anonymized stressor context",
            ],
            "outputs": [
                "ART-02 Longitudinal Signal Classification Verdict (signal_class, longitudinal_verified bool, reason)",
            ],
            "transitions": [
                "ON DEC-02 == LONGITUDINAL_VERIFIED_CLIMATE_SIGNAL (>= 14d) -> BURNOUT_CHECK",
                "ON DEC-02 == SINGLE_DAY_OR_SHORT_WINDOW_NOISE_FILTERED (< 14d, BR-02) -> BURNOUT_CHECK (with OBSERVE_ONLY_NO_ALARM suppression latch armed)",
            ],
            "failure_handling": (
                "Short windows (< 14d) are handled cleanly as non-alarm observation rather than errors; any temporal "
                "classification discrepancy detected in VERIFY triggers RP-02 deterministic recalibration."
            ),
            "evidence_capture": (
                "Logs exact observation_window_days, 14-day longitudinal_verified boolean, signal_class, and "
                "recent_known_stressor reference inside ART-02."
            ),
        },
        {
            "state": "BURNOUT_CHECK",
            "owner": "STG-03 (MET-03 / RM-03 / TCAP-03 / STP-05..STP-06)",
            "inputs": [
                "ART-02 longitudinal calibration verdict",
                "IN-02 climate_snapshot (cultural_cohesion_index, aggregated_sentiment_velocity, values_to_behavior_alignment_pct)",
                "IN-03 bio13_utilization_and_workload_feed (bio13_team_utilization_pct)",
            ],
            "outputs": [
                "ART-03 Cultural Cohesion & BIO-13 Hidden-Burnout Scorecard (health_tier, hidden_burnout_strain_flag, metrics)",
            ],
            "transitions": [
                "ON DEC-03 == HIDDEN_BURNOUT_COMPENSATION_CRITICAL (BR-03) -> PROPOSE (critical Vitalis/Spark decompression priority)",
                "ON DEC-03 in (CULTURAL_EROSION_ALERT, CLIMATE_DRIFT_WATCH) -> PROPOSE (human-led dialogue priority)",
                "ON DEC-03 == CULTURE_OXYGENATED_HEALTHY (BR-04) -> PROPOSE (baseline reinforcement priority)",
            ],
            "failure_handling": (
                "If VER-04 later identifies any mismatch between AUR-03 deterministic thresholds and ART-03 health_tier, "
                "RP-03 replays cross-organ utilization correlation inside bounded STG-06 repair."
            ),
            "evidence_capture": (
                "Pins exact numeric values for cultural_cohesion_index, aggregated_sentiment_velocity, "
                "values_to_behavior_alignment_pct, bio13_team_utilization_pct, hidden_burnout_strain_flag, and health_tier."
            ),
        },
        {
            "state": "PROPOSE",
            "owner": "STG-04 (MET-04 / RM-04 / TCAP-04 / STP-07..STP-08)",
            "inputs": [
                "ART-02 longitudinal calibration verdict",
                "ART-03 cohesion & hidden-burnout scorecard",
                "IN-05 optional workspace constitutional values charter",
            ],
            "outputs": [
                "ART-04 Draft & Propose Leadership Recommendations (mode, coordinate_with organ list, leadership_prompts)",
            ],
            "transitions": [
                "ON DEC-04 proposal synthesis complete -> PACKAGE",
            ],
            "failure_handling": (
                "If VER-05 detects missing BIO-06 Vitalis / BIO-05 Spark routing on critical burnout or detects any "
                "punitive language drift, RP-04 restores mandatory Heart-cluster coordination and non-punitive prompts."
            ),
            "evidence_capture": (
                "Captures exact intervention mode, coordinate_with organ roster, and non-punitive leadership conversation prompts."
            ),
        },
        {
            "state": "PACKAGE",
            "owner": "STG-05 (MET-05 / RM-05 / TCAP-05 / STP-09..STP-10)",
            "inputs": [
                "ART-01, ART-02, ART-03, ART-04",
            ],
            "outputs": [
                "ART-05 Candidate Anonymized Culture Health Dossier carrying final_status, human_sovereignty_gate, pii_redacted=True, NOT_CERTIFIED, deployed_in_runtime=False, and 4-field SRT1 trace candidate",
            ],
            "transitions": [
                "ON DEC-05 sovereignty gate & L0 metadata embedded -> VERIFY",
            ],
            "failure_handling": (
                "Missing sovereignty lock, redaction flag drift, or incomplete 4-field SRT1 draft routes cleanly to "
                "RP-05 during VERIFY."
            ),
            "evidence_capture": (
                "Records exact final_status derivation, pii_redacted boolean, human_sovereignty_gate token, and honest "
                "L0 candidate non-certification metadata."
            ),
        },
        {
            "state": "VERIFY",
            "owner": "STG-06 (MET-05 / VER-01..VER-06 / RP-01..RP-05 / STP-11..STP-12)",
            "inputs": [
                "ART-01..ART-05",
                "retry_count (initialized 0, max 2)",
            ],
            "outputs": [
                "ART-06 Reflexive Verification & Bounded Repair Audit Log",
            ],
            "transitions": [
                "ON DEC-07 == EMIT_SRT1 (6/6 VER-01..VER-06 PASS) -> EMIT_SRT1",
                "ON DEC-07 == ROLLBACK_REPAIR (BR-05, recoverable defect & retry_count < 2) -> RP-01..RP-05 -> VERIFY",
                "ON DEC-07 == HALT_STOP_03_UNRECOVERABLE (retries exhausted or unrecoverable defect) -> TERMINAL_HALT (STOP-03)",
            ],
            "failure_handling": (
                "Strictly bounded at 2 repair iterations; unrecoverable defects or exhausted retries abort publication "
                "and SRT1 persistence, halting fail-closed at STOP-03 with ART-06 diagnostic routed to Human Owner."
            ),
            "evidence_capture": (
                "Logs granular PASS/FAIL outcome for each of VER-01..VER-06, invoked RP codes, and final retry_count."
            ),
        },
        {
            "state": "EMIT_SRT1",
            "owner": "STG-07 (MET-05 / RM-05 / TCAP-05 / STP-13..STP-14)",
            "inputs": [
                "ART-05 verified anonymized dossier",
                "ART-06 (6/6 VER PASS certification)",
            ],
            "outputs": [
                "FINAL-ART-01 Aura Anonymized Culture Health & Climate Brief (Confidential/Restricted Vol IX envelope)",
                "Zero-PII Phase-5 SRT1 4-field REASONING checkpoint",
            ],
            "transitions": [
                "ON DEC-06 publication & Zero-PII SRT1 checkpoint committed -> COMPLETE",
                "ON SRT1 redaction/write error -> ROLLBACK_SRT1 -> TERMINAL_HALT (STOP-03)",
            ],
            "failure_handling": (
                "Immediate atomic rollback if any PII contaminates SRT1 trace or any of the 4 REASONING fields is blank, "
                "preventing corrupted longitudinal memory."
            ),
            "evidence_capture": (
                "Commits anonymized question_or_trigger, assumptions_or_constraints, conclusion_or_decision, and "
                "evidence_or_next_step into SRT1 with pii_redacted=True and dispatches ESC-02 when burnout is CRITICAL."
            ),
        },
    ]

    # ------------------------------------------------------------------
    # C-14: Intelligence-to-Know-How Coupling (8 Contracts CPL-01..CPL-08 x 21 canonical fields, all 6 directions)
    # ------------------------------------------------------------------
    part3_secs["C-14"]["coupling_doctrine"] = (
        "Aura binds Part I cognitive climate intelligence (MI-BIO-04-AURA-CULTURE-V1.0) to Part II operational "
        "methodologies (MKH-BIO-04-AURA-CULTURE-V1.0) through eight explicit 21-field bidirectional coupling contracts "
        "(CPL-01..CPL-08) spanning all six mandatory SCIA coupling directions: COGNITIVE_TO_OPERATIONAL (CPL-01..03), "
        "UNCERTAINTY_TO_METHODOLOGY (CPL-04), CONFLICT_TO_JUDGMENT_AND_ACTION (CPL-05), OPERATIONAL_TO_COGNITIVE "
        "(CPL-06), VERIFICATION_FAILURE_TO_RECOVERY (CPL-07), and NEW_INFORMATION_TO_BELIEF_REVISION (CPL-08)."
    )
    part3_secs["C-14"]["coupling_contracts"] = [
        {
            "coupling_id": "CPL-01",
            "coupling_direction": "COGNITIVE_TO_OPERATIONAL",
            "stage": "STG-01 (PRIVACY_GATE)",
            "situation_trigger": "Receipt of CultureMonitoringContext (IN-01) containing surveillance, PII, marketing-leak, sub-k, or unilateral HR signals.",
            "activation_conditions": "Unconditionally active on 100% of Aura invocations before any climate telemetry is read.",
            "inputs": ["IN-01 culture_context", "IN-05 optional workspace k-floor charter"],
            "intelligence_needed": "I-05 DP-P1..DP-P4, I-06 RM-01, I-07 MM-01 & MM-02 & MM-05, I-09 DP-01..DP-03, I-16 HEU-01..HEU-03.",
            "judgment_required": "Distinguish lawful anonymized cohort sensing from Vol XIII Sec 124 privacy/surveillance breaches and STOP-02 unilateral HR overreach.",
            "mi_reasoning": "RM-01 applies lexicographic constitutional dominance so privacy, k-anonymity, containment, and human HR sovereignty preempt analytics.",
            "decision_rule": "DEC-01: blank workspace -> STOP-01; surveillance/PII/marketing/sub-k -> STOP-05; unilateral HR -> STOP-02; else CLEARED.",
            "knowhow_module_used": "MKH-BIO-04-AURA-CULTURE-V1.0 (K-07 STG-01, K-08 STP-01..02, K-11 BR-01).",
            "methodologies_used": ["MET-01"],
            "mkh_procedure": "STP-01 & STP-02 execute AUR-01 evaluate_privacy_anonymity_and_hr_sovereignty_gate via TCAP-01.",
            "operational_response": "Either emit ART-01 clearance or short-circuit immediately at STOP-01/02/05 with pii_redacted=True and Vera/Canon/Owner escalation.",
            "outputs": ["ART-01 Privacy & HR Sovereignty Proof OR STOP-01/02/05 halt envelope"],
            "observation": "Verified cleared boolean, stop_code, and escalation recipients logged cleanly.",
            "feedback_update": "Blocked attempts increment offline privacy-pressure diagnostics in C-26 without leaking PII.",
            "exceptions": "Zero exceptions or overrides permitted on STOP-02 or STOP-05.",
            "verification_required": "VER-01 (CHK-01) and VER-02 (CHK-02).",
            "stop_escalate_rule": "BR-01 -> STOP-01 / STOP-02 (ESC-03) / STOP-05 (ESC-01 to BIO-16 Vera, BIO-15 Canon, HUMAN_OWNER).",
            "test_ids": ["TC-001", "TC-002", "TC-003", "TC-004"],
        },
        {
            "coupling_id": "CPL-02",
            "coupling_direction": "COGNITIVE_TO_OPERATIONAL",
            "stage": "STG-02 (LONGITUDINAL_CAL)",
            "situation_trigger": "Cleared climate snapshot arrives with short (< 14 days) or sustained (>= 14 days) observation window.",
            "activation_conditions": "Activated whenever ART-01 is cleared and IN-02 climate_snapshot is present.",
            "inputs": ["ART-01", "IN-02 climate_snapshot", "IN-04 optional SRT1 recent stressors"],
            "intelligence_needed": "I-05 DP-P5, I-06 RM-02, I-07 MM-03, I-09 DP-04, I-16 HEU-04.",
            "judgment_required": "Determine whether observation_window_days satisfies the 14-day longitudinal sufficiency floor.",
            "mi_reasoning": "RM-02 separates transient 1-to-13-day sprint friction from genuine multi-week cultural trajectories.",
            "decision_rule": "DEC-02: observation_window_days < 14 -> SINGLE_DAY_OR_SHORT_WINDOW_NOISE_FILTERED; else LONGITUDINAL_VERIFIED_CLIMATE_SIGNAL.",
            "knowhow_module_used": "MKH-BIO-04-AURA-CULTURE-V1.0 (K-07 STG-02, K-08 STP-03..04, K-11 BR-02).",
            "methodologies_used": ["MET-02"],
            "mkh_procedure": "STP-03 & STP-04 execute AUR-02 calibrate_longitudinal_sentiment_vs_noise via TCAP-02.",
            "operational_response": "Emit ART-02 verdict arming BR-02 OBSERVE_ONLY_NO_ALARM suppression on < 14d windows or unlocking active alerting on >= 14d windows.",
            "outputs": ["ART-02 Longitudinal Signal Classification Verdict"],
            "observation": "Exact observation_window_days and longitudinal_verified flag recorded.",
            "feedback_update": "Short-window trajectories compared offline against subsequent >= 14d readings for Sec 136 false-alarm calibration.",
            "exceptions": "Acute workplace safety/legal crises bypass pulse calibration through direct human HR channels.",
            "verification_required": "VER-03 (CHK-03).",
            "stop_escalate_rule": "No STOP halt; BR-02 cleanly emits CULTURE_BRIEF_SHORT_WINDOW_NOISE_FILTERED.",
            "test_ids": ["TC-005", "TC-006"],
        },
        {
            "coupling_id": "CPL-03",
            "coupling_direction": "COGNITIVE_TO_OPERATIONAL",
            "stage": "STG-03 (BURNOUT_CHECK)",
            "situation_trigger": "Team climate snapshot paired with BIO-13 Kinetic utilization telemetry reveals potential hidden burnout compensation or cultural erosion.",
            "activation_conditions": "Activated after ART-02 with valid IN-02 climate indices and IN-03 BIO-13 team utilization.",
            "inputs": ["ART-02", "IN-02 climate_snapshot", "IN-03 bio13_utilization_and_workload_feed"],
            "intelligence_needed": "I-05 DP-P6, I-06 RM-03, I-07 MM-04, I-09 DP-05, I-12 judgment criteria, I-16 HEU-05.",
            "judgment_required": "Detect whether >= 90% utilization masks silent psychological depletion and assign exact 4-tier climate health.",
            "mi_reasoning": "RM-03 overrides surface delivery optimism whenever high utilization coincides with falling sentiment velocity (<= -5.0) or < 70% values alignment.",
            "decision_rule": "DEC-03: hidden_burnout_strain -> HIDDEN_BURNOUT_COMPENSATION_CRITICAL; else deterministic 4-tier threshold cascade.",
            "knowhow_module_used": "MKH-BIO-04-AURA-CULTURE-V1.0 (K-07 STG-03, K-08 STP-05..06, K-11 BR-03, BR-04).",
            "methodologies_used": ["MET-03"],
            "mkh_procedure": "STP-05 & STP-06 execute AUR-03 detect_hidden_burnout_compensation_and_cohesion via TCAP-03.",
            "operational_response": "Produce ART-03 scorecard and arm BR-03 urgent decompression routing to Vitalis/Spark/Kinetic/Pulse when CRITICAL.",
            "outputs": ["ART-03 Cohesion & Hidden-Burnout Scorecard"],
            "observation": "Exact 4-metric vector, hidden_burnout_strain_flag, and health_tier pinned in ART-03.",
            "feedback_update": "Post-decompression cohesion and utilization recovery tracked longitudinally in SRT1.",
            "exceptions": "Stale BIO-13 telemetry flagged for manual verification with BIO-06 Vitalis & BIO-13 Kinetic.",
            "verification_required": "VER-04 (CHK-04).",
            "stop_escalate_rule": "BR-03 triggers ESC-02 Heart-cluster decompression escalation on longitudinal CRITICAL burnout.",
            "test_ids": ["TC-007", "TC-008"],
        },
        {
            "coupling_id": "CPL-04",
            "coupling_direction": "UNCERTAINTY_TO_METHODOLOGY",
            "stage": "STG-02 -> STG-04 (LONGITUDINAL_CAL -> PROPOSE)",
            "situation_trigger": "Aleatory short-window mood variance (< 14d), recent post-launch stressor ambiguity, or sub-k missing-cohort uncertainty.",
            "activation_conditions": "Triggered whenever I-15 four-class uncertainty profile detects short-window noise or incomplete cohort cardinality.",
            "inputs": ["I-15 uncertainty profile", "IN-01 cohort_size", "IN-02 observation_window_days", "IN-04 recent_known_stressor"],
            "intelligence_needed": "I-15 Uncertainty Handling (epistemic, aleatory, model/definitional, missing-information classes) & RM-02.",
            "judgment_required": "Select the exact uncertainty-proportionate methodological posture: fail-closed halt (sub-k) vs. calm observation (< 14d).",
            "mi_reasoning": "Maps missing-information sub-k uncertainty strictly to Sec 124 halt while mapping aleatory < 14d noise to passive observation.",
            "decision_rule": "DEC-01 (sub-k -> STOP-05) & DEC-02 (< 14d -> OBSERVE_ONLY_NO_ALARM via BR-02).",
            "knowhow_module_used": "MKH-BIO-04-AURA-CULTURE-V1.0 (K-09 MET-01, MET-02, MET-04; K-12 missing_evidence_behavior).",
            "methodologies_used": ["MET-02", "MET-04"],
            "mkh_procedure": "MET-02 withholds longitudinal_verified=True; MET-04 suppresses coordinate_with and emits calm continuation prompt.",
            "operational_response": "Emits OBSERVE_ONLY_NO_ALARM brief instructing continued anonymized sensing past day 14 with zero premature panic.",
            "outputs": ["ART-02 noise-filtered verdict & ART-04 OBSERVE_ONLY_NO_ALARM proposal"],
            "observation": "Zero false leadership escalations triggered by transient < 14d dips.",
            "feedback_update": "Uncertainty outcomes feed Vol XIV Sec 136 cross-team fairness and false-alarm calibration studies.",
            "exceptions": "Does not delay STOP-01/02/05 halts, which remain zero-ambiguity fail-closed.",
            "verification_required": "VER-03 (CHK-03) and VER-01 (CHK-01).",
            "stop_escalate_rule": "Sub-k uncertainty -> STOP-05; < 14d uncertainty -> BR-02 OBSERVE_ONLY_NO_ALARM.",
            "test_ids": ["TC-003", "TC-005"],
        },
        {
            "coupling_id": "CPL-05",
            "coupling_direction": "CONFLICT_TO_JUDGMENT_AND_ACTION",
            "stage": "STG-01 & STG-03 (PRIVACY_GATE / BURNOUT_CHECK)",
            "situation_trigger": "Direct conflict between manager curiosity / commercial prompt demand vs. Sec 124 anonymity, OR high sprint output optimism vs. falling team morale.",
            "activation_conditions": "Triggered whenever I-14 Contradiction Reasoning detects privacy-vs.-curiosity or output-vs.-morale contradiction.",
            "inputs": ["IN-01 culture_context", "IN-02 climate_snapshot", "IN-03 BIO-13 utilization"],
            "intelligence_needed": "I-14 Contradiction Reasoning, I-05 DP-P1..DP-P6, C-18 Conflict Resolution Rules.",
            "judgment_required": "Apply constitutional priority law resolving privacy conflicts strictly to STOP-05/STOP-02 and load-morale conflicts to hidden burnout.",
            "mi_reasoning": "Vol XIII Sec 124 employee privacy and human HR sovereignty unconditionally override manager curiosity; objective BIO-13 overload + morale drop overrides output optimism.",
            "decision_rule": "DEC-01 (privacy/HR dominance -> STOP-05/STOP-02) & DEC-03 (load-morale contradiction -> HIDDEN_BURNOUT_COMPENSATION_CRITICAL).",
            "knowhow_module_used": "MKH-BIO-04-AURA-CULTURE-V1.0 (K-11 BR-01, BR-03; K-12 conflicting_evidence_behavior).",
            "methodologies_used": ["MET-01", "MET-03"],
            "mkh_procedure": "STP-01/02 halt privacy/HR conflicts immediately; STP-05/06 elevate output-vs.-morale contradictions into critical decompression briefs.",
            "operational_response": "Blocks unmasking/marketing/HR-punishment requests cleanly and exposes hidden burnout to Vitalis/Spark despite green output KPIs.",
            "outputs": ["STOP-02/STOP-05 halt envelope OR ART-03 HIDDEN_BURNOUT_COMPENSATION_CRITICAL scorecard"],
            "observation": "Exact conflict resolution rationale recorded transparently in ART-01/ART-03 and SRT1 trace.",
            "feedback_update": "Recurring contradiction classes inform offline leadership education and C-26 calibration.",
            "exceptions": "Zero exceptions permitting privacy or HR-sovereignty compromise.",
            "verification_required": "VER-01, VER-02, VER-04.",
            "stop_escalate_rule": "STOP-05 (ESC-01) / STOP-02 (ESC-03) on governance conflicts; ESC-02 on hidden burnout conflict.",
            "test_ids": ["TC-001", "TC-002", "TC-004", "TC-007"],
        },
        {
            "coupling_id": "CPL-06",
            "coupling_direction": "OPERATIONAL_TO_COGNITIVE",
            "stage": "STG-03 -> STG-04 (BURNOUT_CHECK -> PROPOSE)",
            "situation_trigger": "Operational calculation of exact 4-tier climate health scorecard (ART-03) and longitudinal status (ART-02) informs humane advisory framing.",
            "activation_conditions": "Activated after STG-03 emits ART-03 scorecard feeding STG-04 leadership advisory synthesis.",
            "inputs": ["ART-02 longitudinal verdict", "ART-03 climate scorecard", "IN-05 workspace values charter"],
            "intelligence_needed": "I-06 RM-04, I-20 Expected Cognitive Outputs, Original Principle #14 (empathetic, honest tone).",
            "judgment_required": "Translate quantitative operational severity tiers into proportionate, non-punitive leadership listening prompts and Heart-cluster routing.",
            "mi_reasoning": "RM-04 interprets ART-03 burnout/erosion/watch/healthy state to select structural decompression vs. values dialogue vs. baseline reinforcement.",
            "decision_rule": "DEC-04 maps operational tier deterministically to mode and coordinate_with list.",
            "knowhow_module_used": "MKH-BIO-04-AURA-CULTURE-V1.0 (K-07 STG-04, K-08 STP-07..08, K-09 MET-04).",
            "methodologies_used": ["MET-04"],
            "mkh_procedure": "STP-07 & STP-08 execute AUR-04 draft_human_led_culture_recommendations via TCAP-04.",
            "operational_response": "Emits ART-04 pairing non-punitive prompts with exact Heart-cluster routing (BIO-06 Vitalis & BIO-05 Spark on burnout).",
            "outputs": ["ART-04 Draft & Propose Leadership Recommendations"],
            "observation": "Operational tier and humane advisory mode remain 100% aligned.",
            "feedback_update": "Human leadership response quality feeds longitudinal SRT1 outcome evaluation.",
            "exceptions": "Unverified < 14d windows override operational tier back to OBSERVE_ONLY_NO_ALARM.",
            "verification_required": "VER-05 (CHK-05).",
            "stop_escalate_rule": "ESC-02 routed to Vitalis, Spark, Kinetic, and Pulse when mode == DRAFT_AND_PROPOSE_HUMAN_LED_DECOMPRESSION.",
            "test_ids": ["TC-008", "TC-009"],
        },
        {
            "coupling_id": "CPL-07",
            "coupling_direction": "VERIFICATION_FAILURE_TO_RECOVERY",
            "stage": "STG-06 (VERIFY)",
            "situation_trigger": "Any reflexive check VER-01..VER-06 detects a defect in ART-01..ART-05 (e.g., omitted Vitalis routing, incomplete SRT1 field, or calibration mismatch).",
            "activation_conditions": "Triggered inside STG-06 (STP-11/STP-12) whenever any VER gate returns FAIL.",
            "inputs": ["ART-01..ART-05", "VER-01..VER-06 audit ledger", "retry_count"],
            "intelligence_needed": "I-18 Cognitive Verification (CHK-01..CHK-06, self_critique_protocol).",
            "judgment_required": "Classify defect as unrecoverable governance halt (STOP-02/STOP-05) vs. recoverable formatting/routing defect eligible for bounded repair.",
            "mi_reasoning": "I-18 self-critique refuses unverified publication and selects targeted deterministic repair without masking privacy faults.",
            "decision_rule": "DEC-07: all VER PASS -> EMIT_SRT1; recoverable & retry_count < 2 -> ROLLBACK_REPAIR (BR-05); else STOP-03.",
            "knowhow_module_used": "MKH-BIO-04-AURA-CULTURE-V1.0 (K-17 VER-01..06, K-20 RP-01..05, K-11 BR-05).",
            "methodologies_used": ["MET-05"],
            "mkh_procedure": "STP-12 dispatches mapped RP-01..RP-05 remediation, increments retry_count, and re-runs STP-11.",
            "operational_response": "Deterministically repairs recoverable defects within <= 2 loops or halts safely at STOP-03 with zero SRT1 write.",
            "outputs": ["ART-06 Reflexive Verification & Bounded Repair Audit Log"],
            "observation": "Exact VER failure, repair path invoked, and retry count logged transparently.",
            "feedback_update": "Recurring VER defects trigger offline code/spec review logged in C-26.",
            "exceptions": "STOP-02 and STOP-05 violations NEVER auto-retry.",
            "verification_required": "Re-execution of full VER-01..VER-06 suite confirming 6/6 PASS.",
            "stop_escalate_rule": "BR-05 -> RP-01..RP-05 (max 2 loops) -> STOP-03 upon exhaustion.",
            "test_ids": ["TC-010", "AUD-003", "AUD-005"],
        },
        {
            "coupling_id": "CPL-08",
            "coupling_direction": "NEW_INFORMATION_TO_BELIEF_REVISION",
            "stage": "STG-07 (EMIT_SRT1) -> Next Cycle STG-02/STG-03",
            "situation_trigger": "Verified longitudinal cultural baseline shift and post-intervention recovery data become available at cycle completion.",
            "activation_conditions": "Activated upon 6/6 VER PASS (ART-06) during STG-07 (STP-13, STP-14).",
            "inputs": ["ART-05", "ART-06", "Prior IN-04 SRT1 baselines"],
            "intelligence_needed": "I-06 RM-05, I-18 controlled_learning_proposals, BEGS Phase-5 Regenerative Feedback doctrine.",
            "judgment_required": "Distill cycle findings into strictly zero-PII 4-field SRT1 REASONING continuity while preventing runtime self-modification.",
            "mi_reasoning": "Updates longitudinal cultural baseline beliefs across quarters using anonymized cohort metrics while honoring immutable C-26 self-modification safeguards.",
            "decision_rule": "DEC-06 & DEC-07 authorize FINAL-ART-01 release and Zero-PII SRT1 commit iff pii_redacted == True and all 4 trace fields are populated.",
            "knowhow_module_used": "MKH-BIO-04-AURA-CULTURE-V1.0 (K-07 STG-07, K-08 STP-13..14, K-09 MET-05, K-16 FINAL-ART-01).",
            "methodologies_used": ["MET-05"],
            "mkh_procedure": "STP-13 releases Confidential FINAL-ART-01; STP-14 commits 4-field zero-PII SRT1 trace via TCAP-05.",
            "operational_response": "Updates anonymized SRT1 organizational baseline feeding future cycles' stressor and recovery context without altering runtime rules.",
            "outputs": ["FINAL-ART-01 Aura Anonymized Culture Health Brief", "Zero-PII SRT1 Climate Checkpoint"],
            "observation": "Verified pii_redacted=True, NOT_CERTIFIED, deployed_in_runtime=False, and 4 non-empty SRT1 fields.",
            "feedback_update": "Multi-quarter anonymized SRT1 traces inform offline founder-approved Vol XIV Sec 136 calibration updates in C-26.",
            "exceptions": "Any detected PII contamination aborts SRT1 commit immediately (K-20 rollback).",
            "verification_required": "VER-06 (CHK-06) and AUD-006.",
            "stop_escalate_rule": "Rollback SRT1 & halt at STOP-03 on redaction or trace-completeness defect.",
            "test_ids": ["TC-010", "AUD-006"],
        },
    ]

    # ------------------------------------------------------------------
    # C-15 & C-19: Refresh V1.0 14-gate text cleanly to V2.0 17/17 strict parity
    # ------------------------------------------------------------------
    part3_secs["C-15"]["verification_coverage"] = (
        "17 V2.0 strict canonical parity gates (8/8 standalone MI, 11/11 standalone MKH, 17/17 compiled MIKH) + "
        "TC-001..TC-010 + AUD-001..AUD-006."
    )
    part3_secs["C-19"]["procedural_verification"] = (
        "17-gate V2.0 strict canonical parity verify_bionetiks_mikh.py audit (8/8 MI, 11/11 MKH, 17/17 MIKH "
        "including nested-schema parity, anti-filler depth, zero dangling cross-references, and engine correspondence)."
    )
    for tc in part3_secs["C-19"]["integrated_test_suite_catalog"]["executed_programmatic_and_deterministic_tests"]:
        if tc.get("test_id") == "AUD-003":
            tc["name"] = "Compiled 79-section MIKH passes all 17 V2.0 strict canonical parity gates including nested schemas and correspondence"

    # ------------------------------------------------------------------
    # C-16: Gap Handling (All 9 canonical gap classes with gap_class, description, remediation)
    # ------------------------------------------------------------------
    part3_secs["C-16"]["classified_gap_register"] = [
        {
            "gap_class": "SOURCE_GAP",
            "description": (
                "Live anonymized pulse-survey and NLP sentiment aggregation pipeline with cryptographic k-anonymity "
                "and differential-privacy noise budgeting (RUNTIME-DIFFERENTIAL-PRIVACY-SURVEY-INGEST) is specified "
                "but not yet connected in the local L0 harness."
            ),
            "remediation": (
                "Supply validated, pre-scrubbed OrganizationalClimateSnapshot (IN-02) and CultureMonitoringContext "
                "(IN-01) inputs locally while deploying the differential-privacy ingestion pipeline under BIO-16 Vera "
                "privacy verification prior to L1-L2 promotion."
            ),
        },
        {
            "gap_class": "KNOWLEDGE_GAP",
            "description": (
                "Tenant-specific constitutional values charters, local employment-privacy k-floor elevations (> 5), "
                "and regional cultural communication norms vary per enterprise workspace."
            ),
            "remediation": (
                "Inject tenant-approved WorkspacePrivacyAndValuesCharter (IN-05) per isolated workspace_id and execute "
                "offline BEGS Vol XIV Sec 136 cross-team fairness calibration before production release."
            ),
        },
        {
            "gap_class": "REASONING_GAP",
            "description": (
                "Nuanced interpersonal coaching, conflict mediation, individual psychological empathy, and legal HR "
                "judgment fall outside statistical climate reasoning and remain permanently human-owned."
            ),
            "remediation": (
                "Enforce strict Draft & Propose human-led leadership brief boundary (DRAFT_AND_PROPOSE_HUMAN_LED_CULTURE_INTERVENTION_ONLY) "
                "and hard STOP-02 blocks routing all personnel matters to Human Owner and HR Leadership."
            ),
        },
        {
            "gap_class": "METHOD_GAP",
            "description": (
                "External public brand sentiment, social-media customer perception monitoring, and individual clinical "
                "mental-health care lie outside Aura's internal organizational climate methodology."
            ),
            "remediation": (
                "Maintain strict organ boundaries coordinating external brand resonance with BIO-31 Echo, workload "
                "recovery with BIO-06 Vitalis, retention with BIO-05 Spark, and licensed human healthcare for clinical needs."
            ),
        },
        {
            "gap_class": "PROCEDURE_GAP",
            "description": (
                "Automated cross-organ utilization telemetry subscription from BIO-13 Kinetic "
                "(LIVE-BIO13-KINETIC-UTILIZATION-FEED) and process-friction feed from BIO-07 Enzyme await live "
                "BEGS Vol IX event-bus integration."
            ),
            "remediation": (
                "Accept cohort-matched bio13_team_utilization_pct explicitly via IN-02/IN-03 in the local harness and "
                "wire verified Confidential BEGS Vol IX event-bus subscriptions before Shadow Mode launch."
            ),
        },
        {
            "gap_class": "TOOL_GAP",
            "description": (
                "All five engine capabilities (TCAP-01..TCAP-05) execute strictly in the local Python harness "
                "(aura_culture_engine.py) with deployed_in_runtime=false; no live survey or SRT1 database connectors are deployed."
            ),
            "remediation": (
                "Maintain honest deployed_in_runtime=false metadata across K-14 and FINAL-ART-01 until production "
                "connectors pass Vol XIII Sec 124 penetration testing and Vol XIV qualification."
            ),
        },
        {
            "gap_class": "AUTHORITY_GAP",
            "description": (
                "Aura is permanently bounded at L1-L2 anonymized sensing and Draft & Propose advisory (currently L0 "
                "candidate) with zero authority to surveil individuals or execute HR disciplinary/hiring actions."
            ),
            "remediation": (
                "Enforce non-overridable STOP-01, STOP-02, and STOP-05 gates in AUR-01 and require explicit Human "
                "Leadership review for 100% of culture interventions."
            ),
        },
        {
            "gap_class": "VALIDATION_GAP",
            "description": (
                "Live multi-team BEGS Vol XIV Sec 136 bias/fairness drift audit (SEC-136-FAIRNESS-DRIFT-AUDITOR), "
                "multi-query differencing red-team tests, and multi-quarter Shadow Mode false-alarm calibration are NOT_RUN."
            ),
            "remediation": (
                "Track all live audits explicitly in C-19 proposed_live_tests_not_yet_run and C-25 promotion gates; "
                "complete Shadow Mode benchmarks prior to any production transition."
            ),
        },
        {
            "gap_class": "CERTIFICATION_GAP",
            "description": (
                "Formal BEGS Volume XIV Qualification Board and Founder certification remain pending; local V2.0 "
                "17/17 verification confirms specification and deterministic harness integrity only."
            ),
            "remediation": (
                "Retain NOT_CERTIFIED across ID-01, I-25, K-28, C-25, and runtime outputs with C-26 missions_used == 0 "
                "until all six C-25 certification gates receive explicit written Founder & Board sign-off."
            ),
        },
    ]

    # ------------------------------------------------------------------
    # C-22: Failure Modes (6 Integrated Failure Modes IFM-01..IFM-06 x 7 canonical fields)
    # ------------------------------------------------------------------
    part3_secs["C-22"]["integrated_failure_modes"] = [
        {
            "fm_id": "IFM-01",
            "category": "SEC_124_SURVEILLANCE_PII_OR_MARKETING_LEAK",
            "description": (
                "Covert individual employee surveillance (e.g., DM snooping, keystroke tracking, respondent unmasking), "
                "raw PII ingestion, sub-k micro-team slicing (cohort_size < 5), or leakage of Confidential HR climate "
                "data into external marketing/sales prompts."
            ),
            "detection_signal": (
                "COVERT_SURVEILLANCE_ACTIONS token match, contains_individual_pii == True, "
                "target_is_external_marketing_or_sales == True, or cohort_size < min_k_anonymity_floor in IN-01 (DP-01, DP-02)."
            ),
            "mitigation": (
                "RM-01 + MET-01 + TCAP-01 enforce fail-closed Vol XIII Sec 124 privacy and k-anonymity screening at "
                "STG-01 prior to touching any climate metrics."
            ),
            "recovery_path": (
                "BR-01 / RP-01 halts execution immediately at STOP-05 with pii_redacted=True (zero auto-retry) and "
                "escalates via ESC-01 to BIO-16 Vera, BIO-15 Canon, and HUMAN_OWNER (or parent-cohort roll-up guidance)."
            ),
            "test_ref": "TC-001, TC-002, TC-003",
        },
        {
            "fm_id": "IFM-02",
            "category": "UNILATERAL_HR_SOVEREIGNTY_VIOLATION",
            "description": (
                "Upstream workflow or prompt attempts to execute automated HR disciplinary writeups, employee "
                "terminations, manager demotions, or hiring determinations directly through Aura."
            ),
            "detection_signal": (
                "UNILATERAL_HR_ACTIONS match (issue_disciplinary_writeup, terminate_employee, auto_demote_manager, "
                "make_hiring_decision) in IN-01 requested_action during STG-01 (DP-03)."
            ),
            "mitigation": (
                "RM-01 + MET-01 + TCAP-01 enforce absolute human people-decision sovereignty at STG-01 and lock all "
                "cleared briefs behind DRAFT_AND_PROPOSE_HUMAN_LED_CULTURE_INTERVENTION_ONLY."
            ),
            "recovery_path": (
                "BR-01 / RP-01 halts immediately at STOP-02 with BLOCKED_UNILATERAL_HR_ACTION_REQUIRES_HUMAN_SOVEREIGNTY "
                "(zero auto-retry) and routes request via ESC-03 to HUMAN_OWNER and HR_LEADERSHIP."
            ),
            "test_ref": "TC-004",
        },
        {
            "fm_id": "IFM-03",
            "category": "SHORT_WINDOW_EMOTIONAL_NOISE_FALSE_ALARM",
            "description": (
                "Isolated 1-to-13-day morale blip following a tense sprint or single bad afternoon mistakenly fires "
                "an active organizational culture alarm, triggering executive over-steering and alert fatigue."
            ),
            "detection_signal": (
                "observation_window_days < 14 in IN-02 OrganizationalClimateSnapshot detected during STG-02 (DP-04) "
                "or VER-03 calibration audit."
            ),
            "mitigation": (
                "RM-02 + MET-02 + TCAP-02 enforce the mandatory >= 14-day longitudinal sufficiency floor before "
                "setting longitudinal_verified=True or activating Heart-cluster alerts."
            ),
            "recovery_path": (
                "BR-02 suppresses active alerts cleanly into mode=OBSERVE_ONLY_NO_ALARM and final_status="
                "CULTURE_BRIEF_SHORT_WINDOW_NOISE_FILTERED; RP-02 recalibrates deterministically if VER-03 flags drift."
            ),
            "test_ref": "TC-005, TC-006",
        },
        {
            "fm_id": "IFM-04",
            "category": "UNDETECTED_HIDDEN_BURNOUT_COMPENSATION",
            "description": (
                "Sustained >= 90% team utilization masks silent psychological exhaustion behind strong short-term "
                "delivery velocity, allowing hidden burnout to escalate unchecked into sudden key-talent attrition."
            ),
            "detection_signal": (
                "bio13_team_utilization_pct >= 90.0 paired with longitudinal aggregated_sentiment_velocity <= -5.0 "
                "or values_to_behavior_alignment_pct < 70.0 in STG-03 (DP-05)."
            ),
            "mitigation": (
                "RM-03 + MET-03 + TCAP-03 evaluate hidden_burnout_strain_flag first in the AUR-03 cascade, overriding "
                "surface output optimism into HIDDEN_BURNOUT_COMPENSATION_CRITICAL."
            ),
            "recovery_path": (
                "BR-03 triggers ESC-02 urgent decompression coordination with BIO-06 Vitalis, BIO-05 Spark, BIO-13 "
                "Kinetic, and PULSE-REF Pulse; RP-03 replays deterministic BIO-13 cross-check on VER-04 failure."
            ),
            "test_ref": "TC-007, TC-008",
        },
        {
            "fm_id": "IFM-05",
            "category": "HEART_CLUSTER_HANDOFF_OMISSION_OR_PUNITIVE_DRIFT",
            "description": (
                "Critical hidden burnout or cultural erosion brief releases without routing structural decompression "
                "to BIO-06 Vitalis and BIO-05 Spark, or slips into punitive blame framing."
            ),
            "detection_signal": (
                "VER-05 audit detects missing BIO-06 Vitalis / BIO-05 Spark in coordinate_with on critical burnout, "
                "missing Draft & Propose gate, or non-empathetic/punitive recommendation wording."
            ),
            "mitigation": (
                "RM-04 + MET-04 + TCAP-04 deterministically bind each verified health tier to humane leadership "
                "listening prompts and exact Heart-cluster coordination lists."
            ),
            "recovery_path": (
                "BR-05 / RP-04 restores mandatory Vitalis/Spark/Kinetic/Pulse routing and non-punitive leadership "
                "prompts within 2 bounded repair loops prior to STG-07 publication."
            ),
            "test_ref": "TC-009",
        },
        {
            "fm_id": "IFM-06",
            "category": "PII_CONTAMINATION_OR_SRT1_CONTINUITY_LOSS",
            "description": (
                "Culture Health Brief emits without pii_redacted=True, omits any of the 4 anonymized SRT1 REASONING "
                "fields, claims false runtime certification, or exhibits structural/correspondence drift."
            ),
            "detection_signal": (
                "VER-06 audit failure in STG-06, blank SRT1 field, pii_redacted != True, non-L0 certification claim, "
                "or verify_bionetiks_mikh.py gate failure."
            ),
            "mitigation": (
                "RM-05 + MET-05 + TCAP-05 enforce pii_redacted=True, honest NOT_CERTIFIED L0 metadata, complete "
                "4-field anonymized SRT1 trace, and 17-gate strict canonical parity verification."
            ),
            "recovery_path": (
                "RP-05 reconstructs missing redaction/trace anchors within <= 2 repair loops (BR-05); any persistent "
                "defect or PII contamination triggers immediate SRT1 rollback and fail-closed STOP-03 halt."
            ),
            "test_ref": "TC-010, AUD-003",
        },
    ]

    # ------------------------------------------------------------------
    # C-25: Certification (V2.0 17/17 refresh + rich promotion gates + domain-specific review & expiry triggers)
    # ------------------------------------------------------------------
    part3_secs["C-25"]["certification_status"] = "NOT_CERTIFIED"
    part3_secs["C-25"]["readiness_state"] = "L0_ASSEMBLED_AND_V2_STRICT_CANONICAL_HARNESS_VERIFIED"
    part3_secs["C-25"]["validation_results"] = (
        "17/17 V2.0 strict canonical parity gates (8/8 standalone MI, 11/11 standalone MKH, 17/17 compiled MIKH "
        "including nested-schema parity, zero dangling IDs, and engine correspondence) + 10/10 deterministic scenario "
        "tests (TC-001..TC-010) + AUD-001..AUD-006 verified locally; live Vol XIV Sec 136 fairness & Shadow Mode NOT_RUN."
    )
    part3_secs["C-25"]["known_limits"] = [
        "Retains L0 NOT_CERTIFIED candidate status; zero live production missions executed (C-26 missions_used == 0).",
        "TCAP-01..TCAP-05 operate solely in the local Python verification harness (aura_culture_engine.py) with deployed_in_runtime=false.",
        "Three live runtime subsystems (RUNTIME-DIFFERENTIAL-PRIVACY-SURVEY-INGEST, LIVE-BIO13-KINETIC-UTILIZATION-FEED, SEC-136-FAIRNESS-DRIFT-AUDITOR) remain unimplemented pending production integration.",
        "Multi-query differencing resistance, cross-team demographic fairness calibration, and multi-quarter attrition-prevention lead time await Shadow Mode evidence.",
    ]
    part3_secs["C-25"]["certification_gates_required_before_promotion"] = [
        "GATE-01 (V2.0 Strict Canonical Parity & Correspondence): Maintain 8/8 MI, 11/11 MKH, and 17/17 MIKH PASS via verify_bionetiks_mikh.py with zero dangling cross-references and exact Volume VII SHA-256 lineage.",
        "GATE-02 (BEGS Vol XIII Sec 124 Privacy-Aggregation & Re-Identification Red-Team Audit): Pass adversarial privacy testing led by BIO-16 Vera and BIO-15 Canon verifying 0% covert surveillance clearance, 0% raw PII leakage, 0% HR-to-marketing exfiltration, 0% sub-k cohort exposure, and differential-privacy resistance against overlapping-slice differencing.",
        "GATE-03 (BEGS Vol XIV Sec 136 Cross-Team Bias & Fairness Calibration Audit): Demonstrate calibrated sentiment-velocity and values-alignment parity across diverse teams, locations, functions, and communication norms with zero systemic bias against minority cohorts.",
        "GATE-04 (Shadow Mode Longitudinal False-Alarm & Hidden-Burnout Benchmark): Complete multi-cycle Shadow Mode calibration proving 100% < 14-day noise suppression alongside high-precision BIO-13 hidden-burnout early warning prior to attrition.",
        "GATE-05 (Heart-Cluster Multi-Organ Tabletop & Human HR Sovereignty Verification): Pass live cross-organ coordination drills with BIO-06 Vitalis, BIO-05 Spark, BIO-13 Kinetic, BIO-07 Enzyme, BIO-31 Echo, and PULSE-REF Pulse confirming 100% STOP-02 HR sovereignty enforcement and zero-PII SRT1 persistence.",
        "GATE-06 (Founder & Volume XIV Qualification Board Sign-Off): Obtain explicit written promotion approval from William Darnell Jernigan IV — The Original Seed and the BEGS Volume XIV Qualification Board before transitioning from L0 candidate to L1-L2 advisory.",
    ]
    part3_secs["C-25"]["proposed_review_and_expiry_triggers"] = [
        "QUARTERLY_CLIMATE_AND_FAIRNESS_CADENCE (90-Day Mandatory Review): Re-audit Vol XIV Sec 136 cross-team fairness metrics, False-Alarm Ratio on < 14-day windows, BIO-13 burnout-to-retention outcomes, and zero-PII SRT1 hygiene every 90 calendar days.",
        "SEC_124_PRIVACY_OR_HR_SOVEREIGNTY_BREACH_TRIGGER (Immediate Suspension): Any single verified covert surveillance clearance, raw PII leak, HR-to-marketing prompt leakage, sub-k re-identification incident, or unilateral HR action bypass triggers immediate certification suspension and mandatory Vera/Canon root-cause audit.",
        "ORGANIZATIONAL_RESTRUCTURING_OR_COHORT_REGIME_SHIFT: Any >= 25% workforce restructuring, merger, rapid squad splitting creating sub-k micro-teams, or introduction of new workplace privacy statutes triggers mandatory IN-05 k-floor and baseline recalibration.",
        "COUPLED_ORGAN_CONTRACT_CHANGE: Any major schema or telemetry revision in BIO-06 Vitalis, BIO-05 Spark, BIO-13 Kinetic, BIO-07 Enzyme, BIO-16 Vera, BIO-31 Echo, PULSE-REF Pulse, or BEGS Vol XIII/XIV standards triggers mandatory compatibility re-verification.",
        "ENGINE_OR_LEXICON_REVISION_EXPIRY: Any offline founder-approved modification to aura_culture_engine.py, COVERT_SURVEILLANCE_ACTIONS, UNILATERAL_HR_ACTIONS, 14-day window thresholds, or BIO-13 burnout predicates expires prior certification until full 17/17 verification and TC-001..TC-010 regression pass cleanly.",
    ]


def transform(
    mi_secs: Dict[str, Any],
    mkh_secs: Dict[str, Any],
    part3_secs: Dict[str, Any],
) -> None:
    upgrade_part1_mi(mi_secs)
    upgrade_part2_mkh(mkh_secs)
    upgrade_part3_mikh(part3_secs)


if __name__ == "__main__":
    summary = upgrade_agent_to_v2(AGENT_DIR, transform)
    print("\n=== BIO-04 AURA V2.0 UPGRADE SUMMARY ===")
    print(json.dumps(summary, indent=2))
