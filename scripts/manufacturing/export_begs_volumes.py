import json
import os
from pathlib import Path

# 1. Check top-level Downloads files for Volume VII / Executive Methodologies
dl = Path(os.path.expanduser(r"~\Downloads"))
vol7_hits = []
for p in dl.iterdir():
    if p.is_file() and p.suffix.lower() in {".md", ".txt", ".json", ".html"} and p.stat().st_size < 100 * 1024 * 1024:
        try:
            raw = p.read_text(encoding="utf-8", errors="ignore")
            if "Executive Methodologies" in raw or "VOLUME VII" in raw.upper():
                vol7_hits.append(str(p))
        except Exception:
            pass
print("Volume VII local hits:", vol7_hits)

# 2. Extract complete verbatim Volumes I - VI from Core Body Functions Business Ideas (67153f4c-2d78-8012-b2c1-97def3e45e22)
conv_id = "67153f4c-2d78-8012-b2c1-97def3e45e22"
data = json.load(open(r"C:\Users\SEEDN\Downloads\CHAT GPT\conversations-002.json", "r", encoding="utf-8"))
target = next(c for c in data if c.get("id") == conv_id or c.get("conversation_id") == conv_id)
mapping = target["mapping"]
cur = target["current_node"]
chain = []
seen = set()
while cur and cur not in seen and cur in mapping:
    seen.add(cur)
    chain.append(mapping[cur])
    cur = mapping[cur].get("parent")
chain.reverse()

msgs = []
for node in chain:
    m = node.get("message")
    if not m:
        continue
    role = (m.get("author") or {}).get("role")
    parts = (m.get("content") or {}).get("parts") or []
    text = "\n".join(p for p in parts if isinstance(p, str)).strip()
    if text and role in ("user", "assistant"):
        msgs.append((role, text))

vol_specs = [
    (124, "BEGS_Volume_I_Executive_Identity.md", "Volume I — Executive Identity (Sections 01–10)"),
    (126, "BEGS_Volume_II_Biological_Foundation.md", "Volume II — Biological Foundation (Sections 11–20)"),
    (133, "BEGS_Volume_III_Organizational_Physiology.md", "Volume III — Organizational Physiology (Sections 21–30)"),
    (135, "BEGS_Volume_IV_Executive_Cognitive_Architecture.md", "Volume IV — Executive Cognitive Architecture (Sections 31–40)"),
    (137, "BEGS_Volume_V_Executive_Governance_Constitutional_Authority.md", "Volume V — Executive Governance & Constitutional Authority (Sections 41–50)"),
    (139, "BEGS_Volume_VI_Executive_Expert_Divisions_Specialized_Intelligence.md", "Volume VI — Executive Expert Divisions & Specialized Intelligence (Sections 51–60)"),
]

out_dir = Path(r"C:\Users\SEEDN\.gemini\antigravity\brain\763172d5-514a-48a3-acfe-60aa1be5a750\begs_volumes")
out_dir.mkdir(parents=True, exist_ok=True)

combined_parts = [
    "# Bionetiks Executive Genome Standard (BEGS) — Recovered Volumes I–VI (Verbatim)\n",
    "> Extracted verbatim from your ChatGPT thread **Core Body Functions Business Ideas** (`67153f4c-2d78-8012-b2c1-97def3e45e22`).\n",
]

for idx, fname, label in vol_specs:
    role, raw = msgs[idx]
    assert role == "assistant", f"Unexpected role at {idx}: {role}"
    # Strip only brief conversational wrapper before '# BIONETIKS' / '**BIONETIKS' if present on Vol I/II
    clean_text = raw
    for marker in ("# BIONETIKS EXECUTIVE GENOME STANDARD", "**BIONETIKS EXECUTIVE GENOME STANDARD", "BIONETIKS EXECUTIVE GENOME STANDARD"):
        pos = clean_text.find(marker)
        if pos != -1 and pos < 900:
            clean_text = clean_text[pos:]
            break
    (out_dir / fname).write_text(clean_text.strip() + "\n", encoding="utf-8")
    words = len(clean_text.split())
    print(f"Wrote {fname}: {len(clean_text):,} chars ({words:,} words)")
    combined_parts.append(f"\n---\n\n{clean_text.strip()}\n")

(out_dir / "BEGS_Volumes_I_to_VI_Complete.md").write_text("\n".join(combined_parts), encoding="utf-8")
print("Wrote combined master file:", (out_dir / "BEGS_Volumes_I_to_VI_Complete.md").stat().st_size, "bytes")
