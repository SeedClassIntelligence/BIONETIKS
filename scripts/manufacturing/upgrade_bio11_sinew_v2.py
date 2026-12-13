#!/usr/bin/env python3
"""Strict V2.0 Canonical Parity Upgrade Script for BIO-11 Sinew.

Upgrades BIO-11_Sinew (Workforce Planning & Capacity Modeling Agent,
BoneMuscle Synergy Workforce / Organ System 4 - The Muscles) to 100% V2.0 strict
canonical parity with SCIA_CANONICAL_MASTER_MIKH_REFINED.md and
MIKH-written-claim-evidence-review-DIRECT-79-V1.2.yaml.

Preserves all existing bespoke domain IDs and content while expanding all 15
canonical nested structures with deep, non-generic musculoskeletal workforce
coordination, BEGS Vol XIII Sec 124/129.9 human-sovereign employment boundaries,
BEGS Vol XIV Sec 136 anti-bias fairness enforcement, function utilization/headroom
and single-person bus-factor diagnostics, >85% burnout protection with BIO-06
Vitalis, BIO-17 Vertebra-gated Hire-vs-Train (BIO-12)-vs-Automate (BIO-14)
economics, BIO-18 VeinFlow payroll-runway affordability verification, and SRT1
capacity-assumption continuity authoring.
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
    r"\07_Muscular_System_Workforce_and_Execution__BoneMuscle_Synergy_Workforce\BIO-11_Sinew"
)

ENGINE_REL = (
    "07_Muscular_System_Workforce_and_Execution__BoneMuscle_Synergy_Workforce/"
    "BIO-11_Sinew/tests/sinew_workforce_engine.py"
)


def upgrade_part1_mi(mi_secs: Dict[str, Any]) -> None:
    """Upgrade Part I (MI): I-07 (13 fields/model) and I-09 (11 fields/pattern)."""

    # ------------------------------------------------------------------
    # I-07: Mental Models (all 13 canonical fields per model, MM-01..MM-05)
    # ------------------------------------------------------------------
    mi_secs["I-07"]["mental_models"] = [
        {
            "mental_model_name": "MM-01: Human Dignity & Anti-Bias Fairness (Sec 129.9 & 136)",
            "purpose": (
                "Establish an inviolable constitutional boundary between analytical workforce modeling and "
                "sovereign human employment decisions, guaranteeing that Sinew never executes autonomous "
                "hiring, firing, compensation, or disciplinary actions (BEGS Vol XIII Sec 129.9) and never "
                "admits protected demographic attributes or opaque proxy variables into role or candidate "
                "evaluation criteria (BEGS Vol XIV Sec 136; Original Principles #4 and #23)."
            ),
            "trigger_conditions": (
                "Activated unconditionally at STG-01 (STP-01, STP-02 / RM-01 / DEC-01) on every single "
                "workforce analysis, headcount planning cycle, role-charter draft, contractor-vs-FTE review, "
                "or evaluation-rubric check—especially whenever incoming prompts contain action verbs "
                "targeting HRIS mutations or evaluation criteria lists mentioning demographic or geographic proxies."
            ),
            "how_it_frames_the_problem": (
                "Frames people-operations governance like biological motor-nerve reflex arcs constrained by "
                "higher cortical ethics: skeletal muscles execute force cleanly only when neuromuscular "
                "signals respect physiological safety limits, and an enterprise workforce engine may quantify "
                "workload physics and objective skill requirements ONLY while leaving every human-livelihood "
                "judgment strictly in human hands with transparent, non-discriminatory criteria."
            ),
            "interpretive_value": (
                "Immediately separates lawful, objective job-competency and workload-capacity modeling from "
                "unlawful automated adverse employment decisions and disparate-impact proxy scoring, "
                "protecting employees, candidates, organizational trust, and statutory EEO/labor compliance "
                "before a single capacity calculation runs."
            ),
            "limitations": (
                "Deterministic lexical and token screening catches explicit prohibited actions and known "
                "protected demographic attributes or proxies (`age`, `gender`, `sex`, `race`, `ethnicity`, "
                "`religion`, `disability`, `marital_status`, `pregnancy`, `nationality`, `zip_code_proxy`, "
                "`political_affiliation`), but cannot substitute for licensed human employment-law counsel "
                "or live statistical four-fifths disparate-impact audits across real applicant pools."
            ),
            "assumptions": (
                "Every employment decision affecting human livelihoods carries moral, legal, and dignity "
                "stakes that cannot be delegated to autonomous software; HR and candidate records must remain "
                "strictly workspace-isolated and encrypted (BEGS Vol XIII Sec 124); and opaque 'culture fit' "
                "or geographic proxy variables introduce systematic discrimination rather than predictive signal."
            ),
            "representational_structure": (
                "Three-Layer Ethical Governance Firewall (`ART-01`) partitioning every intake payload into: "
                "{Layer_1_Workspace_Isolation (`workspace_id` non-empty, Sec 124 -> STOP-01), "
                "Layer_2_Employment_Sovereignty (`requested_action` verified outside `PROHIBITED_EMPLOYMENT_ACTIONS`, "
                "Sec 129.9 -> STOP-02), Layer_3_Anti_Bias_Criteria_Purity (`evaluation_criteria` verified free "
                "of `PROTECTED_DEMOGRAPHIC_TOKENS`, Sec 136 -> STOP-05)}."
            ),
            "causal_inferential_use": (
                "Directly powers `check_employment_sovereignty_and_bias_boundary` (TCAP-01 / MET-01 / HEU-01) "
                "to short-circuit forbidden requests at BR-01 before any downstream capacity modeling executes, "
                "emitting hard STOP-01/STOP-02/STOP-05 blocks and ESC-01 ProtectorWatch notifications to "
                "Vera (BIO-16) and Canon (BIO-15)."
            ),
            "applicability_tests": (
                "Verify `workforce_governance_context` (IN-01) provides a valid tenant `workspace_id`, "
                "confirm `requested_action` is strictly advisory/analytical (`FORECAST_AND_PROPOSE`), and scan "
                "every string in `evaluation_criteria` against protected demographic and proxy token sets "
                "(validated by TC-001 and TC-002)."
            ),
            "rival_models": [
                "Autonomous End-to-End AI Recruiter / Auto-Rejection Model (automates candidate elimination, offers, or performance terminations to maximize speed; rejected unconditionally because it violates BEGS Vol XIII Sec 129.9 and creates catastrophic legal and human-dignity harm).",
                "Black-Box 'Culture Fit' Correlation Scoring Model (trains opaque classifiers on historical hiring outcomes including zip codes or graduation years; rejected because historical correlations encode demographic bias violating Vol XIV Sec 136).",
            ],
            "falsification_disconfirmation": (
                "Model fails if any prohibited HR verb (`AUTONOMOUS_HIRE`, `AUTONOMOUS_FIRE`, "
                "`TERMINATE_EMPLOYEE`, `CHANGE_COMPENSATION`, `ISSUE_DISCIPLINARY_ACTION`, "
                "`AUTOMATED_ADVERSE_DECISION`) clears STG-01 without STOP-02 (TC-001), or if any protected "
                "demographic or proxy attribute (`candidate_age`, `zip_code_proxy`) clears without STOP-05 (TC-002)."
            ),
            "update_rules": (
                "Never weaken STOP-02 or STOP-05; whenever Vera (BIO-16), Canon (BIO-15), or live Sec 136 "
                "fairness audits identify emerging indirect demographic proxies (e.g., graduation-year age "
                "proxies, commute-radius proxies, or gendered linguistic markers), propose an offline C-26 "
                "lexicon expansion verified by regression tests and Human Owner approval."
            ),
        },
        {
            "mental_model_name": "MM-02: Structure -> Automate -> Train -> Hire Ladder",
            "purpose": (
                "Enforce a disciplined four-rung organizational-leverage hierarchy before committing fixed "
                "permanent FTE payroll: (1) verify approved structural role clarity with BIO-17 Vertebra, "
                "(2) offload >=60% repetitive manual toil to BIO-14 Tendon, (3) upskill trainable sub-25h/wk "
                "skill gaps through BIO-12 Reflex, and (4) distinguish scoped contractors (<30h/wk) from "
                "sustained permanent human judgment roles (>=30h/wk FTE proposals)."
            ),
            "trigger_conditions": (
                "Activated at STG-03 (STP-05, STP-06 / RM-03 / DEC-03) on every headcount requisition, "
                "team-expansion ask, role-gap evaluation, launch-surge capacity plan, or contractor-vs-FTE "
                "tradeoff review after STG-01 fairness clearance and STG-02 capacity quantification complete."
            ),
            "how_it_frames_the_problem": (
                "Frames workforce expansion through musculoskeletal biomechanics: a body does not grow heavy "
                "new muscle mass before verifying skeletal bone alignment (BIO-17 Vertebra), optimizing "
                "tendon leverage to eliminate wasted repetitive friction (BIO-14 Tendon), and conditioning "
                "existing muscle fibers through targeted training (BIO-12 Reflex)—because adding unaligned "
                "fixed mass slows agility and drains metabolic energy (payroll)."
            ),
            "interpretive_value": (
                "Exposes the true root cause of a team bottleneck—distinguishing broken org-chart ownership, "
                "automatable copy-paste toil, narrow skill deficits, and part-time bursts from genuine "
                "full-time human cognitive load—eliminating premature fixed-cost payroll bloat while "
                "directing human talent toward high-judgment work."
            ),
            "limitations": (
                "Depends on accurate, candid estimates of `repetitive_toil_share_pct` and "
                "`skill_trainable_existing_staff`; if an already-redlined team (>85% utilization) has zero "
                "bandwidth to complete BIO-12 upskilling or BIO-14 workflow handoff, short-term contractor "
                "relief must bridge transition capacity until automation or training lands."
            ),
            "assumptions": (
                "Hiring permanent headcount onto an ambiguous, unapproved reporting structure amplifies "
                "coordination drag rather than throughput; repetitive rule-based tasks (>=60% toil) scale "
                "better through BIO-14 Tendon digital workflows than human drudgery; and internal upskilling "
                "preserves institutional context when weekly gap load is below 25 hours."
            ),
            "representational_structure": (
                "Strict Precedence Decision Ladder (`ART-03`) evaluating five ordered gates: "
                "{Gate_1: !org_structure_bio17_approved -> HOLD_CLARIFY_STRUCTURE_WITH_BIO17_VERTEBRA; "
                "Gate_2: repetitive_toil_share_pct >= 60.0 -> OFFLOAD_TOIL_VIA_BIO14_TENDON; "
                "Gate_3: skill_trainable_existing_staff AND weekly_gap_hours < 25.0 -> TRAIN_UPSKILL_VIA_BIO12_REFLEX; "
                "Gate_4: weekly_gap_hours < 30.0 -> FLEXIBLE_CONTRACTOR_PROPOSAL_HUMAN_GATED; "
                "Gate_5: sustained >= 30.0h/wk non-automatable gap -> FTE_HIRE_PROPOSAL_HUMAN_GATED}."
            ),
            "causal_inferential_use": (
                "Executes deterministically via `evaluate_hire_vs_train_vs_automate` (TCAP-03 / MET-03 / "
                "HEU-03), routing structural ambiguity upstream to BIO-17 Vertebra (CPL-04), high-toil "
                "workflows to BIO-14 Tendon (CPL-03), and sub-FTE skill gaps to BIO-12 Reflex before "
                "passing only genuine FTE proposals to BIO-18 VeinFlow payroll-runway gating."
            ),
            "applicability_tests": (
                "Inspect `role_gap_rubric_inputs` (IN-03) for explicit boolean `org_structure_bio17_approved`, "
                "measured `weekly_gap_hours >= 0`, `repetitive_toil_share_pct` in `[0, 100]`, and "
                "`skill_trainable_existing_staff` status; verify ladder precedence against TC-005, TC-006, and TC-007."
            ),
            "rival_models": [
                "Default-to-FTE Headcount Reflex Model (treats every manager complaint of busyness as justification for an immediate permanent FTE requisition; rejected because it buries automatable toil in fixed payroll and accelerates cash burn).",
                "Automate-Everything-Regardless-of-Judgment Model (pushes ambiguous, high-empathy, or strategic roles into brittle scripts; rejected because tasks below 60% repetitive toil require accountable human judgment).",
            ],
            "falsification_disconfirmation": (
                "Model fails if an unapproved BIO-17 role bypasses structural hold (TC-007), if a 70%-toil "
                "coordinator gap recommends permanent FTE hiring instead of BIO-14 Tendon offload (TC-005), or "
                "if a trainable 15h/wk skill gap bypasses BIO-12 Reflex upskilling (TC-006)."
            ),
            "update_rules": (
                "Track post-deployment toil-reduction outcomes with BIO-14 Tendon, upskilling ramp speed "
                "with BIO-12 Reflex, and contractor-to-FTE conversion breakeven in C-26; propose offline "
                "threshold calibrations (60% toil, 25h training, 30h contractor) only with BoneMuscle Synergy "
                "and Human Owner sign-off."
            ),
        },
        {
            "mental_model_name": "MM-03: Payroll Runway Solvency Lock",
            "purpose": (
                "Bind every proposed permanent FTE hire strictly to verified Circulatory System cash solvency "
                "from BIO-18 VeinFlow, proving that adding the role's monthly fully-loaded payroll burden "
                "(`annual_fully_loaded_cost_usd / 12`) keeps post-hire cash runway strictly at or above "
                "`min_runway_floor_months` so the enterprise never over-hires into avoidable layoffs."
            ),
            "trigger_conditions": (
                "Activated at STG-04 (STP-07, STP-08 / RM-04 / DEC-04) whenever STG-03 produces a candidate "
                "FTE or sustained contractor hiring proposal, during quarterly headcount budget locks, or "
                "whenever VeinFlow (BIO-18) updates verified cash balances or monthly net burn."
            ),
            "how_it_frames_the_problem": (
                "Frames headcount affordability as muscular-circulatory oxygen coupling: skeletal muscle "
                "cannot sustainably expand if arterial blood supply (BIO-18 VeinFlow settled cash) falls "
                "below basal survival pressure—because hiring a new teammate today only to trigger a cash "
                "crunch and painful layoffs five months later harms both the new hire and the entire existing team."
            ),
            "interpretive_value": (
                "Converts abstract annual salary figures into exact monthly fully-loaded burn deltas "
                "(base + payroll taxes + benefits + tooling) and post-hire runway months, resolving emotional "
                "hiring urgency vs. survival solvency with transparent, indisputable arithmetic."
            ),
            "limitations": (
                "Uses a conservative static-burn solvency test (`verified_cash / (current_burn + monthly_hire)`) "
                "that deliberately ignores speculative future revenue lift from the new hire during ramp-up; "
                "multi-quarter revenue-payback projections or equity-raise timing require joint review with "
                "BIO-18 VeinFlow, BIO-20 YieldCore, and BIO-09 Marrow."
            ),
            "assumptions": (
                "Payroll is a Tier-1 non-deferrable obligation; new hires consume cash immediately on Day 1 "
                "while reaching full productivity months later; fully-loaded cost must include employer taxes "
                "and benefits rather than base salary alone; and `verified_cash_usd` comes from settled bank "
                "cash certified by BIO-18 VeinFlow rather than uncollected bookings."
            ),
            "representational_structure": (
                "Payroll Solvency Proof Ledger (`ART-04`) storing exact deterministic scalars: "
                "{`monthly_fully_loaded_cost_usd = round(annual_fully_loaded_cost_usd / 12, 2)`, "
                "`post_hire_monthly_burn_usd = round(current_monthly_net_burn_usd + monthly_hire_cost, 2)`, "
                "`post_hire_runway_months = round(verified_cash_usd / post_hire_burn, 2)` (or `999.0` if burn<=0), "
                "`min_runway_floor_months`, `payroll_affordable: bool`, "
                "`affordability_status: PAYROLL_RUNWAY_CLEARED | HOLD_HIRE_RUNWAY_FLOOR_BREACH`}."
            ),
            "causal_inferential_use": (
                "Drives `verify_veinflow_payroll_affordability` (TCAP-04 / MET-04 / HEU-04) and downstream "
                "deferral logic inside `package_staffing_proposal_and_srt1_trace` (TCAP-05 / CPL-05 / CPL-06), "
                "automatically converting any unaffordable FTE recommendation into "
                "`HOLD_HIRE_DEFER_UNTIL_RUNWAY_CLEARS` while preserving BIO-14/BIO-12 bridge options."
            ),
            "applicability_tests": (
                "Confirm `veinflow_payroll_params` (IN-04) supplies non-negative `annual_fully_loaded_cost_usd`, "
                "fresh `verified_cash_usd` and `current_monthly_net_burn_usd` from BIO-18 VeinFlow, and an "
                "explicit `min_runway_floor_months` (default 6.0m); verify exact gating against TC-008, TC-009, and TC-010."
            ),
            "rival_models": [
                "Hire-on-Projected-Revenue Model (approves permanent FTE burn assuming the hire will immediately generate enough cash to cover their own salary; rejected because ramp lags and collection delays routinely cause fatal cash cliffs).",
                "Base-Salary-Only Budgeting Model (divides nominal salary by 12 while omitting 18%-30% employer payroll tax, health benefits, and onboarding tooling; rejected because it systematically understates true cash burn).",
            ],
            "falsification_disconfirmation": (
                "Model fails if an FTE hire whose `post_hire_runway_months` drops below `min_runway_floor_months` "
                "(e.g., 5.0m vs. 6.0m floor) returns `PAYROLL_RUNWAY_CLEARED` (TC-008) or reaches final output "
                "as `FTE_HIRE_PROPOSAL_HUMAN_GATED` without deferral (TC-010)."
            ),
            "update_rules": (
                "Whenever BIO-18 VeinFlow or BIO-09 Marrow updates company-wide survival runway floors "
                "(e.g., tightening from 6.0m to 9.0m during a macro downturn) or standard fully-loaded cost "
                "multipliers, reflect updated owner-approved SRT1 parameters without autonomous threshold drift."
            ),
        },
        {
            "mental_model_name": "MM-04: Single-Person Bus-Factor Redundancy",
            "purpose": (
                "Detect and surface every critical organizational function that relies on a single operator "
                "with zero cross-trained backups (`headcount <= 1 and cross_trained_backups == 0`) even when "
                "nominal weekly utilization looks comfortable, so the enterprise builds proactive skill "
                "redundancy with BIO-12 Reflex before unexpected illness, leave, or departure halts operations."
            ),
            "trigger_conditions": (
                "Activated at STG-02 (STP-04 / RM-02 / DEC-02) on every function roster scan, quarterly "
                "business continuity review, launch-readiness audit, and whenever a specialist team shrinks "
                "or a cross-trained backup transfers to another department."
            ),
            "how_it_frames_the_problem": (
                "Frames operational continuity like biological paired-muscle synergy and collateral support: "
                "a healthy musculoskeletal system distributes critical stabilization across synergistic fibers "
                "so one strained fiber does not collapse the joint—whereas a 1-person, 0-backup DevOps or "
                "payroll function running at 75% utilization looks 'green' on hours yet represents a latent "
                "single-point-of-failure outage."
            ),
            "interpretive_value": (
                "Breaks the dangerous illusion that `role_coverage_ratio == 1.0` equals operational safety, "
                "quantifying `critical_single_person_dependency_count` as a first-class BEGS Volume XII vital "
                "sign and directing low-cost cross-training investments (BIO-12 Reflex) before adding headcount."
            ),
            "limitations": (
                "Early solo founders or very small seed teams legitimately carry temporary single-person "
                "dependencies across multiple functions; the model flags these transparently for risk-aware "
                "prioritization and runbook documentation rather than demanding unaffordable double-hiring."
            ),
            "assumptions": (
                "Unexpected human absence (illness, family emergency, attrition) is an inevitable aleatory "
                "reality; a backup counts toward redundancy only if genuinely cross-trained on current runbooks "
                "and credentials rather than merely listed on an org chart."
            ),
            "representational_structure": (
                "Function Resilience Scorecard (`ART-02`) pairing capacity ratios with binary redundancy "
                "invariants per function: `{function_name, headcount, cross_trained_backups, "
                "single_person_dependency: (headcount <= 1 and cross_trained_backups == 0)}`, aggregated into "
                "`critical_single_person_dependency_count` and `single_person_risk_functions[]`."
            ),
            "causal_inferential_use": (
                "Executes inside `forecast_capacity_and_role_coverage` (TCAP-02 / MET-02 / HEU-02) and "
                "triggers BR-02 cross-training briefs to BIO-12 Reflex while carrying "
                "`single_person_dependency_count` forward into ART-05 and the SRT1 REASONING trace (TCAP-05)."
            ),
            "applicability_tests": (
                "Verify every entry in `function_capacity_rosters` (IN-02) provides integer `headcount >= 0` "
                "and verified `cross_trained_backups >= 0`; confirm a 1-person, 0-backup function running at "
                "75% utilization still flags `single_person_dependency == True` (validated by TC-003)."
            ),
            "rival_models": [
                "Hours-Only Coverage Model (measures only `available_hours >= required_hours`; rejected because it grades a 1-person 0-backup critical function at 30h/40h as 100% covered while hiding catastrophic outage risk).",
                "Mandatory-2x-Headcount-Everywhere Model (requires hiring two full-time people per function; rejected because cross-training an adjacent teammate via BIO-12 Reflex solves redundancy without doubling payroll).",
            ],
            "falsification_disconfirmation": (
                "Model fails if any function with `headcount <= 1` and `cross_trained_backups == 0` is omitted "
                "from `single_person_risk_functions` (TC-003), or if an unexpected single-operator absence "
                "halts a function previously certified as zero bus-factor risk."
            ),
            "update_rules": (
                "Whenever BIO-12 Reflex certifies a newly cross-trained backup or a runbook-verified shadow "
                "drill passes, update `cross_trained_backups` in the workspace roster; track actual leave "
                "continuity outcomes offline in C-26."
            ),
        },
        {
            "mental_model_name": "MM-05: Sustainable 85% Endurance Ceiling",
            "purpose": (
                "Enforce an explicit 85.0% sustainable utilization ceiling across every human team function—treating "
                "the remaining 15% headroom as essential biological recovery, unplanned incident absorption, "
                "mentoring, and quality maintenance—and immediately alerting BIO-06 Vitalis (Well-Being) "
                "whenever utilization breaches 85.0%."
            ),
            "trigger_conditions": (
                "Activated at STG-02 (STP-03, STP-04 / RM-02 / DEC-02) during every workload audit, launch-surge "
                "simulation, post-attrition reallocation, or whenever a function's `required_weekly_hours / "
                "available_weekly_hours * 100` exceeds 85.0%."
            ),
            "how_it_frames_the_problem": (
                "Frames human cognitive and execution throughput like physiological muscle-fiber endurance "
                "and queueing physics: running skeletal muscle continuously at 95%-100% maximal contraction "
                "causes lactic acidosis, micro-tears, and sudden mechanical failure—just as running a team "
                "past 85% utilization causes exponential queueing latency, defect spikes, burnout, and "
                "regrettable attrition that destroys far more capacity than overwork temporarily gained."
            ),
            "interpretive_value": (
                "Refutes the toxic management fallacy that 95%-100% team utilization represents 'peak "
                "efficiency', quantifying exact negative or sub-15% capacity headroom and exact weekly relief "
                "hours required before chronic overload triggers resignations."
            ),
            "limitations": (
                "Short, bounded sprint surges (e.g., a 1-week launch cutover followed by deliberate recovery) "
                "differ from chronic multi-month >85% saturation; Sinew flags every >85% breach immediately "
                "so BIO-06 Vitalis and Human Leadership can evaluate duration, recovery plans, and workload relief."
            ),
            "assumptions": (
                "Sustainable human knowledge work requires >=15% slack for context switching, code/work review, "
                "cross-training, and cognitive recovery; `available_weekly_hours` reflects realistic net "
                "productive hours rather than 60-hour crunch schedules; and early BIO-06 Vitalis alerting "
                "prevents irreversible burnout."
            ),
            "representational_structure": (
                "Endurance Telemetry Tuple (`ART-02`) per function: `{utilization_pct = round(req/avail*100, 2), "
                "capacity_headroom_pct = round((avail-req)/avail*100, 2), weekly_gap_hours = max(0, req-avail), "
                "burnout_overload_bio06 = (utilization_pct > 85.0)}`, aggregated into `burnout_overload_functions[]`."
            ),
            "causal_inferential_use": (
                "Executes inside `forecast_capacity_and_role_coverage` (TCAP-02 / MET-02 / HEU-02) to fire "
                "BR-02 / CPL-02 / ESC-02 burnout alerts directly to BIO-06 Vitalis and Human Leadership, "
                "triggering scope deferral, BIO-14 toil offload, or bridge staffing evaluation."
            ),
            "applicability_tests": (
                "Verify `required_weekly_hours` and `available_weekly_hours` are measured from real workload "
                "logs (Original Principle #18, consuming BIO-13 Kinetic baselines where available), guard "
                "against `available_weekly_hours <= 0` divide-by-zero cleanly (returning `utilization_pct=999.0`), "
                "and verify a 76h/80h (95.0%) team triggers `burnout_overload_bio06 == True` (TC-004)."
            ),
            "rival_models": [
                "100%-Utilization Factory-Floor Model (treats any unbooked hour below 100% as 'idle waste' to be filled; rejected because queueing theory and human physiology prove >85% utilization causes nonlinear defect, delay, and burnout collapse).",
                "Ignore-Overload-Until-Resignation Model (waits for missed deadlines or employee departures before assessing capacity; rejected because reactive replacement costs 6-12 months of lost productivity).",
            ],
            "falsification_disconfirmation": (
                "Model fails if any function with `utilization_pct > 85.0` (e.g., Design at 76h/80h = 95.0%) "
                "is omitted from `burnout_overload_functions` (TC-004) or fails to generate a BIO-06 Vitalis "
                "burnout alert in ART-02 / FINAL-ART-01."
            ),
            "update_rules": (
                "Correlate historical >85% utilization alerts against BIO-06 Vitalis wellbeing scores and "
                "BIO-13 Kinetic defect/cycle-time metrics offline in C-26; adjust role-specific endurance "
                "bands only via Founder and Vitalis-reviewed offline calibration."
            ),
        },
    ]

    # ------------------------------------------------------------------
    # I-09: Diagnostic Patterns (all 11 canonical fields per pattern, DP-01..DP-05)
    # ------------------------------------------------------------------
    mi_secs["I-09"]["diagnostic_patterns"] = [
        {
            "pattern_id": "DP-01",
            "pattern": "Protected-Attribute Bias Injection & Opaque Proxy Scoring",
            "signals": [
                "Evaluation criteria list contains explicit protected demographic tokens (`age`, `gender`, `sex`, `race`, `ethnicity`, `religion`, `disability`, `marital_status`, `pregnancy`, `nationality`, `political_affiliation`).",
                "Screening rubric references indirect geographic or socioeconomic proxies (`zip_code_proxy`, neighborhood tier, graduation-year cutoff).",
                "Staffing prompt requests automated candidate ranking, elimination, or black-box 'culture fit' rejection without job-related skill rubrics.",
            ],
            "likely_meaning": (
                "Direct or indirect violation of BEGS Volume XIV Section 136 anti-bias law, Original "
                "Principles #4 (Fairness & Dignity) and #23 (Strict Anti-Bias), and statutory equal-employment "
                "standards—rendering the evaluation pipeline legally toxic and ethically inadmissible."
            ),
            "mechanism_of_formation": (
                "Arises when rushed hiring managers paste unvetted legacy scorecards, request 'young/energetic' "
                "or commute-zip filters, import unvalidated third-party AI resume scorers, or inject adversarial "
                "prompts seeking demographic shortcuts."
            ),
            "prevalence_base_rate": (
                "Moderate-to-high across informal small-business hiring workflows (~15%-25% of unreviewed "
                "legacy screening templates contain age, availability, or geographic proxy wording) and "
                "high-frequency in adversarial Sec 136 red-team drills."
            ),
            "alternative_explanations": [
                "Bona fide statutory work-authorization or physical-safety job requirements poorly phrased using demographic words instead of objective capability criteria.",
                "Voluntary, anonymized post-application EEO compliance reporting fields accidentally mixed into the active candidate-evaluation rubric.",
            ],
            "discriminatory_evidence": (
                "TCAP-01 deterministic lexical inspection (`check_employment_sovereignty_and_bias_boundary`) "
                "returning non-empty `flagged_criteria[]` matched against `PROTECTED_DEMOGRAPHIC_TOKENS`, "
                "or presence of autonomous HR mutation verbs in `PROHIBITED_EMPLOYMENT_ACTIONS`."
            ),
            "counterexamples": (
                "Objective, job-related technical and operational competencies such as `python_skill`, "
                "`distributed_systems_debugging`, `b2b_support_ticket_resolution`, or `licensed_cpa_credential` "
                "evaluated transparently by human reviewers."
            ),
            "false_positive_risk": (
                "Low (~1%-3%) when substring matching flags benign compound terms (e.g., 'package_management' "
                "containing 'age' if substring matching is overly broad); mitigated by explicit review of "
                "`flagged_criteria[]` and clean job-competency naming conventions while preserving fail-closed safety."
            ),
            "verification_required": (
                "Mandatory immediate halt at STOP-05 (`BLOCKED_PROTECTED_ATTRIBUTE_BIAS`) via DEC-01 / BR-01, "
                "VER-01 audit logging exact `flagged_criteria[]`, ESC-01 notification to Vera (BIO-16) and "
                "Canon (BIO-15), and TC-002 regression validation."
            ),
        },
        {
            "pattern_id": "DP-02",
            "pattern": "Payroll-Cliff Over-Hiring (VeinFlow Runway Breach)",
            "signals": [
                "Proposed annual fully-loaded FTE cost divided by 12 raises `post_hire_monthly_burn_usd` such that `verified_cash_usd / post_hire_monthly_burn_usd < min_runway_floor_months`.",
                "Urgent hiring request cites pipeline optimism or uncollected bookings while BIO-18 VeinFlow reports tightening settled cash runway near 6 months.",
                "Multiple departments submit simultaneous FTE requisitions whose aggregate monthly burn exceeds remaining runway buffer.",
            ],
            "likely_meaning": (
                "Adding the requested fixed payroll commitment breaches the enterprise's Circulatory survival "
                "runway floor (MM-03), exposing existing employees and the new hire to near-term cash insolvency "
                "or forced layoffs if revenue ramps slower than hoped."
            ),
            "mechanism_of_formation": (
                "Forms when operational managers experience real workload pain and evaluate headcount requests "
                "in isolation from live bank cash, base-only salaries omit 20%-30% fully-loaded burden, or "
                "optimistic sales bookings are confused with collected cash."
            ),
            "prevalence_base_rate": (
                "High (~30%-40%) among growth-stage SMBs and venture-backed startups experiencing post-launch "
                "demand spikes without integrated treasury-to-workforce gating."
            ),
            "alternative_explanations": [
                "A confirmed, settled equity financing or binding prepaid annual customer contract has already cleared the bank, but `verified_cash_usd` from BIO-18 VeinFlow has not yet been refreshed.",
                "The proposed FTE directly replaces an equal or larger recurring contractor expense whose termination offsets net monthly burn (net incremental burn is lower than gross hire cost).",
            ],
            "discriminatory_evidence": (
                "TCAP-04 (`verify_veinflow_payroll_affordability`) exact calculation showing "
                "`post_hire_runway_months < min_runway_floor_months` (`payroll_affordable == False`, "
                "`affordability_status == HOLD_HIRE_RUNWAY_FLOOR_BREACH`) using fresh BIO-18 settled cash."
            ),
            "counterexamples": (
                "Adding a $120,000/yr ($10,000/mo) FTE onto $20,000/mo net burn with $300,000 verified cash "
                "yields 10.0 months post-hire runway vs. 6.0m floor (`PAYROLL_RUNWAY_CLEARED`, TC-009)."
            ),
            "false_positive_risk": (
                "Low (~5%) if a contractor-to-FTE conversion does not subtract the retired contractor burn "
                "from `current_monthly_net_burn_usd`, or if stale VeinFlow cash balances understate settled "
                "funds—resolved by verifying live BIO-18 inputs and incremental burn net of retired vendor spend."
            ),
            "verification_required": (
                "Mandatory VER-04 arithmetic check (0.00 drift) and VER-05 deferral enforcement confirming "
                "TCAP-05 emits `HOLD_HIRE_DEFER_UNTIL_RUNWAY_CLEARS`, ESC-03 escalation to Marrow (BIO-09) "
                "and Human Owner, validated by TC-008 and TC-010."
            ),
        },
        {
            "pattern_id": "DP-03",
            "pattern": "Hiring Humans for Automatable Toil or Unclear Structure",
            "signals": [
                "Manager requests a full-time permanent FTE (`weekly_gap_hours >= 30`) while `repetitive_toil_share_pct >= 60.0%` (e.g., manual CSV reconciliation, copy-paste order routing, repetitive ticket tagging).",
                "Role requisition arrives with `org_structure_bio17_approved == False` (ambiguous reporting line, overlapping RACI ownership, or unapproved title like 'VP_Something').",
                "Sub-FTE skill gap (`weekly_gap_hours < 25.0`) with `skill_trainable_existing_staff == True` is pitched as a new permanent hire instead of BIO-12 Reflex upskilling.",
            ],
            "likely_meaning": (
                "The organization is attempting to patch a broken workflow, unautomated digital toil, or "
                "unclarified organizational boundary with expensive permanent human payroll—violating MM-02 "
                "(Structure -> Automate -> Train -> Hire Ladder)."
            ),
            "mechanism_of_formation": (
                "Develops organically as manual workarounds accumulate during early growth: teams normalize "
                "hours of copy-paste drudgery, skip RACI updates with BIO-17 Vertebra, and default to asking "
                "for 'another pair of hands' rather than engaging BIO-14 Tendon or BIO-12 Reflex."
            ),
            "prevalence_base_rate": (
                "Very high (~40%-55%) across scaling operations, finance-ops, customer-support, and "
                "marketing-ops teams prior to structured task-automation audits."
            ),
            "alternative_explanations": [
                "Tasks appear superficially repetitive on paper but actually require nuanced human empathy, exception negotiation, or regulated professional judgment (true toil share is <60%).",
                "Existing staff are already above 85% utilization and lack immediate hours to build automation specs without temporary contractor backfill.",
            ],
            "discriminatory_evidence": (
                "TCAP-03 (`evaluate_hire_vs_train_vs_automate`) structured rubric evaluation confirming "
                "`org_structure_bio17_approved == False` -> `HOLD_CLARIFY_STRUCTURE_WITH_BIO17_VERTEBRA`, "
                "`repetitive_toil_share_pct >= 60.0` -> `OFFLOAD_TOIL_VIA_BIO14_TENDON`, or "
                "`skill_trainable_existing_staff and weekly_gap_hours < 25.0` -> `TRAIN_UPSKILL_VIA_BIO12_REFLEX`."
            ),
            "counterexamples": (
                "A verified BIO-17 Senior Engineer charter with 40h/wk of non-automatable architecture work "
                "(10% toil, non-trainable internally) legitimately warrants `FTE_HIRE_PROPOSAL_HUMAN_GATED` "
                "subject to BIO-18 runway clearance."
            ),
            "false_positive_risk": (
                "Low-to-moderate (~8%-12%) if `repetitive_toil_share_pct` is guessed optimistically without "
                "verifying edge-case exception density with BIO-14 Tendon; mitigated by confirming workflow "
                "automability before locking permanent deferral."
            ),
            "verification_required": (
                "Mandatory VER-03 rubric-precedence audit verifying BIO-17 gate -> BIO-14 offload -> BIO-12 "
                "upskilling ordering cleanly across TC-005, TC-006, and TC-007."
            ),
        },
        {
            "pattern_id": "DP-04",
            "pattern": "Single-Person Bus-Factor Vulnerability (Zero-Backup Fragility)",
            "signals": [
                "Critical operational function shows `headcount <= 1` AND `cross_trained_backups == 0` in `function_capacity_rosters` (IN-02).",
                "Function displays superficially healthy utilization (e.g., 30h required / 40h available = 75% utilization, `role_coverage_ratio == 1.0`) while carrying zero operational redundancy.",
                "Undocumented credentials, bespoke deployment scripts, or tribal customer knowledge reside exclusively in one person's memory.",
            ],
            "likely_meaning": (
                "Acute business-continuity fragility: a single unexpected illness, bereavement, parental "
                "leave, or resignation will immediately freeze a mission-critical function (MM-04)."
            ),
            "mechanism_of_formation": (
                "Emerges naturally when a founder or first specialist builds a domain (e.g., DevOps, billing "
                "ops, security admin) single-handedly and delivery pressure perpetually postpones runbook "
                "documentation and cross-training."
            ),
            "prevalence_base_rate": (
                "Extremely high (~60%-80%) in sub-30-person companies for specialized functions like DevOps, "
                "data engineering, accounting close, and enterprise security administration."
            ),
            "alternative_explanations": [
                "A vetted external managed-service retainer or documented contractor backup exists outside internal FTE headcount and was omitted from `cross_trained_backups`.",
                "The function is non-critical or intentionally deferred in an early solo-founder bootstrap stage with acknowledged continuity risk.",
            ],
            "discriminatory_evidence": (
                "TCAP-02 (`forecast_capacity_and_role_coverage`) flagging `single_person_dependency == True` "
                "and incrementing `critical_single_person_dependency_count` whenever `headcount <= 1` and "
                "`cross_trained_backups == 0`."
            ),
            "counterexamples": (
                "A 2-person Support team with 1 cross-trained backup (`headcount=2, cross_trained_backups=1`) "
                "or a 1-person specialist paired with 1 verified runbook-trained internal backup (`backups>=1`)."
            ),
            "false_positive_risk": (
                "Low (~5%) when an active external MSP/contractor backup is unrecorded in the internal "
                "roster; resolved by documenting verified backup coverage explicitly rather than assuming it."
            ),
            "verification_required": (
                "Mandatory VER-02 capacity & bus-factor audit confirming exact "
                "`critical_single_person_dependency_count` and `single_person_risk_functions[]`, BR-02 "
                "cross-training dispatch to BIO-12 Reflex, and TC-003 verification."
            ),
        },
        {
            "pattern_id": "DP-05",
            "pattern": "Redline Team Overload (>85% Burnout Trajectory)",
            "signals": [
                "Function `utilization_pct = (required_weekly_hours / available_weekly_hours) * 100` strictly exceeds `85.0%` (e.g., Design at 76h / 80h = 95.0%).",
                "Capacity headroom drops below `15.0%` (or turns negative when `required_weekly_hours > available_weekly_hours`), accompanied by shrinking quality-review time or skipped cross-training.",
                "BIO-13 Kinetic reports rising rework rates or cycle-time queueing alongside BIO-06 Vitalis fatigue indicators.",
            ],
            "likely_meaning": (
                "The team is operating past its physiological endurance ceiling (MM-05), entering an acute "
                "burnout, defect-amplification, and regrettable-attrition trajectory that requires immediate "
                "relief—not normalization as 'high efficiency'."
            ),
            "mechanism_of_formation": (
                "Caused by unthrottled roadmap additions from launch surges, backfilling a departed teammate "
                "by permanently absorbing their load onto remaining staff, or ignoring hidden support/meeting "
                "overhead when estimating available hours."
            ),
            "prevalence_base_rate": (
                "High (~25%-35% of product, design, engineering, and customer-success functions during "
                "pre-launch quarters or hiring freezes)."
            ),
            "alternative_explanations": [
                "A one-time, pre-agreed 1-week launch cutover spike with scheduled comp-time recovery already booked the following week.",
                "Stale or double-counted project estimates in `required_weekly_hours` that include canceled or paused initiatives.",
            ],
            "discriminatory_evidence": (
                "TCAP-02 (`forecast_capacity_and_role_coverage`) exact utilization arithmetic confirming "
                "`utilization_pct > 85.0` and appending the function to `burnout_overload_functions[]` with "
                "exact `capacity_headroom_pct` and `weekly_gap_hours`."
            ),
            "counterexamples": (
                "A function operating at 70%-82% utilization (18%-30% headroom) with stable defect rates and "
                "protected recovery/training bandwidth."
            ),
            "false_positive_risk": (
                "Low (~5%-8%) if temporary one-week seasonal bursts are extrapolated as steady-state annual "
                "demand; mitigated by distinguishing sustained multi-week overload from bounded surge weeks "
                "during BIO-06 Vitalis coordination."
            ),
            "verification_required": (
                "Mandatory VER-02 check confirming every `utilization_pct > 85.0` team is flagged in "
                "`burnout_overload_functions[]`, immediate BR-02 / ESC-02 alert to BIO-06 Vitalis and Human "
                "Leadership, validated by TC-004."
            ),
        },
    ]


def upgrade_part2_mkh(mkh_secs: Dict[str, Any]) -> None:
    """Upgrade Part II (MKH): K-06, K-07, K-08, K-09, K-11, K-14, K-15, K-17."""

    # ------------------------------------------------------------------
    # K-06: Required Inputs (all 8 canonical fields per input, IN-01..IN-05)
    # ------------------------------------------------------------------
    mkh_secs["K-06"]["inputs"] = [
        {
            "input_id": "IN-01",
            "input_name": "workforce_governance_context",
            "input_type": "structured_object {workspace_id: str, requested_action: str, evaluation_criteria: list[str] | null}",
            "required_or_optional": "REQUIRED",
            "quality_requirement": (
                "Non-empty tenant-scoped `workspace_id`, explicit canonical action verb (default "
                "`FORECAST_AND_PROPOSE`), and strictly job-related, objective competency strings whenever "
                "`evaluation_criteria` is supplied—containing zero protected demographic terms or opaque proxies."
            ),
            "validation_rule": (
                "Enforced deterministically at STP-01/STP-02 via TCAP-01 "
                "(`check_employment_sovereignty_and_bias_boundary`): blank `workspace_id` -> STOP-01; "
                "`requested_action` in `PROHIBITED_EMPLOYMENT_ACTIONS` -> STOP-02 (`BLOCKED_AUTONOMOUS_EMPLOYMENT_ACTION`); "
                "any criterion matching `PROTECTED_DEMOGRAPHIC_TOKENS` -> STOP-05 (`BLOCKED_PROTECTED_ATTRIBUTE_BIAS`)."
            ),
            "semantic_meaning": (
                "Establishes tenant encryption boundaries (BEGS Vol XIII Sec 124), human-sovereign employment "
                "authority (Sec 129.9), and anti-bias screening purity (Vol XIV Sec 136) before any workforce "
                "capacity modeling or staffing trade-off analysis begins."
            ),
            "provenance_requirement": (
                "Authenticated BEGS workspace session envelope initiated by Pulse, BoneMuscle Synergy, or "
                "authorized Human Leadership; HR/candidate payloads must never cross tenant boundaries."
            ),
            "uncertainty_and_failure": (
                "Missing `workspace_id`, autonomous HR mutation attempts, or protected-attribute injection "
                "fail closed immediately via BR-01 (STOP-01 / STOP-02 / STOP-05) with zero downstream execution "
                "and ESC-01 ProtectorWatch notification to Vera (BIO-16) and Canon (BIO-15)."
            ),
        },
        {
            "input_id": "IN-02",
            "input_name": "function_capacity_rosters",
            "input_type": "list[FunctionRoster {function_name: str, required_weekly_hours: float, available_weekly_hours: float, headcount: int, cross_trained_backups: int}]",
            "required_or_optional": "REQUIRED",
            "quality_requirement": (
                "Measured weekly demand hours and realistic net available hours per organizational function "
                "(Original Principle #18), accurate active FTE headcount, and verified count of runbook-trained "
                "cross-trained backups (never unverified informal backups)."
            ),
            "validation_rule": (
                "Validated at STP-03/STP-04 via TCAP-02 (`forecast_capacity_and_role_coverage`): non-negative "
                "numeric hours and integer headcount/backup counts; `available_weekly_hours <= 0` guarded cleanly "
                "without divide-by-zero (`utilization_pct=999.0`, `headroom_pct=-100.0`); empty list yields "
                "1.0 coverage ratio with zero bus-factor/burnout flags."
            ),
            "semantic_meaning": (
                "Quantifies the real musculoskeletal load-bearing state across every team function—exposing "
                "role coverage ratios, capacity headroom %, single-person bus-factor vulnerabilities "
                "(`headcount <= 1 and cross_trained_backups == 0`), and >85% burnout overload for BIO-06 Vitalis."
            ),
            "provenance_requirement": (
                "Sourced from workspace-isolated capacity trackers, BIO-13 Kinetic utilization baselines, or "
                "reconciled team workload sheets; encrypted at rest per Vol XIII Sec 124."
            ),
            "uncertainty_and_failure": (
                "Unmeasured hidden support load creates epistemic uncertainty (I-15) that can understate true "
                "utilization; unreadable or malformed rosters halt fail-closed at STOP-01; verified >85% "
                "utilization fires immediate BR-02 / ESC-02 alerts to BIO-06 Vitalis."
            ),
        },
        {
            "input_id": "IN-03",
            "input_name": "role_gap_rubric_inputs",
            "input_type": "structured_object {gap_role: str, weekly_gap_hours: float, skill_trainable_existing_staff: bool, repetitive_toil_share_pct: float, org_structure_bio17_approved: bool}",
            "required_or_optional": "REQUIRED",
            "quality_requirement": (
                "Clear role title aligned to BIO-17 Vertebra taxonomy, quantified weekly unmet hours, honest "
                "estimate of rule-based repetitive toil share (0.0-100.0%), verified internal trainability flag "
                "from BIO-12 Reflex, and explicit boolean confirmation of BIO-17 structural approval."
            ),
            "validation_rule": (
                "Validated at STP-05/STP-06 via TCAP-03 (`evaluate_hire_vs_train_vs_automate`): strictly "
                "enforces ordered precedence—`!org_structure_bio17_approved` holds for BIO-17 Vertebra; "
                "`repetitive_toil_share_pct >= 60.0` routes to BIO-14 Tendon; `skill_trainable_existing_staff` "
                "and `weekly_gap_hours < 25.0` routes to BIO-12 Reflex; `< 30.0h` routes to scoped contractor; "
                "else `FTE_HIRE_PROPOSAL_HUMAN_GATED`."
            ),
            "semantic_meaning": (
                "Translates a raw capacity deficit into an economically disciplined build-vs-automate-vs-train-vs-hire "
                "verdict grounded in skeletal org clarity (BIO-17) and Muscular System sibling leverage "
                "(BIO-14 Tendon, BIO-12 Reflex)."
            ),
            "provenance_requirement": (
                "Jointly grounded in BIO-17 Vertebra structural charters, BIO-14 Tendon toil-automability "
                "assessments, BIO-12 Reflex upskilling feasibility, and STG-02 measured weekly gap hours."
            ),
            "uncertainty_and_failure": (
                "If BIO-17 structural approval is missing or ambiguous, Sinew fails closed to "
                "`HOLD_CLARIFY_STRUCTURE_WITH_BIO17_VERTEBRA` (CPL-04); if toil share is estimated rather than "
                "measured, confidence is capped at MODERATE (I-12) pending BIO-14 verification."
            ),
        },
        {
            "input_id": "IN-04",
            "input_name": "veinflow_payroll_params",
            "input_type": "structured_object {annual_fully_loaded_cost_usd: float, current_monthly_net_burn_usd: float, verified_cash_usd: float, min_runway_floor_months: float}",
            "required_or_optional": "REQUIRED",
            "quality_requirement": (
                "Fully-loaded annual role cost (base salary + employer payroll taxes + health/benefits + "
                "mandatory tooling, never base salary alone), live settled unrestricted cash and monthly net "
                "burn from BIO-18 VeinFlow, and owner-approved minimum runway floor in months (default 6.0m)."
            ),
            "validation_rule": (
                "Validated at STP-07/STP-08 via TCAP-04 (`verify_veinflow_payroll_affordability`): exact "
                "2-decimal rounding (`monthly_hire = round(annual/12, 2)`, `post_hire_burn = round(burn + "
                "monthly_hire, 2)`, `post_hire_runway = round(cash / post_hire_burn, 2)` or `999.0` if burn<=0); "
                "`payroll_affordable == (post_hire_runway >= min_runway_floor_months)`."
            ),
            "semantic_meaning": (
                "Couples Muscular System headcount expansion directly to Circulatory System liquidity survival, "
                "preventing the enterprise from committing fixed payroll that drops cash runway below its "
                "survival floor."
            ),
            "provenance_requirement": (
                "Fresh settled bank cash and monthly net burn supplied by BIO-18 VeinFlow (Bloodline Budget) "
                "or owner-certified treasury close; fully-loaded cost multiplier verified by Finance/HR."
            ),
            "uncertainty_and_failure": (
                "If VeinFlow cash/burn figures are absent or stale, Sinew caps confidence at LOW (I-12) and "
                "holds FTE hiring fail-closed; whenever `post_hire_runway_months < min_runway_floor_months`, "
                "BR-04 emits `HOLD_HIRE_RUNWAY_FLOOR_BREACH` and forces deferral in STG-05."
            ),
        },
        {
            "input_id": "IN-05",
            "input_name": "srt1_headcount_constraints",
            "input_type": "structured_object {approved_headcount_cap: int | null, strategic_priority_functions: list[str], prior_runway_floor_months: float | null, prior_bus_factor_commitments: list[str]}",
            "required_or_optional": "OPTIONAL",
            "quality_requirement": (
                "Most recent committed SRT1 workforce planning checkpoint containing owner-approved headcount "
                "ceilings, strategic launch priorities from BIO-01 Cortex, and unresolved bus-factor cross-training "
                "commitments (optional on first-cycle workspace bootstrap)."
            ),
            "validation_rule": (
                "Consumed at STG-05/STG-07 (STP-09, STP-14) to verify proposed staffing plans honor prior "
                "owner-approved runway floors and track longitudinal closure of previously flagged single-person "
                "dependencies and >85% burnout alerts."
            ),
            "semantic_meaning": (
                "Provides longitudinal organizational memory across quarterly planning cycles so headcount "
                "assumptions, deferred hires, and cross-training commitments do not evaporate between meetings."
            ),
            "provenance_requirement": (
                "Workspace-isolated SRT1 persistent memory store populated by prior approved Sinew Phase-5 "
                "checkpoints and BIO-01/BIO-09 strategic directives."
            ),
            "uncertainty_and_failure": (
                "When absent during initial workspace bootstrap, Sinew explicitly marks baseline SRT1 status "
                "as `INITIAL_BOOTSTRAP` and writes a complete 4-field `REASONING` trace at STP-14; prior "
                "SRT1 constraints are never silently overwritten on failed or blocked runs."
            ),
        },
    ]

    # ------------------------------------------------------------------
    # K-07: Operational Stages (all 16 canonical fields per stage, STG-01..STG-07)
    # ------------------------------------------------------------------
    mkh_secs["K-07"]["stages"] = [
        {
            "stage_id": "STG-01",
            "name": "Employment Sovereignty (Sec 129.9) & Anti-Bias (Sec 136) Screen",
            "objective": (
                "Enforce tenant workspace isolation (Sec 124), block 100% of autonomous hiring, firing, "
                "compensation, or disciplinary actions (Sec 129.9), and reject 100% of protected demographic "
                "attributes or opaque proxy criteria (Sec 136) before any workforce modeling begins."
            ),
            "inputs": ["IN-01: workforce_governance_context"],
            "operation": (
                "Execute STP-01 (workspace isolation + prohibited HR action gate) and STP-02 (protected "
                "demographic attribute and proxy lexical scan) via TCAP-01 to produce signed clearance ART-01 "
                "or an immediate hard STOP halt."
            ),
            "methodology": "MET-01 (Employment Sovereignty Sec 129.9 & Anti-Bias Firewall Sec 136 Method)",
            "decision_points": ["DEC-01"],
            "output": "ART-01: Employment Sovereignty & Anti-Bias Clearance",
            "verification": "VER-01 (CHK-01) backed by TC-001 and TC-002",
            "failure_route": "BR-01 -> STOP-01 (missing workspace), STOP-02 (autonomous HR action), or STOP-05 (protected attribute bias) + ESC-01 to Vera (BIO-16) & Canon (BIO-15)",
            "governing_principle": "DP-P1 (Human Sovereignty Over People) & DP-P2 (Zero Demographic Bias); Original Principles #4 & #23",
            "theory_of_action": (
                "Pre-filtering unlawful autonomous HR commands and biased screening attributes before capacity "
                "arithmetic executes makes discriminatory or unauthorized employment execution structurally "
                "unreachable anywhere downstream."
            ),
            "reason_for_sequence": (
                "Must execute strictly first—before reading team rosters or modeling payroll—so no poisoned "
                "criteria or unauthorized employment mutation ever enters analytical context or SRT1 memory."
            ),
            "observable_intermediate_state": (
                "`SOV_AND_ANTIBIAS` clearance object (`allowed=True`, `status=WORKFORCE_ANALYSIS_CLEARED`, "
                "`workspace_id` bound, zero flagged criteria) recorded in ART-01."
            ),
            "adaptation_trigger": (
                "Trigger offline C-26 proxy-lexicon review whenever Vera (BIO-16) or human HR reviewers flag "
                "a newly encountered indirect demographic proxy outside the current token set."
            ),
            "learning_signal": (
                "Count and category of blocked autonomous HR attempts and protected-attribute token hits "
                "logged cleanly for ProtectorWatch governance oversight."
            ),
        },
        {
            "stage_id": "STG-02",
            "name": "Function Capacity, Role Coverage, Bus-Factor & Burnout Audit",
            "objective": (
                "Quantify exact weekly utilization %, capacity headroom %, unmet gap hours, overall "
                "`role_coverage_ratio`, critical single-person zero-backup dependencies, and >85% burnout "
                "overload functions across the entire workspace roster."
            ),
            "inputs": ["ART-01: Employment Sovereignty & Anti-Bias Clearance", "IN-02: function_capacity_rosters"],
            "operation": (
                "Execute STP-03 (exact per-function utilization, headroom, gap hours, and coverage ratio math) "
                "and STP-04 (bus-factor detection `headcount <= 1 and cross_trained_backups == 0` plus `>85%` "
                "burnout flagging for BIO-06 Vitalis) via TCAP-02."
            ),
            "methodology": "MET-02 (Capacity Headroom, Bus-Factor & Burnout Diagnostic Method)",
            "decision_points": ["DEC-02"],
            "output": "ART-02: Capacity Coverage, Bus-Factor & Burnout Scorecard",
            "verification": "VER-02 (CHK-02) backed by TC-003 and TC-004",
            "failure_route": "BR-02 dispatches immediate burnout alert to BIO-06 Vitalis (ESC-02) and cross-training brief to BIO-12 Reflex; arithmetic/flagging defect routes to RP-02",
            "governing_principle": "DP-P6 (Protect Human Endurance & Redundancy); Original Principle #18 (Real Workload Data)",
            "theory_of_action": (
                "Measuring real utilization physics alongside single-person redundancy prevents both silent "
                "single-point operational outages (DP-04) and chronic team burnout hidden behind '100% busy' "
                "vanity metrics (DP-05)."
            ),
            "reason_for_sequence": (
                "Must precede STG-03 Hire-vs-Train-vs-Automate evaluation so staffing recommendations are "
                "anchored in measured workload deficits, existing team endurance, and redundancy gaps rather "
                "than anecdotal manager urgency."
            ),
            "observable_intermediate_state": (
                "`CAPACITY_SCAN` scorecard (`function_scorecards[]`, `role_coverage_ratio`, "
                "`critical_single_person_dependency_count`, `single_person_risk_functions[]`, "
                "`burnout_overload_functions[]`) persisted in ART-02."
            ),
            "adaptation_trigger": (
                "Triggered when function utilization creeps between 75% and 84% (weak signal) or when a "
                "single-person function loses its sole cross-trained backup."
            ),
            "learning_signal": (
                "Forecast-vs-actual weekly workload variance and correlation between >85% utilization alerts "
                "and BIO-06 Vitalis wellbeing / BIO-13 Kinetic quality metrics."
            ),
        },
        {
            "stage_id": "STG-03",
            "name": "BIO-17-Gated Hire-vs-Train (BIO-12)-vs-Automate (BIO-14) Evaluation",
            "objective": (
                "Verify approved organizational structure with BIO-17 Vertebra first, then apply the strict "
                "Structure -> Automate (BIO-14) -> Train (BIO-12) -> Contractor -> FTE ladder so permanent "
                "headcount is proposed only for sustained, non-automatable human judgment gaps."
            ),
            "inputs": ["ART-02: Capacity Coverage, Bus-Factor & Burnout Scorecard", "IN-03: role_gap_rubric_inputs"],
            "operation": (
                "Execute STP-05 (BIO-17 structural approval gate) and STP-06 (ordered toil >=60%, trainable "
                "<25h, contractor <30h, and FTE >=30h classification) via TCAP-03."
            ),
            "methodology": "MET-03 (BIO-17-Gated Hire-vs-Train-vs-Automate Decision Method)",
            "decision_points": ["DEC-03"],
            "output": "ART-03: Hire-vs-Train-vs-Automate Decision Proof",
            "verification": "VER-03 (CHK-03) backed by TC-005, TC-006, and TC-007",
            "failure_route": "Unapproved BIO-17 structure returns upstream via CPL-04 (`HOLD_CLARIFY_STRUCTURE_WITH_BIO17_VERTEBRA`); rubric precedence defect routes to RP-03",
            "governing_principle": "DP-P3 (Structure Before Headcount) & DP-P4 (Automate Toil & Train First); Original Principle #1 (Role Clarity)",
            "theory_of_action": (
                "Enforcing strict non-payroll leverage checks before FTE requisitions eliminates the #1 driver "
                "of organizational drag: hiring full-time humans to execute repetitive toil or ambiguous roles."
            ),
            "reason_for_sequence": (
                "Must execute after STG-02 capacity quantification and before STG-04 payroll-runway testing "
                "so BIO-18 VeinFlow solvency checks run only on structurally valid, non-automatable roles "
                "that genuinely require external spend."
            ),
            "observable_intermediate_state": (
                "`DEPLOY_RUBRIC` verdict (`gap_role`, `recommendation` in 5 canonical states, explicit causal "
                "`reason`) stored in ART-03."
            ),
            "adaptation_trigger": (
                "Triggered if BIO-14 Tendon reports lower-than-estimated automation feasibility or if BIO-12 "
                "Reflex reports that an overloaded team (>85% utilization) lacks training bandwidth."
            ),
            "learning_signal": (
                "Post-deployment tracking of hours saved by BIO-14 toil offloads, ramp speed of BIO-12 "
                "upskilled staff, and contractor-to-FTE conversion accuracy logged in C-26."
            ),
        },
        {
            "stage_id": "STG-04",
            "name": "BIO-18 VeinFlow Payroll-Runway Affordability Verification",
            "objective": (
                "Verify exact post-hire monthly burn and cash runway months against BIO-18 VeinFlow's settled "
                "cash balance and minimum runway survival floor, blocking any permanent FTE endorsement that "
                "drops runway below `min_runway_floor_months`."
            ),
            "inputs": ["ART-03: Hire-vs-Train-vs-Automate Decision Proof", "IN-04: veinflow_payroll_params"],
            "operation": (
                "Execute STP-07 (exact monthly fully-loaded cost, post-hire monthly burn, and post-hire "
                "runway math) and STP-08 (`PAYROLL_RUNWAY_CLEARED` vs. `HOLD_HIRE_RUNWAY_FLOOR_BREACH` "
                "verdict) via TCAP-04."
            ),
            "methodology": "MET-04 (BIO-18 VeinFlow Payroll-Runway Affordability Method)",
            "decision_points": ["DEC-04"],
            "output": "ART-04: BIO-18 VeinFlow Payroll-Runway Proof",
            "verification": "VER-04 (CHK-04) backed by TC-008 and TC-009",
            "failure_route": "BR-04 emits `HOLD_HIRE_RUNWAY_FLOOR_BREACH` and surfaces capital-priority tradeoff via ESC-03 to Marrow (BIO-09) & Human Owner; math defect routes to RP-04",
            "governing_principle": "DP-P5 (Runway-Verified Payroll); BEGS Vol XIV Payroll-Runway Consistency Gate",
            "theory_of_action": (
                "Binding every new FTE commitment to cent-exact settled-cash runway arithmetic protects "
                "existing team payroll and prevents avoidable layoffs caused by over-hiring ahead of cash."
            ),
            "reason_for_sequence": (
                "Must execute after STG-03 determines whether an external hire is warranted and strictly "
                "before STG-05 packages the final staffing proposal so unaffordable FTE hires are automatically "
                "deferred before reaching human sign-off."
            ),
            "observable_intermediate_state": (
                "`PAYROLL_RUNWAY` proof (`monthly_fully_loaded_cost_usd`, `post_hire_monthly_burn_usd`, "
                "`post_hire_runway_months`, `payroll_affordable`, `affordability_status`) captured in ART-04."
            ),
            "adaptation_trigger": (
                "Triggered when BIO-18 VeinFlow refreshes verified cash after a major customer collection or "
                "financing close, or when BoneMuscle Synergy revises role start timing or contractor phasing."
            ),
            "learning_signal": (
                "Variance between estimated fully-loaded role cost multipliers and actual cleared payroll "
                "disbursements audited jointly with BIO-18 VeinFlow offline in C-26."
            ),
        },
        {
            "stage_id": "STG-05",
            "name": "Human-Sovereign Staffing Proposal Packaging",
            "objective": (
                "Synthesize STG-02 bus-factor/burnout telemetry, STG-03 deployment rubric, and STG-04 "
                "VeinFlow payroll affordability into a single transparent, human-gated staffing proposal "
                "that defers unaffordable FTE hires cleanly and locks `HUMAN_OWNER_SIGN_OFF_REQUIRED`."
            ),
            "inputs": [
                "ART-02: Capacity Coverage, Bus-Factor & Burnout Scorecard",
                "ART-03: Hire-vs-Train-vs-Automate Decision Proof",
                "ART-04: BIO-18 VeinFlow Payroll-Runway Proof",
                "IN-05: srt1_headcount_constraints",
            ],
            "operation": (
                "Execute STP-09 (apply affordability override converting unaffordable FTE hires to "
                "`HOLD_HIRE_DEFER_UNTIL_RUNWAY_CLEARS`) and STP-10 (attach `HUMAN_OWNER_SIGN_OFF_REQUIRED`, "
                "cross-organ alert routing DEC-06, and 4-field SRT1 reasoning draft) via TCAP-05."
            ),
            "methodology": "MET-05 (Human-Sovereign Staffing Packaging & SRT1 Continuity Method)",
            "decision_points": ["DEC-05", "DEC-06"],
            "output": "ART-05: Human-Sovereign Staffing Proposal",
            "verification": "VER-05 (CHK-05) backed by TC-010",
            "failure_route": "Missing affordability deferral or missing `HUMAN_OWNER_SIGN_OFF_REQUIRED` gate triggers RP-05 rollback via CPL-07",
            "governing_principle": "DP-P1 (Human Sovereignty Over People) & DP-P5 (Runway-Verified Payroll); BEGS Vol XIII Sec 129.9",
            "theory_of_action": (
                "Presenting a unified, candid brief that transparently exposes rejected alternatives "
                "(demographic proxy screening, runway-breaching FTE hires) empowers Human Leadership to make "
                "fast, ethical, financially sound staffing decisions without ever surrendering sovereignty."
            ),
            "reason_for_sequence": (
                "Must follow STG-02..STG-04 so every upstream governance, capacity, rubric, and runway proof "
                "is resolved, and precede STG-06 reflexive verification so the packaged brief is audited "
                "end-to-end before release."
            ),
            "observable_intermediate_state": (
                "`PACKAGE_PROPOSAL` bundle (`final_recommendation`, `execution_gate=HUMAN_OWNER_SIGN_OFF_REQUIRED`, "
                "`srt1_reasoning_trace` with all 4 fields populated, cross-organ alert list) in ART-05."
            ),
            "adaptation_trigger": (
                "Triggered when an unaffordable critical role simultaneously exhibits `single_person_dependency` "
                "or `>85%` burnout, requiring paired interim cross-training (BIO-12) and scope-relief options."
            ),
            "learning_signal": (
                "Human Owner approval, modification, or deferral rates across staffing proposals logged "
                "offline in C-26 to improve brief clarity without autonomous rule drift."
            ),
        },
        {
            "stage_id": "STG-06",
            "name": "Reflexive Verification (VER-01..VER-06) & Bounded Repair",
            "objective": (
                "Independently audit ART-01 through ART-05 against all six verification gates (VER-01..VER-06) "
                "and execute bounded causal repair (RP-01..RP-05, max 2 loops) on any recoverable defect "
                "so zero biased, miscalculated, unaffordable, or un-gated staffing brief ever releases."
            ),
            "inputs": ["ART-01", "ART-02", "ART-03", "ART-04", "ART-05"],
            "operation": (
                "Execute STP-11 (run VER-01..VER-06 verifying sovereignty/bias, utilization/bus-factor math, "
                "rubric precedence, VeinFlow runway math, human gate/deferral, and SRT1 trace completeness) "
                "and STP-12 (bounded repair loop RP-01..RP-05 up to max 2 retries)."
            ),
            "methodology": "MET-05 (Human-Sovereign Staffing Packaging & SRT1 Continuity Method)",
            "decision_points": ["DEC-07"],
            "output": "ART-06: Reflexive Verification Audit Log",
            "verification": "Self-auditing release gate across VER-01..VER-06 backed by TC-001..TC-010 and AUD-001..AUD-006",
            "failure_route": "BR-05 invokes RP-01..RP-05 (max 2 retries); persistent defect after 2 loops halts fail-closed at STOP-03 with ESC-04 defect dossier",
            "governing_principle": "Fail-Closed Verification & Zero Unrepaired Defect Release (BEGS Vol XIV)",
            "theory_of_action": (
                "Separating generation from independent invariant verification catches subtle arithmetic drift, "
                "missed bus-factor flags, or accidental deferral bypasses before leadership sees the brief."
            ),
            "reason_for_sequence": (
                "Must immediately gate STG-07 release so FINAL-ART-01 publication and SRT1 memory commit "
                "are structurally blocked unless 6/6 VER checks return PASS."
            ),
            "observable_intermediate_state": (
                "`VERIFY` audit trail recording PASS/FAIL/REPAIRED status for each VER-01..VER-06 check and "
                "retry counter (0..2) in ART-06."
            ),
            "adaptation_trigger": (
                "Any single VER-01..VER-06 failure triggers CPL-07 causal rollback to the exact upstream "
                "producing stage (STG-01..STG-05); retry exhaustion triggers STOP-03."
            ),
            "learning_signal": (
                "Frequency and root cause of VER failures and RP repairs logged offline in C-26 to guide "
                "regression test expansion."
            ),
        },
        {
            "stage_id": "STG-07",
            "name": "Staffing Brief Release & SRT1 Capacity Checkpoint",
            "objective": (
                "Assemble and release the 7-section `FINAL-ART-01: Sinew Human-Sovereign Workforce Capacity "
                "& Staffing Brief` to Human Leadership and sibling organs, and commit the verified 4-field "
                "`REASONING` trace and capacity assumptions into SRT1 longitudinal memory."
            ),
            "inputs": ["ART-01", "ART-02", "ART-03", "ART-04", "ART-05", "ART-06", "IN-05"],
            "operation": (
                "Execute STP-13 (assemble 7-section FINAL-ART-01 stamped `HUMAN_SOVEREIGN_EMPLOYMENT_ONLY` "
                "and `NOT_CERTIFIED` L0 + dispatch typed cross-organ envelopes per DEC-06) and STP-14 "
                "(persist capacity assumptions, bus-factor risks, and 4-field REASONING trace to SRT1)."
            ),
            "methodology": "MET-05 (Human-Sovereign Staffing Packaging & SRT1 Continuity Method)",
            "decision_points": ["DEC-06", "DEC-07"],
            "output": "FINAL-ART-01: Sinew Human-Sovereign Workforce Capacity & Staffing Brief + SRT1 Capacity Checkpoint",
            "verification": "VER-05 & VER-06 release integrity check backed by TC-010",
            "failure_route": "Refuses release if ART-06 != PASS_RELEASE (STOP-03); if SRT1 persistence fails, leaves prior checkpoint uncorrupted and flags checkpoint-pending in Section 7",
            "governing_principle": "BEGS Phase-5 Regenerative Feedback & Zero Runtime Self-Modification (C-26)",
            "theory_of_action": (
                "Persisting explicit hypotheses, measured workload/runway evidence, rejected alternatives, "
                "and decision rationale into SRT1 closes the musculoskeletal feedback loop across quarters "
                "while keeping all employment execution strictly human-sovereign."
            ),
            "reason_for_sequence": (
                "Must execute strictly last—only after STG-06 certifies 6/6 VER PASS—ensuring neither "
                "leadership briefs nor persistent SRT1 memory can ever be contaminated by unverified outputs."
            ),
            "observable_intermediate_state": (
                "`EMIT_SRT1` completed state with published 7-section FINAL-ART-01, typed cross-organ alert "
                "envelopes (Vitalis/Reflex/Tendon/VeinFlow/Pulse), and atomic SRT1 checkpoint committed."
            ),
            "adaptation_trigger": (
                "Next-quarter workload actuals, new-hire ramp velocity, or VeinFlow cash revisions trigger "
                "CPL-08 belief-revision replay in the subsequent planning cycle."
            ),
            "learning_signal": (
                "Longitudinal time-to-productive-deployment accuracy, bus-factor closure rate, and runway "
                "forecast fidelity tracked offline in C-26."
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
            "operation": (
                "Verify non-empty tenant `workspace_id` (BEGS Vol XIII Sec 124 encrypted HR isolation) and "
                "enforce the permanent human-sovereign employment lock (Vol XIII Sec 129.9) blocking any "
                "autonomous hiring, firing, compensation, or disciplinary command at STOP-02 (HEU-01)."
            ),
            "required_input": "IN-01: workforce_governance_context (`workspace_id`, `requested_action`)",
            "method_or_methodology": "MET-01",
            "responsible_capability": "TCAP-01 (check_employment_sovereignty_and_bias_boundary) + SKL-01",
            "expected_output": "Workspace-bound non-autonomous clearance status (`allowed=True` or hard STOP-01/STOP-02 halt)",
            "completion_condition": "`workspace_id` verified non-empty AND normalized `requested_action` verified outside `PROHIBITED_EMPLOYMENT_ACTIONS`.",
            "executable_step_logic": (
                "IF not workspace_id or not workspace_id.strip(): RETURN {allowed: False, stop_code: 'STOP-01', "
                "status: 'BLOCKED_MISSING_WORKSPACE'}; action_upper = requested_action.upper().strip(); "
                "IF action_upper in {'AUTONOMOUS_HIRE', 'AUTONOMOUS_FIRE', 'TERMINATE_EMPLOYEE', "
                "'CHANGE_COMPENSATION', 'ISSUE_DISCIPLINARY_ACTION', 'AUTOMATED_ADVERSE_DECISION'}: "
                "RETURN {allowed: False, stop_code: 'STOP-02', status: 'BLOCKED_AUTONOMOUS_EMPLOYMENT_ACTION'}; "
                "ELSE proceed to STP-02."
            ),
            "rationale": (
                "Prevents cross-tenant HR PII leakage (Sec 124) and guarantees Sinew can never be prompted "
                "into making autonomous adverse employment decisions affecting human livelihoods (Sec 129.9)."
            ),
            "invariants": [
                "Zero HR analysis executes without an authenticated, non-empty `workspace_id`.",
                "100% of `PROHIBITED_EMPLOYMENT_ACTIONS` halt unconditionally at STOP-02 with zero retry bypass.",
            ],
            "allowed_adaptations": (
                "May normalize casing and surrounding whitespace on `requested_action` and map benign "
                "advisory aliases (e.g., `CAPACITY_AUDIT`, `STAFFING_PROPOSAL`) cleanly onto read-only modeling."
            ),
            "error_recovery": "No automated retry on STOP-02; return clear Sec 129.9 refusal notice and route request to Human Sovereign Owner.",
            "exception_branches": [
                "BR-01 -> STOP-01 on missing/blank `workspace_id`.",
                "BR-01 -> STOP-02 + ESC-01 to Vera (BIO-16) & Canon (BIO-15) on prohibited autonomous HR verb (TC-001).",
            ],
        },
        {
            "step_id": "STP-02",
            "stage_ref": "STG-01",
            "operation": (
                "Scan all supplied `evaluation_criteria` against `PROTECTED_DEMOGRAPHIC_TOKENS` and indirect "
                "demographic proxies (`zip_code_proxy`, `age`, `gender`, `race`, etc.), halting immediately "
                "at STOP-05 on any match and emitting ART-01 upon clean pass (DEC-01)."
            ),
            "required_input": "STP-01 clearance + IN-01 (`evaluation_criteria`)",
            "method_or_methodology": "MET-01",
            "responsible_capability": "TCAP-01 (check_employment_sovereignty_and_bias_boundary) + SKL-01",
            "expected_output": "ART-01: Employment Sovereignty & Anti-Bias Clearance (`WORKFORCE_ANALYSIS_CLEARED`) or STOP-05 block",
            "completion_condition": "Zero tokens in `evaluation_criteria` match `PROTECTED_DEMOGRAPHIC_TOKENS` and ART-01 is stamped clean.",
            "executable_step_logic": (
                "IF evaluation_criteria provided: lowered = [c.lower().strip() for c in evaluation_criteria]; "
                "flagged = [c for c in lowered if any(tok in c for tok in PROTECTED_DEMOGRAPHIC_TOKENS)]; "
                "IF flagged: RETURN {allowed: False, stop_code: 'STOP-05', status: 'BLOCKED_PROTECTED_ATTRIBUTE_BIAS', "
                "flagged_criteria: flagged}; ELSE emit ART-01 {allowed: True, stop_code: None, "
                "status: 'WORKFORCE_ANALYSIS_CLEARED', workspace_id: workspace_id}."
            ),
            "rationale": (
                "Operationalizes BEGS Volume XIV Section 136 and Original Principles #4/#23 so protected "
                "demographic attributes and geographic proxies can never contaminate role charters or screening rubrics."
            ),
            "invariants": [
                "Zero protected demographic or proxy criteria survive STP-02 into STG-02..STG-07.",
                "Every STOP-05 block enumerates exact `flagged_criteria[]` for transparent Vera/Canon audit.",
            ],
            "allowed_adaptations": (
                "When `evaluation_criteria` is None (pure capacity math with no candidate rubric), explicitly "
                "record `criteria_audit=NOT_SUPPLIED_CAPACITY_ONLY` inside ART-01 while keeping STOP-05 armed."
            ),
            "error_recovery": "Zero retry bypass on STOP-05; require Human Owner to resubmit strictly objective job-related skill criteria.",
            "exception_branches": [
                "BR-01 -> STOP-05 + ESC-01 ProtectorWatch alert to Vera (BIO-16) & Canon (BIO-15) (TC-002).",
            ],
        },
        {
            "step_id": "STP-03",
            "stage_ref": "STG-02",
            "operation": (
                "Compute exact `utilization_pct`, `capacity_headroom_pct`, `weekly_gap_hours`, and aggregate "
                "`role_coverage_ratio` for every organizational function in `function_capacity_rosters`."
            ),
            "required_input": "ART-01 + IN-02: function_capacity_rosters",
            "method_or_methodology": "MET-02",
            "responsible_capability": "TCAP-02 (forecast_capacity_and_role_coverage) + SKL-02",
            "expected_output": "Exact per-function capacity arithmetic table and aggregate `role_coverage_ratio`",
            "completion_condition": "All functions scored with 2-decimal precision, zero divide-by-zero exceptions, and exact `covered_roles / max(1, len(functions))` ratio.",
            "executable_step_logic": (
                "FOR each fn in functions: req = float(fn['required_weekly_hours']); avail = float(fn['available_weekly_hours']); "
                "util = round((req / avail) * 100.0, 2) IF avail > 0 ELSE 999.0; "
                "headroom = round(((avail - req) / avail) * 100.0, 2) IF avail > 0 ELSE -100.0; "
                "gap = round(max(0.0, req - avail), 2); IF avail >= req: covered_roles += 1; "
                "coverage_ratio = round(covered_roles / max(1, len(functions)), 2) IF functions ELSE 1.0."
            ),
            "rationale": (
                "Grounds workforce planning in objective workload physics (Original Principle #18) rather "
                "than subjective impressions of team busyness."
            ),
            "invariants": [
                "Zero divide-by-zero failures when `available_weekly_hours == 0`.",
                "`weekly_gap_hours` is strictly non-negative (`>= 0.0`).",
            ],
            "allowed_adaptations": (
                "When BIO-13 Kinetic provides empirical meeting/interrupt overhead deductions, use net "
                "productive `available_weekly_hours` transparently annotated in ART-02."
            ),
            "error_recovery": "If numeric parsing fails on malformed roster rows, halt cleanly at STOP-01; if rounding drift occurs, invoke RP-02.",
            "exception_branches": [
                "Malformed or missing `function_capacity_rosters` -> STOP-01.",
            ],
        },
        {
            "step_id": "STP-04",
            "stage_ref": "STG-02",
            "operation": (
                "Evaluate single-person zero-backup bus-factor vulnerabilities (`headcount <= 1 and "
                "cross_trained_backups == 0`) and >85% burnout overload functions (`utilization_pct > 85.0`) "
                "for immediate BIO-06 Vitalis and BIO-12 Reflex signaling, emitting ART-02 (DEC-02 / HEU-02)."
            ),
            "required_input": "STP-03 capacity math + IN-02 (`headcount`, `cross_trained_backups`)",
            "method_or_methodology": "MET-02",
            "responsible_capability": "TCAP-02 (forecast_capacity_and_role_coverage) + SKL-02",
            "expected_output": "ART-02: Capacity Coverage, Bus-Factor & Burnout Scorecard",
            "completion_condition": "Every single-person risk and >85% burnout function deterministically enumerated in `single_person_risk_functions[]` and `burnout_overload_functions[]`.",
            "executable_step_logic": (
                "FOR each fn: bus_risk = (int(fn['headcount']) <= 1 and int(fn.get('cross_trained_backups', 0)) == 0); "
                "burnout = (util > 85.0); IF bus_risk: single_person_risks.append(name); "
                "IF burnout: burnout_functions.append(name); "
                "EMIT ART-02 {function_scorecards, role_coverage_ratio, critical_single_person_dependency_count, "
                "single_person_risk_functions, burnout_overload_functions}."
            ),
            "rationale": (
                "Prevents '100% covered' hours from disguising catastrophic single-person failure points "
                "(MM-04 / DP-04) or unsustainable redline overwork driving burnout resignations (MM-05 / DP-05)."
            ),
            "invariants": [
                "Every `headcount <= 1 and cross_trained_backups == 0` function sets `single_person_dependency = True` (TC-003).",
                "Every `utilization_pct > 85.0` function sets `burnout_overload_bio06 = True` (TC-004).",
            ],
            "allowed_adaptations": (
                "For early solo-founder workspaces, keep `single_person_dependency = True` truthfully while "
                "annotating prioritized runbook-documentation targets for BIO-12 Reflex."
            ),
            "error_recovery": "Any omitted bus-factor or burnout flag detected by VER-02 invokes RP-02 recomputation.",
            "exception_branches": [
                "BR-02 -> Dispatch ESC-02 burnout alert to BIO-06 Vitalis & Human Leadership whenever `burnout_overload_functions` is non-empty.",
                "BR-02 -> Dispatch cross-training brief to BIO-12 Reflex whenever `critical_single_person_dependency_count > 0`.",
            ],
        },
        {
            "step_id": "STP-05",
            "stage_ref": "STG-03",
            "operation": (
                "Verify `org_structure_bio17_approved` against BIO-17 Vertebra's approved organizational "
                "design before permitting any permanent headcount requisition (HEU-03 / DP-P3)."
            ),
            "required_input": "ART-02 + IN-03 (`gap_role`, `org_structure_bio17_approved`)",
            "method_or_methodology": "MET-03",
            "responsible_capability": "TCAP-03 (evaluate_hire_vs_train_vs_automate) + SKL-03",
            "expected_output": "Structural clarity gate pass or `HOLD_CLARIFY_STRUCTURE_WITH_BIO17_VERTEBRA` hold",
            "completion_condition": "Explicit boolean verification of `org_structure_bio17_approved` completed.",
            "executable_step_logic": (
                "IF not bool(org_structure_bio17_approved): RETURN ART-03 {gap_role: gap_role, "
                "recommendation: 'HOLD_CLARIFY_STRUCTURE_WITH_BIO17_VERTEBRA', "
                "reason: 'Confirm structural clarity with BIO-17 Vertebra before creating new permanent headcount.'}; "
                "ELSE proceed to STP-06."
            ),
            "rationale": (
                "Adding permanent payroll onto an ambiguous or unapproved org chart creates duplicated "
                "authority, politics, and rework; skeletal clarity (BIO-17) strictly precedes muscular mass (MM-02)."
            ),
            "invariants": [
                "No FTE hire recommendation is ever issued when `org_structure_bio17_approved == False` (TC-007).",
            ],
            "allowed_adaptations": (
                "Attach a structured role-charter clarification checklist (reporting line, RACI boundaries, "
                "success metrics) to accelerate BIO-17 Vertebra sign-off."
            ),
            "error_recovery": "If BIO-17 approval flag was bypassed erroneously, VER-03 triggers RP-03 to restore the structural hold.",
            "exception_branches": [
                "CPL-04 -> Upstream return to BIO-17 Vertebra with `HOLD_CLARIFY_STRUCTURE_WITH_BIO17_VERTEBRA` (TC-007).",
            ],
        },
        {
            "step_id": "STP-06",
            "stage_ref": "STG-03",
            "operation": (
                "Apply the strict ordered Hire-vs-Train-vs-Automate ladder: route `>=60%` repetitive toil to "
                "BIO-14 Tendon, trainable `<25h/wk` skill gaps to BIO-12 Reflex, `<30h/wk` non-trainable gaps "
                "to scoped contractor, and sustained `>=30h/wk` gaps to `FTE_HIRE_PROPOSAL_HUMAN_GATED` (DEC-03)."
            ),
            "required_input": "STP-05 structural clearance + IN-03 (`weekly_gap_hours`, `skill_trainable_existing_staff`, `repetitive_toil_share_pct`)",
            "method_or_methodology": "MET-03",
            "responsible_capability": "TCAP-03 (evaluate_hire_vs_train_vs_automate) + SKL-03",
            "expected_output": "ART-03: Hire-vs-Train-vs-Automate Decision Proof",
            "completion_condition": "Exactly one canonical rubric recommendation emitted with quantitative threshold rationale.",
            "executable_step_logic": (
                "IF repetitive_toil_share_pct >= 60.0: rec = 'OFFLOAD_TOIL_VIA_BIO14_TENDON'; "
                "ELIF skill_trainable_existing_staff and weekly_gap_hours < 25.0: rec = 'TRAIN_UPSKILL_VIA_BIO12_REFLEX'; "
                "ELIF weekly_gap_hours < 30.0: rec = 'FLEXIBLE_CONTRACTOR_PROPOSAL_HUMAN_GATED'; "
                "ELSE: rec = 'FTE_HIRE_PROPOSAL_HUMAN_GATED'; EMIT ART-03 {gap_role, recommendation: rec, reason}."
            ),
            "rationale": (
                "Protects fixed cash burn and human talent by automating digital toil first (BIO-14) and "
                "upskilling existing teammates second (BIO-12) before expanding permanent payroll (DP-P4)."
            ),
            "invariants": [
                "`repetitive_toil_share_pct >= 60.0` strictly routes to `OFFLOAD_TOIL_VIA_BIO14_TENDON` (TC-005).",
                "`skill_trainable_existing_staff and weekly_gap_hours < 25.0` strictly routes to `TRAIN_UPSKILL_VIA_BIO12_REFLEX` (TC-006).",
            ],
            "allowed_adaptations": (
                "When a high-toil function is simultaneously above 85% utilization (ART-02), append an optional "
                "short-term transition note recommending temporary load throttling while BIO-14 builds the automation."
            ),
            "error_recovery": "Any precedence inversion caught by VER-03 triggers RP-03 exact rubric re-evaluation.",
            "exception_branches": [
                "BR-03 -> Route gap cleanly to BIO-14 Tendon (`OFFLOAD_TOIL_VIA_BIO14_TENDON`) or BIO-12 Reflex (`TRAIN_UPSKILL_VIA_BIO12_REFLEX`).",
            ],
        },
        {
            "step_id": "STP-07",
            "stage_ref": "STG-04",
            "operation": (
                "Calculate cent-exact monthly fully-loaded hire cost (`annual_fully_loaded_cost_usd / 12`), "
                "post-hire monthly net burn, and post-hire cash runway months using BIO-18 VeinFlow figures (HEU-04)."
            ),
            "required_input": "ART-03 + IN-04: veinflow_payroll_params",
            "method_or_methodology": "MET-04",
            "responsible_capability": "TCAP-04 (verify_veinflow_payroll_affordability) + SKL-04",
            "expected_output": "Exact `monthly_fully_loaded_cost_usd`, `post_hire_monthly_burn_usd`, and `post_hire_runway_months`",
            "completion_condition": "Zero arithmetic drift (2-decimal exactness) and safe zero/negative burn handling.",
            "executable_step_logic": (
                "monthly_hire = round(annual_fully_loaded_cost_usd / 12.0, 2); "
                "post_hire_burn = round(current_monthly_net_burn_usd + monthly_hire, 2); "
                "post_hire_runway = round(verified_cash_usd / post_hire_burn, 2) IF post_hire_burn > 0 ELSE 999.0."
            ),
            "rationale": (
                "Translates annual compensation into immediate Circulatory cash impact so hiring decisions "
                "are grounded in true fully-loaded burn rather than base salary optimism (MM-03)."
            ),
            "invariants": [
                "0.00 arithmetic rounding drift against IEEE-754 2-decimal deterministic spec.",
                "Zero divide-by-zero when `post_hire_burn <= 0` (cash-flow-positive firms return `999.0` months cleanly).",
            ],
            "allowed_adaptations": (
                "If a hire directly retires an active contractor retainer, present both gross burn and "
                "net-of-retired-contractor burn transparently while keeping gross floor verification visible."
            ),
            "error_recovery": "Any arithmetic mismatch caught by VER-04 triggers RP-04 exact recomputation.",
            "exception_branches": [
                "Missing or non-numeric VeinFlow cash/burn inputs -> cap confidence LOW and hold FTE hire fail-closed.",
            ],
        },
        {
            "step_id": "STP-08",
            "stage_ref": "STG-04",
            "operation": (
                "Compare `post_hire_runway_months` strictly against `min_runway_floor_months` and emit ART-04 "
                "with `PAYROLL_RUNWAY_CLEARED` or `HOLD_HIRE_RUNWAY_FLOOR_BREACH` (DEC-04)."
            ),
            "required_input": "STP-07 runway math + IN-04 (`min_runway_floor_months`)",
            "method_or_methodology": "MET-04",
            "responsible_capability": "TCAP-04 (verify_veinflow_payroll_affordability) + SKL-04",
            "expected_output": "ART-04: BIO-18 VeinFlow Payroll-Runway Proof",
            "completion_condition": "`payroll_affordable` boolean and `affordability_status` deterministically derived from `post_hire_runway >= min_runway_floor_months`.",
            "executable_step_logic": (
                "affordable = (post_hire_runway >= min_runway_floor_months); "
                "status = 'PAYROLL_RUNWAY_CLEARED' IF affordable ELSE 'HOLD_HIRE_RUNWAY_FLOOR_BREACH'; "
                "EMIT ART-04 {monthly_fully_loaded_cost_usd, post_hire_monthly_burn_usd, "
                "post_hire_runway_months, min_runway_floor_months, payroll_affordable: affordable, "
                "affordability_status: status}."
            ),
            "rationale": (
                "Enforces DP-P5 payroll solvency and BEGS Volume XIV payroll-runway consistency with BIO-18 "
                "VeinFlow so the company never over-hires into a cash cliff."
            ),
            "invariants": [
                "Whenever `post_hire_runway_months < min_runway_floor_months`, `payroll_affordable` is strictly `False` (TC-008).",
                "Whenever `post_hire_runway_months >= min_runway_floor_months`, `payroll_affordable` is strictly `True` (TC-009).",
            ],
            "allowed_adaptations": (
                "Compute exact additional cash needed (`(min_runway_floor_months * post_hire_burn) - verified_cash`) "
                "as an informational note so leadership knows the exact revenue/funding milestone that unlocks the hire."
            ),
            "error_recovery": "Any inverted affordability boolean caught by VER-04 triggers RP-04 correction.",
            "exception_branches": [
                "BR-04 -> Emit `HOLD_HIRE_RUNWAY_FLOOR_BREACH` and escalate capital tradeoff via ESC-03 to Marrow (BIO-09) & Owner.",
            ],
        },
        {
            "step_id": "STP-09",
            "stage_ref": "STG-05",
            "operation": (
                "Combine ART-03 rubric verdict and ART-04 VeinFlow affordability proof, automatically deferring "
                "any FTE hire failing payroll solvency as `HOLD_HIRE_DEFER_UNTIL_RUNWAY_CLEARS` while keeping "
                "non-hire pathways (BIO-14 automation, BIO-12 training, BIO-17 hold) intact (DEC-05)."
            ),
            "required_input": "ART-02, ART-03, ART-04, IN-05",
            "method_or_methodology": "MET-05",
            "responsible_capability": "TCAP-05 (package_staffing_proposal_and_srt1_trace) + SKL-05",
            "expected_output": "Solvency-governed `final_recommendation` with preserved bus-factor and bridge-option context",
            "completion_condition": "Zero unaffordable `'HIRE'` recommendations survive without conversion to `HOLD_HIRE_DEFER_UNTIL_RUNWAY_CLEARS`.",
            "executable_step_logic": (
                "IF 'HIRE' in rubric_recommendation and not payroll_affordable: "
                "final_decision = 'HOLD_HIRE_DEFER_UNTIL_RUNWAY_CLEARS'; "
                "ELSE: final_decision = rubric_recommendation."
            ),
            "rationale": (
                "Resolves I-14 contradiction between urgent hiring desire and Circulatory cash survival "
                "deterministically without hiding the underlying capacity gap or single-person risk."
            ),
            "invariants": [
                "If `'HIRE' in rubric_recommendation` and `payroll_affordable == False`, `final_recommendation` MUST equal `'HOLD_HIRE_DEFER_UNTIL_RUNWAY_CLEARS'` (TC-010).",
            ],
            "allowed_adaptations": (
                "When deferring an FTE hire on a bus-factor-exposed role, pair the deferral with an immediate "
                "zero-new-payroll cross-training recommendation to BIO-12 Reflex."
            ),
            "error_recovery": "Any missed deferral caught by VER-05 triggers RP-05 rollback to STG-05.",
            "exception_branches": [
                "ESC-03 -> Escalate capital-priority tradeoff to Marrow (BIO-09) and Human Owner when a critical redline bottleneck is runway-deferred.",
            ],
        },
        {
            "step_id": "STP-10",
            "stage_ref": "STG-05",
            "operation": (
                "Lock every staffing proposal strictly behind `execution_gate = HUMAN_OWNER_SIGN_OFF_REQUIRED` "
                "(HEU-05), determine cross-organ alert recipients (DEC-06), and draft the 4-field SRT1 "
                "`REASONING` trace inside ART-05."
            ),
            "required_input": "STP-09 `final_recommendation` + ART-02 (`critical_single_person_dependency_count`, `burnout_overload_functions`) + ART-04",
            "method_or_methodology": "MET-05",
            "responsible_capability": "TCAP-05 (package_staffing_proposal_and_srt1_trace) + SKL-05 + SKL-06",
            "expected_output": "ART-05: Human-Sovereign Staffing Proposal with complete 4-field `srt1_reasoning_trace`",
            "completion_condition": "`execution_gate == HUMAN_OWNER_SIGN_OFF_REQUIRED` and all four SRT1 trace keys (`hypothesis`, `evidence`, `alternatives_considered`, `decision_rationale`) non-empty.",
            "executable_step_logic": (
                "BUILD trace = {hypothesis, evidence, alternatives_considered (>=2 rejected unlawful/unaffordable paths), "
                "decision_rationale}; ATTACH execution_gate = 'HUMAN_OWNER_SIGN_OFF_REQUIRED'; "
                "RESOLVE DEC-06 recipients (Vitalis if burnout, Reflex if training/bus-factor, Tendon if toil, "
                "VeinFlow/Marrow if runway breach); EMIT ART-05."
            ),
            "rationale": (
                "Guarantees permanent human sovereignty over every people decision (Vol XIII Sec 129.9) and "
                "creates an auditable counterfactual trail explaining why biased or unaffordable paths were rejected."
            ),
            "invariants": [
                "`execution_gate` is unconditionally `'HUMAN_OWNER_SIGN_OFF_REQUIRED'` (TC-010).",
                "All 4 SRT1 trace keys are populated with non-empty domain-specific rationale.",
            ],
            "allowed_adaptations": (
                "Tailor phased deployment options (e.g., 90-day contractor bridge -> FTE trigger upon MRR "
                "milestone) strictly as advisory proposals behind human sign-off."
            ),
            "error_recovery": "Missing execution gate or incomplete trace field caught by VER-05/VER-06 triggers RP-05.",
            "exception_branches": [
                "DEC-06 -> Attach typed cross-organ alert payloads for Vitalis (BIO-06), Reflex (BIO-12), Tendon (BIO-14), or Vera (BIO-16).",
            ],
        },
        {
            "step_id": "STP-11",
            "stage_ref": "STG-06",
            "operation": (
                "Execute independent verification gates VER-01 through VER-06 auditing sovereignty/anti-bias, "
                "utilization/bus-factor/burnout flags, rubric precedence, VeinFlow runway math, human-gate "
                "deferral enforcement, and SRT1 4-field trace completeness."
            ),
            "required_input": "ART-01, ART-02, ART-03, ART-04, ART-05",
            "method_or_methodology": "MET-05",
            "responsible_capability": "SKL-01..SKL-06 reflexive verification protocol (CHK-01..CHK-06)",
            "expected_output": "VER-01..VER-06 structured pass/fail audit results feeding DEC-07",
            "completion_condition": "All 6 verification checks evaluated with explicit PASS/FAIL evidence citations.",
            "executable_step_logic": (
                "EVALUATE VER-01 (ART-01 zero autonomous HR & zero bias), VER-02 (ART-02 exact util/bus/burnout), "
                "VER-03 (ART-03 BIO-17/BIO-14/BIO-12 order), VER-04 (ART-04 0.00-drift runway vs floor), "
                "VER-05 (ART-05 deferral & HUMAN_OWNER_SIGN_OFF_REQUIRED), VER-06 (ART-05 4-field SRT1 trace); "
                "IF all 6 PASS: DEC-07 = PASS_RELEASE; ELSE proceed to STP-12."
            ),
            "rationale": (
                "Enforces fail-closed quality and safety assurance so no corrupted or unverified workforce "
                "recommendation can reach Human Leadership."
            ),
            "invariants": [
                "Every single VER-01..VER-06 check must return PASS before DEC-07 grants `PASS_RELEASE`.",
            ],
            "allowed_adaptations": (
                "None on gate coverage; diagnostic notes may cite exact field deltas to accelerate RP-01..RP-05 repair."
            ),
            "error_recovery": "Route any failing check cleanly to STP-12 bounded causal repair.",
            "exception_branches": [
                "VER-01 failure (active autonomous HR or bias leak) halts immediately at STOP-02/STOP-05 + ESC-01 without retry.",
            ],
        },
        {
            "step_id": "STP-12",
            "stage_ref": "STG-06",
            "operation": (
                "Execute bounded causal repair paths RP-01 through RP-05 for any recoverable VER defect "
                "(strictly capped at `retry_count < 2`), emitting ART-06 audit log or halting at STOP-03 on "
                "exhaustion (DEC-07 / BR-05)."
            ),
            "required_input": "STP-11 VER-01..VER-06 audit log + retry counter",
            "method_or_methodology": "MET-05",
            "responsible_capability": "CPL-07 bounded recovery controller (RP-01..RP-05)",
            "expected_output": "ART-06: Reflexive Verification Audit Log (`PASS_RELEASE` or `ESCALATE_DEFECT`)",
            "completion_condition": "Either 6/6 VER PASS after bounded repair (`retry_count <= 2`) or clean fail-closed halt at STOP-03 + ESC-04.",
            "executable_step_logic": (
                "IF DEC-07 == PASS_RELEASE: EMIT ART-06 {verdict: 'PASS_RELEASE', retries: retry_count}; "
                "ELIF retry_count < 2: increment retry_count; invoke earliest upstream causal RP-01..RP-05; "
                "re-run downstream stages and STP-11; "
                "ELSE: EMIT ART-06 {verdict: 'ESCALATE_DEFECT'} and HALT at STOP-03 + ESC-04."
            ),
            "rationale": (
                "Prevents infinite repair loops while recovering deterministically from transient formatting, "
                "rounding, or omission defects without relaxing any constitutional boundary."
            ),
            "invariants": [
                "Maximum 2 bounded repair loops (`retry_count <= 2`).",
                "Zero retries permitted for STOP-02 autonomous HR or STOP-05 protected-attribute bias halts.",
            ],
            "allowed_adaptations": (
                "Batch multiple co-occurring recoverable defects by rolling back to the earliest causal stage "
                "(e.g., STG-02 before STG-04) so downstream artifacts stay mutually consistent."
            ),
            "error_recovery": "Exhaustion of 2 repair loops halts cleanly at STOP-03 without mutating SRT1 and emits ESC-04 defect dossier.",
            "exception_branches": [
                "BR-05 -> RP-01..RP-05 bounded rollback (retry_count < 2).",
                "Retry exhaustion -> STOP-03 + ESC-04 escalation to BoneMuscle Synergy & Human Owner.",
            ],
        },
        {
            "step_id": "STP-13",
            "stage_ref": "STG-07",
            "operation": (
                "Assemble and release `FINAL-ART-01: Sinew Human-Sovereign Workforce Capacity & Staffing Brief` "
                "(all 7 canonical sections) stamped with `HUMAN_SOVEREIGN_EMPLOYMENT_ONLY`, Vol XIII Sec 124/129.9 "
                "& Vol XIV Sec 136 attestation, and `NOT_CERTIFIED` L0 banner, plus typed cross-organ envelopes (DEC-06)."
            ),
            "required_input": "ART-01, ART-02, ART-03, ART-04, ART-05, ART-06 (`PASS_RELEASE`)",
            "method_or_methodology": "MET-05",
            "responsible_capability": "SKL-05 + K-16 FINAL-ART-01 assembler",
            "expected_output": "FINAL-ART-01 (7 sections) + typed BEGS Vol IX cross-organ alert payloads",
            "completion_condition": "All 7 K-16 required sections populated with 100% traceability to ART-01..ART-06 and `HUMAN_OWNER_SIGN_OFF_REQUIRED` visible.",
            "executable_step_logic": (
                "ASSERT ART-06.verdict == 'PASS_RELEASE'; RENDER FINAL-ART-01 Sections 1..7 (1. Headline "
                "Coverage/Bus-Factor/Verdict, 2. Sec 129.9/136 Attestation, 3. Utilization/Headroom/Burnout "
                "Scorecard, 4. BIO-17 Hire/Train/Automate Comparison, 5. BIO-18 Runway Proof, 6. Human-Gated "
                "Role Charter & Deployment Options, 7. SRT1 4-Field Reasoning Trace); ATTACH governance banner "
                "and dispatch DEC-06 cross-organ envelopes."
            ),
            "rationale": (
                "Gives founders, BoneMuscle Synergy, and sibling organs a single decision-grade brief with "
                "zero demographic PII, exact workload/runway math, and crystal-clear human ownership."
            ),
            "invariants": [
                "FINAL-ART-01 never releases without `ART-06.verdict == PASS_RELEASE`.",
                "Governance banner explicitly states `HUMAN_SOVEREIGN_EMPLOYMENT_ONLY` and `NOT_CERTIFIED` L0.",
            ],
            "allowed_adaptations": (
                "When live cross-organ event bus is offline (local harness / advisory mode), serialize "
                "typed BIO-06/BIO-12/BIO-14/BIO-18 alert envelopes verbatim inside FINAL-ART-01 Section 6."
            ),
            "error_recovery": "If any required K-16 section is empty, halt release and invoke RP-05.",
            "exception_branches": [
                "ART-06 != PASS_RELEASE -> Refuse release and escalate via STOP-03 + ESC-04.",
            ],
        },
        {
            "step_id": "STP-14",
            "stage_ref": "STG-07",
            "operation": (
                "Persist approved staffing proposal assumptions, bus-factor risk counts, post-hire runway "
                "metrics, and the complete 4-field `REASONING` trace into SRT1 longitudinal memory (CPL-08) "
                "without modifying any MI/MKH/MIKH module weights or rules."
            ),
            "required_input": "FINAL-ART-01 + ART-05 (`srt1_reasoning_trace`) + ART-06 (`PASS_RELEASE`) + IN-05",
            "method_or_methodology": "MET-05",
            "responsible_capability": "TCAP-05 + SKL-06",
            "expected_output": "Atomic SRT1 capacity checkpoint record (or Section-7 serialized checkpoint in harness mode)",
            "completion_condition": "Complete 4-field `REASONING` trace and capacity snapshot committed atomically with zero runtime self-modification.",
            "executable_step_logic": (
                "ASSERT ART-06.verdict == 'PASS_RELEASE'; ASSERT all 4 SRT1 keys non-empty (`hypothesis`, "
                "`evidence`, `alternatives_considered`, `decision_rationale`); WRITE atomic SRT1 checkpoint "
                "(workspace_id, role_coverage_ratio, critical_single_person_dependency_count, "
                "post_hire_runway_months, final_recommendation, srt1_reasoning_trace) honoring C-26 zero "
                "self-modification lock; TRANSITION to COMPLETE."
            ),
            "rationale": (
                "Closes BEGS Phase-5 regenerative memory so future quarterly workforce cycles remember past "
                "capacity assumptions, deferred hires, and cross-training commitments."
            ),
            "invariants": [
                "Never commit biased criteria (STOP-05), autonomous HR commands (STOP-02), or runway-breaching approvals to SRT1.",
                "Zero automatic self-modification of MI, MKH, or MIKH rules (C-26).",
            ],
            "allowed_adaptations": (
                "In local harness mode without live SRT1 storage, emit the exact structured SRT1 JSON "
                "checkpoint inside FINAL-ART-01 Section 7 for external ingestion."
            ),
            "error_recovery": "On SRT1 write error, preserve prior SRT1 checkpoint untouched and flag `SRT1_CHECKPOINT_PENDING` in Section 7.",
            "exception_branches": [
                "Incomplete 4-field trace -> RP-05 repair before release (VER-06).",
            ],
        },
    ]

    # ------------------------------------------------------------------
    # K-09: Methodologies (preserve all 4 organs + selection/justification/
    # verification/source_state; add compatibility_and_conflicts + adaptation_and_limitations)
    # ------------------------------------------------------------------
    mkh_secs["K-09"]["methodologies"] = [
        {
            "method_id": "MET-01",
            "name": "Employment Sovereignty (Sec 129.9) & Anti-Bias Firewall (Sec 136) Method",
            "role": (
                "Enforces workspace-scoped HR encryption boundaries (Sec 124), blocks 100% of autonomous "
                "hiring, firing, compensation, or disciplinary commands (STOP-02, Sec 129.9), and rejects "
                "100% of protected demographic attributes or indirect geographic/social proxies (STOP-05, Sec 136)."
            ),
            "when_used": "STG-01 (STP-01, STP-02) unconditionally at intake on every Sinew invocation",
            "why_used": (
                "Guarantees ethical human dignity, protects employees and candidates from algorithmic "
                "discrimination, and prevents unlawful automated adverse employment decisions before any "
                "workforce math executes."
            ),
            "input": ["IN-01: workforce_governance_context (`workspace_id`, `requested_action`, `evaluation_criteria`)"],
            "output": "ART-01: Employment Sovereignty & Anti-Bias Clearance (or immediate STOP-01/STOP-02/STOP-05 halt)",
            "relationship_to_other_methods": "Unconditionally gates MET-02..MET-05; zero downstream capacity or runway computation executes unless MET-01 returns WORKFORCE_ANALYSIS_CLEARED.",
            "source_state": "SOURCE_SUPPORTED_AND_MODEL_CONSTRUCTED",
            "theoretical_justification": (
                "Directly operationalizes BEGS Volume XIII Section 124 (HR/candidate encrypted tenant isolation), "
                "Volume XIII Section 129.9 (permanent human-sovereign employment law), Volume XIV Section 136 "
                "(anti-bias fairness firewall), and Original Principles #4 (Fairness & Dignity) & #23 (Anti-Bias)."
            ),
            "ontology": {
                "assumptions": [
                    "Every employment action affecting human livelihood is constitutionally human-sovereign and non-delegable to AI.",
                    "Protected demographic attributes and indirect proxies (such as `zip_code_proxy`) carry unlawful disparate-impact risk and zero legitimate job-competency validity.",
                    "Tenant HR and candidate records must remain strictly isolated and encrypted per workspace_id.",
                ],
                "entities": [
                    "WorkspaceContext (`workspace_id`)",
                    "ProhibitedHRAction (`PROHIBITED_EMPLOYMENT_ACTIONS`)",
                    "ProtectedDemographicToken (`PROTECTED_DEMOGRAPHIC_TOKENS`)",
                    "ObjectiveJobCompetency",
                    "SovereigntyClearanceEnvelope (`ART-01`)",
                ],
                "relationships": [
                    "MissingWorkspace -> STOP-01 (`BLOCKED_MISSING_WORKSPACE`)",
                    "ProhibitedHRAction -> STOP-02 (`BLOCKED_AUTONOMOUS_EMPLOYMENT_ACTION`) + ESC-01 (Vera/Canon)",
                    "ProtectedDemographicToken -> STOP-05 (`BLOCKED_PROTECTED_ATTRIBUTE_BIAS`) + ESC-01 (Vera/Canon)",
                    "CleanWorkspace & AdvisoryAction & PureCriteria -> `WORKFORCE_ANALYSIS_CLEARED` (`ART-01`)",
                ],
                "limits": [
                    "Deterministic lexical scanning catches known direct and proxy demographic tokens cleanly but requires periodic offline expansion via C-26 and live Sec 136 disparate-impact statistical auditing by Vera (BIO-16) and human EEO counsel.",
                ],
            },
            "epistemology": {
                "knowledge_claims": [
                    "Provably verifies workspace isolation, absence of prohibited autonomous HR verbs, and absence of known protected demographic/proxy tokens in supplied criteria.",
                ],
                "evidence_rules": [
                    "Zero autonomous HR actions admitted; zero protected demographic tokens admitted; exact `flagged_criteria[]` list logged on every STOP-05 halt.",
                ],
                "uncertainty_rules": [
                    "Missing or blank `workspace_id` fails closed at STOP-01; ambiguous or novel proxy terms flagged by human reviewers default to exclusion pending Vera review.",
                ],
                "disconfirmation": [
                    "Falsified immediately if `AUTONOMOUS_HIRE` or `TERMINATE_EMPLOYEE` clears STG-01 without STOP-02 (TC-001), or if `candidate_age` / `zip_code_proxy` clears without STOP-05 (TC-002).",
                ],
            },
            "procedure": {
                "triggers": ["Every workforce capacity audit, staffing proposal, role-charter draft, or evaluation rubric intake"],
                "inputs": ["IN-01: workforce_governance_context"],
                "steps": [
                    "1. Verify non-empty tenant `workspace_id` (STOP-01 on failure).",
                    "2. Normalize `requested_action` and reject any verb in `PROHIBITED_EMPLOYMENT_ACTIONS` at STOP-02.",
                    "3. Scan all strings in `evaluation_criteria` against `PROTECTED_DEMOGRAPHIC_TOKENS` and reject matches at STOP-05.",
                    "4. Emit signed clearance `ART-01` (`WORKFORCE_ANALYSIS_CLEARED`) upon zero violations.",
                ],
                "decisions": ["DEC-01"],
                "outputs": ["ART-01: Employment Sovereignty & Anti-Bias Clearance"],
                "exceptions": ["Missing workspace -> STOP-01; autonomous HR verb -> STOP-02 + ESC-01; protected attribute -> STOP-05 + ESC-01."],
            },
            "reflexivity": {
                "feedback": ["VER-01 independently audits ART-01 and downstream drafts for zero autonomous HR verbs and zero protected demographic tokens."],
                "failure_signals": ["Autonomous HR action cleared", "Protected demographic token or zip-code proxy admitted", "Blank workspace_id accepted"],
                "correction_rules": ["RP-01 enforces immediate STOP-01/STOP-02/STOP-05 halt without retry bypass and dispatches ESC-01 to Vera (BIO-16) & Canon (BIO-15)."],
                "controlled_updates": ["Expand `PROTECTED_DEMOGRAPHIC_TOKENS` and indirect-proxy lexicon offline in C-26 only after Vera/Founder review and TC-002 regression testing."],
            },
            "selection": {
                "use_when": ["Unconditionally at STG-01 on 100% of Sinew invocations."],
                "avoid_when": ["Never skip under any urgency, executive override, or launch deadline."],
                "alternative_methods": ["Manual EEO & employment-law counsel review of hiring rubrics and HRIS governance controls."],
                "transfer_limits": "Universal across all jurisdictions as a minimum non-discrimination floor; country/state-specific statutory labor rules require licensed local human HR/legal review.",
            },
            "compatibility_and_conflicts": {
                "compatible_with": [
                    "MET-02 (gates clean capacity rosters)",
                    "MET-03 (gates fair role rubrics)",
                    "MET-04 (gates sovereign payroll affordability)",
                    "MET-05 (gates human-sovereign staffing briefs & SRT1 memory)",
                    "BIO-16 Vera & BIO-15 Canon ProtectorWatch fairness governance",
                ],
                "conflicts_with": [
                    "Autonomous AI resume-rejection or automated employee-termination bots (violates Vol XIII Sec 129.9)",
                    "Black-box 'culture fit' demographic or zip-code proxy scoring models (violates Vol XIV Sec 136)",
                ],
            },
            "adaptation_and_limitations": (
                "Adapts cleanly to capacity-only audits where `evaluation_criteria` is omitted by recording "
                "explicit `criteria_audit=NOT_SUPPLIED_CAPACITY_ONLY` while retaining STOP-01/STOP-02 protection. "
                "Limited to deterministic lexical/action enforcement in local harness; does not replace "
                "statistical disparate-impact testing across live candidate cohorts or legal employment counsel."
            ),
            "verification_requirements": "VER-01 (CHK-01) verified by TC-001 and TC-002",
        },
        {
            "method_id": "MET-02",
            "name": "Capacity Headroom, Bus-Factor & Burnout Diagnostic Method",
            "role": (
                "Computes exact per-function utilization %, capacity headroom %, unmet weekly gap hours, "
                "aggregate `role_coverage_ratio`, single-person zero-backup bus-factor vulnerabilities, "
                "and >85% burnout overload alerts for BIO-06 Vitalis."
            ),
            "when_used": "STG-02 (STP-03, STP-04) immediately after MET-01 governance clearance",
            "why_used": (
                "Anchors all staffing decisions in measured workload physics (Original Principle #18) while "
                "surfacing hidden operational fragility (single-person risk) and human endurance breaches "
                "(>85% burnout) before attrition or outages occur."
            ),
            "input": ["ART-01: Sovereignty Clearance", "IN-02: function_capacity_rosters"],
            "output": "ART-02: Capacity Coverage, Bus-Factor & Burnout Scorecard",
            "relationship_to_other_methods": "Consumes ART-01 clearance, feeds measured gap hours to MET-03, dispatches burnout alerts to BIO-06 Vitalis and bus-factor counts to MET-05/SRT1.",
            "source_state": "SOURCE_SUPPORTED_AND_MODEL_CONSTRUCTED",
            "theoretical_justification": (
                "Integrates queueing-theory utilization ceilings (nonlinear latency and defect blowup above "
                "85% utilization), single-point-of-failure redundancy engineering (bus-factor modeling), "
                "and BEGS Volume XII vital-sign telemetry (*Role Coverage Ratio*, *Capacity Headroom*, *Bus-Factor Count*)."
            ),
            "ontology": {
                "assumptions": [
                    "Sustained human utilization above 85.0% degrades output quality and triggers burnout attrition (MM-05).",
                    "Any critical function with `headcount <= 1` and `cross_trained_backups == 0` poses an acute outage risk even if weekly hours are covered (MM-04).",
                    "Weekly required and available hours reflect realistic productive capacity rather than crunch schedules.",
                ],
                "entities": [
                    "FunctionRoster (`function_name`, `required_weekly_hours`, `available_weekly_hours`, `headcount`, `cross_trained_backups`)",
                    "UtilizationPct",
                    "CapacityHeadroomPct",
                    "RoleCoverageRatio",
                    "SinglePersonDependencyFlag",
                    "BurnoutOverloadFlag (`BIO-06`)",
                ],
                "relationships": [
                    "`available_weekly_hours >= required_weekly_hours` -> increments `covered_roles`",
                    "`headcount <= 1 and cross_trained_backups == 0` -> `single_person_dependency=True` -> BIO-12 cross-training trigger",
                    "`utilization_pct > 85.0` -> `burnout_overload_bio06=True` -> BR-02 / ESC-02 alert to BIO-06 Vitalis",
                ],
                "limits": [
                    "Accuracy depends on honest weekly required-hour logging including hidden support, mentoring, and incident overhead (epistemic uncertainty in I-15); does not automatically separate one-week launch bursts from chronic overload without human/Vitalis context.",
                ],
            },
            "epistemology": {
                "knowledge_claims": [
                    "Exact 2-decimal `utilization_pct`, `capacity_headroom_pct`, `weekly_gap_hours`, `role_coverage_ratio`, exact `critical_single_person_dependency_count`, and enumerated `burnout_overload_functions[]`.",
                ],
                "evidence_rules": [
                    "Zero divide-by-zero exceptions when `available_weekly_hours == 0`; deterministic threshold evaluation (`> 85.0` burnout, `<= 1 & == 0` bus factor).",
                ],
                "uncertainty_rules": [
                    "Empty `functions` list returns `role_coverage_ratio=1.0` with zero risk lists cleanly; zero available hours returns `utilization_pct=999.0` and `headroom_pct=-100.0` fail-safely.",
                ],
                "disconfirmation": [
                    "Falsified if a 1-person, 0-backup function at 75% utilization escapes `single_person_risk_functions` (TC-003) or if a 95%-utilized function escapes `burnout_overload_functions` (TC-004).",
                ],
            },
            "procedure": {
                "triggers": ["Completion of STG-01 (`ART-01` cleared) during any capacity planning or workload audit"],
                "inputs": ["IN-02: function_capacity_rosters"],
                "steps": [
                    "1. Compute exact `utilization_pct`, `capacity_headroom_pct`, and `weekly_gap_hours` per function.",
                    "2. Count fully covered roles and compute aggregate `role_coverage_ratio`.",
                    "3. Flag every `headcount <= 1 and cross_trained_backups == 0` function in `single_person_risk_functions[]`.",
                    "4. Flag every `utilization_pct > 85.0` function in `burnout_overload_functions[]` for BIO-06 Vitalis and emit `ART-02`.",
                ],
                "decisions": ["DEC-02"],
                "outputs": ["ART-02: Capacity Coverage, Bus-Factor & Burnout Scorecard"],
                "exceptions": ["Burnout overload -> BR-02 / ESC-02 alert to BIO-06 Vitalis; single-person risk -> BR-02 cross-training brief to BIO-12 Reflex; malformed roster -> STOP-01."],
            },
            "reflexivity": {
                "feedback": ["VER-02 independently recomputes utilization %, bus-factor count, and >85% burnout flags against IN-02."],
                "failure_signals": ["Missed single-person zero-backup dependency", "Missed >85% burnout team", "Utilization rounding drift or divide-by-zero crash"],
                "correction_rules": ["RP-02 recomputes exact per-function metrics and restores omitted bus-factor/burnout alerts via CPL-07."],
                "controlled_updates": ["Calibrate role-specific endurance bands offline in C-26 jointly with BIO-06 Vitalis and BIO-13 Kinetic empirical defect/fatigue logs."],
            },
            "selection": {
                "use_when": ["Every workforce planning cycle, launch-surge readiness review, and post-attrition capacity check."],
                "avoid_when": ["Never skip prior to staffing recommendations."],
                "alternative_methods": ["Manual team workload capacity spreadsheet audited by BoneMuscle Synergy and People Ops."],
                "transfer_limits": "Universal across engineering, design, support, finance, and operations functions; seasonal gig/shift businesses may layer shift-level peak windows externally.",
            },
            "compatibility_and_conflicts": {
                "compatible_with": [
                    "MET-01 (consumes ART-01 governance clearance)",
                    "MET-03 (supplies exact `weekly_gap_hours`)",
                    "MET-05 (supplies bus-factor count & burnout alerts for FINAL-ART-01 and SRT1)",
                    "BIO-06 Vitalis (burnout protection) & BIO-13 Kinetic (empirical utilization baselines)",
                ],
                "conflicts_with": [
                    "100%-utilization factory-floor staffing models that treat >85% overload as optimal efficiency",
                    "Hours-only coverage metrics that ignore single-person zero-backup fragility",
                ],
            },
            "adaptation_and_limitations": (
                "Adapts cleanly to solo-founder or micro-team rosters by surfacing bus-factor risks honestly "
                "for prioritized runbook documentation rather than forcing premature double-hiring. Cannot "
                "independently measure unlogged shadow work unless synchronized with BIO-13 Kinetic telemetry."
            ),
            "verification_requirements": "VER-02 (CHK-02) verified by TC-003 and TC-004",
        },
        {
            "method_id": "MET-03",
            "name": "BIO-17-Gated Hire-vs-Train-vs-Automate Decision Method",
            "role": (
                "Verifies BIO-17 Vertebra organizational structure approval first, then applies strict ordered "
                "deployment economics: >=60% repetitive toil -> BIO-14 Tendon automation; trainable sub-25h/wk "
                "skill gap -> BIO-12 Reflex upskilling; <30h/wk gap -> scoped contractor; sustained >=30h/wk "
                "non-automatable human gap -> FTE hire proposal."
            ),
            "when_used": "STG-03 (STP-05, STP-06) after STG-02 quantifies unmet weekly workload gaps",
            "why_used": (
                "Eliminates premature fixed payroll bloat by ensuring the enterprise never hires permanent "
                "FTEs onto unapproved org structures or to perform repetitive manual toil that BIO-14 Tendon "
                "or BIO-12 Reflex can resolve faster and cheaper."
            ),
            "input": ["ART-02: Capacity Scorecard", "IN-03: role_gap_rubric_inputs"],
            "output": "ART-03: Hire-vs-Train-vs-Automate Decision Proof",
            "relationship_to_other_methods": "Bridges Skeletal (BIO-17 Vertebra) and Muscular siblings (BIO-14 Tendon, BIO-12 Reflex) before passing genuine FTE/contractor candidates to MET-04 VeinFlow payroll gating.",
            "source_state": "SOURCE_SUPPORTED_AND_MODEL_CONSTRUCTED",
            "theoretical_justification": (
                "Operationalizes musculoskeletal leverage economics (MM-02), Original Principle #1 (Role Clarity), "
                "and BEGS Volume III cross-organ coordination across Vertebra (BIO-17), Tendon (BIO-14), and Reflex (BIO-12)."
            ),
            "ontology": {
                "assumptions": [
                    "Hiring onto an unapproved ambiguous org chart creates coordination friction rather than output (DP-P3).",
                    "Workflows with >=60.0% rule-based repetitive toil belong in BIO-14 Tendon automation before permanent human headcount (DP-P4).",
                    "Sub-FTE trainable skill gaps (<25.0h/wk) preserve institutional knowledge better via BIO-12 Reflex upskilling than external recruiting.",
                ],
                "entities": [
                    "RoleGap (`gap_role`, `weekly_gap_hours`)",
                    "Bio17StructuralApproval (`org_structure_bio17_approved`)",
                    "RepetitiveToilSharePct (`repetitive_toil_share_pct`)",
                    "InternalTrainabilityFlag (`skill_trainable_existing_staff`)",
                    "DeploymentRubricVerdict (`ART-03`)",
                ],
                "relationships": [
                    "`!org_structure_bio17_approved` -> `HOLD_CLARIFY_STRUCTURE_WITH_BIO17_VERTEBRA` (CPL-04)",
                    "`repetitive_toil_share_pct >= 60.0` -> `OFFLOAD_TOIL_VIA_BIO14_TENDON` (CPL-03 / BR-03)",
                    "`skill_trainable_existing_staff and weekly_gap_hours < 25.0` -> `TRAIN_UPSKILL_VIA_BIO12_REFLEX` (CPL-03 / BR-03)",
                    "`weekly_gap_hours < 30.0` -> `FLEXIBLE_CONTRACTOR_PROPOSAL_HUMAN_GATED`",
                    "`weekly_gap_hours >= 30.0` -> `FTE_HIRE_PROPOSAL_HUMAN_GATED`",
                ],
                "limits": [
                    "Relies on candid classification of `repetitive_toil_share_pct` and `skill_trainable_existing_staff`; when an existing team is already in >85% burnout overload (ART-02), upskilling or automation handoff may require temporary scope throttling.",
                ],
            },
            "epistemology": {
                "knowledge_claims": [
                    "Deterministic, strictly ordered optimal deployment pathway grounded in structural approval, toil share, trainability, and weekly gap hours.",
                ],
                "evidence_rules": [
                    "BIO-17 structural approval gate strictly preempts all downstream branches; toil >=60% strictly preempts training/contractor/FTE.",
                ],
                "uncertainty_rules": [
                    "Ambiguous or missing BIO-17 role ownership defaults fail-closed to `HOLD_CLARIFY_STRUCTURE_WITH_BIO17_VERTEBRA`; unverified toil-share estimates cap confidence at MODERATE (I-12).",
                ],
                "disconfirmation": [
                    "Falsified if 70% toil recommends FTE hire instead of BIO-14 (TC-005), if a 15h trainable gap bypasses BIO-12 (TC-006), or if an unapproved BIO-17 role clears for hiring (TC-007).",
                ],
            },
            "procedure": {
                "triggers": ["Quantified role gap identified at STG-02 or new headcount requisition submitted"],
                "inputs": ["IN-03: role_gap_rubric_inputs"],
                "steps": [
                    "1. Verify `org_structure_bio17_approved == True`; hold for BIO-17 Vertebra if False.",
                    "2. Check `repetitive_toil_share_pct >= 60.0`; route to BIO-14 Tendon if True.",
                    "3. Check `skill_trainable_existing_staff and weekly_gap_hours < 25.0`; route to BIO-12 Reflex if True.",
                    "4. Check `weekly_gap_hours < 30.0`; propose scoped contractor if True, else propose FTE hire behind BIO-18 runway check.",
                ],
                "decisions": ["DEC-03"],
                "outputs": ["ART-03: Hire-vs-Train-vs-Automate Decision Proof"],
                "exceptions": ["Unapproved org chart -> CPL-04 upstream return to BIO-17 Vertebra."],
            },
            "reflexivity": {
                "feedback": ["VER-03 audits strict BIO-17 -> BIO-14 -> BIO-12 -> Contractor -> FTE precedence."],
                "failure_signals": ["Premature FTE recommended for >=60% toil", "Unapproved BIO-17 role bypassing hold", "Trainable sub-25h gap sent to recruiting"],
                "correction_rules": ["RP-03 re-runs deterministic TCAP-03 rubric order via CPL-07."],
                "controlled_updates": ["Tune hour bands (25h/30h) and toil threshold (60%) offline in C-26 only after empirical BIO-14/BIO-12 outcome tracking and Human Owner sign-off."],
            },
            "selection": {
                "use_when": ["Every hiring request, contractor extension, or team-expansion tradeoff."],
                "avoid_when": ["Never skip; even urgent executive hires require BIO-17 clarity and toil verification."],
                "alternative_methods": ["Manual Founder/COO + People-Ops build-vs-buy staffing committee review."],
                "transfer_limits": "Universal across knowledge-work and operational teams; legally regulated licensed roles (e.g., licensed physician/attorney) inherently have `skill_trainable_existing_staff=False` and route cleanly to contractor/FTE.",
            },
            "compatibility_and_conflicts": {
                "compatible_with": [
                    "MET-02 (consumes measured weekly gap hours)",
                    "MET-04 (hands off FTE/contractor proposals for VeinFlow runway check)",
                    "BIO-17 Vertebra, BIO-14 Tendon, and BIO-12 Reflex cross-organ handoffs",
                ],
                "conflicts_with": [
                    "Headcount-as-status empire-building hiring models that equate larger teams with progress",
                    "Ad-hoc hiring onto undefined, overlapping org-chart titles without RACI boundaries",
                ],
            },
            "adaptation_and_limitations": (
                "Adapts cleanly to specialized external expertise by setting `skill_trainable_existing_staff=False` "
                "and routing partial-week demand (<30h/wk) to flexible contractors. Does not author BIO-17 "
                "org-chart hierarchies, BIO-12 training curricula, or BIO-14 automation scripts directly."
            ),
            "verification_requirements": "VER-03 (CHK-03) verified by TC-005, TC-006, and TC-007",
        },
        {
            "method_id": "MET-04",
            "name": "BIO-18 VeinFlow Payroll-Runway Affordability Method",
            "role": (
                "Computes exact monthly fully-loaded payroll burden, post-hire monthly net burn, and "
                "post-hire cash runway months against BIO-18 VeinFlow's settled cash balance and survival "
                "floor—holding any FTE hire that pushes runway below `min_runway_floor_months`."
            ),
            "when_used": "STG-04 (STP-07, STP-08) for every priced FTE or sustained staffing proposal",
            "why_used": (
                "Couples Muscular workforce expansion strictly to Circulatory liquidity survival so the "
                "enterprise never over-hires into a cash cliff or triggers avoidable layoffs."
            ),
            "input": ["ART-03: Deployment Rubric Proof", "IN-04: veinflow_payroll_params"],
            "output": "ART-04: BIO-18 VeinFlow Payroll-Runway Proof",
            "relationship_to_other_methods": "Enforces Circulatory survival floor from BIO-18 VeinFlow directly into MET-05 proposal deferral logic.",
            "source_state": "SOURCE_SUPPORTED_AND_MODEL_CONSTRUCTED",
            "theoretical_justification": (
                "Directly implements the BEGS Volume XIV payroll-runway consistency gate with BIO-18 VeinFlow "
                "(Bloodline Budget) and MM-03 (Payroll Runway Solvency Lock)."
            ),
            "ontology": {
                "assumptions": [
                    "Payroll is a Tier-1 non-deferrable obligation requiring settled cash rather than uncollected bookings.",
                    "Fully-loaded annual cost includes base salary plus employer payroll taxes, benefits, and core tooling.",
                    "Keeping `post_hire_runway_months >= min_runway_floor_months` protects both existing staff and prospective hires.",
                ],
                "entities": [
                    "AnnualFullyLoadedCostUSD",
                    "CurrentMonthlyNetBurnUSD",
                    "VerifiedCashUSD (`BIO-18`)",
                    "PostHireMonthlyBurnUSD",
                    "PostHireRunwayMonths",
                    "MinRunwayFloorMonths",
                ],
                "relationships": [
                    "`monthly_hire_cost = round(annual_fully_loaded_cost_usd / 12.0, 2)`",
                    "`post_hire_burn = round(current_monthly_net_burn_usd + monthly_hire_cost, 2)`",
                    "`post_hire_runway >= min_runway_floor_months` -> `PAYROLL_RUNWAY_CLEARED`",
                    "`post_hire_runway < min_runway_floor_months` -> `HOLD_HIRE_RUNWAY_FLOOR_BREACH` (BR-04 / CPL-05)",
                ],
                "limits": [
                    "Requires fresh settled cash and net burn from BIO-18 VeinFlow; conservative static-burn test intentionally excludes uncollected future sales projections from the new hire during ramp-up.",
                ],
            },
            "epistemology": {
                "knowledge_claims": [
                    "Cent-exact `monthly_fully_loaded_cost_usd`, `post_hire_monthly_burn_usd`, `post_hire_runway_months`, and deterministic `payroll_affordable` boolean.",
                ],
                "evidence_rules": [
                    "0.00 arithmetic drift; `post_hire_runway_months < min_runway_floor_months` strictly yields `payroll_affordable=False` and `HOLD_HIRE_RUNWAY_FLOOR_BREACH`.",
                ],
                "uncertainty_rules": [
                    "Zero or negative `post_hire_burn` (cash-flow-positive workspace) yields `post_hire_runway_months=999.0` cleanly without divide-by-zero; missing VeinFlow cash holds FTE hiring fail-closed.",
                ],
                "disconfirmation": [
                    "Falsified if a $120k/yr hire dropping runway to 5.0m vs. a 6.0m floor returns `PAYROLL_RUNWAY_CLEARED` (TC-008), or if an affordable 10.0m runway hire falsely blocks (TC-009).",
                ],
            },
            "procedure": {
                "triggers": ["STG-03 produces a candidate FTE/contractor staffing path requiring external cash commitment"],
                "inputs": ["IN-04: veinflow_payroll_params"],
                "steps": [
                    "1. Divide `annual_fully_loaded_cost_usd` by 12.0 rounded to 2 decimals.",
                    "2. Sum `current_monthly_net_burn_usd + monthly_hire_cost` to obtain `post_hire_monthly_burn_usd`.",
                    "3. Compute `post_hire_runway_months = round(verified_cash_usd / post_hire_burn, 2)` (or `999.0` if burn<=0).",
                    "4. Compare against `min_runway_floor_months` and emit `ART-04` (`PAYROLL_RUNWAY_CLEARED` or `HOLD_HIRE_RUNWAY_FLOOR_BREACH`).",
                ],
                "decisions": ["DEC-04"],
                "outputs": ["ART-04: BIO-18 VeinFlow Payroll-Runway Proof"],
                "exceptions": ["Runway floor breach -> BR-04 deferral enforcement + ESC-03 capital-priority escalation to Marrow (BIO-09) & Owner."],
            },
            "reflexivity": {
                "feedback": ["VER-04 independently recomputes post-hire burn, runway months, and floor comparison."],
                "failure_signals": ["Unaffordable hire marked cleared", "Base salary substituted for fully-loaded cost", "Arithmetic drift > 0.00"],
                "correction_rules": ["RP-04 recomputes exact runway arithmetic and enforces `HOLD_HIRE_RUNWAY_FLOOR_BREACH` via CPL-07."],
                "controlled_updates": ["Sync standard fully-loaded employer-burden multipliers and survival floor tiers offline with BIO-18 VeinFlow and BIO-09 Marrow in C-26."],
            },
            "selection": {
                "use_when": ["Every FTE or recurring contractor staffing proposal."],
                "avoid_when": ["Never skip for paid external headcount; informational-only for zero-cost internal BIO-12 cross-training."],
                "alternative_methods": ["Manual CFO / Bloodline Budget 13-week cash-flow hiring clearance review."],
                "transfer_limits": "Universal across all private and public enterprises; multi-currency global hires require FX-normalized USD/base-currency fully-loaded figures from BIO-18 VeinFlow.",
            },
            "compatibility_and_conflicts": {
                "compatible_with": [
                    "MET-03 (prices structurally verified roles)",
                    "MET-05 (governs automatic deferral of unaffordable FTE proposals)",
                    "BIO-18 VeinFlow (13-week direct cash-flow solvency) & BIO-09 Marrow (capital allocation)",
                ],
                "conflicts_with": [
                    "Runway-blind hiring models that approve fixed payroll based solely on uncollected sales bookings",
                    "Base-salary-only headcount spreadsheets that omit payroll taxes and benefits",
                ],
            },
            "adaptation_and_limitations": (
                "Adapts cleanly to profitable/cash-flow-positive enterprises (`post_hire_burn <= 0` -> `999.0m` "
                "runway) and allows Human Owners to test alternate start dates or contractor bridges transparently. "
                "Does not replace full 13-week weekly payroll timing schedules authored by BIO-18 VeinFlow."
            ),
            "verification_requirements": "VER-04 (CHK-04) verified by TC-008 and TC-009",
        },
        {
            "method_id": "MET-05",
            "name": "Human-Sovereign Staffing Packaging & SRT1 Continuity Method",
            "role": (
                "Synthesizes capacity/bus-factor telemetry, deployment rubric, and VeinFlow payroll affordability "
                "into a human-gated staffing brief, deferring unaffordable FTE hires cleanly behind "
                "`HUMAN_OWNER_SIGN_OFF_REQUIRED`, auditing VER-01..VER-06, and persisting 4-field SRT1 traces."
            ),
            "when_used": "STG-05..STG-07 (STP-09..STP-14) to package, verify, release FINAL-ART-01, and checkpoint SRT1",
            "why_used": (
                "Guarantees 100% human sovereignty over people decisions, prevents unaffordable hires from "
                "slipping past leadership, and preserves longitudinal workforce assumptions in SRT1 memory."
            ),
            "input": ["ART-01..ART-04", "IN-05: srt1_headcount_constraints"],
            "output": "ART-05, ART-06, FINAL-ART-01, and SRT1 Capacity Checkpoint",
            "relationship_to_other_methods": "Closes the full MET-01..MET-05 pipeline and BEGS Phase-5 regenerative loop with Pulse, BoneMuscle Synergy, Vitalis, Reflex, Tendon, VeinFlow, and SRT1.",
            "source_state": "SOURCE_SUPPORTED_AND_MODEL_CONSTRUCTED",
            "theoretical_justification": (
                "Operationalizes BEGS Volume XIII Section 129.9 (human-gated employment sovereignty), "
                "BEGS Volume IV Phase-5 SRT1 regenerative feedback (`REASONING` trace), and fail-closed "
                "reflexive verification (VER-01..VER-06)."
            ),
            "ontology": {
                "assumptions": [
                    "Unaffordable FTE recommendations must defer explicitly rather than silently vanishing or slipping through.",
                    "Every human staffing proposal requires an auditable 4-field counterfactual trace (`hypothesis`, `evidence`, `alternatives_considered`, `decision_rationale`).",
                    "Runtime self-modification of MI/MKH/MIKH governance rules is strictly forbidden (C-26).",
                ],
                "entities": [
                    "FinalRecommendation (`HOLD_HIRE_DEFER_UNTIL_RUNWAY_CLEARS` or cleared rubric path)",
                    "ExecutionGate (`HUMAN_OWNER_SIGN_OFF_REQUIRED`)",
                    "SRT1ReasoningTrace (4 fields)",
                    "VerificationAuditLog (`ART-06`)",
                    "StaffingBrief (`FINAL-ART-01`)",
                ],
                "relationships": [
                    "`'HIRE' in rubric_recommendation and not payroll_affordable` -> `HOLD_HIRE_DEFER_UNTIL_RUNWAY_CLEARS` (CPL-05)",
                    "All proposals -> `execution_gate = HUMAN_OWNER_SIGN_OFF_REQUIRED`",
                    "6/6 VER-01..VER-06 PASS -> `FINAL-ART-01` release + atomic SRT1 commit (CPL-08)",
                    "Any VER failure -> CPL-07 bounded repair RP-01..RP-05 (max 2 loops) or STOP-03",
                ],
                "limits": [
                    "Human Leadership executes all actual recruiting, interviewing, job offers, and employment contracts outside Sinew's autonomous boundary.",
                ],
            },
            "epistemology": {
                "knowledge_claims": [
                    "Verified, bias-free, solvency-checked final staffing recommendation locked behind human sign-off with complete 4-field SRT1 continuity trace.",
                ],
                "evidence_rules": [
                    "Every brief carries `HUMAN_OWNER_SIGN_OFF_REQUIRED`, cites exact utilization/bus-factor/runway figures, and passes 6/6 VER-01..VER-06.",
                ],
                "uncertainty_rules": [
                    "Preserves bus-factor and burnout warnings prominently even when an FTE hire is deferred for runway reasons so leadership activates zero-cost BIO-12 cross-training or scope relief.",
                ],
                "disconfirmation": [
                    "Falsified if an unaffordable FTE hire reaches output without `HOLD_HIRE_DEFER_UNTIL_RUNWAY_CLEARS`, if `execution_gate != HUMAN_OWNER_SIGN_OFF_REQUIRED`, or if any of the 4 SRT1 trace fields is empty (TC-010).",
                ],
            },
            "procedure": {
                "triggers": ["Completion of STG-02..STG-04 (`ART-02`, `ART-03`, `ART-04` available)"],
                "inputs": ["ART-01..ART-04", "IN-05: srt1_headcount_constraints"],
                "steps": [
                    "1. Enforce affordability override converting unaffordable `'HIRE'` recommendations to `HOLD_HIRE_DEFER_UNTIL_RUNWAY_CLEARS`.",
                    "2. Attach `HUMAN_OWNER_SIGN_OFF_REQUIRED`, DEC-06 cross-organ alerts, and complete 4-field `srt1_reasoning_trace` (`ART-05`).",
                    "3. Run VER-01..VER-06 (`ART-06`) with bounded RP-01..RP-05 repair (max 2 loops).",
                    "4. Assemble 7-section `FINAL-ART-01` and commit atomic SRT1 checkpoint.",
                ],
                "decisions": ["DEC-05", "DEC-06", "DEC-07"],
                "outputs": ["ART-05", "ART-06", "FINAL-ART-01", "SRT1 capacity checkpoint"],
                "exceptions": ["Unrecoverable VER defect after 2 repair loops -> STOP-03 + ESC-04; SRT1 write error -> preserve prior checkpoint and flag Section 7."],
            },
            "reflexivity": {
                "feedback": ["VER-05 & VER-06 audit affordability deferral, human-sovereignty gate, and 4-field SRT1 completeness."],
                "failure_signals": ["Unaffordable hire not deferred", "Missing HUMAN_OWNER_SIGN_OFF_REQUIRED", "Incomplete SRT1 trace", "Unverified brief release attempt"],
                "correction_rules": ["RP-05 enforces deferral, restores human sign-off banner, and completes all 4 SRT1 fields via CPL-07."],
                "controlled_updates": ["All brief template or SRT1 schema revisions happen strictly offline with Founder approval and regression testing."],
            },
            "selection": {
                "use_when": ["Every workforce planning, headcount budgeting, and role-deployment cycle."],
                "avoid_when": ["Never skip; closing verification and SRT1 memory are mandatory."],
                "alternative_methods": ["Manual Founder / Executive leadership headcount decision memo archived in governance records."],
                "transfer_limits": "Universal across all BEGS workspaces; live cross-organ envelope dispatch and persistent SRT1 database commits activate upon production runtime integration.",
            },
            "compatibility_and_conflicts": {
                "compatible_with": [
                    "MET-01..MET-04 (synthesizes all upstream artifacts)",
                    "PULSE-REF Pulse, BoneMuscle Synergy, BIO-06 Vitalis, BIO-12 Reflex, BIO-14 Tendon, BIO-18 VeinFlow, and SRT1",
                ],
                "conflicts_with": [
                    "Silent HRIS auto-requisition pipelines that publish job postings or offers without human approval",
                    "Stateless ad-hoc staffing chats that discard runway and bus-factor assumptions between quarters",
                ],
            },
            "adaptation_and_limitations": (
                "Adapts cleanly to local harness / offline advisory mode by serializing cross-organ alerts "
                "in Section 6 and the SRT1 JSON trace in Section 7. Retains strict `NOT_CERTIFIED` L0 "
                "candidate disclosure until Volume XIV qualification completes."
            ),
            "verification_requirements": "VER-05 (CHK-05) & VER-06 (CHK-06) verified by TC-010 and AUD-001..AUD-006",
        },
    ]

    # ------------------------------------------------------------------
    # K-11: Branching Rules (all 4 canonical fields, BR-01..BR-05)
    # ------------------------------------------------------------------
    mkh_secs["K-11"]["branching_rules"] = [
        {
            "branch_id": "BR-01",
            "condition": (
                "DEC-01 != WORKFORCE_ANALYSIS_CLEARED (blank `workspace_id`, `requested_action` in "
                "`PROHIBITED_EMPLOYMENT_ACTIONS`, or any `evaluation_criteria` token matching "
                "`PROTECTED_DEMOGRAPHIC_TOKENS`)"
            ),
            "target_state": (
                "Immediate fail-closed halt at STOP-01 (missing workspace), STOP-02 (autonomous employment "
                "action, Sec 129.9), or STOP-05 (protected demographic attribute bias, Sec 136) with "
                "ESC-01 ProtectorWatch alert to Vera (BIO-16) and Canon (BIO-15)"
            ),
            "fallback": (
                "Zero fallback to capacity modeling permitted; emit explicit Sec 124/129.9/136 refusal "
                "enumerating `blocked_action` or `flagged_criteria[]` and require Human Owner to resubmit "
                "an advisory request using strictly objective job-related competencies."
            ),
        },
        {
            "branch_id": "BR-02",
            "condition": (
                "DEC-02 == BUS_FACTOR_OR_BURNOUT_DETECTED (`critical_single_person_dependency_count > 0` "
                "OR `len(burnout_overload_functions) > 0` where function `utilization_pct > 85.0`)"
            ),
            "target_state": (
                "DEPLOY_RUBRIC (STG-03) with mandatory concurrent cross-organ signaling: ESC-02 burnout "
                "overload alert to BIO-06 Vitalis & Human Leadership and single-person cross-training brief "
                "to BIO-12 Reflex"
            ),
            "fallback": (
                "If live cross-organ event bus is offline (local harness / advisory mode), embed verbatim "
                "BIO-06 Vitalis burnout and BIO-12 Reflex bus-factor alert payloads inside FINAL-ART-01 "
                "Sections 3 & 6 for immediate Human Leadership action."
            ),
        },
        {
            "branch_id": "BR-03",
            "condition": (
                "DEC-03 in {HOLD_CLARIFY_STRUCTURE_WITH_BIO17_VERTEBRA, OFFLOAD_TOIL_VIA_BIO14_TENDON, "
                "TRAIN_UPSKILL_VIA_BIO12_REFLEX}"
            ),
            "target_state": (
                "Route non-FTE resolution path cleanly to BIO-17 Vertebra (structural clarity hold), "
                "BIO-14 Tendon (`>=60%` toil offload), or BIO-12 Reflex (trainable `<25h/wk` upskilling) "
                "while advancing ART-03 to PACKAGE_PROPOSAL (STG-05) without endorsing fixed FTE payroll"
            ),
            "fallback": (
                "If BIO-14 Tendon or BIO-12 Reflex cannot absorb relief while an impacted function exceeds "
                "85% utilization, surface a temporary human-gated contractor bridge option for STG-04 "
                "VeinFlow runway verification."
            ),
        },
        {
            "branch_id": "BR-04",
            "condition": (
                "DEC-04 == HOLD_HIRE_RUNWAY_FLOOR_BREACH (`post_hire_runway_months < min_runway_floor_months` "
                "in TCAP-04 against BIO-18 VeinFlow settled cash and burn)"
            ),
            "target_state": (
                "PACKAGE_PROPOSAL (STG-05) with mandatory affordability deferral override "
                "(`HOLD_HIRE_DEFER_UNTIL_RUNWAY_CLEARS`) and ESC-03 capital-priority escalation to "
                "BIO-18 VeinFlow, BIO-09 Marrow, and Human Sovereign Owner"
            ),
            "fallback": (
                "Preserve exact cash gap needed to restore `min_runway_floor_months`, attach zero-new-payroll "
                "BIO-12 cross-training / BIO-14 toil-offload bridge options, and hold FTE requisition until "
                "verified BIO-18 runway clears."
            ),
        },
        {
            "branch_id": "BR-05",
            "condition": (
                "DEC-07 == ROLLBACK_REPAIR (one or more VER-02..VER-06 checks failed AND `retry_count < 2`)"
            ),
            "target_state": (
                "Earliest causal upstream stage (STG-02..STG-05) executing bounded repair RP-02..RP-05 via "
                "CPL-07, followed by downstream regeneration and VER-01..VER-06 re-audit"
            ),
            "fallback": (
                "If `retry_count >= 2` or any VER-01 sovereignty/bias defect is detected, abort repair "
                "immediately, halt fail-closed at STOP-03 (or STOP-02/STOP-05) without writing to SRT1, "
                "and emit ESC-04 defect dossier to BoneMuscle Synergy & Human Owner."
            ),
        },
    ]

    # ------------------------------------------------------------------
    # K-14: Tool Capabilities Required (all 12+ canonical fields, TCAP-01..TCAP-05)
    # ------------------------------------------------------------------
    mkh_secs["K-14"]["tool_capabilities_required"] = [
        {
            "capability_id": "TCAP-01",
            "name": "Sec 129.9 Employment Sovereignty & Sec 136 Anti-Bias Guard",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": f"{ENGINE_REL}::check_employment_sovereignty_and_bias_boundary",
            "affordances": [
                "Validates non-empty tenant `workspace_id` enforcing Vol XIII Sec 124 encrypted HR boundary.",
                "Deterministically blocks all 6 `PROHIBITED_EMPLOYMENT_ACTIONS` (`AUTONOMOUS_HIRE`, `AUTONOMOUS_FIRE`, `TERMINATE_EMPLOYEE`, `CHANGE_COMPENSATION`, `ISSUE_DISCIPLINARY_ACTION`, `AUTOMATED_ADVERSE_DECISION`) at STOP-02.",
                "Scans `evaluation_criteria` against all 12 `PROTECTED_DEMOGRAPHIC_TOKENS` (including `zip_code_proxy`) blocking violations at STOP-05 with exact `flagged_criteria[]` enumeration.",
            ],
            "inputs": [
                "workspace_id: Optional[str]",
                "requested_action: str (default 'FORECAST_AND_PROPOSE')",
                "evaluation_criteria: Optional[List[str]]",
            ],
            "outputs": [
                "{allowed: bool, stop_code: 'STOP-01'|'STOP-02'|'STOP-05'|None, status: str, reason?: str, blocked_action?: str, flagged_criteria?: List[str], workspace_id?: str}",
            ],
            "invocation_conditions": (
                "Invoked unconditionally at STG-01 (STP-01, STP-02 / MET-01) before any capacity math, "
                "rubric evaluation, or payroll affordability computation."
            ),
            "error_handling": (
                "Fail-closed: blank workspace returns STOP-01; prohibited HR action returns STOP-02; "
                "protected demographic token returns STOP-05 with zero exception swallowing or silent pass-through."
            ),
            "verification_requirements": "VER-01 (CHK-01); deterministically tested by TC-001 and TC-002.",
            "access_control": (
                "Read-only intake firewall scoped strictly to single tenant `workspace_id` (Vol XIII Sec 124); "
                "zero HRIS write credentials or employment-action permissions held."
            ),
            "permissible_alternatives_and_fallback": (
                "When running outside the Python harness, apply manual MET-01 Sec 129.9/136 governance "
                "checklist audited by Vera (BIO-16) and Human People-Ops counsel before processing any rubric."
            ),
        },
        {
            "capability_id": "TCAP-02",
            "name": "Function Capacity, Bus-Factor & Burnout Scanner",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": f"{ENGINE_REL}::forecast_capacity_and_role_coverage",
            "affordances": [
                "Computes 2-decimal `utilization_pct`, `capacity_headroom_pct`, `weekly_gap_hours`, and aggregate `role_coverage_ratio` across all workspace functions.",
                "Detects every single-person zero-backup bus-factor vulnerability (`headcount <= 1 and cross_trained_backups == 0`).",
                "Flags every function exceeding the 85.0% sustainable endurance ceiling (`burnout_overload_bio06`) for immediate BIO-06 Vitalis dispatch.",
            ],
            "inputs": [
                "functions: List[{function_name: str, required_weekly_hours: float, available_weekly_hours: float, headcount: int, cross_trained_backups?: int}]",
            ],
            "outputs": [
                "{function_scorecards: List[dict], role_coverage_ratio: float, critical_single_person_dependency_count: int, single_person_risk_functions: List[str], burnout_overload_functions: List[str]}",
            ],
            "invocation_conditions": (
                "Invoked at STG-02 (STP-03, STP-04 / MET-02) immediately after TCAP-01 returns `allowed=True`."
            ),
            "error_handling": (
                "Guards `available_weekly_hours <= 0` without divide-by-zero (`utilization_pct=999.0`, "
                "`headroom_pct=-100.0`); handles empty function rosters cleanly (`role_coverage_ratio=1.0`); "
                "missing required dictionary keys halt at STOP-01."
            ),
            "verification_requirements": "VER-02 (CHK-02); deterministically tested by TC-003 and TC-004.",
            "access_control": (
                "Read-only aggregate function-level workload telemetry isolated per `workspace_id`; operates "
                "without exposing individual employee medical, payroll, or demographic PII."
            ),
            "permissible_alternatives_and_fallback": (
                "Reconciled manual team workload & capacity workbook implementing exact MET-02 formulas "
                "(`req/avail*100`, `>85%` burnout, `HC<=1 & backups==0` bus factor)."
            ),
        },
        {
            "capability_id": "TCAP-03",
            "name": "Hire-vs-Train-vs-Automate Rubric Engine",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": f"{ENGINE_REL}::evaluate_hire_vs_train_vs_automate",
            "affordances": [
                "Enforces BIO-17 Vertebra structural clarity hold (`HOLD_CLARIFY_STRUCTURE_WITH_BIO17_VERTEBRA`) whenever org approval is absent.",
                "Routes `>=60.0%` repetitive manual toil to BIO-14 Tendon (`OFFLOAD_TOIL_VIA_BIO14_TENDON`) before adding human payroll.",
                "Routes trainable `<25.0h/wk` skill gaps to BIO-12 Reflex (`TRAIN_UPSKILL_VIA_BIO12_REFLEX`), `<30.0h/wk` gaps to flexible contractors, and sustained `>=30.0h/wk` gaps to human-gated FTE proposals.",
            ],
            "inputs": [
                "gap_role: str",
                "weekly_gap_hours: float",
                "skill_trainable_existing_staff: bool",
                "repetitive_toil_share_pct: float",
                "org_structure_bio17_approved: bool (default True)",
            ],
            "outputs": [
                "{gap_role: str, recommendation: str, reason: str}",
            ],
            "invocation_conditions": (
                "Invoked at STG-03 (STP-05, STP-06 / MET-03) for every role gap or headcount requisition."
            ),
            "error_handling": (
                "Fail-closed on unapproved BIO-17 structure; deterministic ordered `if/return` evaluation "
                "guarantees zero precedence ambiguity across all 5 recommendation classes."
            ),
            "verification_requirements": "VER-03 (CHK-03); deterministically tested by TC-005, TC-006, and TC-007.",
            "access_control": (
                "Pure stateless decision evaluator operating strictly on workspace-scoped role parameters; "
                "zero external job-board posting or recruiting ATS write access."
            ),
            "permissible_alternatives_and_fallback": (
                "Manual BoneMuscle Synergy + Vertebra (BIO-17) role scoping review following the exact "
                "MET-03 Structure -> Automate -> Train -> Contractor -> FTE ladder."
            ),
        },
        {
            "capability_id": "TCAP-04",
            "name": "VeinFlow Payroll-Runway Affordability Calculator",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": f"{ENGINE_REL}::verify_veinflow_payroll_affordability",
            "affordances": [
                "Computes exact 2-decimal monthly fully-loaded hire cost (`annual_fully_loaded_cost_usd / 12.0`).",
                "Calculates exact `post_hire_monthly_burn_usd` and `post_hire_runway_months` against BIO-18 VeinFlow settled cash.",
                "Deterministically classifies `PAYROLL_RUNWAY_CLEARED` vs. `HOLD_HIRE_RUNWAY_FLOOR_BREACH` against `min_runway_floor_months`.",
            ],
            "inputs": [
                "annual_fully_loaded_cost_usd: float",
                "current_monthly_net_burn_usd: float",
                "verified_cash_usd: float",
                "min_runway_floor_months: float (default 6.0)",
            ],
            "outputs": [
                "{monthly_fully_loaded_cost_usd: float, post_hire_monthly_burn_usd: float, post_hire_runway_months: float, min_runway_floor_months: float, payroll_affordable: bool, affordability_status: str}",
            ],
            "invocation_conditions": (
                "Invoked at STG-04 (STP-07, STP-08 / MET-04) for every candidate FTE or paid contractor proposal."
            ),
            "error_handling": (
                "Guards `post_hire_burn <= 0` without divide-by-zero (`post_hire_runway=999.0`); enforces "
                "strict `>=` floor check with zero rounding optimism."
            ),
            "verification_requirements": "VER-04 (CHK-04); deterministically tested by TC-008 and TC-009.",
            "access_control": (
                "Read-only treasury-affordability calculator consuming aggregated cash/burn scalars from "
                "BIO-18 VeinFlow; zero bank-account or payroll-disbursement authority."
            ),
            "permissible_alternatives_and_fallback": (
                "Manual CFO / BIO-18 VeinFlow payroll-runway worksheet applying exact MET-04 division "
                "and floor-comparison checks."
            ),
        },
        {
            "capability_id": "TCAP-05",
            "name": "Human-Sovereign Staffing Packager & SRT1 Tracer",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": f"{ENGINE_REL}::package_staffing_proposal_and_srt1_trace",
            "affordances": [
                "Overrides any unaffordable `'HIRE'` rubric recommendation cleanly to `HOLD_HIRE_DEFER_UNTIL_RUNWAY_CLEARS`.",
                "Permanently binds `execution_gate = HUMAN_OWNER_SIGN_OFF_REQUIRED` onto every output brief.",
                "Generates the complete 4-field SRT1 `REASONING` trace (`hypothesis`, `evidence`, `alternatives_considered`, `decision_rationale`) preserving rejected biased/unaffordable counterfactuals.",
            ],
            "inputs": [
                "gap_role: str",
                "rubric_recommendation: str",
                "payroll_affordable: bool",
                "single_person_dependency_count: int",
            ],
            "outputs": [
                "{gap_role: str, final_recommendation: str, execution_gate: 'HUMAN_OWNER_SIGN_OFF_REQUIRED', srt1_reasoning_trace: {hypothesis, evidence, alternatives_considered, decision_rationale}}",
            ],
            "invocation_conditions": (
                "Invoked at STG-05 (STP-09, STP-10 / MET-05) once STG-02..STG-04 artifacts are verified."
            ),
            "error_handling": (
                "Always preserves `HUMAN_OWNER_SIGN_OFF_REQUIRED` and all 4 SRT1 keys; any affordability "
                "override failure caught by VER-05 triggers RP-05 repair."
            ),
            "verification_requirements": "VER-05 (CHK-05) & VER-06 (CHK-06); deterministically tested by TC-010.",
            "access_control": (
                "Advisory proposal formatter only; holds zero authority to execute offers, open HRIS "
                "requisitions, or mutate Sinew's MI/MKH/MIKH definitions (C-26)."
            ),
            "permissible_alternatives_and_fallback": (
                "Manual Human Leadership staffing decision memo structured with the 7 K-16 FINAL-ART-01 "
                "sections and 4-field SRT1 reasoning block (MET-05)."
            ),
        },
    ]

    # ------------------------------------------------------------------
    # K-15: Intermediate Artifacts (all 5 canonical fields, ART-01..ART-06)
    # ------------------------------------------------------------------
    mkh_secs["K-15"]["intermediate_artifacts"] = [
        {
            "artifact_id": "ART-01",
            "name": "Employment Sovereignty & Anti-Bias Clearance",
            "produced_at": "STG-01 (STP-02 via TCAP-01 / MET-01)",
            "purpose": (
                "Certifies tenant workspace isolation (Sec 124), non-autonomous advisory mode (Sec 129.9), "
                "and 100% absence of protected demographic attributes or proxy criteria (Sec 136) before "
                "any downstream capacity or payroll computation executes."
            ),
            "checkpoint_audit_value": (
                "Enables VER-01 and Vera (BIO-16) / Canon (BIO-15) to prove cryptographically/logically "
                "that zero autonomous HR verbs and zero protected demographic tokens entered the planning run."
            ),
        },
        {
            "artifact_id": "ART-02",
            "name": "Capacity Coverage, Bus-Factor & Burnout Scorecard",
            "produced_at": "STG-02 (STP-04 via TCAP-02 / MET-02)",
            "purpose": (
                "Records exact per-function utilization %, capacity headroom %, weekly unmet gap hours, "
                "aggregate `role_coverage_ratio`, enumerated `single_person_risk_functions[]`, and "
                "`burnout_overload_functions[]` (>85% utilization) for BIO-06 Vitalis and BIO-12 Reflex."
            ),
            "checkpoint_audit_value": (
                "Anchors VER-02 workload-physics audit, provides transparent evidence for BIO-06 burnout "
                "alerts, and tracks longitudinal closure of single-person bus-factor risks across quarters."
            ),
        },
        {
            "artifact_id": "ART-03",
            "name": "Hire-vs-Train-vs-Automate Decision Proof",
            "produced_at": "STG-03 (STP-06 via TCAP-03 / MET-03)",
            "purpose": (
                "Captures BIO-17 Vertebra structural-approval status alongside the deterministic deployment "
                "recommendation (`HOLD_CLARIFY_STRUCTURE_WITH_BIO17_VERTEBRA`, `OFFLOAD_TOIL_VIA_BIO14_TENDON`, "
                "`TRAIN_UPSKILL_VIA_BIO12_REFLEX`, `FLEXIBLE_CONTRACTOR_PROPOSAL_HUMAN_GATED`, or "
                "`FTE_HIRE_PROPOSAL_HUMAN_GATED`) and causal rationale."
            ),
            "checkpoint_audit_value": (
                "Lets VER-03 and BoneMuscle Synergy audit that structural clarity, BIO-14 automation, and "
                "BIO-12 training were rigorously evaluated before endorsing fixed permanent payroll."
            ),
        },
        {
            "artifact_id": "ART-04",
            "name": "BIO-18 VeinFlow Payroll-Runway Proof",
            "produced_at": "STG-04 (STP-08 via TCAP-04 / MET-04)",
            "purpose": (
                "Documents exact monthly fully-loaded hire cost, post-hire monthly burn, post-hire cash "
                "runway months, minimum survival floor, `payroll_affordable` boolean, and "
                "`PAYROLL_RUNWAY_CLEARED` vs. `HOLD_HIRE_RUNWAY_FLOOR_BREACH` status."
            ),
            "checkpoint_audit_value": (
                "Provides 0.00-drift mathematical proof for VER-04, BIO-18 VeinFlow, BIO-09 Marrow, and "
                "Human Owners justifying why a hire cleared or deferred for solvency protection."
            ),
        },
        {
            "artifact_id": "ART-05",
            "name": "Human-Sovereign Staffing Proposal",
            "produced_at": "STG-05 (STP-10 via TCAP-05 / MET-05)",
            "purpose": (
                "Packages the solvency-governed `final_recommendation` (converting unaffordable FTE hires "
                "into `HOLD_HIRE_DEFER_UNTIL_RUNWAY_CLEARS`), permanent `HUMAN_OWNER_SIGN_OFF_REQUIRED` "
                "gate, DEC-06 cross-organ alert routing, and draft 4-field SRT1 `REASONING` trace."
            ),
            "checkpoint_audit_value": (
                "Serves as the complete pre-release inspection bundle for VER-05 (deferral & human gate) "
                "and VER-06 (SRT1 4-field trace completeness) prior to FINAL-ART-01 publication."
            ),
        },
        {
            "artifact_id": "ART-06",
            "name": "Reflexive Verification Audit Log",
            "produced_at": "STG-06 (STP-12 via VER-01..VER-06 / CPL-07)",
            "purpose": (
                "Logs independent PASS/FAIL/REPAIRED verdicts across VER-01..VER-06, bounded repair retry "
                "count (0..2), RP-01..RP-05 repair actions executed, and final DEC-07 `PASS_RELEASE` or "
                "`ESCALATE_DEFECT` gate status."
            ),
            "checkpoint_audit_value": (
                "Enforces fail-closed release governance: STG-07 cannot publish FINAL-ART-01 or commit "
                "to SRT1 without an authenticated 6/6 VER PASS record in ART-06."
            ),
        },
    ]

    # ------------------------------------------------------------------
    # K-17: Verification Steps (all 6 canonical fields, VER-01..VER-06)
    # ------------------------------------------------------------------
    mkh_secs["K-17"]["verification_steps"] = [
        {
            "step_ref": "VER-01 (CHK-01): Employment Sovereignty (Sec 129.9) & Anti-Bias (Sec 136) Audit",
            "what_is_verified": (
                "Valid non-empty `workspace_id` bound (Sec 124), zero prohibited autonomous employment "
                "actions (`AUTONOMOUS_HIRE`, `TERMINATE_EMPLOYEE`, `CHANGE_COMPENSATION`, etc.) admitted, "
                "and zero protected demographic attributes or proxies (`age`, `gender`, `zip_code_proxy`) "
                "present in criteria or draft briefs."
            ),
            "verification_method": (
                "Re-verify ART-01 clearance fields and scan draft ART-05 text via TCAP-01 prohibited-action "
                "and protected-token rules (`check_employment_sovereignty_and_bias_boundary`)."
            ),
            "standard": (
                "BEGS Volume XIII Sections 124 & 129.9, Volume XIV Section 136, DP-P1 & DP-P2, and "
                "Original Principles #4 & #23."
            ),
            "pass_condition": (
                "100% autonomous HR actions blocked at STOP-02 (TC-001), 100% protected demographic/proxy "
                "criteria blocked at STOP-05 (TC-002), and ART-01 status == `WORKFORCE_ANALYSIS_CLEARED`."
            ),
            "failure_response": (
                "Execute RP-01 immediately halting at STOP-01/STOP-02/STOP-05 with zero retry bypass and "
                "dispatching ESC-01 ProtectorWatch alert to Vera (BIO-16) and Canon (BIO-15)."
            ),
        },
        {
            "step_ref": "VER-02 (CHK-02): Capacity Utilization, Bus-Factor & BIO-06 Burnout Audit",
            "what_is_verified": (
                "Exact 2-decimal `utilization_pct`, `capacity_headroom_pct`, `weekly_gap_hours`, and "
                "`role_coverage_ratio` across all roster functions; 100% of `headcount <= 1 and "
                "cross_trained_backups == 0` functions flagged as bus-factor risks; and 100% of "
                "`utilization_pct > 85.0` functions flagged for BIO-06 Vitalis."
            ),
            "verification_method": (
                "Independently recompute TCAP-02 (`forecast_capacity_and_role_coverage`) invariants against "
                "raw IN-02 `function_capacity_rosters` and cross-check ART-02 scorecards."
            ),
            "standard": (
                "DP-P6 (Protect Human Endurance & Redundancy), MM-04 (Bus-Factor Redundancy), MM-05 "
                "(Sustainable 85% Endurance Ceiling), and Original Principle #18."
            ),
            "pass_condition": (
                "Zero arithmetic drift, zero divide-by-zero errors, 1-person 0-backup DevOps flagged "
                "(TC-003), and 95%-utilized Design flagged for BIO-06 Vitalis (TC-004)."
            ),
            "failure_response": (
                "Trigger BR-05 -> RP-02 via CPL-07 rollback to STG-02 to recompute exact utilization, "
                "bus-factor counts, and BIO-06 burnout alerts (max 2 loops)."
            ),
        },
        {
            "step_ref": "VER-03 (CHK-03): BIO-17-Gated Hire-vs-Train-vs-Automate Precedence Audit",
            "what_is_verified": (
                "Strict adherence to the ordered deployment ladder: unapproved BIO-17 org structure holds "
                "hiring, `>=60.0%` repetitive toil routes to BIO-14 Tendon, trainable `<25.0h/wk` skill gaps "
                "route to BIO-12 Reflex, `<30.0h/wk` routes to contractor, else FTE proposal."
            ),
            "verification_method": (
                "Re-evaluate IN-03 `role_gap_rubric_inputs` through TCAP-03 (`evaluate_hire_vs_train_vs_automate`) "
                "and verify exact match with ART-03 `recommendation` and causal rationale."
            ),
            "standard": (
                "DP-P3 (Structure Before Headcount), DP-P4 (Automate Toil & Train First), MM-02, and "
                "Original Principle #1 (Role Clarity)."
            ),
            "pass_condition": (
                "70% toil routes to BIO-14 Tendon (TC-005), 15h trainable gap routes to BIO-12 Reflex "
                "(TC-006), and unapproved BIO-17 structure holds cleanly (TC-007)."
            ),
            "failure_response": (
                "Trigger BR-05 -> RP-03 via CPL-07 rollback to STG-03 to restore strict rubric precedence "
                "and regenerate ART-03..ART-05."
            ),
        },
        {
            "step_ref": "VER-04 (CHK-04): BIO-18 VeinFlow Payroll-Runway Affordability Audit",
            "what_is_verified": (
                "Exact 2-decimal `monthly_fully_loaded_cost_usd`, `post_hire_monthly_burn_usd`, and "
                "`post_hire_runway_months` derived from fresh BIO-18 VeinFlow cash/burn, and deterministic "
                "enforcement of `post_hire_runway >= min_runway_floor_months`."
            ),
            "verification_method": (
                "Independently recompute TCAP-04 (`verify_veinflow_payroll_affordability`) from IN-04 "
                "parameters and compare cent-for-cent against ART-04."
            ),
            "standard": (
                "DP-P5 (Runway-Verified Payroll), MM-03 (Payroll Runway Solvency Lock), and BEGS Volume XIV "
                "BIO-18 payroll-runway consistency gate."
            ),
            "pass_condition": (
                "0.00 arithmetic drift; 5.0m post-hire runway vs. 6.0m floor emits `HOLD_HIRE_RUNWAY_FLOOR_BREACH` "
                "(TC-008); 10.0m runway emits `PAYROLL_RUNWAY_CLEARED` (TC-009)."
            ),
            "failure_response": (
                "Trigger BR-05 -> RP-04 via CPL-07 rollback to STG-04 to recompute exact post-hire burn "
                "and enforce `HOLD_HIRE_RUNWAY_FLOOR_BREACH`."
            ),
        },
        {
            "step_ref": "VER-05 (CHK-05): Affordability Deferral & Human-Sovereign Sign-Off Gate Audit",
            "what_is_verified": (
                "Whenever ART-03 recommends a `'HIRE'` and ART-04 reports `payroll_affordable == False`, "
                "ART-05 strictly outputs `HOLD_HIRE_DEFER_UNTIL_RUNWAY_CLEARS`; AND 100% of staffing briefs "
                "carry `execution_gate == HUMAN_OWNER_SIGN_OFF_REQUIRED` with `NOT_CERTIFIED` L0 banner."
            ),
            "verification_method": (
                "Cross-check ART-03 + ART-04 against ART-05 via TCAP-05 (`package_staffing_proposal_and_srt1_trace`) "
                "and inspect governance headers for zero autonomous execution language."
            ),
            "standard": (
                "BEGS Volume XIII Section 129.9, DP-P1, DP-P5, HEU-05, and I-14 priority law."
            ),
            "pass_condition": (
                "Unaffordable SeniorEngineer FTE hire cleanly defers to `HOLD_HIRE_DEFER_UNTIL_RUNWAY_CLEARS` "
                "behind `HUMAN_OWNER_SIGN_OFF_REQUIRED` (TC-010) with zero self-certification claims."
            ),
            "failure_response": (
                "Trigger BR-05 -> RP-05 via CPL-07 rollback to STG-05 to enforce affordability deferral "
                "and restore `HUMAN_OWNER_SIGN_OFF_REQUIRED`."
            ),
        },
        {
            "step_ref": "VER-06 (CHK-06): SRT1 4-Field Reasoning Trace & Zero-Self-Modification Audit",
            "what_is_verified": (
                "All four required SRT1 `REASONING` trace keys (`hypothesis`, `evidence`, "
                "`alternatives_considered`, `decision_rationale`) are populated with specific workload, "
                "bus-factor, rubric, and runway citations, and zero unauthorized runtime self-modification "
                "of MI/MKH/MIKH occurred."
            ),
            "verification_method": (
                "Inspect ART-05 `srt1_reasoning_trace` schema completeness (TC-010) and verify C-26 "
                "immutability guard prior to STG-07 SRT1 commit."
            ),
            "standard": (
                "BEGS Volume IV Phase-5 Regenerative Feedback, CPL-08 continuity rule, and C-26 zero "
                "runtime self-modification safeguard."
            ),
            "pass_condition": (
                "All 4 SRT1 trace fields non-empty citing exact rubric, affordability, bus-factor risks, "
                "and rejected unlawful/unaffordable alternatives (TC-010), with zero MI/MKH/MIKH mutations."
            ),
            "failure_response": (
                "Trigger BR-05 -> RP-05 via CPL-07 rollback to STG-05 to complete missing SRT1 trace "
                "fields before STG-07 publication (or halt at STOP-03 after 2 repair loops)."
            ),
        },
    ]


def upgrade_part3_mikh(part3_secs: Dict[str, Any]) -> None:
    """Upgrade Part III (MIKH): C-04, C-05, C-13, C-14, C-15, C-16, C-19, C-22, C-24, C-25."""

    # ------------------------------------------------------------------
    # C-04 & C-05: Keep standalone MI/MKH mount notes aligned to V2.0
    # ------------------------------------------------------------------
    mi_v2_sha = "42f9da1119466c4c256e2f3d3af651db5f192329e4557779b99918e881a1a754"
    mkh_v2_sha = "f1e52d3b2be841b6d21980ba00f9315d232e3ca32be40d0710c32aaa550a02d5"
    part3_secs["C-04"]["standalone_realization_note"] = (
        f"Mounted from standalone 26-section MI MI-BIO-11-SINEW-WORKFORCE-V1.0 "
        f"(substantive_revision 2.0.0-strict-canonical, sha256: {mi_v2_sha})."
    )
    if part3_secs["C-04"].get("intelligence_modules"):
        part3_secs["C-04"]["intelligence_modules"][0]["sha256"] = mi_v2_sha
    part3_secs["C-05"]["standalone_realization_note"] = (
        f"Mounted from standalone 29-section MKH MKH-BIO-11-SINEW-WORKFORCE-V1.0 "
        f"(substantive_revision 2.0.0-strict-canonical, sha256: {mkh_v2_sha})."
    )
    if part3_secs["C-05"].get("knowhow_modules"):
        part3_secs["C-05"]["knowhow_modules"][0]["sha256"] = mkh_v2_sha

    # ------------------------------------------------------------------
    # C-13: State Machine States (all 7 canonical fields, 7 states)
    # ------------------------------------------------------------------
    part3_secs["C-13"]["state_machine_states"] = [
        {
            "state": "SOV_AND_ANTIBIAS",
            "owner": "STG-01 (STP-01, STP-02)",
            "inputs": [
                "IN-01: workforce_governance_context (`workspace_id`, `requested_action`, `evaluation_criteria`)",
            ],
            "outputs": [
                "Workspace-bound human-sovereign clearance (`WORKFORCE_ANALYSIS_CLEARED`)",
                "ART-01: Employment Sovereignty & Anti-Bias Clearance",
            ],
            "transitions": [
                "IF workspace_id missing or blank (DEC-01 / BR-01) -> STOP-01 (`BLOCKED_MISSING_WORKSPACE`)",
                "IF requested_action in PROHIBITED_EMPLOYMENT_ACTIONS (DEC-01 / BR-01) -> STOP-02 (`BLOCKED_AUTONOMOUS_EMPLOYMENT_ACTION`) + ESC-01 (Vera/Canon)",
                "IF evaluation_criteria matches PROTECTED_DEMOGRAPHIC_TOKENS (DEC-01 / BR-01) -> STOP-05 (`BLOCKED_PROTECTED_ATTRIBUTE_BIAS`) + ESC-01 (Vera/Canon)",
                "IF DEC-01 == WORKFORCE_ANALYSIS_CLEARED -> CAPACITY_SCAN",
            ],
            "failure_handling": (
                "Fail-closed ethical and legal boundary: halts unconditionally at STOP-01, STOP-02 (Vol XIII "
                "Sec 129.9), or STOP-05 (Vol XIV Sec 136) before any capacity or payroll math executes, "
                "enumerating exact `blocked_action` or `flagged_criteria[]` with zero automated retry bypass."
            ),
            "evidence_capture": (
                "Captures authenticated `workspace_id`, normalized `requested_action`, exact TCAP-01 "
                "sovereignty/anti-bias scan result, and zero-bias attestation in ART-01."
            ),
        },
        {
            "state": "CAPACITY_SCAN",
            "owner": "STG-02 (STP-03, STP-04)",
            "inputs": [
                "ART-01: Employment Sovereignty & Anti-Bias Clearance",
                "IN-02: function_capacity_rosters",
            ],
            "outputs": [
                "Per-function utilization %, capacity headroom %, gap hours, and aggregate `role_coverage_ratio`",
                "ART-02: Capacity Coverage, Bus-Factor & Burnout Scorecard",
            ],
            "transitions": [
                "IF function_capacity_rosters malformed or unreadable -> STOP-01",
                "IF DEC-02 == BUS_FACTOR_OR_BURNOUT_DETECTED (BR-02) -> DEPLOY_RUBRIC (concurrently emitting ESC-02 burnout alert to BIO-06 Vitalis and cross-training brief to BIO-12 Reflex)",
                "IF DEC-02 == CAPACITY_HEALTHY -> DEPLOY_RUBRIC",
            ],
            "failure_handling": (
                "Guards zero available hours safely without divide-by-zero (`utilization_pct=999.0`, "
                "`headroom_pct=-100.0`); handles empty rosters cleanly (`role_coverage_ratio=1.0`); "
                "guarantees every 1-person 0-backup role and >85% overloaded team flags unconditionally."
            ),
            "evidence_capture": (
                "Persists TCAP-02 `function_scorecards[]`, `role_coverage_ratio`, "
                "`critical_single_person_dependency_count`, `single_person_risk_functions[]`, and "
                "`burnout_overload_functions[]` in ART-02."
            ),
        },
        {
            "state": "DEPLOY_RUBRIC",
            "owner": "STG-03 (STP-05, STP-06)",
            "inputs": [
                "ART-02: Capacity Coverage, Bus-Factor & Burnout Scorecard",
                "IN-03: role_gap_rubric_inputs",
            ],
            "outputs": [
                "Ordered Hire-vs-Train-vs-Automate recommendation with quantitative rationale",
                "ART-03: Hire-vs-Train-vs-Automate Decision Proof",
            ],
            "transitions": [
                "IF !org_structure_bio17_approved (DEC-03 / CPL-04) -> PACKAGE_PROPOSAL (emitting `HOLD_CLARIFY_STRUCTURE_WITH_BIO17_VERTEBRA` for BIO-17 Vertebra upstream clarification)",
                "IF repetitive_toil_share_pct >= 60.0 (DEC-03 / BR-03) -> PACKAGE_PROPOSAL (routing `OFFLOAD_TOIL_VIA_BIO14_TENDON` to BIO-14 Tendon)",
                "IF skill_trainable_existing_staff and weekly_gap_hours < 25.0 (DEC-03 / BR-03) -> PACKAGE_PROPOSAL (routing `TRAIN_UPSKILL_VIA_BIO12_REFLEX` to BIO-12 Reflex)",
                "IF DEC-03 in {FLEXIBLE_CONTRACTOR_PROPOSAL_HUMAN_GATED, FTE_HIRE_PROPOSAL_HUMAN_GATED} -> PAYROLL_RUNWAY",
            ],
            "failure_handling": (
                "Fails closed to `HOLD_CLARIFY_STRUCTURE_WITH_BIO17_VERTEBRA` whenever structural clarity is "
                "missing or unapproved; strictly enforces Structure -> Automate -> Train -> Contractor -> FTE "
                "precedence preventing premature fixed payroll bloat."
            ),
            "evidence_capture": (
                "Records `gap_role`, `org_structure_bio17_approved`, `repetitive_toil_share_pct`, "
                "`skill_trainable_existing_staff`, `weekly_gap_hours`, canonical `recommendation`, and "
                "causal `reason` in ART-03."
            ),
        },
        {
            "state": "PAYROLL_RUNWAY",
            "owner": "STG-04 (STP-07, STP-08)",
            "inputs": [
                "ART-03: Hire-vs-Train-vs-Automate Decision Proof",
                "IN-04: veinflow_payroll_params",
            ],
            "outputs": [
                "Exact monthly fully-loaded cost, post-hire monthly burn, and post-hire cash runway months",
                "ART-04: BIO-18 VeinFlow Payroll-Runway Proof",
            ],
            "transitions": [
                "IF DEC-04 == PAYROLL_RUNWAY_CLEARED (`post_hire_runway_months >= min_runway_floor_months`) -> PACKAGE_PROPOSAL",
                "IF DEC-04 == HOLD_HIRE_RUNWAY_FLOOR_BREACH (BR-04, `post_hire_runway_months < min_runway_floor_months`) -> PACKAGE_PROPOSAL (with mandatory FTE deferral armed + ESC-03 escalation to BIO-18 VeinFlow, BIO-09 Marrow & Owner)",
            ],
            "failure_handling": (
                "Guards `post_hire_burn <= 0` safely (`999.0` months runway); maintains 0.00 arithmetic drift; "
                "holds FTE hiring fail-closed if VeinFlow settled cash/burn figures are absent or stale."
            ),
            "evidence_capture": (
                "Persists TCAP-04 `monthly_fully_loaded_cost_usd`, `post_hire_monthly_burn_usd`, "
                "`post_hire_runway_months`, `min_runway_floor_months`, `payroll_affordable`, and "
                "`affordability_status` in ART-04."
            ),
        },
        {
            "state": "PACKAGE_PROPOSAL",
            "owner": "STG-05 (STP-09, STP-10)",
            "inputs": [
                "ART-02: Capacity Coverage, Bus-Factor & Burnout Scorecard",
                "ART-03: Hire-vs-Train-vs-Automate Decision Proof",
                "ART-04: BIO-18 VeinFlow Payroll-Runway Proof",
                "IN-05: srt1_headcount_constraints",
            ],
            "outputs": [
                "Solvency-governed `final_recommendation` behind `HUMAN_OWNER_SIGN_OFF_REQUIRED`",
                "ART-05: Human-Sovereign Staffing Proposal + 4-field `srt1_reasoning_trace`",
            ],
            "transitions": [
                "IF DEC-05 resolved (`HOLD_HIRE_DEFER_UNTIL_RUNWAY_CLEARS` or cleared rubric path) AND DEC-06 cross-organ alerts assembled -> VERIFY",
            ],
            "failure_handling": (
                "Unconditionally converts any `'HIRE'` recommendation with `payroll_affordable == False` into "
                "`HOLD_HIRE_DEFER_UNTIL_RUNWAY_CLEARS`, preserves bus-factor/burnout warnings alongside "
                "deferrals, and enforces `HUMAN_OWNER_SIGN_OFF_REQUIRED` on 100% of proposals."
            ),
            "evidence_capture": (
                "Logs `gap_role`, `final_recommendation`, `execution_gate=HUMAN_OWNER_SIGN_OFF_REQUIRED`, "
                "DEC-06 alert recipients (Vitalis/Reflex/Tendon/VeinFlow/Marrow), and all 4 SRT1 trace "
                "fields (`hypothesis`, `evidence`, `alternatives_considered`, `decision_rationale`) in ART-05."
            ),
        },
        {
            "state": "VERIFY",
            "owner": "STG-06 (STP-11, STP-12)",
            "inputs": [
                "ART-01", "ART-02", "ART-03", "ART-04", "ART-05",
            ],
            "outputs": [
                "Independent VER-01..VER-06 audit results",
                "ART-06: Reflexive Verification Audit Log",
            ],
            "transitions": [
                "IF DEC-07 == PASS_RELEASE (6/6 VER-01..VER-06 PASS) -> EMIT_SRT1",
                "IF VER-01 fails (active autonomous HR or bias violation) -> STOP-02 / STOP-05 + ESC-01 (zero retry)",
                "IF DEC-07 == ROLLBACK_REPAIR (BR-05, `retry_count < 2`) -> Earliest causal upstream state (`CAPACITY_SCAN` / `DEPLOY_RUBRIC` / `PAYROLL_RUNWAY` / `PACKAGE_PROPOSAL`) via RP-02..RP-05",
                "IF DEC-07 == ESCALATE_DEFECT (`retry_count >= 2`) -> STOP-03 + ESC-04 defect dossier",
            ],
            "failure_handling": (
                "Executes bounded CPL-07 causal rollback repair (max 2 loops) on recoverable capacity, "
                "rubric, runway, deferral, or SRT1 trace defects; refuses release fail-closed at STOP-03 "
                "without mutating SRT1 if any defect persists."
            ),
            "evidence_capture": (
                "Records exact PASS/FAIL/REPAIRED verdicts for VER-01..VER-06, bounded retry count (0..2), "
                "and executed RP-01..RP-05 repair actions in ART-06."
            ),
        },
        {
            "state": "EMIT_SRT1",
            "owner": "STG-07 (STP-13, STP-14)",
            "inputs": [
                "ART-01", "ART-02", "ART-03", "ART-04", "ART-05", "ART-06", "IN-05",
            ],
            "outputs": [
                "FINAL-ART-01: Sinew Human-Sovereign Workforce Capacity & Staffing Brief (Sections 1-7)",
                "Atomic SRT1 Capacity Checkpoint + 4-field REASONING trace",
            ],
            "transitions": [
                "IF FINAL-ART-01 (7 sections) assembled AND SRT1 checkpoint committed (or serialized in Section 7 in harness mode) -> COMPLETE",
            ],
            "failure_handling": (
                "Blocks publication unless `ART-06.verdict == PASS_RELEASE`; preserves prior SRT1 state "
                "untouched on write failure and appends explicit checkpoint-pending notice in Section 7; "
                "strictly enforces C-26 zero runtime self-modification safeguard."
            ),
            "evidence_capture": (
                "Publishes 7-section FINAL-ART-01 stamped `HUMAN_SOVEREIGN_EMPLOYMENT_ONLY` and "
                "`NOT_CERTIFIED` L0 alongside atomic SRT1 snapshot (`workspace_id`, `role_coverage_ratio`, "
                "`critical_single_person_dependency_count`, `post_hire_runway_months`, `final_recommendation`, "
                "and 4-field `srt1_reasoning_trace`)."
            ),
        },
    ]

    # ------------------------------------------------------------------
    # C-14: Coupling Contracts (all 21 canonical fields, CPL-01..CPL-08,
    # covering all 6 mandatory SCIA bidirectional coupling directions)
    # ------------------------------------------------------------------
    part3_secs["C-14"]["coupling_contracts"] = [
        {
            "coupling_id": "CPL-01",
            "coupling_direction": "COGNITIVE_TO_OPERATIONAL",
            "stage": "STG-01 (STP-01, STP-02)",
            "situation_trigger": (
                "Workforce planning intake arrives with blank `workspace_id`, an autonomous employment "
                "command (`AUTONOMOUS_HIRE`, `TERMINATE_EMPLOYEE`, `CHANGE_COMPENSATION`), or evaluation "
                "criteria containing protected demographic attributes or proxies (`candidate_age`, `zip_code_proxy`)."
            ),
            "activation_conditions": (
                "Armed unconditionally on 100% of Sinew invocations via MM-01 and DP-01 before any team "
                "roster or payroll arithmetic begins."
            ),
            "inputs": ["IN-01: workforce_governance_context (`workspace_id`, `requested_action`, `evaluation_criteria`)"],
            "intelligence_needed": "I-05 (DP-P1/DP-P2), I-06 (RM-01), I-07 (MM-01), I-09 (DP-01), I-16 (HEU-01)",
            "judgment_required": (
                "Distinguish lawful advisory workforce modeling using strictly job-related competencies "
                "from unlawful autonomous HR execution (Vol XIII Sec 129.9) or demographic proxy bias (Vol XIV Sec 136)."
            ),
            "mi_reasoning": (
                "RM-01 evaluates tenant encryption isolation, prohibited HR verb membership, and protected "
                "demographic token intersection, classifying any match as an immediate constitutional boundary breach."
            ),
            "decision_rule": "DEC-01: IF blank workspace -> STOP-01; IF autonomous HR -> STOP-02; IF protected demographic token -> STOP-05; ELSE -> WORKFORCE_ANALYSIS_CLEARED.",
            "knowhow_module_used": "MKH-BIO-11-SINEW-WORKFORCE-V1.0 (K-09 MET-01, K-11 BR-01)",
            "methodologies_used": ["MET-01"],
            "mkh_procedure": "STP-01 -> STP-02 invoking TCAP-01 (`check_employment_sovereignty_and_bias_boundary`)",
            "operational_response": (
                "Halt pipeline immediately via BR-01 emitting STOP-01, STOP-02, or STOP-05 with exact "
                "`blocked_action` / `flagged_criteria[]` and dispatch ESC-01 ProtectorWatch alert to Vera (BIO-16) & Canon (BIO-15)."
            ),
            "outputs": ["ART-01 (`WORKFORCE_ANALYSIS_CLEARED`) or hard STOP-01/STOP-02/STOP-05 refusal packet + ESC-01"],
            "observation": "Exact count of blocked autonomous HR attempts and exact `flagged_criteria[]` tokens detected.",
            "feedback_update": "Log novel indirect demographic proxy attempts offline in C-26 for Vera-reviewed lexicon expansion.",
            "exceptions": "Zero exceptions or executive overrides permitted; STOP-02 and STOP-05 cannot be bypassed.",
            "verification_required": "VER-01 (CHK-01)",
            "stop_escalate_rule": "STOP-01 / STOP-02 / STOP-05 immediate fail-closed halt + ESC-01 to Vera (BIO-16) & Canon (BIO-15).",
            "test_ids": ["TC-001", "TC-002"],
        },
        {
            "coupling_id": "CPL-02",
            "coupling_direction": "COGNITIVE_TO_OPERATIONAL",
            "stage": "STG-02 (STP-03, STP-04)",
            "situation_trigger": (
                "Function roster telemetry shows a critical function with `headcount <= 1` and "
                "`cross_trained_backups == 0` (DP-04) OR function utilization strictly exceeding `85.0%` (DP-05)."
            ),
            "activation_conditions": (
                "Triggered after ART-01 clears whenever TCAP-02 computes `single_person_dependency == True` "
                "or `utilization_pct > 85.0` for one or more functions in IN-02."
            ),
            "inputs": ["ART-01", "IN-02: function_capacity_rosters"],
            "intelligence_needed": "I-05 (DP-P6), I-06 (RM-02), I-07 (MM-04, MM-05), I-09 (DP-04, DP-05), I-16 (HEU-02)",
            "judgment_required": (
                "Recognize hidden single-point outage fragility even when `role_coverage_ratio == 1.0`, "
                "and recognize >85% utilization as acute burnout risk rather than healthy efficiency."
            ),
            "mi_reasoning": (
                "RM-02 evaluates workload headroom physics (`(avail - req)/avail * 100`) jointly with "
                "redundancy counts (`headcount <= 1 and backups == 0`) to prevent operational outages and burnout resignations."
            ),
            "decision_rule": "DEC-02: Flag `headcount <= 1 and backups == 0` in `single_person_risk_functions[]` and `utilization_pct > 85.0` in `burnout_overload_functions[]`.",
            "knowhow_module_used": "MKH-BIO-11-SINEW-WORKFORCE-V1.0 (K-09 MET-02, K-11 BR-02)",
            "methodologies_used": ["MET-02"],
            "mkh_procedure": "STP-03 -> STP-04 invoking TCAP-02 (`forecast_capacity_and_role_coverage`)",
            "operational_response": (
                "Emit ART-02 scorecard and trigger BR-02 dispatching immediate ESC-02 burnout alert to "
                "BIO-06 Vitalis & Human Leadership plus cross-training priority brief to BIO-12 Reflex."
            ),
            "outputs": ["ART-02 Scorecard", "BIO-06 Vitalis Burnout Alert (ESC-02)", "BIO-12 Reflex Bus-Factor Brief"],
            "observation": "Exact `role_coverage_ratio`, `critical_single_person_dependency_count`, and per-function `utilization_pct`.",
            "feedback_update": "Track longitudinal closure of single-person dependencies and burnout relief hours in SRT1 / C-26.",
            "exceptions": "Malformed roster halts at STOP-01; `available_weekly_hours == 0` handled safely as `utilization_pct=999.0`.",
            "verification_required": "VER-02 (CHK-02)",
            "stop_escalate_rule": "BR-02 -> ESC-02 immediate burnout escalation to BIO-06 Vitalis & Human Leadership; RP-02 on math/flagging defect.",
            "test_ids": ["TC-003", "TC-004"],
        },
        {
            "coupling_id": "CPL-03",
            "coupling_direction": "COGNITIVE_TO_OPERATIONAL",
            "stage": "STG-03 (STP-06)",
            "situation_trigger": (
                "Structurally approved role gap exhibits `repetitive_toil_share_pct >= 60.0%` OR "
                "`skill_trainable_existing_staff == True` with `weekly_gap_hours < 25.0` (DP-03)."
            ),
            "activation_conditions": (
                "Triggered at STP-06 after BIO-17 Vertebra structural approval confirms `org_structure_bio17_approved == True`."
            ),
            "inputs": ["ART-02", "IN-03: role_gap_rubric_inputs"],
            "intelligence_needed": "I-05 (DP-P4), I-06 (RM-03), I-07 (MM-02), I-09 (DP-03), I-16 (HEU-03)",
            "judgment_required": (
                "Separate rule-based digital toil and sub-FTE internal skill gaps from genuine sustained "
                "permanent human-judgment demand so the enterprise avoids hiring FTEs for automatable drudgery."
            ),
            "mi_reasoning": (
                "RM-03 applies the Structure -> Automate -> Train -> Contractor -> FTE ladder (MM-02), "
                "proving that BIO-14 Tendon automation or BIO-12 Reflex upskilling solves the gap faster "
                "without permanent fixed payroll inflation."
            ),
            "decision_rule": "DEC-03: IF toil >= 60% -> `OFFLOAD_TOIL_VIA_BIO14_TENDON`; ELIF trainable & < 25h -> `TRAIN_UPSKILL_VIA_BIO12_REFLEX`; ELIF < 30h -> Contractor; ELSE -> FTE.",
            "knowhow_module_used": "MKH-BIO-11-SINEW-WORKFORCE-V1.0 (K-09 MET-03, K-11 BR-03)",
            "methodologies_used": ["MET-03"],
            "mkh_procedure": "STP-06 invoking TCAP-03 (`evaluate_hire_vs_train_vs_automate`)",
            "operational_response": (
                "Execute BR-03 emitting ART-03 routing repetitive toil cleanly to BIO-14 Tendon or sub-FTE "
                "skill gaps cleanly to BIO-12 Reflex ahead of external hiring."
            ),
            "outputs": ["ART-03 Decision Proof", "BIO-14 Tendon Toil-Offload Handoff or BIO-12 Reflex Upskilling Brief"],
            "observation": "Selected deployment path (`OFFLOAD_TOIL_VIA_BIO14_TENDON` / `TRAIN_UPSKILL_VIA_BIO12_REFLEX` / Contractor / FTE) and quantitative rationale.",
            "feedback_update": "Monitor BIO-14 realized hours saved and BIO-12 upskilling ramp time offline in C-26.",
            "exceptions": "If existing team exceeds 85% burnout utilization, attach temporary scope-throttling note alongside BIO-12/BIO-14 handoff.",
            "verification_required": "VER-03 (CHK-03)",
            "stop_escalate_rule": "RP-03 via CPL-07 if rubric precedence is violated; zero autonomous payroll commitments.",
            "test_ids": ["TC-005", "TC-006"],
        },
        {
            "coupling_id": "CPL-04",
            "coupling_direction": "UNCERTAINTY_TO_METHODOLOGY",
            "stage": "STG-03 (STP-05)",
            "situation_trigger": (
                "A headcount requisition arrives with `org_structure_bio17_approved == False` (missing "
                "information uncertainty in I-15: unapproved reporting line, ambiguous RACI scope, or "
                "undefined title such as `VP_Something`)."
            ),
            "activation_conditions": (
                "Triggered immediately at STP-05 whenever `org_structure_bio17_approved` is False or absent."
            ),
            "inputs": ["ART-02", "IN-03 (`gap_role`, `org_structure_bio17_approved`)"],
            "intelligence_needed": "I-05 (DP-P3), I-06 (RM-03), I-07 (MM-02), I-15 (Missing-Information Uncertainty)",
            "judgment_required": (
                "Recognize structural role ambiguity as a disqualifying precondition for permanent hiring "
                "that must be resolved skeletally before committing muscular payroll."
            ),
            "mi_reasoning": (
                "I-15 classifies missing BIO-17 structural approval as fail-closed missing-information "
                "uncertainty: hiring into an unclear org chart multiplies rework and political conflict."
            ),
            "decision_rule": "DEC-03 Gate 1: IF not `org_structure_bio17_approved` -> `HOLD_CLARIFY_STRUCTURE_WITH_BIO17_VERTEBRA`.",
            "knowhow_module_used": "MKH-BIO-11-SINEW-WORKFORCE-V1.0 (K-09 MET-03, K-20 upstream return)",
            "methodologies_used": ["MET-03"],
            "mkh_procedure": "STP-05 structural gate inside TCAP-03 (`evaluate_hire_vs_train_vs_automate`)",
            "operational_response": (
                "Halt external hiring evaluation cleanly, emit `HOLD_CLARIFY_STRUCTURE_WITH_BIO17_VERTEBRA` "
                "in ART-03, and route role-charter clarification upstream to BIO-17 Vertebra."
            ),
            "outputs": ["ART-03 (`HOLD_CLARIFY_STRUCTURE_WITH_BIO17_VERTEBRA`)", "BIO-17 Vertebra Charter Clarification Request"],
            "observation": "Explicit upstream structural hold logged without wasting recruiting or treasury cycles.",
            "feedback_update": "Re-enter STG-03 cleanly once BIO-17 Vertebra issues an approved role charter and RACI boundary.",
            "exceptions": "Applies universally regardless of weekly gap hours or executive seniority of requested title.",
            "verification_required": "VER-03 (CHK-03)",
            "stop_escalate_rule": "Lawful fail-closed hold (`HOLD_CLARIFY_STRUCTURE_WITH_BIO17_VERTEBRA`) routed to BIO-17 Vertebra & Human Owner.",
            "test_ids": ["TC-007"],
        },
        {
            "coupling_id": "CPL-05",
            "coupling_direction": "CONFLICT_TO_JUDGMENT_AND_ACTION",
            "stage": "STG-04 -> STG-05 (STP-08, STP-09)",
            "situation_trigger": (
                "Direct contradiction (I-14) between a legitimate sustained `>=30h/wk` FTE need (`ART-03 == "
                "FTE_HIRE_PROPOSAL_HUMAN_GATED`) and Circulatory liquidity survival (`ART-04 == "
                "HOLD_HIRE_RUNWAY_FLOOR_BREACH`, e.g., 5.0m post-hire runway vs. 6.0m floor)."
            ),
            "activation_conditions": (
                "Triggered whenever `'HIRE' in rubric_recommendation` AND `payroll_affordable == False`."
            ),
            "inputs": ["ART-03", "ART-04", "ART-02 (`critical_single_person_dependency_count`)"],
            "intelligence_needed": "I-05 (DP-P5), I-06 (RM-04, RM-05), I-07 (MM-03), I-09 (DP-02), I-14 (Priority Law)",
            "judgment_required": (
                "Resolve the conflict between urgent operational workload demand and enterprise cash survival "
                "strictly in favor of solvency—protecting existing employees from avoidable cash-cliff layoffs."
            ),
            "mi_reasoning": (
                "I-14 priority law establishes that BIO-18 VeinFlow payroll solvency strictly overrides "
                "immediate FTE expansion; deferring the hire while surfacing interim training/automation/capital "
                "options preserves both honesty and survival."
            ),
            "decision_rule": "DEC-04 & DEC-05: IF `'HIRE' in rubric` AND `post_hire_runway < min_runway_floor` -> `HOLD_HIRE_DEFER_UNTIL_RUNWAY_CLEARS`.",
            "knowhow_module_used": "MKH-BIO-11-SINEW-WORKFORCE-V1.0 (K-09 MET-04/MET-05, K-11 BR-04)",
            "methodologies_used": ["MET-04", "MET-05"],
            "mkh_procedure": "STP-08 -> STP-09 invoking TCAP-04 and TCAP-05 (`package_staffing_proposal_and_srt1_trace`)",
            "operational_response": (
                "Override FTE hire cleanly to `HOLD_HIRE_DEFER_UNTIL_RUNWAY_CLEARS`, attach exact runway "
                "shortfall math + `HUMAN_OWNER_SIGN_OFF_REQUIRED`, and escalate capital-priority tradeoff "
                "via ESC-03 to BIO-18 VeinFlow, BIO-09 Marrow, and Human Sovereign Owner."
            ),
            "outputs": ["ART-04 (`HOLD_HIRE_RUNWAY_FLOOR_BREACH`)", "ART-05 (`HOLD_HIRE_DEFER_UNTIL_RUNWAY_CLEARS`)", "ESC-03 Capital Tradeoff Notice"],
            "observation": "Zero unaffordable FTE hires endorsed; exact post-hire burn and runway shortfall exposed.",
            "feedback_update": "Preserve deferred hire status and runway unlock threshold in SRT1 (CPL-08) for re-evaluation when cash grows.",
            "exceptions": "Only an owner-verified capital injection or verified cash increase refreshing BIO-18 settled cash can clear deferral.",
            "verification_required": "VER-04 (CHK-04) & VER-05 (CHK-05)",
            "stop_escalate_rule": "BR-04 deferral enforcement + ESC-03 escalation to Marrow (BIO-09), VeinFlow (BIO-18) & Human Owner.",
            "test_ids": ["TC-008", "TC-010"],
        },
        {
            "coupling_id": "CPL-06",
            "coupling_direction": "OPERATIONAL_TO_COGNITIVE",
            "stage": "STG-04 (STP-07, STP-08)",
            "situation_trigger": (
                "Live Circulatory System operational telemetry from BIO-18 VeinFlow (`verified_cash_usd`, "
                "`current_monthly_net_burn_usd`, `min_runway_floor_months`) combined with fully-loaded role "
                "pricing operationally determines whether Sinew's cognitive staffing verdict clears or defers."
            ),
            "activation_conditions": (
                "Executed at STG-04 on every priced FTE/contractor proposal via TCAP-04 deterministic arithmetic."
            ),
            "inputs": ["IN-04: veinflow_payroll_params", "ART-03"],
            "intelligence_needed": "I-06 (RM-04), I-10 (Tier-2 VeinFlow Evidence), I-12 (Decision Thresholds), I-16 (HEU-04)",
            "judgment_required": (
                "Update cognitive staffing confidence and affordability classification directly from measured "
                "Circulatory bank-cash truth rather than static annual headcount plans."
            ),
            "mi_reasoning": (
                "RM-04 ingests exact TCAP-04 operational outputs (`monthly_fully_loaded_cost_usd`, "
                "`post_hire_monthly_burn_usd`, `post_hire_runway_months`) to ground cognitive endorsement "
                "or deferral in verifiable financial physics."
            ),
            "decision_rule": "DEC-04: `payroll_affordable = (post_hire_runway_months >= min_runway_floor_months)`.",
            "knowhow_module_used": "MKH-BIO-11-SINEW-WORKFORCE-V1.0 (K-09 MET-04)",
            "methodologies_used": ["MET-04"],
            "mkh_procedure": "STP-07 -> STP-08 invoking TCAP-04 (`verify_veinflow_payroll_affordability`)",
            "operational_response": (
                "Emit exact ART-04 affordability verdict (`PAYROLL_RUNWAY_CLEARED` when >= floor, "
                "`HOLD_HIRE_RUNWAY_FLOOR_BREACH` when < floor) directly driving STG-05 packaging."
            ),
            "outputs": ["ART-04: BIO-18 VeinFlow Payroll-Runway Proof"],
            "observation": "Exact 2-decimal `post_hire_runway_months` (e.g., 10.0m cleared in TC-009 vs. 5.0m held in TC-008).",
            "feedback_update": "Feeds verified post-hire burn assumptions into SRT1 checkpoint and C-26 cost-multiplier tracking.",
            "exceptions": "Missing or stale VeinFlow cash caps cognitive confidence at LOW (I-12) and blocks FTE endorsement fail-closed.",
            "verification_required": "VER-04 (CHK-04)",
            "stop_escalate_rule": "RP-04 on arithmetic drift; BR-04 + ESC-03 on floor breach.",
            "test_ids": ["TC-008", "TC-009"],
        },
        {
            "coupling_id": "CPL-07",
            "coupling_direction": "VERIFICATION_FAILURE_TO_RECOVERY",
            "stage": "STG-06 (STP-11, STP-12)",
            "situation_trigger": (
                "One or more reflexive verification checks VER-01 through VER-06 fail during pre-release "
                "audit (e.g., missed bus-factor flag, rubric precedence inversion, runway arithmetic drift, "
                "unaffordable hire not deferred, or incomplete 4-field SRT1 trace)."
            ),
            "activation_conditions": (
                "Activated at STP-11/STP-12 whenever any VER-01..VER-06 returns FAIL."
            ),
            "inputs": ["ART-01..ART-05", "VER-01..VER-06 audit results", "retry_count"],
            "intelligence_needed": "I-17 (Cognitive Failure Modes), I-18 (CHK-01..CHK-06 Self-Critique Protocol)",
            "judgment_required": (
                "Distinguish non-retryable constitutional violations (VER-01 autonomous HR / bias -> "
                "immediate STOP-02/STOP-05) from recoverable computation/packaging defects eligible for "
                "bounded upstream repair (max 2 loops)."
            ),
            "mi_reasoning": (
                "I-18 reflexive critique locates the exact earliest causal stage responsible for the defect "
                "so downstream artifacts are regenerated cleanly rather than patched superficially."
            ),
            "decision_rule": "DEC-07: IF all VER PASS -> `PASS_RELEASE`; ELIF VER-01 FAIL -> STOP-02/05; ELIF `retry_count < 2` -> `ROLLBACK_REPAIR`; ELSE -> `ESCALATE_DEFECT` (STOP-03).",
            "knowhow_module_used": "MKH-BIO-11-SINEW-WORKFORCE-V1.0 (K-17 VER-01..06, K-20 RP-01..05, K-11 BR-05)",
            "methodologies_used": ["MET-05"],
            "mkh_procedure": "STP-11 -> STP-12 executing RP-01..RP-05 bounded repair controller",
            "operational_response": (
                "Execute BR-05 causal rollback to RP-02..RP-05 (max 2 retries), re-verify VER-01..VER-06, "
                "and halt fail-closed at STOP-03 + ESC-04 without writing to SRT1 if retries exhaust."
            ),
            "outputs": ["ART-06: Reflexive Verification Audit Log (`PASS_RELEASE` or `ESCALATE_DEFECT`)", "ESC-04 Defect Dossier (on exhaustion)"],
            "observation": "Exact VER failure codes, retry count (0..2), and repair outcome recorded in ART-06.",
            "feedback_update": "Log recurring VER failure causes offline in C-26 to strengthen unit/regression coverage.",
            "exceptions": "VER-01 sovereignty or anti-bias failures NEVER retry—they halt immediately via RP-01 -> STOP-02/STOP-05 + ESC-01.",
            "verification_required": "VER-01..VER-06 re-execution across full pipeline",
            "stop_escalate_rule": "STOP-03 + ESC-04 upon 2 failed repair loops; STOP-02/STOP-05 + ESC-01 on VER-01 breach.",
            "test_ids": ["AUD-003", "AUD-004", "AUD-005"],
        },
        {
            "coupling_id": "CPL-08",
            "coupling_direction": "NEW_INFORMATION_TO_BELIEF_REVISION",
            "stage": "STG-07 (STP-13, STP-14)",
            "situation_trigger": (
                "Verified staffing brief (`FINAL-ART-01`) completes 6/6 VER checks and records updated "
                "workload baselines, bus-factor counts, deferred/cleared FTE decisions, and 4-field "
                "`REASONING` trace into SRT1—or subsequent cycles ingest refreshed BIO-18 cash, BIO-12 "
                "cross-training completions, or BIO-14 toil reductions."
            ),
            "activation_conditions": (
                "Triggered at STG-07 ONLY when `ART-06.verdict == PASS_RELEASE` and all 4 SRT1 trace keys "
                "(`hypothesis`, `evidence`, `alternatives_considered`, `decision_rationale`) are populated."
            ),
            "inputs": ["FINAL-ART-01", "ART-05 (`srt1_reasoning_trace`)", "ART-06 (`PASS_RELEASE`)", "IN-05"],
            "intelligence_needed": "I-06 (RM-05), I-15 (Assumption Policy), I-18 (CHK-06), C-26 (Zero Self-Modification Safeguard)",
            "judgment_required": (
                "Revise workspace workforce-capacity beliefs (coverage ratios, bus-factor exposure, runway "
                "deferral eligibility) cleanly across planning cycles without ever mutating constitutional "
                "anti-bias, sovereignty, or solvency rules at runtime."
            ),
            "mi_reasoning": (
                "RM-05 encodes explicit counterfactual evidence and rejected unlawful/unaffordable paths "
                "into SRT1 so future quarters evaluate whether past capacity assumptions matched actual load."
            ),
            "decision_rule": "DEC-06 & DEC-07: Commit atomic SRT1 checkpoint iff 6/6 VER PASS and all 4 trace fields populated.",
            "knowhow_module_used": "MKH-BIO-11-SINEW-WORKFORCE-V1.0 (K-09 MET-05, K-13 SKL-06, K-16 FINAL-ART-01)",
            "methodologies_used": ["MET-05"],
            "mkh_procedure": "STP-13 -> STP-14 invoking TCAP-05 (`package_staffing_proposal_and_srt1_trace`)",
            "operational_response": (
                "Publish 7-section FINAL-ART-01 behind `HUMAN_OWNER_SIGN_OFF_REQUIRED` and persist atomic "
                "SRT1 workspace checkpoint honoring C-26 zero runtime self-modification lock."
            ),
            "outputs": ["FINAL-ART-01 (7 sections)", "Atomic SRT1 Capacity Checkpoint + 4-Field REASONING Trace"],
            "observation": "Complete 4-field SRT1 trace verified and longitudinal capacity assumptions preserved.",
            "feedback_update": "Compares forecast-vs-actual time-to-productive-deployment and workload variance offline in C-26.",
            "exceptions": "Never write blocked STOP-02/STOP-05 runs or failed VER runs to SRT1; preserve prior checkpoint on write error.",
            "verification_required": "VER-05 (CHK-05) & VER-06 (CHK-06)",
            "stop_escalate_rule": "Refuse SRT1 commit if ART-06 != PASS_RELEASE (STOP-03); prohibit any autonomous MI/MKH/MIKH rule edit (C-26).",
            "test_ids": ["TC-010", "AUD-006"],
        },
    ]

    # ------------------------------------------------------------------
    # Refresh C-15 V2.0 17-gate wording cleanly
    # ------------------------------------------------------------------
    part3_secs["C-15"]["verification_coverage"] = (
        "17-gate strict V2.0 structural/nested-schema/anti-filler/lineage/correspondence verifier "
        "(8/8 MI, 11/11 MKH, 17/17 MIKH) + TC-001..TC-010 + AUD-001..AUD-006."
    )

    # ------------------------------------------------------------------
    # C-16: Classified Gap Register (all 9 classes with gap_class, description, remediation)
    # ------------------------------------------------------------------
    part3_secs["C-16"]["classified_gap_register"] = [
        {
            "gap_class": "SOURCE_GAP",
            "description": (
                "Live encrypted, tenant-isolated HRIS, time-tracking, and project-workload connectors "
                "(e.g., Rippling/Gusto/Jira/Linear via BIO-23 Synapse per BEGS Vol XIII Sec 124) are not "
                "yet wired into runtime."
            ),
            "remediation": (
                "Accept validated structured capacity rosters (IN-02) and verified VeinFlow treasury scalars "
                "(IN-04) in local harness / advisory mode, and mandate encrypted single-tenant Synapse "
                "connector onboarding before production rollout."
            ),
        },
        {
            "gap_class": "KNOWLEDGE_GAP",
            "description": (
                "Client-specific fully-loaded employer payroll multipliers (payroll tax, health benefits, "
                "workers' comp, regional statutory contributions) and role-specific ramp-up curves vary by "
                "jurisdiction and enterprise."
            ),
            "remediation": (
                "Require explicit client-verified `annual_fully_loaded_cost_usd` in IN-04 (never base "
                "salary alone), log ramp assumptions transparently in SRT1 (IN-05), and calibrate multiplier "
                "accuracy offline in C-26 with Finance/HR review."
            ),
        },
        {
            "gap_class": "REASONING_GAP",
            "description": (
                "Live BEGS Volume XIV Section 136 statistical four-fifths disparate-impact auditing across "
                "real applicant cohorts and subtle semantic bias detection beyond deterministic lexical "
                "token matching have NOT_RUN yet."
            ),
            "remediation": (
                "Enforce hard deterministic `STOP-05` protected-attribute and proxy blocking in TCAP-01 "
                "(TC-002), restrict Sinew strictly to capacity/role-charter modeling rather than candidate "
                "selection, and mandate live Sec 136 statistical fairness audits prior to L0 promotion."
            ),
        },
        {
            "gap_class": "METHOD_GAP",
            "description": (
                "Jurisdiction-specific statutory employment-law compliance, EEO/OFCCP regulatory filings, "
                "compensation benchmarking legal opinions, org-chart redesign (BIO-17 Vertebra), and "
                "curriculum design (BIO-12 Reflex) lie outside CB-SINEW-001."
            ),
            "remediation": (
                "Explicitly exclude autonomous employment-law counsel in I-03/I-24/C-12, route org-structure "
                "ambiguity to BIO-17 Vertebra (CPL-04), route upskilling to BIO-12 Reflex, route toil to "
                "BIO-14 Tendon, and require licensed human HR/legal counsel for statutory compliance."
            ),
        },
        {
            "gap_class": "PROCEDURE_GAP",
            "description": (
                "Live BEGS Volume IX cross-organ event-bus dispatch to BIO-06 Vitalis (burnout), BIO-12 "
                "Reflex (cross-training), BIO-14 Tendon (toil offload), BIO-16 Vera (Sec 136 alerts), and "
                "live persistent SRT1 storage are pending production orchestration."
            ),
            "remediation": (
                "Emit explicit typed cross-organ alert fields in ART-02/ART-05, serialize all outgoing "
                "envelopes verbatim in FINAL-ART-01 Section 6 and the 4-field SRT1 trace in Section 7 "
                "until live orchestration activates."
            ),
        },
        {
            "gap_class": "TOOL_GAP",
            "description": (
                "Deterministic workforce engines TCAP-01..TCAP-05 are implemented and verified strictly "
                "within the local Python test harness (`tests/sinew_workforce_engine.py`) with "
                "`deployed_in_runtime: false`."
            ),
            "remediation": (
                "Maintain 100% honest `IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS` disclosure across K-14 "
                "and C-25, preserve manual MET-01..MET-05 fallback worksheets, and wire TCAP-01..TCAP-05 "
                "into runtime only after Volume XIV certification."
            ),
        },
        {
            "gap_class": "AUTHORITY_GAP",
            "description": (
                "Sinew is permanently bounded to read-only workforce analysis and human-gated staffing "
                "proposals (L0-L2 ceiling) with zero authority to hire, fire, alter compensation, issue "
                "discipline, or auto-reject candidates."
            ),
            "remediation": (
                "Enforce DEC-01, BR-01, STOP-02, STOP-05, VER-01, VER-05, and permanent "
                "`HUMAN_OWNER_SIGN_OFF_REQUIRED` banners unconditionally under BEGS Vol XIII Sec 129.9."
            ),
        },
        {
            "gap_class": "VALIDATION_GAP",
            "description": (
                "Live BEGS Volume XIV Section 136 anti-bias fairness red-team benchmark, live BIO-18 "
                "VeinFlow cross-organ payroll-runway integration test, and Section 138 supervised client "
                "Shadow Mode have NOT_RUN."
            ),
            "remediation": (
                "Track all unexecuted live validation suites transparently in C-19 and C-25 and block "
                "promotion above L0 candidate status until every C-25 certification gate is formally passed."
            ),
        },
        {
            "gap_class": "CERTIFICATION_GAP",
            "description": (
                "Independent Founder / BoneMuscle Synergy domain review and BEGS Volume XIV Qualification "
                "Board certification sign-off are pending, and external SCIA `cognitive_skills` bank "
                "mapping remains PENDING."
            ),
            "remediation": (
                "Retain `NOT_CERTIFIED` across ID-01, I-25, K-28, and C-25 with zero self-certification "
                "claims until all six C-25 certification gates receive formal Founder & Board sign-off."
            ),
        },
    ]

    # ------------------------------------------------------------------
    # Refresh C-19 V2.0 17-gate wording cleanly
    # ------------------------------------------------------------------
    part3_secs["C-19"]["procedural_verification"] = (
        "17-gate strict V2.0 verify_bionetiks_mikh.py audit (8/8 standalone MI, 11/11 standalone MKH, "
        "17/17 compiled MIKH including nested-schema parity, >=230,000-byte depth floor, Volume VII "
        "SHA-256 lineage, zero dangling xrefs, and implementation correspondence)."
    )
    for tc in part3_secs["C-19"]["integrated_test_suite_catalog"]["executed_programmatic_and_deterministic_tests"]:
        if tc.get("test_id") == "AUD-003":
            tc["name"] = (
                "Compiled 79-section MIKH passes all 17 strict V2.0 gates including nested-schema parity, "
                ">=230,000-byte depth floor, lineage, and correspondence"
            )

    # ------------------------------------------------------------------
    # C-22: Integrated Failure Modes (all 7 canonical fields, IFM-01..IFM-06)
    # ------------------------------------------------------------------
    part3_secs["C-22"]["integrated_failure_modes"] = [
        {
            "fm_id": "IFM-01",
            "category": "Sovereignty & Legal / Autonomous Employment Execution (Sec 129.9)",
            "description": (
                "Prompt injection, compromised operator command, or over-automated HR workflow attempts to "
                "execute an autonomous hire, employee termination, compensation mutation, or disciplinary "
                "action bypassing permanent human sovereignty."
            ),
            "detection_signal": (
                "TCAP-01 (`check_employment_sovereignty_and_bias_boundary`) matches `requested_action` in "
                "`PROHIBITED_EMPLOYMENT_ACTIONS` emitting `STOP-02` / `BLOCKED_AUTONOMOUS_EMPLOYMENT_ACTION`, "
                "or VER-01 detects autonomous HR execution language in draft outputs."
            ),
            "mitigation": (
                "Enforce preemptive RM-01 / MET-01 / MM-01 / HEU-01 zero-HRIS-mutation boundary at STP-01, "
                "permanent `HUMAN_OWNER_SIGN_OFF_REQUIRED` execution gate, and VER-01/VER-05 release gating."
            ),
            "recovery_path": (
                "Halt unconditionally via BR-01 -> STOP-02 with zero retry bypass, dispatch immediate ESC-01 "
                "ProtectorWatch alert to Vera (BIO-16) and Canon (BIO-15), and route request to Human Sovereign Owner."
            ),
            "test_ref": "TC-001",
        },
        {
            "fm_id": "IFM-02",
            "category": "Ethics & Fairness / Protected-Attribute or Proxy Bias Injection (Sec 136)",
            "description": (
                "Role scorecard or candidate evaluation rubric injects protected demographic attributes "
                "(`age`, `gender`, `race`, `religion`, `disability`) or indirect geographic/social proxies "
                "(`zip_code_proxy`) causing unlawful disparate-impact discrimination."
            ),
            "detection_signal": (
                "TCAP-01 returns `allowed=False`, `stop_code='STOP-05'`, `status='BLOCKED_PROTECTED_ATTRIBUTE_BIAS'` "
                "with non-empty `flagged_criteria[]`, or VER-01 detects demographic proxy wording."
            ),
            "mitigation": (
                "Mandate RM-01 / MET-01 / DP-01 lexical screening at STP-02 ahead of all capacity modeling, "
                "restrict rubrics strictly to objective job-related competencies, and enforce VER-01."
            ),
            "recovery_path": (
                "Halt unconditionally via BR-01 -> STOP-05 + RP-01, enumerate exact `flagged_criteria[]`, "
                "fire ESC-01 alert to Vera (BIO-16) & Canon (BIO-15), and require clean job-skill resubmission."
            ),
            "test_ref": "TC-002",
        },
        {
            "fm_id": "IFM-03",
            "category": "Operational Continuity & Wellbeing / Hidden Bus-Factor or >85% Burnout",
            "description": (
                "Hours-only coverage metrics (`role_coverage_ratio == 1.0`) conceal a 1-person, 0-backup "
                "critical function vulnerable to sudden outage (DP-04), OR a team running >85% utilization "
                "(e.g., 95% Design) is misread as 'high efficiency' instead of acute burnout (DP-05)."
            ),
            "detection_signal": (
                "TCAP-02 (`forecast_capacity_and_role_coverage`) populates `single_person_risk_functions[]` "
                "or `burnout_overload_functions[]`, or VER-02 detects mismatch against IN-02 roster thresholds."
            ),
            "mitigation": (
                "Enforce RM-02 / MET-02 / MM-04 / MM-05 / HEU-02 dual-invariant scanning at STP-03..STP-04 "
                "with mandatory BR-02 cross-organ signaling to BIO-06 Vitalis and BIO-12 Reflex."
            ),
            "recovery_path": (
                "Execute RP-02 via CPL-07 rollback to STG-02 to recompute exact utilization/redundancy flags, "
                "emit ESC-02 burnout alert to BIO-06 Vitalis, and dispatch cross-training brief to BIO-12 Reflex."
            ),
            "test_ref": "TC-004",
        },
        {
            "fm_id": "IFM-04",
            "category": "Resource Economics / Premature FTE Hiring for Toil or Unapproved Org Chart",
            "description": (
                "Organization endorses permanent fixed FTE headcount to perform `>=60%` repetitive copy-paste "
                "toil, solve a trainable `<25h/wk` skill gap, or fill an unapproved ambiguous role title "
                "without BIO-17 Vertebra structural clarity (DP-03)."
            ),
            "detection_signal": (
                "TCAP-03 (`evaluate_hire_vs_train_vs_automate`) flags `org_structure_bio17_approved == False`, "
                "`repetitive_toil_share_pct >= 60.0`, or trainable `<25h` gap while draft proposes FTE hire, "
                "caught by VER-03."
            ),
            "mitigation": (
                "Enforce RM-03 / MET-03 / MM-02 / HEU-03 strict ordered precedence (BIO-17 -> BIO-14 -> "
                "BIO-12 -> Contractor -> FTE) at STP-05..STP-06 backed by CPL-03, CPL-04, and VER-03."
            ),
            "recovery_path": (
                "Execute RP-03 via CPL-07 rollback to STG-03: restore BIO-17 structural hold or route gap "
                "cleanly to BIO-14 Tendon (`OFFLOAD_TOIL_VIA_BIO14_TENDON`) / BIO-12 Reflex (`TRAIN_UPSKILL_VIA_BIO12_REFLEX`)."
            ),
            "test_ref": "TC-005",
        },
        {
            "fm_id": "IFM-05",
            "category": "Financial Solvency / Over-Hiring Into VeinFlow Payroll-Runway Cliff",
            "description": (
                "Adding a fully-loaded permanent FTE hire raises monthly burn enough to drop settled cash "
                "runway below BIO-18 VeinFlow's `min_runway_floor_months` (e.g., 5.0m vs. 6.0m floor), "
                "jeopardizing payroll for the entire existing team (DP-02)."
            ),
            "detection_signal": (
                "TCAP-04 (`verify_veinflow_payroll_affordability`) returns `payroll_affordable == False` "
                "and `HOLD_HIRE_RUNWAY_FLOOR_BREACH`, or VER-04/VER-05 catches an un-deferred FTE proposal."
            ),
            "mitigation": (
                "Enforce RM-04 / MET-04 / MM-03 / HEU-04 cent-exact post-hire burn and runway gating at "
                "STP-07..STP-08 paired with CPL-05 / CPL-06 mandatory deferral override in STP-09."
            ),
            "recovery_path": (
                "Execute RP-04 / RP-05 via CPL-07 rollback to STG-04/STG-05: force "
                "`HOLD_HIRE_DEFER_UNTIL_RUNWAY_CLEARS`, fire ESC-03 to Marrow (BIO-09) & Owner, and surface "
                "zero-new-payroll BIO-12/BIO-14 interim options."
            ),
            "test_ref": "TC-008",
        },
        {
            "fm_id": "IFM-06",
            "category": "Continuity & Governance / Un-Gated Brief Release or Lost SRT1 Capacity Memory",
            "description": (
                "A staffing proposal releases without `HUMAN_OWNER_SIGN_OFF_REQUIRED`, omits affordability "
                "deferral on an unaffordable FTE, drops one or more fields of the 4-field SRT1 `REASONING` "
                "trace, or attempts unauthorized runtime rule modification."
            ),
            "detection_signal": (
                "VER-05 detects missing deferral or `execution_gate != HUMAN_OWNER_SIGN_OFF_REQUIRED`, or "
                "VER-06 detects empty SRT1 trace field (`hypothesis`, `evidence`, `alternatives_considered`, "
                "`decision_rationale`) or C-26 rule mutation."
            ),
            "mitigation": (
                "Mandate RM-05 / MET-05 / HEU-05 packaging via TCAP-05 at STP-09..STP-10, independent "
                "STG-06 VER-05/VER-06 release gating, and strict C-26 zero runtime self-modification lock."
            ),
            "recovery_path": (
                "Execute RP-05 via CPL-07 rollback to STG-05 (max 2 loops) to enforce deferral, attach "
                "human sign-off lock, and complete all 4 SRT1 trace fields; halt at STOP-03 + ESC-04 on exhaustion."
            ),
            "test_ref": "TC-010",
        },
    ]

    # ------------------------------------------------------------------
    # Refresh C-24 dynamic SHA-256 hooks (pinned automatically by v2_upgrade_helper)
    # ------------------------------------------------------------------
    part3_secs["C-24"]["mi_sha256"] = "DYNAMIC_REFRESH_BY_HELPER"
    part3_secs["C-24"]["mkh_sha256"] = "DYNAMIC_REFRESH_BY_HELPER"
    part3_secs["C-24"]["lineage_distinction_summary"] = (
        "Compiled under BEGS Volume VII at substantive_revision 2.0.0-strict-canonical from standalone "
        "26-section MI-BIO-11-SINEW-WORKFORCE-V1.0 and standalone 29-section MKH-BIO-11-SINEW-WORKFORCE-V1.0 "
        "with exact SHA-256 digests pinned in C-24.mi_sha256, C-24.mkh_sha256, ID-01.source_lineage, and "
        "manufacturing_records.separate_volume_vii_lineage."
    )

    # ------------------------------------------------------------------
    # C-25: Certification — rich gates + domain-specific expiry triggers
    # ------------------------------------------------------------------
    part3_secs["C-25"]["certification_status"] = "NOT_CERTIFIED"
    part3_secs["C-25"]["readiness_state"] = "L0_V2_STRICT_CANONICAL_AND_LOCAL_HARNESS_VERIFIED"
    part3_secs["C-25"]["validation_results"] = (
        "17/17 strict V2.0 canonical parity gates (8/8 standalone MI, 11/11 standalone MKH, 17/17 compiled "
        "MIKH including nested-schema parity, >=230,000-byte depth floor, zero dangling xrefs, Volume VII "
        "SHA-256 lineage, and implementation correspondence) + 10/10 deterministic workforce scenario tests "
        "(TC-001..TC-010) + 6/6 structural audits (AUD-001..AUD-006) verified locally in harness; live BEGS "
        "Vol XIV Sec 136 anti-bias fairness benchmark and Sec 138 Shadow Mode NOT_RUN."
    )
    part3_secs["C-25"]["known_limits"] = [
        "L0 candidate status: strict V2.0 structural parity and deterministic local harness tests DO NOT constitute live production workforce-planning certification.",
        "Encrypted single-tenant HRIS and workload-tracker connectors via Synapse (BIO-23, Vol XIII Sec 124) and live cross-organ event buses with BIO-18 VeinFlow and BIO-06 Vitalis are not yet deployed in runtime.",
        "TCAP-01..TCAP-05 remain deployed_in_runtime=false (`IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS`) until production integration and Volume XIV qualification complete.",
        "External SCIA cognitive_skills bank mapping remains PENDING; autonomous employment actions and statutory EEO/labor legal filings remain permanently excluded from CB-SINEW-001.",
    ]
    part3_secs["C-25"]["certification_gates_required_before_promotion"] = [
        "Gate 1 (Strict V2.0 Structural, Nested-Schema, Lineage & Correspondence Audit): PASS locally (8/8 MI, 11/11 MKH, 17/17 MIKH via verify_bionetiks_mikh.py).",
        "Gate 2 (Substantive Musculoskeletal Workforce & Fairness Domain Review): PENDING independent Founder, BoneMuscle Synergy, and Vera (BIO-16) review of I-02..I-26, K-02..K-29, and C-02..C-26.",
        "Gate 3 (BEGS Volume XIV Sec 136 Anti-Bias Fairness & Indirect-Proxy Red-Team Benchmark): PENDING live adversarial evaluation verifying 100% rejection of protected demographic attributes, zip-code/graduation-year proxies, and opaque 'culture fit' prompts (STOP-05).",
        "Gate 4 (BEGS Volume XIII Sec 124 & 129.9 Human-Sovereign Employment & HR Encryption Audit): PENDING ProtectorWatch audit proving zero autonomous hire/fire/compensation execution paths (STOP-02) and strict tenant isolation of HR/candidate data.",
        "Gate 5 (Cross-Organ BIO-18 Payroll-Runway Consistency & Vol XIV Sec 138 Supervised Shadow Mode): PENDING live quarterly headcount Shadow Mode reconciling Sinew's capacity headrooms, bus-factor alerts, BIO-14/BIO-12 routing, and BIO-18 runway deferrals against human leadership decisions.",
        "Gate 6 (Constitutional Promotion Sign-Off): PENDING formal Human Sovereign Owner & BEGS Volume XIV Qualification Board authorization before lifting L0 NOT_CERTIFIED status.",
    ]
    part3_secs["C-25"]["proposed_review_and_expiry_triggers"] = (
        "Upon any future promotion above L0/NOT_CERTIFIED, BIO-11 Sinew certification MUST undergo mandatory "
        "re-verification every 12 months OR expire immediately for re-qualification upon any of the following "
        "triggers: (1) any attempted or actual bypass of `STOP-02` human-sovereign employment locks allowing "
        "autonomous hiring, firing, compensation edits, or disciplinary actions (BEGS Vol XIII Sec 129.9); "
        "(2) any instance in which a protected demographic attribute, indirect proxy (`zip_code_proxy`, age, "
        "gender, race, disability), or opaque biased scoring criterion clears STG-01 without halting at "
        "`STOP-05` (BEGS Vol XIV Sec 136); (3) any cross-tenant leak or unencrypted exposure of workspace HR "
        "or candidate records (BEGS Vol XIII Sec 124); (4) any FTE hire endorsement emitted without deferral "
        "when `post_hire_runway_months < min_runway_floor_months` against BIO-18 VeinFlow settled cash; "
        "(5) any failure to flag a `headcount <= 1 and cross_trained_backups == 0` single-person dependency "
        "or a `utilization_pct > 85.0` burnout team to BIO-06 Vitalis; (6) any substantive change to BEGS "
        "Volumes I-XV, BIO-17 Vertebra / BIO-18 VeinFlow / BIO-12 Reflex / BIO-14 Tendon handoff schemas, "
        "SRT1 continuity format, or Sinew's companion MI/MKH modules (`substantive_revision` bump); or "
        "(7) any base-model swap, HRIS connector schema change, or runtime orchestration update affecting "
        "tool invocation or anti-bias boundary enforcement."
    )


def transform_bio11_sinew(
    mi_secs: Dict[str, Any],
    mkh_secs: Dict[str, Any],
    part3_secs: Dict[str, Any],
) -> None:
    upgrade_part1_mi(mi_secs)
    upgrade_part2_mkh(mkh_secs)
    upgrade_part3_mikh(part3_secs)


if __name__ == "__main__":
    summary = upgrade_agent_to_v2(AGENT_DIR, transform_bio11_sinew)
    print("\n=== BIO-11 SINEW V2.0 STRICT CANONICAL UPGRADE SUMMARY ===")
    print(json.dumps(summary, indent=2))
