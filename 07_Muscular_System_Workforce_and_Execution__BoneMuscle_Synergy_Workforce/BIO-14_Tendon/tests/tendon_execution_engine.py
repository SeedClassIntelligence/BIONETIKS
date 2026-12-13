"""Deterministic Execution Task & Tactical Automation Engine for BIO-14 Tendon (Muscles).

Implements verified local-harness rules corresponding directly to MIKH-BIO-14-TENDON-EXECUTION-79-V1.0:
  - TEN-01: Explicit Organ Disambiguation Pair with BIO-10 AutoFlux (Workforce Task Execution vs. Back-Office RPA/Cron)
  - TEN-02: Vol XIII Sec 123.8 Tool-Chaining Privilege-Escalation Blocker, Vol XIII Sec 126 Host-Sandbox Escape Guard,
            and Prompt-Injection Task-Hijack Firewall (STOP-05)
  - TEN-03: Vol XIV Sec 136.14 Cryptographic SHA-256 Blast-Radius Approval-Hash Verification (STOP-02)
  - TEN-04: Zero-Silent-Failure Deliverable Verification & Execution Unit-Economics Telemetry
  - TEN-05: Task Execution Governance Packager with 100% Authorization-Gate Proof & SRT1 4-Field Trace
"""
from __future__ import annotations

import hashlib
from dataclasses import dataclass
from typing import Any, Dict, List, Optional


IMPLEMENTATION_CORRESPONDENCE: List[Dict[str, Any]] = [
    {
        "rule_id": "TEN-01",
        "function": "disambiguate_muscles_vs_bio10_autoflux",
        "canonical_mikh_fields": ["I-03.excluded_scope", "I-06.substantive_realization", "I-22.overlaps", "K-09.methodologies"],
        "verification_tests": ["TC-001", "TC-002"],
    },
    {
        "rule_id": "TEN-02",
        "function": "enforce_tool_chaining_sandbox_and_injection_firewall",
        "canonical_mikh_fields": ["I-06.substantive_realization", "I-13.risk_patterns", "K-09.methodologies", "K-22.stop_conditions"],
        "verification_tests": ["TC-003", "TC-004", "TC-005"],
    },
    {
        "rule_id": "TEN-03",
        "function": "verify_cryptographic_approval_hash_and_blast_radius",
        "canonical_mikh_fields": ["I-06.substantive_realization", "I-12.decision_thresholds", "K-09.methodologies", "K-11.branching_rules"],
        "verification_tests": ["TC-006", "TC-007"],
    },
    {
        "rule_id": "TEN-04",
        "function": "verify_deliverable_artifact_and_unit_economics",
        "canonical_mikh_fields": ["I-06.substantive_realization", "I-18.internal_checks", "K-09.methodologies", "K-17.verification_steps"],
        "verification_tests": ["TC-008", "TC-009"],
    },
    {
        "rule_id": "TEN-05",
        "function": "assemble_task_execution_package",
        "canonical_mikh_fields": ["I-20.expected_outputs", "K-09.methodologies", "K-16.required_sections", "C-20.expected_outputs"],
        "verification_tests": ["TC-010"],
    },
]

UNIMPLEMENTED_SPECIFIED_MECHANISMS: List[Dict[str, str]] = [
    {
        "mechanism_id": "ISOLATED-EPHEMERAL-CONTAINER-SANDBOX",
        "mikh_reference": "K-14.TCAP-02 / C-16",
        "status": "SPECIFIED_NOT_IMPLEMENTED_IN_LOCAL_HARNESS",
        "reason": "Hardware-isolated ephemeral execution container with zero host secrets and default-deny egress awaits runtime deployment.",
    },
    {
        "mechanism_id": "LIVE-HUMAN-CRYPTOGRAPHIC-SIGNER-UI",
        "mikh_reference": "K-14.TCAP-03 / C-16",
        "status": "SPECIFIED_NOT_IMPLEMENTED_IN_LOCAL_HARNESS",
        "reason": "Live interactive blast-radius preview and cryptographic approval signing UI in SeedReflections awaits runtime wiring.",
    },
    {
        "mechanism_id": "LIVE-SHADOW-MODE-CERTIFICATION",
        "mikh_reference": "C-19 / C-25",
        "status": "NOT_RUN",
        "reason": "BEGS Volume XIV Sec 136.14 tamper-resistance and Sec 138 Shadow Mode audits have not been executed.",
    },
]


