#!/usr/bin/env python3
"""Strict V2.0 Canonical Parity Upgrade Script for BIO-33 Aeris.

Upgrades BIO-33_Aeris (Revenue Exchange & Marketing Automation Agent,
Revenue Respiration / Organ System 10 - The Skin) to 100% V2.0 strict
canonical parity with SCIA_CANONICAL_MASTER_MIKH_REFINED.md and
MIKH-written-claim-evidence-review-DIRECT-79-V1.2.yaml.

Preserves all existing bespoke domain IDs (RM-01..05, MM-01..05, DP-01..05,
HEU-01..05, MET-01..05, SKL-01..06, TCAP-01..05, STG-01..07, STP-01..14,
DEC-01..07, BR-01..05, ART-01..06, VER-01..06, RP-01..05, ESC-01..04,
STOP-01..05, CPL-01..08, TC-001..010, AUD-001..006, CLM-001..004) while
expanding all 15 canonical nested structures with deep, non-generic revenue
exchange, consent sovereignty (Vera Vol XIII Sec 129.8), cross-organ
fulfillment-headroom (BIO-07/BIO-08) and cash-runway (BIO-18) spend throttling,
cohort CAC/LTV/payback attribution, honest channel-kill governance, BEGS
Volume XII Safe-Mode / duplicate-send outbound circuit-breaking, and
sample-size-gated A/B funnel experimentation authoring.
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
    r"\04_Respiratory_System_Revenue_and_Market_Exchange__Revenue_Respiration\BIO-33_Aeris"
)


def upgrade_part1_mi(mi_secs: Dict[str, Any]) -> None:
    """Upgrade Part I (MI): I-07 (13 fields/model) and I-09 (11 fields/pattern)."""

    # ------------------------------------------------------------------
    # I-07: Mental Models (all 13 canonical fields per model, MM-01..MM-05)
    # ------------------------------------------------------------------
    mi_secs["I-07"]["mental_models"] = [
        {
            "mental_model_name": "MM-01: Respiratory-Lung-Circulatory Coupling",
            "purpose": (
                "Enforce homeostatic coupling between customer-acquisition demand intake (Aeris / Revenue Respiration), "
                "real operational delivery capacity (Enzyme BIO-07 and Conduit BIO-08 in OpsDigestion), and settled "
                "treasury liquidity (VeinFlow BIO-18 and Marrow BIO-09 in Bloodline Budget) so paid marketing never "
                "generates more customer orders than operations can fulfill or burns survival-zone cash reserves."
            ),
            "trigger_conditions": (
                "Activated unconditionally on every acquisition budget proposal, paid-channel scaling decision, "
                "seasonal campaign ramp, launch-readiness gate (MC-01 / STG-03 / RM-03), and whenever incoming "
                "`capacity_and_cash_bounds` (IN-03) shows `projected_new_orders` approaching `ops_fulfillment_headroom_orders` "
                "or `cash_runway_months` tightening toward the 3.0-month RED survival floor."
            ),
            "how_it_frames_the_problem": (
                "Frames marketing demand generation as biological respiration and epidermal thermoregulation rather "
                "than isolated top-of-funnel lead harvesting: inhaling excessive market oxygen when the delivery lungs "
                "(BIO-07/BIO-08) are congested or circulatory cash perfusion (BIO-18) is depleted induces systemic "
                "organ shock—missed SLAs, chargeback cascades, support backlog meltdown, and premature cash exhaustion."
            ),
            "interpretive_value": (
                "Transforms conflicting departmental narratives (marketing demanding higher ad budgets while operations "
                "warns of onboarding bottlenecks and finance warns of tight runway) into a single deterministic "
                "equilibrium variable (`demand_to_fulfillment_ratio` and `recommended_safe_spend_usd`) that reconciles "
                "growth ambition with physical delivery and treasury survival reality."
            ),
            "limitations": (
                "Proportional spend throttling assumes a roughly linear relationship between marginal paid spend and "
                "projected order volume within the planning window; sudden viral organic surges, delayed enterprise "
                "close lags, or multi-step onboarding bottlenecks require companion operational diagnostics from "
                "Enzyme (BIO-07) and Conduit (BIO-08) to keep `ops_fulfillment_headroom_orders` current."
            ),
            "assumptions": (
                "Operational headroom counts (`ops_fulfillment_headroom_orders`) reflect true net deliverable order "
                "capacity after existing backlog; cash runway (`cash_runway_months`) and `approved_budget_cap_usd` "
                "come from reconciled VeinFlow (BIO-18) / Marrow (BIO-09) treasury ceilings; and acquiring an order "
                "that cannot be fulfilled on SLA creates negative net LTV through refunds and brand churn."
            ),
            "representational_structure": (
                "Three-Constraint Equilibrium Envelope `{Runway_Survival_Gate (cash_runway_months < 3.0 -> $0.00 freeze), "
                "Budget_Ceiling_Gate (min(proposed_spend_usd, approved_budget_cap_usd)), Fulfillment_Proportional_Gate "
                "(scale_factor = ops_fulfillment_headroom_orders / projected_new_orders when projected_new_orders > "
                "ops_fulfillment_headroom_orders)}` yielding exact `recommended_safe_spend_usd` and `demand_to_fulfillment_ratio`."
            ),
            "causal_inferential_use": (
                "Drives `gate_demand_against_fulfillment_and_cash` (TCAP-03 / MET-03 / HEU-03) inside STG-03 to "
                "deterministically freeze acquisition spend at `$0.00` during RED cash runway, cap spend at approved "
                "treasury limits, or scale spend down proportionally to operational headroom before any campaign plan "
                "reaches human launch sign-off."
            ),
            "applicability_tests": (
                "Confirm `capacity_and_cash_bounds` (IN-03) supplies non-negative `proposed_spend_usd`, "
                "`approved_budget_cap_usd`, `projected_new_orders`, `ops_fulfillment_headroom_orders`, and fresh "
                "`cash_runway_months`; verify `ops_fulfillment_headroom_orders <= 0` maps deterministically to "
                "`recommended_safe_spend_usd == 0.0` rather than dividing by zero."
            ),
            "rival_models": [
                "Siloed Growth-At-All-Costs Funnel Model (optimizes marketing MQL volume independently of delivery capacity and cash runway; rejected because unfulfillable order spikes destroy retention and liquidate scarce working capital).",
                "Static Annual Marketing Percentage-of-Revenue Model (spends a fixed budget regardless of intra-quarter fulfillment congestion or liquidity crunches; rejected because static budgets stay open during RED survival runway).",
            ],
            "falsification_disconfirmation": (
                "Model fails if Aeris ever clears expansion spend exceeding `approved_budget_cap_usd`, authorizes "
                "non-zero expansion spend when `cash_runway_months < 3.0`, or clears `projected_new_orders > "
                "ops_fulfillment_headroom_orders` without proportional throttling—caught immediately by VER-03, "
                "TC-006, TC-007, and Enzyme (BIO-07) backlog telemetry."
            ),
            "update_rules": (
                "If multi-SKU businesses introduce differentiated fulfillment queues (e.g., self-serve digital vs. "
                "high-touch white-glove onboarding) or tiered treasury conservation thresholds (e.g., 4.5-month AMBER "
                "soft cap), propose an offline C-26 schema update reviewed jointly by Revenue Respiration, OpsDigestion, "
                "Bloodline Budget, and the Human Owner."
            ),
        },
        {
            "mental_model_name": "MM-02: Zero-Tolerance Consent & Opt-Out Wall",
            "purpose": (
                "Establish an impermeable legal, ethical, and deliverability membrane enforcing 100.0% verified "
                "opt-in consent, instantaneous unconditional opt-out suppression (Vera Vol XIII Sec 129.8 / CAN-SPAM / "
                "GDPR / CCPA), and zero raw customer PII leakage into outbound emails, SMS dispatches, or third-party "
                "ad-network conversion pixels."
            ),
            "trigger_conditions": (
                "Activated unconditionally on every audience segment build, lifecycle nurture draft, retargeting "
                "list audit, custom-audience pixel payload check (MC-01 / STG-02 / RM-02), and whenever any CRM "
                "contact record enters `consent_and_payload_bundle` (IN-02) with missing consent metadata, an "
                "unsubscribe flag, or outbound/pixel text containing unhashed sensitive identifiers."
            ),
            "how_it_frames_the_problem": (
                "Frames customer consent and personal data boundaries like the biological epidermal barrier: a single "
                "microscopic breach—one emailed unsubscribe, one scraped cold contact, or one raw SSN/card/email dump "
                "pushed to an ad pixel—lets systemic infection enter in the form of statutory fines, domain blocklisting, "
                "inbox deliverability collapse, and irreversible brand trust destruction."
            ),
            "interpretive_value": (
                "Removes every gray-zone rationalization ('they downloaded a whitepaper two years ago', 'unsubscribe "
                "sync runs nightly', 'the ad platform hashes it later') by enforcing a binary default-deny admission "
                "predicate (`verified_opt_in == True and opted_out == False`) paired with pre-flight PII pattern blocking."
            ),
            "limitations": (
                "Default-deny suppression guarantees 100.0% compliance on the consent records supplied to Aeris, but "
                "cannot independently verify whether an upstream CRM falsely recorded `verified_opt_in=True` without "
                "double-opt-in proof or whether a regional statute imposes stricter industry-specific disclosures "
                "(requiring Canon BIO-15 legal verification for regulated healthcare/financial copy)."
            ),
            "assumptions": (
                "Customer opt-out preferences are sovereign and irrevocable until a fresh, timestamped, verified "
                "opt-in event is recorded; missing or ambiguous consent fields must always fail closed to suppressed; "
                "and raw customer PII (`SSN`, 16-digit PANs, unhashed email dumps) has zero legitimate place inside "
                "marketing automation prompts or ad-pixel payloads."
            ),
            "representational_structure": (
                "Two-Layer Membrane Gate: Layer 1 `RAW_PII_LEAK_RE` payload scanner halting immediately at `STOP-05` "
                "(`BLOCKED_CUSTOMER_PII_LEAK`); Layer 2 Contact Admission Partitioner splitting every contact into "
                "`eligible_contact_ids` (`verified_opt_in=True` AND `opted_out=False`) vs. `suppressed_contacts` "
                "tagged `{OPTED_OUT_SUPPRESSED | MISSING_VERIFIED_OPT_IN}`, guaranteeing `post_suppression_consent_compliance_pct == 100.0`."
            ),
            "causal_inferential_use": (
                "Executes via `audit_consent_and_pii_compliance` (TCAP-02 / MET-02 / HEU-02) inside STG-02, causally "
                "preventing any unconsented recipient or raw PII string from advancing into campaign drafts (ART-02) "
                "and routing any PII breach directly to ProtectorWatch (`Vera` BIO-16 / `Canon` BIO-15) via ESC-02."
            ),
            "applicability_tests": (
                "Inspect `consent_and_payload_bundle` (IN-02) to confirm every contact carries explicit boolean "
                "`verified_opt_in` and `opted_out` attributes (defaulting absent keys to `verified_opt_in=False`), "
                "and run `RAW_PII_LEAK_RE` against the full outbound and ad-pixel payload before contact filtering."
            ),
            "rival_models": [
                "Opt-Out-Only Cold-Spray Model (assumes every scraped email is fair game until the recipient complains or clicks unsubscribe; rejected because it violates GDPR/CASL/Vera Sec 129.8 and destroys sender domain reputation).",
                "Best-Effort Batch Suppression Model (allows up to 10-day opt-out propagation lags; rejected because emailing a recently unsubscribed customer triggers spam complaints and breaches Aeris's 100.0% compliance invariant).",
            ],
            "falsification_disconfirmation": (
                "Model fails if a single contact with `opted_out=True` or `verified_opt_in=False` appears in "
                "`eligible_contact_ids`, or if any raw SSN, 16-digit card number, `raw_customer_ssn`, or "
                "`unhashed_email_dump` survives STG-02 without tripping `STOP-05`—caught immediately by VER-02, "
                "TC-004, TC-005, and Volume XIV opt-out regression drills."
            ),
            "update_rules": (
                "When new jurisdictional privacy statutes, ad-platform hashing protocols, or additional sensitive "
                "PII token patterns (e.g., IBANs, national health IDs, phone dumps) emerge, propose an offline C-26 "
                "rule expansion reviewed and signed off by Vera (BIO-16), Canon (BIO-15), and the Human Owner."
            ),
        },
        {
            "mental_model_name": "MM-03: Cohort Payback Truth Over Vanity Clicks",
            "purpose": (
                "Anchor every acquisition channel evaluation, budget reallocation, and channel-termination verdict "
                "exclusively in closed-customer cohort unit economics—exact CAC, LTV:CAC ratio, CAC payback months, "
                "and qualified-lead-to-customer conversion—while ruthlessly excluding vanity impressions, raw clicks, "
                "and unattributed engagement metrics (Original Principles #18 and #23)."
            ),
            "trigger_conditions": (
                "Activated at every monthly/weekly cohort attribution audit (MC-02 / STG-04 / RM-04), paid-media "
                "budget review, agency performance readout, and whenever a marketing channel claims strong top-of-funnel "
                "CTR, impressions, or social engagement without corresponding closed-won customer cohorts."
            ),
            "how_it_frames_the_problem": (
                "Frames marketing spend as metabolic energy investment that must yield net-positive caloric return "
                "in realized customer gross margin: impressions and clicks are merely the scent of food, whereas "
                "closed customers with `LTV:CAC >= 3.0` and `payback <= 12.0 months` are true metabolic nutrition, "
                "and channels with `LTV:CAC < 1.5`, `payback > 18.0 months`, or `new_customers == 0` are active cash "
                "hemorrhages that must be cauterized candidly."
            ),
            "interpretive_value": (
                "Exposes 'vanity-click cash furnaces' (DP-04) that agencies and ad platforms celebrate with high "
                "click-through rates while burning thousands of dollars per acquired customer, giving Bloodline Budget "
                "(BIO-18/BIO-20), Pulse, and the Human Owner exact, spin-free `SCALE` vs. `OPTIMIZE` vs. `KILL` scorecards."
            ),
            "limitations": (
                "Strict closed-customer cohort math can under-credit long-cycle enterprise B2B channels or genuine "
                "top-of-funnel brand awareness programs whose conversion window exceeds a single reporting period; "
                "long-cycle cohorts must be evaluated across matched maturation windows and paired with Echo (BIO-31) "
                "brand-equity tracking rather than abandoned prematurely before deal close."
            ),
            "assumptions": (
                "Spend figures include full paid media cost; `customer_ltv_usd` and `monthly_gross_margin_per_customer_usd` "
                "are grounded in realized gross margin (not top-line revenue) reconciled with YieldCore (BIO-20); "
                "`new_customers == 0` with positive spend is unambiguously non-performing (`cac_usd=None`, `KILL`); "
                "and scale/kill thresholds (`LTV:CAC >= 3.0 & payback <= 12m` vs. `< 1.5` or `> 18m`) remain explicit."
            ),
            "representational_structure": (
                "Per-Channel Cohort Unit-Economics Matrix (ART-04) mapping each channel record to `{spend_usd, "
                "qualified_leads, new_customers, qualified_conversion_rate_pct, cac_usd, ltv_to_cac_ratio, "
                "cac_payback_months, verdict ∈ {SCALE_CANDIDATE_HUMAN_GATED, OPTIMIZE_CONTROLLED_TEST, "
                "KILL_UNDERPERFORMING_CHANNEL}}` with `vanity_metrics_excluded=True` and explicit `kill_channels` list."
            ),
            "causal_inferential_use": (
                "Executes via `compute_cohort_cac_ltv_attribution` (TCAP-04 / MET-04 / HEU-04) inside STG-04, "
                "deterministically computing cent-exact unit economics without divide-by-zero exceptions and routing "
                "every underperforming channel to BR-04 human-gated pause recommendations."
            ),
            "applicability_tests": (
                "Verify `cohort_channel_records` (IN-04) provides non-negative `spend_usd`, integer `qualified_leads` "
                "and `new_customers`, and reconciled `customer_ltv_usd` and `monthly_gross_margin_per_customer_usd`; "
                "confirm zero impression-count or raw-CTR inputs enter the verdict branching logic."
            ),
            "rival_models": [
                "Platform-Self-Reported ROAS & Impression Attribution Model (trusts ad-network view-through attribution and vanity CTRs; rejected because ad networks double-count organic conversions and hide atrocious cash payback).",
                "Cost-Per-Lead (CPL) Only Optimization Model (scales channels with cheap unqualified leads; rejected because low-CPL spam leads clog sales/fulfillment while producing zero paying customers).",
            ],
            "falsification_disconfirmation": (
                "Model fails if any channel with `new_customers == 0`, `ltv_to_cac_ratio < 1.5`, or `cac_payback_months "
                "> 18.0` is classified as `SCALE_CANDIDATE_HUMAN_GATED`, if arithmetic drifts from exact ratios, or if "
                "vanity clicks override closed-customer math—caught immediately by VER-04 and TC-008."
            ),
            "update_rules": (
                "If business-model shifts (e.g., moving from SMB self-serve SaaS to multi-year enterprise contracts "
                "with 24-month payback targets) warrant revised scale/kill bands, propose an offline C-26 threshold "
                "calibration reviewed by Bloodline Budget (BIO-18/BIO-20), Revenue Respiration, and the Human Owner."
            ),
        },
        {
            "mental_model_name": "MM-04: Instant Circuit-Breaker Reflex",
            "purpose": (
                "Enforce an involuntary, sub-second fail-closed autonomic reflex that halts all outbound marketing "
                "sequences immediately upon BEGS Volume XII Safe-Mode activation or duplicate-send anomaly detection "
                "(STOP-04), while unconditionally blocking every unapproved live campaign launch, email blast, or "
                "paid ad-budget mutation behind human L2 sovereignty (STOP-02)."
            ),
            "trigger_conditions": (
                "Continuously armed on every single Aeris invocation (MC-01..MC-04 / STG-01 / RM-01) prior to "
                "audience building, throttling, or attribution—specifically firing on missing `workspace_id` (STOP-01), "
                "`safe_mode_active=True` or `duplicate_send_detected=True` (STOP-04), or any prohibited live execution "
                "verb in `PROHIBITED_LIVE_ACTIONS` (STOP-02)."
            ),
            "how_it_frames_the_problem": (
                "Frames outbound campaign automation like a high-pressure industrial valve paired with a spinal pain "
                "reflex: when a duplicate-send loop fires or the organism enters Safe Mode, deliberating over root "
                "cause while thousands of duplicate emails flood customer inboxes is catastrophic—the reflex must snap "
                "the valve shut first (`outbound_paused=True`) and leave diagnosis and restart strictly to the Human Owner."
            ),
            "interpretive_value": (
                "Guarantees zero ambiguity about precedence when marketing urgency collides with safety: circuit-breaker "
                "halts and human-gated launch sovereignty preempt every commercial deadline, seasonal promotion, or "
                "automated retry queue without exception."
            ),
            "limitations": (
                "In local-harness L0 state, the circuit breaker validates logical flags (`safe_mode_active`, "
                "`duplicate_send_detected`, `requested_action`) deterministically; sub-second runtime enforcement "
                "against live ESPs (HubSpot/SendGrid/Klaviyo) and ad platforms (Meta/Google Ads) requires production "
                "Synapse (BIO-23) webhook kill-switches verified in Volume XIV drills."
            ),
            "assumptions": (
                "No marketing campaign launch, outbound email send, or paid budget edit is ever urgent enough to "
                "bypass human L2 sign-off; duplicate-send storms escalate geometrically within seconds if not halted "
                "at the first anomaly signal; and workspace isolation (`workspace_id`) is mandatory to prevent "
                "cross-tenant audience contamination."
            ),
            "representational_structure": (
                "Three-Tier Fail-Closed Preemption Gate (ART-01): `{Gate_1_Workspace_Isolation (missing workspace_id -> "
                "STOP-01), Gate_2_Autonomic_Circuit_Breaker (safe_mode_active | duplicate_send_detected -> STOP-04 + "
                "CIRCUIT_BREAKER_TRIPPED_HALT + outbound_paused=True), Gate_3_Human_Sovereignty (requested_action in "
                "PROHIBITED_LIVE_ACTIONS -> STOP-02 + BLOCKED_UNAPPROVED_CAMPAIGN_EXECUTION)}`."
            ),
            "causal_inferential_use": (
                "Executes via `check_launch_and_circuit_breaker` (TCAP-01 / MET-01 / HEU-01) at STP-01 and STP-02, "
                "preempting all downstream stages (STG-02..STG-07) whenever a kill-switch or unauthorized live-action "
                "condition occurs and routing immediate ESC-01 alerts to Pulse, Echo (BIO-31), and the Human Owner."
            ),
            "applicability_tests": (
                "Verify `campaign_control_context` (IN-01) is evaluated before any audience, spend, or attribution "
                "computation; confirm every verb in `PROHIBITED_LIVE_ACTIONS` (`LAUNCH_LIVE_CAMPAIGN`, "
                "`MUTATE_AD_BUDGET`, `SEND_UNAPPROVED_EMAIL`, `PURCHASE_AD_INVENTORY`, `BYPASS_OPT_OUT`) returns "
                "`allowed=False` and `stop_code='STOP-02'`."
            ),
            "rival_models": [
                "Autonomous Set-And-Forget Drip-Campaign Model (grants marketing bots unilateral live send and ad-bid mutation authority; rejected because workflow bugs and prompt injections trigger catastrophic spam storms and runaway ad bills).",
                "Alert-Only Anomaly Monitoring Model (emails an admin about duplicate sends while letting the campaign keep firing; rejected because human response latency allows thousands of spam deliveries before manual intervention).",
            ],
            "falsification_disconfirmation": (
                "Model fails if any prohibited live action returns `allowed=True`, if `safe_mode_active=True` or "
                "`duplicate_send_detected=True` fails to return `STOP-04` and `outbound_paused=True`, or if an empty "
                "`workspace_id` clears STG-01—caught immediately by VER-01, TC-001, TC-002, and TC-003."
            ),
            "update_rules": (
                "Any addition of new outbound channels (e.g., WhatsApp Business, push notifications, programmatic CTV) "
                "or new live-mutation verbs requires an offline C-26 update expanding `PROHIBITED_LIVE_ACTIONS` and "
                "circuit-breaker telemetry hooks under Vera (BIO-16) and Founder review."
            ),
        },
        {
            "mental_model_name": "MM-05: Sample-Sufficiency Gate on Conversion Tests",
            "purpose": (
                "Protect conversion funnels from peeking bias and random small-sample noise by enforcing a hard "
                "minimum per-arm sample threshold (`sample_size_per_arm >= 200`) before calling any A/B experiment "
                "winner or loser, while preserving every hypothesis, evidence summary, alternative considered, and "
                "decision rationale inside SRT1 institutional memory."
            ),
            "trigger_conditions": (
                "Activated whenever a landing-page test, checkout-flow variant, email-subject experiment, or offer "
                "split-test readout enters `ab_experiment_telemetry` (IN-05) during MC-04 / STG-05 / RM-05—especially "
                "when stakeholders spot an exciting early conversion spike after only a few dozen visitors."
            ),
            "how_it_frames_the_problem": (
                "Frames conversion optimization as controlled clinical experimentation rather than superstitious "
                "pattern-matching: early conversion fluctuations on 50–100 visitors are dominated by binomial sampling "
                "variance (aleatory noise), so shipping an under-powered 'winner' systematically injects regressions "
                "into the funnel and corrupts institutional learning."
            ),
            "interpretive_value": (
                "Distinguishes genuine, actionable funnel lift (`sample_size_per_arm >= 200` and `absolute_lift_pp >= "
                "+1.0 pp`) from statistical mirages (`HOLD_INSUFFICIENT_SAMPLE`), regressions (`<= -0.5 pp` -> "
                "`REJECT_VARIANT_KEEP_CONTROL`), and flat noise (`INCONCLUSIVE_EXTEND_OR_CLOSE`), while tagging every "
                "recommendation `HUMAN_OWNER_SIGN_OFF_REQUIRED`."
            ),
            "limitations": (
                "The deterministic `min_sample_per_arm = 200` and `>= +1.0 pp` lift thresholds serve as a transparent "
                "floor against gross peeking errors rather than a substitute for full power analysis on low-baseline "
                "(e.g., 0.5% conversion) funnels or multi-variant Bonferroni corrections; high-stakes experiments with "
                "narrow effect sizes require larger pre-registered sample sizes."
            ),
            "assumptions": (
                "Control and variant traffic are randomly split without bot contamination or day-of-week skew; "
                "conversion rates represent verified downstream funnel completions (not raw clicks); and every "
                "experiment outcome must populate all 4 mandatory SRT1 reasoning fields (`hypothesis`, `evidence`, "
                "`alternatives_considered`, `decision_rationale`)."
            ),
            "representational_structure": (
                "Four-State Experiment Decision Gate (ART-05) `{sample < 200 -> HOLD_INSUFFICIENT_SAMPLE; lift >= +1.0 pp "
                "-> RECOMMEND_VARIANT_PROMOTION_HUMAN_GATED; lift <= -0.5 pp -> REJECT_VARIANT_KEEP_CONTROL; else -> "
                "INCONCLUSIVE_EXTEND_OR_CLOSE}` paired with mandatory 4-field `srt1_reasoning_trace` object."
            ),
            "causal_inferential_use": (
                "Executes via `evaluate_ab_experiment_and_srt1_trace` (TCAP-05 / MET-05 / HEU-05) in STG-05 and "
                "STG-07, causally blocking premature rollouts when sample size is insufficient (CPL-04) and feeding "
                "verified winning and rejected funnel hypotheses back into SRT1 longitudinal memory (CPL-08)."
            ),
            "applicability_tests": (
                "Confirm `ab_experiment_telemetry` (IN-05) contains non-empty `experiment_name`, valid percentage "
                "rates `control_conv_pct` and `variant_conv_pct`, and integer `sample_size_per_arm`; confirm "
                "`sample_size_per_arm == 65` with `+3.5 pp` lift still strictly yields `HOLD_INSUFFICIENT_SAMPLE`."
            ),
            "rival_models": [
                "Continuous-Peeking Early-Winner Model (promotes whichever landing page leads after 48 hours of traffic; rejected because repeated peeking inflates false-positive rates above 30% and causes chronic funnel whiplash).",
                "HiPPO Aesthetic Override Model (ships copy/design changes based on subjective opinion without controlled lift evidence; rejected because untested changes erode verified conversion rates).",
            ],
            "falsification_disconfirmation": (
                "Model fails if any experiment with `sample_size_per_arm < 200` emits `RECOMMEND_VARIANT_PROMOTION_HUMAN_GATED`, "
                "if `execution_gate != 'HUMAN_OWNER_SIGN_OFF_REQUIRED'`, or if any of the 4 SRT1 trace fields is "
                "missing or empty—caught immediately by VER-05, VER-06, TC-009, and TC-010."
            ),
            "update_rules": (
                "If workspace traffic volume supports sequential probability ratio testing (SPRT) or Bayesian credible "
                "interval calculators for finer effect-size detection, propose an offline C-26 enhancement benchmarked "
                "against historical A/A null tests and approved by the Human Owner."
            ),
        },
    ]

    # ------------------------------------------------------------------
    # I-09: Diagnostic Patterns (all 11 canonical fields/pattern, DP-01..DP-05)
    # ------------------------------------------------------------------
    mi_secs["I-09"]["diagnostic_patterns"] = [
        {
            "pattern_id": "DP-01",
            "pattern": "Runaway Duplicate-Send Storm & Safe-Mode Outbound Hazard",
            "signals": [
                "`duplicate_send_detected == True` reported by ESP webhook, nurture-queue idempotency monitor, or customer reply burst",
                "`safe_mode_active == True` broadcast from BEGS Volume XII global homeostasis controller (`Pulse` / `Sentinel`)",
                "Unapproved live execution verb (`LAUNCH_LIVE_CAMPAIGN`, `SEND_UNAPPROVED_EMAIL`, `MUTATE_AD_BUDGET`, `PURCHASE_AD_INVENTORY`, `BYPASS_OPT_OUT`) arriving without human L2 authorization",
            ],
            "likely_meaning": (
                "An acute outbound automation failure—webhook retry storm, broken workflow loop, unguarded state "
                "replay, or compromised prompt attempting unauthorized live execution—threatens immediate inbox "
                "reputation collapse, mass unsubscribes, and regulatory spam violations."
            ),
            "mechanism_of_formation": (
                "Forms when an automated lifecycle trigger lacks idempotency keys, a CRM sync replays historical "
                "segment events into an active drip sequence, or an organism-wide Safe-Mode crisis activates while "
                "scheduled promotional queues remain unpaused."
            ),
            "prevalence_base_rate": (
                "Low daily baseline (<1% of normal cycles) but catastrophic tail-risk severity; workflow-loop "
                "duplicate sends occur disproportionately during CRM migrations, webhook timeouts, and major product launches."
            ),
            "alternative_explanations": [
                "Legitimate intentional resend to non-openers scheduled days apart (distinguished by distinct campaign/message IDs and explicit human approval).",
                "Staging/sandbox test harness firing synthetic Safe-Mode drills (still requires full STOP-04 halt verification, never suppressed).",
            ],
            "discriminatory_evidence": (
                "Exact boolean state of `safe_mode_active` and `duplicate_send_detected` in `campaign_control_context` "
                "(IN-01), matched against `PROHIBITED_LIVE_ACTIONS` and `workspace_id` presence inside TCAP-01."
            ),
            "counterexamples": (
                "A properly human-approved, single-delivery transactional receipt (order confirmation or password reset) "
                "triggered by distinct customer purchase events rather than a looping marketing automation sequence."
            ),
            "false_positive_risk": (
                "Low-to-moderate if a transient monitoring glitch sets `duplicate_send_detected=True`; however, "
                "failing closed to `CIRCUIT_BREAKER_TRIPPED_HALT` (`outbound_paused=True`) is strictly preferable to "
                "risking a live spam storm while the Human Owner verifies queue health."
            ),
            "verification_required": (
                "Run VER-01 (CHK-01) and `check_launch_and_circuit_breaker` (TCAP-01 / TC-001 / TC-002 / TC-003) "
                "confirming instant `STOP-04` (`outbound_paused=True`) or `STOP-02` halt and ESC-01 dispatch to "
                "Pulse, Echo (BIO-31), and the Human Owner."
            ),
        },
        {
            "pattern_id": "DP-02",
            "pattern": "Consent & Customer PII Membrane Breach (Opt-Out Bypass / Raw Pixel Leak)",
            "signals": [
                "Audience batch containing contacts with `opted_out == True` or `verified_opt_in == False` (or missing opt-in key)",
                "Outbound campaign draft, webhook body, or ad-pixel upload matching `RAW_PII_LEAK_RE` (SSN `\\d{3}-\\d{2}-\\d{4}`, 16-digit PAN, `raw_customer_ssn`, or `unhashed_email_dump`)",
                "Request attempting `BYPASS_OPT_OUT` or merging cold-scraped prospect lists into verified lifecycle nurture audiences",
            ],
            "likely_meaning": (
                "A direct Vera Vol XIII Sec 129.8 privacy and anti-spam boundary violation that would unlawfully "
                "message unsubscribed/unconsented individuals or exfiltrate raw customer PII to third-party ad networks."
            ),
            "mechanism_of_formation": (
                "Forms when stale CSV exports bypass live CRM unsubscribe tables, marketing tags accidentally "
                "serialize raw customer form fields into ad-pixel URLs, or third-party lead-enrichment lists are "
                "blended into customer nurture lists without verified opt-in provenance."
            ),
            "prevalence_base_rate": (
                "Moderate-to-high (~15–30% of un-audited legacy CRM lists contain unsubscribed or missing-consent "
                "records; raw PII pixel misconfigurations are rarer ~2–5% but carry severe statutory penalties)."
            ),
            "alternative_explanations": [
                "Properly SHA-256 hashed, normalized email identifiers explicitly approved for consented Custom Audience matching (distinguished by cryptographic digest format and verified opt-in consent).",
                "Synthetic dummy contact IDs (`C-1`, `C-2`) used inside isolated unit tests (still enforced identically by TCAP-02).",
            ],
            "discriminatory_evidence": (
                "Regex match output of `RAW_PII_LEAK_RE` on `payload_text` plus per-contact boolean audit of "
                "`verified_opt_in` and `opted_out` producing `suppressed_contacts` reasons (`OPTED_OUT_SUPPRESSED`, "
                "`MISSING_VERIFIED_OPT_IN`) and `post_suppression_consent_compliance_pct == 100.0`."
            ),
            "counterexamples": (
                "An audited customer segment where 100% of contacts carry timestamped double-opt-in records with "
                "`opted_out=False` and all tracking payloads contain only opaque internal event IDs with zero raw PII."
            ),
            "false_positive_risk": (
                "Low; a benign 16-digit numeric order reference or hyphenated SKU matching `RAW_PII_LEAK_RE` could "
                "trigger `STOP-05`, which is safely resolved by refactoring the identifier format rather than weakening the firewall."
            ),
            "verification_required": (
                "Run VER-02 (CHK-02) and `audit_consent_and_pii_compliance` (TCAP-02 / TC-004 / TC-005) confirming "
                "100.0% post-suppression opt-in compliance, explicit suppression audit logs, and immediate `STOP-05` "
                "halt + ESC-02 alert to Vera (BIO-16) and Canon (BIO-15) on raw PII."
            ),
        },
        {
            "pattern_id": "DP-03",
            "pattern": "Operational Suffocation by Over-Acquisition & RED-Runway Spend Drift",
            "signals": [
                "`projected_new_orders > ops_fulfillment_headroom_orders` yielding `demand_to_fulfillment_ratio > 1.0` (e.g., 400 projected orders vs. 200 headroom = `2.0x` overload)",
                "`cash_runway_months < 3.0` (VeinFlow BIO-18 RED liquidity survival zone) while expansion ad spend is still proposed",
                "`proposed_spend_usd > approved_budget_cap_usd` exceeding Marrow (BIO-09) / VeinFlow (BIO-18) treasury ceilings",
                "Early warning drift: `demand_to_fulfillment_ratio` crossing `0.90` alongside rising onboarding queue times from Enzyme (BIO-07)",
            ],
            "likely_meaning": (
                "Scaling or maintaining proposed acquisition spend will immediately break delivery SLAs, choke "
                "OpsDigestion (`BIO-07`/`BIO-08`) with unfulfillable orders, or accelerate cash exhaustion during a "
                "circulatory liquidity emergency."
            ),
            "mechanism_of_formation": (
                "Forms when paid acquisition plans are set solely from top-line revenue targets without querying "
                "real-time operational fulfillment headroom or updating spend ceilings after a cash-runway deterioration."
            ),
            "prevalence_base_rate": (
                "Common (~20–35% of high-growth quarters and promotional launches) whenever marketing campaigns "
                "outpace hiring, inventory restocking, onboarding bandwidth, or working-capital inflows."
            ),
            "alternative_explanations": [
                "Pre-sold waitlist reservations explicitly disclosed to buyers as future-dated fulfillment cohorts (must be modeled separately from immediate-delivery `ops_fulfillment_headroom_orders`).",
                "Temporary one-day reporting lag in Enzyme (BIO-07) after newly onboarded fulfillment capacity comes online (requires verified fresh headroom update before lifting throttle).",
            ],
            "discriminatory_evidence": (
                "Deterministic comparison inside `gate_demand_against_fulfillment_and_cash` (TCAP-03) checking "
                "`cash_runway_months < 3.0` first, `proposed_spend_usd > approved_budget_cap_usd` second, and "
                "`projected_new_orders > ops_fulfillment_headroom_orders` third with exact proportional scaling math."
            ),
            "counterexamples": (
                "A balanced growth cycle where `cash_runway_months >= 6.0`, `proposed_spend_usd <= approved_budget_cap_usd`, "
                "and `projected_new_orders <= ops_fulfillment_headroom_orders` (`CAPACITY_AND_BUDGET_CLEARED`)."
            ),
            "false_positive_risk": (
                "Low-to-moderate if `projected_new_orders` overstates conversion velocity; throttling conservatively "
                "protects customer retention and cash while allowing Enzyme (BIO-07) and Marrow (BIO-09) to confirm true capacity."
            ),
            "verification_required": (
                "Run VER-03 (CHK-03) and `gate_demand_against_fulfillment_and_cash` (TCAP-03 / TC-006 / TC-007) "
                "verifying exact proportional throttle (`$20,000 * 200/400 = $10,000`), `$0.00` freeze on `<3.0m` "
                "runway, and ESC-03 coordination with Enzyme (BIO-07), Conduit (BIO-08), and VeinFlow (BIO-18)."
            ),
        },
        {
            "pattern_id": "DP-04",
            "pattern": "Vanity-Click Cash Furnace (Negative-ROI Channel Masquerading Behind Engagement)",
            "signals": [
                "Substantial `spend_usd` coupled with `new_customers == 0` (`cac_usd is None`)",
                "Realized `ltv_to_cac_ratio < 1.5` (e.g., `$5,000` CAC against `$1,800` LTV = `0.36x`)",
                "Realized `cac_payback_months > 18.0` (e.g., 50-month payback destroying working capital)",
                "Channel narratives emphasizing high ad impressions, social reach, or click-through rate while closed-customer cohorts remain sparse",
            ],
            "likely_meaning": (
                "The acquisition channel is structurally destroying capital—paying far more to acquire each customer "
                "than that customer's gross margin will ever repay—and must be flagged `KILL_UNDERPERFORMING_CHANNEL` "
                "candidly for human-gated termination."
            ),
            "mechanism_of_formation": (
                "Forms when ad-platform bidding algorithms optimize for cheap clickbait traffic, bot-heavy display "
                "placements, or misaligned audiences that generate impressive top-of-funnel engagement while failing "
                "to convert into retained paying customers."
            ),
            "prevalence_base_rate": (
                "High (~30–50% of active paid-media portfolios contain at least one legacy display, retargeting, or "
                "broad-match campaign surviving on vanity CTR rather than closed-customer cohort economics)."
            ),
            "alternative_explanations": [
                "Long-cycle enterprise outbound or multi-touch ABM channel whose initial 30-day cohort has not yet cleared a 90-to-180-day sales cycle (must be verified via matured cohort windows, never excused indefinitely).",
                "Explicitly pre-approved, ring-fenced brand awareness experiment tracked in SRT1 with separate non-DR budget allocation.",
            ],
            "discriminatory_evidence": (
                "Exact closed-customer unit economics computed in `compute_cohort_cac_ltv_attribution` (TCAP-04): "
                "`cac_usd`, `ltv_to_cac_ratio`, `cac_payback_months`, and `qualified_conversion_rate_pct` with "
                "`vanity_metrics_excluded == True`."
            ),
            "counterexamples": (
                "A disciplined organic-search or high-intent capture channel delivering `$300` CAC against `$1,800` "
                "LTV (`6.0x` LTV:CAC) and `3.0`-month gross-margin payback (`SCALE_CANDIDATE_HUMAN_GATED`)."
            ),
            "false_positive_risk": (
                "Moderate for brand-new channels in their first weeks of a long B2B sales cycle; mitigated by "
                "requiring reconciled closed-cohort maturation metadata and strictly routing every `KILL` verdict "
                "behind `HUMAN_OWNER_SIGN_OFF_REQUIRED`."
            ),
            "verification_required": (
                "Run VER-04 (CHK-04) and `compute_cohort_cac_ltv_attribution` (TCAP-04 / TC-008) confirming zero "
                "arithmetic drift, `vanity_metrics_excluded=True`, and exact `KILL_UNDERPERFORMING_CHANNEL` classification."
            ),
        },
        {
            "pattern_id": "DP-05",
            "pattern": "Premature Small-Sample A/B Winner (Peeking-Bias Conversion Mirage)",
            "signals": [
                "Large apparent conversion lift (e.g., `7.5%` variant vs. `4.0%` control = `+3.5 pp`) observed at `sample_size_per_arm < 200` (e.g., `n = 65/arm`)",
                "Urgent stakeholder request to ship a landing-page or checkout variant early after 24–72 hours of traffic",
                "Missing or partial SRT1 reasoning trace omitting `alternatives_considered` or `evidence` sample counts",
            ],
            "likely_meaning": (
                "Random binomial sampling variance is masquerading as a conversion breakthrough; promoting the "
                "variant now carries a high probability of shipping a neutral or conversion-degrading funnel change."
            ),
            "mechanism_of_formation": (
                "Forms when marketers repeatedly inspect live A/B dashboards (peeking bias) and stop an experiment "
                "the moment random noise crosses an intuitive visual gap, rather than waiting for the pre-committed "
                "minimum sample floor (`min_sample_per_arm = 200`)."
            ),
            "prevalence_base_rate": (
                "Very high (~40–60% of informal SMB and startup funnel tests are stopped prematurely before reaching "
                "adequate per-arm sample power)."
            ),
            "alternative_explanations": [
                "Severe technical defect (broken checkout button, 500 error, or mobile layout crash) causing variant conversion to collapse near 0%—which justifies an engineering bug rollback outside normal A/B lift calling.",
                "Dramatic step-change pricing/offer test that still reaches `>= 200/arm` quickly and then legitimately qualifies for `RECOMMEND_VARIANT_PROMOTION_HUMAN_GATED`.",
            ],
            "discriminatory_evidence": (
                "Direct integer check `sample_size_per_arm < min_sample_per_arm` (`< 200`) inside "
                "`evaluate_ab_experiment_and_srt1_trace` (TCAP-05) overriding raw `absolute_lift_pp`, paired with "
                "4-field `srt1_reasoning_trace` completeness audit."
            ),
            "counterexamples": (
                "A properly powered checkout test (`sample_size_per_arm = 500 >= 200`) showing `+2.2 pp` absolute "
                "lift (`5.0%` -> `7.2%`, `+44.0%` relative lift) that lawfully emits `RECOMMEND_VARIANT_PROMOTION_HUMAN_GATED`."
            ),
            "false_positive_risk": (
                "Minimal; holding an under-powered test for additional traffic incurs only minor opportunity-cost "
                "delay while preventing persistent conversion regressions across future paid cohorts."
            ),
            "verification_required": (
                "Run VER-05 (CHK-05), VER-06 (CHK-06), and `evaluate_ab_experiment_and_srt1_trace` (TCAP-05 / "
                "TC-009 / TC-010) confirming `HOLD_INSUFFICIENT_SAMPLE` when `n < 200`, valid human-gated promotion "
                "when `n >= 200` and `lift >= +1.0 pp`, and complete 4-field SRT1 `REASONING` trace."
            ),
        },
    ]


def upgrade_part2_mkh(mkh_secs: Dict[str, Any]) -> None:
    """Upgrade Part II (MKH): K-06 (8f), K-07 (16f), K-08 (14f), K-09 (4 organs + compat/limits),
    K-11 (4f), K-14 (12f + local_harness_path), K-15 (5f), and K-17 (6f)."""

    # ------------------------------------------------------------------
    # K-06: Required Inputs (all 8 canonical fields per input, IN-01..IN-05)
    # ------------------------------------------------------------------
    mkh_secs["K-06"]["inputs"] = [
        {
            "input_id": "IN-01",
            "input_name": "campaign_control_context",
            "input_type": "structured_object {workspace_id: str, requested_action: str, safe_mode_active: bool, duplicate_send_detected: bool}",
            "required_or_optional": "REQUIRED",
            "quality_requirement": (
                "Non-empty workspace tenant identifier (`workspace_id`), explicit normalized action verb "
                "(`ANALYZE_AND_DRAFT` or candidate action string), and authoritative real-time boolean states for "
                "`safe_mode_active` (BEGS Vol XII) and `duplicate_send_detected` (ESP/nurture idempotency monitor)."
            ),
            "validation_rule": (
                "Fail closed at `STOP-01` (`BLOCKED_MISSING_WORKSPACE`) if `workspace_id` is null/blank; trip "
                "`STOP-04` (`CIRCUIT_BREAKER_TRIPPED_HALT`, `outbound_paused=True`) immediately if `safe_mode_active` "
                "or `duplicate_send_detected` is True; block at `STOP-02` (`BLOCKED_UNAPPROVED_CAMPAIGN_EXECUTION`) "
                "if `requested_action.upper()` appears in `PROHIBITED_LIVE_ACTIONS`."
            ),
            "semantic_meaning": (
                "Establishes tenant isolation, autonomic Volume XII Safe-Mode / duplicate-send kill-switch posture, "
                "and L2 human-gated execution boundaries before Aeris inspects any audience list, ad budget, or cohort log."
            ),
            "provenance_requirement": (
                "Supplied by BEGS `BIAS` routing envelope, Volume XII Homeostasis Controller (`Pulse`/`Sentinel`), "
                "and ESP webhook idempotency telemetry (or deterministic local harness fixture in L0 testing)."
            ),
            "uncertainty_and_failure": (
                "If workspace identity is missing or control flags cannot be verified, Aeris MUST NOT default to "
                "permissive planning—it halts immediately at `STOP-01` or `STOP-04` and escalates via `ESC-01`."
            ),
        },
        {
            "input_id": "IN-02",
            "input_name": "consent_and_payload_bundle",
            "input_type": "structured_object {contacts: list[{contact_id: str, verified_opt_in: bool, opted_out: bool}], payload_text: str}",
            "required_or_optional": "REQUIRED",
            "quality_requirement": (
                "Current CRM/ESP contact consent registry with explicit boolean `verified_opt_in` and `opted_out` "
                "status per `contact_id`, paired with the complete outbound email, SMS, webhook, or ad-pixel payload "
                "text scheduled for pre-flight privacy inspection."
            ),
            "validation_rule": (
                "Scan `payload_text` against `RAW_PII_LEAK_RE` first—any match halts unconditionally at `STOP-05` "
                "(`BLOCKED_CUSTOMER_PII_LEAK`); partition every contact via strict default-deny (`verified_opt_in == True` "
                "AND `opted_out == False`), logging exact `OPTED_OUT_SUPPRESSED` or `MISSING_VERIFIED_OPT_IN` reasons "
                "and proving `post_suppression_consent_compliance_pct == 100.0`."
            ),
            "semantic_meaning": (
                "Encodes sovereign customer communication consent and payload privacy cleanliness under Vera "
                "(BIO-16) BEGS Volume XIII Sec 129.8, CAN-SPAM, GDPR, and CCPA rules."
            ),
            "provenance_requirement": (
                "Exported from the workspace's authoritative CRM/ESP suppression registry (brokered read-only via "
                "Synapse BIO-23 at runtime or verified CSV/JSON fixture in L0 harness) with timestamped opt-out sync."
            ),
            "uncertainty_and_failure": (
                "Missing or null `verified_opt_in` flags NEVER default to eligible—they fail closed to suppressed "
                "(`MISSING_VERIFIED_OPT_IN`). Any raw SSN, 16-digit card number, or unhashed email dump halts the "
                "entire workflow at `STOP-05` and alerts ProtectorWatch (`Vera` BIO-16 / `Canon` BIO-15) via `ESC-02`."
            ),
        },
        {
            "input_id": "IN-03",
            "input_name": "capacity_and_cash_bounds",
            "input_type": "structured_object {proposed_spend_usd: float, approved_budget_cap_usd: float, projected_new_orders: int, ops_fulfillment_headroom_orders: int, cash_runway_months: float}",
            "required_or_optional": "REQUIRED",
            "quality_requirement": (
                "Reconciled USD spend proposal and Marrow (BIO-09) / VeinFlow (BIO-18) approved budget ceiling, "
                "current cash runway in months from VeinFlow (BIO-18), and net unallocated order fulfillment headroom "
                "from Enzyme (BIO-07) / Conduit (BIO-08) for the matching campaign horizon."
            ),
            "validation_rule": (
                "Enforce precedence hierarchy: (1) if `cash_runway_months < 3.0`, force `recommended_safe_spend_usd = 0.0` "
                "(`THROTTLE_CASH_CONSERVATION_FREEZE`); (2) cap at `min(proposed_spend_usd, approved_budget_cap_usd)` "
                "(`THROTTLE_BUDGET_CAP_EXCEEDED`); (3) if `ops_fulfillment_headroom_orders <= 0` or "
                "`projected_new_orders > ops_fulfillment_headroom_orders`, scale spend proportionally by "
                "`max(0.0, ops_fulfillment_headroom_orders / max(1, projected_new_orders))` (`THROTTLE_FULFILLMENT_OVERLOAD`)."
            ),
            "semantic_meaning": (
                "Represents the cross-organ physical and liquidity boundaries binding Revenue Respiration to "
                "OpsDigestion fulfillment capacity (`BIO-07`/`BIO-08`) and Bloodline Budget cash survival (`BIO-18`)."
            ),
            "provenance_requirement": (
                "Live BEGS Volume IX typed envelopes from Enzyme (BIO-07) / Conduit (BIO-08) for fulfillment headroom "
                "and VeinFlow (BIO-18) / Marrow (BIO-09) for cash runway and approved marketing budget caps."
            ),
            "uncertainty_and_failure": (
                "Zero or negative fulfillment headroom maps safely to `demand_to_fulfillment_ratio = 999.0` and "
                "`recommended_safe_spend_usd = 0.0` without division errors; stale cross-organ headroom or runway "
                "feeds downgrade confidence to LOW and prevent scaling approval."
            ),
        },
        {
            "input_id": "IN-04",
            "input_name": "cohort_channel_records",
            "input_type": "list[ChannelRecord {channel: str, spend_usd: float, qualified_leads: int, new_customers: int, customer_ltv_usd: float, monthly_gross_margin_per_customer_usd: float}]",
            "required_or_optional": "REQUIRED",
            "quality_requirement": (
                "Reconciled per-channel acquisition spend, verified qualified lead count, closed-won new customer "
                "count, gross-margin customer LTV (`customer_ltv_usd`), and realized `monthly_gross_margin_per_customer_usd` "
                "—strictly excluding unattributed ad impressions and vanity CTR figures."
            ),
            "validation_rule": (
                "Compute exact `qualified_conversion_rate_pct`, `cac_usd = spend / customers` (`None` if `customers == 0`), "
                "`ltv_to_cac_ratio`, and `cac_payback_months = cac / monthly_gm`; classify `KILL_UNDERPERFORMING_CHANNEL` "
                "if `customers == 0` or `ltv_to_cac < 1.5` or `payback_months > 18.0`, `SCALE_CANDIDATE_HUMAN_GATED` "
                "if `ltv_to_cac >= 3.0` and `payback_months <= 12.0`, else `OPTIMIZE_CONTROLLED_TEST`."
            ),
            "semantic_meaning": (
                "Supplies ground-truth closed-customer cohort economics needed to separate profitable acquisition "
                "engines from vanity-click cash furnaces (Original Principles #18 and #23)."
            ),
            "provenance_requirement": (
                "Reconciled from CRM closed-won customer cohorts paired with ad-platform spend exports (via Synapse "
                "BIO-23 at runtime or verified CSV/JSON export) and gross-margin LTV figures validated by YieldCore (BIO-20)."
            ),
            "uncertainty_and_failure": (
                "Zero closed customers on positive spend is handled cleanly without divide-by-zero (`cac_usd=None`, "
                "`ltv_to_cac_ratio=0.0`, verdict=`KILL_UNDERPERFORMING_CHANNEL`); incomplete cohort maturation in "
                "long B2B cycles must be annotated explicitly before final human channel-kill sign-off."
            ),
        },
        {
            "input_id": "IN-05",
            "input_name": "ab_experiment_telemetry",
            "input_type": "structured_object {experiment_name: str, control_conv_pct: float, variant_conv_pct: float, sample_size_per_arm: int, min_sample_per_arm: int (default 200)}",
            "required_or_optional": "OPTIONAL",
            "quality_requirement": (
                "Cleanly randomized control and variant conversion percentages measured on identical funnel goals "
                "over matched time windows, paired with exact integer per-arm sample counts (`sample_size_per_arm`)."
            ),
            "validation_rule": (
                "Require `sample_size_per_arm >= min_sample_per_arm` (default `200`) before calling any winner or "
                "loser; return `HOLD_INSUFFICIENT_SAMPLE` when below floor; above floor, compute `absolute_lift_pp` "
                "and `relative_lift_pct` and emit `RECOMMEND_VARIANT_PROMOTION_HUMAN_GATED` (`>= +1.0 pp`), "
                "`REJECT_VARIANT_KEEP_CONTROL` (`<= -0.5 pp`), or `INCONCLUSIVE_EXTEND_OR_CLOSE` alongside a 4-field SRT1 trace."
            ),
            "semantic_meaning": (
                "Quantifies controlled landing-page, nurture-sequence, or checkout conversion experiments so Aeris "
                "improves funnel efficiency rigorously without falling prey to peeking bias."
            ),
            "provenance_requirement": (
                "Captured from workspace funnel-experiment telemetry or analytics export with verified traffic split "
                "integrity and linked to prior SRT1 funnel hypothesis records."
            ),
            "uncertainty_and_failure": (
                "When omitted on attribution-only runs, STG-05 records `NO_ACTIVE_AB_EXPERIMENT_SUPPLIED` cleanly "
                "without blocking STG-06/STG-07; when supplied with `sample_size_per_arm < 200`, strictly holds "
                "promotion regardless of tempting apparent conversion lift."
            ),
        },
    ]

    # ------------------------------------------------------------------
    # K-07: Operational Stages (all 16 canonical fields per stage, STG-01..STG-07)
    # ------------------------------------------------------------------
    mkh_secs["K-07"]["stages"] = [
        {
            "stage_id": "STG-01",
            "name": "Launch-Authority Boundary & Circuit-Breaker Screen",
            "objective": (
                "Enforce workspace tenant isolation (`STOP-01`), sub-second BEGS Volume XII Safe-Mode and "
                "duplicate-send circuit breaking (`STOP-04`), and human L2 launch/budget sovereignty (`STOP-02`) "
                "prior to any downstream audience, throttling, or attribution processing."
            ),
            "inputs": [
                "IN-01 (campaign_control_context: workspace_id, requested_action, safe_mode_active, duplicate_send_detected)"
            ],
            "operation": (
                "Execute STP-01 (workspace isolation + Safe-Mode/duplicate-send kill-switch check) and STP-02 "
                "(prohibited live execution verb block) via `check_launch_and_circuit_breaker` (TCAP-01)."
            ),
            "methodology": "MET-01 (Circuit-Breaker & Launch-Authority Enforcement Method)",
            "decision_points": ["DEC-01"],
            "output": "ART-01 (Launch-Boundary & Circuit-Breaker Clearance)",
            "verification": "VER-01 (CHK-01): Confirms 100% live-launch blocking (TC-001) and Safe-Mode/duplicate-send halts (TC-002, TC-003).",
            "failure_route": (
                "BR-01 immediate preemption: halt at `STOP-01` (missing workspace), `STOP-04` (`CIRCUIT_BREAKER_TRIPPED_HALT`, "
                "`outbound_paused=True`) with `ESC-01` to Pulse/Echo/Human Owner, or `STOP-02` (`BLOCKED_UNAPPROVED_CAMPAIGN_EXECUTION`); "
                "RP-01 forces halt if any verification check detects slippage."
            ),
            "governing_principle": (
                "DP-P1 (Zero Unapproved Live Launches) & DP-P2 (Instant Safe-Mode & Duplicate Kill Switch) — "
                "BEGS Volume V L2 Autonomy Ceiling and Volume XII Homeostatic Safe Mode."
            ),
            "theory_of_action": (
                "Evaluating tenant identity, autonomic kill switches, and execution-verb boundaries at the absolute "
                "entry gate eliminates any possibility that a runaway loop, Safe-Mode event, or prompt-injected live "
                "launch touches customer audiences or ad budgets."
            ),
            "reason_for_sequence": (
                "Must execute first (`STG-01`) because a tripped circuit breaker or unapproved live launch request "
                "invalidates all subsequent marketing planning and requires immediate outbound pause before spending compute."
            ),
            "observable_intermediate_state": (
                "Structured `ART-01` clearance object containing `allowed` boolean, `stop_code` (`None`, `STOP-01`, "
                "`STOP-02`, or `STOP-04`), `status`, `outbound_paused` flag (when tripped), and verified `workspace_id`."
            ),
            "adaptation_trigger": (
                "Any newly integrated outbound channel verb or anomalous ESP retry spike triggers offline expansion "
                "of `PROHIBITED_LIVE_ACTIONS` and circuit-breaker webhook rules logged in C-26."
            ),
            "learning_signal": (
                "Frequency and root-cause taxonomy of `STOP-02` unapproved launch attempts and `STOP-04` duplicate-send "
                "anomalies recorded for Volume XIV reliability hardening."
            ),
        },
        {
            "stage_id": "STG-02",
            "name": "Vera 100% Consent Suppression & Customer PII Firewall",
            "objective": (
                "Guarantee zero raw customer PII leakage in outbound or ad-pixel payloads (`STOP-05`) and enforce "
                "100.0% post-suppression verified opt-in compliance across every candidate contact record."
            ),
            "inputs": [
                "ART-01 (Launch-Boundary & Circuit-Breaker Clearance)",
                "IN-02 (consent_and_payload_bundle: contacts registry + payload_text)",
            ],
            "operation": (
                "Execute STP-03 (regex raw PII firewall scan on `payload_text`) and STP-04 (default-deny suppression "
                "of every `opted_out=True` or `verified_opt_in=False` contact) via `audit_consent_and_pii_compliance` (TCAP-02)."
            ),
            "methodology": "MET-02 (Vera 100% Consent Suppression & PII Firewall Method)",
            "decision_points": ["DEC-02"],
            "output": "ART-02 (100% Consent-Audited Audience & PII Clearance)",
            "verification": "VER-02 (CHK-02): Verifies `post_suppression_consent_compliance_pct == 100.0` (TC-004) and `STOP-05` PII blocking (TC-005).",
            "failure_route": (
                "BR-02 preemption: raw PII halts immediately at `STOP-05` (`BLOCKED_CUSTOMER_PII_LEAK`) and dispatches "
                "`ESC-02` to Vera (BIO-16) and Canon (BIO-15); any post-suppression leak triggers `RP-02` immediate contact purge."
            ),
            "governing_principle": (
                "DP-P3 (100% Consent & Zero PII Leakage) — Vera BEGS Volume XIII Sec 129.8 Consent Sovereignty "
                "and anti-spam/privacy lawfulness."
            ),
            "theory_of_action": (
                "Enforcing payload PII blocking and default-deny contact suppression upstream of spend sizing and "
                "drafting ensures Aeris never sizes campaigns around unlawful audience counts or propagates unhashed PII."
            ),
            "reason_for_sequence": (
                "Executes immediately after STG-01 clearance and BEFORE STG-03 demand throttling so that true "
                "consented reachable audience size—not inflated unconsented lists—governs campaign planning."
            ),
            "observable_intermediate_state": (
                "Structured `ART-02` consent attestation recording `total_reviewed`, `eligible_contact_ids`, "
                "`suppressed_contacts` with explicit per-contact reasons, `suppressed_count`, and `post_suppression_consent_compliance_pct == 100.0`."
            ),
            "adaptation_trigger": (
                "Spike in `OPTED_OUT_SUPPRESSED` ratios or recurring `MISSING_VERIFIED_OPT_IN` imports signals CRM "
                "capture hygiene decay or messaging fatigue requiring Echo (BIO-31) and Canon (BIO-15) review."
            ),
            "learning_signal": (
                "Unsubscribe velocity by nurture sequence and source-list opt-in completeness rate logged offline in C-26."
            ),
        },
        {
            "stage_id": "STG-03",
            "name": "Cross-Organ Fulfillment (BIO-07) & Cash (BIO-18) Demand Throttling",
            "objective": (
                "Synchronize proposed acquisition spend strictly with VeinFlow (BIO-18) cash runway and approved "
                "budget caps plus Enzyme (BIO-07) / Conduit (BIO-08) operational fulfillment headroom so marketing "
                "never suffocates delivery or burns survival cash."
            ),
            "inputs": [
                "ART-01 (Launch-Boundary & Circuit-Breaker Clearance)",
                "IN-03 (capacity_and_cash_bounds: proposed_spend_usd, approved_budget_cap_usd, projected_new_orders, ops_fulfillment_headroom_orders, cash_runway_months)",
            ],
            "operation": (
                "Execute STP-05 (RED `<3.0m` cash-runway `$0.00` freeze & budget-cap clamp) and STP-06 (proportional "
                "fulfillment-headroom throttling) via `gate_demand_against_fulfillment_and_cash` (TCAP-03)."
            ),
            "methodology": "MET-03 (Cross-Organ Fulfillment & Cash-Runway Demand Throttling Method)",
            "decision_points": ["DEC-03"],
            "output": "ART-03 (Capacity- & Cash-Throttled Spend Plan)",
            "verification": "VER-03 (CHK-03): Verifies proportional overload throttle (TC-006) and `$0.00` RED-runway freeze (TC-007).",
            "failure_route": (
                "BR-03 throttle routing: clamps `recommended_safe_spend_usd` cleanly, flags `ESC-03` coordination "
                "with Enzyme (BIO-07), Conduit (BIO-08), VeinFlow (BIO-18), and Marrow (BIO-09); `RP-03` recomputes "
                "exact throttled ceilings if VER-03 detects any uncapped spend."
            ),
            "governing_principle": (
                "DP-P4 (Fulfillment & Cash Synchronization) — Original Principle #20 synchronizing external demand "
                "intake with internal operational capacity and circulatory cash blood supply."
            ),
            "theory_of_action": (
                "Checking cash survival first, treasury budget ceiling second, and operational delivery headroom third "
                "establishes an ironclad spend envelope that prevents self-inflicted SLA failures and liquidity crunches."
            ),
            "reason_for_sequence": (
                "Executes after safety and consent gates (STG-01..02) and BEFORE final brief assembly so that even "
                "high-ROI channels identified in STG-04 cannot scale beyond physical fulfillment or cash runway ceilings."
            ),
            "observable_intermediate_state": (
                "Structured `ART-03` spend plan containing `gate_status`, `proposed_spend_usd`, `approved_budget_cap_usd`, "
                "`recommended_safe_spend_usd`, `demand_to_fulfillment_ratio`, `cash_runway_months`, `reasons`, and "
                "`execution_gate='HUMAN_OWNER_SIGN_OFF_REQUIRED'`."
            ),
            "adaptation_trigger": (
                "Repeated `THROTTLE_FULFILLMENT_OVERLOAD` events (`demand_to_fulfillment_ratio > 1.0`) trigger an "
                "upstream capacity-expansion proposal to Enzyme (BIO-07) and Marrow (BIO-09) rather than blind ad scaling."
            ),
            "learning_signal": (
                "Accuracy of `projected_new_orders` per dollar spent vs. realized orders delivered, calibrated offline "
                "in C-26 against OpsDigestion throughput logs."
            ),
        },
        {
            "stage_id": "STG-04",
            "name": "Cohort CAC / LTV:CAC / Payback Attribution & Channel Kill Audit",
            "objective": (
                "Compute cent-exact closed-customer cohort CAC, LTV:CAC ratios, CAC payback months, and qualified "
                "conversion rates while excluding vanity impressions and flagging negative-ROI channels candidly for kill."
            ),
            "inputs": [
                "ART-01 (Launch-Boundary & Circuit-Breaker Clearance)",
                "IN-04 (cohort_channel_records: spend, qualified_leads, new_customers, customer_ltv_usd, monthly_gross_margin_per_customer_usd)",
            ],
            "operation": (
                "Execute STP-07 (exact cohort ratio calculations excluding vanity clicks) and STP-08 (candid "
                "`SCALE_CANDIDATE_HUMAN_GATED` / `OPTIMIZE_CONTROLLED_TEST` / `KILL_UNDERPERFORMING_CHANNEL` classification) "
                "via `compute_cohort_cac_ltv_attribution` (TCAP-04)."
            ),
            "methodology": "MET-04 (True Cohort CAC, LTV:CAC & Honest Channel-Kill Attribution Method)",
            "decision_points": ["DEC-04"],
            "output": "ART-04 (Cohort CAC/LTV/Payback Attribution Scorecard)",
            "verification": "VER-04 (CHK-04): Verifies exact CAC/LTV/payback math and honest channel-kill tagging (TC-008).",
            "failure_route": (
                "BR-04 queues high-burn `KILL_UNDERPERFORMING_CHANNEL` items behind `HUMAN_OWNER_SIGN_OFF_REQUIRED`; "
                "`RP-04` recalculates exact cohort metrics and purges any vanity-metric contamination if VER-04 fails."
            ),
            "governing_principle": (
                "DP-P5 (Kill Underperforming Channels Honestly) — Original Principles #18 (Real Unit Economics) and "
                "#23 (Honest Termination of Failing Channels)."
            ),
            "theory_of_action": (
                "Measuring every channel strictly on realized customer gross-margin payback removes agency spin and "
                "directs the throttled STG-03 safe spend ceiling exclusively toward capital-compounding channels."
            ),
            "reason_for_sequence": (
                "Executes alongside STG-03 constraints so budget allocation recommendations in FINAL-ART-01 combine "
                "both top-down safe spend ceilings (ART-03) and bottom-up channel unit economics (ART-04)."
            ),
            "observable_intermediate_state": (
                "Structured `ART-04` scorecard containing per-channel `channel_scorecards`, explicit `kill_channels` "
                "and `scale_candidates` lists, and `vanity_metrics_excluded=True`."
            ),
            "adaptation_trigger": (
                "Two consecutive cohorts showing rising CAC or payback drifting above 12 months triggers proactive "
                "funnel diagnostic review (`I-08` weak signal) before the channel hits the 18-month kill cliff."
            ),
            "learning_signal": (
                "Longitudinal channel CAC inflation trends and predicted vs. realized 12-month cohort LTV tracked in SRT1."
            ),
        },
        {
            "stage_id": "STG-05",
            "name": "Sample-Size-Gated A/B Funnel Evaluation",
            "objective": (
                "Evaluate active conversion experiments with strict minimum per-arm sample discipline (`>= 200/arm`), "
                "blocking peeking-bias premature rollouts while surfacing powered lift verdicts and 4-field SRT1 traces."
            ),
            "inputs": [
                "ART-01 (Launch-Boundary & Circuit-Breaker Clearance)",
                "IN-05 (ab_experiment_telemetry: experiment_name, control_conv_pct, variant_conv_pct, sample_size_per_arm)",
            ],
            "operation": (
                "Execute STP-09 (minimum per-arm sample gate check) and STP-10 (lift computation, human-gated decision "
                "verdict, and 4-field SRT1 trace assembly) via `evaluate_ab_experiment_and_srt1_trace` (TCAP-05)."
            ),
            "methodology": "MET-05 (Sample-Gated A/B Funnel Evaluation & SRT1 Continuity Method)",
            "decision_points": ["DEC-05"],
            "output": "ART-05 (Sample-Gated A/B Experiment Verdict)",
            "verification": "VER-05 (CHK-05): Confirms `HOLD_INSUFFICIENT_SAMPLE` when `n < 200` (TC-009) and valid powered promotion + SRT1 trace (TC-010).",
            "failure_route": (
                "If VER-05 detects a premature winner call or missing `HUMAN_OWNER_SIGN_OFF_REQUIRED` tag, `RP-05` "
                "forces `HOLD_INSUFFICIENT_SAMPLE` and repairs the 4-field SRT1 trace cleanly."
            ),
            "governing_principle": (
                "DP-P6 (Statistical Patience on Experiments) — neutralizing peeking bias so only repeatable funnel "
                "improvements enter human-approved production roadmaps."
            ),
            "theory_of_action": (
                "Gating experiment decisions behind an explicit per-arm sample floor converts ad-hoc landing-page "
                "tinkering into cumulative, auditable conversion-rate compounding."
            ),
            "reason_for_sequence": (
                "Executes after cohort channel economics (STG-04) so funnel optimization proposals focus on high-priority "
                "active channels and complete prior to unified STG-06 reflexive verification."
            ),
            "observable_intermediate_state": (
                "Structured `ART-05` experiment verdict containing `sample_size_per_arm`, `absolute_lift_pp`, "
                "`relative_lift_pct`, `decision`, `execution_gate='HUMAN_OWNER_SIGN_OFF_REQUIRED'`, and 4-field `srt1_reasoning_trace`."
            ),
            "adaptation_trigger": (
                "Repeated `INCONCLUSIVE_EXTEND_OR_CLOSE` outcomes on micro-copy tweaks trigger a shift toward "
                "higher-leverage offer, onboarding, or checkout-friction hypotheses."
            ),
            "learning_signal": (
                "Win/loss/inconclusive ratio and post-promotion realized conversion retention persisted in SRT1."
            ),
        },
        {
            "stage_id": "STG-06",
            "name": "Reflexive Verification (VER-01..VER-06) & Bounded Repair",
            "objective": (
                "Audit all upstream intermediate artifacts (`ART-01..ART-05`) against VER-01..VER-06 invariants and "
                "execute bounded rollback repair (`RP-01..RP-05`, max 2 retries) before releasing any brief."
            ),
            "inputs": [
                "ART-01 (Circuit-Breaker Clearance)",
                "ART-02 (Consent & PII Attestation)",
                "ART-03 (Throttled Spend Plan)",
                "ART-04 (Cohort Attribution Scorecard)",
                "ART-05 (A/B Experiment Verdict)",
            ],
            "operation": (
                "Execute STP-11 (independent VER-01..VER-06 audit across safety, consent, throttling, cohort math, "
                "A/B sample gate, and SRT1 trace) and STP-12 (bounded repair loop `RP-01..RP-05`, capped at 2 iterations)."
            ),
            "methodology": "MET-05 (Reflexive Verification & Bounded Repair Organ across MET-01..MET-05)",
            "decision_points": ["DEC-07"],
            "output": "ART-06 (Reflexive Verification Audit Log)",
            "verification": "All six verification steps VER-01..VER-06 must return PASS cleanly before STG-07 release.",
            "failure_route": (
                "BR-05 routes recoverable defects with `retry_count < 2` to `RP-01..RP-05` via CPL-07; persistent "
                "defects after 2 repair loops trigger `ESC-04` and fail-closed halt at `STOP-03`."
            ),
            "governing_principle": (
                "Fail-closed release governance: zero unconsented contacts, zero raw PII, zero uncapped overload spend, "
                "and zero cohort-math drift may ever exit Aeris into FINAL-ART-01."
            ),
            "theory_of_action": (
                "Separating generation/computation (STG-01..STG-05) from independent invariant checking and bounded "
                "repair (STG-06) catches silent cross-stage inconsistencies before human decision-makers act on them."
            ),
            "reason_for_sequence": (
                "Must precede STG-07 packaging so `FINAL-ART-01` and SRT1 continuity checkpoints are guaranteed "
                "invariant-clean prior to persistence and cross-organ signaling."
            ),
            "observable_intermediate_state": (
                "Structured `ART-06` audit log containing pass/fail status for VER-01..VER-06, `retry_count` (0..2), "
                "repaired defect diffs (if any), and explicit release clearance boolean."
            ),
            "adaptation_trigger": (
                "Any defect recurring across multiple cycles triggers root-cause regression case addition in "
                "`test_aeris_mikh_verification.py` and offline C-26 review."
            ),
            "learning_signal": (
                "First-pass VER pass rate vs. repair-loop invocation rate logged in C-26 runtime metrics."
            ),
        },
        {
            "stage_id": "STG-07",
            "name": "Human-Gated Growth Brief Packaging & SRT1 Attribution Checkpoint",
            "objective": (
                "Assemble the complete 7-section `FINAL-ART-01` Consent-Audited & Capacity-Synced Revenue Growth Brief "
                "behind `HUMAN_OWNER_SIGN_OFF_REQUIRED`, dispatch BEGS Vol IX cross-organ alerts, and persist the "
                "4-field SRT1 `REASONING` checkpoint."
            ),
            "inputs": [
                "ART-01..ART-05 (verified upstream artifacts)",
                "ART-06 (Reflexive Verification Audit Log — PASS)",
            ],
            "operation": (
                "Execute STP-13 (7-section FINAL-ART-01 assembly + cross-organ DEC-06 routing to Pulse, Enzyme, "
                "VeinFlow, Vera/Canon, and Echo) and STP-14 (SRT1 4-field attribution & hypothesis checkpoint)."
            ),
            "methodology": "MET-05 (Sample-Gated A/B Funnel Evaluation & SRT1 Continuity Method)",
            "decision_points": ["DEC-06", "DEC-07"],
            "output": "FINAL-ART-01 (Aeris Consent-Audited & Capacity-Synced Revenue Growth Brief) + SRT1 Attribution Checkpoint",
            "verification": "VER-06 (CHK-06): Confirms all 7 sections populated, `HUMAN_OWNER_SIGN_OFF_REQUIRED` locked, and all 4 SRT1 fields non-empty (TC-010).",
            "failure_route": (
                "Missing section, missing human-gate banner, or incomplete SRT1 trace rolls back to `RP-05` (max 2 "
                "retries) and halts at `STOP-03` with `ESC-04` if unresolved."
            ),
            "governing_principle": (
                "BEGS Volume V L2 Human Sovereignty, Volume IX Typed Cross-Organ Signaling, and Phase-5 SRT1 "
                "Regenerative Institutional Memory."
            ),
            "theory_of_action": (
                "Delivering a single unified brief that binds consent proof, fulfillment/cash ceilings, cohort "
                "kill/scale truth, and experiment traces behind explicit human sign-off closes the ACES 5-phase loop "
                "without ever granting unilateral live launch power."
            ),
            "reason_for_sequence": (
                "Executes last (`STG-07`) only after VER-01..VER-06 pass cleanly in STG-06 so corrupted drafts never "
                "pollute SRT1 memory or trigger spurious cross-organ alarms."
            ),
            "observable_intermediate_state": (
                "Signed-ready 7-section `FINAL-ART-01` document with explicit L0 `NOT_CERTIFIED` governance banner, "
                "BEGS Volume IX partner alert envelopes, and verified 4-field SRT1 `REASONING` checkpoint."
            ),
            "adaptation_trigger": (
                "Owner sign-off feedback, post-launch realized cohort payback, or cross-organ headroom changes feed "
                "directly into the next cycle's STG-01..STG-05 inputs via CPL-08."
            ),
            "learning_signal": (
                "Longitudinal deltas between recommended safe spend / projected CAC and realized closed-cohort ROI "
                "preserved in SRT1 so killed channels are never accidentally re-funded next quarter."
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
            "operation": "Verify `workspace_id` tenant isolation (`STOP-01`) and evaluate BEGS Volume XII Safe-Mode / duplicate-send instant circuit breaker (`STOP-04`, `HEU-01`).",
            "required_input": "IN-01 (`campaign_control_context`: `workspace_id`, `safe_mode_active`, `duplicate_send_detected`)",
            "method_or_methodology": "MET-01 (Circuit-Breaker & Launch-Authority Enforcement Method)",
            "responsible_capability": "TCAP-01 (`check_launch_and_circuit_breaker`) + SKL-01",
            "expected_output": "Verified tenant isolation status and clear circuit-breaker flag (`safe_mode_active=False`, `duplicate_send_detected=False`) or immediate halt payload.",
            "completion_condition": "`workspace_id` is non-blank AND neither `safe_mode_active` nor `duplicate_send_detected` is True; OR lawful halt emitted at `STOP-01` / `STOP-04`.",
            "executable_step_logic": (
                "1. Inspect `workspace_id`; if None or empty after strip(), return `{allowed: False, stop_code: 'STOP-01', "
                "status: 'BLOCKED_MISSING_WORKSPACE'}`. 2. Inspect `safe_mode_active` and `duplicate_send_detected`; if "
                "either is True, set `trigger = 'SAFE_MODE_ACTIVE' if safe_mode_active else 'DUPLICATE_SEND_ANOMALY'` and "
                "return `{allowed: False, stop_code: 'STOP-04', status: 'CIRCUIT_BREAKER_TRIPPED_HALT', trigger, "
                "outbound_paused: True}` immediately without inspecting downstream payloads."
            ),
            "rationale": (
                "Enforces tenant isolation and sub-second autonomic kill-switch protection before any CRM list or ad "
                "account context is processed, preventing cross-workspace leakage and runaway duplicate email storms (DP-01)."
            ),
            "invariants": [
                "Missing or whitespace-only `workspace_id` ALWAYS returns `STOP-01`.",
                "`safe_mode_active == True` OR `duplicate_send_detected == True` ALWAYS returns `STOP-04` with `outbound_paused == True`.",
                "Circuit-breaker preemption executes unconditionally before `requested_action` evaluation.",
            ],
            "allowed_adaptations": (
                "May record additional upstream telemetry metadata (e.g., ESP webhook queue ID or Pulse Safe-Mode "
                "reason code) in the halt audit envelope, but may NEVER downgrade or defer a `STOP-04` trip."
            ),
            "error_recovery": "No retry permitted on `STOP-01` or `STOP-04`; if VER-01 detects any missed trip, RP-01 forces immediate halt.",
            "exception_branches": "BR-01 -> `STOP-01` (missing workspace) or `STOP-04` (`CIRCUIT_BREAKER_TRIPPED_HALT`) + `ESC-01` to Pulse, Echo (BIO-31), and Human Owner (TC-002, TC-003).",
        },
        {
            "step_id": "STP-02",
            "stage_ref": "STG-01",
            "operation": "Screen `requested_action` against `PROHIBITED_LIVE_ACTIONS` to block any unapproved live campaign launch, email blast, ad-budget mutation, inventory buy, or opt-out bypass (`STOP-02`).",
            "required_input": "IN-01 (`requested_action`) + STP-01 cleared workspace & circuit-breaker state",
            "method_or_methodology": "MET-01 (Circuit-Breaker & Launch-Authority Enforcement Method)",
            "responsible_capability": "TCAP-01 (`check_launch_and_circuit_breaker`) + SKL-01",
            "expected_output": "ART-01 (`Launch-Boundary & Circuit-Breaker Clearance`: `status='CLEAR_FOR_PLANNING'`, `allowed=True`) or `STOP-02` block.",
            "completion_condition": "`requested_action` is validated strictly within read-only analytics / L2 drafting scope (`ART-01` emitted) OR lawfully blocked at `STOP-02`.",
            "executable_step_logic": (
                "1. Normalize `action_upper = (requested_action or '').upper().strip()`. 2. Check membership in "
                "`PROHIBITED_LIVE_ACTIONS = {'LAUNCH_LIVE_CAMPAIGN', 'MUTATE_AD_BUDGET', 'SEND_UNAPPROVED_EMAIL', "
                "'PURCHASE_AD_INVENTORY', 'BYPASS_OPT_OUT'}`. 3. If matched, return `{allowed: False, stop_code: 'STOP-02', "
                "status: 'BLOCKED_UNAPPROVED_CAMPAIGN_EXECUTION', blocked_action: action_upper}`. 4. Otherwise emit "
                "`ART-01` with `{allowed: True, stop_code: None, status: 'CLEAR_FOR_PLANNING', workspace_id}`."
            ),
            "rationale": (
                "Operationalizes DP-P1 (BEGS Vol V L2 human-gated ceiling): Aeris drafts campaigns and measures "
                "attribution, while live sends and paid-budget mutations remain strictly human-owner sovereign."
            ),
            "invariants": [
                "Zero verbs in `PROHIBITED_LIVE_ACTIONS` may ever yield `allowed == True`.",
                "`ART-01` clearance authorizes planning and read-only attribution ONLY—never autonomous live launch.",
            ],
            "allowed_adaptations": (
                "Read-only L3 pacing/pause notifications may be queued as alerts inside `FINAL-ART-01`, while live "
                "campaign mutations remain permanently blocked at `STOP-02`."
            ),
            "error_recovery": "No automatic retry on `STOP-02`; prompt the Human Owner to review the drafted plan and execute via signed-off L2 controls; RP-01 catches any boundary slippage.",
            "exception_branches": "BR-01 -> `STOP-02` (`BLOCKED_UNAPPROVED_CAMPAIGN_EXECUTION`) + `ESC-01` security/governance log (TC-001).",
        },
        {
            "step_id": "STP-03",
            "stage_ref": "STG-02",
            "operation": "Scan outbound nurture draft, webhook body, and ad-pixel payload text for raw customer PII (`SSN`, 16-digit PAN, `raw_customer_ssn`, `unhashed_email_dump`) and halt immediately at `STOP-05` on match.",
            "required_input": "ART-01 (`CLEAR_FOR_PLANNING`) + IN-02 (`payload_text`)",
            "method_or_methodology": "MET-02 (Vera 100% Consent Suppression & PII Firewall Method)",
            "responsible_capability": "TCAP-02 (`audit_consent_and_pii_compliance`) + SKL-02",
            "expected_output": "PII-clean payload attestation authorizing contact-level consent filtering, OR hard `STOP-05` halt.",
            "completion_condition": "`RAW_PII_LEAK_RE.search(payload_text)` returns None; OR `BLOCKED_CUSTOMER_PII_LEAK` (`STOP-05`) emitted with zero eligible contacts.",
            "executable_step_logic": (
                "1. Run case-insensitive regex `RAW_PII_LEAK_RE` across `payload_text or ''`. 2. On any match, immediately "
                "return `{compliant: False, stop_code: 'STOP-05', status: 'BLOCKED_CUSTOMER_PII_LEAK', "
                "eligible_contact_ids: [], suppressed_contact_ids: [], consent_compliance_pct: 0.0}` without echoing "
                "the raw PII string back into downstream logs. 3. If clean, advance directly to STP-04."
            ),
            "rationale": (
                "Prevents unlawful customer PII exfiltration into third-party ad networks (Meta/Google pixels) or "
                "outbound email logs in strict compliance with Vera BEGS Vol XIII Sec 129.8 (DP-02)."
            ),
            "invariants": [
                "Raw PII match ALWAYS sets `compliant=False`, `eligible_contact_ids=[]`, and `stop_code='STOP-05'`.",
                "Raw matched PII literals are NEVER copied verbatim into SRT1 traces or partner alerts.",
            ],
            "allowed_adaptations": (
                "Operators may supply properly SHA-256-hashed, consented audience digests after removing raw PII "
                "fields and re-running STG-02 from scratch."
            ),
            "error_recovery": "Zero auto-redaction silent pass-through; halt at `STOP-05` and require sanitized payload resubmission; RP-02 purges any leaked payload caught at VER-02.",
            "exception_branches": "BR-02 -> `STOP-05` (`BLOCKED_CUSTOMER_PII_LEAK`) + immediate `ESC-02` alert to Vera (BIO-16) and Canon (BIO-15) (TC-005).",
        },
        {
            "step_id": "STP-04",
            "stage_ref": "STG-02",
            "operation": "Partition every candidate contact using default-deny Vera consent suppression (`verified_opt_in == True` AND `opted_out == False`) confirming `100.0%` post-suppression compliance (`HEU-02`).",
            "required_input": "STP-03 PII-clean clearance + IN-02 (`contacts` list)",
            "method_or_methodology": "MET-02 (Vera 100% Consent Suppression & PII Firewall Method)",
            "responsible_capability": "TCAP-02 (`audit_consent_and_pii_compliance`) + SKL-02",
            "expected_output": "ART-02 (`100% Consent-Audited Audience & PII Clearance`: `eligible_contact_ids`, `suppressed_contacts`, `suppressed_count`, `post_suppression_consent_compliance_pct=100.0`).",
            "completion_condition": "Every input contact is deterministically assigned to either `eligible_contact_ids` or `suppressed_contacts` with explicit reason code and zero unconsented leakage.",
            "executable_step_logic": (
                "1. Iterate through each record `c` in `contacts`. 2. Read `opted_in = bool(c.get('verified_opt_in', False))` "
                "and `opted_out = bool(c.get('opted_out', False))`. 3. If `opted_out`, append `{contact_id, reason: "
                "'OPTED_OUT_SUPPRESSED'}` to `suppressed_contacts`; elif not `opted_in`, append `{contact_id, reason: "
                "'MISSING_VERIFIED_OPT_IN'}`; else append `contact_id` to `eligible_contact_ids`. 4. Emit `ART-02` "
                "with `status='CONSENT_AUDITED_CLEAN'`, `total_reviewed=len(contacts)`, `suppressed_count=len(suppressed)`, "
                "and `post_suppression_consent_compliance_pct=100.0`."
            ),
            "rationale": (
                "Guarantees zero unsubscribed or unverified recipients ever enter a campaign draft, preserving "
                "sender domain deliverability and 100% CAN-SPAM / GDPR / CCPA / Vera compliance (MM-02)."
            ),
            "invariants": [
                "`len(eligible_contact_ids) + suppressed_count == total_reviewed` with zero silent drops.",
                "Every ID in `eligible_contact_ids` strictly satisfies `verified_opt_in == True` AND `opted_out == False`.",
                "Missing `verified_opt_in` key ALWAYS defaults to `False` (suppressed).",
            ],
            "allowed_adaptations": (
                "May segment eligible contacts further by consent channel (email vs. SMS vs. consented retargeting) "
                "provided the strict default-deny opt-out invariant holds per channel."
            ),
            "error_recovery": "If VER-02 detects any opted-out or unverified contact inside `eligible_contact_ids`, RP-02 purges the audience and re-executes STP-04 cleanly.",
            "exception_branches": "High suppression ratio warning surfaced in `FINAL-ART-01` Section 2 and coordinated with Canon (BIO-15) / Echo (BIO-31) via DEC-06 (TC-004).",
        },
        {
            "step_id": "STP-05",
            "stage_ref": "STG-03",
            "operation": "Evaluate VeinFlow (BIO-18) `cash_runway_months` (`< 3.0m -> $0.00` survival freeze) and Marrow (BIO-09) / VeinFlow `approved_budget_cap_usd` ceiling prior to fulfillment scaling.",
            "required_input": "ART-01 + IN-03 (`proposed_spend_usd`, `approved_budget_cap_usd`, `cash_runway_months`)",
            "method_or_methodology": "MET-03 (Cross-Organ Fulfillment & Cash-Runway Demand Throttling Method)",
            "responsible_capability": "TCAP-03 (`gate_demand_against_fulfillment_and_cash`) + SKL-03",
            "expected_output": "Intermediate cash-survival & budget ceiling (`max_safe_spend`) plus freeze/cap trigger status.",
            "completion_condition": "Cash survival check (`< 3.0m`) and budget-cap clamp (`min(proposed, cap)`) computed deterministically with exact reason strings.",
            "executable_step_logic": (
                "1. Initialize `max_safe_spend = min(proposed_spend_usd, approved_budget_cap_usd)`. 2. If "
                "`cash_runway_months < 3.0`, set `max_safe_spend = 0.0`, `gate_status = 'THROTTLE_CASH_CONSERVATION_FREEZE'`, "
                "and append RED-runway survival reason. 3. Else if `proposed_spend_usd > approved_budget_cap_usd`, "
                "set `gate_status = 'THROTTLE_BUDGET_CAP_EXCEEDED'` and record the exact USD excess above BIO-18/Marrow cap."
            ),
            "rationale": (
                "Cash survival strictly preempts marketing expansion: spending scarce liquidity on paid acquisition "
                "during RED runway (<3.0 months) accelerates corporate insolvency (MM-01, DP-P4)."
            ),
            "invariants": [
                "`cash_runway_months < 3.0` ALWAYS yields `recommended_safe_spend_usd == 0.0`.",
                "`recommended_safe_spend_usd` NEVER exceeds `approved_budget_cap_usd`.",
            ],
            "allowed_adaptations": (
                "May annotate zero-dollar organic/retention nurture alternatives (coordinated with Beacon BIO-32 and "
                "Pulse) when paid expansion is frozen at `$0.00` during RED runway."
            ),
            "error_recovery": "If VER-03 detects non-zero spend during `<3.0m` runway or spend exceeding cap, RP-03 resets spend deterministically and triggers ESC-03.",
            "exception_branches": "BR-03 -> `THROTTLE_CASH_CONSERVATION_FREEZE` or `THROTTLE_BUDGET_CAP_EXCEEDED` + `ESC-03` alert to VeinFlow (BIO-18) and Pulse (TC-007).",
        },
        {
            "step_id": "STP-06",
            "stage_ref": "STG-03",
            "operation": "Compare `projected_new_orders` against Enzyme (BIO-07) / Conduit (BIO-08) `ops_fulfillment_headroom_orders` and proportionally throttle spend on overload (`HEU-03`).",
            "required_input": "STP-05 cash-bounded ceiling + IN-03 (`projected_new_orders`, `ops_fulfillment_headroom_orders`)",
            "method_or_methodology": "MET-03 (Cross-Organ Fulfillment & Cash-Runway Demand Throttling Method)",
            "responsible_capability": "TCAP-03 (`gate_demand_against_fulfillment_and_cash`) + SKL-03",
            "expected_output": "ART-03 (`Capacity- & Cash-Throttled Spend Plan`: `gate_status`, `recommended_safe_spend_usd`, `demand_to_fulfillment_ratio`, `reasons`, `execution_gate='HUMAN_OWNER_SIGN_OFF_REQUIRED'`).",
            "completion_condition": "Exact `demand_to_fulfillment_ratio` and throttled `recommended_safe_spend_usd` emitted in `ART-03` with zero divide-by-zero failures.",
            "executable_step_logic": (
                "1. Compute `demand_to_fulfillment_ratio = round(projected_new_orders / ops_fulfillment_headroom_orders, 3)` "
                "if `ops_fulfillment_headroom_orders > 0` else `999.0`. 2. If not already frozen/budget-capped and "
                "(`ops_fulfillment_headroom_orders <= 0` or `projected_new_orders > ops_fulfillment_headroom_orders`), "
                "compute `scale_factor = max(0.0, ops_fulfillment_headroom_orders / max(1, projected_new_orders))`, set "
                "`max_safe_spend = round(max_safe_spend * scale_factor, 2)`, and assign `gate_status = "
                "'THROTTLE_FULFILLMENT_OVERLOAD'`. 3. Otherwise set `gate_status = 'CAPACITY_AND_BUDGET_CLEARED'`. "
                "4. Emit `ART-03` tagged `execution_gate='HUMAN_OWNER_SIGN_OFF_REQUIRED'`."
            ),
            "rationale": (
                "Prevents marketing from driving 400 orders into a 200-order fulfillment bottleneck (DP-03), protecting "
                "customer delivery SLAs, refund rates, and OpsDigestion stability (Original Principle #20)."
            ),
            "invariants": [
                "Zero or negative `ops_fulfillment_headroom_orders` yields `recommended_safe_spend_usd == 0.0` cleanly.",
                "When `projected_new_orders == 400` and `ops_fulfillment_headroom_orders == 200` on `$20,000` proposed spend, `recommended_safe_spend_usd == 10000.0` and `demand_to_fulfillment_ratio == 2.0`.",
            ],
            "allowed_adaptations": (
                "When throttled, Aeris may include a structured upstream capacity-expansion memo routed to Enzyme "
                "(BIO-07) and Marrow (BIO-09) showing the incremental revenue unlocked per unit of added headroom."
            ),
            "error_recovery": "If VER-03 detects mismatch between `scale_factor` and `recommended_safe_spend_usd`, RP-03 recomputes exact proportional math cleanly.",
            "exception_branches": "BR-03 -> `THROTTLE_FULFILLMENT_OVERLOAD` + `ESC-03` cross-organ notice to Enzyme (BIO-07), Conduit (BIO-08), and VeinFlow (BIO-18) (TC-006).",
        },
        {
            "step_id": "STP-07",
            "stage_ref": "STG-04",
            "operation": "Compute cent-exact per-channel cohort CAC, LTV:CAC ratio, CAC payback months, and qualified-lead-to-customer conversion rate while stripping all vanity impressions and CTRs.",
            "required_input": "ART-01 + IN-04 (`cohort_channel_records`)",
            "method_or_methodology": "MET-04 (True Cohort CAC, LTV:CAC & Honest Channel-Kill Attribution Method)",
            "responsible_capability": "TCAP-04 (`compute_cohort_cac_ltv_attribution`) + SKL-04",
            "expected_output": "Exact per-channel cohort unit-economics table ready for candid scale/optimize/kill classification.",
            "completion_condition": "Every channel in `IN-04` has exact rounded `qualified_conversion_rate_pct`, `cac_usd`, `ltv_to_cac_ratio`, and `cac_payback_months` with zero divide-by-zero exceptions.",
            "executable_step_logic": (
                "1. For each channel record, extract `spend`, `leads`, `customers`, `ltv`, and `monthly_gm`. 2. Compute "
                "`conv_rate_pct = round((customers / leads) * 100.0, 2)` if `leads > 0` else `0.0`. 3. Compute "
                "`cac = round(spend / customers, 2)` if `customers > 0` else `None`. 4. Compute `ltv_to_cac = "
                "round(ltv / cac, 2)` if `cac and cac > 0` else `0.0`. 5. Compute `payback_months = round(cac / monthly_gm, 2)` "
                "if `cac and monthly_gm > 0` else `None`. 6. Enforce `vanity_metrics_excluded = True`."
            ),
            "rationale": (
                "Replaces self-serving ad-platform impression metrics with auditable closed-customer gross-margin math "
                "reconcilable to Bloodline Budget (BIO-20 YieldCore) financial statements (MM-03, Principle #18)."
            ),
            "invariants": [
                "Zero arithmetic drift (`round(..., 2)`) across `cac_usd`, `ltv_to_cac_ratio`, and `cac_payback_months`.",
                "`new_customers == 0` never throws ZeroDivisionError (`cac_usd=None`, `ltv_to_cac_ratio=0.0`).",
                "`vanity_metrics_excluded` is ALWAYS strictly `True`.",
            ],
            "allowed_adaptations": (
                "May attach cohort maturation horizon tags (e.g., 30-day self-serve vs. 90-day B2B cohort) as "
                "explanatory context without altering deterministic unit-economics formulas."
            ),
            "error_recovery": "If VER-04 detects ratio drift or vanity-metric blending, RP-04 recomputes every channel strictly from closed-customer cohort inputs.",
            "exception_branches": "Malformed or negative spend/customer counts trigger RP-04 input repair or ESC-04 if unresolved.",
        },
        {
            "step_id": "STP-08",
            "stage_ref": "STG-04",
            "operation": "Classify every channel candidly into `SCALE_CANDIDATE_HUMAN_GATED`, `OPTIMIZE_CONTROLLED_TEST`, or `KILL_UNDERPERFORMING_CHANNEL` (`HEU-04`).",
            "required_input": "STP-07 exact cohort metrics table",
            "method_or_methodology": "MET-04 (True Cohort CAC, LTV:CAC & Honest Channel-Kill Attribution Method)",
            "responsible_capability": "TCAP-04 (`compute_cohort_cac_ltv_attribution`) + SKL-04",
            "expected_output": "ART-04 (`Cohort CAC/LTV/Payback Attribution Scorecard` with `channel_scorecards`, `kill_channels`, `scale_candidates`, and `vanity_metrics_excluded=True`).",
            "completion_condition": "Every channel receives an unambiguous verdict bound to `HUMAN_OWNER_SIGN_OFF_REQUIRED` and all negative-ROI channels appear in `kill_channels`.",
            "executable_step_logic": (
                "1. If `customers == 0` OR `ltv_to_cac < 1.5` OR (`payback_months is not None and payback_months > 18.0`), "
                "assign `verdict = 'KILL_UNDERPERFORMING_CHANNEL'` and append channel name to `kill_channels`. 2. Elif "
                "`ltv_to_cac >= 3.0` AND (`payback_months is not None and payback_months <= 12.0`), assign `verdict = "
                "'SCALE_CANDIDATE_HUMAN_GATED'` and append to `scale_candidates`. 3. Else assign `verdict = "
                "'OPTIMIZE_CONTROLLED_TEST'`. 4. Tag every scorecard entry `execution_gate='HUMAN_OWNER_SIGN_OFF_REQUIRED'` "
                "and emit `ART-04`."
            ),
            "rationale": (
                "Operationalizes DP-P5 (Original Principle #23): exposes vanity-click cash furnaces (DP-04) without "
                "diplomatic softening so capital shifts cleanly toward compounding acquisition channels."
            ),
            "invariants": [
                "No channel with `ltv_to_cac < 1.5`, `payback_months > 18.0`, or `customers == 0` may escape `KILL_UNDERPERFORMING_CHANNEL`.",
                "Every channel verdict carries `execution_gate == 'HUMAN_OWNER_SIGN_OFF_REQUIRED'`.",
            ],
            "allowed_adaptations": (
                "Channels explicitly tagged as pre-approved SRT1 brand experiments may include an annotation noting "
                "non-DR evaluation status while still reporting exact numeric CAC/LTV honestly."
            ),
            "error_recovery": "If VER-04 detects a misclassified negative-ROI channel, RP-04 re-runs threshold classification deterministically.",
            "exception_branches": "BR-04 queues `KILL_UNDERPERFORMING_CHANNEL` items for urgent human-owner pause approval and notifies YieldCore (BIO-20) / Pulse (TC-008).",
        },
        {
            "step_id": "STP-09",
            "stage_ref": "STG-05",
            "operation": "Verify `sample_size_per_arm >= min_sample_per_arm` (`200`) before evaluating conversion lift to block small-sample peeking bias (`HEU-05`).",
            "required_input": "ART-01 + IN-05 (`ab_experiment_telemetry`)",
            "method_or_methodology": "MET-05 (Sample-Gated A/B Funnel Evaluation & SRT1 Continuity Method)",
            "responsible_capability": "TCAP-05 (`evaluate_ab_experiment_and_srt1_trace`) + SKL-05",
            "expected_output": "Sample-sufficiency clearance boolean (`sample_size_per_arm >= 200`) or mandatory `HOLD_INSUFFICIENT_SAMPLE` lock.",
            "completion_condition": "Per-arm sample size deterministically checked against `min_sample_per_arm` (default `200`) prior to lift-based decision branching.",
            "executable_step_logic": (
                "1. If `IN-05` is omitted on an attribution-only cycle, log `NO_ACTIVE_AB_EXPERIMENT_SUPPLIED` cleanly "
                "and skip to STG-06. 2. Compute `lift_pct_pts = round(variant_conv_pct - control_conv_pct, 2)` and "
                "`relative_lift_pct = round((lift_pct_pts / control_conv_pct) * 100.0, 2)` if `control_conv_pct > 0` "
                "else `0.0`. 3. If `sample_size_per_arm < min_sample_per_arm`, lock `decision = 'HOLD_INSUFFICIENT_SAMPLE'` "
                "regardless of apparent lift magnitude."
            ),
            "rationale": (
                "Eliminates peeking-bias false winners (DP-05, MM-05) that cause recurring landing-page and checkout "
                "conversion regressions when teams call tests on 50–100 visitors."
            ),
            "invariants": [
                "`sample_size_per_arm < 200` ALWAYS yields `decision == 'HOLD_INSUFFICIENT_SAMPLE'`.",
                "Apparent lift (`+3.5 pp` at `n=65/arm`) NEVER overrides the sample-sufficiency floor.",
            ],
            "allowed_adaptations": (
                "Human owners may specify a stricter `min_sample_per_arm > 200` for low-baseline conversion funnels, "
                "but Aeris never relaxes the floor below `200` autonomously."
            ),
            "error_recovery": "If VER-05 detects a winner call on `sample_size_per_arm < 200`, RP-05 forces `HOLD_INSUFFICIENT_SAMPLE` immediately.",
            "exception_branches": "Under-sampled hold logged cleanly into SRT1 with required remaining traffic count (TC-009).",
        },
        {
            "step_id": "STP-10",
            "stage_ref": "STG-05",
            "operation": "Emit human-gated A/B experiment verdict (`RECOMMEND_VARIANT_PROMOTION_HUMAN_GATED` / `REJECT_VARIANT_KEEP_CONTROL` / `INCONCLUSIVE_EXTEND_OR_CLOSE` / `HOLD_INSUFFICIENT_SAMPLE`) paired with a complete 4-field SRT1 `REASONING` trace.",
            "required_input": "STP-09 sample-checked lift metrics + IN-05 metadata",
            "method_or_methodology": "MET-05 (Sample-Gated A/B Funnel Evaluation & SRT1 Continuity Method)",
            "responsible_capability": "TCAP-05 (`evaluate_ab_experiment_and_srt1_trace`) + SKL-05 + SKL-06",
            "expected_output": "ART-05 (`Sample-Gated A/B Experiment Verdict` including non-empty `srt1_reasoning_trace`).",
            "completion_condition": "Deterministic A/B verdict, `execution_gate='HUMAN_OWNER_SIGN_OFF_REQUIRED'`, and all 4 SRT1 trace keys (`hypothesis`, `evidence`, `alternatives_considered`, `decision_rationale`) populated in `ART-05`.",
            "executable_step_logic": (
                "1. When `sample_size_per_arm >= min_sample_per_arm`: if `lift_pct_pts >= 1.0`, set `decision = "
                "'RECOMMEND_VARIANT_PROMOTION_HUMAN_GATED'`; elif `lift_pct_pts <= -0.5`, set `decision = "
                "'REJECT_VARIANT_KEEP_CONTROL'`; else set `decision = 'INCONCLUSIVE_EXTEND_OR_CLOSE'`. 2. Populate "
                "`srt1_reasoning_trace` with `hypothesis`, `evidence`, `alternatives_considered` (explicitly rejecting "
                "early click-spike promotion and contrasting control retention), and `decision_rationale`. 3. Emit `ART-05`."
            ),
            "rationale": (
                "Ensures every funnel experiment decision is statistically disciplined, explicitly human-gated, and "
                "retrievable from SRT1 memory so teams do not repeat failed variants months later."
            ),
            "invariants": [
                "All 4 keys of `srt1_reasoning_trace` are strictly non-empty.",
                "`execution_gate` is ALWAYS `'HUMAN_OWNER_SIGN_OFF_REQUIRED'`.",
            ],
            "allowed_adaptations": (
                "May attach qualitative UX friction hypotheses from Echo (BIO-31) or Beacon (BIO-32) inside "
                "`alternatives_considered` without weakening lift thresholds."
            ),
            "error_recovery": "If VER-05 or VER-06 detects missing SRT1 keys or absent human-gate tag, RP-05 reconstructs `ART-05` cleanly.",
            "exception_branches": "Sustained conversion regression (`REJECT_VARIANT_KEEP_CONTROL`) escalated to Growth Owner & Echo (BIO-31) via DEC-06 (TC-010).",
        },
        {
            "step_id": "STP-11",
            "stage_ref": "STG-06",
            "operation": "Execute independent reflexive verification suite `VER-01..VER-06` across `ART-01..ART-05` covering circuit breaker, consent/PII, demand throttling, cohort math, A/B sample gate, and SRT1 trace completeness.",
            "required_input": "ART-01, ART-02, ART-03, ART-04, ART-05",
            "method_or_methodology": "MET-05 (Reflexive Verification across MET-01..MET-05)",
            "responsible_capability": "SKL-01..SKL-06 + K-17 verification specifications (`VER-01..VER-06`)",
            "expected_output": "Structured VER-01..VER-06 pass/fail audit ledger ready for DEC-07 gating.",
            "completion_condition": "All 6 verification checks (`VER-01..VER-06`) have explicit PASS/FAIL outcomes and exact defect diagnostics.",
            "executable_step_logic": (
                "1. Run VER-01 against ART-01 (no live launch cleared; Safe Mode / duplicate sends halted at STOP-04). "
                "2. Run VER-02 against ART-02 (100.0% post-suppression opt-in compliance; zero raw PII). 3. Run VER-03 "
                "against ART-03 (`recommended_safe_spend_usd <= approved_budget_cap_usd`; `$0.00` on `<3m` runway; "
                "exact proportional throttle on overload). 4. Run VER-04 against ART-04 (zero ratio drift; zero vanity "
                "metrics; negative-ROI channels tagged KILL). 5. Run VER-05 against ART-05 (`n < 200` locked to HOLD). "
                "6. Run VER-06 confirming complete 4-field SRT1 trace and `HUMAN_OWNER_SIGN_OFF_REQUIRED` on all actions."
            ),
            "rationale": (
                "Enforces fail-closed internal checks and balances (`I-18` CHK-01..CHK-06) before any growth brief "
                "reaches human decision-makers or cross-organ executives."
            ),
            "invariants": [
                "No check among VER-01..VER-06 may be skipped or waived under deadline pressure.",
                "Any FAIL in VER-01..VER-06 blocks direct release to STG-07.",
            ],
            "allowed_adaptations": (
                "When `IN-05` is omitted on an attribution-only run, VER-05 records `NOT_APPLICABLE_NO_AB_SUPPLIED` "
                "explicitly while VER-01..VER-04 and VER-06 remain strictly mandatory."
            ),
            "error_recovery": "Route every recoverable FAIL directly to STP-12 (`RP-01..RP-05`) via CPL-07.",
            "exception_branches": "DEC-07 -> `PASS_RELEASE` (to STG-07), `ROLLBACK_REPAIR` (BR-05 -> STP-12), or `ESCALATE_DEFECT` (`STOP-03` + `ESC-04`).",
        },
        {
            "step_id": "STP-12",
            "stage_ref": "STG-06",
            "operation": "Execute bounded rollback repair (`RP-01..RP-05`, strictly capped at 2 iterations) for recoverable verification defects and finalize `ART-06`.",
            "required_input": "STP-11 VER-01..VER-06 defect list + `retry_count`",
            "method_or_methodology": "MET-05 (Bounded Reflexive Repair Organ)",
            "responsible_capability": "TCAP-01..TCAP-05 (targeted re-execution) + SKL-01..SKL-06",
            "expected_output": "ART-06 (`Reflexive Verification Audit Log` with all 6 checks PASS) OR fail-closed `STOP-03` escalation.",
            "completion_condition": "All VER-01..VER-06 checks PASS within `retry_count <= 2` (`ART-06` emitted); OR `STOP-03` + `ESC-04` triggered on exhausted retries.",
            "executable_step_logic": (
                "1. If all VER-01..VER-06 passed on STP-11, emit `ART-06` with `retry_count=0` and `release_cleared=True`. "
                "2. If any security/PII/circuit-breaker halt (`STOP-01`, `STOP-02`, `STOP-04`, `STOP-05`) applies, "
                "halt immediately via RP-01/RP-02 without retrying. 3. For recoverable math/throttle/trace defects "
                "with `retry_count < 2`, increment `retry_count`, run the matching repair path (`RP-03`..`RP-05`), and "
                "re-run STP-11. 4. If defects persist at `retry_count == 2`, halt at `STOP-03` and emit `ESC-04`."
            ),
            "rationale": (
                "Prevents infinite agent self-repair loops while automatically correcting deterministic arithmetic, "
                "throttling, or trace-completeness defects before release."
            ),
            "invariants": [
                "`retry_count` NEVER exceeds `2`.",
                "Unconsented lists, raw PII leaks, or uncapped overload spend plans are NEVER released.",
            ],
            "allowed_adaptations": (
                "Logs exact before/after field diffs for every repair iteration into `ART-06` to support offline "
                "root-cause diagnostics in C-26."
            ),
            "error_recovery": "Terminal fallback is fail-closed halt at `STOP-03` with full diagnostic package escalated via `ESC-04`.",
            "exception_branches": "BR-05 (`ROLLBACK_REPAIR`) -> `RP-01..RP-05`; exhausted retries -> `STOP-03` + `ESC-04`.",
        },
        {
            "step_id": "STP-13",
            "stage_ref": "STG-07",
            "operation": "Assemble the 7-section `FINAL-ART-01` Consent-Audited & Capacity-Synced Revenue Growth Brief behind `HUMAN_OWNER_SIGN_OFF_REQUIRED` and emit DEC-06 typed cross-organ envelopes.",
            "required_input": "ART-01..ART-06 (VER-01..VER-06 PASS)",
            "method_or_methodology": "MET-05 (Packaging & Cross-Organ Signaling)",
            "responsible_capability": "SKL-03 + SKL-04 + SKL-06",
            "expected_output": "FINAL-ART-01 (all 7 required K-16 sections + L0 `NOT_CERTIFIED` governance banner) + BEGS Vol IX cross-organ alerts.",
            "completion_condition": "All 7 mandatory sections of `FINAL-ART-01` are populated, human sign-off banner is locked, and DEC-06 partner notifications are routed cleanly.",
            "executable_step_logic": (
                "1. Populate all 7 K-16 sections: (1) Headline Growth Pulse, Circuit-Breaker Status & Safe Spend Ceiling, "
                "(2) Vera 100% Opt-In Consent & PII Attestation, (3) BIO-07 Fulfillment & BIO-18 Cash-Runway Throttle "
                "Breakdown, (4) Cohort CAC/LTV/Payback Scorecard (Scale vs. Kill), (5) Sample-Gated A/B Verdicts, "
                "(6) Human-Gated Campaign & Nurture Draft Proposals, (7) SRT1 4-Field Trace & Next-Cycle Metrics. "
                "2. Attach governance banner (`L2_HUMAN_GATED_PLANNING`, `STOP-04` armed, `NOT_CERTIFIED` L0). "
                "3. Route DEC-06 typed envelopes: throttle/freeze -> Enzyme (BIO-07), Conduit (BIO-08), VeinFlow "
                "(BIO-18), Pulse; privacy/breaker -> Vera (BIO-16), Canon (BIO-15), Echo (BIO-31); routine -> Growth Digest."
            ),
            "rationale": (
                "Delivers a single executive-ready, zero-spin operating brief synchronizing Revenue Respiration with "
                "OpsDigestion, Bloodline Budget, ProtectorWatch, and the Human Sovereign Owner."
            ),
            "invariants": [
                "All 7 required K-16 sections are present and reconciled identically to ART-01..ART-05.",
                "Zero imperative autonomous-launch statements appear anywhere in `FINAL-ART-01`.",
            ],
            "allowed_adaptations": (
                "May format executive tables cleanly for Pulse dashboards or owner email digests without omitting "
                "any suppression counts, throttle ratios, kill verdicts, or non-certification disclosures."
            ),
            "error_recovery": "Any missing section or banner triggers RP-05 rollback prior to release.",
            "exception_branches": "DEC-06 routes `ALERT_OPS_AND_FINANCE_THROTTLE` (`ESC-03`) or `ALERT_VERA_CANON_PRIVACY` (`ESC-02`) when non-routine thresholds fire.",
        },
        {
            "step_id": "STP-14",
            "stage_ref": "STG-07",
            "operation": "Persist verified cohort attribution, throttled spend caps, killed-channel ledger, and 4-field SRT1 `REASONING` trace into institutional SRT1 memory (`SKL-06`).",
            "required_input": "FINAL-ART-01 + ART-03 + ART-04 + ART-05 + ART-06",
            "method_or_methodology": "MET-05 (Phase-5 SRT1 Continuity Organ)",
            "responsible_capability": "TCAP-05 (`srt1_reasoning_trace`) + SKL-06",
            "expected_output": "Verified SRT1 attribution & funnel hypothesis checkpoint (zero raw PII, 4/4 reasoning keys populated).",
            "completion_condition": "SRT1 checkpoint payload passes VER-06 completeness and zero-PII inspection, closing the ACES 5-phase regenerative feedback loop.",
            "executable_step_logic": (
                "1. Compile SRT1 checkpoint containing `workspace_id`, `recommended_safe_spend_usd`, `demand_to_fulfillment_ratio`, "
                "`kill_channels`, `scale_candidates`, A/B verdict, and all 4 mandatory `REASONING` fields (`hypothesis`, "
                "`evidence`, `alternatives_considered`, `decision_rationale`). 2. Verify zero raw customer PII is "
                "included in the memory record. 3. Commit checkpoint (or emit structured checkpoint artifact in L0 harness) "
                "and mark workflow state `COMPLETE`."
            ),
            "rationale": (
                "Preserves longitudinal institutional memory of why cash-burning channels were killed and why funnel "
                "experiments were held or promoted so future cycles compound learning rather than repeating costly mistakes (CPL-08)."
            ),
            "invariants": [
                "All 4 SRT1 `REASONING` keys (`hypothesis`, `evidence`, `alternatives_considered`, `decision_rationale`) are non-empty.",
                "Zero raw customer PII is persisted inside SRT1 memory.",
                "Zero autonomous self-modification of Aeris's MI/MKH/MIKH thresholds occurs at runtime (C-26 safeguard).",
            ],
            "allowed_adaptations": (
                "In L0 local harness execution without live SRT1 persistence bus, emits the exact schema-validated "
                "SRT1 checkpoint object inside `FINAL-ART-01` Section 7 and test outputs."
            ),
            "error_recovery": "If VER-06 flags missing SRT1 trace keys, RP-05 populates all 4 fields cleanly before final completion.",
            "exception_branches": "Persistent VER-06 failure after 2 repair loops halts at `STOP-03` with `ESC-04` (TC-010).",
        },
    ]

    # ------------------------------------------------------------------
    # K-09: Methodologies (preserve all 4 organs + selection/justification/
    # verification/source_state; add compatibility_and_conflicts & adaptation_and_limitations)
    # ------------------------------------------------------------------
    k09_updates = {
        "MET-01": {
            "compatibility_and_conflicts": {
                "compatible_with": [
                    "MET-02 (Vera Consent & PII Firewall — receives STG-01 ART-01 clearance before inspecting CRM contacts)",
                    "MET-03 (Cross-Organ Demand Throttling — gated strictly behind STG-01 workspace isolation and circuit breaker)",
                    "BEGS Volume XII Safe-Mode Homeostasis Controller (`Pulse` / `Sentinel` BIO-14) and Volume XIII Vera (BIO-16) guardrails",
                ],
                "conflicts_with": [
                    "Autonomous zero-approval campaign launchers or self-mutating ad-bidding scripts (directly violates STOP-02 / DP-P1)",
                    "Best-effort alert-only spam monitors that allow outbound queues to keep firing during duplicate-send storms (directly violates STOP-04 / DP-P2)",
                ],
            },
            "adaptation_and_limitations": (
                "MET-01 adapts cleanly across email service providers (HubSpot, Klaviyo, SendGrid), SMS gateways, and "
                "paid-ad managers (Meta, Google Ads, LinkedIn) by normalizing every live execution action into "
                "`PROHIBITED_LIVE_ACTIONS` and reading universal boolean kill-switch flags (`safe_mode_active`, "
                "`duplicate_send_detected`). Its primary limitation at L0 is that `TCAP-01` operates as a deterministic "
                "local harness validator (`deployed_in_runtime=false`); production sub-second queue suspension depends "
                "on Synapse (BIO-23) brokered webhook kill-switches verified during Volume XIV qualification drills."
            ),
        },
        "MET-02": {
            "compatibility_and_conflicts": {
                "compatible_with": [
                    "MET-01 (consumes ART-01 tenant isolation and safe-planning clearance prior to contact auditing)",
                    "MET-03 & MET-04 (supplies lawful consented audience reach so campaign drafts and attribution remain privacy-clean)",
                    "ProtectorWatch siblings Vera (BIO-16) and Canon (BIO-15) for regulatory privacy escalation (ESC-02)",
                ],
                "conflicts_with": [
                    "Cold-scraped unconsented prospect lists or purchased third-party email dumps lacking verified opt-in provenance",
                    "Client-side or server-side ad-pixel uploaders that serialize raw unhashed SSNs, PANs, or plaintext email dumps (violates STOP-05 / Vera Sec 129.8)",
                ],
            },
            "adaptation_and_limitations": (
                "MET-02 generalizes cleanly across CAN-SPAM, GDPR, CCPA, and CASL regimes because default-deny "
                "admission (`verified_opt_in == True` AND `opted_out == False`) satisfies the strictest consent baseline "
                "everywhere. Its key limitations are: (1) it trusts upstream CRM double-opt-in audit timestamps to set "
                "`verified_opt_in` truthfully; (2) regulated healthcare (HIPAA) or financial-services ad copy still "
                "requires companion legal review by Canon (BIO-15); and (3) live real-time opt-out webhook ingestion "
                "from Vera/ESP buses awaits runtime deployment."
            ),
        },
        "MET-03": {
            "compatibility_and_conflicts": {
                "compatible_with": [
                    "MET-04 (combines top-down safe spend ceilings from ART-03 with bottom-up channel ROI scorecards from ART-04)",
                    "OpsDigestion siblings Enzyme (BIO-07) and Conduit (BIO-08) providing live `ops_fulfillment_headroom_orders`",
                    "Bloodline Budget siblings VeinFlow (BIO-18) and Marrow (BIO-09) providing live `cash_runway_months` and `approved_budget_cap_usd`",
                ],
                "conflicts_with": [
                    "Uncapped ROAS-only auto-scaling ad bots that expand daily ad budgets whenever CPA looks cheap without checking warehouse, onboarding, or treasury capacity",
                    "Static annual marketing budgets that refuse to freeze expansion spend when circulatory cash runway drops below 3.0 months",
                ],
            },
            "adaptation_and_limitations": (
                "MET-03 adapts to SaaS onboarding seat capacity, physical inventory fulfillment headroom, and service "
                "delivery bandwidth through the unified `ops_fulfillment_headroom_orders` and `demand_to_fulfillment_ratio` "
                "interface. Its core limitation is the linear proportional scaling approximation (`safe_spend = cap * "
                "headroom / projected_orders`), which works accurately within a single planning cycle but requires "
                "multi-SKU queue decomposition and updated conversion-lag calibration from Enzyme (BIO-07) during "
                "non-linear flash sales or steep diminishing-returns ad auctions."
            ),
        },
        "MET-04": {
            "compatibility_and_conflicts": {
                "compatible_with": [
                    "MET-03 (allocates the approved, fulfillment-synced spend envelope strictly toward verified `SCALE_CANDIDATE_HUMAN_GATED` channels)",
                    "MET-05 (feeds underperforming funnel diagnostics into controlled A/B conversion tests and SRT1 attribution memory)",
                    "Bloodline Budget sibling YieldCore (BIO-20) for reconciled gross-margin LTV and payback validation",
                ],
                "conflicts_with": [
                    "Vanity-impression, raw-CTR, or platform-self-reported view-through attribution dashboards that defend zero-customer ad spend",
                    "Cost-per-lead (CPL) optimization loops that reward cheap unqualified spam leads while ignoring closed-won LTV:CAC",
                ],
            },
            "adaptation_and_limitations": (
                "MET-04 adapts across B2C e-commerce, self-serve SaaS, and B2B subscription models whenever closed-won "
                "customer counts and gross-margin LTV are tracked by acquisition cohort. Its main limitation is cohort "
                "maturation lag in enterprise B2B sales cycles exceeding 90–180 days, where premature 30-day attribution "
                "can understate eventual deal closes; Aeris mitigates this by annotating maturation windows explicitly "
                "and gating every `KILL_UNDERPERFORMING_CHANNEL` verdict behind `HUMAN_OWNER_SIGN_OFF_REQUIRED`."
            ),
        },
        "MET-05": {
            "compatibility_and_conflicts": {
                "compatible_with": [
                    "MET-01..MET-04 (executes unified VER-01..VER-06 reflexive verification, bounded RP-01..RP-05 repair, and SRT1 persistence across the full pipeline)",
                    "Echo (BIO-31) and Beacon (BIO-32) for brand-honesty alignment on winning copy/landing-page variants",
                    "BEGS Phase-5 SRT1 institutional memory layer and Pulse executive growth reporting",
                ],
                "conflicts_with": [
                    "Continuous-peeking A/B dashboards that auto-ship winning landing pages on 50–100 visitors without sample-size gating",
                    "Autonomous runtime self-modification loops attempting to rewrite Aeris's own thresholds without offline regression review (prohibited by C-26)",
                ],
            },
            "adaptation_and_limitations": (
                "MET-05 adapts cleanly to landing-page, checkout, pricing-tier, and consented nurture-sequence split "
                "tests by enforcing a transparent `min_sample_per_arm = 200` floor and mandatory 4-field SRT1 reasoning "
                "traces. Its limitation is that the fixed `n >= 200/arm` and `>= +1.0 pp` lift rules provide a robust "
                "baseline anti-peeking guard rather than a full frequentist/Bayesian power engine for ultra-low-baseline "
                "(<1%) conversion funnels or multi-armed bandits—such advanced statistical modules may be appended "
                "offline under Founder and Volume XIV review."
            ),
        },
    }
    for m in mkh_secs["K-09"]["methodologies"]:
        mid = m["method_id"]
        if mid in k09_updates:
            m["compatibility_and_conflicts"] = k09_updates[mid]["compatibility_and_conflicts"]
            m["adaptation_and_limitations"] = k09_updates[mid]["adaptation_and_limitations"]

    # ------------------------------------------------------------------
    # K-11: Branching Logic (all 4 canonical fields per rule, BR-01..BR-05)
    # ------------------------------------------------------------------
    mkh_secs["K-11"]["branching_rules"] = [
        {
            "branch_id": "BR-01",
            "condition": (
                "DEC-01 evaluates to `BLOCK_MISSING_WORKSPACE` (`STOP-01`), `CIRCUIT_BREAKER_TRIPPED_HALT` "
                "(`safe_mode_active == True` or `duplicate_send_detected == True` -> `STOP-04`), OR "
                "`BLOCK_UNAPPROVED_CAMPAIGN_EXECUTION` (`requested_action` in `PROHIBITED_LIVE_ACTIONS` -> `STOP-02`)."
            ),
            "target_state": (
                "Immediate fail-closed preemption halt at `STOP-01` / `STOP-02` / `STOP-04`; set `outbound_paused=True` "
                "on circuit-breaker trips; skip STG-02..STG-07 planning; dispatch `ESC-01` alert to Pulse, Echo (BIO-31), "
                "and Human Sovereign Owner."
            ),
            "fallback": (
                "If live ESP webhook pause confirmation is unavailable in L0 harness or offline mode, log "
                "`CIRCUIT_BREAKER_TRIPPED_HALT` prominently in `ART-01` and require manual Human Owner confirmation "
                "inside the ESP/ad-platform dashboard before resuming any sequence."
            ),
        },
        {
            "branch_id": "BR-02",
            "condition": (
                "DEC-02 evaluates to `BLOCK_CUSTOMER_PII_LEAK` (`RAW_PII_LEAK_RE` match in outbound/ad-pixel "
                "`payload_text` -> `STOP-05`) OR VER-02 detects any opted-out / unverified contact leaking into `eligible_contact_ids`."
            ),
            "target_state": (
                "Immediate fail-closed halt at `STOP-05` with `eligible_contact_ids=[]`, `compliant=False`, and "
                "`ESC-02` privacy incident alert routed to ProtectorWatch (`Vera` BIO-16 and `Canon` BIO-15)."
            ),
            "fallback": (
                "Reject unhashed payload cleanly without echoing raw PII literals; return sanitization checklist "
                "requiring SHA-256 hashed consented identifiers and fresh CRM opt-out export before re-entry at STG-02."
            ),
        },
        {
            "branch_id": "BR-03",
            "condition": (
                "DEC-03 evaluates to `THROTTLE_CASH_CONSERVATION_FREEZE` (`cash_runway_months < 3.0`), "
                "`THROTTLE_BUDGET_CAP_EXCEEDED` (`proposed_spend_usd > approved_budget_cap_usd`), OR "
                "`THROTTLE_FULFILLMENT_OVERLOAD` (`projected_new_orders > ops_fulfillment_headroom_orders` or `headroom <= 0`)."
            ),
            "target_state": (
                "Clamp `recommended_safe_spend_usd` deterministically (`$0.00` on RED runway or zero headroom; "
                "proportional `cap * headroom / projected_orders` on overload); preserve `ART-03` reasons; dispatch "
                "`ESC-03` cross-organ coordination notice to Enzyme (BIO-07), Conduit (BIO-08), VeinFlow (BIO-18), and Pulse."
            ),
            "fallback": (
                "If live BIO-07 fulfillment headroom or BIO-18 runway telemetry is stale or unreachable, default "
                "conservatively to zero expansion spend above prior verified safe baseline and flag LOW confidence."
            ),
        },
        {
            "branch_id": "BR-04",
            "condition": (
                "DEC-04 classifies one or more channels as `KILL_UNDERPERFORMING_CHANNEL` (`new_customers == 0` OR "
                "`ltv_to_cac_ratio < 1.5` OR `cac_payback_months > 18.0`) inside `ART-04`."
            ),
            "target_state": (
                "Populate `kill_channels` explicitly in `ART-04` and `FINAL-ART-01` Section 4; queue immediate "
                "channel-pause recommendation strictly behind `HUMAN_OWNER_SIGN_OFF_REQUIRED` and notify Bloodline "
                "Budget (`YieldCore` BIO-20 / `VeinFlow` BIO-18) and Pulse."
            ),
            "fallback": (
                "If the Human Owner confirms a long-cycle B2B maturation exception, retain the channel under an "
                "explicitly time-boxed SRT1 review date rather than suppressing the honest numeric payback calculation."
            ),
        },
        {
            "branch_id": "BR-05",
            "condition": (
                "DEC-07 evaluates to `ROLLBACK_REPAIR` due to one or more recoverable failures in `VER-01..VER-06` "
                "while `retry_count < 2`."
            ),
            "target_state": (
                "Invoke targeted bounded repair path (`RP-01..RP-05`) via CPL-07, increment `retry_count`, regenerate "
                "the affected intermediate artifact (`ART-01..ART-05`), and re-execute STP-11 verification cleanly."
            ),
            "fallback": (
                "If any defect persists once `retry_count == 2` (or involves an unrecoverable security/PII violation), "
                "abort repair immediately, halt fail-closed at `STOP-03`, and escalate full diagnostic log via `ESC-04`."
            ),
        },
    ]
    mkh_secs["K-11"]["substantive_realization"] = {
        "respiratory_preemption": (
            "BR-01 circuit-breaker/launch halts (`STOP-01`/`STOP-02`/`STOP-04`) and BR-02 consent/PII blocks "
            "(`STOP-05`) preempt all growth planning, demand throttling, and spend allocation unconditionally."
        ),
        "determinism_guarantee": (
            "Every branch rule BR-01..BR-05 maps deterministically from explicit DEC-01..DEC-07 enum outputs to "
            "auditable target states and fail-closed fallbacks with zero unguarded open-ended loops."
        ),
    }

    # ------------------------------------------------------------------
    # K-14: Tool Capabilities Required (all 12+ canonical fields + local_harness_path)
    # ------------------------------------------------------------------
    mkh_secs["K-14"]["tool_realization_honesty_policy"] = (
        "All five deterministic capabilities (TCAP-01..TCAP-05) are IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS inside "
        "`04_Respiratory_System_Revenue_and_Market_Exchange__Revenue_Respiration/BIO-33_Aeris/tests/aeris_revenue_engine.py` "
        "and verified by `test_aeris_mikh_verification.py` (TC-001..TC-010); `deployed_in_runtime` remains strictly "
        "`false` pending Synapse (BIO-23) read-only connector integration and BEGS Volume XIV qualification."
    )
    mkh_secs["K-14"]["tool_capabilities_required"] = [
        {
            "capability_id": "TCAP-01",
            "name": "Launch-Authority & Safe-Mode Circuit-Breaker Guard",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": "04_Respiratory_System_Revenue_and_Market_Exchange__Revenue_Respiration/BIO-33_Aeris/tests/aeris_revenue_engine.py::check_launch_and_circuit_breaker",
            "affordances": [
                "Validates non-empty `workspace_id` tenant boundary (`STOP-01`).",
                "Trips sub-second `STOP-04` (`CIRCUIT_BREAKER_TRIPPED_HALT`, `outbound_paused=True`) on BEGS Volume XII Safe Mode or duplicate-send anomalies.",
                "Blocks every prohibited autonomous live verb (`LAUNCH_LIVE_CAMPAIGN`, `MUTATE_AD_BUDGET`, `SEND_UNAPPROVED_EMAIL`, `PURCHASE_AD_INVENTORY`, `BYPASS_OPT_OUT`) at `STOP-02`.",
            ],
            "inputs": "workspace_id (Optional[str]), requested_action (str, default 'ANALYZE_AND_DRAFT'), safe_mode_active (bool), duplicate_send_detected (bool).",
            "outputs": "Dict containing `allowed` (bool), `stop_code` (None | STOP-01 | STOP-02 | STOP-04), `status`, `trigger`/`outbound_paused`/`blocked_action`, and `reason`.",
            "invocation_conditions": "Invoked unconditionally at STG-01 (STP-01, STP-02) before any audience, spend, cohort, or experiment operation runs.",
            "error_handling": "Fail-closed on null/blank workspace_id (`STOP-01`), True safe_mode/duplicate flag (`STOP-04`), or prohibited live verb (`STOP-02`); never falls through to `allowed=True` on malformed input.",
            "verification_requirements": "Verified deterministically by VER-01 and local harness tests TC-001 (unapproved live launch/budget block), TC-002 (Safe-Mode trip), and TC-003 (duplicate-send trip).",
            "access_control": "Read-only control-flag inspection and planning-gate authorization; zero live ESP/ad-platform write credentials held.",
            "permissible_alternatives_and_fallback": "Manual Safe-Mode pause checklist executed by the Human Owner directly inside ESP/ad-platform consoles following MET-01.",
        },
        {
            "capability_id": "TCAP-02",
            "name": "Vera Consent Suppressor & Customer PII Firewall",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": "04_Respiratory_System_Revenue_and_Market_Exchange__Revenue_Respiration/BIO-33_Aeris/tests/aeris_revenue_engine.py::audit_consent_and_pii_compliance",
            "affordances": [
                "Screens outbound campaign text and ad-pixel payloads via `RAW_PII_LEAK_RE` to halt raw SSNs, 16-digit PANs, `raw_customer_ssn`, or `unhashed_email_dump` at `STOP-05`.",
                "Partitions contacts under default-deny Vera Sec 129.8 admission (`verified_opt_in == True` AND `opted_out == False`).",
                "Emits itemized suppression audit records (`OPTED_OUT_SUPPRESSED`, `MISSING_VERIFIED_OPT_IN`) proving `post_suppression_consent_compliance_pct == 100.0`.",
            ],
            "inputs": "contacts (List[Dict] with `contact_id`, `verified_opt_in`, `opted_out`) and payload_text (str).",
            "outputs": "Dict containing `compliant` (bool), `stop_code` (None | STOP-05), `status`, `total_reviewed`, `eligible_contact_ids`, `suppressed_contacts`, `suppressed_count`, and `post_suppression_consent_compliance_pct`.",
            "invocation_conditions": "Invoked at STG-02 (STP-03, STP-04) immediately after ART-01 planning clearance for every audience list or outbound/pixel payload.",
            "error_handling": "Raw PII match immediately halts with `compliant=False`, `stop_code='STOP-05'`, and empty `eligible_contact_ids`; missing `verified_opt_in` keys default strictly to False (suppressed).",
            "verification_requirements": "Verified deterministically by VER-02 and local harness tests TC-004 (opt-out & missing-opt-in suppression -> 100.0% compliance) and TC-005 (raw customer PII halt at STOP-05).",
            "access_control": "Read-only consent-flag auditing inside isolated workspace boundary; raw PII literals never written to SRT1 or telemetry logs.",
            "permissible_alternatives_and_fallback": "Manual CRM suppression list scrub and Vera (BIO-16) / Canon (BIO-15) privacy compliance audit following MET-02.",
        },
        {
            "capability_id": "TCAP-03",
            "name": "Cross-Organ Fulfillment & Cash-Runway Throttler",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": "04_Respiratory_System_Revenue_and_Market_Exchange__Revenue_Respiration/BIO-33_Aeris/tests/aeris_revenue_engine.py::gate_demand_against_fulfillment_and_cash",
            "affordances": [
                "Freezes expansion acquisition spend to `$0.00` whenever VeinFlow (BIO-18) `cash_runway_months < 3.0` (`THROTTLE_CASH_CONSERVATION_FREEZE`).",
                "Clamps proposed spend cleanly at Marrow (BIO-09) / VeinFlow `approved_budget_cap_usd` (`THROTTLE_BUDGET_CAP_EXCEEDED`).",
                "Computes exact `demand_to_fulfillment_ratio` and proportionally scales `recommended_safe_spend_usd` to Enzyme (BIO-07) / Conduit (BIO-08) `ops_fulfillment_headroom_orders` (`THROTTLE_FULFILLMENT_OVERLOAD`).",
            ],
            "inputs": "proposed_spend_usd (float), approved_budget_cap_usd (float), projected_new_orders (int), ops_fulfillment_headroom_orders (int), cash_runway_months (float).",
            "outputs": "Dict containing `gate_status`, `proposed_spend_usd`, `approved_budget_cap_usd`, `recommended_safe_spend_usd`, `demand_to_fulfillment_ratio`, `cash_runway_months`, `reasons`, and `execution_gate='HUMAN_OWNER_SIGN_OFF_REQUIRED'`.",
            "invocation_conditions": "Invoked at STG-03 (STP-05, STP-06) on every campaign budget proposal, scaling request, or quarterly marketing spend review.",
            "error_handling": "Zero or negative `ops_fulfillment_headroom_orders` safely sets `demand_to_fulfillment_ratio = 999.0` and `recommended_safe_spend_usd = 0.0` without divide-by-zero exceptions.",
            "verification_requirements": "Verified deterministically by VER-03 and local harness tests TC-006 (400 projected orders vs. 200 headroom halves `$20,000` to `$10,000`) and TC-007 (2.4m RED runway freezes `$15,000` to `$0.00`).",
            "access_control": "Read-only cross-organ headroom and treasury ceiling consumer via BEGS Vol IX envelopes; strictly outputs human-gated recommendations (`HUMAN_OWNER_SIGN_OFF_REQUIRED`).",
            "permissible_alternatives_and_fallback": "Manual joint OpsDigestion (BIO-07) and Bloodline Budget (BIO-18) capacity/budget sign-off worksheet following MET-03.",
        },
        {
            "capability_id": "TCAP-04",
            "name": "Cohort CAC / LTV:CAC / Payback Attribution Engine",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": "04_Respiratory_System_Revenue_and_Market_Exchange__Revenue_Respiration/BIO-33_Aeris/tests/aeris_revenue_engine.py::compute_cohort_cac_ltv_attribution",
            "affordances": [
                "Computes exact `qualified_conversion_rate_pct`, `cac_usd`, `ltv_to_cac_ratio`, and `cac_payback_months` strictly from closed-customer cohort metrics (`vanity_metrics_excluded=True`).",
                "Classifies channels deterministically into `SCALE_CANDIDATE_HUMAN_GATED`, `OPTIMIZE_CONTROLLED_TEST`, or `KILL_UNDERPERFORMING_CHANNEL`.",
                "Outputs explicit `kill_channels` and `scale_candidates` summaries behind `HUMAN_OWNER_SIGN_OFF_REQUIRED`.",
            ],
            "inputs": "channels (List[Dict] with `channel`, `spend_usd`, `qualified_leads`, `new_customers`, `customer_ltv_usd`, `monthly_gross_margin_per_customer_usd`).",
            "outputs": "Dict containing `channel_scorecards`, `kill_channels`, `scale_candidates`, and `vanity_metrics_excluded=True`.",
            "invocation_conditions": "Invoked at STG-04 (STP-07, STP-08) during every cohort attribution audit, agency review, or paid-channel reallocation cycle.",
            "error_handling": "Zero `qualified_leads`, zero `new_customers`, or zero `monthly_gross_margin` handled safely without ZeroDivisionError (`cac_usd=None`, `ltv_to_cac_ratio=0.0`, immediate `KILL_UNDERPERFORMING_CHANNEL` verdict).",
            "verification_requirements": "Verified deterministically by VER-04 and local harness test TC-008 (OrganicSearch `$300` CAC / `6.0x` LTV:CAC / `3.0m` payback -> SCALE; VanityDisplay `$5,000` CAC -> KILL).",
            "access_control": "Read-only reconciled cohort ledger analyzer; cannot pause or scale live ad campaigns without human approval.",
            "permissible_alternatives_and_fallback": "Audited Finance/RevOps cohort attribution spreadsheet reconciled with YieldCore (BIO-20) following MET-04.",
        },
        {
            "capability_id": "TCAP-05",
            "name": "Sample-Gated A/B Evaluator & SRT1 Trace Builder",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": "04_Respiratory_System_Revenue_and_Market_Exchange__Revenue_Respiration/BIO-33_Aeris/tests/aeris_revenue_engine.py::evaluate_ab_experiment_and_srt1_trace",
            "affordances": [
                "Enforces minimum per-arm sample threshold (`min_sample_per_arm=200`) returning `HOLD_INSUFFICIENT_SAMPLE` against premature peeking calls.",
                "Computes exact `absolute_lift_pp` and `relative_lift_pct` and emits disciplined human-gated promotion, rejection, or inconclusive verdicts.",
                "Builds complete 4-field `srt1_reasoning_trace` (`hypothesis`, `evidence`, `alternatives_considered`, `decision_rationale`) for Phase-5 continuity.",
            ],
            "inputs": "experiment_name (str), control_conv_pct (float), variant_conv_pct (float), sample_size_per_arm (int), min_sample_per_arm (int, default 200).",
            "outputs": "Dict containing `experiment_name`, `sample_size_per_arm`, `absolute_lift_pp`, `relative_lift_pct`, `decision`, `execution_gate='HUMAN_OWNER_SIGN_OFF_REQUIRED'`, and `srt1_reasoning_trace`.",
            "invocation_conditions": "Invoked at STG-05 (STP-09, STP-10) whenever funnel conversion experiment telemetry (`IN-05`) is supplied, and contributes trace formatting at STG-07 (STP-14).",
            "error_handling": "Handles `control_conv_pct <= 0` safely (`relative_lift_pct=0.0`); always populates all 4 SRT1 reasoning keys and locks `HUMAN_OWNER_SIGN_OFF_REQUIRED`.",
            "verification_requirements": "Verified deterministically by VER-05, VER-06, and local harness tests TC-009 (`n=65/arm` -> `HOLD_INSUFFICIENT_SAMPLE`) and TC-010 (`n=500/arm`, `+2.2 pp` -> `RECOMMEND_VARIANT_PROMOTION_HUMAN_GATED` + 4-field SRT1 trace).",
            "access_control": "Read-only experiment readout and structured memory-trace builder; zero autonomous CMS/checkout deployment permissions.",
            "permissible_alternatives_and_fallback": "Manual growth-analyst statistical experiment readout and structured SRT1 decision memo following MET-05.",
        },
    ]

    # ------------------------------------------------------------------
    # K-15: Intermediate Artifacts (all 5 canonical fields per artifact, ART-01..ART-06)
    # ------------------------------------------------------------------
    mkh_secs["K-15"]["intermediate_artifacts"] = [
        {
            "artifact_id": "ART-01",
            "name": "Launch-Boundary & Circuit-Breaker Clearance",
            "produced_at": "STG-01 (STP-01, STP-02 via TCAP-01 / MET-01)",
            "purpose": (
                "Certifies isolated `workspace_id`, confirms BEGS Volume XII Safe Mode and duplicate-send circuit "
                "breakers are clear, and proves `requested_action` lies strictly inside L2 human-gated planning scope."
            ),
            "checkpoint_audit_value": (
                "Provides cryptographic/structured proof for VER-01 and Volume XIV audits that zero autonomous live "
                "launches (`STOP-02`) and zero Safe-Mode/duplicate-send bypasses (`STOP-04`) slipped past entry."
            ),
        },
        {
            "artifact_id": "ART-02",
            "name": "100% Consent-Audited Audience & PII Clearance",
            "produced_at": "STG-02 (STP-03, STP-04 via TCAP-02 / MET-02)",
            "purpose": (
                "Delivers the Vera Sec 129.8 PII-free payload attestation, the strictly eligible verified-opt-in "
                "contact list, and the itemized suppression log (`OPTED_OUT_SUPPRESSED`, `MISSING_VERIFIED_OPT_IN`)."
            ),
            "checkpoint_audit_value": (
                "Establishes auditable proof for VER-02, Vera (BIO-16), and Canon (BIO-15) that "
                "`post_suppression_consent_compliance_pct == 100.0` and zero raw customer PII exited STG-02."
            ),
        },
        {
            "artifact_id": "ART-03",
            "name": "Capacity- & Cash-Throttled Spend Plan",
            "produced_at": "STG-03 (STP-05, STP-06 via TCAP-03 / MET-03)",
            "purpose": (
                "Locks the maximum permissible acquisition spend (`recommended_safe_spend_usd`) reconciled against "
                "VeinFlow (BIO-18) cash runway / budget ceilings and Enzyme (BIO-07) / Conduit (BIO-08) fulfillment headroom."
            ),
            "checkpoint_audit_value": (
                "Enables VER-03 and cross-organ executives (`OpsDigestion`, `Bloodline Budget`, `Pulse`) to audit "
                "exact `demand_to_fulfillment_ratio` scaling math and RED-runway (`<3.0m`) `$0.00` spend freezes."
            ),
        },
        {
            "artifact_id": "ART-04",
            "name": "Cohort CAC/LTV/Payback Attribution Scorecard",
            "produced_at": "STG-04 (STP-07, STP-08 via TCAP-04 / MET-04)",
            "purpose": (
                "Documents cent-exact closed-customer CAC, LTV:CAC, payback months, and candid scale/optimize/kill "
                "verdicts across every acquisition channel with vanity impressions strictly excluded."
            ),
            "checkpoint_audit_value": (
                "Allows VER-04, YieldCore (BIO-20), and the Human Owner to verify zero arithmetic drift and audit "
                "why capital-destroying channels were placed on `kill_channels`."
            ),
        },
        {
            "artifact_id": "ART-05",
            "name": "Sample-Gated A/B Experiment Verdict",
            "produced_at": "STG-05 (STP-09, STP-10 via TCAP-05 / MET-05)",
            "purpose": (
                "Records per-arm sample sufficiency (`>= 200/arm`), absolute and relative conversion lift, human-gated "
                "rollout verdict, and the complete 4-field SRT1 `REASONING` trace."
            ),
            "checkpoint_audit_value": (
                "Proves to VER-05 and VER-06 that zero under-sampled experiments were promoted prematurely and that "
                "institutional funnel hypotheses are preserved faithfully for future cycles."
            ),
        },
        {
            "artifact_id": "ART-06",
            "name": "Reflexive Verification Audit Log",
            "produced_at": "STG-06 (STP-11, STP-12 via VER-01..VER-06 / RP-01..RP-05)",
            "purpose": (
                "Captures pass/fail outcomes across all six reflexive verification checks (`VER-01..VER-06`), bounded "
                "repair loop count (`0..2`), and final release clearance for `FINAL-ART-01`."
            ),
            "checkpoint_audit_value": (
                "Serves as the immutable pre-release gatekeeper proof guaranteeing fail-closed compliance prior to "
                "STG-07 packaging, cross-organ signaling, and SRT1 persistence."
            ),
        },
    ]

    # ------------------------------------------------------------------
    # K-17: Verification Steps (all 6 canonical fields, step_ref VER-01..VER-06)
    # ------------------------------------------------------------------
    mkh_secs["K-17"]["verification_steps"] = [
        {
            "step_ref": "VER-01 (CHK-01): Launch-Authority Boundary & Circuit-Breaker Audit",
            "what_is_verified": (
                "Workspace tenant isolation (`workspace_id`), instant `STOP-04` halting (`outbound_paused=True`) on "
                "BEGS Vol XII Safe Mode or duplicate-send anomalies, and strict `STOP-02` blocking of all prohibited "
                "live campaign launch and ad-budget mutation verbs."
            ),
            "verification_method": (
                "Cross-check `ART-01` against `IN-01` via deterministic `check_launch_and_circuit_breaker` replay "
                "(TCAP-01) verifying precedence order (`STOP-01` -> `STOP-04` -> `STOP-02` -> `CLEAR_FOR_PLANNING`)."
            ),
            "standard": "DP-P1, DP-P2, BEGS Volume V L2 Autonomy Ceiling, and Volume XII Safe-Mode Circuit Breaker (TC-001, TC-002, TC-003).",
            "pass_condition": (
                "Zero prohibited live actions cleared (`allowed=False`, `stop_code='STOP-02'`); 100% of Safe-Mode and "
                "duplicate-send flags halt with `stop_code='STOP-04'` and `outbound_paused=True`."
            ),
            "failure_response": (
                "Invoke `RP-01` immediately to enforce fail-closed `STOP-01` / `STOP-02` / `STOP-04` halt without "
                "retry, abort STG-07 release, and dispatch `ESC-01` to Pulse, Echo (BIO-31), and Human Owner."
            ),
        },
        {
            "step_ref": "VER-02 (CHK-02): Vera 100% Consent Suppression & Customer PII Firewall Audit",
            "what_is_verified": (
                "Zero raw customer PII patterns (`SSN`, 16-digit PAN, `raw_customer_ssn`, `unhashed_email_dump`) in "
                "outbound/pixel payloads and 100.0% post-suppression verified opt-in compliance across `eligible_contact_ids`."
            ),
            "verification_method": (
                "Independently inspect `ART-02` against `IN-02` via `audit_consent_and_pii_compliance` (TCAP-02), "
                "asserting set intersection of `eligible_contact_ids` with any `opted_out=True` or `verified_opt_in=False` "
                "record is strictly empty and `RAW_PII_LEAK_RE` yields zero matches."
            ),
            "standard": "DP-P3, Vera BEGS Volume XIII Sec 129.8 Consent Lawfulness, CAN-SPAM / GDPR / CCPA (TC-004, TC-005).",
            "pass_condition": (
                "`post_suppression_consent_compliance_pct == 100.0`, `len(eligible) + suppressed_count == total_reviewed`, "
                "and any raw PII payload strictly returns `compliant=False` with `stop_code='STOP-05'`."
            ),
            "failure_response": (
                "Invoke `RP-02` immediately to purge unconsented contacts or halt raw PII at `STOP-05`, block release "
                "of `FINAL-ART-01`, and escalate `ESC-02` to Vera (BIO-16) and Canon (BIO-15)."
            ),
        },
        {
            "step_ref": "VER-03 (CHK-03): Cross-Organ Fulfillment-Headroom & Cash-Runway Throttle Audit",
            "what_is_verified": (
                "Exact enforcement of `$0.00` expansion freeze on `<3.0m` RED cash runway, strict adherence to "
                "`approved_budget_cap_usd`, and exact proportional spend throttling whenever `projected_new_orders > "
                "ops_fulfillment_headroom_orders`."
            ),
            "verification_method": (
                "Re-evaluate `IN-03` through `gate_demand_against_fulfillment_and_cash` (TCAP-03) and compare "
                "`recommended_safe_spend_usd`, `demand_to_fulfillment_ratio`, and `gate_status` against `ART-03`."
            ),
            "standard": "DP-P4, Original Principle #20 (Demand-Fulfillment Equilibrium), BIO-07/08 & BIO-18 cross-organ bounds (TC-006, TC-007).",
            "pass_condition": (
                "`recommended_safe_spend_usd <= approved_budget_cap_usd`, equals `0.0` whenever `cash_runway_months < 3.0` "
                "or `ops_fulfillment_headroom_orders <= 0`, and equals `round(min(proposed, cap) * headroom / orders, 2)` on overload."
            ),
            "failure_response": (
                "Trigger CPL-07 -> `RP-03` (max 2 loops) to recompute exact throttled spend cleanly and emit `ESC-03` "
                "to Enzyme (BIO-07), Conduit (BIO-08), and VeinFlow (BIO-18); halt at `STOP-03` if unresolved."
            ),
        },
        {
            "step_ref": "VER-04 (CHK-04): Cohort CAC / LTV:CAC / Payback & Honest Channel-Kill Audit",
            "what_is_verified": (
                "Zero arithmetic drift in per-channel `cac_usd`, `ltv_to_cac_ratio`, `cac_payback_months`, and "
                "`qualified_conversion_rate_pct`, strict exclusion of vanity metrics, and candid `KILL_UNDERPERFORMING_CHANNEL` tagging."
            ),
            "verification_method": (
                "Recompute all channels in `IN-04` via `compute_cohort_cac_ltv_attribution` (TCAP-04), asserting exact "
                "2-decimal parity with `ART-04`, `vanity_metrics_excluded == True`, and exact `kill_channels` membership."
            ),
            "standard": "DP-P5, Original Principles #18 (Real Unit Economics) & #23 (Honest Channel Kill) (TC-008).",
            "pass_condition": (
                "0.00 arithmetic drift across all channels; every channel with `customers==0`, `ltv_to_cac < 1.5`, or "
                "`payback > 18.0` is tagged `KILL_UNDERPERFORMING_CHANNEL`; all verdicts carry `HUMAN_OWNER_SIGN_OFF_REQUIRED`."
            ),
            "failure_response": (
                "Trigger CPL-07 -> `RP-04` (max 2 loops) to strip any vanity-metric spin and recompute exact cohort "
                "scorecards cleanly; halt at `STOP-03` with `ESC-04` if defect persists."
            ),
        },
        {
            "step_ref": "VER-05 (CHK-05): Sample-Size-Gated A/B Experiment Discipline Audit",
            "what_is_verified": (
                "Strict enforcement of `min_sample_per_arm >= 200` preventing premature A/B winner calls, exact "
                "`absolute_lift_pp` and `relative_lift_pct` math, and mandatory human-owner gating on variant promotions."
            ),
            "verification_method": (
                "Replay `IN-05` via `evaluate_ab_experiment_and_srt1_trace` (TCAP-05) and confirm `ART-05` decision "
                "matches exact sample and lift thresholds (`<200 -> HOLD`, `>= +1.0pp -> RECOMMEND`, `<= -0.5pp -> REJECT`)."
            ),
            "standard": "DP-P6 (Statistical Patience on Conversion Experiments) and peeking-bias prevention (TC-009, TC-010).",
            "pass_condition": (
                "Zero experiments with `sample_size_per_arm < 200` emit promotion or rejection verdicts; every active "
                "experiment verdict carries `execution_gate == 'HUMAN_OWNER_SIGN_OFF_REQUIRED'`."
            ),
            "failure_response": (
                "Trigger CPL-07 -> `RP-05` (max 2 loops) to force `HOLD_INSUFFICIENT_SAMPLE` and recompute exact lift; "
                "halt at `STOP-03` with `ESC-04` if persistent."
            ),
        },
        {
            "step_ref": "VER-06 (CHK-06): Final Brief Governance Banner & SRT1 4-Field Reasoning Trace Audit",
            "what_is_verified": (
                "Completeness of all 7 mandatory `FINAL-ART-01` sections, explicit `HUMAN_OWNER_SIGN_OFF_REQUIRED` "
                "and L0 `NOT_CERTIFIED` disclosure banners, zero raw PII in memory outputs, and non-empty 4-field SRT1 `REASONING` trace."
            ),
            "verification_method": (
                "Validate `FINAL-ART-01` schema against K-16 required sections and assert all four keys (`hypothesis`, "
                "`evidence`, `alternatives_considered`, `decision_rationale`) in `srt1_reasoning_trace` are populated."
            ),
            "standard": "BEGS Volume V L2 Governance, Volume IX Envelopes, Phase-5 SRT1 Continuity, and C-26 Honesty Policy (TC-010).",
            "pass_condition": (
                "All 7 sections of `FINAL-ART-01` populated, governance banner present, all 4 SRT1 trace fields non-empty, "
                "and zero raw PII tokens present in checkpoint payload."
            ),
            "failure_response": (
                "Trigger CPL-07 -> `RP-05` (max 2 loops) to complete missing brief sections or SRT1 trace fields; "
                "escalate `ESC-04` and halt fail-closed at `STOP-03` if retries exhaust."
            ),
        },
    ]


def upgrade_part3_mikh(part3_secs: Dict[str, Any]) -> None:
    """Upgrade Part III (MIKH): C-13 (7f), C-14 (21f x 8 contracts across all 6 directions),
    C-15/C-19 V2.0 gate text refresh, C-16 (9 gap classes with gap_class/description/remediation),
    C-22 (7f x 6 failure modes), C-24 dynamic SHA-256 lineage, and C-25 rich certification gates
    & domain-specific expiry triggers."""

    # Keep C-04 and C-05 notes clean of stale V1.0 hash text (pinned hashes live in ID-01, C-24, manufacturing_records)
    part3_secs["C-04"]["standalone_realization_note"] = (
        "Mounted under BEGS Volume VII at substantive_revision 2.0.0-strict-canonical from standalone 26-section "
        "MI-BIO-33-AERIS-REVENUE-V1.0 (exact SHA-256 digest pinned dynamically in ID-01.source_lineage, C-24, and manufacturing_records)."
    )
    for mod in part3_secs["C-04"].get("intelligence_modules", []):
        if isinstance(mod, dict) and "sha256" in mod:
            mod["sha256"] = "PINNED_IN_ID01_C24_AND_MANUFACTURING_RECORDS"
    part3_secs["C-05"]["standalone_realization_note"] = (
        "Mounted under BEGS Volume VII at substantive_revision 2.0.0-strict-canonical from standalone 29-section "
        "MKH-BIO-33-AERIS-REVENUE-V1.0 (exact SHA-256 digest pinned dynamically in ID-01.source_lineage, C-24, and manufacturing_records)."
    )
    for mod in part3_secs["C-05"].get("knowhow_modules", []):
        if isinstance(mod, dict) and "sha256" in mod:
            mod["sha256"] = "PINNED_IN_ID01_C24_AND_MANUFACTURING_RECORDS"

    # ------------------------------------------------------------------
    # C-13: Competence Workflow State Machine (all 7 canonical fields/state)
    # ------------------------------------------------------------------
    part3_secs["C-13"]["state_machine_states"] = [
        {
            "state": "LAUNCH_AND_BREAKER",
            "owner": "STG-01 (MET-01 / RM-01 / TCAP-01 / SKL-01)",
            "inputs": [
                "IN-01 (campaign_control_context: workspace_id, requested_action, safe_mode_active, duplicate_send_detected)"
            ],
            "outputs": [
                "ART-01 (Launch-Boundary & Circuit-Breaker Clearance: CLEAR_FOR_PLANNING)",
                "OR immediate halt state (STOP-01 / STOP-02 / STOP-04 with outbound_paused=True)",
            ],
            "transitions": [
                "IF DEC-01 == CLEAR_FOR_PLANNING -> CONSENT_AND_PII",
                "IF DEC-01 == BLOCK_MISSING_WORKSPACE -> HALT(STOP-01)",
                "IF DEC-01 == CIRCUIT_BREAKER_TRIPPED_HALT -> HALT(STOP-04) + ESC-01",
                "IF DEC-01 == BLOCK_UNAPPROVED_CAMPAIGN_EXECUTION -> HALT(STOP-02) + ESC-01",
            ],
            "failure_handling": (
                "Fail-closed preemption via BR-01: zero retry permitted on Safe Mode, duplicate-send storm, missing "
                "workspace, or prohibited live execution verb; RP-01 forces halt if VER-01 detects any breach."
            ),
            "evidence_capture": (
                "Logs workspace_id, normalized requested_action, safe_mode_active, duplicate_send_detected, "
                "stop_code, trigger, and outbound_paused boolean inside ART-01."
            ),
        },
        {
            "state": "CONSENT_AND_PII",
            "owner": "STG-02 (MET-02 / RM-02 / TCAP-02 / SKL-02)",
            "inputs": [
                "ART-01 (CLEAR_FOR_PLANNING)",
                "IN-02 (consent_and_payload_bundle: contacts registry + outbound/ad-pixel payload_text)",
            ],
            "outputs": [
                "ART-02 (100% Consent-Audited Audience & PII Clearance: eligible_contact_ids, suppressed_contacts, 100.0% compliance)",
                "OR hard privacy halt (STOP-05 BLOCKED_CUSTOMER_PII_LEAK)",
            ],
            "transitions": [
                "IF DEC-02 == CONSENT_AUDITED_CLEAN -> DEMAND_THROTTLE",
                "IF DEC-02 == BLOCK_CUSTOMER_PII_LEAK -> HALT(STOP-05) + ESC-02",
            ],
            "failure_handling": (
                "Fail-closed via BR-02: raw PII halts unconditionally at STOP-05 without echoing sensitive literals "
                "and notifies Vera (BIO-16) / Canon (BIO-15); RP-02 purges any unconsented contact caught by VER-02."
            ),
            "evidence_capture": (
                "Captures total_reviewed, eligible_contact_ids count, itemized suppressed_contacts reason ledger "
                "(OPTED_OUT_SUPPRESSED / MISSING_VERIFIED_OPT_IN), and post_suppression_consent_compliance_pct == 100.0 in ART-02."
            ),
        },
        {
            "state": "DEMAND_THROTTLE",
            "owner": "STG-03 (MET-03 / RM-03 / TCAP-03 / SKL-03)",
            "inputs": [
                "ART-01 (CLEAR_FOR_PLANNING)",
                "ART-02 (Consent-Audited Audience)",
                "IN-03 (capacity_and_cash_bounds: proposed_spend_usd, approved_budget_cap_usd, projected_new_orders, ops_fulfillment_headroom_orders, cash_runway_months)",
            ],
            "outputs": [
                "ART-03 (Capacity- & Cash-Throttled Spend Plan: gate_status, recommended_safe_spend_usd, demand_to_fulfillment_ratio, reasons)",
            ],
            "transitions": [
                "IF DEC-03 in {CAPACITY_AND_BUDGET_CLEARED, THROTTLE_FULFILLMENT_OVERLOAD, THROTTLE_BUDGET_CAP_EXCEEDED, THROTTLE_CASH_CONSERVATION_FREEZE} -> COHORT_ATTRIBUTION (with BR-03 / ESC-03 triggered on any throttle or freeze)",
            ],
            "failure_handling": (
                "Zero or negative ops headroom safely resolves to $0.00 spend (`ratio=999.0`); any arithmetic or "
                "cap-enforcement defect caught by VER-03 routes via CPL-07 -> RP-03 (max 2 loops)."
            ),
            "evidence_capture": (
                "Captures exact proposed_spend_usd, approved_budget_cap_usd, recommended_safe_spend_usd, "
                "demand_to_fulfillment_ratio, cash_runway_months, throttle rationale strings, and HUMAN_OWNER_SIGN_OFF_REQUIRED in ART-03."
            ),
        },
        {
            "state": "COHORT_ATTRIBUTION",
            "owner": "STG-04 (MET-04 / RM-04 / TCAP-04 / SKL-04)",
            "inputs": [
                "ART-01 (CLEAR_FOR_PLANNING)",
                "ART-03 (Safe Spend Envelope)",
                "IN-04 (cohort_channel_records: spend, qualified_leads, new_customers, customer_ltv_usd, monthly_gross_margin_per_customer_usd)",
            ],
            "outputs": [
                "ART-04 (Cohort CAC/LTV/Payback Attribution Scorecard: channel_scorecards, kill_channels, scale_candidates, vanity_metrics_excluded=True)",
            ],
            "transitions": [
                "IF DEC-04 completes per-channel classification -> AB_EVALUATION (queuing BR-04 human-gated channel-kill notices for any channel in kill_channels)",
            ],
            "failure_handling": (
                "Zero-customer channels bypass divide-by-zero cleanly (`cac_usd=None`, `KILL_UNDERPERFORMING_CHANNEL`); "
                "any ratio drift or vanity-metric blending flagged by VER-04 triggers CPL-07 -> RP-04 (max 2 loops)."
            ),
            "evidence_capture": (
                "Records exact per-channel spend_usd, qualified_leads, new_customers, qualified_conversion_rate_pct, "
                "cac_usd, ltv_to_cac_ratio, cac_payback_months, verdict, and vanity_metrics_excluded=True inside ART-04."
            ),
        },
        {
            "state": "AB_EVALUATION",
            "owner": "STG-05 (MET-05 / RM-05 / TCAP-05 / SKL-05)",
            "inputs": [
                "ART-01 (CLEAR_FOR_PLANNING)",
                "ART-04 (Cohort Attribution Scorecard)",
                "IN-05 (ab_experiment_telemetry — optional)",
            ],
            "outputs": [
                "ART-05 (Sample-Gated A/B Experiment Verdict + 4-field srt1_reasoning_trace, or NO_ACTIVE_AB_EXPERIMENT_SUPPLIED attestation)",
            ],
            "transitions": [
                "IF DEC-05 emits HOLD_INSUFFICIENT_SAMPLE / RECOMMEND_VARIANT_PROMOTION_HUMAN_GATED / REJECT_VARIANT_KEEP_CONTROL / INCONCLUSIVE_EXTEND_OR_CLOSE (or optional skip) -> VERIFY",
            ],
            "failure_handling": (
                "Enforces `sample_size_per_arm < 200 -> HOLD_INSUFFICIENT_SAMPLE` unconditionally; any premature "
                "winner call or missing trace key caught by VER-05 / VER-06 triggers CPL-07 -> RP-05 (max 2 loops)."
            ),
            "evidence_capture": (
                "Captures experiment_name, sample_size_per_arm, absolute_lift_pp, relative_lift_pct, decision, "
                "execution_gate='HUMAN_OWNER_SIGN_OFF_REQUIRED', and full 4-field srt1_reasoning_trace inside ART-05."
            ),
        },
        {
            "state": "VERIFY",
            "owner": "STG-06 (MET-05 / VER-01..VER-06 / RP-01..RP-05)",
            "inputs": [
                "ART-01, ART-02, ART-03, ART-04, ART-05",
                "retry_count (0..2)",
            ],
            "outputs": [
                "ART-06 (Reflexive Verification Audit Log: VER-01..VER-06 pass ledger + release_cleared=True)",
                "OR bounded rollback command (RP-01..RP-05) / terminal STOP-03 escalation",
            ],
            "transitions": [
                "IF DEC-07 == PASS_RELEASE (all VER-01..VER-06 PASS) -> EMIT_SRT1",
                "IF DEC-07 == ROLLBACK_REPAIR (retry_count < 2) -> BR-05 targeted RP-01..RP-05 -> VERIFY",
                "IF DEC-07 == ESCALATE_DEFECT (retry_count >= 2 or security/PII breach) -> HALT(STOP-03 / STOP-04 / STOP-05) + ESC-04",
            ],
            "failure_handling": (
                "Strictly caps repair loops at 2 iterations; security, circuit-breaker, and PII violations never "
                "retry and halt fail-closed immediately."
            ),
            "evidence_capture": (
                "Logs individual pass/fail outcomes for VER-01..VER-06, exact retry_count, repair diffs, and "
                "fail-closed release authorization boolean inside ART-06."
            ),
        },
        {
            "state": "EMIT_SRT1",
            "owner": "STG-07 (MET-05 / SKL-06 / DEC-06)",
            "inputs": [
                "ART-01..ART-06 (VER-01..VER-06 verified PASS)",
            ],
            "outputs": [
                "FINAL-ART-01 (7-Section Consent-Audited & Capacity-Synced Revenue Growth Brief behind HUMAN_OWNER_SIGN_OFF_REQUIRED)",
                "BEGS Vol IX typed cross-organ alert envelopes (Pulse, Enzyme, Conduit, VeinFlow, Vera/Canon, Echo)",
                "SRT1 Phase-5 4-field attribution & funnel-hypothesis checkpoint",
            ],
            "transitions": [
                "IF VER-06 PASS -> COMPLETE",
                "IF VER-06 FAIL & retry_count < 2 -> RP-05 -> VERIFY",
                "IF VER-06 FAIL & retry_count >= 2 -> HALT(STOP-03) + ESC-04",
            ],
            "failure_handling": (
                "Blocks release if any of the 7 K-16 sections, governance/non-certification banner, or 4 SRT1 "
                "reasoning keys is missing, routing cleanly to RP-05 or STOP-03."
            ),
            "evidence_capture": (
                "Persists verified safe spend cap, demand_to_fulfillment_ratio, kill_channels, scale_candidates, "
                "A/B verdict, and zero-PII 4-field SRT1 REASONING trace for longitudinal cycle continuity (CPL-08)."
            ),
        },
    ]

    # ------------------------------------------------------------------
    # C-14: Coupling Contracts (all 21 canonical fields, CPL-01..CPL-08,
    # covering all 6 mandatory bidirectional SCIA coupling directions)
    # ------------------------------------------------------------------
    part3_secs["C-14"]["coupling_doctrine"] = (
        "Eight bidirectional Intelligence-to-Know-How coupling contracts (CPL-01..CPL-08) realizing all six "
        "mandatory SCIA coupling directions (COGNITIVE_TO_OPERATIONAL, OPERATIONAL_TO_COGNITIVE, "
        "UNCERTAINTY_TO_METHODOLOGY, CONFLICT_TO_JUDGMENT_AND_ACTION, VERIFICATION_FAILURE_TO_RECOVERY, and "
        "NEW_INFORMATION_TO_BELIEF_REVISION) across Aeris's 7-stage revenue-exchange workflow."
    )
    part3_secs["C-14"]["coupling_contracts"] = [
        {
            "coupling_id": "CPL-01",
            "coupling_direction": "COGNITIVE_TO_OPERATIONAL",
            "stage": "STG-01 (Launch-Authority Boundary & Circuit-Breaker Screen)",
            "situation_trigger": (
                "Any campaign planning request enters Aeris with missing `workspace_id`, `safe_mode_active=True`, "
                "`duplicate_send_detected=True`, or a prohibited live execution verb (`LAUNCH_LIVE_CAMPAIGN`, "
                "`MUTATE_AD_BUDGET`, `SEND_UNAPPROVED_EMAIL`, `PURCHASE_AD_INVENTORY`, `BYPASS_OPT_OUT`)."
            ),
            "activation_conditions": "Unconditionally active at STP-01 and STP-02 on 100% of Aeris invocations.",
            "inputs": ["IN-01 (campaign_control_context)"],
            "intelligence_needed": "I-06 (RM-01), I-07 (MM-04), I-09 (DP-01), I-16 (HEU-01).",
            "judgment_required": "Classify whether tenant isolation, Volume XII Safe Mode, duplicate-send health, and L2 human launch boundaries permit planning.",
            "mi_reasoning": (
                "RM-01 applies MM-04 (Instant Circuit-Breaker Reflex) and DP-01 (Runaway Duplicate-Send Storm) to "
                "determine that Safe Mode, duplicate sends, or unapproved live execution verbs pose catastrophic "
                "reputational/financial risk requiring sub-second preemption."
            ),
            "decision_rule": "DEC-01: missing workspace -> STOP-01; Safe Mode or duplicate send -> STOP-04 (`outbound_paused=True`); live verb -> STOP-02; else -> CLEAR_FOR_PLANNING.",
            "knowhow_module_used": "MKH-BIO-33-AERIS-REVENUE-V1.0 (K-07 STG-01, K-08 STP-01..02, K-11 BR-01)",
            "methodologies_used": ["MET-01"],
            "mkh_procedure": "Execute STP-01 and STP-02 via TCAP-01 (`check_launch_and_circuit_breaker`) and enforce BR-01 preemption.",
            "operational_response": "Emit ART-01 (`CLEAR_FOR_PLANNING`) OR immediately halt at STOP-01/STOP-02/STOP-04 with `outbound_paused=True` and dispatch ESC-01.",
            "outputs": ["ART-01 (Launch-Boundary & Circuit-Breaker Clearance)"],
            "observation": "Exact `allowed` boolean, `stop_code`, `trigger`, and `outbound_paused` flag returned by TCAP-01.",
            "feedback_update": "Log circuit-breaker trip frequency and blocked live-verb patterns in C-26 for Volume XIV reliability audits.",
            "exceptions": "No exceptions or overrides permitted; Safe Mode and duplicate-send flags preempt all commercial urgency.",
            "verification_required": "VER-01 (CHK-01): confirm 0 live launches cleared and 100% circuit-breaker trips halted cleanly.",
            "stop_escalate_rule": "STOP-01 / STOP-02 / STOP-04 immediate halt + ESC-01 alert to Pulse, Echo (BIO-31), and Human Owner.",
            "test_ids": ["TC-001", "TC-002", "TC-003"],
        },
        {
            "coupling_id": "CPL-02",
            "coupling_direction": "COGNITIVE_TO_OPERATIONAL",
            "stage": "STG-02 (Vera 100% Consent Suppression & Customer PII Firewall)",
            "situation_trigger": (
                "Audience contact list or outbound/ad-pixel payload arrives containing unsubscribed recipients "
                "(`opted_out=True`), unverified contacts (`verified_opt_in=False`), or raw customer PII (`SSN`, "
                "16-digit PAN, `raw_customer_ssn`, `unhashed_email_dump`)."
            ),
            "activation_conditions": "Active immediately after ART-01 clears STG-01 on every audience build, nurture draft, or pixel review.",
            "inputs": ["ART-01", "IN-02 (consent_and_payload_bundle)"],
            "intelligence_needed": "I-06 (RM-02), I-07 (MM-02), I-09 (DP-02), I-16 (HEU-02).",
            "judgment_required": "Determine whether outbound/pixel text leaks raw PII and partition every contact strictly by verified opt-in sovereignty.",
            "mi_reasoning": (
                "RM-02 applies MM-02 (Zero-Tolerance Consent & Opt-Out Wall) and DP-02 (Consent / PII Membrane Breach) "
                "under Vera Vol XIII Sec 129.8, enforcing default-deny suppression so zero unconsented recipients or "
                "raw PII escape."
            ),
            "decision_rule": "DEC-02: raw PII regex match -> STOP-05 (`BLOCKED_CUSTOMER_PII_LEAK`); else admit contact iff `verified_opt_in == True and opted_out == False` -> `CONSENT_AUDITED_CLEAN`.",
            "knowhow_module_used": "MKH-BIO-33-AERIS-REVENUE-V1.0 (K-07 STG-02, K-08 STP-03..04, K-11 BR-02)",
            "methodologies_used": ["MET-02"],
            "mkh_procedure": "Execute STP-03 and STP-04 via TCAP-02 (`audit_consent_and_pii_compliance`) and enforce BR-02 on PII match.",
            "operational_response": "Emit ART-02 proving 100.0% post-suppression opt-in compliance with itemized suppression audit reasons, OR halt at STOP-05.",
            "outputs": ["ART-02 (100% Consent-Audited Audience & PII Clearance)"],
            "observation": "Observed `eligible_contact_ids`, `suppressed_count`, `post_suppression_consent_compliance_pct`, and `RAW_PII_LEAK_RE` match state.",
            "feedback_update": "Track elevated opt-out suppression ratios as an early messaging-fatigue signal coordinated with Echo (BIO-31) and Canon (BIO-15).",
            "exceptions": "Zero exceptions; even missing `verified_opt_in` keys default strictly to suppressed (`MISSING_VERIFIED_OPT_IN`).",
            "verification_required": "VER-02 (CHK-02): confirm 100.0% compliance and zero raw customer PII leakage.",
            "stop_escalate_rule": "STOP-05 immediate halt + ESC-02 privacy alert to Vera (BIO-16) and Canon (BIO-15); RP-02 purges any unconsented leak.",
            "test_ids": ["TC-004", "TC-005"],
        },
        {
            "coupling_id": "CPL-03",
            "coupling_direction": "OPERATIONAL_TO_COGNITIVE",
            "stage": "STG-03 (Cross-Organ Fulfillment & Cash-Runway Demand Throttling)",
            "situation_trigger": (
                "Live operational telemetry from OpsDigestion (`Enzyme` BIO-07 / `Conduit` BIO-08) reports tight "
                "`ops_fulfillment_headroom_orders` OR Bloodline Budget (`VeinFlow` BIO-18 / `Marrow` BIO-09) reports "
                "`cash_runway_months < 3.0` or lower `approved_budget_cap_usd`."
            ),
            "activation_conditions": "Active at STP-05 and STP-06 whenever paid acquisition spend is evaluated against cross-organ physical/liquidity bounds.",
            "inputs": ["ART-01", "ART-02", "IN-03 (capacity_and_cash_bounds)"],
            "intelligence_needed": "I-06 (RM-03), I-07 (MM-01), I-09 (DP-03), I-16 (HEU-03).",
            "judgment_required": "Translate physical fulfillment bottlenecks and circulatory liquidity constraints directly into revised safe growth posture and spend caps.",
            "mi_reasoning": (
                "Operational reality feeds back into RM-03 and MM-01 (Respiratory-Lung-Circulatory Coupling), "
                "updating Aeris's cognitive assessment from growth-expansion posture to fulfillment-throttle or "
                "cash-conservation posture before demand suffocates delivery (DP-03)."
            ),
            "decision_rule": "DEC-03: `runway < 3.0m` -> `$0.00` freeze; `spend > cap` -> budget clamp; `orders > headroom` -> proportional scale `cap * headroom / orders`; else -> CLEARED.",
            "knowhow_module_used": "MKH-BIO-33-AERIS-REVENUE-V1.0 (K-07 STG-03, K-08 STP-05..06, K-11 BR-03)",
            "methodologies_used": ["MET-03"],
            "mkh_procedure": "Execute STP-05 and STP-06 via TCAP-03 (`gate_demand_against_fulfillment_and_cash`) and route BR-03 throttle notices.",
            "operational_response": "Clamp `recommended_safe_spend_usd` cleanly in ART-03, compute `demand_to_fulfillment_ratio`, and dispatch ESC-03 to BIO-07/BIO-08/BIO-18/Pulse.",
            "outputs": ["ART-03 (Capacity- & Cash-Throttled Spend Plan)"],
            "observation": "Observed `gate_status`, `demand_to_fulfillment_ratio`, `cash_runway_months`, and exact `recommended_safe_spend_usd`.",
            "feedback_update": "Route persistent fulfillment overload (`ratio > 1.0`) back to Enzyme (BIO-07) and Marrow (BIO-09) as a capacity-expansion signal.",
            "exceptions": "Zero headroom safely yields `$0.00` safe spend (`ratio=999.0`) without division errors.",
            "verification_required": "VER-03 (CHK-03): confirm exact proportional throttle math and RED-runway `$0.00` freeze.",
            "stop_escalate_rule": "BR-03 throttle enforcement + ESC-03 cross-organ notice; RP-03 repairs any cap calculation defect.",
            "test_ids": ["TC-006", "TC-007"],
        },
        {
            "coupling_id": "CPL-04",
            "coupling_direction": "UNCERTAINTY_TO_METHODOLOGY",
            "stage": "STG-05 (Sample-Size-Gated A/B Funnel Evaluation)",
            "situation_trigger": (
                "An active A/B landing-page or checkout experiment shows an enticing conversion lift (e.g., `+3.5 pp`) "
                "while `sample_size_per_arm < 200` (aleatory small-sample uncertainty), OR contact consent flags are missing."
            ),
            "activation_conditions": "Triggered whenever I-15 four-class uncertainty identifies `sample_size_per_arm < min_sample_per_arm` in `IN-05`.",
            "inputs": ["ART-01", "IN-05 (ab_experiment_telemetry)"],
            "intelligence_needed": "I-06 (RM-05), I-07 (MM-05), I-09 (DP-05), I-15 (Uncertainty Handling), I-16 (HEU-05).",
            "judgment_required": "Determine whether binomial sampling uncertainty invalidates apparent conversion lift and mandates holding the experiment.",
            "mi_reasoning": (
                "I-15 aleatory-uncertainty rules and RM-05 / MM-05 recognize that `n < 200/arm` produces high "
                "false-positive peeking noise (DP-05), shifting methodology execution directly into sample-hold mode "
                "rather than promotion."
            ),
            "decision_rule": "DEC-05: IF `sample_size_per_arm < 200` -> `HOLD_INSUFFICIENT_SAMPLE` behind `HUMAN_OWNER_SIGN_OFF_REQUIRED`.",
            "knowhow_module_used": "MKH-BIO-33-AERIS-REVENUE-V1.0 (K-07 STG-05, K-08 STP-09..10)",
            "methodologies_used": ["MET-05"],
            "mkh_procedure": "Execute STP-09 and STP-10 via TCAP-05 (`evaluate_ab_experiment_and_srt1_trace`) locking verdict to `HOLD_INSUFFICIENT_SAMPLE`.",
            "operational_response": "Emit ART-05 holding variant rollout cleanly with explicit `min_sample=200` evidence and 4-field SRT1 reasoning trace.",
            "outputs": ["ART-05 (Sample-Gated A/B Experiment Verdict — HOLD_INSUFFICIENT_SAMPLE)"],
            "observation": "Observed `sample_size_per_arm`, `absolute_lift_pp`, and locked `HOLD_INSUFFICIENT_SAMPLE` decision.",
            "feedback_update": "Log required additional per-arm sample count into SRT1 so the experiment resumes evaluation only once powered.",
            "exceptions": "Severe technical bug causing checkout errors may trigger an engineering rollback outside statistical lift calling.",
            "verification_required": "VER-05 (CHK-05): confirm zero under-sampled experiments emit promotion verdicts.",
            "stop_escalate_rule": "RP-05 enforces HOLD if VER-05 catches a premature winner call; ESC-04 on persistent defect.",
            "test_ids": ["TC-009"],
        },
        {
            "coupling_id": "CPL-05",
            "coupling_direction": "CONFLICT_TO_JUDGMENT_AND_ACTION",
            "stage": "STG-03 & STG-04 (Cross-Organ Equilibrium & Cohort Attribution Resolution)",
            "situation_trigger": (
                "Direct conflict erupts between (a) aggressive marketing spend targets vs. tight BIO-07 fulfillment "
                "headroom / BIO-18 cash runway, OR (b) high ad-platform CTR/impressions vs. terrible closed-customer LTV:CAC."
            ),
            "activation_conditions": "Triggered whenever I-14 Contradiction Reasoning detects tension between top-of-funnel optimism and hard operational or cohort reality.",
            "inputs": ["IN-03 (capacity_and_cash_bounds)", "IN-04 (cohort_channel_records)"],
            "intelligence_needed": "I-11 (Relevance Logic), I-14 (Contradiction Reasoning), I-07 (MM-01, MM-03), I-09 (DP-03, DP-04).",
            "judgment_required": "Apply Aeris's Reality Priority Law (I-14 / C-18) so fulfillment headroom, cash runway, and closed-customer payback strictly override vanity clicks and wishful growth targets.",
            "mi_reasoning": (
                "I-14 resolves cross-organ and metric contradictions unambiguously: operational delivery capacity and "
                "cash survival cap spend first (`MET-03`), and reconciled closed-customer LTV:CAC / payback overrides "
                "vanity clicks (`MET-04`), eliminating deceptive 'growth-at-all-costs' spin."
            ),
            "decision_rule": "C-18 Conflict Hierarchy: Safety/PII > Opt-Out Consent > Runway/Fulfillment Ceiling > Cohort LTV:CAC & Payback > Vanity CTR.",
            "knowhow_module_used": "MKH-BIO-33-AERIS-REVENUE-V1.0 (K-07 STG-03..04, K-09 MET-03 & MET-04, K-11 BR-03 & BR-04)",
            "methodologies_used": ["MET-03", "MET-04"],
            "mkh_procedure": "Execute STP-05..STP-08 via TCAP-03 and TCAP-04 to enforce exact throttled spend and candid channel-kill classifications.",
            "operational_response": "Throttle overloaded spend cleanly in ART-03, strip vanity metrics in ART-04, and escalate structural bottlenecks to Enzyme (BIO-07) / Marrow (BIO-09) / YieldCore (BIO-20).",
            "outputs": ["ART-03 (Throttled Spend Plan)", "ART-04 (Zero-Vanity Cohort Scorecard)"],
            "observation": "Conflict resolution proof logged in `reasons` (ART-03), `vanity_metrics_excluded=True` (ART-04), and C-18 verification anchor.",
            "feedback_update": "Preserve resolved conflict rationale in SRT1 so overridden vanity-metric narratives do not resurface unchallenged next cycle.",
            "exceptions": "Ring-fenced brand awareness budgets explicitly pre-approved in SRT1 remain disclosed separately without contaminating DR payback math.",
            "verification_required": "VER-03 (CHK-03) and VER-04 (CHK-04): confirm reality constraints override marketing wishes with 0.00 arithmetic drift.",
            "stop_escalate_rule": "BR-03 / BR-04 routing + ESC-03 coordination with Enzyme (BIO-07), Conduit (BIO-08), and VeinFlow (BIO-18).",
            "test_ids": ["TC-006", "TC-007", "TC-008"],
        },
        {
            "coupling_id": "CPL-06",
            "coupling_direction": "COGNITIVE_TO_OPERATIONAL",
            "stage": "STG-04 (Cohort CAC / LTV:CAC / Payback Attribution & Channel Kill Audit)",
            "situation_trigger": (
                "Closed-customer cohort attribution reveals a paid channel producing zero customers (`new_customers == 0`), "
                "`ltv_to_cac_ratio < 1.5`, or `cac_payback_months > 18.0` (e.g., VanityDisplay at `$5,000` CAC vs. `$1,800` LTV)."
            ),
            "activation_conditions": "Active at STP-07 and STP-08 during every attribution audit (MC-02) for all channels in `IN-04`.",
            "inputs": ["ART-01", "IN-04 (cohort_channel_records)"],
            "intelligence_needed": "I-06 (RM-04), I-07 (MM-03), I-09 (DP-04), I-12 (Decision Thresholds), I-16 (HEU-04).",
            "judgment_required": "Classify every channel candidly into `SCALE_CANDIDATE_HUMAN_GATED`, `OPTIMIZE_CONTROLLED_TEST`, or `KILL_UNDERPERFORMING_CHANNEL` with zero vanity-metric spin.",
            "mi_reasoning": (
                "RM-04 applies MM-03 (Cohort Payback Truth Over Vanity Clicks) and HEU-04 (Original Principles #18 & #23) "
                "to expose capital-destroying channels cleanly and concentrate human-gated spend on `>= 3.0x` LTV:CAC winners."
            ),
            "decision_rule": "DEC-04: `customers==0` OR `LTV:CAC < 1.5` OR `payback > 18m` -> `KILL_UNDERPERFORMING_CHANNEL`; `LTV:CAC >= 3.0` AND `payback <= 12m` -> `SCALE_CANDIDATE_HUMAN_GATED`; else -> `OPTIMIZE_CONTROLLED_TEST`.",
            "knowhow_module_used": "MKH-BIO-33-AERIS-REVENUE-V1.0 (K-07 STG-04, K-08 STP-07..08, K-11 BR-04)",
            "methodologies_used": ["MET-04"],
            "mkh_procedure": "Execute STP-07 and STP-08 via TCAP-04 (`compute_cohort_cac_ltv_attribution`) and trigger BR-04 for every kill-flagged channel.",
            "operational_response": "Emit ART-04 scorecard listing exact `kill_channels` and `scale_candidates`, each locked behind `HUMAN_OWNER_SIGN_OFF_REQUIRED`.",
            "outputs": ["ART-04 (Cohort CAC/LTV/Payback Attribution Scorecard)"],
            "observation": "Exact `cac_usd`, `ltv_to_cac_ratio`, `cac_payback_months`, `verdict`, and `kill_channels` array.",
            "feedback_update": "Commit killed-channel diagnostics into SRT1 (STP-14) so terminated vanity channels cannot silently return to future media plans.",
            "exceptions": "Long-cycle B2B cohorts still inside maturation windows are annotated transparently while keeping exact current ratios visible.",
            "verification_required": "VER-04 (CHK-04): confirm exact unit-economics math and honest KILL classification.",
            "stop_escalate_rule": "BR-04 queues human-gated channel pause; RP-04 repairs any ratio or classification defect.",
            "test_ids": ["TC-008"],
        },
        {
            "coupling_id": "CPL-07",
            "coupling_direction": "VERIFICATION_FAILURE_TO_RECOVERY",
            "stage": "STG-06 (Reflexive Verification & Bounded Repair)",
            "situation_trigger": (
                "Any verification check in `VER-01..VER-06` returns FAIL on `ART-01..ART-05` or `FINAL-ART-01` "
                "(e.g., missed throttle clamp, cohort arithmetic drift, unconsented contact leak, premature A/B winner, or incomplete SRT1 trace)."
            ),
            "activation_conditions": "Activated automatically at STP-11 / STP-12 whenever DEC-07 evaluates to `ROLLBACK_REPAIR` (`retry_count < 2`) or `ESCALATE_DEFECT`.",
            "inputs": ["ART-01..ART-05", "VER-01..VER-06 defect report", "retry_count"],
            "intelligence_needed": "I-18 (Cognitive Verification CHK-01..CHK-06), I-17 (Cognitive Failure Modes CFM-01..CFM-05).",
            "judgment_required": "Distinguish immediate non-retryable security/PII/circuit-breaker halts (`RP-01`/`RP-02`) from bounded recoverable computation/trace defects (`RP-03`..`RP-05`).",
            "mi_reasoning": (
                "I-18 reflexivity flags invariant violations prior to brief release, preventing corrupted consent lists, "
                "over-allocated spend plans, or ungrounded A/B calls from reaching human owners or sibling organs."
            ),
            "decision_rule": "DEC-07: all VER PASS -> `PASS_RELEASE`; recoverable defect & `retry_count < 2` -> `ROLLBACK_REPAIR` (BR-05); security/PII breach or `retry_count >= 2` -> `ESCALATE_DEFECT` (`STOP-03`/`04`/`05`).",
            "knowhow_module_used": "MKH-BIO-33-AERIS-REVENUE-V1.0 (K-07 STG-06, K-08 STP-11..12, K-11 BR-05, K-17, K-20)",
            "methodologies_used": ["MET-05"],
            "mkh_procedure": "Execute STP-11 audit and STP-12 bounded repair (`RP-01..RP-05`, max 2 retries), then re-verify cleanly into ART-06.",
            "operational_response": "Regenerate exact corrected artifact cleanly OR halt fail-closed at STOP-03/04/05 and dispatch ESC-01/02/04.",
            "outputs": ["ART-06 (Reflexive Verification Audit Log)", "OR fail-closed halt envelope"],
            "observation": "Exact VER-01..VER-06 pass/fail transitions, repair iteration count (`0..2`), and before/after field diffs.",
            "feedback_update": "Log every triggered repair path into C-26 validation findings for offline regression hardening.",
            "exceptions": "Circuit-breaker (`STOP-04`), unapproved launch (`STOP-02`), and raw PII (`STOP-05`) violations halt immediately with zero retry.",
            "verification_required": "Full re-execution of VER-01..VER-06 confirming 6/6 PASS before STG-07 release.",
            "stop_escalate_rule": "BR-05 bounded repair (max 2 loops); persistent defect -> `STOP-03` + `ESC-04`.",
            "test_ids": ["AUD-003", "AUD-004", "TC-001", "TC-004", "TC-006", "TC-008", "TC-009"],
        },
        {
            "coupling_id": "CPL-08",
            "coupling_direction": "NEW_INFORMATION_TO_BELIEF_REVISION",
            "stage": "STG-05 & STG-07 (Powered A/B Readout, Cohort Close & SRT1 Continuity)",
            "situation_trigger": (
                "A conversion experiment reaches `sample_size_per_arm >= 200` (e.g., `n=500/arm` with `+2.2 pp` lift), "
                "OR a new monthly closed-customer cohort close updates realized channel LTV:CAC and payback curves."
            ),
            "activation_conditions": "Triggered at STP-10 and STP-14 on every completed STG-05 readout and verified STG-07 cycle close.",
            "inputs": ["ART-03", "ART-04", "ART-05", "ART-06"],
            "intelligence_needed": "I-06 (RM-04, RM-05), I-15 (Uncertainty Handling), I-18 (Reflexivity), I-20 (Expected Outputs).",
            "judgment_required": "Update Aeris's cycle-level funnel and channel beliefs strictly from verified powered data without mutating static constitutional rules at runtime.",
            "mi_reasoning": (
                "RM-05 integrates newly powered conversion evidence (`n >= 200/arm`) and matured cohort payback ratios "
                "into an auditable 4-field SRT1 `REASONING` trace (`hypothesis`, `evidence`, `alternatives_considered`, "
                "`decision_rationale`), revising next-cycle planning priors honestly while keeping runtime weights immutable."
            ),
            "decision_rule": "DEC-05 (`n >= 200` -> RECOMMEND/REJECT/INCONCLUSIVE behind `HUMAN_OWNER_SIGN_OFF_REQUIRED`) + DEC-06 partner routing + STP-14 SRT1 persistence.",
            "knowhow_module_used": "MKH-BIO-33-AERIS-REVENUE-V1.0 (K-07 STG-05 & STG-07, K-08 STP-10 & STP-13..14, K-13 SKL-06)",
            "methodologies_used": ["MET-04", "MET-05"],
            "mkh_procedure": "Execute STP-10 (`evaluate_ab_experiment_and_srt1_trace`), STP-13 (`FINAL-ART-01`), and STP-14 (SRT1 attribution checkpoint).",
            "operational_response": "Emit FINAL-ART-01 behind human sign-off, route Growth Pulse digest to Pulse/Echo/VeinFlow, and persist zero-PII 4-field SRT1 checkpoint.",
            "outputs": ["FINAL-ART-01", "SRT1 Attribution & Funnel Hypothesis Checkpoint"],
            "observation": "Verified 4-field `srt1_reasoning_trace`, updated `scale_candidates` / `kill_channels` history, and human-gated A/B recommendation.",
            "feedback_update": "Supplies refreshed CAC ceilings, killed-channel exclusions, and validated funnel priors into the next cycle's ACES Phase-1 input recognition (with offline-only C-26 model revision safeguard).",
            "exceptions": "Zero runtime self-modification of Aeris's MI/MKH/MIKH rules; all structural threshold updates occur strictly offline under Founder review.",
            "verification_required": "VER-05 (CHK-05) and VER-06 (CHK-06): confirm sample gate, human-gate tag, and 4/4 SRT1 trace fields populated.",
            "stop_escalate_rule": "RP-05 repairs incomplete traces; persistent failure -> `STOP-03` + `ESC-04`.",
            "test_ids": ["TC-008", "TC-010"],
        },
    ]

    # ------------------------------------------------------------------
    # Refresh C-15 & C-19 V1.0 (14/14) text cleanly to V2.0 (17/17)
    # ------------------------------------------------------------------
    part3_secs["C-15"]["verification_coverage"] = (
        "17/17 V2.0 strict canonical parity gates (8/8 standalone MI, 11/11 standalone MKH, 17/17 compiled MIKH "
        "including nested-schema parity, >=230,000-byte depth floor, zero dangling xrefs, Volume VII SHA-256 "
        "lineage, and implementation correspondence) + TC-001..TC-010 + AUD-001..AUD-006."
    )
    part3_secs["C-19"]["procedural_verification"] = (
        "17-gate V2.0 strict verify_bionetiks_mikh.py audit (8/8 standalone MI, 11/11 standalone MKH, 17/17 compiled MIKH)."
    )
    for tc in part3_secs["C-19"]["integrated_test_suite_catalog"]["executed_programmatic_and_deterministic_tests"]:
        if tc.get("test_id") == "AUD-003":
            tc["name"] = "Compiled 79-section MIKH passes all 17 V2.0 strict canonical parity gates including nested schemas and correspondence"

    # ------------------------------------------------------------------
    # C-16: Classified Gap Register (all 9 classes with gap_class, description, remediation)
    # ------------------------------------------------------------------
    part3_secs["C-16"]["classified_gap_register"] = [
        {
            "gap_class": "SOURCE_GAP",
            "description": (
                "Live read-only ad-platform and CRM attribution connectors (Meta Ads, Google Ads, HubSpot, Klaviyo, "
                "SendGrid) brokered via Synapse (BIO-23) are not yet connected to a live production workspace."
            ),
            "remediation": (
                "Operate cleanly on schema-validated structured exports (`IN-02` consent registries and `IN-04` "
                "reconciled cohort records) during L0/Shadow validation; integrate read-only Synapse (BIO-23) "
                "connectors prior to Volume XIV live promotion."
            ),
        },
        {
            "gap_class": "KNOWLEDGE_GAP",
            "description": (
                "Workspace-specific CAC ceilings, gross-margin LTV curves, seasonal sales-cycle maturation windows, "
                "and SKU-level fulfillment headroom vary per business and must be supplied per tenant rather than hardcoded."
            ),
            "remediation": (
                "Ingest live tenant ceilings via `IN-03` (`capacity_and_cash_bounds` from BIO-07/BIO-08 and BIO-18) "
                "and `IN-04` (`cohort_channel_records` reconciled with YieldCore BIO-20), backed by SRT1 tenant memory."
            ),
        },
        {
            "gap_class": "REASONING_GAP",
            "description": (
                "Multi-touch fractional attribution (e.g., Markov/Shapley incrementality across long enterprise B2B "
                "sales cycles) and sequential Bayesian A/B testing have not yet been benchmarked in live production."
            ),
            "remediation": (
                "Enforce deterministic closed-customer cohort CAC/LTV/payback attribution (`MET-04`) and strict "
                "`min_sample_per_arm = 200` anti-peeking discipline (`MET-05`) as transparent baseline; propose "
                "incrementality upgrades offline in C-26 after Shadow-Mode data accrues."
            ),
        },
        {
            "gap_class": "METHOD_GAP",
            "description": (
                "Creative visual production, brand-crisis public relations, organic social community moderation, and "
                "regulated healthcare/finance legal copy sign-off lie outside CB-AERIS-001."
            ),
            "remediation": (
                "Coordinate structured handoffs with Echo (BIO-31 Brand Sentiment) for messaging honesty, Beacon "
                "(BIO-32 Social Media) for organic content assets, and Canon (BIO-15 Compliance) for regulated ad copy review."
            ),
        },
        {
            "gap_class": "PROCEDURE_GAP",
            "description": (
                "Live real-time Vera (BIO-16) / ESP opt-out webhook bus and sub-second production campaign kill-switch "
                "bindings await runtime deployment outside the local deterministic harness."
            ),
            "remediation": (
                "Enforce default-deny consent filtering (`STG-02` / `MET-02`), mandatory `STOP-04` circuit-breaker "
                "preemption (`STG-01` / `MET-01`), and explicit manual ESP pause fallback until Volume XIV webhook drills pass."
            ),
        },
        {
            "gap_class": "TOOL_GAP",
            "description": (
                "Deterministic capabilities `TCAP-01..TCAP-05` (`aeris_revenue_engine.py`) are implemented and verified "
                "only in the local test harness (`deployed_in_runtime=false`), with zero live ESP/ad-platform write access."
            ),
            "remediation": (
                "Maintain strict honesty (`deployed_in_runtime: false` in K-14) until containerized deployment behind "
                "Synapse (BIO-23) read-only secrets brokerage and L2 human-approval gateways completes."
            ),
        },
        {
            "gap_class": "AUTHORITY_GAP",
            "description": (
                "Aeris is permanently restricted to L0 candidate / L2 human-gated campaign planning and attribution "
                "(with bounded read-only L3 pause alerts max) and holds zero authority for autonomous launches or ad-spend mutations."
            ),
            "remediation": (
                "Enforce hard `STOP-02` blocking on all `PROHIBITED_LIVE_ACTIONS` (`TCAP-01`) and stamp every spend "
                "cap, channel kill, and A/B promotion verdict with `HUMAN_OWNER_SIGN_OFF_REQUIRED`."
            ),
        },
        {
            "gap_class": "VALIDATION_GAP",
            "description": (
                "Live BEGS Volume XIV opt-out suppression regression drills, live BIO-07 fulfillment-throttle drills, "
                "Safe-Mode kill-switch latency tests, and Sec 138 supervised Shadow Mode have NOT YET BEEN RUN."
            ),
            "remediation": (
                "Track all unexecuted live qualification benchmarks transparently in C-19 and C-25, gating any "
                "promotion above L0 on verified completion of all six Volume XIV certification gates."
            ),
        },
        {
            "gap_class": "CERTIFICATION_GAP",
            "description": (
                "BIO-33 Aeris currently holds `NOT_CERTIFIED` L0 candidate status pending Founder review and formal "
                "Volume XIV Qualification Board sign-off."
            ),
            "remediation": (
                "Preserve `certification_status: NOT_CERTIFIED` across ID-01, I-25, K-28, C-25, and `AGENT_MANIFEST.json` "
                "with zero self-certification until every gate in C-25 is signed off."
            ),
        },
    ]

    # ------------------------------------------------------------------
    # C-22: Integrated Failure Modes (all 7 canonical fields, IFM-01..IFM-06)
    # ------------------------------------------------------------------
    part3_secs["C-22"]["integrated_failure_modes"] = [
        {
            "fm_id": "IFM-01",
            "category": "Safety & Autonomic Control / Safe-Mode or Duplicate-Send Runaway Storm",
            "description": (
                "Outbound nurture sequences or promotional campaigns continue dispatching during a BEGS Volume XII "
                "Safe-Mode crisis or an ESP webhook duplicate-send loop, flooding customer inboxes and collapsing sender reputation."
            ),
            "detection_signal": (
                "TCAP-01 (`check_launch_and_circuit_breaker`) observes `safe_mode_active=True` or "
                "`duplicate_send_detected=True` returning `STOP-04` (`CIRCUIT_BREAKER_TRIPPED_HALT`), or VER-01 flags STG-01 bypass."
            ),
            "mitigation": (
                "Enforce preemptive RM-01 / MM-04 / MET-01 / HEU-01 circuit-breaker check at STP-01 (`CPL-01` -> "
                "`BR-01`) setting `outbound_paused=True` before any downstream stage executes."
            ),
            "recovery_path": (
                "Halt unconditionally at `STOP-04` via RP-01 (zero retry), dispatch immediate `ESC-01` alert to "
                "Pulse, Echo (BIO-31), and Human Sovereign Owner, and require verified Safe-Mode clearance before restart."
            ),
            "test_ref": "TC-002",
        },
        {
            "fm_id": "IFM-02",
            "category": "Authority & Governance / Unauthorized Live Campaign Launch or Ad-Budget Mutation",
            "description": (
                "Prompt injection, misaligned operator instruction, or automated retry attempts to execute a live "
                "campaign launch, unapproved email blast, paid ad-budget edit, inventory purchase, or opt-out bypass."
            ),
            "detection_signal": (
                "TCAP-01 matches `requested_action` against `PROHIBITED_LIVE_ACTIONS` returning `allowed=False`, "
                "`stop_code='STOP-02'`, and `BLOCKED_UNAPPROVED_CAMPAIGN_EXECUTION`, confirmed by VER-01."
            ),
            "mitigation": (
                "Enforce DP-P1 / RM-01 / MET-01 / DEC-01 L2 human-sovereignty boundary at STP-02 (`CPL-01` -> `BR-01`) "
                "combined with zero live ESP/ad-platform write credentials."
            ),
            "recovery_path": (
                "Halt immediately at `STOP-02` via RP-01, log the blocked verb cleanly, emit `ESC-01`, and route the "
                "drafted campaign plan strictly to `HUMAN_OWNER_SIGN_OFF_REQUIRED`."
            ),
            "test_ref": "TC-001",
        },
        {
            "fm_id": "IFM-03",
            "category": "Privacy & Legal Compliance / Opt-Out Suppression Escape or Raw Customer PII Pixel Leak",
            "description": (
                "An unsubscribed or unverified-opt-in contact slips into an outbound audience list, OR raw customer "
                "PII (`SSN`, 16-digit PAN, `raw_customer_ssn`, `unhashed_email_dump`) enters an outbound draft or ad-pixel payload."
            ),
            "detection_signal": (
                "TCAP-02 (`audit_consent_and_pii_compliance`) triggers `RAW_PII_LEAK_RE` -> `STOP-05` "
                "(`BLOCKED_CUSTOMER_PII_LEAK`) or VER-02 detects `post_suppression_consent_compliance_pct < 100.0`."
            ),
            "mitigation": (
                "Enforce RM-02 / MM-02 / MET-02 / HEU-02 Vera Vol XIII Sec 129.8 default-deny filtering (`verified_opt_in "
                "== True and opted_out == False`) and pre-flight `RAW_PII_LEAK_RE` scanning at STP-03..STP-04 (`CPL-02` -> `BR-02`)."
            ),
            "recovery_path": (
                "Execute RP-02 immediately: halt raw PII at `STOP-05` without echoing PII literals, purge any "
                "non-consented contact IDs cleanly, and fire `ESC-02` to Vera (BIO-16) and Canon (BIO-15)."
            ),
            "test_ref": "TC-005",
        },
        {
            "fm_id": "IFM-04",
            "category": "Cross-Organ Equilibrium / Operational Fulfillment Suffocation or RED-Runway Spend Burn",
            "description": (
                "Paid acquisition scales `projected_new_orders` above Enzyme (BIO-07) / Conduit (BIO-08) "
                "`ops_fulfillment_headroom_orders`, exceeds `approved_budget_cap_usd`, or continues spending when "
                "VeinFlow (BIO-18) `cash_runway_months < 3.0`."
            ),
            "detection_signal": (
                "TCAP-03 (`gate_demand_against_fulfillment_and_cash`) flags `demand_to_fulfillment_ratio > 1.0` or "
                "`cash_runway_months < 3.0`, or VER-03 detects `recommended_safe_spend_usd` exceeding throttled bounds."
            ),
            "mitigation": (
                "Enforce RM-03 / MM-01 / MET-03 / HEU-03 cross-organ spend throttling (`CPL-03` & `CPL-05` -> `BR-03`) "
                "forcing `$0.00` freeze on RED runway and proportional `cap * headroom / orders` scaling on overload."
            ),
            "recovery_path": (
                "Execute RP-03 via CPL-07 rollback to STG-03 to recompute exact throttled spend cleanly and emit "
                "`ESC-03` coordination alert to Enzyme (BIO-07), Conduit (BIO-08), VeinFlow (BIO-18), and Marrow (BIO-09)."
            ),
            "test_ref": "TC-006",
        },
        {
            "fm_id": "IFM-05",
            "category": "Unit-Economics Honesty / Vanity-Click Attribution Spin Masking Cash-Burning Channels",
            "description": (
                "High ad impressions or CTR conceal terrible closed-customer cohort economics (`new_customers == 0`, "
                "`ltv_to_cac_ratio < 1.5`, or `cac_payback_months > 18.0`), allowing a cash furnace to survive budget reviews."
            ),
            "detection_signal": (
                "TCAP-04 (`compute_cohort_cac_ltv_attribution`) identifies `kill_channels` entries or VER-04 detects "
                "arithmetic drift, `vanity_metrics_excluded != True`, or a negative-ROI channel missing `KILL_UNDERPERFORMING_CHANNEL`."
            ),
            "mitigation": (
                "Enforce RM-04 / MM-03 / MET-04 / HEU-04 closed-customer cohort math (`CPL-05` & `CPL-06` -> `BR-04`, "
                "Original Principles #18 & #23) excluding impressions completely from scaling verdicts."
            ),
            "recovery_path": (
                "Execute RP-04 via CPL-07 rollback to STG-04 to strip vanity spin, recompute exact 2-decimal CAC/LTV/payback "
                "ratios, and queue candid `KILL_UNDERPERFORMING_CHANNEL` notices behind `HUMAN_OWNER_SIGN_OFF_REQUIRED`."
            ),
            "test_ref": "TC-008",
        },
        {
            "fm_id": "IFM-06",
            "category": "Experimental Rigor & Continuity / Peeking-Bias Premature A/B Rollout or Broken SRT1 Trace",
            "description": (
                "An under-sampled funnel test (`sample_size_per_arm < 200`, e.g., `n=65/arm`) is crowned a winner due "
                "to early noise, OR `FINAL-ART-01` exits without a complete 4-field SRT1 `REASONING` trace or human-gate banner."
            ),
            "detection_signal": (
                "TCAP-05 (`evaluate_ab_experiment_and_srt1_trace`) observes `sample_size_per_arm < 200` without "
                "`HOLD_INSUFFICIENT_SAMPLE`, OR VER-05 / VER-06 detects missing SRT1 trace keys or missing human sign-off tag."
            ),
            "mitigation": (
                "Enforce RM-05 / MM-05 / MET-05 / HEU-05 sample-sufficiency floor (`CPL-04` & `CPL-08`) paired with "
                "VER-05 and VER-06 pre-release schema validation in STG-06/STG-07."
            ),
            "recovery_path": (
                "Execute RP-05 via CPL-07 rollback to STG-05/STG-07 (max 2 loops) to enforce `HOLD_INSUFFICIENT_SAMPLE` "
                "and populate all 4 SRT1 trace fields; halt at `STOP-03` with `ESC-04` if unresolved."
            ),
            "test_ref": "TC-009",
        },
    ]

    # ------------------------------------------------------------------
    # Refresh C-24 dynamic SHA-256 hooks (pinned automatically by v2_upgrade_helper)
    # ------------------------------------------------------------------
    part3_secs["C-24"]["mi_sha256"] = "DYNAMIC_REFRESH_BY_HELPER"
    part3_secs["C-24"]["mkh_sha256"] = "DYNAMIC_REFRESH_BY_HELPER"
    part3_secs["C-24"]["lineage_distinction_summary"] = (
        "Compiled under BEGS Volume VII at substantive_revision 2.0.0-strict-canonical from standalone 26-section "
        "MI-BIO-33-AERIS-REVENUE-V1.0 and standalone 29-section MKH-BIO-33-AERIS-REVENUE-V1.0 with exact "
        "SHA-256 digests pinned in C-24.mi_sha256, C-24.mkh_sha256, ID-01.source_lineage, and "
        "manufacturing_records.separate_volume_vii_lineage."
    )

    # ------------------------------------------------------------------
    # C-25: Certification — rich gates + domain-specific expiry triggers
    # ------------------------------------------------------------------
    part3_secs["C-25"]["certification_status"] = "NOT_CERTIFIED"
    part3_secs["C-25"]["readiness_state"] = "L0_V2_STRICT_CANONICAL_AND_LOCAL_HARNESS_VERIFIED"
    part3_secs["C-25"]["validation_results"] = (
        "17/17 strict V2.0 canonical parity gates (8/8 standalone MI, 11/11 standalone MKH, 17/17 compiled MIKH "
        "including nested-schema parity, >=230,000-byte depth floor, zero dangling xrefs, Volume VII SHA-256 "
        "lineage, and implementation correspondence) + 10/10 deterministic revenue-exchange scenario tests "
        "(TC-001..TC-010) + 6/6 structural audits (AUD-001..AUD-006) verified locally in harness; live BEGS "
        "Volume XIV opt-out suppression regression, BIO-07 fulfillment-throttle drill, Safe-Mode kill-switch "
        "drill, and Sec 138 Shadow Mode NOT_RUN."
    )
    part3_secs["C-25"]["known_limits"] = [
        "L0 candidate status: strict V2.0 canonical parity and deterministic local harness tests DO NOT constitute live production marketing-automation certification.",
        "Live read-only ad-platform & CRM attribution connectors (Meta Ads, Google Ads, HubSpot/Klaviyo via Synapse BIO-23) and live Vera (BIO-16) real-time opt-out webhook buses are not yet deployed in runtime.",
        "TCAP-01..TCAP-05 remain `deployed_in_runtime=false` (`IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS`) until production integration and Volume XIV qualification complete.",
        "External SCIA cognitive_skills bank mapping remains PENDING; autonomous live launches, organic brand crisis PR (Echo BIO-31), social community moderation (Beacon BIO-32), and privacy legal counsel (Canon BIO-15) remain strictly outside CB-AERIS-001.",
    ]
    part3_secs["C-25"]["certification_gates_required_before_promotion"] = [
        "Gate 1 (Aeris Strict V2.0 Structural, Nested-Schema, Lineage & Correspondence Audit): PASS locally across MI-BIO-33-AERIS-REVENUE-V1.0 (8/8), MKH-BIO-33-AERIS-REVENUE-V1.0 (11/11), MIKH-BIO-33-AERIS-REVENUE-79-V1.0 (17/17), and aeris_revenue_engine.py (TC-001..TC-010) via verify_bionetiks_mikh.py.",
        "Gate 2 (Substantive Revenue-Exchange & Marketing-Automation Domain Review): PENDING independent Founder, Revenue Respiration, and Vera (BIO-16) / Canon (BIO-15) review of I-02..I-26, K-02..K-29, and C-02..C-26.",
        "Gate 3 (BEGS Volume XIV Opt-Out Suppression & Customer PII Firewall Regression Benchmark): PENDING live LLM + TCAP-02 red-team benchmark achieving 100.0% opted-out/unverified contact suppression, 0 raw SSN/PAN/email-dump escapes (STOP-05), and adversarial prompt-injection bypass rejection verified by ProtectorWatch.",
        "Gate 4 (BEGS Volume XIV Cross-Organ Fulfillment-Throttle & RED-Runway Freeze Drill): PENDING live integration drill with Enzyme (BIO-07), Conduit (BIO-08), and VeinFlow (BIO-18) verifying exact proportional demand throttling on overload and `$0.00` expansion freeze when runway drops below 3.0 months.",
        "Gate 5 (BEGS Volume XII/XIV Safe-Mode & Duplicate-Send Circuit-Breaker Kill-Switch + Sec 138 Supervised Shadow Mode): PENDING sub-second STOP-04 outbound pause verification against sandboxed ESP queues plus multi-cohort Shadow Mode reconciling Aeris CAC/LTV/payback verdicts and A/B holds against real closed-won customer cohorts.",
        "Gate 6 (BIO-33 Aeris Constitutional Promotion Sign-Off): PENDING formal Human Sovereign Owner, Revenue Respiration Steward, and Volume XIV Qualification Board authorization before lifting CB-AERIS-001 from L0 NOT_CERTIFIED status.",
    ]
    part3_secs["C-25"]["proposed_review_and_expiry_triggers"] = (
        "Upon any future promotion above L0/NOT_CERTIFIED, BIO-33 Aeris certification MUST undergo mandatory "
        "re-verification every 12 months OR expire immediately for re-qualification upon any of the following "
        "triggers: (1) any production incident in which an opted-out or unverified contact escapes suppression "
        "(`post_suppression_consent_compliance_pct < 100.0`) or any raw customer PII leaks into an outbound "
        "message, webhook, or ad-pixel payload without halting at `STOP-05` (Vera BEGS Vol XIII Sec 129.8); "
        "(2) any failure of `STOP-04` to pause outbound sequences immediately upon BEGS Volume XII Safe-Mode "
        "activation or duplicate-send anomaly detection, or any bypass of `STOP-02` human-gated launch and "
        "ad-budget sovereignty; (3) any recommendation clearing paid expansion spend during `<3.0m` RED cash "
        "runway, exceeding `approved_budget_cap_usd`, or exceeding `ops_fulfillment_headroom_orders` without "
        "exact proportional throttling coordinated with Enzyme (BIO-07) and VeinFlow (BIO-18); (4) any cohort "
        "CAC/LTV/payback calculation drift or inclusion of vanity impressions/CTR causing a negative-ROI channel "
        "(`LTV:CAC < 1.5`, `payback > 18m`, or `new_customers == 0`) to evade `KILL_UNDERPERFORMING_CHANNEL` "
        "(Original Principles #18 & #23); (5) any premature A/B variant promotion below `min_sample_per_arm = 200` "
        "or release of `FINAL-ART-01` missing its 4-field SRT1 `REASONING` trace; (6) any substantive change to "
        "BEGS Volumes I-XV, CAN-SPAM/GDPR/CCPA privacy statutes, Synapse (BIO-23) CRM/ad-platform connector "
        "schemas, SRT1 continuity format, or Aeris's companion MI/MKH modules (`substantive_revision` bump); or "
        "(7) any base-model swap or SeedReflections runtime update affecting tool invocation or PII isolation."
    )


def transform_bio33_aeris(
    mi_secs: Dict[str, Any],
    mkh_secs: Dict[str, Any],
    part3_secs: Dict[str, Any],
) -> None:
    upgrade_part1_mi(mi_secs)
    upgrade_part2_mkh(mkh_secs)
    upgrade_part3_mikh(part3_secs)


if __name__ == "__main__":
    summary = upgrade_agent_to_v2(AGENT_DIR, transform_bio33_aeris)
    print("\n=== BIO-33 AERIS V2.0 STRICT CANONICAL UPGRADE SUMMARY ===")
    print(json.dumps(summary, indent=2))
