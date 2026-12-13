import glob
import json
import re

pattern = re.compile(r"(?:^|\n)#+\s*VOLUME\s+([IVX]+)\b.*|(?:^|\n)VOLUME\s+([IVX]+)\s*[—–\-].*", re.I)

for path in sorted(glob.glob(r"C:\Users\SEEDN\Downloads\CHAT GPT\conversations-*.json")):
    data = json.load(open(path, "r", encoding="utf-8"))
    for c in data:
        title = c.get("title") or ""
        mapping = c.get("mapping") or {}
        found_vols = []
        for nid, node in mapping.items():
            m = node.get("message")
            if not m:
                continue
            role = (m.get("author") or {}).get("role")
            if role != "assistant":
                continue
            parts = (m.get("content") or {}).get("parts") or []
            text = "\n".join(p for p in parts if isinstance(p, str))
            if "BIONETIKS EXECUTIVE GENOME STANDARD" in text.upper() or re.search(r"##\s*VOLUME\s+[IVX]+\s*[—–\-]", text, re.I):
                for match in re.finditer(r"(?:^|\n)#*\s*(VOLUME\s+[IVX]+\s*[—–\-][^\n]{3,90})", text, re.I):
                    if len(text) >= 3000:
                        found_vols.append((nid, len(text), match.group(1).strip()))
        if found_vols:
            print(f"{path} | conv_id={c.get('id')} | title={title!r}")
            for nid, ln, hdr in found_vols:
                print(f"   node={nid[:10]} ({ln:,} chars): {hdr}")
