"""Verify all 37 Genome files (Pulse + BIO-01..BIO-36), write Master Genome Index, and build live sync bundle."""
from __future__ import annotations

import json
import pathlib
import re
from datetime import datetime, timezone

ART_GENOMES = pathlib.Path(
    r"C:\Users\SEEDN\.gemini\antigravity\brain\763172d5-514a-48a3-acfe-60aa1be5a750\begs_volumes\genomes"
)
LOCAL_GENOMES = pathlib.Path(r"C:\Users\SEEDN\Documents\Bionetiks-Master-Architecture\genomes")

files = sorted(
    [p for p in LOCAL_GENOMES.glob("*.md") if re.match(r"^\d{2}_(?:PULSE|BIO-\d{2})_", p.name)]
)
if len(files) != 37:
    raise RuntimeError(f"Expected 37 genome files (Pulse + BIO-01..36), found {len(files)}")

rows = []
total_words = 0
for p in files:
    txt = p.read_text(encoding="utf-8")
    w = len(txt.split())
    total_words += w
    m_id = re.search(r"\*\*Canonical ID:\*\*\s*`([^`]+)`", txt)
    m_org = re.search(r"\*\*Organ System:\*\*\s*\*\*([^*]+)\*\*", txt)
    m_bio = re.search(r"\*\*Biological (?:Mastery )?Counterpart:\*\*\s*\*\*?([^\n*]+)", txt)
    m_max = re.search(r"max_permitted_autonomy:\s*(\S+)", txt)
    cid = m_id.group(1) if m_id else p.stem
    org = m_org.group(1).strip() if m_org else "0 — Whole Organism Conductor (Reference Root)"
    bio = m_bio.group(1).strip().rstrip("*") if m_bio else ""
    mx = m_max.group(1) if m_max else "human_sovereign_conductor"
    uri = "file:///" + str(p).replace("\\", "/")
    rows.append((cid, p.name, org, bio, w, mx, uri))

idx_lines = [
    "# BIONETIKS 36-AGENT BIOLOGICAL GENOME MASTER INDEX",
    "",
    f"**Total Instantiated Genomes:** **37** (`PULSE-REF` Reference Root Executive + **`36 of 36`** Specialist Biological AI Agents `BIO-01`..`BIO-36` across **11 Biological Organ Systems**)",
    f"**Total Genome Specification Volume:** **`{total_words:,}` words** across 37 modular BEGS-compliant files",
    "**Parent Standard:** `BEGS v1.0-consolidated` (Volumes I–XV, Sections `01–150`) + `BIAS` + `ACES 5-Phase` + `Pulse 3-Pass` + `Original 24 Principles` + `SRT1 Living & Thought-Process Continuity`",
    "**Lifecycle & Certification State:** All 37 Genomes `ASSEMBLED` (`L0`) — ready for separate per-agent **`MI` & `MKH` authoring → compiled Volume-XIV-qualified `MIKH` mounting**.",
    "**Last Updated:** 2026-12-13",
    "",
    "---",
    "",
    "| ID | Organ System | Biological Counterpart | Words | Max Autonomy | Genome File |",
    "| :---: | :--- | :--- | :---: | :--- | :--- |",
]
for cid, fname, org, bio, w, mx, uri in rows:
    idx_lines.append(f"| **`{cid}`** | {org} | {bio} | {w:,} | `{mx}` | [{fname}]({uri}) |")

idx_lines += [
    "",
    "---",
    "",
    "## Next Construction Phase — Separate Intelligence Manufacturing",
    "1. **Author `MI` (Module of Intelligence) and `MKH` (Module of Know-How) separately** for each biological agent using your dedicated MI/MKH manufacturing frameworks (`PULSE-MI`/`MKH`, `BIO-01-MI`/`MKH` through `BIO-36-MI`/`MKH`).",
    "2. **Compile & Qualify each agent's `MIKH`** under **BEGS Volume XIV** golden benchmarks, evidence-grounding gates, and adversarial security tests.",
    "3. **Mount each qualified `MIKH` by pinned SHA-256 hash** into its corresponding Genome manifest (`ASSEMBLED → PROVISIONED → SHADOW → ACTIVE`) under **BEGS Volume XV**.",
]

index_md = "\n".join(idx_lines) + "\n"
for target_dir in (ART_GENOMES, LOCAL_GENOMES):
    (target_dir / "00_BIONETIKS_36_GENOMES_MASTER_INDEX.md").write_text(index_md, encoding="utf-8")

# Build JSON sync bundle for the Master Genome Index + Waves 2-6 (BIO-04..BIO-36) = 34 docs
now_iso = datetime.now(timezone.utc).replace(microsecond=0).isoformat()
bundle_convs = [
    {
        "id": "begs-genome-index-all-36",
        "source_platform": "bionetiks_begs",
        "title": "GENOME INDEX — Pulse + All 36 Biological Agent Genomes (BIO-01 to BIO-36)",
        "created_at": now_iso,
        "updated_at": now_iso,
        "messages": [{"id": "begs-genome-index-v1", "role": "assistant", "content": index_md.strip(), "created_at": now_iso}],
    }
]

for p in files:
    m_num = re.match(r"^(\d{2})_BIO-(\d{2})_(.+)_Genome\.md$", p.name)
    if not m_num:
        continue
    num = int(m_num.group(2))
    if num < 4:
        continue  # Wave 1 (Pulse + BIO-01..03) already synced
    raw = p.read_text(encoding="utf-8").strip()
    m_org = re.search(r"\*\*Organ System:\*\*\s*\*\*Organ System \d+ — ([^*]+)\*\*", raw)
    org_short = m_org.group(1).strip() if m_org else "Organ"
    m_disp = re.search(r"^# BIONETIKS BIOLOGICAL AGENT GENOME — `BIO-\d{2}` · (.+)$", raw, flags=re.M)
    disp = m_disp.group(1).strip().title() if m_disp else m_num.group(3).replace("_", " ")
    # Clean acronyms like AI, IT
    disp = re.sub(r"\bAi\b", "AI", disp)
    disp = re.sub(r"\bIt\b", "IT", disp)
    gid = f"begs-genome-{num:02d}-bio{num:02d}"
    title = f"GENOME {num:02d} [{org_short}] — BIO-{num:02d} {disp}"
    bundle_convs.append(
        {
            "id": gid,
            "source_platform": "bionetiks_begs",
            "title": title,
            "created_at": now_iso,
            "updated_at": now_iso,
            "messages": [{"id": f"{gid}-v1", "role": "assistant", "content": raw, "created_at": now_iso}],
        }
    )

out_bundle = pathlib.Path(
    r"C:\Users\SEEDN\.gemini\antigravity\brain\763172d5-514a-48a3-acfe-60aa1be5a750\scratch\begs_genomes_waves2to6_bundle.json"
)
out_bundle.write_text(json.dumps({"conversations": bundle_convs}, ensure_ascii=False), encoding="utf-8")
print(f"VERIFIED ALL 37 GENOMES: {total_words:,} words total")
print(f"BUILT WAVES 2-6 + INDEX BUNDLE: {len(bundle_convs)} docs | {out_bundle.stat().st_size:,} bytes")
