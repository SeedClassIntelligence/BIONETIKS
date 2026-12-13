import json
from pathlib import Path

root = Path(r"C:\Users\SEEDN\Documents\Bionetiks-Master-Architecture")
std = root / "00_Master_BEGS_Standard"
std_files = sorted(p.name for p in std.iterdir() if p.is_file())
cats = sorted(p for p in root.iterdir() if p.is_dir() and p.name != "00_Master_BEGS_Standard")

errors = []
agent_count = 0
seen_ids = set()
summary = []

for cat in cats:
    if not (cat / "CATEGORY_README.md").is_file():
        errors.append(f"Missing CATEGORY_README.md in {cat.name}")
    agents = sorted(p for p in cat.iterdir() if p.is_dir())
    cat_agents = []
    for ag in agents:
        agent_count += 1
        manifest_path = ag / "AGENT_MANIFEST.json"
        if not manifest_path.is_file():
            errors.append(f"Missing AGENT_MANIFEST.json in {cat.name}/{ag.name}")
            continue
        m = json.loads(manifest_path.read_text(encoding="utf-8"))
        aid = m.get("canonical_id")
        if aid in seen_ids:
            errors.append(f"Duplicate agent_id {aid}")
        seen_ids.add(aid)
        for sub in ("genome", "mi", "mkh", "mikh", "tests"):
            if not (ag / sub).is_dir():
                errors.append(f"Missing subdir {sub} in {ag.name}")
        gfiles = list((ag / "genome").glob("*.md"))
        if len(gfiles) != 1:
            errors.append(f"Expected 1 genome .md in {ag.name}/genome, found {len(gfiles)}")
        cat_agents.append(f"{aid}:{ag.name}")
    summary.append((cat.name, len(agents), cat_agents))

# Check blueprint table has 79 non-empty section rows
bp = (std / "18_SCIA_Canonical_79_Section_MI_MKH_MIKH_Blueprint.md").read_text(encoding="utf-8")
rows = [ln for ln in bp.splitlines() if ln.startswith("| ") and "**`" in ln]
empty_titles = []
for r in rows:
    cols = [c.strip() for c in r.strip("|").split("|")]
    if len(cols) < 5 or not cols[3]:
        empty_titles.append(r)

print(f"Master standard files: {len(std_files)}")
print(f"Category folders: {len(cats)}")
print(f"Individual agent folders: {agent_count} (unique IDs: {len(seen_ids)})")
print(f"Blueprint section rows: {len(rows)} (empty titles: {len(empty_titles)})")
print(f"Legacy genomes dir exists: {(root / 'genomes').exists()}")
print(f"Errors: {len(errors)}")
for e in errors:
    print("  ERR:", e)
for cname, cnt, ags in summary:
    print(f"  {cname} ({cnt}): {', '.join(ags)}")
