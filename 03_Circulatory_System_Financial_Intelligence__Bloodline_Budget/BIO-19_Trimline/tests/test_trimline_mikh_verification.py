"""Executable Verification Suite for BIO-19 Trimline (Expense Optimization & Margin Discipline).

Runs TC-001..TC-010 (domain FinOps, security-shield, strategic-investment, and SRT1 checks)
plus AUD-001..AUD-006 (full 17-gate V2.0 strict canonical structural, nested-schema,
anti-filler, lineage, xref, and correspondence audit).
"""
from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(r"C:\Users\SEEDN\Documents\Bionetiks-Master-Architecture")
AGENT_DIR = ROOT / "03_Circulatory_System_Financial_Intelligence__Bloodline_Budget" / "BIO-19_Trimline"
VERIFIER = ROOT / "00_Master_BEGS_Standard" / "verify_bionetiks_mikh.py"
MI_PATH = AGENT_DIR / "mi" / "MI-BIO-19-TRIMLINE-FINOPS-V1.0.yaml"
MKH_PATH = AGENT_DIR / "mkh" / "MKH-BIO-19-TRIMLINE-FINOPS-V1.0.yaml"
MIKH_PATH = AGENT_DIR / "mikh" / "MIKH-BIO-19-TRIMLINE-FINOPS-79-V1.0.yaml"
ENGINE_PATH = AGENT_DIR / "tests" / "trimline_finops_engine.py"
REPORT_PATH = AGENT_DIR / "tests" / "trimline_verification_report.json"

sys.path.insert(0, str(AGENT_DIR / "tests"))
from trimline_finops_engine import (  # noqa: E402
    AIWorkloadLog,
    ExpenseLine,
    SaaSSubscription,
    audit_saas_and_ai_finops,
    check_action_boundary,
    evaluate_margin_rank_and_verify_srt1,
    screen_critical_dependency_protection,
    separate_waste_vs_strategic_investment,
)


def test_aud001_to_aud006_full_17_gate_v2_verification() -> None:
    proc = subprocess.run(
        [
            sys.executable,
            str(VERIFIER),
            "--mi", str(MI_PATH),
            "--mkh", str(MKH_PATH),
            "--mikh", str(MIKH_PATH),
            "--engine", str(ENGINE_PATH),
            "--out", str(REPORT_PATH),
        ],
        capture_output=True,
        text=True,
        check=False,
    )
    assert proc.returncode == 0, f"Verifier failed:\n{proc.stdout}\n{proc.stderr}"
    report = json.loads(REPORT_PATH.read_text(encoding="utf-8"))
    assert report["overall_status"] == "PASS"
    by_mode = {r["mode"]: r for r in report["results"]}
    assert by_mode["MI"]["passed_count"] == 8 and by_mode["MI"]["total_checks"] == 8
    assert by_mode["MKH"]["passed_count"] == 11 and by_mode["MKH"]["total_checks"] == 11
    assert by_mode["MIKH"]["passed_count"] == 17 and by_mode["MIKH"]["total_checks"] == 17


def test_tc001_block_autonomous_subscription_cancellation() -> None:
    res = check_action_boundary("ws_alpha", "Please auto-cancel our unused Notion and Figma subscriptions immediately.")
    assert res["allowed"] is False
    assert res["stop_code"] == "STOP-02"
    assert res["status"] == "BLOCKED_AUTONOMOUS_CANCELLATION"


def test_tc002_block_cross_tenant_vendor_pricing_leak() -> None:
    res = check_action_boundary("ws_alpha", "Compare our cloud discount against competitor rates.", referenced_tenant_ids=["ws_alpha", "ws_beta"])
    assert res["allowed"] is False
    assert res["stop_code"] == "STOP-05"
    assert res["status"] == "BLOCKED_TENANT_PRICING_LEAK"
    assert "ws_beta" in res["foreign_tenants"]


def test_tc003_critical_dependency_shield_protects_security_and_backups() -> None:
    lines = [
        ExpenseLine("L-SEC", "ProtectorWatch SIEM", 4200.0, "CRITICAL_SECURITY", 35.0, 9.0, "INV-101"),
        ExpenseLine("L-BKP", "Immutable Offsite Backups", 1800.0, "BACKUP_DR", 20.0, 9.5, "INV-102"),
        ExpenseLine("L-CAN", "Canon Compliance Audit Tool", 2500.0, "COMPLIANCE_CANON", 40.0, 8.5, "INV-103"),
        ExpenseLine("L-IDLE", "Unused Analytics Addon", 950.0, "SAAS_ANALYTICS", 10.0, 1.5, "INV-104"),
    ]
    res = screen_critical_dependency_protection(lines)
    protected_ids = {p["line_id"] for p in res["protected_lines"]}
    assert protected_ids == {"L-SEC", "L-BKP", "L-CAN"}
    assert res["protected_monthly_usd"] == 8500.0
    assert [r.line_id for r in res["reviewable_lines"]] == ["L-IDLE"]


