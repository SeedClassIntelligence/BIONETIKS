"""Organize Bionetiks-Master-Architecture into 00_Master_BEGS_Standard + 12 Executive Categories + 37 Individual Agent Folders."""
from __future__ import annotations

import json
import pathlib
import shutil
from datetime import datetime, timezone

ROOT = pathlib.Path(r"C:\Users\SEEDN\Documents\Bionetiks-Master-Architecture")
STD_DIR = ROOT / "00_Master_BEGS_Standard"
OLD_GENOMES_DIR = ROOT / "genomes"
ART_GENOMES_DIR = pathlib.Path(
    r"C:\Users\SEEDN\.gemini\antigravity\brain\763172d5-514a-48a3-acfe-60aa1be5a750\begs_volumes\genomes"
)

STD_DIR.mkdir(parents=True, exist_ok=True)

# 1) Move root 00..17 BEGS Standard files cleanly into 00_Master_BEGS_Standard/
moved_std = 0
for p in list(ROOT.glob("*.md")):
    if p.name == "README.md":
        continue
    shutil.move(str(p), str(STD_DIR / p.name))
    moved_std += 1

# Also keep 00_BIONETIKS_36_GENOMES_MASTER_INDEX.md in 00_Master_BEGS_Standard as 19_...
if (OLD_GENOMES_DIR / "00_BIONETIKS_36_GENOMES_MASTER_INDEX.md").exists():
    shutil.copy2(
        OLD_GENOMES_DIR / "00_BIONETIKS_36_GENOMES_MASTER_INDEX.md",
        STD_DIR / "19_BIONETIKS_36_Genomes_Master_Index.md",
    )

