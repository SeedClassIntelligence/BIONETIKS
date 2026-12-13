#!/usr/bin/env python3
"""Forensic 79-section completeness, schema parity, depth, and uniqueness audit
across all 30 Bionetiks agents vs. SCIA canonical reference V1.2 and PULSE-REF."""

from __future__ import annotations

import json
import os
from collections import defaultdict
from pathlib import Path
from typing import Any, Dict, List, Set, Tuple

import yaml

SCIA_REF_PATH = Path(r"c:\Users\SEEDN\Downloads\SCIA-MIKH-Factory\MIKH-written-claim-evidence-review-DIRECT-79-V1.2.yaml")
BIONETIKS_ROOT = Path(r"C:\Users\SEEDN\Documents\Bionetiks-Master-Architecture")
OUT_JSON = Path(r"C:\Users\SEEDN\.gemini\antigravity\brain\763172d5-514a-48a3-acfe-60aa1be5a750\scratch\forensic_30_agent_audit_report.json")


def load_yaml(path: Path) -> Dict[str, Any]:
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def section_char_len(sec_obj: Any) -> int:
    return len(yaml.safe_dump(sec_obj, sort_keys=False, allow_unicode=True))


def list_item_keys(sec: Dict[str, Any], field: str) -> Set[str]:
    val = sec.get(field)
    if isinstance(val, list) and val and isinstance(val[0], dict):
        keys: Set[str] = set()
        for item in val:
            if isinstance(item, dict):
                keys.update(item.keys())
        return keys
    return set()


def find_agent_mikh_files() -> List[Tuple[str, str, Path]]:
    found: List[Tuple[str, str, Path]] = []
    for cat_dir in sorted(BIONETIKS_ROOT.iterdir()):
        if not cat_dir.is_dir() or cat_dir.name.startswith("00_"):
            continue
        for agent_dir in sorted(cat_dir.iterdir()):
            if not agent_dir.is_dir():
                continue
            mikhs = list((agent_dir / "mikh").glob("MIKH-*.yaml"))
            if mikhs:
                found.append((cat_dir.name, agent_dir.name, mikhs[0]))
    return found


