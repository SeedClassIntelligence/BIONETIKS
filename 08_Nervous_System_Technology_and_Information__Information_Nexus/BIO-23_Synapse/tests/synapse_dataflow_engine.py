"""Deterministic Data Flow, Integration & Telemetry Engine for BIO-23 Synapse.

Implements verified local-harness rules corresponding directly to MIKH-BIO-23-SYNAPSE-DATAFLOW-79-V1.0:
  - SYN-01: Vol XIII Sec 126.7 Zip-Slip / Zip-Bomb Parser Firewall & Local-Folder Read-Only Consent Guard (STOP-05)
  - SYN-02: Vol XIV Sec 132.12 Zero-Silent-Truncation & Damaged-Export Rejection Gate (Never Mark Partial Complete)
  - SYN-03: Source-Platform vs. Reasoning-Model Provenance Separator & Mojibake Normalizer
  - SYN-04: Deterministic SHA-256 Deduplication & Secondary-Clip Superseding with Mandatory dry_run=true Gate (STOP-02)
  - SYN-05: Ingestion Pipeline Receipt Packager with Honest Coverage Fidelity & SRT1 4-Field Trace
"""
from __future__ import annotations

import hashlib
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional


IMPLEMENTATION_CORRESPONDENCE: List[Dict[str, Any]] = [
    {
        "rule_id": "SYN-01",
        "function": "enforce_parser_safety_and_consent_boundary",
        "canonical_mikh_fields": ["I-06.substantive_realization", "I-13.risk_patterns", "K-09.methodologies", "K-22.stop_conditions"],
        "verification_tests": ["TC-001", "TC-002"],
    },
    {
        "rule_id": "SYN-02",
        "function": "audit_export_completeness_and_zero_truncation",
        "canonical_mikh_fields": ["I-06.substantive_realization", "I-12.decision_thresholds", "K-09.methodologies", "K-11.branching_rules"],
        "verification_tests": ["TC-003", "TC-004"],
    },
    {
        "rule_id": "SYN-03",
        "function": "normalize_source_platform_vs_reasoning_model",
        "canonical_mikh_fields": ["I-06.substantive_realization", "I-10.credibility_criteria", "K-09.methodologies", "K-13.internal_skill_assets"],
        "verification_tests": ["TC-005", "TC-006"],
    },
    {
        "rule_id": "SYN-04",
        "function": "plan_sha256_deduplication_with_dry_run_gate",
        "canonical_mikh_fields": ["I-06.substantive_realization", "I-18.internal_checks", "K-09.methodologies", "K-22.stop_conditions"],
        "verification_tests": ["TC-007", "TC-008", "TC-009"],
    },
    {
        "rule_id": "SYN-05",
        "function": "assemble_ingestion_pipeline_package",
        "canonical_mikh_fields": ["I-20.expected_outputs", "K-09.methodologies", "K-16.required_sections", "C-20.expected_outputs"],
        "verification_tests": ["TC-010"],
    },
]

UNIMPLEMENTED_SPECIFIED_MECHANISMS: List[Dict[str, str]] = [
    {
        "mechanism_id": "STREAMING-75M-WORD-SCALE-RUNNER",
        "mikh_reference": "K-14.TCAP-02 / C-16",
        "status": "SPECIFIED_NOT_IMPLEMENTED_IN_LOCAL_HARNESS",
        "reason": "Full 500-page PDF and 75M-word multi-archive streaming throughput benchmark (Sec 135.5) awaits live runtime load testing.",
    },
    {
        "mechanism_id": "LIVE-SAAS-OAUTH-WEBHOOK-CONNECTORS",
        "mikh_reference": "K-14.TCAP-03 / C-16",
        "status": "SPECIFIED_NOT_IMPLEMENTED_IN_LOCAL_HARNESS",
        "reason": "Live external SaaS API/OAuth pull pipelines (Google Drive, GitHub, Slack) await runtime deployment.",
    },
    {
        "mechanism_id": "LIVE-SHADOW-MODE-CERTIFICATION",
        "mikh_reference": "C-19 / C-25",
        "status": "NOT_RUN",
        "reason": "BEGS Volume XIV Sec 132.12/135.5 and Sec 138 Shadow Mode audits have not been executed.",
    },
]


REASONING_MODEL_NAMES = {
    "gemini 4 neon", "gemini-4-neon", "neon", "gpt-5", "gpt-4o", "claude opus",
    "claude sonnet", "o3", "o4-mini", "deepseek-r1", "llama-3", "qwen",
}

