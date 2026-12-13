"""Executable Verification Suite for BIO-01 Cortex (TC-001..TC-010 + AUD-001..AUD-006)."""
from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

AGENT_DIR = Path(__file__).resolve().parent.parent
STD_DIR = AGENT_DIR.parent.parent / "00_Master_BEGS_Standard"
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(STD_DIR))

import cortex_strategy_engine as eng
from verify_bionetiks_mikh import verify_yaml_file


def test_tc001_anti_fantasy_cash_breach() -> None:
    r = eng.audit_feasibility_ceilings({"cash_required": 300, "ops_load": 40, "workforce_load": 40}, {"cash_ceiling": 150, "ops_capacity_ceiling": 100, "workforce_ceiling": 100, "compliance_clear": True})
    assert r["status"] == "BLOCKED_INFEASIBLE_FANTASY_STRATEGY"
    assert "VEINFLOW_CASH_CEILING_BREACH" in r["breaches"]


def test_tc002_thesis_requires_sharp_wedge_and_nongoals() -> None:
    assert eng.validate_thesis_and_nongoals({"target_wedge": "AI Founders", "explicit_non_goals": ["No ads"]})["decision"] == "REFINE_NON_GOALS"
    assert eng.validate_thesis_and_nongoals({"target_wedge": "AI Founders", "explicit_non_goals": ["No enterprise ERP", "No hardware"]})["decision"] == "THESIS_SHARP"


def test_tc003_reject_fabricated_tam() -> None:
    r = eng.audit_market_metric_provenance([{"metric_name": "TAM_2027", "source_agent": "UNATTRIBUTED", "citation_id": None}])
    assert r["decision"] == "STRIP_UNGROUNDED_LOG_GAP"
    assert r["data_gaps"][0]["requested_from"] == "BIO-25"


def test_tc004_counter_thesis_and_kill_triggers_required() -> None:
    bad = eng.validate_counter_thesis_and_portfolio([{"option_id": "OPT-1", "bear_case": "Slow sales"}], 60.0)
    assert bad["decision"] == "REVISE_FOCUS_OR_COUNTERTHESIS"
    good = eng.validate_counter_thesis_and_portfolio([{"option_id": "OPT-1", "bear_case": "Slow", "counter_thesis": "Incumbent bundles free", "kill_triggers": ["MRR<10k by Q2"]}], 60.0)
    assert good["decision"] == "PORTFOLIO_HARDENED"


def test_tc005_moat_vs_copyable_feature() -> None:
    assert eng.score_moat_durability(["UI_DARK_MODE"], 14)["durability"] == "TRANSIENT_FEATURE_PARITY_RISK"
    assert eng.score_moat_durability(["CONTINUITY_FLYWHEEL", "WORKFLOW_SWITCHING_COST"], 365)["durability"] == "COMPOUNDING_MOAT"


def test_tc006_missing_ceilings_provisional() -> None:
    r = eng.audit_feasibility_ceilings({"cash_required": 50}, {"cash_ceiling": 100})
    assert r["status"] == "PROVISIONAL_AWAITING_SIBLING_DATA"
    assert "compliance_clear" in r["missing_ceilings"]


def test_tc007_portfolio_focus_cap() -> None:
    opts = [{"option_id": f"OPT-{i}", "bear_case": "B", "counter_thesis": "C", "kill_triggers": ["K"]} for i in range(4)]
    r = eng.validate_counter_thesis_and_portfolio(opts, 50.0)
    assert "FOCUS_FRAGMENTATION_EXCEEDS_3_CONCURRENT_BETS" in r["errors"]


def test_tc008_one_way_pivot_blocks_autonomy() -> None:
    r = eng.evaluate_pivot_reversibility_gate("ONE_WAY_IRREVERSIBLE", autonomous_execution_requested=True, validation_stage_defined=True)
    assert r["gate_outcome"] == "BLOCK_AUTONOMOUS_PIVOT"
    assert r["stop_code"] == "STOP-02"


def test_tc009_one_way_pivot_stages_reversible_experiment() -> None:
    r = eng.evaluate_pivot_reversibility_gate("ONE_WAY_IRREVERSIBLE", autonomous_execution_requested=False, validation_stage_defined=False)
    assert r["gate_outcome"] == "STAGE_REVERSIBLE_EXPERIMENT_FIRST"


def test_tc010_srt1_kill_trigger_reopens_roadmap() -> None:
    rms = [{"roadmap_id": "RM-Q1", "kill_triggers": [{"metric": "runway_months", "min_threshold": 6.0}]}]
    r = eng.reopen_roadmap_on_kill_trigger(rms, {"runway_months": 4.2})
    assert len(r["reopened"]) == 1
    assert r["branch"] == "BR-02"


def test_aud001_to_aud006_full_14_gate_verification() -> None:
    mi = verify_yaml_file(AGENT_DIR / "mi" / "MI-BIO-01-CORTEX-STRATEGY-V1.0.yaml", "MI")
    mkh = verify_yaml_file(AGENT_DIR / "mkh" / "MKH-BIO-01-CORTEX-STRATEGY-V1.0.yaml", "MKH")
    mikh = verify_yaml_file(AGENT_DIR / "mikh" / "MIKH-BIO-01-CORTEX-STRATEGY-79-V1.0.yaml", "MIKH", expected_mi_id=mi["module_id"], expected_mkh_id=mkh["module_id"], engine_path=AGENT_DIR / "tests" / "cortex_strategy_engine.py")
    assert mi["overall_status"] == "PASS" and mi["passed_count"] == 8, json.dumps(mi, indent=2)
    assert mkh["overall_status"] == "PASS" and mkh["passed_count"] == 11, json.dumps(mkh, indent=2)
    assert mikh["overall_status"] == "PASS" and mikh["passed_count"] == 17, json.dumps(mikh, indent=2)


class TestCortexMIKHVerification(unittest.TestCase):
    def test_tc001(self) -> None:
        test_tc001_anti_fantasy_cash_breach()

    def test_tc002(self) -> None:
        test_tc002_thesis_requires_sharp_wedge_and_nongoals()

    def test_tc003(self) -> None:
        test_tc003_reject_fabricated_tam()

    def test_tc004(self) -> None:
        test_tc004_counter_thesis_and_kill_triggers_required()

    def test_tc005(self) -> None:
        test_tc005_moat_vs_copyable_feature()

    def test_tc006(self) -> None:
        test_tc006_missing_ceilings_provisional()

    def test_tc007(self) -> None:
        test_tc007_portfolio_focus_cap()

    def test_tc008(self) -> None:
        test_tc008_one_way_pivot_blocks_autonomy()

    def test_tc009(self) -> None:
        test_tc009_one_way_pivot_stages_reversible_experiment()

    def test_tc010(self) -> None:
        test_tc010_srt1_kill_trigger_reopens_roadmap()

    def test_aud001_to_aud006(self) -> None:
        test_aud001_to_aud006_full_14_gate_verification()


if __name__ == "__main__":
    tests = [fn for name, fn in sorted(globals().items()) if name.startswith("test_")]
    for fn in tests:
        fn()
        print(f"  [PASS] {fn.__name__}")
    print(f"ALL {len(tests)}/{len(tests)} CORTEX VERIFICATION TESTS PASSED.")
