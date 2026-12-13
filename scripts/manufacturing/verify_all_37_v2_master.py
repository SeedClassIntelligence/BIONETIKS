#!/usr/bin/env python3
"""Master 37/37 Strict V2.0 Verifier, Unittest Runner & Cross-Agent Audit for Bionetiks."""
from __future__ import annotations

import json
import re
import subprocess
import sys
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

import yaml

BIONETIKS_ROOT = Path(r"C:\Users\SEEDN\Documents\Bionetiks-Master-Architecture")
VERIFIER_PATH = BIONETIKS_ROOT / "00_Master_BEGS_Standard" / "verify_bionetiks_mikh.py"
OUT_MANIFEST = BIONETIKS_ROOT / "00_Master_BEGS_Standard" / "MASTER_37_AGENT_V2_VERIFICATION_MANIFEST.json"

sys.path.insert(0, str(VERIFIER_PATH.parent))
import verify_bionetiks_mikh as vmod  # noqa: E402


def find_all_agents():
    found = []
    for cat_dir in sorted(BIONETIKS_ROOT.iterdir()):
        if not cat_dir.is_dir() or cat_dir.name.startswith("00_"):
            continue
        for ag_dir in sorted(cat_dir.iterdir()):
            if not ag_dir.is_dir():
                continue
            mikhs = list((ag_dir / "mikh").glob("MIKH-*.yaml"))
            if mikhs:
                found.append((cat_dir.name, ag_dir.name, ag_dir))
    return found


