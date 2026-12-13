import json
import pathlib
import shutil
from datetime import datetime, timezone

src_dir = pathlib.Path(r"C:\Users\SEEDN\.gemini\antigravity\brain\763172d5-514a-48a3-acfe-60aa1be5a750\begs_volumes\genomes")
local_dst = pathlib.Path(r"C:\Users\SEEDN\Documents\Bionetiks-Master-Architecture\genomes")
local_dst.mkdir(parents=True, exist_ok=True)

GENOMES = [
    ("begs-genome-00-pulse", "00_PULSE_Reference_Executive_Genome.md", "GENOME 00 — Pulse (Reference Executive Conductor · PULSE-REF)"),
    ("begs-genome-01-bio01", "01_BIO-01_Strategic_Planner_AI_Genome.md", "GENOME 01 [Brain] — BIO-01 Strategic Planner AI"),
    ("begs-genome-02-bio02", "02_BIO-02_Risk_Assessment_AI_Genome.md", "GENOME 02 [Brain] — BIO-02 Risk Assessment AI"),
    ("begs-genome-03-bio03", "03_BIO-03_Competitive_Intelligence_AI_Brain_Genome.md", "GENOME 03 [Brain] — BIO-03 Competitive Intelligence AI (Brain)"),
]

now_iso = datetime.now(timezone.utc).replace(microsecond=0).isoformat()
conversations = []

for gid, fname, title in GENOMES:
    shutil.copy2(src_dir / fname, local_dst / fname)
    raw = (src_dir / fname).read_text(encoding="utf-8").strip()
    conversations.append(
        {
            "id": gid,
            "source_platform": "bionetiks_begs",
            "title": title,
            "created_at": now_iso,
            "updated_at": now_iso,
            "messages": [
                {
                    "id": f"{gid}-v1",
                    "role": "assistant",
                    "content": raw,
                    "created_at": now_iso,
                }
            ],
        }
    )

out_path = pathlib.Path(
    r"C:\Users\SEEDN\.gemini\antigravity\brain\763172d5-514a-48a3-acfe-60aa1be5a750\scratch\begs_genomes_wave1_bundle.json"
)
out_path.write_text(json.dumps({"conversations": conversations}, ensure_ascii=False), encoding="utf-8")
print(f"LOCAL GENOMES SAVED: {len(list(local_dst.glob('*.md')))} files in {local_dst}")
print(f"BUILT WAVE 1 BUNDLE: {len(conversations)} genomes | {out_path.stat().st_size:,} bytes")
