#!/usr/bin/env python3
"""Compare exact nested sub-keys in SCIA_REF vs PULSE-REF vs BIO-01 Cortex vs BIO-02 Vigil,
and check why standalone MKH differed from compiled MIKH."""
from pathlib import Path
import yaml

REF = yaml.safe_load(Path(r"c:\Users\SEEDN\Downloads\SCIA-MIKH-Factory\MIKH-written-claim-evidence-review-DIRECT-79-V1.2.yaml").read_text(encoding="utf-8"))
PULSE = yaml.safe_load(Path(r"C:\Users\SEEDN\Documents\Bionetiks-Master-Architecture\02_Heart_Organizational_Coordination__Pulse\PULSE-REF_Pulse\mikh\MIKH-PULSE-REF-COORD-79-V1.0.yaml").read_text(encoding="utf-8"))
CORTEX = yaml.safe_load(Path(r"C:\Users\SEEDN\Documents\Bionetiks-Master-Architecture\01_Brain_Strategic_Intelligence__MindMap_Executives\BIO-01_Cortex\mikh\MIKH-BIO-01-CORTEX-STRATEGY-79-V1.0.yaml").read_text(encoding="utf-8"))
VIGIL_PATH = next(Path(r"C:\Users\SEEDN\Documents\Bionetiks-Master-Architecture").rglob("MIKH-BIO-02-*.yaml"))
VIGIL = yaml.safe_load(VIGIL_PATH.read_text(encoding="utf-8"))

CHECKS = [
    ("I-06", "substantive_realization", "reasoning_mechanisms"),
    ("I-07", "mental_models", None),
    ("I-09", "diagnostic_patterns", None),
    ("I-16", "heuristics", None),
    ("K-06", "inputs", None),
    ("K-07", "stages", None),
    ("K-08", "procedural_steps", None),
    ("K-09", "methodologies", None),
    ("K-10", "decisions", None),
    ("K-11", "branching_rules", None),
    ("K-13", "internal_skill_assets", None),
    ("K-14", "tool_capabilities_required", None),
    ("K-15", "intermediate_artifacts", None),
    ("K-17", "verification_steps", None),
    ("K-19", "failure_conditions", None),
    ("K-25", "operational_failure_modes", None),
    ("C-08", "persona_24_component_audit", None),
    ("C-13", "state_machine_states", None),
    ("C-14", "coupling_contracts", None),
    ("C-16", "classified_gap_register", None),
    ("C-22", "integrated_failure_modes", None),
]

def get_keys(doc, sid, f1, f2):
    val = doc["sections"][sid].get(f1)
    if f2 and isinstance(val, dict):
        val = val.get(f2)
    if isinstance(val, list) and val:
        if isinstance(val[0], dict):
            return sorted(set().union(*(x.keys() for x in val if isinstance(x, dict))))
        return [f"<{type(val[0]).__name__} x{len(val)}>"]
    return ["<empty>"]

for sid, f1, f2 in CHECKS:
    lbl = f"{sid}.{f1}" + (f".{f2}" if f2 else "")
    rk = get_keys(REF, sid, f1, f2)
    pk = get_keys(PULSE, sid, f1, f2)
    ck = get_keys(CORTEX, sid, f1, f2)
    vk = get_keys(VIGIL, sid, f1, f2)
    if rk != pk or pk != ck or ck != vk:
        print(f"--- {lbl} ---")
        print(f"  REF   ({len(rk):2d}): {rk}")
        print(f"  PULSE ({len(pk):2d}): {pk}")
        if ck != pk:
            print(f"  CORTEX({len(ck):2d}): {ck}")
        if vk != ck:
            print(f"  VIGIL ({len(vk):2d}): {vk}")

# Also check standalone MKH vs compiled MIKH diff on BIO-01_Cortex K-02
mkh = yaml.safe_load(Path(r"C:\Users\SEEDN\Documents\Bionetiks-Master-Architecture\01_Brain_Strategic_Intelligence__MindMap_Executives\BIO-01_Cortex\mkh\MKH-BIO-01-CORTEX-STRATEGY-29-V1.0.yaml").read_text(encoding="utf-8"))
k2_standalone = dict(mkh["sections"]["K-02"])
k2_compiled = dict(CORTEX["sections"]["K-02"])
diffs = {k: (k2_standalone.get(k), k2_compiled.get(k)) for k in set(k2_standalone) | set(k2_compiled) if k2_standalone.get(k) != k2_compiled.get(k)}
print("\n--- Standalone MKH K-02 vs Compiled MIKH K-02 diffs ---")
print(diffs)
