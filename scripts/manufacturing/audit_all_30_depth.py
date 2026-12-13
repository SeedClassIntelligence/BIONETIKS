from __future__ import annotations
import json, statistics, yaml
from pathlib import Path

root = Path(r"C:\Users\SEEDN\Documents\Bionetiks-Master-Architecture")
mikh_files = sorted(root.glob("*/*/mikh/*.yaml"))
print(f"Total compiled MIKH files found: {len(mikh_files)}")

rows = []
all_k09_texts = {}
all_i05_texts = {}
for p in mikh_files:
    raw = p.read_text(encoding="utf-8")
    data = yaml.safe_load(raw)
    secs = data.get("sections", {})
    sec_lens = [len(json.dumps(v, default=str)) for v in secs.values()]
    k09 = secs.get("K-09", {})
    meths = k09.get("methodologies", [])
    k13 = secs.get("K-13", {})
    skls = k13.get("internal_skill_assets", [])
    i05_len = len(json.dumps(secs.get("I-05", {}), default=str))
    i06_len = len(json.dumps(secs.get("I-06", {}), default=str))
    k09_len = len(json.dumps(k09, default=str))
    k13_len = len(json.dumps(k13, default=str))
    cat = p.parents[2].name[:12]
    agent = p.parents[1].name
    rows.append((cat, agent, len(raw.splitlines()), len(raw), len(secs), len(meths), len(skls), i05_len, i06_len, k09_len, k13_len, min(sec_lens)))
    all_k09_texts[agent] = set(json.dumps(k09, default=str).lower().split())
    all_i05_texts[agent] = set(json.dumps(secs.get("I-05", {}), default=str).lower().split())

print(f"{'Cat':<13} {'Agent':<18} {'Lines':>5} {'KB':>6} {'Secs':>4} {'Mth':>3} {'Skl':>3} {'I05':>5} {'I06':>5} {'K09':>6} {'K13':>5} {'MinSec':>6}")
print("-" * 92)
for r in rows:
    print(f"{r[0]:<13} {r[1]:<18} {r[2]:>5} {r[3]/1024:>5.1f}K {r[4]:>4} {r[5]:>3} {r[6]:>3} {r[7]:>5} {r[8]:>5} {r[9]:>6} {r[10]:>5} {r[11]:>6}")

recent = ["BIO-02_Vigil", "BIO-15_Canon", "BIO-16_Vera", "BIO-22_Cipher", "BIO-28_Sentinel", "BIO-29_Aegis", "BIO-30_Triage", "BIO-04_Aura", "BIO-05_Spark", "BIO-06_Vitalis"]
sims_k09, sims_i05 = [], []
for i in range(len(recent)):
    for j in range(i + 1, len(recent)):
        a, b = all_k09_texts.get(recent[i], set()), all_k09_texts.get(recent[j], set())
        if a and b:
            sims_k09.append((len(a & b) / len(a | b), recent[i], recent[j]))
        ia, ib = all_i05_texts.get(recent[i], set()), all_i05_texts.get(recent[j], set())
        if ia and ib:
            sims_i05.append((len(ia & ib) / len(ia | ib), recent[i], recent[j]))

sims_k09.sort(reverse=True)
sims_i05.sort(reverse=True)
print("\nMedian K-09 word-set Jaccard overlap (09_Immune + 10_Endocrine):", round(statistics.median([s for s, _, _ in sims_k09]), 3))
print("Highest K-09 overlap:", [(round(s, 3), a, b) for s, a, b in sims_k09[:3]])
print("Median I-05 word-set Jaccard overlap (09_Immune + 10_Endocrine):", round(statistics.median([s for s, _, _ in sims_i05]), 3))
print("Highest I-05 overlap:", [(round(s, 3), a, b) for s, a, b in sims_i05[:3]])
