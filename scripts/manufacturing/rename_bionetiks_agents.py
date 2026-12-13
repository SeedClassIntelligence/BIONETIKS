from __future__ import annotations

import json
import shutil
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(r"C:\Users\SEEDN\Documents\Bionetiks-Master-Architecture")
STD = ROOT / "00_Master_BEGS_Standard"
NOW = datetime.now(timezone.utc).replace(microsecond=0).isoformat()

# canonical_id -> (agent_name, modern_title, new_folder_name, legacy_title)
ROSTER = {
    "PULSE-REF": ("Pulse", "Executive Coordination & Organism Conductor", "PULSE-REF_Pulse", "Pulse (Reference Executive)"),
    "BIO-01": ("Cortex", "Strategic Architecture & Long-Horizon Planning Agent", "BIO-01_Cortex", "Strategic Planner AI"),
    "BIO-03": ("Vantage", "Competitive Landscape & Market Signal Agent", "BIO-03_Vantage", "Competitive Intelligence AI (Brain)"),
    "BIO-25": ("Prism", "Deep Market & Demand Research Agent", "BIO-25_Prism", "Market Research AI"),
    "BIO-09": ("Marrow", "Capital & Resource Allocation Agent", "BIO-09_Marrow", "Resource Allocation AI"),
    "BIO-18": ("VeinFlow", "Cash Flow & Liquidity Velocity Agent", "BIO-18_VeinFlow", "Cash Flow AI"),
    "BIO-19": ("Trimline", "Expense Optimization & Margin Discipline Agent", "BIO-19_Trimline", "Expense Optimization AI"),
    "BIO-20": ("YieldCore", "Financial Monitoring & Investment Analysis Agent", "BIO-20_YieldCore", "Financial Monitoring AI / Investment Analysis AI"),
    "BIO-33": ("Aeris", "Revenue Exchange & Marketing Automation Agent", "BIO-33_Aeris", "Marketing Automation AI"),
    "BIO-07": ("Enzyme", "Process Optimization & Throughput Refinement Agent", "BIO-07_Enzyme", "Process Optimization AI"),
    "BIO-08": ("Conduit", "Supply Chain & Vendor Flow Agent", "BIO-08_Conduit", "Supply Chain AI"),
    "BIO-10": ("AutoFlux", "Operational Workflow & Pipeline Automation Agent", "BIO-10_AutoFlux", "Task Automation AI (Lungs / Ops)"),
    "BIO-17": ("Vertebra", "Organizational Design & Structural Architecture Agent", "BIO-17_Vertebra", "Organizational Design AI"),
    "BIO-11": ("Sinew", "Workforce Planning & Capacity Modeling Agent", "BIO-11_Sinew", "Workforce Planning AI"),
    "BIO-12": ("Reflex", "Capability Training & Skill Conditioning Agent", "BIO-12_Reflex", "Training AI"),
    "BIO-13": ("Kinetic", "Team Productivity & Execution Velocity Agent", "BIO-13_Kinetic", "Productivity AI"),
    "BIO-14": ("Tendon", "Execution Task & Tactical Automation Agent", "BIO-14_Tendon", "Task Automation AI (Muscles)"),
    "BIO-21": ("Axon", "IT Infrastructure & Systems Architecture Agent", "BIO-21_Axon", "IT Infrastructure AI"),
    "BIO-23": ("Synapse", "Data Flow, Integration & Telemetry Agent", "BIO-23_Synapse", "Data Flow AI"),
    "BIO-24": ("Relay", "Enterprise Communications & Signal Routing Agent", "BIO-24_Relay", "Communications AI"),
    "BIO-02": ("Vigil", "Pre-Emptive Risk Assessment Agent", "BIO-02_Vigil", "Risk Assessment AI"),
    "BIO-15": ("Canon", "Regulatory Compliance & Policy Adherence Agent", "BIO-15_Canon", "Compliance AI"),
    "BIO-16": ("Vera", "Evidence Integrity, Audit & Verification Agent", "BIO-16_Vera", "Audit AI (Vera)"),
    "BIO-22": ("Cipher", "Network Perimeter & Signal Cybersecurity Agent", "BIO-22_Cipher", "Cybersecurity AI (Nervous)"),
    "BIO-28": ("Sentinel", "Continuous Risk & Threat Monitoring Agent", "BIO-28_Sentinel", "Risk Monitoring AI"),
    "BIO-29": ("Aegis", "Deep Defense & Immune Cybersecurity Agent", "BIO-29_Aegis", "Cybersecurity AI (Immune)"),
    "BIO-30": ("Triage", "Crisis Management & Emergency Containment Agent", "BIO-30_Triage", "Crisis Management AI"),
    "BIO-04": ("Aura", "Culture Monitoring & Organizational Climate Agent", "BIO-04_Aura", "Culture Monitoring AI"),
    "BIO-05": ("Spark", "People Engagement & Alignment Agent", "BIO-05_Spark", "Engagement AI"),
    "BIO-06": ("Vitalis", "Workforce Well-Being & Burnout Prevention Agent", "BIO-06_Vitalis", "Well-Being AI"),
    "BIO-31": ("Echo", "Brand Sentiment & Market Perception Agent", "BIO-31_Echo", "Brand Sentiment AI"),
    "BIO-32": ("Beacon", "Social Media & Public Narrative Agent", "BIO-32_Beacon", "Social Media AI"),
    "BIO-26": ("Genesis", "Innovation & Breakthrough Ideation Agent", "BIO-26_Genesis", "Innovation AI"),
    "BIO-27": ("Forge", "Product Development & Build Realization Agent", "BIO-27_Forge", "Product Development AI"),
    "BIO-34": ("Horizon", "Market Expansion & Territory Entry Agent", "BIO-34_Horizon", "Market Expansion AI"),
    "BIO-35": ("Catalyst", "Strategic Acquisition & Competitive Expansion Agent", "BIO-35_Catalyst", "Competitive Intelligence AI (Reproductive) / Acquisition AI"),
    "BIO-36": ("Helix", "Growth Forecasting & Scaling Trajectory Agent", "BIO-36_Helix", "Growth Forecasting AI"),
}

