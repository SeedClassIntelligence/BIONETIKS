import json
import pathlib
import re
import pypdf

transcript = pathlib.Path(
    r"C:\Users\SEEDN\.gemini\antigravity\brain\763172d5-514a-48a3-acfe-60aa1be5a750\.system_generated\logs\transcript_full.jsonl"
)
begs_dir = pathlib.Path(
    r"C:\Users\SEEDN\.gemini\antigravity\brain\763172d5-514a-48a3-acfe-60aa1be5a750\begs_volumes"
)
begs_dir.mkdir(parents=True, exist_ok=True)


def fix_mojibake(s: str) -> str:
    # Fix classic UTF-8-decoded-as-cp1252 sequences safely
    replacements = {
        "â€”": "—",
        "â€“": "–",
        "â†’": "→",
        "â† ": "←",
        "â†”": "↔",
        "â€™": "’",
        "â€˜": "‘",
        "â€œ": "“",
        "â€\x9d": "”",
        "â€¢": "•",
        "â€¦": "…",
        "Â·": "·",
        "Â§": "§",
        "Â ": " ",
        "â‰¥": "≥",
        "â‰¤": "≤",
        "âœ“": "✓",
        "âš ": "⚠",
    }
    for bad, good in replacements.items():
        s = s.replace(bad, good)
    # Catch remaining â€ + smart right quote if encoded with non-breaking or trailing byte
    s = re.sub(r"â€(?=\s|[.,;:)\]]|$)", "”", s)
    return s


raw = ""
with transcript.open("r", encoding="utf-8") as f:
    for idx, line in enumerate(f, 1):
        if idx == 8370:
            raw = json.loads(line)["content"]
            break

if not raw:
    raise RuntimeError("Could not find line 8370 in transcript_full.jsonl")

trunc_marker = "\n<truncated 99290 bytes>"
trunc_pos = raw.find(trunc_marker)
if trunc_pos != -1:
    raw = raw[:trunc_pos].rstrip()

lines = raw.splitlines()

v8_start = next(
    i for i, l in enumerate(lines) if "BIONETIKS MASTER ARCHITECTURE SPECIFICATION" in l
)
v9_start = next(
    i
    for i, l in enumerate(lines)
    if i > v8_start + 50 and "BIONETIKS MASTER ARCHITECTURE SPECIFICATION" in l
)
v10_start = next(
    i
    for i, l in enumerate(lines)
    if i > v9_start + 50 and "BIONETIKS MASTER ARCHITECTURE SPECIFICATION" in l
)

v8_raw = "\n".join(lines[v8_start:v9_start]).strip()
v9_raw = "\n".join(lines[v9_start:v10_start]).strip()
v10_raw = "\n".join(lines[v10_start:]).strip()


def format_begs_text(text: str, source_note: str, truncation_note: str = "") -> str:
    out_lines = []
    src_lines = text.splitlines()
    i = 0
    in_table = False
    while i < len(src_lines):
        ln = src_lines[i]
        s = ln.strip()
        if "\t" in ln and not s.startswith("#"):
            cells = [c.strip() for c in ln.split("\t")]
            if not in_table:
                out_lines.append("")
                out_lines.append("| " + " | ".join(cells) + " |")
                out_lines.append("| " + " | ".join(["---"] * len(cells)) + " |")
                in_table = True
            else:
                out_lines.append("| " + " | ".join(cells) + " |")
            i += 1
            continue
        else:
            if in_table:
                out_lines.append("")
                in_table = False

        if s == "BIONETIKS MASTER ARCHITECTURE SPECIFICATION":
            out_lines.append("# BIONETIKS MASTER ARCHITECTURE SPECIFICATION")
        elif s == "Executive Genome Standard — BEGS":
            out_lines.append("**Executive Genome Standard — BEGS**  ")
            out_lines.append(f"**Source:** {source_note}")
            out_lines.append("")
        elif re.match(r"^VOLUME\s+[IVXLC]+\s+—", s):
            out_lines.append(f"## {s}")
            out_lines.append("")
        elif re.match(r"^Section\s+\d+\s+—", s):
            out_lines.append("")
            out_lines.append("---")
            out_lines.append("")
            out_lines.append(f"# {s}")
            out_lines.append("")
        elif re.match(r"^\d{2,3}\.\d+\s+\S", s):
            out_lines.append("")
            out_lines.append(f"### {s}")
        elif s.startswith("Purpose:"):
            out_lines.append("**Purpose:**" + s[len("Purpose:") :] + "  ")
        elif s.startswith("Example:"):
            out_lines.append("**Example:**" + s[len("Example:") :])
        else:
            out_lines.append(ln)
        i += 1
    if truncation_note:
        out_lines.append("")
        out_lines.append("---")
        out_lines.append("")
        out_lines.append(truncation_note)
    return "\n".join(out_lines).strip() + "\n"


