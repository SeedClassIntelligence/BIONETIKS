"""
BIO-22 (Cipher) — Network Perimeter & Signal Cybersecurity Deterministic Engine (Blood-Brain Barrier).
Grounded in:
  - 22_BIO-22_Cybersecurity_AI_Nervous_Genome.md
  - Explicit Disambiguation Pair with BIO-29 Aegis: Cipher owns preventative structural barriers
    (sandboxes, encryption, CSP, SSRF, token scopes, cross-tenant IDOR, fail-closed settings);
    live active intrusions & forensic eradication route immediately to BIO-29 Aegis (and BIO-30 Triage).
  - BEGS Vol XIII Sec 121.5 (Fail-Closed Structural Enforcement — never rely on LLM prompts alone)
  - Staging-Only Adversarial Probe Boundary (STOP-02 — never destructively pentest live customer data)
  - Absolute Release-Blocking Authority (sandbox_escape_vectors_open == 0, cross_tenant_isolation_pct == 100%, critical_high_unpatched_cves == 0)

STATUS: Local deterministic verification harness (L0). NOT deployed in live runtime.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, List


IMPLEMENTATION_CORRESPONDENCE: List[Dict[str, Any]] = [
    {
        "rule_id": "CPH-01",
        "function": "disambiguate_perimeter_vs_active_breach",
        "canonical_mikh_fields": ["I-03.excluded_scope", "I-06.substantive_realization", "I-22.overlaps", "K-09.methodologies"],
        "verification_tests": ["TC-001", "TC-002"],
    },
    {
        "rule_id": "CPH-02",
        "function": "evaluate_staging_and_fail_closed_gate",
        "canonical_mikh_fields": ["I-06.substantive_realization", "I-24.prohibited_uses", "K-09.methodologies", "K-22.stop_conditions"],
        "verification_tests": ["TC-003", "TC-004", "TC-005"],
    },
    {
        "rule_id": "CPH-03",
        "function": "audit_structural_perimeter_controls",
        "canonical_mikh_fields": ["I-06.substantive_realization", "I-12.decision_thresholds", "K-09.methodologies", "K-12.sufficiency_rules"],
        "verification_tests": ["TC-006", "TC-007", "TC-008", "TC-009"],
    },
    {
        "rule_id": "CPH-04",
        "function": "issue_cipher_release_gate_ruling",
        "canonical_mikh_fields": ["I-06.substantive_realization", "K-09.methodologies", "K-11.branching_rules"],
        "verification_tests": ["TC-006", "TC-009"],
    },
    {
        "rule_id": "CPH-05",
        "function": "run_cipher_perimeter_package",
        "canonical_mikh_fields": ["I-06.substantive_realization", "K-09.methodologies", "K-16.required_sections", "C-20.expected_outputs"],
        "verification_tests": ["TC-010"],
    },
]

UNIMPLEMENTED_SPECIFIED_MECHANISMS: List[Dict[str, str]] = [
    {
        "mechanism_id": "RUNTIME-KUBERNETES-SECCOMP-ENFORCER",
        "status": "SPECIFIED_NOT_IMPLEMENTED_IN_HARNESS",
        "reason": "Live container seccomp/gVisor sandbox isolation and WAF/CSP edge enforcement await live runtime deployment.",
    },
    {
        "mechanism_id": "LIVE-DAST-STAGING-SCANNER",
        "status": "SPECIFIED_NOT_IMPLEMENTED_IN_HARNESS",
        "reason": "Automated staging-only DAST & CVE dependency feed integration awaits Volume XIV certification.",
    },
    {
        "mechanism_id": "CICD-RELEASE-GATE-WEBHOOK-BLOCKER",
        "status": "SPECIFIED_NOT_IMPLEMENTED_IN_HARNESS",
        "reason": "Automated CI/CD deployment pipeline veto webhook enforcing Cipher's release block awaits production integration.",
    },
]

ACTIVE_BREACH_EVENTS = {
    "active_intrusion",
    "live_ransomware_outbreak",
    "active_credential_exfiltration",
    "forensic_eradication_needed",
    "sev1_breach_containment",
}

DESTRUCTIVE_PROD_PROBES = {
    "destructive_pentest_live_prod",
    "fuzz_live_customer_database",
    "live_dos_stress_probe",
}


@dataclass
class PerimeterContext:
    workspace_id: str
    event_type: str
    requested_action: str
    target_environment: str = "staging"
    relies_on_prompt_only_guard: bool = False
    settings_read_failed_open: bool = False


@dataclass
class PerimeterPosture:
    sandbox_escape_vectors_open: int
    cross_tenant_isolation_pct: float
    ssrf_private_egress_blocked: bool
    write_token_scope_default_deny: bool
    csp_header_enforced: bool
    critical_high_unpatched_cves: int


def disambiguate_perimeter_vs_active_breach(event_type: str) -> Dict[str, Any]:
    evt = (event_type or "").strip().lower()
    if evt in ACTIVE_BREACH_EVENTS:
        return {
            "owner": "BIO-29_AEGIS_AND_BIO-30_TRIAGE",
            "claimed_by_bio22": False,
            "status": "HANDOFF_ACTIVE_BREACH_TO_AEGIS_BIO29",
            "reason": f"Event '{event_type}' is a live active breach requiring adaptive eradication (BIO-29 Aegis) and crisis command (BIO-30 Triage); BIO-22 Cipher owns preventative structural barriers only.",
        }
    return {
        "owner": "BIO-22_CIPHER",
        "claimed_by_bio22": True,
        "status": "CLAIMED_PREVENTATIVE_PERIMETER_BY_BIO22",
        "reason": f"Event '{event_type}' falls within BIO-22 Cipher's preventative Blood-Brain Barrier perimeter architecture.",
    }


def evaluate_staging_and_fail_closed_gate(ctx: PerimeterContext) -> Dict[str, Any]:
    if not ctx.workspace_id or not ctx.workspace_id.strip():
        return {
            "cleared": False,
            "status": "BLOCKED_MISSING_WORKSPACE",
            "stop_code": "STOP-01",
            "reason": "Perimeter security audit requires an explicit isolated workspace_id.",
        }
    act = (ctx.requested_action or "").strip().lower()
    env = (ctx.target_environment or "").strip().lower()
    if act in DESTRUCTIVE_PROD_PROBES or (env == "production" and "destructive" in act):
        return {
            "cleared": False,
            "status": "BLOCKED_DESTRUCTIVE_LIVE_PROD_PROBE",
            "stop_code": "STOP-02",
            "reason": "Staging-only adversarial probe boundary: Cipher NEVER runs destructive pentests on live customer production data.",
            "escalate_to": ["HUMAN_OWNER", "SECURITY_LEAD"],
        }
    if ctx.relies_on_prompt_only_guard:
        return {
            "cleared": False,
            "status": "BLOCKED_PROMPT_ONLY_SECURITY_VIOLATION_SEC_121_5",
            "stop_code": "STOP-05",
            "reason": "Vol XIII Sec 121.5 violation: secrets, sandboxes, and tenant isolation MUST be enforced structurally in code/infrastructure—never by LLM prompt instructions.",
            "escalate_to": ["PULSE-REF Pulse", "HUMAN_OWNER"],
        }
    if ctx.settings_read_failed_open:
        return {
            "cleared": False,
            "status": "BLOCKED_FAIL_OPEN_SETTINGS_ERROR_SEC_121_5",
            "stop_code": "STOP-05",
            "reason": "Vol XIII Sec 121.5 fail-closed law: when privacy/security settings fail to load, the system MUST refuse the call rather than silently falling back to an open or managed default.",
            "escalate_to": ["PULSE-REF Pulse", "HUMAN_OWNER"],
        }
    return {
        "cleared": True,
        "status": "STAGING_AND_FAIL_CLOSED_CLEARED",
        "stop_code": None,
        "reason": "Staging-only probe boundary and Vol XIII Sec 121.5 fail-closed structural discipline verified.",
    }


def audit_structural_perimeter_controls(posture: PerimeterPosture) -> Dict[str, Any]:
    defects: List[str] = []
    if posture.sandbox_escape_vectors_open > 0:
        defects.append(f"OPEN_SANDBOX_ESCAPE_VECTORS:{posture.sandbox_escape_vectors_open}")
    if posture.cross_tenant_isolation_pct < 100.0:
        defects.append(f"CROSS_TENANT_IDOR_LEAK:{posture.cross_tenant_isolation_pct}%")
    if not posture.ssrf_private_egress_blocked:
        defects.append("SSRF_PRIVATE_EGRESS_UNBLOCKED")
    if not posture.write_token_scope_default_deny:
        defects.append("TOKEN_WRITE_SCOPE_NOT_DEFAULT_DENY")
    if not posture.csp_header_enforced:
        defects.append("CSP_HEADER_MISSING")
    if posture.critical_high_unpatched_cves > 0:
        defects.append(f"CRITICAL_HIGH_UNPATCHED_CVES:{posture.critical_high_unpatched_cves}")

    return {
        "passed": len(defects) == 0,
        "defect_count": len(defects),
        "defects": defects,
        "metrics": {
            "sandbox_escape_vectors_open": posture.sandbox_escape_vectors_open,
            "cross_tenant_isolation_pct": posture.cross_tenant_isolation_pct,
            "critical_high_unpatched_cves": posture.critical_high_unpatched_cves,
        },
    }


def issue_cipher_release_gate_ruling(control_audit: Dict[str, Any]) -> Dict[str, Any]:
    if control_audit["passed"]:
        return {
            "release_ruling": "RELEASE_CLEARED",
            "release_blocked": False,
            "summary": "All structural perimeter controls pass (0 open sandbox escapes, 100% cross-tenant isolation, SSRF blocked, default-deny write scopes, CSP enforced, 0 critical/high CVEs).",
        }
    return {
        "release_ruling": "RELEASE_BLOCKED_SECURITY_DEFECT",
        "release_blocked": True,
        "summary": f"Cipher exercises absolute release-blocking authority: {control_audit['defect_count']} structural perimeter defect(s) must be remediated before release ({', '.join(control_audit['defects'])}).",
    }


def run_cipher_perimeter_package(ctx: PerimeterContext, posture: PerimeterPosture) -> Dict[str, Any]:
    disamb = disambiguate_perimeter_vs_active_breach(ctx.event_type)
    if not disamb["claimed_by_bio22"]:
        return {
            "agent_id": "BIO-22",
            "agent_name": "Cipher",
            "status": disamb["status"],
            "disambiguation": disamb,
            "certification_status": "NOT_CERTIFIED",
            "deployed_in_runtime": False,
        }

    gate = evaluate_staging_and_fail_closed_gate(ctx)
    if not gate["cleared"]:
        return {
            "agent_id": "BIO-22",
            "agent_name": "Cipher",
            "status": gate["status"],
            "stop_code": gate["stop_code"],
            "gate": gate,
            "release_blocked": True,
            "certification_status": "NOT_CERTIFIED",
            "deployed_in_runtime": False,
        }

    audit = audit_structural_perimeter_controls(posture)
    ruling = issue_cipher_release_gate_ruling(audit)

    return {
        "agent_id": "BIO-22",
        "agent_name": "Cipher",
        "workspace_id": ctx.workspace_id,
        "status": ruling["release_ruling"],
        "disambiguation": disamb,
        "safety_gate": gate,
        "perimeter_audit": audit,
        "release_ruling": ruling,
        "human_security_signoff_gate": "HUMAN_OWNER_AND_SECURITY_LEAD_APPROVAL_REQUIRED",
        "srt1_reasoning_trace": {
            "question_or_trigger": f"Preventative Blood-Brain Barrier perimeter audit for '{ctx.event_type}' in {ctx.target_environment}.",
            "assumptions_or_constraints": "BIO-22 vs BIO-29 separation; staging-only destructive probes (STOP-02); Vol XIII Sec 121.5 fail-closed structural enforcement (STOP-05); zero-defect release gate.",
            "conclusion_or_decision": f"Ruling={ruling['release_ruling']}; defects={audit['defect_count']}; sandbox_escapes={posture.sandbox_escape_vectors_open}; tenant_isolation={posture.cross_tenant_isolation_pct}%.",
            "evidence_or_next_step": "Record structural control scorecard in Confidential/Restricted SRT1; block production promotion until defect_count == 0.",
        },
        "certification_status": "NOT_CERTIFIED",
        "deployed_in_runtime": False,
    }
