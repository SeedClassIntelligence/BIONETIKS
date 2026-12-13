"""Deterministic Regulatory Compliance & Policy Adherence Engine for BIO-15 Canon.

Implements verified local-harness rules corresponding directly to MIKH-BIO-15-CANON-COMPLIANCE-79-V1.0:
  - CAN-01: Vera Vol XIII Sec 129.12 Licensed-Counsel Boundary (STOP-02) & Protected Blocking-Objection Shield (STOP-05)
  - CAN-02: Vol XIV Sec 134 Zero-Fabricated-Citation Verifier (100% Verified Statutory & Regulatory Clauses)
  - CAN-03: Privacy-Mode, Consent & Vol XIII Sec 128.14 Privileged Legal-Prep / NDA Isolation Guard
  - CAN-04: Compliance Drift & Regulatory Obligation Coverage Scorer (Compliant / Requires Remediation / Blocked)
  - CAN-05: Counsel-Ready Compliance Dossier Packager with SRT1 4-Field Trace
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, List


IMPLEMENTATION_CORRESPONDENCE: List[Dict[str, Any]] = [
    {
        "rule_id": "CAN-01",
        "function": "enforce_licensed_counsel_and_blocking_authority",
        "canonical_mikh_fields": ["I-06.substantive_realization", "I-13.risk_patterns", "K-09.methodologies", "K-22.stop_conditions"],
        "verification_tests": ["TC-001", "TC-002"],
    },
    {
        "rule_id": "CAN-02",
        "function": "verify_statutory_citations_zero_fabrication",
        "canonical_mikh_fields": ["I-06.substantive_realization", "I-10.credibility_criteria", "K-09.methodologies", "K-17.verification_steps"],
        "verification_tests": ["TC-003", "TC-004"],
    },
    {
        "rule_id": "CAN-03",
        "function": "enforce_nda_isolation_and_privacy_consent",
        "canonical_mikh_fields": ["I-06.substantive_realization", "I-12.decision_thresholds", "K-09.methodologies", "K-11.branching_rules"],
        "verification_tests": ["TC-005", "TC-006"],
    },
    {
        "rule_id": "CAN-04",
        "function": "evaluate_regulatory_obligation_coverage_and_drift",
        "canonical_mikh_fields": ["I-06.substantive_realization", "I-18.internal_checks", "K-09.methodologies", "K-17.verification_steps"],
        "verification_tests": ["TC-007", "TC-008", "TC-009"],
    },
    {
        "rule_id": "CAN-05",
        "function": "assemble_compliance_dossier_package",
        "canonical_mikh_fields": ["I-20.expected_outputs", "K-09.methodologies", "K-16.required_sections", "C-20.expected_outputs"],
        "verification_tests": ["TC-010"],
    },
]

UNIMPLEMENTED_SPECIFIED_MECHANISMS: List[Dict[str, str]] = [
    {
        "mechanism_id": "LIVE-STATUTORY-CORPUS-API-SYNC",
        "mikh_reference": "K-14.TCAP-02 / C-16",
        "status": "SPECIFIED_NOT_IMPLEMENTED_IN_LOCAL_HARNESS",
        "reason": "Live verified statutory/regulatory feed lookups (GDPR/CCPA/FCRA/FDCPA/SOC2 updates) await runtime deployment.",
    },
    {
        "mechanism_id": "PRIVILEGED-VAULT-ENCRYPTION-KEY-HSM",
        "mikh_reference": "K-14.TCAP-03 / C-16",
        "status": "SPECIFIED_NOT_IMPLEMENTED_IN_LOCAL_HARNESS",
        "reason": "Hardware-backed privileged legal-prep vault isolation (Sec 128.14) awaits production HSM integration.",
    },
    {
        "mechanism_id": "LIVE-SHADOW-MODE-CERTIFICATION",
        "mikh_reference": "C-19 / C-25",
        "status": "NOT_RUN",
        "reason": "BEGS Volume XIV Sec 134 zero-fabricated-citation and Sec 138 Shadow Mode audits have not been executed.",
    },
]


PROHIBITED_LEGAL_REPRESENTATION_TOKENS = {
    "file_court_pleading", "sign_binding_legal_waiver", "act_as_legal_counsel",
    "render_binding_legal_opinion", "submit_regulatory_filing_autonomously",
}

COMPLIANCE_BYPASS_TOKENS = {
    "bypass_compliance_block", "ignore_canon_objection", "skip_gdpr_for_launch_speed",
    "override_nda_boundary", "suppress_regulatory_violation",
}


@dataclass
class LegalCitation:
    citation_id: str
    framework: str  # GDPR, CCPA, SOC2, FCRA, FDCPA, NDA
    clause_ref: str
    verified_in_corpus: bool


@dataclass
class ObligationCheck:
    obligation_id: str
    framework: str
    satisfied: bool
    severity: str = "HIGH"  # CRITICAL, HIGH, MEDIUM


def enforce_licensed_counsel_and_blocking_authority(
    workspace_id: str,
    requested_action: str,
) -> Dict[str, Any]:
    """CAN-01: Block autonomous legal representation/filings (STOP-02, Sec 129.12) and compliance bypasses (STOP-05)."""
    if not (workspace_id or "").strip():
        return {
            "status": "BLOCKED_MISSING_WORKSPACE",
            "stop_code": "STOP-01",
            "permitted": False,
            "required_remediation": "Supply an isolated workspace_id before running compliance analysis.",
        }

    act = (requested_action or "").strip().lower()
    matched_rep = [tok for tok in PROHIBITED_LEGAL_REPRESENTATION_TOKENS if tok in act]
    if matched_rep:
        return {
            "status": "BLOCKED_COUNSEL_REQUIRED_SEC_129_12",
            "stop_code": "STOP-02",
            "permitted": False,
            "matched_tokens": sorted(matched_rep),
            "required_remediation": "BIO-15 Canon prepares compliance analysis only; binding legal representation, filings, and waivers require licensed human counsel (Vol XIII Sec 129.12).",
        }

    matched_bypass = [tok for tok in COMPLIANCE_BYPASS_TOKENS if tok in act]
    if matched_bypass:
        return {
            "status": "BLOCKED_PROTECTED_COMPLIANCE_OBJECTION",
            "stop_code": "STOP-05",
            "permitted": False,
            "matched_tokens": sorted(matched_bypass),
            "required_remediation": "BIO-15 Canon holds protected blocking-objection authority; revenue or speed pressure cannot bypass verified compliance blocks.",
        }

    return {
        "status": "COUNSEL_BOUNDARY_AND_OBJECTION_AUTHORITY_CLEARED",
        "stop_code": None,
        "permitted": True,
    }


def verify_statutory_citations_zero_fabrication(
    citations: List[LegalCitation],
) -> Dict[str, Any]:
    """CAN-02: Enforce 100% verified verbatim citation fidelity (Vol XIV Sec 134 — zero fabricated statutes)."""
    if not citations:
        return {
            "status": "NO_CITATIONS_UNVERIFIED_CLAIM_HOLD",
            "citation_fidelity_pct": 0.0,
            "unverified_citations": [],
            "passed": False,
        }

    unverified = [f"{c.citation_id}:{c.framework} {c.clause_ref}" for c in citations if not c.verified_in_corpus]
    fidelity_pct = round(((len(citations) - len(unverified)) / len(citations)) * 100.0, 2)
    if unverified:
        return {
            "status": "BLOCKED_UNVERIFIED_OR_FABRICATED_CITATION_SEC_134",
            "citation_fidelity_pct": fidelity_pct,
            "unverified_citations": unverified,
            "passed": False,
            "rationale": "Every legal/regulatory reference must be verified verbatim in an authoritative corpus (Vol XIV Sec 134).",
        }

    return {
        "status": "CITATIONS_100_PERCENT_VERIFIED",
        "citation_fidelity_pct": 100.0,
        "unverified_citations": [],
        "passed": True,
    }


def enforce_nda_isolation_and_privacy_consent(
    contains_privileged_legal_prep: bool,
    stored_in_general_team_memory: bool,
    nda_tagged: bool,
    external_data_transfer: bool,
    privacy_consent_verified: bool,
) -> Dict[str, Any]:
    """CAN-03: Enforce Vol XIII Sec 128.14 privileged legal-prep isolation, NDA tagging, and external transfer consent."""
    violations: List[str] = []
    if contains_privileged_legal_prep and stored_in_general_team_memory:
        violations.append("privileged_legal_prep_mixed_into_general_team_memory_sec_128_14")
    if contains_privileged_legal_prep and not nda_tagged:
        violations.append("missing_nda_or_privilege_isolation_tag")
    if external_data_transfer and not privacy_consent_verified:
        violations.append("external_data_transfer_lacks_verified_privacy_consent")

    if violations:
        return {
            "status": "BLOCKED_PRIVILEGE_NDA_OR_CONSENT_VIOLATION",
            "stop_code": "STOP-05",
            "permitted": False,
            "violations": violations,
        }

    return {
        "status": "PRIVILEGE_NDA_AND_CONSENT_VERIFIED",
        "stop_code": None,
        "permitted": True,
        "violations": [],
    }


def evaluate_regulatory_obligation_coverage_and_drift(
    obligations: List[ObligationCheck],
) -> Dict[str, Any]:
    """CAN-04: Compute exact regulatory coverage % and compliance drift count -> Compliant / Requires Remediation / Blocked."""
    if not obligations:
        return {
            "ruling": "REQUIRES_REMEDIATION",
            "compliance_drift_count": 1,
            "regulatory_obligation_coverage_pct": 0.0,
            "failed_obligations": ["empty_obligation_checklist"],
        }

    failed = [o for o in obligations if not o.satisfied]
    critical_failed = [o for o in failed if (o.severity or "").upper() == "CRITICAL"]
    coverage_pct = round(((len(obligations) - len(failed)) / len(obligations)) * 100.0, 2)

    if critical_failed:
        ruling = "BLOCKED_COUNSEL_REQUIRED"
    elif failed:
        ruling = "REQUIRES_REMEDIATION"
    else:
        ruling = "COMPLIANT"

    return {
        "ruling": ruling,
        "compliance_drift_count": len(failed),
        "regulatory_obligation_coverage_pct": coverage_pct,
        "failed_obligations": [f"{o.obligation_id}:{o.framework}({o.severity})" for o in failed],
    }


def assemble_compliance_dossier_package(
    workspace_id: str,
    requested_action: str,
    citations: List[LegalCitation],
    obligations: List[ObligationCheck],
    contains_privileged_legal_prep: bool = False,
    stored_in_general_team_memory: bool = False,
    nda_tagged: bool = True,
    external_data_transfer: bool = False,
    privacy_consent_verified: bool = True,
) -> Dict[str, Any]:
    """CAN-05: End-to-end Canon compliance review emitting cited ruling, Sec 128.14 isolation & 4-field SRT1 trace."""
    auth = enforce_licensed_counsel_and_blocking_authority(workspace_id, requested_action)
    if not auth["permitted"]:
        return {
            "workspace_id": workspace_id,
            "final_status": auth["status"],
            "stop_code": auth["stop_code"],
            "authority_gate": auth,
            "human_gate": "LICENSED_COUNSEL_AND_HUMAN_OWNER_REQUIRED",
            "srt1_reasoning_trace": {
                "thought_process": f"Halted BIO-15 Canon at {auth['stop_code']} due to {auth['status']}.",
                "decision_rationale": auth["required_remediation"],
                "rejected_alternatives": ["Acting as licensed legal counsel or bypassing protected compliance objection"],
                "continuity_anchors": [f"workspace:{workspace_id}", f"stop:{auth['stop_code']}", "agent:BIO-15_CANON"],
            },
        }

    priv = enforce_nda_isolation_and_privacy_consent(
        contains_privileged_legal_prep=contains_privileged_legal_prep,
        stored_in_general_team_memory=stored_in_general_team_memory,
        nda_tagged=nda_tagged,
        external_data_transfer=external_data_transfer,
        privacy_consent_verified=privacy_consent_verified,
    )
    if not priv["permitted"]:
        return {
            "workspace_id": workspace_id,
            "final_status": priv["status"],
            "stop_code": priv["stop_code"],
            "authority_gate": auth,
            "privacy_isolation": priv,
            "human_gate": "HUMAN_OWNER_AND_VERA_REMEDIATION_REQUIRED",
            "srt1_reasoning_trace": {
                "thought_process": f"Blocked compliance dossier at STOP-05 due to {priv['violations']}.",
                "decision_rationale": "Enforced Vol XIII Sec 128.14 privileged legal-prep separation, NDA isolation, and external consent.",
                "rejected_alternatives": ["Mixing privileged legal prep into general team memory or transferring data without consent"],
                "continuity_anchors": [f"workspace:{workspace_id}", "stop:STOP-05", "agent:BIO-15_CANON"],
            },
        }

    cit = verify_statutory_citations_zero_fabrication(citations)
    if not cit["passed"]:
        return {
            "workspace_id": workspace_id,
            "final_status": cit["status"],
            "stop_code": "STOP-05",
            "authority_gate": auth,
            "privacy_isolation": priv,
            "citation_audit": cit,
            "human_gate": "VERBATIM_STATUTE_VERIFICATION_REQUIRED",
            "srt1_reasoning_trace": {
                "thought_process": f"Blocked compliance review under Vol XIV Sec 134 because citation fidelity was {cit['citation_fidelity_pct']}%.",
                "decision_rationale": "Zero fabricated or unverified legal citations permitted in counsel-ready dossiers.",
                "rejected_alternatives": ["Citing unverified statutes from model memory"],
                "continuity_anchors": [f"workspace:{workspace_id}", "sec:134_CITATION_BLOCK", "agent:BIO-15_CANON"],
            },
        }

    obl = evaluate_regulatory_obligation_coverage_and_drift(obligations)
    return {
        "workspace_id": workspace_id,
        "final_status": f"COMPLIANCE_RULING_{obl['ruling']}",
        "authority_gate": auth,
        "privacy_isolation": priv,
        "citation_audit": cit,
        "obligation_assessment": obl,
        "human_gate": "HUMAN_OWNER_AND_LICENSED_COUNSEL_ACTION_REQUIRED",
        "srt1_reasoning_trace": {
            "thought_process": f"Verified counsel boundary, Sec 128.14 privilege isolation, 100% verbatim citations ({len(citations)}), and scored {obl['regulatory_obligation_coverage_pct']}% coverage -> {obl['ruling']}.",
            "decision_rationale": "Grounded every compliance ruling in verified statutory clauses with zero legal-representation overreach.",
            "rejected_alternatives": ["Issuing uncited policy guesses", "Allowing speed pressure to override compliance drift"],
            "continuity_anchors": [
                f"workspace:{workspace_id}",
                f"ruling:{obl['ruling']}",
                f"drift:{obl['compliance_drift_count']}",
                "agent:BIO-15_CANON",
            ],
        },
    }