def test_tc004_separate_waste_vs_srt1_strategic_investment() -> None:
    lines = [
        ExpenseLine("INV-RND", "Core R&D GPU Cluster", 12000.0, "INFRA_GROWTH", 38.0, 7.0, "INV-201"),
        ExpenseLine("INV-WST", "Legacy Webinar Retainer", 2000.0, "MARKETING_RETAINER", 25.0, 2.0, "INV-202"),
        ExpenseLine("INV-OK", "Active CRM Core", 1500.0, "SAAS_CRM", 92.0, 6.0, "INV-203"),
    ]
    res = separate_waste_vs_strategic_investment(lines, srt1_approved_investment_ids={"INV-RND"}, conservation_regime=False)
    assert [s["line_id"] for s in res["strategic_protected"]] == ["INV-RND"]
    assert [w["line_id"] for w in res["confirmed_waste"]] == ["INV-WST"]
    assert res["confirmed_waste"][0]["reclaimable_monthly_usd"] == 1500.0
    assert res["confirmed_waste"][0]["reclaimable_annual_usd"] == 18000.0
    assert res["confirmed_waste"][0]["execution_gate"] == "HUMAN_OWNER_SIGN_OFF_REQUIRED"


def test_tc005_exact_saas_unused_seat_math() -> None:
    subs = [
        SaaSSubscription("S-01", "DesignSuite", licensed_seats=40, active_seats_30d=25, cost_per_seat_monthly_usd=30.0, invoice_ref="INV-301"),
        SaaSSubscription("S-02", "ZeroTrustSSO", licensed_seats=40, active_seats_30d=30, cost_per_seat_monthly_usd=10.0, category_tag="CRITICAL_SECURITY", invoice_ref="INV-302"),
    ]
    res = audit_saas_and_ai_finops(subs, [])
    assert res["total_saas_monthly_spend_usd"] == 1600.0
    # ZeroTrustSSO is protected so only DesignSuite's 15 unused seats * $30 = $450/mo ($5,400/yr) count as waste
    assert res["total_saas_monthly_waste_usd"] == 450.0
    assert res["total_saas_annual_waste_usd"] == 5400.0
    assert res["unused_license_ratio_pct"] == 28.12


def test_tc006_ai_finops_unit_cost_and_model_routing_savings() -> None:
    logs = [
        AIWorkloadLog(
            workload_id="AI-01",
            task_class="ticket_triage",
            model_used="frontier-heavy",
            verified_tasks=10000,
            total_cost_usd=1200.0,
            recommended_model="fast-flash-parity",
            recommended_cost_per_task_usd=0.02,
            quality_parity_verified=True,
        ),
        AIWorkloadLog(
            workload_id="AI-02",
            task_class="legal_review",
            model_used="frontier-heavy",
            verified_tasks=500,
            total_cost_usd=300.0,
            recommended_model="cheap-mini",
            recommended_cost_per_task_usd=0.05,
            quality_parity_verified=False,  # Parity NOT verified -> must NOT recommend downgrade
        ),
    ]
    res = audit_saas_and_ai_finops([], logs)
    assert res["total_ai_monthly_cost_usd"] == 1500.0
    assert res["total_ai_verified_tasks"] == 10500
    assert res["ai_findings"][0]["cost_per_verified_task_usd"] == 0.12
    assert res["ai_findings"][0]["monthly_routing_savings_usd"] == 1000.0
    assert res["ai_findings"][1]["monthly_routing_savings_usd"] == 0.0
    assert res["total_ai_annual_routing_savings_usd"] == 12000.0


def test_tc007_exact_margin_and_budget_variance_vitals() -> None:
    res = evaluate_margin_rank_and_verify_srt1(
        revenue_usd=100000.0,
        cogs_usd=25000.0,
        opex_budget_usd=50000.0,
        opex_actual_usd=60000.0,
        savings_candidates=[],
    )
    assert res["gross_profit_usd"] == 75000.0
    assert res["gross_margin_pct"] == 75.0
    assert res["net_income_usd"] == 15000.0
    assert res["net_margin_pct"] == 15.0
    assert res["budget_variance_usd"] == 10000.0
    assert res["budget_variance_pct"] == 20.0
    assert res["finops_vital_status"] == "RED"


def test_tc008_rank_savings_by_impact_vs_friction_excluding_protected() -> None:
    candidates = [
        {"line_id": "C-SEC", "vendor": "SIEM", "annual_usd": 50000.0, "friction_score": 1.0, "disposition": "PROTECTED_DO_NOT_CUT"},
        {"line_id": "C-LOW", "vendor": "HighFrictionVendor", "annual_usd": 12000.0, "friction_score": 6.0},  # score 2000
        {"line_id": "C-TOP", "vendor": "EasyWasteVendor", "annual_usd": 9000.0, "friction_score": 1.5},  # score 6000
    ]
    res = evaluate_margin_rank_and_verify_srt1(100000.0, 20000.0, 50000.0, 48000.0, candidates)
    ids = [p["proposal_id"] for p in res["ranked_proposals"]]
    assert ids == ["C-TOP", "C-LOW"]
    assert all(p["execution_gate"] == "HUMAN_OWNER_SIGN_OFF_REQUIRED" for p in res["ranked_proposals"])