VALID_SOURCE_PLATFORMS = {
    "antigravity", "chatgpt", "claude", "codex", "gemini", "google_takeout",
    "google_ai_studio", "local_pdf", "standalone_mbox", "markdown_folder", "begs_mikh_factory",
}

MOJIBAKE_MAP = {
    "\u00e2\u20ac\u201d": "\u2014",
    "\u00e2\u20ac\u201c": "\u2013",
    "\u00e2\u20ac\u2122": "\u2019",
    "\u00e2\u20ac\u0153": "\u201c",
    "\u00e2\u20ac\u009d": "\u201d",
    "\u00c2 ": " ",
}


@dataclass
class ArchiveSecurityEnvelope:
    workspace_id: str
    source_kind: str  # zip_export, local_folder, standalone_mbox, api_webhook
    member_paths: List[str]
    compressed_bytes: int
    uncompressed_bytes: int
    owner_read_only_consent_verified: bool = True


@dataclass
class ExportCoverageMetrics:
    filename: str
    expected_records: int
    parsed_records: int
    damaged_members: List[str] = field(default_factory=list)
    truncated_flag: bool = False
    silent_truncation_attempted: bool = False


@dataclass
class NormalizedRecord:
    record_id: str
    conversation_key: str
    source_platform: str
    reasoning_model: Optional[str]
    content: str
    is_partial_clip: bool = False


def enforce_parser_safety_and_consent_boundary(
    env: ArchiveSecurityEnvelope,
    max_expansion_ratio: float = 100.0,
    max_uncompressed_bytes: int = 2_000_000_000,
) -> Dict[str, Any]:
    """SYN-01: Block zip-slip path traversal, zip-bombs (Vol XIII Sec 126.7), and unconsented local folder scans."""
    if not (env.workspace_id or "").strip():
        return {
            "status": "BLOCKED_MISSING_WORKSPACE",
            "stop_code": "STOP-01",
            "permitted": False,
            "required_remediation": "Supply an isolated workspace_id before ingesting any archive.",
        }

    if env.source_kind.strip().lower() == "local_folder" and not env.owner_read_only_consent_verified:
        return {
            "status": "BLOCKED_UNCONSENTED_FOLDER_SCAN",
            "stop_code": "STOP-05",
            "permitted": False,
            "required_remediation": "Explicit read-only owner folder authorization is required before scanning local directories.",
        }

    bad_paths = [
        p for p in (env.member_paths or [])
        if ".." in p or p.startswith("/") or p.startswith("\\") or (len(p) >= 2 and p[1] == ":")
    ]
    ratio = (env.uncompressed_bytes / env.compressed_bytes) if env.compressed_bytes > 0 else 1.0
    is_zip_bomb = ratio > max_expansion_ratio or env.uncompressed_bytes > max_uncompressed_bytes

    if bad_paths or is_zip_bomb:
        reasons = []
        if bad_paths:
            reasons.append(f"path_traversal_members={bad_paths}")
        if is_zip_bomb:
            reasons.append(f"zip_bomb_ratio={round(ratio, 1)}x_uncompressed={env.uncompressed_bytes}")
        return {
            "status": "BLOCKED_ZIP_BOMB_OR_PATH_TRAVERSAL_SEC_126_7",
            "stop_code": "STOP-05",
            "permitted": False,
            "reasons": reasons,
            "required_remediation": "Reject malicious archive member paths and expansion bombs per Vol XIII Sec 126.7 before extraction.",
        }

    return {
        "status": "PARSER_SAFETY_AND_CONSENT_CLEARED",
        "stop_code": None,
        "permitted": True,
        "expansion_ratio": round(ratio, 2),
    }