def main() -> int:
    agents = find_all_agents()
    print(f"Discovered {len(agents)} Bionetiks agents across categories.\n")
    assert len(agents) == 37, f"Expected 37 agents, found {len(agents)}"

    records = []
    total_mi_pass = 0
    total_mkh_pass = 0
    total_mikh_pass = 0
    total_py_tests = 0
    total_mikh_bytes = 0
    total_mikh_lines = 0
    failures = []

    for cat, ag, ag_dir in agents:
        mi_path = next((ag_dir / "mi").glob("MI-*.yaml"))
        mkh_path = next((ag_dir / "mkh").glob("MKH-*.yaml"))
        mikh_path = next((ag_dir / "mikh").glob("MIKH-*.yaml"))
        tests_dir = ag_dir / "tests"
        engine_path = next(p for p in sorted(tests_dir.glob("*.py")) if not p.name.startswith("test_"))
        test_path = next(tests_dir.glob("test_*.py"))

        r_mi = vmod.verify_yaml_file(mi_path, "MI")
        r_mkh = vmod.verify_yaml_file(mkh_path, "MKH")
        r_mikh = vmod.verify_yaml_file(
            mikh_path, "MIKH",
            expected_mi_id=r_mi.get("module_id"),
            expected_mkh_id=r_mkh.get("module_id"),
            engine_path=engine_path,
        )

        # Run unittest suite
        proc = subprocess.run(
            [sys.executable, "-m", "unittest", str(test_path)],
            capture_output=True, text=True, cwd=str(tests_dir),
        )
        m = re.search(r"Ran (\d+) tests?", proc.stderr + "\n" + proc.stdout)
        py_count = int(m.group(1)) if m else 0
        py_ok = proc.returncode == 0 and py_count >= 11

        mi_ok = r_mi["overall_status"] == "PASS" and r_mi["passed_count"] == 8
        mkh_ok = r_mkh["overall_status"] == "PASS" and r_mkh["passed_count"] == 11
        mikh_ok = r_mikh["overall_status"] == "PASS" and r_mikh["passed_count"] == 17

        mikh_bytes = len(mikh_path.read_text(encoding="utf-8").encode("utf-8"))
        mikh_lines = len(mikh_path.read_text(encoding="utf-8").splitlines())
        total_mikh_bytes += mikh_bytes
        total_mikh_lines += mikh_lines
        total_mi_pass += r_mi["passed_count"]
        total_mkh_pass += r_mkh["passed_count"]
        total_mikh_pass += r_mikh["passed_count"]
        total_py_tests += py_count

        manifest = json.loads((ag_dir / "AGENT_MANIFEST.json").read_text(encoding="utf-8"))

        status_str = "PASS" if (mi_ok and mkh_ok and mikh_ok and py_ok) else "FAIL"
        if status_str != "PASS":
            failures.append({
                "agent": f"{cat}/{ag}",
                "mi": f"{r_mi['passed_count']}/{r_mi['total_checks']}",
                "mkh": f"{r_mkh['passed_count']}/{r_mkh['total_checks']}",
                "mikh": f"{r_mikh['passed_count']}/{r_mikh['total_checks']}",
                "py_ok": py_ok,
                "py_count": py_count,
                "py_err": proc.stderr[-300:] if not py_ok else "",
            })

        print(
            f"  [{status_str}] {cat[:14]:14s} | {ag:18s} | "
            f"MI {r_mi['passed_count']}/{r_mi['total_checks']} | "
            f"MKH {r_mkh['passed_count']}/{r_mkh['total_checks']} | "
            f"MIKH {r_mikh['passed_count']}/{r_mikh['total_checks']} | "
            f"{mikh_bytes/1024:6.1f} KB ({mikh_lines:4d} L) | PyTests {py_count:2d} ({'OK' if py_ok else 'FAIL'})"
        )

        records.append({
            "category": cat,
            "agent": ag,
            "module_id": r_mikh.get("module_id"),
            "mi_gates": f"{r_mi['passed_count']}/{r_mi['total_checks']}",
            "mkh_gates": f"{r_mkh['passed_count']}/{r_mkh['total_checks']}",
            "mikh_gates": f"{r_mikh['passed_count']}/{r_mikh['total_checks']}",
            "mikh_bytes_utf8": mikh_bytes,
            "mikh_lines": mikh_lines,
            "python_tests_passed": py_count if py_ok else 0,
            "python_tests_ok": py_ok,
            "mi_sha256": manifest["components"]["mi"]["sha256"],
            "mkh_sha256": manifest["components"]["mkh"]["sha256"],
            "mikh_sha256": manifest["components"]["mikh"]["sha256"],
            "certification_status": "NOT_CERTIFIED",
        })

    summary = {
        "generated_at": datetime.now(timezone.utc).replace(microsecond=0).isoformat(),
        "standard": "SCIA Canonical 79-Section Strict V2.0 Parity (Zero Compression)",
        "total_agents_verified": len(records),
        "all_passed": len(failures) == 0,
        "total_mi_gates_passed": f"{total_mi_pass}/{len(records)*8}",
        "total_mkh_gates_passed": f"{total_mkh_pass}/{len(records)*11}",
        "total_mikh_gates_passed": f"{total_mikh_pass}/{len(records)*17}",
        "total_verifier_gates_passed": f"{total_mi_pass + total_mkh_pass + total_mikh_pass}/{len(records)*36}",
        "total_python_tests_passed": total_py_tests,
        "total_compiled_mikh_bytes": total_mikh_bytes,
        "total_compiled_mikh_lines": total_mikh_lines,
        "min_mikh_bytes": min(r["mikh_bytes_utf8"] for r in records),
        "max_mikh_bytes": max(r["mikh_bytes_utf8"] for r in records),
        "failures": failures,
        "agents": records,
    }
    OUT_MANIFEST.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")

    print("\n=== MASTER 37/37 STRICT V2.0 VERIFICATION SUMMARY ===")
    print(f"  Agents Verified:      {len(records)}/37")
    print(f"  Verifier Gates:       {summary['total_verifier_gates_passed']} (MI {summary['total_mi_gates_passed']}, MKH {summary['total_mkh_gates_passed']}, MIKH {summary['total_mikh_gates_passed']})")
    print(f"  Python Tests Passed:  {total_py_tests} (all 37 suites)")
    print(f"  Total Compiled MIKH:  {total_mikh_bytes:,} bytes ({total_mikh_bytes/1024/1024:.2f} MB) across {total_mikh_lines:,} lines")
    print(f"  Size Range:           {summary['min_mikh_bytes']/1024:.1f} KB .. {summary['max_mikh_bytes']/1024:.1f} KB")
    print(f"  Failures:             {len(failures)}")
    print(f"  Manifest Written:     {OUT_MANIFEST}")
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main())
