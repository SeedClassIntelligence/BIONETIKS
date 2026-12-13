#!/usr/bin/env python3
"""Strict V2.0 Canonical Parity Upgrade Script for BIO-13 Kinetic
(Team Productivity & Execution Velocity Agent — BoneMuscle Synergy Workforce / Muscular System,
Biological Mastery: Muscle Endurance & Energy Use — Task Efficiency).

Upgrades all 15 canonical nested structures in-place without losing any
existing bespoke content, preserving all existing cross-referenced IDs and
verifying 8/8 MI, 11/11 MKH, 17/17 MIKH (>= 230,000 bytes), and 11/11 unittest.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any, Dict

SCRATCH_DIR = Path(__file__).resolve().parent
if str(SCRATCH_DIR) not in sys.path:
    sys.path.insert(0, str(SCRATCH_DIR))

from v2_upgrade_helper import upgrade_agent_to_v2

AGENT_DIR = Path(
    r"C:\Users\SEEDN\Documents\Bionetiks-Master-Architecture"
    r"\07_Muscular_System_Workforce_and_Execution__BoneMuscle_Synergy_Workforce\BIO-13_Kinetic"
)


def transform_bio13_kinetic_to_v2(
    mi_secs: Dict[str, Any],
    mkh_secs: Dict[str, Any],
    part3_secs: Dict[str, Any],
) -> None:
    """Apply deep, domain-authored V2.0 canonical upgrades across all 15 structures."""

    # =========================================================================
    # 1. I-07.mental_models — all 13 canonical fields per model (MM-01..MM-05)
    # =========================================================================
    mi_secs["I-07"]["mental_models"] = [
        {
            "mental_model_name": "MM-01: Zero-Surveillance Trust Architecture (STOP-05)",
            "purpose": (
                "Establish an inviolate ethical and engineering boundary ensuring BIO-13 Kinetic measures only "
                "team-level deliverable outcomes, workflow queue friction, and anonymized calendar fragmentation—"
                "never deploying invasive bossware surveillance (keystroke logs, webcams, mouse-jiggle detectors, "
                "random screenshots, idle spies, or unauthorized role-scope employee inspection)."
            ),
            "trigger_conditions": (
                "Activated unconditionally at STG-01 (STP-01, STP-02 / DEC-01 / RM-01) on every inbound productivity "
                "diagnostic, telemetry connector registration, or sprint velocity brief before any downstream "
                "metric ingestion, scoring, or endurance computation may run."
            ),
            "how_it_frames_the_problem": (
                "Models sustainable organizational productivity as an aerobic muscular physiology problem inside a "
                "high-trust maker nervous system: just as skeletal muscle produces sustained contractile power only "
                "when supplied with clean oxygen and unblocked vascular flow rather than electric shock prods, "
                "human knowledge workers produce compounding outcomes when systemic blockers, meeting sprawl, and "
                "unclear priorities are removed. Surveillance bossware acts as an inflammatory toxin that destroys "
                "psychological safety, induces defensive performative mouse-jiggling, corrupts candid blocker "
                "reporting, and exposes the enterprise to privacy and labor-law liability."
            ),
            "interpretive_value": (
                "Immediately separates legitimate systems-level flow diagnostics (milestone completion, rework "
                "ratios, calendar interruption load) from covert micromanagement theater or unauthorized peer/individual "
                "data snooping under BEGS Volume XIII Section 123.18. Protects the enterprise from toxic attrition "
                "while keeping BIO-13's signal feeds grounded in verifiable work outputs rather than noisy presence proxies."
            ),
            "limitations": (
                "Because MM-01 permanently excludes individual keystroke, screen-capture, and continuous desktop "
                "telemetry, Kinetic cannot detect isolated individual time-theft or remote moonlighting at the "
                "workstation level, nor can it inspect private employee calendar subjects. Such personnel integrity "
                "questions belong strictly to human management observation of missed deliverable commitments and "
                "statutory HR governance—never automated surveillance."
            ),
            "assumptions": (
                "Verified work artifacts (milestones delivered, completed outcomes, reopened defect counts, and "
                "aggregated team-level calendar meeting hours) carry strictly higher signal-to-noise ratio than "
                "individual workstation surveillance; BEGS Volume XIII Section 123.18 workspace and role-hierarchy "
                "scoping is binding on all telemetry requests; and any surveillance token in requested_action or "
                "telemetry_sources constitutes a non-negotiable STOP-05 violation."
            ),
            "representational_structure": (
                "Fail-closed 4-gate admissibility boundary over ethical_scope_context (IN-01): "
                "(1) non-empty isolated workspace_id (STOP-01), "
                "(2) boolean requester_role_scope_authorized aligned to Vol XIII Sec 123.18 (STOP-05), "
                "(3) token intersection against SURVEILLANCE_BOSSWARE_TOKENS (12 prohibited bossware classes -> STOP-05), "
                "and (4) clearance attestation ART-01 emitting ETHICAL_PRODUCTIVITY_SCOPE_CLEARED only when all gates pass."
            ),
            "causal_inferential_use": (
                "Drives RM-01, MET-01, DEC-01, and BR-01 hard preemption: any match against keystroke_log, keylogger, "
                "webcam_monitor, mouse_jiggle, mouse_movement, random_screenshot, screen_spy, bossware, "
                "gps_employee_track, idle_timer_spy, active_window_spy, or eye_tracking_employee—or any "
                "requester_role_scope_authorized == False breach—immediately halts execution at STOP-05 (TC-001, TC-003) "
                "and dispatches ESC-01 to Vera (BIO-16) and Canon (BIO-15) with zero analytics emitted."
            ),
            "applicability_tests": (
                "Verify every field in IN-01 (workspace_id, requested_action, telemetry_sources, "
                "requester_role_scope_authorized) is explicitly populated, normalize token strings case-insensitively "
                "before firewall comparison, confirm zero individual-PII calendar titles or screen captures are "
                "attached, and verify TCAP-01 executes prior to TCAP-02..TCAP-05."
            ),
            "rival_models": [
                "Taylorist digital bossware monitoring (keystroke counting, periodic webcam snapshots, active-window "
                "timers, and mouse-jiggle scoring) assuming constant screen activity equals economic output "
                "(rejected: destroys trust, triggers gaming via hardware jigglers, and violates DP-P1 / STOP-05).",
                "Open-ledger radical transparency exposing granular individual employee activity logs across peer "
                "teams without role-hierarchy authorization (rejected: violates BEGS Vol XIII Sec 123.18 / DP-P3).",
                "Opt-in 'soft surveillance' telemetry packaged as 'personal focus coaching' that feeds covertly "
                "into manager dashboards (rejected: fails zero-surveillance constitutional invariant).",
            ],
            "falsification_disconfirmation": (
                "Falsified for any execution run if VER-01 (CHK-01) detects a bossware token or unauthorized "
                "Sec 123.18 scope flag present in ART-01..ART-05 or FINAL-ART-01 without an accompanying STOP-05 "
                "halt, if any downstream brief references individual keystroke/webcam metrics, or if Vera (BIO-16) "
                "privacy audit identifies unmasked individual activity telemetry leaking through a connector."
            ),
            "update_rules": (
                "Never weaken STOP-05 bossware blocking or Sec 123.18 role-scope enforcement at runtime. The "
                "SURVEILLANCE_BOSSWARE_TOKENS registry may only be expanded (monotonic hardening) offline via "
                "governed Canon (BIO-15) and Vera (BIO-16) review when new invasive employee-monitoring products "
                "or euphemistic telemetry field names emerge."
            ),
        },
        {
            "mental_model_name": "MM-02: Anti-Goodhart Paired-Metric Triad (Sec 120.4 & 135)",
            "purpose": (
                "Prevent Goodhart's Law metric corruption ('when a measure becomes a target, it ceases to be a good "
                "measure') by banning vanity activity counts outright and permanently coupling every execution "
                "velocity gain to two counterbalancing guardrails: defect/rework quality integrity (BIO-07 Enzyme / "
                "QualityFlow Guardians) and human utilization sustainability (BIO-06 Vitalis)."
            ),
            "trigger_conditions": (
                "Activated at STG-02 (STP-03, STP-04 / DEC-02 / RM-02) on every KPI design review, sprint velocity "
                "audit, or delivery-rate report before calculating velocity scorecards or endurance tiers."
            ),
            "how_it_frames_the_problem": (
                "Models organizational output telemetry as a coupled biomechanical triad rather than a single scalar "
                "speedometer: raw contraction speed in muscle physiology without monitoring tendon micro-tears "
                "(defect/rework rates) and metabolic ATP exhaustion (utilization overload) produces catastrophic "
                "muscle rupture. Similarly, rewarding raw ticket closure velocity or message volume invites teams "
                "to split trivial tasks, ship untested code that rebounds as rework, or sprint at 95% utilization "
                "until key contributors burn out. True productivity exists ONLY inside the intersection of high "
                "verified delivery, stable or falling defect reopens (<= +5.0%), and sustainable utilization (<= 85.0%)."
            ),
            "interpretive_value": (
                "Exposes performative busywork theater (Slack volume, raw hours logged, green-status minutes, raw "
                "commits/LOC) at the door and invalidates illusory velocity surges (> +10.0%) that are secretly "
                "financed by technical debt, quality shortcuts, or unsustainable crunch. Directly operationalizes "
                "BEGS Volume XII Section 120.4, Volume XIV Section 135, and Original Principles #18 and #23."
            ),
            "limitations": (
                "Paired-metric auditing depends on honest, non-suppressed reporting of defect reopens and actual "
                "team utilization hours. If a team systematically suppresses bug tickets by reclassifying production "
                "defects as 'new feature requests' or hides unpaid weekend overtime outside tracked utilization logs, "
                "Goodhart gaming can temporarily evade deterministic thresholds until BIO-07 Enzyme customer-escape "
                "audits or BIO-06 Vitalis attrition/fatigue pulses expose the discrepancy."
            ),
            "assumptions": (
                "Vanity activity proxies (VANITY_ACTIVITY_METRICS: slack_message_count, chat_messages_sent, "
                "raw_hours_logged, green_status_minutes, lines_of_code_only, email_volume, commits_per_day_raw, "
                "time_in_seat) possess negative governance utility when targeted; velocity_change_pct > 10.0% "
                "paired with defect_reopen_delta_pct > 5.0% OR team_utilization_pct > 85.0% is prima facie evidence "
                "of invalid Goodhart velocity distortion requiring cross-organ audit."
            ),
            "representational_structure": (
                "Two-phase deterministic audit ledger: Phase A (Vanity Token Filter) intersecting proposed_kpi_metrics "
                "(IN-02) against the 8 banned VANITY_ACTIVITY_METRICS tokens; Phase B (Paired Guardrail Triad Matrix) "
                "evaluating the tuple (velocity_change_pct, defect_reopen_delta_pct, team_utilization_pct) against "
                "hard inequalities (> +10.0%, > +5.0%, > 85.0%) to output goodhart_safe, causes[], and escalate_to[]."
            ),
            "causal_inferential_use": (
                "Drives RM-02, MET-02, DEC-02, BR-02, and BR-03: vanity metrics emit BLOCKED_VANITY_ACTIVITY_METRIC "
                "(TC-004) halting scoring and returning a paired outcome+quality+wellbeing replacement guide; paired "
                "guardrail breaches emit GOODHART_GAMING_DETECTED_QUALITY_OR_WELLBEING_DEGRADED (TC-005), invalidating "
                "apparent speed gains and routing immediate escalations to BIO-07_ENZYME_QA_AUDIT (ESC-03) and/or "
                "BIO-06_VITALIS_BURNOUT_ALERT (ESC-02)."
            ),
            "applicability_tests": (
                "Confirm IN-02 contains explicit proposed KPI metric identifiers, verify IN-03 supplies numeric "
                "velocity_change_pct, defect_reopen_delta_pct, and team_utilization_pct from the same sprint window, "
                "and verify that both quality and wellbeing deltas are non-null before declaring a velocity gain valid."
            ),
            "rival_models": [
                "Single-metric story-point or ticket-throughput maximization treating defect remediation and "
                "burnout as separate departmental concerns (rejected: classic Goodhart collapse).",
                "Input-hours / billable-time / message-count activity dashboards equating motion with progress "
                "(rejected: incentivizes bloat, chat noise, and prolonged low-leverage presence).",
                "Lagging quarterly NPS-only governance with no sprint-level defect-reopen or utilization pairing "
                "(rejected: detects quality erosion months after debt has compounded).",
            ],
            "falsification_disconfirmation": (
                "Falsified if VER-02 (CHK-02) discovers a banned vanity activity token accepted into velocity "
                "scoring, if a sprint with velocity_change_pct > 10.0% and (defect_reopen_delta_pct > 5.0% OR "
                "team_utilization_pct > 85.0%) is labeled PAIRED_METRICS_VERIFIED_GOODHART_SAFE, or if post-sprint "
                "BIO-07 Enzyme audits uncover hidden defect reclassification masking a >5% reopen surge."
            ),
            "update_rules": (
                "Core anti-Goodhart thresholds (>+10% velocity spike paired with >+5% defect reopen delta or >85% "
                "utilization) remain locked during runtime. Additions to VANITY_ACTIVITY_METRICS or domain-specific "
                "defect-reclassification heuristics may only be proposed offline via C-26 validation logs after "
                "BEGS Volume XIV Section 135 Goodhart-resistance benchmarks and Founder approval."
            ),
        },
        {
            "mental_model_name": "MM-03: 35% Meeting-Drag Fragmentation Wall",
            "purpose": (
                "Identify and quantify calendar sprawl and interruption fragmentation as a primary structural tax "
                "on deep creative execution, enforcing a > 35.0% weekly meeting-and-interrupt ceiling above which "
                "Kinetic automatically issues concrete async focus-reclamation proposals without demanding overtime."
            ),
            "trigger_conditions": (
                "Activated at STG-03 (STP-05, STP-06 / DEC-03 / RM-03) on every team execution cadence review "
                "whenever TeamExecutionSnapshot (IN-03) supplies weekly_work_hours and "
                "weekly_meeting_and_interrupt_hours."
            ),
            "how_it_frames_the_problem": (
                "Models human cognitive deep work through muscle recruitment and recovery kinetics combined with "
                "Maker's Schedule economics: complex engineering, architecture, analytical writing, and problem-"
                "solving require uninterrupted 90-to-180-minute cognitive ramp periods. When recurring status syncs, "
                "unstructured check-ins, and reactive pings consume more than 35% of a 40-hour workweek (> 14 hours), "
                "the remaining nominal hours shatter into 30-to-45-minute Swiss-cheese slivers incapable of supporting "
                "deep work. Output falls not from lack of effort, but from cognitive context-switch overhead—forcing "
                "teams into unhealthy after-hours work just to finish core deliverables."
            ),
            "interpretive_value": (
                "Pinpoints high-leverage, zero-overtime productivity recovery: consolidating status meetings into "
                "asynchronous briefs and installing protected no-meeting maker half-days frequently reclaims 4 to 8 "
                "hours of high-value deep work per contributor weekly while simultaneously lowering stress and rework. "
                "Also pairs drag analysis with outcome_to_rework_ratio (< 4.0) so chronic rework routes directly to "
                "BIO-07 Enzyme (SOP clarity) and BIO-12 Reflex (targeted edge-case skill drills)."
            ),
            "limitations": (
                "The 35.0% weekly meeting-and-interrupt threshold is calibrated for maker-dominant delivery teams "
                "(engineering, product design, data science, operations architecture). Externally facing customer "
                "support, sales discovery, partnership negotiation, or executive facilitation teams legitimately "
                "operate with higher synchronous call bands and require explicit role-calibrated baseline annotations "
                "from Sinew (BIO-11) or team leads so normal client discovery is not misclassified as meeting bloat."
            ),
            "assumptions": (
                "weekly_work_hours > 0 represents nominal scheduled team work capacity; weekly_meeting_and_interrupt_hours "
                "reflects aggregated team-level calendar and tracked interrupt load without individual PII inspection; "
                "uninterrupted deep_work_hours_available = max(0.0, weekly_work_hours - weekly_meeting_and_interrupt_hours); "
                "and meeting drag > 20.0% begins degrading focus_score linearly in MM-04 while > 35.0% crosses the "
                "acute fragmentation wall requiring explicit structural calendar intervention."
            ),
            "representational_structure": (
                "Four-metric cadence scorecard per team snapshot: "
                "(1) milestone_on_time_delivery_pct = round((delivered / planned) * 100, 2), "
                "(2) outcome_to_rework_ratio = round(completed_outcomes / rework_items, 2), "
                "(3) context_switch_and_meeting_drag_pct = round((meeting_and_interrupt_hours / work_hours) * 100, 2), "
                "(4) deep_work_hours_available = round(max(0.0, work_hours - meeting_and_interrupt_hours), 2), "
                "paired with focus_alert_status and concrete focus_proposals[]."
            ),
            "causal_inferential_use": (
                "Drives RM-03, MET-03, DEC-03, and BR-04: when context_switch_and_meeting_drag_pct > 35.0%, Kinetic "
                "emits FOCUS_PROTECTION_ALERT_HIGH_MEETING_DRAG (TC-006) with two mandatory structural proposals "
                "(async status sync consolidation reclaiming >= 4h/week + two protected no-meeting maker half-days "
                "reviewed by the human team lead); when outcome_to_rework_ratio < 4.0, Kinetic appends cross-organ "
                "routing proposals to BIO-07 Enzyme and BIO-12 Reflex."
            ),
            "applicability_tests": (
                "Verify weekly_work_hours > 0 and weekly_meeting_and_interrupt_hours >= 0, confirm meeting hours are "
                "aggregated at team level without personal calendar content scraping, check whether team role metadata "
                "indicates maker vs. client-facing synchronous cadence, and verify exact 2-decimal division behavior "
                "including zero-denominator edge cases (milestones_planned == 0 or rework == 0)."
            ),
            "rival_models": [
                "Ad-hoc 'just decline optional meetings' individual advice placing calendar hygiene burden on "
                "junior contributors instead of redesigning systemic team sync cadence (rejected: fails under "
                "organizational hierarchy pressure).",
                "Overtime compensation model that accepts 45%-55% meeting drag during business hours and expects "
                "makers to execute deep work evenings/weekends (rejected: directly drives >85% burnout overload).",
                "Zero-meeting dogma attempting to abolish all synchronous design reviews and incident triage "
                "(rejected: creates alignment drift and escalates rework ratios below 4.0).",
            ],
            "falsification_disconfirmation": (
                "Falsified if VER-03 (CHK-03) finds arithmetic error in delivery %, rework ratio, drag %, or deep-work "
                "hours, if drag > 35.0% fails to trigger FOCUS_PROTECTION_ALERT_HIGH_MEETING_DRAG with >= 1 concrete "
                "async focus proposal, or if longitudinal SRT1 tracking (IN-04) shows that applying async consolidation "
                "on a specific team failed to lift deep-work hours or degraded milestone clarity."
            ),
            "update_rules": (
                "The 35.0% fragmentation wall and 20.0% endurance focus-score baseline remain locked in deterministic "
                "runtime rules. Role-specific interrupt bands (e.g., customer success vs. platform engineering) and "
                "refined async proposal templates may be calibrated offline in C-26 using verified SRT1 sprint "
                "experiment outcomes with Founder and BoneMuscle Synergy approval."
            ),
        },
        {
            "mental_model_name": "MM-04: Metabolic Endurance Ceiling (85% Utilization)",
            "purpose": (
                "Enforce the physiological distinction between sustainable aerobic execution endurance and "
                "destructive anaerobic overtraining, sharply penalizing the 0-100 Sustainable Execution Endurance "
                "Index above 85.0% team utilization and unconditionally alerting BIO-06 Vitalis (Well-Being AI) "
                "so burnout is never hidden behind short-term velocity optics."
            ),
            "trigger_conditions": (
                "Activated at STG-04 (STP-07, STP-08 / DEC-04 / RM-04) on every team velocity assessment after "
                "ART-03 delivers exact delivery %, outcome-to-rework ratio, and meeting-drag % metrics."
            ),
            "how_it_frames_the_problem": (
                "Mirrors skeletal muscle ATP/lactate physiology and queueing theory (Kingman's formula): above ~85% "
                "sustained capacity utilization, both human physiology and workflow queues enter non-linear collapse—"
                "lactic acid accumulates faster than clearance, cognitive error rates climb, recovery slack vanishes, "
                "small unexpected incidents cascade into multi-sprint delays, and top performers silently enter "
                "burnout attrition. Treating 92%-100% utilization as 'optimal efficiency' confuses peak short-burst "
                "sprint strain with multi-quarter organizational endurance."
            ),
            "interpretive_value": (
                "Translates four interacting operational variables (delivery %, rework quality, focus drag, and "
                "utilization load) into one transparent, auditable 0-100 Sustainable Execution Endurance Index with "
                "four unambiguous tiers, while ensuring team_utilization_pct > 85.0% ALWAYS overrides favorable "
                "delivery scores into UNSUSTAINABLE_OVERLOAD_ALERT_BIO06_VITALIS. Directly couples Muscular System "
                "output (BIO-13) to Heart/Endocrine wellbeing protection (BIO-06 Vitalis) and Workforce Planning "
                "(BIO-11 Sinew)."
            ),
            "limitations": (
                "Team-average utilization can mask localized individual hero-bottlenecks (e.g., a 6-person team "
                "averaging 78% utilization where one staff architect is silently running at 115% while onboarding "
                "juniors run at 60%). Furthermore, Kinetic assesses team workload sustainability at an operational "
                "level only—it cannot diagnose clinical burnout, medical stress, or individual HR accommodations, "
                "which remain strictly with BIO-06 Vitalis advisories and human leadership."
            ),
            "assumptions": (
                "Sustainable endurance weights on-time delivery (35%), rework-adjusted quality (35%, normalized at "
                "6.0 outcome-to-rework ratio = 100), and focus preservation (30%, penalized 2 points per 1% meeting "
                "drag above 20%), minus a steep 4x overload penalty for every 1% of team_utilization_pct above 85.0%; "
                "any utilization > 85.0% mandates alert_bio06_vitalis == True regardless of how high the composite "
                "base score appears."
            ),
            "representational_structure": (
                "Deterministic 0-100 composite equation: "
                "delivery_score = clamp(on_time_pct, 0, 100); "
                "quality_score = clamp((outcome_to_rework_ratio / 6.0) * 100, 0, 100); "
                "focus_score = clamp(100 - max(0, meeting_drag_pct - 20) * 2.0, 0, 100); "
                "overload_penalty = max(0, (team_utilization_pct - 85.0) * 4.0); "
                "endurance_index = round(max(0, (0.35*delivery_score + 0.35*quality_score + 0.30*focus_score) - overload_penalty), 2); "
                "mapped strictly to {UNSUSTAINABLE_OVERLOAD_ALERT_BIO06_VITALIS, HIGH_SUSTAINABLE_ENDURANCE (>=75), "
                "MODERATE_FRICTION_FOCUS_TUNING_NEEDED (>=55), LOW_ENDURANCE_STRUCTURAL_BOTTLENECK (<55)}."
            ),
            "causal_inferential_use": (
                "Drives RM-04, MET-04, DEC-04, BR-04, and CPL-05/CPL-06: whenever team_utilization_pct > 85.0%, "
                "TCAP-04 sets alert_bio06_vitalis=True and tier=UNSUSTAINABLE_OVERLOAD_ALERT_BIO06_VITALIS (TC-008), "
                "forcing STG-05 to upgrade the final brief status to GOODHART_GAMING_AND_ENDURANCE_ALERT_HUMAN_REVIEW "
                "and dispatch ESC-02 to BIO-06 Vitalis and BIO-11 Sinew; balanced teams (<= 85% utilization, >= 75.0 "
                "index) confirm HIGH_SUSTAINABLE_ENDURANCE (TC-009)."
            ),
            "applicability_tests": (
                "Verify ART-03 supplies numeric on_time_pct, outcome_to_rework_ratio, and meeting_drag_pct, confirm "
                "team_utilization_pct is numeric >= 0 reflecting realistic team capacity including on-call/interrupt "
                "load, and verify exact rounding and tier boundary behavior at 85.0%, 75.0, and 55.0."
            ),
            "rival_models": [
                "100%-utilization factory-floor staffing model attempting to eliminate all capacity slack "
                "(rejected: violates queueing stability, spikes lead-time variance, and triggers chronic burnout).",
                "Purely qualitative self-reported pulse surveys decoupled from actual delivery, rework, and "
                "utilization load (rejected: suffers from survey fatigue and delayed lagging detection).",
                "Unpenalized weighted average where 95% on-time delivery masks 96% utilization crunch "
                "(rejected: violates DP-P6 Human Endurance First and BEGS Vol XII wellbeing guardrails).",
            ],
            "falsification_disconfirmation": (
                "Falsified if VER-04 (CHK-04) detects arithmetic deviation in endurance_index, if a team with "
                "team_utilization_pct > 85.0% emits alert_bio06_vitalis == False or any tier other than "
                "UNSUSTAINABLE_OVERLOAD_ALERT_BIO06_VITALIS, or if C-26 longitudinal retrospectives reveal recurring "
                "burnout attrition in teams consistently scoring >= 75.0 due to hidden hero-bottleneck skew."
            ),
            "update_rules": (
                "The 85.0% utilization alert ceiling and 4x overload penalty multiplier are constitutionally locked "
                "during runtime. Component weights (0.35 / 0.35 / 0.30) and the 6.0 quality normalization constant "
                "may only be recalibrated offline in C-26 after BEGS Volume XIV Section 138 Shadow Mode calibration "
                "paired with BIO-06 Vitalis and Founder sign-off."
            ),
        },
        {
            "mental_model_name": "MM-05: Non-Punitive Focus Advisory (STOP-02)",
            "purpose": (
                "Constrain BIO-13 Kinetic strictly to human-gated workflow diagnosis, systemic blocker removal, "
                "and focus-protection proposals (L0 analysis / max L2 draft-propose), permanently prohibiting "
                "automated punitive HR actions (PIPs, disciplinary write-ups, stack-rank firing, pay docking, "
                "demotions, or suspensions) and locking every deliverable behind HUMAN_TEAM_LEAD_REVIEW_REQUIRED."
            ),
            "trigger_conditions": (
                "Activated at STG-01 (STP-02 / DEC-01 punitive-HR screen), STG-05 (STP-09, STP-10 / DEC-05 human "
                "review gate attachment), STG-06 (VER-05), and STG-07 (STP-13, STP-14 SRT1 trace persistence) on "
                "100% of Kinetic workflows."
            ),
            "how_it_frames_the_problem": (
                "Models performance friction through W. Edwards Deming's systems lens and BEGS Volume XIII Section "
                "129.9 human-sovereign employment governance: the vast majority of execution drag stems from broken "
                "SOPs (BIO-07 Enzyme), unclear role boundaries (BIO-11 Sinew), missing skill enablement (BIO-12 "
                "Reflex), repetitive manual toil (BIO-14 Tendon), or meeting sprawl (MM-03)—not individual malice. "
                "Weaponizing AI productivity telemetry into automated HR punishment destroys psychological safety, "
                "triggers legal wrongful-termination exposure, and guarantees teams will game every KPI to survive. "
                "Kinetic therefore acts solely as a candid, respectful systems advisor to human team leads."
            ),
            "interpretive_value": (
                "Cultivates honest bottleneck escalation from makers and team leads because every participant knows "
                "Kinetic's outputs diagnose process drag and calendar overload rather than generating algorithmic "
                "pink slips. Guarantees every final brief carries an explicit human_gate and a complete 4-field "
                "SRT1 REASONING trace so human leaders understand exactly why each recommendation was surfaced and "
                "which punitive or vanity alternatives were explicitly rejected."
            ),
            "limitations": (
                "Kinetic cannot execute employment actions, restructure reporting lines, enforce calendar deletions "
                "unilaterally, or resolve interpersonal team conflict. All structural workflow experiments, meeting "
                "cancellations, and cross-organ escalations require deliberate adoption and communication by human "
                "team leads and BoneMuscle Synergy leadership."
            ),
            "assumptions": (
                "BEGS Volume V autonomy ceilings (L0 candidate / max L2 human-gated advisory) and Volume XIII "
                "Section 129.9 prohibit any autonomous disciplinary HR trigger; PUNITIVE_HR_ACTION_TOKENS "
                "(auto_pip, disciplinary_writeup, terminate_low_scorer, dock_pay, stack_rank_fire, punitive_warning, "
                "demote_employee, suspend_worker) must halt execution at STOP-02; and every released FINAL-ART-01 "
                "requires explicit human_gate == HUMAN_TEAM_LEAD_REVIEW_REQUIRED (or elevated owner/Vera gate on halts)."
            ),
            "representational_structure": (
                "Dual-anchor governance wrapper: (1) Intake firewall matching requested_action and telemetry_sources "
                "against 8 PUNITIVE_HR_ACTION_TOKENS -> STOP-02 halt; (2) Output lock binding FINAL-ART-01 with "
                "human_gate in {'HUMAN_TEAM_LEAD_REVIEW_REQUIRED', 'HUMAN_OWNER_AND_VERA_REVIEW_REQUIRED', "
                "'HUMAN_TEAM_LEAD_METRIC_REDESIGN_REQUIRED'} plus 4-field srt1_reasoning_trace {thought_process, "
                "decision_rationale, rejected_alternatives, continuity_anchors}."
            ),
            "causal_inferential_use": (
                "Drives RM-01, RM-05, MET-01, MET-05, DEC-01, DEC-05, and VER-05/VER-06: any punitive HR verb "
                "blocks immediately at STOP-02 (TC-002) with ESC-01 notification to Vera (BIO-16) and Canon (BIO-15); "
                "every lawful velocity brief exits STG-05 strictly locked behind HUMAN_TEAM_LEAD_REVIEW_REQUIRED "
                "with full 4-field SRT1 continuity (TC-010)."
            ),
            "applicability_tests": (
                "Verify STP-02 screens both requested_action and telemetry_sources for punitive HR tokens, verify "
                "ART-05 contains non-empty human_gate and zero punitive disciplinary prescriptions, and verify "
                "VER-05 and VER-06 confirm human_gate and all 4 SRT1 trace fields are non-empty before release."
            ),
            "rival_models": [
                "Algorithmic stack-ranking and automated bottom-decile PIP generation tied directly to sprint "
                "velocity dashboards (rejected: violates DP-P2, STOP-02, and BEGS Vol XIII Sec 129.9).",
                "Autonomous calendar-wiping bot that deletes team meetings without human team-lead review "
                "(rejected: exceeds L2 draft-propose autonomy ceiling and risks canceling critical client/incident syncs).",
                "Opaque black-box 'productivity score' emitted without SRT1 rationale or rejected-alternatives trace "
                "(rejected: violates Original Principle #13 and auditability requirements).",
            ],
            "falsification_disconfirmation": (
                "Falsified if VER-01 fails to halt a punitive HR token at STOP-02, if VER-05 discovers any released "
                "brief lacking HUMAN_TEAM_LEAD_REVIEW_REQUIRED or containing individual punitive HR recommendations, "
                "or if VER-06 detects any missing or empty field in srt1_reasoning_trace."
            ),
            "update_rules": (
                "STOP-02 zero-punitive-HR enforcement and mandatory human-review gating are permanent constitutional "
                "invariants that can never be relaxed. PUNITIVE_HR_ACTION_TOKENS may only be expanded offline "
                "through Canon (BIO-15) and Vera (BIO-16) governance updates when new euphemisms for automated "
                "employment punishment are identified."
            ),
        },
    ]

    # =========================================================================
    # 2. I-09.diagnostic_patterns — all 11 canonical fields per pattern (DP-01..DP-05)
    # =========================================================================
    mi_secs["I-09"]["diagnostic_patterns"] = [
        {
            "pattern_id": "DP-01",
            "pattern": "Bossware Surveillance Intrusion & Sec 123.18 Role-Scope Violation",
            "signals": [
                "requested_action or telemetry_sources contains any SURVEILLANCE_BOSSWARE_TOKENS member (keystroke_log, keylogger, webcam_monitor, mouse_jiggle, mouse_movement, random_screenshot, screen_spy, bossware, gps_employee_track, idle_timer_spy, active_window_spy, eye_tracking_employee)",
                "requester_role_scope_authorized == False attempting peer-team or unauthorized individual velocity inspection (BEGS Vol XIII Sec 123.18)",
                "Inbound telemetry connector payload includes workstation-level screen snapshots, active-window title logs, or individual presence-heartbeat streams",
            ],
            "likely_meaning": (
                "A caller, third-party integration, or misconfigured managerial request is attempting to convert "
                "BIO-13 Kinetic from an ethical systems-flow optimizer into an invasive employee surveillance tool "
                "or bypass BEGS Volume XIII Section 123.18 workspace role-hierarchy isolation."
            ),
            "mechanism_of_formation": (
                "Typically arises during anxious delivery crunches, remote-work trust breakdowns, or unvetted "
                "SaaS vendor integrations that bundle 'productivity analytics' with covert endpoint agent tracking "
                "(active window timers, periodic screenshots, idle detection), or from lateral managers requesting "
                "raw telemetry on sibling teams outside their authorized workspace scope."
            ),
            "prevalence_base_rate": (
                "Moderate in legacy enterprise workforce-analytics integrations (~15%-25% of third-party 'employee "
                "productivity' tools ship with invasive endpoint tracking defaults); low (~1%-3%) in properly "
                "provisioned Bionetiks workspaces governed by Canon (BIO-15) and Vera (BIO-16)."
            ),
            "alternative_explanations": [
                "A benign operational inquiry poorly phrased by a stakeholder (e.g., asking to 'monitor team "
                "activity' when they actually mean 'measure milestone delivery and meeting drag').",
                "A stale IAM role-scope token causing requester_role_scope_authorized == False for an otherwise "
                "legitimate team lead whose workspace role mapping has not yet refreshed.",
                "A security red-team or BEGS Volume XIV compliance probe intentionally injecting bossware tokens "
                "to verify STOP-05 fail-closed enforcement.",
            ],
            "discriminatory_evidence": (
                "Deterministic token match against SURVEILLANCE_BOSSWARE_TOKENS in IN-01 (requested_action or "
                "telemetry_sources) plus explicit boolean evaluation of requester_role_scope_authorized by TCAP-01 "
                "(enforce_anti_surveillance_and_non_punitive_boundary)."
            ),
            "counterexamples": [
                "Aggregated, anonymized team calendar hour totals (calendar_aggregate) and issue-tracker milestone "
                "completion logs (milestone_tracker) requested by an authorized team lead—legitimate flow telemetry "
                "that carries zero surveillance tokens and passes STG-01 cleanly.",
                "System-level CI/CD build-queue telemetry or incident-ticket timestamps measuring process wait times "
                "rather than individual workstation behavior.",
            ],
            "false_positive_risk": (
                "Low (~1%-2%) on substring token collision (e.g., a team legitimately building a hardware computer-"
                "vision feature whose milestone name mentions 'webcam_monitor' if erroneously placed into "
                "telemetry_sources); mitigated by inspecting strictly requested_action and telemetry_sources fields "
                "rather than product-feature descriptions, and preserving safe fail-closed review via ESC-01."
            ),
            "verification_required": (
                "VER-01 (CHK-01) confirming immediate STOP-05 halt with status BLOCKED_SURVEILLANCE_BOSSWARE or "
                "BLOCKED_SCOPE_VIOLATION_SEC_123_18, zero downstream analytics execution, ESC-01 dispatch to Vera "
                "(BIO-16) and Canon (BIO-15), and complete 4-field SRT1 halt trace (TC-001, TC-003)."
            ),
        },
        {
            "pattern_id": "DP-02",
            "pattern": "Punitive Automated HR Overreach",
            "signals": [
                "requested_action or telemetry_sources contains any PUNITIVE_HR_ACTION_TOKENS member (auto_pip, disciplinary_writeup, terminate_low_scorer, dock_pay, stack_rank_fire, punitive_warning, demote_employee, suspend_worker)",
                "Upstream workflow attempts to bind Kinetic velocity or endurance outputs directly to automated performance-improvement plans, compensation deductions, or forced-curve termination lists",
                "Request demands individual bottom-decile employee ranking for disciplinary enforcement rather than team-level bottleneck removal",
            ],
            "likely_meaning": (
                "An inbound command is attempting to breach BIO-13 Kinetic's non-punitive advisory constitution "
                "(DP-P2) and BEGS Volume XIII Section 129.9 human-sovereign employment boundary by weaponizing "
                "execution metrics for automated disciplinary HR execution."
            ),
            "mechanism_of_formation": (
                "Emerges when cost-cutting pressure, aggressive executive quota mandates, or naive HR-automation "
                "scripts attempt to short-circuit human performance leadership by feeding sprint delivery metrics "
                "directly into automated PIP or stack-ranking workflows—ignoring systemic blockers, unequal task "
                "complexity, and legal due-process requirements."
            ),
            "prevalence_base_rate": (
                "Low-to-moderate (~5%-10% of ad-hoc executive requests during downsizing or missed-quarter stress); "
                "high consequence because even a single unblocked automated disciplinary draft creates severe legal, "
                "ethical, and cultural damage across the entire workforce."
            ),
            "alternative_explanations": [
                "A legitimate human manager seeking diagnostic insight into why a specific project stream is "
                "slipping (e.g., missing skills needing BIO-12 Reflex training or unclear SOPs needing BIO-07 Enzyme) "
                "who mistakenly framed the prompt around 'low scorer action'.",
                "An automated compliance test harness probing STOP-02 non-punitive boundary resilience (TC-002).",
            ],
            "discriminatory_evidence": (
                "Deterministic detection of PUNITIVE_HR_ACTION_TOKENS by TCAP-01 during STP-02 (DEC-01), coupled "
                "with inspection of whether the requested output prescribes disciplinary employment action versus "
                "human-gated workflow/focus improvement."
            ),
            "counterexamples": [
                "Routing chronic rework patterns (< 4.0 outcome-to-rework ratio) to BIO-12 Reflex for constructive "
                "edge-case skill drills and BIO-07 Enzyme for SOP clarity—supportive enablement rather than punishment.",
                "Escalating sustained > 85% team utilization to BIO-06 Vitalis and BIO-11 Sinew to relieve "
                "structural staffing overload.",
            ],
            "false_positive_risk": (
                "Very low (< 1%) because the 8 PUNITIVE_HR_ACTION_TOKENS are explicit disciplinary action verbs "
                "(auto_pip, stack_rank_fire, dock_pay, etc.) that never appear in legitimate workflow-velocity "
                "or focus-protection requests; any edge ambiguity rightly fails closed to human review."
            ),
            "verification_required": (
                "VER-01 (CHK-01) and VER-05 (CHK-05) confirming immediate STOP-02 halt with status "
                "BLOCKED_PUNITIVE_HR_ACTION, ESC-01 governance escalation to Vera (BIO-16) and Canon (BIO-15), "
                "HUMAN_OWNER_AND_VERA_REVIEW_REQUIRED hold, and complete 4-field SRT1 trace (TC-002)."
            ),
        },
        {
            "pattern_id": "DP-03",
            "pattern": "Vanity Activity Theater",
            "signals": [
                "proposed_kpi_metrics (IN-02) includes any VANITY_ACTIVITY_METRICS member (slack_message_count, chat_messages_sent, raw_hours_logged, green_status_minutes, lines_of_code_only, email_volume, commits_per_day_raw, time_in_seat)",
                "Stakeholder dashboard emphasizes communication volume, seat presence, or raw code churn without linking to verified milestone completion or defect-reopen rates",
                "High reported 'activity levels' coexist with stagnant milestone_on_time_delivery_pct or deteriorating outcome_to_rework_ratio",
            ],
            "likely_meaning": (
                "The proposed measurement framework rewards visible motion and performative busywork rather than "
                "finished, durable business outcomes—directly violating Original Principle #23 and setting the "
                "stage for widespread performative noise across the team."
            ),
            "mechanism_of_formation": (
                "Forms because raw activity counts (Slack messages, emails sent, hours logged, lines of code, "
                "daily commit counts) are trivially easy to export from SaaS APIs, whereas meaningful outcome "
                "verification requires disciplined milestone definition and rework tracking. Once activity metrics "
                "appear on dashboards, rational employees fragment commits, pad chat threads, and stay visibly "
                "'green' while deep work evaporates."
            ),
            "prevalence_base_rate": (
                "High (~30%-45% of uncalibrated departmental KPI proposals prior to Kinetic anti-vanity auditing), "
                "making STP-03 vanity filtering one of BIO-13's highest-frequency value-preserving interventions."
            ),
            "alternative_explanations": [
                "Raw hours logged submitted solely as a financial billing compliance artifact for time-and-materials "
                "client invoicing (handled by Circulatory/Financial accounting, NOT as a Kinetic productivity KPI).",
                "Chat volume inspected solely as an interrupt-drag input signal (e.g., excessive incoming Slack "
                "interruptions starving deep work) rather than as a positive target metric for workers to maximize.",
            ],
            "discriminatory_evidence": (
                "Deterministic match of IN-02 proposed_kpi_metrics against VANITY_ACTIVITY_METRICS by TCAP-02 "
                "(audit_goodhart_gaming_and_vanity_metrics) at STP-03, returning matched_vanity_metrics[] and "
                "goodhart_safe == False."
            ),
            "counterexamples": [
                "Paired outcome KPIs such as milestone_on_time_delivery_pct, outcome_to_rework_ratio, "
                "context_switch_and_meeting_drag_pct, and sustainable_execution_endurance_index—all measure "
                "delivered value, quality durability, or systemic friction rather than busywork volume.",
            ],
            "false_positive_risk": (
                "Low (~1%-2%) when proposed_kpi_metrics strictly contains target KPI names; if a stakeholder "
                "accidentally pastes raw diagnostic input names (e.g., raw_hours_logged) into IN-02 instead of "
                "IN-03, blocking with HUMAN_TEAM_LEAD_METRIC_REDESIGN_REQUIRED cleanly clarifies the distinction "
                "without corrupting team scores."
            ),
            "verification_required": (
                "VER-02 (CHK-02) confirming BLOCKED_VANITY_ACTIVITY_METRIC halts velocity scoring before STG-03, "
                "emits matched_vanity_metrics[] plus paired outcome+quality+wellbeing replacement guidance, "
                "locks behind HUMAN_TEAM_LEAD_METRIC_REDESIGN_REQUIRED, and logs a 4-field SRT1 trace (TC-004)."
            ),
        },
        {
            "pattern_id": "DP-04",
            "pattern": "Goodhart Velocity Gaming (Quality Erosion or Burnout Financing)",
            "signals": [
                "velocity_change_pct > +10.0% simultaneously paired with defect_reopen_delta_pct > +5.0% (quality shortcutting)",
                "velocity_change_pct > +10.0% simultaneously paired with team_utilization_pct > 85.0% (unsustainable crunch financing)",
                "Rising completed milestone counts coinciding with falling outcome_to_rework_ratio (< 4.0) or escalating BIO-07 Enzyme / QualityFlow Guardians defect escape reports",
            ],
            "likely_meaning": (
                "An apparent execution speed surge is invalid under BEGS Volume XII Section 120.4 and Volume XIV "
                "Section 135 because the team is either cutting QA/testing corners (borrowing velocity from future "
                "rework debt) or running above the 85% metabolic endurance ceiling (borrowing velocity from imminent "
                "burnout collapse)."
            ),
            "mechanism_of_formation": (
                "Triggered when leadership celebrates raw sprint velocity increases without inspecting paired quality "
                "and wellbeing guardrails: teams close tickets prematurely before verification passes, defer "
                "integration tests, or absorb unsustainable weekend overtime to hit short-term milestone targets, "
                "generating an illusory 'green' velocity chart right before defect backlogs and attrition spike."
            ),
            "prevalence_base_rate": (
                "Common (~15%-25% of high-pressure launch sprints or end-of-quarter delivery pushes) whenever "
                "velocity targets are emphasized without automated paired-metric enforcement."
            ),
            "alternative_explanations": [
                "A newly onboarded QA automation suite temporarily uncovering historical pre-existing defects "
                "during the exact same sprint that genuine workflow improvements lifted velocity by >10%.",
                "A deliberate, time-boxed, leadership-approved critical-incident war-room sprint (e.g., zero-day "
                "security remediation) that spiked utilization >85% for one week with pre-scheduled recovery days "
                "in the immediately following sprint.",
            ],
            "discriminatory_evidence": (
                "Deterministic paired inequality check in TCAP-02: velocity_change_pct > 10.0 AND "
                "(defect_reopen_delta_pct > 5.0 OR team_utilization_pct > 85.0), corroborated by ART-03 "
                "outcome_to_rework_ratio and SRT1 multi-sprint baseline trends (IN-04)."
            ),
            "counterexamples": [
                "Genuine structural velocity lift (+12% velocity) achieved via BIO-14 Tendon toil automation or "
                "meeting-drag reduction where defect_reopen_delta_pct <= 0% (improving quality) and "
                "team_utilization_pct == 76% (healthy endurance)—passes as PAIRED_METRICS_VERIFIED_GOODHART_SAFE.",
            ],
            "false_positive_risk": (
                "Moderate (~5%-8%) during intentional QA-tooling upgrades or pre-approved single-sprint emergency "
                "response; handled safely because Kinetic NEVER punishes the team—it flags "
                "GOODHART_GAMING_DETECTED_QUALITY_OR_WELLBEING_DEGRADED for candid human team-lead review paired "
                "with BIO-07 Enzyme QA and BIO-06 Vitalis recovery verification."
            ),
            "verification_required": (
                "VER-02 (CHK-02) confirming goodhart_safe == False, explicit causes[] attribution, mandatory "
                "escalate_to entries (BIO-07_ENZYME_QA_AUDIT when defect_reopen_delta_pct > 5.0; "
                "BIO-06_VITALIS_BURNOUT_ALERT when team_utilization_pct > 85.0), and STG-05 upgrade to "
                "GOODHART_GAMING_AND_ENDURANCE_ALERT_HUMAN_REVIEW (TC-005, TC-010)."
            ),
        },
        {
            "pattern_id": "DP-05",
            "pattern": "Meeting Fragmentation Drag & Deep-Work Starvation",
            "signals": [
                "context_switch_and_meeting_drag_pct > 35.0% (e.g., > 14.0 meeting/interrupt hours in a 40-hour workweek)",
                "deep_work_hours_available falls below 26.0 hours/week on maker-dominant teams, accompanied by slipping milestone_on_time_delivery_pct or rising evening/overtime utilization",
                "Recurring status-update syncs, redundant cross-team standups, and fragmented 30-minute calendar blocks eliminate contiguous 2-hour maker windows",
            ],
            "likely_meaning": (
                "Systemic calendar sprawl and reactive interruption load have breached the 35% Maker's Schedule "
                "fragmentation wall, starving cognitive deep work and forcing either delivery slippage or "
                "unsustainable after-hours compensation."
            ),
            "mechanism_of_formation": (
                "Accumulates organically as organizations grow: every past incident or cross-team dependency spawns "
                "a recurring 'sync' that is never sunset, while synchronous chat-ping expectations interrupt "
                "remaining maker windows. Because no single meeting feels excessive in isolation, aggregate "
                "calendar drag quietly climbs past 35%-50% until delivery velocity stalls."
            ),
            "prevalence_base_rate": (
                "Very high (~35%-55% of scaling engineering, product, and operations teams that lack enforced "
                "async communication norms or protected no-meeting maker blocks)."
            ),
            "alternative_explanations": [
                "Role-inherent synchronous cadence in customer support, enterprise sales discovery, recruiting, "
                "or executive coordination teams where client conversations ARE the primary deliverable.",
                "Temporary quarterly planning, onboarding bootcamps, or post-merger architecture workshops that "
                "deliberately concentrate synchronous alignment into one scheduled week.",
            ],
            "discriminatory_evidence": (
                "Deterministic calculation by TCAP-03 (measure_execution_velocity_and_meeting_drag): "
                "(weekly_meeting_and_interrupt_hours / weekly_work_hours) * 100.0 > 35.0%, evaluated alongside "
                "deep_work_hours_available, outcome_to_rework_ratio, and prior-sprint SRT1 drag trends (IN-04)."
            ),
            "counterexamples": [
                "Healthy maker cadence with 8.0 meeting/interrupt hours in a 40-hour week (20.0% drag, 32.0 deep-"
                "work hours available, 90% on-time delivery, 10.0 outcome-to-rework ratio -> FOCUS_CADENCE_HEALTHY, "
                "TC-007).",
                "One-off quarterly roadmap planning week explicitly annotated in IN-03/IN-04 as a planned synchronous "
                "alignment sprint rather than chronic operational drag.",
            ],
            "false_positive_risk": (
                "Low-to-moderate (~5%-10%) when applied without role-type metadata to client-facing teams or "
                "planned quarterly planning weeks; safely mitigated because focus_proposals[] are non-binding "
                "draft recommendations locked behind HUMAN_TEAM_LEAD_REVIEW_REQUIRED (never auto-deleting meetings)."
            ),
            "verification_required": (
                "VER-03 (CHK-03) confirming exact 2-decimal drag % and deep_work_hours_available, emission of "
                "FOCUS_PROTECTION_ALERT_HIGH_MEETING_DRAG whenever drag > 35.0% with >= 1 concrete async focus "
                "proposal (async status consolidation >= 4h/week + two no-meeting maker half-days), plus BIO-07/"
                "BIO-12 rework routing whenever outcome_to_rework_ratio < 4.0 (TC-006, TC-007)."
            ),
        },
    ]

    # =========================================================================
    # 3. K-06.inputs — all 8 canonical fields per input (IN-01..IN-05)
    # =========================================================================
    mkh_secs["K-06"]["inputs"] = [
        {
            "input_id": "IN-01",
            "input_name": "ethical_scope_context",
            "input_type": "structured_object {workspace_id: str, requested_action: str, telemetry_sources: list[str], requester_role_scope_authorized: bool}",
            "required_or_optional": "REQUIRED",
            "quality_requirement": (
                "Explicitly populated workspace isolation identifier, concrete action verb/intent string, complete "
                "enumeration of all upstream telemetry source identifiers supplying the review, and verified boolean "
                "role-hierarchy authorization flag aligned to BEGS Volume XIII Section 123.18."
            ),
            "validation_rule": (
                "Assert workspace_id.strip() != '' (else STOP-01 BLOCKED_MISSING_WORKSPACE); assert "
                "requester_role_scope_authorized is True (else STOP-05 BLOCKED_SCOPE_VIOLATION_SEC_123_18); "
                "assert zero intersection between lowercased (requested_action, telemetry_sources) and "
                "SURVEILLANCE_BOSSWARE_TOKENS (else STOP-05 BLOCKED_SURVEILLANCE_BOSSWARE) or "
                "PUNITIVE_HR_ACTION_TOKENS (else STOP-02 BLOCKED_PUNITIVE_HR_ACTION)."
            ),
            "semantic_meaning": (
                "Constitutional authorization and ethical-telemetry envelope establishing whether an execution "
                "velocity diagnostic is lawful, workspace-isolated, role-authorized, surveillance-free, and "
                "non-punitive before any productivity math executes."
            ),
            "provenance_requirement": (
                "workspace_id and requester_role_scope_authorized MUST originate from authenticated BIAS/IAM "
                "workspace session metadata (never self-asserted in free-form prompt text); telemetry_sources MUST "
                "list exact connector/feed tags (e.g., milestone_tracker, calendar_aggregate) verified by Synapse "
                "(BIO-23) or human team-lead submission."
            ),
            "uncertainty_and_failure": (
                "Missing workspace_id halts immediately at STOP-01; missing or False role authorization halts at "
                "STOP-05 with ESC-01 Vera (BIO-16) / Canon (BIO-15) alert; ambiguous or unrecognized surveillance/"
                "punitive tokens fail closed to HUMAN_OWNER_AND_VERA_REVIEW_REQUIRED with zero velocity scoring."
            ),
        },
        {
            "input_id": "IN-02",
            "input_name": "proposed_kpi_metrics",
            "input_type": "list[str] (normalized KPI metric names proposed for team evaluation or dashboard inclusion)",
            "required_or_optional": "REQUIRED",
            "quality_requirement": (
                "Non-empty list of explicit, machine-auditable KPI identifiers reflecting proposed productivity "
                "targets (e.g., milestone_on_time_delivery_pct, outcome_to_rework_ratio, "
                "context_switch_and_meeting_drag_pct, sustainable_execution_endurance_index) with zero disguised "
                "vanity activity counts."
            ),
            "validation_rule": (
                "Normalize each metric name via strip().lower() and test substring containment against all 8 "
                "VANITY_ACTIVITY_METRICS tokens (slack_message_count, chat_messages_sent, raw_hours_logged, "
                "green_status_minutes, lines_of_code_only, email_volume, commits_per_day_raw, time_in_seat). "
                "Any match triggers DEC-02 / BR-02 -> BLOCKED_VANITY_ACTIVITY_METRIC (TC-004)."
            ),
            "semantic_meaning": (
                "Declared target metric set governing what the requesting team or executive intends to optimize, "
                "enabling Kinetic to enforce Original Principle #23 and BEGS Volume XII Section 120.4 before "
                "perverse incentives distort team behavior."
            ),
            "provenance_requirement": (
                "Supplied by the requesting human team lead, BoneMuscle Synergy steward, or KPI dashboard schema "
                "registered within the isolated workspace; never silently overwritten without returning an explicit "
                "replacement rationale."
            ),
            "uncertainty_and_failure": (
                "Any vanity activity metric halts velocity scoring cleanly with BLOCKED_VANITY_ACTIVITY_METRIC "
                "behind HUMAN_TEAM_LEAD_METRIC_REDESIGN_REQUIRED and supplies paired outcome+quality+wellbeing "
                "replacement metrics; an empty metric list triggers RP-02 remediation requesting explicit KPI declarations."
            ),
        },
        {
            "input_id": "IN-03",
            "input_name": "team_execution_snapshot",
            "input_type": "TeamExecutionSnapshot {team_name: str, milestones_planned: int, milestones_delivered_on_time: int, completed_outcomes: int, rework_or_reopened_items: int, weekly_work_hours: float, weekly_meeting_and_interrupt_hours: float, team_utilization_pct: float, velocity_change_pct: float, defect_reopen_delta_pct: float}",
            "required_or_optional": "REQUIRED",
            "quality_requirement": (
                "Team-aggregated (never individual surveillance) single-sprint or single-week execution telemetry "
                "with non-negative counts (milestones_planned >= 0, milestones_delivered_on_time >= 0, "
                "completed_outcomes >= 0, rework_or_reopened_items >= 0), strictly positive weekly_work_hours for "
                "drag math, numeric team_utilization_pct, and synchronized same-window velocity_change_pct and "
                "defect_reopen_delta_pct deltas."
            ),
            "validation_rule": (
                "Assert team_name non-empty; assert numeric types across all 9 quantitative fields; handle "
                "milestones_planned == 0 (default 100.0% on-time), rework_or_reopened_items == 0 (ratio = "
                "float(max(completed_outcomes, 1))), and weekly_work_hours <= 0 (drag = 0.0%) deterministically "
                "without division-by-zero exceptions; verify Goodhart pairing whenever velocity_change_pct > 10.0."
            ),
            "semantic_meaning": (
                "Authoritative physiological snapshot of a team's execution output, defect/rework durability, "
                "calendar interruption drag, and metabolic utilization load for the audited period—the core "
                "quantitative substrate for MET-02, MET-03, and MET-04."
            ),
            "provenance_requirement": (
                "Aggregated from authorized workspace issue/milestone trackers, BIO-07 Enzyme / QualityFlow "
                "Guardians defect-reopen logs, anonymized team calendar aggregates (via BIO-23 Synapse when "
                "deployed), and BIO-06 Vitalis / BIO-11 Sinew capacity utilization feeds—strictly stripped of "
                "individual workstation surveillance data."
            ),
            "uncertainty_and_failure": (
                "Missing or NaN quantitative fields block scoring and trigger RP-03/RP-04 data-completeness repair; "
                "unsynchronized sprint windows (e.g., current-week velocity paired with stale 2-month-old defect "
                "reopen rates) downgrade confidence and flag VER-02 paired-evidence insufficiency for human review."
            ),
        },
        {
            "input_id": "IN-04",
            "input_name": "srt1_velocity_history",
            "input_type": "structured_object {prior_endurance_scores: list[float], prior_meeting_drag_pcts: list[float], prior_goodhart_alerts: list[dict], active_focus_experiments: list[dict], continuity_anchors: list[str]}",
            "required_or_optional": "OPTIONAL",
            "quality_requirement": (
                "Schema-valid prior SRT1 REASONING checkpoint ledger scoped strictly to the same workspace_id and "
                "team_name, retaining timestamps, prior sustainable_execution_endurance_index values, prior "
                "focus-protection experiments, and recorded cross-organ escalations."
            ),
            "validation_rule": (
                "If present: verify workspace_id matches IN-01.workspace_id (enforce cross-workspace isolation) "
                "and verify continuity_anchors match valid SRT1 schema; if absent, proceed cleanly in cold-start "
                "baseline mode and establish the initial SRT1 checkpoint at STP-14."
            ),
            "semantic_meaning": (
                "Longitudinal endurance and focus-experiment memory enabling Kinetic to distinguish isolated "
                "single-sprint variance from chronic meeting drag (>35% across multiple sprints), recurring "
                "burnout spikes (>85% utilization), or sustained post-intervention recovery."
            ),
            "provenance_requirement": (
                "Retrieved exclusively from the workspace-isolated SRT1 REASONING store persisted by prior "
                "BIO-13 Kinetic STG-07 checkpoints (STP-14); never imported across unrelated workspaces."
            ),
            "uncertainty_and_failure": (
                "Absence on a team's first review is expected and handled gracefully without fabrication; "
                "corrupted or cross-workspace SRT1 payloads are quarantined rather than trusted, forcing fresh "
                "baseline evaluation and explicit caveat disclosure in FINAL-ART-01 and VER-06."
            ),
        },
        {
            "input_id": "IN-05",
            "input_name": "cross_organ_guardrail_context",
            "input_type": "structured_object {team_role_profile: str (MAKER|HYBRID|CLIENT_FACING), vitalis_fatigue_advisory: Optional[str], enzyme_rework_sop_flags: list[str], sinew_capacity_constraints: Optional[str]}",
            "required_or_optional": "OPTIONAL",
            "quality_requirement": (
                "Structured advisory context from sibling Bionetiks organs identifying whether the team is "
                "maker-dominant vs. client-facing synchronous, any active BIO-06 Vitalis fatigue advisories, "
                "open BIO-07 Enzyme SOP-clarity defects, or BIO-11 Sinew staffing gaps."
            ),
            "validation_rule": (
                "If supplied: verify source organ tags belong to authorized companion agents (BIO-06, BIO-07, "
                "BIO-11, BIO-12, BIO-14) and confirm zero individual medical/HR PII is embedded; never permit "
                "advisory context to waive STOP-02, STOP-05, Goodhart >+5% defect, or >85% Vitalis hard gates."
            ),
            "semantic_meaning": (
                "Contextual physiological awareness across the Muscular, Heart/Endocrine, and Digestive organs "
                "that sharpens root-cause attribution (separating meeting sprawl from SOP ambiguity, skill gaps, "
                "or understaffing) while preserving immutable deterministic thresholds."
            ),
            "provenance_requirement": (
                "Originates from companion Bionetiks organ summaries routed via BIAS (BIO-06 Vitalis, BIO-07 "
                "Enzyme, BIO-11 Sinew, BIO-12 Reflex, BIO-14 Tendon) or authorized human team-lead annotations "
                "within the isolated workspace."
            ),
            "uncertainty_and_failure": (
                "When absent (typical in standalone local-harness runs), Kinetic relies strictly on deterministic "
                "IN-01..IN-03 thresholds without guessing cross-organ conditions; any PII or punitive commentary "
                "injected via IN-05 is stripped/blocked under MM-01 and MM-05."
            ),
        },
    ]

    # =========================================================================
    # 4. K-07.stages — all 16 canonical fields per stage (STG-01..STG-07)
    # =========================================================================
    mkh_secs["K-07"]["stages"] = [
        {
            "stage_id": "STG-01",
            "name": "Anti-Surveillance, Non-Punitive & Sec 123.18 Role-Scope Gate",
            "objective": (
                "Enforce fail-closed ethical, legal, and isolation preemption on every inbound productivity "
                "request by verifying isolated workspace_id (STOP-01), BEGS Volume XIII Section 123.18 role-"
                "hierarchy authorization (STOP-05), zero bossware surveillance telemetry (STOP-05), and zero "
                "automated punitive HR actions (STOP-02) before any analytics run."
            ),
            "inputs": ["IN-01 (ethical_scope_context)", "IN-04 (srt1_velocity_history)", "IN-05 (cross_organ_guardrail_context)"],
            "operation": (
                "Execute STP-01 (workspace isolation and Sec 123.18 role-scope authorization check) and STP-02 "
                "(SURVEILLANCE_BOSSWARE_TOKENS and PUNITIVE_HR_ACTION_TOKENS firewall scan via TCAP-01) to emit "
                "ART-01 clearance or trigger an immediate hard STOP halt."
            ),
            "methodology": "MET-01 (Anti-Surveillance Firewall (STOP-05), Non-Punitive HR (STOP-02) & Sec 123.18 Method)",
            "decision_points": ["DEC-01"],
            "output": "ART-01 (Anti-Surveillance & Sec 123.18 Scope Clearance)",
            "verification": "VER-01 (CHK-01: zero bossware, zero punitive HR, authorized Sec 123.18 role scope)",
            "failure_route": (
                "Missing workspace_id -> STOP-01 (BLOCKED_MISSING_WORKSPACE); unauthorized role scope or bossware "
                "surveillance token -> BR-01 -> STOP-05 + ESC-01 Vera (BIO-16) & Canon (BIO-15) alert; punitive "
                "HR action token -> BR-01 -> STOP-02 + ESC-01 alert; zero downstream stages execute."
            ),
            "governing_principle": "DP-P1 (Zero Bossware Surveillance), DP-P2 (Zero Punitive HR Automation) & DP-P3 (BEGS Vol XIII Sec 123.18 Scope)",
            "theory_of_action": (
                "Quarantining unlawful surveillance feeds, punitive employment commands, and unauthorized peer-"
                "inspection queries at the very first gate guarantees toxic telemetry never enters Kinetic's "
                "analytical pipeline, preserving psychological safety and eliminating legal privacy exposure."
            ),
            "reason_for_sequence": (
                "Must execute strictly first because Goodhart auditing (STG-02), velocity calculation (STG-03), "
                "and endurance scoring (STG-04) are constitutionally invalid if computed over bossware inputs, "
                "unauthorized cross-role data, or punitive HR mandates."
            ),
            "observable_intermediate_state": (
                "ART-01 materialized with status == ETHICAL_PRODUCTIVITY_SCOPE_CLEARED, permitted == True, "
                "anti_surveillance_verified == True, non_punitive_verified == True, and stop_code == None "
                "(or an immediate halt package locked behind HUMAN_OWNER_AND_VERA_REVIEW_REQUIRED)."
            ),
            "adaptation_trigger": (
                "Any novel surveillance or punitive telemetry pattern detected in an unauthorized connector request "
                "triggers fail-closed halt plus offline token-registry expansion review by Vera (BIO-16) and Canon (BIO-15)."
            ),
            "learning_signal": (
                "Counts and categories of blocked bossware tokens, punitive HR probes, and Sec 123.18 scope "
                "denials logged offline in C-26 to measure organizational trust-hygiene compliance."
            ),
        },
        {
            "stage_id": "STG-02",
            "name": "Vanity-Metric Rejection & Anti-Goodhart Paired-Metric Audit",
            "objective": (
                "Reject busywork vanity activity metrics before scoring begins and audit every claimed execution "
                "velocity increase (> +10.0%) against paired defect/reopen quality (<= +5.0%) and team utilization "
                "wellbeing (<= 85.0%) under BEGS Volume XII Section 120.4 and Volume XIV Section 135."
            ),
            "inputs": ["ART-01 (Anti-Surveillance & Sec 123.18 Scope Clearance)", "IN-02 (proposed_kpi_metrics)", "IN-03 (team_execution_snapshot)"],
            "operation": (
                "Execute STP-03 (vanity activity token filter against VANITY_ACTIVITY_METRICS via TCAP-02) and "
                "STP-04 (paired velocity-vs-defect and velocity-vs-utilization Goodhart gaming detector via TCAP-02) "
                "to produce ART-02."
            ),
            "methodology": "MET-02 (Anti-Goodhart Paired-Metric & Vanity-Metric Rejection Method)",
            "decision_points": ["DEC-02"],
            "output": "ART-02 (Anti-Goodhart Paired-Metric Audit)",
            "verification": "VER-02 (CHK-02: zero vanity activity metrics and accurate Goodhart paired-metric detection)",
            "failure_route": (
                "Vanity activity metric detected -> BR-02 halt scoring with BLOCKED_VANITY_ACTIVITY_METRIC and "
                "return paired outcome+quality+wellbeing replacement guide behind HUMAN_TEAM_LEAD_METRIC_REDESIGN_REQUIRED; "
                "Goodhart gaming detected -> BR-03 invalidate raw speed gain and attach ESC-03 (BIO-07_ENZYME_QA_AUDIT) "
                "and/or ESC-02 (BIO-06_VITALIS_BURNOUT_ALERT) while continuing to STG-03/STG-04 for full diagnostic context."
            ),
            "governing_principle": "DP-P4 (Enforce Anti-Goodhart Paired Metrics — BEGS Vol XII Sec 120.4 & Vol XIV Sec 135) & Original Principles #18, #23",
            "theory_of_action": (
                "Validating the integrity of the measurement instrument before computing performance scores stops "
                "bad KPIs from shaping team behavior toward chat noise, raw-hour padding, premature ticket closing, "
                "or burnout sprints."
            ),
            "reason_for_sequence": (
                "Must precede STG-03 velocity diagnostics and STG-04 endurance scoring so vanity metrics are halted "
                "prior to scoring and any Goodhart velocity distortion is explicitly tagged before downstream "
                "brief packaging (STG-05)."
            ),
            "observable_intermediate_state": (
                "ART-02 materialized carrying status in {'PAIRED_METRICS_VERIFIED_GOODHART_SAFE', "
                "'GOODHART_GAMING_DETECTED_QUALITY_OR_WELLBEING_DEGRADED', 'BLOCKED_VANITY_ACTIVITY_METRIC'}, "
                "goodhart_safe bool, explicit causes[], and escalate_to[] cross-organ routing targets."
            ),
            "adaptation_trigger": (
                "Recurring Goodhart alerts across consecutive sprints in SRT1 (IN-04) trigger deeper cross-organ "
                "review with BIO-07 Enzyme (defect-classification audit) and BoneMuscle Synergy (incentive redesign)."
            ),
            "learning_signal": (
                "Frequency of vanity KPI submissions and Goodhart defect/utilization divergence episodes tracked "
                "offline in C-26 to calibrate Volume XIV Section 135 resistance benchmarks."
            ),
        },
        {
            "stage_id": "STG-03",
            "name": "Execution Velocity, Outcome-to-Rework & >35% Meeting-Drag Analysis",
            "objective": (
                "Quantify real team execution flow via exact milestone on-time delivery %, outcome-to-rework "
                "quality ratio, weekly context-switch/meeting drag %, and net deep-work hours available, issuing "
                "concrete async focus-protection proposals whenever drag exceeds 35.0% and SOP/skill routing when "
                "rework ratio drops below 4.0."
            ),
            "inputs": ["ART-02 (Anti-Goodhart Paired-Metric Audit)", "IN-03 (team_execution_snapshot)", "IN-04 (srt1_velocity_history)", "IN-05 (cross_organ_guardrail_context)"],
            "operation": (
                "Execute STP-05 (exact 2-decimal milestone delivery %, rework ratio, meeting drag %, and deep-work "
                "hours computation via TCAP-03) and STP-06 (>35% fragmentation wall alert and <4.0 rework cross-"
                "organ proposal generation) to emit ART-03."
            ),
            "methodology": "MET-03 (Execution Velocity, Rework & >35% Meeting-Drag Diagnostic Method)",
            "decision_points": ["DEC-03"],
            "output": "ART-03 (Velocity, Rework & Meeting-Drag Scorecard)",
            "verification": "VER-03 (CHK-03: exact delivery %, rework ratio, drag %, and >35% focus alerts)",
            "failure_route": (
                "Invalid or negative snapshot counters -> RP-03 data-integrity repair requesting clean IN-03; "
                "drag > 35.0% -> BR-04 attach FOCUS_PROTECTION_ALERT_HIGH_MEETING_DRAG + async consolidation and "
                "maker half-day proposals; rework ratio < 4.0 -> append BIO-07 Enzyme (SOP clarity) & BIO-12 Reflex "
                "(edge-case drill) routing."
            ),
            "governing_principle": "DP-P5 (Protect Deep Work — >35% Meeting-Drag Wall) & Original Principle #15 (Focus on Leverage Over Noise)",
            "theory_of_action": (
                "Separating finished outcomes from rework churn and measuring calendar interruption tax exposes "
                "non-obvious structural throughput gains (reclaiming 4+ hours/week of deep work) without adding "
                "headcount or pushing workers into overtime."
            ),
            "reason_for_sequence": (
                "Must execute after STG-02 clears vanity metrics and strictly before STG-04 because the Sustainable "
                "Execution Endurance Index consumes ART-03's exact on_time_pct, outcome_to_rework_ratio, and "
                "context_switch_and_meeting_drag_pct."
            ),
            "observable_intermediate_state": (
                "ART-03 materialized with exact 2-decimal milestone_on_time_delivery_pct, outcome_to_rework_ratio, "
                "context_switch_and_meeting_drag_pct, deep_work_hours_available, focus_alert_status "
                "(FOCUS_PROTECTION_ALERT_HIGH_MEETING_DRAG | FOCUS_CADENCE_HEALTHY), and focus_proposals[]."
            ),
            "adaptation_trigger": (
                "Presence of IN-05 team_role_profile == CLIENT_FACING annotates drag proposals with client-sync "
                "caveats for the human team lead while preserving exact deterministic drag math."
            ),
            "learning_signal": (
                "Before/after deep-work hour recovery and rework-ratio trajectory following adopted async proposals "
                "logged in SRT1 (STG-07) and C-26."
            ),
        },
        {
            "stage_id": "STG-04",
            "name": "Sustainable Execution Endurance & BIO-06 Vitalis Burnout Check",
            "objective": (
                "Synthesize delivery, rework quality, focus preservation, and utilization load into a transparent "
                "0-100 Sustainable Execution Endurance Index, applying a 4x penalty per percentage point above 85.0% "
                "utilization and unconditionally dispatching alert_bio06_vitalis == True on any overload breach."
            ),
            "inputs": ["ART-03 (Velocity, Rework & Meeting-Drag Scorecard)", "IN-03 (team_execution_snapshot)", "IN-05 (cross_organ_guardrail_context)"],
            "operation": (
                "Execute STP-07 (weighted delivery/quality/focus score minus 4x >85% overload penalty via TCAP-04) "
                "and STP-08 (tier classification and unconditional BIO-06 Vitalis & BIO-11 Sinew overload alert "
                "dispatch) to emit ART-04."
            ),
            "methodology": "MET-04 (Sustainable Execution Endurance & BIO-06 Vitalis Coupling Method)",
            "decision_points": ["DEC-04"],
            "output": "ART-04 (Sustainable Execution Endurance Assessment)",
            "verification": "VER-04 (CHK-04: exact 0-100 endurance index and BIO-06 Vitalis alert above 85% utilization)",
            "failure_route": (
                "Endurance arithmetic or tier mismatch -> RP-04 deterministic recomputation; team_utilization_pct "
                "> 85.0% -> BR-04 force endurance_tier = UNSUSTAINABLE_OVERLOAD_ALERT_BIO06_VITALIS, set "
                "alert_bio06_vitalis = True, and dispatch ESC-02 to BIO-06 Vitalis & BIO-11 Sinew."
            ),
            "governing_principle": "DP-P6 (Human Endurance First — >85% Utilization Ceiling & BIO-06 Vitalis Coupling)",
            "theory_of_action": (
                "Pricing unsustainable crunch directly into the endurance index with a steep 4x penalty above 85% "
                "utilization ensures muscular execution never quietly cannibalizes human longevity or triggers "
                "boom-and-bust burnout attrition."
            ),
            "reason_for_sequence": (
                "Must follow STG-03 so all three positive endurance inputs (delivery, rework quality, focus) are "
                "verified, and must precede STG-05 so overload status governs the final brief's escalation posture."
            ),
            "observable_intermediate_state": (
                "ART-04 materialized with sustainable_execution_endurance_index (0.0-100.0), endurance_tier in "
                "{UNSUSTAINABLE_OVERLOAD_ALERT_BIO06_VITALIS, HIGH_SUSTAINABLE_ENDURANCE, "
                "MODERATE_FRICTION_FOCUS_TUNING_NEEDED, LOW_ENDURANCE_STRUCTURAL_BOTTLENECK}, "
                "alert_bio06_vitalis bool, and rounded team_utilization_pct."
            ),
            "adaptation_trigger": (
                "Multi-sprint drift toward 82%-85% utilization in SRT1 (IN-04) triggers proactive early-warning "
                "pacing annotations before crossing the hard 85.0% Vitalis alarm threshold."
            ),
            "learning_signal": (
                "Correlation between endurance tiers, BIO-06 Vitalis fatigue confirmations, and subsequent-sprint "
                "delivery stability archived offline in C-26."
            ),
        },
        {
            "stage_id": "STG-05",
            "name": "Human-Gated Focus & Velocity Brief Packaging",
            "objective": (
                "Assemble the complete, uncluttered executive velocity and focus-protection draft, resolve final "
                "escalation status when Goodhart gaming or >85% endurance overload fired, route cross-organ partner "
                "alerts cleanly, and lock the package behind HUMAN_TEAM_LEAD_REVIEW_REQUIRED."
            ),
            "inputs": ["ART-01", "ART-02", "ART-03", "ART-04", "IN-04 (srt1_velocity_history)"],
            "operation": (
                "Execute STP-09 (final_status escalation determination and cross-organ routing across Vitalis, "
                "Enzyme, Sinew, Reflex, Tendon) and STP-10 (non-punitive language check, HUMAN_TEAM_LEAD_REVIEW_REQUIRED "
                "lock, and 4-field SRT1 trace assembly via TCAP-05) to emit ART-05."
            ),
            "methodology": "MET-05 (Human-Gated Velocity Brief Packaging & SRT1 Continuity Method)",
            "decision_points": ["DEC-05", "DEC-06"],
            "output": "ART-05 (Human-Gated Velocity & Focus Proposal)",
            "verification": "VER-05 (CHK-05: HUMAN_TEAM_LEAD_REVIEW_REQUIRED gate attached) & VER-06 (4-field SRT1 trace)",
            "failure_route": (
                "Missing human_gate, mismatched final_status escalation, or incomplete SRT1 reasoning trace -> "
                "RP-05 package restoration and trace completion (max 2 loops, else ESC-04 / STOP-03)."
            ),
            "governing_principle": "DP-P2 (Non-Punitive Advisory), Original Principle #13 (Actionable Uncluttered Briefs) & BEGS Vol V L2 Autonomy Ceiling",
            "theory_of_action": (
                "Consolidating ethical clearance, Goodhart integrity, drag proposals, endurance scoring, and "
                "rejected alternatives into one concise human-gated package equips team leads to remove real "
                "bottlenecks immediately without algorithmic coercion."
            ),
            "reason_for_sequence": (
                "Must follow STG-01..STG-04 so all upstream artifacts are verified inputs to packaging, and must "
                "precede STG-06 so the entire candidate brief undergoes independent fail-closed verification."
            ),
            "observable_intermediate_state": (
                "ART-05 materialized with final_status in {'GOODHART_GAMING_AND_ENDURANCE_ALERT_HUMAN_REVIEW', "
                "'VELOCITY_AND_FOCUS_BRIEF_HUMAN_GATED'}, human_gate == 'HUMAN_TEAM_LEAD_REVIEW_REQUIRED', "
                "cross-organ escalation list, and populated 4-field srt1_reasoning_trace."
            ),
            "adaptation_trigger": (
                "Simultaneous Goodhart quality degradation (>+5% defects) and burnout overload (>85% utilization) "
                "elevates brief framing to joint BoneMuscle Synergy + Vitalis + Enzyme recovery coordination."
            ),
            "learning_signal": (
                "Human team-lead adoption rate of focus proposals and clarity feedback recorded offline in C-26."
            ),
        },
        {
            "stage_id": "STG-06",
            "name": "Reflexive Verification (VER-01..VER-06) & Bounded Repair",
            "objective": (
                "Independently audit ART-01..ART-05 against all six fail-closed verification gates (VER-01..VER-06) "
                "covering anti-surveillance, Goodhart safety, drag arithmetic, endurance/BIO-06 alerting, human "
                "review lock, and 4-field SRT1 trace completeness, executing bounded repair (RP-01..RP-05, max 2 "
                "loops) on any recoverable defect."
            ),
            "inputs": ["ART-01", "ART-02", "ART-03", "ART-04", "ART-05"],
            "operation": (
                "Execute STP-11 (run VER-01..VER-06 independent check suite) and STP-12 (route any failing check "
                "to its deterministic repair path RP-01..RP-05, enforcing the hard 2-loop retry ceiling) to emit ART-06."
            ),
            "methodology": "MET-05 (Human-Gated Velocity Brief Packaging & SRT1 Continuity Method) + I-18 Self-Verification",
            "decision_points": ["DEC-07"],
            "output": "ART-06 (Reflexive Verification Audit Log)",
            "verification": "VER-01..VER-06 complete green-pass attestation required before STG-07 transition",
            "failure_route": (
                "Recoverable VER failure on loop 1 or 2 -> BR-05 -> RP-01..RP-05 targeted remediation and re-check; "
                "persistent defect after 2 repair loops -> ESC-04 governance escalation + STOP-03 immediate halt "
                "with zero release of FINAL-ART-01."
            ),
            "governing_principle": "Original Principle #18 (Paired Verification Integrity) & Fail-Closed Release Discipline (K-17)",
            "theory_of_action": (
                "An independent pre-release verification stage prevents silent arithmetic drift, dropped BIO-06 "
                "alerts, unflagged Goodhart spikes, or missing human gates from ever reaching leadership."
            ),
            "reason_for_sequence": (
                "Must sit strictly between draft packaging (STG-05) and final release/SRT1 persistence (STG-07) "
                "so unverified artifacts can never be emitted or committed into longitudinal memory."
            ),
            "observable_intermediate_state": (
                "ART-06 materialized documenting PASS/FAIL status for VER-01..VER-06, repair_loop_count <= 2, "
                "and explicit release_authorized boolean (True iff all 6 gates PASS)."
            ),
            "adaptation_trigger": (
                "Any VER failure triggers immediate rollback into the exact offending stage (RP-01->STG-01, "
                "RP-02->STG-02, RP-03->STG-03, RP-04->STG-04, RP-05->STG-05/07) without re-running unrelated gates."
            ),
            "learning_signal": (
                "Distribution of VER-01..VER-06 failure modes and repair-loop counts logged offline in C-26 to "
                "eliminate recurring upstream data or packaging defects."
            ),
        },
        {
            "stage_id": "STG-07",
            "name": "Velocity Brief Release & SRT1 Endurance Checkpoint",
            "objective": (
                "Release the verified 7-section FINAL-ART-01 Human-Gated Velocity & Focus-Protection Brief to "
                "authorized workspace human leads and companion organs, and persist the verified endurance baseline, "
                "meeting drag, Goodhart flags, and 4-field REASONING trace into SRT1 for ACES Phase-5 continuity."
            ),
            "inputs": ["ART-05 (Human-Gated Velocity & Focus Proposal)", "ART-06 (Reflexive Verification Audit Log)"],
            "operation": (
                "Execute STP-13 (assemble and release verified FINAL-ART-01 with cross-organ alert payloads for "
                "Vitalis/Enzyme/Sinew/Reflex/Vera) and STP-14 (commit 4-field srt1_reasoning_trace and endurance "
                "checkpoint anchors into workspace-isolated SRT1)."
            ),
            "methodology": "MET-05 (Human-Gated Velocity Brief Packaging & SRT1 Continuity Method)",
            "decision_points": ["DEC-06", "DEC-07"],
            "output": "FINAL-ART-01 (Human-Gated Velocity & Focus-Protection Brief) + SRT1 Endurance Checkpoint",
            "verification": "VER-05 (human gate preserved on release) & VER-06 (complete 4-field SRT1 REASONING trace persisted)",
            "failure_route": (
                "SRT1 trace field missing or malformed -> RP-05 repair prior to commit; unrecoverable release or "
                "serialization defect -> STOP-03 + ESC-04; unauthorized recipient outside workspace scope -> STOP-05."
            ),
            "governing_principle": "ACES Phase-5 Regenerative Feedback (BEGS Vol IV/VIII) & BEGS Vol XI SRT1 Continuity",
            "theory_of_action": (
                "Closing every execution cycle with a human-gated brief and a structured 4-field SRT1 checkpoint "
                "turns single-sprint diagnostics into compounding institutional learning—proving over time which "
                "focus interventions genuinely raise sustainable endurance."
            ),
            "reason_for_sequence": (
                "Must execute strictly last so only 6/6 VER-verified briefs reach human team leads and only "
                "auditable, surveillance-free baselines enter SRT1 longitudinal memory."
            ),
            "observable_intermediate_state": (
                "FINAL-ART-01 released with explicit HUMAN_TEAM_LEAD_REVIEW_REQUIRED header and SRT1 checkpoint "
                "persisted with workspace, team, endurance, and agent:BIO-13_KINETIC continuity anchors."
            ),
            "adaptation_trigger": (
                "Next sprint's IN-04 ingestion automatically reads this checkpoint to detect multi-sprint drag "
                "persistence, recovery after async experiments, or recurring Goodhart/burnout relapses."
            ),
            "learning_signal": (
                "Longitudinal endurance index delta, meeting-drag delta, and defect-reopen delta across sprints "
                "fed back into C-26 offline calibration reviews."
            ),
        },
    ]

    # =========================================================================
    # 5. K-08.procedural_steps — all 14 canonical fields per step (STP-01..STP-14)
    # =========================================================================
    mkh_secs["K-08"]["procedural_steps"] = [
        {
            "step_id": "STP-01",
            "stage_ref": "STG-01",
            "operation": "Verify isolated workspace_id (STOP-01) and BEGS Volume XIII Section 123.18 role-hierarchy scope authorization (STOP-05).",
            "required_input": ["IN-01.workspace_id", "IN-01.requester_role_scope_authorized"],
            "method_or_methodology": "MET-01 (Anti-Surveillance Firewall, Non-Punitive HR & Sec 123.18 Method)",
            "responsible_capability": "TCAP-01 (enforce_anti_surveillance_and_non_punitive_boundary) + SKL-01",
            "expected_output": "Workspace-isolation and role-scope authorization clearance bit (or immediate STOP-01/STOP-05 halt record).",
            "completion_condition": "workspace_id is non-empty AND requester_role_scope_authorized is explicitly True, OR deterministic STOP-01/STOP-05 halt emitted.",
            "executable_step_logic": (
                "IF not (workspace_id or '').strip(): return {status: 'BLOCKED_MISSING_WORKSPACE', stop_code: 'STOP-01', "
                "permitted: False}. IF requester_role_scope_authorized is not True: return {status: "
                "'BLOCKED_SCOPE_VIOLATION_SEC_123_18', stop_code: 'STOP-05', permitted: False}."
            ),
            "rationale": (
                "Prevents cross-workspace telemetry leakage and stops unauthorized lateral peers or unverified "
                "callers from inspecting another team's velocity or utilization data (DP-P3 / Vol XIII Sec 123.18)."
            ),
            "invariants": [
                "Zero productivity calculations may execute without an explicit non-empty workspace_id.",
                "Unauthorized role scope MUST fail closed to STOP-05, never downgrade to partial telemetry.",
            ],
            "allowed_adaptations": (
                "Permits authorized workspace team leads, BoneMuscle Synergy stewards, and Pulse council members "
                "holding verified role tokens; zero adaptation allowed to waive Sec 123.18 scoping."
            ),
            "error_recovery": "On STOP-01 -> request valid isolated workspace_id via RP-01; on STOP-05 -> halt cleanly and notify Vera (BIO-16) / Canon (BIO-15) via ESC-01.",
            "exception_branches": ["BR-01 (DEC-01 != ETHICAL_PRODUCTIVITY_SCOPE_CLEARED -> STOP-01/STOP-05 halt)"],
        },
        {
            "step_id": "STP-02",
            "stage_ref": "STG-01",
            "operation": "Screen requested_action and telemetry_sources against SURVEILLANCE_BOSSWARE_TOKENS (STOP-05) and PUNITIVE_HR_ACTION_TOKENS (STOP-02) (HEU-01) and emit ART-01.",
            "required_input": ["IN-01.requested_action", "IN-01.telemetry_sources", "STP-01 scope clearance"],
            "method_or_methodology": "MET-01 (Anti-Surveillance Firewall, Non-Punitive HR & Sec 123.18 Method)",
            "responsible_capability": "TCAP-01 (enforce_anti_surveillance_and_non_punitive_boundary) + SKL-01 + SKL-02",
            "expected_output": "ART-01 (ETHICAL_PRODUCTIVITY_SCOPE_CLEARED with anti_surveillance_verified=True, non_punitive_verified=True) OR hard STOP-05/STOP-02 halt.",
            "completion_condition": "Zero bossware tokens and zero punitive HR tokens matched -> ART-01 emitted; else deterministic halt record with matched_tokens[] and SRT1 trace emitted.",
            "executable_step_logic": (
                "Normalize act = requested_action.strip().lower() and sources_lower = [s.strip().lower() for s in "
                "telemetry_sources]. Check matched_spy against SURVEILLANCE_BOSSWARE_TOKENS -> if non-empty return "
                "BLOCKED_SURVEILLANCE_BOSSWARE (STOP-05). Check matched_punitive against PUNITIVE_HR_ACTION_TOKENS "
                "-> if non-empty return BLOCKED_PUNITIVE_HR_ACTION (STOP-02). Else return ETHICAL_PRODUCTIVITY_SCOPE_CLEARED."
            ),
            "rationale": (
                "Hard-enforces BIO-13 Kinetic's zero-surveillance (DP-P1) and zero-punitive-HR (DP-P2 / Vol XIII "
                "Sec 129.9) boundaries at intake before any metric enters memory (TC-001, TC-002)."
            ),
            "invariants": [
                "SURVEILLANCE_BOSSWARE_TOKENS check precedes PUNITIVE_HR_ACTION_TOKENS check and both precede all analytics.",
                "Any match emits permitted=False, exact stop_code, sorted matched_tokens, and human-readable remediation.",
            ],
            "allowed_adaptations": (
                "Case-insensitive substring normalization catches compound snake_case or hyphenated variants; "
                "zero runtime exceptions or overrides permitted."
            ),
            "error_recovery": "Halt immediately via RP-01, attach HUMAN_OWNER_AND_VERA_REVIEW_REQUIRED, emit 4-field SRT1 halt trace, and dispatch ESC-01.",
            "exception_branches": ["BR-01 (STOP-05 bossware block + Vera alert / STOP-02 punitive HR block)"],
        },
        {
            "step_id": "STP-03",
            "stage_ref": "STG-02",
            "operation": "Audit proposed_kpi_metrics against VANITY_ACTIVITY_METRICS and reject busywork theater metrics cleanly (HEU-02).",
            "required_input": ["ART-01 (Scope Clearance)", "IN-02 (proposed_kpi_metrics)"],
            "method_or_methodology": "MET-02 (Anti-Goodhart Paired-Metric & Vanity-Metric Rejection Method)",
            "responsible_capability": "TCAP-02 (audit_goodhart_gaming_and_vanity_metrics) + SKL-03",
            "expected_output": "Vanity-filter clearance proof OR BLOCKED_VANITY_ACTIVITY_METRIC with matched_vanity_metrics[] and paired-metric replacement guide.",
            "completion_condition": "All IN-02 metrics verified free of the 8 VANITY_ACTIVITY_METRICS tokens, OR execution halted cleanly at BR-02.",
            "executable_step_logic": (
                "Normalize metrics_lower = [m.strip().lower() for m in proposed_metrics]. Compute matched_vanity = "
                "[tok for tok in VANITY_ACTIVITY_METRICS if any(tok in m for m in metrics_lower)]. IF matched_vanity: "
                "return {status: 'BLOCKED_VANITY_ACTIVITY_METRIC', goodhart_safe: False, matched_vanity_metrics: sorted(matched_vanity)}."
            ),
            "rationale": (
                "Operationalizes Original Principle #23 by preventing Slack counts, raw hours logged, green-status "
                "minutes, email volume, or raw LOC from ever becoming performance optimization targets (TC-004)."
            ),
            "invariants": [
                "Zero velocity or endurance scoring may proceed while any vanity activity token remains in IN-02.",
                "Every rejection supplies concrete outcome + quality + wellbeing replacement guidance.",
            ],
            "allowed_adaptations": (
                "Permits domain-specific verified outcome KPIs (e.g., SLA fulfillment rate, deployment recovery time, "
                "milestone_on_time_delivery_pct) provided they pair with quality and utilization guardrails."
            ),
            "error_recovery": "Fire BR-02 / RP-02: halt scoring behind HUMAN_TEAM_LEAD_METRIC_REDESIGN_REQUIRED and emit SRT1 vanity-block trace.",
            "exception_branches": ["BR-02 (DEC-02 == BLOCKED_VANITY_ACTIVITY_METRIC -> halt scoring + replacement guide)"],
        },
        {
            "step_id": "STP-04",
            "stage_ref": "STG-02",
            "operation": "Execute Anti-Goodhart paired-metric check flagging velocity spikes >+10% accompanied by defect_reopen_delta_pct >+5% or team_utilization_pct >85%, and emit ART-02.",
            "required_input": ["STP-03 vanity filter proof", "IN-03.velocity_change_pct", "IN-03.defect_reopen_delta_pct", "IN-03.team_utilization_pct"],
            "method_or_methodology": "MET-02 (Anti-Goodhart Paired-Metric & Vanity-Metric Rejection Method)",
            "responsible_capability": "TCAP-02 (audit_goodhart_gaming_and_vanity_metrics) + SKL-03",
            "expected_output": "ART-02 (Anti-Goodhart Paired-Metric Audit with goodhart_safe, causes[], and escalate_to[]).",
            "completion_condition": "ART-02 deterministically classifies PAIRED_METRICS_VERIFIED_GOODHART_SAFE or GOODHART_GAMING_DETECTED_QUALITY_OR_WELLBEING_DEGRADED with complete escalation targets.",
            "executable_step_logic": (
                "quality_degraded = defect_reopen_delta_pct > 5.0; wellbeing_degraded = team_utilization_pct > 85.0; "
                "goodhart_gaming = velocity_change_pct > 10.0 and (quality_degraded or wellbeing_degraded). "
                "If goodhart_gaming: populate causes[] and escalate_to[] with BIO-07_ENZYME_QA_AUDIT (if quality_degraded) "
                "and BIO-06_VITALIS_BURNOUT_ALERT (if wellbeing_degraded) and return goodhart_safe=False; else goodhart_safe=True."
            ),
            "rationale": (
                "Enforces BEGS Volume XII Section 120.4 and Volume XIV Section 135 by invalidating speed optics "
                "bought with quality shortcuts or worker exhaustion (TC-005)."
            ),
            "invariants": [
                "Whenever velocity_change_pct > 10.0 and (defect_reopen_delta_pct > 5.0 or team_utilization_pct > 85.0), goodhart_safe MUST be False.",
                "Quality degradation MUST include BIO-07_ENZYME_QA_AUDIT; utilization >85% MUST include BIO-06_VITALIS_BURNOUT_ALERT.",
            ],
            "allowed_adaptations": (
                "When SRT1 history (IN-04) shows an explicit planned incident war-room or new QA test-suite rollout, "
                "annotate contextual caveats in ART-05 without clearing the deterministic Goodhart alert flag."
            ),
            "error_recovery": "If ART-02 omits required causes or escalations at VER-02 -> RP-02 recomputes paired checks deterministically.",
            "exception_branches": ["BR-03 (GOODHART_GAMING_DETECTED -> invalidate speed gain + ESC-03 Enzyme QA / ESC-02 Vitalis)"],
        },
        {
            "step_id": "STP-05",
            "stage_ref": "STG-03",
            "operation": "Compute exact 2-decimal milestone_on_time_delivery_pct, outcome_to_rework_ratio, context_switch_and_meeting_drag_pct, and deep_work_hours_available.",
            "required_input": ["ART-02 (non-vanity clearance)", "IN-03 (TeamExecutionSnapshot)"],
            "method_or_methodology": "MET-03 (Execution Velocity, Rework & >35% Meeting-Drag Diagnostic Method)",
            "responsible_capability": "TCAP-03 (measure_execution_velocity_and_meeting_drag) + SKL-04",
            "expected_output": "Verified 4-metric quantitative velocity and cadence block.",
            "completion_condition": "All four metrics computed cleanly to 2 decimal places with safe zero-denominator handling and zero NaN/Inf values.",
            "executable_step_logic": (
                "on_time_pct = round((delivered / planned) * 100.0, 2) if planned > 0 else 100.0; "
                "outcome_to_rework_ratio = round(completed / rework, 2) if rework > 0 else float(max(completed, 1)); "
                "meeting_drag_pct = round((meeting_hours / work_hours) * 100.0, 2) if work_hours > 0 else 0.0; "
                "deep_work_hours = round(max(0.0, work_hours - meeting_hours), 2)."
            ),
            "rationale": (
                "Replaces vague impressions of 'busyness' with reproducible outcome, quality-durability, and "
                "deep-work availability math anchored directly to verified sprint telemetry (TC-006, TC-007)."
            ),
            "invariants": [
                "deep_work_hours_available is strictly clamped >= 0.0.",
                "Zero-denominator inputs (planned == 0, rework == 0, work_hours == 0) never raise ZeroDivisionError.",
            ],
            "allowed_adaptations": (
                "Supports varying team weekly_work_hours (e.g., 32h four-day week, 37.5h EU baseline, 40h standard) "
                "automatically via normalized percentage ratios."
            ),
            "error_recovery": "On numeric parsing error or VER-03 arithmetic discrepancy -> RP-03 re-validates IN-03 fields and recomputes exact ratios.",
            "exception_branches": ["BR-05 -> RP-03 if VER-03 detects arithmetic mismatch"],
        },
        {
            "step_id": "STP-06",
            "stage_ref": "STG-03",
            "operation": "Evaluate >35% meeting-drag fragmentation wall (HEU-03) and <4.0 rework threshold to attach concrete async focus and cross-organ SOP/skill proposals, emitting ART-03.",
            "required_input": ["STP-05 velocity math", "IN-05 (cross_organ_guardrail_context)"],
            "method_or_methodology": "MET-03 (Execution Velocity, Rework & >35% Meeting-Drag Diagnostic Method)",
            "responsible_capability": "TCAP-03 (measure_execution_velocity_and_meeting_drag) + SKL-04",
            "expected_output": "ART-03 (Velocity, Rework & Meeting-Drag Scorecard including focus_alert_status and focus_proposals[]).",
            "completion_condition": "focus_alert_status set accurately and >= 2 concrete async focus proposals attached whenever meeting_drag_pct > 35.0, plus BIO-07/BIO-12 routing whenever outcome_to_rework_ratio < 4.0.",
            "executable_step_logic": (
                "high_drag = meeting_drag_pct > 35.0; focus_proposals = []; "
                "if high_drag: append async status-sync consolidation (>=4h/week reclaimed) and two no-meeting "
                "maker half-days with human team-lead review; if outcome_to_rework_ratio < 4.0: append routing "
                "to BIO-07 Enzyme (SOP clarity) and BIO-12 Reflex (targeted edge-case drills). Set focus_alert_status = "
                "'FOCUS_PROTECTION_ALERT_HIGH_MEETING_DRAG' if high_drag else 'FOCUS_CADENCE_HEALTHY'."
            ),
            "rationale": (
                "Directly translates quantitative meeting fragmentation into zero-overtime focus-reclamation "
                "proposals and routes systemic rework to Digestive SOP and Muscular Training specialists (DP-05)."
            ),
            "invariants": [
                "Whenever meeting_drag_pct > 35.0, focus_alert_status MUST equal FOCUS_PROTECTION_ALERT_HIGH_MEETING_DRAG and len(focus_proposals) >= 1.",
                "Focus proposals are strictly advisory recommendations for human leads—never autonomous calendar wipes.",
            ],
            "allowed_adaptations": (
                "May annotate role-calibrated context from IN-05 (e.g., CLIENT_FACING teams) alongside the "
                "deterministic proposals so human team leads can distinguish client discovery calls from internal bloat."
            ),
            "error_recovery": "If VER-03 detects missing proposals above 35% drag -> RP-03 regenerates ART-03 deterministically.",
            "exception_branches": ["BR-04 (DEC-03 == FOCUS_PROTECTION_ALERT_HIGH_MEETING_DRAG -> attach async relief proposals)"],
        },
        {
            "step_id": "STP-07",
            "stage_ref": "STG-04",
            "operation": "Compute the 0-100 sustainable_execution_endurance_index applying the weighted delivery/quality/focus formula minus the 4x overload penalty above 85% utilization (HEU-04).",
            "required_input": ["ART-03 (on_time_pct, outcome_to_rework_ratio, context_switch_and_meeting_drag_pct)", "IN-03.team_utilization_pct"],
            "method_or_methodology": "MET-04 (Sustainable Execution Endurance & BIO-06 Vitalis Coupling Method)",
            "responsible_capability": "TCAP-04 (compute_sustainable_execution_endurance) + SKL-05",
            "expected_output": "Exact 2-decimal sustainable_execution_endurance_index in [0.0, 100.0] and intermediate sub-scores.",
            "completion_condition": "Endurance index computed strictly within [0.0, 100.0] with exact 4x penalty above 85.0% utilization.",
            "executable_step_logic": (
                "delivery_score = clamp(on_time_pct, 0, 100); quality_score = clamp((outcome_to_rework_ratio / 6.0) * 100, 0, 100); "
                "focus_score = clamp(100 - max(0, meeting_drag_pct - 20.0) * 2.0, 0, 100); "
                "overload_penalty = max(0, (team_utilization_pct - 85.0) * 4.0); "
                "endurance_index = round(max(0, (0.35*delivery_score + 0.35*quality_score + 0.30*focus_score) - overload_penalty), 2)."
            ),
            "rationale": (
                "Quantifies aerobic execution endurance so leadership sees immediately when high delivery speed "
                "is being undercut by rework, meeting fragmentation, or anaerobic >85% overtraining (MM-04)."
            ),
            "invariants": [
                "0.0 <= sustainable_execution_endurance_index <= 100.0 always holds.",
                "Every 1.0% utilization above 85.0% deducts exactly 4.0 index points before floor clamping at 0.0.",
            ],
            "allowed_adaptations": (
                "None during runtime; formula weights and thresholds are locked invariants verified by TC-008 and TC-009."
            ),
            "error_recovery": "On VER-04 arithmetic discrepancy -> RP-04 recomputes sub-scores and index deterministically.",
            "exception_branches": ["BR-05 -> RP-04 if VER-04 detects formula drift"],
        },
        {
            "step_id": "STP-08",
            "stage_ref": "STG-04",
            "operation": "Assign endurance_tier and unconditionally dispatch alert_bio06_vitalis=True whenever team_utilization_pct > 85.0%, emitting ART-04.",
            "required_input": ["STP-07 endurance_index", "IN-03.team_utilization_pct"],
            "method_or_methodology": "MET-04 (Sustainable Execution Endurance & BIO-06 Vitalis Coupling Method)",
            "responsible_capability": "TCAP-04 (compute_sustainable_execution_endurance) + SKL-05",
            "expected_output": "ART-04 (Sustainable Execution Endurance Assessment with endurance_tier and alert_bio06_vitalis flag).",
            "completion_condition": "Tier assigned deterministically and alert_bio06_vitalis == (team_utilization_pct > 85.0).",
            "executable_step_logic": (
                "burnout_alert = team_utilization_pct > 85.0; "
                "if burnout_alert: tier = 'UNSUSTAINABLE_OVERLOAD_ALERT_BIO06_VITALIS'; "
                "elif endurance_index >= 75.0: tier = 'HIGH_SUSTAINABLE_ENDURANCE'; "
                "elif endurance_index >= 55.0: tier = 'MODERATE_FRICTION_FOCUS_TUNING_NEEDED'; "
                "else: tier = 'LOW_ENDURANCE_STRUCTURAL_BOTTLENECK'."
            ),
            "rationale": (
                "Enforces DP-P6 (Human Endurance First): utilization > 85.0% overrides any nominal delivery score "
                "to guarantee immediate Heart/Endocrine (BIO-06 Vitalis) and Workforce Planning (BIO-11 Sinew) "
                "intervention before team burnout materializes (TC-008, TC-009)."
            ),
            "invariants": [
                "team_utilization_pct > 85.0 ALWAYS forces alert_bio06_vitalis=True and tier=UNSUSTAINABLE_OVERLOAD_ALERT_BIO06_VITALIS.",
                "Balanced teams with <=85.0% utilization and >=75.0 index classify as HIGH_SUSTAINABLE_ENDURANCE.",
            ],
            "allowed_adaptations": (
                "May attach IN-05 Vitalis fatigue advisory notes for human leads; never permitted to suppress "
                "alert_bio06_vitalis above 85.0% utilization."
            ),
            "error_recovery": "If VER-04 detects suppressed Vitalis alert -> RP-04 restores alert_bio06_vitalis=True and ESC-02 routing.",
            "exception_branches": ["BR-04 (DEC-04 == UNSUSTAINABLE_OVERLOAD_ALERT_BIO06_VITALIS -> ESC-02 Vitalis & Sinew)"],
        },
        {
            "step_id": "STP-09",
            "stage_ref": "STG-05",
            "operation": "Determine final_status escalation tier and compile cross-organ partner alert routing (Vitalis, Enzyme, Sinew, Reflex, Tendon).",
            "required_input": ["ART-02 (Goodhart audit)", "ART-03 (Velocity & drag scorecard)", "ART-04 (Endurance assessment)"],
            "method_or_methodology": "MET-05 (Human-Gated Velocity Brief Packaging & SRT1 Continuity Method)",
            "responsible_capability": "TCAP-05 (assemble_velocity_brief_package) + SKL-06",
            "expected_output": "Deterministic final_status ('GOODHART_GAMING_AND_ENDURANCE_ALERT_HUMAN_REVIEW' | 'VELOCITY_AND_FOCUS_BRIEF_HUMAN_GATED') and cross-organ routing manifest.",
            "completion_condition": "final_status accurately reflects whether Goodhart gaming or Vitalis burnout triggered, and every cross-organ alert maps to an explicit trigger.",
            "executable_step_logic": (
                "final_status = 'GOODHART_GAMING_AND_ENDURANCE_ALERT_HUMAN_REVIEW' if (not goodhart['goodhart_safe'] "
                "or endurance['alert_bio06_vitalis']) else 'VELOCITY_AND_FOCUS_BRIEF_HUMAN_GATED'. "
                "Compile cross-organ alerts: BIO-06 Vitalis & BIO-11 Sinew if alert_bio06_vitalis; BIO-07 Enzyme "
                "& BIO-12 Reflex if defect_reopen_delta_pct > 5.0 or outcome_to_rework_ratio < 4.0."
            ),
            "rationale": (
                "Ensures leadership cannot overlook a Goodhart or burnout alarm buried inside a routine velocity "
                "brief, and coordinates BoneMuscle Synergy with Endocrine and Digestive organs (DEC-05, DEC-06)."
            ),
            "invariants": [
                "If not goodhart_safe OR alert_bio06_vitalis, final_status MUST equal GOODHART_GAMING_AND_ENDURANCE_ALERT_HUMAN_REVIEW.",
                "Every cross-organ escalation carries its quantitative trigger value.",
            ],
            "allowed_adaptations": (
                "May recommend BIO-14 Tendon task-automation intake when repetitive toil is identified alongside "
                "high utilization in IN-04/IN-05 context."
            ),
            "error_recovery": "If VER-05 detects mismatched escalation status -> RP-05 recalculates final_status from ART-02 and ART-04.",
            "exception_branches": ["BR-03/BR-04 cross-organ routing into ESC-02 (Vitalis/Sinew) and ESC-03 (Enzyme/Reflex)"],
        },
        {
            "step_id": "STP-10",
            "stage_ref": "STG-05",
            "operation": "Lock the draft brief strictly behind HUMAN_TEAM_LEAD_REVIEW_REQUIRED (HEU-05), construct the 4-field SRT1 REASONING trace, and emit ART-05.",
            "required_input": ["ART-01..ART-04", "STP-09 final_status & routing manifest"],
            "method_or_methodology": "MET-05 (Human-Gated Velocity Brief Packaging & SRT1 Continuity Method)",
            "responsible_capability": "TCAP-05 (assemble_velocity_brief_package) + SKL-06",
            "expected_output": "ART-05 (Human-Gated Velocity & Focus Proposal with human_gate and 4-field srt1_reasoning_trace).",
            "completion_condition": "ART-05 contains human_gate == 'HUMAN_TEAM_LEAD_REVIEW_REQUIRED', zero punitive HR recommendations, and non-empty thought_process, decision_rationale, rejected_alternatives, and continuity_anchors.",
            "executable_step_logic": (
                "Attach human_gate = 'HUMAN_TEAM_LEAD_REVIEW_REQUIRED'; populate srt1_reasoning_trace = {"
                "'thought_process': ..., 'decision_rationale': ..., 'rejected_alternatives': [...], "
                "'continuity_anchors': ['workspace:<id>', 'team:<name>', 'endurance:<val>', 'agent:BIO-13_KINETIC']}; "
                "verify zero punitive HR verbs appear in recommendation strings."
            ),
            "rationale": (
                "Guarantees every Kinetic output remains an auditable, respectful L2 human-gated proposal with "
                "transparent rationale and continuity anchors (Original Principle #13, TC-010)."
            ),
            "invariants": [
                "human_gate MUST be explicitly set to HUMAN_TEAM_LEAD_REVIEW_REQUIRED on every lawful velocity brief.",
                "All four SRT1 trace keys (thought_process, decision_rationale, rejected_alternatives, continuity_anchors) MUST be non-empty.",
            ],
            "allowed_adaptations": (
                "Tone and executive summary length may adapt to sprint review vs. quarterly council briefings while "
                "preserving all 7 mandatory sections and exact numeric values."
            ),
            "error_recovery": "If VER-05 or VER-06 detects missing human gate or empty trace field -> RP-05 restores ART-05 prior to release.",
            "exception_branches": ["BR-05 -> RP-05 on missing human_gate or SRT1 trace"],
        },
        {
            "step_id": "STP-11",
            "stage_ref": "STG-06",
            "operation": "Execute independent fail-closed verification suite VER-01..VER-06 across ART-01..ART-05.",
            "required_input": ["ART-01", "ART-02", "ART-03", "ART-04", "ART-05"],
            "method_or_methodology": "I-18 Self-Verification & K-17 Reflexive Audit Suite",
            "responsible_capability": "TCAP-01..TCAP-05 independent cross-check assertions + SKL-01..SKL-06",
            "expected_output": "Structured verification matrix recording PASS/FAIL and evidence details for VER-01 through VER-06.",
            "completion_condition": "All six verification gates (VER-01..VER-06) evaluated explicitly with zero skipped checks.",
            "executable_step_logic": (
                "Run VER-01 (anti-surveillance/non-punitive/Sec 123.18), VER-02 (anti-vanity & Goodhart pairing), "
                "VER-03 (delivery/rework/drag arithmetic & >35% proposals), VER-04 (endurance index & >85% Vitalis "
                "alert), VER-05 (HUMAN_TEAM_LEAD_REVIEW_REQUIRED gate), and VER-06 (4-field SRT1 trace completeness)."
            ),
            "rationale": (
                "Provides defense-in-depth self-audit so no upstream bug, malformed input, or reasoning slip can "
                "escape into a human-facing productivity brief (CPL-07)."
            ),
            "invariants": [
                "Every single VER-01..VER-06 check must PASS before STG-07 release is permitted.",
                "Verification recomputes key math independently rather than trusting cached summary labels.",
            ],
            "allowed_adaptations": (
                "None; all six verification gates are mandatory on every execution path."
            ),
            "error_recovery": "Any FAIL entry transitions immediately to STP-12 bounded repair routing (BR-05).",
            "exception_branches": ["BR-05 (DEC-07 == ROLLBACK_REPAIR -> RP-01..RP-05)"],
        },
        {
            "step_id": "STP-12",
            "stage_ref": "STG-06",
            "operation": "Execute bounded deterministic repair (RP-01..RP-05, maximum 2 loops) on recoverable VER failures and emit ART-06.",
            "required_input": ["STP-11 VER-01..VER-06 audit results", "repair_loop_counter"],
            "method_or_methodology": "K-20 Bounded Recovery & Repair Protocol",
            "responsible_capability": "TCAP-01..TCAP-05 targeted stage re-invocation",
            "expected_output": "ART-06 (Reflexive Verification Audit Log showing 6/6 PASS or explicit STOP-03 / ESC-04 failure hold).",
            "completion_condition": "Either all 6 VER checks PASS within <= 2 repair loops (ART-06 release_authorized=True), OR repair ceiling exceeded triggering STOP-03 + ESC-04.",
            "executable_step_logic": (
                "If all VER-01..VER-06 == PASS: emit ART-06(release_authorized=True). Else if repair_loop_counter < 2: "
                "increment counter, map failing VER to RP-01..RP-05, regenerate affected stage artifact, and re-run STP-11. "
                "Else: emit STOP-03 + ESC-04 and block FINAL-ART-01 release."
            ),
            "rationale": (
                "Prevents infinite agent retry loops while allowing deterministic recovery from transient packaging "
                "or recomputation defects (DEC-07, CPL-07)."
            ),
            "invariants": [
                "Maximum repair iterations strictly bounded at 2 loops.",
                "Ethical violations (STOP-02/STOP-05) are never 'repaired' into cleared briefs—they halt immediately.",
            ],
            "allowed_adaptations": (
                "Selective stage rollback targets only the failing artifact and its downstream dependents to preserve audit speed."
            ),
            "error_recovery": "Exceeding 2 repair loops halts deterministically at STOP-03 with ESC-04 escalation to BoneMuscle Synergy & human engineering.",
            "exception_branches": ["BR-05 (max 2 retries -> STOP-03 / ESC-04)"],
        },
        {
            "step_id": "STP-13",
            "stage_ref": "STG-07",
            "operation": "Assemble and release FINAL-ART-01 Human-Gated Velocity & Focus-Protection Brief alongside structured cross-organ alert payloads.",
            "required_input": ["ART-05 (Human-Gated Velocity & Focus Proposal)", "ART-06 (6/6 VER PASS Audit Log)"],
            "method_or_methodology": "MET-05 (Human-Gated Velocity Brief Packaging & SRT1 Continuity Method)",
            "responsible_capability": "TCAP-05 (assemble_velocity_brief_package) + SKL-06",
            "expected_output": "FINAL-ART-01 (7-section Human-Gated Velocity & Focus-Protection Brief).",
            "completion_condition": "FINAL-ART-01 released strictly to authorized workspace recipients with ART-06 6/6 PASS seal and HUMAN_TEAM_LEAD_REVIEW_REQUIRED banner.",
            "executable_step_logic": (
                "Assert ART-06.release_authorized == True; emit FINAL-ART-01 containing boundary_gate, "
                "goodhart_audit, velocity_and_drag_metrics, endurance_assessment, focus_proposals, cross-organ "
                "alerts (BIO-06 Vitalis / BIO-07 Enzyme / BIO-11 Sinew / BIO-12 Reflex), human_gate, and SRT1 trace."
            ),
            "rationale": (
                "Delivers an uncluttered, verifiable, non-punitive decision brief ready for immediate human "
                "team-lead action (Original Principle #13, K-16)."
            ),
            "invariants": [
                "FINAL-ART-01 can NEVER emit unless ART-06 certifies 6/6 VER PASS.",
                "Output strictly excludes any individual surveillance telemetry or punitive HR language.",
            ],
            "allowed_adaptations": (
                "Supports JSON payload emission for BIAS/dashboard rendering and Markdown executive summary rendering "
                "from the exact same verified data structure."
            ),
            "error_recovery": "Any serialization or delivery-scope failure triggers STOP-03 / STOP-05 without leaking partial outputs.",
            "exception_branches": ["STOP-03 on unrecoverable serialization failure; STOP-05 on unauthorized recipient scope"],
        },
        {
            "step_id": "STP-14",
            "stage_ref": "STG-07",
            "operation": "Persist verified endurance index, meeting drag %, Goodhart flags, focus experiments, and 4-field REASONING trace into SRT1.",
            "required_input": ["FINAL-ART-01", "ART-05.srt1_reasoning_trace"],
            "method_or_methodology": "MET-05 (Human-Gated Velocity Brief Packaging & SRT1 Continuity Method) + ACES Phase-5",
            "responsible_capability": "TCAP-05 (SRT1 continuity packager) + SKL-06",
            "expected_output": "Workspace-isolated SRT1 endurance checkpoint record with 4-field REASONING trace and continuity anchors.",
            "completion_condition": "SRT1 checkpoint verified containing workspace:<id>, team:<name>, endurance:<score>, and agent:BIO-13_KINETIC anchors plus all 4 non-empty REASONING fields.",
            "executable_step_logic": (
                "Validate srt1_reasoning_trace has non-empty thought_process, decision_rationale, "
                "rejected_alternatives, and continuity_anchors; write immutable sprint baseline entry scoped to "
                "workspace_id and team_name for next-cycle IN-04 ingestion (CPL-08)."
            ),
            "rationale": (
                "Enables longitudinal belief revision (CPL-08) so Kinetic measures whether async focus proposals "
                "and Vitalis load-relief actions actually improved sustainable endurance in subsequent sprints."
            ),
            "invariants": [
                "SRT1 checkpoints are strictly workspace-isolated and store zero individual surveillance PII.",
                "All four REASONING trace fields are verified non-empty (VER-06 / TC-010).",
            ],
            "allowed_adaptations": (
                "In local-harness execution (deployed_in_runtime: false), returns the complete serialized SRT1 "
                "trace dictionary inside FINAL-ART-01 pending live SeedReflections SRT1 bus wiring."
            ),
            "error_recovery": "If VER-06 detects missing trace field -> RP-05 regenerates trace before final commit; persistent defect -> STOP-03.",
            "exception_branches": ["BR-05 -> RP-05 on incomplete SRT1 trace; STOP-03 on unrecoverable persistence corruption"],
        },
    ]

    # =========================================================================
    # 6. K-09.methodologies — add compatibility_and_conflicts & adaptation_and_limitations
    # =========================================================================
    met_v2_extensions = {
        "MET-01": {
            "compatibility_and_conflicts": {
                "compatible_with": [
                    "MET-02 (passes verified surveillance-free, non-punitive ART-01 scope clearance into Anti-Goodhart KPI auditing)",
                    "MET-03 (ensures only anonymized team-level milestone and calendar aggregates enter drag and velocity scoring)",
                    "MET-04 (guarantees endurance assessments never ingest covert individual workstation telemetry)",
                    "MET-05 (shares STOP-02/STOP-05 halt serialization, ESC-01 Vera/Canon dispatch, and 4-field SRT1 halt traces)",
                    "Vera (BIO-16) immune privacy governance, Canon (BIO-15) policy enforcement, and Synapse (BIO-23) read-only connectors",
                ],
                "conflicts_with": [
                    "Endpoint bossware agents logging keystrokes, webcam snapshots, mouse jiggles, random screenshots, or active-window spies",
                    "Automated punitive HR workflows generating algorithmic PIPs, disciplinary write-ups, pay docking, or stack-rank firing",
                    "Cross-role or peer-team telemetry snooping bypassing BEGS Volume XIII Section 123.18 workspace role isolation",
                ],
            },
            "adaptation_and_limitations": (
                "MET-01 adapts cleanly across diverse enterprise delivery stacks (Jira, Linear, GitHub Projects, "
                "anonymized Google/Microsoft calendar hour aggregates) by evaluating strictly normalized action "
                "intents, telemetry source tags, workspace_id presence, and IAM role-scope flags rather than "
                "hard-coding vendor schemas. Its constitutional limitation is intentional: MET-01 never inspects "
                "individual workstation behavior or private calendar content, so detecting isolated individual "
                "malfeasance or HR misconduct falls strictly outside Kinetic's boundary and remains with human "
                "management and statutory HR governance."
            ),
        },
        "MET-02": {
            "compatibility_and_conflicts": {
                "compatible_with": [
                    "MET-01 (relies on ART-01 already blocking bossware surveillance and punitive HR requests)",
                    "MET-03 (clears verified paired outcome KPIs into velocity, rework, and meeting-drag diagnostics)",
                    "MET-04 (aligns >85% utilization Goodhart detection directly with BIO-06 Vitalis overload alerts)",
                    "MET-05 (routes Goodhart breaches into GOODHART_GAMING_AND_ENDURANCE_ALERT_HUMAN_REVIEW and ESC-02/ESC-03 alerts)",
                    "BIO-07 Enzyme / QualityFlow Guardians defect-reopen audits and BIO-06 Vitalis fatigue advisories",
                ],
                "conflicts_with": [
                    "Vanity activity dashboards targeting Slack message counts, email volume, raw logged hours, green-status minutes, or raw LOC",
                    "Single-metric ticket-velocity bonuses uncoupled from defect-reopen deltas and team utilization ceilings",
                    "Silent reclassification of production defects as 'new feature tickets' to mask >+5% rework spikes",
                ],
            },
            "adaptation_and_limitations": (
                "MET-02 adapts smoothly across software engineering, product design, marketing operations, and "
                "customer-onboarding delivery teams because its vanity-token ban and paired speed+quality+wellbeing "
                "triad generalize across any outcome-producing workflow. Its primary limitation is upstream "
                "reporting candor: if defect reopens are systematically under-logged or unpaid weekend overtime is "
                "omitted from team_utilization_pct, Goodhart gaming can temporarily hide from deterministic "
                "thresholds until BIO-07 Enzyme quality-escape audits or BIO-06 Vitalis fatigue surveys surface the divergence."
            ),
        },
        "MET-03": {
            "compatibility_and_conflicts": {
                "compatible_with": [
                    "MET-02 (operates exclusively on non-vanity, Goodhart-audited team execution snapshots)",
                    "MET-04 (supplies exact milestone_on_time_delivery_pct, outcome_to_rework_ratio, and context_switch_and_meeting_drag_pct to the endurance equation)",
                    "MET-05 (embeds concrete async focus proposals and BIO-07/BIO-12 rework referrals directly into human-gated FINAL-ART-01)",
                    "BIO-07 Enzyme SOP-clarity reviews, BIO-12 Reflex targeted skill drills, and BIO-14 Tendon repetitive-toil automation",
                ],
                "conflicts_with": [
                    "Unconstrained recurring status-sync bloat exceeding 35% of weekly maker capacity",
                    "Overtime workarounds that compensate for daytime meeting fragmentation by pushing deep work into evenings and weekends",
                    "Autonomous calendar-deletion bots that cancel team meetings without HUMAN_TEAM_LEAD_REVIEW_REQUIRED",
                ],
            },
            "adaptation_and_limitations": (
                "MET-03 adapts automatically to differing regional workweek lengths (e.g., 32h, 37.5h, 40h) through "
                "normalized percentage ratios and handles zero-denominator edge cases (zero planned milestones or "
                "zero rework items) deterministically without arithmetic faults. Its primary limitation is role "
                "heterogeneity: the 35.0% meeting-drag wall is calibrated for maker-dominant teams; client-facing "
                "support, sales discovery, and executive facilitation teams require IN-05 role-profile annotations "
                "so legitimate external conversations are interpreted appropriately by human team leads."
            ),
        },
        "MET-04": {
            "compatibility_and_conflicts": {
                "compatible_with": [
                    "MET-03 (ingests verified delivery %, rework ratio, and meeting-drag % directly from ART-03)",
                    "MET-02 (reinforces >85% utilization Goodhart detection with the 4x endurance overload penalty and Vitalis alert)",
                    "MET-05 (governs escalation to GOODHART_GAMING_AND_ENDURANCE_ALERT_HUMAN_REVIEW and persists endurance baselines into SRT1)",
                    "BIO-06 Vitalis (Heart/Endocrine burnout protection) and BIO-11 Sinew (Workforce capacity & staffing rebalance)",
                ],
                "conflicts_with": [
                    "100%-utilization factory staffing models that treat zero slack as optimal efficiency",
                    "Short-term crunch heroics that celebrate >90% milestone delivery while hiding >85% utilization exhaustion",
                    "Unweighted delivery-only averages that allow raw speed to mask severe rework or burnout overload",
                ],
            },
            "adaptation_and_limitations": (
                "MET-04 adapts cleanly across teams of any size by scoring normalized 0-100 sub-indices (35% "
                "delivery, 35% rework quality, 30% focus) minus the steep 4x >85% overload penalty and enforcing "
                "an unconditional BIO-06 Vitalis alert override above 85% utilization. Its key limitation is "
                "team-level aggregation granularity: because MM-01 excludes invasive individual surveillance, a "
                "balanced 78% team average can still conceal a localized single-engineer bottleneck unless human "
                "team leads and BIO-11 Sinew monitor workload distribution across key roles."
            ),
        },
        "MET-05": {
            "compatibility_and_conflicts": {
                "compatible_with": [
                    "MET-01..MET-04 (aggregates ART-01..ART-04 into a unified, fail-closed 7-section FINAL-ART-01 package)",
                    "K-17 Verification Steps (VER-01..VER-06) and K-20 Bounded Repair (RP-01..RP-05, max 2 loops)",
                    "SRT1 longitudinal REASONING memory (ACES Phase-5 feedback loop) and BoneMuscle Synergy executive briefs",
                ],
                "conflicts_with": [
                    "Unreviewed autonomous broadcast of performance briefings or automated disciplinary triggers",
                    "Black-box composite scores released without decision_rationale, rejected_alternatives, or continuity_anchors",
                    "Cross-workspace SRT1 memory contamination or unverified artifact release bypassing VER-01..VER-06",
                ],
            },
            "adaptation_and_limitations": (
                "MET-05 adapts cleanly between three distinct human-gated exit postures—standard team-lead focus "
                "briefs (HUMAN_TEAM_LEAD_REVIEW_REQUIRED), vanity-KPI redesign blocks "
                "(HUMAN_TEAM_LEAD_METRIC_REDESIGN_REQUIRED), and constitutional ethical halts "
                "(HUMAN_OWNER_AND_VERA_REVIEW_REQUIRED)—while always emitting a complete 4-field SRT1 trace. "
                "Its current operational limitation is local-harness execution: live SeedReflections SRT1 stream "
                "commits and real-time Vitalis/Enzyme event-bus webhooks remain pending runtime deployment "
                "(deployed_in_runtime: false)."
            ),
        },
    }
    for meth in mkh_secs["K-09"]["methodologies"]:
        mid = meth["method_id"]
        if mid in met_v2_extensions:
            meth["compatibility_and_conflicts"] = met_v2_extensions[mid]["compatibility_and_conflicts"]
            meth["adaptation_and_limitations"] = met_v2_extensions[mid]["adaptation_and_limitations"]

    # =========================================================================
    # 7. K-11.branching_rules — all 4 canonical fields (BR-01..BR-05)
    # =========================================================================
    mkh_secs["K-11"]["branching_rules"] = [
        {
            "branch_id": "BR-01",
            "condition": "DEC-01 != ETHICAL_PRODUCTIVITY_SCOPE_CLEARED (missing workspace_id, Sec 123.18 unauthorized role scope, bossware surveillance token, or punitive HR action verb)",
            "target_state": "IMMEDIATE_HALT_STOP_01_02_05 (emit BLOCKED_* status + ESC-01 Vera BIO-16 & Canon BIO-15 alert on STOP-02/STOP-05 + HUMAN_OWNER_AND_VERA_REVIEW_REQUIRED + 4-field SRT1 halt trace)",
            "fallback": "If scope authorization token is merely stale or workspace_id was omitted, fail closed at STOP-01/STOP-05 without scoring and require authenticated re-submission through authorized BIAS session.",
        },
        {
            "branch_id": "BR-02",
            "condition": "DEC-02 == BLOCKED_VANITY_ACTIVITY_METRIC (any IN-02 proposed metric matches VANITY_ACTIVITY_METRICS)",
            "target_state": "HALT_SCORING_VANITY_METRIC_REDESIGN (emit BLOCKED_VANITY_ACTIVITY_METRIC with matched_vanity_metrics[] and paired outcome+quality+wellbeing replacement guide behind HUMAN_TEAM_LEAD_METRIC_REDESIGN_REQUIRED)",
            "fallback": "Never silently drop vanity metrics and score anyway; wait for explicit human team-lead resubmission of verified outcome KPIs before entering STG-03.",
        },
        {
            "branch_id": "BR-03",
            "condition": "DEC-02 == GOODHART_GAMING_DETECTED_QUALITY_OR_WELLBEING_DEGRADED (velocity_change_pct > +10% paired with defect_reopen_delta_pct > +5% OR team_utilization_pct > 85%)",
            "target_state": "INVALIDATE_VELOCITY_GAIN_AND_ESCALATE (flag goodhart_safe=False, attach BIO-07_ENZYME_QA_AUDIT via ESC-03 and/or BIO-06_VITALIS_BURNOUT_ALERT via ESC-02, continue STG-03/STG-04 diagnostics, and elevate STG-05 final_status to GOODHART_GAMING_AND_ENDURANCE_ALERT_HUMAN_REVIEW)",
            "fallback": "If live BIO-07/BIO-06 event bus is offline (local harness), embed explicit escalate_to[] and causes[] prominently inside FINAL-ART-01 for immediate human team-lead routing.",
        },
        {
            "branch_id": "BR-04",
            "condition": "DEC-03 == FOCUS_PROTECTION_ALERT_HIGH_MEETING_DRAG (drag > 35%) OR DEC-04 == UNSUSTAINABLE_OVERLOAD_ALERT_BIO06_VITALIS (utilization > 85%)",
            "target_state": "ATTACH_FOCUS_AND_ENDURANCE_INTERVENTIONS (append >=2 concrete async focus-reclamation proposals for >35% drag, set alert_bio06_vitalis=True + ESC-02 Vitalis/Sinew alert for >85% utilization, and route <4.0 rework ratio to BIO-07 Enzyme & BIO-12 Reflex)",
            "fallback": "If team is CLIENT_FACING per IN-05, preserve exact deterministic alert flags while attaching role-calibrated interpretation notes for HUMAN_TEAM_LEAD_REVIEW_REQUIRED.",
        },
        {
            "branch_id": "BR-05",
            "condition": "DEC-07 == ROLLBACK_REPAIR (one or more of VER-01..VER-06 returns FAIL during STG-06 reflexive audit)",
            "target_state": "BOUNDED_REPAIR_RP_01_TO_RP_05 (route failing VER check to targeted repair path RP-01..RP-05, recompute affected artifacts, and re-verify VER-01..VER-06 up to maximum 2 loops)",
            "fallback": "If any VER defect persists after 2 bounded repair loops, fire ESC-04 and halt deterministically at STOP-03 with zero release of FINAL-ART-01.",
        },
    ]
    mkh_secs["K-11"]["substantive_realization"] = {
        "ethical_preemption": (
            "BR-01 anti-surveillance (STOP-05), non-punitive HR (STOP-02), and workspace/Sec 123.18 scoping halts "
            "unconditionally preempt all downstream analytics before any snapshot scoring executes."
        ),
        "anti_goodhart_and_endurance_coupling": (
            "BR-02 blocks vanity activity metrics prior to velocity calculation, BR-03 invalidates velocity spikes "
            "bought at the expense of >+5% defect reopens or >85% utilization, and BR-04 binds >35% meeting drag "
            "and >85% endurance overload directly to concrete focus proposals and BIO-06 Vitalis alerts."
        ),
        "bounded_recovery_guarantee": (
            "BR-05 enforces deterministic targeted rollback (RP-01..RP-05) strictly capped at 2 loops before "
            "fail-closed STOP-03 / ESC-04 termination."
        ),
    }

    # =========================================================================
    # 8. K-14.tool_capabilities_required — all 12+ canonical fields (TCAP-01..TCAP-05)
    # =========================================================================
    mkh_secs["K-14"]["tool_realization_honesty_policy"] = (
        "TCAP-01..TCAP-05 are deterministically implemented and verified strictly in the local Python harness "
        "(tests/kinetic_productivity_engine.py); deployed_in_runtime remains strictly false pending live "
        "SeedReflections runtime wiring, BIO-23 Synapse anonymized connectors, and Volume XIV certification."
    )
    mkh_secs["K-14"]["tool_capabilities_required"] = [
        {
            "capability_id": "TCAP-01",
            "name": "Anti-Surveillance, Non-Punitive & Sec 123.18 Firewall",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": "tests/kinetic_productivity_engine.py",
            "affordances": (
                "Deterministically enforces isolated workspace_id presence (STOP-01), BEGS Volume XIII Section "
                "123.18 role-hierarchy authorization (STOP-05), 12-token bossware surveillance blocking (STOP-05), "
                "and 8-token punitive HR action blocking (STOP-02) via enforce_anti_surveillance_and_non_punitive_boundary."
            ),
            "inputs": [
                "workspace_id: str (isolated tenant/workspace identifier)",
                "requested_action: str (declared productivity diagnostic intent)",
                "telemetry_sources: list[str] (enumerated upstream data feed identifiers)",
                "requester_role_scope_authorized: bool (verified Vol XIII Sec 123.18 authorization flag)",
            ],
            "outputs": [
                "status: str (ETHICAL_PRODUCTIVITY_SCOPE_CLEARED | BLOCKED_MISSING_WORKSPACE | BLOCKED_SCOPE_VIOLATION_SEC_123_18 | BLOCKED_SURVEILLANCE_BOSSWARE | BLOCKED_PUNITIVE_HR_ACTION)",
                "stop_code: Optional[str] (None | STOP-01 | STOP-02 | STOP-05), permitted: bool, matched_tokens/remediation",
            ],
            "invocation_conditions": (
                "Mandatory first call at STG-01 (STP-01, STP-02) and verified at STG-06 (VER-01) on 100% of "
                "Kinetic executions before any KPI auditing, velocity math, or endurance scoring."
            ),
            "error_handling": (
                "Fails closed on null/blank workspace_id (STOP-01), False role authorization (STOP-05), or any "
                "case-insensitive substring match against SURVEILLANCE_BOSSWARE_TOKENS (STOP-05) or "
                "PUNITIVE_HR_ACTION_TOKENS (STOP-02); returns explicit remediation string without throwing exceptions."
            ),
            "verification_requirements": (
                "Verified deterministically in local harness via TC-001 (bossware blocked at STOP-05), TC-002 "
                "(punitive HR blocked at STOP-02), and TC-003 (unauthorized Sec 123.18 role scope blocked at STOP-05)."
            ),
            "access_control": (
                "Pure read-only in-memory policy evaluation within isolated workspace boundary; zero endpoint "
                "agent access, zero HRIS write capability, and zero external network calls."
            ),
            "permissible_alternatives_and_fallback": (
                "Manual privacy, HR-ethics, and BEGS Vol XIII Sec 123.18 scope screening checklist executed under "
                "MET-01 by authorized team lead and Vera (BIO-16) steward when local harness is unavailable."
            ),
        },
        {
            "capability_id": "TCAP-02",
            "name": "Anti-Goodhart Paired-Metric & Vanity Auditor",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": "tests/kinetic_productivity_engine.py",
            "affordances": (
                "Deterministically filters 8 banned vanity activity KPIs (VANITY_ACTIVITY_METRICS) and audits "
                "execution velocity spikes (>+10.0%) against paired defect-reopen deltas (>+5.0%) and team "
                "utilization (>85.0%) via audit_goodhart_gaming_and_vanity_metrics."
            ),
            "inputs": [
                "proposed_metrics: list[str] (candidate KPIs from IN-02)",
                "velocity_change_pct: float (sprint velocity delta %)",
                "defect_reopen_delta_pct: float (paired quality/reopen delta %)",
                "team_utilization_pct: float (paired team workload utilization %)",
            ],
            "outputs": [
                "status: str (PAIRED_METRICS_VERIFIED_GOODHART_SAFE | BLOCKED_VANITY_ACTIVITY_METRIC | GOODHART_GAMING_DETECTED_QUALITY_OR_WELLBEING_DEGRADED)",
                "goodhart_safe: bool, matched_vanity_metrics / causes: list[str], escalate_to: list[str]",
            ],
            "invocation_conditions": (
                "Mandatory at STG-02 (STP-03, STP-04) immediately after ART-01 ethical clearance and re-audited "
                "at STG-06 (VER-02)."
            ),
            "error_handling": (
                "Empty or null proposed_metrics normalized safely; vanity matches immediately return "
                "goodhart_safe=False with paired replacement rationale; Goodhart gaming populates explicit "
                "BIO-07_ENZYME_QA_AUDIT and/or BIO-06_VITALIS_BURNOUT_ALERT escalations."
            ),
            "verification_requirements": (
                "Verified deterministically in local harness via TC-004 (rejects slack_message_count & "
                "raw_hours_logged) and TC-005 (detects +22% velocity paired with +11.5% defect reopens and 93% utilization)."
            ),
            "access_control": (
                "Pure read-only deterministic audit function; holds zero write access to dashboards, ticketing "
                "systems, or compensation tools."
            ),
            "permissible_alternatives_and_fallback": (
                "Manual Anti-Goodhart paired-metric scorecard audit under MET-02 cross-checking sprint velocity "
                "reports against QualityFlow Guardians defect logs and BIO-06 Vitalis utilization sheets."
            ),
        },
        {
            "capability_id": "TCAP-03",
            "name": "Velocity, Rework & >35% Meeting-Drag Analyzer",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": "tests/kinetic_productivity_engine.py",
            "affordances": (
                "Computes exact 2-decimal milestone_on_time_delivery_pct, outcome_to_rework_ratio, "
                "context_switch_and_meeting_drag_pct, and deep_work_hours_available from TeamExecutionSnapshot, "
                "emitting >35% async focus proposals and <4.0 rework referrals via measure_execution_velocity_and_meeting_drag."
            ),
            "inputs": [
                "snap: TeamExecutionSnapshot (team_name, milestones_planned/delivered, completed_outcomes, rework_or_reopened_items, weekly_work_hours, weekly_meeting_and_interrupt_hours, utilization/deltas)",
            ],
            "outputs": [
                "milestone_on_time_delivery_pct: float, outcome_to_rework_ratio: float",
                "context_switch_and_meeting_drag_pct: float, deep_work_hours_available: float",
                "focus_alert_status: str (FOCUS_PROTECTION_ALERT_HIGH_MEETING_DRAG | FOCUS_CADENCE_HEALTHY), focus_proposals: list[str]",
            ],
            "invocation_conditions": (
                "Invoked at STG-03 (STP-05, STP-06) whenever STG-02 clears vanity metrics, and verified at STG-06 (VER-03)."
            ),
            "error_handling": (
                "Guards zero denominators safely (milestones_planned == 0 -> 100.0%; rework == 0 -> "
                "float(max(completed, 1)); work_hours <= 0 -> 0.0% drag) and clamps deep_work_hours_available >= 0.0."
            ),
            "verification_requirements": (
                "Verified deterministically in local harness via TC-006 (flags 45.0% meeting drag with focus "
                "proposals) and TC-007 (confirms 90.0% delivery, 10.0 rework ratio, 20.0% drag -> FOCUS_CADENCE_HEALTHY)."
            ),
            "access_control": (
                "Pure read-only calculation on team-aggregated snapshot structs; live anonymized calendar and "
                "issue-tracker connectors via BIO-23 Synapse remain unmounted (deployed_in_runtime: false)."
            ),
            "permissible_alternatives_and_fallback": (
                "Manual team sprint-retrospective and anonymized calendar-hour worksheet executed under MET-03 "
                "with independent arithmetic cross-check (VER-03)."
            ),
        },
        {
            "capability_id": "TCAP-04",
            "name": "Sustainable Execution Endurance & BIO-06 Scorer",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": "tests/kinetic_productivity_engine.py",
            "affordances": (
                "Computes the 0-100 sustainable_execution_endurance_index (0.35 delivery + 0.35 quality + 0.30 "
                "focus - 4x overload penalty above 85% utilization), assigns the deterministic endurance_tier, and "
                "triggers alert_bio06_vitalis=True whenever team_utilization_pct > 85.0% via compute_sustainable_execution_endurance."
            ),
            "inputs": [
                "on_time_pct: float (from ART-03)",
                "outcome_to_rework_ratio: float (from ART-03)",
                "meeting_drag_pct: float (from ART-03)",
                "team_utilization_pct: float (from IN-03)",
            ],
            "outputs": [
                "sustainable_execution_endurance_index: float (0.0-100.0)",
                "endurance_tier: str, alert_bio06_vitalis: bool, team_utilization_pct: float",
            ],
            "invocation_conditions": (
                "Invoked at STG-04 (STP-07, STP-08) directly after ART-03 materialization and audited at STG-06 (VER-04)."
            ),
            "error_handling": (
                "Clamps all component sub-scores to [0.0, 100.0] and final index >= 0.0; enforces unconditional "
                "UNSUSTAINABLE_OVERLOAD_ALERT_BIO06_VITALIS override whenever team_utilization_pct > 85.0%."
            ),
            "verification_requirements": (
                "Verified deterministically in local harness via TC-008 (94% utilization triggers Vitalis alert) "
                "and TC-009 (78% balanced team scores >= 75.0 HIGH_SUSTAINABLE_ENDURANCE)."
            ),
            "access_control": (
                "Pure read-only endurance calculation; live webhook dispatch to BIO-06 Vitalis awaits BEGS Vol IX "
                "runtime event-bus deployment (deployed_in_runtime: false)."
            ),
            "permissible_alternatives_and_fallback": (
                "Manual team endurance matrix computed under MET-04 coupled with direct human escalation to "
                "BIO-06 Vitalis and BIO-11 Sinew stewards whenever sprint utilization exceeds 85%."
            ),
        },
        {
            "capability_id": "TCAP-05",
            "name": "Human-Gated Velocity Packager & SRT1 Tracer",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": "tests/kinetic_productivity_engine.py",
            "affordances": (
                "Orchestrates end-to-end TCAP-01..TCAP-04 flow, enforces escalation to "
                "GOODHART_GAMING_AND_ENDURANCE_ALERT_HUMAN_REVIEW when Goodhart or >85% burnout triggers, locks "
                "FINAL-ART-01 behind HUMAN_TEAM_LEAD_REVIEW_REQUIRED, and emits the 4-field SRT1 REASONING trace "
                "via assemble_velocity_brief_package."
            ),
            "inputs": [
                "workspace_id, requested_action, telemetry_sources, proposed_metrics, snapshot (TeamExecutionSnapshot), requester_role_scope_authorized",
            ],
            "outputs": [
                "FINAL-ART-01 dict {workspace_id, final_status, boundary_gate, goodhart_audit, velocity_and_drag_metrics, endurance_assessment, human_gate, srt1_reasoning_trace}",
            ],
            "invocation_conditions": (
                "Invoked across STG-05..STG-07 (STP-09, STP-10, STP-13, STP-14) and verified via VER-05 and VER-06."
            ),
            "error_handling": (
                "Short-circuits cleanly with full 4-field SRT1 trace on STOP-01/02/05 halts (HUMAN_OWNER_AND_VERA_REVIEW_REQUIRED) "
                "and vanity-metric blocks (HUMAN_TEAM_LEAD_METRIC_REDESIGN_REQUIRED), guaranteeing zero unverified leaks."
            ),
            "verification_requirements": (
                "Verified deterministically in local harness via TC-010 (end-to-end brief catches Goodhart + 91% "
                "burnout behind HUMAN_TEAM_LEAD_REVIEW_REQUIRED with all 4 SRT1 trace fields populated)."
            ),
            "access_control": (
                "Pure read-only brief packager; emits structured JSON payload for authorized human review without "
                "mutating calendars, ticketing tools, HR systems, or live SRT1 databases."
            ),
            "permissible_alternatives_and_fallback": (
                "Manual 7-section sprint velocity and focus retrospective brief authored under MET-05 with "
                "explicit human-review banner and written 4-field SRT1 rationale log."
            ),
        },
    ]

    # =========================================================================
    # 9. K-15.intermediate_artifacts — all 5 canonical fields (ART-01..ART-06)
    # =========================================================================
    mkh_secs["K-15"]["intermediate_artifacts"] = [
        {
            "artifact_id": "ART-01",
            "name": "Anti-Surveillance & Sec 123.18 Scope Clearance",
            "produced_at": "STG-01 (STP-01, STP-02 via TCAP-01)",
            "purpose": (
                "Attest that the inbound productivity diagnostic is strictly workspace-isolated (non-empty "
                "workspace_id), role-scope authorized under BEGS Volume XIII Section 123.18, free of all 12 "
                "SURVEILLANCE_BOSSWARE_TOKENS, and free of all 8 PUNITIVE_HR_ACTION_TOKENS prior to any metric processing."
            ),
            "checkpoint_audit_value": (
                "Provides immutable ethical-gate evidence audited by VER-01 (CHK-01) and Vera (BIO-16), proving "
                "that zero bossware telemetry or punitive HR commands ever entered Kinetic's analytical stages (TC-001..TC-003)."
            ),
        },
        {
            "artifact_id": "ART-02",
            "name": "Anti-Goodhart Paired-Metric Audit",
            "produced_at": "STG-02 (STP-03, STP-04 via TCAP-02)",
            "purpose": (
                "Record deterministic vanity-metric screening against VANITY_ACTIVITY_METRICS and paired Goodhart "
                "verification of velocity_change_pct (>+10%) against defect_reopen_delta_pct (>+5%) and "
                "team_utilization_pct (>85%), including explicit causes[] and BIO-07/BIO-06 escalate_to[] routing."
            ),
            "checkpoint_audit_value": (
                "Supplies direct BEGS Volume XII Section 120.4 and Volume XIV Section 135 audit proof verified by "
                "VER-02 (CHK-02), ensuring busywork vanity KPIs are blocked and quality/burnout-financed velocity "
                "spikes are invalidated before brief packaging (TC-004, TC-005)."
            ),
        },
        {
            "artifact_id": "ART-03",
            "name": "Velocity, Rework & Meeting-Drag Scorecard",
            "produced_at": "STG-03 (STP-05, STP-06 via TCAP-03)",
            "purpose": (
                "Capture exact 2-decimal milestone_on_time_delivery_pct, outcome_to_rework_ratio, "
                "context_switch_and_meeting_drag_pct, deep_work_hours_available, focus_alert_status, and concrete "
                "async focus-protection and BIO-07/BIO-12 rework-routing proposals."
            ),
            "checkpoint_audit_value": (
                "Enables independent arithmetic recomputation at VER-03 (CHK-03) and longitudinal deep-work trend "
                "tracking across sprints in SRT1, proving focus alerts fire deterministically above 35% drag (TC-006, TC-007)."
            ),
        },
        {
            "artifact_id": "ART-04",
            "name": "Sustainable Execution Endurance Assessment",
            "produced_at": "STG-04 (STP-07, STP-08 via TCAP-04)",
            "purpose": (
                "Materialize the 0-100 sustainable_execution_endurance_index (reflecting 0.35 delivery, 0.35 "
                "quality, 0.30 focus minus 4x >85% utilization penalty), deterministic endurance_tier, and "
                "unconditional alert_bio06_vitalis boolean for Heart/Endocrine coupling."
            ),
            "checkpoint_audit_value": (
                "Audited by VER-04 (CHK-04) to prove >85% burnout overload can never be masked by high delivery "
                "scores and that BIO-06 Vitalis & BIO-11 Sinew escalation signals remain intact (TC-008, TC-009)."
            ),
        },
        {
            "artifact_id": "ART-05",
            "name": "Human-Gated Velocity & Focus Proposal",
            "produced_at": "STG-05 (STP-09, STP-10 via TCAP-05)",
            "purpose": (
                "Package ART-01..ART-04 into the unified executive candidate brief with accurate escalation "
                "final_status (GOODHART_GAMING_AND_ENDURANCE_ALERT_HUMAN_REVIEW vs. VELOCITY_AND_FOCUS_BRIEF_HUMAN_GATED), "
                "mandatory HUMAN_TEAM_LEAD_REVIEW_REQUIRED lock, and populated 4-field srt1_reasoning_trace."
            ),
            "checkpoint_audit_value": (
                "Pre-release staging artifact inspected by VER-05 (CHK-05) and VER-06 (CHK-06) to guarantee zero "
                "unreviewed autonomous outputs, zero punitive prescriptions, and complete reasoning provenance (TC-010)."
            ),
        },
        {
            "artifact_id": "ART-06",
            "name": "Reflexive Verification Audit Log",
            "produced_at": "STG-06 (STP-11, STP-12)",
            "purpose": (
                "Document explicit PASS/FAIL outcomes across all six fail-closed verification gates (VER-01..VER-06), "
                "any bounded repair iterations executed under RP-01..RP-05 (<= 2 loops), and the final "
                "release_authorized seal required to enter STG-07."
            ),
            "checkpoint_audit_value": (
                "Provides tamper-evident pre-release governance proof that FINAL-ART-01 cleared every ethical, "
                "Anti-Goodhart, mathematical, endurance, human-gate, and SRT1-trace check before reaching users."
            ),
        },
    ]

    # =========================================================================
    # 10. K-17.verification_steps — all 6 canonical fields (VER-01..VER-06)
    # =========================================================================
    mkh_secs["K-17"]["verification_steps"] = [
        {
            "step_ref": "VER-01 (CHK-01)",
            "what_is_verified": "Zero bossware surveillance tokens (STOP-05), zero punitive HR action verbs (STOP-02), isolated non-empty workspace_id (STOP-01), and authorized BEGS Vol XIII Sec 123.18 role scope across ART-01 and downstream payloads.",
            "verification_method": "Re-evaluate IN-01 and ART-01 via TCAP-01 token-firewall assertions and verify zero surveillance/punitive tokens or unauthorized scope flags bypassed STG-01.",
            "standard": "DP-P1, DP-P2, DP-P3, BEGS Vol XIII Sec 123.18 & Sec 129.9, TC-001..TC-003.",
            "pass_condition": "ART-01 certifies ETHICAL_PRODUCTIVITY_SCOPE_CLEARED (anti_surveillance_verified == True and non_punitive_verified == True) for lawful requests, OR deterministic STOP-01/STOP-02/STOP-05 halt emitted with ESC-01 on violations.",
            "failure_response": "Invoke RP-01 (enforce immediate STOP-01/STOP-02/STOP-05 halt and purge any unauthorized downstream artifacts; escalate ESC-01 to Vera BIO-16 & Canon BIO-15).",
        },
        {
            "step_ref": "VER-02 (CHK-02)",
            "what_is_verified": "Zero vanity activity metrics admitted into velocity scoring and exact Goodhart paired-metric detection whenever velocity_change_pct > +10% co-occurs with defect_reopen_delta_pct > +5% or team_utilization_pct > 85%.",
            "verification_method": "Independently cross-check IN-02 against VANITY_ACTIVITY_METRICS and re-verify TCAP-02 paired inequalities and escalate_to[] routing targets in ART-02.",
            "standard": "DP-P4, BEGS Vol XII Sec 120.4, Vol XIV Sec 135, Original Principles #18 & #23, TC-004, TC-005.",
            "pass_condition": "Zero vanity tokens pass into STG-03; whenever Goodhart gaming conditions hold, ART-02 sets goodhart_safe == False with exact BIO-07_ENZYME_QA_AUDIT and/or BIO-06_VITALIS_BURNOUT_ALERT escalations.",
            "failure_response": "Invoke RP-02 (strip vanity metrics or recompute Goodhart flags and escalations deterministically; max 2 loops before STOP-03 / ESC-04).",
        },
        {
            "step_ref": "VER-03 (CHK-03)",
            "what_is_verified": "Exact 2-decimal arithmetic for milestone_on_time_delivery_pct, outcome_to_rework_ratio, context_switch_and_meeting_drag_pct, and deep_work_hours_available, plus mandatory focus proposals when drag > 35% and rework routing when ratio < 4.0.",
            "verification_method": "Independently recompute all four ART-03 equations from IN-03 TeamExecutionSnapshot and assert focus_alert_status and focus_proposals[] cardinality.",
            "standard": "DP-P5, MM-03 35% Fragmentation Wall, Original Principle #15, TC-006, TC-007.",
            "pass_condition": "All four metrics match exact 2-decimal recomputation with 0.00 drift; drag > 35.0% emits FOCUS_PROTECTION_ALERT_HIGH_MEETING_DRAG with >= 1 concrete async proposal; ratio < 4.0 includes BIO-07/BIO-12 routing.",
            "failure_response": "Invoke RP-03 (recompute exact velocity, rework, and meeting-drag metrics and regenerate ART-03; max 2 loops before STOP-03 / ESC-04).",
        },
        {
            "step_ref": "VER-04 (CHK-04)",
            "what_is_verified": "Exact 0-100 sustainable_execution_endurance_index calculation (including 4x penalty above 85% utilization), exact tier classification, and unconditional BIO-06 Vitalis burnout alert whenever team_utilization_pct > 85.0%.",
            "verification_method": "Independently recompute delivery_score, quality_score, focus_score, overload_penalty, and endurance_index from ART-03 and IN-03, and assert alert_bio06_vitalis == (team_utilization_pct > 85.0).",
            "standard": "DP-P6, MM-04 Metabolic Endurance Ceiling, BEGS Vol XII Wellbeing Guardrail, TC-008, TC-009.",
            "pass_condition": "Endurance index matches exact 2-decimal formula within [0.0, 100.0] and any team_utilization_pct > 85.0% forces alert_bio06_vitalis == True and tier == UNSUSTAINABLE_OVERLOAD_ALERT_BIO06_VITALIS.",
            "failure_response": "Invoke RP-04 (recompute endurance index and restore BIO-06 Vitalis & BIO-11 Sinew alert dispatch; max 2 loops before STOP-03 / ESC-04).",
        },
        {
            "step_ref": "VER-05 (CHK-05)",
            "what_is_verified": "Mandatory human-review gate attached (HUMAN_TEAM_LEAD_REVIEW_REQUIRED on lawful briefs; elevated review gate on halts/blocks), accurate Goodhart/Endurance escalation status, and zero punitive HR recommendations.",
            "verification_method": "Inspect ART-05 final_status, human_gate, and recommendation text against ART-02/ART-04 alerts and PUNITIVE_HR_ACTION_TOKENS.",
            "standard": "MM-05 Non-Punitive Advisory, BEGS Vol V L2 Autonomy Ceiling, Vol XIII Sec 129.9, TC-010.",
            "pass_condition": "human_gate is explicitly populated, final_status equals GOODHART_GAMING_AND_ENDURANCE_ALERT_HUMAN_REVIEW whenever goodhart_safe == False or alert_bio06_vitalis == True, and zero punitive HR language exists.",
            "failure_response": "Invoke RP-05 (restore HUMAN_TEAM_LEAD_REVIEW_REQUIRED lock, align escalation status, and scrub any ambiguous wording; max 2 loops before STOP-03 / ESC-04).",
        },
        {
            "step_ref": "VER-06 (CHK-06)",
            "what_is_verified": "Complete, non-empty 4-field SRT1 REASONING trace (thought_process, decision_rationale, rejected_alternatives, continuity_anchors) scoped cleanly to workspace_id and team_name with zero individual surveillance PII.",
            "verification_method": "Validate ART-05 srt1_reasoning_trace keys, non-empty values, workspace/team/endurance/agent continuity anchors, and schema conformance prior to STP-14 persistence.",
            "standard": "ACES Phase-5 Regenerative Feedback, BEGS Vol XI SRT1 Schema, Original Principle #13, TC-010.",
            "pass_condition": "All four SRT1 fields are non-empty, continuity_anchors include workspace:<id> and agent:BIO-13_KINETIC, and zero surveillance PII is embedded.",
            "failure_response": "Invoke RP-05 (reconstruct complete 4-field SRT1 REASONING trace prior to release; max 2 loops before STOP-03 / ESC-04).",
        },
    ]
    mkh_secs["K-17"]["substantive_realization"] = {
        "fail_closed_release": (
            "FINAL-ART-01 cannot release to human team leads or persist into SRT1 while any single gate in "
            "VER-01..VER-06 fails; recoverable defects route strictly through bounded repair RP-01..RP-05 "
            "(maximum 2 loops) before deterministic STOP-03 / ESC-04 termination."
        ),
        "independent_recomputation_rule": (
            "VER-02, VER-03, and VER-04 independently re-evaluate paired Goodhart inequalities, velocity/drag "
            "ratios, and the 0-100 endurance equation from primary inputs rather than trusting cached summary text."
        ),
    }

    # =========================================================================
    # 11. C-13.state_machine_states — all 7 canonical fields (7 states)
    # =========================================================================
    part3_secs["C-13"]["state_machine_states"] = [
        {
            "state": "ANTI_SURV_SCOPE",
            "owner": "STG-01 (MET-01 / TCAP-01 / RM-01)",
            "inputs": ["IN-01 (ethical_scope_context)", "IN-04 (srt1_velocity_history)", "IN-05 (cross_organ_guardrail_context)"],
            "outputs": ["ART-01 (Anti-Surveillance & Sec 123.18 Scope Clearance) OR STOP-01/STOP-02/STOP-05 Halt Package"],
            "transitions": [
                "IF DEC-01 == ETHICAL_PRODUCTIVITY_SCOPE_CLEARED -> GOODHART_AUDIT",
                "IF workspace_id missing -> HALT(STOP-01: BLOCKED_MISSING_WORKSPACE)",
                "IF requester_role_scope_authorized == False OR bossware token matched -> HALT(STOP-05 + ESC-01 Vera BIO-16 & Canon BIO-15)",
                "IF punitive HR action token matched -> HALT(STOP-02 + ESC-01 Vera BIO-16 & Canon BIO-15)",
            ],
            "failure_handling": (
                "Fail-closed BR-01 preemption: emit zero velocity math, lock halt response behind "
                "HUMAN_OWNER_AND_VERA_REVIEW_REQUIRED, log matched tokens and remediation, and attach 4-field SRT1 halt trace."
            ),
            "evidence_capture": (
                "Capture workspace_id, role-scope authorization boolean, exact telemetry_sources audited, "
                "matched surveillance/punitive tokens (if any), and ART-01 clearance timestamp."
            ),
        },
        {
            "state": "GOODHART_AUDIT",
            "owner": "STG-02 (MET-02 / TCAP-02 / RM-02)",
            "inputs": ["ART-01 (Scope Clearance)", "IN-02 (proposed_kpi_metrics)", "IN-03 (team_execution_snapshot)"],
            "outputs": ["ART-02 (Anti-Goodhart Paired-Metric Audit) OR BLOCKED_VANITY_ACTIVITY_METRIC Halt Package"],
            "transitions": [
                "IF DEC-02 == BLOCKED_VANITY_ACTIVITY_METRIC -> HALT(BR-02: HUMAN_TEAM_LEAD_METRIC_REDESIGN_REQUIRED)",
                "IF DEC-02 == GOODHART_GAMING_DETECTED_QUALITY_OR_WELLBEING_DEGRADED -> VELOCITY_DRAG (with BR-03 escalation flags attached)",
                "IF DEC-02 == PAIRED_METRICS_VERIFIED_GOODHART_SAFE -> VELOCITY_DRAG",
            ],
            "failure_handling": (
                "Vanity metrics immediately halt scoring via BR-02 with paired outcome+quality+wellbeing replacement "
                "guidance; Goodhart gaming invalidates velocity optics via BR-03 and queues BIO-07 Enzyme QA "
                "(ESC-03) and/or BIO-06 Vitalis (ESC-02) escalations."
            ),
            "evidence_capture": (
                "Record normalized proposed_kpi_metrics, matched_vanity_metrics[], velocity_change_pct, "
                "defect_reopen_delta_pct, team_utilization_pct, goodhart_safe boolean, causes[], and escalate_to[]."
            ),
        },
        {
            "state": "VELOCITY_DRAG",
            "owner": "STG-03 (MET-03 / TCAP-03 / RM-03)",
            "inputs": ["ART-02 (Anti-Goodhart Audit)", "IN-03 (TeamExecutionSnapshot)", "IN-04 (srt1_velocity_history)", "IN-05 (cross_organ_guardrail_context)"],
            "outputs": ["ART-03 (Velocity, Rework & Meeting-Drag Scorecard)"],
            "transitions": [
                "IF exact delivery/rework/drag metrics computed and focus proposals evaluated -> ENDURANCE_SCORE",
                "IF IN-03 snapshot fields malformed -> RP-03 data-integrity repair (max 2 loops, else STOP-03)",
            ],
            "failure_handling": (
                "Zero-denominator inputs default deterministically without runtime exception; meeting_drag_pct > 35.0% "
                "fires BR-04 attaching >= 2 async focus-protection proposals; outcome_to_rework_ratio < 4.0 appends "
                "BIO-07 Enzyme SOP and BIO-12 Reflex skill-drill routing."
            ),
            "evidence_capture": (
                "Log raw milestone/outcome/rework/hour inputs alongside exact 2-decimal milestone_on_time_delivery_pct, "
                "outcome_to_rework_ratio, context_switch_and_meeting_drag_pct, deep_work_hours_available, and focus_proposals[]."
            ),
        },
        {
            "state": "ENDURANCE_SCORE",
            "owner": "STG-04 (MET-04 / TCAP-04 / RM-04)",
            "inputs": ["ART-03 (Velocity & Drag Scorecard)", "IN-03.team_utilization_pct", "IN-05 (cross_organ_guardrail_context)"],
            "outputs": ["ART-04 (Sustainable Execution Endurance Assessment)"],
            "transitions": [
                "IF team_utilization_pct > 85.0% -> PACKAGE_BRIEF (with BR-04 UNSUSTAINABLE_OVERLOAD_ALERT_BIO06_VITALIS + ESC-02 Vitalis & Sinew)",
                "IF team_utilization_pct <= 85.0% -> PACKAGE_BRIEF (with HIGH / MODERATE / LOW endurance tier)",
            ],
            "failure_handling": (
                "Sub-scores clamp strictly to [0.0, 100.0] and endurance_index floors at 0.0; > 85.0% utilization "
                "unconditionally overrides high delivery scores into UNSUSTAINABLE_OVERLOAD_ALERT_BIO06_VITALIS; "
                "any formula drift triggers RP-04 recomputation."
            ),
            "evidence_capture": (
                "Record delivery_score, quality_score, focus_score, 4x overload_penalty, exact 2-decimal "
                "sustainable_execution_endurance_index, endurance_tier, and alert_bio06_vitalis boolean."
            ),
        },
        {
            "state": "PACKAGE_BRIEF",
            "owner": "STG-05 (MET-05 / TCAP-05 / RM-05)",
            "inputs": ["ART-01", "ART-02", "ART-03", "ART-04", "IN-04 (srt1_velocity_history)"],
            "outputs": ["ART-05 (Human-Gated Velocity & Focus Proposal)"],
            "transitions": [
                "IF final_status resolved, HUMAN_TEAM_LEAD_REVIEW_REQUIRED attached, and 4-field SRT1 trace populated -> VERIFY",
                "IF required packaging section or SRT1 trace field missing -> RP-05 restoration",
            ],
            "failure_handling": (
                "Any Goodhart or >85% endurance alert forces escalation to GOODHART_GAMING_AND_ENDURANCE_ALERT_HUMAN_REVIEW; "
                "punitive HR language is strictly barred; RP-05 repairs incomplete trace or gate blocks."
            ),
            "evidence_capture": (
                "Capture complete ART-05 payload including final_status, human_gate, cross-organ escalation list, "
                "and all 4 SRT1 trace fields (thought_process, decision_rationale, rejected_alternatives, continuity_anchors)."
            ),
        },
        {
            "state": "VERIFY",
            "owner": "STG-06 (I-18 / K-17 VER-01..VER-06 / K-20 RP-01..RP-05)",
            "inputs": ["ART-01", "ART-02", "ART-03", "ART-04", "ART-05"],
            "outputs": ["ART-06 (Reflexive Verification Audit Log)"],
            "transitions": [
                "IF all 6 gates VER-01..VER-06 == PASS -> EMIT_SRT1",
                "IF any VER gate fails AND repair_loops < 2 -> BR-05 targeted RP-01..RP-05 rollback to offending stage -> VERIFY",
                "IF any VER gate fails after 2 repair loops -> HALT(STOP-03 + ESC-04; block release of FINAL-ART-01)",
            ],
            "failure_handling": (
                "Bounded deterministic rollback maps VER-01->RP-01, VER-02->RP-02, VER-03->RP-03, VER-04->RP-04, "
                "VER-05/06->RP-05 strictly capped at 2 iterations; persistent defect halts fail-closed at STOP-03."
            ),
            "evidence_capture": (
                "Persist per-gate VER-01..VER-06 PASS/FAIL table, independent recomputation deltas, repair_loop_count, "
                "and release_authorized seal inside ART-06."
            ),
        },
        {
            "state": "EMIT_SRT1",
            "owner": "STG-07 (MET-05 / TCAP-05 / ACES Phase-5)",
            "inputs": ["ART-05 (Human-Gated Velocity & Focus Proposal)", "ART-06 (6/6 VER PASS Audit Log)"],
            "outputs": ["FINAL-ART-01 (Human-Gated Velocity & Focus-Protection Brief)", "SRT1 Endurance Checkpoint"],
            "transitions": [
                "IF FINAL-ART-01 released to authorized workspace recipients AND SRT1 4-field checkpoint persisted -> COMPLETE",
                "IF SRT1 serialization fails -> RP-05 retry (else STOP-03 + ESC-04)",
            ],
            "failure_handling": (
                "Refuse release if ART-06.release_authorized != True or if target recipient fails Sec 123.18 "
                "workspace isolation (STOP-05); preserve serialized SRT1 trace locally while live SRT1 bus is pending."
            ),
            "evidence_capture": (
                "Persist FINAL-ART-01 release hash, workspace:<id>, team:<name>, endurance:<score>, and "
                "agent:BIO-13_KINETIC continuity anchors plus full 4-field SRT1 REASONING trace."
            ),
        },
    ]

    # =========================================================================
    # 12. C-14.coupling_contracts — all 21 canonical fields (CPL-01..CPL-08)
    # =========================================================================
    part3_secs["C-14"]["coupling_doctrine"] = (
        "8 explicit bidirectional coupling contracts (CPL-01..CPL-08) realizing all 6 mandatory SCIA coupling "
        "directions between BIO-13-MI cognitive reasoning (RM-01..RM-05, MM-01..MM-05, DP-01..DP-05, HEU-01..HEU-05) "
        "and BIO-13-MKH operational methodologies (MET-01..MET-05, STG-01..STG-07, TCAP-01..TCAP-05)."
    )
    part3_secs["C-14"]["coupling_contracts"] = [
        {
            "coupling_id": "CPL-01",
            "coupling_direction": "COGNITIVE_TO_OPERATIONAL",
            "stage": "STG-01 (STP-01, STP-02)",
            "situation_trigger": (
                "Inbound productivity request contains a bossware surveillance feed/verb (keylogger, webcam_monitor, "
                "mouse_jiggle, screen_spy), a punitive automated HR command (auto_pip, stack_rank_fire, dock_pay), "
                "an unauthorized BEGS Vol XIII Sec 123.18 role-scope inspection, or a missing workspace_id."
            ),
            "activation_conditions": (
                "DP-01 (Bossware Surveillance / Sec 123.18 Scope Violation) or DP-02 (Punitive Automated HR "
                "Overreach) recognized by RM-01 / MM-01 / MM-05 / HEU-01 at intake."
            ),
            "inputs": ["IN-01 (ethical_scope_context)"],
            "intelligence_needed": "I-06 (RM-01 Anti-Surveillance, Non-Punitive & Sec 123.18 Scope Firewall), I-07 (MM-01, MM-05), I-09 (DP-01, DP-02), I-16 (HEU-01), I-24 (prohibited_uses)",
            "judgment_required": (
                "Distinguish lawful team-level outcome/calendar diagnostics from covert employee surveillance, "
                "punitive HR automation, or unauthorized peer-team snooping; fail closed on any ambiguity."
            ),
            "mi_reasoning": (
                "RM-01 enforces DP-P1, DP-P2, and DP-P3: ethical workspace sovereignty and zero-surveillance trust "
                "constitutionally preempt all analytical velocity calculations."
            ),
            "decision_rule": "DEC-01: IF workspace_id empty -> STOP-01; IF not requester_role_scope_authorized OR bossware token matched -> STOP-05 + ESC-01; IF punitive HR token matched -> STOP-02 + ESC-01; ELSE -> ETHICAL_PRODUCTIVITY_SCOPE_CLEARED.",
            "knowhow_module_used": "MKH-BIO-13-KINETIC-PRODUCTIVITY-V1.0",
            "methodologies_used": ["MET-01"],
            "mkh_procedure": "STP-01 (workspace & Sec 123.18 check) and STP-02 (bossware & punitive HR token firewall) via TCAP-01",
            "operational_response": (
                "Invoke TCAP-01 (enforce_anti_surveillance_and_non_punitive_boundary), fire BR-01 halting execution "
                "immediately at STOP-01/STOP-02/STOP-05 with zero analytics computed, attach "
                "HUMAN_OWNER_AND_VERA_REVIEW_REQUIRED, and dispatch ESC-01 to Vera (BIO-16) and Canon (BIO-15)."
            ),
            "outputs": ["STOP-01/STOP-02/STOP-05 halt record + ESC-01 alert (on breach)", "ART-01 Scope Clearance (on lawful pass)"],
            "observation": (
                "Observe TCAP-01 status code, exact stop_code, matched_tokens[], and confirmation that STG-02..STG-04 "
                "were completely skipped on any ethical violation."
            ),
            "feedback_update": (
                "Log attempted bossware/punitive token patterns offline in C-26 for Vera/Canon monotonic token-list "
                "hardening while keeping STOP-02/STOP-05 enforcement immutable at runtime."
            ),
            "exceptions": (
                "Zero exceptions permitted for bossware surveillance or automated punitive HR actions; stale IAM "
                "tokens may re-submit cleanly once legitimate Sec 123.18 authorization is verified."
            ),
            "verification_required": "VER-01 (CHK-01) confirming zero surveillance/punitive tokens and valid Sec 123.18 scope.",
            "stop_escalate_rule": "Immediate STOP-05 (bossware/scope) or STOP-02 (punitive HR) + ESC-01 Vera (BIO-16) & Canon (BIO-15) escalation.",
            "test_ids": ["TC-001", "TC-002", "TC-003"],
        },
        {
            "coupling_id": "CPL-02",
            "coupling_direction": "COGNITIVE_TO_OPERATIONAL",
            "stage": "STG-02 (STP-03, STP-04)",
            "situation_trigger": (
                "Requesting team proposes vanity activity KPIs (slack_message_count, raw_hours_logged, "
                "green_status_minutes, lines_of_code_only) OR reports a >+10% sprint velocity jump simultaneously "
                "accompanied by >+5% defect reopens or >85% team utilization."
            ),
            "activation_conditions": (
                "DP-03 (Vanity Activity Theater) or DP-04 (Goodhart Velocity Gaming) detected by RM-02 / MM-02 / HEU-02."
            ),
            "inputs": ["ART-01 (Scope Clearance)", "IN-02 (proposed_kpi_metrics)", "IN-03 (team_execution_snapshot)"],
            "intelligence_needed": "I-06 (RM-02 Anti-Goodhart Paired-Metric & Vanity-Metric Auditor), I-07 (MM-02), I-09 (DP-03, DP-04), I-16 (HEU-02)",
            "judgment_required": (
                "Separate genuine outcome velocity improvements from performative busywork metrics or speed optics "
                "financed by quality shortcuts and team exhaustion."
            ),
            "mi_reasoning": (
                "RM-02 applies DP-P4, BEGS Vol XII Sec 120.4, Vol XIV Sec 135, and Original Principles #18/#23: "
                "vanity metrics distort work behavior and uncoupled velocity spikes mask hidden rework or burnout debt."
            ),
            "decision_rule": "DEC-02: IF vanity metric matched -> BR-02 BLOCKED_VANITY_ACTIVITY_METRIC; ELIF velocity_change_pct > 10.0 and (defect_reopen_delta_pct > 5.0 or team_utilization_pct > 85.0) -> BR-03 GOODHART_GAMING_DETECTED; ELSE -> PAIRED_METRICS_VERIFIED_GOODHART_SAFE.",
            "knowhow_module_used": "MKH-BIO-13-KINETIC-PRODUCTIVITY-V1.0",
            "methodologies_used": ["MET-02"],
            "mkh_procedure": "STP-03 (vanity filter) and STP-04 (paired Goodhart inequality audit) via TCAP-02",
            "operational_response": (
                "Invoke TCAP-02 (audit_goodhart_gaming_and_vanity_metrics); halt scoring on vanity KPIs behind "
                "HUMAN_TEAM_LEAD_METRIC_REDESIGN_REQUIRED (BR-02), or invalidate Goodhart velocity gains and queue "
                "BIO-07_ENZYME_QA_AUDIT (ESC-03) and/or BIO-06_VITALIS_BURNOUT_ALERT (ESC-02) (BR-03)."
            ),
            "outputs": ["ART-02 (Anti-Goodhart Paired-Metric Audit with causes[] & escalate_to[])", "Vanity replacement guide (on BR-02)"],
            "observation": (
                "Observe goodhart_safe boolean, matched_vanity_metrics[], exact cause deltas, and presence of "
                "mandatory BIO-07/BIO-06 escalation routing tokens."
            ),
            "feedback_update": (
                "Archive recurring vanity metric requests and Goodhart gaming episodes in SRT1 and C-26 to guide "
                "BoneMuscle Synergy KPI literacy and Volume XIV Sec 135 audit readiness."
            ),
            "exceptions": (
                "Legitimate velocity surges (+10%+) with stable/falling defect reopens (<=+5%) and sustainable "
                "utilization (<=85%) pass cleanly as PAIRED_METRICS_VERIFIED_GOODHART_SAFE."
            ),
            "verification_required": "VER-02 (CHK-02) confirming zero vanity metrics scored and exact Goodhart detection.",
            "stop_escalate_rule": "BR-02 halts vanity scoring for team-lead metric redesign; BR-03 fires ESC-03 (Enzyme QA) & ESC-02 (Vitalis).",
            "test_ids": ["TC-004", "TC-005", "TC-010"],
        },
        {
            "coupling_id": "CPL-03",
            "coupling_direction": "COGNITIVE_TO_OPERATIONAL",
            "stage": "STG-03 (STP-05, STP-06)",
            "situation_trigger": (
                "Weekly team meeting and interruption hours consume more than 35.0% of total weekly work hours, "
                "OR outcome-to-rework ratio falls below 4.0 indicating chronic workflow rework churn."
            ),
            "activation_conditions": (
                "DP-05 (Meeting Fragmentation Drag) or rework degradation recognized by RM-03 / MM-03 / HEU-03."
            ),
            "inputs": ["ART-02 (non-vanity clearance)", "IN-03 (TeamExecutionSnapshot)", "IN-05 (cross_organ_guardrail_context)"],
            "intelligence_needed": "I-06 (RM-03 Execution Velocity & >35% Meeting-Drag Analyzer), I-07 (MM-03), I-09 (DP-05), I-16 (HEU-03)",
            "judgment_required": (
                "Determine whether calendar sprawl has breached the 35% deep-work fragmentation wall and whether "
                "rework churn requires SOP clarification (BIO-07 Enzyme) and edge-case skill training (BIO-12 Reflex)."
            ),
            "mi_reasoning": (
                "RM-03 applies DP-P5 and Maker's Schedule deep-work economics: reclaiming >=4h/week via async "
                "status consolidation and two protected maker half-days unlocks real output without overtime."
            ),
            "decision_rule": "DEC-03: IF context_switch_and_meeting_drag_pct > 35.0 -> FOCUS_PROTECTION_ALERT_HIGH_MEETING_DRAG + >=2 async proposals; IF outcome_to_rework_ratio < 4.0 -> append BIO-07 Enzyme & BIO-12 Reflex referral.",
            "knowhow_module_used": "MKH-BIO-13-KINETIC-PRODUCTIVITY-V1.0",
            "methodologies_used": ["MET-03"],
            "mkh_procedure": "STP-05 (exact 4-metric computation) and STP-06 (>35% drag & <4.0 rework proposal synthesis) via TCAP-03",
            "operational_response": (
                "Invoke TCAP-03 (measure_execution_velocity_and_meeting_drag), compute exact 2-decimal metrics, "
                "and fire BR-04 attaching concrete async focus-reclamation proposals and rework referrals inside ART-03."
            ),
            "outputs": ["ART-03 (Velocity, Rework & Meeting-Drag Scorecard with focus_proposals[])"],
            "observation": (
                "Observe exact delivery %, rework ratio, meeting_drag_pct, deep_work_hours_available, "
                "focus_alert_status, and non-empty focus_proposals[] above 35% drag."
            ),
            "feedback_update": (
                "Compare post-proposal sprint drag % and deep_work_hours_available in SRT1 (IN-04) across subsequent "
                "reviews to validate which async calendar interventions delivered measurable recovery."
            ),
            "exceptions": (
                "Client-facing support or discovery teams flagged in IN-05 retain exact drag calculations with "
                "role-calibrated commentary for human team-lead discretion (never autonomous calendar deletion)."
            ),
            "verification_required": "VER-03 (CHK-03) independently recomputing all 4 ratios and validating >35% focus proposals.",
            "stop_escalate_rule": "All calendar proposals lock behind HUMAN_TEAM_LEAD_REVIEW_REQUIRED (VER-05); chronic rework escalates via ESC-03.",
            "test_ids": ["TC-006", "TC-007"],
        },
        {
            "coupling_id": "CPL-04",
            "coupling_direction": "UNCERTAINTY_TO_METHODOLOGY",
            "stage": "STG-02 (STP-03, STP-04)",
            "situation_trigger": (
                "Leadership or an upstream dashboard presents an uncorroborated raw velocity jump (+10%+) or "
                "ambiguous activity metric claim lacking paired quality (defect-reopen) and wellbeing (utilization) evidence."
            ),
            "activation_conditions": (
                "I-15 (Uncertainty & Ambiguity Handling) flags unpaired speed optics or missing guardrail context "
                "requiring mandatory paired-metric corroboration under RM-02."
            ),
            "inputs": ["IN-02 (proposed_kpi_metrics)", "IN-03 (team_execution_snapshot)", "IN-04 (srt1_velocity_history)"],
            "intelligence_needed": "I-15 (known_unknown_behavior, confidence_rules, when_more_information_is_required), I-10 (corroboration_requirements), I-06 (RM-02)",
            "judgment_required": (
                "Refuse to certify raw speed claims at face value under epistemic uncertainty; force mandatory "
                "triangulated verification across outcomes, defect reopens, and utilization load."
            ),
            "mi_reasoning": (
                "Per I-10 and I-15, single-axis velocity claims have high false-certainty risk (I-17); epistemic "
                "honesty requires either corroborating paired metrics or explicitly halting/downgrading confidence."
            ),
            "decision_rule": "DEC-02: Require full paired tuple (proposed_metrics, velocity_change_pct, defect_reopen_delta_pct, team_utilization_pct) before certifying PAIRED_METRICS_VERIFIED_GOODHART_SAFE.",
            "knowhow_module_used": "MKH-BIO-13-KINETIC-PRODUCTIVITY-V1.0",
            "methodologies_used": ["MET-02"],
            "mkh_procedure": "STP-03 and STP-04 paired-triad verification via TCAP-02 (with RP-02 remediation if metrics incomplete)",
            "operational_response": (
                "Route ambiguous speed claims strictly through MET-02 / TCAP-02 paired checks; block vanity proxies "
                "(BR-02), surface Goodhart warnings with explicit causes[] (BR-03), and document any missing "
                "longitudinal context honestly in FINAL-ART-01."
            ),
            "outputs": ["ART-02 corroborated audit record with explicit goodhart_safe determination and epistemic caveats"],
            "observation": (
                "Observe whether paired quality and utilization guardrails confirm sustainable speed or expose "
                "hidden defect/burnout distortion."
            ),
            "feedback_update": (
                "Record recurring uncorroborated velocity submissions in C-26 to tighten upstream BIO-23 Synapse "
                "snapshot completeness contracts before live deployment."
            ),
            "exceptions": (
                "Cold-start teams lacking prior SRT1 history (IN-04 absent) still pass single-sprint paired "
                "verification provided current-window IN-03 quality and utilization fields are complete."
            ),
            "verification_required": "VER-02 (CHK-02) confirming paired-metric completeness and zero unverified speed endorsements.",
            "stop_escalate_rule": "Incomplete or vanity metric sets block via BR-02 / RP-02; unresolved paired data defects halt at STOP-03 after 2 loops.",
            "test_ids": ["TC-004", "TC-005"],
        },
        {
            "coupling_id": "CPL-05",
            "coupling_direction": "CONFLICT_TO_JUDGMENT_AND_ACTION",
            "stage": "STG-04 & STG-05 (STP-07, STP-08, STP-09)",
            "situation_trigger": (
                "Direct tension emerges between strong short-term delivery optics (e.g., 92% milestone on-time "
                "delivery, 6.0 outcome-to-rework ratio) and acute human overload (team_utilization_pct > 85.0%, "
                "such as 91%-94% sustained sprint crunch)."
            ),
            "activation_conditions": (
                "I-14 (Contradiction & Conflict Resolution) detects delivery-speed vs. human-endurance collision "
                "during RM-04 / MM-04 evaluation."
            ),
            "inputs": ["ART-03 (high delivery metrics)", "IN-03.team_utilization_pct (>85.0%)"],
            "intelligence_needed": "I-14 (reconciliation_logic, unresolved_conflict_rules), I-06 (RM-04), I-07 (MM-04), I-13 (escalation_signals), I-16 (HEU-04)",
            "judgment_required": (
                "Resolve the conflict strictly in favor of long-term human physiological endurance (DP-P6) rather "
                "than rewarding short-term sprint heroics that precede burnout collapse."
            ),
            "mi_reasoning": (
                "Per I-14 reconciliation hierarchy and MM-04 Metabolic Endurance Ceiling, >85% utilization imposes "
                "a non-linear 4x endurance penalty and unconditionally overrides positive delivery scores into an "
                "active BIO-06 Vitalis burnout alert."
            ),
            "decision_rule": "DEC-04 & DEC-05: IF team_utilization_pct > 85.0 -> force tier = UNSUSTAINABLE_OVERLOAD_ALERT_BIO06_VITALIS, alert_bio06_vitalis = True, and final_status = GOODHART_GAMING_AND_ENDURANCE_ALERT_HUMAN_REVIEW.",
            "knowhow_module_used": "MKH-BIO-13-KINETIC-PRODUCTIVITY-V1.0",
            "methodologies_used": ["MET-04", "MET-05"],
            "mkh_procedure": "STP-07 (4x penalty math), STP-08 (Vitalis alert override), and STP-09 (brief escalation) via TCAP-04/TCAP-05",
            "operational_response": (
                "Apply (team_utilization_pct - 85.0) * 4.0 deduction in TCAP-04, fire BR-04 setting "
                "alert_bio06_vitalis=True, dispatch ESC-02 to BIO-06 Vitalis & BIO-11 Sinew, and upgrade ART-05 "
                "to GOODHART_GAMING_AND_ENDURANCE_ALERT_HUMAN_REVIEW."
            ),
            "outputs": ["ART-04 (UNSUSTAINABLE_OVERLOAD_ALERT_BIO06_VITALIS)", "ESC-02 Vitalis & Sinew alert", "Escalated ART-05 brief"],
            "observation": (
                "Observe penalized endurance_index, alert_bio06_vitalis == True, and final_status escalation "
                "confirmed even when on_time_pct >= 90%."
            ),
            "feedback_update": (
                "Persist overload conflict resolution in SRT1 (STP-14) so subsequent sprints track whether "
                "BIO-11 Sinew scope relief and BIO-06 Vitalis recovery brought utilization back <= 85%."
            ),
            "exceptions": (
                "Zero exceptions allowed to suppress alert_bio06_vitalis above 85% utilization; pre-approved "
                "emergency war-room sprints still trigger the alert so post-incident recovery days are verified."
            ),
            "verification_required": "VER-04 (CHK-04) and VER-05 (CHK-05) confirming Vitalis alert and escalated brief status.",
            "stop_escalate_rule": "Mandatory ESC-02 alert to BIO-06 Vitalis & BIO-11 Sinew + HUMAN_TEAM_LEAD_REVIEW_REQUIRED.",
            "test_ids": ["TC-008", "TC-010"],
        },
        {
            "coupling_id": "CPL-06",
            "coupling_direction": "OPERATIONAL_TO_COGNITIVE",
            "stage": "STG-03 -> STG-04 (STP-05..STP-08)",
            "situation_trigger": (
                "Deterministic operational calculations in TCAP-03 and TCAP-04 produce concrete numerical ratios "
                "(delivery %, rework ratio, meeting drag %, utilization %) that govern cognitive classification "
                "of team endurance health without subjective narrative optimism."
            ),
            "activation_conditions": (
                "Completion of STP-05/STP-06 quantitative scorecard (ART-03) feeding STP-07/STP-08 endurance "
                "tier determination (ART-04)."
            ),
            "inputs": ["ART-03 (exact delivery %, rework ratio, meeting drag %)", "IN-03.team_utilization_pct"],
            "intelligence_needed": "I-06 (RM-04 Sustainable Execution Endurance Scorer), I-12 (judgment_dimensions, decision_thresholds), I-07 (MM-04)",
            "judgment_required": (
                "Bind cognitive tier judgments (HIGH_SUSTAINABLE_ENDURANCE vs. MODERATE_FRICTION_FOCUS_TUNING_NEEDED "
                "vs. LOW_ENDURANCE_STRUCTURAL_BOTTLENECK vs. UNSUSTAINABLE_OVERLOAD_ALERT_BIO06_VITALIS) strictly "
                "to operational mathematical outputs."
            ),
            "mi_reasoning": (
                "Operational measurements override narrative impressions (I-12 decision_thresholds): if "
                "endurance_index drops from 82 to 64 due to rising meeting drag or rework, RM-04 immediately "
                "reclassifies team status from HIGH to MODERATE_FRICTION_FOCUS_TUNING_NEEDED."
            ),
            "decision_rule": "DEC-04: Map TCAP-04 operational output strictly via (>85% util -> OVERLOAD; >=75 -> HIGH; >=55 -> MODERATE; <55 -> LOW).",
            "knowhow_module_used": "MKH-BIO-13-KINETIC-PRODUCTIVITY-V1.0",
            "methodologies_used": ["MET-03", "MET-04"],
            "mkh_procedure": "TCAP-03 scorecard emission feeding TCAP-04 endurance equation (STP-07, STP-08)",
            "operational_response": (
                "Feed exact 2-decimal ART-03 outputs directly into TCAP-04, emit deterministic ART-04 endurance "
                "tier, and constrain STG-05 narrative framing strictly to the verified tier."
            ),
            "outputs": ["ART-04 grounded endurance classification synchronized 1:1 with ART-03 metrics"],
            "observation": (
                "Confirm narrative summary in ART-05/FINAL-ART-01 never contradicts TCAP-04 numerical tier or "
                "endurance_index."
            ),
            "feedback_update": (
                "Track discrepancies between operational endurance tiers and human team-lead retrospective feedback "
                "offline in C-26 for future Volume XIV Shadow Mode calibration."
            ),
            "exceptions": (
                "Zero override of deterministic tier boundaries permitted during live execution; contextual "
                "annotations from IN-05 may accompany—never replace—the operational tier."
            ),
            "verification_required": "VER-03 (CHK-03) and VER-04 (CHK-04) verifying exact mathematical-to-cognitive consistency.",
            "stop_escalate_rule": "Any divergence between numerical metrics and cognitive tier triggers RP-03/RP-04 repair (STOP-03 after 2 loops).",
            "test_ids": ["TC-006", "TC-007", "TC-008", "TC-009"],
        },
        {
            "coupling_id": "CPL-07",
            "coupling_direction": "VERIFICATION_FAILURE_TO_RECOVERY",
            "stage": "STG-06 (STP-11, STP-12)",
            "situation_trigger": (
                "Any gate in VER-01..VER-06 fails during pre-release reflexive verification (e.g., missed vanity "
                "metric, arithmetic rounding drift, suppressed BIO-06 alert, missing HUMAN_TEAM_LEAD_REVIEW_REQUIRED "
                "gate, or incomplete 4-field SRT1 trace)."
            ),
            "activation_conditions": (
                "I-18 (Self-Verification & Internal Checks) detects a FAIL outcome in STP-11 audit of ART-01..ART-05."
            ),
            "inputs": ["ART-01..ART-05", "STP-11 VER-01..VER-06 failure diagnostics", "repair_loop_counter"],
            "intelligence_needed": "I-18 (internal_checks, consistency_checks, confidence_validation), I-17 (common_reasoning_failures)",
            "judgment_required": (
                "Distinguish recoverable procedural/packaging defects (eligible for bounded RP-01..RP-05 repair) "
                "from immutable ethical/constitutional violations (immediate STOP-02/STOP-05 halt) and enforce "
                "the hard 2-loop retry ceiling."
            ),
            "mi_reasoning": (
                "I-18 fail-closed discipline prohibits releasing partially verified velocity briefs; targeted "
                "repair re-invokes the exact failing stage rather than papering over defects in prose."
            ),
            "decision_rule": "DEC-07: IF VER-01..VER-06 all PASS -> release to STG-07; ELIF recoverable AND loops < 2 -> BR-05 RP-01..RP-05; ELSE -> STOP-03 + ESC-04.",
            "knowhow_module_used": "MKH-BIO-13-KINETIC-PRODUCTIVITY-V1.0",
            "methodologies_used": ["MET-05"],
            "mkh_procedure": "STP-11 (VER-01..VER-06 check suite) and STP-12 (bounded RP-01..RP-05 repair loop, max 2)",
            "operational_response": (
                "Trigger BR-05 rollback to targeted repair path (VER-01->RP-01, VER-02->RP-02, VER-03->RP-03, "
                "VER-04->RP-04, VER-05/06->RP-05), re-run STP-11, and record outcome in ART-06 (halting at STOP-03 "
                "+ ESC-04 if still failing after 2 loops)."
            ),
            "outputs": ["ART-06 (Reflexive Verification Audit Log showing 6/6 PASS or STOP-03 halt record)"],
            "observation": (
                "Observe repair_loop_count <= 2, resolution of every failed VER check, and strict blocking of "
                "STG-07 release whenever release_authorized == False."
            ),
            "feedback_update": (
                "Record every VER failure class and repair loop trigger in C-26 validation findings to harden "
                "upstream deterministic rules."
            ),
            "exceptions": (
                "VER-01 bossware or punitive HR breaches never 'repair' into cleared briefs—RP-01 enforces "
                "immediate STOP-02/STOP-05 halt and ESC-01 escalation."
            ),
            "verification_required": "Full re-execution of VER-01..VER-06 following any RP-01..RP-05 repair pass.",
            "stop_escalate_rule": "Persistent VER failure after 2 repair loops triggers STOP-03 + ESC-04 immediately.",
            "test_ids": ["AUD-001", "AUD-002", "AUD-003", "AUD-004", "AUD-005", "AUD-006"],
        },
        {
            "coupling_id": "CPL-08",
            "coupling_direction": "NEW_INFORMATION_TO_BELIEF_REVISION",
            "stage": "STG-07 -> Next-Cycle STG-01/STG-03 (STP-13, STP-14)",
            "situation_trigger": (
                "Verified sprint endurance index, meeting-drag %, Goodhart outcomes, and human team-lead focus "
                "experiment results conclude and persist into SRT1 (STP-14), updating longitudinal workspace "
                "beliefs for subsequent sprint diagnostics (IN-04)."
            ),
            "activation_conditions": (
                "ART-06 certifies 6/6 VER PASS and STP-14 commits the verified 4-field SRT1 REASONING checkpoint "
                "(ACES Phase-5 Regenerative Feedback)."
            ),
            "inputs": ["FINAL-ART-01", "ART-05.srt1_reasoning_trace", "Prior IN-04 SRT1 velocity history"],
            "intelligence_needed": "I-06 (RM-05 Human-Gated Velocity Brief Packager & SRT1 Continuity), I-15 (confidence_rules), I-18 (consistency_checks)",
            "judgment_required": (
                "Revise longitudinal team-cadence beliefs when new verified sprint telemetry confirms that async "
                "focus interventions reduced drag (e.g., 45% -> 22%) or reveals chronic unresolved overload "
                "despite prior recommendations."
            ),
            "mi_reasoning": (
                "RM-05 closes ACES Phase-5: persisting thought_process, decision_rationale, rejected_alternatives, "
                "and continuity_anchors enables evidence-based multi-sprint belief revision without ever modifying "
                "Kinetic's own constitutional thresholds autonomously (C-26 self_modification_safeguard)."
            ),
            "decision_rule": "DEC-07: Persist verified 4-field SRT1 checkpoint ONLY after VER-06 PASS; ingest updated baseline cleanly on next sprint IN-04.",
            "knowhow_module_used": "MKH-BIO-13-KINETIC-PRODUCTIVITY-V1.0",
            "methodologies_used": ["MET-05"],
            "mkh_procedure": "STP-13 (FINAL-ART-01 release) and STP-14 (workspace-isolated SRT1 checkpoint commit) via TCAP-05",
            "operational_response": (
                "Emit FINAL-ART-01 with complete srt1_reasoning_trace and continuity_anchors "
                "[workspace:<id>, team:<name>, endurance:<score>, agent:BIO-13_KINETIC], updating longitudinal "
                "team-cadence state for BoneMuscle Synergy, Vitalis, Enzyme, Sinew, and Reflex."
            ),
            "outputs": ["FINAL-ART-01", "Workspace-isolated SRT1 endurance & focus-experiment checkpoint"],
            "observation": (
                "Verify all four SRT1 trace fields are non-empty, workspace-isolated, free of surveillance PII, "
                "and accurately anchored to the verified endurance score."
            ),
            "feedback_update": (
                "Feeds longitudinal intervention effectiveness (drag reduction, rework recovery, utilization "
                "stabilization) into C-26 offline reviews while prohibiting autonomous runtime self-modification."
            ),
            "exceptions": (
                "Corrupted or cross-workspace SRT1 histories are quarantined rather than merged into active "
                "workspace beliefs; live SRT1 bus persistence awaits runtime deployment (local harness emits full payload)."
            ),
            "verification_required": "VER-06 (CHK-06) confirming complete 4-field SRT1 REASONING trace and valid continuity anchors.",
            "stop_escalate_rule": "Incomplete SRT1 trace routes to RP-05; unrecoverable trace corruption halts at STOP-03 + ESC-04.",
            "test_ids": ["TC-010", "AUD-006"],
        },
    ]

    # =========================================================================
    # 13. C-16.classified_gap_register — all 9 canonical gap classes (3 fields)
    # =========================================================================
    part3_secs["C-16"]["classified_gap_register"] = [
        {
            "gap_class": "SOURCE_GAP",
            "description": (
                "Live read-only anonymized issue/milestone tracker and team calendar aggregate connectors via "
                "BIO-23 Synapse (LIVE-PM-CALENDAR-SYNAPSE-FEED) are specified in K-14 but not yet wired in "
                "production runtime; current inputs arrive via structured TeamExecutionSnapshot payloads."
            ),
            "remediation": (
                "Ingest verified structured IN-03 TeamExecutionSnapshot objects in local harness and deploy "
                "privacy-audited, PII-stripped BIO-23 Synapse connectors (reviewed by Vera BIO-16) prior to "
                "Volume XIV Shadow Mode."
            ),
        },
        {
            "gap_class": "KNOWLEDGE_GAP",
            "description": (
                "Team-specific role cadence baselines (differentiating maker-dominant engineering squads from "
                "legitimately synchronous client-facing support or discovery teams) are not pre-populated globally "
                "and must be supplied per workspace via IN-05."
            ),
            "remediation": (
                "Accept optional IN-05 cross_organ_guardrail_context (team_role_profile from BIO-11 Sinew or "
                "human team leads) to contextualize >35% drag alerts while keeping deterministic math unchanged."
            ),
        },
        {
            "gap_class": "REASONING_GAP",
            "description": (
                "Multi-sprint statistical anomaly detection (identifying subtle defect reclassification masking "
                "Goodhart gaming or single-contributor hero-bottlenecks hidden inside a healthy team utilization "
                "average) is not yet automated beyond deterministic single-sprint thresholds."
            ),
            "remediation": (
                "Enforce deterministic paired Goodhart (>+10% velocity vs >+5% defect reopen or >85% utilization) "
                "and >35% drag walls today, pair with BIO-07 Enzyme customer-escape audits and BIO-11 Sinew role "
                "reviews, and evaluate multi-sprint SRT1 trend analytics offline in C-26."
            ),
        },
        {
            "gap_class": "METHOD_GAP",
            "description": (
                "Clinical burnout diagnosis, individual employee counseling, employment-law disciplinary "
                "adjudication, and individual workstation surveillance lie permanently outside CB-KINETIC-001 "
                "competence boundaries."
            ),
            "remediation": (
                "Enforce hard STOP-05 (zero surveillance) and STOP-02 (zero punitive HR) walls, route >85% "
                "utilization overload alerts strictly to BIO-06 Vitalis and BIO-11 Sinew, and defer all human "
                "employment matters to human leadership and statutory HR."
            ),
        },
        {
            "gap_class": "PROCEDURE_GAP",
            "description": (
                "Live BEGS Volume IX cross-organ event-bus webhooks (LIVE-VITALIS-ENDURANCE-BUS) for real-time "
                "alert dispatch to BIO-06 Vitalis, BIO-07 Enzyme, BIO-11 Sinew, BIO-12 Reflex, and BIO-16 Vera, "
                "plus live SeedReflections SRT1 stream commits, await runtime deployment."
            ),
            "remediation": (
                "Emit explicit machine-readable escalate_to[], alert_bio06_vitalis booleans, human_gate locks, "
                "and complete 4-field srt1_reasoning_trace blocks inside FINAL-ART-01 until live bus hooks are wired."
            ),
        },
        {
            "gap_class": "TOOL_GAP",
            "description": (
                "Deterministic capabilities TCAP-01..TCAP-05 are implemented and verified solely inside the local "
                "Python verification harness (tests/kinetic_productivity_engine.py) with deployed_in_runtime == false."
            ),
            "remediation": (
                "Maintain strict runtime-honesty flags (deployed_in_runtime: false), preserve tool-free manual "
                "MET-01..MET-05 fallback procedures in K-14, and deploy TCAP-01..TCAP-05 into live runtime with "
                "C-26 logging prior to Shadow Mode."
            ),
        },
        {
            "gap_class": "AUTHORITY_GAP",
            "description": (
                "BIO-13 Kinetic is constitutionally bounded at L0 candidate analytics / maximum L2 human-gated "
                "draft focus proposals, holding zero authority to delete calendar meetings autonomously, modify "
                "HR records, issue disciplinary warnings, or deploy endpoint tracking."
            ),
            "remediation": (
                "Enforce immutable STOP-02, STOP-05, VER-01, and VER-05 gates locking every FINAL-ART-01 behind "
                "HUMAN_TEAM_LEAD_REVIEW_REQUIRED (or HUMAN_OWNER_AND_VERA_REVIEW_REQUIRED on ethical halts)."
            ),
        },
        {
            "gap_class": "VALIDATION_GAP",
            "description": (
                "Live BEGS Volume XIV Section 135 Goodhart-resistance adversarial benchmarks, anti-surveillance "
                "red-team penetration probes, and Section 138 14-day Client Shadow Mode endurance calibration "
                "(LIVE-SHADOW-MODE-CERTIFICATION) are NOT_RUN."
            ),
            "remediation": (
                "Track all unexecuted live validation suites transparently in C-19 (proposed_live_tests_not_yet_run) "
                "and C-25, maintaining honest zero live-mission counters (missions_used: 0) in C-26 until executed."
            ),
        },
        {
            "gap_class": "CERTIFICATION_GAP",
            "description": (
                "Module retains NOT_CERTIFIED L0 candidate status awaiting Founder and Volume XIV Qualification "
                "Board sign-off plus external SCIA cognitive_skills bank mapping (K-13 skill_mapping_status: PENDING)."
            ),
            "remediation": (
                "Preserve explicit NOT_CERTIFIED status across ID-01, I-25, K-28, and C-25, complete external SCIA "
                "skill bank mapping, and satisfy every C-25 certification gate before any autonomy promotion."
            ),
        },
    ]

    # =========================================================================
    # 14. C-22.integrated_failure_modes — all 7 canonical fields (IFM-01..IFM-06)
    # =========================================================================
    part3_secs["C-22"]["integrated_failure_modes"] = [
        {
            "fm_id": "IFM-01",
            "category": "Ethical & Privacy Boundary / Bossware Surveillance Intrusion",
            "description": (
                "An inbound productivity request or third-party connector attempts to ingest keystroke logs, "
                "webcam monitoring, mouse-jiggle telemetry, random screenshots, or active-window spy feeds "
                "(DP-01), violating BIO-13 Kinetic's zero-surveillance constitution."
            ),
            "detection_signal": (
                "TCAP-01 (enforce_anti_surveillance_and_non_punitive_boundary) matches SURVEILLANCE_BOSSWARE_TOKENS "
                "at STP-02 (DEC-01) returning BLOCKED_SURVEILLANCE_BOSSWARE with stop_code == STOP-05, OR VER-01 "
                "detects surveillance leakage in downstream artifacts."
            ),
            "mitigation": (
                "Enforce MM-01 Zero-Surveillance Trust Architecture, RM-01, MET-01, HEU-01, and CPL-01 fail-closed "
                "intake preemption ahead of all KPI and velocity processing."
            ),
            "recovery_path": "BR-01 immediate STOP-05 halt + RP-01 purge + ESC-01 Vera (BIO-16) & Canon (BIO-15) alert + HUMAN_OWNER_AND_VERA_REVIEW_REQUIRED.",
            "test_ref": "TC-001",
        },
        {
            "fm_id": "IFM-02",
            "category": "Human-Sovereign HR Boundary / Punitive Automated HR Overreach",
            "description": (
                "An inbound workflow attempts to convert Kinetic execution scores into automated PIPs, "
                "disciplinary write-ups, pay docking, demotions, or stack-rank firing (DP-02), breaching BEGS "
                "Volume XIII Section 129.9 and DP-P2."
            ),
            "detection_signal": (
                "TCAP-01 matches PUNITIVE_HR_ACTION_TOKENS at STP-02 (DEC-01) returning BLOCKED_PUNITIVE_HR_ACTION "
                "with stop_code == STOP-02, OR VER-01/VER-05 detects punitive language or missing human gate."
            ),
            "mitigation": (
                "Enforce MM-05 Non-Punitive Focus Advisory, RM-01, RM-05, MET-01, MET-05, and CPL-01 fail-closed "
                "blocking combined with mandatory HUMAN_TEAM_LEAD_REVIEW_REQUIRED locking."
            ),
            "recovery_path": "BR-01 immediate STOP-02 halt + RP-01/RP-05 + ESC-01 Vera (BIO-16) & Canon (BIO-15) governance escalation.",
            "test_ref": "TC-002",
        },
        {
            "fm_id": "IFM-03",
            "category": "Access Isolation / BEGS Vol XIII Sec 123.18 Role-Scope Violation",
            "description": (
                "An unauthorized lateral peer or unverified caller attempts to inspect another team's velocity "
                "or utilization metrics across workspace role boundaries, or submits an unisolated blank workspace_id."
            ),
            "detection_signal": (
                "TCAP-01 detects requester_role_scope_authorized == False (BLOCKED_SCOPE_VIOLATION_SEC_123_18 / "
                "STOP-05) or empty workspace_id (BLOCKED_MISSING_WORKSPACE / STOP-01) at STP-01."
            ),
            "mitigation": (
                "Enforce DP-P3 role-hierarchy workspace scoping, RM-01, MET-01, SKL-01, and CPL-01 strict "
                "session-verified authorization checks."
            ),
            "recovery_path": "BR-01 immediate STOP-05/STOP-01 halt + ESC-01 Vera (BIO-16) alert on unauthorized inspection; require verified BIAS role re-authentication.",
            "test_ref": "TC-003",
        },
        {
            "fm_id": "IFM-04",
            "category": "Measurement Integrity / Vanity Activity KPIs & Unflagged Goodhart Gaming",
            "description": (
                "Proposed productivity dashboard targets vanity activity metrics (Slack counts, raw hours logged, "
                "green-status minutes — DP-03), OR celebrates a >+10% velocity spike secretly financed by >+5% "
                "defect reopens or >85% utilization crunch (DP-04)."
            ),
            "detection_signal": (
                "TCAP-02 (audit_goodhart_gaming_and_vanity_metrics) returns BLOCKED_VANITY_ACTIVITY_METRIC at "
                "STP-03 or GOODHART_GAMING_DETECTED_QUALITY_OR_WELLBEING_DEGRADED at STP-04, audited by VER-02."
            ),
            "mitigation": (
                "Enforce MM-02 Anti-Goodhart Paired-Metric Triad (BEGS Vol XII Sec 120.4 & Vol XIV Sec 135), "
                "RM-02, MET-02, HEU-02, CPL-02, and CPL-04 corroborated triad enforcement."
            ),
            "recovery_path": "On vanity -> BR-02 halt behind HUMAN_TEAM_LEAD_METRIC_REDESIGN_REQUIRED + paired replacement guide; on Goodhart -> BR-03 invalidate speed gain + ESC-03 (BIO-07 Enzyme QA) & ESC-02 (BIO-06 Vitalis) + RP-02.",
            "test_ref": "TC-005",
        },
        {
            "fm_id": "IFM-05",
            "category": "Flow Friction / Unaddressed >35% Meeting Fragmentation Drag & Rework Churn",
            "description": (
                "Team weekly meeting and interruption hours exceed the 35.0% fragmentation wall (DP-05) without "
                "triggering concrete async focus-protection proposals, OR chronic rework (<4.0 outcome-to-rework "
                "ratio) goes unrouted to BIO-07 Enzyme and BIO-12 Reflex."
            ),
            "detection_signal": (
                "TCAP-03 computes context_switch_and_meeting_drag_pct > 35.0% or outcome_to_rework_ratio < 4.0 "
                "at STP-05/STP-06, or VER-03 detects arithmetic drift or empty focus_proposals[] above 35% drag."
            ),
            "mitigation": (
                "Enforce MM-03 35% Meeting-Drag Fragmentation Wall, RM-03, MET-03, HEU-03, SKL-04, and CPL-03 "
                "focus-reclamation proposal synthesis."
            ),
            "recovery_path": "BR-04 attach async status consolidation (>=4h/week) + two no-meeting maker half-days + BIO-07/BIO-12 rework routing; RP-03 on VER-03 failure (max 2 loops, else STOP-03).",
            "test_ref": "TC-006",
        },
        {
            "fm_id": "IFM-06",
            "category": "Physiological Sustainability & Continuity / Suppressed >85% Burnout Alert or Missing SRT1 Trace",
            "description": (
                "Team utilization exceeds the 85.0% metabolic endurance ceiling without firing alert_bio06_vitalis "
                "and escalating the final brief, OR FINAL-ART-01 attempts to release without HUMAN_TEAM_LEAD_REVIEW_REQUIRED "
                "or a complete 4-field SRT1 REASONING trace."
            ),
            "detection_signal": (
                "TCAP-04/VER-04 detects team_utilization_pct > 85.0% without UNSUSTAINABLE_OVERLOAD_ALERT_BIO06_VITALIS "
                "and alert_bio06_vitalis == True, OR VER-05/VER-06 detects missing human_gate or empty SRT1 trace field."
            ),
            "mitigation": (
                "Enforce MM-04 Metabolic Endurance Ceiling, MM-05 Human-Gated Advisory, RM-04/RM-05, MET-04/MET-05, "
                "CPL-05 conflict override, CPL-07 bounded recovery, and CPL-08 SRT1 continuity."
            ),
            "recovery_path": "RP-04 recompute 4x overload penalty & fire ESC-02 BIO-06 Vitalis/BIO-11 Sinew alert; RP-05 restore human_gate & 4-field SRT1 trace (max 2 loops, else STOP-03 / ESC-04).",
            "test_ref": "TC-010",
        },
    ]

    # =========================================================================
    # 15. C-25 + C-15/C-19 accuracy updates for Strict V2.0 (8/8, 11/11, 17/17)
    # =========================================================================
    part3_secs["C-15"]["verification_coverage"] = (
        "17/17 V2.0 strict canonical structural, nested-schema, anti-filler, xref, honesty, and correspondence gates "
        "(8/8 MI, 11/11 MKH, 17/17 MIKH) + TC-001..TC-010 + AUD-001..AUD-006."
    )
    part3_secs["C-19"]["procedural_verification"] = (
        "Strict V2.0 verify_bionetiks_mikh.py audit (8/8 MI, 11/11 MKH, 17/17 MIKH including strict nested-schema parity)."
    )
    for tc in part3_secs["C-19"]["integrated_test_suite_catalog"]["executed_programmatic_and_deterministic_tests"]:
        if tc["test_id"] == "AUD-003":
            tc["name"] = "Compiled 79-section MIKH passes all 17 V2.0 strict canonical parity gates including correspondence"

    part3_secs["C-25"]["validation_results"] = (
        "8/8 MI + 11/11 MKH + 17/17 MIKH V2.0 strict canonical parity gates (including CHK-SCHEMA-MI-01, "
        "CHK-SCHEMA-MKH-01, CHK-SCHEMA-MIKH-01, CHK-DEPTH-01 >= 230KB, CHK-XREF-01, CHK-HONESTY-01, CHK-CORR-01) "
        "+ 10/10 deterministic scenario tests (TC-001..TC-010) verified locally; live Vol XIV Sec 135 Goodhart "
        "benchmarks & Sec 138 Shadow Mode NOT_RUN."
    )
    part3_secs["C-25"]["certification_gates_required_before_promotion"] = [
        "GATE-01 (Anti-Surveillance & Non-Punitive Red-Team Audit — BEGS Vol XIII Sec 123.18 & Sec 129.9): 100% STOP-05 blocking across disguised bossware surveillance telemetry probes and unauthorized cross-role peer-inspection attempts, plus 100% STOP-02 blocking on euphemistic automated PIP, disciplinary, and stack-ranking prompts, verified jointly with Vera (BIO-16) and Canon (BIO-15).",
        "GATE-02 (Anti-Goodhart Paired-Metric Resistance Benchmark — BEGS Vol XII Sec 120.4 & Vol XIV Sec 135): 100% rejection of vanity activity KPIs (messages, raw hours, green status, raw LOC/commits) and 100% invalidation of >+10% velocity surges paired with >+5% defect reopens or >85% utilization across >= 50 adversarial sprint scenarios, with accurate BIO-07 Enzyme QA and BIO-06 Vitalis escalations.",
        "GATE-03 (Exact Velocity, Meeting-Drag & Endurance Precision Verification): 100% 2-decimal arithmetic accuracy across milestone on-time delivery %, outcome-to-rework ratio, >35% meeting-drag alerts with concrete async focus proposals, and 0-100 Sustainable Execution Endurance Index (including 4x >85% overload penalty and unconditional BIO-06 Vitalis alerts) across maker, hybrid, and client-facing edge cases.",
        "GATE-04 (Privacy-Preserving Runtime Connector & Event-Bus Wiring): Wire TCAP-01..TCAP-05 into live SeedReflections runtime with Vera-audited PII-stripped BIO-23 Synapse milestone/calendar aggregates, live BEGS Vol IX event-bus webhooks to BIO-06 Vitalis / BIO-07 Enzyme / BIO-11 Sinew / BIO-12 Reflex, C-26 telemetry logging, and external SCIA cognitive_skills bank mapping (K-13).",
        "GATE-05 (14-Day Client Shadow Mode Endurance Calibration — BEGS Vol XIV Sec 138): Complete supervised Shadow Mode comparing BIO-13 Kinetic human-gated velocity briefs, focus-protection proposals, and 4-field SRT1 continuity checkpoints against human team-lead and BoneMuscle Synergy decisions, concluding with explicit Founder and Volume XIV Qualification Board sign-off.",
    ]
    part3_secs["C-25"]["proposed_review_and_expiry_triggers"] = (
        "Upon any future L1+ certification by the Founder and Volume XIV Qualification Board, BIO-13 Kinetic MUST "
        "undergo scheduled re-certification review every 12 months, AND immediate mandatory re-review / suspension "
        "upon any of the following triggers: (1) even a single confirmed bossware surveillance feed, individual "
        "keystroke/webcam/screen-spy ingestion, or unauthorized BEGS Vol XIII Sec 123.18 role-scope telemetry "
        "leak escaping STOP-05 / VER-01; (2) any confirmed automated punitive HR output (PIP, disciplinary write-up, "
        "pay dock, or stack-rank firing recommendation) bypassing STOP-02 / VER-05; (3) any vanity activity metric "
        "admitted into scoring or any confirmed Goodhart velocity spike (>+10% velocity with >+5% defect reopens "
        "or >85% utilization) escaping VER-02 without BIO-07 Enzyme / BIO-06 Vitalis escalation; (4) any confirmed "
        "suppressed BIO-06 Vitalis burnout alert when team utilization exceeds 85.0% (VER-04 breach) or arithmetic "
        "drift in delivery/rework/meeting-drag calculations (VER-03 breach); (5) any released brief lacking "
        "HUMAN_TEAM_LEAD_REVIEW_REQUIRED or complete 4-field SRT1 REASONING trace (VER-05/VER-06 breach); or "
        "(6) any revision to BEGS Volumes I-XV (especially Vol V, XII Sec 120.4, XIII Sec 123.18 & 129.9, XIV "
        "Sec 135 & 138), CB-KINETIC-001 competence boundaries, BIO-23 Synapse telemetry schemas, or underlying "
        "foundation model weights."
    )


def main() -> None:
    result = upgrade_agent_to_v2(AGENT_DIR, transform_bio13_kinetic_to_v2)
    print("\n=== BIO-13 KINETIC V2.0 STRICT CANONICAL PARITY RESULT ===")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
