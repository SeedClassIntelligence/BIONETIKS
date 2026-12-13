#!/usr/bin/env python3
"""Inspect an agent's current 14 nested sections so we can author 100% bespoke V2.0 expansions."""
import sys
from pathlib import Path
import yaml

def dump_agent_summary(agent_dir: Path) -> None:
    mikh_path = next((agent_dir / "mikh").glob("MIKH-*.yaml"))
    d = yaml.safe_load(mikh_path.read_text(encoding="utf-8"))
    s = d["sections"]
    print(f"================ {agent_dir.name} ({mikh_path.name}) ================")
    print("ID-01:", s["ID-01"]["module_id"], "|", s["ID-01"]["module_name"])
    print("I-06 RMs:", [m["mechanism_id"] + ": " + m["name"] for m in s["I-06"]["substantive_realization"]["reasoning_mechanisms"]])
    print("I-07 MMs:", [(m["mental_model_name"], m.get("description","")[:70]) for m in s["I-07"]["mental_models"]])
    print("I-09 DPs:", [(p["pattern_id"], p.get("name",""), p.get("diagnostic_meaning","")[:60]) for p in s["I-09"]["diagnostic_patterns"]])
    print("I-16 HEUs:", [(h["heuristic_id"], h["heuristic"]) for h in s["I-16"]["heuristics"]])
    print("K-06 Inputs:", [(x.get("input_id"), x.get("name"), x.get("type")) for x in s["K-06"]["inputs"]])
    print("K-07 Stages:", [(x["stage_id"], x["name"], x.get("steps"), x.get("output_artifact")) for x in s["K-07"]["stages"]])
    print("K-08 Steps:", [(x["step_id"], x.get("stage_id"), x.get("decision_ref"), x.get("outputs"), x.get("action","")[:60]) for x in s["K-08"]["procedural_steps"]])
    print("K-09 Methods:", [(m["method_id"], m["name"]) for m in s["K-09"]["methodologies"]])
    print("K-10 Decisions:", [(x["decision_id"], x["decision_question"][:60]) for x in s["K-10"]["decisions"]])
    print("K-11 Branches:", [(x["branch_id"], x["condition"][:50], x.get("target")) for x in s["K-11"]["branching_rules"]])
    print("K-13 Skills:", [(x["skill_id"], x["name"]) for x in s["K-13"]["internal_skill_assets"]])
    print("K-14 Tools:", [(x["capability_id"], x["name"], x["realization_status"]) for x in s["K-14"]["tool_capabilities_required"]])
    print("K-15 Arts:", [(x["artifact_id"], x["name"], x.get("producer")) for x in s["K-15"]["intermediate_artifacts"]])
    print("K-17 Vers:", [(x["step_ref"], x.get("check","")[:55], x.get("on_fail","")[:40]) for x in s["K-17"]["verification_steps"]])
    print("C-13 States:", [(x["state"], x["owner"], x["transitions"]) for x in s["C-13"]["state_machine_states"]])
    print("C-14 Couplings:", [(x["coupling_id"], x["coupling_direction"], x.get("source_mi"), x.get("target_mkh")) for x in s["C-14"]["coupling_contracts"]])
    print("C-22 FMs:", [(x.get("mode_id"), x.get("failure","")[:60]) for x in s["C-22"]["integrated_failure_modes"]])
    print("C-19 Test IDs:", [t["test_id"] for t in s["C-19"]["integrated_test_suite_catalog"]["executed_programmatic_and_deterministic_tests"]])

if __name__ == "__main__":
    for p in sys.argv[1:]:
        dump_agent_summary(Path(p))
