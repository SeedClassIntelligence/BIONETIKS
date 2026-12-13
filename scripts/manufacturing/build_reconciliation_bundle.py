import json
import pathlib
import re
import shutil
from datetime import datetime, timezone

begs_dir = pathlib.Path(r"C:\Users\SEEDN\.gemini\antigravity\brain\763172d5-514a-48a3-acfe-60aa1be5a750\begs_volumes")
local_dst = pathlib.Path(r"C:\Users\SEEDN\Documents\Bionetiks-Master-Architecture")
local_dst.mkdir(parents=True, exist_ok=True)

updates = [
    ("begs-00-master-index", "00_BEGS_Master_Index_All_15_Volumes.md", "BEGS_Master_Index_All_15_Volumes.md", "BEGS 00 — Master Index (All 15 Volumes + 36 Agents + 24 Principles)"),
    ("begs-06-volume-vi", "06_BEGS_Volume_VI_Executive_Expert_Divisions_Specialized_Intelligence.md", "BEGS_Volume_VI_Executive_Expert_Divisions_Specialized_Intelligence.md", "BEGS 06 — Volume VI: Executive Expert Divisions & Specialized Intelligence (Aligned)"),
    ("begs-16-canonical-36-agent-roster", "16_BEGS_Canonical_36_Agent_Biological_Roster.md", "BEGS_Canonical_36_Agent_Biological_Roster.md", "BEGS 16 — Canonical 36-Agent Biological Alignment Roster (BIO-01 to BIO-36)"),
    ("begs-17-original-24-principles", "17_BEGS_Original_24_Principles_Canonical_Standard.md", "BEGS_Original_24_Principles_Canonical_Standard.md", "BEGS 17 — Original 24 Bionetiks Principles (Canonical Verbatim Standard)"),
]

now_iso = datetime.now(timezone.utc).replace(microsecond=0).isoformat()
conversations = []

for doc_id, dst_name, src_name, title in updates:
    src_file = begs_dir / src_name
    shutil.copy2(src_file, local_dst / dst_name)
    raw = src_file.read_text(encoding="utf-8").strip()
    parts = re.split(r"(?m)(?=^##? (?:Section\s+\d+|Organ System\s+\d+|Part\s+[IVX]+))", raw)
    chunks = [p.strip() for p in parts if p.strip()]
    messages = [
        {
            "id": f"{doc_id}-v2-part-{idx:02d}",
            "role": "user" if idx == 1 else "assistant",
            "content": ch,
            "created_at": now_iso,
        }
        for idx, ch in enumerate(chunks, 1)
    ]
    conversations.append(
        {
            "id": doc_id,
            "source_platform": "bionetiks_begs",
            "title": title,
            "created_at": now_iso,
            "updated_at": now_iso,
            "messages": messages,
        }
    )

out_path = pathlib.Path(
    r"C:\Users\SEEDN\.gemini\antigravity\brain\763172d5-514a-48a3-acfe-60aa1be5a750\scratch\begs_reconciliation_bundle.json"
)
out_path.write_text(json.dumps({"conversations": conversations}, ensure_ascii=False), encoding="utf-8")
print(f"LOCAL BACKUP COUNT: {len(list(local_dst.glob('*.md')))} files")
print(f"BUILT RECONCILIATION BUNDLE: {len(conversations)} docs | {sum(len(c['messages']) for c in conversations)} chunks | {out_path.stat().st_size:,} bytes")
