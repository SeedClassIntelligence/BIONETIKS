"""Extract all 79 exact section headings and field schemas from MIKH DIRECT-79 V1.2 YAML + verifier."""
from __future__ import annotations

import pathlib
import yaml

p = pathlib.Path(
    r"C:\Users\SEEDN\Downloads\SCIA-MIKH-Factory\MIKH-written-claim-evidence-review-DIRECT-79-V1.2.yaml"
)
data = yaml.safe_load(p.read_text(encoding="utf-8"))
secs = data["sections"]

lines = [
    "# SCIA CANONICAL 79-SECTION MI / MKH / MIKH MANUFACTURING FRAMEWORK REFERENCE",
    "",
    "**Source Verified Directly From:** `MIKH-written-claim-evidence-review-DIRECT-79-V1.2.yaml` (`SCIA-MIKH-Factory`)",
    "**Architectural Origin:** William Darnell Jernigan IV — The Original Seed",
    "**Total Canonical Sections:** **79** (`ID-01` + **25 MI sections `I-02..I-26`** + **28 MKH sections `K-02..K-29`** + **25 MIKH Integration sections `C-02..C-26`**)",
    "**Honesty & Provenance States Required:** `MODEL_CONSTRUCTED`, `SOURCE_SUPPORTED`, `EXTERNALLY_VERIFIED`, `PERFORMANCE_TESTED`, `CERTIFIED` (zero fabricated citations, credentials, or self-certification).",
    "",
    "---",
    "",
    "| # | Section ID | Part | Section Name / Title | Required Canonical Fields |",
    "| :---: | :---: | :--- | :--- | :--- |",
]

for idx, (sec_id, body) in enumerate(secs.items(), 1):
    if sec_id == "ID-01":
        part = "Unified Identity (MI + MKH + MIKH Sec 1)"
    elif sec_id.startswith("I-"):
        part = "Part I — MI (Module of Intelligence)"
    elif sec_id.startswith("K-"):
        part = "Part II — MKH (Module of Know-How)"
    else:
        part = "Part III — MIKH (Compiled Integration)"
    if isinstance(body, dict):
        title = str(
            body.get("canonical_title")
            or body.get("section_title")
            or body.get("title")
            or body.get("name")
            or body.get("section_name")
            or ""
        )
        keys = [
            k
            for k in body.keys()
            if k not in ("section_id", "part", "canonical_title", "original_requirement_groups", "section_title", "title", "section_name", "section_number")
        ]
        fstr = ", ".join(f"`{k}`" for k in keys[:10])
        if len(keys) > 10:
            fstr += f" (+{len(keys) - 10} more)"
    else:
        title = ""
        fstr = ""
    lines.append(f"| {idx:02d} | **`{sec_id}`** | {part} | {title} | {fstr} |")

out_md = "\n".join(lines) + "\n"
for dst in [
    pathlib.Path(
        r"C:\Users\SEEDN\.gemini\antigravity\brain\763172d5-514a-48a3-acfe-60aa1be5a750\begs_volumes\BEGS_SCIA_79_Section_MI_MKH_MIKH_Blueprint.md"
    ),
    pathlib.Path(
        r"C:\Users\SEEDN\Documents\Bionetiks-Master-Architecture\00_Master_BEGS_Standard\18_SCIA_Canonical_79_Section_MI_MKH_MIKH_Blueprint.md"
    ),
]:
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_text(out_md, encoding="utf-8")

print(f"EXTRACTED ALL {len(secs)} EXACT SECTIONS!")
for l in lines[10:25]:
    print(l)
print("...")
for l in lines[36:45]:
    print(l)
print("...")
for l in lines[65:75]:
    print(l)