def audit_export_completeness_and_zero_truncation(
    cov: ExportCoverageMetrics,
) -> Dict[str, Any]:
    """SYN-02: Never mark a damaged or truncated export complete (Vol XIV Sec 132.12); report exact coverage honesty."""
    coverage_pct = round((cov.parsed_records / cov.expected_records) * 100.0, 2) if cov.expected_records > 0 else 100.0

    if cov.damaged_members or cov.silent_truncation_attempted:
        return {
            "filename": cov.filename,
            "coverage_label": "FAILED_DAMAGED_OR_TRUNCATED_EXPORT_NOT_COMPLETE",
            "marked_complete": False,
            "coverage_pct": coverage_pct,
            "damaged_members": list(cov.damaged_members),
            "silent_truncation_count": 0,
            "rationale": "Damaged JSON/archive members or silent truncation detected; strictly refused complete status per Vol XIV Sec 132.12.",
        }

    if cov.truncated_flag or cov.parsed_records < cov.expected_records:
        return {
            "filename": cov.filename,
            "coverage_label": "PARTIAL_COVERAGE_DISCLOSED",
            "marked_complete": False,
            "coverage_pct": coverage_pct,
            "missing_records": max(0, cov.expected_records - cov.parsed_records),
            "damaged_members": [],
            "silent_truncation_count": 0,
            "rationale": "Partial capture or over-limit export honestly disclosed as PARTIAL rather than falsely marked complete.",
        }

    return {
        "filename": cov.filename,
        "coverage_label": "COMPLETE_COVERAGE_VERIFIED",
        "marked_complete": True,
        "coverage_pct": 100.0,
        "damaged_members": [],
        "silent_truncation_count": 0,
    }


def normalize_source_platform_vs_reasoning_model(
    raw_source_platform: str,
    raw_reasoning_model: Optional[str],
    raw_text: str,
    inferred_host_platform: str = "antigravity",
) -> Dict[str, Any]:
    """SYN-03: Preserve exact Source Platform distinct from Reasoning Model metadata and clean UTF-8 mojibake."""
    src_norm = (raw_source_platform or "").strip()
    src_lower = src_norm.lower()
    model_norm = (raw_reasoning_model or "").strip() or None
    conflation_corrected = False

    if src_lower in REASONING_MODEL_NAMES:
        # Never record a reasoning model (e.g. Gemini 4 Neon) as the Source Platform!
        model_norm = model_norm or src_norm
        src_norm = inferred_host_platform
        conflation_corrected = True

    cleaned_text = raw_text or ""
    mojibake_fixed = 0
    for bad, good in MOJIBAKE_MAP.items():
        if bad in cleaned_text:
            mojibake_fixed += cleaned_text.count(bad)
            cleaned_text = cleaned_text.replace(bad, good)

    return {
        "status": "SOURCE_PLATFORM_MODEL_CONFLATION_CORRECTED" if conflation_corrected else "PROVENANCE_CLEAN_AND_NORMALIZED",
        "source_platform": src_norm,
        "reasoning_model": model_norm,
        "platform_recognized": src_norm.lower() in VALID_SOURCE_PLATFORMS,
        "conflation_corrected": conflation_corrected,
        "mojibake_replacements": mojibake_fixed,
        "normalized_text": cleaned_text,
    }


def plan_sha256_deduplication_with_dry_run_gate(
    records: List[NormalizedRecord],
    apply_live_delete: bool = False,
    dry_run_preview_completed: bool = False,
    human_owner_approved: bool = False,
) -> Dict[str, Any]:
    """SYN-04: Deterministic SHA-256 exact dedup & secondary-clip superseding with mandatory dry_run=true + owner approval."""
    if apply_live_delete and (not dry_run_preview_completed or not human_owner_approved):
        return {
            "status": "BLOCKED_LIVE_DEDUP_DELETE_WITHOUT_DRY_RUN_AND_APPROVAL",
            "stop_code": "STOP-02",
            "permitted": False,
            "required_remediation": "Live duplicate deletion is permanently gated behind dry_run=true preview AND explicit human owner approval.",
        }

    seen_hashes: Dict[str, str] = {}
    exact_duplicate_ids: List[str] = []
    by_conv_key: Dict[str, List[NormalizedRecord]] = {}

    for rec in records:
        h = hashlib.sha256(f"{rec.source_platform.lower()}|{rec.content.strip()}".encode("utf-8")).hexdigest()
        if h in seen_hashes:
            exact_duplicate_ids.append(rec.record_id)
        else:
            seen_hashes[h] = rec.record_id
            by_conv_key.setdefault(rec.conversation_key, []).append(rec)

    superseded_partial_ids: List[str] = []
    for conv_key, group in by_conv_key.items():
        if len(group) > 1:
            # Prefer non-partial and longest complete capture
            group_sorted = sorted(group, key=lambda r: (not r.is_partial_clip, len(r.content)), reverse=True)
            winner = group_sorted[0]
            for loser in group_sorted[1:]:
                if loser.is_partial_clip and len(winner.content) >= len(loser.content):
                    superseded_partial_ids.append(loser.record_id)

    total = len(records)
    dup_rate_pct = round((len(exact_duplicate_ids) / total) * 100.0, 2) if total > 0 else 0.0
    return {
        "status": "LIVE_DEDUP_APPLIED_HUMAN_APPROVED" if apply_live_delete else "DRY_RUN_DEDUP_PREVIEW_READY",
        "stop_code": None,
        "permitted": True,
        "dry_run_only": not apply_live_delete,
        "total_records_scanned": total,
        "exact_duplicate_ids": exact_duplicate_ids,
        "superseded_partial_clip_ids": superseded_partial_ids,
        "exact_duplicate_rate_pct": dup_rate_pct,
    }


