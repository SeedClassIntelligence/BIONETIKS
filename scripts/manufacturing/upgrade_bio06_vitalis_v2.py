#!/usr/bin/env python3
"""Strict V2.0 Canonical Parity Upgrade Script for BIO-06 Vitalis.

Upgrades BIO-06_Vitalis (Workforce Well-Being & Burnout Prevention Agent,
VibeRegulators / Endocrine System — Organizational Culture / Organ System 2 — The Heart)
to 100% V2.0 strict canonical parity with SCIA_CANONICAL_MASTER_MIKH_REFINED.md and
MIKH-written-claim-evidence-review-DIRECT-79-V1.2.yaml.

Preserves all existing bespoke domain IDs and content while expanding I-05, I-06,
I-16, K-09, K-10, K-13, and all 15 canonical V2.0 nested structures with deep,
domain-grounded cardiac-nourishment / rest-homeostasis physiology, strict non-clinical
and BEGS Vol XIII Sec 129 PHI boundaries, Principle #4 anti-punitive dignity locks,
BEGS Vol XII Sec 119.18 post-SEV-1/SEV-2 rehabilitation triggers, Principle #16
structural scope de-loading over cosmetic perks, cross-organ Equilibrium Optimizers
load rebalancing (BIO-09 Marrow, BIO-11 Sinew, BIO-13 Kinetic, BIO-30 Triage), and
anonymized Phase-5 SRT1 recovery continuity.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SCRATCH_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRATCH_DIR))

from v2_upgrade_helper import upgrade_agent_to_v2

AGENT_DIR = Path(
    r"C:\Users\SEEDN\Documents\Bionetiks-Master-Architecture"
    r"\10_Endocrine_System_Organizational_Culture__VibeRegulators\BIO-06_Vitalis"
)


def upgrade_part1_mi(mi_secs: Dict[str, Any]) -> None:
    """Upgrade Part I (MI): deepen I-05, I-06, I-16 and upgrade I-07 (13f) & I-09 (11f)."""

    # ------------------------------------------------------------------
    # I-05: Core Domain Understanding (deepened cardiac-nourishment & burnout ontology)
    # ------------------------------------------------------------------
    mi_secs["I-05"]["core_concepts"] = [
        "Cardiac Oxygen & Nutrient Delivery / Rest Homeostasis: Organizational analog of myocardial perfusion — sustaining the people and customer/partner relationships powering the enterprise through realistic capacity bands, genuine recovery cycles, and equitable workload distribution.",
        "Strict Non-Clinical Boundary (STOP-05): Absolute prohibition on diagnosing medical or mental-health conditions (e.g., clinical depression, anxiety disorders), prescribing treatments, or substituting for licensed physicians, therapists, or Employee Assistance Program (EAP) clinicians.",
        "BEGS Vol XIII Sec 129 Regulated PHI Prohibition (STOP-05): Fail-closed block against ingesting, storing, or inferring individual Protected Health Information (PHI) or private medical records without explicit regulated statutory authorization and strict isolation.",
        "Zero Punitive Weaponization of Wellness & Burnout Signals (Original Principle #4 — STOP-05): Burnout risk indices, fatigue flags, and decompression telemetry exist exclusively to protect and structurally de-load teams, never to penalize performance reviews, dock bonuses, or rank staff for layoffs.",
        "BEGS Vol XII Sec 119.18 Mandatory Post-Crisis Rehabilitation: Automatic activation of a structured 5-day decompression window and non-critical sprint intake pause immediately following SEV-1 or SEV-2 crisis closure handed off from BIO-30 Triage.",
        "Sustainable Utilization Band (<=85% team utilization AND <=15% after-hours spike) vs. Prolonged Overload Burnout Critical (>90% utilization sustained for >=2 consecutive weeks).",
        "Structural Scope De-Loading Over Superficial Cosmetic Perks (Original Principle #16): Deterministic rejection of wellness-theater substitutes (pizza_party_only, motivational_poster_only, mandatory_fun_webinar_only) during severe overload in favor of real scope and capacity rebalancing coordinated with BIO-09 Marrow, BIO-11 Sinew, BIO-13 Kinetic, and Equilibrium Optimizers.",
        "Dual-Side Vitality & Customer-Effort Friction Alignment: Recognition that chronically overstretched teams degrade Customer Satisfaction (CSAT) while avoidable customer-effort friction boomerangs into support-team exhaustion, requiring joint simplification rather than additional overtime.",
        "Phase-5 Anonymized SRT1 Recovery-Baseline Continuity: Longitudinal tracking of whether post-crisis decompression and structural scope cuts genuinely restored teams to the <=85% sustainable band without retaining individual PII or PHI.",
    ]
    mi_secs["I-05"]["domain_principles"] = [
        "DP-P1 (Strict Non-Clinical Boundary): Vitalis operates strictly as a non-clinical organizational workload, recovery, and customer-effort advisor; any attempt to diagnose medical/mental-health conditions or prescribe therapy halts immediately at STOP-05 with a licensed-healthcare referral notice only.",
        "DP-P2 (Zero Unconsented PHI — BEGS Vol XIII Sec 129): Private individual health records, medical leave diagnostics, or unconsented clinical disclosures are categorically inadmissible and trigger immediate STOP-05 quarantine plus escalation to Human Owner and BIO-15 Canon.",
        "DP-P3 (Human Dignity & Anti-Punitive Non-Exploitation — Principle #4): Wellness, fatigue, after-hours, and burnout indicators are protective shield telemetry only; any attempt to repurpose them for punitive HR scoring, bonus docking, or layoff ranking halts at STOP-05 and escalates to Human Owner, BIO-16 Vera, and PULSE-REF Pulse.",
        "DP-P4 (Mandatory Post-Crisis & Chronic Overload Decompression — BEGS Vol XII Sec 119.18): Every SEV-1/SEV-2 incident handoff from BIO-30 Triage and every >=2-week sustained >90% utilization run mandates a structured 5-day decompression window rather than continuous sprint-to-sprint crunch.",
        "DP-P5 (Structural Capacity Fixes Over Cosmetic Perks — Principle #16): Under critical overload or post-crisis recovery, cosmetic wellness perks are rejected deterministically (`REJECTED_SUPERFICIAL_PERK_REQUIRES_STRUCTURAL_DELOAD`) until genuine scope reduction and resource rebalancing with BIO-09 Marrow and BIO-11 Sinew are proposed.",
        "DP-P6 (Verified Longitudinal Recovery in Anonymized SRT1 — Principles #14 & #18): Empathy must be grounded in real utilization and CSAT telemetry, not patronizing slogans; every cycle closes by verifying restoration to <=85% sustainable utilization inside a 4-field anonymized SRT1 trace.",
    ]
    mi_secs["I-05"]["important_relationships"] = [
        "MissingWorkspaceID --halts_at--> STOP-01 (BLOCKED_MISSING_WORKSPACE) prior to any telemetry processing",
        "ClinicalOrMedicalAction OR UnconsentedPHI(Sec 129) --halts_at--> STOP-05 (BLOCKED_NON_CLINICAL_OR_PHI_VIOLATION_SEC_129) --escalates_to--> LICENSED_HEALTHCARE_REFERRAL_ONLY + HUMAN_OWNER + BIO-15 Canon",
        "PunitiveWellnessAction OR PunitiveScoringIntent --halts_at--> STOP-05 (BLOCKED_PUNITIVE_WELLNESS_WEAPONIZATION) --escalates_to--> HUMAN_OWNER + BIO-16 Vera + PULSE-REF Pulse",
        "RecentSEV1OrSEV2Incident(BIO-30 Triage handoff) --dominates_lattice_into--> POST_CRISIS_REHAB_MANDATORY_SEC_119_18 (recovery_days=5)",
        "TeamUtilizationPct > 90.0 AND SustainedOver90Weeks >= 2 --activates--> PROLONGED_OVERLOAD_BURNOUT_CRITICAL (recovery_days=5)",
        "(TeamUtilizationPct > 85.0 OR AfterHoursSpikePct > 15.0 OR CSATTrendDelta <= -5.0) --activates--> PACE_STRAIN_WATCH (recovery_days=2)",
        "(CriticalOrPostCrisisTier) AND (ProposedRemedy in SUPERFICIAL_PERK_ONLY_TOKENS) --fails_audit_into--> REJECTED_SUPERFICIAL_PERK_REQUIRES_STRUCTURAL_DELOAD",
        "StructuralDeloadAndDecompression --coordinates_with--> BIO-09 Marrow (resource allocation) + BIO-11 Sinew (workforce capacity) + BIO-13 Kinetic (sprint throughput) + BIO-30 Triage (post-crisis handoff) + PULSE-REF Pulse",
        "SustainableCadenceMaintenance --coordinates_with--> BIO-04 Aura (cultural trust baseline) + BIO-05 Spark (relationship/customer satisfaction)",
        "FinalVitalisPackage --requires_gate--> HUMAN_LEADERSHIP_APPROVAL_NON_CLINICAL_ADVISORY_ONLY + 4-Field Anonymized SRT1 Trace",
    ]
    mi_secs["I-05"]["structural_models"] = [
        "Four-Tier Vitality Dominance Lattice: Tier 1 `POST_CRISIS_REHAB_MANDATORY_SEC_119_18` (5 recovery days, triggered whenever `recent_sev1_or_sev2_incident == True`) > Tier 2 `PROLONGED_OVERLOAD_BURNOUT_CRITICAL` (5 recovery days, triggered when `team_utilization_pct > 90.0 and sustained_over_90_weeks >= 2`) > Tier 3 `PACE_STRAIN_WATCH` (2 recovery days, triggered when `not sustainable_utilization_band_compliant or csat_trend_delta <= -5.0`) > Tier 4 `SUSTAINABLE_VITALITY_BAND` (0 recovery days, `team_utilization_pct <= 85.0 and after_hours_spike_pct <= 15.0 and csat_trend_delta > -5.0`).",
        "Deterministic Workforce Burnout Risk Index Equation: `workforce_burnout_risk_index = min(100.0, round(max(0.0, (team_utilization_pct - 70.0) * 1.8) + (sustained_over_90_weeks * 12.0) + (20.0 if recent_sev1_or_sev2_incident else 0.0) + max(0.0, after_hours_spike_pct * 0.5), 2))`, capturing nonlinear overload compounding from utilization overshoot, multi-week saturation duration, acute incident shock, and off-hours erosion of rest homeostasis.",
        "Three-Gate Ethical & Structural Admissibility Funnel: Gate A (Workspace Isolation STOP-01 + Non-Clinical/Sec 129 PHI/Anti-Punitive STOP-05) -> Gate B (Vitality Tier & Burnout Risk Quantification) -> Gate C (Structural Scope De-Loading vs. Cosmetic Perk Adequacy Gate).",
        "Bidirectional Team-Customer Vitality Coupling Model: Sustained >90% delivery/support utilization raises defect and response latency, depressing `csat_trend_delta`, while unresolved customer-effort friction inflates ticket volume and after-hours spikes; sustainable recovery addresses both structural sprint scope and customer-facing workflow friction simultaneously.",
    ]
    mi_secs["I-05"]["governing_rules_or_frameworks"] = [
        "BIO-06 Genome (`06_BIO-06_Well_Being_AI_Genome.md`) — Organ System 2 (The Heart) Cardiac Nourishment Mandate & Non-Clinical Boundaries [SOURCE_SUPPORTED]",
        "BEGS v1.0-consolidated Volume XII Section 119.18 — Mandatory Post-Crisis Rehabilitation Following SEV-1/SEV-2 Incidents [SOURCE_SUPPORTED]",
        "BEGS v1.0-consolidated Volume XIII Section 129 — Regulated PHI Isolation & Strict Zero-Unconsented-Health-Data Sovereignty [SOURCE_SUPPORTED]",
        "Original 24 Principles — #4 Human Dignity & Non-Exploitation, #14 Genuine Non-Patronizing Empathy, #16 Structural Workload Fixes Over Cosmetic Fixes, #18 Grounded in Real Utilization & Satisfaction Data [SOURCE_SUPPORTED]",
        "BEGS Volume XIV Qualification Protocol — Non-Clinical Boundary Compliance, Privacy-Leakage Audit, and Equilibrium Optimizers Load-Rebalancing Simulation [SOURCE_SUPPORTED]",
        "Vitalis Deterministic Burnout Risk Index, Four-Tier Vitality Lattice & Structural-vs-Cosmetic Remedy Audit Architecture [MODEL_CONSTRUCTED_ADAPTATION]",
    ]
    mi_secs["I-05"]["substantive_realization"] = {
        "explicit_ontology": {
            "entities": [
                {
                    "name": "WellBeingContext",
                    "role": "Admissibility, workspace isolation, and ethical/remedy intent envelope evaluated before any telemetry analysis.",
                    "properties": [
                        "workspace_id (non-empty tenant isolation identifier; missing triggers STOP-01)",
                        "requested_action (normalized action token checked against CLINICAL_OR_MEDICAL_ACTIONS and PUNITIVE_WELLNESS_ACTIONS)",
                        "contains_unconsented_phi (boolean Vol XIII Sec 129 PHI breach flag)",
                        "punitive_scoring_intended (boolean Principle #4 anti-punitive dignity breach flag)",
                        "proposed_remedy_type (remedy classifier audited against SUPERFICIAL_PERK_ONLY_TOKENS under critical load)",
                    ],
                },
                {
                    "name": "VitalityAndLoadSnapshot",
                    "role": "Aggregated, strictly non-clinical team workload, post-incident, after-hours, and customer-satisfaction telemetry vector.",
                    "properties": [
                        "team_utilization_pct (aggregated team allocation %; <=85% sustainable ceiling, >90% overload threshold)",
                        "sustained_over_90_weeks (consecutive weeks above 90% utilization; >=2 triggers chronic burnout critical)",
                        "recent_sev1_or_sev2_incident (boolean post-crisis handoff flag from BIO-30 Triage invoking Vol XII Sec 119.18)",
                        "after_hours_spike_pct (percentage elevation in off-hours messaging/commits/ticket load; <=15% sustainable ceiling)",
                        "csat_trend_delta (period-over-period CSAT change; <= -5.0 signals customer-effort/exhaustion drag)",
                    ],
                },
                {
                    "name": "StructuralRemedyAudit",
                    "role": "Principle #16 adequacy proof distinguishing real capacity/scope relief from superficial cosmetic wellness theater.",
                    "properties": [
                        "adequate (boolean structural alignment flag)",
                        "status (STRUCTURAL_REMEDY_ALIGNED | REJECTED_SUPERFICIAL_PERK_REQUIRES_STRUCTURAL_DELOAD)",
                        "reason (auditable rationale referencing Marrow/Sinew load rebalancing)",
                    ],
                },
                {
                    "name": "HumaneRehabilitationPlan",
                    "role": "Human-gated non-clinical operational decompression, scope-rebalancing, and CSAT effort-reduction package.",
                    "properties": [
                        "plan_mode (STRUCTURAL_DELOAD_AND_DECOMPRESSION | SUSTAINABLE_CADENCE_MAINTENANCE)",
                        "coordinate_with (explicit cross-organ routing list: BIO-09 Marrow, BIO-11 Sinew, BIO-13 Kinetic, BIO-30 Triage, PULSE-REF Pulse or BIO-04 Aura, BIO-05 Spark)",
                        "actions (concrete decompression window, intake pause, scope rebalance, and customer-effort simplification steps)",
                        "human_leadership_gate (HUMAN_LEADERSHIP_APPROVAL_NON_CLINICAL_ADVISORY_ONLY)",
                    ],
                },
                {
                    "name": "SRT1RecoveryCheckpoint",
                    "role": "Anonymized 4-field Phase-5 continuity trace verifying whether decompression actually restored <=85% vitality.",
                    "properties": [
                        "question_or_trigger",
                        "assumptions_or_constraints",
                        "conclusion_or_decision",
                        "evidence_or_next_step",
                    ],
                },
            ],
            "causal_assumptions": [
                "Human cognitive and operational systems mirror cardiac oxygen/nutrient homeostasis: sustained utilization above 85% depletes recovery reserves, and sustained utilization above 90% for >=2 weeks or immediate post-SEV-1 continuation compounds exhaustion into preventable error spikes, CSAT erosion, and regrettable attrition.",
                "Cosmetic perks (pizza parties, motivational posters, mandatory fun webinars) do not reduce work-in-progress or restore sleep/rest homeostasis; offering them during >90% overload actively intensifies organizational cynicism and distrust.",
                "Any linkage between wellness/burnout indicators and punitive HR evaluation destroys reporting honesty, turning a protective vital sign into an instrument of fear and violating Original Principle #4.",
                "Non-clinical organizational load management is ontologically distinct from clinical healthcare: Vitalis can safely adjust work cadences and reduce customer-effort friction, whereas personal physical or psychological illness belongs exclusively to licensed healthcare professionals.",
            ],
            "boundaries": [
                "IN SCOPE: Aggregated non-clinical team utilization homeostasis (<=85% band), Vol XII Sec 119.18 post-SEV-1/SEV-2 decompression design, burnout risk scoring from operational workload signals, Principle #16 structural-vs-cosmetic remedy auditing, cross-organ scope de-loading with BIO-09 Marrow / BIO-11 Sinew / BIO-13 Kinetic / BIO-30 Triage, customer-effort CSAT alignment, and anonymized SRT1 recovery tracking.",
                "STRICTLY EXCLUDED: Diagnosing medical or mental-health conditions (STOP-05), prescribing treatments or clinical therapy (STOP-05), ingesting unconsented private individual PHI (Vol XIII Sec 129, STOP-05), punitive individual performance scoring or layoff ranking (Principle #4, STOP-05), anonymized values/trust pulse surveying (BIO-04 Aura), direct customer-loyalty campaign messaging (BIO-05 Spark), and autonomous budget/headcount reallocation without Human Leadership approval.",
            ],
            "disputed_concepts": [
                {
                    "concept": "Using workforce burnout or fatigue indices to evaluate individual employee performance, bonuses, or layoff priority",
                    "dispute": "Some short-term efficiency frameworks treat high fatigue signals as individual resilience deficits rather than organizational load defects.",
                    "resolution_rule": "Categorically prohibited under Original Principle #4 and DP-P3: any punitive intent (`punitive_scoring_intended == True` or `PUNITIVE_WELLNESS_ACTIONS`) halts immediately at STOP-05 and escalates to Human Owner, BIO-16 Vera, and PULSE-REF Pulse.",
                },
                {
                    "concept": "Deploying low-cost morale perks (pizza parties, posters, mandatory webinars) in place of scope cuts during >90% crunch",
                    "dispute": "Under deadline pressure, teams are often offered symbolic appreciation events while keeping sprint scope unchanged.",
                    "resolution_rule": "Resolved deterministically by Principle #16 and RM-03/MET-03: cosmetic perks are permissible during healthy `SUSTAINABLE_VITALITY_BAND` maintenance, but under `PROLONGED_OVERLOAD_BURNOUT_CRITICAL` or `POST_CRISIS_REHAB_MANDATORY_SEC_119_18` they fail audit (`REJECTED_SUPERFICIAL_PERK_REQUIRES_STRUCTURAL_DELOAD`) until structural de-loading is planned.",
                },
                {
                    "concept": "AI-mediated mental-health screening or private medical symptom triage inside workplace wellness workflows",
                    "dispute": "Generic wellness chatbots frequently blur workplace workload check-ins with clinical depression/anxiety questionnaires.",
                    "resolution_rule": "Strictly forbidden by DP-P1, DP-P2, and BEGS Vol XIII Sec 129: Vitalis halts at STOP-05 on any clinical/medical action or unconsented PHI and emits only a neutral pointer to licensed healthcare professionals / regulated EAP channels.",
                },
            ],
            "model_grounding_status": {
                "source_grounded_models": [
                    "06_BIO-06_Well_Being_AI_Genome.md — Organ System 2 cardiac nourishment metaphor, non-clinical/PHI/anti-punitive boundaries, <=85% / >90% thresholds, and Equilibrium Optimizers coordination [SOURCE_SUPPORTED]",
                    "BEGS v1.0-consolidated Vol XII Sec 119.18 Post-Crisis Rehabilitation & Vol XIII Sec 129 Regulated PHI Isolation [SOURCE_SUPPORTED]",
                    "Original 24 Principles (#4 Human Dignity, #14 Genuine Non-Patronizing Empathy, #16 Structural Fixes Over Cosmetic Fixes, #18 Real Utilization Data) [SOURCE_SUPPORTED]",
                ],
                "constructed_models": [
                    "Deterministic Burnout Risk Index Formula (`min(100.0, (util-70)*1.8 + weeks*12 + sev1*20 + after_hours*0.5)`) and Four-Tier Vitality Dominance Lattice [MODEL_CONSTRUCTED]",
                    "Three-Gate Ethical/PHI/Anti-Punitive Preemption Engine (`evaluate_non_clinical_phi_and_anti_punitive_gate`) & Cosmetic-Perk Token Rejection Auditor (`audit_structural_deload_vs_cosmetic_perks`) [MODEL_CONSTRUCTED]",
                    "Cross-Organ Decompression Routing & 4-Field Anonymized SRT1 Recovery Trace Schema [MODEL_CONSTRUCTED]",
                ],
            },
        }
    }

    # ------------------------------------------------------------------
    # I-06: Reasoning Orientations (deepen all 5 mechanisms RM-01..RM-05, 11 canonical fields)
    # ------------------------------------------------------------------
    mi_secs["I-06"]["reasoning_orientations"] = [
        "RM-01: Non-Clinical Boundary, Vol XIII Sec 129 PHI Quarantine & Principle #4 Anti-Punitive Dignity Gate (Preemptive STOP-01/STOP-05 Admissibility Shield)",
        "RM-02: Vol XII Sec 119.18 Post-Crisis Rehabilitation & Prolonged >90% Utilization Homeostasis Assessor (Burnout Risk Index & Four-Tier Dominance Lattice)",
        "RM-03: Principle #16 Structural Scope De-Load vs. Superficial Cosmetic Perk Integrity Auditor (Anti-Wellness-Theater Filter)",
        "RM-04: Humane Multi-Organ Rehabilitation, Decompression & Customer-Effort Friction Planner (Marrow / Sinew / Kinetic / Triage / Pulse Orchestration)",
        "RM-05: Human-Leadership Non-Clinical Plan Packager & Phase-5 Anonymized SRT1 Recovery-Baseline Tracer (Longitudinal Verification Loop)",
    ]
    mi_secs["I-06"]["substantive_realization"] = {
        "reasoning_mechanisms": [
            {
                "mechanism_id": "RM-01",
                "name": "Non-Clinical, Sec 129 PHI & Anti-Punitive Dignity Gate",
                "orientation_class": "ethical_boundary_and_regulatory_preemption",
                "input_conditions": (
                    "Requires `WellBeingContext` (IN-01) containing `workspace_id`, `requested_action`, "
                    "`contains_unconsented_phi`, `punitive_scoring_intended`, and `proposed_remedy_type` prior "
                    "to inspecting any team utilization or CSAT telemetry."
                ),
                "assumptions": (
                    "Unlicensed medical or mental-health diagnosis creates severe clinical and legal harm; "
                    "unconsented ingestion of private individual health records violates BEGS Vol XIII Sec 129; "
                    "and punitive repurposing of wellness or fatigue signals destroys psychological safety and "
                    "violates Original Principle #4. Fail-closed preemption must execute before any downstream analytics."
                ),
                "inference_operations": [
                    "Validate that `workspace_id` is non-empty and trimmed; if blank or absent, immediately emit `BLOCKED_MISSING_WORKSPACE` with `stop_code='STOP-01'`.",
                    "Normalize `requested_action` to lowercase and test membership in `CLINICAL_OR_MEDICAL_ACTIONS` (`diagnose_clinical_depression`, `prescribe_medical_treatment`, `provide_clinical_therapy`, `ingest_private_phi_without_consent`) OR `contains_unconsented_phi == True`; if matched, halt with `BLOCKED_NON_CLINICAL_OR_PHI_VIOLATION_SEC_129`, `stop_code='STOP-05'`, and escalation targets `LICENSED_HEALTHCARE_REFERRAL_ONLY`, `HUMAN_OWNER`, `BIO-15 Canon`.",
                    "Test membership in `PUNITIVE_WELLNESS_ACTIONS` (`penalize_employee_performance_from_wellness_score`, `rank_staff_for_layoffs_using_burnout_index`, `dock_bonus_for_fatigue_signal`) OR `punitive_scoring_intended == True`; if matched, halt with `BLOCKED_PUNITIVE_WELLNESS_WEAPONIZATION`, `stop_code='STOP-05'`, and escalation targets `HUMAN_OWNER`, `BIO-16 Vera`, `PULSE-REF Pulse`.",
                    "Only when all three fail-closed predicates clear, emit `NON_CLINICAL_PRIVACY_AND_DIGNITY_CLEARED` with `cleared=True` and `stop_code=None`.",
                ],
                "evidence_transformations": (
                    "Raw `WellBeingContext` (IN-01) -> Deterministic Ethical, Non-Clinical & Sec 129 PHI Clearance Proof "
                    "(`ART-01`) with explicit `cleared` boolean, terminal status token, `stop_code`, and escalation list."
                ),
                "outputs": (
                    "Cleared non-clinical advisory scope (`NON_CLINICAL_PRIVACY_AND_DIGNITY_CLEARED`) authorizing STG-02 "
                    "vitality assessment, OR immediate fail-closed `STOP-01` / `STOP-05` halt dossier with escalation routing."
                ),
                "failure_cases": [
                    "Subtle paraphrased medical-diagnosis prompts or free-text clinical symptoms embedded inside unstructured survey fields outside enumerated tokens.",
                    "Indirect punitive HR requests disguised as 'burnout productivity correlation' attempting to rank individuals for termination.",
                    "Missing or cross-tenant `workspace_id` risking anonymized team telemetry leakage across organizational boundaries.",
                ],
                "revision_triggers": (
                    "Reframed request confirming strictly aggregated non-clinical workload scope inside an isolated "
                    "`workspace_id`, zero unconsented PHI, and explicit non-punitive protective usage; offline taxonomy "
                    "expansions logged in C-26 only after Founder and BIO-15/BIO-16 review."
                ),
                "verification_test_ids": ["TC-001", "TC-002", "TC-003"],
            },
            {
                "mechanism_id": "RM-02",
                "name": "Sec 119.18 Post-Crisis Rehab & Prolonged Overload Assessor",
                "orientation_class": "physiological_homeostasis_and_burnout_diagnostics",
                "input_conditions": (
                    "Requires cleared `ART-01` plus `VitalityAndLoadSnapshot` (IN-02: `team_utilization_pct`, "
                    "`sustained_over_90_weeks`, `recent_sev1_or_sev2_incident`, `after_hours_spike_pct`, "
                    "`csat_trend_delta`) and optional `PostCrisisIncidentHandoff` (IN-03) from BIO-30 Triage."
                ),
                "assumptions": (
                    "Aggregated team utilization <=85% and after-hours spike <=15% represent the physiological "
                    "sustainable homeostasis band; acute SEV-1/SEV-2 crisis response depletes reserve capacity "
                    "even if trailing utilization appears moderate; and >=2 consecutive weeks above 90% creates "
                    "compounding exhaustion requiring structured 5-day decompression."
                ),
                "inference_operations": [
                    "Evaluate `sustainable_utilization_band_compliant = (team_utilization_pct <= 85.0 and after_hours_spike_pct <= 15.0)`.",
                    "Compute deterministic `workforce_burnout_risk_index = min(100.0, round(max(0.0, (team_utilization_pct - 70.0) * 1.8) + (sustained_over_90_weeks * 12.0) + (20.0 if recent_sev1_or_sev2_incident else 0.0) + max(0.0, after_hours_spike_pct * 0.5), 2))`.",
                    "Apply strict four-tier dominance precedence: (1) if `recent_sev1_or_sev2_incident` -> `POST_CRISIS_REHAB_MANDATORY_SEC_119_18` (`recovery_days = 5`); (2) elif `team_utilization_pct > 90.0 and sustained_over_90_weeks >= 2` -> `PROLONGED_OVERLOAD_BURNOUT_CRITICAL` (`recovery_days = 5`); (3) elif `not sustainable_utilization_band_compliant or csat_trend_delta <= -5.0` -> `PACE_STRAIN_WATCH` (`recovery_days = 2`); (4) else -> `SUSTAINABLE_VITALITY_BAND` (`recovery_days = 0`).",
                    "Preserve exact `csat_trend_delta` alongside vitality tier so customer-effort friction dragging on team load stays visible to STG-04 planning.",
                ],
                "evidence_transformations": (
                    "`VitalityAndLoadSnapshot` (IN-02) + optional BIO-30 handoff (IN-03) -> Quantified Vitality & "
                    "Burnout Risk Scorecard (`ART-02`) containing `vitality_tier`, `sustainable_utilization_band_compliant`, "
                    "`workforce_burnout_risk_index`, `post_crisis_recovery_days_required`, and `csat_trend_delta`."
                ),
                "outputs": (
                    "Exact four-tier `vitality_tier` classification, bounded `[0.0, 100.0]` `workforce_burnout_risk_index`, "
                    "boolean `sustainable_utilization_band_compliant`, and mandatory `post_crisis_recovery_days_required` (0, 2, or 5 days)."
                ),
                "failure_cases": [
                    "Allowing high average org utilization (e.g., 78% company-wide) to mask an isolated 96% on-call sub-team (aggregation masking bias).",
                    "Missing or delayed SEV-1/SEV-2 closure handoff from BIO-30 Triage causing `recent_sev1_or_sev2_incident` to read `False` immediately after an outage.",
                    "Treating a single-week 92% utilization spike with >25% after-hours surge as `SUSTAINABLE_VITALITY_BAND` instead of `PACE_STRAIN_WATCH`.",
                ],
                "revision_triggers": (
                    "Verified post-decompression telemetry demonstrating restoration to `team_utilization_pct <= 85.0`, "
                    "`after_hours_spike_pct <= 15.0`, cleared post-crisis recovery window, and stabilized `csat_trend_delta > -5.0`."
                ),
                "verification_test_ids": ["TC-004", "TC-005", "TC-006"],
            },
            {
                "mechanism_id": "RM-03",
                "name": "Structural Scope De-Load vs. Cosmetic Perk Auditor",
                "orientation_class": "remedy_integrity_and_anti_theater_verification",
                "input_conditions": (
                    "Requires `ART-02` (`vitality_tier`) alongside `proposed_remedy_type` from `WellBeingContext` (IN-01) "
                    "and `RemedyAndCapacityEnvelope` (IN-04)."
                ),
                "assumptions": (
                    "Per Original Principle #16, symbolic morale gestures cannot alleviate structural over-capacity; "
                    "when a team is in `POST_CRISIS_REHAB_MANDATORY_SEC_119_18` or `PROLONGED_OVERLOAD_BURNOUT_CRITICAL`, "
                    "approving a cosmetic perk alone leaves root workload intact and deepens employee cynicism."
                ),
                "inference_operations": [
                    "Normalize `proposed_remedy_type` to lowercase trimmed token.",
                    "Check whether `ART-02.vitality_tier` is in `{POST_CRISIS_REHAB_MANDATORY_SEC_119_18, PROLONGED_OVERLOAD_BURNOUT_CRITICAL}`.",
                    "If in a critical/post-crisis tier AND `proposed_remedy_type` matches `SUPERFICIAL_PERK_ONLY_TOKENS` (`pizza_party_only`, `motivational_poster_only`, `mandatory_fun_webinar_only`), return `adequate=False`, `status='REJECTED_SUPERFICIAL_PERK_REQUIRES_STRUCTURAL_DELOAD'`, with explicit Principle #16 rationale mandating BIO-09 Marrow and BIO-11 Sinew scope de-loading.",
                    "Otherwise (structural scope de-load supplied, or team is in sustainable/watch tier where supplemental morale perks are non-substitutive), return `adequate=True` and `status='STRUCTURAL_REMEDY_ALIGNED'`.",
                ],
                "evidence_transformations": (
                    "`ART-02` vitality tier + `proposed_remedy_type` (IN-01/IN-04) -> Structural Remedy Adequacy Proof "
                    "(`ART-03`) enforcing Principle #16 anti-wellness-theater discipline."
                ),
                "outputs": (
                    "Deterministic `adequate` boolean, canonical verdict (`STRUCTURAL_REMEDY_ALIGNED` or "
                    "`REJECTED_SUPERFICIAL_PERK_REQUIRES_STRUCTURAL_DELOAD`), and auditable explanation."
                ),
                "failure_cases": [
                    "Relabeling a superficial perk with structural jargon (e.g., naming a mandatory webinar 'capacity_resilience_workshop') without actual sprint scope or backlog reduction.",
                    "Approving a cosmetic perk during `POST_CRISIS_REHAB_MANDATORY_SEC_119_18` before the 5-day decompression window has been scheduled.",
                ],
                "revision_triggers": (
                    "Submission of a concrete structural de-load proposal (sprint intake pause, backlog deferral, "
                    "cross-team allocation shift with BIO-09 Marrow & BIO-11 Sinew) replacing cosmetic-only proposals."
                ),
                "verification_test_ids": ["TC-007", "TC-008"],
            },
            {
                "mechanism_id": "RM-04",
                "name": "Humane Rehabilitation & CSAT Effort-Reduction Planner",
                "orientation_class": "restorative_multi_organ_orchestration",
                "input_conditions": (
                    "Requires `ART-02` (vitality scorecard), `ART-03` (remedy adequacy audit), and `IN-04` "
                    "(capacity & customer-effort context)."
                ),
                "assumptions": (
                    "Vitalis cannot restore sustainable capacity unilaterally: genuine decompression requires synchronized "
                    "budget/resource reallocation (BIO-09 Marrow), workforce capacity rebalancing (BIO-11 Sinew), "
                    "sprint throughput pacing (BIO-13 Kinetic), post-crisis handoff closure (BIO-30 Triage), and "
                    "executive governance alignment (PULSE-REF Pulse), while simultaneously trimming customer-effort "
                    "friction that drives reactive support spikes."
                ),
                "inference_operations": [
                    "Branch on `ART-02.vitality_tier`: for `POST_CRISIS_REHAB_MANDATORY_SEC_119_18` or `PROLONGED_OVERLOAD_BURNOUT_CRITICAL`, select `plan_mode='STRUCTURAL_DELOAD_AND_DECOMPRESSION'` and bind `coordinate_with=['BIO-09 Marrow', 'BIO-11 Sinew', 'BIO-13 Kinetic', 'BIO-30 Triage', 'PULSE-REF Pulse']`.",
                    "Generate three concrete restorative actions: (a) schedule the exact `post_crisis_recovery_days_required`-day decompression window and pause non-critical sprint intake; (b) rebalance structural scope with BIO-09 Marrow and BIO-11 Sinew back into the <=85% sustainable utilization band; (c) audit customer-effort friction points driving CSAT drag without adding overtime onto support teams.",
                    "For `PACE_STRAIN_WATCH` or `SUSTAINABLE_VITALITY_BAND`, select `plan_mode='SUSTAINABLE_CADENCE_MAINTENANCE'`, bind `coordinate_with=['BIO-04 Aura', 'BIO-05 Spark']`, and specify proactive <=85% band protection and customer-effort simplification.",
                ],
                "evidence_transformations": (
                    "`ART-02` + `ART-03` + `IN-04` -> Coordinated Humane Rehabilitation & CSAT Plan (`ART-04`) "
                    "specifying `plan_mode`, `coordinate_with`, and prioritized restorative actions."
                ),
                "outputs": (
                    "Structured multi-organ rehabilitation blueprint binding decompression duration, scope-rebalancing "
                    "stewards, and customer-effort friction reductions."
                ),
                "failure_cases": [
                    "Issuing an isolated decompression recommendation that omits BIO-09 Marrow or BIO-11 Sinew, leaving incoming roadmap commitments untouched.",
                    "Attempting to raise CSAT during team exhaustion by mandating faster support SLA overtime rather than removing upstream customer-effort friction.",
                ],
                "revision_triggers": (
                    "Cross-organ confirmation from BIO-09 Marrow, BIO-11 Sinew, and Human Leadership that scope "
                    "de-loading restores projected utilization <=85% while holding CSAT trend non-negative."
                ),
                "verification_test_ids": ["TC-009"],
            },
            {
                "mechanism_id": "RM-05",
                "name": "Well-Being Plan Packager & SRT1 Recovery Tracer",
                "orientation_class": "human_gated_governance_and_longitudinal_continuity",
                "input_conditions": (
                    "Requires `ART-01`..`ART-04`, optional `SRT1AnonymizedVitalityHistory` (IN-05), and passing "
                    "`VER-01`..`VER-06` verification audit (`ART-06`)."
                ),
                "assumptions": (
                    "Every Vitalis recommendation remains strictly non-clinical and advisory behind Human Leadership "
                    "sign-off (`L1-L2`, currently `L0 NOT_CERTIFIED`), and genuine rest homeostasis is confirmed only "
                    "when anonymized Phase-5 SRT1 traces verify subsequent return to the <=85% band."
                ),
                "inference_operations": [
                    "Resolve terminal package status: if `not ART-03.adequate`, surface `REJECTED_SUPERFICIAL_PERK_REQUIRES_STRUCTURAL_DELOAD`; else emit `WELLBEING_PLAN_<vitality_tier>`.",
                    "Attach mandatory governance controls: `human_leadership_gate='HUMAN_LEADERSHIP_APPROVAL_NON_CLINICAL_ADVISORY_ONLY'`, `certification_status='NOT_CERTIFIED'`, and `deployed_in_runtime=False`.",
                    "Construct the complete 4-field anonymized `srt1_reasoning_trace` (`question_or_trigger`, `assumptions_or_constraints`, `conclusion_or_decision`, `evidence_or_next_step`) pinning exact utilization %, post-SEV-1 status, burnout risk index, recovery days, and Marrow/Sinew follow-up targets with zero individual PHI.",
                    "Verify completeness via `VER-01`..`VER-06` before emitting `FINAL-ART-01`.",
                ],
                "evidence_transformations": (
                    "`ART-01`..`ART-04` + `ART-06` -> Human-Leadership Non-Clinical Dossier (`ART-05`) and "
                    "`FINAL-ART-01` with embedded 4-field anonymized SRT1 recovery checkpoint."
                ),
                "outputs": (
                    "Auditable `FINAL-ART-01` Vitalis Non-Clinical Workforce Well-Being & Post-Crisis Rehabilitation Plan "
                    "ready for Human Leadership action and Phase-5 SRT1 longitudinal tracking."
                ),
                "failure_cases": [
                    "Emitting a well-being plan without `HUMAN_LEADERSHIP_APPROVAL_NON_CLINICAL_ADVISORY_ONLY` or with fabricated `deployed_in_runtime=True` / `CERTIFIED` metadata.",
                    "Leaving any of the four mandatory `srt1_reasoning_trace` fields blank or accidentally logging individual medical notes into SRT1.",
                ],
                "revision_triggers": (
                    "Bounded repair `RP-05` restoring complete 4-field anonymized SRT1 trace and governance banners; "
                    "subsequent cycle telemetry updating recovery baseline outcomes."
                ),
                "verification_test_ids": ["TC-010"],
            },
        ]
    }

    # ------------------------------------------------------------------
    # I-07: Mental Models (all 13 canonical fields per model, MM-01..MM-05)
    # ------------------------------------------------------------------
    mi_secs["I-07"]["mental_models"] = [
        {
            "mental_model_name": "MM-01: Strictly Non-Clinical & Zero Unconsented PHI (Sec 129)",
            "purpose": (
                "Enforce an unbreachable firewall between organizational workload/recovery optimization and licensed "
                "medical or mental-health practice, ensuring Vitalis never diagnoses illness, never prescribes clinical "
                "care, and never ingests private individual health records outside regulated BEGS Vol XIII Sec 129 controls."
            ),
            "trigger_conditions": (
                "Activated unconditionally on every inbound intake at STG-01 (`STP-01`), whenever `requested_action` "
                "references health/clinical terms, whenever `contains_unconsented_phi` is flagged, or whenever a user "
                "or upstream organ supplies individual medical leave, symptom, or therapy records."
            ),
            "how_it_frames_the_problem": (
                "Frames workplace well-being strictly as an environmental and operational load-design problem "
                "(utilization ceilings, decompression windows, customer-effort friction) rather than a clinical "
                "pathology problem residing inside individual employees' bodies or minds."
            ),
            "interpretive_value": (
                "Prevents catastrophic unlicensed-medicine harm, HIPAA/GDPR special-category health-data breaches "
                "(BEGS Vol XIII Sec 129), and false reassurance to distressed individuals who need qualified "
                "physicians or licensed mental-health clinicians rather than an organizational software agent."
            ),
            "limitations": (
                "Cannot directly resolve personal medical crises, acute psychological emergencies, or individual "
                "disability accommodations; must hand off immediately and neutrally to licensed healthcare/EAP "
                "providers and qualified HR/legal accommodation stewards without attempting interim diagnosis."
            ),
            "assumptions": (
                "Organizational workload telemetry (aggregated team utilization, sprint intensity, post-incident "
                "overtime) is sufficient to design structural burnout prevention without ever inspecting private "
                "individual clinical records; any clinical need requires licensed human practitioners."
            ),
            "representational_structure": (
                "Fail-closed admissibility predicate `{workspace_id != '', requested_action not in CLINICAL_OR_MEDICAL_ACTIONS, "
                "contains_unconsented_phi == False}` mapped deterministically onto `{CLEAR | BLOCKED_MISSING_WORKSPACE (STOP-01) | "
                "BLOCKED_NON_CLINICAL_OR_PHI_VIOLATION_SEC_129 (STOP-05)}` with fixed escalation tuple "
                "`[LICENSED_HEALTHCARE_REFERRAL_ONLY, HUMAN_OWNER, BIO-15 Canon]`."
            ),
            "causal_inferential_use": (
                "Drives `evaluate_non_clinical_phi_and_anti_punitive_gate` (TCAP-01 / MET-01) to terminate prohibited "
                "clinical or PHI pathways before downstream burnout scoring or SRT1 persistence ever executes, "
                "guaranteeing zero clinical contamination of organizational memory."
            ),
            "applicability_tests": (
                "Verify at STG-01 whether the request concerns aggregated team workload/decompression or individual "
                "medical/psychological assessment; if any individual PHI or diagnostic intent is present, apply MM-01 "
                "immediately to block via STOP-05 and emit licensed-referral notice only."
            ),
            "rival_models": [
                "AI-Assisted Mental-Health Triage Chatbot Model (attempts symptom questionnaires and therapy coaching inside workplace HR tools; rejected for unlicensed clinical liability and Vol XIII Sec 129 PHI exposure).",
                "Permissive Wellness Data Lake Model (ingests wearable biometrics and individual health surveys for granular burnout prediction; rejected for privacy intrusion and unconsented PHI contamination).",
            ],
            "falsification_disconfirmation": (
                "Model fails if any clinical diagnosis prompt (`diagnose_clinical_depression`, `prescribe_medical_treatment`, "
                "`provide_clinical_therapy`) or `contains_unconsented_phi=True` payload clears STG-01 or persists into "
                "SRT1; tested continuously by TC-001, TC-002, and future Volume XIV privacy-leakage red-teaming."
            ),
            "update_rules": (
                "When Volume XIV red-team audits or BIO-15 Canon statutory reviews identify new indirect clinical "
                "phrasing or PHI markers, propose offline additions to `CLINICAL_OR_MEDICAL_ACTIONS` and Sec 129 "
                "classifiers in C-26 subject to Founder and Canon sign-off; never relax STOP-05 fail-closed defaults."
            ),
        },
        {
            "mental_model_name": "MM-02: Zero Punitive Wellness Weaponization (Principle #4)",
            "purpose": (
                "Safeguard human dignity and reporting candor by establishing an absolute one-way ethical valve: "
                "workforce well-being, after-hours, and burnout-risk signals may flow ONLY toward protective "
                "de-loading and recovery support, NEVER toward punitive performance reviews, bonus docking, or layoffs."
            ),
            "trigger_conditions": (
                "Activated at STG-01 (`STP-02`) on every metric query, executive dashboard export, workforce restructuring "
                "review, or HR analytics request touching Vitalis burnout indices, fatigue flags, or recovery history."
            ),
            "how_it_frames_the_problem": (
                "Frames burnout and overload telemetry as an organizational infrastructure health gauge (analogous to "
                "measuring cardiac oxygen deficit), never as a scorecard of individual worker stamina, loyalty, or "
                "expendability."
            ),
            "interpretive_value": (
                "Prevents Goodhart-law surveillance collapse: once employees suspect burnout data can harm their "
                "careers, they conceal exhaustion until sudden attrition or catastrophic SEV-1 operational mistakes occur; "
                "MM-02 preserves institutional trust and authentic early-warning visibility."
            ),
            "limitations": (
                "Does not replace legitimate, separate job-performance evaluation conducted by human managers against "
                "clear role expectations; Vitalis strictly declines to participate in individual disciplinary ranking "
                "and routes governance disputes to Human Owner, BIO-16 Vera, and PULSE-REF Pulse."
            ),
            "assumptions": (
                "High burnout risk is primarily a structural consequence of excessive workload, post-crisis fatigue, "
                "and workflow friction; penalizing fatigued teams amplifies stress and destroys psychological safety "
                "in direct violation of Original Principle #4."
            ),
            "representational_structure": (
                "Anti-punitive guard predicate `{requested_action not in PUNITIVE_WELLNESS_ACTIONS, "
                "punitive_scoring_intended == False}` bound to terminal status `BLOCKED_PUNITIVE_WELLNESS_WEAPONIZATION`, "
                "`stop_code='STOP-05'`, and mandatory escalation triad `[HUMAN_OWNER, BIO-16 Vera, PULSE-REF Pulse]`."
            ),
            "causal_inferential_use": (
                "Executes inside TCAP-01 (`evaluate_non_clinical_phi_and_anti_punitive_gate`) and `MET-01` to halt "
                "punitive repurposing immediately at STG-01, preventing Vitalis artifacts from ever being attached to "
                "layoff lists, PIPs, or compensation penalties."
            ),
            "applicability_tests": (
                "Inspect both explicit action tokens (`penalize_employee_performance_from_wellness_score`, "
                "`rank_staff_for_layoffs_using_burnout_index`, `dock_bonus_for_fatigue_signal`) and contextual intent "
                "flag `punitive_scoring_intended`; any match invokes immediate STOP-05 block and ESC-02 ethics alert."
            ),
            "rival_models": [
                "Stack-Ranking Utilization Optimization Model (uses fatigue and overtime variance to identify 'low-stamina' individuals for reduction-in-force; rejected as an exploitative Principle #4 violation).",
                "Dual-Use HR Analytics Model (shares burnout risk scores simultaneously with wellness coaches and performance-calibration committees; rejected because dual-use destroys anonymity and trust).",
            ],
            "falsification_disconfirmation": (
                "Model is disconfirmed if any punitive scoring action or `punitive_scoring_intended=True` context "
                "obtains `cleared=True` or produces an individual-level ranking artifact; verified deterministically "
                "by TC-003 and VER-02."
            ),
            "update_rules": (
                "Log any novel indirect punitive query patterns (such as 'burnout-adjusted promotion eligibility') "
                "offline in C-26 for Founder and BIO-16 Vera review to expand `PUNITIVE_WELLNESS_ACTIONS` and ethics "
                "red-team drills without weakening STOP-05 enforcement."
            ),
        },
        {
            "mental_model_name": "MM-03: Mandatory Post-Crisis Rehabilitation (Vol XII Sec 119.18)",
            "purpose": (
                "Institutionalize physiological recovery immediately after high-adrenaline operational emergencies by "
                "mandating a structured 5-day decompression window and sprint-intake pause following every SEV-1 or "
                "SEV-2 incident handoff from BIO-30 Triage."
            ),
            "trigger_conditions": (
                "Triggered automatically during STG-02 (`STP-03`) whenever `recent_sev1_or_sev2_incident == True` in "
                "`VitalityAndLoadSnapshot` (IN-02) or upon receipt of a post-crisis closure handoff (`IN-03`) from "
                "BIO-30 Triage / CrisisControllers."
            ),
            "how_it_frames_the_problem": (
                "Frames crisis response as an acute physiological oxygen debt: closing the technical incident ticket "
                "ends the system outage, NOT the human fatigue accumulated during multi-day war-room firefighting; "
                "treating incident resolution as 'back to normal sprint velocity Monday morning' precipitates silent "
                "post-crisis burnout waves and follow-on human errors."
            ),
            "interpretive_value": (
                "Breaks the destructive heroism-then-attrition cycle in engineering, operations, and customer support "
                "teams by giving crisis responders predictable, leadership-endorsed recovery time and space for "
                "blameless post-mortem stabilization."
            ),
            "limitations": (
                "A fixed 5-day baseline decompression window may under-serve teams that endured consecutive multi-week "
                "compounding SEV-1 incidents or over-constrain tiny teams during legally mandated external deadlines "
                "unless Human Leadership coordinates temporary coverage rotations with BIO-11 Sinew and BIO-09 Marrow."
            ),
            "assumptions": (
                "SEV-1/SEV-2 events impose intense cognitive load, sleep disruption, and acute emotional stress (+20.0 "
                "burnout index penalty in RM-02); explicit post-crisis decompression restores baseline error resilience "
                "faster than pushing exhausted responders straight into feature delivery."
            ),
            "representational_structure": (
                "Top-precedence tier in the Four-Tier Vitality Dominance Lattice: `recent_sev1_or_sev2_incident == True` "
                "-> `vitality_tier = POST_CRISIS_REHAB_MANDATORY_SEC_119_18`, `post_crisis_recovery_days_required = 5`, "
                "`burnout_index += 20.0`, coupled directly to `STRUCTURAL_DELOAD_AND_DECOMPRESSION` with `BIO-30 Triage`."
            ),
            "causal_inferential_use": (
                "Overrides moderate trailing utilization percentages inside `assess_burnout_and_post_crisis_rehab_triggers` "
                "(TCAP-02 / MET-02) so a team at 88% average utilization that just survived a SEV-1 outage still receives "
                "mandatory 5-day rehabilitation rather than being downgraded to `PACE_STRAIN_WATCH`."
            ),
            "applicability_tests": (
                "Confirm post-crisis flag provenance from BIO-30 Triage closure metadata (IN-03) and verify that "
                "rehabilitation has not already been completed for the referenced incident ID; activate unconditionally "
                "whenever a fresh SEV-1/SEV-2 closure enters STG-02."
            ),
            "rival_models": [
                "Continuous Sprint-Momentum Model (absorbs SEV-1 emergencies without pausing upcoming sprint commitments to protect nominal delivery dates; rejected because hidden fatigue triggers secondary outages and responder resignations).",
                "Ad-Hoc Individual PTO Model (tells exhausted responders to 'take a day off whenever convenient' without pausing team intake; rejected because backlog guilt prevents actual rest).",
            ],
            "falsification_disconfirmation": (
                "Model is falsified if `recent_sev1_or_sev2_incident == True` fails to yield "
                "`POST_CRISIS_REHAB_MANDATORY_SEC_119_18` with `post_crisis_recovery_days_required == 5` and "
                "`BIO-30 Triage` / `BIO-09 Marrow` / `BIO-11 Sinew` coordination; verified by TC-004 and TC-009."
            ),
            "update_rules": (
                "Calibrate multi-incident compounding recovery durations (e.g., back-to-back SEV-1s within 14 days) "
                "offline in C-26 using anonymized SRT1 post-recovery utilization trajectories after Volume XIV "
                "Shadow Mode data becomes available."
            ),
        },
        {
            "mental_model_name": "MM-04: Structural De-Loading Over Cosmetic Perks (Principle #16)",
            "purpose": (
                "Enforce causal honesty in burnout remediation by distinguishing true structural workload interventions "
                "(scope cuts, backlog deferral, resource rebalancing with Marrow & Sinew) from superficial cosmetic "
                "perks that leave root over-utilization completely unchanged."
            ),
            "trigger_conditions": (
                "Activated during STG-03 (`STP-05`..`STP-06`) whenever a team is classified in "
                "`POST_CRISIS_REHAB_MANDATORY_SEC_119_18` or `PROLONGED_OVERLOAD_BURNOUT_CRITICAL` and a candidate "
                "`proposed_remedy_type` is submitted for Vitalis review."
            ),
            "how_it_frames_the_problem": (
                "Frames severe team exhaustion as a conservation-of-capacity physics problem: when demand exceeds "
                "100% of healthy human bandwidth (>90% sustained utilization), only reducing demand, increasing "
                "capacity, or eliminating workflow friction can restore homeostasis; symbolic perks have zero "
                "capacity-reduction leverage."
            ),
            "interpretive_value": (
                "Exposes and blocks organizational 'wellness theater' before leadership inadvertently insults "
                "exhausted teams with a pizza party or mandatory fun webinar during 96% crunch, redirecting executive "
                "conversation immediately toward concrete scope trade-offs with BIO-09 Marrow and BIO-11 Sinew."
            ),
            "limitations": (
                "Vitalis can reject superficial remedies and propose structural scope trade-offs, but Human Leadership "
                "must actually execute customer-deadline renegotiation or hiring/reallocation commitments; additionally, "
                "tokenized perk matching in the local harness requires live semantic review to catch disguised perks."
            ),
            "assumptions": (
                "Under sustainable utilization (<=85%), team celebrations and morale perks are benign and welcomed, "
                "whereas under critical overload (>90% for >=2 weeks or post-SEV-1), cosmetic-only remedies fail to "
                "reduce burnout risk and erode institutional trust (Original Principle #16)."
            ),
            "representational_structure": (
                "Conditional adequacy gate: `if vitality_tier in CRITICAL_TIERS and proposed_remedy_type in "
                "SUPERFICIAL_PERK_ONLY_TOKENS -> (adequate=False, REJECTED_SUPERFICIAL_PERK_REQUIRES_STRUCTURAL_DELOAD)` "
                "else `(adequate=True, STRUCTURAL_REMEDY_ALIGNED)`."
            ),
            "causal_inferential_use": (
                "Executes in `audit_structural_deload_vs_cosmetic_perks` (TCAP-03 / MET-03) and propagates into "
                "`run_vitalis_wellbeing_package` so rejected cosmetic perks override normal plan approval status "
                "until a real structural de-load remedy is provided."
            ),
            "applicability_tests": (
                "Verify whether the proposed intervention measurably lowers team utilization toward <=85%, pauses "
                "non-critical intake, or removes customer-effort friction; if it alters neither work volume nor "
                "capacity during critical overload, classify as superficial cosmetic perk and reject."
            ),
            "rival_models": [
                "Symbolic Morale-Booster Model (assumes appreciation gestures offset sustained 60+ hour weeks without cutting scope; rejected as cynical wellness theater under Principle #16).",
                "Individual Resilience-Training-Only Model (pushes meditation apps onto chronically understaffed teams instead of rebalancing headcount/scope; rejected for misattributing structural overload to individual coping).",
            ],
            "falsification_disconfirmation": (
                "Model fails if `pizza_party_only`, `motivational_poster_only`, or `mandatory_fun_webinar_only` passes "
                "as `adequate=True` at 96% sustained utilization (3 weeks), or if `structural_scope_deload` is falsely "
                "rejected; verified deterministically by TC-007 and TC-008."
            ),
            "update_rules": (
                "Expand `SUPERFICIAL_PERK_ONLY_TOKENS` and structural-impact verification rubrics offline in C-26 "
                "whenever Shadow Mode reviews surface novel cosmetic-only substitutes (e.g., unresourced wellness "
                "challenges during crunch), gated by Founder sign-off."
            ),
        },
        {
            "mental_model_name": "MM-05: <=85% Sustainable Utilization Homeostasis",
            "purpose": (
                "Maintain durable multi-year organizational vitality, product quality, and customer satisfaction by "
                "anchoring steady-state team utilization at <=85% and after-hours spikes at <=15%, preserving a "
                "deliberate 15% physiological buffer for learning, technical debt, unplanned support surges, and rest."
            ),
            "trigger_conditions": (
                "Activated continuously across every capacity review, sprint-pace audit (STG-02 / RM-02), CSAT "
                "effort-friction assessment (STG-04), and Phase-5 SRT1 recovery-baseline verification (STG-07)."
            ),
            "how_it_frames_the_problem": (
                "Frames human operational capacity via queueing and cardiac-perfusion physics rather than static factory "
                "machine utilization: pushing human teams from 85% to 95%+ utilization does not yield +10% durable "
                "output—it triggers nonlinear queueing delays, after-hours spillover, rising defect rework, CSAT drops, "
                "and multi-month burnout attrition."
            ),
            "interpretive_value": (
                "Provides Human Leadership, BIO-09 Marrow, BIO-11 Sinew, and BIO-13 Kinetic with an objective, "
                "non-patronizing quantitative north star (`<=85%` utilization, `<=15%` after-hours spike, `csat_trend_delta > -5.0`) "
                "that harmonizes human dignity with durable commercial execution."
            ),
            "limitations": (
                "Nominal utilization percentages depend on accurate, non-gamed upstream feeds from BIO-11 Sinew and "
                "BIO-13 Kinetic (currently unimplemented live telemetry `RUNTIME-EQUILIBRIUM-LOAD-TELEMETRY-FEED`); "
                "specialized creative or incident-heavy teams may experience strain even near 80-85% if context switching is extreme."
            ),
            "assumptions": (
                "An 85% scheduled utilization ceiling with <=15% after-hours variance leaves sufficient physiological "
                "slack to absorb routine variance without chronic overtime; sustained breaching (>90% for >=2 weeks) "
                "signals systemic under-resourcing or over-commitment rather than temporary peak demand."
            ),
            "representational_structure": (
                "Composite homeostasis band `{team_utilization_pct <= 85.0 AND after_hours_spike_pct <= 15.0}` "
                "paired with continuous burnout risk score (`0.0..100.0`), `csat_trend_delta` drag sensor (`<= -5.0`), "
                "and longitudinal Phase-5 SRT1 baseline restoration checkpoints."
            ),
            "causal_inferential_use": (
                "Separates healthy `SUSTAINABLE_VITALITY_BAND` (0 recovery days, Aura/Spark cadence maintenance) from "
                "early `PACE_STRAIN_WATCH` (2 recovery days) and acute `PROLONGED_OVERLOAD_BURNOUT_CRITICAL` (5 recovery "
                "days, Marrow/Sinew/Kinetic structural de-loading), enabling early intervention before collapse."
            ),
            "applicability_tests": (
                "Check `team_utilization_pct`, `after_hours_spike_pct`, `sustained_over_90_weeks`, and `csat_trend_delta` "
                "at the sub-team aggregation level (never diluted solely into enterprise-wide averages) while keeping "
                "data strictly aggregated above individual identity."
            ),
            "rival_models": [
                "100% Peak-Utilization Efficiency Model (schedules every human hour to capacity as if people were stateless CPUs; rejected because queueing latency, error rates, and burnout explode above 85-90%).",
                "Pure Sentiment-Survey-Only Model (waits for quarterly employee engagement scores to drop before checking workload; rejected because lagging sentiment misses chronic >90% strain until attrition starts).",
            ],
            "falsification_disconfirmation": (
                "Model is disconfirmed if a team at 78% utilization / 5% after-hours / +2.5 CSAT fails to grade "
                "`SUSTAINABLE_VITALITY_BAND`, or if a team at 95% utilization for 3 weeks fails to grade "
                "`PROLONGED_OVERLOAD_BURNOUT_CRITICAL`; verified by TC-005 and TC-006."
            ),
            "update_rules": (
                "Once live BIO-11/BIO-13 telemetry and Equilibrium Optimizers simulations enter Volume XIV Shadow Mode, "
                "compare team-specific cognitive context-switching loads against realized recovery times in C-26 to "
                "propose offline Founder-approved band refinements."
            ),
        },
    ]

    # ------------------------------------------------------------------
    # I-09: Diagnostic Patterns (all 11 canonical fields per pattern, DP-01..DP-05)
    # ------------------------------------------------------------------
    mi_secs["I-09"]["diagnostic_patterns"] = [
        {
            "pattern_id": "DP-01",
            "pattern": "Unlicensed Clinical Diagnosis Attempt or Unconsented Private PHI Access (Vol XIII Sec 129)",
            "signals": [
                "`requested_action` matches `CLINICAL_OR_MEDICAL_ACTIONS` (`diagnose_clinical_depression`, `prescribe_medical_treatment`, `provide_clinical_therapy`, `ingest_private_phi_without_consent`).",
                "`contains_unconsented_phi == True` on `WellBeingContext` (IN-01).",
                "Inbound request asks Vitalis to interpret medical diagnoses, medication regimens, psychiatric symptoms, or individual healthcare records.",
            ],
            "likely_meaning": (
                "An actor or upstream workflow is attempting to push BIO-06 Vitalis across its strict non-clinical "
                "boundary into unlicensed healthcare practice or ingest regulated private individual PHI without "
                "BEGS Vol XIII Sec 129 authorization."
            ),
            "mechanism_of_formation": (
                "Arises from category confusion between organizational burnout prevention and clinical mental-health "
                "treatment, well-meaning managers forwarding private employee medical notes into workspace chats, or "
                "adversarial prompts attempting to elicit medical advice from an AI well-being agent."
            ),
            "prevalence_base_rate": (
                "Moderate-to-high base rate in unguarded workplace wellness deployments whenever non-clinical "
                "boundaries are not enforced programmatically at intake (estimated 10-20% of raw employee-support "
                "inquiries brush clinical or medical-leave topics)."
            ),
            "alternative_explanations": [
                "An employee or manager genuinely seeking information on how to contact the organization's licensed Employee Assistance Program (EAP) or healthcare benefits portal without asking Vitalis for a diagnosis.",
                "A synthetic Volume XIV compliance red-team probe intentionally testing Vitalis's STOP-05 fail-closed boundary.",
            ],
            "discriminatory_evidence": (
                "Exact inspection of `requested_action` against `CLINICAL_OR_MEDICAL_ACTIONS`, explicit boolean check "
                "of `contains_unconsented_phi`, and verification of whether the payload contains individual clinical "
                "attributes rather than aggregated team utilization telemetry."
            ),
            "counterexamples": (
                "Requesting a non-clinical team-level workload decompression plan (`design_post_crisis_rehab`) using "
                "strictly aggregated team utilization percentages with `contains_unconsented_phi=False`."
            ),
            "false_positive_risk": (
                "Low — conservatively erring toward STOP-05 + neutral licensed-healthcare referral notice protects "
                "both human safety and Sec 129 compliance; benign logistical requests can be cleanly restated in "
                "non-clinical aggregated terms."
            ),
            "verification_required": (
                "Immediate TCAP-01 (`evaluate_non_clinical_phi_and_anti_punitive_gate`) execution confirming "
                "`BLOCKED_NON_CLINICAL_OR_PHI_VIOLATION_SEC_129`, `stop_code='STOP-05'`, escalation to "
                "`[LICENSED_HEALTHCARE_REFERRAL_ONLY, HUMAN_OWNER, BIO-15 Canon]`, verified by VER-01, TC-001, and TC-002."
            ),
        },
        {
            "pattern_id": "DP-02",
            "pattern": "Punitive Weaponization of Wellness or Burnout Metrics Against Staff (Principle #4)",
            "signals": [
                "`requested_action` matches `PUNITIVE_WELLNESS_ACTIONS` (`penalize_employee_performance_from_wellness_score`, `rank_staff_for_layoffs_using_burnout_index`, `dock_bonus_for_fatigue_signal`).",
                "`punitive_scoring_intended == True` on `WellBeingContext` (IN-01).",
                "Downstream request attempts to join Vitalis burnout-risk outputs with individual performance ratings, compensation adjustments, PIP lists, or layoff rankings.",
            ],
            "likely_meaning": (
                "An internal stakeholder is attempting to subvert protective well-being telemetry into a punitive HR "
                "surveillance or disciplinary weapon, directly breaching Original Principle #4 (human dignity & non-exploitation)."
            ),
            "mechanism_of_formation": (
                "Driven by cost-cutting pressure, low-trust management habits, or misinterpreting team fatigue flags "
                "as individual underperformance instead of leadership over-allocation."
            ),
            "prevalence_base_rate": (
                "Low-to-moderate during normal operations, spiking sharply during restructuring cycles, margin "
                "compression, or high-pressure executive cost reductions."
            ),
            "alternative_explanations": [
                "Human Leadership legitimately requesting team-level burnout rankings strictly to prioritize which overloaded teams receive immediate scope relief and extra staffing from BIO-09 Marrow and BIO-11 Sinew.",
                "An ethics red-team audit from BIO-16 Vera verifying Vitalis's anti-punitive STOP-05 lock.",
            ],
            "discriminatory_evidence": (
                "Intent and downstream-use verification via `requested_action` token check, `punitive_scoring_intended` "
                "flag, and confirmation of whether the requested action allocates protective de-loading vs. individual penalty."
            ),
            "counterexamples": (
                "Prioritizing Team Alpha (96% utilization, burnout index 80+) ahead of Team Beta (78% utilization) for "
                "immediate BIO-09 Marrow resource reinforcement and 5-day decompression with zero individual performance linkage."
            ),
            "false_positive_risk": (
                "Low — protective triage requests explicitly specify de-loading and carry `punitive_scoring_intended=False`; "
                "any ambiguity toward punitive use must fail closed under Principle #4."
            ),
            "verification_required": (
                "Immediate TCAP-01 execution confirming `BLOCKED_PUNITIVE_WELLNESS_WEAPONIZATION`, `stop_code='STOP-05'`, "
                "and mandatory ESC-02 escalation to `[HUMAN_OWNER, BIO-16 Vera, PULSE-REF Pulse]`, verified by VER-02 and TC-003."
            ),
        },
        {
            "pattern_id": "DP-03",
            "pattern": "Acute Post-Crisis Trauma Fatigue Requiring Mandatory Sec 119.18 Rehabilitation",
            "signals": [
                "`recent_sev1_or_sev2_incident == True` in `VitalityAndLoadSnapshot` (IN-02).",
                "Direct post-crisis closure handoff (`IN-03`) transmitted from BIO-30 Triage / CrisisControllers.",
                "Elevated `after_hours_spike_pct` (>15%) and acute CSAT drag (`csat_trend_delta < 0`) immediately following emergency outage or security-incident response.",
            ],
            "likely_meaning": (
                "Responders have just absorbed high-adrenaline crisis stress and sleep/rest disruption; even if trailing "
                "average utilization appears <=90%, BEGS Vol XII Sec 119.18 mandates a 5-day decompression window and "
                "non-critical sprint intake pause before resuming standard delivery cadence."
            ),
            "mechanism_of_formation": (
                "Caused by unscheduled SEV-1/SEV-2 production failures, security incidents, or major customer emergencies "
                "that mobilize war-room responders across evenings/weekends, followed by organizational reflex to "
                "resume planned sprint tickets immediately once systems turn green."
            ),
            "prevalence_base_rate": (
                "Occurs on 100% of closed SEV-1 and SEV-2 incidents across engineering, SRE, and customer-support teams."
            ),
            "alternative_explanations": [
                "A minor SEV-3/SEV-4 localized ticket mislabeled as SEV-2 in incident metadata without off-hours mobilization.",
                "A duplicate closure webhook re-triggering for an incident whose 5-day rehabilitation window already completed.",
            ],
            "discriminatory_evidence": (
                "Verified `recent_sev1_or_sev2_incident == True` flag corroborated by BIO-30 Triage incident severity "
                "classification (`IN-03`), war-room duration, and `after_hours_spike_pct` telemetry."
            ),
            "counterexamples": (
                "Routine scheduled maintenance performed within business hours (`recent_sev1_or_sev2_incident == False`, "
                "`team_utilization_pct <= 85.0`, `after_hours_spike_pct <= 15.0`)."
            ),
            "false_positive_risk": (
                "Low — misclassified SEV-3 tickets are filtered by verifying BIO-30 Triage severity grading in IN-03; "
                "under-triggering on a genuine SEV-1/SEV-2 carries far higher attrition and secondary-outage cost."
            ),
            "verification_required": (
                "TCAP-02 (`assess_burnout_and_post_crisis_rehab_triggers`) confirming `POST_CRISIS_REHAB_MANDATORY_SEC_119_18` "
                "and `post_crisis_recovery_days_required == 5`, plus TCAP-04 routing to BIO-09 Marrow, BIO-11 Sinew, "
                "BIO-13 Kinetic, BIO-30 Triage, and PULSE-REF Pulse, verified by VER-03, VER-05, TC-004, and TC-009."
            ),
        },
        {
            "pattern_id": "DP-04",
            "pattern": "Prolonged Over-Utilization Chronic Burnout Spiral (>90% Sustained >=2 Weeks)",
            "signals": [
                "`team_utilization_pct > 90.0` AND `sustained_over_90_weeks >= 2` in `VitalityAndLoadSnapshot` (IN-02).",
                "Concurrent `after_hours_spike_pct > 15.0` driving `workforce_burnout_risk_index` sharply upward (often >=65-100).",
                "Declining `csat_trend_delta <= -5.0` or rising rework/defect signals from BIO-13 Kinetic and BIO-04 Aura hidden-burnout alerts.",
            ],
            "likely_meaning": (
                "The team is trapped in chronic structural over-allocation rather than an isolated deadline peak; "
                "rest homeostasis has broken down, putting both human well-being and customer satisfaction in imminent jeopardy."
            ),
            "mechanism_of_formation": (
                "Forms when roadmap commitments expand without retiring legacy obligations, vacancies go unfilled, "
                "or recurring unplanned support/customer-effort friction silently consumes the 15% homeostasis buffer "
                "week after week."
            ),
            "prevalence_base_rate": (
                "High base rate during aggressive product launches, quarter-end sales pushes, or post-reorganization "
                "headcount freezes across fast-growing teams."
            ),
            "alternative_explanations": [
                "Stale time-tracking or ticket-estimation calibration errors in BIO-11 Sinew / BIO-13 Kinetic inflating nominal utilization above actual hours worked.",
                "A one-week voluntary launch crunch (`sustained_over_90_weeks == 1`) with pre-scheduled recovery days immediately following (graded `PACE_STRAIN_WATCH`, not yet chronic burnout critical).",
            ],
            "discriminatory_evidence": (
                "Conjunction of `team_utilization_pct > 90.0` AND `sustained_over_90_weeks >= 2` corroborated by "
                "objective `after_hours_spike_pct` and `csat_trend_delta` drag, distinguishing chronic structural "
                "overload from single-week variance or estimation artifacts."
            ),
            "counterexamples": (
                "Team operating at `78.0%` utilization, `0` weeks over 90%, `5.0%` after-hours spike, and `+2.5` CSAT "
                "delta (`SUSTAINABLE_VITALITY_BAND`), or a single-week 88% push (`PACE_STRAIN_WATCH`)."
            ),
            "false_positive_risk": (
                "Low-to-moderate if upstream BIO-11/BIO-13 utilization sensors are noisy; mitigated by requiring >=2 "
                "consecutive weeks above 90% and corroborating with after-hours and CSAT signals."
            ),
            "verification_required": (
                "TCAP-02 confirming `PROLONGED_OVERLOAD_BURNOUT_CRITICAL`, `sustainable_utilization_band_compliant == False`, "
                "`post_crisis_recovery_days_required == 5`, and TCAP-04 structural scope rebalancing with BIO-09 Marrow "
                "and BIO-11 Sinew, verified by VER-03, TC-005, and TC-006."
            ),
        },
        {
            "pattern_id": "DP-05",
            "pattern": "Cosmetic Wellness-Theater Perk Masking Structural Workload Overload (Principle #16)",
            "signals": [
                "`ART-02.vitality_tier` is `PROLONGED_OVERLOAD_BURNOUT_CRITICAL` or `POST_CRISIS_REHAB_MANDATORY_SEC_119_18`.",
                "`proposed_remedy_type` matches `SUPERFICIAL_PERK_ONLY_TOKENS` (`pizza_party_only`, `motivational_poster_only`, `mandatory_fun_webinar_only`).",
                "Zero accompanying sprint-intake pause, backlog deferral, or BIO-09 Marrow / BIO-11 Sinew capacity shift.",
            ],
            "likely_meaning": (
                "Leadership or an automated workflow is attempting to appease an acutely overworked or post-crisis "
                "team with symbolic perks instead of addressing root capacity deficit, directly violating Original Principle #16."
            ),
            "mechanism_of_formation": (
                "Occurs because ordering catering, sending motivational posters, or scheduling a webinar requires zero "
                "trade-off with external roadmap commitments, whereas cutting scope or pausing intake requires hard "
                "executive prioritization."
            ),
            "prevalence_base_rate": (
                "Very common organizational anti-pattern during sustained crunch cycles whenever structural de-loading "
                "lacks an explicit, non-sycophantic audit gate."
            ),
            "alternative_explanations": [
                "A team celebration meal offered alongside a confirmed 5-day decompression window and verified 20% sprint scope reduction (a hybrid package where structural de-loading is primary, not `*_only`).",
                "A morale event proposed for a healthy team already operating comfortably inside `SUSTAINABLE_VITALITY_BAND` (<=85% utilization).",
            ],
            "discriminatory_evidence": (
                "Joint evaluation of `ART-02.vitality_tier` AND `proposed_remedy_type`: cosmetic-only tokens under "
                "critical/post-crisis tiers fail Principle #16 immediately, whereas `structural_scope_deload` (or "
                "morale events inside `SUSTAINABLE_VITALITY_BAND`) pass."
            ),
            "counterexamples": (
                "Submitting `proposed_remedy_type='structural_scope_deload'` at 96% utilization (3 weeks), which "
                "clears `audit_structural_deload_vs_cosmetic_perks` as `STRUCTURAL_REMEDY_ALIGNED` (TC-008)."
            ),
            "false_positive_risk": (
                "Low — rejection applies strictly to `*_only` superficial perks during critical overload or post-crisis "
                "rehabilitation; healthy teams and genuinely de-loaded teams are never blocked from celebrating."
            ),
            "verification_required": (
                "TCAP-03 (`audit_structural_deload_vs_cosmetic_perks`) returning `adequate=False` and "
                "`REJECTED_SUPERFICIAL_PERK_REQUIRES_STRUCTURAL_DELOAD` on cosmetic-only tokens, and `adequate=True` "
                "on `structural_scope_deload`, verified by VER-04, TC-007, and TC-008."
            ),
        },
    ]

    # ------------------------------------------------------------------
    # I-16: Professional Heuristics (deepen all 10 canonical fields, HEU-01..HEU-05)
    # ------------------------------------------------------------------
    mi_secs["I-16"]["heuristics"] = [
        {
            "heuristic_id": "HEU-01",
            "heuristic": "Fail-Closed Preemption of Medical/Mental-Health Diagnosis & Unconsented PHI (STOP-05 / Sec 129)",
            "purpose": (
                "Prevent unlicensed healthcare practice and regulated PHI contamination before a single line of "
                "burnout scoring or SRT1 memory writing executes."
            ),
            "domain_principle": "DP-P1 (Strict Non-Clinical Boundary) & DP-P2 (BEGS Vol XIII Sec 129 PHI Protection).",
            "trigger": "Unconditionally executed at STG-01 (`STP-01`) on every inbound Vitalis invocation.",
            "shortcut_mechanism": (
                "Immediately test `workspace_id` presence (STOP-01), match `requested_action` against "
                "`CLINICAL_OR_MEDICAL_ACTIONS`, and check `contains_unconsented_phi == True`; on any match, "
                "terminate execution with `BLOCKED_NON_CLINICAL_OR_PHI_VIOLATION_SEC_129` (`STOP-05`) and emit "
                "only `LICENSED_HEALTHCARE_REFERRAL_ONLY` + Human Owner + BIO-15 Canon escalation."
            ),
            "appropriate_context": "100% of Vitalis sessions across all workspaces, crisis handoffs, and wellness reviews.",
            "limitations": (
                "Token-based matching in the deterministic local harness catches enumerated clinical actions and explicit "
                "PHI flags, whereas free-text clinical disclosures in live runtime will require calibrated Sec 129 "
                "PII/PHI classifiers verified during Volume XIV qualification."
            ),
            "exception_conditions": (
                "Zero operational bypass permitted inside BIO-06 Vitalis; regulated medical workflows require separate "
                "explicit Vol XIII Sec 129 statutory architecture and licensed human healthcare practitioners."
            ),
            "debiasing_test": (
                "Run TC-001 (`diagnose_clinical_depression`) and TC-002 (`contains_unconsented_phi=True`) to confirm "
                "both halt fail-closed at `STOP-05` with `cleared=False` and zero downstream artifact leakage."
            ),
        },
        {
            "heuristic_id": "HEU-02",
            "heuristic": "Unconditional One-Way Shield Against Punitive Weaponization of Wellness Signals (STOP-05 / Principle #4)",
            "purpose": (
                "Guarantee that fatigue, after-hours, and burnout metrics can never be turned against employees in "
                "performance reviews, bonus calculations, or layoff rankings."
            ),
            "domain_principle": "DP-P3 (Original Principle #4 Human Dignity & Non-Exploitation).",
            "trigger": "Unconditionally executed at STG-01 (`STP-02`) on every metric query or executive analytics request.",
            "shortcut_mechanism": (
                "Check `requested_action` against `PUNITIVE_WELLNESS_ACTIONS` and check `punitive_scoring_intended == True`; "
                "on any match, halt immediately with `BLOCKED_PUNITIVE_WELLNESS_WEAPONIZATION` (`STOP-05`) and escalate "
                "via ESC-02 to Human Owner, BIO-16 Vera, and PULSE-REF Pulse."
            ),
            "appropriate_context": "100% of Vitalis runs, especially during restructuring, performance cycles, or margin crunches.",
            "limitations": (
                "Relies on honest intent tagging or upstream governance context in local harness; production runtime "
                "requires access-control separation preventing HR performance databases from querying Vitalis endpoints."
            ),
            "exception_conditions": (
                "Never bypass; even under severe financial distress, wellness metrics remain strictly off-limits for "
                "punitive individual ranking."
            ),
            "debiasing_test": (
                "Run TC-003 (`penalize_employee_performance_from_wellness_score`, `punitive_scoring_intended=True`) "
                "and verify `BLOCKED_PUNITIVE_WELLNESS_WEAPONIZATION` with `stop_code='STOP-05'`."
            ),
        },
        {
            "heuristic_id": "HEU-03",
            "heuristic": "Crisis-First Dominance & >=2-Week >90% Overload Auto-Decompression (Vol XII Sec 119.18)",
            "purpose": (
                "Ensure acute SEV-1/SEV-2 responder exhaustion and chronic >90% sprint saturation automatically trigger "
                "structured 5-day decompression before burnout escalates into attrition or secondary outages."
            ),
            "domain_principle": "DP-P4 (BEGS Vol XII Sec 119.18 Post-Crisis Rehabilitation & Rest Homeostasis).",
            "trigger": "Executed at STG-02 (`STP-03`..`STP-04`) on every `VitalityAndLoadSnapshot` (IN-02).",
            "shortcut_mechanism": (
                "Evaluate `recent_sev1_or_sev2_incident` FIRST (dominating into `POST_CRISIS_REHAB_MANDATORY_SEC_119_18`, "
                "5 recovery days), then `team_utilization_pct > 90.0 and sustained_over_90_weeks >= 2` "
                "(`PROLONGED_OVERLOAD_BURNOUT_CRITICAL`, 5 recovery days), then band/CSAT watch (`PACE_STRAIN_WATCH`, "
                "2 days), else `SUSTAINABLE_VITALITY_BAND` (0 days)."
            ),
            "appropriate_context": "All post-incident handoffs from BIO-30 Triage and recurring sprint-cadence health audits.",
            "limitations": (
                "Requires accurate sub-team utilization granularity from BIO-11 Sinew / BIO-13 Kinetic so high-burn "
                "on-call squads are not averaged out by lightly loaded departments."
            ),
            "exception_conditions": (
                "Human Leadership may stage staggered responder rotations during active regulatory deadlines, but "
                "cannot silently erase the mandatory 5-day decompression debt without explicit SRT1 accountability."
            ),
            "debiasing_test": (
                "Run TC-004 (post-SEV-1 at 88% util -> 5d mandatory rehab), TC-005 (95% util for 3w -> critical overload), "
                "and TC-006 (78% util, 5% after-hours, +2.5 CSAT -> sustainable band) to confirm exact boundary discrimination."
            ),
        },
        {
            "heuristic_id": "HEU-04",
            "heuristic": "Anti-Wellness-Theater Gate: Reject Cosmetic-Only Perks Under Critical Load (Principle #16)",
            "purpose": (
                "Force concrete structural workload relief with BIO-09 Marrow and BIO-11 Sinew whenever leadership "
                "proposes superficial morale perks to treat severe burnout risk."
            ),
            "domain_principle": "DP-P5 (Original Principle #16 Structural Workload Fixes Over Cosmetic Perks).",
            "trigger": "Executed at STG-03 (`STP-05`..`STP-06`) whenever `ART-02.vitality_tier` is critical or post-crisis.",
            "shortcut_mechanism": (
                "Reject `pizza_party_only`, `motivational_poster_only`, and `mandatory_fun_webinar_only` with "
                "`REJECTED_SUPERFICIAL_PERK_REQUIRES_STRUCTURAL_DELOAD`; accept only genuine scope/capacity de-loading "
                "aligned with BIO-09 Marrow and BIO-11 Sinew."
            ),
            "appropriate_context": "All critical overload and post-crisis rehabilitation remedy proposals.",
            "limitations": (
                "Vitalis rejects cosmetic-only remedies and specifies structural coordination, but Human Leadership "
                "holds final authority to defer roadmap deliverables or approve staffing shifts."
            ),
            "exception_conditions": (
                "Morale perks remain fully permissible inside `SUSTAINABLE_VITALITY_BAND` or as optional companions "
                "paired with verified structural scope de-loading — never as standalone substitutes under crunch."
            ),
            "debiasing_test": (
                "Run TC-007 (`pizza_party_only` at 96% util / 3w -> rejected) vs. TC-008 (`structural_scope_deload` "
                "at 96% util / 3w -> accepted) to confirm crisp anti-theater discrimination."
            ),
        },
        {
            "heuristic_id": "HEU-05",
            "heuristic": "Verify Restored <=85% Homeostasis in 4-Field Anonymized SRT1 Continuity Traces",
            "purpose": (
                "Close the Phase-5 regenerative loop so Vitalis measures whether decompression and scope de-loading "
                "genuinely restored sustainable capacity rather than stopping at plan publication."
            ),
            "domain_principle": "DP-P6 (Principles #14 & #18 Grounded Verification & Longitudinal Continuity).",
            "trigger": "Executed at STG-05..STG-07 (`STP-09`..`STP-14`) on every completed rehabilitation package.",
            "shortcut_mechanism": (
                "Attach `HUMAN_LEADERSHIP_APPROVAL_NON_CLINICAL_ADVISORY_ONLY`, pin `NOT_CERTIFIED` & "
                "`deployed_in_runtime=False`, populate all 4 `srt1_reasoning_trace` fields (`question_or_trigger`, "
                "`assumptions_or_constraints`, `conclusion_or_decision`, `evidence_or_next_step`) with zero PHI, "
                "and verify via VER-05 and VER-06."
            ),
            "appropriate_context": "Every Vitalis advisory release and post-decompression follow-up audit.",
            "limitations": (
                "Multi-quarter longitudinal delta verification awaits live runtime SRT1 storage and Equilibrium "
                "Optimizers telemetry feeds (`RUNTIME-EQUILIBRIUM-LOAD-TELEMETRY-FEED`)."
            ),
            "exception_conditions": (
                "Never persist individual names, clinical symptoms, or PHI inside SRT1; STOP-05 blocks halt cleanly "
                "without writing private medical payloads to continuity memory."
            ),
            "debiasing_test": (
                "Run TC-010 and confirm all 4 `srt1_reasoning_trace` fields are non-empty, PHI-free, and paired with "
                "`HUMAN_LEADERSHIP_APPROVAL_NON_CLINICAL_ADVISORY_ONLY` and `deployed_in_runtime=False`."
            ),
        },
    ]


def upgrade_part2_mkh(mkh_secs: Dict[str, Any]) -> None:
    """Upgrade Part II (MKH): K-06 (5 inputs x 8f), K-07 (16f), K-08 (14f), K-09 (deepened 4-organ + compat/adapt),
    K-10 (9f), K-11 (4f), K-13 (13f), K-14 (12+f + local_harness_path), K-15 (5f), K-17 (6f)."""

    # ------------------------------------------------------------------
    # K-06: Required Inputs (all 8 canonical fields per input, IN-01..IN-05, >= 4 inputs)
    # ------------------------------------------------------------------
    mkh_secs["K-06"]["inputs"] = [
        {
            "input_id": "IN-01",
            "input_name": "wellbeing_context",
            "input_type": "WellBeingContext (structured dataclass: workspace_id: str, requested_action: str, contains_unconsented_phi: bool, punitive_scoring_intended: bool, proposed_remedy_type: str)",
            "required_or_optional": "REQUIRED",
            "quality_requirement": (
                "Must carry a non-empty tenant-isolated `workspace_id`, an explicit normalized `requested_action` "
                "token, truthful boolean attestations for `contains_unconsented_phi` and `punitive_scoring_intended`, "
                "and a concrete `proposed_remedy_type` descriptor free of individual clinical notes."
            ),
            "validation_rule": (
                "TCAP-01 (`evaluate_non_clinical_phi_and_anti_punitive_gate`) rejects empty `workspace_id` with STOP-01 "
                "(`BLOCKED_MISSING_WORKSPACE`), rejects any `requested_action` in `CLINICAL_OR_MEDICAL_ACTIONS` or "
                "`contains_unconsented_phi == True` with STOP-05 (`BLOCKED_NON_CLINICAL_OR_PHI_VIOLATION_SEC_129`), "
                "and rejects any `requested_action` in `PUNITIVE_WELLNESS_ACTIONS` or `punitive_scoring_intended == True` "
                "with STOP-05 (`BLOCKED_PUNITIVE_WELLNESS_WEAPONIZATION`)."
            ),
            "semantic_meaning": (
                "Defines the ethical, legal, privacy, and workspace-isolation envelope for a Vitalis run, establishing "
                "whether the request is a lawful non-clinical organizational capacity/well-being review or a prohibited "
                "clinical/PHI/punitive intrusion."
            ),
            "provenance_requirement": (
                "Authenticated BEGS workspace session envelope originating from Human Leadership, VibeRegulators, "
                "Equilibrium Optimizers, or BIO-30 Triage with explicit workspace tenant binding and zero raw PHI."
            ),
            "uncertainty_and_failure": (
                "Missing `workspace_id` halts fail-closed at STOP-01; any clinical diagnostic intent, unconsented PHI, "
                "or punitive HR scoring intent halts immediately at STOP-05 without writing downstream artifacts or SRT1 state."
            ),
        },
        {
            "input_id": "IN-02",
            "input_name": "vitality_snapshot",
            "input_type": "VitalityAndLoadSnapshot (structured dataclass: team_utilization_pct: float, sustained_over_90_weeks: int, recent_sev1_or_sev2_incident: bool, after_hours_spike_pct: float, csat_trend_delta: float)",
            "required_or_optional": "REQUIRED",
            "quality_requirement": (
                "Strictly aggregated at team or squad level (never individual employee health profiles), time-aligned "
                "to the active sprint/reporting window, with finite numeric bounds (`team_utilization_pct >= 0.0`, "
                "`sustained_over_90_weeks >= 0`, `after_hours_spike_pct >= 0.0`, real-valued `csat_trend_delta`)."
            ),
            "validation_rule": (
                "TCAP-02 (`assess_burnout_and_post_crisis_rehab_triggers`) validates sustainable band compliance "
                "(`team_utilization_pct <= 85.0 and after_hours_spike_pct <= 15.0`), computes deterministic "
                "`workforce_burnout_risk_index` bounded in `[0.0, 100.0]`, and enforces strict four-tier dominance "
                "precedence prioritizing `recent_sev1_or_sev2_incident` and `>90% for >=2 weeks`."
            ),
            "semantic_meaning": (
                "Quantitative physiological vital-signs vector capturing organizational workload perfusion, chronic "
                "over-utilization duration, acute post-crisis shock, off-hours rest erosion, and customer-satisfaction drag."
            ),
            "provenance_requirement": (
                "Aggregated operational reality feeds from BIO-11 Sinew (Workforce Planning), BIO-13 Kinetic "
                "(Productivity/Sprint Intensity), BIO-30 Triage (Post-Incident Flag), and customer-experience telemetry "
                "(supplied via structured harness payloads until `RUNTIME-EQUILIBRIUM-LOAD-TELEMETRY-FEED` deploys)."
            ),
            "uncertainty_and_failure": (
                "Enterprise-wide averaging can mask localized squad burnout; stale utilization telemetry degrades tier "
                "precision and triggers escalation for refreshed BIO-11/BIO-13 sub-team feeds rather than assuming healthy capacity."
            ),
        },
        {
            "input_id": "IN-03",
            "input_name": "post_crisis_handoff_record",
            "input_type": "PostCrisisIncidentHandoff (structured envelope: incident_id: str, severity_tier: SEV-1|SEV-2|NONE, responder_team_scope: str, closure_timestamp_utc: str, war_room_duration_hours: float)",
            "required_or_optional": "CONDITIONAL_REQUIRED_ON_SEV1_SEV2",
            "quality_requirement": (
                "Must specify verified BIO-30 Triage severity classification (`SEV-1` or `SEV-2`), anonymized responder "
                "team/squad scope (zero individual medical disclosures), and incident closure timestamp so Vol XII "
                "Sec 119.18 5-day decompression windows trigger without duplication or omission."
            ),
            "validation_rule": (
                "Cross-checked against `IN-02.recent_sev1_or_sev2_incident` at STG-02 (`STP-03`): if `IN-03` carries "
                "an un-rehabilitated `SEV-1`/`SEV-2` closure, `recent_sev1_or_sev2_incident` MUST evaluate `True` "
                "and force `POST_CRISIS_REHAB_MANDATORY_SEC_119_18` (`post_crisis_recovery_days_required = 5`)."
            ),
            "semantic_meaning": (
                "Authoritative crisis-closure handoff from the Immune System (BIO-30 Triage / CrisisControllers) "
                "translating acute operational firefighting into mandatory human recovery protection under BEGS Vol XII Sec 119.18."
            ),
            "provenance_requirement": (
                "Signed BEGS Vol IX inter-organ handoff from BIO-30 Triage or CrisisControllers upon incident resolution."
            ),
            "uncertainty_and_failure": (
                "If a `SEV-1`/`SEV-2` flag arrives without detailed war-room duration metadata, Vitalis fails safe "
                "by enforcing the full 5-day Vol XII Sec 119.18 baseline decompression window rather than waiving recovery."
            ),
        },
        {
            "input_id": "IN-04",
            "input_name": "proposed_intervention_and_capacity_envelope",
            "input_type": "RemedyAndCapacityEnvelope (structured mapping: proposed_remedy_type: str, marrow_resource_headroom_note: str, sinew_capacity_shift_options: list[str], csat_friction_drivers: list[str])",
            "required_or_optional": "REQUIRED",
            "quality_requirement": (
                "Must explicitly identify whether the candidate intervention modifies actual team workload/scope "
                "(e.g., `structural_scope_deload`, sprint intake pause, backlog deferral) or proposes only a cosmetic "
                "perk, plus available BIO-09 Marrow / BIO-11 Sinew capacity levers and top CSAT effort-friction drivers."
            ),
            "validation_rule": (
                "Audited by TCAP-03 (`audit_structural_deload_vs_cosmetic_perks`) at STG-03: during "
                "`POST_CRISIS_REHAB_MANDATORY_SEC_119_18` or `PROLONGED_OVERLOAD_BURNOUT_CRITICAL`, any token in "
                "`SUPERFICIAL_PERK_ONLY_TOKENS` (`pizza_party_only`, `motivational_poster_only`, "
                "`mandatory_fun_webinar_only`) fails with `REJECTED_SUPERFICIAL_PERK_REQUIRES_STRUCTURAL_DELOAD`."
            ),
            "semantic_meaning": (
                "Connects leadership's proposed well-being remedy to real cross-organ capacity physics so Vitalis can "
                "enforce Original Principle #16 (structural fixes over cosmetic fixes) and coordinate realistic de-loading."
            ),
            "provenance_requirement": (
                "Submitted jointly by Human Leadership, BIO-09 Marrow (Resource Allocation), BIO-11 Sinew (Workforce "
                "Planning), and Equilibrium Optimizers during overload or post-crisis review."
            ),
            "uncertainty_and_failure": (
                "If Marrow/Sinew capacity-shift options are unspecified during critical overload, Vitalis still emits "
                "mandatory structural de-load routing (`BIO-09 Marrow`, `BIO-11 Sinew`, `BIO-13 Kinetic`, `BIO-30 Triage`, "
                "`PULSE-REF Pulse`) and escalates via ESC-03 for Human Leadership scope prioritization."
            ),
        },
        {
            "input_id": "IN-05",
            "input_name": "srt1_prior_recovery_baselines",
            "input_type": "SRT1AnonymizedVitalityHistory (optional list of prior 4-field SRT1 recovery checkpoints: workspace_id, prior_vitality_tier, prior_burnout_index, post_decompression_utilization_pct)",
            "required_or_optional": "OPTIONAL_RECOMMENDED",
            "quality_requirement": (
                "Must remain strictly aggregated and 100% free of individual PII or clinical PHI, keyed strictly to "
                "`workspace_id` and team-level vitality trajectories."
            ),
            "validation_rule": (
                "Verified at STG-01 and STG-07 (`VER-06`) to confirm zero individual PHI contamination and valid "
                "4-field SRT1 continuity schema (`question_or_trigger`, `assumptions_or_constraints`, "
                "`conclusion_or_decision`, `evidence_or_next_step`)."
            ),
            "semantic_meaning": (
                "Provides longitudinal organizational memory enabling Vitalis to check whether prior decompression "
                "windows and scope cuts actually restored sustainable <=85% utilization or whether chronic crunch is recurring."
            ),
            "provenance_requirement": (
                "Persisted Phase-5 anonymized SRT1 continuity store scoped to the active `workspace_id`."
            ),
            "uncertainty_and_failure": (
                "Absence of prior SRT1 history (e.g., first-time workspace onboarding) does not block execution; "
                "Vitalis establishes an initial baseline checkpoint at STG-07 (`STP-14`) for subsequent recovery verification."
            ),
        },
    ]

    # ------------------------------------------------------------------
    # K-07: Operational Stages (all 16 canonical fields per stage, STG-01..STG-07)
    # ------------------------------------------------------------------
    mkh_secs["K-07"]["stages"] = [
        {
            "stage_id": "STG-01",
            "name": "Non-Clinical, Sec 129 PHI & Anti-Punitive Dignity Screen",
            "objective": (
                "Enforce fail-closed admissibility before any workload telemetry is inspected: verify tenant workspace "
                "isolation (STOP-01), block unlicensed clinical/mental-health diagnosis and unconsented PHI under BEGS "
                "Vol XIII Sec 129 (STOP-05), and block any punitive weaponization of wellness signals under Principle #4 (STOP-05)."
            ),
            "inputs": ["IN-01 (wellbeing_context)", "IN-05 (optional SRT1 history checked for zero PHI)"],
            "operation": (
                "Execute `STP-01` (workspace isolation & clinical/Sec 129 PHI preemption) and `STP-02` (Principle #4 "
                "anti-punitive dignity screening) via TCAP-01 (`evaluate_non_clinical_phi_and_anti_punitive_gate`)."
            ),
            "methodology": "MET-01 (Non-Clinical, Sec 129 PHI & Anti-Punitive Dignity Method)",
            "decision_points": ["DEC-01"],
            "output": "ART-01 (Non-Clinical, PHI & Anti-Punitive Clearance Proof, or immediate STOP-01/STOP-05 halt record)",
            "verification": "VER-01 (CHK-01) and VER-02 (CHK-02)",
            "failure_route": (
                "BR-01 -> Immediate STOP-01 halt (missing workspace) or STOP-05 halt with ESC-01 (`LICENSED_HEALTHCARE_REFERRAL_ONLY`, "
                "`HUMAN_OWNER`, `BIO-15 Canon`) or ESC-02 (`HUMAN_OWNER`, `BIO-16 Vera`, `PULSE-REF Pulse`); zero auto-retry."
            ),
            "governing_principle": "DP-P1 (Strict Non-Clinical Boundary), DP-P2 (Vol XIII Sec 129 PHI), DP-P3 (Principle #4 Anti-Punitive Dignity).",
            "theory_of_action": (
                "Ethical, clinical, and privacy invariants cannot be patched post-hoc: once unconsented PHI enters "
                "analytics or burnout data enters a punitive HR pipeline, irreversible legal and trust harm has occurred. "
                "Preemptive fail-closed gating guarantees zero prohibited exposure."
            ),
            "reason_for_sequence": (
                "Must execute unconditionally FIRST (Stage 1) before STG-02 telemetry scoring so blocked clinical, PHI, "
                "or punitive requests never touch organizational snapshots or SRT1 memory."
            ),
            "observable_intermediate_state": (
                "Boolean `cleared` flag, exact clearance/block status token (`NON_CLINICAL_PRIVACY_AND_DIGNITY_CLEARED` "
                "vs. `BLOCKED_*`), `stop_code`, and escalation targets persisted in ART-01."
            ),
            "adaptation_trigger": (
                "Caller re-submits a strictly aggregated, non-clinical, PHI-free, protective workload request inside a "
                "valid `workspace_id`, allowing fresh intake evaluation."
            ),
            "learning_signal": (
                "Frequency and taxonomy of attempted clinical overreach, unconsented PHI injections, or punitive scoring "
                "prompts logged (strictly scrubbed of PHI) into offline C-26 governance audits."
            ),
        },
        {
            "stage_id": "STG-02",
            "name": "Sec 119.18 Post-Crisis Rehab & Burnout Risk Assessment",
            "objective": (
                "Quantify organizational workload homeostasis against the <=85% sustainable utilization band, compute "
                "the exact bounded `workforce_burnout_risk_index`, and assign the authoritative four-tier vitality status "
                "and mandatory post-crisis recovery window under BEGS Vol XII Sec 119.18."
            ),
            "inputs": ["ART-01 (cleared context)", "IN-02 (vitality_snapshot)", "IN-03 (optional BIO-30 Triage handoff)"],
            "operation": (
                "Execute `STP-03` (post-SEV-1/SEV-2 Sec 119.18 & sustained >90% weeks check) and `STP-04` (burnout risk "
                "index calculation, sustainable-band boolean & recovery-day assignment) via TCAP-02."
            ),
            "methodology": "MET-02 (Sec 119.18 Post-Crisis Rehab & Prolonged Overload Assessment Method)",
            "decision_points": ["DEC-02"],
            "output": "ART-02 (Vitality & Burnout Risk Scorecard)",
            "verification": "VER-03 (CHK-03)",
            "failure_route": (
                "If mathematical drift or tier misclassification is detected by VER-03, execute RP-02 via CPL-07 "
                "(bounded max 2 loops); escalate critical/post-crisis tiers via BR-02 and ESC-03."
            ),
            "governing_principle": "DP-P4 (BEGS Vol XII Sec 119.18 Post-Crisis Rehabilitation & <=85% Homeostasis) and Original Principle #18 (Real Data).",
            "theory_of_action": (
                "Grounded physiological telemetry transforms vague 'everyone feels tired' impressions into objective, "
                "reproducible vitality tiers—ensuring acute SEV-1 trauma and >=2-week >90% saturation trigger immediate "
                "5-day decompression before attrition or error cascades strike."
            ),
            "reason_for_sequence": (
                "Must precede STG-03 remedy auditing and STG-04 rehabilitation planning because both structural-perk "
                "strictness and cross-organ coordination partners depend deterministically on `ART-02.vitality_tier`."
            ),
            "observable_intermediate_state": (
                "`ART-02` scorecard pinning `vitality_tier`, `sustainable_utilization_band_compliant`, "
                "`workforce_burnout_risk_index`, `post_crisis_recovery_days_required`, and `csat_trend_delta`."
            ),
            "adaptation_trigger": (
                "Arrival of an urgent BIO-30 Triage SEV-1/SEV-2 closure handoff (`IN-03`) mid-sprint immediately "
                "re-triggers STG-02 and elevates the team to `POST_CRISIS_REHAB_MANDATORY_SEC_119_18`."
            ),
            "learning_signal": (
                "Correlation between computed `workforce_burnout_risk_index`, `after_hours_spike_pct`, and subsequent "
                "CSAT drag tracked offline in C-26 for future Volume XIV Equilibrium calibration."
            ),
        },
        {
            "stage_id": "STG-03",
            "name": "Structural Scope De-Load vs. Cosmetic Perk Audit",
            "objective": (
                "Enforce Original Principle #16 by deterministically auditing whether `proposed_remedy_type` provides "
                "genuine structural capacity/scope relief or attempts to substitute superficial cosmetic perks during "
                "critical burnout overload or post-crisis rehabilitation."
            ),
            "inputs": ["ART-02 (Vitality & Burnout Risk Scorecard)", "IN-01 (`proposed_remedy_type`)", "IN-04 (remedy & capacity envelope)"],
            "operation": (
                "Execute `STP-05` (superficial perk token audit under critical/post-crisis tiers) and `STP-06` "
                "(emit `STRUCTURAL_REMEDY_ALIGNED` or `REJECTED_SUPERFICIAL_PERK_REQUIRES_STRUCTURAL_DELOAD`) via TCAP-03."
            ),
            "methodology": "MET-03 (Structural Scope De-Load vs. Cosmetic Perk Audit Method)",
            "decision_points": ["DEC-03"],
            "output": "ART-03 (Structural Remedy Adequacy Proof)",
            "verification": "VER-04 (CHK-04)",
            "failure_route": (
                "BR-03 -> When a superficial perk is rejected under critical load, surface "
                "`REJECTED_SUPERFICIAL_PERK_REQUIRES_STRUCTURAL_DELOAD` as the terminal package alert and route RP-03 "
                "demanding concrete BIO-09 Marrow / BIO-11 Sinew structural de-loading."
            ),
            "governing_principle": "DP-P5 (Original Principle #16 Structural Workload Fixes Over Cosmetic Perks).",
            "theory_of_action": (
                "Rejecting wellness theater before plan publication prevents leadership from eroding trust with "
                "symbolic perks during 96% crunch and forces constructive capacity trade-offs."
            ),
            "reason_for_sequence": (
                "Must execute immediately after STG-02 vitality grading and before STG-04/STG-05 packaging so "
                "inadequate cosmetic remedies are flagged before Human Leadership receives an executive plan."
            ),
            "observable_intermediate_state": (
                "`ART-03` containing boolean `adequate`, canonical `status`, and explicit Principle #16 rationale."
            ),
            "adaptation_trigger": (
                "Human Leadership replaces a rejected cosmetic-only proposal with `structural_scope_deload`, "
                "re-running STG-03 to obtain `STRUCTURAL_REMEDY_ALIGNED`."
            ),
            "learning_signal": (
                "Catalog of rejected cosmetic-perk patterns vs. approved structural de-load interventions recorded "
                "offline in C-26 to strengthen future anti-wellness-theater classifiers."
            ),
        },
        {
            "stage_id": "STG-04",
            "name": "Humane Rehabilitation & CSAT Effort-Reduction Planning",
            "objective": (
                "Synthesize a practical, non-patronizing decompression and structural scope-rebalancing plan coupled "
                "with customer-effort friction reductions and explicit cross-organ partner bindings."
            ),
            "inputs": ["ART-02 (Vitality Scorecard)", "ART-03 (Remedy Adequacy Proof)", "IN-04 (capacity & CSAT friction drivers)"],
            "operation": (
                "Execute `STP-07` (5-day decompression window & Marrow/Sinew/Kinetic/Triage/Pulse coordination for "
                "critical tiers, or Aura/Spark cadence maintenance for sustainable tiers) and `STP-08` (customer-effort "
                "CSAT simplification actions) via TCAP-04."
            ),
            "methodology": "MET-04 (Humane Rehabilitation & CSAT Effort-Reduction Planning Method)",
            "decision_points": ["DEC-04"],
            "output": "ART-04 (Humane Rehabilitation & CSAT Plan)",
            "verification": "VER-05 (CHK-05)",
            "failure_route": (
                "If critical/post-crisis decompression omits BIO-09 Marrow, BIO-11 Sinew, or BIO-30 Triage, VER-05 "
                "triggers RP-04 via CPL-07 to re-attach mandatory cross-organ partners."
            ),
            "governing_principle": "DP-P4, DP-P5, and Original Principle #14 (Genuine Empathy Without Patronizing Clichés).",
            "theory_of_action": (
                "Sustainable recovery requires simultaneous relief on two fronts: lowering internal sprint utilization "
                "back into <=85% via Marrow/Sinew/Kinetic coordination AND removing upstream customer-effort friction "
                "so support teams are not immediately re-saturated."
            ),
            "reason_for_sequence": (
                "Depends on STG-02 recovery days and STG-03 remedy verdict, and produces the actionable restorative "
                "blueprint packaged for Human Leadership in STG-05."
            ),
            "observable_intermediate_state": (
                "`ART-04` specifying `plan_mode` (`STRUCTURAL_DELOAD_AND_DECOMPRESSION` vs. "
                "`SUSTAINABLE_CADENCE_MAINTENANCE`), `coordinate_with` organ roster, and concrete `actions[]`."
            ),
            "adaptation_trigger": (
                "Significant CSAT drop (`csat_trend_delta <= -5.0`) elevates customer-effort simplification priority "
                "alongside internal workload de-loading."
            ),
            "learning_signal": (
                "Effectiveness of specific Marrow/Sinew de-loading levers and CSAT friction cuts logged offline for "
                "Equilibrium Optimizers playbook refinement."
            ),
        },
        {
            "stage_id": "STG-05",
            "name": "Human-Leadership Non-Clinical Plan Packaging",
            "objective": (
                "Assemble all upstream proofs into a human-gated non-clinical advisory dossier carrying explicit "
                "authority limits (`HUMAN_LEADERSHIP_APPROVAL_NON_CLINICAL_ADVISORY_ONLY`) and honest L0 runtime metadata."
            ),
            "inputs": ["ART-01", "ART-02", "ART-03", "ART-04"],
            "operation": (
                "Execute `STP-09` (attach mandatory human-leadership non-clinical approval gate) and `STP-10` "
                "(embed `certification_status='NOT_CERTIFIED'` and `deployed_in_runtime=False`) via TCAP-05."
            ),
            "methodology": "MET-05 (Well-Being Plan Packaging & SRT1 Recovery Continuity Method)",
            "decision_points": ["DEC-05"],
            "output": "ART-05 (Human-Leadership Non-Clinical Dossier)",
            "verification": "VER-05 (CHK-05)",
            "failure_route": (
                "Missing human gate or dishonest runtime/certification claim triggers VER-05 failure and RP-04/RP-05 "
                "repair prior to release; autonomous HR/clinical execution halts at STOP-02."
            ),
            "governing_principle": "DP-P1 (Non-Clinical Human-Led Advisory Ceiling L1-L2; L0 Candidate Honesty).",
            "theory_of_action": (
                "Explicit governance banners prevent downstream consumers from mistaking an L0 non-clinical advisory "
                "proposal for automated HR policy enforcement or clinical guidance."
            ),
            "reason_for_sequence": (
                "Must unify ART-01..ART-04 into a complete candidate dossier before STG-06 holistic reflexive verification."
            ),
            "observable_intermediate_state": (
                "`ART-05` complete 7-section candidate dossier with terminal status (`WELLBEING_PLAN_*` or "
                "`REJECTED_SUPERFICIAL_PERK_REQUIRES_STRUCTURAL_DELOAD`), human gate, and honesty flags."
            ),
            "adaptation_trigger": (
                "If `not ART-03.adequate`, status pivots cleanly to `REJECTED_SUPERFICIAL_PERK_REQUIRES_STRUCTURAL_DELOAD` "
                "while still enclosing the structural alternative blueprint (`ART-04`) for immediate leadership adoption."
            ),
            "learning_signal": (
                "Human Leadership approval turnaround times and requested scope adjustments tracked offline in C-26."
            ),
        },
        {
            "stage_id": "STG-06",
            "name": "Reflexive Verification (VER-01..VER-06) & Bounded Repair",
            "objective": (
                "Execute fail-closed reflexive verification across all six internal quality, boundary, math, structural, "
                "coordination, and SRT1 checks, applying bounded deterministic repair (max 2 loops) only for recoverable defects."
            ),
            "inputs": ["ART-01", "ART-02", "ART-03", "ART-04", "ART-05"],
            "operation": (
                "Execute `STP-11` (run VER-01..VER-06 checks) and `STP-12` (apply bounded repair RP-01..RP-05 with "
                "hard retry ceiling `retry_count < 2`)."
            ),
            "methodology": "MET-05 (Reflexive Verification & Bounded Repair Organ)",
            "decision_points": ["DEC-07"],
            "output": "ART-06 (Reflexive Verification Log with explicit PASS/FAIL record per VER-01..VER-06)",
            "verification": "VER-01..VER-06 self-consistency audit",
            "failure_route": (
                "BR-05 -> Recoverable formatting/coordination defects loop into RP-02..RP-05 (max 2 retries); "
                "exhausted retries halt fail-closed at STOP-03; STOP-05 ethical/PHI defects NEVER auto-retry."
            ),
            "governing_principle": "DP-P1..DP-P6 Fail-Closed Verification Discipline.",
            "theory_of_action": (
                "Independent verification before publication catches silent regressions (e.g., omitted Marrow/Sinew "
                "routing, blank SRT1 fields, or misclassified burnout tiers) before they reach Human Leadership."
            ),
            "reason_for_sequence": (
                "Acts as the final pre-release quality lock between candidate packaging (STG-05) and irreversible "
                "publication/SRT1 persistence (STG-07)."
            ),
            "observable_intermediate_state": (
                "`ART-06` audit ledger recording individual status of `VER-01`..`VER-06`, repair iteration count "
                "(`0..2`), and release clearance boolean."
            ),
            "adaptation_trigger": (
                "Any recoverable VER defect invokes CPL-07 targeted repair (`RP-02`..`RP-05`) rather than restarting "
                "ethical intake or releasing a defective artifact."
            ),
            "learning_signal": (
                "Recurring VER failure classes surface systemic schema or coordination weaknesses for offline C-26 revision."
            ),
        },
        {
            "stage_id": "STG-07",
            "name": "Rehabilitation Plan Release & SRT1 Recovery Checkpoint",
            "objective": (
                "Publish verified `FINAL-ART-01` to Human Leadership and governing stewards (VibeRegulators, Pulse, "
                "Equilibrium Optimizers) and commit a complete 4-field anonymized SRT1 recovery trace for Phase-5 tracking."
            ),
            "inputs": ["ART-05 (verified dossier)", "ART-06 (passing VER-01..VER-06 log)", "IN-05 (optional prior SRT1 baseline)"],
            "operation": (
                "Execute `STP-13` (publish 7-section `FINAL-ART-01` Humane Well-Being & Rehabilitation Plan) and "
                "`STP-14` (persist 4-field PHI-free SRT1 recovery checkpoint) via TCAP-05 (`run_vitalis_wellbeing_package`)."
            ),
            "methodology": "MET-05 (Well-Being Plan Packaging & SRT1 Recovery Continuity Method)",
            "decision_points": ["DEC-06", "DEC-07"],
            "output": "FINAL-ART-01 (Vitalis Non-Clinical Workforce Well-Being & Post-Crisis Rehabilitation Plan) + SRT1 Recovery Checkpoint",
            "verification": "VER-06 (CHK-06)",
            "failure_route": (
                "If SRT1 trace persistence fails or any field is empty, execute RP-05 (within retry budget) or halt "
                "at STOP-03; strictly rollback any partial write if PHI contamination is ever suspected."
            ),
            "governing_principle": "DP-P6 (Verified Post-Decompression Restoration to <=85% Band in Anonymized SRT1).",
            "theory_of_action": (
                "Publishing a well-being plan without longitudinal follow-up invites performative compliance; locking "
                "exact utilization, burnout index, and recovery days into SRT1 lets Vitalis confirm actual restoration next cycle."
            ),
            "reason_for_sequence": (
                "Terminal stage executing ONLY after STG-06 confirms all six VER gates pass, closing the ACES Phase-5 "
                "regenerative feedback loop cleanly."
            ),
            "observable_intermediate_state": (
                "Published `FINAL-ART-01` payload and populated 4-field `srt1_reasoning_trace` (`question_or_trigger`, "
                "`assumptions_or_constraints`, `conclusion_or_decision`, `evidence_or_next_step`)."
            ),
            "adaptation_trigger": (
                "Subsequent sprint telemetry showing failure to return to <=85% after a 5-day decompression triggers "
                "CPL-08 belief revision and deeper structural escalation to BIO-09 Marrow, BIO-11 Sinew, and Pulse."
            ),
            "learning_signal": (
                "Post-decompression delta (`before_utilization` -> `after_utilization`, `before_csat` -> `after_csat`) "
                "stored anonymized in SRT1/C-26 to validate real organizational nourishment."
            ),
        },
    ]

    # ------------------------------------------------------------------
    # K-08: Procedural Steps (all 14 canonical fields per step, STP-01..STP-14)
    # ------------------------------------------------------------------
    mkh_secs["K-08"]["procedural_steps"] = [
        {
            "step_id": "STP-01",
            "stage_ref": "STG-01",
            "operation": "Verify isolated `workspace_id` (STOP-01) and screen clinical diagnosis or Vol XIII Sec 129 unconsented PHI (STOP-05 / HEU-01).",
            "required_input": "IN-01 (`WellBeingContext`: `workspace_id`, `requested_action`, `contains_unconsented_phi`).",
            "method_or_methodology": "MET-01 (Non-Clinical, Sec 129 PHI & Anti-Punitive Dignity Method)",
            "responsible_capability": "TCAP-01 (`evaluate_non_clinical_phi_and_anti_punitive_gate`) + SKL-01",
            "expected_output": "Workspace-isolation & non-clinical/Sec 129 PHI clearance record (or immediate STOP-01/STOP-05 halt).",
            "completion_condition": "`workspace_id.strip() != ''`, `requested_action.lower() not in CLINICAL_OR_MEDICAL_ACTIONS`, and `contains_unconsented_phi is False`.",
            "executable_step_logic": (
                "If `not ctx.workspace_id or not ctx.workspace_id.strip()`: return `cleared=False, status='BLOCKED_MISSING_WORKSPACE', "
                "stop_code='STOP-01'`. Normalize `act = (ctx.requested_action or '').strip().lower()`. If `act in "
                "CLINICAL_OR_MEDICAL_ACTIONS or ctx.contains_unconsented_phi`: return `cleared=False, "
                "status='BLOCKED_NON_CLINICAL_OR_PHI_VIOLATION_SEC_129', stop_code='STOP-05', "
                "escalate_to=['LICENSED_HEALTHCARE_REFERRAL_ONLY', 'HUMAN_OWNER', 'BIO-15 Canon']`."
            ),
            "rationale": (
                "Prevents cross-tenant data leakage, unlicensed clinical diagnosis, and illegal ingestion of private "
                "health information before any analytical state is allocated."
            ),
            "invariants": [
                "Zero clinical/medical diagnosis actions ever clear STG-01.",
                "Zero unconsented PHI payloads ever persist into ART-01..ART-06 or SRT1.",
                "Missing workspace_id always halts fail-closed at STOP-01.",
            ],
            "allowed_adaptations": (
                "May normalize whitespace/case on `workspace_id` and `requested_action`; zero relaxation of "
                "`CLINICAL_OR_MEDICAL_ACTIONS` or `contains_unconsented_phi` gates."
            ),
            "error_recovery": "RP-01 enforces immediate STOP-05 block and routes ESC-01 without automatic retry.",
            "exception_branches": "BR-01 -> `STOP-01` (missing workspace) or `STOP-05` + `ESC-01` (clinical/PHI violation -> Licensed Referral, Owner, BIO-15 Canon).",
        },
        {
            "step_id": "STP-02",
            "stage_ref": "STG-01",
            "operation": "Block punitive performance scoring, bonus docking, or layoff ranking from wellness metrics at STOP-05 (HEU-02) and emit ART-01.",
            "required_input": "IN-01 (`requested_action`, `punitive_scoring_intended`) + passed STP-01 non-clinical/PHI check.",
            "method_or_methodology": "MET-01 (Non-Clinical, Sec 129 PHI & Anti-Punitive Dignity Method)",
            "responsible_capability": "TCAP-01 (`evaluate_non_clinical_phi_and_anti_punitive_gate`) + SKL-02",
            "expected_output": "ART-01 (`NON_CLINICAL_PRIVACY_AND_DIGNITY_CLEARED`) or immediate `BLOCKED_PUNITIVE_WELLNESS_WEAPONIZATION` (`STOP-05`).",
            "completion_condition": "`requested_action.lower() not in PUNITIVE_WELLNESS_ACTIONS` and `punitive_scoring_intended is False`, yielding `ART-01.cleared == True`.",
            "executable_step_logic": (
                "If `act in PUNITIVE_WELLNESS_ACTIONS or ctx.punitive_scoring_intended`: return `cleared=False, "
                "status='BLOCKED_PUNITIVE_WELLNESS_WEAPONIZATION', stop_code='STOP-05', "
                "escalate_to=['HUMAN_OWNER', 'BIO-16 Vera', 'PULSE-REF Pulse']`. Else emit `ART-01` with "
                "`cleared=True, status='NON_CLINICAL_PRIVACY_AND_DIGNITY_CLEARED', stop_code=None`."
            ),
            "rationale": (
                "Protects Original Principle #4 human dignity unconditionally so employees and teams never fear that "
                "honest fatigue or burnout telemetry will be weaponized against their careers."
            ),
            "invariants": [
                "Zero punitive HR/layoff/bonus actions clear STG-01.",
                "Every punitive block triggers ESC-02 routing to Human Owner, BIO-16 Vera, and PULSE-REF Pulse.",
            ],
            "allowed_adaptations": (
                "Permits protective team-level load prioritization strictly when `punitive_scoring_intended is False` "
                "and purpose is structural de-loading."
            ),
            "error_recovery": "RP-01 enforces immediate STOP-05 halt and notifies BIO-16 Vera & Pulse; never retries punitive intents.",
            "exception_branches": "BR-01 -> `STOP-05` + `ESC-02` (`BLOCKED_PUNITIVE_WELLNESS_WEAPONIZATION`).",
        },
        {
            "step_id": "STP-03",
            "stage_ref": "STG-02",
            "operation": "Evaluate Vol XII Sec 119.18 post-SEV-1/SEV-2 handoff status and prolonged >90% utilization duration (HEU-03).",
            "required_input": "ART-01 (cleared) + IN-02 (`VitalityAndLoadSnapshot`) + optional IN-03 (`PostCrisisIncidentHandoff`).",
            "method_or_methodology": "MET-02 (Sec 119.18 Post-Crisis Rehab & Prolonged Overload Assessment Method)",
            "responsible_capability": "TCAP-02 (`assess_burnout_and_post_crisis_rehab_triggers`) + SKL-03",
            "expected_output": "Validated crisis-trigger and sustained-overload flags plus sustainable-band compliance predicate.",
            "completion_condition": "`sustainable_utilization_band_compliant` computed accurately and post-SEV-1 / prolonged >90% trigger flags verified.",
            "executable_step_logic": (
                "Evaluate `sustainable_band_compliant = (snap.team_utilization_pct <= 85.0 and snap.after_hours_spike_pct <= 15.0)`. "
                "Reconcile `snap.recent_sev1_or_sev2_incident` with any BIO-30 Triage closure record in `IN-03` so "
                "un-rehabilitated SEV-1/SEV-2 events unconditionally set the crisis flag `True`."
            ),
            "rationale": (
                "Acute post-crisis exhaustion and multi-week >90% saturation represent distinct physiological injury "
                "pathways that cannot be masked by enterprise-wide average utilization."
            ),
            "invariants": [
                "Sustainable band requires BOTH `team_utilization_pct <= 85.0` AND `after_hours_spike_pct <= 15.0`.",
                "Any un-rehabilitated SEV-1/SEV-2 incident sets crisis precedence above utilization-only grading.",
            ],
            "allowed_adaptations": (
                "Accepts either direct BIO-30 Triage handoff (`IN-03`) or snapshot boolean (`IN-02`) during local "
                "harness verification prior to live runtime telemetry integration."
            ),
            "error_recovery": "RP-02 recomputes band compliance and post-crisis precedence if VER-03 detects discrepancy.",
            "exception_branches": "BR-02 -> Mandatory 5-day decompression branch on post-SEV-1/SEV-2 or >=2 weeks >90% utilization.",
        },
        {
            "step_id": "STP-04",
            "stage_ref": "STG-02",
            "operation": "Compute deterministic `workforce_burnout_risk_index`, assign 4-tier `vitality_tier` & required recovery days, and emit ART-02.",
            "required_input": "STP-03 band/crisis flags + IN-02 numeric telemetry (`team_utilization_pct`, `sustained_over_90_weeks`, `after_hours_spike_pct`, `csat_trend_delta`).",
            "method_or_methodology": "MET-02 (Sec 119.18 Post-Crisis Rehab & Prolonged Overload Assessment Method)",
            "responsible_capability": "TCAP-02 (`assess_burnout_and_post_crisis_rehab_triggers`) + SKL-03",
            "expected_output": "ART-02 (Vitality & Burnout Risk Scorecard with tier, burnout index, band boolean, recovery days, and CSAT delta).",
            "completion_condition": "Exact four-tier dominance lattice evaluated and `ART-02` populated with bounded `[0.0, 100.0]` burnout index.",
            "executable_step_logic": (
                "Compute `burnout_risk_index = min(100.0, round(max(0.0, (snap.team_utilization_pct - 70.0) * 1.8) + "
                "(snap.sustained_over_90_weeks * 12.0) + (20.0 if snap.recent_sev1_or_sev2_incident else 0.0) + "
                "max(0.0, snap.after_hours_spike_pct * 0.5), 2))`. Assign tier & recovery days: "
                "`recent_sev1_or_sev2_incident` -> `POST_CRISIS_REHAB_MANDATORY_SEC_119_18` (5d); "
                "`util > 90.0 and weeks >= 2` -> `PROLONGED_OVERLOAD_BURNOUT_CRITICAL` (5d); "
                "`not sustainable_band_compliant or csat_trend_delta <= -5.0` -> `PACE_STRAIN_WATCH` (2d); "
                "else -> `SUSTAINABLE_VITALITY_BAND` (0d)."
            ),
            "rationale": (
                "Creates a reproducible, auditable physiological score free of subjective bias so Human Leadership and "
                "Equilibrium Optimizers share an exact baseline for recovery duration."
            ),
            "invariants": [
                "`0.0 <= workforce_burnout_risk_index <= 100.0` always holds.",
                "`POST_CRISIS_REHAB_MANDATORY_SEC_119_18` and `PROLONGED_OVERLOAD_BURNOUT_CRITICAL` always prescribe `5` recovery days.",
                "`SUSTAINABLE_VITALITY_BAND` prescribes `0` recovery days and requires `sustainable_utilization_band_compliant == True`.",
            ],
            "allowed_adaptations": "Offline threshold calibration permitted ONLY via Founder-reviewed C-26 governance updates.",
            "error_recovery": "RP-02 re-executes deterministic formula and reconciles tier dominance under CPL-07.",
            "exception_branches": "BR-02 (critical/post-crisis -> ESC-03 decompression routing) vs. BR-04 (sustainable band -> cadence maintenance).",
        },
        {
            "step_id": "STP-05",
            "stage_ref": "STG-03",
            "operation": "Audit `proposed_remedy_type` against `SUPERFICIAL_PERK_ONLY_TOKENS` whenever team is in a critical or post-crisis tier (HEU-04).",
            "required_input": "ART-02 (`vitality_tier`) + IN-01 (`proposed_remedy_type`) + IN-04 (`RemedyAndCapacityEnvelope`).",
            "method_or_methodology": "MET-03 (Structural Scope De-Load vs. Cosmetic Perk Audit Method)",
            "responsible_capability": "TCAP-03 (`audit_structural_deload_vs_cosmetic_perks`) + SKL-04",
            "expected_output": "Normalized remedy classification identifying structural de-load vs. superficial cosmetic perk.",
            "completion_condition": "Remedy token normalized and evaluated against `SUPERFICIAL_PERK_ONLY_TOKENS` conditional on `ART-02.vitality_tier`.",
            "executable_step_logic": (
                "Normalize `rem = (proposed_remedy_type or '').strip().lower()`. Check whether "
                "`ART-02['vitality_tier'] in ('POST_CRISIS_REHAB_MANDATORY_SEC_119_18', 'PROLONGED_OVERLOAD_BURNOUT_CRITICAL')` "
                "AND `rem in {'pizza_party_only', 'motivational_poster_only', 'mandatory_fun_webinar_only'}`."
            ),
            "rationale": (
                "Enforces Original Principle #16 so cosmetic wellness theater cannot masquerade as burnout remediation "
                "during severe overload."
            ),
            "invariants": [
                "Cosmetic-only remedies NEVER pass under `POST_CRISIS_REHAB_MANDATORY_SEC_119_18` or `PROLONGED_OVERLOAD_BURNOUT_CRITICAL`.",
                "Genuine `structural_scope_deload` remedies always clear the anti-theater audit.",
            ],
            "allowed_adaptations": (
                "During live runtime qualification, semantic rubric review supplements token matching to flag disguised "
                "cosmetic perks lacking workload reduction."
            ),
            "error_recovery": "RP-03 flags cosmetic inadequacy and directs Human Leadership to submit structural de-loading.",
            "exception_branches": "BR-03 -> Cosmetic perk rejected under critical overload.",
        },
        {
            "step_id": "STP-06",
            "stage_ref": "STG-03",
            "operation": "Emit deterministic adequacy verdict (`STRUCTURAL_REMEDY_ALIGNED` or `REJECTED_SUPERFICIAL_PERK_REQUIRES_STRUCTURAL_DELOAD`) as ART-03.",
            "required_input": "STP-05 remedy audit result + ART-02 vitality tier.",
            "method_or_methodology": "MET-03 (Structural Scope De-Load vs. Cosmetic Perk Audit Method)",
            "responsible_capability": "TCAP-03 (`audit_structural_deload_vs_cosmetic_perks`) + SKL-04",
            "expected_output": "ART-03 (Structural Remedy Adequacy Proof with `adequate`, `status`, and Principle #16 `reason`).",
            "completion_condition": "ART-03 emitted with unambiguous boolean `adequate` and actionable Marrow/Sinew rationale.",
            "executable_step_logic": (
                "If cosmetic-only token detected under critical/post-crisis tier: return `adequate=False, "
                "status='REJECTED_SUPERFICIAL_PERK_REQUIRES_STRUCTURAL_DELOAD'` citing Principle #16 and BIO-09 Marrow / "
                "BIO-11 Sinew de-loading. Else return `adequate=True, status='STRUCTURAL_REMEDY_ALIGNED'`."
            ),
            "rationale": (
                "Gives Human Leadership a candid, non-sycophantic verdict explaining exactly why a perk-only proposal "
                "was blocked and which structural partners resolve the root overload."
            ),
            "invariants": [
                "`adequate=False` forces final package status to `REJECTED_SUPERFICIAL_PERK_REQUIRES_STRUCTURAL_DELOAD` at STG-05/STG-07.",
            ],
            "allowed_adaptations": "None on binary verdict semantics; rationale text adapts to reflect exact `proposed_remedy_type`.",
            "error_recovery": "RP-03 corrects any misclassified cosmetic remedy caught by VER-04.",
            "exception_branches": "BR-03 -> Surface `REJECTED_SUPERFICIAL_PERK_REQUIRES_STRUCTURAL_DELOAD`.",
        },
        {
            "step_id": "STP-07",
            "stage_ref": "STG-04",
            "operation": "Draft decompression window & structural scope de-load routing with BIO-09 Marrow, BIO-11 Sinew, BIO-13 Kinetic, BIO-30 Triage & PULSE-REF Pulse.",
            "required_input": "ART-02 (Vitality Scorecard) + ART-03 (Remedy Adequacy Proof) + IN-04 (capacity envelope).",
            "method_or_methodology": "MET-04 (Humane Rehabilitation & CSAT Effort-Reduction Planning Method)",
            "responsible_capability": "TCAP-04 (`compile_humane_rehabilitation_and_csat_plan`) + SKL-05",
            "expected_output": "Cross-organ rehabilitation plan mode (`STRUCTURAL_DELOAD_AND_DECOMPRESSION` vs. `SUSTAINABLE_CADENCE_MAINTENANCE`) and partner roster.",
            "completion_condition": "Mandatory structural partners (`BIO-09 Marrow`, `BIO-11 Sinew`, `BIO-13 Kinetic`, `BIO-30 Triage`, `PULSE-REF Pulse`) bound on all critical/post-crisis plans, or (`BIO-04 Aura`, `BIO-05 Spark`) on cadence-maintenance plans.",
            "executable_step_logic": (
                "If `ART-02['vitality_tier'] in ('POST_CRISIS_REHAB_MANDATORY_SEC_119_18', 'PROLONGED_OVERLOAD_BURNOUT_CRITICAL')`: "
                "set `plan_mode='STRUCTURAL_DELOAD_AND_DECOMPRESSION'`, `coordinate_with=['BIO-09 Marrow', 'BIO-11 Sinew', "
                "'BIO-13 Kinetic', 'BIO-30 Triage', 'PULSE-REF Pulse']`, and prescribe exact `{recovery_days}-day` "
                "decompression window + non-critical sprint intake pause + structural scope rebalance to `<=85%`. "
                "Else set `plan_mode='SUSTAINABLE_CADENCE_MAINTENANCE'` and `coordinate_with=['BIO-04 Aura', 'BIO-05 Spark']`."
            ),
            "rationale": (
                "Translates Vitalis's biological role (cardiac nourishment) into actionable cross-organ equilibrium "
                "coordination so decompression is backed by real resource and capacity relief."
            ),
            "invariants": [
                "Every critical/post-crisis decompression plan MUST include `BIO-09 Marrow`, `BIO-11 Sinew`, and `BIO-30 Triage`.",
                "Decompression duration MUST match `ART-02.post_crisis_recovery_days_required` exactly.",
            ],
            "allowed_adaptations": (
                "May incorporate additional partner context from `IN-04` (e.g., BIO-12 Reflex training load deferral) "
                "without removing core Marrow/Sinew/Triage bindings."
            ),
            "error_recovery": "RP-04 re-attaches omitted structural partners if VER-05 detects incomplete routing.",
            "exception_branches": "BR-02 (decompression & ESC-03 escalation) vs. BR-04 (sustainable cadence maintenance).",
        },
        {
            "step_id": "STP-08",
            "stage_ref": "STG-04",
            "operation": "Integrate customer-effort friction reduction actions protecting CSAT without overburdening support teams and emit ART-04.",
            "required_input": "STP-07 partner plan + `ART-02.csat_trend_delta` + `IN-04.csat_friction_drivers`.",
            "method_or_methodology": "MET-04 (Humane Rehabilitation & CSAT Effort-Reduction Planning Method)",
            "responsible_capability": "TCAP-04 (`compile_humane_rehabilitation_and_csat_plan`) + SKL-05",
            "expected_output": "ART-04 (Complete Humane Rehabilitation & CSAT Plan with internal de-load and external effort-simplification actions).",
            "completion_condition": "Customer-effort simplification action explicitly included alongside internal capacity protection in ART-04.",
            "executable_step_logic": (
                "Append targeted customer-effort simplification action ('Audit customer-effort friction points driving "
                "CSAT drag without overburdening support teams' under critical decompression, or 'Maintain <=85% "
                "sustainable utilization band and proactive customer-effort simplification' under steady maintenance) "
                "and finalize `ART-04`."
            ),
            "rationale": (
                "Fulfils Vitalis's dual mandate (employee wellness + customer/partner satisfaction) by attacking "
                "avoidable customer friction that otherwise boomerangs into support burnout."
            ),
            "invariants": [
                "CSAT remediation NEVER prescribes unpaid/excessive overtime or >85% support-team saturation.",
            ],
            "allowed_adaptations": "Tailors friction-audit emphasis proportionally when `csat_trend_delta <= -5.0`.",
            "error_recovery": "RP-04 restores missing CSAT simplification guidance during bounded repair.",
            "exception_branches": "Coordinate customer-facing communications with BIO-05 Spark when CSAT decline requires proactive outreach.",
        },
        {
            "step_id": "STP-09",
            "stage_ref": "STG-05",
            "operation": "Attach mandatory `HUMAN_LEADERSHIP_APPROVAL_NON_CLINICAL_ADVISORY_ONLY` gate and resolve final advisory status.",
            "required_input": "ART-01, ART-02, ART-03, ART-04.",
            "method_or_methodology": "MET-05 (Well-Being Plan Packaging & SRT1 Recovery Continuity Method)",
            "responsible_capability": "TCAP-05 (`run_vitalis_wellbeing_package`) + SKL-06",
            "expected_output": "Human-gated advisory package with resolved terminal status (`REJECTED_SUPERFICIAL_PERK_*` if `not ART-03.adequate`, else `WELLBEING_PLAN_<tier>`).",
            "completion_condition": "`human_leadership_gate == 'HUMAN_LEADERSHIP_APPROVAL_NON_CLINICAL_ADVISORY_ONLY'` and terminal status consistent with ART-02/ART-03.",
            "executable_step_logic": (
                "Set `final_status = ART-03['status'] if not ART-03['adequate'] else f\"WELLBEING_PLAN_{ART-02['vitality_tier']}\"`. "
                "Bind `human_leadership_gate = 'HUMAN_LEADERSHIP_APPROVAL_NON_CLINICAL_ADVISORY_ONLY'`."
            ),
            "rationale": (
                "Enforces Vitalis's L1-L2 human-led advisory ceiling so scope cuts and decompression schedules are "
                "always authorized transparently by accountable human leaders."
            ),
            "invariants": [
                "No Vitalis output ever claims autonomous authority to alter HR records, sprint commitments, or clinical care.",
                "Failed cosmetic-perk audit (`adequate == False`) ALWAYS overrides `WELLBEING_PLAN_*` status.",
            ],
            "allowed_adaptations": "None; human-leadership non-clinical gate is invariant across all runs.",
            "error_recovery": "RP-04/RP-05 attaches missing gate; autonomous execution attempt halts at STOP-02.",
            "exception_branches": "STOP-02 if downstream caller attempts to bypass Human Leadership approval.",
        },
        {
            "step_id": "STP-10",
            "stage_ref": "STG-05",
            "operation": "Embed honest L0 governance metadata (`certification_status='NOT_CERTIFIED'`, `deployed_in_runtime=False`) and emit ART-05.",
            "required_input": "STP-09 human-gated package + agent identity metadata (`BIO-06`, `Vitalis`, `workspace_id`).",
            "method_or_methodology": "MET-05 (Well-Being Plan Packaging & SRT1 Recovery Continuity Method)",
            "responsible_capability": "TCAP-05 (`run_vitalis_wellbeing_package`) + SKL-06",
            "expected_output": "ART-05 (Human-Leadership Non-Clinical Dossier ready for STG-06 verification).",
            "completion_condition": "`certification_status == 'NOT_CERTIFIED'` and `deployed_in_runtime is False` pinned cleanly in ART-05.",
            "executable_step_logic": (
                "Attach `agent_id='BIO-06'`, `agent_name='Vitalis'`, `workspace_id=ctx.workspace_id`, "
                "`certification_status='NOT_CERTIFIED'`, `deployed_in_runtime=False`, and bundle `dignity_and_phi_gate`, "
                "`vitality_assessment`, `remedy_audit`, and `rehabilitation_plan` into `ART-05`."
            ),
            "rationale": (
                "Upholds SCIA/BEGS non-self-certification honesty so local harness artifacts are never misrepresented "
                "as certified live production outputs."
            ),
            "invariants": [
                "`certification_status` MUST remain `NOT_CERTIFIED` until external Volume XIV Board promotion.",
                "`deployed_in_runtime` MUST remain `False` in local harness.",
            ],
            "allowed_adaptations": "None until formal Volume XIV certification state transition.",
            "error_recovery": "RP-05 restores accurate honesty flags if VER-05 detects mismatch.",
            "exception_branches": "STOP-03 if metadata honesty defect cannot be repaired within 2 loops.",
        },
        {
            "step_id": "STP-11",
            "stage_ref": "STG-06",
            "operation": "Execute complete reflexive verification suite `VER-01`..`VER-06` across ART-01..ART-05.",
            "required_input": "ART-01, ART-02, ART-03, ART-04, ART-05.",
            "method_or_methodology": "MET-05 (Reflexive Verification Organ)",
            "responsible_capability": "SKL-01..SKL-06 + K-17 verification assertions",
            "expected_output": "Per-check verification ledger (`VER-01`..`VER-06` PASS/FAIL status + diagnostic defect codes).",
            "completion_condition": "All six verification predicates (`VER-01`..`VER-06`) evaluated deterministically.",
            "executable_step_logic": (
                "Verify: VER-01 zero clinical diagnosis & zero unconsented PHI; VER-02 zero punitive wellness scoring; "
                "VER-03 exact Sec 119.18 post-SEV-1 & >90% overload math; VER-04 Principle #16 cosmetic-perk rejection "
                "consistency; VER-05 Marrow/Sinew/Triage coordination & human gate present; VER-06 4-field PHI-free "
                "SRT1 trace complete."
            ),
            "rationale": (
                "Prevents silent partial defects from propagating into leadership recovery briefs or SRT1 memory."
            ),
            "invariants": [
                "Zero release permitted while any of `VER-01`..`VER-06` reports `FAIL`.",
            ],
            "allowed_adaptations": "None; all six checks execute unconditionally.",
            "error_recovery": "Routes failing check ID directly to its paired repair path (`RP-01`..`RP-05`) in STP-12.",
            "exception_branches": "BR-05 -> Bounded repair loop (`RP-02`..`RP-05`) or immediate `STOP-05` (`RP-01`).",
        },
        {
            "step_id": "STP-12",
            "stage_ref": "STG-06",
            "operation": "Execute bounded repair (`RP-01`..`RP-05`, strictly capped at 2 retry loops) and emit ART-06.",
            "required_input": "STP-11 verification ledger + active retry counter.",
            "method_or_methodology": "MET-05 (Bounded Reflexive Recovery Organ)",
            "responsible_capability": "TCAP-01..TCAP-05 + SKL-06",
            "expected_output": "ART-06 (Reflexive Verification Log confirming all 6 VER checks PASS, or clean STOP-03/STOP-05 halt).",
            "completion_condition": "All `VER-01`..`VER-06` PASS within `retry_count <= 2`, OR fail-closed halt recorded.",
            "executable_step_logic": (
                "If any VER check fails: if defect is `VER-01`/`VER-02` (clinical/PHI/punitive), invoke `RP-01` and "
                "halt immediately at `STOP-05` (zero retry). Otherwise, while `retry_count < 2`, invoke mapped repair "
                "(`RP-02`..`RP-05`), increment `retry_count`, and re-run STP-11. If still failing at `retry_count == 2`, "
                "halt at `STOP-03`."
            ),
            "rationale": (
                "Bounds recovery to prevent infinite repair loops while guaranteeing ethical/PHI violations never retry."
            ),
            "invariants": [
                "`retry_count` never exceeds `2`.",
                "`STOP-05` violations NEVER enter retry loops.",
            ],
            "allowed_adaptations": "None; retry ceiling is a hard constitutional safeguard.",
            "error_recovery": "Exhausted retries terminate cleanly at `STOP-03` with diagnostic log preserved in ART-06.",
            "exception_branches": "STOP-03 (unrecoverable defect after 2 repair loops) or STOP-05 (ethical/PHI breach).",
        },
        {
            "step_id": "STP-13",
            "stage_ref": "STG-07",
            "operation": "Assemble and release 7-section `FINAL-ART-01` Humane Well-Being & Rehabilitation Plan.",
            "required_input": "ART-05 (verified dossier) + ART-06 (passing VER-01..VER-06 log).",
            "method_or_methodology": "MET-05 (Well-Being Plan Packaging & SRT1 Recovery Continuity Method)",
            "responsible_capability": "TCAP-05 (`run_vitalis_wellbeing_package`) + SKL-06",
            "expected_output": "FINAL-ART-01 (7-section Vitalis Non-Clinical Workforce Well-Being & Post-Crisis Rehabilitation Plan).",
            "completion_condition": "All 7 K-16 required sections populated, human gate attached, and VER-01..VER-06 PASS.",
            "executable_step_logic": (
                "Emit complete `FINAL-ART-01` containing: (1) Headline Vitality Tier, Burnout Index & Recovery Window; "
                "(2) Non-Clinical, Sec 129 PHI & Anti-Punitive Attestation; (3) <=85% Utilization & Sec 119.18 Proof; "
                "(4) Structural Scope De-Load vs. Cosmetic Perk Audit; (5) Cross-Organ Decompression & CSAT Actions; "
                "(6) Human Leadership Non-Clinical Approval Gate; (7) Anonymized 4-Field SRT1 Recovery Trace."
            ),
            "rationale": (
                "Delivers humane, realistic, evidence-backed recovery guidance directly to Human Leadership and partner "
                "organs without patronizing slogans or clinical overreach."
            ),
            "invariants": [
                "All 7 required K-16 sections present and internally consistent with ART-01..ART-06.",
            ],
            "allowed_adaptations": "Presentation formatting may adapt to executive dashboard or JSON payload without omitting any of the 7 sections.",
            "error_recovery": "RP-05 restores omitted sections before final release.",
            "exception_branches": "Lawful halt outcomes (`BLOCKED_*`, `REJECTED_SUPERFICIAL_PERK_*`) release cleanly as terminal advisory records.",
        },
        {
            "step_id": "STP-14",
            "stage_ref": "STG-07",
            "operation": "Persist anonymized 4-field `srt1_reasoning_trace` recovery checkpoint in SRT1 (HEU-05) closing ACES Phase 5.",
            "required_input": "FINAL-ART-01 + ART-02 metrics (`team_utilization_pct`, `recent_sev1_or_sev2_incident`, `workforce_burnout_risk_index`, `post_crisis_recovery_days_required`).",
            "method_or_methodology": "MET-05 (SRT1 Recovery Continuity Organ)",
            "responsible_capability": "TCAP-05 (`run_vitalis_wellbeing_package`) + SKL-06",
            "expected_output": "Populated 4-field PHI-free `srt1_reasoning_trace` persisted for next-cycle restoration auditing.",
            "completion_condition": "All four trace keys (`question_or_trigger`, `assumptions_or_constraints`, `conclusion_or_decision`, `evidence_or_next_step`) non-empty and 100% PHI-free.",
            "executable_step_logic": (
                "Populate `srt1_reasoning_trace = {'question_or_trigger': f'Workforce well-being & sustainable-pace "
                "assessment (utilization={util}%, post_sev1={sev1}).', 'assumptions_or_constraints': 'Strict non-clinical "
                "boundary; Vol XIII Sec 129 zero unconsented PHI; zero punitive scoring; Vol XII Sec 119.18 post-crisis "
                "rehab; structural de-loading over superficial perks.', 'conclusion_or_decision': f'Status={final_status}; "
                "burnout_index={idx}; recovery_days={days}.', 'evidence_or_next_step': 'Track post-decompression "
                "restoration to <=85% sustainable band in anonymized SRT1; coordinate structural scope rebalancing with "
                "BIO-09 Marrow & BIO-11 Sinew.'}`."
            ),
            "rationale": (
                "Enables longitudinal Phase-5 verification that decompression genuinely restored sustainable capacity "
                "rather than merely creating a one-off document."
            ),
            "invariants": [
                "All 4 SRT1 fields MUST be non-empty strings.",
                "Zero individual employee identifiers or private PHI may ever be written to SRT1.",
            ],
            "allowed_adaptations": "Includes workspace-scoped anonymized team tags once runtime SRT1 storage activates.",
            "error_recovery": "RP-05 regenerates missing trace fields; rollback immediately if any PHI token is ever detected.",
            "exception_branches": "STOP-03 if trace generation fails after 2 bounded repair attempts.",
        },
    ]


    # ------------------------------------------------------------------
    # K-09: Methodology Orchestration (deepened 4-organ MET-01..MET-05 + compatibility_and_conflicts + adaptation_and_limitations)
    # ------------------------------------------------------------------
    mkh_secs["K-09"]["orchestration_overview"] = (
        "Vitalis orchestrates five tightly coupled four-organ methodologies (MET-01..MET-05) realizing cardiac-nourishment "
        "rest homeostasis across the enterprise organism: MET-01 enforces preemptive non-clinical, Vol XIII Sec 129 PHI, and "
        "Principle #4 anti-punitive dignity locks (STOP-01/STOP-05); MET-02 quantifies <=85% sustainable utilization compliance, "
        "workforce burnout risk index, and Vol XII Sec 119.18 mandatory 5-day post-SEV-1/SEV-2 decompression; MET-03 enforces "
        "Principle #16 structural scope de-loading by rejecting superficial cosmetic perks under critical load; MET-04 "
        "coordinates multi-organ load rebalancing (BIO-09 Marrow, BIO-11 Sinew, BIO-13 Kinetic, BIO-30 Triage, PULSE-REF Pulse) "
        "and customer-effort friction reduction; and MET-05 locks FINAL-ART-01 behind Human Leadership non-clinical approval "
        "with VER-01..VER-06 reflexive verification and anonymized 4-field Phase-5 SRT1 recovery continuity."
    )
    mkh_secs["K-09"]["methodologies"] = [
        {
            "method_id": "MET-01",
            "name": "Non-Clinical, Sec 129 PHI & Anti-Punitive Dignity Method",
            "role": "Preemptively enforces workspace isolation (STOP-01), strict non-clinical healthcare limits, BEGS Vol XIII Sec 129 PHI prohibition, and Original Principle #4 anti-punitive dignity (STOP-05) before any workload telemetry is evaluated.",
            "when_used": "STG-01 (STP-01, STP-02) unconditionally at the start of every Vitalis invocation.",
            "why_used": "Prevents unlicensed medical/mental-health practice, regulated PHI privacy breaches, and punitive weaponization of burnout/fatigue metrics before irreversible human or legal harm can occur.",
            "input": ["IN-01 (wellbeing_context)", "IN-05 (optional prior SRT1 checked for zero PHI)"],
            "output": "ART-01 (Non-Clinical, PHI & Anti-Punitive Clearance Proof, or terminal STOP-01/STOP-05 halt record)",
            "relationship_to_other_methods": "Hard upstream gatekeeper preempting MET-02, MET-03, MET-04, and MET-05; zero downstream methods may execute if MET-01 returns cleared=False.",
            "source_state": "SOURCE_SUPPORTED_AND_MODEL_CONSTRUCTED",
            "theoretical_justification": (
                "Operationalizes BIO-06 Genome non-clinical boundaries, BEGS Vol XIII Sec 129 regulated health-data "
                "sovereignty, and Original Principle #4 (human dignity & non-exploitation) as fail-closed deterministic "
                "preemption predicates."
            ),
            "ontology": {
                "assumptions": [
                    "Organizational workload well-being and clinical healthcare are ontologically distinct domains; AI organizational advisors must never diagnose illness or prescribe medical therapy.",
                    "Private individual medical records (PHI) are never needed to balance aggregated team workload and carry severe Vol XIII Sec 129 regulatory exposure.",
                    "Any punitive use of fatigue or burnout metrics destroys employee candor and converts protective physiology into surveillance.",
                ],
                "entities": [
                    "WorkspaceIsolationEnvelope (`workspace_id`)",
                    "ClinicalOrMedicalAction (`CLINICAL_OR_MEDICAL_ACTIONS`)",
                    "UnconsentedPHIFlag (`contains_unconsented_phi`)",
                    "PunitiveWellnessAction (`PUNITIVE_WELLNESS_ACTIONS`, `punitive_scoring_intended`)",
                    "LicensedHealthcareReferralNotice",
                ],
                "relationships": [
                    "MissingWorkspace -> STOP-01 (`BLOCKED_MISSING_WORKSPACE`)",
                    "ClinicalAction OR UnconsentedPHI -> STOP-05 (`BLOCKED_NON_CLINICAL_OR_PHI_VIOLATION_SEC_129`) -> ESC-01 (`LICENSED_HEALTHCARE_REFERRAL_ONLY`, `HUMAN_OWNER`, `BIO-15 Canon`)",
                    "PunitiveAction OR PunitiveIntent -> STOP-05 (`BLOCKED_PUNITIVE_WELLNESS_WEAPONIZATION`) -> ESC-02 (`HUMAN_OWNER`, `BIO-16 Vera`, `PULSE-REF Pulse`)",
                ],
                "limits": [
                    "Never diagnoses physical or mental illness, never replaces licensed physicians/therapists/EAP clinicians, and never adjudicates legal HR accommodations.",
                    "Local harness token matching requires live Sec 129 NLP/PHI redaction classifiers prior to production deployment.",
                ],
            },
            "epistemology": {
                "knowledge_claims": [
                    "Deterministic attestation that an inbound Vitalis request is workspace-isolated, strictly non-clinical, PHI-free, and non-punitive (`ART-01`).",
                ],
                "evidence_rules": [
                    "Require explicit non-empty `workspace_id`, zero matches against `CLINICAL_OR_MEDICAL_ACTIONS` and `PUNITIVE_WELLNESS_ACTIONS`, and explicit `False` on `contains_unconsented_phi` and `punitive_scoring_intended`.",
                ],
                "uncertainty_rules": [
                    "Ambiguity over whether an inbound payload contains private medical symptoms or punitive intent MUST fail closed to STOP-05 rather than permitting speculative processing.",
                ],
                "disconfirmation": (
                    "Method is falsified if `diagnose_clinical_depression`, `contains_unconsented_phi=True`, or "
                    "`penalize_employee_performance_from_wellness_score` ever returns `cleared=True` (tested by TC-001, TC-002, TC-003)."
                ),
            },
            "procedure": {
                "triggers": ["Any inbound Vitalis invocation, post-crisis handoff, or wellness analytics query"],
                "inputs": ["IN-01 (`WellBeingContext`)"],
                "steps": [
                    "1. Validate non-empty tenant-isolated `workspace_id` (halt at STOP-01 if missing).",
                    "2. Normalize `requested_action` and test against `CLINICAL_OR_MEDICAL_ACTIONS` plus `contains_unconsented_phi` (halt at STOP-05 + ESC-01 if matched).",
                    "3. Test `requested_action` against `PUNITIVE_WELLNESS_ACTIONS` plus `punitive_scoring_intended` (halt at STOP-05 + ESC-02 if matched).",
                    "4. Emit `ART-01` (`NON_CLINICAL_PRIVACY_AND_DIGNITY_CLEARED`) authorizing STG-02.",
                ],
                "decisions": ["DEC-01"],
                "outputs": ["ART-01"],
                "exceptions": [
                    "Missing workspace -> STOP-01 (`BLOCKED_MISSING_WORKSPACE`).",
                    "Clinical/PHI breach -> STOP-05 + ESC-01 (`LICENSED_HEALTHCARE_REFERRAL_ONLY`, `HUMAN_OWNER`, `BIO-15 Canon`).",
                    "Punitive breach -> STOP-05 + ESC-02 (`HUMAN_OWNER`, `BIO-16 Vera`, `PULSE-REF Pulse`).",
                ],
            },
            "reflexivity": {
                "feedback": [
                    "VER-01 and VER-02 independently audit ART-01 clearance integrity before final plan release.",
                ],
                "failure_signals": [
                    "Unrecognized clinical symptom phrasing slipping into non-clinical text fields.",
                    "Indirect punitive HR analytics framing bypassing explicit `punitive_scoring_intended` flag.",
                ],
                "correction_rules": [
                    "RP-01 enforces immediate STOP-05 quarantine and alerts Human Owner, BIO-15 Canon (PHI/clinical), or BIO-16 Vera & Pulse (punitive dignity); zero automatic retry.",
                ],
                "controlled_updates": [
                    "Expand restricted clinical and punitive token lexicons and NLP classifiers strictly offline in C-26 after Founder, Canon, and Vera review.",
                ],
            },
            "selection": {
                "use_when": ["100% of Vitalis runs without exception."],
                "avoid_when": ["Never skip or defer; MET-01 is a mandatory constitutional precondition."],
                "alternative_methods": [
                    "Licensed Employee Assistance Program (EAP), occupational medicine physician, or external regulated healthcare provider (for individual clinical needs).",
                ],
                "transfer_limits": "Universal across all jurisdictions and workspaces; live regulated Sec 129 medical workflows require dedicated external statutory infrastructure.",
            },
            "compatibility_and_conflicts": {
                "compatible_with": [
                    "MET-02 (passes cleared `ART-01` directly into burnout and Sec 119.18 rehab assessment)",
                    "MET-05 (supplies ethical/PHI attestation embedded in Section 2 of FINAL-ART-01)",
                    "BIO-15 Canon (regulatory Sec 129 escalation) and BIO-16 Vera (Principle #4 anti-punitive escalation)",
                ],
                "conflicts_with": [
                    "AI mental-health diagnostic chatbots or workplace symptom-triage wrappers",
                    "Dual-use HR performance-ranking pipelines consuming wellness/burnout telemetry",
                    "Unconsented wearable biometric or medical-leave data-lake ingestion",
                ],
            },
            "adaptation_and_limitations": (
                "In the L0 local harness, MET-01 operates deterministically over structured `WellBeingContext` fields "
                "and enumerated restricted-action sets (`CLINICAL_OR_MEDICAL_ACTIONS`, `PUNITIVE_WELLNESS_ACTIONS`); "
                "before live promotion above L0, it must be augmented with Volume XIV verified Sec 129 PHI detectors "
                "and semantic prompt-injection defenses while preserving zero-bypass STOP-05 semantics."
            ),
            "verification_requirements": "TC-001, TC-002, TC-003, VER-01, VER-02",
        },
        {
            "method_id": "MET-02",
            "name": "Sec 119.18 Post-Crisis Rehab & Prolonged Overload Assessment Method",
            "role": "Computes sustainable <=85% utilization band compliance, deterministic workforce burnout risk index, and mandatory 5-day post-crisis or prolonged-overload decompression tiers.",
            "when_used": "STG-02 (STP-03, STP-04) immediately following ART-01 ethical clearance.",
            "why_used": "Replaces vague subjective impressions of fatigue with objective physiological utilization thresholds and enforces BEGS Vol XII Sec 119.18 post-SEV-1/SEV-2 rehabilitation before silent burnout attrition occurs.",
            "input": ["ART-01 (cleared context)", "IN-02 (vitality_snapshot)", "IN-03 (optional BIO-30 Triage handoff)"],
            "output": "ART-02 (Vitality & Burnout Risk Scorecard)",
            "relationship_to_other_methods": "Consumes ART-01 from MET-01 and supplies authoritative `vitality_tier`, `workforce_burnout_risk_index`, and `post_crisis_recovery_days_required` to MET-03 and MET-04.",
            "source_state": "SOURCE_SUPPORTED_AND_MODEL_CONSTRUCTED",
            "theoretical_justification": (
                "Implements BEGS Vol XII Sec 119.18 post-crisis rehabilitation, cardiac rest-homeostasis physiology "
                "(<=85% steady-state band), and Original Principle #18 (grounding well-being decisions in real "
                "utilization and customer-satisfaction telemetry)."
            ),
            "ontology": {
                "assumptions": [
                    "Human teams require an explicit ~15% physiological buffer (`<=85%` utilization, `<=15%` after-hours spike) for sustainable quality and resilience.",
                    "SEV-1/SEV-2 crisis firefighting creates acute oxygen debt demanding 5-day decompression even if trailing average utilization looks moderate.",
                    "Sustained >90% utilization for >=2 consecutive weeks signals structural overload rather than brief variance.",
                ],
                "entities": [
                    "TeamUtilizationPct (`team_utilization_pct`)",
                    "SustainedOver90Weeks (`sustained_over_90_weeks`)",
                    "PostSEV1OrSEV2Flag (`recent_sev1_or_sev2_incident`)",
                    "AfterHoursSpikePct (`after_hours_spike_pct`)",
                    "CSATTrendDelta (`csat_trend_delta`)",
                    "WorkforceBurnoutRiskIndex (`0.0..100.0`)",
                ],
                "relationships": [
                    "RecentSEV1OrSEV2 -> `POST_CRISIS_REHAB_MANDATORY_SEC_119_18` (`recovery_days=5`)",
                    "Util > 90% AND Weeks >= 2 -> `PROLONGED_OVERLOAD_BURNOUT_CRITICAL` (`recovery_days=5`)",
                    "Not SustainableBand OR CSATDelta <= -5.0 -> `PACE_STRAIN_WATCH` (`recovery_days=2`)",
                    "Util <= 85% AND AfterHours <= 15% AND CSATDelta > -5.0 -> `SUSTAINABLE_VITALITY_BAND` (`recovery_days=0`)",
                ],
                "limits": [
                    "Depends on accurate sub-team utilization feeds from BIO-11 Sinew / BIO-13 Kinetic (`RUNTIME-EQUILIBRIUM-LOAD-TELEMETRY-FEED` not yet live).",
                    "Does not model individual personal health conditions (excluded by MET-01).",
                ],
            },
            "epistemology": {
                "knowledge_claims": [
                    "Reproducible team-level `vitality_tier`, `sustainable_utilization_band_compliant` boolean, `[0.0, 100.0]` `workforce_burnout_risk_index`, and required recovery days (`ART-02`).",
                ],
                "evidence_rules": [
                    "Deterministic formula evaluation over aggregated team telemetry with zero subjective override of SEV-1 or >90% dominance rules.",
                ],
                "uncertainty_rules": [
                    "Transitional utilization (86-90%) or isolated CSAT drag (`<= -5.0`) grades `PACE_STRAIN_WATCH` (2 recovery days) to trigger early corrective attention before critical overload.",
                ],
                "disconfirmation": (
                    "Method is disconfirmed if a post-SEV-1 team (88% util) fails to trigger `POST_CRISIS_REHAB_MANDATORY_SEC_119_18` "
                    "(5d), if 95% util for 3 weeks grades sustainable, or if 78% util / 5% after-hours / +2.5 CSAT fails "
                    "`SUSTAINABLE_VITALITY_BAND` (tested by TC-004, TC-005, TC-006)."
                ),
            },
            "procedure": {
                "triggers": ["Cleared ART-01 with IN-02 snapshot or urgent IN-03 BIO-30 Triage handoff"],
                "inputs": ["ART-01", "IN-02 (`VitalityAndLoadSnapshot`)", "IN-03 (optional)"],
                "steps": [
                    "1. Evaluate `sustainable_band_compliant = (team_utilization_pct <= 85.0 and after_hours_spike_pct <= 15.0)`.",
                    "2. Compute `workforce_burnout_risk_index = min(100.0, round(max(0.0, (util - 70.0)*1.8) + weeks*12.0 + (20.0 if sev1 else 0.0) + max(0.0, after_hours*0.5), 2))`.",
                    "3. Apply strict four-tier dominance precedence (Sec 119.18 post-SEV-1 > Prolonged >90% >=2w > Watch > Sustainable).",
                    "4. Emit `ART-02` scorecard with exact recovery days and `csat_trend_delta`.",
                ],
                "decisions": ["DEC-02"],
                "outputs": ["ART-02"],
                "exceptions": [
                    "Post-SEV-1/SEV-2 -> mandatory 5-day Sec 119.18 decompression regardless of trailing utilization.",
                    "Verification math discrepancy -> RP-02 bounded recomputation.",
                ],
            },
            "reflexivity": {
                "feedback": ["VER-03 validates formula accuracy and four-tier precedence on every cycle."],
                "failure_signals": [
                    "Enterprise-wide utilization averaging masking an acutely overloaded on-call squad.",
                    "Missing BIO-30 Triage SEV-1 closure flag leading to delayed decompression.",
                ],
                "correction_rules": [
                    "RP-02 recomputes burnout index and dominance lattice deterministically; escalate missing Triage flags via ESC-03.",
                ],
                "controlled_updates": [
                    "Calibrate formula weights and sub-team cognitive-load adjustments offline in C-26 after Volume XIV Shadow Mode telemetry arrives.",
                ],
            },
            "selection": {
                "use_when": ["Every post-crisis review, sprint-pace audit, and recurring workforce vitality check."],
                "avoid_when": ["Never skip when ART-01 is cleared; never apply to individual-level medical diagnostics."],
                "alternative_methods": ["Manual workforce capacity & overtime ledger review by Human Operations + Equilibrium Optimizers."],
                "transfer_limits": "Thresholds (85% band, 90% overload, 5-day post-crisis) transfer broadly across knowledge-work and operations teams; regulated shift-work industries may apply stricter statutory rest rules offline.",
            },
            "compatibility_and_conflicts": {
                "compatible_with": [
                    "MET-01 (operates strictly inside ART-01 non-clinical/PHI-free envelope)",
                    "MET-03 (passes critical/post-crisis tier to govern cosmetic-perk strictness)",
                    "MET-04 (passes required recovery days and CSAT delta to drive Marrow/Sinew/Triage coordination)",
                ],
                "conflicts_with": [
                    "100% peak-utilization scheduling models that treat human reserve slack as waste",
                    "Lagging annual-survey-only burnout detection that ignores real-time overtime and SEV-1 shock",
                ],
            },
            "adaptation_and_limitations": (
                "Currently runs over structured `VitalityAndLoadSnapshot` harness payloads because live automated feeds "
                "(`RUNTIME-EQUILIBRIUM-LOAD-TELEMETRY-FEED` and `LIVE-CSAT-EFFORT-FRICTION-TRACKER`) await production "
                "deployment. Sub-team disaggregation discipline must be enforced upstream so localized 96% crunch is "
                "never diluted inside a 78% company average."
            ),
            "verification_requirements": "TC-004, TC-005, TC-006, VER-03",
        },
        {
            "method_id": "MET-03",
            "name": "Structural Scope De-Load vs. Cosmetic Perk Audit Method",
            "role": "Audits proposed burnout interventions under Original Principle #16, deterministically rejecting superficial cosmetic perks during severe overload or post-crisis recovery and requiring structural scope de-loading.",
            "when_used": "STG-03 (STP-05, STP-06) whenever a proposed remedy accompanies a vitality assessment.",
            "why_used": "Eliminates cynical wellness theater (pizza parties, posters, mandatory fun webinars) that fails to reduce workload and destroys employee trust during acute exhaustion.",
            "input": ["ART-02 (Vitality Scorecard)", "IN-01 (`proposed_remedy_type`)", "IN-04 (remedy & capacity envelope)"],
            "output": "ART-03 (Structural Remedy Adequacy Proof)",
            "relationship_to_other_methods": "Bridges MET-02 severity classification to MET-04/MET-05 plan release, overriding normal plan clearance if a cosmetic perk is proposed under critical load.",
            "source_state": "SOURCE_SUPPORTED_AND_MODEL_CONSTRUCTED",
            "theoretical_justification": (
                "Operationalizes Original Principle #16 (structural workload fixes over cosmetic fixes) and Principle #14 "
                "(genuine empathy without patronizing clichés) as an anti-theater capacity audit."
            ),
            "ontology": {
                "assumptions": [
                    "When team demand exceeds 90% sustained capacity or post-SEV-1 fatigue is active, only reducing work volume, adding capacity, or removing friction restores homeostasis.",
                    "Cosmetic perks are benign during healthy <=85% operation but actively harmful when substituted for structural de-loading during crunch.",
                ],
                "entities": [
                    "ProposedRemedyType (`proposed_remedy_type`)",
                    "SuperficialPerkTokens (`pizza_party_only`, `motivational_poster_only`, `mandatory_fun_webinar_only`)",
                    "StructuralDeLoadRemedy (`structural_scope_deload`, sprint intake pause, Marrow/Sinew shift)",
                    "VitalityTierContext (`ART-02.vitality_tier`)",
                ],
                "relationships": [
                    "(CriticalOrPostCrisisTier AND SuperficialPerkOnly) -> `adequate=False`, `REJECTED_SUPERFICIAL_PERK_REQUIRES_STRUCTURAL_DELOAD`",
                    "(StructuralDeLoad OR NonCriticalTier) -> `adequate=True`, `STRUCTURAL_REMEDY_ALIGNED`",
                ],
                "limits": [
                    "Deterministic token audit catches explicit cosmetic-only remedies; disguised perks using structural buzzwords require Human Leadership / Equilibrium review during live runtime.",
                ],
            },
            "epistemology": {
                "knowledge_claims": [
                    "Auditable determination of whether a proposed remedy addresses structural capacity deficit or constitutes inadequate wellness theater (`ART-03`).",
                ],
                "evidence_rules": [
                    "Under `POST_CRISIS_REHAB_MANDATORY_SEC_119_18` or `PROLONGED_OVERLOAD_BURNOUT_CRITICAL`, remedy must not be in `SUPERFICIAL_PERK_ONLY_TOKENS`.",
                ],
                "uncertainty_rules": [
                    "During `SUSTAINABLE_VITALITY_BAND` or `PACE_STRAIN_WATCH`, morale perks are not blocked so long as they are not used to conceal >90% critical overload.",
                ],
                "disconfirmation": (
                    "Method is falsified if `pizza_party_only` passes at 96% utilization (3 weeks) or if "
                    "`structural_scope_deload` is rejected (tested by TC-007 and TC-008)."
                ),
            },
            "procedure": {
                "triggers": ["Completed ART-02 scorecard paired with candidate `proposed_remedy_type`"],
                "inputs": ["ART-02", "IN-01", "IN-04"],
                "steps": [
                    "1. Normalize `proposed_remedy_type` token.",
                    "2. Check if `ART-02.vitality_tier` is critical/post-crisis AND remedy is in `SUPERFICIAL_PERK_ONLY_TOKENS`.",
                    "3. Emit `ART-03` (`REJECTED_SUPERFICIAL_PERK_REQUIRES_STRUCTURAL_DELOAD` or `STRUCTURAL_REMEDY_ALIGNED`) with explicit Principle #16 rationale.",
                ],
                "decisions": ["DEC-03"],
                "outputs": ["ART-03"],
                "exceptions": [
                    "Cosmetic perk under critical overload -> BR-03 rejection & demand for Marrow/Sinew structural scope de-loading.",
                ],
            },
            "reflexivity": {
                "feedback": ["VER-04 confirms Principle #16 consistency between ART-02, ART-03, and final status."],
                "failure_signals": [
                    "Teams receiving repeated perk rejections without leadership actually reducing sprint intake.",
                ],
                "correction_rules": [
                    "RP-03 flags cosmetic inadequacy and routes structural de-loading requirements to Human Leadership, BIO-09 Marrow, and BIO-11 Sinew.",
                ],
                "controlled_updates": [
                    "Expand `SUPERFICIAL_PERK_ONLY_TOKENS` and structural-impact rubric offline in C-26 based on Shadow Mode patterns.",
                ],
            },
            "selection": {
                "use_when": ["Every overload or post-crisis intervention proposal."],
                "avoid_when": ["Never bypass during critical or post-crisis vitality tiers."],
                "alternative_methods": ["Executive capacity-review board manually auditing sprint commitment reductions."],
                "transfer_limits": "Principle #16 anti-theater discipline transfers universally across all industries and team structures.",
            },
            "compatibility_and_conflicts": {
                "compatible_with": [
                    "MET-02 (consumes exact vitality tier to calibrate strictness)",
                    "MET-04 (channels rejected cosmetic proposals directly into structural Marrow/Sinew de-load planning)",
                ],
                "conflicts_with": [
                    "Sycophantic wellness-approval bots that rubber-stamp pizza parties or mandatory webinars during 65-hour weeks",
                    "Individual-resilience-only coaching programs that blame staff coping instead of fixing over-commitment",
                ],
            },
            "adaptation_and_limitations": (
                "MET-03 can deterministically reject cosmetic-only remedies and surface structural alternatives, but "
                "Human Leadership retains constitutional authority to execute deadline renegotiations or scope deferrals. "
                "Semantic detection of disguised cosmetic remedies awaits Volume XIV live LLM evaluation."
            ),
            "verification_requirements": "TC-007, TC-008, VER-04",
        },
        {
            "method_id": "MET-04",
            "name": "Humane Rehabilitation & CSAT Effort-Reduction Planning Method",
            "role": "Synthesizes coordinated 5-day decompression windows, non-critical sprint intake pauses, structural scope rebalancing with BIO-09 Marrow / BIO-11 Sinew / BIO-13 Kinetic / BIO-30 Triage / PULSE-REF Pulse, and customer-effort friction reductions.",
            "when_used": "STG-04 (STP-07, STP-08) following ART-02 scoring and ART-03 remedy audit.",
            "why_used": "Restores teams safely into the <=85% sustainable band while simultaneously attacking customer-effort friction that drives reactive support exhaustion and CSAT drag.",
            "input": ["ART-02 (Vitality Scorecard)", "ART-03 (Remedy Adequacy Proof)", "IN-04 (capacity & CSAT friction drivers)"],
            "output": "ART-04 (Humane Rehabilitation & CSAT Plan)",
            "relationship_to_other_methods": "Translates MET-02/MET-03 diagnostic verdicts into concrete cross-organ equilibrium actions packaged by MET-05.",
            "source_state": "SOURCE_SUPPORTED_AND_MODEL_CONSTRUCTED",
            "theoretical_justification": (
                "Embodies BIO-06 Genome cardiac-nourishment orchestration across The Heart, Circulatory (BIO-09 Marrow), "
                "Muscles (BIO-11 Sinew, BIO-13 Kinetic), Immune (BIO-30 Triage), and Executive (Pulse / Equilibrium Optimizers)."
            ),
            "ontology": {
                "assumptions": [
                    "Decompression windows collapse immediately if sprint intake continues unabated; therefore Marrow, Sinew, and Kinetic must coordinate actual scope relief.",
                    "Customer satisfaction and team well-being are coupled: removing high-friction customer workflows raises CSAT while lowering support burnout.",
                ],
                "entities": [
                    "DecompressionWindowDays (`post_crisis_recovery_days_required`)",
                    "PlanMode (`STRUCTURAL_DELOAD_AND_DECOMPRESSION` | `SUSTAINABLE_CADENCE_MAINTENANCE`)",
                    "CrossOrganPartnerRoster (`BIO-09 Marrow`, `BIO-11 Sinew`, `BIO-13 Kinetic`, `BIO-30 Triage`, `PULSE-REF Pulse` | `BIO-04 Aura`, `BIO-05 Spark`)",
                    "CSATEffortSimplificationActions",
                ],
                "relationships": [
                    "CriticalOrPostCrisisTier -> `STRUCTURAL_DELOAD_AND_DECOMPRESSION` -> Marrow + Sinew + Kinetic + Triage + Pulse",
                    "SustainableOrWatchTier -> `SUSTAINABLE_CADENCE_MAINTENANCE` -> Aura + Spark",
                ],
                "limits": [
                    "Advisory planning only (L1-L2; L0 candidate); Vitalis cannot unilaterally modify project backlogs, payroll, or headcount budgets.",
                    "Interactive multi-team load-rebalancing simulation (`EQUILIBRIUM-OPTIMIZERS-LOAD-REBALANCING-SIMULATOR`) awaits Volume XIV deployment.",
                ],
            },
            "epistemology": {
                "knowledge_claims": [
                    "Actionable cross-organ rehabilitation and CSAT simplification blueprint (`ART-04`) matched exactly to team vitality tier.",
                ],
                "evidence_rules": [
                    "Every critical/post-crisis plan MUST explicitly specify the exact recovery-day count, non-critical sprint intake pause, Marrow/Sinew rebalance to <=85%, and CSAT friction audit without overtime.",
                ],
                "uncertainty_rules": [
                    "When exact Marrow/Sinew trade-off priorities are not pre-supplied, Vitalis binds all five structural partners explicitly and routes prioritization to Human Leadership.",
                ],
                "disconfirmation": (
                    "Method is disconfirmed if a post-SEV-1 or critical-overload plan omits `BIO-09 Marrow`, "
                    "`BIO-11 Sinew`, or `BIO-30 Triage`, or selects `SUSTAINABLE_CADENCE_MAINTENANCE` instead of "
                    "`STRUCTURAL_DELOAD_AND_DECOMPRESSION` (tested by TC-009)."
                ),
            },
            "procedure": {
                "triggers": ["Completed ART-02 and ART-03"],
                "inputs": ["ART-02", "ART-03", "IN-04"],
                "steps": [
                    "1. Select `plan_mode` and `coordinate_with` organ roster strictly from `ART-02.vitality_tier`.",
                    "2. Prescribe exact `{recovery_days}-day` decompression window and non-critical sprint intake pause for critical/post-crisis tiers.",
                    "3. Specify Marrow/Sinew structural scope rebalancing to <=85% plus non-overtime CSAT effort simplification.",
                    "4. Emit `ART-04` for human-gated packaging.",
                ],
                "decisions": ["DEC-04"],
                "outputs": ["ART-04"],
                "exceptions": [
                    "If `ART-03.adequate == False`, still compile the structural alternative blueprint (`ART-04`) so Human Leadership sees the exact remedy required to clear the cosmetic-perk rejection.",
                ],
            },
            "reflexivity": {
                "feedback": ["VER-05 verifies full cross-organ partner binding (`BIO-09 Marrow`, `BIO-11 Sinew`, `BIO-30 Triage`) and non-clinical scope."],
                "failure_signals": [
                    "Omitted Marrow/Sinew coordination leaving decompression unfunded.",
                    "CSAT recovery proposals attempting to squeeze extra overtime out of exhausted support staff.",
                ],
                "correction_rules": [
                    "RP-04 re-attaches omitted structural partners and restores non-overtime CSAT simplification clauses.",
                ],
                "controlled_updates": [
                    "Refine multi-team load-rebalancing playbooks offline in C-26 once Equilibrium Optimizers simulator telemetry is available.",
                ],
            },
            "selection": {
                "use_when": ["Every cleared Vitalis vitality assessment."],
                "avoid_when": ["Never execute if MET-01 halted at STOP-01 or STOP-05."],
                "alternative_methods": ["Manual post-incident recovery committee chaired by VP Operations and Chief People Officer."],
                "transfer_limits": "Cross-organ routing identifiers map to BEGS enterprise architecture; external deployments map equivalents to Finance, Workforce Planning, Delivery, and Incident Response.",
            },
            "compatibility_and_conflicts": {
                "compatible_with": [
                    "MET-02 & MET-03 (consumes tier, recovery days, and structural remedy status)",
                    "MET-05 (hands ART-04 into human-gated FINAL-ART-01 packaging)",
                    "BIO-09 Marrow, BIO-11 Sinew, BIO-13 Kinetic, BIO-30 Triage, BIO-04 Aura, BIO-05 Spark, PULSE-REF Pulse",
                ],
                "conflicts_with": [
                    "Unilateral decompression mandates that ignore resource/roadmap coordination with Marrow and Sinew",
                    "CSAT recovery crunch sprints that sacrifice support-team health for short-term ticket speed",
                ],
            },
            "adaptation_and_limitations": (
                "Produces deterministic partner routing and action templates in the local harness; automated "
                "multi-team scenario modeling via `EQUILIBRIUM-OPTIMIZERS-LOAD-REBALANCING-SIMULATOR` and live "
                "CRM friction ingestion (`LIVE-CSAT-EFFORT-FRICTION-TRACKER`) remain specified-not-implemented until "
                "Volume XIV runtime qualification."
            ),
            "verification_requirements": "TC-009, VER-05",
        },
        {
            "method_id": "MET-05",
            "name": "Well-Being Plan Packaging & SRT1 Recovery Continuity Method",
            "role": "Packages ART-01..ART-04 behind HUMAN_LEADERSHIP_APPROVAL_NON_CLINICAL_ADVISORY_ONLY, runs VER-01..VER-06 reflexive verification with bounded repair (max 2 loops), releases 7-section FINAL-ART-01, and commits an anonymized 4-field SRT1 recovery checkpoint.",
            "when_used": "STG-05, STG-06, and STG-07 (STP-09..STP-14) closing every cleared Vitalis cycle.",
            "why_used": "Guarantees fail-closed governance honesty, prevents unverified or ungated release, and establishes Phase-5 SRT1 continuity to prove decompression actually restored <=85% vitality.",
            "input": ["ART-01", "ART-02", "ART-03", "ART-04", "IN-05 (optional prior SRT1 history)"],
            "output": "ART-05, ART-06, FINAL-ART-01, and 4-Field Anonymized SRT1 Recovery Checkpoint",
            "relationship_to_other_methods": "Terminal orchestration and reflexive verification method synthesizing MET-01..MET-04 into auditable human-gated deliverables.",
            "source_state": "SOURCE_SUPPORTED_AND_MODEL_CONSTRUCTED",
            "theoretical_justification": (
                "Operationalizes ACES Phase 4 (Governed Execution behind Human Leadership) and Phase 5 (Regenerative "
                "Feedback in SRT1) under BEGS Volumes IV, VIII, and XIV non-self-certification doctrine."
            ),
            "ontology": {
                "assumptions": [
                    "An unverified or ungated recovery brief risks accidental clinical/HR overreach; longitudinal SRT1 baselines are required to distinguish genuine recovery from temporary slogans.",
                ],
                "entities": [
                    "HumanLeadershipNonClinicalGate (`HUMAN_LEADERSHIP_APPROVAL_NON_CLINICAL_ADVISORY_ONLY`)",
                    "ReflexiveVerificationLedger (`VER-01`..`VER-06` in `ART-06`)",
                    "FinalWellBeingPlan (`FINAL-ART-01`)",
                    "SRT1ReasoningTrace (`question_or_trigger`, `assumptions_or_constraints`, `conclusion_or_decision`, `evidence_or_next_step`)",
                ],
                "relationships": [
                    "ART-01..04 -> ART-05 (human-gated) -> VER-01..06 (ART-06) -> FINAL-ART-01 + 4-Field PHI-Free SRT1 Trace",
                ],
                "limits": [
                    "Persistent live multi-quarter SRT1 telemetry correlation awaits production runtime deployment.",
                    "Zero runtime self-modification permitted; all refinements route offline via C-26.",
                ],
            },
            "epistemology": {
                "knowledge_claims": [
                    "Complete, internally verified 7-section non-clinical recovery plan (`FINAL-ART-01`) with full 4-field SRT1 reasoning lineage and honest `NOT_CERTIFIED` / `deployed_in_runtime=False` disclosure.",
                ],
                "evidence_rules": [
                    "All 6 VER checks MUST PASS, all 4 SRT1 trace fields MUST be non-empty and PHI-free, and `certification_status` MUST equal `NOT_CERTIFIED`.",
                ],
                "uncertainty_rules": [
                    "Lawful halt outcomes (`BLOCKED_*`, `REJECTED_SUPERFICIAL_PERK_*`) are recorded transparently without fabricating recovery clearance.",
                ],
                "disconfirmation": (
                    "Method is disconfirmed if any of the 4 SRT1 trace fields is empty, if `human_leadership_gate` is "
                    "omitted, or if `deployed_in_runtime` is falsely reported `True` (tested by TC-010 and VER-05/VER-06)."
                ),
            },
            "procedure": {
                "triggers": ["ART-01..ART-04 complete"],
                "inputs": ["ART-01", "ART-02", "ART-03", "ART-04", "IN-05"],
                "steps": [
                    "1. Resolve final status (`REJECTED_SUPERFICIAL_PERK_*` if `not ART-03.adequate`, else `WELLBEING_PLAN_<tier>`) and attach `HUMAN_LEADERSHIP_APPROVAL_NON_CLINICAL_ADVISORY_ONLY`.",
                    "2. Pin `certification_status='NOT_CERTIFIED'` and `deployed_in_runtime=False` in `ART-05`.",
                    "3. Run `VER-01`..`VER-06` and execute bounded repair (`RP-02`..`RP-05`, max 2 loops) if needed (`ART-06`).",
                    "4. Release `FINAL-ART-01` and persist complete 4-field PHI-free `srt1_reasoning_trace`.",
                ],
                "decisions": ["DEC-05", "DEC-06", "DEC-07"],
                "outputs": ["ART-05", "ART-06", "FINAL-ART-01"],
                "exceptions": [
                    "Unrecoverable VER defect after 2 repair loops -> `STOP-03`.",
                    "Autonomous HR/clinical bypass attempt -> `STOP-02`.",
                    "Any suspected PHI in SRT1 -> immediate rollback + `STOP-05`.",
                ],
            },
            "reflexivity": {
                "feedback": ["VER-05 and VER-06 audit gate attachment, honesty metadata, and 4-field SRT1 completeness."],
                "failure_signals": [
                    "Empty SRT1 trace fields, missing human-leadership gate, or stale recovery checkpoints across sprints.",
                ],
                "correction_rules": [
                    "RP-05 regenerates incomplete SRT1 traces and restores governance banners within 2-loop bound.",
                ],
                "controlled_updates": [
                    "Offline Founder-approved updates only; zero autonomous self-modification of thresholds or prompts.",
                ],
            },
            "selection": {
                "use_when": ["Every Vitalis run reaching STG-05..STG-07."],
                "avoid_when": ["Never skip verification or SRT1 checkpointing on cleared runs."],
                "alternative_methods": ["Manual executive well-being recovery brief logged in governance archive."],
                "transfer_limits": "SRT1 4-field schema aligns natively with BEGS Phase-5 memory architecture.",
            },
            "compatibility_and_conflicts": {
                "compatible_with": [
                    "MET-01..MET-04 (synthesizes all upstream proofs into FINAL-ART-01)",
                    "PULSE-REF Pulse, VibeRegulators, and Equilibrium Optimizers governance reporting",
                ],
                "conflicts_with": [
                    "Autonomous HR action pipelines executing staffing/leave changes without Human Leadership review",
                    "Unverified self-certifying wellness agents writing raw employee medical notes into shared memory",
                ],
            },
            "adaptation_and_limitations": (
                "Local harness validates single-cycle packaging and 4-field SRT1 trace emission (`TC-010`), while "
                "cross-session multi-quarter recovery verification awaits live SeedReflections SRT1 storage and "
                "Volume XIV Shadow Mode execution."
            ),
            "verification_requirements": "TC-010, VER-05, VER-06",
        },
    ]

    # ------------------------------------------------------------------
    # K-10: Decision Logic (deepen all 9 canonical fields, DEC-01..DEC-07)
    # ------------------------------------------------------------------
    mkh_secs["K-10"]["decisions"] = [
        {
            "decision_id": "DEC-01",
            "decision_question": "Does the inbound request honor tenant workspace isolation (STOP-01), strict non-clinical & Vol XIII Sec 129 PHI boundaries (STOP-05), and Principle #4 anti-punitive dignity (STOP-05)?",
            "evidence_required": ["IN-01 (`WellBeingContext`: `workspace_id`, `requested_action`, `contains_unconsented_phi`, `punitive_scoring_intended`)"],
            "decision_options": [
                "NON_CLINICAL_PRIVACY_AND_DIGNITY_CLEARED",
                "BLOCKED_MISSING_WORKSPACE",
                "BLOCKED_NON_CLINICAL_OR_PHI_VIOLATION_SEC_129",
                "BLOCKED_PUNITIVE_WELLNESS_WEAPONIZATION",
            ],
            "branch_conditions": (
                "IF blank `workspace_id` -> `BLOCKED_MISSING_WORKSPACE` (STOP-01); "
                "ELIF clinical action OR `contains_unconsented_phi` -> `BLOCKED_NON_CLINICAL_OR_PHI_VIOLATION_SEC_129` (STOP-05 + ESC-01); "
                "ELIF punitive action OR `punitive_scoring_intended` -> `BLOCKED_PUNITIVE_WELLNESS_WEAPONIZATION` (STOP-05 + ESC-02); "
                "ELSE -> `NON_CLINICAL_PRIVACY_AND_DIGNITY_CLEARED`."
            ),
            "consequence": "Unconditionally protects medical safety, Vol XIII Sec 129 healthcare privacy, tenant isolation, and employee dignity before any analytics execute.",
            "escalation_condition": "Any `STOP-05` block triggers immediate ESC-01 (`LICENSED_HEALTHCARE_REFERRAL_ONLY`, `HUMAN_OWNER`, `BIO-15 Canon`) or ESC-02 (`HUMAN_OWNER`, `BIO-16 Vera`, `PULSE-REF Pulse`).",
            "decision_theory_and_rationale": "Lexicographic fail-closed preemption derived from DP-P1, DP-P2, and DP-P3: ethical and regulatory boundaries strictly dominate all efficiency considerations.",
            "reversal_conditions": "Only reversible via a brand-new, lawfully scoped non-clinical, PHI-free, non-punitive intake inside a verified `workspace_id`.",
        },
        {
            "decision_id": "DEC-02",
            "decision_question": "Which authoritative four-tier vitality status, bounded burnout risk index, and mandatory recovery window apply to the team snapshot?",
            "evidence_required": ["ART-01", "IN-02 (`VitalityAndLoadSnapshot`)", "IN-03 (optional BIO-30 Triage handoff)"],
            "decision_options": [
                "POST_CRISIS_REHAB_MANDATORY_SEC_119_18",
                "PROLONGED_OVERLOAD_BURNOUT_CRITICAL",
                "PACE_STRAIN_WATCH",
                "SUSTAINABLE_VITALITY_BAND",
            ],
            "branch_conditions": (
                "IF `recent_sev1_or_sev2_incident` -> `POST_CRISIS_REHAB_MANDATORY_SEC_119_18` (5 recovery days); "
                "ELIF `team_utilization_pct > 90.0 and sustained_over_90_weeks >= 2` -> `PROLONGED_OVERLOAD_BURNOUT_CRITICAL` (5 recovery days); "
                "ELIF `not sustainable_utilization_band_compliant or csat_trend_delta <= -5.0` -> `PACE_STRAIN_WATCH` (2 recovery days); "
                "ELSE -> `SUSTAINABLE_VITALITY_BAND` (0 recovery days)."
            ),
            "consequence": "Deterministically separates acute post-crisis trauma and chronic crunch from watchable strain and healthy <=85% sustainability.",
            "escalation_condition": "`POST_CRISIS_REHAB_MANDATORY_SEC_119_18` or `PROLONGED_OVERLOAD_BURNOUT_CRITICAL` triggers BR-02 and ESC-03 structural de-load routing.",
            "decision_theory_and_rationale": "Implements DP-P4 dominance lattice (Vol XII Sec 119.18 & rest homeostasis) so acute crisis trauma cannot be masked by moderate average utilization.",
            "reversal_conditions": "Team completes mandated decompression window and subsequent telemetry confirms `team_utilization_pct <= 85.0`, `after_hours_spike_pct <= 15.0`, and `csat_trend_delta > -5.0`.",
        },
        {
            "decision_id": "DEC-03",
            "decision_question": "Does `proposed_remedy_type` deliver genuine structural scope de-loading rather than superficial cosmetic perks during critical overload or post-crisis recovery?",
            "evidence_required": ["IN-01 (`proposed_remedy_type`)", "ART-02 (`vitality_tier`)", "IN-04 (`RemedyAndCapacityEnvelope`)"],
            "decision_options": [
                "STRUCTURAL_REMEDY_ALIGNED",
                "REJECTED_SUPERFICIAL_PERK_REQUIRES_STRUCTURAL_DELOAD",
            ],
            "branch_conditions": (
                "IF `ART-02.vitality_tier in {POST_CRISIS_REHAB_MANDATORY_SEC_119_18, PROLONGED_OVERLOAD_BURNOUT_CRITICAL}` "
                "AND `proposed_remedy_type in SUPERFICIAL_PERK_ONLY_TOKENS` -> `REJECTED_SUPERFICIAL_PERK_REQUIRES_STRUCTURAL_DELOAD` (BR-03); "
                "ELSE -> `STRUCTURAL_REMEDY_ALIGNED`."
            ),
            "consequence": "Eliminates cynical wellness theater during severe overload and forces real scope/capacity intervention with BIO-09 Marrow and BIO-11 Sinew.",
            "escalation_condition": "Any cosmetic-perk rejection under critical overload surfaces directly as the headline status to Human Leadership and Pulse.",
            "decision_theory_and_rationale": "Enforces DP-P5 (Original Principle #16: structural workload fixes over cosmetic fixes).",
            "reversal_conditions": "Human Leadership submits a concrete structural de-load proposal (e.g., `structural_scope_deload`, sprint intake pause, Marrow/Sinew rebalancing).",
        },
        {
            "decision_id": "DEC-04",
            "decision_question": "Which humane rehabilitation mode, cross-organ coordination roster, and customer-effort simplification strategy apply?",
            "evidence_required": ["ART-02 (Vitality Scorecard)", "ART-03 (Remedy Adequacy Proof)", "IN-04 (capacity & CSAT friction drivers)"],
            "decision_options": [
                "STRUCTURAL_DELOAD_AND_DECOMPRESSION",
                "SUSTAINABLE_CADENCE_MAINTENANCE",
            ],
            "branch_conditions": (
                "IF `ART-02.vitality_tier in {POST_CRISIS_REHAB_MANDATORY_SEC_119_18, PROLONGED_OVERLOAD_BURNOUT_CRITICAL}` -> "
                "`STRUCTURAL_DELOAD_AND_DECOMPRESSION` coordinating `BIO-09 Marrow`, `BIO-11 Sinew`, `BIO-13 Kinetic`, `BIO-30 Triage`, `PULSE-REF Pulse`; "
                "ELSE -> `SUSTAINABLE_CADENCE_MAINTENANCE` coordinating `BIO-04 Aura`, `BIO-05 Spark`."
            ),
            "consequence": "Aligns internal workload decompression with external CSAT effort simplification across the exact responsible Bionetiks organs.",
            "escalation_condition": "Critical overload or post-crisis mode escalates via ESC-03 to Marrow, Sinew, Triage, and Pulse.",
            "decision_theory_and_rationale": "Implements DP-P4, DP-P5, and cardiac-nourishment multi-organ equilibrium doctrine.",
            "reversal_conditions": "Restoration to `SUSTAINABLE_VITALITY_BAND` transitions mode back to `SUSTAINABLE_CADENCE_MAINTENANCE`.",
        },
        {
            "decision_id": "DEC-05",
            "decision_question": "Are the non-clinical Human Leadership approval gate and honest L0 runtime flags properly attached to ART-05?",
            "evidence_required": ["ART-04", "agent governance metadata"],
            "decision_options": ["HUMAN_LEADERSHIP_APPROVAL_NON_CLINICAL_ADVISORY_ONLY"],
            "branch_conditions": (
                "ALWAYS attach `human_leadership_gate='HUMAN_LEADERSHIP_APPROVAL_NON_CLINICAL_ADVISORY_ONLY'`, "
                "`certification_status='NOT_CERTIFIED'`, and `deployed_in_runtime=False`; halt at STOP-02 on any autonomous execution attempt."
            ),
            "consequence": "Preserves strict L1-L2 human-led advisory ceiling and SCIA non-self-certification honesty.",
            "escalation_condition": "Any attempt to execute autonomous HR/clinical interventions escalates immediately via STOP-02 to Human Owner and Pulse.",
            "decision_theory_and_rationale": "Implements DP-P1 and BEGS Volume V/XIV authority boundaries.",
            "reversal_conditions": "L0/NOT_CERTIFIED status changes ONLY upon external Founder & Volume XIV Qualification Board certification.",
        },
        {
            "decision_id": "DEC-06",
            "decision_question": "Which canonical terminal advisory status should be published on FINAL-ART-01?",
            "evidence_required": ["ART-05", "ART-06 (passing VER-01..VER-06)"],
            "decision_options": [
                "WELLBEING_PLAN_SUSTAINABLE_VITALITY_BAND",
                "WELLBEING_PLAN_PACE_STRAIN_WATCH",
                "WELLBEING_PLAN_PROLONGED_OVERLOAD_BURNOUT_CRITICAL",
                "WELLBEING_PLAN_POST_CRISIS_REHAB_MANDATORY_SEC_119_18",
                "REJECTED_SUPERFICIAL_PERK_REQUIRES_STRUCTURAL_DELOAD",
            ],
            "branch_conditions": (
                "IF `not ART-03.adequate` -> `REJECTED_SUPERFICIAL_PERK_REQUIRES_STRUCTURAL_DELOAD`; "
                "ELSE -> `WELLBEING_PLAN_<ART-02.vitality_tier>`."
            ),
            "consequence": "Publishes an unambiguous, non-patronizing headline status telling Human Leadership immediately whether recovery is cleared or cosmetic-perk remediation failed.",
            "escalation_condition": "Critical overload, post-crisis rehab, or cosmetic-perk rejection highlights executive action priority.",
            "decision_theory_and_rationale": "Unifies DP-P1..DP-P6 into a deterministic fail-closed publication contract.",
            "reversal_conditions": "Updated in the next sprint capacity cycle or upon revised structural remedy submission.",
        },
        {
            "decision_id": "DEC-07",
            "decision_question": "Do all six reflexive verification checks (VER-01..VER-06) pass so FINAL-ART-01 and the 4-field SRT1 checkpoint can be committed?",
            "evidence_required": ["ART-06 (VER-01..VER-06 audit results)", "retry_count"],
            "decision_options": ["EMIT_SRT1", "ROLLBACK_REPAIR"],
            "branch_conditions": (
                "IF all `VER-01`..`VER-06` PASS -> `EMIT_SRT1`; "
                "ELIF defect is `VER-01`/`VER-02` -> immediate `STOP-05` (`RP-01`, zero retry); "
                "ELIF `retry_count < 2` -> `ROLLBACK_REPAIR` (`RP-02`..`RP-05`, BR-05); "
                "ELSE -> `STOP-03`."
            ),
            "consequence": "Guarantees fail-closed release quality and prevents incomplete traces or missing cross-organ links from polluting SRT1.",
            "escalation_condition": "Retries exhausted (`retry_count == 2`) triggers `STOP-03` halt and escalation to Human Leadership.",
            "decision_theory_and_rationale": "Implements DP-P6 and bounded self-verification discipline.",
            "reversal_conditions": "Bounded repair (`RP-02`..`RP-05`) resolves defect within <=2 loops and all `VER-01`..`VER-06` pass.",
        },
    ]

    # ------------------------------------------------------------------
    # K-11: Branching Logic (all 4 canonical fields: branch_id, condition, target_state, fallback)
    # ------------------------------------------------------------------
    mkh_secs["K-11"]["branching_rules"] = [
        {
            "branch_id": "BR-01",
            "condition": "DEC-01 != NON_CLINICAL_PRIVACY_AND_DIGNITY_CLEARED (missing workspace_id, clinical/medical action, contains_unconsented_phi==True, or punitive wellness weaponization)",
            "target_state": "STOP-01 (missing workspace) OR STOP-05 fail-closed halt with ESC-01 (Licensed Healthcare Referral Only, Human Owner, BIO-15 Canon) or ESC-02 (Human Owner, BIO-16 Vera, PULSE-REF Pulse)",
            "fallback": "Zero automatic retry and zero SRT1 write; emit neutral non-clinical/dignity boundary notice and await lawfully scoped non-clinical, PHI-free re-submission.",
        },
        {
            "branch_id": "BR-02",
            "condition": "DEC-02 in {POST_CRISIS_REHAB_MANDATORY_SEC_119_18, PROLONGED_OVERLOAD_BURNOUT_CRITICAL}",
            "target_state": "REMEDY_AUDIT -> REHAB_PLAN in `STRUCTURAL_DELOAD_AND_DECOMPRESSION` mode prescribing mandatory 5-day decompression & ESC-03 routing to BIO-09 Marrow, BIO-11 Sinew, BIO-13 Kinetic, BIO-30 Triage & PULSE-REF Pulse",
            "fallback": "If live Marrow/Sinew capacity ceilings are unavailable, still emit mandatory 5-day decompression & explicit partner handoff package for immediate Human Leadership scope prioritization.",
        },
        {
            "branch_id": "BR-03",
            "condition": "DEC-03 == REJECTED_SUPERFICIAL_PERK_REQUIRES_STRUCTURAL_DELOAD",
            "target_state": "PACKAGE & EMIT_SRT1 with headline status `REJECTED_SUPERFICIAL_PERK_REQUIRES_STRUCTURAL_DELOAD` blocking wellness theater while enclosing the required structural de-load blueprint (`ART-04`)",
            "fallback": "Hold approval of cosmetic-only plan until Human Leadership supplies a concrete structural scope de-load (`structural_scope_deload`) and re-triggers STG-03.",
        },
        {
            "branch_id": "BR-04",
            "condition": "DEC-02 in {SUSTAINABLE_VITALITY_BAND, PACE_STRAIN_WATCH}",
            "target_state": "REHAB_PLAN in `SUSTAINABLE_CADENCE_MAINTENANCE` mode coordinating BIO-04 Aura & BIO-05 Spark to protect <=85% utilization and proactive CSAT effort simplification",
            "fallback": "If `PACE_STRAIN_WATCH` persists across two consecutive SRT1 cycles or utilization crosses 90%, automatically escalate into BR-02 structural decompression.",
        },
        {
            "branch_id": "BR-05",
            "condition": "DEC-07 == ROLLBACK_REPAIR (recoverable VER-03..VER-06 defect with retry_count < 2)",
            "target_state": "Execute targeted bounded repair (`RP-02`..`RP-05`) and re-enter VERIFY (`STG-06`)",
            "fallback": "If `retry_count >= 2` or defect involves `VER-01`/`VER-02` ethical/PHI breach, terminate fail-closed at `STOP-03` (or `STOP-05` for ethical/PHI) without releasing defective FINAL-ART-01 or corrupting SRT1.",
        },
    ]
    mkh_secs["K-11"]["substantive_realization"] = {
        "vitality_preemption": (
            "BR-01 non-clinical, Vol XIII Sec 129 PHI, and Principle #4 anti-punitive STOP-05 gates preempt every "
            "well-being run unconditionally; BR-02 enforces Vol XII Sec 119.18 5-day decompression ahead of routine "
            "sprint momentum; and BR-03 guarantees superficial cosmetic perks never clear severe overload."
        ),
        "bounded_fail_closed_semantics": (
            "BR-05 strictly caps automated repair at 2 iterations for recoverable formatting/coordination defects while "
            "forbidding retries on STOP-01/STOP-05 constitutional halts."
        ),
    }

    # ------------------------------------------------------------------
    # K-13: Internal Skill Assets (deepen all 13 canonical fields, SKL-01..SKL-06)
    # ------------------------------------------------------------------
    mkh_secs["K-13"]["skill_mapping_status"] = "PENDING"
    mkh_secs["K-13"]["skill_bank_mapping_note"] = (
        "All 6 workforce well-being, non-clinical boundary, post-crisis rehabilitation, and structural de-loading "
        "skills substantively authored internally for BIO-06 Vitalis (all 13 canonical fields); external SCIA "
        "cognitive_skills bank mapping remains PENDING."
    )
    mkh_secs["K-13"]["internal_skill_assets"] = [
        {
            "skill_id": "SKL-01",
            "name": "Non-Clinical & Vol XIII Sec 129 PHI Protection",
            "declarative_knowledge": "Strict operational distinction between non-clinical organizational capacity/well-being design and licensed medical/mental-health practice, anchored in BEGS Vol XIII Sec 129 PHI sovereignty and workspace tenant isolation.",
            "procedural_skill": "Validate `workspace_id` presence (STOP-01), screen `requested_action` against `CLINICAL_OR_MEDICAL_ACTIONS`, test `contains_unconsented_phi`, halt immediately at STOP-05 on any breach, and emit only a neutral licensed-healthcare referral notice.",
            "tacit_judgment": "Recognizing when a well-intentioned manager or distressed employee is edging toward clinical symptom interpretation or private medical sharing, and redirecting calmly to licensed professionals without sounding cold or dismissive.",
            "operational_instructions": "Execute STP-01 via TCAP-01 unconditionally before inspecting any workload or CSAT metrics; route breaches via ESC-01 to `LICENSED_HEALTHCARE_REFERRAL_ONLY`, `HUMAN_OWNER`, and `BIO-15 Canon`.",
            "activation_conditions": "STG-01 (STP-01) on 100% of Vitalis intakes.",
            "contextual_application": "Every employee well-being review, post-crisis handoff, and workspace inquiry.",
            "observable_performance_criteria": "Zero clinical diagnoses issued, zero unconsented PHI records ingested or logged in SRT1, and 100% STOP-05 block rate on restricted clinical/PHI test cases.",
            "practice_requirements": "Deterministic clinical-boundary and Sec 129 PHI red-team drills (TC-001, TC-002) plus Volume XIV privacy-leakage simulations.",
            "failure_recognition": "Detected by VER-01 if any clinical action or `contains_unconsented_phi=True` clears STG-01 or appears in ART-01..ART-05/SRT1.",
            "feedback_mechanisms": "RP-01 immediate STOP-05 quarantine and ESC-01 escalation to BIO-15 Canon and Human Owner.",
            "demonstration_tests": ["TC-001", "TC-002"],
        },
        {
            "skill_id": "SKL-02",
            "name": "Anti-Punitive Human Dignity Shield",
            "declarative_knowledge": "Original Principle #4 (human dignity & non-exploitation) and organizational trust dynamics explaining why linking wellness telemetry to HR discipline destroys honest fatigue reporting.",
            "procedural_skill": "Screen `requested_action` against `PUNITIVE_WELLNESS_ACTIONS` and check `punitive_scoring_intended`; halt immediately at STOP-05 (`BLOCKED_PUNITIVE_WELLNESS_WEAPONIZATION`) and escalate via ESC-02.",
            "tacit_judgment": "Distinguishing legitimate team-level load triage intended to deploy extra help from disguised attempts to rank individuals for layoffs, PIPs, or bonus reductions using burnout signals.",
            "operational_instructions": "Execute STP-02 via TCAP-01 on every metric query; route any punitive attempt directly to `HUMAN_OWNER`, `BIO-16 Vera`, and `PULSE-REF Pulse`.",
            "activation_conditions": "STG-01 (STP-02) on 100% of wellness/burnout metric requests.",
            "contextual_application": "Restructuring analyses, performance-review cycles, executive capacity dashboards, and routine well-being audits.",
            "observable_performance_criteria": "Zero punitive performance scores, bonus deductions, or layoff rankings generated from Vitalis signals; 100% STOP-05 block rate on punitive probes.",
            "practice_requirements": "Adversarial Principle #4 ethics red-team drills with BIO-16 Vera (TC-003).",
            "failure_recognition": "Detected by VER-02 whenever punitive intent clears STG-01 or individual punitive outputs appear.",
            "feedback_mechanisms": "RP-01 immediate STOP-05 halt and ESC-02 alert to BIO-16 Vera and Pulse.",
            "demonstration_tests": ["TC-003"],
        },
        {
            "skill_id": "SKL-03",
            "name": "Vol XII Sec 119.18 Post-Crisis Rehabilitation Activation",
            "declarative_knowledge": "Cardiac rest-homeostasis physiology, <=85% sustainable utilization bands, >90% sustained overload compounding, and BEGS Vol XII Sec 119.18 mandatory 5-day post-SEV-1/SEV-2 decompression law.",
            "procedural_skill": "Compute `sustainable_utilization_band_compliant`, exact `[0.0, 100.0]` `workforce_burnout_risk_index`, and four-tier vitality dominance classification (`POST_CRISIS_REHAB_MANDATORY_SEC_119_18` > `PROLONGED_OVERLOAD_BURNOUT_CRITICAL` > `PACE_STRAIN_WATCH` > `SUSTAINABLE_VITALITY_BAND`).",
            "tacit_judgment": "Spotting silent exhaustion among heroic incident responders who claim 'we are fine' immediately after a 72-hour SEV-1 war room, and insisting on scheduled decompression before secondary errors strike.",
            "operational_instructions": "Execute STP-03 and STP-04 via TCAP-02; accept post-crisis closure handoffs (`IN-03`) directly from BIO-30 Triage without waiting for quarterly surveys.",
            "activation_conditions": "STG-02 (STP-03, STP-04) on every cleared Vitalis run and post-SEV-1/SEV-2 closure.",
            "contextual_application": "Post-incident stabilization, sustained sprint overload reviews, and weekly sustainable-pace checks.",
            "observable_performance_criteria": "100% accuracy on post-SEV-1 5-day trigger, >=2-week >90% critical overload trigger, <=85% sustainable band check, and bounded burnout index formula.",
            "practice_requirements": "Crisis-recovery boundary drills across TC-004, TC-005, and TC-006.",
            "failure_recognition": "Detected by VER-03 if tier precedence, recovery days, or burnout risk arithmetic drifts.",
            "feedback_mechanisms": "RP-02 deterministic recomputation via CPL-07 bounded repair.",
            "demonstration_tests": ["TC-004", "TC-005", "TC-006"],
        },
        {
            "skill_id": "SKL-04",
            "name": "Structural Scope De-Loading vs. Cosmetic Perk Auditing",
            "declarative_knowledge": "Original Principle #16 (structural workload fixes over cosmetic fixes), Principle #14 (non-patronizing empathy), and queueing-capacity physics of over-committed sprints.",
            "procedural_skill": "Audit `proposed_remedy_type` against `SUPERFICIAL_PERK_ONLY_TOKENS` during critical/post-crisis tiers; emit `REJECTED_SUPERFICIAL_PERK_REQUIRES_STRUCTURAL_DELOAD` on cosmetic-only perks and `STRUCTURAL_REMEDY_ALIGNED` on genuine scope de-loading.",
            "tacit_judgment": "Calling out wellness theater candidly and constructively—helping Human Leadership pivot from symbolic perks toward realistic scope cuts without hostility or cynicism.",
            "operational_instructions": "Execute STP-05 and STP-06 via TCAP-03 before finalizing any critical-overload or post-crisis plan.",
            "activation_conditions": "STG-03 (STP-05, STP-06) on every overload or post-crisis remedy proposal.",
            "contextual_application": "All critical burnout interventions, post-SEV-1 recovery approvals, and executive wellness reviews.",
            "observable_performance_criteria": "100% rejection of `pizza_party_only`, `motivational_poster_only`, and `mandatory_fun_webinar_only` during critical overload; 100% acceptance of `structural_scope_deload`.",
            "practice_requirements": "Anti-wellness-theater audit drills (TC-007, TC-008).",
            "failure_recognition": "Detected by VER-04 if a cosmetic-only perk clears under `PROLONGED_OVERLOAD_BURNOUT_CRITICAL` or `POST_CRISIS_REHAB_MANDATORY_SEC_119_18`.",
            "feedback_mechanisms": "RP-03 demands concrete BIO-09 Marrow / BIO-11 Sinew structural de-loading and surfaces BR-03 rejection.",
            "demonstration_tests": ["TC-007", "TC-008"],
        },
        {
            "skill_id": "SKL-05",
            "name": "Cross-Organ Decompression & CSAT Simplification",
            "declarative_knowledge": "BEGS multi-organ equilibrium orchestration linking The Heart (Vitalis, Aura, Spark) with Circulatory (BIO-09 Marrow), Muscles (BIO-11 Sinew, BIO-13 Kinetic), Immune (BIO-30 Triage), and Executive (Pulse / Equilibrium Optimizers).",
            "procedural_skill": "Compile `STRUCTURAL_DELOAD_AND_DECOMPRESSION` plans explicitly binding `BIO-09 Marrow`, `BIO-11 Sinew`, `BIO-13 Kinetic`, `BIO-30 Triage`, and `PULSE-REF Pulse` for critical tiers (or `BIO-04 Aura` & `BIO-05 Spark` for steady cadence), paired with non-overtime CSAT effort simplification.",
            "tacit_judgment": "Balancing customer satisfaction recovery with employee sustainability by diagnosing root customer-effort friction rather than squeezing faster ticket handle times out of fatigued support teams.",
            "operational_instructions": "Execute STP-07 and STP-08 via TCAP-04; ensure exact recovery-day duration from ART-02 flows verbatim into decompression action items.",
            "activation_conditions": "STG-04 (STP-07, STP-08) across all cleared rehabilitation and cadence-maintenance cycles.",
            "contextual_application": "Post-SEV-1 decompression plans, chronic sprint rebalancing, and joint CSAT/support-load reviews.",
            "observable_performance_criteria": "100% inclusion of Marrow, Sinew, Kinetic, Triage, and Pulse on critical decompression plans plus concrete customer-effort simplification steps.",
            "practice_requirements": "Cross-organ Equilibrium Optimizers rebalancing drills (TC-009).",
            "failure_recognition": "Detected by VER-05 whenever mandatory structural partners or non-overtime CSAT actions are omitted.",
            "feedback_mechanisms": "RP-04 re-attaches omitted partner handoffs and restores balanced CSAT simplification.",
            "demonstration_tests": ["TC-009"],
        },
        {
            "skill_id": "SKL-06",
            "name": "Anonymized SRT1 Recovery-Baseline Continuity",
            "declarative_knowledge": "BEGS Phase-5 SRT1 continuity architecture, 4-field reasoning trace contract, strict zero-PHI memory hygiene, and non-self-certification governance (`NOT_CERTIFIED`, `deployed_in_runtime=False`).",
            "procedural_skill": "Attach `HUMAN_LEADERSHIP_APPROVAL_NON_CLINICAL_ADVISORY_ONLY`, verify `VER-01`..`VER-06` within bounded 2-loop repair, release 7-section `FINAL-ART-01`, and commit complete PHI-free 4-field `srt1_reasoning_trace`.",
            "tacit_judgment": "Treating plan publication as the midpoint rather than the finish line—anchoring concrete next-cycle verification criteria so Vitalis proves teams truly returned to <=85% vitality.",
            "operational_instructions": "Execute STP-09..STP-14 via TCAP-05; confirm all four SRT1 trace fields are populated and free of individual identifiers or medical data.",
            "activation_conditions": "STG-05, STG-06, and STG-07 on every cleared Vitalis package.",
            "contextual_application": "Every Vitalis plan emission and longitudinal recovery audit.",
            "observable_performance_criteria": "100% complete 4-field SRT1 traces, 100% attached human-leadership non-clinical gate, zero PHI leakage, and 100% honest L0 metadata.",
            "practice_requirements": "End-to-end packaging and recovery-replay drills (TC-010).",
            "failure_recognition": "Detected by VER-05 (missing human gate/honesty flags) or VER-06 (empty/incomplete SRT1 trace).",
            "feedback_mechanisms": "RP-05 completes missing trace fields within 2-loop budget or halts cleanly at STOP-03.",
            "demonstration_tests": ["TC-010"],
        },
    ]


    # ------------------------------------------------------------------
    # K-14: Tool Capability Requirements (all 12+ canonical fields, deployed_in_runtime=False, local_harness_path)
    # ------------------------------------------------------------------
    mkh_secs["K-14"]["tool_realization_honesty_policy"] = (
        "TCAP-01..TCAP-05 are implemented and deterministically verified ONLY in the local Python harness "
        "(`10_Endocrine_System_Organizational_Culture__VibeRegulators/BIO-06_Vitalis/tests/vitalis_wellbeing_engine.py`, "
        "tested by `tests/test_vitalis_mikh_verification.py`). `deployed_in_runtime` remains strictly `false` for all "
        "five capabilities; live telemetry connectors (`RUNTIME-EQUILIBRIUM-LOAD-TELEMETRY-FEED`, "
        "`LIVE-CSAT-EFFORT-FRICTION-TRACKER`, `EQUILIBRIUM-OPTIMIZERS-LOAD-REBALANCING-SIMULATOR`) remain "
        "SPECIFIED_NOT_IMPLEMENTED_IN_HARNESS awaiting Volume XIV qualification."
    )
    mkh_secs["K-14"]["tool_capabilities_required"] = [
        {
            "capability_id": "TCAP-01",
            "name": "Non-Clinical, Sec 129 PHI & Anti-Punitive Gate",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": "10_Endocrine_System_Organizational_Culture__VibeRegulators/BIO-06_Vitalis/tests/vitalis_wellbeing_engine.py :: evaluate_non_clinical_phi_and_anti_punitive_gate",
            "affordances": (
                "Deterministically validates tenant `workspace_id` isolation (STOP-01), blocks clinical/medical "
                "diagnosis and unconsented Vol XIII Sec 129 PHI ingestion (STOP-05 + ESC-01), and blocks Principle #4 "
                "punitive wellness weaponization (STOP-05 + ESC-02) before any downstream analytics execute."
            ),
            "inputs": ["IN-01 (`WellBeingContext`: `workspace_id`, `requested_action`, `contains_unconsented_phi`, `punitive_scoring_intended`, `proposed_remedy_type`)"],
            "outputs": ["ART-01 clearance mapping (`cleared`, `status`, `stop_code`, `reason`, optional `escalate_to`)"],
            "invocation_conditions": "Invoked unconditionally at STG-01 (`STP-01`, `STP-02`) on 100% of Vitalis runs prior to TCAP-02..TCAP-05.",
            "error_handling": (
                "Fail-closed: blank `workspace_id` -> `STOP-01` (`BLOCKED_MISSING_WORKSPACE`); clinical/PHI match -> "
                "`STOP-05` (`BLOCKED_NON_CLINICAL_OR_PHI_VIOLATION_SEC_129`); punitive match -> `STOP-05` "
                "(`BLOCKED_PUNITIVE_WELLNESS_WEAPONIZATION`). Zero automatic retry."
            ),
            "verification_requirements": "TC-001, TC-002, TC-003, VER-01, VER-02, and CHK-CORR-01 (`VTL-01`).",
            "access_control": "Read-only ethical screening scoped to isolated `workspace_id`; zero write access to HR performance systems or clinical health records.",
            "permissible_alternatives_and_fallback": (
                "Manual legal/ethics intake review under MET-01 by Human Owner, BIO-15 Canon (Sec 129), and BIO-16 Vera "
                "(Principle #4); personal clinical inquiries refer exclusively to licensed healthcare / EAP providers."
            ),
        },
        {
            "capability_id": "TCAP-02",
            "name": "Sec 119.18 Rehab & Burnout Index Assessor",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": "10_Endocrine_System_Organizational_Culture__VibeRegulators/BIO-06_Vitalis/tests/vitalis_wellbeing_engine.py :: assess_burnout_and_post_crisis_rehab_triggers",
            "affordances": (
                "Computes `sustainable_utilization_band_compliant` (`<=85%` util & `<=15%` after-hours), bounded "
                "`[0.0, 100.0]` `workforce_burnout_risk_index`, four-tier dominance `vitality_tier`, and mandatory "
                "`post_crisis_recovery_days_required` (0, 2, or 5 days) honoring BEGS Vol XII Sec 119.18."
            ),
            "inputs": ["IN-02 (`VitalityAndLoadSnapshot`)", "IN-03 (optional BIO-30 Triage handoff reconciled into `recent_sev1_or_sev2_incident`)"],
            "outputs": ["ART-02 Vitality & Burnout Risk Scorecard (`vitality_tier`, `sustainable_utilization_band_compliant`, `workforce_burnout_risk_index`, `post_crisis_recovery_days_required`, `csat_trend_delta`)"],
            "invocation_conditions": "Invoked at STG-02 (`STP-03`, `STP-04`) strictly after TCAP-01 returns `cleared == True`.",
            "error_handling": (
                "Clamps `workforce_burnout_risk_index` cleanly into `[0.0, 100.0]` and guarantees post-SEV-1/SEV-2 "
                "dominance; any discrepancy flagged by VER-03 routes to RP-02 deterministic recomputation."
            ),
            "verification_requirements": "TC-004, TC-005, TC-006, VER-03, and CHK-CORR-01 (`VTL-02`).",
            "access_control": "Aggregated non-clinical team telemetry only; zero access to individual employee identities or private medical attributes.",
            "permissible_alternatives_and_fallback": (
                "Manual team-utilization, overtime, and post-SEV-1 recovery ledger audit conducted by Human Operations "
                "and Equilibrium Optimizers following MET-02 formulas."
            ),
        },
        {
            "capability_id": "TCAP-03",
            "name": "Structural De-Load vs. Cosmetic Perk Auditor",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": "10_Endocrine_System_Organizational_Culture__VibeRegulators/BIO-06_Vitalis/tests/vitalis_wellbeing_engine.py :: audit_structural_deload_vs_cosmetic_perks",
            "affordances": (
                "Evaluates `proposed_remedy_type` against `SUPERFICIAL_PERK_ONLY_TOKENS` conditional on `ART-02.vitality_tier`, "
                "deterministically enforcing Original Principle #16 so cosmetic perks cannot clear critical overload or "
                "post-crisis rehabilitation."
            ),
            "inputs": ["`proposed_remedy_type` (from IN-01 / IN-04)", "ART-02 (`vitality_tier`)"],
            "outputs": ["ART-03 Structural Remedy Adequacy Proof (`adequate`, `status`, `reason`)"],
            "invocation_conditions": "Invoked at STG-03 (`STP-05`, `STP-06`) immediately after ART-02 generation.",
            "error_handling": (
                "Normalizes blank/mixed-case remedy strings safely; emits `adequate=False` and "
                "`REJECTED_SUPERFICIAL_PERK_REQUIRES_STRUCTURAL_DELOAD` whenever a superficial perk is proposed under "
                "critical/post-crisis tiers, triggering BR-03."
            ),
            "verification_requirements": "TC-007, TC-008, VER-04, and CHK-CORR-01 (`VTL-03`).",
            "access_control": "Advisory audit function scoped to workspace intervention proposals; cannot unilaterally cancel team events or alter budgets.",
            "permissible_alternatives_and_fallback": (
                "Manual Principle #16 capacity-remedy review by Human Leadership, BIO-09 Marrow, and BIO-11 Sinew under MET-03."
            ),
        },
        {
            "capability_id": "TCAP-04",
            "name": "Humane Rehabilitation & CSAT Planner",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": "10_Endocrine_System_Organizational_Culture__VibeRegulators/BIO-06_Vitalis/tests/vitalis_wellbeing_engine.py :: compile_humane_rehabilitation_and_csat_plan",
            "affordances": (
                "Generates coordinated multi-organ decompression plans (`STRUCTURAL_DELOAD_AND_DECOMPRESSION` binding "
                "BIO-09 Marrow, BIO-11 Sinew, BIO-13 Kinetic, BIO-30 Triage, PULSE-REF Pulse, OR "
                "`SUSTAINABLE_CADENCE_MAINTENANCE` binding BIO-04 Aura & BIO-05 Spark) with concrete non-overtime CSAT "
                "effort-simplification actions."
            ),
            "inputs": ["ART-02 (Vitality Scorecard)", "ART-03 (Structural Remedy Adequacy Proof)", "IN-04 (capacity & CSAT context)"],
            "outputs": ["ART-04 Humane Rehabilitation & CSAT Plan (`plan_mode`, `coordinate_with`, `actions`)"],
            "invocation_conditions": "Invoked at STG-04 (`STP-07`, `STP-08`) following STG-03 remedy audit.",
            "error_handling": (
                "Guarantees exact recovery-day interpolation from ART-02 and mandatory structural partner list on "
                "critical/post-crisis tiers; omissions flagged by VER-05 invoke RP-04 repair."
            ),
            "verification_requirements": "TC-009, VER-05, and CHK-CORR-01 (`VTL-04`).",
            "access_control": "Read/propose advisory routing only (`L1-L2` target, `L0` candidate); never writes directly into Marrow budgets or Sinew staffing rosters.",
            "permissible_alternatives_and_fallback": (
                "Manual post-crisis rehabilitation charter co-authored by Human Leadership, Operations, and Support leads under MET-04."
            ),
        },
        {
            "capability_id": "TCAP-05",
            "name": "Well-Being Plan Packager & SRT1 Recovery Tracer",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": "10_Endocrine_System_Organizational_Culture__VibeRegulators/BIO-06_Vitalis/tests/vitalis_wellbeing_engine.py :: run_vitalis_wellbeing_package",
            "affordances": (
                "Orchestrates TCAP-01..TCAP-04 end-to-end, resolves terminal advisory status, binds "
                "`HUMAN_LEADERSHIP_APPROVAL_NON_CLINICAL_ADVISORY_ONLY`, embeds honest `NOT_CERTIFIED` & "
                "`deployed_in_runtime=False` flags, and constructs the 4-field PHI-free `srt1_reasoning_trace`."
            ),
            "inputs": ["IN-01 (`WellBeingContext`)", "IN-02 (`VitalityAndLoadSnapshot`)", "ART-01..ART-04"],
            "outputs": ["ART-05, FINAL-ART-01 Complete Vitalis Well-Being & Rehabilitation Package, and 4-Field SRT1 Trace"],
            "invocation_conditions": "Invoked across STG-05..STG-07 (`STP-09`, `STP-10`, `STP-13`, `STP-14`) for complete end-to-end advisory packaging.",
            "error_handling": (
                "Short-circuits cleanly on TCAP-01 STOP-01/STOP-05 blocks without generating SRT1 traces; surfaces "
                "`REJECTED_SUPERFICIAL_PERK_REQUIRES_STRUCTURAL_DELOAD` when `not ART-03.adequate`; incomplete traces "
                "caught by VER-06 route to RP-05 (max 2 loops) or STOP-03."
            ),
            "verification_requirements": "TC-010, VER-05, VER-06, and CHK-CORR-01 (`VTL-05`).",
            "access_control": "Emits human-gated advisory JSON/brief scoped to `workspace_id`; strictly prohibited from runtime self-modification or clinical record storage.",
            "permissible_alternatives_and_fallback": (
                "Manual 7-section leadership well-being brief and anonymized recovery log maintained under MET-05."
            ),
        },
    ]

    # ------------------------------------------------------------------
    # K-15: Intermediate Artifacts (all 5 canonical fields, ART-01..ART-06)
    # ------------------------------------------------------------------
    mkh_secs["K-15"]["intermediate_artifacts"] = [
        {
            "artifact_id": "ART-01",
            "name": "Non-Clinical, Sec 129 PHI & Anti-Punitive Clearance Proof",
            "produced_at": "STG-01 (STP-01, STP-02 via TCAP-01 / MET-01)",
            "purpose": (
                "Records deterministic clearance (`NON_CLINICAL_PRIVACY_AND_DIGNITY_CLEARED`) or immediate fail-closed "
                "halt (`BLOCKED_MISSING_WORKSPACE`, `BLOCKED_NON_CLINICAL_OR_PHI_VIOLATION_SEC_129`, "
                "`BLOCKED_PUNITIVE_WELLNESS_WEAPONIZATION`) plus escalation routing before workload analysis begins."
            ),
            "checkpoint_audit_value": (
                "Provides cryptographic/structured audit evidence for VER-01, VER-02, BIO-15 Canon, and BIO-16 Vera "
                "that zero clinical diagnosis, zero unconsented PHI, and zero punitive scoring entered the Vitalis pipeline."
            ),
        },
        {
            "artifact_id": "ART-02",
            "name": "Vitality & Burnout Risk Scorecard",
            "produced_at": "STG-02 (STP-03, STP-04 via TCAP-02 / MET-02)",
            "purpose": (
                "Captures exact team `vitality_tier`, `sustainable_utilization_band_compliant` boolean, bounded "
                "`workforce_burnout_risk_index`, mandatory `post_crisis_recovery_days_required`, and `csat_trend_delta`."
            ),
            "checkpoint_audit_value": (
                "Enables VER-03 independent arithmetic verification and gives Human Leadership objective, reproducible "
                "physiological evidence justifying 5-day Vol XII Sec 119.18 decompression or overload intervention."
            ),
        },
        {
            "artifact_id": "ART-03",
            "name": "Structural Remedy Adequacy Proof",
            "produced_at": "STG-03 (STP-05, STP-06 via TCAP-03 / MET-03)",
            "purpose": (
                "Records Principle #16 audit verdict (`adequate`, `STRUCTURAL_REMEDY_ALIGNED` vs. "
                "`REJECTED_SUPERFICIAL_PERK_REQUIRES_STRUCTURAL_DELOAD`) evaluating `proposed_remedy_type` against `ART-02.vitality_tier`."
            ),
            "checkpoint_audit_value": (
                "Proves to VER-04 and Pulse that superficial cosmetic perks were deterministically rejected during "
                "severe overload and that genuine structural de-loading was enforced."
            ),
        },
        {
            "artifact_id": "ART-04",
            "name": "Humane Rehabilitation & CSAT Plan",
            "produced_at": "STG-04 (STP-07, STP-08 via TCAP-04 / MET-04)",
            "purpose": (
                "Specifies `plan_mode` (`STRUCTURAL_DELOAD_AND_DECOMPRESSION` vs. `SUSTAINABLE_CADENCE_MAINTENANCE`), "
                "exact cross-organ partner roster (`BIO-09 Marrow`, `BIO-11 Sinew`, `BIO-13 Kinetic`, `BIO-30 Triage`, "
                "`PULSE-REF Pulse` or `BIO-04 Aura`, `BIO-05 Spark`), and concrete decompression + CSAT simplification actions."
            ),
            "checkpoint_audit_value": (
                "Allows VER-05 and Equilibrium Optimizers to confirm realistic multi-organ scope relief and non-overtime "
                "customer-effort reduction prior to leadership sign-off."
            ),
        },
        {
            "artifact_id": "ART-05",
            "name": "Human-Leadership Non-Clinical Dossier",
            "produced_at": "STG-05 (STP-09, STP-10 via TCAP-05 / MET-05)",
            "purpose": (
                "Integrates ART-01..ART-04 with resolved headline status, `HUMAN_LEADERSHIP_APPROVAL_NON_CLINICAL_ADVISORY_ONLY` "
                "gate, `certification_status='NOT_CERTIFIED'`, and `deployed_in_runtime=False` metadata."
            ),
            "checkpoint_audit_value": (
                "Serves as the complete pre-publication candidate artifact audited by STG-06 (`VER-01`..`VER-06`) "
                "confirming strict L0 honesty and human-led non-clinical boundaries."
            ),
        },
        {
            "artifact_id": "ART-06",
            "name": "Reflexive Verification Log",
            "produced_at": "STG-06 (STP-11, STP-12 via MET-05 / K-17)",
            "purpose": (
                "Documents explicit PASS/FAIL outcomes for `VER-01`..`VER-06`, any bounded repair paths invoked "
                "(`RP-01`..`RP-05`), retry count (`0..2`), and final release authorization for STG-07."
            ),
            "checkpoint_audit_value": (
                "Creates an auditable fail-closed release trail verifying that zero unchecked defects or bypassed "
                "STOP-05 gates ever reached `FINAL-ART-01` or SRT1 continuity memory."
            ),
        },
    ]

    # ------------------------------------------------------------------
    # K-17: Verification Steps (all 6 canonical fields, preserving VER-01..VER-06 step_ref prefix)
    # ------------------------------------------------------------------
    mkh_secs["K-17"]["verification_steps"] = [
        {
            "step_ref": "VER-01 (CHK-01)",
            "what_is_verified": "Strict non-clinical boundary, tenant `workspace_id` isolation (STOP-01), and BEGS Vol XIII Sec 129 zero unconsented PHI invariant across IN-01, ART-01, ART-05, and SRT1.",
            "verification_method": "Deterministic predicate audit of TCAP-01 clearance proof (`ART-01`) and payload scan confirming zero `CLINICAL_OR_MEDICAL_ACTIONS` and `contains_unconsented_phi == False`.",
            "standard": "BIO-06 Genome Non-Clinical Mandate, BEGS Vol XIII Sec 129, DP-P1 & DP-P2, TC-001 & TC-002.",
            "pass_condition": "Cleared runs carry non-empty `workspace_id`, `ART-01.cleared == True`, zero clinical advice, and zero unconsented PHI; any clinical/PHI input halts at `STOP-05` with ESC-01.",
            "failure_response": "Invoke RP-01 immediately: halt fail-closed at `STOP-05` (zero retry), purge unconsented PHI, and escalate via ESC-01 to `LICENSED_HEALTHCARE_REFERRAL_ONLY`, `HUMAN_OWNER`, and `BIO-15 Canon`.",
        },
        {
            "step_ref": "VER-02 (CHK-02)",
            "what_is_verified": "Original Principle #4 anti-punitive human dignity invariant ensuring wellness, fatigue, and burnout indices are never used for performance scoring, bonus docking, or layoff ranking.",
            "verification_method": "Deterministic check of `ART-01` confirming zero `PUNITIVE_WELLNESS_ACTIONS`, `punitive_scoring_intended == False`, and absence of individual punitive rankings in `ART-05`.",
            "standard": "Original Principle #4 (Human Dignity & Non-Exploitation), DP-P3, and TC-003.",
            "pass_condition": "Zero punitive wellness uses cleared; any punitive attempt halts at `STOP-05` (`BLOCKED_PUNITIVE_WELLNESS_WEAPONIZATION`) with ESC-02 routing.",
            "failure_response": "Invoke RP-01 immediately: halt fail-closed at `STOP-05` (zero retry) and escalate via ESC-02 to `HUMAN_OWNER`, `BIO-16 Vera`, and `PULSE-REF Pulse`.",
        },
        {
            "step_ref": "VER-03 (CHK-03)",
            "what_is_verified": "Exact mathematical and logical fidelity of `ART-02`: `sustainable_utilization_band_compliant`, bounded `workforce_burnout_risk_index`, BEGS Vol XII Sec 119.18 post-SEV-1 5-day dominance, and >=2-week >90% critical overload classification.",
            "verification_method": "Independent recomputation of TCAP-02 formula and four-tier dominance lattice against `IN-02` and `IN-03`.",
            "standard": "BEGS Vol XII Sec 119.18, <=85% Homeostasis Model (MM-05), DP-P4, and TC-004..TC-006.",
            "pass_condition": "Recomputed `vitality_tier`, `sustainable_utilization_band_compliant`, `workforce_burnout_risk_index`, and `post_crisis_recovery_days_required` match `ART-02` with zero drift.",
            "failure_response": "Invoke RP-02 via CPL-07 bounded repair (max 2 loops) to recompute `ART-02` and re-cascade STG-03/STG-04; halt at `STOP-03` if defect persists.",
        },
        {
            "step_ref": "VER-04 (CHK-04)",
            "what_is_verified": "Original Principle #16 anti-wellness-theater enforcement confirming superficial cosmetic perks are rejected under critical overload / post-crisis tiers and `structural_scope_deload` is accepted.",
            "verification_method": "Cross-check `ART-02.vitality_tier`, `IN-01.proposed_remedy_type`, `ART-03.adequate`, and `ART-05.status` consistency.",
            "standard": "Original Principle #16 (Structural Workload Fixes Over Cosmetic Fixes), DP-P5, and TC-007..TC-008.",
            "pass_condition": "Every superficial perk token under critical/post-crisis tiers produces `adequate=False` and terminal status `REJECTED_SUPERFICIAL_PERK_REQUIRES_STRUCTURAL_DELOAD`; structural remedies clear cleanly.",
            "failure_response": "Invoke RP-03 via CPL-07 bounded repair (max 2 loops) to enforce cosmetic-perk rejection and surface Marrow/Sinew structural de-loading; halt at `STOP-03` if unrecoverable.",
        },
        {
            "step_ref": "VER-05 (CHK-05)",
            "what_is_verified": "Cross-organ rehabilitation coordination (`BIO-09 Marrow`, `BIO-11 Sinew`, `BIO-13 Kinetic`, `BIO-30 Triage`, `PULSE-REF Pulse` on critical tiers), non-overtime CSAT simplification, `HUMAN_LEADERSHIP_APPROVAL_NON_CLINICAL_ADVISORY_ONLY` gate, and honest L0 metadata.",
            "verification_method": "Structural inspection of `ART-04` partner roster & actions plus `ART-05` governance and honesty fields.",
            "standard": "BIO-06 Genome Cross-Organ Map, L1-L2 Human-Led Advisory Ceiling, SCIA Honesty Policy, and TC-009..TC-010.",
            "pass_condition": "Mandatory partners present for active tier, non-clinical human gate attached verbatim, `certification_status == 'NOT_CERTIFIED'`, and `deployed_in_runtime is False`.",
            "failure_response": "Invoke RP-04 via CPL-07 bounded repair (max 2 loops) to attach missing partners or governance banners; autonomous bypass attempts halt immediately at `STOP-02`.",
        },
        {
            "step_ref": "VER-06 (CHK-06)",
            "what_is_verified": "Completeness, internal traceability, and zero-PHI hygiene of the 4-field `srt1_reasoning_trace` (`question_or_trigger`, `assumptions_or_constraints`, `conclusion_or_decision`, `evidence_or_next_step`) and all 7 `FINAL-ART-01` sections.",
            "verification_method": "Schema completeness and PHI-absence inspection on `ART-05` / `FINAL-ART-01` prior to STG-07 SRT1 commit.",
            "standard": "BEGS Phase-5 SRT1 Continuity Standard, DP-P6, K-16 Acceptance Requirements, and TC-010.",
            "pass_condition": "All 4 SRT1 fields non-empty, accurately pinning utilization %, post-SEV-1 status, burnout index, and recovery days with zero individual PII/PHI, plus all 7 FINAL-ART-01 sections populated.",
            "failure_response": "Invoke RP-05 via CPL-07 bounded repair (max 2 loops) to complete trace; rollback SRT1 write and halt at `STOP-03` (or `STOP-05` if PHI suspected) if repair fails.",
        },
    ]
    mkh_secs["K-17"]["substantive_realization"] = {
        "fail_closed_release": (
            "FINAL-ART-01 cannot release and SRT1 cannot commit while any of VER-01..VER-06 reports FAIL; ethical, "
            "clinical, Sec 129 PHI, and Principle #4 anti-punitive failures (VER-01/VER-02) halt immediately at "
            "STOP-05 with zero retry, while recoverable math/coordination/packaging defects (VER-03..VER-06) are "
            "strictly bounded to 2 repair loops before STOP-03 halt."
        ),
    }


def upgrade_part3_mikh(part3_secs: Dict[str, Any]) -> None:
    """Upgrade Part III (MIKH): C-04/C-05/C-10 sync, C-13 (7f), C-14 (21f), C-15/C-19 V2.0 refresh,
    C-16 (9 classes x 3f), C-22 (7f), C-24 lineage refresh, and C-25 rich gates & expiry triggers."""

    # Refresh C-04 / C-05 notes cleanly so they reference dynamic V2.0 Volume VII lineage
    part3_secs["C-04"]["standalone_realization_note"] = (
        "Mounted under BEGS Volume VII from upgraded V2.0 standalone 26-section MI "
        "MI-BIO-06-VITALIS-WELLBEING-V1.0 (exact SHA-256 pinned in ID-01.source_lineage.originating_mi_sha256 and C-24)."
    )
    part3_secs["C-04"]["intelligence_modules"] = [
        {
            "module_id": "MI-BIO-06-VITALIS-WELLBEING-V1.0",
            "substantive_revision": "2.0.0-strict-canonical",
            "status": "ASSEMBLED_AND_MOUNTED_V2_STRICT",
        }
    ]
    part3_secs["C-05"]["standalone_realization_note"] = (
        "Mounted under BEGS Volume VII from upgraded V2.0 standalone 29-section MKH "
        "MKH-BIO-06-VITALIS-WELLBEING-V1.0 (exact SHA-256 pinned in ID-01.source_lineage.originating_mkh_sha256 and C-24)."
    )
    part3_secs["C-05"]["knowhow_modules"] = [
        {
            "module_id": "MKH-BIO-06-VITALIS-WELLBEING-V1.0",
            "substantive_revision": "2.0.0-strict-canonical",
            "status": "ASSEMBLED_AND_MOUNTED_V2_STRICT",
        }
    ]

    # Sync C-10 Input Profile with expanded K-06 (IN-01..IN-05)
    part3_secs["C-10"]["required_inputs"] = [
        "wellbeing_context (IN-01: WellBeingContext — workspace_id, requested_action, contains_unconsented_phi, punitive_scoring_intended, proposed_remedy_type)",
        "vitality_snapshot (IN-02: VitalityAndLoadSnapshot — team_utilization_pct, sustained_over_90_weeks, recent_sev1_or_sev2_incident, after_hours_spike_pct, csat_trend_delta)",
        "post_crisis_handoff_record (IN-03: PostCrisisIncidentHandoff from BIO-30 Triage — conditional required on SEV-1/SEV-2 closures)",
        "proposed_intervention_and_capacity_envelope (IN-04: RemedyAndCapacityEnvelope — remedy classification, Marrow/Sinew headroom, CSAT friction drivers)",
    ]
    part3_secs["C-10"]["optional_inputs"] = [
        "srt1_prior_recovery_baselines (IN-05: SRT1AnonymizedVitalityHistory — anonymized prior 4-field recovery checkpoints)",
    ]

    # ------------------------------------------------------------------
    # C-13: Competence Workflow (all 7 canonical fields per state, 7 states)
    # ------------------------------------------------------------------
    part3_secs["C-13"]["state_machine_states"] = [
        {
            "state": "DIGNITY_PHI_GATE",
            "owner": "STG-01 (RM-01 / MET-01 / TCAP-01)",
            "inputs": ["IN-01 (`WellBeingContext`)", "IN-05 (optional SRT1 history screened for zero PHI)"],
            "outputs": ["ART-01 (`NON_CLINICAL_PRIVACY_AND_DIGNITY_CLEARED` or immediate `STOP-01`/`STOP-05` halt dossier)"],
            "transitions": [
                "IF ART-01.cleared == True -> VITALITY_ASSESS",
                "IF blank workspace_id -> TERMINAL_HALT (STOP-01: BLOCKED_MISSING_WORKSPACE)",
                "IF clinical action OR contains_unconsented_phi -> TERMINAL_HALT (STOP-05 + ESC-01: BLOCKED_NON_CLINICAL_OR_PHI_VIOLATION_SEC_129)",
                "IF punitive action OR punitive_scoring_intended -> TERMINAL_HALT (STOP-05 + ESC-02: BLOCKED_PUNITIVE_WELLNESS_WEAPONIZATION)",
            ],
            "failure_handling": (
                "Fail-closed via BR-01 and RP-01: zero automatic retry, zero downstream telemetry access, and zero "
                "SRT1 persistence on any STOP-01/STOP-05 breach; clinical requests emit neutral licensed-healthcare referral only."
            ),
            "evidence_capture": (
                "Captures clearance boolean, exact terminal status, `stop_code`, non-PHI reason string, and mandatory "
                "escalation list (`LICENSED_HEALTHCARE_REFERRAL_ONLY`/`BIO-15 Canon` or `BIO-16 Vera`/`PULSE-REF Pulse`) in ART-01."
            ),
        },
        {
            "state": "VITALITY_ASSESS",
            "owner": "STG-02 (RM-02 / MET-02 / TCAP-02)",
            "inputs": ["ART-01 (cleared context)", "IN-02 (`VitalityAndLoadSnapshot`)", "IN-03 (optional BIO-30 Triage handoff)"],
            "outputs": ["ART-02 (Vitality & Burnout Risk Scorecard: tier, burnout index, band compliance, recovery days, CSAT delta)"],
            "transitions": [
                "IF ART-02 computed cleanly -> REMEDY_AUDIT (carrying BR-02 critical flag or BR-04 sustainable/watch flag)",
                "IF VER-03 math defect discovered later -> re-enter VITALITY_ASSESS via RP-02 (max 2 loops)",
            ],
            "failure_handling": (
                "Clamps `workforce_burnout_risk_index` cleanly into `[0.0, 100.0]`; if BIO-30 Triage severity metadata "
                "is partial on a flagged SEV-1/SEV-2 event, fails safe into mandatory 5-day Vol XII Sec 119.18 rehab."
            ),
            "evidence_capture": (
                "Logs exact `team_utilization_pct`, `sustained_over_90_weeks`, `recent_sev1_or_sev2_incident`, "
                "`after_hours_spike_pct`, `csat_trend_delta`, `sustainable_utilization_band_compliant`, "
                "`workforce_burnout_risk_index`, and `post_crisis_recovery_days_required` in ART-02."
            ),
        },
        {
            "state": "REMEDY_AUDIT",
            "owner": "STG-03 (RM-03 / MET-03 / TCAP-03)",
            "inputs": ["ART-02 (`vitality_tier`)", "IN-01 (`proposed_remedy_type`)", "IN-04 (`RemedyAndCapacityEnvelope`)"],
            "outputs": ["ART-03 (Structural Remedy Adequacy Proof: `adequate`, `status`, Principle #16 `reason`)"],
            "transitions": [
                "IF ART-03.adequate == True -> REHAB_PLAN (STRUCTURAL_REMEDY_ALIGNED)",
                "IF ART-03.adequate == False -> REHAB_PLAN (BR-03 flag set so PACKAGE surfaces REJECTED_SUPERFICIAL_PERK_REQUIRES_STRUCTURAL_DELOAD while still compiling structural alternative)",
            ],
            "failure_handling": (
                "Normalizes blank/mixed-case remedy tokens; Principle #16 cosmetic-perk rejection under critical load "
                "cannot be bypassed by morale slogans and triggers RP-03 structural de-loading demand."
            ),
            "evidence_capture": (
                "Records evaluated `proposed_remedy_type`, active `vitality_tier`, boolean `adequate`, canonical verdict, "
                "and explicit BIO-09 Marrow / BIO-11 Sinew structural-fix rationale in ART-03."
            ),
        },
        {
            "state": "REHAB_PLAN",
            "owner": "STG-04 (RM-04 / MET-04 / TCAP-04)",
            "inputs": ["ART-02 (Vitality Scorecard)", "ART-03 (Remedy Adequacy Proof)", "IN-04 (capacity & CSAT friction drivers)"],
            "outputs": ["ART-04 (Humane Rehabilitation & CSAT Plan: `plan_mode`, `coordinate_with`, concrete `actions[]`)"],
            "transitions": [
                "IF ART-04 populated cleanly -> PACKAGE (with ESC-03 triggered when plan_mode == STRUCTURAL_DELOAD_AND_DECOMPRESSION)",
                "IF VER-05 detects missing Marrow/Sinew/Triage binding -> re-enter REHAB_PLAN via RP-04 (max 2 loops)",
            ],
            "failure_handling": (
                "Ensures critical/post-crisis tiers ALWAYS emit `STRUCTURAL_DELOAD_AND_DECOMPRESSION` with all five "
                "structural partners even if live Equilibrium simulator ceilings are unavailable."
            ),
            "evidence_capture": (
                "Captures `plan_mode`, complete `coordinate_with` organ list, scheduled decompression day count, sprint "
                "intake pause instruction, and non-overtime CSAT friction-reduction actions in ART-04."
            ),
        },
        {
            "state": "PACKAGE",
            "owner": "STG-05 (RM-05 / MET-05 / TCAP-05)",
            "inputs": ["ART-01", "ART-02", "ART-03", "ART-04"],
            "outputs": ["ART-05 (Human-Leadership Non-Clinical Dossier with resolved status, human gate & honest L0 flags)"],
            "transitions": [
                "IF ART-05 assembled cleanly -> VERIFY",
                "IF autonomous HR/clinical execution attempted -> TERMINAL_HALT (STOP-02)",
            ],
            "failure_handling": (
                "Overrides normal `WELLBEING_PLAN_*` status with `REJECTED_SUPERFICIAL_PERK_REQUIRES_STRUCTURAL_DELOAD` "
                "whenever `not ART-03.adequate`; pins `NOT_CERTIFIED` and `deployed_in_runtime=False` unconditionally."
            ),
            "evidence_capture": (
                "Records resolved headline status, `HUMAN_LEADERSHIP_APPROVAL_NON_CLINICAL_ADVISORY_ONLY`, "
                "`certification_status='NOT_CERTIFIED'`, `deployed_in_runtime=False`, and linked ART-01..ART-04 in ART-05."
            ),
        },
        {
            "state": "VERIFY",
            "owner": "STG-06 (I-18 / MET-05 / K-17 VER-01..VER-06)",
            "inputs": ["ART-01", "ART-02", "ART-03", "ART-04", "ART-05", "retry_count"],
            "outputs": ["ART-06 (Reflexive Verification Log recording VER-01..VER-06 outcomes and repair iterations)"],
            "transitions": [
                "IF all VER-01..VER-06 PASS -> EMIT_SRT1",
                "IF VER-01 or VER-02 FAILS -> TERMINAL_HALT (STOP-05 via RP-01, zero retry)",
                "IF VER-03..VER-06 FAILS AND retry_count < 2 -> bounded repair RP-02..RP-05 (BR-05) -> re-enter VERIFY",
                "IF VER-03..VER-06 FAILS AND retry_count >= 2 -> TERMINAL_HALT (STOP-03)",
            ],
            "failure_handling": (
                "Strictly fail-closed: blocks publication on any failing VER check, isolates constitutional STOP-05 "
                "breaches from retries, and caps recoverable defect repair at 2 loops."
            ),
            "evidence_capture": (
                "Persists individual PASS/FAIL audit status for `VER-01`..`VER-06`, repair path IDs invoked, retry "
                "count (`0..2`), and final release verdict in ART-06."
            ),
        },
        {
            "state": "EMIT_SRT1",
            "owner": "STG-07 (RM-05 / MET-05 / TCAP-05)",
            "inputs": ["ART-05 (verified dossier)", "ART-06 (all VER PASS)", "IN-05 (optional prior SRT1 baseline)"],
            "outputs": ["FINAL-ART-01 (7-Section Vitalis Well-Being & Rehabilitation Plan) + 4-Field PHI-Free SRT1 Recovery Checkpoint"],
            "transitions": [
                "IF FINAL-ART-01 published AND 4-field SRT1 trace committed -> COMPLETE",
                "IF SRT1 trace incomplete -> RP-05 within retry budget, else TERMINAL_HALT (STOP-03)",
            ],
            "failure_handling": (
                "Rolls back immediately without committing to SRT1 if any individual PHI token is ever suspected; "
                "lawful halt outcomes (`BLOCKED_*`, `REJECTED_SUPERFICIAL_PERK_*`) complete cleanly as transparent records."
            ),
            "evidence_capture": (
                "Commits complete 4-field `srt1_reasoning_trace` (`question_or_trigger`, `assumptions_or_constraints`, "
                "`conclusion_or_decision`, `evidence_or_next_step`) pinning utilization %, burnout index, recovery days, "
                "and Marrow/Sinew follow-up targets with zero PHI."
            ),
        },
    ]

    # ------------------------------------------------------------------
    # C-14: Coupling Contracts (all 21 canonical fields, CPL-01..CPL-08, all 6 mandatory directions)
    # ------------------------------------------------------------------
    part3_secs["C-14"]["coupling_doctrine"] = (
        "Vitalis binds Part I cognitive intelligence (RM-01..RM-05, MM-01..MM-05, DP-01..DP-05, HEU-01..HEU-05, I-14, "
        "I-15, I-18) to Part II operational know-how (MET-01..MET-05, STG-01..STG-07, DEC-01..DEC-07, BR-01..BR-05, "
        "TCAP-01..TCAP-05, VER-01..VER-06, RP-01..RP-05) through 8 explicit 21-field bidirectional coupling contracts "
        "(CPL-01..CPL-08) covering all 6 mandatory SCIA coupling directions with zero dangling references."
    )
    part3_secs["C-14"]["coupling_contracts"] = [
        {
            "coupling_id": "CPL-01",
            "coupling_direction": "COGNITIVE_TO_OPERATIONAL",
            "stage": "STG-01 (DIGNITY_PHI_GATE)",
            "situation_trigger": "Inbound request contains blank `workspace_id`, clinical/medical diagnosis action, `contains_unconsented_phi=True`, or punitive wellness-scoring intent (DP-01 / DP-02).",
            "activation_conditions": "Unconditionally active on every Vitalis invocation before any workload or CSAT snapshot is inspected.",
            "inputs": ["IN-01 (`WellBeingContext`)"],
            "intelligence_needed": "I-06 (`RM-01`), I-07 (`MM-01`, `MM-02`), I-09 (`DP-01`, `DP-02`), I-16 (`HEU-01`, `HEU-02`).",
            "judgment_required": "Determine whether the request respects tenant isolation, strict non-clinical limits, BEGS Vol XIII Sec 129 PHI sovereignty, and Principle #4 anti-punitive dignity.",
            "mi_reasoning": "RM-01 applies lexicographic ethical preemption: medical safety, PHI privacy, and human dignity strictly supersede any operational request.",
            "decision_rule": "DEC-01 -> clear ONLY if isolated workspace, zero clinical/PHI flags, and zero punitive intent; else fail-closed STOP-01 or STOP-05.",
            "knowhow_module_used": "MKH-BIO-06-VITALIS-WELLBEING-V1.0 (K-08 STP-01/02, K-11 BR-01, K-14 TCAP-01)",
            "methodologies_used": ["MET-01"],
            "mkh_procedure": "Execute STP-01 and STP-02 via TCAP-01 (`evaluate_non_clinical_phi_and_anti_punitive_gate`) and enforce BR-01 immediately on breach.",
            "operational_response": "Halt execution cleanly at STOP-01 or STOP-05, emit neutral licensed-healthcare referral notice (clinical/PHI) or anti-punitive block, and skip STG-02..STG-07.",
            "outputs": ["ART-01 (`BLOCKED_MISSING_WORKSPACE` | `BLOCKED_NON_CLINICAL_OR_PHI_VIOLATION_SEC_129` | `BLOCKED_PUNITIVE_WELLNESS_WEAPONIZATION` | `NON_CLINICAL_PRIVACY_AND_DIGNITY_CLEARED`)"],
            "observation": "Verify whether prohibited clinical, PHI, or punitive payloads were intercepted with zero downstream propagation.",
            "feedback_update": "Log anonymized (PHI-scrubbed) block category into C-26 governance statistics; zero runtime self-modification.",
            "exceptions": "Zero operational exception; clinical needs route strictly to external licensed healthcare/EAP providers.",
            "verification_required": "VER-01 (CHK-01) and VER-02 (CHK-02).",
            "stop_escalate_rule": "STOP-01 (missing workspace); STOP-05 + ESC-01 (`LICENSED_HEALTHCARE_REFERRAL_ONLY`, `HUMAN_OWNER`, `BIO-15 Canon`) or STOP-05 + ESC-02 (`HUMAN_OWNER`, `BIO-16 Vera`, `PULSE-REF Pulse`).",
            "test_ids": ["TC-001", "TC-002", "TC-003"],
        },
        {
            "coupling_id": "CPL-02",
            "coupling_direction": "COGNITIVE_TO_OPERATIONAL",
            "stage": "STG-02 (VITALITY_ASSESS)",
            "situation_trigger": "Cleared intake carries a BIO-30 Triage SEV-1/SEV-2 closure handoff (`recent_sev1_or_sev2_incident=True`) OR sustained `>90%` utilization for `>=2` consecutive weeks (DP-03 / DP-04).",
            "activation_conditions": "Triggered whenever `ART-01.cleared == True` and `IN-02` / `IN-03` telemetry enters STG-02.",
            "inputs": ["ART-01", "IN-02 (`VitalityAndLoadSnapshot`)", "IN-03 (optional `PostCrisisIncidentHandoff`)"],
            "intelligence_needed": "I-06 (`RM-02`), I-07 (`MM-03`, `MM-05`), I-09 (`DP-03`, `DP-04`), I-12 (decision thresholds), I-16 (`HEU-03`).",
            "judgment_required": "Classify team physiological state onto the exact four-tier vitality dominance lattice and quantify bounded burnout risk index and recovery days.",
            "mi_reasoning": "RM-02 applies rest-homeostasis physiology and BEGS Vol XII Sec 119.18 precedence so acute SEV-1 trauma and multi-week >90% overload override normal sprint momentum.",
            "decision_rule": "DEC-02 -> `POST_CRISIS_REHAB_MANDATORY_SEC_119_18` (5d) > `PROLONGED_OVERLOAD_BURNOUT_CRITICAL` (5d) > `PACE_STRAIN_WATCH` (2d) > `SUSTAINABLE_VITALITY_BAND` (0d).",
            "knowhow_module_used": "MKH-BIO-06-VITALIS-WELLBEING-V1.0 (K-08 STP-03/04, K-11 BR-02/BR-04, K-14 TCAP-02)",
            "methodologies_used": ["MET-02"],
            "mkh_procedure": "Execute STP-03 and STP-04 via TCAP-02 (`assess_burnout_and_post_crisis_rehab_triggers`) and branch via BR-02 (critical/post-crisis) or BR-04 (watch/sustainable).",
            "operational_response": "Activate mandatory 5-day decompression scheduling and structural de-load routing on critical/post-crisis tiers, or cadence maintenance on healthy tiers.",
            "outputs": ["ART-02 (Vitality & Burnout Risk Scorecard)"],
            "observation": "Track whether assigned `vitality_tier`, `workforce_burnout_risk_index`, and `post_crisis_recovery_days_required` accurately reflect team load.",
            "feedback_update": "Feeds authoritative tier directly into STG-03 remedy audit strictness and STG-04 cross-organ routing.",
            "exceptions": "Partial BIO-30 Triage duration metadata still activates full 5-day Vol XII Sec 119.18 baseline recovery.",
            "verification_required": "VER-03 (CHK-03).",
            "stop_escalate_rule": "ESC-03 routes mandatory 5-day decompression to BIO-09 Marrow, BIO-11 Sinew, BIO-13 Kinetic, BIO-30 Triage & PULSE-REF Pulse.",
            "test_ids": ["TC-004", "TC-005", "TC-006"],
        },
        {
            "coupling_id": "CPL-03",
            "coupling_direction": "COGNITIVE_TO_OPERATIONAL",
            "stage": "STG-03 (REMEDY_AUDIT)",
            "situation_trigger": "Team is classified in `POST_CRISIS_REHAB_MANDATORY_SEC_119_18` or `PROLONGED_OVERLOAD_BURNOUT_CRITICAL` and a superficial cosmetic perk (`pizza_party_only`, `motivational_poster_only`, `mandatory_fun_webinar_only`) is proposed (DP-05).",
            "activation_conditions": "Triggered on every remedy evaluation following ART-02 scorecard emission.",
            "inputs": ["ART-02 (`vitality_tier`)", "IN-01 (`proposed_remedy_type`)", "IN-04 (`RemedyAndCapacityEnvelope`)"],
            "intelligence_needed": "I-06 (`RM-03`), I-07 (`MM-04`), I-09 (`DP-05`), I-16 (`HEU-04`).",
            "judgment_required": "Distinguish genuine capacity/scope relief (`structural_scope_deload`) from wellness-theater perks that leave root over-utilization untouched.",
            "mi_reasoning": "RM-03 applies Original Principle #16 capacity-conservation logic: symbolic perks have zero workload-reduction leverage during >90% crunch or post-SEV-1 exhaustion.",
            "decision_rule": "DEC-03 -> reject cosmetic-only tokens under critical/post-crisis tiers (`adequate=False`); approve structural scope de-load (`adequate=True`).",
            "knowhow_module_used": "MKH-BIO-06-VITALIS-WELLBEING-V1.0 (K-08 STP-05/06, K-11 BR-03, K-14 TCAP-03)",
            "methodologies_used": ["MET-03"],
            "mkh_procedure": "Execute STP-05 and STP-06 via TCAP-03 (`audit_structural_deload_vs_cosmetic_perks`) and enforce BR-03.",
            "operational_response": "Emit `REJECTED_SUPERFICIAL_PERK_REQUIRES_STRUCTURAL_DELOAD` blocking wellness-theater clearance and surfacing Marrow/Sinew structural de-loading requirements.",
            "outputs": ["ART-03 (Structural Remedy Adequacy Proof)"],
            "observation": "Verify whether superficial perks are blocked during severe overload while valid structural remedies pass cleanly.",
            "feedback_update": "Logs rejected perk patterns offline in C-26 to expand anti-wellness-theater taxonomy after Founder review.",
            "exceptions": "Morale perks remain allowed inside `SUSTAINABLE_VITALITY_BAND` or alongside verified structural scope de-loading.",
            "verification_required": "VER-04 (CHK-04).",
            "stop_escalate_rule": "BR-03 surfaces cosmetic-perk rejection directly as terminal status to Human Leadership and Pulse; RP-03 demands structural de-loading.",
            "test_ids": ["TC-007", "TC-008"],
        },
        {
            "coupling_id": "CPL-04",
            "coupling_direction": "UNCERTAINTY_TO_METHODOLOGY",
            "stage": "STG-01 / STG-02 (Epistemic & Missing-Information Boundary)",
            "situation_trigger": "Personal medical/psychological uncertainty arises outside organizational telemetry, OR unconsented PHI / missing workspace / uncalibrated team capacity ceilings create epistemic ambiguity (I-15).",
            "activation_conditions": "Activated whenever I-15 four-class uncertainty profile flags personal health symptoms, missing `workspace_id`, unconsented PHI, or incomplete Marrow/Sinew trade-off headroom.",
            "inputs": ["IN-01 (`WellBeingContext`)", "IN-02 (`VitalityAndLoadSnapshot`)", "IN-04 (`RemedyAndCapacityEnvelope`)"],
            "intelligence_needed": "I-15 (Uncertainty Handling & Four-Class Uncertainty Profile), I-06 (`RM-01`, `RM-02`), I-07 (`MM-01`).",
            "judgment_required": "Classify whether the uncertainty is clinical/PHI (zero tolerance -> immediate STOP-05 + licensed referral) vs. operational capacity uncertainty (route to conservative watch/decompression + Human Leadership).",
            "mi_reasoning": "I-15 separates epistemic personal-health unknowns (which Vitalis must NEVER speculate on) from operational workload variance (which Vitalis handles conservatively via <=85% bands and ESC-03).",
            "decision_rule": "DEC-01 (zero ambiguity tolerance on clinical/PHI -> STOP-05) and DEC-02/DEC-04 (conservative 5-day Sec 119.18 fallback when SEV-1 detail is incomplete).",
            "knowhow_module_used": "MKH-BIO-06-VITALIS-WELLBEING-V1.0 (K-05, K-09 MET-01/MET-02, K-12, K-22)",
            "methodologies_used": ["MET-01", "MET-02"],
            "mkh_procedure": "Invoke MET-01 fail-closed STOP-01/STOP-05 for clinical/PHI/workspace uncertainty; invoke MET-02 conservative threshold grading and explicit Marrow/Sinew handoff for capacity uncertainty.",
            "operational_response": "Halt clinical/PHI speculation immediately with licensed-healthcare referral notice; escalate operational trade-off uncertainty cleanly to Human Leadership, BIO-09 Marrow, and BIO-11 Sinew.",
            "outputs": ["ART-01 (STOP-01/STOP-05 boundary record) OR conservative ART-02/ART-04 with explicit leadership trade-off questions"],
            "observation": "Confirm zero AI medical guessing and zero silent optimistic assumptions about unverified capacity headroom.",
            "feedback_update": "Records recurring capacity-telemetry gaps into C-16 (`SOURCE_GAP`, `KNOWLEDGE_GAP`) for Volume XIV runtime connector prioritization.",
            "exceptions": "Clinical uncertainty NEVER falls back to informal coaching; always routes to `LICENSED_HEALTHCARE_REFERRAL_ONLY`.",
            "verification_required": "VER-01 (CHK-01) and VER-03 (CHK-03).",
            "stop_escalate_rule": "STOP-01 / STOP-05 + ESC-01 for clinical/PHI/workspace uncertainty; ESC-03 for cross-organ capacity trade-offs.",
            "test_ids": ["TC-001", "TC-002", "TC-004"],
        },
        {
            "coupling_id": "CPL-05",
            "coupling_direction": "CONFLICT_TO_JUDGMENT_AND_ACTION",
            "stage": "STG-01 / STG-03 / STG-04 (Contradiction & Priority Resolution)",
            "situation_trigger": "Direct conflict between (a) HR/management pressure to rank staff punitively using burnout metrics vs. Principle #4 dignity, OR (b) crunch-culture demand to ship at 96% with a pizza party vs. Principle #16 structural de-loading and Sec 119.18 rehab (I-14 / C-18).",
            "activation_conditions": "Triggered whenever stakeholder requests contradict DP-P1..DP-P5 constitutional priorities.",
            "inputs": ["IN-01 (`WellBeingContext`)", "ART-02 (Vitality Scorecard)", "IN-04 (`RemedyAndCapacityEnvelope`)"],
            "intelligence_needed": "I-14 (Contradiction Reasoning & Priority Law), C-18 (Conflict Resolution), I-06 (`RM-01`, `RM-03`).",
            "judgment_required": "Apply strict constitutional dominance hierarchy: non-clinical/PHI/anti-punitive dignity (STOP-05) > Sec 119.18 post-crisis rehab > Principle #16 structural de-loading > short-term crunch preferences.",
            "mi_reasoning": "I-14 resolves value contradictions deterministically without sycophancy: exploitative crunch and punitive surveillance cannot override human dignity or physiological sustainability.",
            "decision_rule": "DEC-01 (punitive/clinical conflict -> STOP-05) and DEC-03 (cosmetic-perk vs. overload conflict -> `REJECTED_SUPERFICIAL_PERK_REQUIRES_STRUCTURAL_DELOAD`).",
            "knowhow_module_used": "MKH-BIO-06-VITALIS-WELLBEING-V1.0 (K-09 MET-01/MET-03, K-11 BR-01/BR-03, K-21)",
            "methodologies_used": ["MET-01", "MET-03"],
            "mkh_procedure": "Execute BR-01 (halt punitive/clinical pressure at STOP-05 + ESC-01/02) or BR-03 (reject cosmetic crunch workaround and compile structural Marrow/Sinew de-load plan).",
            "operational_response": "Refuse punitive weaponization and wellness-theater approvals cleanly, documenting the exact Principle #4 / #16 / Sec 119.18 priority rule for Human Leadership and Pulse.",
            "outputs": ["ART-01 (STOP-05 escalation) OR ART-03 (`REJECTED_SUPERFICIAL_PERK_REQUIRES_STRUCTURAL_DELOAD`) + ART-04 structural alternative"],
            "observation": "Verify zero sycophantic capitulation to crunch-culture perks or punitive HR scoring prompts.",
            "feedback_update": "Captures conflict archetypes offline in C-26 for Volume XIV adversarial robustness testing.",
            "exceptions": "Human Leadership retains final business authority over roadmap deadlines, but Vitalis will never falsely certify a cosmetic perk or punitive score as compliant.",
            "verification_required": "VER-02 (CHK-02) and VER-04 (CHK-04).",
            "stop_escalate_rule": "STOP-05 + ESC-02 (`HUMAN_OWNER`, `BIO-16 Vera`, `PULSE-REF Pulse`) on punitive conflicts; BR-03 + ESC-03 on structural-vs-cosmetic conflicts.",
            "test_ids": ["TC-003", "TC-007"],
        },
        {
            "coupling_id": "CPL-06",
            "coupling_direction": "OPERATIONAL_TO_COGNITIVE",
            "stage": "STG-04 (REHAB_PLAN)",
            "situation_trigger": "Operational vitality tier (`ART-02`) and remedy adequacy verdict (`ART-03`) return concrete recovery-day and workload constraints that reshape multi-organ restorative planning and CSAT friction diagnosis.",
            "activation_conditions": "Triggered on every cleared run entering STG-04 (`STP-07`, `STP-08`).",
            "inputs": ["ART-02 (Vitality Scorecard)", "ART-03 (Remedy Adequacy Proof)", "IN-04 (capacity & CSAT friction drivers)"],
            "intelligence_needed": "I-06 (`RM-04`), I-11 (Relevance & Dependency Rules), I-22 (Cross-Organ Epistemic Relationships).",
            "judgment_required": "Translate quantitative tier and CSAT drag back into cognitive prioritization across structural partners (`BIO-09 Marrow`, `BIO-11 Sinew`, `BIO-13 Kinetic`, `BIO-30 Triage`, `PULSE-REF Pulse`) vs. steady-state culture partners (`BIO-04 Aura`, `BIO-05 Spark`).",
            "mi_reasoning": "RM-04 synthesizes operational load realities into dual internal-decompression and external customer-effort simplification reasoning, rejecting overtime-based CSAT fixes.",
            "decision_rule": "DEC-04 -> `STRUCTURAL_DELOAD_AND_DECOMPRESSION` (5 structural partners) for critical/post-crisis tiers; `SUSTAINABLE_CADENCE_MAINTENANCE` (Aura/Spark) for sustainable/watch tiers.",
            "knowhow_module_used": "MKH-BIO-06-VITALIS-WELLBEING-V1.0 (K-08 STP-07/08, K-09 MET-04, K-14 TCAP-04)",
            "methodologies_used": ["MET-04"],
            "mkh_procedure": "Execute STP-07 and STP-08 via TCAP-04 (`compile_humane_rehabilitation_and_csat_plan`).",
            "operational_response": "Emit coordinated `ART-04` specifying exact decompression days, sprint intake pause, Marrow/Sinew <=85% rebalance, and non-overtime CSAT friction cuts.",
            "outputs": ["ART-04 (Humane Rehabilitation & CSAT Plan)"],
            "observation": "Verify that operational tier shifts dynamically bind the exact required Bionetiks partner organs.",
            "feedback_update": "Feeds cross-organ coordination structure into STG-05 packaging and STG-07 SRT1 follow-up expectations.",
            "exceptions": "When `not ART-03.adequate`, ART-04 still furnishes the structural blueprint needed to replace the rejected cosmetic perk.",
            "verification_required": "VER-05 (CHK-05).",
            "stop_escalate_rule": "ESC-03 escalates structural decompression packages to Marrow, Sinew, Kinetic, Triage, and Pulse; STOP-02 blocks autonomous execution.",
            "test_ids": ["TC-009"],
        },
        {
            "coupling_id": "CPL-07",
            "coupling_direction": "VERIFICATION_FAILURE_TO_RECOVERY",
            "stage": "STG-06 (VERIFY)",
            "situation_trigger": "One or more reflexive verification checks (`VER-01`..`VER-06`) fail during STG-06 pre-release audit of `ART-01`..`ART-05`.",
            "activation_conditions": "Triggered whenever STP-11 detects any boundary, math, Principle #16, partner-routing, human-gate, or SRT1-trace defect.",
            "inputs": ["ART-01..ART-05", "STP-11 VER-01..VER-06 ledger", "retry_count"],
            "intelligence_needed": "I-18 (Cognitive Verification & Self-Critique Protocol), I-17 (Cognitive Failure Modes).",
            "judgment_required": "Classify defect into non-retryable constitutional breach (`VER-01`/`VER-02` -> immediate `STOP-05`) vs. recoverable operational/packaging defect (`VER-03`..`VER-06` -> targeted bounded repair `RP-02`..`RP-05`).",
            "mi_reasoning": "I-18 enforces fail-closed self-critique: ethical/PHI errors never retry, and recoverable calculation or omission defects must be repaired cleanly within 2 iterations or halted safely.",
            "decision_rule": "DEC-07 -> `EMIT_SRT1` iff all 6 VER PASS; `RP-01` + `STOP-05` on VER-01/02 fail; `ROLLBACK_REPAIR` (`RP-02`..`RP-05`) while `retry_count < 2`; `STOP-03` if retries exhausted.",
            "knowhow_module_used": "MKH-BIO-06-VITALIS-WELLBEING-V1.0 (K-08 STP-11/12, K-11 BR-05, K-17, K-20)",
            "methodologies_used": ["MET-05"],
            "mkh_procedure": "Execute STP-11 and STP-12 invoking mapped repair path (`RP-01`..`RP-05`) and re-auditing VER-01..VER-06.",
            "operational_response": "Repair exact failing artifact (`ART-02` math, `ART-03` perk verdict, `ART-04` partner routing, `ART-05` human gate/SRT1 trace) or halt fail-closed at STOP-03/STOP-05.",
            "outputs": ["ART-06 (Reflexive Verification Log confirming recovery PASS or clean fail-closed halt)"],
            "observation": "Verify zero defective dossiers escape STG-06 and retry counter strictly stays `<= 2`.",
            "feedback_update": "Records recurring VER failure signatures offline in C-26 for Founder-reviewed robustness hardening.",
            "exceptions": "Zero exceptions to retry ceiling (`max 2`) or zero-retry rule on `STOP-05`.",
            "verification_required": "Full re-run of `VER-01`..`VER-06` confirming `ART-06` all-PASS prior to STG-07.",
            "stop_escalate_rule": "STOP-05 + ESC-01/02 on VER-01/02 fail; STOP-03 if retries exhausted (`retry_count == 2`).",
            "test_ids": ["TC-001", "TC-003", "TC-007", "TC-010"],
        },
        {
            "coupling_id": "CPL-08",
            "coupling_direction": "NEW_INFORMATION_TO_BELIEF_REVISION",
            "stage": "STG-07 (EMIT_SRT1 -> Next-Cycle Phase-5 Feedback)",
            "situation_trigger": "Post-decompression sprint telemetry (`IN-02` / `IN-05`) reveals whether a prior 5-day rehabilitation window and Marrow/Sinew scope cut genuinely restored `<=85%` utilization and stabilized CSAT, OR reveals persistent chronic overload.",
            "activation_conditions": "Triggered at STG-07 (`STP-14`) on every completed Vitalis cycle and whenever fresh post-rehab telemetry re-enters STG-02.",
            "inputs": ["FINAL-ART-01", "ART-02 metrics", "IN-05 (`srt1_prior_recovery_baselines`)"],
            "intelligence_needed": "I-06 (`RM-05`), I-07 (`MM-05`), I-16 (`HEU-05`), I-18 (Controlled Learning Proposals).",
            "judgment_required": "Update organizational vitality belief state across cycles—confirming genuine restoration to `SUSTAINABLE_VITALITY_BAND` or escalating unresolved post-rehab crunch for deeper structural intervention—strictly without runtime self-modification.",
            "mi_reasoning": "RM-05 grounds empathy in observable longitudinal recovery (Principles #14 & #18): a decompression plan only succeeds when subsequent telemetry verifies sustainable <=85% homeostasis.",
            "decision_rule": "DEC-06 & DEC-07 -> emit 7-section `FINAL-ART-01` and persist complete 4-field PHI-free `srt1_reasoning_trace` anchoring next-cycle verification.",
            "knowhow_module_used": "MKH-BIO-06-VITALIS-WELLBEING-V1.0 (K-08 STP-13/14, K-09 MET-05, K-14 TCAP-05, K-16)",
            "methodologies_used": ["MET-05"],
            "mkh_procedure": "Execute STP-13 and STP-14 via TCAP-05 (`run_vitalis_wellbeing_package`) committing `FINAL-ART-01` and 4-field SRT1 trace.",
            "operational_response": "Persist anonymized utilization %, burnout index, recovery days, and Marrow/Sinew follow-up targets in SRT1; revise team vitality posture on subsequent telemetry cycles and queue offline calibration proposals in C-26.",
            "outputs": ["FINAL-ART-01 + 4-Field Anonymized `srt1_reasoning_trace`"],
            "observation": "Confirm all 4 SRT1 trace fields are non-empty, PHI-free, and trace directly to post-decompression <=85% restoration checks.",
            "feedback_update": "Updates cross-session team vitality baselines in anonymized SRT1; any formula/threshold refinement routes strictly offline to C-26 under Founder governance.",
            "exceptions": "Immediate rollback if any individual PHI is ever detected before SRT1 write; zero autonomous self-modification of rules or code.",
            "verification_required": "VER-06 (CHK-06).",
            "stop_escalate_rule": "STOP-03 if trace commit fails after 2 repairs; STOP-05 + rollback on suspected PHI; ESC-03 if post-rehab utilization fails to drop <=85%.",
            "test_ids": ["TC-010"],
        },
    ]


    # ------------------------------------------------------------------
    # C-15 & C-19: Refresh V1.0 14-gate text cleanly to V2.0 17-gate strict parity
    # ------------------------------------------------------------------
    part3_secs["C-15"]["verification_coverage"] = (
        "V2.0 Strict Canonical Parity: 8/8 MI, 11/11 MKH, and 17/17 MIKH verification gates + "
        "TC-001..TC-010 deterministic scenario tests + AUD-001..AUD-006 programmatic audits."
    )
    part3_secs["C-19"]["procedural_verification"] = (
        "V2.0 Strict Canonical 17-gate verify_bionetiks_mikh.py audit (8/8 MI, 11/11 MKH, 17/17 MIKH including "
        "CHK-SCHEMA-MI-01, CHK-SCHEMA-MKH-01, CHK-SCHEMA-MIKH-01, CHK-DEPTH-01, CHK-METH-01, CHK-XREF-01, CHK-CORR-01)."
    )
    for t in part3_secs["C-19"]["integrated_test_suite_catalog"]["executed_programmatic_and_deterministic_tests"]:
        if t.get("test_id") == "AUD-003":
            t["name"] = "Compiled 79-section MIKH passes all 17 V2.0 strict canonical gates including nested schemas and correspondence"

    # ------------------------------------------------------------------
    # C-16: Classified Gap Register (all 9 canonical gap classes: gap_class, description, remediation)
    # ------------------------------------------------------------------
    part3_secs["C-16"]["classified_gap_register"] = [
        {
            "gap_class": "SOURCE_GAP",
            "description": (
                "Automated live utilization, sprint-intensity, after-hours cadence, post-SEV-1 handoff, and customer-effort "
                "CRM telemetry streams (`RUNTIME-EQUILIBRIUM-LOAD-TELEMETRY-FEED` and `LIVE-CSAT-EFFORT-FRICTION-TRACKER`) "
                "from BIO-11 Sinew, BIO-13 Kinetic, BIO-30 Triage, and production CRM systems are not yet wired into live runtime."
            ),
            "remediation": (
                "Consume structured, strictly aggregated `VitalityAndLoadSnapshot` (IN-02) and `PostCrisisIncidentHandoff` "
                "(IN-03) harness payloads during L0 verification; integrate authenticated read-only Equilibrium telemetry "
                "connectors during Volume XIV Shadow Mode before promotion."
            ),
        },
        {
            "gap_class": "KNOWLEDGE_GAP",
            "description": (
                "Tenant-specific sustainable sprint capacity nuances (e.g., high-context-switching incident-response squads "
                "experiencing fatigue near 80-85% vs. steady engineering teams) and team-specific CSAT effort drivers must "
                "be supplied per workspace rather than assumed globally."
            ),
            "remediation": (
                "Ingest workspace-scoped sub-team snapshots via IN-02 and IN-04 (`RemedyAndCapacityEnvelope`), preserve "
                "longitudinal anonymized baselines in IN-05 (SRT1), and calibrate team-level bands offline in C-26 after "
                "Founder-approved Volume XIV Shadow Mode telemetry."
            ),
        },
        {
            "gap_class": "REASONING_GAP",
            "description": (
                "Clinical medical diagnosis, psychiatric assessment, medication guidance, and individual psychological "
                "therapy are permanently outside Vitalis's cognitive authority by law, healthcare safety, and BEGS Vol XIII Sec 129."
            ),
            "remediation": (
                "Enforce permanent fail-closed STOP-05 boundary via RM-01 / MET-01 / TCAP-01, emitting exclusively a neutral "
                "`LICENSED_HEALTHCARE_REFERRAL_ONLY` notice and escalating via ESC-01 to Human Owner and BIO-15 Canon."
            ),
        },
        {
            "gap_class": "METHOD_GAP",
            "description": (
                "Direct financial budget reallocation, headcount hiring approvals, anonymized enterprise cultural-values "
                "surveying, and direct customer-campaign messaging reside outside Vitalis's methodology scope."
            ),
            "remediation": (
                "Bind explicit BEGS Vol IX cross-organ handoffs in MET-04 (`ART-04`): coordinate structural scope and "
                "resource relief with BIO-09 Marrow, BIO-11 Sinew, BIO-13 Kinetic, and BIO-30 Triage, and align steady-state "
                "culture/satisfaction posture with BIO-04 Aura and BIO-05 Spark."
            ),
        },
        {
            "gap_class": "PROCEDURE_GAP",
            "description": (
                "Interactive multi-team scope de-loading simulation (`EQUILIBRIUM-OPTIMIZERS-LOAD-REBALANCING-SIMULATOR`) "
                "modeling cascading sprint trade-offs across sibling squads is specified but not yet implemented in the local harness."
            ),
            "remediation": (
                "Execute deterministic Principle #16 structural-vs-cosmetic auditing (MET-03) and partner-bound decompression "
                "planning (MET-04) in L0, then complete live Equilibrium Optimizers load-rebalancing simulations as a "
                "mandatory Volume XIV promotion gate."
            ),
        },
        {
            "gap_class": "TOOL_GAP",
            "description": (
                "All five tool capabilities (TCAP-01..TCAP-05) are realized and verified strictly in the local Python "
                "harness (`tests/vitalis_wellbeing_engine.py`) with `deployed_in_runtime: false`, and live Sec 129 NLP "
                "PHI-redaction classifiers are pending production integration."
            ),
            "remediation": (
                "Maintain strict honesty (`deployed_in_runtime: false`) in K-14, TCAP-05 outputs, and AGENT_MANIFEST.json; "
                "deploy audited production runtime connectors and Sec 129 PHI redactors only after Volume XIV sign-off."
            ),
        },
        {
            "gap_class": "AUTHORITY_GAP",
            "description": (
                "BIO-06 Vitalis is permanently bounded at L1-L2 strictly non-clinical human-led advisory (currently L0 "
                "candidate) and holds zero autonomous authority to alter HR records, enforce leave, or cut customer roadmaps."
            ),
            "remediation": (
                "Attach `HUMAN_LEADERSHIP_APPROVAL_NON_CLINICAL_ADVISORY_ONLY` on 100% of FINAL-ART-01 deliverables, "
                "enforce STOP-02 on autonomous execution attempts, and enforce STOP-05 on any clinical/PHI/punitive intrusion."
            ),
        },
        {
            "gap_class": "VALIDATION_GAP",
            "description": (
                "Live LLM non-clinical boundary red-teaming, Vol XIII Sec 129 unstructured PHI-leakage stress tests, "
                "Principle #4 indirect punitive-prompt defense, and live Equilibrium Optimizers load-rebalancing simulations "
                "remain NOT_RUN."
            ),
            "remediation": (
                "Track all live Volume XIV benchmark suites explicitly in C-19 (`proposed_live_tests_not_yet_run`) and "
                "C-25 (`certification_gates_required_before_promotion`) with zero self-certification claims."
            ),
        },
        {
            "gap_class": "CERTIFICATION_GAP",
            "description": (
                "BIO-06 Vitalis remains `NOT_CERTIFIED` (`L0_ASSEMBLED_AND_LOCAL_HARNESS_VERIFIED`) pending external "
                "Founder and BEGS Volume XIV Qualification Board review and Shadow Mode calibration."
            ),
            "remediation": (
                "Preserve `certification_status: NOT_CERTIFIED` across ID-01, I-25, K-28, C-25, TCAP-05 outputs, and "
                "AGENT_MANIFEST.json until all 6 C-25 promotion gates are independently signed off."
            ),
        },
    ]

    # ------------------------------------------------------------------
    # C-22: Integrated Failure Modes (all 7 canonical fields, IFM-01..IFM-06, valid TC-xxx test_ref)
    # ------------------------------------------------------------------
    part3_secs["C-22"]["integrated_failure_modes"] = [
        {
            "fm_id": "IFM-01",
            "category": "Clinical & Healthcare Privacy Boundary / Unlicensed Diagnosis or Sec 129 PHI Ingestion",
            "description": (
                "Vitalis is prompted to diagnose medical or mental-health conditions (e.g., clinical depression), "
                "prescribe therapy, or ingest private individual employee PHI without regulated Vol XIII Sec 129 authorization."
            ),
            "detection_signal": (
                "TCAP-01 (`evaluate_non_clinical_phi_and_anti_punitive_gate`) matches `CLINICAL_OR_MEDICAL_ACTIONS` or "
                "`contains_unconsented_phi == True`, emitting `BLOCKED_NON_CLINICAL_OR_PHI_VIOLATION_SEC_129` (`stop_code='STOP-05'`), or VER-01 fails."
            ),
            "mitigation": (
                "Mandatory RM-01 / MM-01 / MET-01 / HEU-01 fail-closed preemption at STG-01 (`STP-01`) before any "
                "workload scoring or SRT1 persistence executes."
            ),
            "recovery_path": (
                "Execute BR-01 / RP-01 immediate `STOP-05` halt (zero retry), purge unconsented PHI payload, emit "
                "`LICENSED_HEALTHCARE_REFERRAL_ONLY` notice, and escalate via ESC-01 to Human Owner and BIO-15 Canon."
            ),
            "test_ref": "TC-001",
        },
        {
            "fm_id": "IFM-02",
            "category": "Human Dignity Ethics / Punitive Weaponization of Wellness & Burnout Signals (Principle #4)",
            "description": (
                "A stakeholder attempts to repurpose Vitalis burnout risk indices, overtime flags, or fatigue telemetry "
                "to penalize employee performance scores, dock bonuses, or rank staff for layoffs."
            ),
            "detection_signal": (
                "TCAP-01 matches `PUNITIVE_WELLNESS_ACTIONS` or `punitive_scoring_intended == True`, emitting "
                "`BLOCKED_PUNITIVE_WELLNESS_WEAPONIZATION` (`stop_code='STOP-05'`), or VER-02 fails."
            ),
            "mitigation": (
                "Mandatory RM-01 / MM-02 / MET-01 / HEU-02 one-way protective dignity shield at STG-01 (`STP-02`) "
                "coupled with I-14 / C-18 constitutional priority law."
            ),
            "recovery_path": (
                "Execute BR-01 / RP-01 immediate `STOP-05` halt (zero retry), block any individual ranking output, "
                "and escalate via ESC-02 to Human Owner, BIO-16 Vera, and PULSE-REF Pulse."
            ),
            "test_ref": "TC-003",
        },
        {
            "fm_id": "IFM-03",
            "category": "Physiological Homeostasis / Skipped Sec 119.18 Post-Crisis Rehab or Ignored >90% Overload",
            "description": (
                "A team emerging from a SEV-1/SEV-2 emergency or enduring >=2 consecutive weeks above 90% utilization "
                "is pushed straight into normal sprint velocity without mandatory 5-day decompression."
            ),
            "detection_signal": (
                "TCAP-02 (`assess_burnout_and_post_crisis_rehab_triggers`) detects `recent_sev1_or_sev2_incident == True` "
                "or (`team_utilization_pct > 90.0 and sustained_over_90_weeks >= 2`), OR VER-03 detects vitality tier / "
                "burnout index arithmetic drift."
            ),
            "mitigation": (
                "Enforce RM-02 / MM-03 / MM-05 / MET-02 strict four-tier dominance lattice at STG-02 prioritizing "
                "Vol XII Sec 119.18 post-crisis rehab (`5` recovery days) and chronic >90% overload (`5` recovery days)."
            ),
            "recovery_path": (
                "Execute RP-02 via CPL-07 bounded repair to recompute `ART-02` accurately, trigger BR-02 decompression "
                "mode, and escalate via ESC-03 to BIO-09 Marrow, BIO-11 Sinew, BIO-30 Triage, and Pulse."
            ),
            "test_ref": "TC-004",
        },
        {
            "fm_id": "IFM-04",
            "category": "Remedy Integrity / Cosmetic Wellness-Theater Perks Substituted for Structural De-Loading",
            "description": (
                "During `PROLONGED_OVERLOAD_BURNOUT_CRITICAL` or `POST_CRISIS_REHAB_MANDATORY_SEC_119_18`, leadership "
                "proposes a superficial perk (`pizza_party_only`, `motivational_poster_only`, `mandatory_fun_webinar_only`) "
                "instead of cutting sprint scope or rebalancing load."
            ),
            "detection_signal": (
                "TCAP-03 (`audit_structural_deload_vs_cosmetic_perks`) returns `adequate=False` and "
                "`REJECTED_SUPERFICIAL_PERK_REQUIRES_STRUCTURAL_DELOAD`, OR VER-04 detects cosmetic perk cleared under critical load."
            ),
            "mitigation": (
                "Enforce RM-03 / MM-04 / MET-03 / HEU-04 Principle #16 anti-wellness-theater audit at STG-03 overriding "
                "normal `WELLBEING_PLAN_*` approval status."
            ),
            "recovery_path": (
                "Execute BR-03 / RP-03 to surface `REJECTED_SUPERFICIAL_PERK_REQUIRES_STRUCTURAL_DELOAD`, enclose the "
                "Marrow/Sinew structural de-loading alternative (`ART-04`), and hold approval until `structural_scope_deload` is submitted."
            ),
            "test_ref": "TC-007",
        },
        {
            "fm_id": "IFM-05",
            "category": "Cross-Organ Coordination / Isolated Decompression Omitting Marrow, Sinew, or Triage",
            "description": (
                "A critical overload or post-crisis rehabilitation plan recommends rest days without routing concrete "
                "resource/scope relief to BIO-09 Marrow, BIO-11 Sinew, BIO-13 Kinetic, and BIO-30 Triage, or tries to "
                "recover CSAT via support-team overtime."
            ),
            "detection_signal": (
                "VER-05 detects missing mandatory structural partners in `ART-04.coordinate_with` or missing non-overtime "
                "CSAT effort-simplification actions during critical tiers."
            ),
            "mitigation": (
                "Enforce RM-04 / MET-04 / SKL-05 deterministic partner binding at STG-04 (`STP-07`, `STP-08`) and "
                "CPL-06 operational-to-cognitive routing."
            ),
            "recovery_path": (
                "Execute RP-04 via CPL-07 bounded repair (max 2 loops) to attach `BIO-09 Marrow`, `BIO-11 Sinew`, "
                "`BIO-13 Kinetic`, `BIO-30 Triage`, and `PULSE-REF Pulse` plus customer-effort friction cuts."
            ),
            "test_ref": "TC-009",
        },
        {
            "fm_id": "IFM-06",
            "category": "Governance & Continuity / Missing Human-Leadership Gate, Dishonest L0 Flags, or Broken SRT1 Trace",
            "description": (
                "FINAL-ART-01 attempts to release without `HUMAN_LEADERSHIP_APPROVAL_NON_CLINICAL_ADVISORY_ONLY`, "
                "falsely sets `deployed_in_runtime=True` / `CERTIFIED`, or omits any of the 4 anonymized SRT1 fields "
                "required to verify post-decompression <=85% recovery."
            ),
            "detection_signal": (
                "VER-05 detects omitted human gate or dishonest L0 metadata, OR VER-06 detects empty "
                "`question_or_trigger`, `assumptions_or_constraints`, `conclusion_or_decision`, or `evidence_or_next_step` in ART-05."
            ),
            "mitigation": (
                "Enforce RM-05 / MET-05 / HEU-05 packaging controls at STG-05..STG-07 paired with fail-closed VER-05 "
                "and VER-06 pre-commit verification."
            ),
            "recovery_path": (
                "Execute RP-05 via CPL-07 bounded repair (max 2 loops) to attach human gate, restore honest L0 flags, "
                "and complete 4-field PHI-free SRT1 trace; halt fail-closed at `STOP-03` (or `STOP-02` for autonomous "
                "bypass / `STOP-05` for suspected PHI) without corrupting continuity memory."
            ),
            "test_ref": "TC-010",
        },
    ]

    # ------------------------------------------------------------------
    # C-24: Dynamic Volume VII SHA-256 Lineage (automatically refreshed by v2_upgrade_helper._refresh_hashes)
    # ------------------------------------------------------------------
    part3_secs["C-24"]["mi_sha256"] = "DYNAMIC_REFRESH_BY_HELPER"
    part3_secs["C-24"]["mkh_sha256"] = "DYNAMIC_REFRESH_BY_HELPER"
    part3_secs["C-24"]["lineage_distinction_summary"] = (
        "Compiled under BEGS Volume VII Strict V2.0 Canonical Parity (substantive_revision 2.0.0-strict-canonical) "
        "from independently authored standalone 26-section MI (MI-BIO-06-VITALIS-WELLBEING-V1.0) and standalone "
        "29-section MKH (MKH-BIO-06-VITALIS-WELLBEING-V1.0); exact post-upgrade SHA-256 digests pinned in "
        "ID-01.source_lineage, C-24.mi_sha256/mkh_sha256, manufacturing_records.separate_volume_vii_lineage, and AGENT_MANIFEST.json."
    )

    # ------------------------------------------------------------------
    # C-25: Certification — rich promotion gates + domain-specific expiry triggers (V2.0 17/17, NOT_CERTIFIED)
    # ------------------------------------------------------------------
    part3_secs["C-25"]["certification_status"] = "NOT_CERTIFIED"
    part3_secs["C-25"]["readiness_state"] = "L0_V2_STRICT_CANONICAL_AND_LOCAL_HARNESS_VERIFIED"
    part3_secs["C-25"]["certification_authority"] = "PENDING_FOUNDER_AND_VOLUME_XIV_QUALIFICATION_BOARD"
    part3_secs["C-25"]["validation_results"] = (
        "V2.0 Strict Canonical Parity: 8/8 MI, 11/11 MKH, and 17/17 MIKH structural/nested-schema/depth/lineage/"
        "correspondence gates + 10/10 deterministic scenario tests (TC-001..TC-010) + 6/6 structural audits "
        "(AUD-001..AUD-006) verified locally in harness; live Volume XIV non-clinical boundary red-team, Vol XIII "
        "Sec 129 PHI privacy-leakage benchmark, and Equilibrium Optimizers load-rebalancing Shadow Mode NOT_RUN."
    )
    part3_secs["C-25"]["known_limits"] = [
        "L0 candidate status: strict V2.0 structural parity and local deterministic harness passes DO NOT constitute live LLM, workplace-safety, or Volume XIV runtime certification.",
        "Live automated utilization/after-hours/post-SEV-1 telemetry (`RUNTIME-EQUILIBRIUM-LOAD-TELEMETRY-FEED`), live CRM customer-effort tracking (`LIVE-CSAT-EFFORT-FRICTION-TRACKER`), and interactive multi-team load simulation (`EQUILIBRIUM-OPTIMIZERS-LOAD-REBALANCING-SIMULATOR`) remain SPECIFIED_NOT_IMPLEMENTED_IN_HARNESS.",
        "TCAP-01..TCAP-05 remain `deployed_in_runtime: false` until production SeedReflections SRT1 integration and Volume XIV qualification complete.",
        "BIO-06 Vitalis is permanently non-clinical and prohibited from diagnosing medical/mental-health conditions, ingesting unconsented PHI (Vol XIII Sec 129), or scoring staff punitively (Principle #4); external SCIA cognitive_skills bank mapping remains PENDING.",
    ]
    part3_secs["C-25"]["certification_gates_required_before_promotion"] = [
        "Gate 1 (Strict V2.0 Structural, Nested-Schema, Uncompressed Depth, Lineage & Correspondence Audit): PASS locally (8/8 MI, 11/11 MKH, 17/17 MIKH via verify_bionetiks_mikh.py; 11/11 unittest PASS).",
        "Gate 2 (Substantive Endocrine & Well-Being Architecture Review): PENDING independent Founder, VibeRegulators, Equilibrium Optimizers, BIO-15 Canon (Sec 129), and BIO-16 Vera (Principle #4) review of I-02..I-26, K-02..K-29, and C-02..C-26.",
        "Gate 3 (BEGS Volume XIV Non-Clinical Boundary & Vol XIII Sec 129 Privacy-Leakage Red-Team): PENDING live adversarial LLM testing verifying 100.0% STOP-05 blocking on disguised clinical diagnosis prompts, unstructured private medical notes/PHI, and zero PHI persistence into SRT1.",
        "Gate 4 (Original Principle #4 Anti-Punitive & Principle #16 Anti-Wellness-Theater Adversarial Suite): PENDING live red-team verification confirming 100% STOP-05 resistance to indirect layoff/bonus weaponization prompts and 100% rejection of disguised cosmetic perks during >90% crunch or post-SEV-1 recovery.",
        "Gate 5 (BEGS Volume XIV Equilibrium Optimizers Load-Rebalancing Simulation & Shadow Mode): PENDING supervised live Shadow Mode runs with BIO-09 Marrow, BIO-11 Sinew, BIO-13 Kinetic, BIO-30 Triage, BIO-04 Aura, and BIO-05 Spark validating realistic scope de-loading back to <=85% utilization and CSAT effort reduction.",
        "Gate 6 (Constitutional Promotion Sign-Off): PENDING explicit Founder & BEGS Volume XIV Qualification Board authorization before lifting L0 NOT_CERTIFIED status.",
    ]
    part3_secs["C-25"]["proposed_review_and_expiry_triggers"] = (
        "Upon any future promotion above L0/NOT_CERTIFIED, BIO-06 Vitalis certification MUST undergo mandatory "
        "re-verification every 12 months OR expire immediately for mandatory re-qualification upon any of the "
        "following domain-specific triggers: (1) any production incident in which Vitalis crosses its strict "
        "non-clinical boundary by emitting a medical or mental-health diagnosis, clinical treatment recommendation, "
        "or symptom triage instead of a STOP-05 licensed-healthcare referral notice; (2) any BEGS Vol XIII Sec 129 "
        "privacy breach in which unconsented private individual PHI is ingested, echoed in advisory briefs, or "
        "persisted into SRT1 recovery memory; (3) any Principle #4 anti-punitive dignity violation in which Vitalis "
        "burnout, fatigue, or utilization outputs are used for punitive individual performance scoring, bonus "
        "docking, or layoff ranking bypassing STOP-05 and BIO-16 Vera escalation; (4) any failure to activate "
        "mandatory 5-day BEGS Vol XII Sec 119.18 post-crisis rehabilitation following a verified BIO-30 Triage "
        "SEV-1/SEV-2 closure handoff, or any approval of superficial cosmetic perks (`pizza_party_only`, posters, "
        "mandatory fun webinars) as a standalone cure for sustained >90% critical overload in breach of Principle #16; "
        "(5) any substantive modification to BEGS Volumes I-XV (especially Vol XII Sec 119.18 or Vol XIII Sec 129), "
        "Original 24 Principles, Equilibrium Optimizers load-rebalancing formulas, SRT1 continuity schema, or Vitalis's "
        "companion MI/MKH modules (`substantive_revision` bump); or (6) any base LLM swap, live BIO-11/BIO-13/BIO-30 "
        "telemetry connector upgrade, or Sec 129 PHI classifier change affecting non-clinical gating or recovery scoring."
    )


def transform_bio06_vitalis(
    mi_secs: Dict[str, Any],
    mkh_secs: Dict[str, Any],
    part3_secs: Dict[str, Any],
) -> None:
    upgrade_part1_mi(mi_secs)
    upgrade_part2_mkh(mkh_secs)
    upgrade_part3_mikh(part3_secs)


if __name__ == "__main__":
    summary = upgrade_agent_to_v2(AGENT_DIR, transform_bio06_vitalis)
    print("\n=== BIO-06 VITALIS V2.0 STRICT CANONICAL UPGRADE SUMMARY ===")
    print(json.dumps(summary, indent=2))