# 2) Exact 12 Biological Executive Categories from bionetiks_registry_source.txt -> Individual Agent Folders
CATEGORIES = [
    (
        "01_Brain_Strategic_Intelligence__MindMap_Executives",
        "Brain — Strategic Intelligence",
        "MindMap Executives",
        [
            ("BIO-01", "BIO-01_Strategic_Planner_AI", "01_BIO-01_Strategic_Planner_AI_Genome.md"),
            ("BIO-03", "BIO-03_Competitive_Intelligence_AI_Brain", "03_BIO-03_Competitive_Intelligence_AI_Brain_Genome.md"),
            ("BIO-25", "BIO-25_Market_Research_AI", "25_BIO-25_Market_Research_AI_Genome.md"),
        ],
    ),
    (
        "02_Heart_Organizational_Coordination__Pulse",
        "Heart — Organizational Coordination (Reference Conductor)",
        "Pulse",
        [
            ("PULSE-REF", "PULSE-REF_Pulse_Executive_Conductor", "00_PULSE_Reference_Executive_Genome.md"),
        ],
    ),
    (
        "03_Circulatory_System_Financial_Intelligence__Bloodline_Budget",
        "Circulatory System — Financial Intelligence",
        "Bloodline Budget",
        [
            ("BIO-09", "BIO-09_Resource_Allocation_AI", "09_BIO-09_Resource_Allocation_AI_Genome.md"),
            ("BIO-18", "BIO-18_Cash_Flow_AI", "18_BIO-18_Cash_Flow_AI_Genome.md"),
            ("BIO-19", "BIO-19_Expense_Optimization_AI", "19_BIO-19_Expense_Optimization_AI_Genome.md"),
            ("BIO-20", "BIO-20_Financial_Monitoring_AI", "20_BIO-20_Financial_Monitoring_AI_Genome.md"),
        ],
    ),
    (
        "04_Respiratory_System_Revenue_and_Market_Exchange__Revenue_Respiration",
        "Respiratory System — Revenue and Market Exchange",
        "Revenue Respiration",
        [
            ("BIO-33", "BIO-33_Marketing_Automation_AI", "33_BIO-33_Marketing_Automation_AI_Genome.md"),
        ],
    ),
    (
        "05_Digestive_System_Operational_Intelligence__OpsDigestion",
        "Digestive System — Operational Intelligence",
        "OpsDigestion",
        [
            ("BIO-07", "BIO-07_Process_Optimization_AI", "07_BIO-07_Process_Optimization_AI_Genome.md"),
            ("BIO-08", "BIO-08_Supply_Chain_AI", "08_BIO-08_Supply_Chain_AI_Genome.md"),
            ("BIO-10", "BIO-10_Task_Automation_AI_Lungs", "10_BIO-10_Task_Automation_AI_Lungs_Genome.md"),
        ],
    ),
    (
        "06_Skeletal_System_Organizational_Structure__BoneMuscle_Synergy_Structural",
        "Skeletal System — Organizational Structure",
        "BoneMuscle Synergy — Structural Division",
        [
            ("BIO-17", "BIO-17_Organizational_Design_AI", "17_BIO-17_Organizational_Design_AI_Genome.md"),
        ],
    ),
    (
        "07_Muscular_System_Workforce_and_Execution__BoneMuscle_Synergy_Workforce",
        "Muscular System — Workforce and Execution",
        "BoneMuscle Synergy — Workforce Division",
        [
            ("BIO-11", "BIO-11_Workforce_Planning_AI", "11_BIO-11_Workforce_Planning_AI_Genome.md"),
            ("BIO-12", "BIO-12_Training_AI", "12_BIO-12_Training_AI_Genome.md"),
            ("BIO-13", "BIO-13_Productivity_AI", "13_BIO-13_Productivity_AI_Genome.md"),
            ("BIO-14", "BIO-14_Task_Automation_AI_Muscles", "14_BIO-14_Task_Automation_AI_Muscles_Genome.md"),
        ],
    ),
    (
        "08_Nervous_System_Technology_and_Information__Information_Nexus",
        "Nervous System — Technology and Information",
        "Information Nexus",
        [
            ("BIO-21", "BIO-21_IT_Infrastructure_AI", "21_BIO-21_IT_Infrastructure_AI_Genome.md"),
            ("BIO-23", "BIO-23_Data_Flow_AI", "23_BIO-23_Data_Flow_AI_Genome.md"),
            ("BIO-24", "BIO-24_Communications_AI", "24_BIO-24_Communications_AI_Genome.md"),
        ],
    ),
    (
        "09_Immune_System_Protection_and_Risk__ProtectorWatch",
        "Immune System — Protection and Risk",
        "ProtectorWatch (with Vera & CrisisControllers)",
        [
            ("BIO-02", "BIO-02_Risk_Assessment_AI", "02_BIO-02_Risk_Assessment_AI_Genome.md"),
            ("BIO-15", "BIO-15_Compliance_AI", "15_BIO-15_Compliance_AI_Genome.md"),
            ("BIO-16", "BIO-16_Audit_AI", "16_BIO-16_Audit_AI_Genome.md"),
            ("BIO-22", "BIO-22_Cybersecurity_AI_Nervous", "22_BIO-22_Cybersecurity_AI_Nervous_Genome.md"),
            ("BIO-28", "BIO-28_Risk_Monitoring_AI", "28_BIO-28_Risk_Monitoring_AI_Genome.md"),
            ("BIO-29", "BIO-29_Cybersecurity_AI_Immune", "29_BIO-29_Cybersecurity_AI_Immune_Genome.md"),
            ("BIO-30", "BIO-30_Crisis_Management_AI", "30_BIO-30_Crisis_Management_AI_Genome.md"),
        ],
    ),
    (
        "10_Endocrine_System_Organizational_Culture__VibeRegulators",
        "Endocrine System — Organizational Culture",
        "VibeRegulators",
        [
            ("BIO-04", "BIO-04_Culture_Monitoring_AI", "04_BIO-04_Culture_Monitoring_AI_Genome.md"),
            ("BIO-05", "BIO-05_Engagement_AI", "05_BIO-05_Engagement_AI_Genome.md"),
            ("BIO-06", "BIO-06_Well_Being_AI", "06_BIO-06_Well_Being_AI_Genome.md"),
        ],
    ),
    (
        "11_Skin_Brand_and_Public_Interface__Revenue_Respiration_Brand",
        "Skin — Brand and Public Interface",
        "Revenue Respiration (Brand Interface)",
        [
            ("BIO-31", "BIO-31_Brand_Sentiment_AI", "31_BIO-31_Brand_Sentiment_AI_Genome.md"),
            ("BIO-32", "BIO-32_Social_Media_AI", "32_BIO-32_Social_Media_AI_Genome.md"),
        ],
    ),
    (
        "12_Reproductive_System_Innovation_and_Growth__GrowthAccelerators",
        "Reproductive System — Innovation and Growth",
        "GrowthAccelerators & Innovation Minds",
        [
            ("BIO-26", "BIO-26_Innovation_AI", "26_BIO-26_Innovation_AI_Genome.md"),
            ("BIO-27", "BIO-27_Product_Development_AI", "27_BIO-27_Product_Development_AI_Genome.md"),
            ("BIO-34", "BIO-34_Market_Expansion_AI", "34_BIO-34_Market_Expansion_AI_Genome.md"),
            ("BIO-35", "BIO-35_Competitive_Intelligence_AI_Reproductive", "35_BIO-35_Competitive_Intelligence_AI_Reproductive_Genome.md"),
            ("BIO-36", "BIO-36_Growth_Forecasting_AI", "36_BIO-36_Growth_Forecasting_AI_Genome.md"),
        ],
    ),
]