def main() -> None:
    print(f"Loading SCIA reference: {SCIA_REF_PATH}")
    ref = load_yaml(SCIA_REF_PATH)
    ref_top_keys = set(ref.keys())
    ref_secs = ref["sections"]
    ref_sec_keys = {sid: set(sec.keys()) for sid, sec in ref_secs.items()}
    ref_sec_lens = {sid: section_char_len(sec) for sid, sec in ref_secs.items()}
    ref_total_bytes = SCIA_REF_PATH.stat().st_size
    ref_total_lines = len(SCIA_REF_PATH.read_text(encoding="utf-8").splitlines())
    print(f"SCIA_REF: {ref_total_bytes:,} bytes, {ref_total_lines:,} lines, {len(ref_secs)} sections")
    print(f"SCIA_REF top-level keys: {sorted(ref_top_keys)}")

    agents = find_agent_mikh_files()
    print(f"Found {len(agents)} Bionetiks agents.\n")

    loaded: List[Tuple[str, str, Path, Dict[str, Any]]] = []
    pulse_data = None
    for cat, ag, path in agents:
        d = load_yaml(path)
        loaded.append((cat, ag, path, d))
        if "PULSE" in ag.upper():
            pulse_data = d

    assert pulse_data is not None, "PULSE-REF not found!"
    pulse_secs = pulse_data["sections"]
    pulse_sec_keys = {sid: set(sec.keys()) for sid, sec in pulse_secs.items()}
    pulse_sec_lens = {sid: section_char_len(sec) for sid, sec in pulse_secs.items()}

    # 1. Missing keys vs SCIA_REF and vs PULSE-REF
    missing_vs_ref_by_key: Dict[str, List[str]] = defaultdict(list)
    missing_vs_pulse_by_key: Dict[str, List[str]] = defaultdict(list)
    top_missing_vs_ref: Dict[str, List[str]] = defaultdict(list)
    mfg_missing_vs_ref: Dict[str, List[str]] = defaultdict(list)
    ref_mfg_keys = set(ref.get("manufacturing_records", {}).keys())

    # 2. Nested item subkey comparison for structured lists
    LIST_CHECKS = [
        ("I-07", "mental_models"),
        ("I-09", "diagnostic_patterns"),
        ("I-16", "heuristics"),
        ("K-06", "inputs"),
        ("K-07", "stages"),
        ("K-08", "procedural_steps"),
        ("K-09", "methodologies"),
        ("K-10", "decisions"),
        ("K-11", "branching_rules"),
        ("K-13", "internal_skill_assets"),
        ("K-14", "tool_capabilities_required"),
        ("K-15", "intermediate_artifacts"),
        ("K-17", "verification_steps"),
        ("K-19", "failure_conditions"),
        ("K-25", "operational_failure_modes"),
        ("C-08", "persona_24_component_audit"),
        ("C-13", "state_machine_states"),
        ("C-14", "coupling_contracts"),
        ("C-16", "classified_gap_register"),
        ("C-22", "integrated_failure_modes"),
    ]
    ref_list_subkeys = {(sid, f): list_item_keys(ref_secs[sid], f) for sid, f in LIST_CHECKS}
    ref_list_counts = {(sid, f): len(ref_secs[sid].get(f, [])) for sid, f in LIST_CHECKS}
    pulse_list_counts = {(sid, f): len(pulse_secs[sid].get(f, [])) for sid, f in LIST_CHECKS}
    nested_missing_vs_ref: Dict[str, List[str]] = defaultdict(list)

    # Also check I-06.substantive_realization.reasoning_mechanisms
    ref_rm_keys = set()
    for item in ref_secs["I-06"].get("substantive_realization", {}).get("reasoning_mechanisms", []):
        if isinstance(item, dict):
            ref_rm_keys.update(item.keys())
    ref_rm_count = len(ref_secs["I-06"].get("substantive_realization", {}).get("reasoning_mechanisms", []))

    # 3. Section lengths per group
    group_lens: Dict[str, Dict[str, List[int]]] = {
        "01_08": defaultdict(list),
        "09_10": defaultdict(list),
        "all_specialists": defaultdict(list),
    }

    # 4. Standalone MI & MKH existence + section-count + size checks
    standalone_issues: List[str] = []

    # 5. Per-agent summary & list counts
    agent_summaries = []
    list_count_stats: Dict[str, Dict[str, List[int]]] = {
        f"{sid}.{f}": defaultdict(list) for sid, f in LIST_CHECKS
    }
    rm_count_stats: Dict[str, List[int]] = defaultdict(list)

    for cat, ag, path, d in loaded:
        is_pulse = "PULSE" in ag.upper()
        grp = "pulse" if is_pulse else ("09_10" if cat.startswith(("09_", "10_")) else "01_08")
        ag_label = f"{cat}/{ag}"

        for tk in sorted(ref_top_keys - set(d.keys())):
            top_missing_vs_ref[tk].append(ag_label)
        for mk in sorted(ref_mfg_keys - set(d.get("manufacturing_records", {}).keys())):
            mfg_missing_vs_ref[mk].append(ag_label)

        secs = d.get("sections", {})
        ag_missing_ref = []
        ag_missing_pulse = []
        for sid in ref_secs:
            s_keys = set(secs.get(sid, {}).keys())
            for mk in sorted(ref_sec_keys[sid] - s_keys):
                missing_vs_ref_by_key[f"{sid}.{mk}"].append(ag_label)
                ag_missing_ref.append(f"{sid}.{mk}")
            for mk in sorted(pulse_sec_keys[sid] - s_keys):
                missing_vs_pulse_by_key[f"{sid}.{mk}"].append(ag_label)
                ag_missing_pulse.append(f"{sid}.{mk}")

            slen = section_char_len(secs.get(sid, {}))
            if not is_pulse:
                group_lens[grp][sid].append(slen)
                group_lens["all_specialists"][sid].append(slen)

        # Nested list subkeys & counts
        for sid, f in LIST_CHECKS:
            ak = list_item_keys(secs.get(sid, {}), f)
            for mk in sorted(ref_list_subkeys[(sid, f)] - ak):
                nested_missing_vs_ref[f"{sid}.{f}[].{mk}"].append(ag_label)
            cnt = len(secs.get(sid, {}).get(f, []))
            list_count_stats[f"{sid}.{f}"][grp].append(cnt)

        rms = secs.get("I-06", {}).get("substantive_realization", {}).get("reasoning_mechanisms", [])
        rm_count_stats[grp].append(len(rms))
        ak_rm = set()
        for item in rms:
            if isinstance(item, dict):
                ak_rm.update(item.keys())
        for mk in sorted(ref_rm_keys - ak_rm):
            nested_missing_vs_ref[f"I-06.substantive_realization.reasoning_mechanisms[].{mk}"].append(ag_label)

        # Check standalone MI and MKH
        agent_root = path.parent.parent
        mi_files = list((agent_root / "mi").glob("MI-*.yaml"))
        mkh_files = list((agent_root / "mkh").glob("MKH-*.yaml"))
        if not mi_files:
            standalone_issues.append(f"{ag_label}: missing standalone MI-*.yaml")
        if not mkh_files:
            standalone_issues.append(f"{ag_label}: missing standalone MKH-*.yaml")
        if mi_files:
            mi_d = load_yaml(mi_files[0])
            mi_secs = mi_d.get("sections", {})
            # Compare MI sections against compiled MIKH I-02..I-26
            for i in range(2, 27):
                sid = f"I-{i:02d}"
                if mi_secs.get(sid) != secs.get(sid):
                    standalone_issues.append(f"{ag_label}: standalone MI {sid} differs from compiled MIKH {sid}")
        if mkh_files:
            mkh_d = load_yaml(mkh_files[0])
            mkh_secs = mkh_d.get("sections", {})
            for k in range(2, 30):
                sid = f"K-{k:02d}"
                if mkh_secs.get(sid) != secs.get(sid):
                    standalone_issues.append(f"{ag_label}: standalone MKH {sid} differs from compiled MIKH {sid}")

        agent_summaries.append({
            "category": cat,
            "agent": ag,
            "group": grp,
            "bytes": path.stat().st_size,
            "lines": len(path.read_text(encoding="utf-8").splitlines()),
            "missing_vs_ref_count": len(ag_missing_ref),
            "missing_vs_pulse_count": len(ag_missing_pulse),
        })

    # 6. Boilerplate / exact-string sharing across the 29 specialists per section
    specialist_loaded = [x for x in loaded if "PULSE" not in x[1].upper()]
    boilerplate_by_sec = {}
    for sid in ref_secs:
        # Compare serialized section strings and leaf string values
        leaf_sets = []
        for _, _, _, d in specialist_loaded:
            sec = d["sections"][sid]
            leaves = set()
            def collect(o):
                if isinstance(o, str):
                    s = o.strip()
                    if len(s) >= 40:
                        leaves.add(s)
                elif isinstance(o, dict):
                    for v in o.values():
                        collect(v)
                elif isinstance(o, list):
                    for it in o:
                        collect(it)
            collect(sec)
            leaf_sets.append(leaves)
        # How many leaves appear in >= 50% of specialists?
        counts = defaultdict(int)
        for ls in leaf_sets:
            for s in ls:
                counts[s] += 1
        shared_half = sum(1 for s, c in counts.items() if c >= len(specialist_loaded) // 2)
        avg_leaves = sum(len(ls) for ls in leaf_sets) / max(1, len(leaf_sets))
        shared_pct = (shared_half / avg_leaves * 100.0) if avg_leaves > 0 else 0.0
        boilerplate_by_sec[sid] = {
            "avg_long_strings": round(avg_leaves, 1),
            "identical_in_half_plus_agents": shared_half,
            "shared_pct": round(shared_pct, 1),
        }

    print("=== 1. TOP-LEVEL KEYS MISSING vs SCIA_REF ===")
    for k, ags in sorted(top_missing_vs_ref.items()):
        print(f"  {k}: missing in {len(ags)}/{len(loaded)} agents (e.g. {ags[:3]})")
    if not top_missing_vs_ref:
        print("  NONE!")

    print("\n=== 2. MANUFACTURING_RECORDS KEYS MISSING vs SCIA_REF ===")
    for k, ags in sorted(mfg_missing_vs_ref.items()):
        print(f"  manufacturing_records.{k}: missing in {len(ags)}/{len(loaded)} agents")
    if not mfg_missing_vs_ref:
        print("  NONE!")

    print("\n=== 3. SECTION-LEVEL KEYS MISSING vs SCIA_REF (ALL 79 SECTIONS) ===")
    for k, ags in sorted(missing_vs_ref_by_key.items()):
        print(f"  {k}: missing in {len(ags)}/{len(loaded)} agents (first: {ags[0]}, last: {ags[-1]})")
    if not missing_vs_ref_by_key:
        print("  NONE!")

    print("\n=== 4. SECTION-LEVEL KEYS MISSING vs PULSE-REF ===")
    for k, ags in sorted(missing_vs_pulse_by_key.items()):
        print(f"  {k}: missing in {len(ags)}/{len(loaded)} agents (first: {ags[0]}, last: {ags[-1]})")
    if not missing_vs_pulse_by_key:
        print("  NONE!")

    print("\n=== 5. NESTED LIST ITEM SUB-KEYS MISSING vs SCIA_REF ===")
    for k, ags in sorted(nested_missing_vs_ref.items()):
        print(f"  {k}: missing in {len(ags)}/{len(loaded)} agents")
    if not nested_missing_vs_ref:
        print("  NONE!")

    print("\n=== 6. STRUCTURED ELEMENT COUNTS (SCIA_REF vs PULSE vs 01..08 vs 09..10) ===")
    print(f"  {'Field':38s} | {'REF':>4s} | {'PULSE':>5s} | {'01..08 (min-max)':>16s} | {'09..10 (min-max)':>16s}")
    def rng(vals):
        return f"{min(vals)}-{max(vals)}" if vals else "-"
    print(f"  {'I-06.reasoning_mechanisms':38s} | {ref_rm_count:4d} | {rm_count_stats['pulse'][0]:5d} | {rng(rm_count_stats['01_08']):>16s} | {rng(rm_count_stats['09_10']):>16s}")
    for sid, f in LIST_CHECKS:
        key = f"{sid}.{f}"
        print(f"  {key:38s} | {ref_list_counts[(sid,f)]:4d} | {pulse_list_counts[(sid,f)]:5d} | {rng(list_count_stats[key]['01_08']):>16s} | {rng(list_count_stats[key]['09_10']):>16s}")

    print("\n=== 7. SECTION-BY-SECTION DEPTH RATIO (01..08 & 09..10 vs SCIA_REF & PULSE) ===")
    print(f"  {'Sec':6s} | {'REF':>6s} | {'PULSE':>6s} | {'01..08 avg':>10s} | {'09..10 avg':>10s} | {'09/01%':>7s} | {'01/REF%':>7s} | {'Shared%':>7s}")
    thin_sections = []
    for sid in ref_secs:
        rlen = ref_sec_lens[sid]
        plen = pulse_sec_lens[sid]
        avg01 = sum(group_lens["01_08"][sid]) / len(group_lens["01_08"][sid])
        avg09 = sum(group_lens["09_10"][sid]) / len(group_lens["09_10"][sid])
        r09_01 = (avg09 / avg01 * 100.0) if avg01 else 0.0
        r01_ref = (avg01 / rlen * 100.0) if rlen else 0.0
        sh = boilerplate_by_sec[sid]["shared_pct"]
        flag = ""
        if r09_01 < 85.0 or r01_ref < 55.0 or sh >= 60.0:
            flag = " <-- FLAG"
            thin_sections.append((sid, rlen, plen, round(avg01), round(avg09), round(r09_01, 1), round(r01_ref, 1), sh))
        print(f"  {sid:6s} | {rlen:6d} | {plen:6d} | {avg01:10.0f} | {avg09:10.0f} | {r09_01:6.1f}% | {r01_ref:6.1f}% | {sh:6.1f}%{flag}")

    print(f"\n=== 8. STANDALONE MI/MKH PARITY ISSUES: {len(standalone_issues)} ===")
    for iss in standalone_issues[:25]:
        print(f"  - {iss}")

    # Save full JSON report
    OUT_JSON.write_text(json.dumps({
        "scia_ref": {"bytes": ref_total_bytes, "lines": ref_total_lines, "sections": len(ref_secs)},
        "top_missing_vs_ref": dict(top_missing_vs_ref),
        "mfg_missing_vs_ref": dict(mfg_missing_vs_ref),
        "section_keys_missing_vs_ref": {k: len(v) for k, v in missing_vs_ref_by_key.items()},
        "section_keys_missing_vs_pulse": {k: len(v) for k, v in missing_vs_pulse_by_key.items()},
        "nested_subkeys_missing_vs_ref": {k: len(v) for k, v in nested_missing_vs_ref.items()},
        "flagged_sections": thin_sections,
        "standalone_issues_count": len(standalone_issues),
        "agent_summaries": agent_summaries,
    }, indent=2), encoding="utf-8")
    print(f"\nSaved JSON report to: {OUT_JSON}")


if __name__ == "__main__":
    main()