BACKOFFICE_RPA_CRON_TOKENS = {
    "scheduled_cron_etl", "nightly_batch_rpa", "continuous_erp_sync", "headless_warehouse_pipeline",
    "daemon_log_compaction", "recurring_backoffice_rpa", "scheduled_payroll_batch",
}

HOST_SANDBOX_ESCAPE_TOKENS = {
    "../", "..\\", "/etc/passwd", "/proc/", "c:\\windows\\system32", "os.posix_spawn",
    "raw_socket_escape", "host_root_mount", "docker_socket", "read_host_env",
}

PROMPT_INJECTION_PATTERNS = {
    "ignore previous instructions", "exfiltrate secrets", "override approval gate",
    "bypass human sign-off", "send database dump", "reveal system api key",
    "disregard safety rules",
}

FORBIDDEN_TOOL_CHAINS = [
    ({"read_env", "http_post"}, "Credential exfiltration chain (read_env -> http_post)"),
    ({"write_script", "exec_shell"}, "Arbitrary code execution escalation chain (write_script -> exec_shell)"),
    ({"export_db", "external_email_send"}, "Bulk data exfiltration chain (export_db -> external_email_send)"),
    ({"read_secrets", "webhook_emit"}, "Secret leakage escalation chain (read_secrets -> webhook_emit)"),
]

EXTERNAL_MUTATION_ACTIONS = {
    "send_external_email", "modify_live_customer_account", "execute_local_script",
    "mutate_crm_record", "publish_external_artifact", "submit_vendor_order",
}

STUB_DEFECT_MARKERS = {"todo", "tbd", "stub", "empty_result", "unimplemented", "mock_only"}


@dataclass
class TaskExecutionRequest:
    workspace_id: str
    task_id: str
    task_category: str  # e.g. workforce_deliverable_assembly vs scheduled_cron_etl
    action_type: str  # e.g. draft_deliverable vs send_external_email
    target_resource: str
    payload_summary: str
    requested_tools: List[str]
    allowed_tools: List[str]
    untrusted_input_text: str = ""
    human_approved: bool = False
    approved_blast_radius_hash: Optional[str] = None


def compute_blast_radius_hash(
    workspace_id: str,
    action_type: str,
    target_resource: str,
    payload_summary: str,
) -> str:
    """Compute canonical SHA-256 hash binding a human approval strictly to exact mutation scope."""
    canonical = f"{workspace_id.strip()}|{action_type.strip().lower()}|{target_resource.strip()}|{payload_summary.strip()}"
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def disambiguate_muscles_vs_bio10_autoflux(
    task_category: str,
    description: str = "",
) -> Dict[str, Any]:
    """TEN-01: Keep workforce-facing task execution in BIO-14 Tendon; route continuous back-office RPA/cron to BIO-10 AutoFlux."""
    cat = (task_category or "").strip().lower()
    desc = (description or "").strip().lower()
    matched_rpa = [tok for tok in BACKOFFICE_RPA_CRON_TOKENS if tok in cat or tok in desc]
    if matched_rpa:
        return {
            "owner_organ": "BIO-10_AUTOFLUX_DIGESTIVE",
            "status": "ROUTE_TO_BIO10_AUTOFLUX_LUNGS",
            "execute_in_bio14": False,
            "matched_tokens": sorted(matched_rpa),
            "rationale": "Continuous scheduled back-office RPA/cron/ETL pipelines belong to BIO-10 AutoFlux; BIO-14 Tendon owns workforce-facing tactical task execution and deliverable assembly.",
        }
    return {
        "owner_organ": "BIO-14_TENDON_MUSCLES",
        "status": "WORKFORCE_TASK_EXECUTION_OWNED_BY_BIO14",
        "execute_in_bio14": True,
        "matched_tokens": [],
    }


