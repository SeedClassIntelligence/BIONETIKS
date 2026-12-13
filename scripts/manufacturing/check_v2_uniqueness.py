#!/usr/bin/env python3
"""Check verbatim string uniqueness across upgraded V2.0 agents in one or more directories."""
import sys
from collections import defaultdict
from pathlib import Path
import yaml

CHECK_SECS = ["I-07", "I-09", "K-06", "K-07", "K-08", "K-09", "K-11", "K-14", "K-15", "K-17", "C-13", "C-14", "C-16", "C-22", "C-25"]

def collect_strings(obj, out):
    if isinstance(obj, str):
        s = obj.strip()
        if len(s) >= 45:
            out.add(s)
    elif isinstance(obj, dict):
        for v in obj.values():
            collect_strings(v, out)
    elif isinstance(obj, list):
        for x in obj:
            collect_strings(x, out)

def main():
    dirs = [Path(p) for p in sys.argv[1:]]
    docs = []
    for d in dirs:
        mp = next((d / "mikh").glob("MIKH-*.yaml"))
        docs.append((d.name, yaml.safe_load(mp.read_text(encoding="utf-8"))["sections"]))
    print(f"Uniqueness check across {len(docs)} agents: {[x[0] for x in docs]}")
    for sid in CHECK_SECS:
        sets = []
        for _, secs in docs:
            s = set()
            collect_strings(secs[sid], s)
            sets.append(s)
        counts = defaultdict(int)
        for s in sets:
            for item in s:
                counts[item] += 1
        shared = sum(1 for _, c in counts.items() if c > 1)
        total_avg = sum(len(s) for s in sets) / len(sets)
        pct = (shared / total_avg * 100.0) if total_avg else 0.0
        print(f"  {sid:5s}: avg_strings={total_avg:5.1f}, shared_across_agents={shared:3d} ({pct:4.1f}%)")

if __name__ == "__main__":
    main()