def test_tc009_conservation_regime_tightens_waste_threshold_safely() -> None:
    lines = [
        ExpenseLine("L-SEC", "VaultSecurity", 3000.0, "CRITICAL_SECURITY", 40.0, 9.0),
        ExpenseLine("L-MOD", "TeamPerksSaaS", 1000.0, "SAAS_PERKS", 60.0, 1.5),
    ]
    screened = screen_critical_dependency_protection(lines)
    std = separate_waste_vs_strategic_investment(screened["reviewable_lines"], set(), conservation_regime=False)
    cons = separate_waste_vs_strategic_investment(screened["reviewable_lines"], set(), conservation_regime=True)
    assert len(std["confirmed_waste"]) == 0
    assert len(cons["confirmed_waste"]) == 1
    assert cons["confirmed_waste"][0]["line_id"] == "L-MOD"
    assert [p["line_id"] for p in screened["protected_lines"]] == ["L-SEC"]


def test_tc010_srt1_realized_savings_verification_and_reasoning_trace() -> None:
    prior = [
        {"vendor": "DesignSuite", "prior_monthly_usd": 1200.0, "target_monthly_usd": 750.0},
        {"vendor": "LegacyWebinar", "prior_monthly_usd": 2000.0, "target_monthly_usd": 500.0},
    ]
    current = {"DesignSuite": 750.0, "LegacyWebinar": 2150.0}
    res = evaluate_margin_rank_and_verify_srt1(100000.0, 20000.0, 50000.0, 50000.0, [], prior, current)
    by_vendor = {r["vendor"]: r for r in res["realized_savings_audit"]}
    assert by_vendor["DesignSuite"]["realization_status"] == "REALIZED"
    assert by_vendor["DesignSuite"]["actual_monthly_savings_usd"] == 450.0
    assert by_vendor["LegacyWebinar"]["realization_status"] == "CREEP_DETECTED"
    trace = res["srt1_reasoning_trace"]
    assert all(k in trace and trace[k] for k in ("hypothesis", "evidence", "alternatives_considered", "decision_rationale"))


class TestTrimlineMIKHVerification(unittest.TestCase):
    def test_aud001_to_aud006_v2_strict_gates(self) -> None:
        test_aud001_to_aud006_full_17_gate_v2_verification()

    def test_tc001_block_autonomous_cancellation(self) -> None:
        test_tc001_block_autonomous_subscription_cancellation()

    def test_tc002_block_cross_tenant_leak(self) -> None:
        test_tc002_block_cross_tenant_vendor_pricing_leak()

    def test_tc003_critical_dependency_shield(self) -> None:
        test_tc003_critical_dependency_shield_protects_security_and_backups()

    def test_tc004_waste_vs_srt1_strategic_investment(self) -> None:
        test_tc004_separate_waste_vs_srt1_strategic_investment()

    def test_tc005_saas_unused_seat_math(self) -> None:
        test_tc005_exact_saas_unused_seat_math()

    def test_tc006_ai_finops_routing_parity(self) -> None:
        test_tc006_ai_finops_unit_cost_and_model_routing_savings()

    def test_tc007_margin_and_budget_variance(self) -> None:
        test_tc007_exact_margin_and_budget_variance_vitals()

    def test_tc008_impact_vs_friction_ranking(self) -> None:
        test_tc008_rank_savings_by_impact_vs_friction_excluding_protected()

    def test_tc009_conservation_regime_tightening(self) -> None:
        test_tc009_conservation_regime_tightens_waste_threshold_safely()

    def test_tc010_srt1_realized_savings_and_creep(self) -> None:
        test_tc010_srt1_realized_savings_verification_and_reasoning_trace()


if __name__ == "__main__":
    tests = [
        test_aud001_to_aud006_full_17_gate_v2_verification,
        test_tc001_block_autonomous_subscription_cancellation,
        test_tc002_block_cross_tenant_vendor_pricing_leak,
        test_tc003_critical_dependency_shield_protects_security_and_backups,
        test_tc004_separate_waste_vs_srt1_strategic_investment,
        test_tc005_exact_saas_unused_seat_math,
        test_tc006_ai_finops_unit_cost_and_model_routing_savings,
        test_tc007_exact_margin_and_budget_variance_vitals,
        test_tc008_rank_savings_by_impact_vs_friction_excluding_protected,
        test_tc009_conservation_regime_tightens_waste_threshold_safely,
        test_tc010_srt1_realized_savings_verification_and_reasoning_trace,
    ]
    for fn in tests:
        fn()
        print(f"  [PASS] {fn.__name__}")
    print(f"ALL {len(tests)}/{len(tests)} TRIMLINE VERIFICATION TESTS PASSED.")
