#!/usr/bin/env python3
"""Zero-fabrication V2.0 Strict Canonical Parity Upgrade & Verification Helper.

Loads an existing Bionetiks agent's standalone MI, standalone MKH, and compiled MIKH,
applies domain-authored V2.0 canonical nested-schema upgrades without discarding any
existing bespoke domain content, recompiles Volume-VII SHA-256-linked MI/MKH/MIKH,
pins AGENT_MANIFEST.json, runs verify_bionetiks_mikh.py (8/8 MI, 11/11 MKH, 17/17 MIKH),
and executes the agent's deterministic Python unittest suite.
"""
from __future__ import annotations

import copy
import hashlib
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable, Dict

import yaml

VERIFIER_PATH = Path(r"C:\Users\SEEDN\Documents\Bionetiks-Master-Architecture\00_Master_BEGS_Standard\verify_bionetiks_mikh.py")


def dump_yaml(data: Dict[str, Any], header: str) -> str:
    return header + "\n" + yaml.safe_dump(data, sort_keys=False, allow_unicode=True, width=120)


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def extract_header(raw: str) -> str:
    lines = []
    for ln in raw.splitlines():
        if ln.startswith("#"):
            lines.append(ln)
        else:
            break
    return "\n".join(lines) if lines else "# BIONETIKS / SCIA V2.0 Strict Canonical Parity"


