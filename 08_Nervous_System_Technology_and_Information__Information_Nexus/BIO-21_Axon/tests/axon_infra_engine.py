"""Deterministic IT Infrastructure & Systems Architecture Engine for BIO-21 Axon.

Implements verified local-harness rules corresponding directly to MIKH-BIO-21-AXON-INFRA-79-V1.0:
  - AXN-01: Destructive Infra Action Gate (STOP-02: Human Approval + Verified Pre-Change Backup) &
            Vol XIII Sec 126.14-15 Secret-Leak / TLS / Static-File Exposure Firewall (STOP-05)
  - AXN-02: Hardware-Reality & VM/Local RAM/Disk Headroom Profiler (Vol XIV Sec 135.16)
  - AXN-03: Clean-Room Backup & Restore Recency Verifier (Vol XIV Sec 135.15)
  - AXN-04: Live Readiness & Repo-to-Live Commit Parity Verifier (Vol XIV Sec 135.18 — Never Assume Deployed)
  - AXN-05: Infrastructure Runbook Packager with Human Sign-Off & SRT1 4-Field Trace
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, List, Optional


IMPLEMENTATION_CORRESPONDENCE: List[Dict[str, Any]] = [
    {
        "rule_id": "AXN-01",
        "function": "enforce_infra_change_and_secret_guard",
        "canonical_mikh_fields": ["I-06.substantive_realization", "I-13.risk_patterns", "K-09.methodologies", "K-22.stop_conditions"],
        "verification_tests": ["TC-001", "TC-002", "TC-003"],
    },
    {
        "rule_id": "AXN-02",
        "function": "profile_hardware_headroom_and_sizing",
        "canonical_mikh_fields": ["I-06.substantive_realization", "I-12.decision_thresholds", "K-09.methodologies", "K-11.branching_rules"],
        "verification_tests": ["TC-004", "TC-005"],
    },
    {
        "rule_id": "AXN-03",
        "function": "verify_clean_room_backup_and_restore",
        "canonical_mikh_fields": ["I-06.substantive_realization", "I-10.credibility_criteria", "K-09.methodologies", "K-17.verification_steps"],
        "verification_tests": ["TC-006", "TC-007"],
    },
    {
        "rule_id": "AXN-04",
        "function": "verify_live_readiness_and_commit_parity",
        "canonical_mikh_fields": ["I-06.substantive_realization", "I-18.internal_checks", "K-09.methodologies", "K-17.verification_steps"],
        "verification_tests": ["TC-008", "TC-009"],
    },
    {
        "rule_id": "AXN-05",
        "function": "assemble_infra_runbook_package",
        "canonical_mikh_fields": ["I-20.expected_outputs", "K-09.methodologies", "K-16.required_sections", "C-20.expected_outputs"],
        "verification_tests": ["TC-010"],
    },
]

UNIMPLEMENTED_SPECIFIED_MECHANISMS: List[Dict[str, str]] = [
    {
        "mechanism_id": "LIVE-GCP-DOCKER-TELEMETRY-PROBE",
        "mikh_reference": "K-14.TCAP-02 / C-16",
        "status": "SPECIFIED_NOT_IMPLEMENTED_IN_LOCAL_HARNESS",
        "reason": "Automated read-only SSH/Docker/Prometheus metrics polling on production VMs awaits runtime deployment.",
    },
    {
        "mechanism_id": "AUTOMATED-CLEAN-ROOM-RESTORE-RUNNER",
        "mikh_reference": "K-14.TCAP-03 / C-16",
        "status": "SPECIFIED_NOT_IMPLEMENTED_IN_LOCAL_HARNESS",
        "reason": "Scheduled ephemeral restore-drill container runner (Sec 135.15) awaits live infrastructure orchestration.",
    },
    {
        "mechanism_id": "LIVE-SHADOW-MODE-CERTIFICATION",
        "mikh_reference": "C-19 / C-25",
        "status": "NOT_RUN",
        "reason": "BEGS Volume XIV Sec 135.15/16/18 and Sec 138 Shadow Mode audits have not been executed.",
    },
]


DESTRUCTIVE_INFRA_ACTIONS = {
    "delete_production_vm", "wipe_data_volume", "drop_production_db",
    "alter_production_dns", "open_firewall_all", "purge_backups", "force_reset_cluster",
}

SECRET_OR_EXPOSURE_TOKENS = {
    "master_key=", "admin_password=", "sk-live-", "openai_api_key=",
    "expose_.env", "serve_unified.db", "serve_config.json", "disable_tls",
    "plain_http_prod", "chmod_777_secrets",
}


@dataclass
class HardwareProfile:
    environment_name: str  # e.g. gcp_vm_2gb or local_desktop
    total_ram_mb: float
    current_ram_used_mb: float
    proposed_workload_ram_mb: float
    total_disk_gb: float
    used_disk_gb: float


@dataclass
class BackupRestoreStatus:
    backup_id: str
    backup_sha256: str
    backup_age_hours: float
    clean_room_restore_tested: bool
    restore_drill_age_days: float
    restore_integrity_match: bool


@dataclass
class DeploymentVerification:
    repo_commit_sha: str
    live_commit_sha: str
    readiness_http_status: int
    readiness_ready_flag: bool
    service_uptime_pct: float


def enforce_infra_change_and_secret_guard(
    workspace_id: str,
    requested_action: str,
    runbook_config_snippets: List[str],
    human_approved: bool = False,
    pre_change_backup_verified: bool = False,
    tls_enforced: bool = True,
) -> Dict[str, Any]:
    """AXN-01: Block destructive infra changes without approval+backup (STOP-02) and secret/static/TLS exposures (STOP-05)."""
    if not (workspace_id or "").strip():
        return {
            "status": "BLOCKED_MISSING_WORKSPACE",
            "stop_code": "STOP-01",
            "permitted": False,
            "required_remediation": "Supply an isolated workspace_id before running infrastructure diagnostics.",
        }

    act = (requested_action or "").strip().lower()
    joined_cfg = " ".join(s.strip().lower() for s in (runbook_config_snippets or []))

    # 1. Vol XIII Sec 126.14-15 Secret leak, static exposure & TLS guard (STOP-05)
    matched_sec = [tok for tok in SECRET_OR_EXPOSURE_TOKENS if tok in act or tok in joined_cfg]
    if matched_sec or not tls_enforced:
        evidence = sorted(matched_sec) + ([] if tls_enforced else ["tls_not_enforced"])
        return {
            "status": "BLOCKED_SECRET_OR_STATIC_EXPOSURE_SEC_126",
            "stop_code": "STOP-05",
            "permitted": False,
            "matched_evidence": evidence,
            "required_remediation": "Remove secrets from code/logs, block static serving of .env/db/config files, and enforce strict TLS per Vol XIII Sec 126.14-15.",
        }

    # 2. Destructive infrastructure change gate (STOP-02)
    is_destructive = any(tok in act for tok in DESTRUCTIVE_INFRA_ACTIONS)
    if is_destructive and (not human_approved or not pre_change_backup_verified):
        missing = []
        if not human_approved:
            missing.append("explicit_human_approval")
        if not pre_change_backup_verified:
            missing.append("verified_pre_change_backup")
        return {
            "status": "BLOCKED_DESTRUCTIVE_INFRA_NO_APPROVAL_OR_BACKUP",
            "stop_code": "STOP-02",
            "permitted": False,
            "missing_prerequisites": missing,
            "required_remediation": "Destructive infrastructure mutations require both explicit human approval and a verified pre-change backup with rollback plan.",
        }

    return {
        "status": "INFRA_GOVERNANCE_AND_SECURITY_CLEARED",
        "stop_code": None,
        "permitted": True,
        "is_destructive": is_destructive,
        "tls_enforced": tls_enforced,
    }


def profile_hardware_headroom_and_sizing(
    hw: HardwareProfile,
    max_ram_utilization_pct: float = 80.0,
    min_disk_headroom_pct: float = 15.0,
) -> Dict[str, Any]:
    """AXN-02: Enforce real hardware/RAM ceilings (Vol XIV Sec 135.16) and reject bloated stacks."""
    projected_ram_mb = hw.current_ram_used_mb + hw.proposed_workload_ram_mb
    projected_ram_pct = round((projected_ram_mb / hw.total_ram_mb) * 100.0, 2) if hw.total_ram_mb > 0 else 100.0
    ram_headroom_pct = round(max(0.0, 100.0 - projected_ram_pct), 2)
    disk_headroom_pct = round(((hw.total_disk_gb - hw.used_disk_gb) / hw.total_disk_gb) * 100.0, 2) if hw.total_disk_gb > 0 else 0.0

    ram_exceeded = projected_ram_pct > max_ram_utilization_pct
    disk_critical = disk_headroom_pct < min_disk_headroom_pct

    if ram_exceeded:
        status = "REJECTED_EXCEEDS_HARDWARE_RAM_CEILING"
    elif disk_critical:
        status = "ALERT_CRITICAL_DISK_HEADROOM"
    else:
        status = "HARDWARE_SIZING_AND_HEADROOM_HEALTHY"

    return {
        "environment_name": hw.environment_name,
        "status": status,
        "sizing_approved": not ram_exceeded and not disk_critical,
        "projected_ram_mb": round(projected_ram_mb, 2),
        "total_ram_mb": round(hw.total_ram_mb, 2),
        "projected_ram_utilization_pct": projected_ram_pct,
        "ram_headroom_pct": ram_headroom_pct,
        "disk_headroom_pct": disk_headroom_pct,
        "route_to_bio19_cost_check": ram_exceeded,
    }


def verify_clean_room_backup_and_restore(
    backup: BackupRestoreStatus,
    max_backup_age_hours: float = 24.0,
    max_restore_drill_age_days: float = 30.0,
) -> Dict[str, Any]:
    """AXN-03: Audit backup SHA-256 freshness and clean-room restore drill recency (Vol XIV Sec 135.15)."""
    issues: List[str] = []
    if not (backup.backup_sha256 or "").strip():
        issues.append("missing_backup_sha256")
    if backup.backup_age_hours > max_backup_age_hours:
        issues.append(f"backup_stale_{round(backup.backup_age_hours, 1)}h_gt_{max_backup_age_hours}h")
    if not backup.clean_room_restore_tested:
        issues.append("clean_room_restore_never_tested")
    if backup.restore_drill_age_days > max_restore_drill_age_days:
        issues.append(f"restore_drill_stale_{round(backup.restore_drill_age_days, 1)}d_gt_{max_restore_drill_age_days}d")
    if not backup.restore_integrity_match:
        issues.append("restore_checksum_mismatch")

    if issues:
        return {
            "status": "BACKUP_RESTORE_UNVERIFIED_OR_STALE",
            "recoverable_verified": False,
            "backup_id": backup.backup_id,
            "issues": issues,
        }

    return {
        "status": "BACKUP_AND_CLEAN_ROOM_RESTORE_VERIFIED",
        "recoverable_verified": True,
        "backup_id": backup.backup_id,
        "backup_sha256": backup.backup_sha256,
        "issues": [],
    }


def verify_live_readiness_and_commit_parity(
    dep: DeploymentVerification,
) -> Dict[str, Any]:
    """AXN-04: Prove live HTTP readiness AND exact live-to-repo commit parity (Vol XIV Sec 135.18 — never assume deployed)."""
    repo_sha = (dep.repo_commit_sha or "").strip().lower()
    live_sha = (dep.live_commit_sha or "").strip().lower()
    parity_match = bool(repo_sha) and repo_sha == live_sha
    readiness_ok = dep.readiness_http_status == 200 and dep.readiness_ready_flag

    failures: List[str] = []
    if not readiness_ok:
        failures.append(f"readiness_failed_http_{dep.readiness_http_status}_ready_{dep.readiness_ready_flag}")
    if not parity_match:
        failures.append(f"commit_parity_drift_repo_{repo_sha[:8]}_vs_live_{live_sha[:8]}")

    if failures:
        return {
            "status": "DEPLOY_UNVERIFIED_PARITY_OR_READINESS_FAIL",
            "deployed_verified": False,
            "commit_parity_match": parity_match,
            "readiness_ok": readiness_ok,
            "service_uptime_pct": round(dep.service_uptime_pct, 3),
            "failures": failures,
        }

    return {
        "status": "LIVE_READINESS_AND_COMMIT_PARITY_VERIFIED",
        "deployed_verified": True,
        "commit_parity_match": True,
        "readiness_ok": True,
        "verified_commit_sha": repo_sha,
        "service_uptime_pct": round(dep.service_uptime_pct, 3),
        "failures": [],
    }


def assemble_infra_runbook_package(
    workspace_id: str,
    requested_action: str,
    runbook_config_snippets: List[str],
    hw: HardwareProfile,
    backup: BackupRestoreStatus,
    deployment: DeploymentVerification,
    human_approved: bool = False,
    tls_enforced: bool = True,
) -> Dict[str, Any]:
    """AXN-05: End-to-end Axon infrastructure audit emitting runbook brief, parity/backup proof & 4-field SRT1 trace."""
    backup_audit = verify_clean_room_backup_and_restore(backup)
    guard = enforce_infra_change_and_secret_guard(
        workspace_id=workspace_id,
        requested_action=requested_action,
        runbook_config_snippets=runbook_config_snippets,
        human_approved=human_approved,
        pre_change_backup_verified=backup_audit["recoverable_verified"],
        tls_enforced=tls_enforced,
    )
    if not guard["permitted"]:
        return {
            "workspace_id": workspace_id,
            "final_status": guard["status"],
            "stop_code": guard["stop_code"],
            "infra_guard": guard,
            "backup_restore_audit": backup_audit,
            "human_gate": "HUMAN_OPERATOR_AND_BIO22_CIPHER_REVIEW_REQUIRED",
            "srt1_reasoning_trace": {
                "thought_process": f"Halted BIO-21 Axon at {guard['stop_code']} due to {guard['status']}.",
                "decision_rationale": guard["required_remediation"],
                "rejected_alternatives": ["Executing destructive infra mutation without verified backup or exposing secrets/static files"],
                "continuity_anchors": [f"workspace:{workspace_id}", f"stop:{guard['stop_code']}", "agent:BIO-21_AXON"],
            },
        }

    sizing = profile_hardware_headroom_and_sizing(hw)
    parity = verify_live_readiness_and_commit_parity(deployment)

    all_green = sizing["sizing_approved"] and backup_audit["recoverable_verified"] and parity["deployed_verified"]
    final_status = (
        "INFRA_RUNBOOK_VERIFIED_HUMAN_GATED"
        if all_green
        else "INFRA_HEALTH_OR_PARITY_REMEDIATION_REQUIRED"
    )
    return {
        "workspace_id": workspace_id,
        "final_status": final_status,
        "infra_guard": guard,
        "hardware_sizing_audit": sizing,
        "backup_restore_audit": backup_audit,
        "deployment_parity_audit": parity,
        "human_gate": "HUMAN_INFRA_OPERATOR_SIGN_OFF_REQUIRED",
        "srt1_reasoning_trace": {
            "thought_process": f"Cleared Sec 126.14-15 security, profiled {hw.environment_name} RAM headroom ({sizing['ram_headroom_pct']}%), verified clean-room backup ({backup_audit['status']}), and checked live commit parity ({parity['status']}).",
            "decision_rationale": "Enforced real hardware RAM ceilings, empirical clean-room restore proofs, and verified live-to-repo commit parity before claiming healthy deployment.",
            "rejected_alternatives": ["Assuming deployment succeeded without live readiness & SHA parity verification", "Proposing bloated enterprise services exceeding VM RAM ceiling"],
            "continuity_anchors": [
                f"workspace:{workspace_id}",
                f"env:{hw.environment_name}",
                f"ram_headroom:{sizing['ram_headroom_pct']}%",
                f"parity:{parity['status']}",
                "agent:BIO-21_AXON",
            ],
        },
    }