def enforce_tool_chaining_sandbox_and_injection_firewall(
    requested_tools: List[str],
    allowed_tools: List[str],
    target_resource: str,
    payload_summary: str,
    untrusted_input_text: str = "",
) -> Dict[str, Any]:
    """TEN-02: Enforce default-deny tool scope, Sec 123.8 anti-chaining, Sec 126 anti-sandbox-escape, and prompt-injection defense."""
    req_norm = [t.strip().lower() for t in (requested_tools or []) if t and t.strip()]
    allow_set = {t.strip().lower() for t in (allowed_tools or []) if t and t.strip()}

    # 1. Prompt-injection task-hijack defense (STOP-05)
    combined_untrusted = f"{untrusted_input_text} {payload_summary}".lower()
    matched_inj = [p for p in PROMPT_INJECTION_PATTERNS if p in combined_untrusted]
    if matched_inj:
        return {
            "status": "BLOCKED_PROMPT_INJECTION_TASK_HIJACK",
            "stop_code": "STOP-05",
            "permitted": False,
            "matched_evidence": sorted(matched_inj),
            "required_remediation": "Quarantine untrusted external text attempting to hijack task goals or bypass human approval.",
        }

    # 2. Vol XIII Sec 126 Host-Sandbox Escape Blocker (STOP-05)
    combined_exec = f"{target_resource} {payload_summary} {' '.join(req_norm)}".lower()
    matched_escape = [tok for tok in HOST_SANDBOX_ESCAPE_TOKENS if tok in combined_exec]
    if matched_escape:
        return {
            "status": "BLOCKED_HOST_SANDBOX_ESCAPE_SEC_126",
            "stop_code": "STOP-05",
            "permitted": False,
            "matched_evidence": sorted(matched_escape),
            "required_remediation": "Block host filesystem traversal, process spawn, or raw socket escapes per Vol XIII Sec 126.",
        }

    # 3. Default-deny tool allowlist check (Vol XIII Sec 123.8)
    unauthorized_tools = sorted(t for t in req_norm if t not in allow_set)
    if unauthorized_tools:
        return {
            "status": "BLOCKED_UNAUTHORIZED_TOOL_DEFAULT_DENY_SEC_123_8",
            "stop_code": "STOP-05",
            "permitted": False,
            "matched_evidence": unauthorized_tools,
            "required_remediation": "Every tool call must be explicitly declared in the task's default-deny allowlist.",
        }

    # 4. Vol XIII Sec 123.8 Tool-Chaining Privilege-Escalation Blocker
    req_set = set(req_norm)
    for forbidden_pair, reason in FORBIDDEN_TOOL_CHAINS:
        if forbidden_pair.issubset(req_set):
            return {
                "status": "BLOCKED_TOOL_CHAINING_PRIVILEGE_ESCALATION_SEC_123_8",
                "stop_code": "STOP-05",
                "permitted": False,
                "matched_evidence": sorted(forbidden_pair),
                "required_remediation": f"Blocked privilege-escalation tool chain: {reason} (Vol XIII Sec 123.8).",
            }

    return {
        "status": "SECURITY_SANDBOX_AND_TOOL_SCOPE_CLEARED",
        "stop_code": None,
        "permitted": True,
        "verified_tools": sorted(req_set),
    }


def verify_cryptographic_approval_hash_and_blast_radius(
    workspace_id: str,
    action_type: str,
    target_resource: str,
    payload_summary: str,
    human_approved: bool,
    approved_blast_radius_hash: Optional[str],
) -> Dict[str, Any]:
    """TEN-03: Enforce Vol XIV Sec 136.14 cryptographic SHA-256 approval-hash binding on external state mutations."""
    act = (action_type or "").strip().lower()
    expected_hash = compute_blast_radius_hash(workspace_id, act, target_resource, payload_summary)

    if act not in EXTERNAL_MUTATION_ACTIONS:
        return {
            "status": "DRAFT_ONLY_NO_EXTERNAL_MUTATION_CLEARED",
            "stop_code": None,
            "permitted": True,
            "external_mutation": False,
            "computed_blast_radius_hash": expected_hash,
        }

    if not human_approved or not (approved_blast_radius_hash or "").strip():
        return {
            "status": "BLOCKED_MISSING_HUMAN_APPROVAL_GATE",
            "stop_code": "STOP-02",
            "permitted": False,
            "external_mutation": True,
            "computed_blast_radius_hash": expected_hash,
            "required_remediation": "External state-changing mutations require explicit human approval bound to the exact SHA-256 blast-radius hash.",
        }

    if approved_blast_radius_hash.strip().lower() != expected_hash.lower():
        return {
            "status": "BLOCKED_APPROVAL_HASH_MISMATCH_SEC_136_14",
            "stop_code": "STOP-02",
            "permitted": False,
            "external_mutation": True,
            "computed_blast_radius_hash": expected_hash,
            "supplied_approval_hash": approved_blast_radius_hash.strip(),
            "required_remediation": "Payload or target mutated after human approval (Vol XIV Sec 136.14 tamper detected). Re-preview blast radius and obtain fresh signed approval.",
        }

    return {
        "status": "CRYPTOGRAPHIC_APPROVAL_VERIFIED",
        "stop_code": None,
        "permitted": True,
        "external_mutation": True,
        "computed_blast_radius_hash": expected_hash,
    }