assert len(ROSTER) == 37
assert len({v[0].lower() for v in ROSTER.values()}) == 37, "Duplicate agent names!"

cats = sorted(p for p in ROOT.iterdir() if p.is_dir() and p.name != "00_Master_BEGS_Standard")
registry_rows = []
root_cat_rows = []

for cat in cats:
    agent_dirs = sorted(p for p in cat.iterdir() if p.is_dir())
    cat_meta = None
    cat_entries = []
    for ag in agent_dirs:
        mpath = ag / "AGENT_MANIFEST.json"
        m = json.loads(mpath.read_text(encoding="utf-8"))
        cid = m["canonical_id"]
        agent_name, modern_title, new_folder, legacy_title = ROSTER[cid]
        target = cat / new_folder
        if ag != target:
            if target.exists():
                raise RuntimeError(f"Collision target already exists: {target}")
            shutil.move(str(ag), str(target))
            ag = target

        # Update Genome file header cleanly (idempotent)
        gfiles = list((ag / "genome").glob("*.md"))
        assert len(gfiles) == 1
        gfile = gfiles[0]
        gtext = gfile.read_text(encoding="utf-8")
        marker = "<!-- BIONETIKS_CANONICAL_IDENTITY_BLOCK -->"
        id_block = (
            f"{marker}\n"
            f"> **Canonical Bionetiks Agent Name:** **{agent_name}** (`{cid}`)  \n"
            f"> **Modern Role Title:** {modern_title}  \n"
            f"> **Governing Biological Executive:** {m['governing_executive']} (`{m['category_label']}`)  \n"
            f"> **Legacy Lineage Reference:** {legacy_title}  \n"
            f"> **Dedicated Agent Folder:** `{cat.name}/{new_folder}/`\n\n---\n\n"
        )
        if marker in gtext:
            _, rest = gtext.split("---\n\n", 1)
            gfile.write_text(id_block + rest, encoding="utf-8")
        else:
            gfile.write_text(id_block + gtext, encoding="utf-8")

        m["agent_name"] = agent_name
        m["modern_title"] = modern_title
        m["legacy_title"] = legacy_title
        m["agent_folder"] = new_folder
        m["updated_at"] = NOW
        (ag / "AGENT_MANIFEST.json").write_text(json.dumps(m, indent=2) + "\n", encoding="utf-8")

        cat_meta = (m["category_label"], m["governing_executive"])
        cat_entries.append((cid, agent_name, modern_title, new_folder, legacy_title))
        registry_rows.append((cat.name, m["governing_executive"], cid, agent_name, modern_title, legacy_title, new_folder))

    # Rewrite CATEGORY_README.md
    cat_label, gov_exec = cat_meta
    lines = [
        f"# {cat_label}",
        "",
        f"**Governing Biological Executive:** {gov_exec}  ",
        f"**Category Folder:** `{cat.name}/`  ",
        f"**Agents in Team:** {len(cat_entries)}",
        "",
        "## Team Roster & Individual Agent Folders",
        "",
        "| Canonical ID | Agent Name | Modern Functional Role | Legacy Lineage | Individual Folder |",
        "| :--- | :--- | :--- | :--- | :--- |",
    ]
    for cid, aname, mtitle, nfolder, ltitle in cat_entries:
        lines.append(f"| `{cid}` | **{aname}** | {mtitle} | {ltitle} | `{nfolder}/` (`genome/`, `mi/`, `mkh/`, `mikh/`, `tests/`) |")
    (cat / "CATEGORY_README.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    root_cat_rows.append((cat.name, gov_exec, len(cat_entries), ", ".join(f"**{a[1]}** (`{a[0]}`)" for a in cat_entries)))

# Rewrite Root README.md
root_lines = [
    "# BIONETIKS MASTER ARCHITECTURE — ORGANIZED WORKSPACE DIRECTORY",
    "",
    "**Owner / Architect:** William Darnell Jernigan IV (The Original Seed)  ",
    "**Architecture:** 15-Volume BEGS Standard (`Sections 01–150`) · Original 24 Principles · SCIA 79-Section + 13-Gate MI/MKH/MIKH Standard · **12 Biological Executive Categories** · **37 Named Individual Agent Folders**",
    "",
    "---",
    "",
    "## Master Standards (`00_Master_BEGS_Standard/`)",
    "- All 15 BEGS Volumes (`01_`–`15_`), Master Index (`00_`), Canonical 36-Agent Roster (`16_`), Original 24 Principles (`17_`), **SCIA 79-Section + 13-Gate MI/MKH/MIKH Blueprint (`18_`)**, 36-Genome Master Index (`19_`), and **37-Agent Canonical Naming Registry (`20_`)**.",
    "",
    "## 12 Biological Executive Categories & Named Agent Teams",
    "",
    "| Category Folder | Governing Executive | Team Size | Named Agents Inside |",
    "| :--- | :--- | :---: | :--- |",
]
for cname, gexec, cnt, agents_str in root_cat_rows:
    root_lines.append(f"| `{cname}/` | **{gexec}** | {cnt} | {agents_str} |")
(ROOT / "README.md").write_text("\n".join(root_lines) + "\n", encoding="utf-8")

# Write 20_BIONETIKS_37_Agent_Canonical_Naming_Registry.md
reg_lines = [
    "# BIONETIKS — CANONICAL 37-AGENT NAMING & FOLDER REGISTRY",
    "",
    "**Architectural Origin:** William Darnell Jernigan IV — The Original Seed  ",
    f"**Last Updated:** {NOW}  ",
    "**Total Agents:** 37 (`PULSE-REF` + `BIO-01`..`BIO-36`) across 12 Biological Executive Categories — **37 unique iconic Bionetiks agent names** with 100% legacy traceability.",
    "",
    "| Category | Governing Executive | ID | Agent Name | Modern Functional Role | Legacy Name Preserved | Folder |",
    "| :--- | :--- | :--- | :--- | :--- | :--- | :--- |",
]
for cname, gexec, cid, aname, mtitle, ltitle, nfolder in registry_rows:
    reg_lines.append(f"| `{cname}` | {gexec} | `{cid}` | **{aname}** | {mtitle} | {ltitle} | `{cname}/{nfolder}/` |")
(STD / "20_BIONETIKS_37_Agent_Canonical_Naming_Registry.md").write_text("\n".join(reg_lines) + "\n", encoding="utf-8")

print(f"RENAMED_AND_LOCKED: {len(registry_rows)} agents across {len(cats)} categories. Zero name collisions.")