def upgrade_agent_to_v2(
    agent_dir: Path,
    transform_fn: Callable[[Dict[str, Any], Dict[str, Any], Dict[str, Any]], None],
) -> Dict[str, Any]:
    """Load existing MI/MKH/MIKH, invoke transform_fn(mi_secs, mkh_secs, part3_secs),
    recompile with exact Volume VII SHA-256 lineage, verify 8/8 + 11/11 + 17/17, and run unittest."""
    mi_path = next((agent_dir / "mi").glob("MI-*.yaml"))
    mkh_path = next((agent_dir / "mkh").glob("MKH-*.yaml"))
    mikh_path = next((agent_dir / "mikh").glob("MIKH-*.yaml"))
    manifest_path = agent_dir / "AGENT_MANIFEST.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))

    mi_raw = mi_path.read_text(encoding="utf-8")
    mkh_raw = mkh_path.read_text(encoding="utf-8")
    mikh_raw = mikh_path.read_text(encoding="utf-8")

    mi_doc = yaml.safe_load(mi_raw)
    mkh_doc = yaml.safe_load(mkh_raw)
    mikh_doc = yaml.safe_load(mikh_raw)

    mi_secs = mi_doc["sections"]
    mkh_secs = mkh_doc["sections"]
    mikh_secs = mikh_doc["sections"]
    part3_secs = {f"C-{c:02d}": mikh_secs[f"C-{c:02d}"] for c in range(2, 27)}

    # Apply bespoke domain-authored V2.0 upgrades
    transform_fn(mi_secs, mkh_secs, part3_secs)

    # Bump substantive revision cleanly to 2.0.0-strict-canonical
    for sec_map in (mi_secs, mkh_secs):
        sec_map["ID-01"]["substantive_revision"] = "2.0.0-strict-canonical"
        sec_map["ID-01"]["last_modified"] = "2026-12-13"

    # 1. Write upgraded standalone MI
    mi_yaml = dump_yaml(mi_doc, extract_header(mi_raw))
    mi_path.write_text(mi_yaml, encoding="utf-8")
    mi_sha = sha256_text(mi_yaml)

    # 2. Write upgraded standalone MKH
    mkh_yaml = dump_yaml(mkh_doc, extract_header(mkh_raw))
    mkh_path.write_text(mkh_yaml, encoding="utf-8")
    mkh_sha = sha256_text(mkh_yaml)

    # 3. Recompile 79-section MIKH cleanly with exact Volume VII SHA-256 lineage
    compiled = {}
    id01 = copy.deepcopy(mikh_secs["ID-01"])
    id01["substantive_revision"] = "2.0.0-strict-canonical"
    id01["last_modified"] = "2026-12-13"
    id01["source_lineage"]["originating_mi_sha256"] = mi_sha
    id01["source_lineage"]["originating_mkh_sha256"] = mkh_sha
    compiled["ID-01"] = id01

    for i in range(2, 27):
        sid = f"I-{i:02d}"
        compiled[sid] = copy.deepcopy(mi_secs[sid])

    for k in range(2, 30):
        sid = f"K-{k:02d}"
        sec = copy.deepcopy(mkh_secs[sid])
        sec["section_number"] = 25 + k
        compiled[sid] = sec

    for c in range(2, 27):
        sid = f"C-{c:02d}"
        compiled[sid] = part3_secs[sid]

    # Update SHA-256 hashes inside C-24 and manufacturing_records if present
    def _refresh_hashes(obj: Any) -> Any:
        if isinstance(obj, dict):
            out = {}
            for k, v in obj.items():
                if k == "originating_mi_sha256":
                    out[k] = mi_sha
                elif k == "originating_mkh_sha256":
                    out[k] = mkh_sha
                elif k == "mi_sha256":
                    out[k] = mi_sha
                elif k == "mkh_sha256":
                    out[k] = mkh_sha
                else:
                    out[k] = _refresh_hashes(v)
            return out
        if isinstance(obj, list):
            return [_refresh_hashes(x) for x in obj]
        return obj

    mikh_doc["sections"] = compiled
    mikh_doc["manufacturing_records"] = _refresh_hashes(mikh_doc.get("manufacturing_records", {}))
    mikh_doc["sections"]["C-24"] = _refresh_hashes(mikh_doc["sections"]["C-24"])

    mikh_yaml = dump_yaml(mikh_doc, extract_header(mikh_raw))
    mikh_path.write_text(mikh_yaml, encoding="utf-8")
    mikh_sha = sha256_text(mikh_yaml)

    # Locate engine, test suite, and report path
    tests_dir = agent_dir / "tests"
    engine_path = next(p for p in sorted(tests_dir.glob("*.py")) if not p.name.startswith("test_"))
    test_path = next(tests_dir.glob("test_*.py"))
    report_files = list(tests_dir.glob("*verification_report*.json"))
    report_path = report_files[0] if report_files else tests_dir / "verification_report.json"

    # 4. Run Strict V2.0 Verifier
    cmd = [
        sys.executable, str(VERIFIER_PATH),
        "--mi", str(mi_path),
        "--mkh", str(mkh_path),
        "--mikh", str(mikh_path),
        "--engine", str(engine_path),
        "--out", str(report_path),
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True)
    print(proc.stdout)
    if proc.stderr:
        print(proc.stderr, file=sys.stderr)
    if proc.returncode != 0:
        raise RuntimeError(f"V2.0 Strict Verification FAILED for {agent_dir.name} (exit {proc.returncode})")

    # 5. Run Python unittest suite
    tproc = subprocess.run([sys.executable, "-m", "unittest", str(test_path)], capture_output=True, text=True, cwd=str(tests_dir))
    print(tproc.stdout)
    if tproc.stderr:
        print(tproc.stderr)
    if tproc.returncode != 0:
        raise RuntimeError(f"Unittest suite FAILED for {agent_dir.name} (exit {tproc.returncode})")

    # 6. Pin updated SHA-256 hashes cleanly in AGENT_MANIFEST.json
    manifest["components"]["mi"]["sha256"] = mi_sha
    manifest["components"]["mi"]["status"] = "MANUFACTURED_AND_VERIFIED_8_OF_8_V2_STRICT"
    manifest["components"]["mkh"]["sha256"] = mkh_sha
    manifest["components"]["mkh"]["status"] = "MANUFACTURED_AND_VERIFIED_11_OF_11_V2_STRICT"
    manifest["components"]["mikh"]["sha256"] = mikh_sha
    manifest["components"]["mikh"]["status"] = "COMPILED_AND_VERIFIED_17_OF_17_V2_STRICT_PENDING_VOL14_CERTIFICATION"
    manifest["updated_at"] = datetime.now(timezone.utc).replace(microsecond=0).isoformat()
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")

    return {
        "agent": agent_dir.name,
        "mi_bytes": len(mi_yaml.encode("utf-8")),
        "mkh_bytes": len(mkh_yaml.encode("utf-8")),
        "mikh_bytes": len(mikh_yaml.encode("utf-8")),
        "mikh_lines": len(mikh_yaml.splitlines()),
        "mi_sha256": mi_sha,
        "mkh_sha256": mkh_sha,
        "mikh_sha256": mikh_sha,
    }