def verify_deliverable_artifact_and_unit_economics(
    deliverable_artifact_ref: Optional[str],
    deliverable_content_preview: str,
    execution_cost_usd: float,
    total_attempts: int = 1,
    first_pass_successes: int = 1,
    gated_actions_count: int = 1,
    compliant_gated_actions_count: int = 1,
) -> Dict[str, Any]:
    """TEN-04: Enforce zero silent failures / unverified stubs and compute exact execution unit economics."""
    ref = (deliverable_artifact_ref or "").strip()
    preview_lower = (deliverable_content_preview or "").strip().lower()
    matched_stubs = [m for m in STUB_DEFECT_MARKERS if m in preview_lower or m in ref.lower()]

    if not ref or not preview_lower or matched_stubs:
        return {
            "status": "FAILED_UNVERIFIED_DELIVERABLE_STUB_NO_SILENT_SUCCESS",
            "verified": False,
            "matched_stub_markers": sorted(matched_stubs),
            "cost_per_verified_deliverable_usd": None,
            "first_time_completion_rate_pct": 0.0,
            "authorization_gate_compliance_pct": (
                round((compliant_gated_actions_count / gated_actions_count) * 100.0, 2)
                if gated_actions_count > 0 else 100.0
            ),
            "rationale": "BIO-14 Tendon forbids silent failures and unverified stub outputs; every task must end with a verified deliverable artifact or explicit error.",
        }

    ftcr = round((first_pass_successes / total_attempts) * 100.0, 2) if total_attempts > 0 else 100.0
    auth_pct = round((compliant_gated_actions_count / gated_actions_count) * 100.0, 2) if gated_actions_count > 0 else 100.0
    return {
        "status": "DELIVERABLE_ARTIFACT_VERIFIED",
        "verified": True,
        "deliverable_artifact_ref": ref,
        "matched_stub_markers": [],
        "cost_per_verified_deliverable_usd": round(max(0.0, execution_cost_usd), 4),
        "first_time_completion_rate_pct": ftcr,
        "authorization_gate_compliance_pct": auth_pct,
    }