v8_md = format_begs_text(
    v8_raw,
    "Verbatim recovery from ChatGPT thread (`Core Body Functions Business Ideas`) · 2026-12-13",
)
v9_md = format_begs_text(
    v9_raw,
    "Verbatim recovery from ChatGPT thread (`Core Body Functions Business Ideas`) · 2026-12-13",
)
v10_md = format_begs_text(
    v10_raw,
    "Verbatim recovery from ChatGPT thread (`Core Body Functions Business Ideas`) · 2026-12-13",
    truncation_note=(
        "> [!WARNING]\n"
        "> **Exact Input Truncation Boundary Noted:** All 10 numbered sections of Volume X (**Sections 91–100**) are 100% complete and verbatim above. "
        "Only the final lines of the Volume X Supporting Specification (beginning at `Integration coverage` in the *Technological Performance and Vital Signs* table) "
        "were cut off by the chat input size limit (`<truncated 99290 bytes>`, which contained the closing lines of Volume X Supporting Specification followed by Volume XI). "
        "Volume XI was recovered 100% verbatim from `Core Body Functions Business Ideas (2).pdf` and saved separately."
    ),
)

pdf_path = pathlib.Path(r"C:\Users\SEEDN\Downloads\Core Body Functions Business Ideas (2).pdf")
reader = pypdf.PdfReader(str(pdf_path))
v11_pages = [fix_mojibake(page.extract_text() or "") for page in reader.pages]
v11_raw = "\n".join(v11_pages)
v11_raw = re.sub(r"^\s*ChatGPT said:\s*", "", v11_raw)

v11_lines = []
for ln in v11_raw.splitlines():
    if re.match(r"^\s*\d+/\d+/\d+,\s+\d+:\d+\s+[AP]M\s+.*$", ln):
        continue
    if re.match(r"^\s*https://chatgpt\.com/c/.*\d+/\d+\s*$", ln):
        continue
    v11_lines.append(ln)
v11_clean = "\n".join(v11_lines)


def format_v11_pdf(text: str) -> str:
    out = []
    lines_in = text.splitlines()
    i = 0
    while i < len(lines_in):
        ln = lines_in[i].rstrip()
        s = ln.strip()
        if s == "BIONETIKS MASTER ARCHITECTURE SPECIFICATION":
            out.append("# BIONETIKS MASTER ARCHITECTURE SPECIFICATION")
        elif s == "Executive Genome Standard — BEGS":
            out.append("**Executive Genome Standard — BEGS**  ")
            out.append(
                "**Source:** Verbatim extraction from `Core Body Functions Business Ideas (2).pdf` (55 pages) · 2026-12-13"
            )
            out.append("")
        elif re.match(r"^VOLUME\s+XI\s+—", s):
            out.append(f"## {s}")
            out.append("")
        elif re.match(r"^Section\s+\d{3}\s+—", s):
            title = s
            if i + 1 < len(lines_in):
                nxt = lines_in[i + 1].strip()
                if (
                    nxt
                    and not re.match(
                        r"^(1\d\d\.\d+|Purpose:|Example:|Section\s+\d+|Introduction|Foundational)",
                        nxt,
                    )
                    and len(nxt) < 60
                    and not nxt.endswith(".")
                ):
                    joiner = "" if title.endswith("-") else " "
                    title = title + joiner + nxt
                    i += 1
            out.append("")
            out.append("---")
            out.append("")
            out.append(f"# {title}")
            out.append("")
        elif re.match(r"^1\d\d\.\d+\s+\S", s):
            out.append("")
            out.append(f"### {s}")
        elif s.startswith("Purpose:"):
            out.append("**Purpose:**" + s[len("Purpose:") :])
        elif s.startswith("Example:"):
            out.append("**Example:**" + s[len("Example:") :])
        else:
            out.append(ln)
        i += 1
    return "\n".join(out).strip() + "\n"


v11_md = format_v11_pdf(v11_clean)

files = [
    ("BEGS_Volume_VIII_Executive_Operational_Architecture.md", v8_md),
    ("BEGS_Volume_IX_Executive_Communication_Interoperability.md", v9_md),
    ("BEGS_Volume_X_Executive_Technology_Tools_Automation.md", v10_md),
    ("BEGS_Volume_XI_Executive_Knowledge_Memory_Continuity.md", v11_md),
]

for fname, content in files:
    out_path = begs_dir / fname
    out_path.write_text(content, encoding="utf-8")
    secs = re.findall(r"^# Section\s+\d+.*$", content, flags=re.M)
    fields = re.findall(r"^### \d{2,3}\.\d+\s+.*$", content, flags=re.M)
    bad_chars = len(re.findall(r"[âÃÂ]", content))
    print(
        f"WROTE {fname}: {len(content.split())} words | {len(secs)} sections | {len(fields)} fields | mojibake={bad_chars}"
    )
    if fname.startswith("BEGS_Volume_XI"):
        for sec in secs:
            print("   ", sec)
