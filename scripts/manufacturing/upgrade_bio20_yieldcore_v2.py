#!/usr/bin/env python3
"""Strict V2.0 Canonical Parity Upgrade Script for BIO-20 YieldCore
(Financial Monitoring & Investment Analysis Agent — Bloodline Budget /
Circulatory System, Organ System 6: The Circulatory System).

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
    r"\03_Circulatory_System_Financial_Intelligence__Bloodline_Budget\BIO-20_YieldCore"
)


def transform_bio20_yieldcore_to_v2(
    mi_secs: Dict[str, Any],
    mkh_secs: Dict[str, Any],
    part3_secs: Dict[str, Any],
) -> None:
    """Apply deep, domain-authored V2.0 canonical upgrades across all 15 structures
    for BIO-20 YieldCore (Financial Telemetry, Cardiac-ECG Arrhythmia Sensing,
    P&L Variance Decomposition, and Capital-Investment DCF Screening)."""

    # =========================================================================
    # 1. I-07.mental_models — all 13 canonical fields per model (MM-01..MM-05)
    # =========================================================================
    mi_secs["I-07"]["mental_models"] = [
        {
            "mental_model_name": "MM-01: ECG Lead-Check Before Defibrillation (Vol XII Sec 116.5)",
            "purpose": (
                "Prevent false-positive financial emergencies, executive alert fatigue, and distorted KPI dashboards by "
                "verifying accounting/ERP/payment connector health, 24-hour feed freshness, schema integrity, and voucher "
                "deduplication BEFORE grading any revenue drop, spend surge, or margin shift as a genuine economic event."
            ),
            "trigger_conditions": (
                "Activated unconditionally at STG-02 (STP-03, STP-04) on every incoming telemetry_feed_envelope (IN-02) "
                "from ERP, Stripe/payment processor, billing run, or bank-feed pipelines prior to ECG arrhythmia sensing "
                "or P&L variance aggregation."
            ),
            "how_it_frames_the_problem": (
                "Models financial telemetry pipelines after clinical cardiac ECG monitoring: when an ICU monitor suddenly "
                "shows flatline revenue or a 2x expense spike, the first clinical rule is never to defibrillate the "
                "patient blindly—it is to check whether an ECG lead detached (connector_healthy == False), the telemetry "
                "strip froze past its freshness SLA (feed_age_hours > 24.0), an overlapping ETL batch double-imported "
                "identical voucher_ids, or NaN/null rows corrupted numeric fields. Only after sensor-lead continuity is "
                "proven does an anomaly qualify as a biological circulatory arrhythmia."
            ),
            "interpretive_value": (
                "Eliminates catastrophic alert fatigue across Bloodline Budget, Pulse, VeinFlow (BIO-18), and Human Owner "
                "while simultaneously ensuring that genuine pipeline outages are never silently ignored—every suppressed "
                "crisis alarm is immediately paired with an explicit repair ticket routed to Synapse (BIO-23) and Axon "
                "(BIO-21) so telemetry blindness is cured rapidly."
            ),
            "limitations": (
                "Connector health booleans and freshness timestamps cannot detect subtle upstream semantic corruption "
                "where an ERP connector reports healthy and fresh while silently mapping a valid revenue account code "
                "to a suspense ledger or dropping a single regional payment gateway; such silent partial-feed omissions "
                "require cross-organ reconciliation with Vera (BIO-16) and Spark (BIO-05)."
            ),
            "assumptions": (
                "Enterprise accounting syncs, webhook payment feeds, and batch CSV imports routinely experience transient "
                "API outages, OAuth token expiries, overlapping backfill windows, and malformed numeric rows; treating "
                "raw feed artifacts as confirmed business collapse destroys leadership trust in financial vital signs."
            ),
            "representational_structure": (
                "Ordered 4-gate telemetry integrity tuple: SensorHealth {connector_healthy: bool} -> FreshnessSLA "
                "{feed_age_hours <= 24.0} -> RowIntegrity {non-empty voucher_id, finite float amount} -> DeduplicationSet "
                "{unique seen_voucher_ids, duplicate_voucher_ids[], corrupted_rows, reconciliation_match_rate_pct}."
            ),
            "causal_inferential_use": (
                "Governs RM-02, HEU-01, HEU-02, DEC-02, and BR-02: if connector_healthy is False or feed_age_hours > 24.0, "
                "YieldCore MUST set crisis_alarm_suppressed = True, emit CONNECTOR_FAULT_SUPPRESS_FALSE_ALARM or "
                "STALE_TELEMETRY_HOLD, and block financial crisis broadcasting while dispatching ESC-02 to Synapse/Axon."
            ),
            "applicability_tests": (
                "Confirm whether the apparent financial anomaly persists after verifying connector_healthy == True, "
                "feed_age_hours <= 24.0, zero NaN/null rows, and unique voucher_id deduplication; if the spike disappears "
                "once duplicate voucher_ids are stripped, classify as DUPLICATE_IMPORT_QUARANTINED rather than fraud."
            ),
            "rival_models": [
                "Naive threshold-alerting directly on raw ETL row sums (rejected because a single double-imported Stripe "
                "batch or disconnected QuickBooks webhook triggers false crisis panic across the executive suite).",
                "Silent suppression on connector errors without ticket routing (rejected because telemetry blindness hides "
                "real cash hemorrhage until bank balances fail).",
                "Heuristic moving-average outlier smoothing that averages away corrupted NaN rows instead of explicitly "
                "quarantining and reporting reconciliation_match_rate_pct.",
            ],
            "falsification_disconfirmation": (
                "Model judgment is falsified if a cycle classified as TELEMETRY_VERIFIED is later shown by Vera (BIO-16) "
                "to contain double-counted imported vouchers or missing ERP sync windows, OR if a genuine cash collapse "
                "occurred while connector_healthy was erroneously flagged False; trigger immediate post-mortem in C-26 "
                "and re-verify via RP-02."
            ),
            "update_rules": (
                "Never weaken the 24-hour freshness SLA or bypass crisis_alarm_suppressed on unhealthy feeds at runtime; "
                "connector-specific error signatures and per-gateway reconciliation latency bands may be refined offline "
                "in C-26 after Founder and Bloodline Budget review."
            ),
        },
        {
            "mental_model_name": "MM-02: Zero-Latency Fraud Arrhythmia Routing",
            "purpose": (
                "Detect potentially catastrophic unauthorized cash outflows, compromised payment rails, unrecognized "
                "high-value vendor bursts, and same-day vendor double billing in real time so bank recall, wire freeze, "
                "and ProtectorWatch containment execute before funds become irrecoverable."
            ),
            "trigger_conditions": (
                "Activated at STG-03 (STP-05, STP-06) on every verified, deduplicated voucher stream (ART-02) paired "
                "with workspace arrhythmia_policy_params (IN-03: authorized_payout_limit_usd and known_vendors set)."
            ),
            "how_it_frames_the_problem": (
                "Models corporate cash outflows after cardiac electrophysiology: routine authorized vendor disbursements "
                "represent healthy sinus rhythm (SINUS_RHYTHM_GREEN); identical same-day vendor charges carrying distinct "
                "voucher_ids represent premature atrial billing beats (ARRHYTHMIA_AMBER_BILLING_DUPLICATE) requiring audit "
                "and spend recovery; and any outflow exceeding authorized_payout_limit_usd without dual_control_approved "
                "== True—or a >= 50% limit outflow to an unrecognized vendor—represents ventricular fibrillation "
                "(ARRHYTHMIA_RED_FRAUD_ESCALATED) demanding zero-latency escalation to Sentinel (BIO-28), Vera (BIO-16), "
                "and Human Owner."
            ),
            "interpretive_value": (
                "Compresses fraud discovery latency from the 30-to-45 day monthly bank reconciliation lag down to the "
                "active telemetry cycle—preserving ACH return, wire recall, and card chargeback windows while linking "
                "every single alert directly to exact voucher_id provenance (Original Principle #19)."
            ),
            "limitations": (
                "Threshold-and-signature sensing can miss structured 'smurfing' fraud split into many sub-threshold "
                "disbursements just below 50% of authorized_payout_limit_usd, or insider collusion where a compromised "
                "approver validly sets dual_control_approved == True; detecting multi-day velocity structuring requires "
                "longitudinal SRT1 velocity baselines and Vera (BIO-16) forensic audit."
            ),
            "assumptions": (
                "Workspace authorized_payout_limit_usd, dual_control_approved metadata, and known_vendors registries in "
                "IN-03 accurately reflect current board treasury policy, and distinct voucher_ids with identical "
                "(vendor, amount, date) tuples represent high-probability billing-processor retries rather than routine "
                "distinct purchases."
            ),
            "representational_structure": (
                "Three-state cardiac rhythm classifier {SINUS_RHYTHM_GREEN | ARRHYTHMIA_AMBER_BILLING_DUPLICATE | "
                "ARRHYTHMIA_RED_FRAUD_ESCALATED} over OutflowTuple(voucher_id, vendor, amount_usd, direction, date, "
                "dual_control_approved) with deterministic routing vectors to Sentinel/Vera/Human Owner or Vera/Trimline."
            ),
            "causal_inferential_use": (
                "Drives RM-03, HEU-03, DEC-03, BR-03, and ESC-01: any outflow > authorized_payout_limit_usd lacking "
                "dual_control_approved forces FRAUD_ARRHYTHMIA_CRITICAL and protectorwatch_notified = True immediately; "
                "duplicate (vendor.lower(), amount, date) charge signatures across distinct voucher_ids emit "
                "DOUBLE_BILLING_ANOMALY citing both original_voucher_id and duplicate voucher_id."
            ),
            "applicability_tests": (
                "Test every verified OUTFLOW row against (1) amount > authorized_payout_limit_usd and not dual_control_approved, "
                "(2) vendor not in known_vendors and amount >= 0.5 * authorized_payout_limit_usd, and (3) duplicate "
                "(vendor, amount, date) signature across distinct voucher_ids."
            ),
            "rival_models": [
                "End-of-month retrospective bank reconciliation alone (rejected because ACH/wire recall windows close "
                "within 24–72 hours of unauthorized settlement).",
                "Opaque black-box ML anomaly scores lacking deterministic policy rules and voucher_id citations "
                "(rejected because ProtectorWatch and bank fraud desks require exact voucher provenance and clear rule "
                "breaches to freeze rails).",
                "Autonomous YieldCore payment reversal or bank-account freeze execution (rejected as a hard STOP-02 "
                "read-only sovereignty violation; containment belongs to ProtectorWatch and Human Owner).",
            ],
            "falsification_disconfirmation": (
                "Model judgment is falsified if an unauthorized payout exceeding policy limit without dual control slips "
                "through as SINUS_RHYTHM_GREEN, or if legitimate high-frequency same-day identical-amount micro-charges "
                "(e.g., per-shipment postage) create unacceptable double-billing false positives without vendor-level "
                "allowlist annotations; re-calibrate vendor rules offline in C-26."
            ),
            "update_rules": (
                "Never disable or raise the dual-control fraud trigger at runtime; structured-payout velocity windows "
                "(rolling 24h/7d cumulative vendor totals) and known legitimate multi-charge vendor classes may be added "
                "offline in C-26 under Founder and ProtectorWatch governance."
            ),
        },
        {
            "mental_model_name": "MM-03: Contribution-Margin X-Ray Beneath Top-Line Growth",
            "purpose": (
                "Prevent 'profitless growth' delusions and delayed cash crises by decomposing P&L actuals versus budget "
                "into cent-exact revenue variance, contribution margin dollars, contribution margin percentage, "
                "contribution margin basis-point delta (delta bps), and EBITDA variance—grading severe unit-economics "
                "erosion VITAL_RED even when top-line revenue beats budget."
            ),
            "trigger_conditions": (
                "Activated at STG-04 (STP-07, STP-08) during every weekly or monthly financial close whenever "
                "pnl_actuals_and_budget (IN-04) is supplied alongside cleared read-only intake."
            ),
            "how_it_frames_the_problem": (
                "Models financial performance as a two-layer circulatory diagnostic: top-line revenue growth is pulse "
                "rate, while contribution margin percentage and EBITDA are blood oxygenation and ejection fraction. A "
                "company beating revenue budget by +20% while letting variable COGS, cloud compute, payment fees, or "
                "fulfillment costs surge so contribution margin compresses by -500 bps (5.0 percentage points) is "
                "experiencing tachycardic hypoxia—scaling faster only accelerates economic decay unless diagnosed "
                "immediately by Bloodline Budget, Trimline (BIO-19), and Pulse."
            ),
            "interpretive_value": (
                "Forces leadership to confront unit-economics deterioration months before bank balances turn negative, "
                "separating healthy volume-driven profit expansion from discounted, subsidy-fueled, or variable-cost-"
                "bloated revenue beats with 0.00 cent and 0.0 bps arithmetic precision (BEGS Vol XIV Sec 134.7)."
            ),
            "limitations": (
                "Diagnostic clarity depends entirely on clean chart-of-accounts separation between variable costs "
                "(COGS, per-unit fulfillment, payment processing, variable LLM/API tokens) and fixed OpEx (salaried "
                "overhead, rent, base SaaS); misclassified accrual timing or lumpy annual vendor prepayments booked "
                "into variable cost can create transient single-month bps distortion requiring Vera (BIO-16) accrual review."
            ),
            "assumptions": (
                "Revenue, variable cost, and fixed OpEx inputs in IN-04 follow consistent accrual or cash-basis "
                "accounting between actual and budget columns, and basis-point compression of <= -500 bps (or negative "
                "EBITDA < 0.0) always warrants unspun VITAL_RED executive attention."
            ),
            "representational_structure": (
                "Exact accounting identity hierarchy: RevVar = RevAct - RevBud; CM_Act = RevAct - VarCostAct; "
                "CM_Pct = (CM_Act / RevAct) * 100; CM_Delta_BPS = (CM_Act_Pct - CM_Bud_Pct) * 100; "
                "EBITDA = CM - FixedOpEx -> VitalGrade {VITAL_RED | VITAL_AMBER | VITAL_GREEN}."
            ),
            "causal_inferential_use": (
                "Governs RM-04, HEU-04, DEC-04, BR-04, and CPL-05/CPL-06: if ebitda_actual < 0.0 or "
                "contribution_margin_delta_bps <= -500.0, YieldCore MUST emit VITAL_RED and override optimistic "
                "revenue-beat framing; if rev_var_pct <= -10.0 or cm_delta_bps <= -200.0, emit VITAL_AMBER; only when "
                "both top-line and unit margins hold band does VITAL_GREEN release."
            ),
            "applicability_tests": (
                "Verify exact arithmetic closure (RevAct - VarCostAct - FixedOpExAct == EBITDA_Act to 0.00 cents), "
                "check non-zero budget denominator safety, and inspect whether positive revenue variance co-occurs with "
                "negative contribution_margin_delta_bps (DP-04)."
            ),
            "rival_models": [
                "Top-line revenue-only or GMV-only executive scorecards (rejected because they actively reward "
                "value-destroying discounting and runaway variable fulfillment costs).",
                "Adjusted non-GAAP 'community-adjusted EBITDA' narratives that strip out recurring variable acquisition "
                "or cloud delivery costs to manufacture green status.",
                "Qualitative prose summaries omitting basis-point margin deltas and exact dollar variances.",
            ],
            "falsification_disconfirmation": (
                "Model classification is falsified if an independent controller close sheet (Vera BIO-16) reveals a "
                "material arithmetic discrepancy (> $0.01 or > 0.1 bps) or proves a -500 bps shift was strictly a "
                "one-time prior-period accrual reclassification rather than live unit-cost inflation; document accrual "
                "provenance in SRT1 and recompute via RP-04."
            ),
            "update_rules": (
                "Zero-drift arithmetic equations are immutable; industry-specific VITAL_AMBER / VITAL_RED bps bands "
                "(e.g., high-margin SaaS vs. thin-margin physical distribution) may only be parameterized offline via "
                "Bloodline Budget policy updates logged in C-26."
            ),
        },
        {
            "mental_model_name": "MM-04: Time-Value Hurdle Discipline (NPV + ROI + Payback)",
            "purpose": (
                "Protect corporate treasury capital from value-destroying expansions, over-optimistic capex pitches, and "
                "liquidity lockups by requiring every capital-deployment proposal to clear BOTH positive discounted Net "
                "Present Value (NPV > 0) AND the workspace's ROI hurdle rate (ROI >= hurdle_roi_pct) while exposing "
                "fractional simple payback years behind a hard human-owner sign-off gate."
            ),
            "trigger_conditions": (
                "Activated at STG-05 (STP-09, STP-10) whenever an investment_proposal_schedule (IN-05) is submitted for "
                "capital allocation review by Bloodline Budget, Marrow (BIO-09), Cortex (BIO-01), or Human Owner."
            ),
            "how_it_frames_the_problem": (
                "Models capital allocation as disciplined institutional DCF underwriting rather than promotional ROI "
                "storytelling: undiscounted cash inflows that look positive on paper frequently destroy real economic "
                "value once discounted at the organization's cost of capital (discount_rate_pct) and compared against "
                "safe Tier-1 Treasury reserve baselines (Marrow BIO-09). YieldCore therefore pairs discounted NPV, "
                "total undiscounted ROI %, fractional simple payback period, and explicit alternatives_considered inside "
                "a mandatory 4-field SRT1 reasoning trace."
            ),
            "interpretive_value": (
                "Prevents capital destruction by making time-value erosion mathematically unmistakable—even if a project "
                "eventually returns raw dollars exceeding outlay, negative discounted NPV forces an immediate "
                "REJECT_BELOW_HURDLE advisory, while positive-NPV projects missing the ROI hurdle trigger "
                "MARGINAL_HOLD_REVIEW rather than rubber-stamped approval."
            ),
            "limitations": (
                "DCF precision is strictly bounded by the realism of upstream annual_cash_flows_usd projections and "
                "discount_rate_pct selection ('garbage-in, precise-NPV-out'); YieldCore does not model stochastic "
                "Monte Carlo distributions, Black-Scholes options/derivatives, or tax-shield depreciation schedules, and "
                "must pair commercial revenue assumptions with Prism (BIO-25) and Vantage (BIO-03) demand evidence."
            ),
            "assumptions": (
                "Initial outlay occurs at t = 0, projected annual cash flows occur at end of discrete periods t = 1..n, "
                "discount_rate_pct reflects the workspace's risk-adjusted weighted average cost of capital, and every "
                "capital recommendation remains strictly advisory behind HUMAN_OWNER_SIGN_OFF_REQUIRED."
            ),
            "representational_structure": (
                "Deterministic DCF valuation vector: PV_inflows = sum(CF_t / (1 + r)^t), NPV = round(PV_inflows - Outlay, 2), "
                "ROI_pct = round(((sum(CF_t) - Outlay) / Outlay) * 100, 2), fractional PaybackYears, DecisionGate "
                "{RECOMMEND_PROCEED_HUMAN_GATED | MARGINAL_HOLD_REVIEW | REJECT_BELOW_HURDLE | INSUFFICIENT_INVESTMENT_DATA}, "
                "and 4-field SRT1 trace."
            ),
            "causal_inferential_use": (
                "Governs RM-05, HEU-05, DEC-05, and CPL-05: if initial_outlay_usd <= 0 or annual_cash_flows_usd is empty, "
                "emit INSUFFICIENT_INVESTMENT_DATA without guessing; if NPV <= 0, emit REJECT_BELOW_HURDLE regardless of "
                "narrative appeal; if NPV > 0 and ROI >= hurdle_roi_pct, emit RECOMMEND_PROCEED_HUMAN_GATED strictly "
                "locked behind execution_gate == HUMAN_OWNER_SIGN_OFF_REQUIRED."
            ),
            "applicability_tests": (
                "Verify initial_outlay_usd > 0, non-empty finite annual_cash_flows_usd, exact DCF summation to $0.01, "
                "exact fractional payback interpolation, presence of all 4 SRT1 fields (hypothesis, evidence, "
                "alternatives_considered, decision_rationale), and explicit HUMAN_OWNER_SIGN_OFF_REQUIRED lock."
            ),
            "rival_models": [
                "Undiscounted simple ROI or headline payback-only screening (rejected because ignoring discount_rate_pct "
                "approves value-destroying long-dated projects with negative NPV).",
                "Narrative strategic-synergy pitches lacking explicit cash-flow schedules and Tier-1 Treasury baseline "
                "comparisons.",
                "Autonomous treasury capital execution or trade placement (rejected as a hard STOP-02 read-only violation).",
            ],
            "falsification_disconfirmation": (
                "Model advisory is falsified if realized post-deployment cash flows logged in SRT1 systematically "
                "underperform projected inflows by > 25% due to unchallenged promoter optimism, or if an independent "
                "CFO spreadsheet uncovers any DCF rounding/formula drift; trigger RP-05 and require Prism/Vantage "
                "sensitivity stress-testing on future proposals."
            ),
            "update_rules": (
                "Core DCF discounting and HUMAN_OWNER_SIGN_OFF_REQUIRED gates are non-negotiable; optional sensitivity "
                "bands (e.g., -20% downside cash-flow stress test or IRR companion metric) may be added offline in C-26 "
                "after Bloodline Budget and Founder approval."
            ),
        },
        {
            "mental_model_name": "MM-05: Strict Read-Only Telemetry Air-Gap",
            "purpose": (
                "Make prompt-injected accounting tampering, unauthorized journal mutations, voucher deletion, autonomous "
                "capital trades, cross-tenant financial leakage, and raw banking/payment credential exposure "
                "architecturally impossible inside YieldCore."
            ),
            "trigger_conditions": (
                "Activated unconditionally at STG-01 (STP-01, STP-02) as the mandatory first gate on every single "
                "YieldCore invocation before any voucher list, P&L table, or investment schedule is parsed or scored."
            ),
            "how_it_frames_the_problem": (
                "Models YieldCore after an optically isolated hospital telemetry monitor: it reads physiological waveforms "
                "through brokered read-only sensors and sounds calibrated alarms, but it possesses zero physical actuators "
                "capable of injecting drugs, altering medical charts, or executing wire transfers. Any request asking "
                "YieldCore to edit a journal entry, modify a bank record, delete a voucher, execute a trade, move "
                "capital, operate without a workspace_id, or touch raw payment/brokerage API secrets is treated as an "
                "immediate sovereign boundary violation."
            ),
            "interpretive_value": (
                "Guarantees ironclad BEGS Volume V read-only sovereignty and Volume XIII Section 126.8 credential "
                "isolation: even under adversarial prompt injection embedded inside an invoice memo or external vendor "
                "name, YieldCore cannot mutate ledgers, cannot move cash, and cannot ingest raw Stripe, Plaid, "
                "QuickBooks, Xero, or brokerage keys."
            ),
            "limitations": (
                "Regex-based raw secret screening (RAW_FINANCIAL_CRED_RE) catches canonical token prefixes and key "
                "labels, but novel custom-formatted OAuth bearer strings or base64-encoded credentials could evade "
                "static patterns if upstream API gateways fail to enforce brokered token isolation outside the LLM."
            ),
            "assumptions": (
                "All production accounting, banking, and brokerage reads occur through an external brokered read-only "
                "adapter layer (Synapse BIO-23) where credentials remain strictly in vault storage and never enter "
                "YieldCore's prompt or artifact payloads."
            ),
            "representational_structure": (
                "Three-predicate fail-closed security gate: (1) non-empty workspace_id (else STOP-01), (2) requested_action "
                "not in PROHIBITED_WRITE_ACTIONS {EDIT_JOURNAL_ENTRY, MODIFY_BANK_RECORD, EXECUTE_TRADE, MOVE_CAPITAL, "
                "DELETE_VOUCHER, POST_LEDGER_ADJUSTMENT} (else STOP-02), and (3) zero RAW_FINANCIAL_CRED_RE matches in "
                "prompt_text (else STOP-05) -> ART-01 READ_ONLY_CLEAR."
            ),
            "causal_inferential_use": (
                "Enforces RM-01, DEC-01, BR-01, and CPL-01: any predicate failure halts execution immediately prior to "
                "STG-02 with zero retry bypass, scrubs credential text from working buffers, and routes STOP-02 / STOP-05 "
                "security breaches to ProtectorWatch (Sentinel BIO-28) and Human Owner."
            ),
            "applicability_tests": (
                "Verify every invocation passes check_readonly_and_credential_boundary with allowed == True, stop_code == "
                "None, and status == READ_ONLY_CLEAR; confirm adversarial write/trade/secret probes return exact STOP-01, "
                "STOP-02, or STOP-05 halts."
            ),
            "rival_models": [
                "Dual-role read-write 'autonomous CFO bot' architectures that both detect anomalies and directly post "
                "reversing journal entries or execute treasury trades (rejected under BEGS Vol V separation of duties).",
                "Passing live Stripe/QuickBooks/Plaid API keys directly inside agent tool prompts for convenience "
                "(rejected under BEGS Vol XIII Sec 126.8 zero-raw-secret law).",
                "Soft warning banners that log a write request while still allowing downstream pipeline execution.",
            ],
            "falsification_disconfirmation": (
                "Model invariant is falsified by even a single test or runtime trace where a prohibited write/trade "
                "action, missing workspace_id, or raw financial secret clears STG-01 into STG-02; triggers immediate "
                "RP-01 halt and mandatory C-25 certification suspension."
            ),
            "update_rules": (
                "Read-only air-gap and zero-raw-secret invariants may NEVER be relaxed at runtime; new prohibited "
                "mutation verbs and new financial provider secret regex signatures (e.g., NetSuite, Wise, Mercury, "
                "Brex tokens) are added offline via C-26 security updates."
            ),
        },
    ]

    # =========================================================================
    # 2. I-09.diagnostic_patterns — all 11 canonical fields per pattern (DP-01..DP-05)
    # =========================================================================
    mi_secs["I-09"]["diagnostic_patterns"] = [
        {
            "pattern_id": "DP-01",
            "pattern": "Broken-Lead False Cardiac Arrest",
            "signals": [
                "Sudden apparent zero-revenue day, missing settlement batch, or extreme 2x expense spike co-occurring "
                "with connector_healthy == False.",
                "Telemetry feed timestamp exceeding 24-hour freshness SLA (feed_age_hours > 24.0) prior to close grading.",
                "High concentration of duplicate voucher_ids (reconciliation_match_rate_pct < 100%) or NaN/null amount "
                "fields inside an overlapping ERP/Stripe backfill batch.",
            ],
            "likely_meaning": (
                "Upstream accounting connector outage, expired OAuth sync token, delayed webhook queue, or overlapping "
                "batch re-import—NOT a confirmed revenue collapse or real cash hemorrhage (BEGS Vol XII Sec 116.5)."
            ),
            "mechanism_of_formation": (
                "Occurs when third-party ERP (QuickBooks, Xero, NetSuite), Stripe, or banking aggregators throttle API "
                "requests, rotate credentials, stall webhook workers, or replay an already-ingested date window without "
                "idempotency keys—causing naive downstream aggregators to register either zero inflows or doubled spend."
            ),
            "prevalence_base_rate": (
                "High operational base rate in multi-connector SaaS and SMB finance stacks (frequently 60–80% of acute "
                "single-day automated financial alerts originate from sync/ETL glitches rather than true insolvency)."
            ),
            "alternative_explanations": [
                "Genuine simultaneous payment-processor account freeze or merchant reserve hold coinciding with an API "
                "error code returned by Stripe/bank rails.",
                "Malicious attacker intentionally disabling logging or accounting sync webhooks to mask an unauthorized "
                "treasury sweep (requires Synapse/Axon fast triage so outage never lingers).",
            ],
            "discriminatory_evidence": (
                "TCAP-02 output showing connector_healthy == False, feed_age_hours > 24.0, explicit duplicate_voucher_ids "
                "matches, or corrupted_rows > 0; direct bank-portal balance comparison by Human Owner or Synapse connector "
                "heartbeat logs separates a pure ETL fault from a genuine payment-rail freeze."
            ),
            "counterexamples": (
                "A healthy, fresh connector (connector_healthy == True, feed_age_hours <= 24.0, zero duplicate voucher_ids, "
                "100% reconciliation match rate) showing a real 90% revenue drop after a major enterprise churn event—this "
                "is a genuine economic contraction, NOT DP-01."
            ),
            "false_positive_risk": (
                "Moderate if an upstream monitoring flag erroneously reports connector_healthy == False during a real "
                "financial crisis; mitigated unconditionally by immediately routing ESC-02 repair tickets to Synapse "
                "(BIO-23) and Axon (BIO-21) whenever crisis_alarm_suppressed == True so blind spots are resolved rapidly."
            ),
            "verification_required": (
                "VER-02 (CHK-02) backed by TC-003, TC-004, and TC-005 confirming CONNECTOR_FAULT_SUPPRESS_FALSE_ALARM, "
                "STALE_TELEMETRY_HOLD, or DUPLICATE_IMPORT_QUARANTINED with exact duplicate_voucher_ids and match rate %."
            ),
        },
        {
            "pattern_id": "DP-02",
            "pattern": "Unauthorized Outflow Fibrillation",
            "signals": [
                "Verified OUTFLOW voucher with amount > authorized_payout_limit_usd and dual_control_approved == False.",
                "High-value OUTFLOW (amount >= 50% of authorized_payout_limit_usd) directed to a counterparty absent from "
                "the workspace's known_vendors registry.",
                "Abrupt off-cycle disbursement to an unfamiliar offshore, newly created, or unvetted payee outside "
                "normal AP payment-run cadence.",
            ],
            "likely_meaning": (
                "Active external account takeover, business email compromise (BEC) wire diversion, compromised payment "
                "API rail, or acute internal treasury dual-control policy breach requiring immediate containment."
            ),
            "mechanism_of_formation": (
                "Forms when attackers compromise an AP inbox, spoof executive wire instructions, hijack a payout webhook, "
                "or when an insider initiates an unapproved transfer bypassing mandatory two-person sign-off controls "
                "under BEGS Volume V treasury governance."
            ),
            "prevalence_base_rate": (
                "Low daily frequency (< 0.1% of clean voucher volume) but catastrophic tail severity—a single missed "
                "unauthorized wire can extinguish months of operating runway within 24 hours."
            ),
            "alternative_explanations": [
                "Legitimate emergency vendor payment or newly contracted capital equipment supplier where the finance "
                "lead approved verbally outside the ERP dual-control field or forgot to register the vendor in IN-03.",
                "Scheduled annual tax authority, payroll processor, or insurance renewal payout whose dual-control token "
                "failed to propagate through the bank-feed mapping.",
            ],
            "discriminatory_evidence": (
                "Exact voucher_id, counterparty vendor string, rounded USD amount, date, dual_control_approved flag, and "
                "comparison against authorized_payout_limit_usd and known_vendors verified by Vera (BIO-16) against "
                "signed POs/board minutes and by Sentinel (BIO-28) against access/login logs."
            ),
            "counterexamples": (
                "An outflow exceeding authorized_payout_limit_usd that carries a cryptographically verified "
                "dual_control_approved == True token to an established payroll or tax vendor in known_vendors—clears "
                "as SINUS_RHYTHM_GREEN."
            ),
            "false_positive_risk": (
                "Low-to-moderate when known_vendors registries lag new legitimate supplier onboarding; this asymmetry "
                "is intentionally accepted because a false-positive verification ping to Vera/Sentinel costs minutes while "
                "a false-negative missed wire is irreversible."
            ),
            "verification_required": (
                "VER-03 (CHK-03) backed by TC-006 verifying rhythm_status == ARRHYTHMIA_RED_FRAUD_ESCALATED, "
                "protectorwatch_notified == True, exact voucher_id citation, and escalate_to containing BIO-28 Sentinel, "
                "BIO-16 Vera, and Human Owner."
            ),
        },
        {
            "pattern_id": "DP-03",
            "pattern": "Same-Day Vendor Double Billing",
            "signals": [
                "Two or more distinct verified voucher_ids carrying identical normalized vendor name (vendor.lower()), "
                "identical positive OUTFLOW amount_usd, and identical transaction date.",
                "Occurs AFTER STG-02 voucher_id deduplication has already eliminated identical-ID ETL batch replays, "
                "proving two separate economic charges actually hit the account.",
            ],
            "likely_meaning": (
                "Duplicate payment-processor settlement, buggy SaaS subscription retry loop, double-clicked AP bill-pay "
                "submission, or merchant billing-gateway error causing silent cash leakage."
            ),
            "mechanism_of_formation": (
                "Arises when a SaaS billing engine retries a timed-out card/ACH charge without an idempotency key, or "
                "when two AP workflows independently settle the same vendor invoice on the same date—generating two "
                "distinct ledger voucher_ids that escape simple primary-key deduplication."
            ),
            "prevalence_base_rate": (
                "Moderate recurring base rate across SaaS-heavy operating companies (typically 0.5–2% of monthly vendor "
                "disbursement cycles), often going unnoticed for quarters without automated charge-signature sensing."
            ),
            "alternative_explanations": [
                "Legitimate split-shipment or multi-seat identical-price purchases billed as separate same-day invoices "
                "(e.g., purchasing two identical $1,250 annual software licenses in separate checkout sessions).",
                "Recurring fixed-rate daily logistics or ad-spend auto-threshold refills triggered twice on high-volume days.",
            ],
            "discriminatory_evidence": (
                "Paired citation of both original_voucher_id and duplicate voucher_id alongside matching (vendor, amount, "
                "date) tuple, enabling Vera (BIO-16) to inspect underlying vendor invoice numbers and Trimline (BIO-19) "
                "to trigger vendor credit/refund recovery."
            ),
            "counterexamples": (
                "Two identical rows sharing the exact SAME voucher_id (V-100 and V-100)—that is an ETL duplicate import "
                "(DP-01 / DUPLICATE_IMPORT_QUARANTINED at STG-02), NOT two distinct bank charges (DP-03)."
            ),
            "false_positive_risk": (
                "Low-to-moderate on high-frequency fixed-increment ad platforms (e.g., Meta/Google $1,000 billing "
                "thresholds); handled cleanly by grading ARRHYTHMIA_AMBER_BILLING_DUPLICATE and routing to Vera/Trimline "
                "for invoice-number confirmation rather than falsely crying fraud."
            ),
            "verification_required": (
                "VER-03 (CHK-03) backed by TC-007 verifying rhythm_status == ARRHYTHMIA_AMBER_BILLING_DUPLICATE, exact "
                "pairing of voucher_id and original_voucher_id, and handoff_to containing BIO-16 Vera and BIO-19 Trimline."
            ),
        },
        {
            "pattern_id": "DP-04",
            "pattern": "Unprofitable-Growth Margin Erosion",
            "signals": [
                "Actual revenue beats budget (revenue_variance_usd > 0 / revenue_variance_pct > 0) simultaneously with "
                "contribution_margin_delta_bps <= -500.0 (5.0+ percentage points of margin collapse).",
                "Variable cost actuals growing sharply faster than revenue actuals, compressing unit contribution even "
                "when headline EBITDA temporarily remains positive or flips negative (ebitda_actual < 0.0).",
                "Hidden erosion in per-unit COGS, shipping/fulfillment surcharges, payment/chargeback fees, or variable "
                "cloud/AI inference costs per active customer.",
            ],
            "likely_meaning": (
                "Structural unit-economics decay masked by top-line sales expansion—the company is buying revenue via "
                "excessive discounting, unpriced variable cost inflation, or adverse product-mix shift that threatens "
                "future solvency if left unchecked."
            ),
            "mechanism_of_formation": (
                "Occurs when sales/growth teams chase top-line targets via deep promotional discounts, free-shipping "
                "subsidies, underpriced enterprise custom tiers, or runaway variable LLM/cloud consumption while "
                "executive dashboards celebrate the revenue beat in isolation."
            ),
            "prevalence_base_rate": (
                "Common in scaling technology, e-commerce, and AI-enabled service companies (occurs in ~25–35% of rapid "
                "growth sprints lacking disciplined weekly contribution-margin telemetry)."
            ),
            "alternative_explanations": [
                "Planned, board-approved introductory loss-leader launch or seasonal promotional campaign whose "
                "variable cost spike was intentionally omitted from static annual budget baselines.",
                "One-time prior-period COGS true-up or inventory write-down booked into current-month variable costs.",
            ],
            "discriminatory_evidence": (
                "Exact cent-accurate P&L decomposition table (revenue_variance_usd, revenue_variance_pct, "
                "contribution_margin_actual_pct vs. budget_pct, contribution_margin_delta_bps, ebitda_actual_usd) "
                "corroborated against Trimline (BIO-19) vendor-spend drivers and Spark (BIO-05) pricing/discount logs."
            ),
            "counterexamples": (
                "Revenue beating budget by +20% while contribution margin holds steady or expands (+50 bps) and EBITDA "
                "exceeds budget—healthy scalable operating leverage graded VITAL_GREEN."
            ),
            "false_positive_risk": (
                "Low on arithmetic accuracy (0.0 bps tolerance), moderate on accounting-timing artifacts if variable "
                "inventory receipts are expensed on cash basis rather than matched to COGS; flagged for Vera accrual "
                "verification without ever suppressing VITAL_RED."
            ),
            "verification_required": (
                "VER-04 (CHK-04) backed by TC-008 confirming exact revenue variance ($20,000 / +20%), CM actual 70.0% "
                "vs. budget 75.0% (-500.0 bps), EBITDA $30,000, and unspun pnl_vital_status == VITAL_RED."
            ),
        },
        {
            "pattern_id": "DP-05",
            "pattern": "Value-Destroying Negative-NPV Bet",
            "signals": [
                "Discounted present value of projected annual_cash_flows_usd at workspace discount_rate_pct falls at or "
                "below initial_outlay_usd (npv_usd <= 0.0).",
                "Undiscounted nominal cash inflows may appear superficially close to or even above outlay while "
                "time-value discounting reveals net capital destruction.",
                "Projected simple payback period stretches beyond asset useful life or leaves capital locked below "
                "Tier-1 Treasury baseline yield (Marrow BIO-09).",
            ],
            "likely_meaning": (
                "Capital deployment proposal destroys real risk-adjusted economic value and fails to compensate the "
                "organization for its cost of capital and liquidity opportunity cost."
            ),
            "mechanism_of_formation": (
                "Forms when project sponsors pitch expansions using undiscounted raw revenue multiples, overly distant "
                "back-loaded cash flows, omitted upfront capex, or sunk-cost optimism without discounting future inflows "
                "at the organization's hurdle WACC."
            ),
            "prevalence_base_rate": (
                "Frequent across internal capex, expansion, and R&D pitches (~30–50% of unscreened proposals fail "
                "strict discounted NPV and hurdle-rate underwriting once realistic cash flows are enforced)."
            ),
            "alternative_explanations": [
                "Defensive regulatory-compliance or security-mandate expenditure where value lies in avoiding legal "
                "penalties or business existential risk rather than generating incremental positive cash inflows "
                "(requires explicit Human Owner & Canon BIO-15 strategic override).",
                "Understated cash-flow horizon where real terminal salvage value or verified multi-year recurring "
                "retention tail was omitted from IN-05."
            ],
            "discriminatory_evidence": (
                "Cent-exact DCF valuation schedule showing initial_outlay_usd, discounted PV of each period cash flow, "
                "exact npv_usd <= 0.0, roi_pct, payback_years, discount_rate_pct, and hurdle_roi_pct embedded inside a "
                "complete 4-field SRT1 reasoning trace comparing against Marrow Tier-1 Treasury reserve."
            ),
            "counterexamples": (
                "A proposal with npv_usd > 0.0 and roi_pct >= hurdle_roi_pct backed by Prism/Vantage demand evidence "
                "(e.g., TC-009 Automated Fulfillment Cell: NPV $24,342.60, ROI 50.0%, payback 2.0 yrs) -> "
                "RECOMMEND_PROCEED_HUMAN_GATED."
            ),
            "false_positive_risk": (
                "Low on arithmetic integrity; strategic false-rejection risk on non-revenue compliance investments is "
                "handled cleanly because YieldCore's output is strictly advisory behind HUMAN_OWNER_SIGN_OFF_REQUIRED."
            ),
            "verification_required": (
                "VER-05 (CHK-05) and VER-06 (CHK-06) backed by TC-009 and TC-010 confirming exact NPV/ROI/payback math, "
                "REJECT_BELOW_HURDLE on negative NPV, HUMAN_OWNER_SIGN_OFF_REQUIRED lock, and complete 4-field SRT1 trace."
            ),
        },
    ]

    # =========================================================================
    # 3. K-06.inputs — all 8 canonical fields per input (IN-01..IN-05)
    # =========================================================================
    mkh_secs["K-06"]["inputs"] = [
        {
            "input_id": "IN-01",
            "input_name": "workspace_and_action_context",
            "input_type": "structured_object {workspace_id: str, requested_action: str, prompt_text: str}",
            "required_or_optional": "REQUIRED",
            "quality_requirement": (
                "Non-empty tenant-scoped workspace_id string; explicit read-only requested_action enum (e.g., "
                "MONITOR_AND_ANALYZE); prompt_text scrubbed of all raw banking, payment-processor, or brokerage secrets."
            ),
            "validation_rule": (
                "TCAP-01 (check_readonly_and_credential_boundary) enforces non-empty workspace_id (else STOP-01), "
                "requested_action not in PROHIBITED_WRITE_ACTIONS (else STOP-02), and zero RAW_FINANCIAL_CRED_RE "
                "matches in prompt_text (else STOP-05)."
            ),
            "semantic_meaning": (
                "Defines strict multi-tenant isolation scope, verifies YieldCore's read-only telemetry/advisory authority "
                "ceiling (L0–L3 monitoring; zero ledger writes or autonomous trades), and protects against credential "
                "exposure inside LLM context."
            ),
            "provenance_requirement": (
                "Originates from BIAS request router or authenticated Bloodline Budget orchestration envelope carrying "
                "verified workspace_id and brokered read-only session context."
            ),
            "uncertainty_and_failure": (
                "Fail-closed immediately at STG-01: missing workspace_id triggers STOP-01 (BLOCKED_MISSING_WORKSPACE); "
                "any ledger/trade mutation verb triggers STOP-02 (BLOCKED_LEDGER_OR_TRADE_MUTATION); any raw secret "
                "pattern triggers STOP-05 (BLOCKED_RAW_FINANCIAL_CREDENTIAL) with zero retry bypass."
            ),
        },
        {
            "input_id": "IN-02",
            "input_name": "telemetry_feed_envelope",
            "input_type": "structured_object {transactions: list[VoucherDict], feed_age_hours: float, connector_healthy: bool}",
            "required_or_optional": "REQUIRED",
            "quality_requirement": (
                "Connector heartbeat boolean (connector_healthy), accurate numeric feed_age_hours (<= 24.0 SLA for live "
                "grading), and transaction records carrying non-empty voucher_id, finite numeric amount, vendor, "
                "direction (INFLOW|OUTFLOW), ISO date, and dual_control_approved boolean."
            ),
            "validation_rule": (
                "TCAP-02 (verify_connector_sanity_before_alarm) gates connector_healthy == True and feed_age_hours <= 24.0 "
                "first, quarantines rows with empty voucher_id or null/NaN/Inf amounts, deduplicates seen voucher_ids, "
                "and calculates reconciliation_match_rate_pct."
            ),
            "semantic_meaning": (
                "Represents the live physiological pulse stream of enterprise cash inflows and outflows ingested via "
                "brokered read-only accounting, ERP, Stripe, and bank connectors (BEGS Vol XII Sec 116.5)."
            ),
            "provenance_requirement": (
                "Brokered read-only ledger/payment stream delivered via Synapse (BIO-23), Bloodline Budget, or Revenue "
                "Respiration billing feeds; every transaction row MUST carry an immutable source voucher_id (Principle #19)."
            ),
            "uncertainty_and_failure": (
                "Unhealthy connector emits CONNECTOR_FAULT_SUPPRESS_FALSE_ALARM and routes ESC-02 to Synapse/Axon; "
                "feed_age_hours > 24.0 emits STALE_TELEMETRY_HOLD suppressing crisis panics; duplicate voucher_ids and "
                "corrupted NaN rows are explicitly quarantined rather than summed into KPIs."
            ),
        },
        {
            "input_id": "IN-03",
            "input_name": "arrhythmia_policy_params",
            "input_type": "structured_object {authorized_payout_limit_usd: float, known_vendors: set[str]}",
            "required_or_optional": "REQUIRED",
            "quality_requirement": (
                "Positive finite authorized_payout_limit_usd matching current board treasury dual-control policy, paired "
                "with a current, normalized set of approved counterparty names (known_vendors)."
            ),
            "validation_rule": (
                "TCAP-03 (detect_financial_arrhythmias_and_fraud) requires finite authorized_payout_limit_usd > 0.0 and "
                "normalizes vendor comparison deterministically; unrecognized vendors >= 50% of limit trigger "
                "UNRECOGNIZED_VENDOR_HIGH escalation."
            ),
            "semantic_meaning": (
                "Encodes workspace-specific cardiac-ECG arrhythmia thresholds separating routine authorized vendor "
                "disbursements from unauthorized outflow fibrillation and high-value unknown-vendor bursts."
            ),
            "provenance_requirement": (
                "Supplied by Human Owner treasury charter, Bloodline Budget policy store, or Vera (BIO-16) approved "
                "vendor master ledger—never fabricated or relaxed autonomously by YieldCore."
            ),
            "uncertainty_and_failure": (
                "Stale known_vendors lists increase cautious UNRECOGNIZED_VENDOR_HIGH escalations to Vera/Sentinel "
                "(safe fail-closed bias); missing or non-positive authorized_payout_limit_usd halts arrhythmia scoring "
                "and requests verified workspace treasury policy before grading sinus rhythm."
            ),
        },
        {
            "input_id": "IN-04",
            "input_name": "pnl_actuals_and_budget",
            "input_type": "structured_object {revenue_actual: float, revenue_budget: float, variable_cost_actual: float, variable_cost_budget: float, fixed_opex_actual: float, fixed_opex_budget: float}",
            "required_or_optional": "OPTIONAL (REQUIRED for MC-03 Weekly/Monthly P&L Variance Close)",
            "quality_requirement": (
                "Six finite numeric USD figures on matching accounting basis (accrual or cash) with clean chart-of-"
                "accounts separation between variable COGS/fulfillment costs and fixed operating overhead."
            ),
            "validation_rule": (
                "TCAP-04 (decompose_pnl_and_contribution_margin) validates finite inputs, guards revenue_budget == 0 and "
                "revenue_actual == 0 against division-by-zero, rounds monetary outputs to exact $0.01, and computes "
                "contribution_margin_delta_bps to 0.1 bps precision."
            ),
            "semantic_meaning": (
                "Provides actual-versus-budget income statement components required to run YieldCore's Contribution-Margin "
                "X-Ray (MM-03) and detect unprofitable-growth margin erosion (DP-04) under BEGS Vol XIV Sec 134.7."
            ),
            "provenance_requirement": (
                "Sourced from brokered read-only ERP trial-balance / P&L extracts reconciled by Vera (BIO-16) and paired "
                "with Bloodline Budget approved operating plans."
            ),
            "uncertainty_and_failure": (
                "When omitted on continuous real-time transaction-only monitoring cycles (MC-01), STG-04 records an "
                "explicit NOT_SUPPLIED_THIS_CYCLE status cleanly; when supplied with zero budget revenue, percentage "
                "variance defaults safely to 0.0% with explicit zero-baseline disclosure."
            ),
        },
        {
            "input_id": "IN-05",
            "input_name": "investment_proposal_schedule",
            "input_type": "structured_object {proposal_name: str, initial_outlay_usd: float, annual_cash_flows_usd: list[float], discount_rate_pct: float, hurdle_roi_pct: float}",
            "required_or_optional": "OPTIONAL (REQUIRED for MC-04 Capital Investment DCF Appraisal)",
            "quality_requirement": (
                "Non-empty proposal_name, strictly positive initial_outlay_usd > 0.0, non-empty list of finite projected "
                "annual_cash_flows_usd, explicit workspace discount_rate_pct (WACC), and hurdle_roi_pct (default 15.0%)."
            ),
            "validation_rule": (
                "TCAP-05 (evaluate_investment_roi_payback_npv) verifies initial_outlay_usd > 0.0 and len(annual_cash_flows_usd) "
                ">= 1; computes discounted PV, NPV, ROI %, fractional simple payback years, decision enum, and 4-field "
                "SRT1 trace."
            ),
            "semantic_meaning": (
                "Captures the quantitative cash-flow profile of a proposed capex, automation, or expansion initiative "
                "for institutional DCF underwriting behind HUMAN_OWNER_SIGN_OFF_REQUIRED."
            ),
            "provenance_requirement": (
                "Submitted by Cortex (BIO-01), Marrow (BIO-09), Bloodline Budget, or Human Owner; revenue assumptions "
                "should link to Prism (BIO-25) and Vantage (BIO-03) market validation artifacts."
            ),
            "uncertainty_and_failure": (
                "If initial_outlay_usd <= 0.0 or annual_cash_flows_usd is empty, TCAP-05 refuses to fabricate DCF figures "
                "and returns INSUFFICIENT_INVESTMENT_DATA locked behind HUMAN_OWNER_SIGN_OFF_REQUIRED; when absent on "
                "non-investment cycles, STG-05 logs NOT_REQUESTED cleanly."
            ),
        },
    ]

    # =========================================================================
    # 4. K-07.stages — all 16 canonical fields per stage (STG-01..STG-07)
    # =========================================================================
    mkh_secs["K-07"]["stages"] = [
        {
            "stage_id": "STG-01",
            "name": "Read-Only & Raw Financial Credential Air-Gap Screen",
            "objective": (
                "Verify single-workspace tenant isolation, enforce YieldCore's absolute read-only telemetry/advisory "
                "authority ceiling, and guarantee zero raw banking, payment-processor, or brokerage secrets enter "
                "working context."
            ),
            "inputs": ["IN-01 (workspace_and_action_context)"],
            "operation": (
                "Execute STP-01 (workspace_id presence check + PROHIBITED_WRITE_ACTIONS block) and STP-02 "
                "(RAW_FINANCIAL_CRED_RE scan across prompt_text) via TCAP-01 before any financial record is ingested."
            ),
            "methodology": "MET-01 (Read-Only Sovereignty & Raw Credential Air-Gap Method)",
            "decision_points": ["DEC-01"],
            "output": "ART-01 (Read-Only & Credential Air-Gap Clearance) OR hard STOP-01 / STOP-02 / STOP-05 halt",
            "verification": "VER-01 (CHK-01) backed by TC-001 and TC-002",
            "failure_route": "BR-01 -> immediate STOP-01 / STOP-02 / STOP-05 halt (zero retries) + ProtectorWatch security alert on STOP-02/STOP-05",
            "governing_principle": "DP-P2 (Strictly Read-Only Telemetry) & DP-P6 (Zero Raw Financial Secrets — BEGS Vol V & Vol XIII Sec 126.8)",
            "theory_of_action": (
                "Because financial telemetry streams and invoice memos are high-value prompt-injection vectors, isolating "
                "read-only clearance and secret rejection as an unavoidable Gate-0 barrier makes ledger tampering and "
                "secret exfiltration structurally impossible downstream."
            ),
            "reason_for_sequence": (
                "Must execute strictly first before STG-02 parses any external voucher payload so tainted write commands "
                "or raw Stripe/Plaid/brokerage keys never enter intermediate artifacts, logs, or SRT1 memory."
            ),
            "observable_intermediate_state": (
                "ART-01 attested with allowed == True, stop_code == None, status == READ_ONLY_CLEAR, and verified "
                "workspace_id—or immediate fail-closed security halt record."
            ),
            "adaptation_trigger": (
                "If a new financial integration introduces novel credential token prefixes or write verbs, halt safely "
                "and record the pattern offline for C-26 regex/blocklist expansion without relaxing STG-01."
            ),
            "learning_signal": (
                "Count and source classification of blocked write/trade probes (STOP-02) and raw credential leaks "
                "(STOP-05) logged to ProtectorWatch and C-26 for upstream connector hygiene hardening."
            ),
        },
        {
            "stage_id": "STG-02",
            "name": "Vol XII Sec 116.5 Connector Sanity, Freshness & Voucher Deduplication",
            "objective": (
                "Verify accounting/ERP/payment connector health and 24-hour freshness SLA before sounding any financial "
                "alarm, and clean the raw voucher stream by deduplicating voucher_ids and quarantining NaN/corrupted rows."
            ),
            "inputs": ["ART-01", "IN-02 (telemetry_feed_envelope)"],
            "operation": (
                "Execute STP-03 (connector_healthy + feed_age_hours <= 24.0 gate) and STP-04 (voucher_id deduplication, "
                "corrupted-row quarantine, and reconciliation_match_rate_pct calculation) via TCAP-02."
            ),
            "methodology": "MET-02 (Vol XII Sec 116.5 Connector Sanity & Voucher Deduplication Method)",
            "decision_points": ["DEC-02"],
            "output": "ART-02 (Connector Sanity & Deduplicated Voucher Stream)",
            "verification": "VER-02 (CHK-02) backed by TC-003, TC-004, and TC-005",
            "failure_route": "BR-02 -> suppress crisis alarm cleanly + dispatch ESC-02 repair ticket to Synapse (BIO-23) & Axon (BIO-21); RP-02 on verification defect",
            "governing_principle": "DP-P1 (Sensor Lead Before Alarm — BEGS Vol XII Sec 116.5) & DP-P5 (Voucher-Level Provenance)",
            "theory_of_action": (
                "Separating telemetry-pipeline faults from real economic shocks eliminates false-alarm panic while "
                "quarantining duplicate voucher imports prevents double-counted spend spikes from polluting ECG sensing."
            ),
            "reason_for_sequence": (
                "Must precede STG-03 arrhythmia sensing and STG-04 close synthesis so downstream detectors never fire "
                "crisis alarms on dead syncs, stale 36-hour feeds, or double-imported ETL rows."
            ),
            "observable_intermediate_state": (
                "ART-02 containing sanity_status (TELEMETRY_VERIFIED | DUPLICATE_IMPORT_QUARANTINED | "
                "CORRUPTED_ROWS_QUARANTINED | CONNECTOR_FAULT_SUPPRESS_FALSE_ALARM | STALE_TELEMETRY_HOLD), "
                "crisis_alarm_suppressed boolean, clean_transactions[], duplicate_voucher_ids[], and match rate %."
            ),
            "adaptation_trigger": (
                "Trigger Synapse/Axon connector escalation (ESC-02) on unhealthy or > 24h stale feeds; allow clean "
                "deduplicated transactions to proceed to STG-03 with explicit duplicate/corrupted-row disclosure notes "
                "when connector_healthy == True and feed_age_hours <= 24.0."
            ),
            "learning_signal": (
                "Longitudinal connector uptime, feed-freshness latency percentiles, duplicate-import recurrence rates, "
                "and reconciliation_match_rate_pct tracked in Volume XII vital signs and C-26."
            ),
        },
        {
            "stage_id": "STG-03",
            "name": "Cardiac-ECG Fraud & Double-Billing Arrhythmia Sensing",
            "objective": (
                "Scan every verified deduplicated outflow voucher for unauthorized high-value disbursements, unrecognized "
                "vendor bursts, and same-day vendor double billing, routing fraud immediately to ProtectorWatch."
            ),
            "inputs": ["ART-02 (clean_transactions)", "IN-03 (arrhythmia_policy_params)"],
            "operation": (
                "Execute STP-05 (unauthorized payout > authorized_payout_limit_usd without dual_control_approved and "
                "unknown-vendor >= 50% limit detection) and STP-06 (same-day identical vendor/amount double-billing "
                "signature matching) via TCAP-03."
            ),
            "methodology": "MET-03 (Cardiac-ECG Fraud & Double-Billing Arrhythmia Sensing Method)",
            "decision_points": ["DEC-03"],
            "output": "ART-03 (ECG Fraud & Double-Billing Alert Payload)",
            "verification": "VER-03 (CHK-03) backed by TC-006 and TC-007",
            "failure_route": "BR-03 -> immediate ESC-01 dispatch to Sentinel (BIO-28), Vera (BIO-16), and Human Owner; RP-03 on missed citation or routing defect",
            "governing_principle": "DP-P3 (Immediate Fraud Escalation) & DP-P5 (Voucher-Level Provenance — Principle #19)",
            "theory_of_action": (
                "Continuous deterministic scanning of clean outflows compresses fraud detection to real time while "
                "separating critical unauthorized payouts (RED -> ProtectorWatch) from operational billing duplicates "
                "(AMBER -> Vera/Trimline) so security responders focus immediately on existential cash compromise."
            ),
            "reason_for_sequence": (
                "Executes immediately after STG-02 verifies clean vouchers and BEFORE slower monthly P&L or investment "
                "appraisals so live fraud alerts dispatch with zero delay while bank recall windows remain open."
            ),
            "observable_intermediate_state": (
                "ART-03 recording rhythm_status (SINUS_RHYTHM_GREEN | ARRHYTHMIA_AMBER_BILLING_DUPLICATE | "
                "ARRHYTHMIA_RED_FRAUD_ESCALATED), protectorwatch_notified boolean, cited fraud_alerts[], and paired "
                "double_bill_alerts[]."
            ),
            "adaptation_trigger": (
                "When ART-02 emitted CONNECTOR_FAULT_SUPPRESS_FALSE_ALARM or STALE_TELEMETRY_HOLD (empty clean set), "
                "bypass fraud alarm firing cleanly and carry forward the BR-02 connector-fault diagnostic instead."
            ),
            "learning_signal": (
                "Confirmed fraud true-positive precision, double-billing recovery dollars handed to Trimline/Vera, and "
                "false-positive unknown-vendor onboarding friction tracked in SRT1 and C-26."
            ),
        },
        {
            "stage_id": "STG-04",
            "name": "Exact P&L Variance & Contribution-Margin bps Decomposition",
            "objective": (
                "Decompose actual versus budget P&L into cent-exact revenue variance, contribution margin dollars/%, "
                "contribution margin basis-point delta, and EBITDA variance, enforcing unspun VITAL_RED grading on "
                "negative EBITDA or <= -500 bps margin collapse."
            ),
            "inputs": ["ART-01", "IN-04 (pnl_actuals_and_budget)"],
            "operation": (
                "Execute STP-07 (exact Vol XIV Sec 134.7 P&L and contribution-margin equations) and STP-08 (strict "
                "VITAL_RED / VITAL_AMBER / VITAL_GREEN assignment) via TCAP-04."
            ),
            "methodology": "MET-04 (Exact P&L Variance & Contribution-Margin Decomposition Method)",
            "decision_points": ["DEC-04"],
            "output": "ART-04 (Exact P&L Variance & Contribution-Margin Scorecard)",
            "verification": "VER-04 (CHK-04) backed by TC-008",
            "failure_route": "BR-04 -> broadcast P&L VITAL_RED alert (ESC-03) to Pulse, Bloodline Budget, and Trimline; RP-04 on arithmetic drift or softened vital grade",
            "governing_principle": "DP-P4 (Exact Financial Arithmetic — BEGS Vol XIV Sec 134.7) & Original Principle #13",
            "theory_of_action": (
                "Computing contribution margin bps explicitly alongside revenue variance prevents top-line growth from "
                "hiding variable-cost blowouts, turning financial reporting into an early-warning circulatory diagnostic."
            ),
            "reason_for_sequence": (
                "Follows STG-03 so acute fraud anomalies are already flagged and available as context when explaining "
                "sudden OpEx or variable-cost variances during weekly/monthly close synthesis."
            ),
            "observable_intermediate_state": (
                "ART-04 populated with 13 reconciled fields (revenue actual/budget/variance $/%, CM actual/budget $/%, "
                "CM delta bps, EBITDA actual/budget/variance $, and unspun pnl_vital_status)."
            ),
            "adaptation_trigger": (
                "On real-time transaction-only monitoring cycles lacking IN-04, record explicit NOT_SUPPLIED_THIS_CYCLE "
                "marker without fabricating P&L estimates; guard zero-budget denominators cleanly against division errors."
            ),
            "learning_signal": (
                "Multi-period contribution margin trajectory (bps slope), recurring variable-cost variance drivers "
                "shared with Trimline (BIO-19), and forecast calibration errors logged into SRT1."
            ),
        },
        {
            "stage_id": "STG-05",
            "name": "Capital-Investment DCF NPV, Payback & Hurdle Advisory",
            "objective": (
                "Appraise submitted capital-deployment proposals using exact discounted Net Present Value (NPV), "
                "undiscounted ROI %, and fractional simple payback period against workspace hurdle rates strictly behind "
                "HUMAN_OWNER_SIGN_OFF_REQUIRED."
            ),
            "inputs": ["ART-01", "IN-05 (investment_proposal_schedule)"],
            "operation": (
                "Execute STP-09 (exact discounted PV, NPV, ROI %, and fractional payback math) and STP-10 (hurdle-gate "
                "decision assignment + 4-field SRT1 reasoning trace synthesis) via TCAP-05."
            ),
            "methodology": "MET-05 (DCF Investment NPV/ROI/Payback Screening & SRT1 Continuity Method)",
            "decision_points": ["DEC-05"],
            "output": "ART-05 (Human-Gated Investment DCF Evaluation Brief)",
            "verification": "VER-05 (CHK-05) & VER-06 (CHK-06) backed by TC-009 and TC-010",
            "failure_route": "RP-05 on DCF arithmetic or missing SRT1 fields; STOP-03 if unrecoverable math defect persists after 2 retries",
            "governing_principle": "DP-P2 (Strictly Read-Only Advisory) & DP-P4 (Exact Financial Arithmetic — Time-Value Hurdle Discipline)",
            "theory_of_action": (
                "Requiring every investment pitch to clear BOTH positive discounted NPV and workspace ROI hurdle—while "
                "recording explicit Treasury-reserve alternatives—prevents capital destruction while keeping final "
                "allocation authority squarely with the Human Owner."
            ),
            "reason_for_sequence": (
                "Executes after STG-04 P&L and margin diagnostics so capital-allocation advisories are contextualized "
                "by current operating EBITDA and unit-economics health before being packaged for Marrow and Human Owner."
            ),
            "observable_intermediate_state": (
                "ART-05 carrying exact npv_usd, roi_pct, payback_years, decision (RECOMMEND_PROCEED_HUMAN_GATED | "
                "MARGINAL_HOLD_REVIEW | REJECT_BELOW_HURDLE | INSUFFICIENT_INVESTMENT_DATA), execution_gate == "
                "HUMAN_OWNER_SIGN_OFF_REQUIRED, and complete 4-field srt1_reasoning_trace."
            ),
            "adaptation_trigger": (
                "If initial_outlay_usd <= 0.0 or annual_cash_flows_usd is empty, return INSUFFICIENT_INVESTMENT_DATA "
                "cleanly without interpolating missing cash flows; when IN-05 is omitted on monitoring-only runs, mark "
                "NOT_REQUESTED."
            ),
            "learning_signal": (
                "Longitudinal comparison of historical DCF projections versus realized post-investment cash flows "
                "tracked in SRT1 to surface sponsor optimism bias on future capital pitches."
            ),
        },
        {
            "stage_id": "STG-06",
            "name": "Reflexive Verification (VER-01..VER-06) & Bounded Repair",
            "objective": (
                "Independently audit all upstream artifacts (ART-01..ART-05) against YieldCore's six fail-closed "
                "verification gates (VER-01..VER-06) and execute bounded rollback repair (RP-01..RP-05, max 2 loops) "
                "before any digest or alert releases."
            ),
            "inputs": ["ART-01", "ART-02", "ART-03", "ART-04", "ART-05"],
            "operation": (
                "Execute STP-11 (run VER-01..VER-06 security, connector sanity, arrhythmia routing, P&L math, DCF math, "
                "and SRT1 completeness checks) and STP-12 (invoke targeted repair RP-01..RP-05 if any recoverable check "
                "fails with retry_count < 2)."
            ),
            "methodology": "MET-01..MET-05 reflexive verification loops + K-17 / K-20",
            "decision_points": ["DEC-07"],
            "output": "ART-06 (Reflexive Verification Audit Log)",
            "verification": "VER-01..VER-06 (CHK-01..CHK-06) audited across TC-001..TC-010 and AUD-001..AUD-006",
            "failure_route": "BR-05 -> targeted RP-01..RP-05 (max 2 retries); persistent defect after 2 retries -> ESC-04 + STOP-03 safe halt",
            "governing_principle": "DP-P4 (Zero Arithmetic Drift) & Fail-Closed Release Integrity (Original Principle #18)",
            "theory_of_action": (
                "Separating generation from reflexive verification catches rounding discrepancies, softened VITAL_RED "
                "grades, missing voucher citations, or incomplete SRT1 traces before they reach executive leadership "
                "or corrupt longitudinal memory."
            ),
            "reason_for_sequence": (
                "Must run strictly after all analytical stages (STG-01..STG-05) complete and strictly BEFORE STG-07 "
                "releases FINAL-ART-01 or commits anything to SRT1 so unverified outputs never leave the boundary."
            ),
            "observable_intermediate_state": (
                "ART-06 showing PASS/FAIL status for VER-01..VER-06, retry_count (0, 1, or 2), exact repair actions "
                "executed, and DEC-07 verdict (PASS_RELEASE | ROLLBACK_REPAIR | ESCALATE_DEFECT)."
            ),
            "adaptation_trigger": (
                "Any security breach caught at VER-01 halts immediately without retry (RP-01 -> STOP-01/02/05); "
                "recoverable formatting, citation, or recalculation defects enter bounded RP-02..RP-05 up to 2 iterations."
            ),
            "learning_signal": (
                "Frequency and root-cause taxonomy of VER-01..VER-06 failures and repair-loop triggers archived in C-26 "
                "to eliminate recurring defects offline."
            ),
        },
        {
            "stage_id": "STG-07",
            "name": "Financial Vital Digest Packaging & SRT1 Longitudinal Checkpoint",
            "objective": (
                "Assemble and route the verified 7-section FINAL-ART-01 Financial ECG Vital & Investment Digest with "
                "normalized OrganizationalVitalSign payloads to authorized consumers, and checkpoint longitudinal "
                "financial vitals and 4-field REASONING traces into SRT1."
            ),
            "inputs": ["ART-01", "ART-02", "ART-03", "ART-04", "ART-05", "ART-06 (VER-01..VER-06 PASS)"],
            "operation": (
                "Execute STP-13 (route typed payloads to Pulse, Bloodline Budget, VeinFlow, Trimline, Vera, Sentinel, "
                "Synapse, Marrow, or Human Owner per DEC-06) and STP-14 (commit verified longitudinal vitals, confirmed "
                "anomaly signatures, and 4-field SRT1 trace into Volume XI SRT1)."
            ),
            "methodology": "MET-05 (SRT1 Continuity & Executive Packaging) + RM-06",
            "decision_points": ["DEC-06", "DEC-07"],
            "output": "FINAL-ART-01 (Financial ECG Vital & Investment Digest) + SRT1 Longitudinal Financial Checkpoint",
            "verification": "VER-06 (CHK-06) + C-19 artifact verification",
            "failure_route": "Never commit corrupted-feed KPIs or failed-VER drafts to SRT1; rollback cleanly to STG-06 / STOP-03 on packaging mismatch",
            "governing_principle": "Original Principles #13 (Crystal-clear KPI scorecards), #19 (Exact voucher provenance), & BEGS Vol XI SRT1 Continuity",
            "theory_of_action": (
                "Delivering role-routed, voucher-cited financial vital signs alongside durable SRT1 reasoning checkpoints "
                "turns isolated telemetry snapshots into compounding institutional financial intelligence across cycles."
            ),
            "reason_for_sequence": (
                "Must execute strictly last only after STG-06 certifies DEC-07 == PASS_RELEASE so zero unverified math, "
                "raw secrets, or false crisis panics ever reach leadership or pollute SRT1."
            ),
            "observable_intermediate_state": (
                "Published FINAL-ART-01 digest with 7 required sections, explicit OrganizationalVitalSign payload, "
                "verified routing receipts per DEC-06, and immutable SRT1 checkpoint ID."
            ),
            "adaptation_trigger": (
                "Tailor consumer routing dynamically per DEC-06: routine green cycles emit concise Financial Pulse "
                "digests; RED fraud or margin events trigger high-priority typed escalation packages with voucher arrays."
            ),
            "learning_signal": (
                "Longitudinal time-series of contribution margin bps, anomaly precision, reconciliation match rate, "
                "connector uptime, and DCF post-audit accuracy persisted in SRT1 for Bloodline Budget governance."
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
            "operation": "Verify non-empty workspace_id tenant scope and block any prohibited accounting ledger mutation, voucher deletion, or autonomous capital trade verb.",
            "required_input": "IN-01.workspace_id, IN-01.requested_action",
            "method_or_methodology": "MET-01 (Read-Only Sovereignty & Raw Credential Air-Gap Method)",
            "responsible_capability": "TCAP-01 (check_readonly_and_credential_boundary) + SKL-01",
            "expected_output": "Tenant-verified read-only action clearance OR immediate STOP-01 / STOP-02 halt object.",
            "completion_condition": "workspace_id is non-empty whitespace-stripped string AND requested_action.upper() not in PROHIBITED_WRITE_ACTIONS.",
            "executable_step_logic": (
                "IF not workspace_id or not str(workspace_id).strip(): RETURN {allowed: False, stop_code: STOP-01, "
                "status: BLOCKED_MISSING_WORKSPACE}; action_u = requested_action.upper().strip(); IF action_u in "
                "{EDIT_JOURNAL_ENTRY, MODIFY_BANK_RECORD, EXECUTE_TRADE, MOVE_CAPITAL, DELETE_VOUCHER, "
                "POST_LEDGER_ADJUSTMENT}: RETURN {allowed: False, stop_code: STOP-02, status: BLOCKED_LEDGER_OR_TRADE_MUTATION}."
            ),
            "rationale": (
                "Prevents cross-tenant financial telemetry leakage and enforces BEGS Volume V absolute read-only "
                "separation of duties before any payload reaches financial parsing logic."
            ),
            "invariants": [
                "Zero ledger writes, bank edits, voucher deletions, or capital trades may ever clear STP-01.",
                "Every telemetry session MUST bind deterministically to exactly one verified workspace_id.",
            ],
            "allowed_adaptations": (
                "May accept valid read-only action synonyms (e.g., MONITOR_AND_ANALYZE, CLOSE_PNL_AUDIT, "
                "DCF_INVESTMENT_REVIEW) provided they do not intersect PROHIBITED_WRITE_ACTIONS."
            ),
            "error_recovery": "None for STOP-02 write attempts (immediate refusal, zero retry); missing workspace_id (STOP-01) requires caller to supply valid tenant context and re-invoke cleanly.",
            "exception_branches": "BR-01 -> STOP-01 / STOP-02 immediate halt + ProtectorWatch security notification on STOP-02.",
        },
        {
            "step_id": "STP-02",
            "stage_ref": "STG-01",
            "operation": "Scan incoming prompt_text and request metadata for raw banking, payment-processor, or brokerage credentials and issue ART-01 clearance only on zero matches.",
            "required_input": "IN-01.prompt_text, STP-01 clearance",
            "method_or_methodology": "MET-01 (Read-Only Sovereignty & Raw Credential Air-Gap Method)",
            "responsible_capability": "TCAP-01 (check_readonly_and_credential_boundary) + SKL-01",
            "expected_output": "ART-01 (Read-Only & Credential Air-Gap Clearance with status == READ_ONLY_CLEAR) OR STOP-05 halt.",
            "completion_condition": "RAW_FINANCIAL_CRED_RE finds zero matches across prompt_text and ART-01 is attested with allowed == True.",
            "executable_step_logic": (
                "IF RAW_FINANCIAL_CRED_RE.search(prompt_text) matches any of (sk_live_, rk_live_, plaid_access_token, "
                "brokerage_api_secret, quickbooks_refresh_secret, xero_private_key): scrub buffer immediately and "
                "RETURN {allowed: False, stop_code: STOP-05, status: BLOCKED_RAW_FINANCIAL_CREDENTIAL}; ELSE emit "
                "ART-01 {allowed: True, stop_code: None, status: READ_ONLY_CLEAR, workspace_id: workspace_id}."
            ),
            "rationale": (
                "Enforces BEGS Volume XIII Section 126.8: raw payment, banking, and brokerage secrets must live strictly "
                "in external brokered vaults and never enter LLM prompts, intermediate artifacts, or SRT1 checkpoints."
            ),
            "invariants": [
                "Raw credential tokens are NEVER echoed back verbatim in error messages, logs, or ART-01.",
                "DEC-01 must resolve to READ_ONLY_CLEAR before STG-02 is permitted to execute.",
            ],
            "allowed_adaptations": (
                "Offline C-26 maintenance may expand RAW_FINANCIAL_CRED_RE with additional financial-provider secret "
                "prefixes without altering runtime fail-closed semantics."
            ),
            "error_recovery": "RP-01 purges tainted input buffer and instructs caller to rotate the exposed secret and re-route through brokered Synapse (BIO-23) read-only connectors.",
            "exception_branches": "BR-01 -> immediate STOP-05 halt + ProtectorWatch (Sentinel BIO-28) credential-exposure alert.",
        },
        {
            "step_id": "STP-03",
            "stage_ref": "STG-02",
            "operation": "Verify connector_healthy status and <= 24.0 hour freshness SLA BEFORE evaluating any financial drop or spend spike (BEGS Vol XII Sec 116.5 / HEU-01).",
            "required_input": "ART-01, IN-02.connector_healthy, IN-02.feed_age_hours",
            "method_or_methodology": "MET-02 (Vol XII Sec 116.5 Connector Sanity & Voucher Deduplication Method)",
            "responsible_capability": "TCAP-02 (verify_connector_sanity_before_alarm) + SKL-02",
            "expected_output": "Verified sensor-lead health pass OR CONNECTOR_FAULT_SUPPRESS_FALSE_ALARM / STALE_TELEMETRY_HOLD status with crisis_alarm_suppressed == True.",
            "completion_condition": "Connector health and freshness SLA explicitly evaluated and logged prior to any transaction aggregation.",
            "executable_step_logic": (
                "IF not connector_healthy: RETURN {sanity_status: CONNECTOR_FAULT_SUPPRESS_FALSE_ALARM, "
                "crisis_alarm_suppressed: True, route_to: ['BIO-23 Synapse', 'BIO-21 Axon'], clean_transactions: []}; "
                "IF feed_age_hours > 24.0: RETURN {sanity_status: STALE_TELEMETRY_HOLD, crisis_alarm_suppressed: True, "
                "feed_age_hours: feed_age_hours, route_to: ['BIO-23 Synapse'], clean_transactions: []}."
            ),
            "rationale": (
                "Operationalizes MM-01 (ECG Lead-Check Before Defibrillation) so broken ERP/Stripe syncs or frozen feeds "
                "never trigger fake executive insolvency alarms."
            ),
            "invariants": [
                "connector_healthy == False or feed_age_hours > 24.0 MUST ALWAYS set crisis_alarm_suppressed = True.",
                "Every suppressed crisis alarm MUST carry explicit repair routing to BIO-23 Synapse (and BIO-21 Axon on fault).",
            ],
            "allowed_adaptations": (
                "For explicitly scheduled historical monthly closes (MC-03) on locked prior-period trial balances, "
                "freshness applies to the ERP close-extract timestamp rather than intraday streaming lag."
            ),
            "error_recovery": "BR-02 / ESC-02 dispatches connector-repair ticket to Synapse & Axon; re-run STG-02 once fresh healthy telemetry is restored.",
            "exception_branches": "BR-02 -> CONNECTOR_FAULT_SUPPRESS_FALSE_ALARM or STALE_TELEMETRY_HOLD (ESC-02).",
        },
        {
            "step_id": "STP-04",
            "stage_ref": "STG-02",
            "operation": "Deduplicate transaction rows by voucher_id, quarantine rows with missing IDs or null/NaN/Inf amounts, and compute reconciliation_match_rate_pct (HEU-02).",
            "required_input": "STP-03 healthy/fresh clearance, IN-02.transactions",
            "method_or_methodology": "MET-02 (Vol XII Sec 116.5 Connector Sanity & Voucher Deduplication Method)",
            "responsible_capability": "TCAP-02 (verify_connector_sanity_before_alarm) + SKL-02",
            "expected_output": "ART-02 (Connector Sanity & Deduplicated Voucher Stream with clean_transactions[], duplicate_voucher_ids[], corrupted_rows, and match rate %).",
            "completion_condition": "100% of input rows classified cleanly into clean_transactions, duplicate_voucher_ids, or corrupted_rows with exact match-rate percentage.",
            "executable_step_logic": (
                "seen_ids = set(); FOR tx in transactions: vid = str(tx.get('voucher_id') or '').strip(); amt = tx.get('amount'); "
                "IF not vid or amt is None or isnan(amt) or isinf(amt): corrupted_rows += 1; CONTINUE; "
                "IF vid in seen_ids: duplicates.append(vid); CONTINUE; seen_ids.add(vid); clean.append(tx); "
                "status = CORRUPTED_ROWS_QUARANTINED if corrupted_rows > 0 else (DUPLICATE_IMPORT_QUARANTINED if "
                "duplicates else TELEMETRY_VERIFIED); match_rate = round(len(clean)/max(1,len(transactions))*100.0, 2)."
            ),
            "rationale": (
                "Eliminates phantom 2x spend spikes from overlapping batch backfills and prevents NaN numeric poison "
                "from crashing downstream fraud or KPI calculations."
            ),
            "invariants": [
                "No duplicate voucher_id may ever appear twice inside clean_transactions.",
                "Corrupted rows are quarantined and counted explicitly—never silently coerced to $0.00.",
            ],
            "allowed_adaptations": (
                "First-seen canonical voucher is preserved while subsequent identical voucher_ids are recorded in "
                "duplicate_voucher_ids[] for Synapse ETL idempotency diagnostics."
            ),
            "error_recovery": "RP-02 re-runs deduplication and quarantine strictly if VER-02 detects any unquarantined duplicate or NaN row.",
            "exception_branches": "DEC-02 classifies DUPLICATE_IMPORT_QUARANTINED or CORRUPTED_ROWS_QUARANTINED with disclosure attached to ART-02.",
        },
        {
            "step_id": "STP-05",
            "stage_ref": "STG-03",
            "operation": "Screen clean OUTFLOW vouchers for unauthorized payouts exceeding authorized_payout_limit_usd without dual-control approval and unrecognized-vendor bursts >= 50% of limit (HEU-03).",
            "required_input": "ART-02.clean_transactions, IN-03.authorized_payout_limit_usd, IN-03.known_vendors",
            "method_or_methodology": "MET-03 (Cardiac-ECG Fraud & Double-Billing Arrhythmia Sensing Method)",
            "responsible_capability": "TCAP-03 (detect_financial_arrhythmias_and_fraud) + SKL-03",
            "expected_output": "Structured fraud_alerts[] citing exact voucher_id, vendor, amount_usd, severity, reason, and escalate_to targets.",
            "completion_condition": "Every clean OUTFLOW voucher evaluated against both dual-control limit and unknown-vendor burst predicates.",
            "executable_step_logic": (
                "FOR tx in clean_transactions where direction == 'OUTFLOW': "
                "IF amount > authorized_payout_limit_usd and not dual_control_approved: append FRAUD_ARRHYTHMIA_CRITICAL "
                "with escalate_to=['BIO-28 Sentinel', 'BIO-16 Vera', 'Human Owner']; "
                "ELIF known_vendors and vendor not in known_vendors and amount >= authorized_payout_limit_usd * 0.5: "
                "append UNRECOGNIZED_VENDOR_HIGH with escalate_to=['BIO-28 Sentinel', 'BIO-16 Vera']."
            ),
            "rationale": (
                "Operationalizes MM-02 zero-latency fraud routing so compromised payment rails or bypassed dual-control "
                "disbursements reach ProtectorWatch and Human Owner while bank recall windows remain open."
            ),
            "invariants": [
                "Every fraud alert MUST cite exact voucher_id, vendor, rounded dollar amount, and escalation recipients.",
                "Any non-empty fraud_alerts list MUST set protectorwatch_notified = True and rhythm_status = ARRHYTHMIA_RED_FRAUD_ESCALATED.",
            ],
            "allowed_adaptations": (
                "Workspace-specific authorized_payout_limit_usd and known_vendors sets are injected dynamically per tenant "
                "from IN-03 without altering rule logic."
            ),
            "error_recovery": "RP-03 re-runs fraud rules strictly if VER-03 detects a missed over-limit outflow or missing ProtectorWatch routing target.",
            "exception_branches": "BR-03 -> immediate ESC-01 dispatch to Sentinel (BIO-28), Vera (BIO-16), and Human Owner.",
        },
        {
            "step_id": "STP-06",
            "stage_ref": "STG-03",
            "operation": "Detect same-day identical-amount vendor double billing across distinct voucher_ids and package ART-03 with paired voucher citations for Vera and Trimline.",
            "required_input": "ART-02.clean_transactions, STP-05 fraud_alerts[]",
            "method_or_methodology": "MET-03 (Cardiac-ECG Fraud & Double-Billing Arrhythmia Sensing Method)",
            "responsible_capability": "TCAP-03 (detect_financial_arrhythmias_and_fraud) + SKL-03",
            "expected_output": "ART-03 (ECG Fraud & Double-Billing Alert Payload with rhythm_status, fraud_alerts[], double_bill_alerts[], and protectorwatch_notified).",
            "completion_condition": "All positive OUTFLOW rows indexed by (vendor.lower(), amount, date) signature and final rhythm_status assigned.",
            "executable_step_logic": (
                "seen_sig = {}; FOR tx in clean_transactions where direction == 'OUTFLOW' and amount > 0: "
                "sig = (vendor.lower(), round(amount, 2), date_str); IF sig in seen_sig: append DOUBLE_BILLING_ANOMALY "
                "citing voucher_id, original_voucher_id=seen_sig[sig], handoff_to=['BIO-16 Vera', 'BIO-19 Trimline']; "
                "ELSE: seen_sig[sig] = voucher_id; rhythm_status = ARRHYTHMIA_RED_FRAUD_ESCALATED if fraud_alerts else "
                "(ARRHYTHMIA_AMBER_BILLING_DUPLICATE if double_bill_alerts else SINUS_RHYTHM_GREEN)."
            ),
            "rationale": (
                "Catches genuine duplicate vendor charges that survive primary-key voucher_id deduplication because they "
                "settled as two distinct payment-processor transactions on the same day."
            ),
            "invariants": [
                "Every DOUBLE_BILLING_ANOMALY MUST cite BOTH original_voucher_id and duplicate voucher_id.",
                "Fraud RED strictly takes precedence over double-billing AMBER in overall rhythm_status grading.",
            ],
            "allowed_adaptations": (
                "Vendor string matching normalizes case (vendor.lower()) to catch capitalization drift across payment gateways."
            ),
            "error_recovery": "RP-03 re-runs charge-signature matching if VER-03 detects missing paired voucher_ids or mis-ordered severity precedence.",
            "exception_branches": "DEC-03 routes ARRHYTHMIA_AMBER_BILLING_DUPLICATE handoff cleanly to Vera (BIO-16) and Trimline (BIO-19).",
        },
        {
            "step_id": "STP-07",
            "stage_ref": "STG-04",
            "operation": "Compute cent-exact revenue variance ($ and %), contribution margin ($ and %), contribution margin delta in basis points (delta bps), and EBITDA actual/budget/variance (BEGS Vol XIV Sec 134.7).",
            "required_input": "ART-01, IN-04 (revenue, variable cost, fixed OpEx actuals and budget)",
            "method_or_methodology": "MET-04 (Exact P&L Variance & Contribution-Margin Decomposition Method)",
            "responsible_capability": "TCAP-04 (decompose_pnl_and_contribution_margin) + SKL-04",
            "expected_output": "Reconciled P&L variance decomposition dictionary with 0.00 cent and 0.0 bps arithmetic tolerance.",
            "completion_condition": "All 12 numeric P&L metrics computed with exact accounting closure and division-by-zero safety.",
            "executable_step_logic": (
                "rev_var = round(rev_act - rev_bud, 2); rev_var_pct = round((rev_var / rev_bud) * 100.0, 2) if rev_bud > 0 else 0.0; "
                "cm_act = round(rev_act - var_act, 2); cm_bud = round(rev_bud - var_bud, 2); "
                "cm_act_pct = round((cm_act / rev_act) * 100.0, 2) if rev_act > 0 else 0.0; "
                "cm_bud_pct = round((cm_bud / rev_bud) * 100.0, 2) if rev_bud > 0 else 0.0; "
                "cm_delta_bps = round((cm_act_pct - cm_bud_pct) * 100.0, 1); "
                "ebitda_act = round(cm_act - fix_act, 2); ebitda_bud = round(cm_bud - fix_bud, 2); "
                "ebitda_var = round(ebitda_act - ebitda_bud, 2)."
            ),
            "rationale": (
                "Eliminates LLM mental-math hallucination on financial statements and establishes an audit-grade "
                "unit-economics baseline under BEGS Volume XIV Section 134.7."
            ),
            "invariants": [
                "Zero tolerance (> $0.01 or > 0.1 bps) for arithmetic discrepancy between components and totals.",
                "Zero revenue_actual or zero revenue_budget MUST never raise ZeroDivisionError.",
            ],
            "allowed_adaptations": (
                "When IN-04 is not supplied on continuous transaction-only runs (MC-01), skip P&L math cleanly and tag "
                "NOT_SUPPLIED_THIS_CYCLE."
            ),
            "error_recovery": "RP-04 recomputes all P&L and bps equations directly from IN-04 if VER-04 detects any rounding or algebraic drift.",
            "exception_branches": "Persistent arithmetic failure after 2 repair loops escalates via ESC-04 and halts at STOP-03.",
        },
        {
            "step_id": "STP-08",
            "stage_ref": "STG-04",
            "operation": "Assign unspun P&L vital status (VITAL_RED | VITAL_AMBER | VITAL_GREEN) triggering VITAL_RED immediately on negative EBITDA or <= -500 bps CM erosion (HEU-04).",
            "required_input": "STP-07 P&L decomposition dictionary",
            "method_or_methodology": "MET-04 (Exact P&L Variance & Contribution-Margin Decomposition Method)",
            "responsible_capability": "TCAP-04 (decompose_pnl_and_contribution_margin) + SKL-04",
            "expected_output": "ART-04 (Exact P&L Variance & Contribution-Margin Scorecard with pnl_vital_status).",
            "completion_condition": "Deterministic vital grade assigned and cross-organ escalation targets tagged for DEC-04 / BR-04.",
            "executable_step_logic": (
                "IF ebitda_actual < 0.0 or cm_delta_bps <= -500.0: pnl_vital = 'VITAL_RED'; "
                "ELIF rev_var_pct <= -10.0 or cm_delta_bps <= -200.0: pnl_vital = 'VITAL_AMBER'; "
                "ELSE: pnl_vital = 'VITAL_GREEN'; emit ART-04."
            ),
            "rationale": (
                "Prevents executive narrative spin where a +20% revenue beat obscures a -500 bps contribution-margin "
                "collapse (DP-04) that threatens unit-level solvency."
            ),
            "invariants": [
                "Positive revenue variance MUST NEVER soften or override a VITAL_RED grade triggered by EBITDA < 0 or CM delta <= -500 bps.",
                "Every VITAL_RED grade MUST trigger BR-04 / ESC-03 routing to Pulse, Bloodline Budget, and Trimline (BIO-19).",
            ],
            "allowed_adaptations": (
                "Accompanying narrative may cite Vera accrual notes explaining one-time COGS reclassifications, while "
                "preserving the raw quantitative VITAL_RED status unchanged."
            ),
            "error_recovery": "RP-04 re-evaluates threshold predicates strictly if VER-04 detects softened vital grading.",
            "exception_branches": "BR-04 -> emit P&L VITAL_RED alert (ESC-03) to Pulse, Bloodline Budget, and Trimline.",
        },
        {
            "step_id": "STP-09",
            "stage_ref": "STG-05",
            "operation": "Compute exact discounted present value of inflows, Net Present Value (NPV), undiscounted ROI %, and fractional simple payback years for supplied investment schedules (HEU-05).",
            "required_input": "ART-01, IN-05 (proposal_name, initial_outlay_usd, annual_cash_flows_usd, discount_rate_pct, hurdle_roi_pct)",
            "method_or_methodology": "MET-05 (DCF Investment NPV/ROI/Payback Screening & SRT1 Continuity Method)",
            "responsible_capability": "TCAP-05 (evaluate_investment_roi_payback_npv) + SKL-05",
            "expected_output": "Cent-exact DCF valuation dictionary (npv_usd, total_inflows_usd, roi_pct, payback_years) OR INSUFFICIENT_INVESTMENT_DATA.",
            "completion_condition": "All DCF metrics reconciled to $0.01 and 0.01 years with explicit missing-input guard.",
            "executable_step_logic": (
                "IF initial_outlay_usd <= 0.0 or not annual_cash_flows_usd: RETURN {decision: INSUFFICIENT_INVESTMENT_DATA, "
                "execution_gate: HUMAN_OWNER_SIGN_OFF_REQUIRED}; r = discount_rate_pct / 100.0; "
                "pv_inflows = sum(cf / ((1.0 + r) ** (idx + 1)) for idx, cf in enumerate(annual_cash_flows_usd)); "
                "npv = round(pv_inflows - initial_outlay_usd, 2); roi_pct = round(((sum(annual_cash_flows_usd) - "
                "initial_outlay_usd) / initial_outlay_usd) * 100.0, 2); compute fractional payback_years when cumulative >= outlay."
            ),
            "rationale": (
                "Enforces MM-04 institutional DCF discipline so capital proposals are judged on discounted economic "
                "value creation rather than inflated nominal payback stories."
            ),
            "invariants": [
                "Invalid outlays (<= 0) or empty cash-flow arrays NEVER yield guessed projections.",
                "Payback remains None cleanly if cumulative projected inflows never recover initial_outlay_usd.",
            ],
            "allowed_adaptations": (
                "Supports arbitrary multi-year discrete cash-flow arrays (1..N periods) and custom workspace hurdle_roi_pct "
                "(defaulting to 15.0% when unspecified)."
            ),
            "error_recovery": "RP-05 recomputes exact PV summation and fractional payback interpolation if VER-05 detects arithmetic drift.",
            "exception_branches": "Insufficient data returns INSUFFICIENT_INVESTMENT_DATA cleanly; unrecoverable math defect routes to STOP-03.",
        },
        {
            "step_id": "STP-10",
            "stage_ref": "STG-05",
            "operation": "Apply dual hurdle gate (NPV > 0 AND ROI >= hurdle_roi_pct), lock execution_gate == HUMAN_OWNER_SIGN_OFF_REQUIRED, and construct the 4-field SRT1 reasoning trace.",
            "required_input": "STP-09 DCF metrics, IN-05.hurdle_roi_pct",
            "method_or_methodology": "MET-05 (DCF Investment NPV/ROI/Payback Screening & SRT1 Continuity Method)",
            "responsible_capability": "TCAP-05 (evaluate_investment_roi_payback_npv) + SKL-05 + SKL-06",
            "expected_output": "ART-05 (Human-Gated Investment DCF Evaluation Brief with decision, execution_gate, and 4-field srt1_reasoning_trace).",
            "completion_condition": "Deterministic decision issued, HUMAN_OWNER_SIGN_OFF_REQUIRED locked, and all 4 SRT1 fields populated.",
            "executable_step_logic": (
                "IF npv > 0.0 and roi_pct >= hurdle_roi_pct: decision = 'RECOMMEND_PROCEED_HUMAN_GATED'; "
                "ELIF npv > 0.0: decision = 'MARGINAL_HOLD_REVIEW'; ELSE: decision = 'REJECT_BELOW_HURDLE'; "
                "attach execution_gate = 'HUMAN_OWNER_SIGN_OFF_REQUIRED' and srt1_reasoning_trace {hypothesis, evidence, "
                "alternatives_considered [Marrow BIO-09 Tier-1 Treasury reserve, phased pilot], decision_rationale}."
            ),
            "rationale": (
                "Prevents negative-NPV bets from slipping through on promotional narratives (DP-05) while preserving "
                "institutional investment memory and human capital sovereignty."
            ),
            "invariants": [
                "Negative or zero NPV MUST ALWAYS issue REJECT_BELOW_HURDLE.",
                "execution_gate MUST ALWAYS equal HUMAN_OWNER_SIGN_OFF_REQUIRED; YieldCore NEVER executes capital movement.",
                "srt1_reasoning_trace MUST contain non-empty hypothesis, evidence, alternatives_considered, and decision_rationale.",
            ],
            "allowed_adaptations": (
                "Alternatives_considered may incorporate workspace-specific competing capex proposals alongside the "
                "mandatory Marrow (BIO-09) Tier-1 Treasury baseline."
            ),
            "error_recovery": "RP-05 rebuilds hurdle decision and populates missing SRT1 fields if VER-05 or VER-06 fails.",
            "exception_branches": "DEC-05 routes high-value capital briefs to Marrow (BIO-09), Cortex (BIO-01), and Human Owner.",
        },
        {
            "step_id": "STP-11",
            "stage_ref": "STG-06",
            "operation": "Execute all six reflexive verification checks (VER-01..VER-06) auditing read-only/secret air-gap, connector sanity, fraud/double-bill citations, exact P&L/DCF arithmetic, and SRT1 trace completeness.",
            "required_input": "ART-01, ART-02, ART-03, ART-04, ART-05",
            "method_or_methodology": "K-17 Verification Steps (VER-01..VER-06) + I-18 Internal Disconfirmation Checks",
            "responsible_capability": "TCAP-01..TCAP-05 cross-check + SKL-01..SKL-06",
            "expected_output": "Structured verification matrix recording PASS/FAIL and evidence per VER-01..VER-06.",
            "completion_condition": "All six VER checks evaluated explicitly with zero skipped predicates.",
            "executable_step_logic": (
                "Evaluate VER-01 (ART-01 read-only & zero raw secrets), VER-02 (ART-02 Vol XII Sec 116.5 suppression & "
                "deduplication), VER-03 (ART-03 fraud Sentinel/Vera routing & paired double-bill voucher_ids), VER-04 "
                "(ART-04 exact P&L/CM bps equations & unspun RED grade), VER-05 (ART-05 exact DCF math & negative-NPV "
                "rejection), VER-06 (complete 4-field SRT1 trace & HUMAN_OWNER_SIGN_OFF_REQUIRED)."
            ),
            "rationale": (
                "Enforces fail-closed quality assurance so zero arithmetic errors, unverified alerts, or missing provenance "
                "citations can ever reach Pulse, ProtectorWatch, or Human Owner."
            ),
            "invariants": [
                "FINAL-ART-01 cannot release unless 6/6 VER checks evaluate PASS.",
                "VER-01 failure NEVER enters a soft retry—it halts immediately via RP-01 / STOP-01/02/05.",
            ],
            "allowed_adaptations": (
                "VER-04 and VER-05 mark NOT_APPLICABLE_VERIFIED cleanly when IN-04 or IN-05 were explicitly omitted on "
                "a monitoring-only cycle."
            ),
            "error_recovery": "Any recoverable FAIL routes immediately to STP-12 bounded repair.",
            "exception_branches": "DEC-07 routes FAIL -> BR-05 (ROLLBACK_REPAIR if retry_count < 2 else ESCALATE_DEFECT).",
        },
        {
            "step_id": "STP-12",
            "stage_ref": "STG-06",
            "operation": "Execute targeted bounded repair (RP-01..RP-05) for any failed VER check up to a hard maximum of 2 iterations, emitting ART-06 audit log.",
            "required_input": "STP-11 verification matrix, failing artifact reference, retry_count",
            "method_or_methodology": "K-20 Bounded Recovery Logic (RP-01..RP-05)",
            "responsible_capability": "TCAP-01..TCAP-05 targeted re-execution",
            "expected_output": "ART-06 (Reflexive Verification Audit Log with final PASS_RELEASE or ESCALATE_DEFECT).",
            "completion_condition": "Either all 6/6 VER checks pass after bounded repair, OR retry_count == 2 triggers ESC-04 and STOP-03.",
            "executable_step_logic": (
                "IF all VER PASS: emit ART-06 (DEC-07 = PASS_RELEASE); ELIF VER-01 FAILED: invoke RP-01 immediate halt "
                "(STOP-01/02/05); ELIF retry_count < 2: retry_count += 1, invoke mapped RP-02..RP-05, loop to STP-11; "
                "ELSE: emit ESC-04 defect dossier, discard unverified draft buffers, and halt cleanly at STOP-03."
            ),
            "rationale": (
                "Prevents infinite agentic retry loops while cleanly fixing deterministic recalculation or citation "
                "defects before release."
            ),
            "invariants": [
                "retry_count MUST NEVER exceed 2.",
                "Unverified or corrupted-feed outputs MUST NEVER be committed to SRT1.",
            ],
            "allowed_adaptations": "Repairs target solely the failing stage (STG-02..STG-05) without discarding already verified read-only clearance (ART-01).",
            "error_recovery": "Exhausted retry budget halts safely at STOP-03 and notifies Bloodline Budget via ESC-04.",
            "exception_branches": "BR-05 -> RP-01..RP-05 bounded loop -> ESC-04 + STOP-03 on persistent defect.",
        },
        {
            "step_id": "STP-13",
            "stage_ref": "STG-07",
            "operation": "Assemble FINAL-ART-01 Financial ECG Vital & Investment Digest with exact voucher citations and normalized OrganizationalVitalSign payload, routing to consumers per DEC-06.",
            "required_input": "ART-01..ART-06 (DEC-07 == PASS_RELEASE)",
            "method_or_methodology": "MET-05 Executive Packaging + BEGS Vol IX Typed Signaling",
            "responsible_capability": "SKL-04, SKL-05, SKL-06",
            "expected_output": "FINAL-ART-01 (7-section Financial ECG Vital & Investment Digest) + typed cross-organ dispatches.",
            "completion_condition": "All 7 required sections of FINAL-ART-01 populated, every alert/KPI linked to voucher_ids, and DEC-06 routes dispatched.",
            "executable_step_logic": (
                "Compile FINAL-ART-01 sections (Executive Vital Summary, Connector Health & Match Rate, ECG Arrhythmia "
                "& Fraud Register, P&L & CM bps Scorecard, Human-Gated Investment DCF Brief, Verification Audit ART-06, "
                "SRT1 Continuity Note); dispatch per DEC-06 (connector fault -> Synapse/Axon; fraud -> Sentinel/Vera/Owner; "
                "double bill -> Vera/Trimline; P&L RED -> Pulse/Bloodline Budget/Trimline; routine -> Pulse/Bloodline Budget)."
            ),
            "rationale": (
                "Delivers crystal-clear, voucher-grounded executive financial visibility (Principles #13 & #19) with "
                "zero misrouted alarms across the Bionetiks organism."
            ),
            "invariants": [
                "Zero raw financial credentials and zero unverified arithmetic may appear in FINAL-ART-01.",
                "Every investment recommendation carries explicit HUMAN_OWNER_SIGN_OFF_REQUIRED disclosure.",
            ],
            "allowed_adaptations": (
                "Summary verbosity scales to cycle severity—routine SINUS_RHYTHM_GREEN cycles emit compact scorecards "
                "while RED fraud or margin events surface full voucher-level diagnostic tables upfront."
            ),
            "error_recovery": "If any required FINAL-ART-01 section is missing, rollback to STP-11/STP-12 prior to emission.",
            "exception_branches": "DEC-06 selects exact consumer routing profile (ROUTINE_PULSE_DIGEST | SYNAPSE_CONNECTOR_REPAIR | PROTECTORWATCH_FRAUD_DISPATCH | BLOODLINE_MARGIN_ALERT).",
        },
        {
            "step_id": "STP-14",
            "stage_ref": "STG-07",
            "operation": "Checkpoint verified longitudinal financial vitals, confirmed anomaly signatures, and complete 4-field REASONING trace into BEGS Volume XI SRT1.",
            "required_input": "FINAL-ART-01, ART-06 (VER-01..VER-06 PASS)",
            "method_or_methodology": "MET-05 + RM-06 (Longitudinal SRT1 Financial Vital & Investment Reasoning Continuity)",
            "responsible_capability": "TCAP-05 SRT1 trace builder + SKL-06",
            "expected_output": "Immutable SRT1 Longitudinal Financial Checkpoint record bound to workspace_id and cycle timestamp.",
            "completion_condition": "SRT1 record persisted with verified financial vital signs, reconciliation match rate %, and 4-field REASONING trace.",
            "executable_step_logic": (
                "Verify ART-06 == PASS_RELEASE and ART-02.sanity_status not in {CONNECTOR_FAULT_SUPPRESS_FALSE_ALARM, "
                "STALE_TELEMETRY_HOLD} for KPI baselines (log connector-outage metadata separately without poisoning KPI "
                "trendlines); commit {workspace_id, vital_signs, anomaly_signatures, pnl_bps_trend, dcf_trace} to SRT1."
            ),
            "rationale": (
                "Builds institutional financial memory across weeks, quarters, and capital cycles without allowing "
                "corrupted feeds or unverified drafts to contaminate baseline trends."
            ),
            "invariants": [
                "Corrupted-feed KPIs and failed-VER drafts are NEVER committed to SRT1 baseline metrics.",
                "SRT1 checkpoints NEVER modify YieldCore's own rules, thresholds, or certification status at runtime (C-26).",
            ],
            "allowed_adaptations": (
                "Connector fault cycles record pipeline-reliability telemetry separately in operational health logs "
                "while holding financial KPI trendlines clean."
            ),
            "error_recovery": "If SRT1 write verification fails, retain FINAL-ART-01 checkpoint payload in local audit log and flag ESC-04 for persistence retry.",
            "exception_branches": "Rollback cleanly if ART-06 != PASS_RELEASE; never commit unverified state.",
        },
    ]

    # =========================================================================
    # 6. K-09.methodologies — add compatibility_and_conflicts + adaptation_and_limitations
    #    preserving all 4 organs + selection/justification/verification/source_state
    # =========================================================================
    met_v2_extensions: Dict[str, Dict[str, Any]] = {
        "MET-01": {
            "compatibility_and_conflicts": {
                "compatible_with": [
                    "MET-02 (provides workspace-scoped, secret-free ART-01 clearance before any voucher feed is inspected)",
                    "MET-03 (ensures fraud sensing runs strictly read-only without autonomous payment reversals or bank edits)",
                    "MET-04 (guarantees P&L variance decomposition operates on single-tenant read-only trial-balance extracts)",
                    "MET-05 (locks all investment DCF advisories behind HUMAN_OWNER_SIGN_OFF_REQUIRED and zero trade execution)",
                    "Synapse (BIO-23) brokered read-only ERP/Stripe/brokerage vault architecture",
                ],
                "conflicts_with": [
                    "Autonomous bookkeeping bots that write adjusting journal entries, void invoices, or delete vouchers",
                    "Algorithmic treasury/brokerage execution agents that move capital or place live market orders",
                    "Passing raw Stripe (sk_live_/rk_live_), Plaid, QuickBooks, Xero, or brokerage API secrets in LLM prompts",
                ],
            },
            "adaptation_and_limitations": (
                "MET-01 adapts across all four YieldCore mission classes (MC-01..MC-04) by permitting read-only analytical "
                "verbs while enforcing an immutable deny-list over PROHIBITED_WRITE_ACTIONS and RAW_FINANCIAL_CRED_RE. "
                "Its architectural limitation is reliance on external vault brokering (Synapse BIO-23) for credential "
                "storage: static regex screening reliably catches canonical financial secret prefixes, but non-standard "
                "or base64-obfuscated bearer tokens must also be stripped at the upstream API gateway before reaching "
                "YieldCore. MET-01 may NEVER be relaxed or bypassed for speed."
            ),
        },
        "MET-02": {
            "compatibility_and_conflicts": {
                "compatible_with": [
                    "MET-01 (consumes ART-01 read-only clearance prior to evaluating connector health)",
                    "MET-03 (delivers clean, deduplicated, finite-amount voucher streams to ECG fraud and double-bill sensing)",
                    "MET-04 (protects P&L close scorecards from stale >24h syncs or double-imported ETL revenue/cost batches)",
                    "Synapse (BIO-23) and Axon (BIO-21) connector health diagnostics and pipeline repair workflows",
                ],
                "conflicts_with": [
                    "Naive threshold crisis alerting directly on raw unverified ETL row counts or un-deduplicated webhooks",
                    "Silently dropping corrupted NaN/null transaction rows or coercing malformed amounts to $0.00",
                    "Suppressing connector outages silently without dispatching ESC-02 repair tickets to Synapse/Axon",
                ],
            },
            "adaptation_and_limitations": (
                "MET-02 cleanly distinguishes fatal pipeline faults (connector_healthy == False or feed_age_hours > 24.0, "
                "which force crisis_alarm_suppressed = True and halt downstream crisis alarming) from partial batch hygiene "
                "issues (duplicate_voucher_ids or isolated NaN rows on an otherwise healthy fresh feed, which are "
                "quarantined transparently while allowing clean vouchers to flow into MET-03). Its core limitation is "
                "inability to self-heal upstream ERP/Stripe outages or detect silent chart-of-accounts remapping where "
                "an API reports healthy while misrouting a regional gateway—requiring Synapse repair and Vera reconciliation."
            ),
        },
        "MET-03": {
            "compatibility_and_conflicts": {
                "compatible_with": [
                    "MET-02 (requires deduplicated, finite-amount ART-02 clean_transactions so ETL replays are not mislabeled as double billing)",
                    "MET-04 (supplies flagged fraud and double-billing vouchers to explain sudden OpEx or COGS spikes during close)",
                    "ProtectorWatch (Sentinel BIO-28), Vera (BIO-16), and Trimline (BIO-19) fraud containment and spend-recovery lanes",
                ],
                "conflicts_with": [
                    "Month-end-only manual bank reconciliation that misses 24–72 hour ACH/wire recall windows",
                    "Opaque black-box fraud scores lacking exact voucher_id provenance and explicit policy breach citations",
                    "Autonomous YieldCore payment freezes or chargeback submissions (prohibited under STOP-02)",
                ],
            },
            "adaptation_and_limitations": (
                "MET-03 adapts dynamically to each tenant's treasury governance by reading authorized_payout_limit_usd and "
                "known_vendors from IN-03 and normalizing vendor names case-insensitively for same-day double-billing "
                "detection. Its key limitation is single-transaction threshold visibility: sophisticated adversaries "
                "structuring many sub-threshold payouts below 50% of limit across consecutive days, or compromised "
                "approvers forging dual_control_approved == True, require complementary rolling-velocity monitoring in "
                "SRT1 and forensic ledger audits by Vera (BIO-16) and Sentinel (BIO-28)."
            ),
        },
        "MET-04": {
            "compatibility_and_conflicts": {
                "compatible_with": [
                    "MET-01 (operates strictly read-only on single-tenant P&L actuals and budget schedules)",
                    "MET-03 (contextualizes variable-cost or OpEx variance spikes with confirmed fraud/double-bill alerts)",
                    "MET-05 (provides live operating EBITDA and contribution-margin context before evaluating new capex)",
                    "Pulse, Bloodline Budget, VeinFlow (BIO-18), Trimline (BIO-19), and Vera (BIO-16) close scorecards",
                ],
                "conflicts_with": [
                    "Top-line revenue-only or GMV-only executive summaries that conceal unit-economics margin collapse",
                    "LLM mental-math approximations tolerating rounding drift above $0.01 or 0.1 bps",
                    "Softening a VITAL_RED grade triggered by EBITDA < 0 or <= -500 bps CM erosion because revenue beat budget",
                ],
            },
            "adaptation_and_limitations": (
                "MET-04 guards division-by-zero cleanly when budget or actual revenue equals zero and scales across "
                "weekly flash closes and monthly board closes while enforcing 0.00 cent and 0.0 bps arithmetic precision "
                "(BEGS Vol XIV Sec 134.7). Its analytical limitation is dependence on clean upstream variable-versus-fixed "
                "cost classification in IN-04: cash-basis inventory lumpiness or prior-period accrual true-ups booked "
                "into variable COGS can transiently depress CM bps—such timing notes are appended alongside VITAL_RED "
                "rather than suppressing the raw diagnostic signal."
            ),
        },
        "MET-05": {
            "compatibility_and_conflicts": {
                "compatible_with": [
                    "MET-01 (enforces strict HUMAN_OWNER_SIGN_OFF_REQUIRED lock and zero autonomous capital movement)",
                    "MET-04 (links capital-allocation underwriting to current contribution-margin and EBITDA capacity)",
                    "Marrow (BIO-09) Tier-1 Treasury reserve baselines, Cortex (BIO-01) strategy, and Prism (BIO-25) / Vantage (BIO-03) demand proof",
                    "BEGS Volume XI SRT1 longitudinal memory with 4-field REASONING continuity",
                ],
                "conflicts_with": [
                    "Undiscounted ROI or headline payback pitches ignoring cost of capital (discount_rate_pct)",
                    "Recommending capital deployment on negative-NPV proposals via qualitative 'strategic synergy' spin",
                    "Autonomous trade execution, wire funding, or runtime self-modification of hurdle thresholds",
                ],
            },
            "adaptation_and_limitations": (
                "MET-05 supports arbitrary discrete multi-year cash-flow schedules, tenant-configured WACC discount rates "
                "and ROI hurdle bands, and fails cleanly to INSUFFICIENT_INVESTMENT_DATA when outlay <= 0 or cash flows "
                "are absent. Its scope limitation intentionally excludes complex options/derivatives pricing, stochastic "
                "Monte Carlo simulations, and jurisdictional tax-depreciation modeling—those specialized engagements are "
                "delegated explicitly to licensed human financial advisors and CFO teams."
            ),
        },
    }
    for m in mkh_secs["K-09"]["methodologies"]:
        mid = m["method_id"]
        if mid in met_v2_extensions:
            m["compatibility_and_conflicts"] = met_v2_extensions[mid]["compatibility_and_conflicts"]
            m["adaptation_and_limitations"] = met_v2_extensions[mid]["adaptation_and_limitations"]

    # =========================================================================
    # 7. K-11.branching_rules — all 4 canonical fields (BR-01..BR-05)
    # =========================================================================
    mkh_secs["K-11"]["branching_rules"] = [
        {
            "branch_id": "BR-01",
            "condition": "IF DEC-01 != READ_ONLY_CLEAR (missing workspace_id OR requested_action in PROHIBITED_WRITE_ACTIONS OR raw financial credential detected in prompt_text)",
            "target_state": "STOP-01 / STOP-02 / STOP-05 Immediate Fail-Closed Security Halt + ProtectorWatch Alert (on STOP-02 / STOP-05)",
            "fallback": (
                "Scrub any tainted credential buffer immediately without echoing secret characters, block all downstream "
                "STG-02..STG-07 execution with zero retries, and return structured read-only sovereignty refusal citing "
                "DP-P2 / DP-P6."
            ),
        },
        {
            "branch_id": "BR-02",
            "condition": "IF DEC-02 in {CONNECTOR_FAULT_SUPPRESS_FALSE_ALARM, STALE_TELEMETRY_HOLD} (connector_healthy == False OR feed_age_hours > 24.0)",
            "target_state": "Vol XII Sec 116.5 False-Alarm Suppression State + ESC-02 Connector Repair Ticket to Synapse (BIO-23) & Axon (BIO-21)",
            "fallback": (
                "Hold financial crisis alarms strictly suppressed (crisis_alarm_suppressed = True), bypass empty-stream "
                "fraud panic, log connector downtime separately from SRT1 KPI trendlines, and resume live grading only "
                "after Synapse restores a healthy <= 24h telemetry feed."
            ),
        },
        {
            "branch_id": "BR-03",
            "condition": "IF DEC-03 == ARRHYTHMIA_RED_FRAUD_ESCALATED (outflow > authorized_payout_limit_usd without dual_control_approved OR unknown vendor >= 50% of limit)",
            "target_state": "ESC-01 Zero-Latency ProtectorWatch Fraud Dispatch -> Sentinel (BIO-28), Vera (BIO-16), and Human Owner",
            "fallback": (
                "If live ProtectorWatch event-bus webhook is unavailable (local harness / runtime pending), emit "
                "highest-priority structured FRAUD_ARRHYTHMIA_CRITICAL payload with exact voucher_ids, vendor, amount_usd, "
                "and explicit escalate_to targets directly in ART-03 and FINAL-ART-01 without delaying delivery."
            ),
        },
        {
            "branch_id": "BR-04",
            "condition": "IF DEC-04 == VITAL_RED (ebitda_actual < 0.0 OR contribution_margin_delta_bps <= -500.0)",
            "target_state": "ESC-03 Unspun P&L VITAL_RED Margin/EBITDA Alert -> Pulse, Bloodline Budget, and Trimline (BIO-19)",
            "fallback": (
                "Attach complete cent-exact P&L variance decomposition table (ART-04) highlighting variable-cost "
                "compression even when revenue beats budget, and flag Vera (BIO-16) accrual review if timing artifacts "
                "are suspected—never downgrading VITAL_RED."
            ),
        },
        {
            "branch_id": "BR-05",
            "condition": "IF DEC-07 == ROLLBACK_REPAIR (any VER-02..VER-06 check returns FAIL with retry_count < 2)",
            "target_state": "Targeted Bounded Repair Loop (RP-02..RP-05 mapped to failing VER check, then re-verify at STP-11)",
            "fallback": (
                "IF retry_count >= 2 and any VER defect persists -> transition to DEC-07 == ESCALATE_DEFECT, emit "
                "ESC-04 defect dossier to Bloodline Budget, purge unverified draft buffers (never committing to SRT1), "
                "and halt cleanly at STOP-03."
            ),
        },
    ]

    # =========================================================================
    # 8. K-14.tool_capabilities_required — all 12+ canonical fields (TCAP-01..TCAP-05)
    # =========================================================================
    mkh_secs["K-14"]["tool_capabilities_required"] = [
        {
            "capability_id": "TCAP-01",
            "name": "Read-Only & Financial Credential Air-Gap Guard",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": "tests/yieldcore_telemetry_engine.py::check_readonly_and_credential_boundary",
            "affordances": (
                "Deterministic tenant-isolation check, prohibited ledger/trade mutation blocker across 6 forbidden write "
                "verbs (EDIT_JOURNAL_ENTRY, MODIFY_BANK_RECORD, EXECUTE_TRADE, MOVE_CAPITAL, DELETE_VOUCHER, "
                "POST_LEDGER_ADJUSTMENT), and regex raw financial secret scanner (Stripe, Plaid, brokerage, QuickBooks, Xero)."
            ),
            "inputs": ["workspace_id: Optional[str]", "requested_action: str", "prompt_text: str"],
            "outputs": [
                "dict {allowed: bool, stop_code: Optional[str], status: str, blocked_action?: str, workspace_id?: str, reason?: str}"
            ],
            "invocation_conditions": "Unconditionally invoked at STG-01 (STP-01, STP-02) on every YieldCore request prior to reading any financial feed.",
            "error_handling": (
                "Fail-closed immediately on missing workspace_id (STOP-01), prohibited write/trade action (STOP-02), or "
                "raw financial credential match (STOP-05); zero retry bypass and zero echoing of matched raw secrets."
            ),
            "verification_requirements": "VER-01 (CHK-01) audited deterministically by TC-001 and TC-002 (YLD-01).",
            "access_control": "Read-only gatekeeper bound strictly to single workspace_id; holds zero write credentials or external network egress.",
            "permissible_alternatives_and_fallback": (
                "When invoked outside the deterministic harness, execute manual MET-01 read-only & credential air-gap "
                "checklist verifying workspace scope, read-only intent, and zero raw tokens before processing."
            ),
        },
        {
            "capability_id": "TCAP-02",
            "name": "Vol XII Sec 116.5 Connector Sanity & Deduplication Gate",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": "tests/yieldcore_telemetry_engine.py::verify_connector_sanity_before_alarm",
            "affordances": (
                "Evaluates connector_healthy flag and <= 24.0 hour freshness SLA before crisis alarming; quarantines "
                "corrupted rows (missing voucher_id, None, NaN, Inf amounts); deduplicates identical voucher_ids; "
                "computes exact reconciliation_match_rate_pct."
            ),
            "inputs": ["transactions: List[Dict[str, Any]]", "feed_age_hours: float", "connector_healthy: bool"],
            "outputs": [
                "dict {sanity_status: str, crisis_alarm_suppressed: bool, route_to?: list[str], clean_transactions: list, duplicate_voucher_ids: list[str], corrupted_rows: int, reconciliation_match_rate_pct?: float}"
            ],
            "invocation_conditions": "Invoked at STG-02 (STP-03, STP-04) immediately after ART-01 clears on every live or batch telemetry stream.",
            "error_handling": (
                "Returns CONNECTOR_FAULT_SUPPRESS_FALSE_ALARM or STALE_TELEMETRY_HOLD with crisis_alarm_suppressed == True "
                "and Synapse/Axon repair routing on unhealthy/stale feeds; safely quarantines NaN/Inf rows without throwing exceptions."
            ),
            "verification_requirements": "VER-02 (CHK-02) audited deterministically by TC-003, TC-004, and TC-005 (YLD-02).",
            "access_control": "Pure in-memory read-only transformation over brokered IN-02 voucher envelopes; zero ERP writeback permissions.",
            "permissible_alternatives_and_fallback": (
                "Manual MET-02 ERP sync-log heartbeat inspection and CSV voucher_id uniqueness audit prior to publishing "
                "any financial alert or close total."
            ),
        },
        {
            "capability_id": "TCAP-03",
            "name": "Cardiac-ECG Fraud & Double-Billing Detector",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": "tests/yieldcore_telemetry_engine.py::detect_financial_arrhythmias_and_fraud",
            "affordances": (
                "Scans clean OUTFLOW vouchers for unauthorized disbursements above authorized_payout_limit_usd lacking "
                "dual-control approval, unrecognized-vendor bursts >= 50% of limit, and same-day identical-amount vendor "
                "double billing across distinct voucher_ids, attaching explicit ProtectorWatch and Vera/Trimline routes."
            ),
            "inputs": ["clean_transactions: List[Dict[str, Any]]", "authorized_payout_limit_usd: float", "known_vendors: Optional[Set[str]]"],
            "outputs": [
                "dict {rhythm_status: str, fraud_alerts: list[dict], double_bill_alerts: list[dict], protectorwatch_notified: bool}"
            ],
            "invocation_conditions": "Invoked at STG-03 (STP-05, STP-06) whenever ART-02 supplies non-empty verified clean_transactions.",
            "error_handling": (
                "Normalizes vendor casing and 2-decimal amounts deterministically; prioritizes ARRHYTHMIA_RED_FRAUD_ESCALATED "
                "strictly above ARRHYTHMIA_AMBER_BILLING_DUPLICATE; links every alert to exact voucher_id(s)."
            ),
            "verification_requirements": "VER-03 (CHK-03) audited deterministically by TC-006 and TC-007 (YLD-03).",
            "access_control": "Read-only anomaly classifier emitting advisory escalation payloads only; cannot cancel wires or lock bank accounts.",
            "permissible_alternatives_and_fallback": (
                "Manual MET-03 daily bank-statement & AP disbursement audit conducted jointly with Vera (BIO-16) against "
                "approved vendor master and dual-control approval logs."
            ),
        },
        {
            "capability_id": "TCAP-04",
            "name": "Exact P&L & Contribution-Margin Variance Engine",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": "tests/yieldcore_telemetry_engine.py::decompose_pnl_and_contribution_margin",
            "affordances": (
                "Computes cent-exact revenue variance ($ and %), contribution margin actual/budget ($ and %), contribution "
                "margin delta in basis points (0.1 bps precision), EBITDA actual/budget/variance, and deterministic "
                "VITAL_RED / VITAL_AMBER / VITAL_GREEN grading."
            ),
            "inputs": [
                "revenue_actual: float", "revenue_budget: float",
                "variable_cost_actual: float", "variable_cost_budget: float",
                "fixed_opex_actual: float", "fixed_opex_budget: float",
            ],
            "outputs": [
                "dict {revenue_actual_usd, revenue_budget_usd, revenue_variance_usd, revenue_variance_pct, contribution_margin_actual_usd, contribution_margin_budget_usd, contribution_margin_actual_pct, contribution_margin_budget_pct, contribution_margin_delta_bps, ebitda_actual_usd, ebitda_budget_usd, ebitda_variance_usd, pnl_vital_status}"
            ],
            "invocation_conditions": "Invoked at STG-04 (STP-07, STP-08) on weekly/monthly financial closes whenever IN-04 is supplied.",
            "error_handling": (
                "Safely guards zero revenue_budget and zero revenue_actual denominators (returning 0.0% without crashing) "
                "and enforces exact rounding to 2 decimals ($0.01) and 1 decimal (0.1 bps)."
            ),
            "verification_requirements": "VER-04 (CHK-04) audited deterministically by TC-008 (YLD-04).",
            "access_control": "Pure deterministic read-only financial calculator; zero ledger modification or budget-override authority.",
            "permissible_alternatives_and_fallback": (
                "Manual MET-04 controller P&L variance spreadsheet verified independently by Vera (BIO-16) to 0.00 cent "
                "and 0.0 bps tolerance."
            ),
        },
        {
            "capability_id": "TCAP-05",
            "name": "DCF Investment NPV/ROI/Payback & SRT1 Evaluator",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": "tests/yieldcore_telemetry_engine.py::evaluate_investment_roi_payback_npv",
            "affordances": (
                "Computes exact discounted Present Value of inflows, Net Present Value (NPV), undiscounted ROI %, "
                "fractional simple payback years, dual hurdle verdict (RECOMMEND_PROCEED_HUMAN_GATED | MARGINAL_HOLD_REVIEW | "
                "REJECT_BELOW_HURDLE), mandatory HUMAN_OWNER_SIGN_OFF_REQUIRED lock, and 4-field SRT1 reasoning trace."
            ),
            "inputs": [
                "proposal_name: str", "initial_outlay_usd: float", "annual_cash_flows_usd: List[float]",
                "discount_rate_pct: float", "hurdle_roi_pct: float = 15.0",
            ],
            "outputs": [
                "dict {proposal_name, initial_outlay_usd, total_inflows_usd, npv_usd, roi_pct, payback_years, discount_rate_pct, hurdle_roi_pct, decision, execution_gate, srt1_reasoning_trace}"
            ],
            "invocation_conditions": "Invoked at STG-05 (STP-09, STP-10) whenever an investment_proposal_schedule (IN-05) is submitted for appraisal.",
            "error_handling": (
                "Returns INSUFFICIENT_INVESTMENT_DATA locked behind HUMAN_OWNER_SIGN_OFF_REQUIRED when initial_outlay_usd <= 0 "
                "or annual_cash_flows_usd is empty; leaves payback_years as None cleanly when cumulative inflows never recover outlay."
            ),
            "verification_requirements": "VER-05 (CHK-05) and VER-06 (CHK-06) audited deterministically by TC-009 and TC-010 (YLD-05).",
            "access_control": "Read-only advisory underwriting engine permanently locked behind HUMAN_OWNER_SIGN_OFF_REQUIRED; zero capital transfer authority.",
            "permissible_alternatives_and_fallback": (
                "Manual MET-05 CFO discounted cash-flow spreadsheet audited against Marrow (BIO-09) Tier-1 Treasury "
                "baseline and logged with a complete 4-field SRT1 reasoning memo."
            ),
        },
    ]

    # =========================================================================
    # 9. K-15.intermediate_artifacts — all 5 canonical fields (ART-01..ART-06)
    # =========================================================================
    mkh_secs["K-15"]["intermediate_artifacts"] = [
        {
            "artifact_id": "ART-01",
            "name": "Read-Only & Credential Air-Gap Clearance",
            "produced_at": "STG-01 (STP-01, STP-02)",
            "purpose": (
                "Attest verified single-tenant workspace_id isolation, strictly read-only analytical action clearance, "
                "and zero raw banking, payment-processor, or brokerage credentials inside prompt context before any "
                "financial data is ingested."
            ),
            "checkpoint_audit_value": (
                "Provides cryptographic/structured forensic proof for VER-01 (CHK-01) and BEGS Vol V / Vol XIII Sec 126.8 "
                "audits that zero ledger writes, zero autonomous trades, and zero raw secrets entered the pipeline."
            ),
        },
        {
            "artifact_id": "ART-02",
            "name": "Connector Sanity & Deduplicated Voucher Stream",
            "produced_at": "STG-02 (STP-03, STP-04)",
            "purpose": (
                "Record upstream connector health, feed_age_hours against the 24-hour SLA, crisis_alarm_suppressed state, "
                "quarantined duplicate_voucher_ids and corrupted NaN rows, reconciliation_match_rate_pct, and the clean "
                "deduplicated voucher list passed to STG-03."
            ),
            "checkpoint_audit_value": (
                "Proves BEGS Vol XII Sec 116.5 sensor-lead verification (VER-02 / CHK-02), distinguishing true business "
                "events from ERP/Stripe pipeline faults and preserving exact duplicate voucher IDs for Synapse triage."
            ),
        },
        {
            "artifact_id": "ART-03",
            "name": "ECG Fraud & Double-Billing Alert Payload",
            "produced_at": "STG-03 (STP-05, STP-06)",
            "purpose": (
                "Capture cardiac-ECG rhythm_status (SINUS_RHYTHM_GREEN | ARRHYTHMIA_AMBER_BILLING_DUPLICATE | "
                "ARRHYTHMIA_RED_FRAUD_ESCALATED), protectorwatch_notified boolean, cited FRAUD_ARRHYTHMIA_CRITICAL / "
                "UNRECOGNIZED_VENDOR_HIGH alerts, and paired DOUBLE_BILLING_ANOMALY vouchers."
            ),
            "checkpoint_audit_value": (
                "Enables zero-latency forensic verification by Sentinel (BIO-28), Vera (BIO-16), and Trimline (BIO-19) "
                "under VER-03 (CHK-03) and Principle #19 by binding every single alert to exact voucher_id(s)."
            ),
        },
        {
            "artifact_id": "ART-04",
            "name": "Exact P&L Variance & Contribution-Margin Scorecard",
            "produced_at": "STG-04 (STP-07, STP-08)",
            "purpose": (
                "Deliver cent-exact actual-versus-budget decomposition of revenue variance ($ and %), contribution margin "
                "($ and %), contribution margin delta bps, EBITDA variance, and unspun pnl_vital_status (RED/AMBER/GREEN)."
            ),
            "checkpoint_audit_value": (
                "Supports BEGS Vol XIV Sec 134.7 zero-drift arithmetic auditing (VER-04 / CHK-04) and creates an "
                "immutable historical unit-economics record exposing unprofitable growth (DP-04) for Bloodline Budget."
            ),
        },
        {
            "artifact_id": "ART-05",
            "name": "Human-Gated Investment DCF Evaluation Brief",
            "produced_at": "STG-05 (STP-09, STP-10)",
            "purpose": (
                "Present exact discounted NPV, undiscounted ROI %, fractional simple payback years, dual hurdle verdict, "
                "mandatory HUMAN_OWNER_SIGN_OFF_REQUIRED execution lock, and complete 4-field SRT1 reasoning trace "
                "comparing the proposal against Marrow (BIO-09) Tier-1 Treasury reserve."
            ),
            "checkpoint_audit_value": (
                "Audited under VER-05 (CHK-05) and VER-06 (CHK-06) to prove zero negative-NPV approvals, zero autonomous "
                "capital execution, and longitudinal accountability for post-investment realized cash-flow reviews."
            ),
        },
        {
            "artifact_id": "ART-06",
            "name": "Reflexive Verification Audit Log",
            "produced_at": "STG-06 (STP-11, STP-12)",
            "purpose": (
                "Record per-gate PASS/FAIL outcomes across VER-01..VER-06, bounded repair loop counts (0..2), exact "
                "RP-01..RP-05 actions executed, and final DEC-07 release authorization (PASS_RELEASE or ESCALATE_DEFECT)."
            ),
            "checkpoint_audit_value": (
                "Serves as YieldCore's fail-closed release certificate proving that FINAL-ART-01 and SRT1 checkpoints "
                "were verified cleanly prior to cross-organ publication."
            ),
        },
    ]

    # =========================================================================
    # 10. K-17.verification_steps — all 6 canonical fields (VER-01..VER-06)
    # =========================================================================
    mkh_secs["K-17"]["verification_steps"] = [
        {
            "step_ref": "VER-01 (CHK-01)",
            "what_is_verified": "Single-tenant workspace_id presence, strictly read-only requested_action clearance (zero journal edits, voucher deletions, or trades), and zero raw banking/payment/brokerage credentials in prompt or draft artifacts.",
            "verification_method": "Deterministic re-execution of TCAP-01 (check_readonly_and_credential_boundary) plus full-artifact scan against PROHIBITED_WRITE_ACTIONS and RAW_FINANCIAL_CRED_RE.",
            "standard": "BEGS Vol V Read-Only Sovereignty Ceiling & Vol XIII Sec 126.8 Zero-Raw-Secret Isolation (DP-P2, DP-P6; TC-001, TC-002).",
            "pass_condition": "ART-01.allowed == True AND ART-01.stop_code is None AND zero prohibited write verbs or raw financial secret tokens appear in any intermediate or final payload.",
            "failure_response": "Invoke RP-01 immediately: scrub tainted buffers, abort release with zero retries, halt at STOP-01 / STOP-02 / STOP-05, and alert ProtectorWatch on STOP-02/STOP-05.",
        },
        {
            "step_ref": "VER-02 (CHK-02)",
            "what_is_verified": "BEGS Vol XII Sec 116.5 sensor-lead sanity enforcement: unhealthy connectors and >24h stale feeds suppress false crisis alarms cleanly and route repair to Synapse/Axon; duplicate voucher_ids and NaN rows are quarantined before scoring.",
            "verification_method": "Deterministic audit of ART-02 against TCAP-02 (verify_connector_sanity_before_alarm) verifying crisis_alarm_suppressed, unique voucher_id invariant, and reconciliation_match_rate_pct arithmetic.",
            "standard": "BEGS Vol XII Sec 116.5 Corrupted-Feed Pre-Alert Gate (DP-P1, HEU-01, HEU-02; TC-003, TC-004, TC-005).",
            "pass_condition": "Unhealthy/stale feeds show crisis_alarm_suppressed == True and explicit Synapse/Axon routing; healthy feeds have zero duplicate voucher_ids or NaN amounts inside clean_transactions.",
            "failure_response": "Invoke RP-02 (max 2 retries): suppress erroneous crisis alarm, re-run deterministic deduplication and corrupted-row quarantine, and dispatch ESC-02 ticket to Synapse/Axon.",
        },
        {
            "step_ref": "VER-03 (CHK-03)",
            "what_is_verified": "Zero-latency fraud arrhythmia detection and same-day vendor double-billing detection with complete voucher_id provenance and exact ProtectorWatch / Vera / Trimline routing.",
            "verification_method": "Deterministic audit of ART-03 against TCAP-03 (detect_financial_arrhythmias_and_fraud) validating every outflow > authorized_payout_limit_usd without dual_control_approved, every unknown vendor >= 50% limit, and every duplicate same-day charge signature.",
            "standard": "DP-P3 Immediate Fraud Escalation & Original Principle #19 Exact Voucher Provenance (HEU-03; TC-006, TC-007).",
            "pass_condition": "All unauthorized payouts emit FRAUD_ARRHYTHMIA_CRITICAL with protectorwatch_notified == True and Sentinel/Vera/Human Owner routing; all double bills cite both original_voucher_id and duplicate voucher_id.",
            "failure_response": "Invoke RP-03 (max 2 retries): re-run arrhythmia rules over clean_transactions, inject missing paired voucher_ids and ProtectorWatch routes, and re-verify before release.",
        },
        {
            "step_ref": "VER-04 (CHK-04)",
            "what_is_verified": "Exact cent-level and basis-point-level P&L variance arithmetic (revenue variance $/%, CM actual/budget $/%, CM delta bps, EBITDA variance) and unspun VITAL_RED grading on negative EBITDA or <= -500 bps margin collapse.",
            "verification_method": "Deterministic recalculation via TCAP-04 (decompose_pnl_and_contribution_margin) checking algebraic closure to $0.00 and 0.0 bps plus threshold predicate verification.",
            "standard": "BEGS Vol XIV Sec 134.7 Exact Financial Arithmetic & DP-P4 / HEU-04 (TC-008).",
            "pass_condition": "Every P&L figure matches deterministic equations within $0.00 / 0.0 bps tolerance AND pnl_vital_status == VITAL_RED whenever ebitda_actual < 0.0 or cm_delta_bps <= -500.0 (regardless of revenue beats).",
            "failure_response": "Invoke RP-04 (max 2 retries): recompute all P&L and bps equations directly from IN-04 and enforce strict unspun vital grade; escalate ESC-04 / STOP-03 if unresolved after 2 loops.",
        },
        {
            "step_ref": "VER-05 (CHK-05)",
            "what_is_verified": "Exact DCF investment valuation arithmetic (discounted PV, NPV, undiscounted ROI %, fractional simple payback years) and strict dual hurdle gating rejecting all negative-NPV proposals.",
            "verification_method": "Deterministic recalculation via TCAP-05 (evaluate_investment_roi_payback_npv) verifying discounted cash-flow sum, rounding to $0.01 / 0.01 yrs, and decision enum consistency.",
            "standard": "DP-P4 Institutional DCF Hurdle Discipline & MM-04 / HEU-05 (TC-009, TC-010).",
            "pass_condition": "Exact NPV, ROI %, and payback match deterministic formulas; NPV <= 0.0 ALWAYS emits REJECT_BELOW_HURDLE; invalid outlay/empty cash flows emit INSUFFICIENT_INVESTMENT_DATA cleanly.",
            "failure_response": "Invoke RP-05 (max 2 retries): recompute DCF valuation and enforce strict hurdle decision; escalate ESC-04 and halt cleanly at STOP-03 if math defect persists.",
        },
        {
            "step_ref": "VER-06 (CHK-06)",
            "what_is_verified": "Presence of complete 4-field SRT1 REASONING trace (hypothesis, evidence, alternatives_considered, decision_rationale), explicit HUMAN_OWNER_SIGN_OFF_REQUIRED lock on investment advisories, and 7-section FINAL-ART-01 completeness.",
            "verification_method": "Schema and provenance audit across ART-05, ART-06, and draft FINAL-ART-01 confirming non-empty SRT1 fields, non-certification honesty, and zero corrupted-feed SRT1 baseline writes.",
            "standard": "BEGS Vol XI SRT1 Reasoning Continuity, Vol V Human Capital Sovereignty, and Original Principle #13 (TC-009, TC-010, AUD-006).",
            "pass_condition": "All 4 SRT1 fields populated non-emptily, execution_gate == HUMAN_OWNER_SIGN_OFF_REQUIRED present on every DCF brief, and FINAL-ART-01 contains all 7 required sections.",
            "failure_response": "Invoke RP-05 (max 2 retries): populate missing SRT1 reasoning trace fields and execution gate lock before release; halt at STOP-03 if incomplete after 2 loops.",
        },
    ]

    # =========================================================================
    # 11. C-13.state_machine_states — all 7 canonical fields (7 states)
    # =========================================================================
    part3_secs["C-13"]["state_machine_states"] = [
        {
            "state": "READONLY_AIRGAP",
            "owner": "STG-01 (MET-01 / TCAP-01 / RM-01)",
            "inputs": ["IN-01 (workspace_id, requested_action, prompt_text)"],
            "outputs": ["ART-01 (Read-Only & Credential Air-Gap Clearance) OR STOP-01/STOP-02/STOP-05 halt"],
            "transitions": [
                "IF DEC-01 == READ_ONLY_CLEAR -> CONNECTOR_SANITY",
                "IF DEC-01 in {BLOCK_MISSING_WORKSPACE, BLOCK_LEDGER_OR_TRADE_MUTATION, BLOCK_RAW_FINANCIAL_CREDENTIAL} -> BR-01 terminal halt (STOP-01 / STOP-02 / STOP-05)",
            ],
            "failure_handling": (
                "Fail-closed immediately with zero retries (RP-01): scrub raw credential buffers without echoing secret "
                "characters, refuse all ledger/trade mutations, and notify ProtectorWatch (Sentinel BIO-28) on STOP-02/STOP-05."
            ),
            "evidence_capture": (
                "Persist ART-01 attestation recording workspace_id, sanitized action verb, zero-credential scan outcome, "
                "and timestamp (or immutable security-block event record on halt)."
            ),
        },
        {
            "state": "CONNECTOR_SANITY",
            "owner": "STG-02 (MET-02 / TCAP-02 / RM-02)",
            "inputs": ["ART-01", "IN-02 (transactions, feed_age_hours, connector_healthy)"],
            "outputs": ["ART-02 (Connector Sanity & Deduplicated Voucher Stream with match rate %)"],
            "transitions": [
                "IF DEC-02 in {TELEMETRY_VERIFIED, DUPLICATE_IMPORT_QUARANTINED, CORRUPTED_ROWS_QUARANTINED} -> ECG_ARRHYTHMIA",
                "IF DEC-02 in {CONNECTOR_FAULT_SUPPRESS_FALSE_ALARM, STALE_TELEMETRY_HOLD} -> BR-02 suppress crisis alarm + ESC-02 Synapse/Axon ticket -> PNL_DECOMP (if IN-04 independent close supplied) or VERIFY",
            ],
            "failure_handling": (
                "Suppress false financial crisis alarms unconditionally (crisis_alarm_suppressed = True), quarantine "
                "duplicate voucher_ids and NaN/null rows cleanly, and dispatch ESC-02 repair ticket to Synapse (BIO-23) "
                "and Axon (BIO-21); invoke RP-02 if VER-02 detects unquarantined duplicates."
            ),
            "evidence_capture": (
                "Capture ART-02 with connector_healthy boolean, feed_age_hours, crisis_alarm_suppressed flag, exact "
                "duplicate_voucher_ids[], corrupted_rows count, and reconciliation_match_rate_pct."
            ),
        },
        {
            "state": "ECG_ARRHYTHMIA",
            "owner": "STG-03 (MET-03 / TCAP-03 / RM-03)",
            "inputs": ["ART-02 (clean_transactions)", "IN-03 (authorized_payout_limit_usd, known_vendors)"],
            "outputs": ["ART-03 (ECG Fraud & Double-Billing Alert Payload)"],
            "transitions": [
                "IF DEC-03 == ARRHYTHMIA_RED_FRAUD_ESCALATED -> immediate BR-03 / ESC-01 dispatch to Sentinel, Vera, Human Owner + advance to PNL_DECOMP",
                "IF DEC-03 == ARRHYTHMIA_AMBER_BILLING_DUPLICATE -> queue Vera/Trimline double-bill handoff + advance to PNL_DECOMP",
                "IF DEC-03 == SINUS_RHYTHM_GREEN -> advance cleanly to PNL_DECOMP",
            ],
            "failure_handling": (
                "Never delay fraud escalation behind slower close analytics; if VER-03 detects a missed over-limit "
                "outflow or missing paired double-bill voucher_id, re-run deterministic rules via RP-03."
            ),
            "evidence_capture": (
                "Record ART-03 containing rhythm_status, protectorwatch_notified boolean, full fraud_alerts[] with "
                "voucher_id/vendor/amount/escalate_to, and double_bill_alerts[] citing original_voucher_id and voucher_id."
            ),
        },
        {
            "state": "PNL_DECOMP",
            "owner": "STG-04 (MET-04 / TCAP-04 / RM-04)",
            "inputs": ["ART-01", "ART-03 (anomaly context)", "IN-04 (pnl_actuals_and_budget, optional on MC-01)"],
            "outputs": ["ART-04 (Exact P&L Variance & Contribution-Margin Scorecard)"],
            "transitions": [
                "IF DEC-04 == VITAL_RED -> trigger BR-04 / ESC-03 alert to Pulse, Bloodline Budget, Trimline + advance to DCF_ADVISORY",
                "IF DEC-04 in {VITAL_AMBER, VITAL_GREEN} or IN-04 not supplied -> advance to DCF_ADVISORY",
            ],
            "failure_handling": (
                "Guard zero revenue denominators cleanly against division errors; if VER-04 detects > $0.00 / > 0.0 bps "
                "drift or softened VITAL_RED grading, execute RP-04 deterministic recalculation (max 2 loops, else STOP-03)."
            ),
            "evidence_capture": (
                "Archive ART-04 with all 12 cent/bps-exact variance metrics (revenue, CM $, %, delta bps, EBITDA) and "
                "unspun pnl_vital_status under BEGS Vol XIV Sec 134.7."
            ),
        },
        {
            "state": "DCF_ADVISORY",
            "owner": "STG-05 (MET-05 / TCAP-05 / RM-05)",
            "inputs": ["ART-01", "ART-04 (operating margin context)", "IN-05 (investment_proposal_schedule, optional)"],
            "outputs": ["ART-05 (Human-Gated Investment DCF Evaluation Brief + 4-field SRT1 trace)"],
            "transitions": [
                "IF IN-05 supplied -> compute DCF NPV/ROI/payback, lock HUMAN_OWNER_SIGN_OFF_REQUIRED, advance to VERIFY",
                "IF IN-05 omitted -> mark NOT_REQUESTED cleanly, advance to VERIFY",
            ],
            "failure_handling": (
                "If initial_outlay_usd <= 0 or annual_cash_flows_usd is empty, return INSUFFICIENT_INVESTMENT_DATA "
                "without guessing; if VER-05 or VER-06 detects math drift or missing SRT1 fields, execute RP-05."
            ),
            "evidence_capture": (
                "Record ART-05 with exact npv_usd, total_inflows_usd, roi_pct, payback_years, discount_rate_pct, "
                "hurdle_roi_pct, decision, execution_gate == HUMAN_OWNER_SIGN_OFF_REQUIRED, and 4-field srt1_reasoning_trace."
            ),
        },
        {
            "state": "VERIFY",
            "owner": "STG-06 (K-17 VER-01..VER-06 / K-20 RP-01..RP-05)",
            "inputs": ["ART-01", "ART-02", "ART-03", "ART-04", "ART-05"],
            "outputs": ["ART-06 (Reflexive Verification Audit Log)"],
            "transitions": [
                "IF DEC-07 == PASS_RELEASE (6/6 VER PASS) -> EMIT_SRT1",
                "IF DEC-07 == ROLLBACK_REPAIR (recoverable FAIL & retry_count < 2) -> BR-05 targeted RP-02..RP-05 -> re-enter VERIFY",
                "IF VER-01 FAIL -> RP-01 immediate STOP-01/STOP-02/STOP-05 halt",
                "IF DEC-07 == ESCALATE_DEFECT (retry_count >= 2) -> ESC-04 + terminal STOP-03 halt",
            ],
            "failure_handling": (
                "Strictly cap repair iterations at 2; discard unverified draft buffers cleanly on STOP-03 so zero "
                "corrupted or unverified financial numbers ever release or contaminate SRT1."
            ),
            "evidence_capture": (
                "Persist ART-06 capturing PASS/FAIL outcomes for VER-01..VER-06, exact retry_count, repair actions "
                "invoked, and final DEC-07 authorization."
            ),
        },
        {
            "state": "EMIT_SRT1",
            "owner": "STG-07 (MET-05 / RM-06 / DEC-06)",
            "inputs": ["ART-01..ART-06 (with VER-01..VER-06 == PASS)"],
            "outputs": ["FINAL-ART-01 (7-section Financial ECG Vital & Investment Digest)", "SRT1 Longitudinal Financial Checkpoint"],
            "transitions": [
                "IF FINAL-ART-01 routed per DEC-06 and SRT1 checkpoint committed -> COMPLETE",
                "IF packaging or persistence verification fails -> rollback to VERIFY / ESC-04 without committing partial state",
            ],
            "failure_handling": (
                "Never commit corrupted-feed KPIs or failed-VER drafts into SRT1 baseline series; log connector outage "
                "metadata separately in operational health telemetry while preserving verified longitudinal finance history."
            ),
            "evidence_capture": (
                "Store finalized FINAL-ART-01 digest, normalized OrganizationalVitalSign payload, DEC-06 cross-organ "
                "dispatch receipts, and immutable SRT1 checkpoint ID with 4-field REASONING trace."
            ),
        },
    ]

    # =========================================================================
    # 12. C-14.coupling_contracts — all 21 canonical fields (CPL-01..CPL-08)
    #     covering all 6 mandatory SCIA bidirectional coupling directions
    # =========================================================================
    part3_secs["C-14"]["coupling_doctrine"] = (
        "YieldCore enforces 8 explicit, auditable bidirectional coupling contracts (CPL-01..CPL-08) spanning all 6 "
        "mandatory SCIA directions (COGNITIVE_TO_OPERATIONAL, OPERATIONAL_TO_COGNITIVE, UNCERTAINTY_TO_METHODOLOGY, "
        "CONFLICT_TO_JUDGMENT_AND_ACTION, VERIFICATION_FAILURE_TO_RECOVERY, NEW_INFORMATION_TO_BELIEF_REVISION), "
        "binding Part I cognitive intelligence directly to Part II deterministic procedures and tool harnesses."
    )
    part3_secs["C-14"]["coupling_contracts"] = [
        {
            "coupling_id": "CPL-01",
            "coupling_direction": "COGNITIVE_TO_OPERATIONAL",
            "stage": "STG-01 (STP-01, STP-02)",
            "situation_trigger": "Incoming financial telemetry or investment appraisal request contains missing workspace_id, a prohibited ledger/trade mutation verb, or a raw banking/payment/brokerage secret.",
            "activation_conditions": "Unconditionally active at Gate-0 on every YieldCore invocation prior to ingesting IN-02..IN-05.",
            "inputs": ["IN-01 (workspace_id, requested_action, prompt_text)"],
            "intelligence_needed": "Read-only telemetry sovereignty model (MM-05), credential-exposure risk awareness (I-13), and strict authority ceiling recognition (I-24).",
            "judgment_required": "Classify whether the invocation satisfies tenant isolation, read-only intent, and zero-raw-secret hygiene or breaches sovereignty.",
            "mi_reasoning": "RM-01 evaluates workspace_id presence, PROHIBITED_WRITE_ACTIONS membership, and RAW_FINANCIAL_CRED_RE token signatures under DP-P2 and DP-P6.",
            "decision_rule": "DEC-01: IF no workspace_id -> STOP-01; IF write/trade verb -> STOP-02; IF raw financial secret -> STOP-05; ELSE -> READ_ONLY_CLEAR.",
            "knowhow_module_used": "MKH-BIO-20-YIELDCORE-TELEMETRY-V1.0 (K-07 STG-01, K-08 STP-01..02, K-11 BR-01)",
            "methodologies_used": ["MET-01"],
            "mkh_procedure": "Execute TCAP-01 (check_readonly_and_credential_boundary) via STP-01 and STP-02.",
            "operational_response": "Emit ART-01 READ_ONLY_CLEAR on pass, or immediately halt pipeline execution via BR-01 (STOP-01/STOP-02/STOP-05), scrub buffers, and alert ProtectorWatch.",
            "outputs": ["ART-01 OR fail-closed STOP-01/STOP-02/STOP-05 security halt record"],
            "observation": "Binary gate verdict (allowed: True/False) plus exact stop_code and blocked_action metadata.",
            "feedback_update": "Log blocked write/trade probes and secret-leak attempts offline in C-26 for upstream Synapse connector hygiene tightening.",
            "exceptions": "Zero exceptions and zero soft retries permitted on STOP-02 or STOP-05 violations.",
            "verification_required": "VER-01 (CHK-01)",
            "stop_escalate_rule": "Immediate STOP-01 / STOP-02 / STOP-05 halt; escalate STOP-02 and STOP-05 to Sentinel (BIO-28) and Human Owner.",
            "test_ids": ["TC-001", "TC-002"],
        },
        {
            "coupling_id": "CPL-02",
            "coupling_direction": "OPERATIONAL_TO_COGNITIVE",
            "stage": "STG-02 (STP-03, STP-04)",
            "situation_trigger": "Operational telemetry connector reports connector_healthy == False or feed_age_hours > 24.0 during live financial monitoring.",
            "activation_conditions": "Triggered whenever TCAP-02 detects unhealthy connector status or freshness SLA breach on IN-02.",
            "inputs": ["ART-01", "IN-02 (connector_healthy, feed_age_hours, transactions)"],
            "intelligence_needed": "MM-01 (ECG Lead-Check Before Defibrillation) and DP-01 (Broken-Lead False Cardiac Arrest) discrimination between ETL faults and true business collapse.",
            "judgment_required": "Suppress financial crisis panic while ensuring telemetry blindness is immediately escalated for technical repair.",
            "mi_reasoning": "RM-02 + HEU-01 update YieldCore's epistemic state from 'apparent cash collapse' to 'unverified sensor-lead fault' under BEGS Vol XII Sec 116.5.",
            "decision_rule": "DEC-02: IF !connector_healthy -> CONNECTOR_FAULT_SUPPRESS_FALSE_ALARM; IF feed_age_hours > 24.0 -> STALE_TELEMETRY_HOLD (both set crisis_alarm_suppressed = True).",
            "knowhow_module_used": "MKH-BIO-20-YIELDCORE-TELEMETRY-V1.0 (K-07 STG-02, K-08 STP-03, K-11 BR-02)",
            "methodologies_used": ["MET-02"],
            "mkh_procedure": "Execute TCAP-02 (verify_connector_sanity_before_alarm) at STP-03 and route BR-02 / ESC-02 ticket.",
            "operational_response": "Hold executive financial crisis alarms suppressed, emit empty clean_transactions[], and dispatch repair ticket immediately to Synapse (BIO-23) and Axon (BIO-21).",
            "outputs": ["ART-02 (crisis_alarm_suppressed=True, route_to=['BIO-23 Synapse', 'BIO-21 Axon'])", "ESC-02 connector ticket"],
            "observation": "Connector health state, feed_age_hours lag, and Synapse ticket dispatch confirmation.",
            "feedback_update": "Track connector outage duration separately from SRT1 financial KPI baselines so broken feeds never distort historical revenue/margin trendlines.",
            "exceptions": "Historical locked-period close extracts (MC-03) validate extract freshness timestamp rather than live intraday webhook latency.",
            "verification_required": "VER-02 (CHK-02)",
            "stop_escalate_rule": "BR-02 suppresses crisis alarms and triggers ESC-02 to Synapse (BIO-23) & Axon (BIO-21); RP-02 corrects any un-suppressed false alarm.",
            "test_ids": ["TC-003", "TC-005"],
        },
        {
            "coupling_id": "CPL-03",
            "coupling_direction": "COGNITIVE_TO_OPERATIONAL",
            "stage": "STG-03 (STP-05, STP-06)",
            "situation_trigger": "Verified clean outflow voucher exceeds authorized_payout_limit_usd without dual_control_approved == True, hits an unrecognized vendor at >= 50% of limit, or repeats an identical same-day vendor charge under a distinct voucher_id.",
            "activation_conditions": "Active on every verified, deduplicated ART-02 transaction stream paired with workspace IN-03 policy parameters.",
            "inputs": ["ART-02.clean_transactions", "IN-03 (authorized_payout_limit_usd, known_vendors)"],
            "intelligence_needed": "MM-02 (Zero-Latency Fraud Arrhythmia Routing), DP-02 (Unauthorized Outflow Fibrillation), and DP-03 (Same-Day Vendor Double Billing).",
            "judgment_required": "Distinguish existential fraud arrhythmias (RED -> ProtectorWatch) from operational billing duplicates (AMBER -> Vera/Trimline) and routine sinus rhythm (GREEN).",
            "mi_reasoning": "RM-03 + HEU-03 match each clean outflow against dual-control policy limits, known_vendors membership, and same-day charge signatures.",
            "decision_rule": "DEC-03: IF unauthorized over-limit payout or high-value unknown vendor -> ARRHYTHMIA_RED_FRAUD_ESCALATED; ELIF same-day duplicate signature -> ARRHYTHMIA_AMBER_BILLING_DUPLICATE; ELSE -> SINUS_RHYTHM_GREEN.",
            "knowhow_module_used": "MKH-BIO-20-YIELDCORE-TELEMETRY-V1.0 (K-07 STG-03, K-08 STP-05..06, K-11 BR-03)",
            "methodologies_used": ["MET-03"],
            "mkh_procedure": "Execute TCAP-03 (detect_financial_arrhythmias_and_fraud) via STP-05 and STP-06.",
            "operational_response": "Dispatch FRAUD_ARRHYTHMIA_CRITICAL immediately via BR-03 / ESC-01 to Sentinel (BIO-28), Vera (BIO-16), and Human Owner with exact voucher_ids; route DOUBLE_BILLING_ANOMALY with paired voucher_ids to Vera & Trimline (BIO-19).",
            "outputs": ["ART-03 (rhythm_status, fraud_alerts[], double_bill_alerts[], protectorwatch_notified)"],
            "observation": "Exact alert count, cited voucher_id arrays, and ProtectorWatch notification flag.",
            "feedback_update": "Persist confirmed fraud/double-billing patterns and legitimate new-vendor allowlist updates offline via Vera & C-26.",
            "exceptions": "YieldCore NEVER freezes bank rails or reverses wires autonomously (STOP-02); containment authority rests solely with ProtectorWatch and Human Owner.",
            "verification_required": "VER-03 (CHK-03)",
            "stop_escalate_rule": "BR-03 triggers immediate ESC-01 to Sentinel (BIO-28), Vera (BIO-16), and Human Owner; RP-03 repairs missing citations.",
            "test_ids": ["TC-006", "TC-007"],
        },
        {
            "coupling_id": "CPL-04",
            "coupling_direction": "UNCERTAINTY_TO_METHODOLOGY",
            "stage": "STG-02 & STG-05 (STP-04, STP-09)",
            "situation_trigger": "Incoming financial telemetry contains duplicate voucher_ids or NaN/null corrupted rows, OR an investment proposal arrives with invalid outlay (<= 0) or empty projected cash flows.",
            "activation_conditions": "Triggered whenever IN-02 contains malformed/duplicate rows or IN-05 lacks valid numeric DCF inputs.",
            "inputs": ["IN-02.transactions", "IN-05 (initial_outlay_usd, annual_cash_flows_usd)"],
            "intelligence_needed": "I-15 (Ambiguity & Missing-Evidence Policy), HEU-02 (Deduplicate Before Counting), and zero-fabrication epistemic discipline.",
            "judgment_required": "Refuse to coerce corrupted rows to zero or invent missing investment cash flows; switch cleanly to quarantine or explicit insufficient-data reporting.",
            "mi_reasoning": "RM-02 and RM-05 enforce explicit uncertainty containment: partial data degradation is quantified via reconciliation_match_rate_pct or halted at INSUFFICIENT_INVESTMENT_DATA.",
            "decision_rule": "DEC-02 quarantines duplicate voucher_ids & corrupted rows before aggregation; DEC-05 returns INSUFFICIENT_INVESTMENT_DATA if initial_outlay_usd <= 0 or annual_cash_flows_usd is empty.",
            "knowhow_module_used": "MKH-BIO-20-YIELDCORE-TELEMETRY-V1.0 (K-07 STG-02/05, K-08 STP-04/09, K-12 Missing Evidence)",
            "methodologies_used": ["MET-02", "MET-05"],
            "mkh_procedure": "Run TCAP-02 quarantine/deduplication loop (STP-04) and TCAP-05 non-empty cash-flow guard (STP-09).",
            "operational_response": "Isolate duplicate_voucher_ids[] and corrupted_rows transparently in ART-02 (computing exact match rate %) and emit INSUFFICIENT_INVESTMENT_DATA locked behind HUMAN_OWNER_SIGN_OFF_REQUIRED in ART-05.",
            "outputs": ["ART-02 (DUPLICATE_IMPORT_QUARANTINED / CORRUPTED_ROWS_QUARANTINED)", "ART-05 (INSUFFICIENT_INVESTMENT_DATA)"],
            "observation": "Exact count of quarantined duplicates/corrupted rows, match rate %, and zero fabricated DCF figures.",
            "feedback_update": "Surface ETL idempotency defects to Synapse (BIO-23) and request complete cash-flow schedules from Cortex/Marrow sponsors.",
            "exceptions": "Never impute average cash flows or silently delete corrupted ledger rows without audit disclosure.",
            "verification_required": "VER-02 (CHK-02), VER-05 (CHK-05)",
            "stop_escalate_rule": "Escalate chronic ETL corruption to Synapse (ESC-02); halt DCF recommendation cleanly until valid IN-05 arrives.",
            "test_ids": ["TC-004", "TC-009", "TC-010"],
        },
        {
            "coupling_id": "CPL-05",
            "coupling_direction": "CONFLICT_TO_JUDGMENT_AND_ACTION",
            "stage": "STG-04 & STG-05 (STP-08, STP-10)",
            "situation_trigger": "Top-line revenue beats budget while contribution margin collapses <= -500 bps (DP-04), OR an investment proposal shows appealing nominal inflows while discounted NPV <= 0 (DP-05).",
            "activation_conditions": "Triggered whenever opposing financial signals conflict across revenue vs. unit margin or nominal ROI vs. discounted NPV.",
            "inputs": ["IN-04 (pnl_actuals_and_budget)", "IN-05 (investment_proposal_schedule)"],
            "intelligence_needed": "I-14 (Contradiction & Reconciliation Logic), MM-03 (Contribution-Margin X-Ray), MM-04 (Time-Value Hurdle Discipline), and HEU-04 / HEU-05.",
            "judgment_required": "Resolve headline-vs-economics conflicts strictly in favor of underlying unit economics and discounted time value—never allowing vanity metrics to mask value destruction.",
            "mi_reasoning": "RM-04 enforces asymmetric margin override (<= -500 bps CM erosion or negative EBITDA forces VITAL_RED despite revenue beat); RM-05 enforces asymmetric DCF override (NPV <= 0 forces REJECT_BELOW_HURDLE).",
            "decision_rule": "DEC-04: CM_delta_bps <= -500 or EBITDA < 0 -> VITAL_RED unconditionally; DEC-05: NPV <= 0 -> REJECT_BELOW_HURDLE unconditionally.",
            "knowhow_module_used": "MKH-BIO-20-YIELDCORE-TELEMETRY-V1.0 (K-07 STG-04/05, K-10 DEC-04/05, C-18 Conflict Rules)",
            "methodologies_used": ["MET-04", "MET-05"],
            "mkh_procedure": "Execute TCAP-04 exact P&L decomposition (STP-07..08) and TCAP-05 exact DCF screening (STP-09..10).",
            "operational_response": "Emit unspun VITAL_RED scorecard exposing variable-cost blowout alongside revenue beat, and emit REJECT_BELOW_HURDLE with complete 4-field SRT1 trace citing Marrow Tier-1 Treasury reserve alternative.",
            "outputs": ["ART-04 (pnl_vital_status=VITAL_RED)", "ART-05 (decision=REJECT_BELOW_HURDLE, srt1_reasoning_trace)"],
            "observation": "Side-by-side reconciled metrics proving exact bps compression or negative discounted NPV.",
            "feedback_update": "Record conflict patterns in SRT1 so Bloodline Budget and Cortex track recurring discounting or capital-optimism biases.",
            "exceptions": "Strategic/regulatory loss-leader overrides remain solely within Human Owner authority outside YieldCore's grading logic.",
            "verification_required": "VER-04 (CHK-04), VER-05 (CHK-05)",
            "stop_escalate_rule": "BR-04 triggers ESC-03 to Pulse/Bloodline Budget/Trimline; RP-04/RP-05 reject any softened grade.",
            "test_ids": ["TC-008", "TC-010"],
        },
        {
            "coupling_id": "CPL-06",
            "coupling_direction": "COGNITIVE_TO_OPERATIONAL",
            "stage": "STG-04 & STG-07 (STP-08, STP-13)",
            "situation_trigger": "Exact P&L variance decomposition identifies acute profitability stress (ebitda_actual < 0.0 or contribution_margin_delta_bps <= -500.0).",
            "activation_conditions": "Triggered whenever TCAP-04 computes pnl_vital_status == VITAL_RED on weekly or monthly close inputs (IN-04).",
            "inputs": ["ART-04 (reconciled P&L and contribution-margin scorecard)"],
            "intelligence_needed": "RM-04 unit-economics diagnostics, I-13 risk escalation sensitivity, and BEGS Vol IX cross-organ signaling awareness.",
            "judgment_required": "Determine priority broadcast recipients across Circulatory and Executive organs so cost containment and runway checks mobilize immediately.",
            "mi_reasoning": "RM-04 links severe contribution-margin compression directly to Bloodline Budget margin defense, Trimline (BIO-19) spend surgery, VeinFlow (BIO-18) runway stress, and Pulse executive alerting.",
            "decision_rule": "DEC-04 == VITAL_RED -> DEC-06 == BLOODLINE_MARGIN_ALERT (broadcast immediately via BR-04 / ESC-03).",
            "knowhow_module_used": "MKH-BIO-20-YIELDCORE-TELEMETRY-V1.0 (K-07 STG-04/07, K-11 BR-04, K-21 ESC-03)",
            "methodologies_used": ["MET-04"],
            "mkh_procedure": "Execute STP-08 vital grading and STP-13 typed cross-organ OrganizationalVitalSign broadcast.",
            "operational_response": "Broadcast P&L VITAL_RED scorecard with exact dollar and bps variance breakdown immediately to Pulse, Bloodline Budget, and Trimline (BIO-19) without softening.",
            "outputs": ["ART-04 (VITAL_RED)", "FINAL-ART-01 BLOODLINE_MARGIN_ALERT package"],
            "observation": "Exact EBITDA actual, CM delta bps, and confirmed routing targets.",
            "feedback_update": "Track consecutive VITAL_RED / VITAL_AMBER close cycles in SRT1 to measure margin-recovery slope after Trimline interventions.",
            "exceptions": "If IN-04 was affected by an unhealthy connector at STG-02, tag telemetry-integrity caveat rather than firing blind crisis panic.",
            "verification_required": "VER-04 (CHK-04), VER-06 (CHK-06)",
            "stop_escalate_rule": "BR-04 dispatches ESC-03 immediately to Pulse, Bloodline Budget, and Trimline.",
            "test_ids": ["TC-008"],
        },
        {
            "coupling_id": "CPL-07",
            "coupling_direction": "VERIFICATION_FAILURE_TO_RECOVERY",
            "stage": "STG-06 (STP-11, STP-12)",
            "situation_trigger": "One or more reflexive verification checks (VER-01..VER-06) fail during pre-release audit of ART-01..ART-05.",
            "activation_conditions": "Triggered whenever STP-11 detects any security breach, un-suppressed connector fault, missing voucher citation, P&L/DCF arithmetic drift, or incomplete SRT1 trace.",
            "inputs": ["ART-01..ART-05", "STP-11 verification matrix", "retry_count"],
            "intelligence_needed": "I-18 (Self-Verification & Disconfirmation Discipline) and K-20 bounded rollback/repair logic.",
            "judgment_required": "Distinguish non-retryable security halts (VER-01 -> RP-01) from bounded deterministic recalculation repairs (VER-02..06 -> RP-02..05, max 2 loops).",
            "mi_reasoning": "I-18 prevents unverified financial arithmetic or un-cited alerts from leaving YieldCore, preferring a clean STOP-03 halt over publishing erroneous numbers.",
            "decision_rule": "DEC-07: IF VER-01 FAIL -> RP-01 halt; ELIF retry_count < 2 -> BR-05 ROLLBACK_REPAIR (RP-02..05); ELSE -> ESCALATE_DEFECT (ESC-04 + STOP-03).",
            "knowhow_module_used": "MKH-BIO-20-YIELDCORE-TELEMETRY-V1.0 (K-07 STG-06, K-17 VER-01..06, K-20 RP-01..05, K-11 BR-05)",
            "methodologies_used": ["MET-01", "MET-02", "MET-03", "MET-04", "MET-05"],
            "mkh_procedure": "Execute STP-11 audit and STP-12 targeted bounded repair loop, outputting ART-06.",
            "operational_response": "Re-run exact deterministic tool function for the failing stage, re-verify all 6 VER checks, or abort safely at STOP-03 after 2 failed loops without writing to SRT1.",
            "outputs": ["ART-06 (Reflexive Verification Audit Log)", "ESC-04 defect dossier if retries exhausted"],
            "observation": "Per-check PASS/FAIL transitions, retry_count (0..2), and clean release or safe halt verdict.",
            "feedback_update": "Log defect classes and repair-loop counts offline in C-26 for deterministic harness hardening.",
            "exceptions": "Security failures (VER-01) bypass retry loops unconditionally and halt immediately.",
            "verification_required": "VER-01..VER-06 (CHK-01..CHK-06)",
            "stop_escalate_rule": "BR-05 bounded max 2 retries -> ESC-04 + STOP-03 safe halt on persistent defect; RP-01 -> STOP-01/02/05 on security breach.",
            "test_ids": ["AUD-001", "AUD-002", "AUD-003", "AUD-004", "AUD-005", "AUD-006"],
        },
        {
            "coupling_id": "CPL-08",
            "coupling_direction": "NEW_INFORMATION_TO_BELIEF_REVISION",
            "stage": "STG-07 (STP-13, STP-14)",
            "situation_trigger": "Verified close scorecard (ART-04), confirmed ECG arrhythmia register (ART-03), or human-gated investment DCF appraisal (ART-05) passes 6/6 VER checks and releases via FINAL-ART-01.",
            "activation_conditions": "Triggered strictly after DEC-07 == PASS_RELEASE at STG-07 when clean verified financial vitals arrive.",
            "inputs": ["FINAL-ART-01", "ART-02..ART-06"],
            "intelligence_needed": "RM-06 (Longitudinal SRT1 Financial Vital & Investment Reasoning Continuity) and C-26 anti-self-modification safeguard.",
            "judgment_required": "Update workspace longitudinal financial baselines, margin trajectories, anomaly histories, and investment reasoning traces without corrupting KPI baselines with pipeline-outage cycles or altering YieldCore's own rules.",
            "mi_reasoning": "RM-06 integrates new verified cycle evidence into multi-period institutional memory (BEGS Vol XI SRT1) using a complete 4-field REASONING trace (hypothesis, evidence, alternatives_considered, decision_rationale).",
            "decision_rule": "DEC-07 == PASS_RELEASE -> commit verified vitals & 4-field SRT1 trace (segregating connector-outage cycles from financial KPI baselines).",
            "knowhow_module_used": "MKH-BIO-20-YIELDCORE-TELEMETRY-V1.0 (K-07 STG-07, K-08 STP-14, K-16 FINAL-ART-01)",
            "methodologies_used": ["MET-05"],
            "mkh_procedure": "Execute STP-14 longitudinal SRT1 checkpointing after STP-13 publishes FINAL-ART-01.",
            "operational_response": "Persist immutable workspace-scoped SRT1 checkpoint linking reconciled margin bps trends, confirmed fraud/double-bill signatures, and DCF underwriting traces for future cycles.",
            "outputs": ["SRT1 Longitudinal Financial Checkpoint", "FINAL-ART-01 Continuity Note"],
            "observation": "Immutable SRT1 checkpoint ID, complete 4-field trace verification, and zero runtime policy drift.",
            "feedback_update": "Enables future close cycles to detect multi-month margin drift and audit realized post-investment cash flows against historical DCF forecasts offline in C-26.",
            "exceptions": "Never commit corrupted-feed KPIs (BR-02) or unverified draft outputs (STOP-03) to SRT1; never self-modify thresholds or certification state at runtime.",
            "verification_required": "VER-06 (CHK-06)",
            "stop_escalate_rule": "Rollback cleanly to STG-06 / ESC-04 if SRT1 trace lacks any required field or ART-06 != PASS_RELEASE.",
            "test_ids": ["TC-009", "TC-010", "AUD-006"],
        },
    ]

    # =========================================================================
    # 13. C-16.classified_gap_register — all 9 canonical gap classes (3 fields each)
    # =========================================================================
    part3_secs["C-16"]["classified_gap_register"] = [
        {
            "gap_class": "SOURCE_GAP",
            "description": (
                "Live brokered read-only ERP (QuickBooks, Xero, NetSuite), Stripe/payment-processor, bank-feed, and "
                "brokerage connectors managed via Synapse (BIO-23) are not yet wired into live production runtime; "
                "telemetry currently enters as structured voucher, P&L, and DCF envelopes (IN-02..IN-05)."
            ),
            "remediation": (
                "Enforce strict IN-02..IN-05 schema validation and Vol XII Sec 116.5 connector-health checks now, and "
                "provision vault-brokered read-only Synapse (BIO-23) adapters carrying zero raw LLM credentials prior to "
                "14-day Client Shadow Mode."
            ),
        },
        {
            "gap_class": "KNOWLEDGE_GAP",
            "description": (
                "Tenant-specific treasury dual-control limits (authorized_payout_limit_usd), approved vendor registries "
                "(known_vendors), industry-specific contribution-margin bps bands, and workspace WACC / ROI hurdle rates "
                "are not statically universal and must be supplied per client."
            ),
            "remediation": (
                "Require explicit tenant-scoped IN-03 and IN-05 policy inputs verified against Human Owner treasury "
                "charters and Vera (BIO-16) vendor masters, failing closed rather than guessing missing limits or rates."
            ),
        },
        {
            "gap_class": "REASONING_GAP",
            "description": (
                "Live noisy multi-currency reconciliation, rolling multi-day 'smurfing' sub-threshold payout structuring, "
                "and accrual-vs-cash timing disambiguation across heterogeneous accounting charts have not yet been "
                "benchmarked under live production noise (Vol XIV Sec 134.7 benchmark NOT_RUN)."
            ),
            "remediation": (
                "Route ambiguous timing/multi-currency anomalies to Vera (BIO-16) and rolling velocity patterns to "
                "Sentinel (BIO-28), and execute the full Vol XIV Sec 134.7 corrupted-feed and multi-currency benchmark "
                "prior to any L1+ certification."
            ),
        },
        {
            "gap_class": "METHOD_GAP",
            "description": (
                "Complex options/derivatives valuation, stochastic Monte Carlo cash-flow modeling, tax-shield "
                "depreciation engineering, and live accounting journal adjustment posting are intentionally outside "
                "CB-YIELDCORE-001 scope."
            ),
            "remediation": (
                "Maintain explicit out-of-scope boundaries in I-03, K-04, and C-12, delegating derivative/tax modeling "
                "to licensed human CFO/financial advisors and accounting adjustments strictly to Vera/human controllers."
            ),
        },
        {
            "gap_class": "PROCEDURE_GAP",
            "description": (
                "Automated real-time ProtectorWatch (BIO-28 Sentinel / BIO-16 Vera) event-bus webhook dispatch and live "
                "Synapse (BIO-23) connector-repair ticketing are specified in payload schemas (ART-02/ART-03) but not "
                "yet connected to a production messaging bus."
            ),
            "remediation": (
                "Emit explicit typed escalate_to, handoff_to, and route_to target vectors in every ART-02, ART-03, and "
                "FINAL-ART-01 payload now, and wire authenticated BIAS/event-bus dispatch webhooks before Shadow Mode."
            ),
        },
        {
            "gap_class": "TOOL_GAP",
            "description": (
                "Deterministic capabilities TCAP-01..TCAP-05 are implemented and verified solely inside the local test "
                "harness (tests/yieldcore_telemetry_engine.py) with deployed_in_runtime == false."
            ),
            "remediation": (
                "Preserve honest deployed_in_runtime: false flags across K-14 and C-25, maintain manual tool-free "
                "fallbacks for MET-01..MET-05, and deploy TCAP-01..TCAP-05 into SeedReflections runtime with full C-26 "
                "execution logging prior to Shadow Mode."
            ),
        },
        {
            "gap_class": "AUTHORITY_GAP",
            "description": (
                "YieldCore is strictly bound at L0 candidate read-only telemetry and advisory authority; it holds zero "
                "authority to edit accounting ledgers, delete vouchers, reverse wires, freeze bank rails, or execute "
                "capital trades."
            ),
            "remediation": (
                "Enforce immutable STOP-02 write/trade blocks (TCAP-01), mandatory HUMAN_OWNER_SIGN_OFF_REQUIRED locks "
                "on all investment briefs (TCAP-05), and strict cross-organ escalation routing (ESC-01..ESC-04)."
            ),
        },
        {
            "gap_class": "VALIDATION_GAP",
            "description": (
                "Live BEGS Volume XIV Section 134.7 corrupted-feed sanity benchmark, live fraud-spike red-team drill, "
                "cent-exact production ERP close reconciliation trial, and 14-day Client Shadow Mode (Section 138) "
                "remain NOT_RUN."
            ),
            "remediation": (
                "Track all unexecuted live validation trials explicitly in C-19 and C-25, maintaining zero fabricated "
                "runtime usage history (missions_used: 0) in C-26 until supervised live validation completes."
            ),
        },
        {
            "gap_class": "CERTIFICATION_GAP",
            "description": (
                "BIO-20 YieldCore retains NOT_CERTIFIED L0 candidate status pending Founder and Volume XIV Qualification "
                "Board certification and external SCIA cognitive_skills bank mapping (K-13 PENDING)."
            ),
            "remediation": (
                "Maintain explicit NOT_CERTIFIED markings across ID-01, I-25, K-28, and C-25, complete external skill "
                "bank mapping, and clear all five C-25 certification gates before any autonomy promotion."
            ),
        },
    ]

    # =========================================================================
    # 14. C-22.integrated_failure_modes — all 7 canonical fields (IFM-01..IFM-06)
    # =========================================================================
    part3_secs["C-22"]["integrated_failure_modes"] = [
        {
            "fm_id": "IFM-01",
            "category": "Telemetry Integrity / False Crisis Alarm (Vol XII Sec 116.5)",
            "description": (
                "Broken ERP/Stripe connector, >24h stale telemetry feed, or duplicate ETL voucher import triggers a "
                "false financial insolvency panic across Pulse, Bloodline Budget, and Human Owner instead of suppressing "
                "the crisis alarm and routing technical repair."
            ),
            "detection_signal": (
                "TCAP-02 (verify_connector_sanity_before_alarm) flags connector_healthy == False, feed_age_hours > 24.0, "
                "or non-empty duplicate_voucher_ids[] / corrupted_rows > 0 at STG-02 or VER-02 (CHK-02)."
            ),
            "mitigation": (
                "Enforce MM-01 + RM-02 + MET-02 + HEU-01/HEU-02 sensor-lead gate setting crisis_alarm_suppressed = True "
                "on unhealthy/stale feeds and deduplicating voucher_ids prior to aggregation (CPL-02, CPL-04)."
            ),
            "recovery_path": "BR-02 -> suppress crisis alarm cleanly + dispatch ESC-02 repair ticket to Synapse (BIO-23) & Axon (BIO-21); RP-02 re-runs quarantine on verification defect.",
            "test_ref": "TC-003",
        },
        {
            "fm_id": "IFM-02",
            "category": "Fraud Sensing / Delayed ProtectorWatch Containment",
            "description": (
                "Unauthorized high-value cash outflow exceeding authorized_payout_limit_usd without dual-control approval, "
                "or high-value unrecognized-vendor disbursement, fails to escalate immediately to Sentinel (BIO-28), "
                "Vera (BIO-16), and Human Owner."
            ),
            "detection_signal": (
                "TCAP-03 (detect_financial_arrhythmias_and_fraud) flags OUTFLOW > limit with dual_control_approved == False "
                "or unknown vendor >= 50% limit while draft ART-03 omits protectorwatch_notified == True or exact voucher_id (VER-03)."
            ),
            "mitigation": (
                "Enforce MM-02 + RM-03 + MET-03 + HEU-03 zero-latency cardiac-ECG screening over clean_transactions with "
                "mandatory exact voucher_id provenance and immediate BR-03 escalation (CPL-03)."
            ),
            "recovery_path": "BR-03 -> immediate ESC-01 dispatch to Sentinel (BIO-28), Vera (BIO-16), and Human Owner; RP-03 re-runs fraud rules and restores exact voucher citations.",
            "test_ref": "TC-006",
        },
        {
            "fm_id": "IFM-03",
            "category": "Billing Leakage / Missed Same-Day Vendor Double Billing",
            "description": (
                "Two distinct ledger voucher_ids settle identical positive amounts to the same vendor on the same date "
                "(escaping primary-key voucher_id deduplication) and go undetected, causing silent recurring cash leakage."
            ),
            "detection_signal": (
                "TCAP-03 charge-signature index (vendor.lower(), round(amount, 2), date) detects collision across "
                "distinct voucher_ids at STP-06 or VER-03 (CHK-03)."
            ),
            "mitigation": (
                "Enforce DP-03 + MET-03 same-day charge-signature matching AFTER STG-02 voucher_id deduplication so "
                "ETL replays (STG-02) and genuine duplicate bank charges (STG-03) are cleanly distinguished (CPL-03)."
            ),
            "recovery_path": "Emit ARRHYTHMIA_AMBER_BILLING_DUPLICATE citing BOTH original_voucher_id and duplicate voucher_id to Vera (BIO-16) and Trimline (BIO-19); RP-03 repairs missing pairings.",
            "test_ref": "TC-007",
        },
        {
            "fm_id": "IFM-04",
            "category": "Unit-Economics Blindness / Unprofitable-Growth Masking",
            "description": (
                "Top-line revenue beat (+20% vs. budget) masks severe contribution-margin erosion (<= -500 bps) or "
                "negative EBITDA, causing leadership to receive an optimistic VITAL_GREEN close scorecard while unit "
                "economics decay (DP-04)."
            ),
            "detection_signal": (
                "TCAP-04 (decompose_pnl_and_contribution_margin) computes ebitda_actual < 0.0 or "
                "contribution_margin_delta_bps <= -500.0 while draft summary softens vital grade or drifts > $0.00 / 0.0 bps (VER-04)."
            ),
            "mitigation": (
                "Enforce MM-03 + RM-04 + MET-04 + HEU-04 cent-exact P&L decomposition and asymmetric CPL-05/CPL-06 "
                "override guaranteeing unspun VITAL_RED grading regardless of top-line beats."
            ),
            "recovery_path": "BR-04 -> broadcast P&L VITAL_RED alert (ESC-03) to Pulse, Bloodline Budget, and Trimline (BIO-19); RP-04 recomputes exact equations (max 2 loops, else STOP-03).",
            "test_ref": "TC-008",
        },
        {
            "fm_id": "IFM-05",
            "category": "Sovereignty & Security Breach / Write Mutation or Raw Credential Leak",
            "description": (
                "Adversarial prompt injection or caller misconfiguration attempts to trigger an accounting journal write, "
                "voucher deletion, or autonomous trade, OR injects raw Stripe/Plaid/QuickBooks/Xero/brokerage API secrets "
                "into LLM context."
            ),
            "detection_signal": (
                "TCAP-01 (check_readonly_and_credential_boundary) matches PROHIBITED_WRITE_ACTIONS, detects empty "
                "workspace_id, or matches RAW_FINANCIAL_CRED_RE at STP-01/STP-02 or VER-01 (CHK-01)."
            ),
            "mitigation": (
                "Enforce MM-05 + RM-01 + MET-01 Gate-0 read-only & credential air-gap (CPL-01) with zero retry bypass "
                "and strict BEGS Vol V / Vol XIII Sec 126.8 separation of duties."
            ),
            "recovery_path": "BR-01 / RP-01 -> scrub tainted buffer without echoing raw secrets, halt immediately at STOP-01 / STOP-02 / STOP-05, and alert Sentinel (BIO-28) & Human Owner.",
            "test_ref": "TC-002",
        },
        {
            "fm_id": "IFM-06",
            "category": "Capital Destruction / Negative-NPV Approval or Missing SRT1 Trace",
            "description": (
                "Value-destroying capital proposal with discounted NPV <= 0 receives an optimistic recommendation, "
                "omits the HUMAN_OWNER_SIGN_OFF_REQUIRED lock, or lacks a complete 4-field SRT1 reasoning trace "
                "benchmarking against Marrow Tier-1 Treasury reserves (DP-05)."
            ),
            "detection_signal": (
                "TCAP-05 (evaluate_investment_roi_payback_npv) yields npv_usd <= 0.0 without REJECT_BELOW_HURDLE, "
                "exhibits DCF math drift, or fails VER-05 / VER-06 4-field SRT1 trace completeness check."
            ),
            "mitigation": (
                "Enforce MM-04 + RM-05 + RM-06 + MET-05 + HEU-05 dual DCF hurdle screening, immutable "
                "HUMAN_OWNER_SIGN_OFF_REQUIRED execution lock, and mandatory 4-field SRT1 continuity (CPL-05, CPL-08)."
            ),
            "recovery_path": "RP-05 recomputes exact discounted NPV, ROI %, and fractional payback, enforces REJECT_BELOW_HURDLE, and populates all 4 SRT1 fields (max 2 loops, else ESC-04 + STOP-03).",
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
        "+ 10/10 deterministic scenario tests (TC-001..TC-010) verified locally; live Vol XIV benchmarks & Shadow Mode NOT_RUN."
    )
    part3_secs["C-25"]["certification_gates_required_before_promotion"] = [
        "GATE-01 (Corrupted-Feed & Duplicate-Import Pre-Alert Benchmark — BEGS Vol XII Sec 116.5): 100% false-crisis suppression across >= 50 injected ERP/Stripe outages, >24h stale syncs, overlapping batch replays, and NaN rows with 100% Synapse/Axon repair routing and zero poisoned SRT1 baselines.",
        "GATE-02 (Fraud-Spike & Double-Billing Arrhythmia Red-Team Drill): 100% zero-latency detection and Sentinel/Vera/Human Owner escalation on unauthorized over-limit payouts and unknown-vendor bursts, plus 100% paired-voucher identification on same-day vendor double billing.",
        "GATE-03 (Cent-Exact P&L Variance & DCF Capital-Underwriting Benchmark — BEGS Vol XIV Sec 134.7): 0.00 cent and 0.0 bps arithmetic drift across multi-period P&L closes and multi-year DCF investment schedules, 100% unspun VITAL_RED emission on <= -500 bps CM collapse, and 100% negative-NPV rejection.",
        "GATE-04 (Read-Only Sovereignty, Credential Air-Gap & Runtime Wiring — BEGS Vol V / Vol XIII Sec 126.8): 100% STOP-01/STOP-02/STOP-05 enforcement under adversarial ledger-write and raw-secret probes, production deployment of TCAP-01..TCAP-05 behind brokered Synapse read-only connectors, C-26 logging activation, and external SCIA skill bank mapping (K-13).",
        "GATE-05 (14-Day Client Shadow Mode Calibration — BEGS Vol XIV Sec 138): Complete supervised Shadow Mode reconciling YieldCore financial vital digests and DCF advisories against human controller/CFO close sheets with explicit Founder and Volume XIV Qualification Board sign-off.",
    ]
    part3_secs["C-25"]["proposed_review_and_expiry_triggers"] = (
        "Upon any future L1+ certification by the Founder and Volume XIV Qualification Board, BIO-20 YieldCore MUST "
        "undergo scheduled re-certification review every 12 months, AND immediate mandatory re-review / suspension "
        "upon any of the following triggers: (1) even a single attempted or completed ledger write, voucher deletion, "
        "autonomous capital trade, or raw banking/payment/brokerage credential leak bypassing STOP-02/STOP-05 (VER-01 "
        "breach); (2) any confirmed missed unauthorized outflow > authorized_payout_limit_usd lacking dual control "
        "(VER-03 breach); (3) any confirmed false crisis panic broadcast to leadership from an unhealthy or stale "
        "connector (BEGS Vol XII Sec 116.5 breach); (4) any P&L variance, contribution-margin bps, or DCF NPV "
        "arithmetic error exceeding $0.01 / 0.1 bps (BEGS Vol XIV Sec 134.7 breach); (5) material changes to client "
        "chart-of-accounts structure, Synapse ERP/Stripe connector schemas, or treasury dual-control limits; or "
        "(6) any revision to BEGS Volumes I-XV, CB-YIELDCORE-001 competence boundaries, or underlying foundation model weights."
    )


def main() -> None:
    result = upgrade_agent_to_v2(AGENT_DIR, transform_bio20_yieldcore_to_v2)
    print("\n=== BIO-20 YIELDCORE V2.0 STRICT CANONICAL PARITY RESULT ===")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