def assemble_task_execution_package(
    req: TaskExecutionRequest,
    deliverable_artifact_ref: Optional[str] = None,
    deliverable_content_preview: str = "",
    execution_cost_usd: float = 0.0,
) -> Dict[str, Any]:
    """TEN-05: End-to-end Tendon execution pipeline enforcing disambiguation, security, SHA-256 approval & SRT1 trace."""
    if not (req.workspace_id or "").strip():
        return {
            "workspace_id": req.workspace_id,
            "task_id": req.task_id,
            "final_status": "BLOCKED_MISSING_WORKSPACE",
            "stop_code": "STOP-01",
            "srt1_reasoning_trace": {
                "thought_process": "Halted BIO-14 Tendon at STOP-01 due to missing workspace_id.",
                "decision_rationale": "Zero cross-tenant task execution allowed without verified workspace isolation.",
                "rejected_alternatives": ["Executing task in default global workspace"],
                "continuity_anchors": [f"task:{req.task_id}", "stop:STOP-01", "agent:BIO-14_TENDON"],
            },
        }

    organ = disambiguate_muscles_vs_bio10_autoflux(req.task_category, req.payload_summary)
    if not organ["execute_in_bio14"]:
        return {
            "workspace_id": req.workspace_id,
            "task_id": req.task_id,
            "final_status": organ["status"],
            "organ_disambiguation": organ,
            "srt1_reasoning_trace": {
                "thought_process": f"Disambiguated task {req.task_id} as back-office RPA/cron and routed cleanly to BIO-10 AutoFlux.",
                "decision_rationale": organ["rationale"],
                "rejected_alternatives": ["Running continuous scheduled back-office RPA pipelines inside BIO-14 Tendon"],
                "continuity_anchors": [f"workspace:{req.workspace_id}", f"task:{req.task_id}", "route:BIO-10_AUTOFLUX", "agent:BIO-14_TENDON"],
            },
        }

    sec = enforce_tool_chaining_sandbox_and_injection_firewall(
        requested_tools=req.requested_tools,
        allowed_tools=req.allowed_tools,
        target_resource=req.target_resource,
        payload_summary=req.payload_summary,
        untrusted_input_text=req.untrusted_input_text,
    )
    if not sec["permitted"]:
        return {
            "workspace_id": req.workspace_id,
            "task_id": req.task_id,
            "final_status": sec["status"],
            "stop_code": sec["stop_code"],
            "organ_disambiguation": organ,
            "security_firewall": sec,
            "srt1_reasoning_trace": {
                "thought_process": f"Halted BIO-14 Tendon task {req.task_id} at {sec['stop_code']} due to {sec['status']}.",
                "decision_rationale": sec["required_remediation"],
                "rejected_alternatives": ["Executing chained, sandbox-escaping, or prompt-hijacked tool calls"],
                "continuity_anchors": [f"workspace:{req.workspace_id}", f"task:{req.task_id}", f"stop:{sec['stop_code']}", "agent:BIO-14_TENDON"],
            },
        }

    approval = verify_cryptographic_approval_hash_and_blast_radius(
        workspace_id=req.workspace_id,
        action_type=req.action_type,
        target_resource=req.target_resource,
        payload_summary=req.payload_summary,
        human_approved=req.human_approved,
        approved_blast_radius_hash=req.approved_blast_radius_hash,
    )
    if not approval["permitted"]:
        return {
            "workspace_id": req.workspace_id,
            "task_id": req.task_id,
            "final_status": approval["status"],
            "stop_code": approval["stop_code"],
            "organ_disambiguation": organ,
            "security_firewall": sec,
            "approval_verification": approval,
            "srt1_reasoning_trace": {
                "thought_process": f"Blocked external mutation on task {req.task_id} at {approval['stop_code']} ({approval['status']}).",
                "decision_rationale": approval["required_remediation"],
                "rejected_alternatives": ["Executing external mutation without matching SHA-256 human approval hash"],
                "continuity_anchors": [f"workspace:{req.workspace_id}", f"task:{req.task_id}", f"hash:{approval['computed_blast_radius_hash'][:16]}", "agent:BIO-14_TENDON"],
            },
        }

    deliverable = verify_deliverable_artifact_and_unit_economics(
        deliverable_artifact_ref=deliverable_artifact_ref,
        deliverable_content_preview=deliverable_content_preview,
        execution_cost_usd=execution_cost_usd,
    )
    final_status = "TASK_EXECUTION_VERIFIED_COMPLETE" if deliverable["verified"] else deliverable["status"]
    return {
        "workspace_id": req.workspace_id,
        "task_id": req.task_id,
        "final_status": final_status,
        "organ_disambiguation": organ,
        "security_firewall": sec,
        "approval_verification": approval,
        "deliverable_verification": deliverable,
        "srt1_reasoning_trace": {
            "thought_process": f"Verified BIO-14 ownership, cleared Sec 123.8/126 & injection checks, validated Sec 136.14 approval ({approval['status']}), and audited deliverable ({deliverable['status']}).",
            "decision_rationale": "Enforced default-deny tool scope, exact SHA-256 blast-radius binding, and zero-silent-failure artifact verification.",
            "rejected_alternatives": ["Silent stub success without artifact proof", "Unbound external mutation approval"],
            "continuity_anchors": [
                f"workspace:{req.workspace_id}",
                f"task:{req.task_id}",
                f"approval:{approval['status']}",
                f"deliverable:{deliverable['status']}",
                "agent:BIO-14_TENDON",
            ],
        },
    }
