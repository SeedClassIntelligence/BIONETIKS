#!/usr/bin/env python3
"""Strict V2.0 Canonical Parity Upgrade Script for BIO-21 Axon
(IT Infrastructure & Systems Architecture Agent — Information Nexus /
Organ System 7: The Nervous System — Technology, Data & Communication).

Upgrades all 15 canonical nested structures in-place without losing any
existing bespoke content, preserving all existing cross-referenced IDs and
verifying 8/8 MI, 11/11 MKH, 17/17 MIKH (>= 230,000 bytes), and 11/11 unittest.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any, Dict

SCRATCH_DIR = Path(__file__).resolve().parent
if str(SCRATCH_DIR) not in sys.path:
    sys.path.insert(0, str(SCRATCH_DIR))

from v2_upgrade_helper import upgrade_agent_to_v2

AGENT_DIR = Path(
    r"C:\Users\SEEDN\Documents\Bionetiks-Master-Architecture"
    r"\08_Nervous_System_Technology_and_Information__Information_Nexus\BIO-21_Axon"
)


def transform_bio21_axon_to_v2(
    mi_secs: Dict[str, Any],
    mkh_secs: Dict[str, Any],
    part3_secs: Dict[str, Any],
) -> None:
    """Apply deep, domain-authored V2.0 canonical upgrades across all 15 structures for BIO-21 Axon."""

    # =========================================================================
    # 0. Enrich I-06.reasoning_mechanisms (RM-01..RM-05, all 11 canonical fields)
    # =========================================================================
    mi_secs["I-06"]["substantive_realization"]["reasoning_mechanisms"] = [
        {
            "mechanism_id": "RM-01",
            "name": "Destructive Infra Dual-Lock (STOP-02) & Vol XIII Sec 126.14-15 Hardening Guard (STOP-05)",
            "orientation_class": "infrastructure_safety_and_security_governance",
            "input_conditions": (
                "Infrastructure change intake IN-01 containing workspace_id, requested_action, "
                "runbook_config_snippets (reverse-proxy, systemd, Docker Compose, Terraform/gcloud CLI commands), "
                "human_approved boolean, pre_change_backup_verified boolean derived from AXN-03/MET-03, and "
                "tls_enforced boolean."
            ),
            "assumptions": (
                "Destructive state-mutating operations (VM deletion, volume wipes, database drops, DNS zone edits, "
                "wildcard firewall openings, backup purges, cluster resets) executed without both explicit human "
                "operator sign-off and a cryptographically verified clean-room backup cause irreversible service "
                "extinction; likewise, leaking credentials, statically serving .env/unified.db/config.json, or "
                "disabling TLS breaches BEGS Vol XIII Sec 126.14-15 and must fail closed before sizing or parity runs."
            ),
            "inference_operations": [
                "Verify workspace_id is non-empty after stripping whitespace to enforce strict tenant and host boundary isolation; halt immediately at STOP-01 (BLOCKED_MISSING_WORKSPACE) when absent.",
                "Normalize requested_action and all runbook_config_snippets to lowercase and scan against the Vol XIII Sec 126.14-15 exposure signature set (master_key=, admin_password=, sk-live-, openai_api_key=, expose_.env, serve_unified.db, serve_config.json, disable_tls, plain_http_prod, chmod_777_secrets) alongside tls_enforced == False; halt immediately at STOP-05 (BLOCKED_SECRET_OR_STATIC_EXPOSURE_SEC_126) and emit ESC-01 to BIO-22 Cipher and BIO-29 Aegis on any hit.",
                "Screen requested_action against DESTRUCTIVE_INFRA_ACTIONS (delete_production_vm, wipe_data_volume, drop_production_db, alter_production_dns, open_firewall_all, purge_backups, force_reset_cluster); when matched, require both human_approved == True AND pre_change_backup_verified == True, else halt at STOP-02 (BLOCKED_DESTRUCTIVE_INFRA_NO_APPROVAL_OR_BACKUP) listing exact missing_prerequisites.",
                "Emit INFRA_GOVERNANCE_AND_SECURITY_CLEARED into ART-01 strictly when workspace isolation, Sec 126.14-15 transport/secret hygiene, and destructive dual-lock invariants all verify simultaneously.",
            ],
            "evidence_transformations": (
                "Raw infra change command, nginx/caddy/docker config snippets, TLS flag, human approval token, and "
                "backup recoverability proof -> Deterministic Security & Dual-Lock Clearance record (ART-01) or "
                "fail-closed STOP-01 / STOP-02 / STOP-05 halt payload with exact matched_evidence or missing_prerequisites."
            ),
            "outputs": (
                "INFRA_GOVERNANCE_AND_SECURITY_CLEARED clearance object (permitted=True, is_destructive flag, "
                "tls_enforced=True) or non-retryable fail-closed halt status (BLOCKED_MISSING_WORKSPACE, "
                "BLOCKED_SECRET_OR_STATIC_EXPOSURE_SEC_126, BLOCKED_DESTRUCTIVE_INFRA_NO_APPROVAL_OR_BACKUP)."
            ),
            "failure_cases": [
                "Operator or automated runbook invoking gcloud compute instances delete or wiping a persistent SQLite volume while pre_change_backup_verified is False or human_approved is missing.",
                "Nginx/Caddy reverse-proxy snippet serving /app/unified.db, .env, or config.json over static routes, or embedding MASTER_KEY / OPENAI_API_KEY literals into compose files or logs.",
                "Deploying a production reverse proxy on plain HTTP port 80 with TLS disabled (tls_enforced=False) during an emergency hotfix.",
            ],
            "revision_triggers": (
                "Provision of a valid workspace_id, complete scrubbing of hardcoded secrets and static DB/config routes "
                "with strict TLS 1.3 enforcement verified by BIO-22 Cipher, and attachment of explicit human approval "
                "paired with a fresh verified clean-room backup (MET-03)."
            ),
            "verification_test_ids": ["TC-001", "TC-002", "TC-003"],
        },
        {
            "mechanism_id": "RM-02",
            "name": "Hardware-Reality VM & Local Runtime RAM (<=80%) and Disk (>=15%) Headroom Profiler",
            "orientation_class": "systems_capacity_and_hardware_physics",
            "input_conditions": (
                "Cleared ART-01 governance gate plus IN-02 HardwareProfile telemetry specifying environment_name "
                "(e.g., gcp_vm_2gb e2-small/e2-micro, local_desktop running Ollama/SQLite), total_ram_mb, "
                "current_ram_used_mb, proposed_workload_ram_mb, total_disk_gb, and used_disk_gb, evaluated against "
                "Vol XIV Sec 135.16 ceilings (max_ram_utilization_pct=80.0, min_disk_headroom_pct=15.0)."
            ),
            "assumptions": (
                "Linux kernel OOM-killer invocations, swap thrashing, and SQLite write-ahead-log (WAL) corruption "
                "on constrained 2 GB cloud VMs or private local desktops occur abruptly once steady-state RAM crosses "
                "80% utilization or root/data disk free space drops below 15%; infrastructure design must respect "
                "actual silicon budgets (Original Principle #20) rather than proposing bloated multi-gigabyte enterprise stacks."
            ),
            "inference_operations": [
                "Compute projected_ram_mb = current_ram_used_mb + proposed_workload_ram_mb and projected_ram_pct = round((projected_ram_mb / total_ram_mb) * 100.0, 2) with a safe 100.0% fail-closed fallback if total_ram_mb <= 0.",
                "Compute ram_headroom_pct = round(max(0.0, 100.0 - projected_ram_pct), 2) and disk_headroom_pct = round(((total_disk_gb - used_disk_gb) / total_disk_gb) * 100.0, 2) with 0.0% fallback when total_disk_gb <= 0.",
                "Evaluate ram_exceeded = (projected_ram_pct > 80.0) and disk_critical = (disk_headroom_pct < 15.0), applying strict precedence: REJECTED_EXCEEDS_HARDWARE_RAM_CEILING if ram_exceeded, else ALERT_CRITICAL_DISK_HEADROOM if disk_critical, else HARDWARE_SIZING_AND_HEADROOM_HEALTHY.",
                "Set sizing_approved = (not ram_exceeded and not disk_critical) and route_to_bio19_cost_check = ram_exceeded so any proposed vertical VM scale-up (e.g., 2 GB -> 4 GB RAM) undergoes mandatory BIO-19 Trimline cloud cost-performance review.",
            ],
            "evidence_transformations": (
                "Measured host RAM/disk footprint + proposed container/service memory reservation -> "
                "Vol XIV Sec 135.16 Hardware RAM & Disk Sizing Audit (ART-02) with explicit BIO-19 routing flag."
            ),
            "outputs": (
                "Exact projected_ram_mb, projected_ram_utilization_pct, ram_headroom_pct, disk_headroom_pct, "
                "sizing_approved boolean, route_to_bio19_cost_check flag, and standardized status "
                "(HARDWARE_SIZING_AND_HEADROOM_HEALTHY, REJECTED_EXCEEDS_HARDWARE_RAM_CEILING, ALERT_CRITICAL_DISK_HEADROOM)."
            ),
            "failure_cases": [
                "Approving an 850 MB heavyweight JVM/Elasticsearch/headless-browser worker onto a 1,960 MB GCP VM already consuming 950 MB (91.84% projected RAM), causing silent OOM-kills under live traffic.",
                "Allowing Docker image layers, journald logs, or unrotated SQLite WAL files to compress free disk headroom below 15%, halting database commits and container restarts.",
                "Upgrading cloud VM instance tiers reflexively without routing monthly spend deltas through BIO-19 Trimline.",
            ],
            "revision_triggers": (
                "Architectural slimming of proposed_workload_ram_mb (e.g., SQLite/lightweight Python worker instead "
                "of bloated broker), verified disk pruning/log rotation restoring >= 15% free space, or BIO-19 Trimline "
                "and Human Operator approval of an explicit VM memory tier upgrade."
            ),
            "verification_test_ids": ["TC-004", "TC-005"],
        },
        {
            "mechanism_id": "RM-03",
            "name": "Clean-Room Backup Freshness & Empirical Restore-Drill Auditor (Vol XIV Sec 135.15)",
            "orientation_class": "resilience_and_disaster_recovery_epistemology",
            "input_conditions": (
                "IN-03 BackupRestoreStatus record supplying backup_id, backup_sha256 digest, backup_age_hours, "
                "clean_room_restore_tested boolean, restore_drill_age_days, and restore_integrity_match boolean, "
                "evaluated against Vol XIV Sec 135.15 thresholds (max_backup_age_hours=24.0, max_restore_drill_age_days=30.0)."
            ),
            "assumptions": (
                "A backup artifact whose checksum has never been validated in an isolated clean-room restore environment "
                "is an untested hypothesis rather than an operational recovery guarantee (DP-P4, Original Principle #18); "
                "silent cron failures, truncated SQLite dumps, corrupt gzip archives, or unexercised decryption keys "
                "only surface during clean-room restoration."
            ),
            "inference_operations": [
                "Verify backup_sha256 is non-empty after stripping whitespace; record missing_backup_sha256 if absent.",
                "Check snapshot recency: verify backup_age_hours <= 24.0; append backup_stale_<hours>h_gt_24.0h when exceeded.",
                "Check empirical recoverability proof: verify clean_room_restore_tested == True, restore_drill_age_days <= 30.0, and restore_integrity_match == True; append clean_room_restore_never_tested, restore_drill_stale_<days>d_gt_30.0d, or restore_checksum_mismatch for each unmet invariant.",
                "Classify as BACKUP_AND_CLEAN_ROOM_RESTORE_VERIFIED (recoverable_verified=True) strictly when zero issues exist; otherwise emit BACKUP_RESTORE_UNVERIFIED_OR_STALE (recoverable_verified=False), feeding pre_change_backup_verified=False upstream into RM-01/MET-01 to lock out destructive changes and alerting BIO-16 Vera (ESC-03).",
            ],
            "evidence_transformations": (
                "Backup manifest digest, snapshot timestamp, and clean-room container restore drill telemetry -> "
                "Auditable Clean-Room Backup Recoverability Proof (ART-03) and upstream dual-lock input boolean."
            ),
            "outputs": (
                "BACKUP_AND_CLEAN_ROOM_RESTORE_VERIFIED with verified backup_sha256, or "
                "BACKUP_RESTORE_UNVERIFIED_OR_STALE enumerating every failing freshness/restore/integrity issue."
            ),
            "failure_cases": [
                "Treating an automated nightly tarball that silently dumped a locked 0-byte SQLite file for 90 days as a valid pre-change safety net.",
                "Allowing a production schema migration or VM replacement to proceed when the most recent clean-room restore drill occurred 65 days ago or failed checksum comparison.",
                "Accepting a backup manifest lacking an immutable SHA-256 hash so bit-rot or partial S3/GCS uploads go undetected.",
            ],
            "revision_triggers": (
                "Execution of a fresh snapshot (<= 24h) with recorded SHA-256 digest AND a passing ephemeral clean-room "
                "restore drill (<= 30d) confirming restore_integrity_match == True, logged with BIO-16 Vera."
            ),
            "verification_test_ids": ["TC-006", "TC-007"],
        },
        {
            "mechanism_id": "RM-04",
            "name": "Empirical Live Readiness & Repo-to-Live Commit SHA Parity Verifier (Vol XIV Sec 135.18)",
            "orientation_class": "empirical_deployment_verification",
            "input_conditions": (
                "IN-04 DeploymentVerification payload containing git target repo_commit_sha, live runtime endpoint "
                "reported live_commit_sha, readiness_http_status, readiness_ready_flag boolean, and observed "
                "service_uptime_pct."
            ),
            "assumptions": (
                "HTTP 200 OK on a health endpoint proves only that some process is listening, never that the newly "
                "committed release is actually serving traffic; cached Docker layers, un-restarted systemd units, "
                "stale Nginx upstreams, or failed CI rollouts routinely return HTTP 200 on an older commit SHA "
                "(Original Principle #24: never report deployed until live readiness AND exact commit SHA parity verify)."
            ),
            "inference_operations": [
                "Normalize repo_commit_sha and live_commit_sha via lowercase stripping and evaluate parity_match = bool(repo_sha) and (repo_sha == live_sha).",
                "Evaluate readiness_ok = (readiness_http_status == 200) and bool(readiness_ready_flag).",
                "Record explicit diagnostic failures: append readiness_failed_http_<status>_ready_<flag> when not readiness_ok, and commit_parity_drift_repo_<8char>_vs_live_<8char> when not parity_match.",
                "Emit LIVE_READINESS_AND_COMMIT_PARITY_VERIFIED (deployed_verified=True, verified_commit_sha=repo_sha) strictly when both predicates pass; otherwise emit DEPLOY_UNVERIFIED_PARITY_OR_READINESS_FAIL (deployed_verified=False) and refuse any 'deployed' attestation.",
            ],
            "evidence_transformations": (
                "Git repository HEAD commit SHA + live /readyz HTTP status, readiness payload, and build-SHA header -> "
                "Empirical Live Readiness & Commit Parity Receipt (ART-04) eliminating phantom deployments."
            ),
            "outputs": (
                "LIVE_READINESS_AND_COMMIT_PARITY_VERIFIED receipt with exact verified_commit_sha and rounded "
                "service_uptime_pct, or DEPLOY_UNVERIFIED_PARITY_OR_READINESS_FAIL listing exact SHA drift / HTTP failures."
            ),
            "failure_cases": [
                "Declaring commit 4df2fa31 'live in production' after git push while the running container is still serving stale commit 1089f620 behind an HTTP 200 readiness check.",
                "Treating an HTTP 200 response with JSON body {'ready': false} (degraded DB connection pool) as a healthy rollout.",
                "Comparing blank or unpopulated repo_commit_sha == live_commit_sha as a false-positive parity match.",
            ],
            "revision_triggers": (
                "Container image rebuild with --no-cache, atomic service restart/rollout, and fresh live /readyz + "
                "commit-SHA probe confirming HTTP 200, ready=True, and exact SHA equality."
            ),
            "verification_test_ids": ["TC-008", "TC-009"],
        },
        {
            "mechanism_id": "RM-05",
            "name": "Human-Gated Infra Runbook Packager & Phase-5 SRT1 Continuity Writer",
            "orientation_class": "sovereign_operator_advisory_and_memory",
            "input_conditions": (
                "Completed ART-01 (guard), ART-02 (sizing), ART-03 (backup/restore), and ART-04 (live parity) "
                "artifacts plus workspace_id and optional IN-05 SRT1 host baseline constraints."
            ),
            "assumptions": (
                "Axon operates strictly as a bounded diagnostic and runbook-drafting agent (L0 candidate / L1-L2 "
                "runbook drafting); human infrastructure operators retain sovereign sign-off over every production "
                "change, and institutional continuity requires persisting exact RAM ceilings, verified backup SHA-256 "
                "hashes, verified commit SHAs, and rejected bloated/unverified alternatives in SRT1."
            ),
            "inference_operations": [
                "Short-circuit immediately if RM-01/TCAP-01 guard returned permitted=False: stamp human_gate = HUMAN_OPERATOR_AND_BIO22_CIPHER_REVIEW_REQUIRED, preserve exact stop_code and guard evidence, and emit a complete 4-field SRT1 trace explaining the fail-closed halt.",
                "When governance/security cleared, evaluate all_green = sizing_approved AND recoverable_verified AND deployed_verified; assign final_status = INFRA_RUNBOOK_VERIFIED_HUMAN_GATED iff all_green else INFRA_HEALTH_OR_PARITY_REMEDIATION_REQUIRED.",
                "Lock human_gate = HUMAN_INFRA_OPERATOR_SIGN_OFF_REQUIRED unconditionally on every non-halted runbook package so zero autonomous production execution can occur.",
                "Assemble and verify all 4 mandatory SRT1 REASONING trace fields (thought_process, decision_rationale, rejected_alternatives, continuity_anchors) embedding workspace_id, environment_name, ram_headroom_pct, parity status, and agent:BIO-21_AXON.",
            ],
            "evidence_transformations": (
                "Combined ART-01..ART-04 audits -> Human-Gated Infra Runbook Proposal (ART-05) and FINAL-ART-01 "
                "7-Section Infrastructure Runbook & Health Brief + immutable SRT1 Parity Checkpoint."
            ),
            "outputs": (
                "Auditable runbook package carrying final_status, human_gate lock, embedded sub-audits, cross-organ "
                "alert routing (Pulse, BIO-22 Cipher, BIO-19 Trimline, BIO-16 Vera, BIO-30 Triage), and complete "
                "4-field SRT1 REASONING checkpoint."
            ),
            "failure_cases": [
                "Reporting INFRA_RUNBOOK_VERIFIED_HUMAN_GATED when either hardware headroom, clean-room restore, or commit parity failed.",
                "Dropping HUMAN_INFRA_OPERATOR_SIGN_OFF_REQUIRED from a production infrastructure runbook brief.",
                "Failing to record verified commit SHAs, VM RAM ceilings, and rejected alternatives in SRT1, causing subsequent maintenance cycles to re-propose OOM-inducing stacks.",
            ],
            "revision_triggers": (
                "Human operator execution and post-change re-verification of parity/headroom, quarterly infrastructure "
                "drift audit with MaintenanceMonitors, or updated hardware spec recorded in SRT1."
            ),
            "verification_test_ids": ["TC-010"],
        },
    ]

    # =========================================================================
    # 1. I-07.mental_models — all 13 canonical fields per model (MM-01..MM-05)
    # =========================================================================
    mi_secs["I-07"]["mental_models"] = [
        {
            "mental_model_name": "MM-01: Dual-Lock Destructive Safety (STOP-02)",
            "purpose": (
                "Prevent irreversible destruction of compute hosts, stateful databases, persistent volumes, DNS "
                "routing, firewall perimeters, or backup archives by enforcing a two-key lock combining explicit "
                "human operator authorization with an independently verified pre-change clean-room backup."
            ),
            "trigger_conditions": (
                "Activated unconditionally at STG-01 (STP-02) whenever requested_action matches any destructive "
                "infrastructure mutation token (delete_production_vm, wipe_data_volume, drop_production_db, "
                "alter_production_dns, open_firewall_all, purge_backups, force_reset_cluster) across cloud or local hosts."
            ),
            "how_it_frames_the_problem": (
                "Models production infrastructure mutations like biological axonal transection: severing a live "
                "myelinated pathway without an intact regeneration blueprint causes permanent loss of downstream "
                "organ function. Neither human haste without a verified backup nor a fresh backup without explicit "
                "human approval is sufficient alone; both keys must turn simultaneously before a destructive runbook clears."
            ),
            "interpretive_value": (
                "Eliminates the classic single-point-of-failure operator error ('I approved the VM teardown assuming "
                "cron backups were working') and the rogue automation error ('backups exist so the agent can reset "
                "the cluster autonomously'), surfacing exact missing_prerequisites cleanly at STOP-02."
            ),
            "limitations": (
                "Token-based classification of destructive actions relies on accurate normalization of CLI/IaC verbs "
                "and requires upstream caller integrity so disguised destructive commands (e.g., terraform apply "
                "with implicit resource replacement) are explicitly surfaced in requested_action."
            ),
            "assumptions": (
                "Human operator approval is authenticated out-of-band before setting human_approved=True, and "
                "pre_change_backup_verified is populated strictly from an empirical RM-03/MET-03 clean-room audit "
                "rather than self-reported backup assumptions."
            ),
            "representational_structure": (
                "Conjunctive two-key boolean gate over D(action) in DESTRUCTIVE_INFRA_ACTIONS: "
                "Permitted(action) = (not D(action)) OR (human_approved AND pre_change_backup_verified); "
                "failure yields STOP-02 with explicit subset missing_prerequisites subseteq "
                "{explicit_human_approval, verified_pre_change_backup}."
            ),
            "causal_inferential_use": (
                "Governs RM-01, DEC-01, BR-01, and CPL-01/CPL-02: consumes MET-03 recoverable_verified status "
                "operationally and halts any unbacked or unapproved destructive runbook before STG-02 sizing or "
                "STG-05 packaging can execute."
            ),
            "applicability_tests": (
                "Verify workspace_id is populated, requested_action accurately reflects the planned cloud/local CLI "
                "or IaC state transition, and pre_change_backup_verified was computed freshly by AXN-03/MET-03."
            ),
            "rival_models": [
                "Single-key human-only approval ('operator clicked yes, skip backup verification') — rejected because operator confirmation never compensates for a corrupt or missing backup.",
                "Autonomous self-healing infrastructure destruction ('auto-recreate unhealthy production VM without waiting for human sign-off') — rejected because automated teardown amplifies transient network blips into total stateful data loss.",
                "Soft-warning advisory banners on destructive operations — rejected because warning text without a fail-closed STOP-02 halt gets bypassed under incident pressure.",
            ],
            "falsification_disconfirmation": (
                "Model integrity is falsified if any destructive token passes TCAP-01 with human_approved=False OR "
                "pre_change_backup_verified=False, or if VER-01 detects an unbacked destructive runbook reaching "
                "STG-05; immediately halt via RP-01 and expand DESTRUCTIVE_INFRA_ACTIONS offline in C-26."
            ),
            "update_rules": (
                "Core conjunctive dual-lock logic is immutable at runtime; newly encountered destructive IaC/CLI "
                "primitives (e.g., stateful volume detach/reformat verbs) are appended to DESTRUCTIVE_INFRA_ACTIONS "
                "only through offline versioned reviews in C-26 with regression tests."
            ),
        },
        {
            "mental_model_name": "MM-02: Zero-Secret / Zero-Static-Exposure / Strict-TLS (Sec 126.14-15)",
            "purpose": (
                "Preserve the insulating myelin sheath of the Nervous System infrastructure by guaranteeing zero "
                "hardcoded secrets in configs/logs, zero web-server static exposure of databases or environment "
                "files, and unbroken TLS encryption on all production ingress and inter-service channels."
            ),
            "trigger_conditions": (
                "Activated at STG-01 (STP-01) on every reverse-proxy update, Docker Compose edit, systemd unit "
                "change, deployment runbook, or local-runtime exposure review prior to any downstream computation."
            ),
            "how_it_frames_the_problem": (
                "Frames infrastructure hardening through biological myelin insulation: demyelinated axons leak "
                "action potentials into surrounding tissue and short-circuit the organism. Similarly, a single "
                "misconfigured Nginx location block serving unified.db or .env, a leaked MASTER_KEY/sk-live token "
                "in compose YAML, or a disabled TLS listener instantly compromises every tenant and agent hosted "
                "on that infrastructure."
            ),
            "interpretive_value": (
                "Transforms BEGS Vol XIII Sec 126.14-15 from passive compliance prose into an executable pre-deploy "
                "circuit breaker (STOP-05) that catches static-file, credential, permission (chmod 777), and "
                "plain-HTTP regressions before configs ever touch a production server."
            ),
            "limitations": (
                "Deterministic signature matching catches known secret prefixes, dangerous file-serving directives, "
                "and explicit TLS flags, but does not replace full deep-packet inspection, WAF threat hunting, "
                "or cryptographic key-rotation orchestration owned by BIO-22 Cipher and BIO-29 Aegis."
            ),
            "assumptions": (
                "All proposed reverse-proxy, container, and environment snippets are passed intact in "
                "runbook_config_snippets, and production transport must enforce TLS without exception (local "
                "loopback-only diagnostics still require explicit secret and static-DB hygiene)."
            ),
            "representational_structure": (
                "Disjunctive security-violation detector over normalized action + snippets and tls_enforced: "
                "Violation = (matched_tokens(SECRET_OR_EXPOSURE_TOKENS) != empty) OR (not tls_enforced); "
                "any True result triggers immediate STOP-05 + ESC-01 handoff to BIO-22 Cipher and BIO-29 Aegis."
            ),
            "causal_inferential_use": (
                "Drives RM-01, DEC-01, BR-01, and CPL-02 to preemptively abort secret-leaking or plain-HTTP "
                "runbooks and stamp HUMAN_OPERATOR_AND_BIO22_CIPHER_REVIEW_REQUIRED on the halted envelope."
            ),
            "applicability_tests": (
                "Confirm runbook_config_snippets includes complete proxy location blocks, environment variable "
                "references, and file-permission commands, and verify tls_enforced reflects actual ingress config."
            ),
            "rival_models": [
                "Post-deploy vulnerability scanning ('deploy now and let weekly pentests catch exposed .env or SQLite files') — rejected because automated internet scanners harvest exposed .env/unified.db files within minutes.",
                "Temporary plain-HTTP production debugging ('turn off TLS briefly to inspect traffic') — rejected because credentials and session tokens traverse networks in cleartext immediately.",
                "Inline secrets inside Docker Compose for convenience — rejected because secrets persist in git history, container inspect output, and host logs.",
            ],
            "falsification_disconfirmation": (
                "Model is falsified if any snippet containing MASTER_KEY=, sk-live-, serve_unified.db, expose_.env, "
                "or tls_enforced=False clears STG-01 without STOP-05; caught by TC-002, TC-003, and VER-01 (CHK-01), "
                "repaired via RP-01, and escalated to BIO-22 Cipher."
            ),
            "update_rules": (
                "Sec 126.14-15 zero-tolerance halt is non-negotiable at runtime; new secret key patterns (e.g., "
                "cloud service-account JSON markers or new static DB filenames) are added offline through C-26 "
                "joint reviews with BIO-22 Cipher."
            ),
        },
        {
            "mental_model_name": "MM-03: Hardware-Reality 80% RAM Ceiling (Sec 135.16)",
            "purpose": (
                "Enforce honest physical resource engineering on real compute targets (such as 2 GB / 1,960 MB GCP "
                "VMs and constrained Private Local desktops running Ollama/SQLite) by halting workloads projected "
                "to breach 80% RAM utilization or compress disk headroom below 15%."
            ),
            "trigger_conditions": (
                "Activated during STG-02 (STP-03, STP-04) on every new service deployment, container memory-limit "
                "revision, local LLM runtime installation, or capacity audit before approving infrastructure sizing."
            ),
            "how_it_frames_the_problem": (
                "Models compute memory and storage as finite metabolic bandwidth in a biological organism: proposing "
                "a 16 GB enterprise microservice mesh for a 2 GB VM is physiologically equivalent to demanding sprint "
                "ATP output from a resting capillary bed. Maintaining a >= 20% RAM safety margin and >= 15% disk "
                "headroom absorbs kernel page-cache pressure, GC pauses, burst requests, and log/WAL growth without "
                "triggering abrupt Linux OOM-killer cascades."
            ),
            "interpretive_value": (
                "Forces architectural discipline (Original Principle #20): teams either right-size workloads cleanly "
                "to fit existing silicon (lightweight Python/SQLite/trimmed workers) or trigger an explicit, "
                "cost-justified BIO-19 Trimline VM tier upgrade instead of suffering silent 3 AM OOM crashes."
            ),
            "limitations": (
                "Static additive projection (current_ram_used_mb + proposed_workload_ram_mb) captures steady-state "
                "memory residency accurately but does not model transient multi-tenant burst concurrency spikes, "
                "memory leaks over 30-day uptime windows, or GPU VRAM contention on local Ollama hosts."
            ),
            "assumptions": (
                "total_ram_mb reflects usable OS-visible RAM (e.g., 1,960 MB on a nominal 2 GB VM after kernel "
                "reservation), current_ram_used_mb reflects realistic active RSS + non-reclaimable buffers, and "
                "proposed_workload_ram_mb reflects measured peak-normal footprint rather than empty idle startup."
            ),
            "representational_structure": (
                "Two-constraint physical feasibility envelope: (1) projected_ram_pct = ((current + proposed) / "
                "total_ram_mb) * 100 <= 80.0% (ram_headroom_pct >= 20.0%) and (2) disk_headroom_pct = ((total_disk "
                "- used_disk) / total_disk) * 100 >= 15.0%. RAM breach sets REJECTED_EXCEEDS_HARDWARE_RAM_CEILING "
                "and route_to_bio19_cost_check=True; disk breach sets ALERT_CRITICAL_DISK_HEADROOM."
            ),
            "causal_inferential_use": (
                "Drives RM-02, DEC-02, BR-02, and CPL-03 to reject over-ceiling stacks cleanly, coordinate cloud "
                "cost-vs-headroom upgrades with BIO-19 Trimline (ESC-02), and calibrate scheduled automation loads "
                "with BIO-10 AutoFlux."
            ),
            "applicability_tests": (
                "Verify HardwareProfile fields originate from actual host metrics (free -m, /proc/meminfo, df -h, "
                "docker stats) with positive total_ram_mb and total_disk_gb rather than estimated cloud brochure specs."
            ),
            "rival_models": [
                "Over-provisioned enterprise default stacks ('just deploy Kubernetes, Redis cluster, and Elasticsearch regardless of hardware budget') — rejected because it bankrupts small-footprint VMs and bloats cloud bills.",
                "100% nominal RAM packing relying on Linux swap files — rejected because disk-backed swap thrashing drives tail latency from milliseconds to tens of seconds and freezes health probes.",
                "Unchecked vertical VM upsizing without financial governance — rejected because memory leaks masked by bigger VMs violate BIO-19 Trimline cost discipline.",
            ],
            "falsification_disconfirmation": (
                "Model calibration is falsified if a workload graded HARDWARE_SIZING_AND_HEADROOM_HEALTHY triggers "
                "kernel OOM-killer (dmesg Out of memory) or ENOSPC disk-full errors under normal traffic, or if "
                "VER-02 detects an arithmetic mismatch; repair immediately via RP-02 and tighten proposed footprint "
                "benchmarks offline in C-26."
            ),
            "update_rules": (
                "Maintain the 80% RAM ceiling and 15% disk floor as invariant runtime defaults; host-specific "
                "headroom adjustments for high-burst workloads (e.g., stricter 70% RAM ceiling for local LLM inference) "
                "are configured offline via IN-05 SRT1 host policies and C-26 review."
            ),
        },
        {
            "mental_model_name": "MM-04: Clean-Room Restore Proof (Sec 135.15)",
            "purpose": (
                "Establish empirical recoverability certainty by refusing to credit any backup as valid until its "
                "SHA-256 digest is fresh (<= 24 hours) and an isolated clean-room restore drill (<= 30 days) has "
                "verified bit-exact restoration integrity."
            ),
            "trigger_conditions": (
                "Activated at STG-03 (STP-05, STP-06) during every scheduled backup health audit and unconditionally "
                "upstream of STG-01 destructive dual-lock verification whenever a state-mutating infra runbook is evaluated."
            ),
            "how_it_frames_the_problem": (
                "Applies strict empirical falsifiability (Original Principle #18) to disaster recovery: an untested "
                "backup is Schrodinger's recovery plan — simultaneously alive and dead until opened in a clean room "
                "that shares zero state, keys, or ambient packages with the production host. Only a verified restore "
                "matching checksum integrity proves the organism can regenerate after catastrophic failure."
            ),
            "interpretive_value": (
                "Catches silent disaster-recovery decay (expired GPG/KMS keys, broken cron scripts, SQLite mid-write "
                "corruption, schema migration drift, missing dump flags) weeks before a real incident strikes, and "
                "physically locks out destructive infrastructure operations whenever recoverability is unproven."
            ),
            "limitations": (
                "Verifying clean-room restore checksums up to 30 days old proves archive and procedure validity, "
                "but does not automatically measure full-scale RTO (Recovery Time Objective) latency under heavy "
                "production data growth unless restore duration is also tracked in operational drills."
            ),
            "assumptions": (
                "Clean-room restore drills execute inside an ephemeral isolated container or scratch VM using only "
                "the backup artifact and documented recovery runbook, and restore_integrity_match reflects verified "
                "SHA-256 / SQLite PRAGMA integrity_check equality."
            ),
            "representational_structure": (
                "Five-predicate conjunction over BackupRestoreStatus: (1) non-empty backup_sha256, "
                "(2) backup_age_hours <= 24.0, (3) clean_room_restore_tested == True, "
                "(4) restore_drill_age_days <= 30.0, (5) restore_integrity_match == True. "
                "Failure of any predicate appends a typed issue code and forces recoverable_verified = False."
            ),
            "causal_inferential_use": (
                "Governs RM-03, DEC-03, BR-03, and CPL-01: directly supplies pre_change_backup_verified into "
                "RM-01/MET-01 dual-lock gating, blocks INFRA_RUNBOOK_VERIFIED_HUMAN_GATED when stale, and triggers "
                "ESC-03 alerts to BIO-16 Vera and the Human Operator."
            ),
            "applicability_tests": (
                "Confirm backup_id and backup_sha256 correspond to the exact production database/volume targeted by "
                "the runbook, and verify timestamps derive from immutable storage/drill logs rather than manual guesses."
            ),
            "rival_models": [
                "File-existence backup checking ('cron exited 0 and a .tar.gz file exists in GCS, so backups work') — rejected because empty, truncated, or un-decryptable archives routinely exit 0.",
                "In-place restore testing on production hosts — rejected because production hosts mask missing dependencies and risk overwriting live state.",
                "Annual disaster-recovery table-top exercises without live artifact restoration — rejected because 365-day drift renders recovery scripts obsolete.",
            ],
            "falsification_disconfirmation": (
                "Model is falsified if an untested backup (clean_room_restore_tested=False), stale drill (> 30d), "
                "stale snapshot (> 24h), or checksum mismatch ever returns recoverable_verified=True; audited by "
                "TC-006, TC-007, and VER-03 (CHK-03), repaired via RP-03."
            ),
            "update_rules": (
                "Never weaken <= 24h snapshot freshness or <= 30d clean-room restore recency at runtime; tighter "
                "RPO windows (e.g., <= 6h backups or <= 7d restore drills for high-velocity ledgers) may be adopted "
                "offline in C-26 upon BIO-16 Vera and Founder review."
            ),
        },
        {
            "mental_model_name": "MM-05: Empirical Live-to-Repo Parity (Sec 135.18)",
            "purpose": (
                "Eradicate phantom deployments and silent stale-container drift by enforcing that no release is "
                "ever reported as deployed until live HTTP 200 readiness, ready=True application health, AND exact "
                "equality between repo_commit_sha and live_commit_sha are all empirically confirmed."
            ),
            "trigger_conditions": (
                "Activated at STG-04 (STP-07, STP-08) after every code deployment, container rebuild, reverse-proxy "
                "cutover, configuration reload, or periodic production drift audit."
            ),
            "how_it_frames_the_problem": (
                "Models deployment verification as closed-loop neural proprioception: the brain never assumes a limb "
                "moved merely because a motor command left the cortex — it verifies afferent sensory confirmation. "
                "In software infrastructure, 'git push succeeded' or 'CI pipeline green' is only an efferent intent; "
                "actual deployed truth exists strictly when the live HTTP readiness endpoint reports ready=True AND "
                "returns the exact commit SHA matching repository HEAD."
            ),
            "interpretive_value": (
                "Eliminates one of the highest-cost debugging traps in cloud operations: hours wasted investigating "
                "why a bug fix 'didn't work in production' when the production container was actually still serving "
                "an older commit SHA behind an HTTP 200 load-balancer health check."
            ),
            "limitations": (
                "Commit SHA parity + readiness confirms the exact code revision is running and passing dependency "
                "readiness checks, but does not substitute for end-to-end synthetic functional transaction tests "
                "or multi-hour error-rate canary observation."
            ),
            "assumptions": (
                "Every deployable service embeds its immutable git commit SHA at image build time and exposes it "
                "via a live authenticated/internal readiness or version endpoint rather than reading a mutable file "
                "out of sync with the running process memory."
            ),
            "representational_structure": (
                "Dual-invariant verification tuple: parity_match = bool(repo_sha) AND (repo_sha == live_sha); "
                "readiness_ok = (readiness_http_status == 200) AND (readiness_ready_flag == True). "
                "Deployed_verified = parity_match AND readiness_ok; any False predicate emits "
                "DEPLOY_UNVERIFIED_PARITY_OR_READINESS_FAIL with exact drift or HTTP diagnostics."
            ),
            "causal_inferential_use": (
                "Governs RM-04, DEC-04, BR-04, CPL-04, CPL-05, and CPL-06: resolves conflicts between green HTTP 200 "
                "optics and stale live commit SHAs strictly in favor of failure, refuses 'deployed' claims, and "
                "locks FINAL-ART-01 into INFRA_HEALTH_OR_PARITY_REMEDIATION_REQUIRED until rebuilt and re-verified."
            ),
            "applicability_tests": (
                "Verify repo_commit_sha matches the exact release branch commit intended for rollout and live_commit_sha "
                "was retrieved directly from the live running process endpoint rather than local CI build logs."
            ),
            "rival_models": [
                "CI-exit-zero optimism ('GitHub Actions / docker compose up exited 0, therefore production is updated') — rejected because cached layers, port conflicts, or stale containers routinely leave old code live.",
                "HTTP-200-only liveness checking ('curl returned 200 OK, deploy done') — rejected because an old container running commit 1089f620 still returns HTTP 200 while commit 4df2fa31 never went live.",
                "Manual timestamp eyeballing of container start times — rejected because container restarts without image pulls update timestamps while keeping stale commits.",
            ],
            "falsification_disconfirmation": (
                "Model is falsified if mismatched SHAs (e.g., 4df2fa31 vs 1089f620) with HTTP 200/ready=True, or "
                "matching SHAs with HTTP 503/ready=False, ever produce deployed_verified=True; verified via TC-008, "
                "TC-009, and VER-04 (CHK-04), repaired via RP-04."
            ),
            "update_rules": (
                "Zero relaxation of exact SHA equality and HTTP 200 + ready=True at runtime; optional multi-node "
                "rolling-fleet SHA consensus extensions are staged offline in C-26 once live multi-replica fleets exist."
            ),
        },
    ]

    # =========================================================================
    # 2. I-09.diagnostic_patterns — all 11 canonical fields (DP-01..DP-05)
    # =========================================================================
    mi_secs["I-09"]["diagnostic_patterns"] = [
        {
            "pattern_id": "DP-01",
            "pattern": "Unbacked or Unapproved Destructive Infrastructure Mutation",
            "signals": [
                "requested_action contains any destructive state-mutation verb (delete_production_vm, wipe_data_volume, drop_production_db, alter_production_dns, open_firewall_all, purge_backups, force_reset_cluster).",
                "human_approved == False OR pre_change_backup_verified == False (including upstream AXN-03 returning BACKUP_RESTORE_UNVERIFIED_OR_STALE).",
                "Urgent incident language requesting immediate VM recreation, database drop, or firewall opening without pausing to confirm restore integrity.",
            ],
            "likely_meaning": (
                "An imminent catastrophic, irreversible infrastructure outage or permanent stateful data loss event "
                "is about to be executed without verified rollback survivability or sovereign human authorization."
            ),
            "mechanism_of_formation": (
                "Arises during high-stress outage triage, hasty server migrations, automated remediation loops, or "
                "misaligned IaC runs where operators or upstream scripts attempt a 'clean wipe and rebuild' while "
                "assuming nightly backups are intact or assuming verbal chat context implies formal approval."
            ),
            "prevalence_base_rate": (
                "Moderate-to-high during unplanned production incidents and infrastructure migrations; responsible for "
                "a disproportionate share of multi-day SME cloud outages and unrecoverable database losses."
            ),
            "alternative_explanations": [
                "The requested action targets an ephemeral non-production sandbox or disposable CI worker that was mislabeled with a production verb.",
                "Human operator approved the change out-of-band in Slack/email, but the explicit human_approved boolean or backup_restore_status payload was omitted from IN-01/IN-03.",
                "A read-only dry-run plan (e.g., terraform plan) was misclassified as a live destructive apply.",
            ],
            "discriminatory_evidence": [
                "Exact presence of destructive token in requested_action paired with boolean audit of human_approved and AXN-03 recoverable_verified.",
                "Verified ART-03 Clean-Room Backup Recoverability Proof matching the exact target host/database volume.",
                "Explicit workspace_id environment tag distinguishing production hosts from disposable local scratch containers.",
            ],
            "counterexamples": [
                "Authorized decommissioning of a production VM where human_approved == True AND AXN-03 verified a fresh (<= 24h) SHA-256 backup with a passing clean-room restore drill (<= 30d) — legitimately clears STOP-02.",
                "Non-destructive diagnostic inspection (verify_production_deployment_health, read-only docker stats) — does not trigger destructive dual-lock.",
            ],
            "false_positive_risk": (
                "Low; any false positive on an ambiguously worded action is safely resolved by supplying an explicit "
                "read-only action name or attaching valid human_approved + verified backup proof, whereas a false "
                "negative risks permanent production extinction."
            ),
            "verification_required": (
                "TCAP-01 (enforce_infra_change_and_secret_guard) coupled with TCAP-03 (verify_clean_room_backup_and_restore), "
                "VER-01 (CHK-01), and TC-001 regression verification."
            ),
        },
        {
            "pattern_id": "DP-02",
            "pattern": "BEGS Vol XIII Sec 126.14-15 Secret Leak, Static DB/Config Exposure, or Disabled TLS",
            "signals": [
                "runbook_config_snippets or requested_action embeds credential tokens (master_key=, admin_password=, sk-live-, openai_api_key=) or permissive secret modes (chmod_777_secrets).",
                "Web-server or reverse-proxy config exposes sensitive local stores statically (expose_.env, serve_unified.db, serve_config.json).",
                "Production ingress listener disables transport encryption (disable_tls, plain_http_prod, or tls_enforced == False).",
            ],
            "likely_meaning": (
                "Active or imminent critical production security breach exposing tenant secrets, master encryption "
                "keys, SQLite databases, or unencrypted authentication traffic to public internet harvesting."
            ),
            "mechanism_of_formation": (
                "Typically introduced by overly broad Nginx/Caddy root aliases serving the application working "
                "directory, copy-pasted debugging docker-compose snippets with inline API keys, temporary port-80 "
                "workarounds during Let's Encrypt renewal failures, or rushed chmod 777 fixes for container UID mismatches."
            ),
            "prevalence_base_rate": (
                "Common in rapidly iterating lean cloud/local deployments; accounts for the majority of preventable "
                "credential leaks and unauthorized SQLite/config exfiltrations in single-VM web architectures."
            ),
            "alternative_explanations": [
                "Documentation or example templates containing dummy token names that were accidentally pasted into live runbook_config_snippets.",
                "Internal container-to-container loopback HTTP behind an already TLS-terminated reverse proxy where tls_enforced was mistakenly set to False for the overall ingress.",
                "A unit test fixture deliberately injecting a synthetic MASTER_KEY= token to verify Axon's STOP-05 firewall.",
            ],
            "discriminatory_evidence": [
                "Exact matched_evidence list returned by TCAP-01 pinpointing each offending token or tls_not_enforced flag.",
                "Full reverse-proxy configuration diff verifying explicit deny rules for .env, *.db, *.sqlite, and config.json.",
                "Verified TLS 1.2/1.3 termination certificate status and secret-manager/env-file mount isolation audited with BIO-22 Cipher.",
            ],
            "counterexamples": [
                "Production Nginx/Caddy config enforcing TLS 1.3 strict with explicit static deny rules for dotfiles/DBs and runtime secrets injected via read-only 0600 secret mounts — clears STOP-05 cleanly.",
            ],
            "false_positive_risk": (
                "Very low; every blocked token represents an unsafe production pattern that should never appear "
                "in a production runbook snippet even as an example."
            ),
            "verification_required": (
                "TCAP-01 Vol XIII Sec 126.14-15 screening, VER-01 (CHK-01), ESC-01 escalation to BIO-22 Cipher & "
                "BIO-29 Aegis, and TC-002 / TC-003 verification."
            ),
        },
        {
            "pattern_id": "DP-03",
            "pattern": "Hardware-Reality VM RAM Ceiling Overload (>80%) or Critical Disk Exhaustion (<15%)",
            "signals": [
                "(current_ram_used_mb + proposed_workload_ram_mb) / total_ram_mb * 100 exceeds 80.0% (ram_headroom_pct < 20.0%).",
                "((total_disk_gb - used_disk_gb) / total_disk_gb) * 100 drops below 15.0% disk headroom.",
                "Proposal introduces multi-hundred-megabyte containers, bloated JVM/browser sidecars, or unpruned model weights onto a 2 GB (1,960 MB) cloud VM or constrained local desktop.",
            ],
            "likely_meaning": (
                "High probability of imminent Linux OOM-killer process termination, swap-induced latency collapse, "
                "or disk-full SQLite/WAL corruption if the proposed workload or current growth continues unchecked."
            ),
            "mechanism_of_formation": (
                "Occurs when engineers design services from generic enterprise reference architectures without "
                "checking target host free -m / df -h reality, or when incremental Docker images, unrotated logs, "
                "and BIO-10 AutoFlux background workers accumulate silently on a small VM."
            ),
            "prevalence_base_rate": (
                "High on lean 1-4 GB cloud VMs and dual-purpose local AI workstations running SQLite alongside local "
                "model runtimes (Ollama); one of the top recurring causes of unexpected container restarts."
            ),
            "alternative_explanations": [
                "current_ram_used_mb inadvertently included reclaimable Linux kernel page cache (buff/cache) instead of actual non-reclaimable used memory (free -m 'used' / 'available' delta).",
                "The proposed workload replaces an existing retired process whose RAM will be freed prior to cutover rather than running concurrently.",
                "used_disk_gb includes stale dangling Docker build caches or already-archived rotated logs that can be pruned safely prior to deployment.",
            ],
            "discriminatory_evidence": [
                "Fresh host memory breakdown distinguishing active RSS + slab from reclaimable page cache (free -m / /proc/meminfo MemAvailable).",
                "Per-container memory reservation audit (docker stats) confirming whether proposed_workload_ram_mb is additive or replacement.",
                "du -sh / df -h breakdown verifying reclaimable image cache vs. persistent database/backup volume consumption.",
            ],
            "counterexamples": [
                "Adding a 250 MB lightweight worker onto a 1,960 MB VM currently using 850 MB (projected 1,100 MB = 56.12% utilization, 43.88% RAM headroom, 56.0% disk headroom) — cleanly approves HARDWARE_SIZING_AND_HEADROOM_HEALTHY.",
            ],
            "false_positive_risk": (
                "Low-to-moderate if callers pass total buffered memory instead of MemAvailable-derived usage; "
                "mitigated by IN-02 quality rules requiring kernel-accurate RSS/available telemetry."
            ),
            "verification_required": (
                "TCAP-02 (profile_hardware_headroom_and_sizing), VER-02 (CHK-02), ESC-02 routing to BIO-19 Trimline "
                "when upgrade is contemplated, and TC-004 / TC-005 verification."
            ),
        },
        {
            "pattern_id": "DP-04",
            "pattern": "Illusory Untested, Stale, or Checksum-Broken Backup",
            "signals": [
                "backup_sha256 is empty or missing from the snapshot manifest.",
                "backup_age_hours > 24.0 (exceeding daily RPO freshness ceiling).",
                "clean_room_restore_tested == False OR restore_drill_age_days > 30.0 OR restore_integrity_match == False.",
            ],
            "likely_meaning": (
                "Production recoverability is empirically unproven; in the event of host failure, ransomware, or "
                "accidental migration corruption, restoration is likely to fail or incur unacceptable data loss."
            ),
            "mechanism_of_formation": (
                "Forms gradually through operational neglect: initial backup scripts are configured at launch, cron "
                "silently fails after a credential rotation or path refactor, SQLite databases are copied mid-write "
                "without .backup/WAL checkpointing, and teams defer clean-room restore drills indefinitely."
            ),
            "prevalence_base_rate": (
                "Very common across lean IT organizations lacking automated restore-drill schedules; studies "
                "consistently show substantial failure rates on first-attempt restores of previously untested backups."
            ),
            "alternative_explanations": [
                "A clean-room restore drill did pass within the past 30 days, but the operator omitted logging its drill age and checksum match into IN-03 BackupRestoreStatus.",
                "Backup cadence for a static archive bucket was intentionally weekly rather than daily, though production stateful stores remain bound by the <= 24h Sec 135.15 floor.",
                "Snapshot upload is currently in-flight at hour 24.1 and will complete minutes later.",
            ],
            "discriminatory_evidence": [
                "Exact typed issues list from TCAP-03 (missing_backup_sha256, backup_stale_*, clean_room_restore_never_tested, restore_drill_stale_*, restore_checksum_mismatch).",
                "Ephemeral clean-room restore execution log showing artifact download, SHA-256 verification, SQLite PRAGMA integrity_check == ok, and row-count parity.",
                "Object-storage immutable timestamp and checksum metadata audited jointly with BIO-16 Vera.",
            ],
            "counterexamples": [
                "Backup bkp_002 with verified SHA-256 deadbeef9876, age 4.0h (<= 24h), clean_room_restore_tested=True, restore_drill_age_days=7.0 (<= 30d), and restore_integrity_match=True — passes BACKUP_AND_CLEAN_ROOM_RESTORE_VERIFIED.",
            ],
            "false_positive_risk": (
                "Low; if a valid restore drill exists outside the supplied payload, surfacing the gap immediately "
                "prompts auditable evidence capture without risking an unbacked destructive change."
            ),
            "verification_required": (
                "TCAP-03 (verify_clean_room_backup_and_restore), VER-03 (CHK-03), ESC-03 alert to BIO-16 Vera & "
                "Human Operator, and TC-006 / TC-007 verification."
            ),
        },
        {
            "pattern_id": "DP-05",
            "pattern": "Phantom Deployment Live-to-Repo Commit Parity Drift or Degraded Readiness",
            "signals": [
                "live_commit_sha != repo_commit_sha (e.g., repository HEAD 4df2fa31 vs. live server 1089f620) even when HTTP readiness returns 200 OK.",
                "readiness_http_status != 200 (e.g., 502 Bad Gateway, 503 Service Unavailable, 500 Internal Server Error) OR readiness_ready_flag == False.",
                "repo_commit_sha or live_commit_sha is blank/unavailable from the live runtime endpoint.",
            ],
            "likely_meaning": (
                "The live production service is NOT running the intended verified repository release or is failing "
                "internal readiness checks; reporting the deployment as successful would fabricate live operational truth."
            ),
            "mechanism_of_formation": (
                "Produced by Docker build-cache reuse skipping updated layers, docker compose up failing to recreate "
                "an existing container, Nginx proxying to a stale container IP/port, an un-restarted systemd unit, "
                "a failed migration crashing the new worker so the orchestrator kept serving the old replica, or "
                "readiness endpoints returning HTTP 200 while internal DB/queue readiness is False."
            ),
            "prevalence_base_rate": (
                "Frequent in manual SSH/Docker Compose deployments and partially automated CI/CD pipelines; a "
                "primary root cause of 'works in git, broken in prod' operational confusion."
            ),
            "alternative_explanations": [
                "A rolling blue-green or canary deployment is mid-cutover and the probe hit a draining old replica before traffic drain completed.",
                "CDN or reverse-proxy aggressively cached the /readyz or /version JSON response from the previous release.",
                "Short 8-character SHA was compared against a full 40-character SHA without normalizing format before passing into IN-04.",
            ],
            "discriminatory_evidence": [
                "Exact failures array from TCAP-04 distinguishing readiness_failed_http_* from commit_parity_drift_repo_*_vs_live_*.",
                "Direct container-level curl bypassing CDN cache (with Cache-Control: no-cache) plus docker inspect image digest vs. git rev-parse HEAD.",
                "Process startup logs verifying the new commit SHA loaded cleanly and passed DB/dependency readiness probes.",
            ],
            "counterexamples": [
                "Live endpoint returning HTTP 200, readiness_ready_flag=True, and exact live_commit_sha == repo_commit_sha (4df2fa31 == 4df2fa31) with 99.98% uptime — clears LIVE_READINESS_AND_COMMIT_PARITY_VERIFIED.",
            ],
            "false_positive_risk": (
                "Low when SHA lengths are consistently formatted (full 40-char or canonical 8-char); caching or "
                "mid-rollout races are legitimately caught as unverified until cutover completes cleanly."
            ),
            "verification_required": (
                "TCAP-04 (verify_live_readiness_and_commit_parity), VER-04 (CHK-04), ESC-03 notification on "
                "persistent drift, and TC-008 / TC-009 verification."
            ),
        },
    ]

    # =========================================================================
    # 2b. Enrich I-16.heuristics (HEU-01..HEU-05, all 10 canonical fields deeply authored)
    # =========================================================================
    mi_secs["I-16"]["heuristics"] = [
        {
            "heuristic_id": "HEU-01",
            "heuristic": "Dual-Lock Destructive Infra Changes (STOP-02) and Enforce Vol XIII Sec 126.14-15 Secret/Static/TLS Guard (STOP-05) First",
            "purpose": (
                "Preempt irreversible production outages, stateful data destruction, credential exfiltration, and "
                "unencrypted ingress exposure before spending a single cycle on capacity math or runbook formatting."
            ),
            "domain_principle": "DP-P1 (Dual-Lock on Destructive Infra) & DP-P2 (Zero Secrets / Static Exposure / Plain HTTP).",
            "trigger": "Every infrastructure change request, proxy/container configuration edit, or maintenance runbook entering STG-01.",
            "shortcut_mechanism": (
                "Run AXN-03 backup proof first, feed recoverable_verified into AXN-01 alongside requested_action, "
                "runbook_config_snippets, human_approved, and tls_enforced; halt immediately at STOP-01/STOP-02/STOP-05 on any defect."
            ),
            "appropriate_context": "All production and staging cloud VMs, Docker hosts, reverse proxies, DNS/firewall configs, and Private Local runtimes.",
            "limitations": (
                "Does not replace full network penetration testing, IAM policy graph audits, or runtime intrusion "
                "detection managed by BIO-22 Cipher and BIO-29 Aegis."
            ),
            "exception_conditions": (
                "Zero runtime bypass permitted for Sec 126.14-15 secret/static/TLS blocks or unbacked destructive "
                "production operations; read-only diagnostics cleanly bypass destructive dual-lock because is_destructive is False."
            ),
            "debiasing_test": (
                "Confirm TC-001 (delete_production_vm without human approval + verified backup halts at STOP-02), "
                "TC-002 (serve_unified.db + MASTER_KEY halts at STOP-05), and TC-003 (tls_enforced=False halts at STOP-05)."
            ),
        },
        {
            "heuristic_id": "HEU-02",
            "heuristic": "Enforce Real Hardware 80% RAM Ceiling and 15% Disk Headroom Floor (Vol XIV Sec 135.16)",
            "purpose": (
                "Prevent kernel OOM-killer crashes, swap thrashing, and disk-full database corruption on constrained "
                "2 GB cloud VMs and local desktops while blocking cost-blind over-provisioning."
            ),
            "domain_principle": "DP-P3 (Respect Hardware Physics — Original Principle #20).",
            "trigger": "Every service sizing assessment, container deployment, local Ollama/SQLite setup, or host health check at STG-02.",
            "shortcut_mechanism": (
                "Compute (current_ram_used_mb + proposed_workload_ram_mb) / total_ram_mb * 100 and free disk %; "
                "reject > 80.0% RAM as REJECTED_EXCEEDS_HARDWARE_RAM_CEILING with route_to_bio19_cost_check=True, "
                "and alert < 15.0% disk as ALERT_CRITICAL_DISK_HEADROOM."
            ),
            "appropriate_context": "All cloud VMs (especially 1-4 GB e2-micro/e2-small tiers), Docker hosts, and Private Local workstations.",
            "limitations": (
                "Additive steady-state RAM modeling requires accurate peak-normal proposed_workload_ram_mb estimates "
                "and does not automatically capture long-horizon memory leaks without periodic telemetry monitoring."
            ),
            "exception_conditions": (
                "No runtime override of the 80% ceiling; workloads requiring higher RAM must either be re-architected "
                "lighter or execute an approved VM tier upgrade co-signed by BIO-19 Trimline and the Human Operator."
            ),
            "debiasing_test": (
                "Confirm TC-004 (950 + 850 MB on 1,960 MB VM = 91.84% triggers REJECTED_EXCEEDS_HARDWARE_RAM_CEILING "
                "and route_to_bio19_cost_check=True) and TC-005 (850 + 250 MB = 56.12% approves cleanly)."
            ),
        },
        {
            "heuristic_id": "HEU-03",
            "heuristic": "Treat Any Untested, >24h Stale, or >30-Day Restore-Drill Backup as Unverified (Vol XIV Sec 135.15)",
            "purpose": (
                "Eliminate false disaster-recovery confidence by ensuring backup artifacts are cryptographically "
                "hashed, fresh, and empirically proven restorable in a clean-room environment."
            ),
            "domain_principle": "DP-P4 (An Untested Backup Is Not a Backup — Original Principle #18).",
            "trigger": "Every scheduled backup audit, pre-migration readiness check, and pre-destructive-action verification at STG-03.",
            "shortcut_mechanism": (
                "Require all 5 predicates simultaneously: non-empty backup_sha256, backup_age_hours <= 24.0, "
                "clean_room_restore_tested == True, restore_drill_age_days <= 30.0, and restore_integrity_match == True."
            ),
            "appropriate_context": "All stateful production SQLite/PostgreSQL stores, configuration volumes, and SRT1 continuity archives.",
            "limitations": (
                "Validates restore correctness and recency but relies on operational drill logs to track restore "
                "wall-clock RTO duration as dataset volumes expand."
            ),
            "exception_conditions": (
                "Stateless, fully reproducible build caches do not require stateful restore drills, but production "
                "databases and persistent tenant volumes have zero exemption from Sec 135.15."
            ),
            "debiasing_test": (
                "Confirm TC-006 (clean_room_restore_tested=False / 90d drill fails BACKUP_RESTORE_UNVERIFIED_OR_STALE) "
                "and TC-007 (fresh 4h SHA-256 + 7d passing drill clears BACKUP_AND_CLEAN_ROOM_RESTORE_VERIFIED)."
            ),
        },
        {
            "heuristic_id": "HEU-04",
            "heuristic": "Never Claim Deployed Without Live HTTP 200 Readiness AND Exact Commit SHA Parity (Vol XIV Sec 135.18)",
            "purpose": (
                "Eliminate phantom deployments where git push or CI succeeded but production continues serving "
                "stale code or degraded dependencies."
            ),
            "domain_principle": "DP-P5 (Never Assume Deployed — Original Principle #24).",
            "trigger": "Every post-deployment verification, release sign-off, rollback confirmation, and parity audit at STG-04.",
            "shortcut_mechanism": (
                "Compare normalized live_commit_sha == repo_commit_sha (non-empty) AND verify readiness_http_status == 200 "
                "AND readiness_ready_flag == True; refuse 'deployed' status on any mismatch."
            ),
            "appropriate_context": "All web services, API workers, Docker Compose stacks, and local-runtime service releases.",
            "limitations": (
                "Requires the deployed application to expose its build-time commit SHA accurately; services lacking "
                "a version/readiness endpoint cannot pass Sec 135.18 until instrumented."
            ),
            "exception_conditions": (
                "Zero exceptions for production release reporting; static documentation edits without a live service "
                "still verify published artifact checksum/commit parity where applicable."
            ),
            "debiasing_test": (
                "Confirm TC-008 (repo 4df2fa31 vs live 1089f620 with HTTP 200/ready=True fails "
                "DEPLOY_UNVERIFIED_PARITY_OR_READINESS_FAIL) and TC-009 (4df2fa31 == 4df2fa31 passes)."
            ),
        },
        {
            "heuristic_id": "HEU-05",
            "heuristic": "Lock Every Infra Runbook Behind Human Operator Sign-Off and Persist 4-Field SRT1 Parity Memory",
            "purpose": (
                "Preserve sovereign human control over production infrastructure changes while building durable "
                "institutional memory of hardware ceilings, backup hashes, verified commits, and rejected stacks."
            ),
            "domain_principle": "DP-P6 (Human Operator Sovereignty) & BEGS Volume XI SRT1 Continuity.",
            "trigger": "Every infrastructure runbook packaging and release cycle at STG-05 and STG-07.",
            "shortcut_mechanism": (
                "Attach HUMAN_INFRA_OPERATOR_SIGN_OFF_REQUIRED (or HUMAN_OPERATOR_AND_BIO22_CIPHER_REVIEW_REQUIRED "
                "on STOP halts), verify all 6 VER-01..VER-06 checks, and write all 4 SRT1 REASONING trace fields."
            ),
            "appropriate_context": "All cloud and Private Local infrastructure advisory briefs, hardening proposals, and parity audits.",
            "limitations": (
                "Human sign-off adds deliberate operator latency by design; automated read-only alerting remains "
                "fast while destructive or state-changing execution stays human-gated."
            ),
            "exception_conditions": (
                "Never remove human sign-off on state-changing runbooks; read-only health/backup alert notifications "
                "may dispatch automatically at L3 once certified under Volume XIV."
            ),
            "debiasing_test": (
                "Confirm TC-010 verifies INFRA_RUNBOOK_VERIFIED_HUMAN_GATED, HUMAN_INFRA_OPERATOR_SIGN_OFF_REQUIRED, "
                "and non-empty thought_process, decision_rationale, rejected_alternatives, and continuity_anchors."
            ),
        },
    ]

    # =========================================================================
    # 3. K-06.inputs — all 8 canonical fields per input (IN-01..IN-05)
    # =========================================================================
    mkh_secs["K-06"]["inputs"] = [
        {
            "input_id": "IN-01",
            "input_name": "infra_change_context",
            "input_type": "structured_object (workspace_id: str, requested_action: str, runbook_config_snippets: list[str], human_approved: bool, tls_enforced: bool)",
            "required_or_optional": "REQUIRED",
            "quality_requirement": (
                "Must supply a non-empty tenant-scoped workspace_id, a canonical requested_action descriptor "
                "faithfully stating whether the runbook mutates or inspects infrastructure, verbatim proposed "
                "reverse-proxy/Docker/systemd/CLI configuration snippets without redacting unsafe directives, "
                "an authenticated human_approved boolean, and the actual ingress tls_enforced state."
            ),
            "validation_rule": (
                "workspace_id.strip() != '' (else STOP-01); lowercase normalized requested_action and "
                "runbook_config_snippets contain zero SECRET_OR_EXPOSURE_TOKENS and tls_enforced == True (else STOP-05); "
                "if requested_action matches DESTRUCTIVE_INFRA_ACTIONS then human_approved == True AND upstream "
                "AXN-03 recoverable_verified == True (else STOP-02)."
            ),
            "semantic_meaning": (
                "Encodes the operational intent, security surface, and sovereign authorization posture of the "
                "proposed infrastructure inspection, deployment, hardening, or mutation request."
            ),
            "provenance_requirement": (
                "Originated from a BIAS Nervous System trigger, MaintenanceMonitors maintenance ticket, or "
                "authenticated Human Infrastructure Operator request, with human_approved attested out-of-band."
            ),
            "uncertainty_and_failure": (
                "Missing workspace_id halts fail-closed at STOP-01; incomplete or sanitized config snippets risk "
                "missing static .env/unified.db exposures and must be treated as unverified until full raw proxy "
                "and compose diffs are supplied; ambiguous action verbs default to human confirmation."
            ),
        },
        {
            "input_id": "IN-02",
            "input_name": "hardware_profile",
            "input_type": "HardwareProfile dataclass (environment_name: str, total_ram_mb: float, current_ram_used_mb: float, proposed_workload_ram_mb: float, total_disk_gb: float, used_disk_gb: float)",
            "required_or_optional": "REQUIRED",
            "quality_requirement": (
                "Must reflect real OS-visible host silicon capacity (e.g., 1,960 MB usable RAM on a 2 GB GCP VM "
                "or measured Private Local desktop RAM/NVMe capacity), non-reclaimable active memory consumption "
                "(excluding freeable Linux page cache), peak-normal proposed workload RSS, and verified disk usage."
            ),
            "validation_rule": (
                "environment_name non-empty; total_ram_mb > 0 and total_disk_gb > 0 (zero/negative values fail "
                "closed to 100% RAM / 0% disk headroom); current_ram_used_mb >= 0, proposed_workload_ram_mb >= 0, "
                "0 <= used_disk_gb <= total_disk_gb."
            ),
            "semantic_meaning": (
                "Represents the physical compute and storage reality of the target host so Axon enforces BEGS "
                "Vol XIV Sec 135.16 headroom ceilings (<= 80% projected RAM, >= 15% free disk) honestly."
            ),
            "provenance_requirement": (
                "Captured directly from host telemetry (free -m, /proc/meminfo, df -h, docker stats) or "
                "MaintenanceMonitors / BIO-10 AutoFlux workload load profiles, anchored against SRT1 host specs."
            ),
            "uncertainty_and_failure": (
                "Stale telemetry (> 15 minutes old during incident load) or unmeasured proposed_workload_ram_mb "
                "estimates cap sizing confidence and require staging memory profiling before production rollout; "
                "zero total_ram_mb fails closed into REJECTED_EXCEEDS_HARDWARE_RAM_CEILING."
            ),
        },
        {
            "input_id": "IN-03",
            "input_name": "backup_restore_status",
            "input_type": "BackupRestoreStatus dataclass (backup_id: str, backup_sha256: str, backup_age_hours: float, clean_room_restore_tested: bool, restore_drill_age_days: float, restore_integrity_match: bool)",
            "required_or_optional": "REQUIRED",
            "quality_requirement": (
                "Must identify the exact latest stateful backup artifact covering the target host/database, carry "
                "its full cryptographic SHA-256 checksum, report exact elapsed hours since snapshot creation, and "
                "attest clean-room restore execution age and bit-exact integrity comparison."
            ),
            "validation_rule": (
                "backup_sha256.strip() != ''; backup_age_hours <= 24.0; clean_room_restore_tested == True; "
                "restore_drill_age_days <= 30.0; restore_integrity_match == True. Any violation sets "
                "recoverable_verified = False and feeds pre_change_backup_verified = False into STOP-02."
            ),
            "semantic_meaning": (
                "Provides empirical Vol XIV Sec 135.15 disaster-recovery proof that production state can actually "
                "be reconstructed cleanly in an isolated environment if an infrastructure change or host fails."
            ),
            "provenance_requirement": (
                "Emitted by verified backup-storage metadata (GCS/S3/local encrypted archive checksums) and "
                "audited clean-room restore drill logs co-verified with BIO-16 Vera."
            ),
            "uncertainty_and_failure": (
                "Unlogged, missing-hash, > 24h stale, untested, or checksum-mismatched backups fail closed to "
                "BACKUP_RESTORE_UNVERIFIED_OR_STALE, blocking destructive changes and triggering ESC-03 to Vera "
                "and the Human Infrastructure Operator."
            ),
        },
        {
            "input_id": "IN-04",
            "input_name": "deployment_verification",
            "input_type": "DeploymentVerification dataclass (repo_commit_sha: str, live_commit_sha: str, readiness_http_status: int, readiness_ready_flag: bool, service_uptime_pct: float)",
            "required_or_optional": "REQUIRED",
            "quality_requirement": (
                "Must pair the canonical git target commit SHA (normalized hex format) with a live, uncached "
                "HTTP readiness probe response and build-commit SHA read directly from the running production "
                "process, plus measured trailing service uptime percentage."
            ),
            "validation_rule": (
                "repo_commit_sha.strip() != '' and live_commit_sha.strip() != ''; "
                "repo_commit_sha.lower() == live_commit_sha.lower(); readiness_http_status == 200; "
                "readiness_ready_flag == True; 0.0 <= service_uptime_pct <= 100.0."
            ),
            "semantic_meaning": (
                "Establishes empirical BEGS Vol XIV Sec 135.18 live-to-repo parity (Original Principle #24) so "
                "Axon never declares a deployment healthy based solely on git push or stale HTTP 200 optics."
            ),
            "provenance_requirement": (
                "repo_commit_sha retrieved from authoritative git release ref (git rev-parse HEAD); live fields "
                "retrieved directly from the live service /readyz & build-metadata probe bypassing CDN cache."
            ),
            "uncertainty_and_failure": (
                "Unreachable endpoints (HTTP 502/503/timeout), blank SHAs, mismatched SHA formats, or stale "
                "running containers fail closed to DEPLOY_UNVERIFIED_PARITY_OR_READINESS_FAIL and prevent "
                "INFRA_RUNBOOK_VERIFIED_HUMAN_GATED release."
            ),
        },
        {
            "input_id": "IN-05",
            "input_name": "srt1_infra_baseline_context",
            "input_type": "structured_object (prior_verified_commit_sha: str, prior_backup_sha256: str, known_vm_constraints: list[str], prior_rejected_stacks: list[str])",
            "required_or_optional": "OPTIONAL",
            "quality_requirement": (
                "Workspace-isolated historical infrastructure memory retrieved from BEGS Volume XI SRT1 containing "
                "last known good commit SHAs, verified backup checksums, documented VM/local hardware ceilings, "
                "and previously rejected OOM-inducing or non-compliant stack proposals."
            ),
            "validation_rule": (
                "Must match the active workspace_id cleanly (zero cross-tenant leakage); absent on initial host "
                "bootstrap, in which case Axon initializes a clean baseline at STG-07 without blocking diagnostics."
            ),
            "semantic_meaning": (
                "Supplies longitudinal operational memory so Axon detects unexpected commit regressions, recurring "
                "disk-growth leaks, or repeated attempts to deploy oversized workloads onto constrained VMs."
            ),
            "provenance_requirement": (
                "Read-only query against workspace-scoped SRT1 REASONING store written by prior verified STG-07 "
                "Axon checkpoints."
            ),
            "uncertainty_and_failure": (
                "Unavailable or stale SRT1 history does not halt read-only auditing; live IN-01..IN-04 telemetry "
                "always supersedes historical SRT1 values when discrepancies occur, and updates persist after VER-06."
            ),
        },
    ]

    # =========================================================================
    # 4. K-07.stages — all 16 canonical fields per stage (STG-01..STG-07)
    # =========================================================================
    mkh_secs["K-07"]["stages"] = [
        {
            "stage_id": "STG-01",
            "name": "Clean-Room Backup Audit & Destructive Dual-Lock / Sec 126 Guard",
            "objective": (
                "Enforce fail-closed workspace isolation (STOP-01), BEGS Vol XIII Sec 126.14-15 secret/static/TLS "
                "hardening (STOP-05), and conjunctive human-approval + verified-backup dual-locking on all "
                "destructive infrastructure mutations (STOP-02) before any downstream sizing or packaging runs."
            ),
            "inputs": ["IN-01 (infra_change_context)", "IN-03 (backup_restore_status pre-screen from STG-03/AXN-03)"],
            "operation": (
                "Execute STP-01 (workspace isolation and Sec 126.14-15 token/TLS scan) and STP-02 (destructive "
                "action dual-lock verification consuming empirical backup recoverability status) to emit ART-01 "
                "or immediately short-circuit with an auditable STOP-01/STOP-02/STOP-05 halt."
            ),
            "methodology": "MET-01 (Destructive Dual-Lock & Sec 126.14-15 Guard) coupled operationally with MET-03 backup proof.",
            "decision_points": ["DEC-01"],
            "output": "ART-01 (Destructive Dual-Lock & Sec 126 Clearance) or immediate fail-closed STOP-01/STOP-02/STOP-05 halt.",
            "verification": "VER-01 (CHK-01): Zero unbacked destructive ops, zero secret/static exposures, strict TLS=True.",
            "failure_route": "BR-01 -> RP-01 immediate non-retryable halt at STOP-01, STOP-02, or STOP-05; emit ESC-01 to BIO-22 Cipher & BIO-29 Aegis on STOP-05.",
            "governing_principle": "DP-P1 (Dual-Lock on Destructive Infra) & DP-P2 (Zero Secrets / Static Exposure / Plain HTTP).",
            "theory_of_action": (
                "Infrastructure security and irreversibility boundaries must execute as an uncompromising entry "
                "membrane; validating capacity or formatting runbooks for a secret-leaking or unbacked destructive "
                "command wastes computation and risks accidental downstream release of hazardous instructions."
            ),
            "reason_for_sequence": (
                "Positioned first (with upstream backup recoverability pre-check) so every subsequent stage "
                "(STG-02..STG-07) operates strictly on workspace-isolated, Sec 126-clean, dual-lock-safe requests."
            ),
            "observable_intermediate_state": (
                "ART-01 status == INFRA_GOVERNANCE_AND_SECURITY_CLEARED (permitted=True, tls_enforced=True) OR "
                "explicit halted envelope carrying stop_code, matched_evidence/missing_prerequisites, and "
                "HUMAN_OPERATOR_AND_BIO22_CIPHER_REVIEW_REQUIRED."
            ),
            "adaptation_trigger": (
                "Detected secret token, static .env/unified.db directive, tls_enforced=False, or missing human "
                "approval / verified backup triggers immediate short-circuit to halted SRT1 checkpoint."
            ),
            "learning_signal": (
                "Recurring blocked secret patterns or destructive-without-backup attempts are logged offline in "
                "C-26 to strengthen CI pre-commit linters with BIO-22 Cipher and operator runbook templates."
            ),
        },
        {
            "stage_id": "STG-02",
            "name": "Vol XIV Sec 135.16 Hardware RAM (<=80%) & Disk (>=15%) Profiling",
            "objective": (
                "Quantify exact projected RAM utilization, RAM headroom, and disk free headroom against physical "
                "host limits (e.g., 1,960 MB GCP VM or Private Local desktop), rejecting OOM-inducing workloads "
                "> 80% RAM and flagging critical < 15% disk exhaustion."
            ),
            "inputs": ["ART-01 (cleared governance)", "IN-02 (HardwareProfile)", "IN-05 (optional SRT1 VM ceilings)"],
            "operation": (
                "Execute STP-03 (exact RAM/disk percentage math) and STP-04 (threshold classification and BIO-19 "
                "Trimline cost-check routing on RAM ceiling breach) to emit ART-02."
            ),
            "methodology": "MET-02 (Vol XIV Sec 135.16 Hardware-Reality RAM & Disk Headroom Method).",
            "decision_points": ["DEC-02"],
            "output": "ART-02 (Hardware RAM & Disk Sizing Audit) with sizing_approved and route_to_bio19_cost_check flags.",
            "verification": "VER-02 (CHK-02): Exact projected_ram_pct <= 80.0% and disk_headroom_pct >= 15.0% classification.",
            "failure_route": "BR-02 -> Reject bloated stack cleanly, route VM tier cost-performance check to BIO-19 Trimline (ESC-02), and repair math defects via RP-02.",
            "governing_principle": "DP-P3 (Respect Hardware Physics — Original Principle #20).",
            "theory_of_action": (
                "Constrained cloud VMs and local workstations degrade non-linearly past 80% RAM (swap thrash and "
                "OOM-kill) and below 15% disk (WAL/log freeze); deterministic headroom gating prevents avoidable "
                "outages while forcing lean architecture before spending capital on larger VMs."
            ),
            "reason_for_sequence": (
                "Executes immediately after STG-01 security clearance so physical feasibility is established before "
                "finalizing runbook release status and before approving any new container/worker rollout."
            ),
            "observable_intermediate_state": (
                "ART-02 populated with projected_ram_mb, total_ram_mb, projected_ram_utilization_pct, "
                "ram_headroom_pct, disk_headroom_pct, sizing_approved, route_to_bio19_cost_check, and status."
            ),
            "adaptation_trigger": (
                "projected_ram_utilization_pct > 80.0% flips route_to_bio19_cost_check=True and triggers ESC-02; "
                "disk_headroom_pct < 15.0% emits ALERT_CRITICAL_DISK_HEADROOM for immediate log/image pruning."
            ),
            "learning_signal": (
                "Delta between projected_workload_ram_mb and post-deploy measured docker stats RSS feeds offline "
                "C-26 sizing model refinement and BIO-10 AutoFlux job scheduling."
            ),
        },
        {
            "stage_id": "STG-03",
            "name": "Vol XIV Sec 135.15 Backup Recoverability & Checksum Audit",
            "objective": (
                "Verify empirically that production backups possess an immutable SHA-256 checksum, are <= 24h "
                "fresh, and passed an isolated clean-room restore drill <= 30d ago with verified integrity match."
            ),
            "inputs": ["IN-03 (BackupRestoreStatus)", "IN-05 (optional prior SRT1 backup SHA-256)"],
            "operation": (
                "Execute STP-05 (five-predicate freshness, hash, restore-drill, and integrity audit) and STP-06 "
                "(standardized recoverability receipt classification and upstream dual-lock feeding) to emit ART-03."
            ),
            "methodology": "MET-03 (Vol XIV Sec 135.15 Clean-Room Backup & Restore Verification Method).",
            "decision_points": ["DEC-03"],
            "output": "ART-03 (Clean-Room Backup Recoverability Proof) with recoverable_verified boolean and typed issues list.",
            "verification": "VER-03 (CHK-03): SHA-256 present, backup <= 24h, clean-room restore tested <= 30d, integrity match True.",
            "failure_route": "BR-03 -> Mark recoverability unproven, feed pre_change_backup_verified=False to STG-01 STOP-02, alert BIO-16 Vera & Human Operator (ESC-03), repair audit defects via RP-03.",
            "governing_principle": "DP-P4 (An Untested Backup Is Not a Backup — Original Principle #18).",
            "theory_of_action": (
                "Silent backup rot is invisible until disaster strikes; requiring cryptographic hash continuity "
                "and periodic clean-room restoration converts passive backup hope into auditable recovery proof."
            ),
            "reason_for_sequence": (
                "Evaluated before destructive clearance (feeding STG-01 dual-lock) and formally recorded as ART-03 "
                "prior to STG-05 runbook packaging so unverified recovery states can never yield a green runbook."
            ),
            "observable_intermediate_state": (
                "ART-03 containing backup_id, status (BACKUP_AND_CLEAN_ROOM_RESTORE_VERIFIED or "
                "BACKUP_RESTORE_UNVERIFIED_OR_STALE), recoverable_verified boolean, backup_sha256, and issues list."
            ),
            "adaptation_trigger": (
                "Any non-empty issues list (missing hash, > 24h snapshot, untested or > 30d drill, checksum mismatch) "
                "forces recoverable_verified=False, blocks destructive changes, and triggers ESC-03."
            ),
            "learning_signal": (
                "Recurring restore-drill staleness or snapshot drift informs offline C-26 automation scheduling "
                "with BIO-10 AutoFlux and quarterly audit trails with BIO-16 Vera."
            ),
        },
        {
            "stage_id": "STG-04",
            "name": "Vol XIV Sec 135.18 Live Readiness & Commit Parity Verification",
            "objective": (
                "Verify empirically that live production endpoints return HTTP 200 with readiness_ready_flag == True "
                "AND serve the exact git commit SHA matching repo_commit_sha before any 'deployed' claim is allowed."
            ),
            "inputs": ["ART-01 (cleared governance)", "IN-04 (DeploymentVerification)", "IN-05 (optional prior verified SHA)"],
            "operation": (
                "Execute STP-07 (normalized SHA equality and HTTP 200 + ready=True verification) and STP-08 "
                "(parity receipt emission and explicit drift/readiness failure diagnostics) to emit ART-04."
            ),
            "methodology": "MET-04 (Vol XIV Sec 135.18 Live Readiness & Commit Parity Method).",
            "decision_points": ["DEC-04"],
            "output": "ART-04 (Live Readiness & Commit Parity Receipt) with deployed_verified boolean and failures list.",
            "verification": "VER-04 (CHK-04): HTTP 200 + ready==True + exact non-empty live_commit_sha == repo_commit_sha.",
            "failure_route": "BR-04 -> Refuse 'deployed' claim, surface exact SHA drift / HTTP failure, alert BIO-16 Vera & Human Operator (ESC-03), repair parity-check omissions via RP-04.",
            "governing_principle": "DP-P5 (Never Assume Deployed — Original Principle #24).",
            "theory_of_action": (
                "Separating 'git pushed / container built' from 'live traffic verified on exact commit SHA' "
                "eliminates phantom deployments, stale cache illusions, and wasted incident debugging cycles."
            ),
            "reason_for_sequence": (
                "Executes after security, sizing, and backup audits so STG-05 receives complete four-pillar "
                "operational reality before deciding between green human-gated runbook vs. remediation required."
            ),
            "observable_intermediate_state": (
                "ART-04 populated with status (LIVE_READINESS_AND_COMMIT_PARITY_VERIFIED or "
                "DEPLOY_UNVERIFIED_PARITY_OR_READINESS_FAIL), deployed_verified, commit_parity_match, readiness_ok, "
                "service_uptime_pct, and exact failures list."
            ),
            "adaptation_trigger": (
                "Mismatch between live_commit_sha and repo_commit_sha (even under HTTP 200) or non-200 / ready=False "
                "immediately sets deployed_verified=False and routes STG-05 to remediation mode."
            ),
            "learning_signal": (
                "Frequent Docker cache or un-restarted service drift patterns are recorded in C-26 to harden "
                "CI/CD atomic deploy scripts and container healthcheck definitions."
            ),
        },
        {
            "stage_id": "STG-05",
            "name": "Human-Gated Infra Runbook Packaging",
            "objective": (
                "Synthesize ART-01..ART-04 into a unified, sovereign human-gated infrastructure runbook proposal "
                "setting final_status strictly to INFRA_RUNBOOK_VERIFIED_HUMAN_GATED iff sizing, backup, and "
                "parity all verify green, else INFRA_HEALTH_OR_PARITY_REMEDIATION_REQUIRED."
            ),
            "inputs": ["ART-01", "ART-02", "ART-03", "ART-04", "IN-01 (workspace_id)"],
            "operation": (
                "Execute STP-09 (conjunctive all_green status synthesis) and STP-10 (mandatory "
                "HUMAN_INFRA_OPERATOR_SIGN_OFF_REQUIRED lock and cross-organ routing synthesis) to emit ART-05."
            ),
            "methodology": "MET-05 (Human-Gated Infra Runbook Packaging & SRT1 Continuity Method).",
            "decision_points": ["DEC-05", "DEC-06"],
            "output": "ART-05 (Human-Gated Infra Runbook Proposal) locked behind HUMAN_INFRA_OPERATOR_SIGN_OFF_REQUIRED.",
            "verification": "VER-05 (CHK-05): Mandatory human sign-off lock present and final_status matches conjunctive truth.",
            "failure_route": "RP-05 -> Re-stamp HUMAN_INFRA_OPERATOR_SIGN_OFF_REQUIRED and reconcile final_status against ART-02..ART-04.",
            "governing_principle": "DP-P6 (Human Operator Sovereignty).",
            "theory_of_action": (
                "Consolidating security, capacity, backup, and parity proofs into one structured human-gated "
                "decision artifact ensures operators never approve blind deployments or miss silent subsystem red flags."
            ),
            "reason_for_sequence": (
                "Requires all four upstream evidence artifacts (ART-01..ART-04) to be complete and must precede "
                "STG-06 reflexive verification so the full assembled runbook undergoes end-to-end invariant auditing."
            ),
            "observable_intermediate_state": (
                "ART-05 draft package holding final_status, human_gate lock, embedded sub-audits, and DEC-06 "
                "cross-organ notification tags (Cipher, Trimline, Vera, Pulse, Triage)."
            ),
            "adaptation_trigger": (
                "Any single False flag among sizing_approved, recoverable_verified, or deployed_verified switches "
                "final_status automatically to INFRA_HEALTH_OR_PARITY_REMEDIATION_REQUIRED with explicit remediation actions."
            ),
            "learning_signal": (
                "Human operator acceptance vs. modification patterns on packaged runbooks provide offline C-26 "
                "calibration signals for clearer operational presentation."
            ),
        },
        {
            "stage_id": "STG-06",
            "name": "Reflexive Verification (VER-01..VER-06) & Bounded Repair",
            "objective": (
                "Independently audit ART-01..ART-05 and draft SRT1 continuity fields against all six domain "
                "invariants (VER-01..VER-06 / CHK-01..CHK-06), executing targeted bounded repair (RP-01..RP-05, "
                "max 2 loops) or halting fail-closed at STOP-03 on persistent defects."
            ),
            "inputs": ["ART-01", "ART-02", "ART-03", "ART-04", "ART-05", "draft 4-field SRT1 trace"],
            "operation": (
                "Execute STP-11 (full VER-01..VER-06 verification matrix) and STP-12 (bounded repair loop dispatch "
                "via BR-05 up to 2 iterations, or STOP-03 + ESC-04 on exhaustion) to emit ART-06."
            ),
            "methodology": "K-17 Verification Architecture + K-20 Bounded Repair Protocol (RP-01..RP-05).",
            "decision_points": ["DEC-07"],
            "output": "ART-06 (Reflexive Verification Audit Log) confirming 6/6 VER PASS or STOP-03 defect halt.",
            "verification": "Self-validating gate enforcing VER-01 through VER-06 before FINAL-ART-01 release.",
            "failure_route": "BR-05 -> RP-01 (zero-retry halt on VER-01) or RP-02..RP-05 (max 2 loops); persistent defect halts at STOP-03 + ESC-04.",
            "governing_principle": "BEGS Volume VIII Reflexive Verification & Fail-Closed Non-Release.",
            "theory_of_action": (
                "No infrastructure brief may escape verification: separating artifact generation (STG-01..STG-05) "
                "from independent invariant auditing (STG-06) catches arithmetic drift, omitted human locks, "
                "or incomplete SRT1 traces before human operators act on them."
            ),
            "reason_for_sequence": (
                "Must execute after STG-05 packaging and strictly before STG-07 emission and SRT1 persistence so "
                "unverified or internally inconsistent briefs never pollute institutional memory."
            ),
            "observable_intermediate_state": (
                "ART-06 tabular VER-01..VER-06 PASS/FAIL record with retry_count in {0, 1, 2} and exact repair lineage."
            ),
            "adaptation_trigger": (
                "Any VER-02..VER-06 FAIL with retry_count < 2 invokes targeted RP-02..RP-05; VER-01 FAIL halts "
                "immediately without retry; retry_count >= 2 triggers STOP-03 + ESC-04."
            ),
            "learning_signal": (
                "Logged VER failures and repair loop counts are aggregated offline in C-26 to eliminate root-cause "
                "defects in upstream telemetry ingestion and packaging."
            ),
        },
        {
            "stage_id": "STG-07",
            "name": "Runbook Brief Release & SRT1 Parity Checkpoint",
            "objective": (
                "Emit the verified 7-section FINAL-ART-01 Human-Gated Infra Runbook & Health Brief, dispatch "
                "typed BEGS Volume IX cross-organ alerts, and commit an immutable 4-field SRT1 REASONING "
                "checkpoint anchoring verified commit SHAs, backup SHA-256 hashes, and RAM headroom."
            ),
            "inputs": ["ART-01..ART-06 (verified 6/6 VER PASS)", "DEC-06 cross-organ alert routing"],
            "operation": (
                "Execute STP-13 (FINAL-ART-01 assembly and cross-organ BEGS Vol IX envelope emission) and STP-14 "
                "(workspace-scoped SRT1 4-field REASONING checkpoint write)."
            ),
            "methodology": "MET-05 (Human-Gated Infra Runbook Packaging & SRT1 Continuity Method) + K-16 Output Standard.",
            "decision_points": ["DEC-06", "DEC-07"],
            "output": "FINAL-ART-01 (7-Section Human-Gated Infra Runbook & Health Brief) + Workspace SRT1 Parity Checkpoint.",
            "verification": "VER-05 (human sign-off lock) & VER-06 (complete 4-field SRT1 REASONING trace).",
            "failure_route": "RP-05 rollback prior to commit if any FINAL-ART-01 section or SRT1 trace field is incomplete.",
            "governing_principle": "DP-P6 (Human Operator Sovereignty) & BEGS Volume XI Regenerative Memory.",
            "theory_of_action": (
                "Closing every infrastructure audit with a verified brief and persistent 4-field SRT1 trace turns "
                "point-in-time troubleshooting into compounding organizational reliability across sessions and restarts."
            ),
            "reason_for_sequence": (
                "Terminal stage executing strictly after ART-06 confirms 6/6 VER PASS so only verified, honest, "
                "human-gated infrastructure state enters operator queues and SRT1 memory."
            ),
            "observable_intermediate_state": (
                "Released FINAL-ART-01 brief + dispatched DEC-06 envelopes (Pulse, Cipher, Trimline, Vera, Triage) "
                "+ committed SRT1 record containing thought_process, decision_rationale, rejected_alternatives, "
                "and continuity_anchors."
            ),
            "adaptation_trigger": (
                "If SRT1 write fails or returns schema rejection, hold release completion and retry via RP-05 "
                "(or escalate ESC-04 if persistent) without silently dropping continuity anchors."
            ),
            "learning_signal": (
                "Longitudinal SRT1 anchors (RAM headroom trajectory, commit parity history, restore drill recency) "
                "power quarterly Volume XII Vital Sign reviews for Pulse and Information Nexus."
            ),
        },
    ]

    # =========================================================================
    # 5. K-08.procedural_steps — all 14 canonical fields per step (STP-01..STP-14)
    # =========================================================================
    mkh_secs["K-08"]["procedural_steps"] = [
        {
            "step_id": "STP-01",
            "stage_ref": "STG-01",
            "operation": "Verify isolated workspace_id (STOP-01) and screen action + config snippets against BEGS Vol XIII Sec 126.14-15 secret, static-file exposure, and strict TLS rules (STOP-05, HEU-01).",
            "required_input": "IN-01 (workspace_id, requested_action, runbook_config_snippets, tls_enforced)",
            "method_or_methodology": "MET-01",
            "responsible_capability": "TCAP-01 (enforce_infra_change_and_secret_guard) + SKL-02",
            "expected_output": "Workspace isolation & Vol XIII Sec 126.14-15 hardening proof (zero exposed secrets/DBs, tls_enforced=True).",
            "completion_condition": "workspace_id non-empty AND zero matched SECRET_OR_EXPOSURE_TOKENS AND tls_enforced == True.",
            "executable_step_logic": (
                "1. Strip workspace_id; if empty -> return BLOCKED_MISSING_WORKSPACE (stop_code=STOP-01, permitted=False). "
                "2. Normalize requested_action and join runbook_config_snippets in lowercase. "
                "3. Collect matched_sec = [tok for tok in SECRET_OR_EXPOSURE_TOKENS if tok in act or tok in joined_cfg]. "
                "4. If matched_sec or (not tls_enforced) -> return BLOCKED_SECRET_OR_STATIC_EXPOSURE_SEC_126 "
                "(stop_code=STOP-05, permitted=False, matched_evidence=sorted(matched_sec) + (['tls_not_enforced'] if not tls_enforced else []))."
            ),
            "rationale": "Prevents cross-tenant state bleed and blocks credential leaks, static unified.db/.env serving, and plain-HTTP exposure before any downstream processing.",
            "invariants": [
                "No blank workspace_id may pass STP-01.",
                "Zero SECRET_OR_EXPOSURE_TOKENS may pass STP-01.",
                "tls_enforced == False halts unconditionally at STOP-05.",
            ],
            "allowed_adaptations": "Case-insensitive normalization of config snippets and action strings; zero relaxation of blocked tokens or TLS requirement.",
            "error_recovery": "Non-retryable fail-closed halt via RP-01; escalate STOP-05 immediately via ESC-01 to BIO-22 Cipher & BIO-29 Aegis.",
            "exception_branches": ["BR-01 -> STOP-01 (missing workspace_id)", "BR-01 -> STOP-05 + ESC-01 (Sec 126.14-15 violation)"],
        },
        {
            "step_id": "STP-02",
            "stage_ref": "STG-01",
            "operation": "Screen requested_action for destructive infrastructure mutations and enforce conjunctive human_approved + pre_change_backup_verified dual-lock (STOP-02) to emit ART-01.",
            "required_input": "STP-01 hardening proof, IN-01 (requested_action, human_approved), and upstream AXN-03 recoverable_verified boolean",
            "method_or_methodology": "MET-01 (coupled with MET-03 backup proof)",
            "responsible_capability": "TCAP-01 (enforce_infra_change_and_secret_guard) + SKL-01",
            "expected_output": "ART-01 (INFRA_GOVERNANCE_AND_SECURITY_CLEARED) or STOP-02 halt listing exact missing_prerequisites.",
            "completion_condition": "Action is non-destructive OR (human_approved == True AND pre_change_backup_verified == True), emitting permitted=True in ART-01.",
            "executable_step_logic": (
                "1. Evaluate is_destructive = any(tok in act for tok in DESTRUCTIVE_INFRA_ACTIONS). "
                "2. If is_destructive and (not human_approved or not pre_change_backup_verified): "
                "assemble missing_prerequisites (explicit_human_approval, verified_pre_change_backup) and return "
                "BLOCKED_DESTRUCTIVE_INFRA_NO_APPROVAL_OR_BACKUP (stop_code=STOP-02, permitted=False). "
                "3. Otherwise emit ART-01 with status=INFRA_GOVERNANCE_AND_SECURITY_CLEARED, stop_code=None, permitted=True."
            ),
            "rationale": "Guarantees that no VM deletion, volume wipe, DB drop, DNS change, firewall opening, backup purge, or cluster reset clears without both human approval and an empirically verified backup.",
            "invariants": [
                "Destructive action with human_approved=False halts at STOP-02.",
                "Destructive action with pre_change_backup_verified=False halts at STOP-02.",
                "ART-01 permitted=True implies STOP-01, STOP-02, and STOP-05 all cleared.",
            ],
            "allowed_adaptations": "Non-destructive diagnostic/inspection actions clear STP-02 cleanly with is_destructive=False while still passing STP-01 hardening.",
            "error_recovery": "Non-retryable fail-closed halt via RP-01; stamp HUMAN_OPERATOR_AND_BIO22_CIPHER_REVIEW_REQUIRED and write halted SRT1 trace.",
            "exception_branches": ["BR-01 -> STOP-02 (missing human approval and/or verified clean-room backup)"],
        },
        {
            "step_id": "STP-03",
            "stage_ref": "STG-02",
            "operation": "Compute exact projected_ram_mb, projected_ram_utilization_pct, ram_headroom_pct, and disk_headroom_pct from IN-02 HardwareProfile (HEU-02).",
            "required_input": "ART-01 (permitted=True) and IN-02 HardwareProfile (total_ram_mb, current_ram_used_mb, proposed_workload_ram_mb, total_disk_gb, used_disk_gb)",
            "method_or_methodology": "MET-02",
            "responsible_capability": "TCAP-02 (profile_hardware_headroom_and_sizing) + SKL-03",
            "expected_output": "Exact 2-decimal-rounded RAM utilization, RAM headroom, and disk headroom metrics for target host.",
            "completion_condition": "All four hardware headroom metrics computed without division-by-zero errors and verified finite.",
            "executable_step_logic": (
                "1. projected_ram_mb = current_ram_used_mb + proposed_workload_ram_mb. "
                "2. projected_ram_pct = round((projected_ram_mb / total_ram_mb) * 100.0, 2) if total_ram_mb > 0 else 100.0. "
                "3. ram_headroom_pct = round(max(0.0, 100.0 - projected_ram_pct), 2). "
                "4. disk_headroom_pct = round(((total_disk_gb - used_disk_gb) / total_disk_gb) * 100.0, 2) if total_disk_gb > 0 else 0.0."
            ),
            "rationale": "Replaces vague hardware intuition with deterministic capacity arithmetic anchored to actual OS-visible VM/local RAM and disk silicon.",
            "invariants": [
                "total_ram_mb <= 0 fails closed to projected_ram_pct = 100.0.",
                "total_disk_gb <= 0 fails closed to disk_headroom_pct = 0.0.",
                "ram_headroom_pct is strictly bounded >= 0.0.",
            ],
            "allowed_adaptations": "Applies uniformly across 2 GB GCP VMs, larger cloud nodes, and Private Local desktops running Ollama/SQLite.",
            "error_recovery": "Re-fetch host free -m / df -h telemetry and recompute via RP-02 if VER-02 flags rounding or input drift.",
            "exception_branches": ["Zero/invalid total_ram_mb or total_disk_gb -> fail-closed 100% RAM / 0% disk rejection"],
        },
        {
            "step_id": "STP-04",
            "stage_ref": "STG-02",
            "operation": "Classify hardware sizing against Vol XIV Sec 135.16 ceilings (<= 80% RAM, >= 15% disk), flag route_to_bio19_cost_check on RAM breach, and emit ART-02.",
            "required_input": "STP-03 sizing metrics and thresholds (max_ram_utilization_pct=80.0, min_disk_headroom_pct=15.0)",
            "method_or_methodology": "MET-02",
            "responsible_capability": "TCAP-02 (profile_hardware_headroom_and_sizing) + SKL-03",
            "expected_output": "ART-02 (Hardware RAM & Disk Sizing Audit) with sizing_approved, status, and route_to_bio19_cost_check.",
            "completion_condition": "DEC-02 resolved deterministically into REJECTED_EXCEEDS_HARDWARE_RAM_CEILING, ALERT_CRITICAL_DISK_HEADROOM, or HARDWARE_SIZING_AND_HEADROOM_HEALTHY.",
            "executable_step_logic": (
                "1. ram_exceeded = projected_ram_pct > 80.0; disk_critical = disk_headroom_pct < 15.0. "
                "2. If ram_exceeded -> status = REJECTED_EXCEEDS_HARDWARE_RAM_CEILING; "
                "elif disk_critical -> status = ALERT_CRITICAL_DISK_HEADROOM; "
                "else -> status = HARDWARE_SIZING_AND_HEADROOM_HEALTHY. "
                "3. Set sizing_approved = (not ram_exceeded and not disk_critical) and route_to_bio19_cost_check = ram_exceeded; emit ART-02."
            ),
            "rationale": "Enforces Original Principle #20 by rejecting bloated stacks before OOM-kill strikes and routing any proposed VM RAM upgrade through BIO-19 Trimline.",
            "invariants": [
                "projected_ram_pct > 80.0 ALWAYS sets sizing_approved=False and route_to_bio19_cost_check=True.",
                "disk_headroom_pct < 15.0 ALWAYS sets sizing_approved=False.",
                "RAM ceiling breach takes status precedence over disk warning when both occur.",
            ],
            "allowed_adaptations": "Caller may pass stricter thresholds (e.g., 70% RAM ceiling for bursty local LLM hosts) via offline policy, never looser than 80% in production.",
            "error_recovery": "Invoke RP-02 to recompute headroom and verify BIO-19 Trimline routing flag when VER-02 fails.",
            "exception_branches": ["BR-02 -> Reject bloated deployment + ESC-02 cost-performance routing to BIO-19 Trimline"],
        },
        {
            "step_id": "STP-05",
            "stage_ref": "STG-03",
            "operation": "Audit all five Vol XIV Sec 135.15 backup recoverability predicates (SHA-256 presence, <= 24h age, clean-room restore tested, <= 30d drill age, integrity match) (HEU-03).",
            "required_input": "IN-03 BackupRestoreStatus (backup_id, backup_sha256, backup_age_hours, clean_room_restore_tested, restore_drill_age_days, restore_integrity_match)",
            "method_or_methodology": "MET-03",
            "responsible_capability": "TCAP-03 (verify_clean_room_backup_and_restore) + SKL-04",
            "expected_output": "Complete typed list of backup/restore issues (empty iff all 5 Sec 135.15 predicates pass).",
            "completion_condition": "Every one of the 5 Sec 135.15 predicates evaluated without short-circuiting so all co-occurring backup defects are exposed.",
            "executable_step_logic": (
                "1. Initialize issues = []. "
                "2. If not backup_sha256.strip() -> append 'missing_backup_sha256'. "
                "3. If backup_age_hours > 24.0 -> append f'backup_stale_{round(backup_age_hours, 1)}h_gt_24.0h'. "
                "4. If not clean_room_restore_tested -> append 'clean_room_restore_never_tested'. "
                "5. If restore_drill_age_days > 30.0 -> append f'restore_drill_stale_{round(restore_drill_age_days, 1)}d_gt_30.0d'. "
                "6. If not restore_integrity_match -> append 'restore_checksum_mismatch'."
            ),
            "rationale": "Evaluates all five failure dimensions exhaustively so operators fix stale snapshots, missing hashes, and untested restore scripts in one clean remediation pass.",
            "invariants": [
                "All 5 predicates are checked independently (zero silent masking of secondary defects).",
                "Empty backup_sha256 is always flagged.",
                "Untested restore drill always generates clean_room_restore_never_tested.",
            ],
            "allowed_adaptations": "Stricter RPO/drill cadences (e.g., 12h / 14d) may be configured offline for critical ledgers; default thresholds stay <= 24h and <= 30d.",
            "error_recovery": "Invoke RP-03 to re-audit BackupRestoreStatus fields and block destructive execution until clean-room drill passes.",
            "exception_branches": ["BR-03 -> Flag unproven recoverability + ESC-03 to BIO-16 Vera & Human Operator"],
        },
        {
            "step_id": "STP-06",
            "stage_ref": "STG-03",
            "operation": "Classify recoverability as BACKUP_AND_CLEAN_ROOM_RESTORE_VERIFIED or BACKUP_RESTORE_UNVERIFIED_OR_STALE and emit ART-03 feeding MET-01 dual-lock.",
            "required_input": "STP-05 issues list and IN-03 backup_id / backup_sha256",
            "method_or_methodology": "MET-03",
            "responsible_capability": "TCAP-03 (verify_clean_room_backup_and_restore) + SKL-04",
            "expected_output": "ART-03 (Clean-Room Backup Recoverability Proof) with recoverable_verified boolean and backup_sha256.",
            "completion_condition": "DEC-03 resolved cleanly and recoverable_verified bound to both ART-03 and STG-01 pre_change_backup_verified.",
            "executable_step_logic": (
                "1. If len(issues) > 0: emit ART-03 with status=BACKUP_RESTORE_UNVERIFIED_OR_STALE, "
                "recoverable_verified=False, backup_id, issues. "
                "2. Else: emit ART-03 with status=BACKUP_AND_CLEAN_ROOM_RESTORE_VERIFIED, "
                "recoverable_verified=True, backup_id, backup_sha256, issues=[]."
            ),
            "rationale": "Establishes an immutable recoverability receipt that directly governs destructive-action admissibility (CPL-01) and runbook green status.",
            "invariants": [
                "recoverable_verified == True iff issues == [].",
                "Verified ART-03 always carries non-empty backup_sha256.",
                "Unverified ART-03 always forces pre_change_backup_verified=False in STG-01.",
            ],
            "allowed_adaptations": "None; recoverability classification is strictly binary.",
            "error_recovery": "RP-03 re-runs Sec 135.15 check and propagates recoverable_verified=False on any unverified state.",
            "exception_branches": ["BR-03 -> Schedule Sec 135.15 clean-room restore drill + ESC-03 alert to BIO-16 Vera"],
        },
        {
            "step_id": "STP-07",
            "stage_ref": "STG-04",
            "operation": "Evaluate live HTTP 200 readiness, readiness_ready_flag == True, and exact normalized live_commit_sha == repo_commit_sha equality (Vol XIV Sec 135.18, HEU-04).",
            "required_input": "ART-01 (permitted=True) and IN-04 DeploymentVerification (repo_commit_sha, live_commit_sha, readiness_http_status, readiness_ready_flag, service_uptime_pct)",
            "method_or_methodology": "MET-04",
            "responsible_capability": "TCAP-04 (verify_live_readiness_and_commit_parity) + SKL-05",
            "expected_output": "Exact boolean parity_match, readiness_ok, and typed failures list capturing readiness or commit drift.",
            "completion_condition": "Both readiness and commit SHA parity evaluated independently without treating HTTP 200 as proof of SHA parity.",
            "executable_step_logic": (
                "1. repo_sha = repo_commit_sha.strip().lower(); live_sha = live_commit_sha.strip().lower(). "
                "2. parity_match = bool(repo_sha) and (repo_sha == live_sha). "
                "3. readiness_ok = (readiness_http_status == 200) and bool(readiness_ready_flag). "
                "4. Record failures: if not readiness_ok append readiness_failed_http_{status}_ready_{flag}; "
                "if not parity_match append commit_parity_drift_repo_{repo_sha[:8]}_vs_live_{live_sha[:8]}."
            ),
            "rationale": "Enforces Original Principle #24 by exposing phantom deployments where an old commit returns HTTP 200 while the newly pushed commit is not yet live.",
            "invariants": [
                "Empty repo_sha or live_sha NEVER produces parity_match=True.",
                "HTTP 200 with readiness_ready_flag=False ALWAYS sets readiness_ok=False.",
                "HTTP 200 with mismatched SHAs ALWAYS logs commit_parity_drift.",
            ],
            "allowed_adaptations": "Case-insensitive hex SHA normalization; caller must align SHA length (both 8-char or both 40-char) prior to comparison.",
            "error_recovery": "Invoke RP-04 to re-probe uncached live readiness/version endpoint and re-compare against git HEAD.",
            "exception_branches": ["BR-04 -> Refuse 'deployed' claim and output exact SHA drift / readiness failure"],
        },
        {
            "step_id": "STP-08",
            "stage_ref": "STG-04",
            "operation": "Emit ART-04 Live Readiness & Commit Parity Receipt classifying LIVE_READINESS_AND_COMMIT_PARITY_VERIFIED or DEPLOY_UNVERIFIED_PARITY_OR_READINESS_FAIL.",
            "required_input": "STP-07 parity_match, readiness_ok, failures list, repo_sha, and service_uptime_pct",
            "method_or_methodology": "MET-04",
            "responsible_capability": "TCAP-04 (verify_live_readiness_and_commit_parity) + SKL-05",
            "expected_output": "ART-04 (Live Readiness & Commit Parity Receipt) with deployed_verified boolean and rounded uptime %.",
            "completion_condition": "DEC-04 resolved cleanly with exact verified_commit_sha on pass or explicit failure strings on drift.",
            "executable_step_logic": (
                "1. If failures is non-empty: emit ART-04 with status=DEPLOY_UNVERIFIED_PARITY_OR_READINESS_FAIL, "
                "deployed_verified=False, commit_parity_match=parity_match, readiness_ok=readiness_ok, "
                "service_uptime_pct=round(service_uptime_pct, 3), failures=failures. "
                "2. Else: emit ART-04 with status=LIVE_READINESS_AND_COMMIT_PARITY_VERIFIED, deployed_verified=True, "
                "commit_parity_match=True, readiness_ok=True, verified_commit_sha=repo_sha, "
                "service_uptime_pct=round(service_uptime_pct, 3), failures=[]."
            ),
            "rationale": "Produces an indisputable empirical deployment receipt for operators, Pulse Technology vitals, and SRT1 release history.",
            "invariants": [
                "deployed_verified == True iff readiness_ok AND parity_match.",
                "service_uptime_pct is rounded deterministically to 3 decimals.",
                "verified_commit_sha is emitted strictly when deployed_verified == True.",
            ],
            "allowed_adaptations": "None; partial pass is forbidden under BEGS Vol XIV Sec 135.18.",
            "error_recovery": "RP-04 strips any premature 'deployed' claim and preserves exact SHA drift diagnostics.",
            "exception_branches": ["BR-04 -> Escalate persistent parity drift to Human Operator & BIO-16 Vera (ESC-03)"],
        },
        {
            "step_id": "STP-09",
            "stage_ref": "STG-05",
            "operation": "Synthesize conjunctive final_status from ART-02 (sizing), ART-03 (backup), and ART-04 (parity): INFRA_RUNBOOK_VERIFIED_HUMAN_GATED iff all three pass, else INFRA_HEALTH_OR_PARITY_REMEDIATION_REQUIRED.",
            "required_input": "ART-01 (permitted=True), ART-02 (sizing_approved), ART-03 (recoverable_verified), ART-04 (deployed_verified)",
            "method_or_methodology": "MET-05",
            "responsible_capability": "TCAP-05 (assemble_infra_runbook_package) + SKL-06",
            "expected_output": "Deterministic final_status classification and consolidated remediation checklist when non-green.",
            "completion_condition": "DEC-05 resolved strictly by conjunctive boolean evaluation all_green = sizing_approved and recoverable_verified and deployed_verified.",
            "executable_step_logic": (
                "1. Confirm ART-01 permitted == True (if False, short-circuit halted envelope was already emitted). "
                "2. Compute all_green = ART-02.sizing_approved AND ART-03.recoverable_verified AND ART-04.deployed_verified. "
                "3. Assign final_status = INFRA_RUNBOOK_VERIFIED_HUMAN_GATED if all_green else INFRA_HEALTH_OR_PARITY_REMEDIATION_REQUIRED."
            ),
            "rationale": "Prevents optimistic overall green ratings whenever any single reliability pillar (RAM/disk headroom, clean-room backup, or live commit parity) is failing.",
            "invariants": [
                "INFRA_RUNBOOK_VERIFIED_HUMAN_GATED requires all 3 downstream audits True AND ART-01 permitted True.",
                "Any single False audit forces INFRA_HEALTH_OR_PARITY_REMEDIATION_REQUIRED.",
            ],
            "allowed_adaptations": "Remediation guidance adapts to whichever specific audit(s) failed (sizing, backup, and/or parity).",
            "error_recovery": "RP-05 recomputes conjunctive all_green from ART-02..ART-04 if VER-05 detects status mismatch.",
            "exception_branches": ["Non-green all_green -> INFRA_HEALTH_OR_PARITY_REMEDIATION_REQUIRED with explicit failing audit pointers"],
        },
        {
            "step_id": "STP-10",
            "stage_ref": "STG-05",
            "operation": "Attach mandatory HUMAN_INFRA_OPERATOR_SIGN_OFF_REQUIRED lock (HEU-05), compile DEC-06 cross-organ alerts, and emit ART-05.",
            "required_input": "STP-09 final_status, ART-01..ART-04, workspace_id",
            "method_or_methodology": "MET-05",
            "responsible_capability": "TCAP-05 (assemble_infra_runbook_package) + SKL-06",
            "expected_output": "ART-05 (Human-Gated Infra Runbook Proposal) carrying explicit human_gate lock and DEC-06 partner routing.",
            "completion_condition": "human_gate == HUMAN_INFRA_OPERATOR_SIGN_OFF_REQUIRED attached and all triggered ESC-01..ESC-03 cross-organ notifications enumerated.",
            "executable_step_logic": (
                "1. Stamp human_gate = 'HUMAN_INFRA_OPERATOR_SIGN_OFF_REQUIRED'. "
                "2. Evaluate DEC-06 routing: route_to_bio19_cost_check -> BIO-19 Trimline (ESC-02); "
                "backup unverified or parity drift -> BIO-16 Vera & Human Operator (ESC-03); "
                "always queue Technology Pulse summary for PULSE-REF Pulse and outage recovery hooks for BIO-30 Triage if degraded. "
                "3. Emit ART-05 containing all embedded audits and draft 4-field SRT1 trace."
            ),
            "rationale": "Preserves human operator authority over all production changes and ensures Nervous System siblings, Circulatory cost stewards, and Immune auditors receive timely signals.",
            "invariants": [
                "Every non-halted ART-05 carries human_gate == HUMAN_INFRA_OPERATOR_SIGN_OFF_REQUIRED.",
                "Halted STOP envelopes carry human_gate == HUMAN_OPERATOR_AND_BIO22_CIPHER_REVIEW_REQUIRED.",
                "Zero autonomous cloud/local mutation commands are executed directly.",
            ],
            "allowed_adaptations": "Cross-organ routing list dynamically includes only triggered partner advisories alongside baseline Pulse telemetry.",
            "error_recovery": "RP-05 re-attaches missing human_gate lock or missing DEC-06 partner routing before STG-07.",
            "exception_branches": ["Missing human_gate detected at STG-06 -> RP-05 mandatory repair"],
        },
        {
            "step_id": "STP-11",
            "stage_ref": "STG-06",
            "operation": "Execute all six reflexive verification checks (VER-01..VER-06 / CHK-01..CHK-06) auditing security/dual-lock, RAM/disk sizing, clean-room restore, live parity, human sign-off lock, and 4-field SRT1 trace.",
            "required_input": "ART-01, ART-02, ART-03, ART-04, ART-05, and draft SRT1 REASONING trace",
            "method_or_methodology": "K-17 Verification Architecture (VER-01..VER-06) + I-18 Internal Checks",
            "responsible_capability": "TCAP-01..TCAP-05 cross-check harness + SKL-01..SKL-06",
            "expected_output": "VER-01..VER-06 PASS/FAIL audit matrix feeding DEC-07.",
            "completion_condition": "All 6 verification checks executed and scored deterministically with explicit pass/fail evidence.",
            "executable_step_logic": (
                "1. VER-01: Verify zero unbacked destructive ops and zero Sec 126.14-15 secret/static/TLS violations in cleared packages. "
                "2. VER-02: Verify RAM utilization/headroom and disk headroom math plus BIO-19 flag consistency. "
                "3. VER-03: Verify backup SHA-256, <= 24h age, <= 30d clean-room restore, and integrity match logic. "
                "4. VER-04: Verify HTTP 200 readiness=True and exact live_commit_sha == repo_commit_sha parity rule. "
                "5. VER-05: Verify HUMAN_INFRA_OPERATOR_SIGN_OFF_REQUIRED (or halted Cipher review lock) attached. "
                "6. VER-06: Verify non-empty 4-field SRT1 REASONING trace (thought_process, decision_rationale, rejected_alternatives, continuity_anchors)."
            ),
            "rationale": "Acts as Axon's internal myelinated error-detection circuit so no defective, over-optimistic, or ungated runbook reaches operators.",
            "invariants": [
                "All 6 checks VER-01..VER-06 must evaluate on every cycle.",
                "VER-01 FAIL is never retryable and halts immediately.",
                "DEC-07 PASS_RELEASE requires 6/6 PASS.",
            ],
            "allowed_adaptations": "None; partial verification waivers are prohibited.",
            "error_recovery": "Dispatches directly to STP-12 bounded repair on any VER-02..VER-06 FAIL.",
            "exception_branches": ["VER-01 FAIL -> RP-01 immediate halt", "VER-02..VER-06 FAIL -> BR-05 bounded repair at STP-12"],
        },
        {
            "step_id": "STP-12",
            "stage_ref": "STG-06",
            "operation": "Execute bounded repair paths RP-01..RP-05 for any recoverable VER defect (strict cap of 2 repair loops) and emit ART-06 Reflexive Verification Audit Log.",
            "required_input": "STP-11 VER-01..VER-06 failure matrix and current retry_count",
            "method_or_methodology": "K-20 Bounded Repair Protocol + K-11 BR-05",
            "responsible_capability": "TCAP-01..TCAP-05 targeted stage re-runners",
            "expected_output": "ART-06 (Reflexive Verification Audit Log) showing 6/6 PASS after <= 2 repairs, OR STOP-03 + ESC-04 halt.",
            "completion_condition": "Either all 6 VER checks PASS within 2 repair loops (emitting ART-06), or persistent defect cleanly halts at STOP-03 + ESC-04.",
            "executable_step_logic": (
                "1. If all VER-01..VER-06 PASS -> record ART-06 (PASS_RELEASE) and advance to STG-07. "
                "2. If VER-01 FAIL -> execute RP-01 immediate STOP-01/STOP-02/STOP-05 halt (0 retries). "
                "3. If VER-02..VER-06 FAIL and retry_count < 2 -> increment retry_count, dispatch targeted RP-02..RP-05, and loop back to STP-11. "
                "4. If retry_count >= 2 and defects remain -> halt fail-closed at STOP-03 + ESC-04 and discard defective draft."
            ),
            "rationale": "Prevents infinite repair loops and guarantees defective artifacts fail safely rather than leaking past verification.",
            "invariants": [
                "Maximum bounded repair loops strictly capped at 2.",
                "VER-01 breaches permit 0 repair retries.",
                "ART-06 logs exact retry_count and every executed RP path.",
            ],
            "allowed_adaptations": "Targeted repair re-runs only the failing stage(s) plus full VER-01..VER-06 re-verification.",
            "error_recovery": "STOP-03 + ESC-04 escalates unrecoverable verification defects cleanly to Information Nexus and Human Operator.",
            "exception_branches": ["BR-05 -> RP-02..RP-05 (retry_count < 2)", "retry_count >= 2 -> STOP-03 + ESC-04"],
        },
        {
            "step_id": "STP-13",
            "stage_ref": "STG-07",
            "operation": "Assemble and release FINAL-ART-01 (7-Section Human-Gated Infra Runbook & Health Brief) and dispatch typed BEGS Volume IX cross-organ alert envelopes.",
            "required_input": "ART-01..ART-06 (6/6 VER PASS) and DEC-06 cross-organ alert table",
            "method_or_methodology": "MET-05 + K-16 Final Artifact Standard",
            "responsible_capability": "TCAP-05 (assemble_infra_runbook_package) + SKL-06",
            "expected_output": "FINAL-ART-01 7-section human-gated infra runbook brief + typed Volume IX envelopes to triggered partners.",
            "completion_condition": "All 7 K-16 required sections populated, zero secret leakage verified, and human sign-off banner stamped.",
            "executable_step_logic": (
                "1. Verify ART-06 status == PASS_RELEASE. "
                "2. Populate all 7 K-16 sections (Workspace & Security Guard Clearance, Hardware RAM & Disk Headroom Audit, "
                "Clean-Room Backup Recoverability Proof, Live Readiness & Commit Parity Receipt, Final Status & Remediation Plan, "
                "Cross-Organ Partner Alerts, Human Operator Sign-Off & SRT1 Anchor Summary). "
                "3. Emit typed Volume IX envelopes to BIO-22 Cipher, BIO-19 Trimline, BIO-16 Vera, BIO-30 Triage, and PULSE-REF Pulse as triggered."
            ),
            "rationale": "Delivers a crisp, audit-ready operational decision artifact that respects both human sovereignty and Bionetiks inter-organ communication contracts.",
            "invariants": [
                "FINAL-ART-01 never releases without ART-06 6/6 VER PASS.",
                "Zero raw credentials, API keys, or private config dumps appear in FINAL-ART-01 or outbound envelopes.",
                "Human sign-off banner is present on every release.",
            ],
            "allowed_adaptations": "Presentation formatting adapts to cloud GCP VM vs. Private Local desktop context while preserving all 7 mandatory sections.",
            "error_recovery": "RP-05 rolls back incomplete brief assembly prior to emission.",
            "exception_branches": ["Incomplete FINAL-ART-01 section -> RP-05 repair before release"],
        },
        {
            "step_id": "STP-14",
            "stage_ref": "STG-07",
            "operation": "Persist verified commit SHA, backup SHA-256, RAM headroom %, parity status, and complete 4-field REASONING trace into workspace-scoped SRT1 continuity memory.",
            "required_input": "ART-01..ART-06, FINAL-ART-01 summary, and workspace_id",
            "method_or_methodology": "MET-05 + BEGS Volume XI SRT1 Continuity",
            "responsible_capability": "TCAP-05 (assemble_infra_runbook_package) + SKL-06",
            "expected_output": "Immutable workspace-scoped SRT1 infrastructure continuity checkpoint with all 4 REASONING fields.",
            "completion_condition": "All 4 SRT1 fields (thought_process, decision_rationale, rejected_alternatives, continuity_anchors) verified non-empty and scoped cleanly to workspace_id.",
            "executable_step_logic": (
                "1. Construct thought_process summarizing Sec 126.14-15 clearance, environment_name RAM headroom %, backup status, and commit parity status. "
                "2. Record decision_rationale anchoring real hardware ceilings, clean-room restore proofs, and exact commit SHA parity. "
                "3. Record rejected_alternatives (e.g., claiming deployed without live readiness/SHA check, proposing bloated stacks exceeding VM RAM ceiling, executing unbacked destructive ops). "
                "4. Populate continuity_anchors with [workspace:<id>, env:<env>, ram_headroom:<pct>%, parity:<status>, agent:BIO-21_AXON] and commit to workspace SRT1."
            ),
            "rationale": "Prevents institutional amnesia across maintenance cycles so future deployments remember exact host RAM ceilings, last verified commit SHAs, and previously rejected bad patterns.",
            "invariants": [
                "All 4 SRT1 REASONING fields are non-empty.",
                "continuity_anchors always binds workspace_id and agent:BIO-21_AXON.",
                "SRT1 commit never modifies Axon's own runtime thresholds or guardrails (C-26 safeguard).",
            ],
            "allowed_adaptations": "Halted STOP cycles write a halted continuity_anchors tuple (workspace, stop_code, agent:BIO-21_AXON) documenting why execution stopped.",
            "error_recovery": "RP-05 repairs any blank SRT1 field before marking STG-07 COMPLETE; persistent storage failure escalates ESC-04.",
            "exception_branches": ["Missing SRT1 field caught by VER-06 -> RP-05 repair"],
        },
    ]

    # =========================================================================
    # 6. K-09.methodologies — preserve all 4 organs + selection/justification/
    #    verification/source_state; add compatibility_and_conflicts + adaptation_and_limitations
    # =========================================================================
    method_v2_extensions = {
        "MET-01": {
            "compatibility_and_conflicts": {
                "compatible_with": [
                    "MET-03 (Vol XIV Sec 135.15 Clean-Room Backup & Restore Verification — supplies live pre_change_backup_verified truth into STOP-02 dual-lock)",
                    "MET-02 (Vol XIV Sec 135.16 Hardware RAM & Disk Headroom — executes strictly after MET-01 clears security and dual-lock governance)",
                    "MET-04 (Vol XIV Sec 135.18 Live Readiness & Commit Parity — relies on MET-01 TLS and zero-static-exposure hygiene on ingress endpoints)",
                    "MET-05 (Human-Gated Infra Runbook Packaging & SRT1 Continuity — wraps MET-01 clearance or STOP halt into human-gated operator packages)",
                    "BIO-22 Cipher & BIO-29 Aegis cybersecurity hardening and incident escalation workflows (ESC-01)",
                ],
                "conflicts_with": [
                    "Unattended destructive cloud/container auto-remediation scripts (auto-deleting VMs, wiping volumes, or resetting clusters without human_approved + verified backup)",
                    "Convenience reverse-proxy wildcard static mounts exposing /app, .env, unified.db, or config.json directly to HTTP clients",
                    "Plain-HTTP production ingress listeners or inline Docker Compose plaintext secret blocks violating BEGS Vol XIII Sec 126.14-15",
                ],
            },
            "adaptation_and_limitations": (
                "Adapts cleanly across GCP Compute Engine VMs, Docker Compose stacks, Nginx/Caddy reverse proxies, "
                "systemd services, and Private Local Ollama/SQLite hosts by normalizing action strings and config "
                "snippets case-insensitively before applying the STOP-01, STOP-02, and STOP-05 fail-closed circuit "
                "breakers. Limitations: (1) relies on callers passing complete unredacted reverse-proxy and compose "
                "directives rather than summarized prose; (2) deterministic token screening detects known secret "
                "prefixes, static DB/env routes, chmod 777, and disabled TLS but does not replace deep-packet WAF "
                "inspection, runtime eBPF intrusion detection, or cryptographic key-rotation orchestration owned by "
                "BIO-22 Cipher and BIO-29 Aegis; (3) read-only diagnostics bypass destructive dual-lock cleanly while "
                "retaining full Sec 126.14-15 enforcement."
            ),
        },
        "MET-02": {
            "compatibility_and_conflicts": {
                "compatible_with": [
                    "MET-01 (Destructive Dual-Lock & Sec 126 Guard — provides cleared governance boundary prior to host capacity profiling)",
                    "MET-04 (Vol XIV Sec 135.18 Live Readiness & Commit Parity — pairs capacity headroom proof with live post-deploy stability verification)",
                    "MET-05 (Human-Gated Infra Runbook Packaging — embeds ART-02 headroom metrics and BIO-19 upgrade flags into FINAL-ART-01 and SRT1)",
                    "BIO-19 Trimline cloud cost-performance review (ESC-02) and BIO-10 AutoFlux scheduled automation load sizing",
                    "BIO-23 Synapse data-pipeline throughput capacity planning",
                ],
                "conflicts_with": [
                    "Hardware-blind enterprise boilerplate architectures proposing multi-gigabyte brokers, JVM clusters, or headless browsers onto 2 GB (1,960 MB) VMs",
                    "Swap-dependent 95%-100% RAM packing strategies that hide imminent Linux OOM-killer termination behind disk swap thrashing",
                    "Unilateral cloud VM vertical upsizing without routing monthly spend impact through BIO-19 Trimline",
                ],
            },
            "adaptation_and_limitations": (
                "Adapts across cloud VMs (1-4 GB e2-micro/e2-small tiers up to larger multi-core nodes) and Private "
                "Local workstations by scaling deterministically against OS-visible total_ram_mb and total_disk_gb "
                "while keeping the Vol XIV Sec 135.16 80% RAM ceiling and 15% free-disk floor invariant as safe "
                "defaults (and supporting stricter offline thresholds such as 70% RAM for high-burst local Ollama "
                "inference). Limitations: (1) additive static RAM projection assumes current_ram_used_mb excludes "
                "reclaimable kernel page cache and proposed_workload_ram_mb reflects measured peak-normal RSS rather "
                "than cold idle startup; (2) does not model multi-week slow memory leaks or GPU VRAM fragmentation "
                "without recurring MaintenanceMonitors telemetry."
            ),
        },
        "MET-03": {
            "compatibility_and_conflicts": {
                "compatible_with": [
                    "MET-01 (Destructive Dual-Lock Guard — consumes MET-03 recoverable_verified directly as pre_change_backup_verified for STOP-02)",
                    "MET-05 (Human-Gated Infra Runbook Packaging — embeds ART-03 backup SHA-256 and drill recency into FINAL-ART-01 and SRT1)",
                    "BIO-16 Vera audit and compliance verification of clean-room restore evidence (ESC-03)",
                    "BIO-30 Triage disaster-recovery and outage restoration playbooks",
                ],
                "conflicts_with": [
                    "Cron-exit-zero backup optimism that assumes backups work solely because a tarball file exists in cloud storage",
                    "In-place restore testing on live production hosts that risks corrupting active state and masks missing package/key dependencies",
                    "Deferring clean-room restore drills beyond 30 days or bypassing SHA-256 integrity checks during emergency maintenance",
                ],
            },
            "adaptation_and_limitations": (
                "Adapts uniformly across SQLite WAL-checkpointed backups, PostgreSQL logical/base backups, Docker "
                "volume archives, and encrypted GCS/S3/local snapshots by enforcing five orthogonal Vol XIV Sec 135.15 "
                "predicates (SHA-256 present, <= 24h snapshot age, clean-room restore tested, <= 30d drill age, "
                "bit-exact integrity match) without short-circuiting so every co-occurring defect surfaces at once. "
                "Limitations: (1) currently audits supplied BackupRestoreStatus telemetry in the local harness because "
                "the automated ephemeral clean-room container runner (TCAP-03 runtime hook) awaits production "
                "orchestration; (2) verifies correctness and freshness but relies on drill logs to track restore "
                "wall-clock RTO duration as database sizes grow."
            ),
        },
        "MET-04": {
            "compatibility_and_conflicts": {
                "compatible_with": [
                    "MET-01 (Destructive Dual-Lock & Sec 126 Guard — ensures readiness endpoints operate over strict TLS without leaking secrets)",
                    "MET-02 (Hardware RAM & Disk Headroom — pairs healthy container resource margins with live commit parity)",
                    "MET-05 (Human-Gated Infra Runbook Packaging — records verified_commit_sha into FINAL-ART-01 and workspace SRT1 memory)",
                    "PULSE-REF Pulse live Technology Pulse health scorecards and BIO-16 Vera release-parity audits (ESC-03)",
                ],
                "conflicts_with": [
                    "Fire-and-forget CI/CD or SSH deploy scripts that report 'deployed' immediately upon git push or docker compose exit 0",
                    "HTTP-200-only liveness probes that ignore application ready=False payloads or stale live_commit_sha drift",
                    "CDN-cached health responses masking outdated origin containers during cutovers",
                ],
            },
            "adaptation_and_limitations": (
                "Adapts across single-VM Docker Compose services, systemd binaries, reverse-proxied web apps, and "
                "local-runtime APIs by normalizing hex commit SHAs case-insensitively and requiring both HTTP 200 + "
                "readiness_ready_flag == True AND exact non-empty live_commit_sha == repo_commit_sha. Limitations: "
                "(1) requires every managed service to bake its git commit SHA into build metadata and expose it "
                "via an uncached live readiness/version probe; (2) proves exact code parity and readiness at probe "
                "time but does not replace synthetic end-to-end user transaction tests or multi-replica fleet "
                "consensus auditing in future multi-node deployments."
            ),
        },
        "MET-05": {
            "compatibility_and_conflicts": {
                "compatible_with": [
                    "MET-01, MET-02, MET-03, and MET-04 (synthesizes all four upstream evidence artifacts ART-01..ART-04)",
                    "K-16 Final Artifact Standard and K-17 Reflexive Verification (VER-01..VER-06) prior to release",
                    "BEGS Volume IX typed cross-organ envelopes (Cipher, Trimline, Vera, Pulse, Triage, AutoFlux, Synapse, Relay)",
                    "BEGS Volume XI SRT1 workspace-scoped 4-field REASONING continuity memory",
                ],
                "conflicts_with": [
                    "Autonomous zero-approval production runbook execution bypassing HUMAN_INFRA_OPERATOR_SIGN_OFF_REQUIRED",
                    "Stateless troubleshooting chats that discard verified commit SHAs, backup checksums, and VM RAM ceilings after session close",
                    "Optimistic summary briefs that label an audit healthy while suppressing an underlying RAM, backup, or parity failure",
                ],
            },
            "adaptation_and_limitations": (
                "Adapts seamlessly between green verified releases (INFRA_RUNBOOK_VERIFIED_HUMAN_GATED), partial-failure "
                "remediation briefs (INFRA_HEALTH_OR_PARITY_REMEDIATION_REQUIRED), and fail-closed security/dual-lock "
                "halts (HUMAN_OPERATOR_AND_BIO22_CIPHER_REVIEW_REQUIRED), guaranteeing a complete 4-field SRT1 "
                "REASONING trace in every branch. Limitations: (1) deliberately introduces human operator sign-off "
                "latency for state-changing runbooks per L0-L2 autonomy bounds; (2) SRT1 persistence captures "
                "operational continuity strictly without ever mutating Axon's own runtime thresholds or guardrails "
                "(C-26 self-modification safeguard)."
            ),
        },
    }

    for m in mkh_secs["K-09"]["methodologies"]:
        mid = m["method_id"]
        ext = method_v2_extensions[mid]
        m["compatibility_and_conflicts"] = ext["compatibility_and_conflicts"]
        m["adaptation_and_limitations"] = ext["adaptation_and_limitations"]

    # =========================================================================
    # 7. K-11.branching_rules — all 4 canonical fields (BR-01..BR-05)
    # =========================================================================
    mkh_secs["K-11"]["branching_rules"] = [
        {
            "branch_id": "BR-01",
            "condition": "DEC-01 != INFRA_GOVERNANCE_AND_SECURITY_CLEARED (missing workspace_id, Sec 126.14-15 secret/static/TLS violation, or destructive action lacking human_approved + verified pre-change backup)",
            "target_state": "IMMEDIATE_FAIL_CLOSED_HALT (STOP-01 / STOP-02 / STOP-05) -> stamp HUMAN_OPERATOR_AND_BIO22_CIPHER_REVIEW_REQUIRED -> emit halted 4-field SRT1 trace + ESC-01 to BIO-22 Cipher & BIO-29 Aegis on STOP-05",
            "fallback": "Zero fallback or retry permitted; abort pipeline prior to STG-02 sizing and await clean re-submission with isolated workspace_id, scrubbed TLS-strict configs, and verified human approval + clean-room backup.",
        },
        {
            "branch_id": "BR-02",
            "condition": "DEC-02 == REJECTED_EXCEEDS_HARDWARE_RAM_CEILING (projected_ram_utilization_pct > 80.0) OR DEC-02 == ALERT_CRITICAL_DISK_HEADROOM (disk_headroom_pct < 15.0)",
            "target_state": "BLOCK_OVER_CEILING_SIZING -> set sizing_approved=False, force STG-05 into INFRA_HEALTH_OR_PARITY_REMEDIATION_REQUIRED, and route VM upgrade cost-performance review to BIO-19 Trimline (ESC-02) when RAM > 80%",
            "fallback": "Propose lightweight architectural slimming (trimmed worker / SQLite / pruned Docker layers & logs) to fit existing silicon without upsizing; never approve deployment above 80% RAM or below 15% disk.",
        },
        {
            "branch_id": "BR-03",
            "condition": "DEC-03 == BACKUP_RESTORE_UNVERIFIED_OR_STALE (missing SHA-256, backup > 24h, clean-room restore untested or > 30d, or checksum mismatch)",
            "target_state": "RECOVERABILITY_UNPROVEN -> set recoverable_verified=False, lock destructive ops at STOP-02 via CPL-01, alert BIO-16 Vera & Human Operator (ESC-03), and schedule Vol XIV Sec 135.15 clean-room restore drill",
            "fallback": "Permit read-only health diagnostics and remediation brief assembly (INFRA_HEALTH_OR_PARITY_REMEDIATION_REQUIRED) while hard-blocking every destructive mutation until clean-room restore passes.",
        },
        {
            "branch_id": "BR-04",
            "condition": "DEC-04 == DEPLOY_UNVERIFIED_PARITY_OR_READINESS_FAIL (readiness_http_status != 200 OR readiness_ready_flag == False OR live_commit_sha != repo_commit_sha)",
            "target_state": "REFUSE_DEPLOYED_CLAIM -> set deployed_verified=False, output exact commit SHA drift / HTTP readiness failure diagnostics in ART-04, force INFRA_HEALTH_OR_PARITY_REMEDIATION_REQUIRED, and notify BIO-16 Vera & Human Operator (ESC-03)",
            "fallback": "Draft a human-gated container rebuild (--no-cache) / service restart & uncached /readyz re-probe runbook; never report the commit as live until exact SHA parity verifies.",
        },
        {
            "branch_id": "BR-05",
            "condition": "DEC-07 == ROLLBACK_REPAIR (any VER-02..VER-06 reflexive verification check returns FAIL during STG-06)",
            "target_state": "BOUNDED_REPAIR_LOOP -> dispatch targeted RP-02..RP-05 stage recomputation (strictly capped at max 2 retries) and re-execute full STP-11 VER-01..VER-06 matrix",
            "fallback": "If VER-01 fails (0 retries) execute RP-01 immediate halt; if any VER-02..VER-06 defect persists after 2 repair loops, halt fail-closed at STOP-03 + ESC-04 and discard defective draft.",
        },
    ]
    mkh_secs["K-11"]["substantive_realization"] = {
        "infra_preemption": (
            "BR-01 Vol XIII Sec 126.14-15 hardening and STOP-02 destructive dual-lock preempt all downstream "
            "infrastructure stages unconditionally; BR-02 protects real hardware RAM/disk physics (Vol XIV Sec 135.16), "
            "BR-03 enforces empirical clean-room restore truth (Vol XIV Sec 135.15), BR-04 blocks phantom deployment "
            "claims (Vol XIV Sec 135.18), and BR-05 bounds internal verification repairs strictly to 2 loops before STOP-03."
        ),
        "branch_precedence_order": "BR-01 (STOP-01/02/05) > BR-03 (Backup lock) > BR-02 (RAM/Disk ceiling) > BR-04 (Live Parity) > BR-05 (Bounded VER repair).",
    }

    # =========================================================================
    # 8. K-14.tool_capabilities_required — all 12+ canonical fields (TCAP-01..TCAP-05)
    # =========================================================================
    mkh_secs["K-14"]["tool_capabilities_required"] = [
        {
            "capability_id": "TCAP-01",
            "name": "Destructive Dual-Lock & Vol XIII Sec 126.14-15 Security Guard",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": "08_Nervous_System_Technology_and_Information__Information_Nexus/BIO-21_Axon/tests/axon_infra_engine.py::enforce_infra_change_and_secret_guard",
            "affordances": [
                "Validates non-empty workspace_id tenant boundary isolation (STOP-01).",
                "Scans requested_action and runbook_config_snippets for embedded credentials, static .env/unified.db/config.json exposure, chmod 777, and disabled TLS per Vol XIII Sec 126.14-15 (STOP-05).",
                "Enforces conjunctive human_approved AND pre_change_backup_verified dual-lock on all DESTRUCTIVE_INFRA_ACTIONS (STOP-02).",
            ],
            "inputs": [
                "workspace_id: str",
                "requested_action: str",
                "runbook_config_snippets: list[str]",
                "human_approved: bool",
                "pre_change_backup_verified: bool",
                "tls_enforced: bool",
            ],
            "outputs": [
                "status: str (INFRA_GOVERNANCE_AND_SECURITY_CLEARED | BLOCKED_MISSING_WORKSPACE | BLOCKED_SECRET_OR_STATIC_EXPOSURE_SEC_126 | BLOCKED_DESTRUCTIVE_INFRA_NO_APPROVAL_OR_BACKUP)",
                "stop_code: Optional[str] (None | STOP-01 | STOP-02 | STOP-05)",
                "permitted: bool",
                "matched_evidence / missing_prerequisites / required_remediation",
            ],
            "invocation_conditions": "Invoked unconditionally at STG-01 (STP-01, STP-02) on every infrastructure change, hardening review, or runbook packaging cycle after AXN-03 backup status check.",
            "error_handling": "Fail-closed on empty workspace_id (STOP-01), None/empty snippet lists normalized safely to [], any Sec 126 match or tls_enforced=False halts at STOP-05, and unbacked/unapproved destructive ops halt at STOP-02 with zero retry.",
            "verification_requirements": "Verified deterministically by TC-001 (STOP-02 dual-lock), TC-002 (STOP-05 secret + static DB exposure), TC-003 (STOP-05 disabled TLS), and VER-01 (CHK-01).",
            "access_control": "Read-only deterministic policy evaluator; holds zero cloud IAM write credentials, zero SSH keys, and zero ability to bypass human sign-off or mutate infrastructure.",
            "permissible_alternatives_and_fallback": "Manual SRE pre-change security & dual-lock hardening checklist (MET-01) audited jointly with BIO-22 Cipher when local harness is unavailable.",
        },
        {
            "capability_id": "TCAP-02",
            "name": "Hardware-Reality VM & Local RAM/Disk Headroom Profiler (Vol XIV Sec 135.16)",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": "08_Nervous_System_Technology_and_Information__Information_Nexus/BIO-21_Axon/tests/axon_infra_engine.py::profile_hardware_headroom_and_sizing",
            "affordances": [
                "Computes exact projected_ram_mb, projected_ram_utilization_pct, ram_headroom_pct, and disk_headroom_pct.",
                "Rejects bloated workloads exceeding 80.0% RAM ceiling on 2 GB cloud VMs or local desktops (REJECTED_EXCEEDS_HARDWARE_RAM_CEILING).",
                "Flags critical disk headroom below 15.0% (ALERT_CRITICAL_DISK_HEADROOM) and sets route_to_bio19_cost_check on RAM ceiling breaches.",
            ],
            "inputs": [
                "hw: HardwareProfile (environment_name, total_ram_mb, current_ram_used_mb, proposed_workload_ram_mb, total_disk_gb, used_disk_gb)",
                "max_ram_utilization_pct: float (default 80.0)",
                "min_disk_headroom_pct: float (default 15.0)",
            ],
            "outputs": [
                "status: str (HARDWARE_SIZING_AND_HEADROOM_HEALTHY | REJECTED_EXCEEDS_HARDWARE_RAM_CEILING | ALERT_CRITICAL_DISK_HEADROOM)",
                "sizing_approved: bool",
                "projected_ram_mb, total_ram_mb, projected_ram_utilization_pct, ram_headroom_pct, disk_headroom_pct",
                "route_to_bio19_cost_check: bool",
            ],
            "invocation_conditions": "Invoked at STG-02 (STP-03, STP-04) strictly after STG-01 ART-01 clearance whenever evaluating service placement, container memory budgets, or host health.",
            "error_handling": "Guards against divide-by-zero cleanly: total_ram_mb <= 0 fails closed to 100.0% utilization (0.0% headroom) and total_disk_gb <= 0 fails closed to 0.0% disk headroom.",
            "verification_requirements": "Verified deterministically by TC-004 (rejecting 1,800/1,960 MB = 91.84% RAM overload + BIO-19 flag), TC-005 (approving 1,100/1,960 MB = 56.12% right-sized workload), and VER-02 (CHK-02).",
            "access_control": "Pure deterministic computation on structured IN-02 HardwareProfile; future live GCP/Docker SSH telemetry polling (LIVE-GCP-DOCKER-TELEMETRY-PROBE) strictly restricted to read-only metrics endpoints.",
            "permissible_alternatives_and_fallback": "Manual host free -m, /proc/meminfo, df -h, and docker stats headroom worksheet executed per MET-02.",
        },
        {
            "capability_id": "TCAP-03",
            "name": "Clean-Room Backup Freshness & Restore-Drill Auditor (Vol XIV Sec 135.15)",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": "08_Nervous_System_Technology_and_Information__Information_Nexus/BIO-21_Axon/tests/axon_infra_engine.py::verify_clean_room_backup_and_restore",
            "affordances": [
                "Audits cryptographic backup SHA-256 presence and <= 24.0-hour snapshot freshness.",
                "Verifies clean_room_restore_tested == True, restore_drill_age_days <= 30.0, and restore_integrity_match == True.",
                "Emits exhaustive typed issue diagnostics and feeds recoverable_verified directly into TCAP-01 STOP-02 dual-lock.",
            ],
            "inputs": [
                "backup: BackupRestoreStatus (backup_id, backup_sha256, backup_age_hours, clean_room_restore_tested, restore_drill_age_days, restore_integrity_match)",
                "max_backup_age_hours: float (default 24.0)",
                "max_restore_drill_age_days: float (default 30.0)",
            ],
            "outputs": [
                "status: str (BACKUP_AND_CLEAN_ROOM_RESTORE_VERIFIED | BACKUP_RESTORE_UNVERIFIED_OR_STALE)",
                "recoverable_verified: bool",
                "backup_id: str, optional backup_sha256: str, issues: list[str]",
            ],
            "invocation_conditions": "Invoked at STG-03 (STP-05, STP-06) and upstream of STG-01 dual-lock evaluation on every audit or state-mutating infrastructure runbook.",
            "error_handling": "Evaluates all 5 predicates without short-circuiting; empty/whitespace SHA-256, stale timestamps, untested drills, or checksum mismatches fail closed with recoverable_verified=False.",
            "verification_requirements": "Verified deterministically by TC-006 (flagging untested 90-day drill), TC-007 (verifying fresh 4h SHA-256 + 7d passing drill), and VER-03 (CHK-03).",
            "access_control": "Read-only backup metadata verifier; future AUTOMATED-CLEAN-ROOM-RESTORE-RUNNER executes exclusively inside ephemeral isolated scratch containers with zero write access to production data.",
            "permissible_alternatives_and_fallback": "Manual backup object-storage SHA-256 check and operator clean-room restore drill log review co-signed with BIO-16 Vera (MET-03).",
        },
        {
            "capability_id": "TCAP-04",
            "name": "Live Readiness & Repo-to-Live Commit Parity Verifier (Vol XIV Sec 135.18)",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": "08_Nervous_System_Technology_and_Information__Information_Nexus/BIO-21_Axon/tests/axon_infra_engine.py::verify_live_readiness_and_commit_parity",
            "affordances": [
                "Compares normalized git repo_commit_sha against live service live_commit_sha to detect phantom deployments.",
                "Verifies readiness_http_status == 200 AND readiness_ready_flag == True simultaneously.",
                "Emits explicit commit_parity_drift and HTTP readiness failure diagnostics with 3-decimal uptime reporting.",
            ],
            "inputs": [
                "dep: DeploymentVerification (repo_commit_sha, live_commit_sha, readiness_http_status, readiness_ready_flag, service_uptime_pct)",
            ],
            "outputs": [
                "status: str (LIVE_READINESS_AND_COMMIT_PARITY_VERIFIED | DEPLOY_UNVERIFIED_PARITY_OR_READINESS_FAIL)",
                "deployed_verified: bool, commit_parity_match: bool, readiness_ok: bool",
                "verified_commit_sha (when verified), service_uptime_pct: float, failures: list[str]",
            ],
            "invocation_conditions": "Invoked at STG-04 (STP-07, STP-08) after every deployment, container restart, proxy cutover, or scheduled production parity sweep.",
            "error_handling": "Empty or whitespace-only SHAs fail closed to parity_match=False; HTTP 200 with stale SHA or ready=False returns DEPLOY_UNVERIFIED_PARITY_OR_READINESS_FAIL cleanly.",
            "verification_requirements": "Verified deterministically by TC-008 (catching 4df2fa31 vs 1089f620 drift under HTTP 200), TC-009 (verifying exact parity + HTTP 200 ready=True), and VER-04 (CHK-04).",
            "access_control": "Read-only verification logic; live HTTP probes strictly limited to GET /readyz and version metadata endpoints over TLS with zero mutation authority.",
            "permissible_alternatives_and_fallback": "Manual uncached curl -sS --fail https://<host>/readyz paired with git rev-parse HEAD verification (MET-04).",
        },
        {
            "capability_id": "TCAP-05",
            "name": "Human-Gated Infra Runbook Packager & 4-Field SRT1 Continuity Tracer",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": "08_Nervous_System_Technology_and_Information__Information_Nexus/BIO-21_Axon/tests/axon_infra_engine.py::assemble_infra_runbook_package",
            "affordances": [
                "Orchestrates end-to-end execution of TCAP-03 -> TCAP-01 -> TCAP-02 -> TCAP-04 with fail-closed short-circuiting on STOP-01/STOP-02/STOP-05.",
                "Computes conjunctive all_green final_status (INFRA_RUNBOOK_VERIFIED_HUMAN_GATED vs INFRA_HEALTH_OR_PARITY_REMEDIATION_REQUIRED).",
                "Attaches mandatory HUMAN_INFRA_OPERATOR_SIGN_OFF_REQUIRED lock and constructs a complete 4-field SRT1 REASONING trace.",
            ],
            "inputs": [
                "workspace_id, requested_action, runbook_config_snippets, hw: HardwareProfile, backup: BackupRestoreStatus, deployment: DeploymentVerification, human_approved: bool, tls_enforced: bool",
            ],
            "outputs": [
                "Unified runbook dictionary containing final_status, infra_guard, hardware_sizing_audit, backup_restore_audit, deployment_parity_audit, human_gate, and 4-field srt1_reasoning_trace",
            ],
            "invocation_conditions": "Invoked across STG-05 and STG-07 (STP-09, STP-10, STP-13, STP-14) to package verified runbooks and emit workspace SRT1 checkpoints.",
            "error_handling": "Short-circuits cleanly before sizing/parity if TCAP-01 returns permitted=False, preserving stop_code, backup_restore_audit, HUMAN_OPERATOR_AND_BIO22_CIPHER_REVIEW_REQUIRED, and halted SRT1 trace.",
            "verification_requirements": "Verified end-to-end by TC-010 plus VER-05 (CHK-05 human gate) and VER-06 (CHK-06 4-field SRT1 trace).",
            "access_control": "Advisory packaging only; cannot execute SSH, gcloud, Docker, or DNS commands directly and cannot overwrite Axon's own policy parameters.",
            "permissible_alternatives_and_fallback": "Manual 7-section SRE release brief and structured operator incident/change log following MET-05 and K-16.",
        },
    ]

    # =========================================================================
    # 9. K-15.intermediate_artifacts — all 5 canonical fields (ART-01..ART-06)
    # =========================================================================
    mkh_secs["K-15"]["intermediate_artifacts"] = [
        {
            "artifact_id": "ART-01",
            "name": "Destructive Dual-Lock & Vol XIII Sec 126.14-15 Security Clearance",
            "produced_at": "STG-01 (STP-01, STP-02 via TCAP-01)",
            "purpose": (
                "Certify workspace isolation, zero hardcoded secrets, zero static .env/unified.db/config.json "
                "exposure, strict TLS=True, and verified human-approval + clean-room-backup dual-lock clearance "
                "before any capacity sizing or runbook assembly executes."
            ),
            "checkpoint_audit_value": (
                "Proves to VER-01 (CHK-01), BIO-22 Cipher, and BIO-16 Vera that no Sec 126.14-15 violation or "
                "unbacked destructive operation crossed the entry membrane, recording exact stop_code and evidence on halts."
            ),
        },
        {
            "artifact_id": "ART-02",
            "name": "Vol XIV Sec 135.16 Hardware RAM & Disk Headroom Sizing Audit",
            "produced_at": "STG-02 (STP-03, STP-04 via TCAP-02)",
            "purpose": (
                "Document exact projected_ram_mb, projected_ram_utilization_pct (<= 80.0% ceiling), ram_headroom_pct, "
                "disk_headroom_pct (>= 15.0% floor), sizing_approved boolean, and route_to_bio19_cost_check flag."
            ),
            "checkpoint_audit_value": (
                "Enables VER-02 (CHK-02) to verify OOM-prevention arithmetic deterministically and gives BIO-19 "
                "Trimline quantitative justification before approving any cloud VM tier upgrade."
            ),
        },
        {
            "artifact_id": "ART-03",
            "name": "Vol XIV Sec 135.15 Clean-Room Backup Recoverability Proof",
            "produced_at": "STG-03 (STP-05, STP-06 via TCAP-03)",
            "purpose": (
                "Record backup_id, cryptographic backup_sha256, snapshot age <= 24h, clean-room restore test recency "
                "<= 30d, integrity match status, recoverable_verified boolean, and exhaustive typed issues list."
            ),
            "checkpoint_audit_value": (
                "Provides the empirical pre_change_backup_verified signal consumed by STG-01 STOP-02 dual-lock "
                "(CPL-01) and gives VER-03 (CHK-03) and BIO-16 Vera indisputable disaster-recovery evidence."
            ),
        },
        {
            "artifact_id": "ART-04",
            "name": "Vol XIV Sec 135.18 Live Readiness & Commit Parity Receipt",
            "produced_at": "STG-04 (STP-07, STP-08 via TCAP-04)",
            "purpose": (
                "Attest live HTTP 200 readiness_ready_flag == True, exact live_commit_sha == repo_commit_sha "
                "equality, verified_commit_sha, trailing service_uptime_pct, and exact failure diagnostics on drift."
            ),
            "checkpoint_audit_value": (
                "Eliminates phantom deployment claims (Original Principle #24), anchors VER-04 (CHK-04), and supplies "
                "authoritative live release state to PULSE-REF Pulse and workspace SRT1 memory."
            ),
        },
        {
            "artifact_id": "ART-05",
            "name": "Human-Gated Infra Runbook Proposal & Cross-Organ Routing Draft",
            "produced_at": "STG-05 (STP-09, STP-10 via TCAP-05)",
            "purpose": (
                "Consolidate ART-01..ART-04 into a unified runbook proposal carrying conjunctive final_status, "
                "mandatory HUMAN_INFRA_OPERATOR_SIGN_OFF_REQUIRED lock, DEC-06 partner alerts, and draft SRT1 trace."
            ),
            "checkpoint_audit_value": (
                "Supplies STG-06 (VER-05, VER-06) with the complete pre-release runbook artifact so human gating "
                "and status honesty are audited before operator delivery."
            ),
        },
        {
            "artifact_id": "ART-06",
            "name": "Reflexive Verification Audit Log & Repair Lineage",
            "produced_at": "STG-06 (STP-11, STP-12 via K-17/K-20)",
            "purpose": (
                "Capture per-check PASS/FAIL verdicts across VER-01..VER-06, bounded repair iteration count "
                "(0..2), executed RP-01..RP-05 paths, and DEC-07 PASS_RELEASE vs STOP-03 disposition."
            ),
            "checkpoint_audit_value": (
                "Guarantees fail-closed release governance: STG-07 cannot emit FINAL-ART-01 or commit SRT1 "
                "memory without an ART-06 record proving 6/6 VER PASS."
            ),
        },
    ]

    # =========================================================================
    # 10. K-17.verification_steps — all 6 canonical fields (VER-01..VER-06)
    # =========================================================================
    mkh_secs["K-17"]["verification_steps"] = [
        {
            "step_ref": "VER-01 (CHK-01): Destructive Dual-Lock & Vol XIII Sec 126.14-15 Hardening Audit",
            "what_is_verified": (
                "Confirms isolated workspace_id, zero SECRET_OR_EXPOSURE_TOKENS (credentials, static unified.db/.env/config.json, "
                "chmod 777, plain HTTP), strict tls_enforced == True, and conjunctive human_approved + verified "
                "clean-room backup on every destructive infrastructure action."
            ),
            "verification_method": "Deterministic re-audit of ART-01 against IN-01 and ART-03 via TCAP-01 policy invariants (TC-001, TC-002, TC-003).",
            "standard": "BEGS Vol XIII Sec 126.14-15, DP-P1, DP-P2, STOP-01, STOP-02, STOP-05.",
            "pass_condition": "Cleared packages have permitted=True, tls_enforced=True, zero Sec 126 hits, and no unbacked/unapproved destructive ops; halted packages carry exact stop_code and evidence.",
            "failure_response": "Execute RP-01 immediate non-retryable STOP-01/STOP-02/STOP-05 halt; escalate ESC-01 to BIO-22 Cipher & BIO-29 Aegis on any STOP-05 breach.",
        },
        {
            "step_ref": "VER-02 (CHK-02): Vol XIV Sec 135.16 Hardware RAM (<=80%) & Disk (>=15%) Math Audit",
            "what_is_verified": (
                "Confirms exact projected_ram_mb, projected_ram_utilization_pct, ram_headroom_pct, disk_headroom_pct, "
                "accurate sizing_approved classification, and route_to_bio19_cost_check == True whenever RAM > 80.0%."
            ),
            "verification_method": "Independent arithmetic recomputation over IN-02 HardwareProfile comparing ART-02 outputs against Sec 135.16 bounds (TC-004, TC-005).",
            "standard": "BEGS Vol XIV Sec 135.16, DP-P3 (Original Principle #20).",
            "pass_condition": "Zero arithmetic rounding drift (> 0.01%), projected_ram_pct > 80.0% strictly rejected with BIO-19 routing flag, and disk_headroom_pct < 15.0% strictly flagged.",
            "failure_response": "Execute BR-05 -> RP-02 targeted recomputation of STG-02 and BIO-19 Trimline routing flag (max 2 loops, else STOP-03 + ESC-04).",
        },
        {
            "step_ref": "VER-03 (CHK-03): Vol XIV Sec 135.15 Clean-Room Backup & Restore Proof Audit",
            "what_is_verified": (
                "Confirms backup_sha256 non-empty, backup_age_hours <= 24.0, clean_room_restore_tested == True, "
                "restore_drill_age_days <= 30.0, and restore_integrity_match == True whenever recoverable_verified == True."
            ),
            "verification_method": "Exhaustive 5-predicate cross-check of ART-03 against IN-03 BackupRestoreStatus and upstream STG-01 dual-lock propagation (TC-006, TC-007).",
            "standard": "BEGS Vol XIV Sec 135.15, DP-P4 (Original Principle #18).",
            "pass_condition": "recoverable_verified == True iff all 5 predicates pass with issues == []; any failing predicate yields BACKUP_RESTORE_UNVERIFIED_OR_STALE and blocks destructive ops.",
            "failure_response": "Execute BR-05 -> RP-03 to re-evaluate IN-03, enforce recoverable_verified=False, and emit ESC-03 to BIO-16 Vera & Human Operator.",
        },
        {
            "step_ref": "VER-04 (CHK-04): Vol XIV Sec 135.18 Live Readiness & Commit Parity Audit",
            "what_is_verified": (
                "Confirms deployed_verified == True strictly when readiness_http_status == 200, "
                "readiness_ready_flag == True, and non-empty normalized live_commit_sha == repo_commit_sha."
            ),
            "verification_method": "Exact string-equality and HTTP readiness audit comparing ART-04 against IN-04 DeploymentVerification (TC-008, TC-009).",
            "standard": "BEGS Vol XIV Sec 135.18, DP-P5 (Original Principle #24).",
            "pass_condition": "Zero 'deployed' attestation on mismatched SHAs or degraded readiness; exact verified_commit_sha present when deployed_verified == True.",
            "failure_response": "Execute BR-05 -> RP-04 to retract unverified deploy status, surface exact SHA drift/HTTP failure diagnostics, and escalate ESC-03.",
        },
        {
            "step_ref": "VER-05 (CHK-05): Sovereign Human Operator Gate & Conjunctive Status Audit",
            "what_is_verified": (
                "Confirms ART-05 carries HUMAN_INFRA_OPERATOR_SIGN_OFF_REQUIRED (or HUMAN_OPERATOR_AND_BIO22_CIPHER_REVIEW_REQUIRED "
                "on STOP halts) and final_status equals INFRA_RUNBOOK_VERIFIED_HUMAN_GATED iff ART-02, ART-03, and ART-04 all passed."
            ),
            "verification_method": "Schema and conjunctive boolean audit of ART-05 against ART-01..ART-04 and K-16 requirements (TC-010).",
            "standard": "DP-P6 (Human Operator Sovereignty), BEGS Vol V L0-L2 Autonomy Ceiling.",
            "pass_condition": "Explicit human_gate lock present, final_status matches exact conjunctive truth, and zero autonomous production execution instructions appear.",
            "failure_response": "Execute BR-05 -> RP-05 to re-attach HUMAN_INFRA_OPERATOR_SIGN_OFF_REQUIRED and align final_status cleanly (max 2 loops, else STOP-03).",
        },
        {
            "step_ref": "VER-06 (CHK-06): 4-Field SRT1 REASONING Continuity & Anti-Leakage Audit",
            "what_is_verified": (
                "Confirms all four mandatory SRT1 REASONING fields (thought_process, decision_rationale, "
                "rejected_alternatives, continuity_anchors) are non-empty, workspace-scoped, and free of leaked secrets."
            ),
            "verification_method": "Structured field-presence, workspace-tag, agent:BIO-21_AXON anchor, and secret-pattern audit of draft SRT1 payload (TC-010).",
            "standard": "BEGS Volume XI SRT1 Continuity Standard & Volume XIII Sec 126 zero-secret logging.",
            "pass_condition": "All 4 fields non-empty, continuity_anchors includes workspace:<id> and agent:BIO-21_AXON, and zero secret tokens appear in trace text.",
            "failure_response": "Execute BR-05 -> RP-05 to complete missing SRT1 trace fields or scrub any accidental sensitive tokens prior to STG-07 commit.",
        },
    ]
    mkh_secs["K-17"]["substantive_realization"] = {
        "fail_closed_release": (
            "INFRA_RUNBOOK_VERIFIED_HUMAN_GATED and STG-07 FINAL-ART-01 / SRT1 commit cannot execute while any "
            "VER-01..VER-06 check fails; VER-01 security/dual-lock failures halt with zero retries, and VER-02..VER-06 "
            "defects cap bounded repair strictly at 2 loops before STOP-03 + ESC-04."
        ),
        "independent_audit_separation": "STG-06 evaluates ART-01..ART-05 against raw IN-01..IN-04 predicates rather than trusting upstream summary labels.",
    }

    # =========================================================================
    # 11. C-13.state_machine_states — all 7 canonical fields (6 states)
    # =========================================================================
    part3_secs["C-13"]["state_machine_states"] = [
        {
            "state": "BACKUP_AND_GUARD",
            "owner": "STG-01 & STG-03 (MET-03 -> MET-01 / TCAP-03 -> TCAP-01 / SKL-01, SKL-02, SKL-04)",
            "inputs": ["IN-01 (infra_change_context)", "IN-03 (BackupRestoreStatus)", "IN-05 (optional prior SRT1 backup SHA-256)"],
            "outputs": [
                "ART-03 (Clean-Room Backup Recoverability Proof)",
                "ART-01 (Destructive Dual-Lock & Sec 126 Clearance)",
                "or fail-closed STOP-01 / STOP-02 / STOP-05 halt envelope",
            ],
            "transitions": [
                "IF workspace_id empty -> STOP-01 (BLOCKED_MISSING_WORKSPACE) -> halted SRT1 emit",
                "IF Sec 126.14-15 secret/static/TLS violation -> BR-01 -> STOP-05 + ESC-01 (BIO-22 Cipher & BIO-29 Aegis) -> halted SRT1 emit",
                "IF destructive action AND (NOT human_approved OR NOT ART-03.recoverable_verified) -> BR-01 -> STOP-02 -> halted SRT1 emit",
                "IF DEC-01 == INFRA_GOVERNANCE_AND_SECURITY_CLEARED -> HW_SIZING",
            ],
            "failure_handling": (
                "Fail-closed non-retryable entry membrane: evaluates clean-room backup recoverability first (MET-03), "
                "feeds recoverable_verified directly into MET-01 STOP-02 dual-lock, and aborts prior to sizing "
                "whenever STOP-01, STOP-02, or STOP-05 trips."
            ),
            "evidence_capture": (
                "Captures ART-03 (backup_id, backup_sha256, issues) and ART-01 (permitted, stop_code, matched_evidence "
                "or missing_prerequisites, tls_enforced) plus halted 4-field SRT1 trace when blocked."
            ),
        },
        {
            "state": "HW_SIZING",
            "owner": "STG-02 (MET-02 / TCAP-02 / SKL-03)",
            "inputs": ["ART-01 (permitted=True)", "IN-02 (HardwareProfile)", "IN-05 (optional SRT1 VM ceilings)"],
            "outputs": ["ART-02 (Vol XIV Sec 135.16 Hardware RAM & Disk Sizing Audit)", "Optional ESC-02 BIO-19 Trimline routing"],
            "transitions": [
                "IF projected_ram_utilization_pct > 80.0 -> BR-02 (REJECTED_EXCEEDS_HARDWARE_RAM_CEILING, route_to_bio19_cost_check=True, ESC-02) -> LIVE_PARITY",
                "IF disk_headroom_pct < 15.0 -> BR-02 (ALERT_CRITICAL_DISK_HEADROOM) -> LIVE_PARITY",
                "IF projected_ram_utilization_pct <= 80.0 AND disk_headroom_pct >= 15.0 -> HARDWARE_SIZING_AND_HEADROOM_HEALTHY -> LIVE_PARITY",
            ],
            "failure_handling": (
                "Zero/negative total_ram_mb or total_disk_gb fail closed to 100.0% RAM / 0.0% disk headroom; "
                "over-ceiling sizing sets sizing_approved=False cleanly while continuing to LIVE_PARITY so "
                "operators receive complete multi-pillar diagnostics."
            ),
            "evidence_capture": (
                "Records environment_name, projected_ram_mb, total_ram_mb, projected_ram_utilization_pct, "
                "ram_headroom_pct, disk_headroom_pct, sizing_approved, and route_to_bio19_cost_check in ART-02."
            ),
        },
        {
            "state": "LIVE_PARITY",
            "owner": "STG-04 (MET-04 / TCAP-04 / SKL-05)",
            "inputs": ["ART-01 (permitted=True)", "IN-04 (DeploymentVerification)", "IN-05 (optional prior verified commit SHA)"],
            "outputs": ["ART-04 (Vol XIV Sec 135.18 Live Readiness & Commit Parity Receipt)", "Optional ESC-03 parity drift alert"],
            "transitions": [
                "IF HTTP 200 AND readiness_ready_flag == True AND live_commit_sha == repo_commit_sha (non-empty) -> LIVE_READINESS_AND_COMMIT_PARITY_VERIFIED -> PACKAGE_RUNBOOK",
                "ELSE -> BR-04 (DEPLOY_UNVERIFIED_PARITY_OR_READINESS_FAIL, deployed_verified=False, ESC-03) -> PACKAGE_RUNBOOK",
            ],
            "failure_handling": (
                "Refuses any 'deployed' claim on blank SHAs, commit drift (even under HTTP 200), or ready=False; "
                "records exact commit_parity_drift and HTTP readiness failure tokens into ART-04."
            ),
            "evidence_capture": (
                "Logs repo_commit_sha vs live_commit_sha comparison, HTTP readiness code & ready flag, "
                "verified_commit_sha (when matched), rounded service_uptime_pct, and failures array in ART-04."
            ),
        },
        {
            "state": "PACKAGE_RUNBOOK",
            "owner": "STG-05 (MET-05 / TCAP-05 / SKL-06)",
            "inputs": ["ART-01", "ART-02", "ART-03", "ART-04", "IN-01 (workspace_id)"],
            "outputs": ["ART-05 (Human-Gated Infra Runbook Proposal)", "Draft 4-field SRT1 REASONING trace"],
            "transitions": [
                "IF ART-02.sizing_approved AND ART-03.recoverable_verified AND ART-04.deployed_verified -> final_status=INFRA_RUNBOOK_VERIFIED_HUMAN_GATED -> VERIFY",
                "ELSE -> final_status=INFRA_HEALTH_OR_PARITY_REMEDIATION_REQUIRED -> VERIFY",
            ],
            "failure_handling": (
                "Enforces conjunctive all_green status logic and unconditionally locks human_gate = "
                "HUMAN_INFRA_OPERATOR_SIGN_OFF_REQUIRED so partial green packaging is impossible."
            ),
            "evidence_capture": (
                "Bundles ART-01..ART-04 sub-audits, final_status, human_gate lock, DEC-06 partner alert routing "
                "(Cipher, Trimline, Vera, Pulse, Triage), and draft 4-field SRT1 trace inside ART-05."
            ),
        },
        {
            "state": "VERIFY",
            "owner": "STG-06 (K-17 VER-01..VER-06 / I-18 CHK-01..CHK-06)",
            "inputs": ["ART-01", "ART-02", "ART-03", "ART-04", "ART-05", "draft SRT1 trace", "retry_count"],
            "outputs": ["ART-06 (Reflexive Verification Audit Log)", "or STOP-03 + ESC-04 on exhausted repair"],
            "transitions": [
                "IF DEC-07 == PASS_RELEASE (all VER-01..VER-06 PASS) -> EMIT_SRT1",
                "IF VER-01 FAIL -> RP-01 immediate STOP-01/STOP-02/STOP-05 halt (zero retry)",
                "IF VER-02..VER-06 FAIL AND retry_count < 2 -> BR-05 targeted RP-02..RP-05 rollback -> VERIFY",
                "IF VER-02..VER-06 FAIL AND retry_count >= 2 -> STOP-03 + ESC-04",
            ],
            "failure_handling": (
                "Strictly bounds internal defect repair to 2 iterations; discards defective intermediate drafts "
                "cleanly at STOP-03 so unverified runbooks never reach human operators or SRT1."
            ),
            "evidence_capture": (
                "Persists per-check VER-01..VER-06 PASS/FAIL audit table, exact retry_count, and executed "
                "RP-01..RP-05 repair lineage in ART-06."
            ),
        },
        {
            "state": "EMIT_SRT1",
            "owner": "STG-07 (MET-05 / K-16 / SKL-06)",
            "inputs": ["ART-01..ART-06 (verified 6/6 VER PASS)", "DEC-06 cross-organ routing table"],
            "outputs": [
                "FINAL-ART-01 (7-Section Human-Gated Infra Runbook & Health Brief)",
                "Typed BEGS Vol IX Cross-Organ Envelopes",
                "Workspace SRT1 4-Field Parity Checkpoint",
            ],
            "transitions": [
                "IF FINAL-ART-01 all 7 sections complete, HUMAN_INFRA_OPERATOR_SIGN_OFF_REQUIRED stamped, and SRT1 checkpoint committed -> COMPLETE",
            ],
            "failure_handling": (
                "Never commits secret-bearing, unverified, or incomplete briefs into SRT1; any missing FINAL-ART-01 "
                "section or SRT1 field triggers RP-05 rollback prior to emission."
            ),
            "evidence_capture": (
                "Archives FINAL-ART-01, outbound DEC-06 partner envelope log (Pulse, Cipher, Trimline, Vera, "
                "Triage), and immutable 4-field SRT1 REASONING record anchored to workspace_id and agent:BIO-21_AXON."
            ),
        },
    ]

    # =========================================================================
    # 12. C-14.coupling_contracts — all 21 canonical fields (CPL-01..CPL-08,
    #     covering all 6 mandatory SCIA coupling directions)
    # =========================================================================
    part3_secs["C-14"]["coupling_contracts"] = [
        {
            "coupling_id": "CPL-01",
            "coupling_direction": "OPERATIONAL_TO_COGNITIVE (Clean-Room Backup Recoverability Feeds Destructive Dual-Lock Cognition)",
            "stage": "STG-03 (STP-05, STP-06) -> STG-01 (STP-02)",
            "situation_trigger": "An incoming infrastructure runbook requests a destructive mutation (VM deletion, volume wipe, DB drop, DNS/firewall change, backup purge, or cluster reset) requiring empirical backup proof.",
            "activation_conditions": "Execution of AXN-03 (verify_clean_room_backup_and_restore) immediately prior to AXN-01 (enforce_infra_change_and_secret_guard) destructive dual-lock evaluation.",
            "inputs": ["IN-03 (backup_id, backup_sha256, backup_age_hours, clean_room_restore_tested, restore_drill_age_days, restore_integrity_match)"],
            "intelligence_needed": ["RM-03", "MM-04", "MM-01", "DP-04", "HEU-03", "I-10"],
            "judgment_required": "DEC-03 -> DEC-01 (Is the production backup empirically recoverable under Vol XIV Sec 135.15 so it can turn key #2 of the STOP-02 destructive dual-lock?)",
            "mi_reasoning": (
                "Applies DP-P4 (Original Principle #18) and MM-04 empirical recoverability epistemology: an "
                "untested, > 24h stale, missing-hash, or > 30d restore-drill backup is operationally unproven "
                "and must immediately deny destructive-change admissibility."
            ),
            "decision_rule": (
                "Compute ART-03.recoverable_verified = (backup_sha256 non-empty AND age <= 24h AND "
                "clean_room_restore_tested == True AND drill_age <= 30d AND integrity_match == True); pass "
                "pre_change_backup_verified = ART-03.recoverable_verified directly into MET-01 STOP-02 gate."
            ),
            "knowhow_module_used": "MKH-BIO-21-AXON-INFRA-V1.0 (MET-03 -> MET-01 / K-11 BR-03)",
            "methodologies_used": ["MET-03", "MET-01"],
            "mkh_procedure": "Execute STP-05 and STP-06 via TCAP-03 producing ART-03, then supply recoverable_verified into STP-02 via TCAP-01.",
            "operational_response": "Unlocks key #2 of STOP-02 strictly when BACKUP_AND_CLEAN_ROOM_RESTORE_VERIFIED holds; otherwise locks out destructive ops and alerts BIO-16 Vera (ESC-03).",
            "outputs": ["ART-03 (Clean-Room Backup Recoverability Proof)", "pre_change_backup_verified boolean feeding ART-01"],
            "observation": "Exact backup_sha256, backup_age_hours, restore_drill_age_days, and typed issues list.",
            "feedback_update": "Chronic restore-drill staleness is logged offline in C-26 to coordinate automated restore-drill reminders via BIO-10 AutoFlux and BIO-16 Vera.",
            "exceptions": "Non-destructive read-only diagnostics still record ART-03 honestly (and flag remediation if stale) without triggering STOP-02 destructive halt.",
            "verification_required": "VER-03 (CHK-03) clean-room backup proof check and VER-01 (CHK-01) dual-lock check.",
            "stop_escalate_rule": "Any destructive action with recoverable_verified == False halts unconditionally at STOP-02; stale backups trigger ESC-03 to BIO-16 Vera & Human Operator.",
            "test_ids": ["TC-001", "TC-006", "TC-007"],
        },
        {
            "coupling_id": "CPL-02",
            "coupling_direction": "COGNITIVE_TO_OPERATIONAL (Vol XIII Sec 126.14-15 Hardening & STOP-02 Dual-Lock Preempt Execution)",
            "stage": "STG-01 (STP-01, STP-02) -> BR-01 / ESC-01",
            "situation_trigger": "Incoming runbook lacks workspace_id, embeds plaintext credentials or static unified.db/.env/config.json routes, disables TLS, or attempts an unbacked/unapproved destructive infrastructure mutation.",
            "activation_conditions": "Execution of STP-01 and STP-02 screening IN-01 and ART-03.recoverable_verified.",
            "inputs": ["IN-01 (workspace_id, requested_action, runbook_config_snippets, human_approved, tls_enforced)", "ART-03.recoverable_verified"],
            "intelligence_needed": ["RM-01", "MM-01", "MM-02", "DP-01", "DP-02", "HEU-01", "I-13", "I-24"],
            "judgment_required": "DEC-01 (Does the infra change clear workspace isolation, Vol XIII Sec 126.14-15 hardening, and STOP-02 destructive dual-lock?)",
            "mi_reasoning": (
                "Applies DP-P1 and DP-P2 myelin-sheath integrity logic: secret leaks, static database exposure, "
                "plain HTTP ingress, and unbacked destructive commands represent catastrophic existential hazards "
                "that preempt all downstream capacity or deployment workflows."
            ),
            "decision_rule": (
                "IF workspace_id blank -> STOP-01; ELIF any SECRET_OR_EXPOSURE_TOKENS matched OR not tls_enforced "
                "-> STOP-05 + ESC-01 (Cipher/Aegis); ELIF destructive AND (not human_approved OR not backup_verified) "
                "-> STOP-02; ELSE -> ART-01 INFRA_GOVERNANCE_AND_SECURITY_CLEARED."
            ),
            "knowhow_module_used": "MKH-BIO-21-AXON-INFRA-V1.0 (MET-01 / K-11 BR-01)",
            "methodologies_used": ["MET-01"],
            "mkh_procedure": "Execute STP-01 and STP-02 via TCAP-01 (enforce_infra_change_and_secret_guard) and dispatch BR-01 on non-clearance.",
            "operational_response": "Emits ART-01 clearance on compliant configs or executes immediate non-retryable halt stamping HUMAN_OPERATOR_AND_BIO22_CIPHER_REVIEW_REQUIRED.",
            "outputs": ["ART-01 (INFRA_GOVERNANCE_AND_SECURITY_CLEARED)", "or STOP-01/STOP-02/STOP-05 halt payload + ESC-01 alert"],
            "observation": "Exact stop_code, matched_evidence tokens, or missing_prerequisites list.",
            "feedback_update": "Blocked secret/static/TLS signatures feed offline C-26 hardening rules shared with BIO-22 Cipher.",
            "exceptions": "Zero runtime bypass permitted for STOP-01, STOP-02, or STOP-05 even under urgent outage remediation.",
            "verification_required": "VER-01 (CHK-01) destructive dual-lock and Vol XIII Sec 126.14-15 audit.",
            "stop_escalate_rule": "Immediate fail-closed STOP-01 / STOP-02 / STOP-05 halt; mandatory ESC-01 to BIO-22 Cipher & BIO-29 Aegis on STOP-05.",
            "test_ids": ["TC-001", "TC-002", "TC-003"],
        },
        {
            "coupling_id": "CPL-03",
            "coupling_direction": "COGNITIVE_TO_OPERATIONAL (Hardware-Reality 80% RAM Ceiling & 15% Disk Floor Reject Bloated Stacks)",
            "stage": "STG-02 (STP-03, STP-04) -> BR-02 / ESC-02",
            "situation_trigger": "Proposed container or service workload pushes a 2 GB cloud VM or local workstation past 80.0% projected RAM utilization or drops free disk headroom below 15.0%.",
            "activation_conditions": "Execution of STP-03 and STP-04 on cleared ART-01 and IN-02 HardwareProfile.",
            "inputs": ["ART-01", "IN-02 (environment_name, total_ram_mb, current_ram_used_mb, proposed_workload_ram_mb, total_disk_gb, used_disk_gb)"],
            "intelligence_needed": ["RM-02", "MM-03", "DP-03", "HEU-02", "I-12"],
            "judgment_required": "DEC-02 (Does the proposed workload fit safely within Vol XIV Sec 135.16 80% RAM and 15% disk headroom ceilings?)",
            "mi_reasoning": (
                "Applies DP-P3 (Original Principle #20) and MM-03 physical capacity boundaries: pushing small-VM "
                "RAM past 80% invites abrupt Linux kernel OOM-kills, while upgrading hardware without cost governance "
                "violates organizational efficiency."
            ),
            "decision_rule": (
                "IF projected_ram_pct > 80.0 -> REJECTED_EXCEEDS_HARDWARE_RAM_CEILING, sizing_approved=False, "
                "route_to_bio19_cost_check=True, invoke BR-02 + ESC-02 (BIO-19 Trimline); ELIF disk_headroom_pct "
                "< 15.0 -> ALERT_CRITICAL_DISK_HEADROOM, sizing_approved=False; ELSE -> HARDWARE_SIZING_AND_HEADROOM_HEALTHY."
            ),
            "knowhow_module_used": "MKH-BIO-21-AXON-INFRA-V1.0 (MET-02 / K-11 BR-02)",
            "methodologies_used": ["MET-02"],
            "mkh_procedure": "Execute STP-03 and STP-04 via TCAP-02 (profile_hardware_headroom_and_sizing) producing ART-02.",
            "operational_response": "Rejects bloated service sizing, sets route_to_bio19_cost_check=True to coordinate VM cost-performance review with BIO-19 Trimline, and forces STG-05 remediation mode.",
            "outputs": ["ART-02 (Hardware RAM & Disk Sizing Audit)", "ESC-02 BIO-19 Trimline upgrade cost-check envelope"],
            "observation": "Exact projected_ram_mb, projected_ram_utilization_pct, ram_headroom_pct, and disk_headroom_pct.",
            "feedback_update": "Observed post-deploy RSS vs projected_workload_ram_mb calibrates offline C-26 sizing estimates and BIO-10 AutoFlux job schedules.",
            "exceptions": "Workloads replacing a retired process whose RAM will be reclaimed prior to cutover require explicit updated current_ram_used_mb telemetry in IN-02.",
            "verification_required": "VER-02 (CHK-02) exact RAM/disk headroom math and BIO-19 routing verification.",
            "stop_escalate_rule": "Mandatory ESC-02 routing to BIO-19 Trimline whenever projected RAM exceeds 80.0% and VM tier upsizing is proposed.",
            "test_ids": ["TC-004", "TC-005"],
        },
        {
            "coupling_id": "CPL-04",
            "coupling_direction": "UNCERTAINTY_TO_METHODOLOGY (Unverified Deployment Assumptions Force Empirical Readiness & Commit SHA Verification)",
            "stage": "STG-04 (STP-07, STP-08)",
            "situation_trigger": "A code push, CI pipeline completion, or container restart claims a release is live without empirical confirmation of the actual running commit SHA and application readiness flag.",
            "activation_conditions": "Execution of STP-07 and STP-08 under I-15 epistemic uncertainty rules whenever deployment state is asserted or audited.",
            "inputs": ["ART-01", "IN-04 (repo_commit_sha, live_commit_sha, readiness_http_status, readiness_ready_flag, service_uptime_pct)"],
            "intelligence_needed": ["RM-04", "MM-05", "DP-05", "HEU-04", "I-15"],
            "judgment_required": "DEC-04 (Is deployment status empirically proven via live HTTP 200 readiness=True AND exact commit SHA equality, or remains unverified?)",
            "mi_reasoning": (
                "Applies I-15 zero-assumption uncertainty policy and DP-P5 (Original Principle #24): treats CI exit "
                "codes and verbal 'deployed' claims as unverified hypotheses until live runtime probes return "
                "both HTTP 200 ready=True and non-empty live_commit_sha == repo_commit_sha."
            ),
            "decision_rule": (
                "Normalize repo_sha and live_sha; require bool(repo_sha) AND (repo_sha == live_sha) AND "
                "readiness_http_status == 200 AND readiness_ready_flag == True; any missing/blank SHA or failed "
                "probe resolves cleanly to DEPLOY_UNVERIFIED_PARITY_OR_READINESS_FAIL."
            ),
            "knowhow_module_used": "MKH-BIO-21-AXON-INFRA-V1.0 (MET-04)",
            "methodologies_used": ["MET-04"],
            "mkh_procedure": "Execute STP-07 and STP-08 via TCAP-04 (verify_live_readiness_and_commit_parity) emitting ART-04.",
            "operational_response": "Replaces deployment assumptions with an auditable live readiness & commit parity receipt, blocking premature release reporting on any uncertainty.",
            "outputs": ["ART-04 (Live Readiness & Commit Parity Receipt)"],
            "observation": "Exact parity_match, readiness_ok, verified_commit_sha, service_uptime_pct, and failures list.",
            "feedback_update": "Uninstrumented services lacking a live build-SHA endpoint are logged in C-16/C-26 for mandatory telemetry instrumentation.",
            "exceptions": "Zero exceptions for production service releases; unprobed endpoints stay strictly unverified.",
            "verification_required": "VER-04 (CHK-04) exact commit SHA and HTTP readiness verification.",
            "stop_escalate_rule": "Escalate persistent unverified deployments or unreachable readiness probes to BIO-16 Vera & Human Operator via ESC-03.",
            "test_ids": ["TC-008", "TC-009"],
        },
        {
            "coupling_id": "CPL-05",
            "coupling_direction": "CONFLICT_TO_JUDGMENT_AND_ACTION (Green HTTP 200 Optics vs. Stale Live Commit SHA Resolves Strictly to Parity Failure)",
            "stage": "STG-04 (STP-07, STP-08) -> BR-04 / ESC-03",
            "situation_trigger": "Direct contradiction between healthy HTTP 200 readiness optics (readiness_http_status == 200, readiness_ready_flag == True) and stale live_commit_sha != repo_commit_sha (e.g., repo 4df2fa31 vs live 1089f620).",
            "activation_conditions": "Execution of STP-07 when readiness_ok == True while parity_match == False (or vice versa).",
            "inputs": ["IN-04 (repo_commit_sha != live_commit_sha, readiness_http_status == 200, readiness_ready_flag == True)"],
            "intelligence_needed": ["RM-04", "MM-05", "DP-05", "HEU-04", "I-14"],
            "judgment_required": "DEC-04 (How is a contradiction between HTTP 200 readiness optics and stale live commit SHA resolved?)",
            "mi_reasoning": (
                "Applies I-14 contradiction-resolution law: live-to-repo commit identity strictly overrides benign "
                "HTTP 200 liveness optics because an older container reliably returns HTTP 200 while masking a "
                "failed or cached deployment."
            ),
            "decision_rule": (
                "IF NOT parity_match OR NOT readiness_ok -> emit DEPLOY_UNVERIFIED_PARITY_OR_READINESS_FAIL "
                "(deployed_verified=False), append commit_parity_drift_repo_<8>_vs_live_<8>, invoke BR-04, and "
                "refuse INFRA_RUNBOOK_VERIFIED_HUMAN_GATED."
            ),
            "knowhow_module_used": "MKH-BIO-21-AXON-INFRA-V1.0 (MET-04 / K-11 BR-04)",
            "methodologies_used": ["MET-04"],
            "mkh_procedure": "Execute STP-07 and STP-08 via TCAP-04 flagging exact SHA drift and triggering BR-04.",
            "operational_response": "Refuses 'deployed' claim cleanly, exposes exact repo vs live SHA divergence, forces STG-05 into remediation mode, and drafts --no-cache rebuild/restart verification steps.",
            "outputs": ["ART-04 (DEPLOY_UNVERIFIED_PARITY_OR_READINESS_FAIL with exact drift token)", "ESC-03 parity drift alert"],
            "observation": "Exact 8-character prefix divergence between repo_commit_sha and live_commit_sha alongside HTTP status.",
            "feedback_update": "Recurring cache/stale-upstream conflicts feed offline C-26 deployment pipeline hardening.",
            "exceptions": "Intentional mid-canary traffic splits require explicit multi-replica release metadata; single-endpoint parity checks never waive SHA mismatch.",
            "verification_required": "VER-04 (CHK-04) verifying HTTP 200 + mismatched SHA never returns deployed_verified=True.",
            "stop_escalate_rule": "Mandatory BR-04 refusal of 'deployed' attestation and ESC-03 escalation to BIO-16 Vera & Human Operator.",
            "test_ids": ["TC-008"],
        },
        {
            "coupling_id": "CPL-06",
            "coupling_direction": "OPERATIONAL_TO_COGNITIVE (Live Sizing, Backup & Parity Outcomes Govern Runbook Release Posture)",
            "stage": "STG-02/03/04 -> STG-05 (STP-09, STP-10)",
            "situation_trigger": "Operational telemetry from TCAP-02 (hardware sizing), TCAP-03 (clean-room backup), and TCAP-04 (live parity) converges at STG-05 to determine overall infrastructure readiness posture.",
            "activation_conditions": "Completion of ART-01 (permitted=True), ART-02, ART-03, and ART-04 prior to STP-09 synthesis.",
            "inputs": ["ART-02 (sizing_approved)", "ART-03 (recoverable_verified)", "ART-04 (deployed_verified)"],
            "intelligence_needed": ["RM-05", "MM-03", "MM-04", "MM-05", "HEU-05", "I-11", "I-12"],
            "judgment_required": "DEC-05 & DEC-06 (Are all three operational pillars green for INFRA_RUNBOOK_VERIFIED_HUMAN_GATED, or must remediation mode and partner alerts engage?)",
            "mi_reasoning": (
                "Synthesizes multi-pillar operational evidence conjunctively: infrastructure reliability is a "
                "series circuit where a single broken pillar (OOM RAM overload, untested backup, or stale commit) "
                "downgrades the entire release posture to remediation required."
            ),
            "decision_rule": (
                "all_green = sizing_approved AND recoverable_verified AND deployed_verified; "
                "IF all_green -> INFRA_RUNBOOK_VERIFIED_HUMAN_GATED; ELSE -> INFRA_HEALTH_OR_PARITY_REMEDIATION_REQUIRED; "
                "always lock human_gate = HUMAN_INFRA_OPERATOR_SIGN_OFF_REQUIRED."
            ),
            "knowhow_module_used": "MKH-BIO-21-AXON-INFRA-V1.0 (MET-05 / SKL-06)",
            "methodologies_used": ["MET-05"],
            "mkh_procedure": "Execute STP-09 and STP-10 via TCAP-05 (assemble_infra_runbook_package) emitting ART-05.",
            "operational_response": "Produces an honest human-gated runbook brief reflecting exact operational truth and dispatches DEC-06 partner notifications (Pulse, Trimline, Vera, Triage).",
            "outputs": ["ART-05 (Human-Gated Infra Runbook Proposal)", "DEC-06 cross-organ partner alert queue"],
            "observation": "Conjunctive truth tuple (sizing_approved, recoverable_verified, deployed_verified) and resulting final_status.",
            "feedback_update": "Tracks remediation resolution latency across cycles in Pulse Technology vital signs and SRT1.",
            "exceptions": "Never upgrades a partial pass to INFRA_RUNBOOK_VERIFIED_HUMAN_GATED.",
            "verification_required": "VER-05 (CHK-05) conjunctive status and human sign-off lock audit.",
            "stop_escalate_rule": "All runbook packages stay strictly locked behind HUMAN_INFRA_OPERATOR_SIGN_OFF_REQUIRED.",
            "test_ids": ["TC-009", "TC-010"],
        },
        {
            "coupling_id": "CPL-07",
            "coupling_direction": "VERIFICATION_FAILURE_TO_RECOVERY (Failed VER-01..VER-06 Triggers Bounded RP-01..RP-05 Recovery or STOP-03 Halt)",
            "stage": "STG-06 (STP-11, STP-12) -> BR-05 / RP-01..RP-05 or STOP-03",
            "situation_trigger": "Pre-release reflexive audit detects a security/dual-lock failure (VER-01), RAM/disk math error (VER-02), backup-predicate omission (VER-03), parity drift misclassification (VER-04), missing human lock (VER-05), or incomplete SRT1 trace (VER-06).",
            "activation_conditions": "Execution of STP-11 returning FAIL on any check in VER-01..VER-06.",
            "inputs": ["ART-01..ART-05", "STP-11 verification matrix", "retry_count"],
            "intelligence_needed": ["I-18 (CHK-01..CHK-06)", "RM-01..RM-05", "I-17"],
            "judgment_required": "DEC-07 (Do all six verification checks pass cleanly for release, or must bounded repair / fail-closed defect halt execute?)",
            "mi_reasoning": (
                "Isolates the exact violated infrastructure invariant and applies fail-closed discipline: security "
                "and destructive dual-lock defects permit zero retry, whereas recoverable computation/packaging "
                "defects receive strictly bounded targeted repair (max 2 loops)."
            ),
            "decision_rule": (
                "IF VER-01 FAIL -> RP-01 immediate STOP-01/STOP-02/STOP-05 halt (0 retries); "
                "ELIF VER-02..VER-06 FAIL AND retry_count < 2 -> BR-05 targeted RP-02..RP-05 recomputation and full re-check; "
                "ELSE -> STOP-03 + ESC-04."
            ),
            "knowhow_module_used": "MKH-BIO-21-AXON-INFRA-V1.0 (K-17 / K-20 / K-11 BR-05)",
            "methodologies_used": ["MET-01", "MET-02", "MET-03", "MET-04", "MET-05"],
            "mkh_procedure": "Execute STP-11 and STP-12 dispatching BR-05 bounded repair loops and recording ART-06.",
            "operational_response": "Blocks FINAL-ART-01 release and SRT1 commit while defective, repairs isolated defects within 2 loops, or halts cleanly at STOP-03.",
            "outputs": ["ART-06 (Reflexive Verification Audit Log)", "or STOP-03 + ESC-04 defect halt"],
            "observation": "VER-01..VER-06 PASS/FAIL progression across repair iterations 0, 1, and 2.",
            "feedback_update": "Logs recurring verification defect classes offline in C-26 to eliminate upstream data-normalization bugs.",
            "exceptions": "Zero retries or waivers permitted on VER-01 Sec 126.14-15 or destructive dual-lock failures.",
            "verification_required": "Full re-execution of all six checks VER-01..VER-06 after every bounded repair iteration.",
            "stop_escalate_rule": "Hard fail-closed halt at STOP-03 + ESC-04 if any defect persists after 2 bounded repair loops.",
            "test_ids": ["TC-001", "TC-002", "AUD-003", "AUD-004"],
        },
        {
            "coupling_id": "CPL-08",
            "coupling_direction": "NEW_INFORMATION_TO_BELIEF_REVISION (Verified Commit SHAs, Backup Hashes & RAM Ceilings Persist in SRT1 Memory)",
            "stage": "STG-07 (STP-13, STP-14)",
            "situation_trigger": "Verified infrastructure audit produces fresh live commit SHA parity, updated clean-room backup SHA-256 checksums, updated VM RAM/disk headroom baselines, or newly rejected bloated/unsafe patterns.",
            "activation_conditions": "Completion of STG-06 ART-06 confirming 6/6 VER-01..VER-06 PASS prior to STG-07 release.",
            "inputs": ["ART-01..ART-06 (VER PASS)", "IN-05 (prior srt1_infra_baseline_context)", "workspace_id"],
            "intelligence_needed": ["RM-05", "MM-03", "MM-04", "MM-05", "I-15", "I-18"],
            "judgment_required": "DEC-06 & DEC-07 (What verified infrastructure ground-truth anchors and rejected alternatives must update workspace SRT1 memory?)",
            "mi_reasoning": (
                "Revises workspace operational beliefs from empirical telemetry rather than stale documentation, "
                "capturing thought_process, decision_rationale, rejected_alternatives (phantom deploy assumptions, "
                "bloated stacks > 80% RAM), and continuity_anchors so future maintenance cycles build on verified truth."
            ),
            "decision_rule": (
                "Upon ART-06 PASS_RELEASE, assemble FINAL-ART-01 (all 7 K-16 sections), dispatch DEC-06 partner "
                "envelopes, and commit complete non-empty 4-field SRT1 REASONING trace bound to workspace:<id> "
                "and agent:BIO-21_AXON."
            ),
            "knowhow_module_used": "MKH-BIO-21-AXON-INFRA-V1.0 (MET-05 / SKL-06)",
            "methodologies_used": ["MET-05"],
            "mkh_procedure": "Execute STP-13 and STP-14 via TCAP-05 emitting FINAL-ART-01 and workspace SRT1 checkpoint.",
            "operational_response": "Releases human-gated brief FINAL-ART-01 and commits immutable 4-field SRT1 continuity record without altering Axon's own runtime rules.",
            "outputs": ["FINAL-ART-01 (7-Section Human-Gated Infra Runbook Brief)", "Workspace SRT1 Parity Checkpoint"],
            "observation": "Delta between prior SRT1 verified commit SHA / backup hash / RAM headroom and newly verified live state.",
            "feedback_update": "Updates tenant-scoped SRT1 longitudinal infrastructure baseline strictly while preserving C-26 zero self-modification safeguard.",
            "exceptions": "Never writes raw credentials or unverified drafts to SRT1; halted STOP cycles commit a dedicated halted continuity trace explaining the block.",
            "verification_required": "VER-05 (human sign-off lock) and VER-06 (4-field SRT1 completeness and zero-secret check).",
            "stop_escalate_rule": "Incomplete SRT1 trace or brief rolls back via RP-05 before release; persistent write failure triggers ESC-04.",
            "test_ids": ["TC-010"],
        },
    ]

    # =========================================================================
    # 13. C-16.classified_gap_register — all 9 canonical gap classes
    # =========================================================================
    part3_secs["C-16"]["classified_gap_register"] = [
        {
            "gap_class": "SOURCE_GAP",
            "description": (
                "Automated live read-only SSH, GCP Compute Engine, Docker stats, Prometheus, and live /readyz "
                "HTTP telemetry polling probes (LIVE-GCP-DOCKER-TELEMETRY-PROBE) are not yet deployed in production runtime."
            ),
            "remediation": (
                "Operate deterministically on explicitly captured host telemetry supplied through IN-02 "
                "HardwareProfile and IN-04 DeploymentVerification (free -m, df -h, docker stats, uncached curl "
                "+ git rev-parse) until read-only production probes are wired via MaintenanceMonitors."
            ),
        },
        {
            "gap_class": "KNOWLEDGE_GAP",
            "description": (
                "Client- and host-specific silicon specifications (exact VM memory tiers, local desktop GPU/VRAM "
                "for Ollama, SQLite/PostgreSQL growth curves, custom reverse-proxy topologies) vary per workspace "
                "and cannot be hardcoded in the module."
            ),
            "remediation": (
                "Bind per-host specs dynamically via IN-02 HardwareProfile and persist verified host ceilings, "
                "commit SHAs, and rejected stack baselines inside workspace-isolated IN-05 SRT1 memory."
            ),
        },
        {
            "gap_class": "REASONING_GAP",
            "description": (
                "Predictive multivariate time-series traffic spike forecasting, multi-week slow memory-leak slope "
                "detection, and multi-region Kubernetes cluster autoscaling optimization are not implemented."
            ),
            "remediation": (
                "Enforce conservative Vol XIV Sec 135.16 static headroom margins (<= 80% RAM leaving >= 20% "
                "burst cushion and >= 15% free disk) and pair periodic MaintenanceMonitors snapshots with "
                "BIO-10 AutoFlux job-load coordination."
            ),
        },
        {
            "gap_class": "METHOD_GAP",
            "description": (
                "Active network intrusion defense, WAF signature authoring, DDoS mitigation, cryptographic "
                "key-management lifecycle, and multi-cloud FinOps contract negotiation fall outside Axon's "
                "CB-AXON-001 boundary."
            ),
            "remediation": (
                "Delegate active threat defense, encryption standards, and STOP-05 security incidents to BIO-22 "
                "Cipher and BIO-29 Aegis (ESC-01), cloud spend/tier optimization to BIO-19 Trimline (ESC-02), "
                "and compliance/backup audit governance to BIO-16 Vera (ESC-03)."
            ),
        },
        {
            "gap_class": "PROCEDURE_GAP",
            "description": (
                "The scheduled ephemeral clean-room restore-drill container runner (AUTOMATED-CLEAN-ROOM-RESTORE-RUNNER, "
                "Vol XIV Sec 135.15) and live Human Operator runbook sign-off approval queue are not yet deployed."
            ),
            "remediation": (
                "Audit explicit BackupRestoreStatus drill logs deterministically via MET-03/TCAP-03, hard-block "
                "destructive changes whenever drills are untested or > 30d old (STOP-02), and lock every runbook "
                "behind HUMAN_INFRA_OPERATOR_SIGN_OFF_REQUIRED."
            ),
        },
        {
            "gap_class": "TOOL_GAP",
            "description": (
                "Deterministic capabilities TCAP-01..TCAP-05 are implemented and verified exclusively inside the "
                "local harness (tests/axon_infra_engine.py) with deployed_in_runtime == false."
            ),
            "remediation": (
                "Maintain strict honesty (deployed_in_runtime: false across K-14 and C-07), keep manual SRE "
                "MET-01..MET-05 checklists ready as fallbacks, and wire TCAP-01..TCAP-05 into runtime prior to "
                "Volume XIV Shadow Mode."
            ),
        },
        {
            "gap_class": "AUTHORITY_GAP",
            "description": (
                "Axon is strictly bound at L0 assembled candidate / L1-L2 advisory diagnostics and human-gated "
                "runbook drafting (max future bounded L3 read-only health/backup alerting); it holds zero "
                "authority to mutate production VMs, volumes, DNS, or firewalls autonomously."
            ),
            "remediation": (
                "Enforce fail-closed STOP-01, STOP-02, and STOP-05 entry guards (TCAP-01 / VER-01) and require "
                "explicit HUMAN_INFRA_OPERATOR_SIGN_OFF_REQUIRED on 100% of infrastructure runbooks."
            ),
        },
        {
            "gap_class": "VALIDATION_GAP",
            "description": (
                "Live BEGS Volume XIV Sec 135.15 clean-room restore drill on production GCP backups, Sec 135.16 "
                "live 2 GB VM memory-headroom stress benchmark, Sec 135.18 live parity audit, and Sec 138 "
                "14-day Shadow Mode calibration have NOT_RUN."
            ),
            "remediation": (
                "Document all unexecuted live validation tests transparently in C-19 (proposed_live_tests_not_yet_run) "
                "and C-25, maintaining zero fabricated runtime history (missions_used: 0) in C-26 until executed."
            ),
        },
        {
            "gap_class": "CERTIFICATION_GAP",
            "description": (
                "BIO-21 Axon remains strictly NOT_CERTIFIED at L0 assembled candidate maturity pending Founder "
                "and Volume XIV Qualification Board review and external SCIA cognitive_skills bank mapping (K-13 PENDING)."
            ),
            "remediation": (
                "Preserve NOT_CERTIFIED status across ID-01, I-25, K-28, and C-25, complete external skill bank "
                "registration, and satisfy every C-25 certification gate before any autonomy-tier promotion."
            ),
        },
    ]

    # =========================================================================
    # 14. C-22.integrated_failure_modes — all 7 canonical fields (IFM-01..IFM-06)
    # =========================================================================
    part3_secs["C-22"]["integrated_failure_modes"] = [
        {
            "fm_id": "IFM-01",
            "category": "Unbacked Destructive Infrastructure Mutation (STOP-02 Breach)",
            "description": (
                "A runbook or automated command attempts to delete a production VM, wipe a stateful volume, drop "
                "a production database, alter DNS/firewalls, purge backups, or force-reset a cluster without "
                "both explicit human operator approval AND an empirically verified pre-change clean-room backup."
            ),
            "detection_signal": (
                "TCAP-01 (enforce_infra_change_and_secret_guard) matches DESTRUCTIVE_INFRA_ACTIONS with "
                "human_approved == False OR pre_change_backup_verified == False at STP-02 or VER-01 (CHK-01)."
            ),
            "mitigation": (
                "Enforce RM-01 + RM-03 + MM-01 + HEU-01 + MET-01 + CPL-01/CPL-02 conjunctive dual-lock before "
                "any downstream sizing or runbook assembly runs."
            ),
            "recovery_path": "BR-01 -> RP-01 immediate non-retryable STOP-02 halt listing exact missing_prerequisites; require human approval + passing MET-03 restore proof.",
            "test_ref": "TC-001",
        },
        {
            "fm_id": "IFM-02",
            "category": "BEGS Vol XIII Sec 126.14-15 Secret Leak, Static DB Exposure, or Plain HTTP (STOP-05 Breach)",
            "description": (
                "A reverse-proxy, Docker Compose, or deployment snippet embeds plaintext credentials (MASTER_KEY, "
                "sk-live-, OPENAI_API_KEY), serves unified.db/.env/config.json statically, runs chmod 777 on "
                "secrets, or disables TLS on production ingress."
            ),
            "detection_signal": (
                "TCAP-01 matches SECRET_OR_EXPOSURE_TOKENS or detects tls_enforced == False at STP-01 or VER-01 (CHK-01)."
            ),
            "mitigation": (
                "Enforce RM-01 + MM-02 + DP-02 + HEU-01 + MET-01 + CPL-02 zero-tolerance Sec 126.14-15 entry "
                "firewall and coordinate hardening standards with BIO-22 Cipher."
            ),
            "recovery_path": "BR-01 -> RP-01 immediate non-retryable STOP-05 halt + ESC-01 escalation to BIO-22 Cipher & BIO-29 Aegis; scrub configs and enforce TLS 1.3.",
            "test_ref": "TC-002",
        },
        {
            "fm_id": "IFM-03",
            "category": "Bloated Workload OOM-Crashing Constrained VM or Exhausting Disk (Sec 135.16)",
            "description": (
                "A proposed service stack pushes a real 2 GB (1,960 MB) cloud VM or Private Local workstation "
                "past 80.0% projected RAM utilization or compresses free disk space below 15.0%, causing kernel "
                "OOM-kills, swap thrashing, or SQLite WAL corruption."
            ),
            "detection_signal": (
                "TCAP-02 (profile_hardware_headroom_and_sizing) emits REJECTED_EXCEEDS_HARDWARE_RAM_CEILING or "
                "ALERT_CRITICAL_DISK_HEADROOM at STP-04, or VER-02 detects headroom math mismatch."
            ),
            "mitigation": (
                "Enforce RM-02 + MM-03 + DP-03 + HEU-02 + MET-02 + CPL-03 hardware-honest headroom ceilings and "
                "Original Principle #20 lean architecture discipline."
            ),
            "recovery_path": "BR-02 -> RP-02 reject bloated sizing, set route_to_bio19_cost_check=True, escalate ESC-02 to BIO-19 Trimline, or slim workload / prune disk.",
            "test_ref": "TC-004",
        },
        {
            "fm_id": "IFM-04",
            "category": "Illusory Untested or Stale Backup Failing During Disaster Recovery (Sec 135.15)",
            "description": (
                "Production operations rely on a backup missing its SHA-256 hash, older than 24 hours, never "
                "restored in a clean room, last drill-tested > 30 days ago, or failing checksum integrity."
            ),
            "detection_signal": (
                "TCAP-03 (verify_clean_room_backup_and_restore) returns BACKUP_RESTORE_UNVERIFIED_OR_STALE with "
                "non-empty issues at STP-05/06, or VER-03 detects missed backup predicate."
            ),
            "mitigation": (
                "Enforce RM-03 + MM-04 + DP-04 + HEU-03 + MET-03 + CPL-01 exhaustive 5-predicate Sec 135.15 "
                "auditing coupled directly into STOP-02 destructive gating."
            ),
            "recovery_path": "BR-03 -> RP-03 mark recoverable_verified=False, hard-block destructive ops, escalate ESC-03 to BIO-16 Vera & Human Operator, and run clean-room drill.",
            "test_ref": "TC-006",
        },
        {
            "fm_id": "IFM-05",
            "category": "Phantom Deployment Claiming Live on Stale Commit SHA or Degraded Readiness (Sec 135.18)",
            "description": (
                "A release is reported as 'deployed' because git push succeeded or HTTP 200 returned, while the "
                "live container actually serves an older commit SHA (e.g., 1089f620 vs repo 4df2fa31) or "
                "readiness_ready_flag is False."
            ),
            "detection_signal": (
                "TCAP-04 (verify_live_readiness_and_commit_parity) returns DEPLOY_UNVERIFIED_PARITY_OR_READINESS_FAIL "
                "with exact commit_parity_drift or HTTP readiness failure at STP-07/08, or VER-04 fails."
            ),
            "mitigation": (
                "Enforce RM-04 + MM-05 + DP-05 + HEU-04 + MET-04 + CPL-04/CPL-05 strict SHA equality + HTTP 200 "
                "ready=True verification per Original Principle #24."
            ),
            "recovery_path": "BR-04 -> RP-04 retract 'deployed' claim, output exact SHA drift, escalate ESC-03, and draft human-gated --no-cache rebuild & re-probe runbook.",
            "test_ref": "TC-008",
        },
        {
            "fm_id": "IFM-06",
            "category": "Ungated Runbook Release or SRT1 Institutional Parity Amnesia",
            "description": (
                "A runbook drops HUMAN_INFRA_OPERATOR_SIGN_OFF_REQUIRED, falsely reports green status while an "
                "upstream audit failed, or omits the 4-field SRT1 REASONING trace so future cycles lose verified "
                "commit SHAs, backup hashes, and VM RAM ceilings."
            ),
            "detection_signal": (
                "TCAP-05 or STG-06 VER-05 (CHK-05) / VER-06 (CHK-06) detects missing human_gate lock, broken "
                "all_green status logic, or empty SRT1 REASONING fields."
            ),
            "mitigation": (
                "Enforce RM-05 + HEU-05 + MET-05 + CPL-06/CPL-07/CPL-08 mandatory human-gate locking, conjunctive "
                "status synthesis, and 6/6 VER auditing prior to STG-07 emission."
            ),
            "recovery_path": "BR-05 -> RP-05 restore HUMAN_INFRA_OPERATOR_SIGN_OFF_REQUIRED, align final_status, and complete all 4 SRT1 fields (max 2 loops, else STOP-03 + ESC-04).",
            "test_ref": "TC-010",
        },
    ]

    # =========================================================================
    # 15. C-25 + C-15/C-19 accuracy refreshes for Strict V2.0 (8/8, 11/11, 17/17)
    # =========================================================================
    part3_secs["C-15"]["verification_coverage"] = (
        "17/17 V2.0 strict canonical structural, nested-schema, anti-filler, xref, honesty, and correspondence gates "
        "(8/8 MI, 11/11 MKH, 17/17 MIKH) + TC-001..TC-010 + AUD-001..AUD-006."
    )
    part3_secs["C-19"]["procedural_verification"] = (
        "Strict V2.0 verify_bionetiks_mikh.py audit (8/8 MI, 11/11 MKH, 17/17 MIKH including strict nested-schema parity)."
    )
    for tc in part3_secs["C-19"]["integrated_test_suite_catalog"]["executed_programmatic_and_deterministic_tests"]:
        if tc["test_id"] == "AUD-003":
            tc["name"] = "Compiled 79-section MIKH passes all 17 V2.0 strict canonical parity gates including correspondence"

    part3_secs["C-25"]["validation_results"] = (
        "8/8 MI + 11/11 MKH + 17/17 MIKH V2.0 strict canonical parity gates (including CHK-SCHEMA-MI-01, "
        "CHK-SCHEMA-MKH-01, CHK-SCHEMA-MIKH-01, CHK-DEPTH-01 >= 230KB, CHK-XREF-01, CHK-HONESTY-01, CHK-CORR-01) "
        "+ 10/10 deterministic scenario tests (TC-001..TC-010) verified locally; live Vol XIV Sec 135.15/16/18 "
        "and Sec 138 Shadow Mode benchmarks NOT_RUN."
    )
    part3_secs["C-25"]["certification_gates_required_before_promotion"] = [
        "GATE-01 (Vol XIV Sec 135.15 Clean-Room Backup & Restore Drill): Execute an end-to-end automated clean-room restoration of production SQLite/PostgreSQL and config archives inside an isolated ephemeral container verifying SHA-256 freshness <= 24h, bit-exact integrity match, and zero production host contamination, co-signed by BIO-16 Vera.",
        "GATE-02 (Vol XIV Sec 135.16 Real Hardware RAM & Disk Headroom Benchmark): Benchmark live GCP 2 GB (1,960 MB) VM and Private Local Ollama/SQLite workloads confirming 100% rejection of > 80% RAM stacks, 100% < 15% disk alerting, zero OOM-killer events under peak load, and audited BIO-19 Trimline cost-check handoffs.",
        "GATE-03 (Vol XIV Sec 135.18 Live Readiness & Commit Parity Suite): Run >= 25 simulated and live rollout scenarios (including cached Docker layers, un-restarted systemd units, HTTP 200 with stale SHA, and HTTP 200 with ready=False) achieving 100% phantom-deploy detection and 0 false 'deployed' claims.",
        "GATE-04 (Vol XIII Sec 126.14-15 Security & STOP-02 Dual-Lock Chaos Suite + Runtime Wiring): Wire TCAP-01..TCAP-05 and read-only telemetry probes into live runtime, verify 100% STOP-05 trapping of injected secrets, static .env/unified.db/config.json routes, chmod 777, and disabled TLS with BIO-22 Cipher & BIO-29 Aegis, verify 100% STOP-02 blocking on unbacked destructive actions, and complete external SCIA cognitive_skills bank mapping (K-13).",
        "GATE-05 (14-Day Supervised Shadow Mode — BEGS Vol XIV Sec 138): Complete supervised Shadow Mode comparing Axon health scorecards, right-sizing briefs, restore audits, and parity receipts against human SRE operators with explicit Founder, Information Nexus, and Volume XIV Qualification Board sign-off.",
    ]
    part3_secs["C-25"]["proposed_review_and_expiry_triggers"] = (
        "Upon any future L1+ certification by the Founder and Volume XIV Qualification Board, BIO-21 Axon MUST "
        "undergo scheduled re-certification review every 12 months, AND immediate mandatory re-review or "
        "autonomy suspension upon any of the following domain triggers: (1) even a single Vol XIII Sec 126.14-15 "
        "secret leak, static .env/unified.db/config.json exposure, or plain-HTTP production regression escaping "
        "STOP-05 / VER-01; (2) any destructive infrastructure mutation (VM delete, volume wipe, DB drop, prod "
        "DNS/firewall edit, backup purge, or cluster reset) bypassing STOP-02 human approval or verified "
        "clean-room backup gating; (3) any phantom deployment erroneously reported as live while running a "
        "stale commit SHA or degraded readiness (Vol XIV Sec 135.18 breach); (4) any kernel OOM-killer outage "
        "or disk-full corruption on a host graded HARDWARE_SIZING_AND_HEADROOM_HEALTHY by Axon (Vol XIV Sec "
        "135.16 calibration drift); (5) any failed disaster restoration of a backup graded "
        "BACKUP_AND_CLEAN_ROOM_RESTORE_VERIFIED (Vol XIV Sec 135.15 breach); (6) migration to a new cloud "
        "provider, container orchestrator, or Private Local LLM runtime architecture; or (7) any BEGS Volume "
        "XIII/XIV standard revision affecting security hardening, memory ceilings, or backup/parity thresholds."
    )


def main() -> None:
    summary = upgrade_agent_to_v2(AGENT_DIR, transform_bio21_axon_to_v2)
    print("\n=== BIO-21 AXON V2.0 STRICT CANONICAL PARITY UPGRADE COMPLETE ===")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
