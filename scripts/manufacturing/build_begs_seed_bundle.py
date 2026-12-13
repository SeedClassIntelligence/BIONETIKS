import json
import pathlib
import re
from datetime import datetime, timezone

src_dir = pathlib.Path(r"C:\Users\SEEDN\Documents\Bionetiks-Master-Architecture")
out_path = pathlib.Path(
    r"C:\Users\SEEDN\.gemini\antigravity\brain\763172d5-514a-48a3-acfe-60aa1be5a750\scratch\begs_seed_bundle.json"
)

DOCS = [
    ("begs-00-master-index", "00_BEGS_Master_Index_All_15_Volumes.md", "BEGS 00 — Master Index (All 15 Volumes, Sections 01–150)"),
    ("begs-01-volume-i", "01_BEGS_Volume_I_Executive_Identity.md", "BEGS 01 — Volume I: Executive Identity (Sections 01–10)"),
    ("begs-02-volume-ii", "02_BEGS_Volume_II_Biological_Foundation.md", "BEGS 02 — Volume II: Biological Foundation (Sections 11–20)"),
    ("begs-03-volume-iii", "03_BEGS_Volume_III_Organizational_Physiology.md", "BEGS 03 — Volume III: Organizational Physiology (Sections 21–30)"),
    ("begs-04-volume-iv", "04_BEGS_Volume_IV_Executive_Cognitive_Architecture.md", "BEGS 04 — Volume IV: Executive Cognitive Architecture (Sections 31–40)"),
    ("begs-05-volume-v", "05_BEGS_Volume_V_Executive_Governance_Constitutional_Authority.md", "BEGS 05 — Volume V: Executive Governance & Constitutional Authority (Sections 41–50)"),
    ("begs-06-volume-vi", "06_BEGS_Volume_VI_Executive_Expert_Divisions_Specialized_Intelligence.md", "BEGS 06 — Volume VI: Executive Expert Divisions & Specialized Intelligence (Sections 51–60)"),
    ("begs-07-volume-vii", "07_BEGS_Volume_VII_Executive_Methodologies_Applied_Intelligence.md", "BEGS 07 — Volume VII: Executive Methodologies & Applied Intelligence (Sections 61–70)"),
    ("begs-08-volume-viii", "08_BEGS_Volume_VIII_Executive_Operational_Architecture.md", "BEGS 08 — Volume VIII: Executive Operational Architecture (Sections 71–80)"),
    ("begs-09-volume-ix", "09_BEGS_Volume_IX_Executive_Communication_Interoperability.md", "BEGS 09 — Volume IX: Executive Communication & Interoperability (Sections 81–90)"),
    ("begs-10-volume-x", "10_BEGS_Volume_X_Executive_Technology_Tools_Automation.md", "BEGS 10 — Volume X: Executive Technology, Tools & Automation (Sections 91–100)"),
    ("begs-11-volume-xi", "11_BEGS_Volume_XI_Executive_Knowledge_Memory_Continuity.md", "BEGS 11 — Volume XI: Executive Knowledge, Memory & Continuity (Sections 101–110)"),
    ("begs-12-volume-xii", "12_BEGS_Volume_XII_Executive_Health_Diagnostics_Homeostasis.md", "BEGS 12 — Volume XII: Executive Health, Diagnostics & Homeostasis (Sections 111–120)"),
    ("begs-13-volume-xiii", "13_BEGS_Volume_XIII_Executive_Security_Protection.md", "BEGS 13 — Volume XIII: Executive Security & Protection (Sections 121–130)"),
    ("begs-14-volume-xiv", "14_BEGS_Volume_XIV_Executive_Evaluation_Validation_Certification.md", "BEGS 14 — Volume XIV: Executive Evaluation, Validation & Certification (Sections 131–140)"),
    ("begs-15-volume-xv", "15_BEGS_Volume_XV_Executive_Lifecycle_Evolution.md", "BEGS 15 — Volume XV: Executive Lifecycle & Evolution (Sections 141–150)"),
]

now_iso = datetime.now(timezone.utc).replace(microsecond=0).isoformat()
conversations = []

for doc_id, fname, title in DOCS:
    raw = (src_dir / fname).read_text(encoding="utf-8").strip()
    # Split cleanly by top-level "# Section NN" or "# Volume ... Supporting Specification"
    parts = re.split(r"(?m)(?=^# (?:Section\s+\d+|Volume\s+[IVXLC]+\s+Supporting))", raw)
    chunks = [p.strip() for p in parts if p.strip()]
    messages = []
    for idx, ch in enumerate(chunks, 1):
        messages.append(
            {
                "id": f"{doc_id}-part-{idx:02d}",
                "role": "user" if idx == 1 else "assistant",
                "content": ch,
                "created_at": now_iso,
            }
        )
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

out_path.write_text(json.dumps({"conversations": conversations}, ensure_ascii=False), encoding="utf-8")
total_msgs = sum(len(c["messages"]) for c in conversations)
print(f"BUILT {out_path.name}: {len(conversations)} documents | {total_msgs} section chunks | {out_path.stat().st_size:,} bytes")