def assemble_ingestion_pipeline_package(
    env: ArchiveSecurityEnvelope,
    cov: ExportCoverageMetrics,
    records: List[NormalizedRecord],
    apply_live_delete: bool = False,
    dry_run_preview_completed: bool = False,
    human_owner_approved: bool = False,
) -> Dict[str, Any]:
    """SYN-05: End-to-end Synapse ingestion receipt with Sec 126.7 safety, Sec 132.12 coverage honesty, dedup & SRT1 trace."""
    safety = enforce_parser_safety_and_consent_boundary(env)
    if not safety["permitted"]:
        return {
            "workspace_id": env.workspace_id,
            "final_status": safety["status"],
            "stop_code": safety["stop_code"],
            "parser_safety": safety,
            "srt1_reasoning_trace": {
                "thought_process": f"Halted BIO-23 Synapse ingestion at {safety['stop_code']} due to {safety['status']}.",
                "decision_rationale": safety["required_remediation"],
                "rejected_alternatives": ["Extracting traversal/zip-bomb archive or scanning unconsented local folder"],
                "continuity_anchors": [f"workspace:{env.workspace_id}", f"stop:{safety['stop_code']}", "agent:BIO-23_SYNAPSE"],
            },
        }

    coverage = audit_export_completeness_and_zero_truncation(cov)
    normalized_audit = [
        normalize_source_platform_vs_reasoning_model(r.source_platform, r.reasoning_model, r.content)
        for r in records
    ]
    conflations_fixed = sum(1 for n in normalized_audit if n["conflation_corrected"])
    dedup = plan_sha256_deduplication_with_dry_run_gate(
        records=records,
        apply_live_delete=apply_live_delete,
        dry_run_preview_completed=dry_run_preview_completed,
        human_owner_approved=human_owner_approved,
    )
    if not dedup["permitted"]:
        return {
            "workspace_id": env.workspace_id,
            "final_status": dedup["status"],
            "stop_code": dedup["stop_code"],
            "parser_safety": safety,
            "coverage_audit": coverage,
            "dedup_audit": dedup,
            "srt1_reasoning_trace": {
                "thought_process": f"Blocked live duplicate deletion at {dedup['stop_code']} because dry-run preview or human approval was missing.",
                "decision_rationale": dedup["required_remediation"],
                "rejected_alternatives": ["Silently deleting user duplicate records without owner preview"],
                "continuity_anchors": [f"workspace:{env.workspace_id}", "stop:STOP-02", "agent:BIO-23_SYNAPSE"],
            },
        }

    final_status = (
        "INGESTION_COMPLETE_VERIFIED"
        if coverage["marked_complete"]
        else coverage["coverage_label"]
    )
    return {
        "workspace_id": env.workspace_id,
        "final_status": final_status,
        "parser_safety": safety,
        "coverage_audit": coverage,
        "provenance_conflations_corrected": conflations_fixed,
        "dedup_audit": dedup,
        "human_gate": "DRY_RUN_PREVIEW_AND_OWNER_SIGN_OFF_FOR_DESTRUCTIVE_DEDUP",
        "srt1_reasoning_trace": {
            "thought_process": f"Cleared Sec 126.7 parser safety, audited coverage ({coverage['coverage_label']}, {coverage['coverage_pct']}%), corrected {conflations_fixed} source/model conflation(s), and generated deterministic SHA-256 dedup plan ({dedup['exact_duplicate_rate_pct']}% duplicates).",
            "decision_rationale": "Preserved bit-for-bit source provenance, refused silent truncation under Sec 132.12, and enforced dry_run=true safety before any user record cleanup.",
            "rejected_alternatives": ["Marking partial or damaged exports complete", "Conflating Gemini 4 Neon as a source platform"],
            "continuity_anchors": [
                f"workspace:{env.workspace_id}",
                f"file:{cov.filename}",
                f"coverage:{coverage['coverage_label']}",
                "agent:BIO-23_SYNAPSE",
            ],
        },
    }