now_iso = datetime.now(timezone.utc).replace(microsecond=0).isoformat()
root_readme = [
    "# BIONETIKS MASTER ARCHITECTURE — ORGANIZED WORKSPACE DIRECTORY",
    "",
    "**Owner / Architect:** William Darnell Jernigan IV (The Original Seed)  ",
    "**Architecture:** 15-Volume BEGS Standard (`Sections 01–150`) · Original 24 Principles · SCIA 79-Section MI/MKH/MIKH Standard · **12 Executive Categories** · **37 Dedicated Agent Folders** (`Pulse` + `BIO-01`..`BIO-36`)",
    "",
    "---",
    "",
    "## Master Standards (`00_Master_BEGS_Standard/`)",
    "- All 15 BEGS Volumes (`01_`..`15_`), Master Index (`00_`), Canonical 36-Agent Roster (`16_`), Original 24 Principles (`17_`), **SCIA 79-Section MI/MKH/MIKH Blueprint (`18_`)**, and 36-Genome Index (`19_`).",
    "",
    "## 12 Biological Executive Categories & Agent Teams",
    "",
    "| Category Folder | Biological Executive | Team Size | Agents Inside |",
    "| :--- | :--- | :---: | :--- |",
]

agent_count = 0
for cat_folder, cat_label, exec_name, agents in CATEGORIES:
    cat_path = ROOT / cat_folder
    cat_path.mkdir(parents=True, exist_ok=True)
    cat_readme = [
        f"# {cat_label}",
        "",
        f"**Governing Executive Steward:** `{exec_name}`  ",
        f"**Agents in Category:** {len(agents)}",
        "",
        "## Agent Folders",
        "",
    ]
    agent_ids = []
    for aid, agent_folder, genome_fname in agents:
        agent_count += 1
        agent_ids.append(f"`{aid}`")
        apath = cat_path / agent_folder
        for sub in ("genome", "mi", "mkh", "mikh", "tests"):
            (apath / sub).mkdir(parents=True, exist_ok=True)

        # Copy Genome into agent's own genome/ folder
        src_genome = (OLD_GENOMES_DIR / genome_fname) if (OLD_GENOMES_DIR / genome_fname).exists() else (ART_GENOMES_DIR / genome_fname)
        if not src_genome.exists():
            raise FileNotFoundError(f"Missing genome file: {genome_fname}")
        shutil.copy2(src_genome, apath / "genome" / genome_fname)

        # Write clean AGENT_MANIFEST.json tracking Genome + 79-Section MI/MKH/MIKH manufacturing state
        manifest = {
            "canonical_id": aid,
            "agent_folder": agent_folder,
            "category_folder": cat_folder,
            "category_label": cat_label,
            "governing_executive": exec_name,
            "begs_standard_version": "1.0-consolidated",
            "mikh_framework_standard": "SCIA Canonical 79-Section Refined Standard (ID-01 + I-02..I-26 + K-02..K-29 + C-02..C-26)",
            "autonomy_tier": "L0",
            "components": {
                "genome": {"file": f"genome/{genome_fname}", "status": "ASSEMBLED"},
                "mi": {"dir": "mi/", "sections": "ID-01 + I-02..I-26 (26 sections)", "status": "PENDING_SEPARATE_MANUFACTURING"},
                "mkh": {"dir": "mkh/", "sections": "ID-01 + K-02..K-29 (29 sections)", "status": "PENDING_SEPARATE_MANUFACTURING"},
                "mikh": {"dir": "mikh/", "sections": "79 canonical sections (ID-01, I-02..26, K-02..29, C-02..26)", "status": "PENDING_COMPILATION_AND_VOL14_QUALIFICATION"},
                "tests": {"dir": "tests/", "status": "PENDING_SCENARIO_AND_STRUCTURAL_VERIFICATION"},
            },
            "updated_at": now_iso,
        }
        (apath / "AGENT_MANIFEST.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
        cat_readme.append(f"- **`{aid}`** → `{agent_folder}/` (`genome/`, `mi/`, `mkh/`, `mikh/`, `tests/`)")

    (cat_path / "CATEGORY_README.md").write_text("\n".join(cat_readme) + "\n", encoding="utf-8")
    root_readme.append(f"| `{cat_folder}/` | **{exec_name}** | {len(agents)} | {', '.join(agent_ids)} |")

(ROOT / "README.md").write_text("\n".join(root_readme) + "\n", encoding="utf-8")

# Clean up legacy flat genomes/ folder now that every single genome is safely inside its dedicated agent folder!
if OLD_GENOMES_DIR.exists():
    shutil.rmtree(OLD_GENOMES_DIR)

print(f"MOVED {moved_std} master BEGS standard docs into 00_Master_BEGS_Standard/")
print(f"ORGANIZED {len(CATEGORIES)} Executive Category folders and {agent_count} dedicated Individual Agent folders (each with genome/, mi/, mkh/, mikh/, tests/, AGENT_MANIFEST.json)!")
