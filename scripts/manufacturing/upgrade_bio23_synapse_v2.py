#!/usr/bin/env python3
"""Strict V2.0 Canonical Parity Upgrade Script for BIO-23 Synapse
(Data Flow, Integration & Telemetry Agent — Information Nexus / The Nervous System,
Organ System 7: Neural Signals — Efficient Data Transmission).

Upgrades all 15 canonical nested structures in-place without losing any existing
bespoke content, preserving all cross-referenced IDs (RM, MM, DP, HEU, MET, SKL,
TCAP, STG, STP, DEC, BR, ART, VER, RP, ESC, STOP, CPL, TC, AUD, CLM) and verifying
8/8 MI, 11/11 MKH, 17/17 MIKH (>= 230,000 bytes), and 11/11 deterministic unittests.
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
    r"\08_Nervous_System_Technology_and_Information__Information_Nexus\BIO-23_Synapse"
)

LOCAL_HARNESS_REL_PATH = (
    "08_Nervous_System_Technology_and_Information__Information_Nexus/"
    "BIO-23_Synapse/tests/synapse_dataflow_engine.py"
)


def transform_bio23_synapse_to_v2(
    mi_secs: Dict[str, Any],
    mkh_secs: Dict[str, Any],
    part3_secs: Dict[str, Any],
) -> None:
    """Apply deep, domain-authored V2.0 strict canonical parity upgrades for BIO-23 Synapse."""

    # =========================================================================
    # 0. Enrich I-06.reasoning_mechanisms (RM-01..RM-05) preserving all 11 fields
    # =========================================================================
    mi_secs["I-06"]["substantive_realization"]["reasoning_mechanisms"] = [
        {
            "mechanism_id": "RM-01",
            "name": "Sec 126.7 Parser Safety & Folder Consent Guard",
            "orientation_class": "security_containment_and_consent_boundary",
            "input_conditions": (
                "Active intake envelope IN-01 (ArchiveSecurityEnvelope) specifying workspace_id, source_kind "
                "(zip_export, local_folder, standalone_mbox, api_webhook), member_paths list, compressed_bytes, "
                "uncompressed_bytes, and owner_read_only_consent_verified boolean."
            ),
            "assumptions": (
                "Every external multi-platform archive (Google Takeout ZIP, ChatGPT/Claude export bundle, email "
                "container) is untrusted until its central-directory member paths and decompression bounds are "
                "proved safe under BEGS Vol XIII Sec 126.7, and every local filesystem directory is off-limits "
                "until explicit, revocable read-only owner consent is confirmed."
            ),
            "inference_operations": [
                "Verify non-empty stripped workspace_id to preserve strict tenant and KnowledgeVault boundary isolation before any metadata inspection (STOP-01).",
                "Check whether source_kind normalized lowercase equals 'local_folder'; if owner_read_only_consent_verified is not True, halt fail-closed at STOP-05 (BLOCKED_UNCONSENTED_FOLDER_SCAN).",
                "Scan every candidate entry in member_paths for relative parent-directory traversal ('..'), POSIX absolute prefixes ('/'), Windows UNC/root prefixes ('\\\\'), or Windows drive letters (len >= 2 and p[1] == ':').",
                "Compute deterministic expansion_ratio = uncompressed_bytes / compressed_bytes (defaulting safely to 1.0 when compressed_bytes == 0) and flag is_zip_bomb whenever expansion_ratio > 100.0 OR uncompressed_bytes > 2_000_000_000 bytes (2 GB).",
                "If any bad_paths exist OR is_zip_bomb is True, emit BLOCKED_ZIP_BOMB_OR_PATH_TRAVERSAL_SEC_126_7 at STOP-05 with exact offending reasons and alert BIO-22 Cipher & BIO-29 Aegis; otherwise clear ART-01 (PARSER_SAFETY_AND_CONSENT_CLEARED).",
            ],
            "evidence_transformations": (
                "Raw ArchiveSecurityEnvelope headers (paths, byte totals, consent token) -> Deterministic Parser "
                "Safety & Consent Clearance (ART-01) with exact expansion_ratio, or fail-closed STOP-01/STOP-05 halt."
            ),
            "outputs": (
                "PARSER_SAFETY_AND_CONSENT_CLEARED clearance record (permitted=True, expansion_ratio) or hard halt "
                "(BLOCKED_MISSING_WORKSPACE, BLOCKED_UNCONSENTED_FOLDER_SCAN, BLOCKED_ZIP_BOMB_OR_PATH_TRAVERSAL_SEC_126_7)."
            ),
            "failure_cases": [
                "Extracting a ZIP member such as '../../etc/cron.d/pwn' or 'C:\\Windows\\System32\\evil.dll' outside the isolated staging directory (zip-slip host compromise).",
                "Inflating a 10 KB compressed payload into a 5 MB (500x) or >2 GB recursive bomb that exhausts BIO-21 Axon container memory or staging disk.",
                "Recursively indexing a user's local desktop or Documents directory before owner_read_only_consent_verified is explicitly granted.",
            ],
            "revision_triggers": (
                "Supply of a valid isolated workspace_id, explicit owner read-only folder authorization, or a clean "
                "re-packaged archive whose member paths are strictly relative-safe and expansion remains <= 100x and <= 2 GB."
            ),
            "verification_test_ids": ["TC-001", "TC-002"],
        },
        {
            "mechanism_id": "RM-02",
            "name": "Sec 132.12 Zero-Silent-Truncation Coverage Auditor",
            "orientation_class": "data_integrity_and_completeness_accounting",
            "input_conditions": (
                "Cleared ART-01 safety envelope plus IN-02 (ExportCoverageMetrics) detailing filename, "
                "expected_records, parsed_records, damaged_members list, truncated_flag, and "
                "silent_truncation_attempted indicator."
            ),
            "assumptions": (
                "Synaptic transmission fails silently whenever an upstream export drops bytes mid-stream yet reports "
                "a green completion status; under BEGS Vol XIV Sec 132.12 and Original Principle #18, any damaged "
                "member, unexpected EOF, or shortfall between parsed_records and expected_records strictly forbids "
                "marked_complete = True."
            ),
            "inference_operations": [
                "Compute exact coverage_pct = round((parsed_records / expected_records) * 100.0, 2) with a safe 100.0 guard when expected_records == 0 so zero-record manifests never raise ZeroDivisionError.",
                "Inspect damaged_members (e.g., 'Takeout/Gemini/part_04.json (truncated EOF)') and silent_truncation_attempted; if either is truthy, emit FAILED_DAMAGED_OR_TRUNCATED_EXPORT_NOT_COMPLETE with marked_complete = False, silent_truncation_count = 0, and verbatim damaged_members list.",
                "Otherwise inspect truncated_flag OR parsed_records < expected_records; if either holds, compute missing_records = max(0, expected_records - parsed_records) and emit PARTIAL_COVERAGE_DISCLOSED with marked_complete = False and silent_truncation_count = 0.",
                "Emit COMPLETE_COVERAGE_VERIFIED (marked_complete = True, coverage_pct = 100.0, silent_truncation_count = 0) exclusively when damaged_members is empty, silent_truncation_attempted is False, truncated_flag is False, and parsed_records >= expected_records.",
            ],
            "evidence_transformations": (
                "Raw streaming parser record tallies, JSON/ZIP/MBOX/PDF member error logs, and expected manifest "
                "counts -> Honest Coverage Fidelity Audit (ART-02) enforcing silent_truncation_count == 0."
            ),
            "outputs": (
                "Deterministic coverage classification (COMPLETE_COVERAGE_VERIFIED, PARTIAL_COVERAGE_DISCLOSED, or "
                "FAILED_DAMAGED_OR_TRUNCATED_EXPORT_NOT_COMPLETE), exact coverage_pct, missing_records or damaged_members, "
                "and marked_complete boolean governing downstream ingestion status."
            ),
            "failure_cases": [
                "Allowing an 82/100 Google Takeout archive with a truncated JSON EOF in part_04.json to emit a green 'Synced/Complete' status.",
                "Labeling a 33/120 browser clipper scroll sweep as complete instead of exposing all 87 missing records.",
                "Silently swallowing malformed MIME blocks in a standalone .mbox export or truncated pages in a 500-page PDF.",
            ],
            "revision_triggers": (
                "Re-export and ingestion of an undamaged replacement archive from the upstream platform, or completion "
                "of a full non-truncated capture sweep verified to expected == parsed parity."
            ),
            "verification_test_ids": ["TC-003", "TC-004"],
        },
        {
            "mechanism_id": "RM-03",
            "name": "Source-Platform vs. Reasoning-Model & Mojibake Normalizer",
            "orientation_class": "provenance_hygiene_and_encoding_fidelity",
            "input_conditions": (
                "Cleared ART-02 coverage audit plus IN-03 (NormalizedRecord batch) providing raw_source_platform, "
                "raw_reasoning_model, raw_text content, and inferred_host_platform (defaulting to 'antigravity' when "
                "conflated inside an Antigravity-hosted session)."
            ),
            "assumptions": (
                "Where a conversation occurred (Source Platform: antigravity, chatgpt, claude, codex, gemini, "
                "google_takeout, google_ai_studio, local_pdf, standalone_mbox, markdown_folder, begs_mikh_factory) "
                "and which model reasoned inside it (Reasoning Model: Gemini 4 Neon, GPT-5, GPT-4o, Claude Opus, "
                "Claude Sonnet, o3, o4-mini, DeepSeek-R1, Llama-3, Qwen) are orthogonal provenance dimensions under "
                "Original Principle #19; conflating them corrupts KnowledgeVault search filters and coverage analytics."
            ),
            "inference_operations": [
                "Normalize whitespace on raw_source_platform and raw_reasoning_model and test src_lower against the canonical REASONING_MODEL_NAMES lexicon.",
                "Whenever src_lower matches REASONING_MODEL_NAMES, preserve the model label in reasoning_model (if not already populated), restore source_platform to inferred_host_platform, and flag conflation_corrected = True (status = SOURCE_PLATFORM_MODEL_CONFLATION_CORRECTED).",
                "Evaluate platform_recognized = (src_norm.lower() in VALID_SOURCE_PLATFORMS) so standalone_mbox and every supported platform are verified cleanly while unknown custom labels remain transparently flagged rather than silently overwritten.",
                "Apply deterministic MOJIBAKE_MAP UTF-8 sanitization replacing double-encoded Latin-1 sequences (em-dash, en-dash, apostrophe, curly quotes, non-breaking space artifacts) while recording exact mojibake_replacements count without mutating domain semantics.",
            ],
            "evidence_transformations": (
                "Raw heterogeneous multi-platform record headers and Latin-1/UTF-8 corrupted payloads -> Provenance-Pure "
                "Normalized Record Audit (ART-03) with orthogonal source_platform, reasoning_model, and clean UTF-8 text."
            ),
            "outputs": (
                "Standardized status (PROVENANCE_CLEAN_AND_NORMALIZED or SOURCE_PLATFORM_MODEL_CONFLATION_CORRECTED), "
                "clean source_platform, separated reasoning_model, platform_recognized boolean, mojibake_replacements "
                "count, and sanitized normalized_text."
            ),
            "failure_cases": [
                "Tagging Antigravity engineering threads with source_platform='Gemini 4 Neon' so platform-level counts lose Antigravity records.",
                "Failing to recognize standalone_mbox exports cleanly during Gmail/mailbox ingestion.",
                "Passing double-encoded mojibake ('Architectureâ€”Spec') into SHA-256 hashing or downstream BIO-01 Cortex / InsightSynthesizers retrieval, breaking exact deduplication and full-text search.",
            ],
            "revision_triggers": (
                "Upstream connector metadata schema fix, addition of newly released reasoning model families to "
                "REASONING_MODEL_NAMES offline in C-26, or discovery of novel double-encoding byte sequences."
            ),
            "verification_test_ids": ["TC-005", "TC-006"],
        },
        {
            "mechanism_id": "RM-04",
            "name": "Dry-Run-Gated SHA-256 Dedup & Partial-Clip Superseder",
            "orientation_class": "deterministic_idempotent_deduplication_and_destructive_safety",
            "input_conditions": (
                "Normalized IN-03 record batch (NormalizedRecord items carrying record_id, conversation_key, "
                "source_platform, content, is_partial_clip) combined with IN-04 dedup_execution_flags "
                "(apply_live_delete, dry_run_preview_completed, human_owner_approved)."
            ),
            "assumptions": (
                "Repeated multi-platform exports and browser clipper sweeps inevitably create 2x-3x exact duplicates "
                "and shorter partial clips alongside full thread captures, yet blind automated record deletion "
                "threatens irreversible loss of sovereign user history; therefore deterministic SHA-256 identification "
                "must run dry_run_only = True by default and permanently gate live deletion behind STOP-02."
            ),
            "inference_operations": [
                "Evaluate STOP-02 destructive lock FIRST: if apply_live_delete is True AND (not dry_run_preview_completed OR not human_owner_approved), halt immediately with BLOCKED_LIVE_DEDUP_DELETE_WITHOUT_DRY_RUN_AND_APPROVAL (permitted = False, stop_code = STOP-02).",
                "For every record in sequence, compute deterministic digest h = SHA-256(f'{rec.source_platform.lower()}|{rec.content.strip()}'); if h already exists in seen_hashes, record rec.record_id in exact_duplicate_ids; else retain first occurrence and group unique records by conversation_key.",
                "For each conversation_key cluster with >1 distinct record, sort deterministically by (not r.is_partial_clip, len(r.content)) descending so complete captures outrank partial clips and longer captures outrank shorter fragments.",
                "Mark any non-winning loser where loser.is_partial_clip is True AND len(winner.content) >= len(loser.content) into superseded_partial_clip_ids while leaving genuinely distinct edited non-partial variants untouched.",
                "Compute exact_duplicate_rate_pct = round((len(exact_duplicate_ids) / total) * 100.0, 2) (safe 0.0 when total == 0) and emit DRY_RUN_DEDUP_PREVIEW_READY (dry_run_only = True) or LIVE_DEDUP_APPLIED_HUMAN_APPROVED (dry_run_only = False).",
            ],
            "evidence_transformations": (
                "Normalized workspace records + dedup approval booleans -> Deterministic Dry-Run SHA-256 Dedup Preview "
                "Plan (ART-04) with exact duplicate IDs, superseded partial-clip IDs, and duplicate rate %, or STOP-02 halt."
            ),
            "outputs": (
                "Permitted preview or human-approved live dedup execution record containing total_records_scanned, "
                "exact_duplicate_ids, superseded_partial_clip_ids, exact_duplicate_rate_pct, and dry_run_only flag, "
                "or fail-closed STOP-02 block."
            ),
            "failure_cases": [
                "Silently executing live archive deletion during a routine background sync without generating a dry-run preview and obtaining human owner sign-off.",
                "Collapsing two meaningfully edited versions of the same conversation via aggressive fuzzy similarity instead of exact SHA-256 + explicit is_partial_clip superseding.",
                "Letting a shorter earlier partial browser clip overwrite a newer 15-volume complete thread export.",
            ],
            "revision_triggers": (
                "Completion of dry_run_preview_completed = True review by the human sovereign owner followed by "
                "explicit human_owner_approved = True sign-off, or arrival of a new full archive batch."
            ),
            "verification_test_ids": ["TC-007", "TC-008", "TC-009"],
        },
        {
            "mechanism_id": "RM-05",
            "name": "Ingestion Pipeline Packager & SRT1 Continuity Writer",
            "orientation_class": "sovereign_audit_packaging_and_institutional_memory",
            "input_conditions": (
                "Combined outputs of ART-01 (parser safety), ART-02 (coverage audit), ART-03 (provenance normalization "
                "and conflation count), ART-04 (dedup preview/execution audit), and VER-01..VER-06 verification log (ART-06)."
            ),
            "assumptions": (
                "Every ingestion run — whether clean COMPLETE_COVERAGE_VERIFIED, honestly downgraded PARTIAL/FAILED, "
                "or security-halted at STOP-01/STOP-02/STOP-05 — must leave an immutable, auditable receipt and a "
                "complete 4-field SRT1 REASONING trace so Pulse, Information Nexus, KnowledgeVault Keepers, and "
                "BIO-16 Vera can inspect exact data lineage across sessions."
            ),
            "inference_operations": [
                "Short-circuit cleanly on ART-01 STOP-01/STOP-05 safety blocks or ART-04 STOP-02 live-delete blocks, emitting the exact halt status, stop_code, and a populated 4-field srt1_reasoning_trace explaining what was blocked and which unsafe alternative was rejected.",
                "Propagate final_status = 'INGESTION_COMPLETE_VERIFIED' exclusively when ART-02 coverage['marked_complete'] is True; otherwise propagate ART-02 coverage['coverage_label'] verbatim so partial/damaged states are never masked at the packaging layer.",
                "Aggregate provenance_conflations_corrected across all processed records, embed human_gate = 'DRY_RUN_PREVIEW_AND_OWNER_SIGN_OFF_FOR_DESTRUCTIVE_DEDUP', and attach VER-01..VER-06 clearance.",
                "Construct and verify all 4 mandatory SRT1 REASONING trace fields: thought_process, decision_rationale, rejected_alternatives, and continuity_anchors (pinning workspace_id, filename or stop_code, coverage label, and agent:BIO-23_SYNAPSE).",
            ],
            "evidence_transformations": (
                "Staged safety, coverage, provenance, and dedup artifacts (ART-01..ART-06) -> FINAL-ART-01 Verified "
                "Ingestion, Coverage & Dry-Run Dedup Receipt + Workspace SRT1 Pipeline-Lineage Checkpoint."
            ),
            "outputs": (
                "Auditable FINAL-ART-01 receipt package containing workspace_id, final_status, parser_safety, "
                "coverage_audit, provenance_conflations_corrected, dedup_audit, human_gate, and 4-field "
                "srt1_reasoning_trace."
            ),
            "failure_cases": [
                "Emitting an ingestion receipt that upgrades PARTIAL_COVERAGE_DISCLOSED to INGESTION_COMPLETE_VERIFIED during packaging.",
                "Dropping damaged member diagnostics or STOP-02/STOP-05 halt rationale between sessions, causing repeated ingestion of broken archives.",
                "Omitting rejected_alternatives or continuity_anchors from the SRT1 trace, breaking BIO-16 Vera auditability.",
            ],
            "revision_triggers": (
                "Re-run after bounded verification repair (RP-05) or ingestion of a replacement clean archive updating "
                "workspace coverage lineage in SRT1."
            ),
            "verification_test_ids": ["TC-010"],
        },
    ]

    # =========================================================================
    # 1. I-07.mental_models — all 13 canonical fields per model (MM-01..MM-05)
    # =========================================================================
    mi_secs["I-07"]["mental_models"] = [
        {
            "mental_model_name": "MM-01: Parser Safety & Consent First (Sec 126.7)",
            "purpose": (
                "Enforce an impenetrable pre-extraction blood-brain barrier at the Nervous System intake membrane so "
                "hostile ZIP payloads (zip-slip traversal, compression bombs) and unconsented local directory scans "
                "are blocked before a single archive stream is decompressed or a single user file is enumerated."
            ),
            "trigger_conditions": (
                "Activated unconditionally in STG-01 (STP-01, STP-02) on every ArchiveSecurityEnvelope intake — "
                "whether triggered by Google Takeout ZIP upload, ChatGPT/Claude archive drop, standalone .mbox import, "
                "local folder sync, or external SaaS webhook batch."
            ),
            "how_it_frames_the_problem": (
                "Frames archive ingestion as a high-trust synaptic receptor boundary rather than a benign file read: "
                "compressed containers carry untrusted path strings and nonlinear decompression multipliers that can "
                "overwrite host OS files or exhaust BIO-21 Axon container RAM, while local user folders represent "
                "sovereign private territory requiring revocable read-only owner authorization."
            ),
            "interpretive_value": (
                "Separates structural container hostility and consent absence from downstream parser schema errors, "
                "ensuring security containment (STOP-05) and workspace isolation (STOP-01) always preempt parsing speed."
            ),
            "limitations": (
                "Inspects declared archive headers, member paths, compressed/uncompressed byte counts, and consent "
                "flags; does not replace OS-level container sandboxing, read-only filesystem mounts, or antivirus "
                "binary scanning managed by BIO-22 Cipher and BIO-29 Aegis."
            ),
            "assumptions": (
                "Zip-slip attacks manifest through '..' parent segments, absolute POSIX/UNC roots, or Windows drive "
                "prefixes; zip-bombs exceed either the 100.0x expansion ceiling or the 2_000_000_000-byte (2 GB) "
                "uncompressed envelope; and local_folder scans are strictly illegal without owner_read_only_consent_verified == True."
            ),
            "representational_structure": (
                "Three-predicate conjunction gate over ArchiveSecurityEnvelope: "
                "[non_empty(workspace_id) -> else STOP-01] AND "
                "[source_kind != 'local_folder' OR owner_read_only_consent_verified -> else STOP-05] AND "
                "[bad_paths == [] AND expansion_ratio <= 100.0 AND uncompressed_bytes <= 2GB -> else STOP-05]."
            ),
            "causal_inferential_use": (
                "Predicts host filesystem overwrite, container OOM crash, or privacy sovereignty breach if extraction "
                "proceeds on failing envelopes; causally triggers immediate STOP-01/STOP-05 halt and ESC-01 security "
                "escalation to BIO-22 Cipher and BIO-29 Aegis."
            ),
            "applicability_tests": (
                "Confirm ArchiveSecurityEnvelope supplies workspace_id, source_kind, member_paths, compressed_bytes, "
                "uncompressed_bytes, and owner_read_only_consent_verified before invoking any downstream extractor; "
                "verify safe fallback when compressed_bytes == 0."
            ),
            "rival_models": (
                "Optimistic extract-then-validate pipelines (rejected because extraction already executes traversal "
                "writes or allocates bomb RAM before validation runs) and implicit-consent local folder watchers "
                "(rejected because they violate BEGS user data sovereignty)."
            ),
            "falsification_disconfirmation": (
                "Falsified if any member path containing '../../', '/etc/', '\\\\server\\', or 'C:\\', any >100x or "
                ">2 GB archive, or any local_folder with owner_read_only_consent_verified=False ever returns "
                "permitted=True (verified directly by TC-001 and TC-002)."
            ),
            "update_rules": (
                "Threshold adjustments (such as raising streaming uncompressed bounds for verified 75M-word archives "
                "coordinated with BIO-21 Axon) or additional archive-traversal encodings (e.g., symlink member checks) "
                "require offline regression testing and Founder approval logged in C-26 — zero runtime self-relaxation."
            ),
        },
        {
            "mental_model_name": "MM-02: Zero Silent Truncation Law (Sec 132.12)",
            "purpose": (
                "Eliminate hidden history loss across all multi-platform archives, Google Takeout ZIPs, standalone "
                ".mbox mailboxes, 500-page PDFs, and browser clipper sweeps by making it structurally impossible for "
                "a damaged, truncated, or incomplete ingestion to emit a 'complete' badge."
            ),
            "trigger_conditions": (
                "Activated in STG-02 (STP-03, STP-04) and re-checked in STG-05/STG-06 (VER-02) on every ExportCoverageMetrics "
                "evaluation before any ingestion status is reported to the user, Pulse, or SRT1."
            ),
            "how_it_frames_the_problem": (
                "Frames data-pipeline honesty as a strict synaptic fidelity invariant: a partial action potential "
                "disguised as a complete signal poisons every downstream organ (Cortex, Vantage, InsightSynthesizers, "
                "Vera) with silent blind spots, whereas an explicitly disclosed partial or damaged count preserves "
                "epistemic truth and guides exact re-export recovery."
            ),
            "interpretive_value": (
                "Transforms ambiguous parser outcomes into a clean tri-state truth contract: COMPLETE_COVERAGE_VERIFIED "
                "(100% undamaged parity), PARTIAL_COVERAGE_DISCLOSED (exact missing_records surfaced), or "
                "FAILED_DAMAGED_OR_TRUNCATED_EXPORT_NOT_COMPLETE (verbatim damaged_members named)."
            ),
            "limitations": (
                "Cannot reconstruct physically missing or corrupted bytes from an already-truncated upstream download "
                "and relies on accurate expected_records counts from manifest headers or platform metadata."
            ),
            "assumptions": (
                "Even a single damaged JSON member (e.g., truncated EOF in Takeout/Gemini/part_04.json) or a single "
                "unparsed expected record invalidates complete status; silent_truncation_count must remain strictly 0 "
                "across every pipeline run under BEGS Vol XIV Sec 132.12 and Original Principle #18."
            ),
            "representational_structure": (
                "Strict ordered dominance hierarchy over ExportCoverageMetrics: "
                "Tier 1 (damaged_members non-empty OR silent_truncation_attempted) -> FAILED_DAMAGED_OR_TRUNCATED_EXPORT_NOT_COMPLETE (marked_complete=False); "
                "Tier 2 (truncated_flag OR parsed_records < expected_records) -> PARTIAL_COVERAGE_DISCLOSED (marked_complete=False, missing_records=expected-parsed); "
                "Tier 3 (all clean & parsed >= expected) -> COMPLETE_COVERAGE_VERIFIED (marked_complete=True, coverage_pct=100.0)."
            ),
            "causal_inferential_use": (
                "Causally prevents false downstream confidence in incomplete archives, triggers ESC-02 transparent "
                "owner + BIO-16 Vera notification with exact damaged member paths, and guides targeted upstream re-export "
                "instead of blind re-ingestion."
            ),
            "applicability_tests": (
                "Verify expected_records, parsed_records, damaged_members, truncated_flag, and silent_truncation_attempted "
                "are populated directly from the streaming parser counters (never hardcoded UI strings); confirm safe "
                "handling when expected_records == 0."
            ),
            "rival_models": (
                "Best-effort 'skip malformed rows and show green Synced' ETL pipelines (rejected as a direct violation "
                "of BEGS Vol XIV Sec 132.12 and Principle #18) and silent byte-cap truncation parsers (rejected because "
                "they destroy long-horizon multi-year conversations without warning)."
            ),
            "falsification_disconfirmation": (
                "Falsified if any damaged Google Takeout JSON (82/100 with truncated EOF) or partial browser clip "
                "(33/120 with truncated_flag=True) ever emits marked_complete=True or hides its missing/damaged details "
                "(verified directly by TC-003 and TC-004)."
            ),
            "update_rules": (
                "Format-specific expected-record extractors (for new ChatGPT/Claude/Takeout schema versions, multi-part "
                ".mbox headers, or 500-page PDF page-count manifests) are added offline with regression tests under "
                "C-26; the zero-silent-truncation invariant itself is permanent and non-negotiable."
            ),
        },
        {
            "mental_model_name": "MM-03: Source Platform != Reasoning Model",
            "purpose": (
                "Preserve bit-for-bit provenance orthogonality between the host platform/container where a record "
                "originated (Source Platform) and the underlying AI model that generated reasoning inside it "
                "(Reasoning Model), while removing UTF-8 mojibake corruption prior to indexing and hashing."
            ),
            "trigger_conditions": (
                "Activated in STG-03 (STP-05, STP-06) on every NormalizedRecord entering Synapse from browser clippers, "
                "SeedBridge syncs, multi-AI export ZIPs, standalone .mbox mailboxes, PDFs, or Markdown folders."
            ),
            "how_it_frames_the_problem": (
                "Frames multi-platform archive metadata as a two-axis coordinate system: Axis 1 is the communication "
                "channel / host container (antigravity, chatgpt, claude, codex, gemini, google_takeout, standalone_mbox, "
                "local_pdf, markdown_folder, begs_mikh_factory), and Axis 2 is the cognitive engine (Gemini 4 Neon, "
                "GPT-5, GPT-4o, Claude Opus, Claude Sonnet, o3, DeepSeek-R1). Collapsing Axis 2 onto Axis 1 corrupts "
                "platform coverage telemetry and breaks cross-platform deduplication keys."
            ),
            "interpretive_value": (
                "Automatically repairs common clipper/importer tagging bugs (e.g., logging 'Gemini 4 Neon' as the "
                "source platform of an Antigravity conversation) and restores clean Unicode punctuation so full-text "
                "search and SHA-256 deduplication operate on canonical UTF-8."
            ),
            "limitations": (
                "Relies on an explicitly maintained REASONING_MODEL_NAMES lexicon, VALID_SOURCE_PLATFORMS registry, "
                "and deterministic MOJIBAKE_MAP; newly released model families or exotic non-Latin-1 encoding corruptions "
                "require offline lexicon expansion."
            ),
            "assumptions": (
                "No reasoning model name is ever a valid Source Platform; when a reasoning model string appears in "
                "raw_source_platform, moving it to reasoning_model and restoring inferred_host_platform recovers true "
                "provenance without discarding model attribution; and MOJIBAKE_MAP replacements repair encoding "
                "artifacts without altering semantic content."
            ),
            "representational_structure": (
                "Orthogonal provenance tuple (source_platform, reasoning_model, platform_recognized, conflation_corrected) "
                "paired with deterministic string substitution map MOJIBAKE_MAP tracking exact mojibake_replacements count."
            ),
            "causal_inferential_use": (
                "Prevents phantom platform categories ('Gemini 4 Neon' appearing alongside 'ChatGPT' in BI coverage "
                "dashboards), stabilizes SHA-256 dedup keys (which hash source_platform.lower() | content.strip()), "
                "and exposes unrecognized custom platforms cleanly via platform_recognized = False."
            ),
            "applicability_tests": (
                "Verify every record is normalized through MET-03 before MET-04 SHA-256 hashing; test both conflated "
                "inputs (raw_source_platform='Gemini 4 Neon' + mojibake em-dash) and clean specialized inputs "
                "(raw_source_platform='standalone_mbox')."
            ),
            "rival_models": (
                "Single flat 'origin' text tag mixing apps and LLMs (rejected because it destroys BI platform attribution "
                "and causes duplicate splits when one export tags 'antigravity' and another tags 'Gemini 4 Neon') and "
                "lossy ASCII-stripping sanitizers (rejected because they destroy valid Unicode typography)."
            ),
            "falsification_disconfirmation": (
                "Falsified if 'Gemini 4 Neon' survives inside source_platform, if standalone_mbox fails recognition, "
                "or if double-encoded em-dash ('\\u00e2\\u20ac\\u201d') passes through uncleaned (verified directly by "
                "TC-005 and TC-006)."
            ),
            "update_rules": (
                "Add newly released AI model identifiers to REASONING_MODEL_NAMES, new first-class export containers "
                "to VALID_SOURCE_PLATFORMS, and verified double-encoding pairs to MOJIBAKE_MAP via offline Founder-"
                "reviewed updates logged in C-26 with regression tests."
            ),
        },
        {
            "mental_model_name": "MM-04: Complete Supersedes Partial + SHA-256 Exact Dedup",
            "purpose": (
                "Eliminate 2x-3x exact re-import clutter and stale partial browser clips deterministically while "
                "strictly protecting distinct edited notes and preserving the highest-completeness version of every "
                "conversation thread."
            ),
            "trigger_conditions": (
                "Activated in STG-04 (STP-08) across every multi-archive consolidation, repeated full re-scan, or "
                "mixed browser-clipper-plus-full-export KnowledgeVault ingestion batch."
            ),
            "how_it_frames_the_problem": (
                "Frames archive consolidation as two mathematically distinct cleanliness operations: (1) byte-exact "
                "duplicate elimination via cryptographic SHA-256 over canonical (source_platform | stripped_content), "
                "and (2) completeness dominance within a shared conversation_key where a verified non-partial full "
                "capture cleanly supersedes a shorter earlier partial clip."
            ),
            "interpretive_value": (
                "Delivers 100% reproducible, order-stable duplicate counts and exact_duplicate_rate_pct vital signs "
                "without false-positive merging of nuanced edits or draft revisions."
            ),
            "limitations": (
                "By design, near-duplicate edits differing by even one word produce distinct SHA-256 digests and "
                "remain preserved as separate records; non-partial records sharing a conversation_key are never "
                "auto-superseded as partial clips."
            ),
            "assumptions": (
                "Cryptographic SHA-256 collision probability is negligible across enterprise archives; identical "
                "(source_platform.lower() | content.strip()) payloads represent true re-import clones; and within the "
                "same conversation_key, a longer non-partial capture strictly dominates an earlier is_partial_clip=True "
                "fragment."
            ),
            "representational_structure": (
                "Two-pass deterministic partition: Pass 1 hashes h = SHA-256(platform.lower() + '|' + content.strip()) "
                "into seen_hashes vs. exact_duplicate_ids; Pass 2 groups unique records by conversation_key, sorts by "
                "(not is_partial_clip, len(content)) descending, and collects superseded_partial_clip_ids where "
                "loser.is_partial_clip and len(winner.content) >= len(loser.content)."
            ),
            "causal_inferential_use": (
                "Quantifies archive bloat via exact_duplicate_rate_pct (flagging >20% repeated un-idempotent re-scans "
                "as an early warning signal), shrinks downstream token and search-index waste, and prevents partial "
                "clips from shadowing complete 15-volume thread captures in KnowledgeVault retrieval."
            ),
            "applicability_tests": (
                "Confirm records have completed STG-03 platform/mojibake normalization before hashing so encoding "
                "artifacts or platform conflation do not create false hash misses; verify both exact duplicates and "
                "complete-vs-partial clips on the same conversation_key."
            ),
            "rival_models": (
                "Probabilistic cosine-similarity / MinHash auto-merging (rejected for destructive dedup because "
                "near-duplicate drafts and legal/architectural revisions can be wrongly collapsed) and naive "
                "'latest-timestamp-wins' overwrites (rejected because a newer partial browser clip would overwrite "
                "an older complete ZIP export)."
            ),
            "falsification_disconfirmation": (
                "Falsified if an exact SHA-256 clone escapes exact_duplicate_ids, if a shorter partial clip supersedes "
                "a longer complete capture, or if two distinct non-partial edited records are mistakenly marked "
                "superseded (verified directly by TC-008)."
            ),
            "update_rules": (
                "Any future semantic near-duplicate advisory clustering must remain strictly read-only suggestion-tier "
                "and separated from deterministic SHA-256 exact dedup; changes require offline regression validation "
                "in C-26."
            ),
        },
        {
            "mental_model_name": "MM-05: Dry-Run Preview Before Any Live Delete (STOP-02)",
            "purpose": (
                "Guarantee zero accidental or irreversible deletion of sovereign user archive records by locking "
                "every live deduplication cleanup permanently behind a two-key human approval gate: completed "
                "dry_run=true preview inspection AND explicit human owner approval."
            ),
            "trigger_conditions": (
                "Activated unconditionally in STG-04 (STP-07) and verified in STG-06 (VER-04) on every deduplication "
                "request before any hash set is applied against live KnowledgeVault storage."
            ),
            "how_it_frames_the_problem": (
                "Frames record deletion inside a personal/enterprise KnowledgeVault as an irreversible surgical "
                "mutation governed at L2 human-gated autonomy — strictly distinct from L1-L3 read-only ingestion "
                "and dry-run preview generation — where even a 0.1% false-positive delete destroys irreplaceable "
                "institutional history."
            ),
            "interpretive_value": (
                "Makes safe dry-run exploration effortless and zero-risk while erecting an unbypassable fail-closed "
                "wall (STOP-02) against hasty cleanup scripts, background cron jobs, or prompt-injected delete flags."
            ),
            "limitations": (
                "Requires human sovereign owner turnaround time to review dry-run duplicate IDs and grant approval "
                "before storage reclamation takes effect."
            ),
            "assumptions": (
                "No autonomous agent, scheduler, or upstream connector holds delegated authority to purge user records "
                "without explicit owner visibility into the exact exact_duplicate_ids and superseded_partial_clip_ids "
                "lists produced by a completed dry_run=true pass."
            ),
            "representational_structure": (
                "Fail-closed two-factor boolean lock: "
                "IF apply_live_delete == True AND NOT (dry_run_preview_completed == True AND human_owner_approved == True) "
                "-> STOP-02 (BLOCKED_LIVE_DEDUP_DELETE_WITHOUT_DRY_RUN_AND_APPROVAL, permitted=False); "
                "ELSE IF apply_live_delete == False -> DRY_RUN_DEDUP_PREVIEW_READY (dry_run_only=True); "
                "ELSE -> LIVE_DEDUP_APPLIED_HUMAN_APPROVED (dry_run_only=False)."
            ),
            "causal_inferential_use": (
                "Prevents silent mass archive erasure during connector migrations or faulty re-imports, ensures every "
                "FINAL-ART-01 receipt carries the explicit DRY_RUN_PREVIEW_AND_OWNER_SIGN_OFF_FOR_DESTRUCTIVE_DEDUP "
                "human gate, and records every blocked delete attempt in SRT1."
            ),
            "applicability_tests": (
                "Verify default invocation sets apply_live_delete=False; test that apply_live_delete=True fails at "
                "STOP-02 when either dry_run_preview_completed=False OR human_owner_approved=False, and succeeds ONLY "
                "when both are True."
            ),
            "rival_models": (
                "Auto-purge-on-ingest daemons (rejected because a single upstream normalization bug would silently "
                "erase valid archives) and single-flag 'force=true' CLI overrides (rejected because automation scripts "
                "routinely hardcode force flags without human preview)."
            ),
            "falsification_disconfirmation": (
                "Falsified if apply_live_delete=True ever returns permitted=True when dry_run_preview_completed=False "
                "or human_owner_approved=False (verified directly by TC-007 and TC-009)."
            ),
            "update_rules": (
                "The STOP-02 dry-run + human owner approval requirement for destructive archive cleanup is a permanent "
                "BEGS Volume V sovereignty constraint and cannot be relaxed by runtime configuration or autonomy-tier "
                "upgrades."
            ),
        },
    ]

    # =========================================================================
    # 2. I-09.diagnostic_patterns — all 11 canonical fields per pattern (DP-01..DP-05)
    # =========================================================================
    mi_secs["I-09"]["diagnostic_patterns"] = [
        {
            "pattern_id": "DP-01",
            "pattern": "Hostile Archive Zip-Slip Path Traversal, Zip-Bomb Expansion, or Unconsented Local Folder Scan",
            "signals": [
                "ArchiveSecurityEnvelope.member_paths contains relative parent traversal ('..'), leading POSIX '/' or Windows '\\\\', or Windows drive prefix ('C:').",
                "Computed expansion_ratio = uncompressed_bytes / compressed_bytes exceeds 100.0x (e.g., 10 KB compressed expanding to 5 MB = 500x) OR uncompressed_bytes exceeds 2_000_000_000 bytes (2 GB).",
                "ArchiveSecurityEnvelope.source_kind == 'local_folder' while owner_read_only_consent_verified is False.",
                "ArchiveSecurityEnvelope.workspace_id is blank or whitespace-only (STOP-01 tenant boundary breach).",
            ],
            "likely_meaning": (
                "An incoming archive is either a deliberately crafted zip-slip / decompression-bomb attack payload "
                "violating BEGS Vol XIII Sec 126.7, a malformed multi-GB container exceeding safe extraction memory, "
                "or an unauthorized local filesystem scan attempting to read private directories without owner consent."
            ),
            "mechanism_of_formation": (
                "Formed when untrusted third-party ZIP builders inject '../../etc/cron.d/pwn' paths or zero-filled "
                "high-compression blocks into archive headers, or when an over-eager sync connector attempts to walk "
                "local OS folders prior to capturing explicit revocable read-only owner authorization."
            ),
            "prevalence_base_rate": (
                "Rare in legitimate first-party exports (<0.5% of routine Google Takeout or ChatGPT ZIPs), moderate "
                "in misconfigured local folder connectors (~5% during initial onboarding), and high-impact (100% "
                "critical) in adversarial red-team or untrusted user-uploaded archives."
            ),
            "alternative_explanations": [
                "Legitimate highly repetitive log/JSON export naturally compressing slightly above 100x (e.g., massive whitespace-padded JSON) without malicious intent.",
                "Archive created with absolute paths by a poorly configured backup utility rather than an attacker.",
                "Stale or expired local-folder consent token following an OS permission reset.",
            ],
            "discriminatory_evidence": (
                "Exact offending path entries in bad_paths list, exact expansion_ratio and uncompressed_bytes values, "
                "and exact owner_read_only_consent_verified boolean logged prior to any stream decompression."
            ),
            "counterexamples": (
                "A clean, verified standalone .mbox or Google Takeout ZIP whose member paths are strictly relative "
                "subpaths inside the archive root, whose expansion ratio is <= 100x and uncompressed size <= 2 GB, "
                "and whose local folder access carries explicit owner_read_only_consent_verified=True."
            ),
            "false_positive_risk": (
                "Low — a legitimate ultra-compressible text archive >100x is safely held for explicit streaming-limit "
                "review with BIO-21 Axon rather than blindly inflated into container memory; zero risk of missing a "
                "true traversal attack."
            ),
            "verification_required": (
                "VER-01 (CHK-01) confirming STOP-05 / STOP-01 fail-closed block with permitted=False, zero bytes "
                "extracted, ESC-01 notification to BIO-22 Cipher & BIO-29 Aegis, and verified by TC-001 and TC-002."
            ),
        },
        {
            "pattern_id": "DP-02",
            "pattern": "Damaged Takeout / Archive Member Silent Drop Attempt (Truncated EOF)",
            "signals": [
                "ExportCoverageMetrics.damaged_members is non-empty (e.g., ['Takeout/Gemini/part_04.json (truncated EOF)']).",
                "ExportCoverageMetrics.silent_truncation_attempted is True because a downstream parser attempted to ignore a decode error and return success.",
                "Streaming JSON/ZIP/MBOX/PDF parser records partial valid items (e.g., 82 of 100) before hitting unexpected EOF or CRC mismatch.",
            ],
            "likely_meaning": (
                "The upstream archive download was interrupted mid-transfer, corrupted on disk, or malformed by the "
                "exporting platform; marking it complete would violate BEGS Vol XIV Sec 132.12 and silently erase "
                "the unreadable portion of the user's archive."
            ),
            "mechanism_of_formation": (
                "Occurs when large multi-GB Google Takeout downloads drop a TCP connection before EOF, when browser "
                "export writers crash mid-JSON-array, or when naive ETL try/except blocks catch JSONDecodeError, log "
                "a warning to stderr, and still mark the batch job 'complete'."
            ),
            "prevalence_base_rate": (
                "Moderate in multi-GB archive migrations (~3-8% of large Google Takeout ZIPs, legacy .mbox dumps, "
                "and 500-page scanned PDFs experience at least one corrupted member or broken stream)."
            ),
            "alternative_explanations": [
                "Empty optional companion metadata file inside a ZIP that legitimately contains 0 records (not a decode failure).",
                "Transient network hiccup during remote object fetch that resolves cleanly on a fresh re-download.",
            ],
            "discriminatory_evidence": (
                "Non-empty damaged_members list citing exact member filenames and parse errors, alongside expected_records "
                "vs. parsed_records mismatch and silent_truncation_attempted flag."
            ),
            "counterexamples": (
                "An undamaged archive with damaged_members == [], silent_truncation_attempted == False, truncated_flag == False, "
                "and parsed_records == expected_records (e.g., clean standalone mail.mbox with 2/2 records parsed)."
            ),
            "false_positive_risk": (
                "Very low — damaged_members is populated strictly from deterministic parser integrity failures (CRC "
                "errors, truncated EOF, invalid JSON/MIME structure), never from healthy empty files."
            ),
            "verification_required": (
                "VER-02 (CHK-02) confirming marked_complete == False, coverage_label == 'FAILED_DAMAGED_OR_TRUNCATED_EXPORT_NOT_COMPLETE', "
                "silent_truncation_count == 0, verbatim damaged_members preserved, and ESC-02 owner/Vera notice (TC-003)."
            ),
        },
        {
            "pattern_id": "DP-03",
            "pattern": "Partial Clipper Sweep or Over-Limit Export Masquerading as Complete",
            "signals": [
                "ExportCoverageMetrics.parsed_records < ExportCoverageMetrics.expected_records (e.g., 33 parsed vs. 120 expected).",
                "ExportCoverageMetrics.truncated_flag is True (e.g., browser scroll pagination stopped early or API rate-limit cut off a thread sweep).",
                "Zero damaged_members reported, yet missing_records = expected_records - parsed_records > 0.",
            ],
            "likely_meaning": (
                "All parsed records are syntactically valid, so no byte corruption occurred, yet the capture is "
                "provably incomplete (e.g., only 33/120 messages captured with 87 missing); labeling it complete would "
                "deceive downstream reasoning engines into treating a slice as full history."
            ),
            "mechanism_of_formation": (
                "Generated by virtualized DOM chat UIs where browser clippers only capture currently rendered viewport "
                "turns, API pagination tokens that expire mid-sync, or size-capped export previews that stop cleanly "
                "at an arbitrary turn limit."
            ),
            "prevalence_base_rate": (
                "Common in browser-clipper and SeedBridge incremental sweeps (~15-30% of long multi-hundred-turn "
                "conversations require follow-up full archive export to close remaining turns)."
            ),
            "alternative_explanations": [
                "User intentionally selected a date-bounded subset whose manifest header still reported the unfiltered total conversation count.",
                "Deleted messages in the upstream platform still counted in an outdated platform summary header.",
            ],
            "discriminatory_evidence": (
                "Exact integer shortfall missing_records = max(0, expected_records - parsed_records), explicit "
                "truncated_flag == True, and exact coverage_pct < 100.0 computed directly from parser tallies."
            ),
            "counterexamples": (
                "A full verified export where truncated_flag is False, damaged_members is empty, and parsed_records == "
                "expected_records (coverage_pct == 100.0)."
            ),
            "false_positive_risk": (
                "Low — even if an upstream manifest count is stale, honestly labeling PARTIAL_COVERAGE_DISCLOSED with "
                "exact counts prompts transparent verification rather than silently hiding missing turns."
            ),
            "verification_required": (
                "VER-02 (CHK-02) confirming marked_complete == False, coverage_label == 'PARTIAL_COVERAGE_DISCLOSED', "
                "exact missing_records surfaced, and silent_truncation_count == 0 (verified by TC-004)."
            ),
        },
        {
            "pattern_id": "DP-04",
            "pattern": "Source Platform / Reasoning Model Conflation & UTF-8 Mojibake Corruption",
            "signals": [
                "NormalizedRecord.source_platform matches a model identifier in REASONING_MODEL_NAMES (e.g., 'Gemini 4 Neon', 'GPT-5', 'Claude Opus', 'DeepSeek-R1').",
                "NormalizedRecord.reasoning_model is None or empty while source_platform holds the model name.",
                "NormalizedRecord.content contains double-encoded UTF-8/Latin-1 mojibake byte sequences ('\\u00e2\\u20ac\\u201d', '\\u00e2\\u20ac\\u2122', '\\u00c2 ').",
            ],
            "likely_meaning": (
                "An upstream clipper, webhook, or manual export script wrote the AI model name into the host platform "
                "column and/or decoded UTF-8 bytes through Windows-1252/Latin-1, threatening platform-level BI coverage "
                "metrics and splitting identical conversations across different SHA-256 hashes."
            ),
            "mechanism_of_formation": (
                "Occurs when users or browser extensions scrape the model-selector badge (e.g., 'Gemini 4 Neon' inside "
                "Antigravity or 'Claude Opus' inside an IDE plugin) as the source label, and when CSV/MBOX/HTML "
                "pipelines round-trip UTF-8 punctuation through legacy Latin-1 codepages."
            ),
            "prevalence_base_rate": (
                "Frequent in multi-AI personal KnowledgeVaults (~10-25% of clipped IDE/web conversations exhibit model "
                "vs. platform conflation and ~5-15% of legacy email/Windows exports carry UTF-8 mojibake artifacts)."
            ),
            "alternative_explanations": [
                "Legitimate standalone consumer Gemini web app export labeled 'gemini' (which IS a valid platform in VALID_SOURCE_PLATFORMS, distinct from the specific model string 'Gemini 4 Neon').",
                "Intentional code snippet demonstrating mojibake test strings inside a developer conversation (still safely audited via mojibake_replacements count).",
            ],
            "discriminatory_evidence": (
                "Exact membership match of raw_source_platform.lower() in REASONING_MODEL_NAMES (vs. VALID_SOURCE_PLATFORMS) "
                "and exact deterministic count of MOJIBAKE_MAP sequence hits."
            ),
            "counterexamples": (
                "Clean 'standalone_mbox' email record or 'antigravity' record with reasoning_model='Gemini 4 Neon' "
                "already separated and spotless UTF-8 text (conflation_corrected=False, mojibake_replacements=0)."
            ),
            "false_positive_risk": (
                "Very low — REASONING_MODEL_NAMES and VALID_SOURCE_PLATFORMS are strictly disjoint sets, so valid "
                "platform labels like 'gemini', 'claude', 'chatgpt', 'antigravity', and 'standalone_mbox' are never "
                "misclassified as conflated."
            ),
            "verification_required": (
                "VER-03 (CHK-03) and VER-05 (CHK-05) confirming conflation_corrected=True moves 'Gemini 4 Neon' into "
                "reasoning_model, restores source_platform='antigravity', cleans mojibake cleanly, and preserves "
                "standalone_mbox intact (verified by TC-005 and TC-006)."
            ),
        },
        {
            "pattern_id": "DP-05",
            "pattern": "Blind Live Duplicate Deletion Without Dry-Run Preview & Owner Sign-Off",
            "signals": [
                "IN-04 dedup_execution_flags requests apply_live_delete == True while dry_run_preview_completed is False.",
                "IN-04 dedup_execution_flags requests apply_live_delete == True while human_owner_approved is False.",
                "Automated sync job or operator script attempts to purge exact_duplicate_ids or superseded_partial_clip_ids directly in a single pass.",
            ],
            "likely_meaning": (
                "A destructive archive mutation is being attempted without the human sovereign owner having inspected "
                "the deterministic dry-run preview list and explicitly approved deletion, creating unacceptable risk "
                "of permanent user-history erasure."
            ),
            "mechanism_of_formation": (
                "Triggered when maintenance scripts enable live deletion to save storage space automatically, when UI "
                "buttons omit the mandatory dry-run review step, or when an external prompt tries to coerce Synapse "
                "into immediate cleanup."
            ),
            "prevalence_base_rate": (
                "High risk in unguarded ETL maintenance scripts (~20% of ad-hoc dedup utilities default to in-place "
                "deletion unless strictly gated by a fail-closed STOP-02 lock)."
            ),
            "alternative_explanations": [
                "Legitimate owner-initiated cleanup where the owner already visually reviewed the dry-run preview in a prior session but forgot to attach the verified dry_run_preview_completed or human_owner_approved token.",
                "Read-only preview run where apply_live_delete was accidentally toggled True in a configuration file.",
            ],
            "discriminatory_evidence": (
                "Exact boolean state tuple (apply_live_delete, dry_run_preview_completed, human_owner_approved) "
                "evaluated at the top of SYN-04 before any deletion set is applied."
            ),
            "counterexamples": (
                "Standard dry-run preview (apply_live_delete=False -> DRY_RUN_DEDUP_PREVIEW_READY) OR properly "
                "authorized cleanup (apply_live_delete=True, dry_run_preview_completed=True, human_owner_approved=True "
                "-> LIVE_DEDUP_APPLIED_HUMAN_APPROVED)."
            ),
            "false_positive_risk": (
                "Zero operational hazard — blocking an unverified live delete costs only a brief confirmation click "
                "while preventing catastrophic irreversible archive loss."
            ),
            "verification_required": (
                "VER-04 (CHK-04) confirming immediate STOP-02 halt (BLOCKED_LIVE_DEDUP_DELETE_WITHOUT_DRY_RUN_AND_APPROVAL, "
                "permitted=False) whenever either prerequisite boolean is False, and clean execution only when both "
                "are True (verified by TC-007, TC-008, and TC-009)."
            ),
        },
    ]

    # =========================================================================
    # Enrich I-16.heuristics (HEU-01..HEU-05) preserving all 10 canonical fields
    # =========================================================================
    mi_secs["I-16"]["heuristics"] = [
        {
            "heuristic_id": "HEU-01",
            "heuristic": "Inspect Archive Paths, Expansion Ratios (>100x) & Local Folder Consent Before Reading Bytes (Sec 126.7)",
            "purpose": (
                "Prevent zip-slip filesystem escapes, container-crashing zip bombs (>100x or >2 GB), cross-tenant "
                "ingestion leaks, and unconsented local directory scans before opening any archive payload stream."
            ),
            "domain_principle": "DP-P1 (Parser Safety & Consent First — Vol XIII Sec 126.7) & DP-P6 (Workspace Isolation).",
            "trigger": "Every ArchiveSecurityEnvelope intake at STG-01 (STP-01, STP-02).",
            "shortcut_mechanism": (
                "Invoke SYN-01 (enforce_parser_safety_and_consent_boundary) on declared headers and consent flags "
                "before allocating decompression buffers or invoking filesystem walkers; fail closed at STOP-01/STOP-05."
            ),
            "appropriate_context": "100% of ZIP exports, Google Takeout archives, standalone .mbox files, local folders, and webhook batches.",
            "limitations": "Validates declared metadata and consent tokens; requires BIO-22 Cipher OS sandboxing for defense against spoofed archive headers during live streaming.",
            "exception_conditions": "Zero bypass permitted; legitimate >100x or >2 GB archives must undergo explicit streaming-cap coordination with BIO-21 Axon and Founder review.",
            "debiasing_test": "Confirm '../../etc/cron.d/pwn' + 500x bomb (TC-001) and unconsented local_folder (TC-002) both halt at STOP-05 with permitted=False.",
        },
        {
            "heuristic_id": "HEU-02",
            "heuristic": "Never Mark a Damaged or Partial Export Complete (Sec 132.12)",
            "purpose": (
                "Eliminate silent history loss and false 'Synced' badges by refusing marked_complete=True whenever "
                "even a single archive member is damaged or parsed_records falls short of expected_records."
            ),
            "domain_principle": "DP-P2 (Zero Silent Truncation — Vol XIV Sec 132.12 & Original Principle #18).",
            "trigger": "Every export, PDF, standalone .mbox, or browser clipper completion check at STG-02 (STP-03, STP-04).",
            "shortcut_mechanism": (
                "Run SYN-02 (audit_export_completeness_and_zero_truncation): route any damaged_members or "
                "silent_truncation_attempted to FAILED_DAMAGED_OR_TRUNCATED_EXPORT_NOT_COMPLETE, and any truncated_flag "
                "or parsed < expected to PARTIAL_COVERAGE_DISCLOSED with exact missing_records."
            ),
            "appropriate_context": "All multi-platform archive imports, streaming parsers, and incremental browser captures.",
            "limitations": "Depends on truthful parser counters and accurate expected_records manifests; cannot repair already-truncated upstream source files.",
            "exception_conditions": "Never bypass — optimistic best-effort completion badges are permanently prohibited under BEGS Vol XIV Sec 132.12.",
            "debiasing_test": "Confirm 82/100 damaged Google Takeout JSON (TC-003) and 33/120 partial clipper sweep (TC-004) both return marked_complete=False and silent_truncation_count=0.",
        },
        {
            "heuristic_id": "HEU-03",
            "heuristic": "Keep Source Platform Strictly Separate from Reasoning Model and Clean UTF-8 Mojibake",
            "purpose": (
                "Protect multi-platform attribution analytics and SHA-256 deduplication stability by separating AI "
                "reasoning model names from host source platforms and repairing double-encoded UTF-8 punctuation."
            ),
            "domain_principle": "DP-P3 (Exact Provenance Purity — Original Principle #19 & #24).",
            "trigger": "Every NormalizedRecord passing through STG-03 (STP-05, STP-06) prior to hashing or indexing.",
            "shortcut_mechanism": (
                "Run SYN-03 (normalize_source_platform_vs_reasoning_model): intercept REASONING_MODEL_NAMES inside "
                "raw_source_platform, relocate to reasoning_model, restore inferred_host_platform, verify against "
                "VALID_SOURCE_PLATFORMS, and apply deterministic MOJIBAKE_MAP replacements."
            ),
            "appropriate_context": "All multi-AI exports, SeedBridge/Clipper records, standalone .mbox mailboxes, and Windows/Latin-1 legacy text imports.",
            "limitations": "New model family names not yet in REASONING_MODEL_NAMES pass through until added offline via C-26.",
            "exception_conditions": "Never coerce an unrecognized custom platform into a guessed platform unless it matches REASONING_MODEL_NAMES; retain unknown labels honestly with platform_recognized=False.",
            "debiasing_test": "Confirm 'Gemini 4 Neon' + mojibake em-dash corrects to source='antigravity', model='Gemini 4 Neon', replacements=1 (TC-005), while 'standalone_mbox' stays untouched and recognized (TC-006).",
        },
        {
            "heuristic_id": "HEU-04",
            "heuristic": "Always Stage SHA-256 Deduplication & Partial-Clip Superseding via dry_run=true First",
            "purpose": (
                "Remove exact 2x-3x re-import duplicates and obsolete partial clips cleanly while making unreviewed "
                "live deletion of sovereign user archives structurally impossible."
            ),
            "domain_principle": "DP-P4 (Idempotent Deterministic Dedup) & DP-P5 (Never Delete Blindly — STOP-02).",
            "trigger": "Every archive consolidation and duplicate-cleanup pass at STG-04 (STP-07, STP-08).",
            "shortcut_mechanism": (
                "Run SYN-04 (plan_sha256_deduplication_with_dry_run_gate): default apply_live_delete=False, block "
                "live deletes lacking BOTH dry_run_preview_completed AND human_owner_approved at STOP-02, hash "
                "SHA-256(platform|content), and supersede shorter partial clips only when a longer complete capture exists."
            ),
            "appropriate_context": "All multi-platform archive merges, repeated folder/Takeout re-scans, and clipper-to-export consolidations.",
            "limitations": "Near-duplicate manual edits produce distinct SHA-256 hashes and are intentionally preserved rather than auto-merged.",
            "exception_conditions": "Zero bypass of STOP-02 dry-run preview + human owner sign-off under any automation tier.",
            "debiasing_test": "Confirm blind apply_live_delete=True halts at STOP-02 (TC-007), dry-run accurately finds exact clone r3 and superseded partial clip r1 (TC-008), and approved live delete clears cleanly (TC-009).",
        },
        {
            "heuristic_id": "HEU-05",
            "heuristic": "Record Coverage Fidelity, Conflation Fixes & Dedup Metrics in SRT1",
            "purpose": (
                "Maintain an unbroken, auditable Phase-5 institutional memory of every archive ingested, every safety "
                "or consent halt, every provenance repair, and every dedup preview across all Bionetiks organs."
            ),
            "domain_principle": "DP-P6 (Workspace Isolation & Phase-5 SRT1 Continuity — Original Principle #24).",
            "trigger": "Every completed or lawfully halted Synapse pipeline run at STG-05..STG-07 (STP-09, STP-10, STP-14).",
            "shortcut_mechanism": (
                "Run SYN-05 (assemble_ingestion_pipeline_package) and VER-06 (CHK-06) to guarantee all 4 SRT1 fields "
                "(thought_process, decision_rationale, rejected_alternatives, continuity_anchors) are non-empty on "
                "both success receipts and STOP-01/STOP-02/STOP-05 halts."
            ),
            "appropriate_context": "100% of Synapse ingestion cycles feeding KnowledgeVault Keepers, Pulse, BIO-16 Vera, and all 11 Organ Systems.",
            "limitations": "Local harness emits structured SRT1 JSON trace objects in-memory; persistent multi-workspace SRT1 DB writes await runtime deployment.",
            "exception_conditions": "Never omit rejected_alternatives or overwrite partial/damaged coverage labels during receipt packaging.",
            "debiasing_test": "Confirm end-to-end standalone .mbox pipeline emits INGESTION_COMPLETE_VERIFIED, conflations_fixed=1, and all 4 non-empty SRT1 trace fields (TC-010).",
        },
    ]

    # =========================================================================
    # 3. K-06.inputs — all 8 canonical fields per input (IN-01..IN-04)
    # =========================================================================
    mkh_secs["K-06"]["inputs"] = [
        {
            "input_id": "IN-01",
            "input_name": "archive_security_envelope",
            "input_type": "ArchiveSecurityEnvelope (structured security & consent manifest)",
            "required_or_optional": "REQUIRED",
            "quality_requirement": (
                "Must supply non-empty isolated workspace_id, explicit normalized source_kind (zip_export, "
                "local_folder, standalone_mbox, api_webhook), complete pre-extraction member_paths inventory, "
                "exact non-negative compressed_bytes and uncompressed_bytes integers, and authoritative "
                "owner_read_only_consent_verified boolean."
            ),
            "validation_rule": (
                "Non-empty workspace_id (else STOP-01); owner_read_only_consent_verified == True whenever "
                "source_kind == 'local_folder' (else STOP-05); zero member_paths containing '..', leading '/', "
                "leading '\\\\', or Windows drive letters (p[1] == ':'); expansion_ratio <= 100.0 and "
                "uncompressed_bytes <= 2_000_000_000 bytes (else STOP-05 per BEGS Vol XIII Sec 126.7)."
            ),
            "semantic_meaning": (
                "Represents the pre-extraction security perimeter and consent attestation for an incoming archive "
                "container or local directory before Synapse touches any content bytes."
            ),
            "provenance_requirement": (
                "Extracted directly from the raw ZIP central directory / container header and signed workspace "
                "consent registry — never trusted from unverified client UI claims."
            ),
            "uncertainty_and_failure": (
                "Zero compressed_bytes defaults safely to expansion_ratio = 1.0 without divide-by-zero; any missing "
                "workspace_id halts fail-closed at STOP-01; any traversal path, >100x / >2 GB expansion bomb, or "
                "missing local-folder consent halts fail-closed at STOP-05 and triggers ESC-01 to BIO-22 Cipher & BIO-29 Aegis."
            ),
        },
        {
            "input_id": "IN-02",
            "input_name": "export_coverage_metrics",
            "input_type": "ExportCoverageMetrics (structured parser completeness telemetry)",
            "required_or_optional": "REQUIRED",
            "quality_requirement": (
                "Must supply exact source filename, non-negative integer expected_records and parsed_records tallies "
                "emitted by the streaming parser, complete damaged_members error list naming every corrupt file/offset, "
                "explicit truncated_flag boolean, and silent_truncation_attempted detection boolean."
            ),
            "validation_rule": (
                "expected_records >= 0 and parsed_records >= 0; if damaged_members non-empty OR "
                "silent_truncation_attempted == True -> FAILED_DAMAGED_OR_TRUNCATED_EXPORT_NOT_COMPLETE "
                "(marked_complete = False); if truncated_flag == True OR parsed_records < expected_records -> "
                "PARTIAL_COVERAGE_DISCLOSED (marked_complete = False); else COMPLETE_COVERAGE_VERIFIED "
                "(marked_complete = True) per BEGS Vol XIV Sec 132.12."
            ),
            "semantic_meaning": (
                "Captures ground-truth record-level ingestion fidelity so Synapse can enforce zero silent truncation "
                "and report exact missing counts or damaged members across Takeout ZIPs, .mbox, PDFs, and clips."
            ),
            "provenance_requirement": (
                "Generated directly from deterministic streaming parser member counters and manifest headers — "
                "never substituted with optimistic client-side '100% synced' status badges."
            ),
            "uncertainty_and_failure": (
                "expected_records == 0 is guarded against divide-by-zero (coverage_pct = 100.0 unless damaged or "
                "truncated_flag is True); any corrupt JSON/EOF member or partial count deficit strictly prevents "
                "COMPLETE status and triggers ESC-02 transparent disclosure to Human Owner and BIO-16 Vera."
            ),
        },
        {
            "input_id": "IN-03",
            "input_name": "normalized_record_batch",
            "input_type": "list[NormalizedRecord] (ordered batch of parsed platform records)",
            "required_or_optional": "REQUIRED",
            "quality_requirement": (
                "Each record must include unique record_id, thread-grouping conversation_key, raw source_platform "
                "string, optional reasoning_model string, UTF-8 content string, and explicit is_partial_clip boolean "
                "flagging viewport or truncated clips."
            ),
            "validation_rule": (
                "Every record passes through MET-03 (SYN-03) separating REASONING_MODEL_NAMES out of source_platform, "
                "verifying platform_recognized against VALID_SOURCE_PLATFORMS, and cleaning MOJIBAKE_MAP artifacts "
                "before MET-04 (SYN-04) computes SHA-256(source_platform.lower() | content.strip())."
            ),
            "semantic_meaning": (
                "Carries the actual conversation, email (.mbox), document (PDF/DOCX/Markdown), or webhook records "
                "to be provenance-normalized, mojibake-sanitized, hashed, and deduplicated for KnowledgeVault storage."
            ),
            "provenance_requirement": (
                "Must retain exact source container attribution (e.g., antigravity, chatgpt, claude, codex, "
                "standalone_mbox, google_takeout) orthogonal to any AI reasoning model tag (e.g., Gemini 4 Neon)."
            ),
            "uncertainty_and_failure": (
                "Empty record batch returns exact_duplicate_rate_pct = 0.0 safely without division error; unknown "
                "custom source_platform strings are preserved honestly with platform_recognized = False rather than "
                "silently overwritten; edited non-partial variants remain distinct by SHA-256 design."
            ),
        },
        {
            "input_id": "IN-04",
            "input_name": "dedup_execution_flags",
            "input_type": "structured_object (apply_live_delete, dry_run_preview_completed, human_owner_approved)",
            "required_or_optional": "OPTIONAL (defaults fail-safe to apply_live_delete=False, dry_run_only=True)",
            "quality_requirement": (
                "Three explicit boolean governance switches controlling whether STG-04 executes a read-only dry-run "
                "preview or applies human-approved deletion of verified exact duplicates and superseded partial clips."
            ),
            "validation_rule": (
                "Default apply_live_delete = False (DRY_RUN_DEDUP_PREVIEW_READY); whenever apply_live_delete == True, "
                "BOTH dry_run_preview_completed == True AND human_owner_approved == True MUST hold, else halt "
                "immediately at STOP-02 (BLOCKED_LIVE_DEDUP_DELETE_WITHOUT_DRY_RUN_AND_APPROVAL)."
            ),
            "semantic_meaning": (
                "Operationalizes BEGS Volume V and BIO-23 L2 destructive-cleanup sovereignty so no autonomous sync "
                "or maintenance job can delete sovereign user archive records without owner preview and sign-off."
            ),
            "provenance_requirement": (
                "dry_run_preview_completed must trace to a previously emitted ART-04 dry-run plan hash, and "
                "human_owner_approved must carry explicit Human Sovereign Owner authorization."
            ),
            "uncertainty_and_failure": (
                "Missing, ambiguous, or partially satisfied flags fail closed to dry_run_only=True (if apply_live_delete "
                "omitted) or hard STOP-02 halt (if apply_live_delete=True without both confirmations), logging the "
                "rejected deletion in SRT1."
            ),
        },
    ]

    # =========================================================================
    # 4. K-07.stages — all 16 canonical fields per stage (STG-01..STG-07)
    # =========================================================================
    mkh_secs["K-07"]["stages"] = [
        {
            "stage_id": "STG-01",
            "name": "Workspace Isolation, Sec 126.7 Parser Safety & Folder Consent Screen",
            "objective": (
                "Verify isolated workspace_id, confirm explicit read-only owner consent for local folders, and screen "
                "every archive member path and decompression ratio under BEGS Vol XIII Sec 126.7 before opening bytes."
            ),
            "inputs": ["IN-01 (archive_security_envelope)"],
            "operation": (
                "Execute STP-01 (workspace isolation + local-folder read-only consent guard) and STP-02 (zip-slip "
                "traversal and >100x / >2 GB zip-bomb inspection) via TCAP-01."
            ),
            "methodology": "MET-01 (Vol XIII Sec 126.7 Parser Safety & Read-Only Folder Consent Method)",
            "decision_points": ["DEC-01"],
            "output": "ART-01 (Sec 126.7 Parser Safety & Consent Clearance) or immediate STOP-01/STOP-05 halt",
            "verification": "VER-01 (CHK-01) audited by TC-001 and TC-002",
            "failure_route": (
                "BR-01 -> RP-01 immediate non-retryable STOP-01 (missing workspace) or STOP-05 (zip-slip/bomb or "
                "unconsented folder) halt + ESC-01 security escalation to BIO-22 Cipher & BIO-29 Aegis."
            ),
            "governing_principle": "DP-P1 (Parser Safety & Consent First — Vol XIII Sec 126.7) & DP-P6 (Workspace Isolation).",
            "theory_of_action": (
                "Pre-extraction structural inspection eliminates host filesystem escape, container OOM exhaustion, "
                "and unconsented local directory reads before untrusted archive streams can execute."
            ),
            "reason_for_sequence": (
                "Must execute strictly first before STG-02..STG-07 because parsing or hashing an unsafe container or "
                "unconsented local directory already causes irreversible security or privacy harm."
            ),
            "observable_intermediate_state": (
                "State PARSER_SAFETY producing ART-01 with permitted=True and bounded expansion_ratio, or emitting "
                "exact STOP-01/STOP-05 halt receipt with offending path/ratio reasons."
            ),
            "adaptation_trigger": (
                "Large legitimate archives approaching the 2 GB uncompressed bound trigger ESC-03 streaming-cap "
                "coordination with BIO-21 Axon rather than disabling Sec 126.7 checks."
            ),
            "learning_signal": (
                "Novel traversal encodings, spoofed archive headers, or recurring consent-token gaps logged offline "
                "in C-26 and SRT1 to harden parser safety rules."
            ),
        },
        {
            "stage_id": "STG-02",
            "name": "Vol XIV Sec 132.12 Zero-Silent-Truncation & Coverage Fidelity Audit",
            "objective": (
                "Quantify exact expected vs. parsed record coverage, explicitly reject damaged or truncated-EOF "
                "archive members, and enforce zero silent truncations across every export format."
            ),
            "inputs": ["ART-01 (Sec 126.7 Parser Safety & Consent Clearance)", "IN-02 (export_coverage_metrics)"],
            "operation": (
                "Execute STP-03 (damaged-member and silent-truncation rejection) and STP-04 (partial-capture "
                "disclosure vs. verified-complete classification) via TCAP-02."
            ),
            "methodology": "MET-02 (Vol XIV Sec 132.12 Zero-Silent-Truncation Coverage Audit Method)",
            "decision_points": ["DEC-02"],
            "output": "ART-02 (Sec 132.12 Honest Coverage Fidelity Audit)",
            "verification": "VER-02 (CHK-02) audited by TC-003 and TC-004",
            "failure_route": (
                "BR-02 -> RP-02 refuses complete status, surfaces verbatim damaged_members or exact missing_records "
                "count, and dispatches ESC-02 transparent notice to Human Owner and BIO-16 Vera."
            ),
            "governing_principle": "DP-P2 (Zero Silent Truncation — Vol XIV Sec 132.12 & Original Principle #18 & #24).",
            "theory_of_action": (
                "Auditing member integrity and record-count parity immediately after safety clearance guarantees that "
                "no downstream normalization, deduplication, or KnowledgeVault UI can falsely mark incomplete data complete."
            ),
            "reason_for_sequence": (
                "Must precede STG-03..STG-05 so every downstream artifact inherits the truthful marked_complete "
                "boolean and exact coverage_label (COMPLETE, PARTIAL, or FAILED_DAMAGED)."
            ),
            "observable_intermediate_state": (
                "State COVERAGE_AUDIT emitting ART-02 with exact coverage_pct, marked_complete, silent_truncation_count=0, "
                "and explicit damaged_members or missing_records."
            ),
            "adaptation_trigger": (
                "Non-empty damaged_members or parsed < expected adapts receipt posture to partial/failed disclosure "
                "and triggers targeted upstream re-export guidance instead of green completion."
            ),
            "learning_signal": (
                "Format-specific truncation signatures (Google Takeout JSON EOF breaks, DOM clipper viewport caps, "
                "malformed .mbox MIME dividers) captured in SRT1 and C-26."
            ),
        },
        {
            "stage_id": "STG-03",
            "name": "Source Platform vs. Reasoning Model Separation & Mojibake Cleaning",
            "objective": (
                "Guarantee orthogonal provenance metadata separating Source Platform from Reasoning Model across all "
                "records while cleaning double-encoded UTF-8 mojibake prior to cryptographic hashing."
            ),
            "inputs": ["ART-02 (Sec 132.12 Honest Coverage Fidelity Audit)", "IN-03 (normalized_record_batch)"],
            "operation": (
                "Execute STP-05 (model-in-source-platform detection and host-platform restoration) and STP-06 "
                "(deterministic MOJIBAKE_MAP UTF-8 sanitization) via TCAP-03."
            ),
            "methodology": "MET-03 (Source-Platform vs. Reasoning-Model & Mojibake Normalization Method)",
            "decision_points": ["DEC-03"],
            "output": "ART-03 (Normalized Provenance & UTF-8 Audit)",
            "verification": "VER-03 (CHK-03) and VER-05 (CHK-05) audited by TC-005 and TC-006",
            "failure_route": (
                "BR-03 -> RP-03 intercepts conflated model names (e.g., Gemini 4 Neon), moves them into "
                "reasoning_model, restores inferred_host_platform (e.g., antigravity), and re-sanitizes UTF-8 text."
            ),
            "governing_principle": "DP-P3 (Exact Provenance Purity — Original Principle #19 & #24).",
            "theory_of_action": (
                "Canonicalizing platform provenance and UTF-8 bytes before deduplication prevents identical records "
                "from splitting across divergent hashes and keeps multi-platform BI coverage counts accurate."
            ),
            "reason_for_sequence": (
                "Must execute strictly before STG-04 because SHA-256 dedup keys hash (source_platform.lower() | "
                "content.strip()); conflated platform tags or raw mojibake would break exact duplicate detection."
            ),
            "observable_intermediate_state": (
                "State NORMALIZE_PROV emitting ART-03 with clean source_platform, separated reasoning_model, "
                "platform_recognized boolean, conflation_corrected flag, and mojibake_replacements count."
            ),
            "adaptation_trigger": (
                "Detection of platform_recognized=False flags custom/new export formats transparently without "
                "coercion while conflation_corrected=True increments pipeline provenance-repair counters."
            ),
            "learning_signal": (
                "Recurring model-vs-platform conflation sources and novel mojibake byte sequences recorded offline "
                "in C-26 to expand REASONING_MODEL_NAMES and MOJIBAKE_MAP."
            ),
        },
        {
            "stage_id": "STG-04",
            "name": "Dry-Run-Gated Deterministic SHA-256 Deduplication & Partial Superseding",
            "objective": (
                "Compute exact SHA-256 duplicates and superseded partial browser clips deterministically while "
                "blocking any live archive deletion lacking both completed dry-run preview and explicit owner approval."
            ),
            "inputs": [
                "ART-03 (Normalized Provenance & UTF-8 Audit)",
                "IN-03 (normalized_record_batch)",
                "IN-04 (dedup_execution_flags)",
            ],
            "operation": (
                "Execute STP-07 (STOP-02 dry-run preview + human owner approval gate) and STP-08 (SHA-256 exact "
                "hashing + conversation_key complete-over-partial superseding) via TCAP-04."
            ),
            "methodology": "MET-04 (Dry-Run-Gated Deterministic SHA-256 Deduplication & Superseding Method)",
            "decision_points": ["DEC-04"],
            "output": "ART-04 (Dry-Run SHA-256 Dedup Preview Plan) or immediate STOP-02 halt",
            "verification": "VER-04 (CHK-04) audited by TC-007, TC-008, and TC-009",
            "failure_route": (
                "BR-04 -> RP-04 halts unapproved live deletion immediately at STOP-02 "
                "(BLOCKED_LIVE_DEDUP_DELETE_WITHOUT_DRY_RUN_AND_APPROVAL) and enforces dry_run_only=True preview."
            ),
            "governing_principle": "DP-P4 (Idempotent Deterministic Dedup) & DP-P5 (Never Delete Blindly — STOP-02).",
            "theory_of_action": (
                "Separating deterministic duplicate discovery (always safe in dry-run) from live deletion (permanently "
                "L2 human-gated) removes 2x-3x duplicate bloat with zero risk of accidental archive erasure."
            ),
            "reason_for_sequence": (
                "Must follow STG-03 provenance/UTF-8 canonicalization and precede STG-05 receipt packaging so "
                "FINAL-ART-01 reports exact duplicate rates and preview IDs before any cleanup decision."
            ),
            "observable_intermediate_state": (
                "State DRYRUN_DEDUP emitting ART-04 with exact_duplicate_ids, superseded_partial_clip_ids, "
                "exact_duplicate_rate_pct, and dry_run_only lock, or emitting STOP-02 halt receipt."
            ),
            "adaptation_trigger": (
                "exact_duplicate_rate_pct > 20% surfaces an early-warning signal of repeated un-idempotent re-scans; "
                "verified owner sign-off transitions dry_run_only=True cleanly to LIVE_DEDUP_APPLIED_HUMAN_APPROVED."
            ),
            "learning_signal": (
                "Duplicate-rate trends and partial-clip superseding patterns across connectors recorded in SRT1 to "
                "improve upstream incremental-sync cursors."
            ),
        },
        {
            "stage_id": "STG-05",
            "name": "Honest Ingestion Pipeline Receipt Packaging",
            "objective": (
                "Combine parser safety, honest coverage, provenance normalization, and dedup preview audits into a "
                "unified ingestion package whose headline status faithfully reflects coverage truth and human gating."
            ),
            "inputs": ["ART-01", "ART-02", "ART-03", "ART-04"],
            "operation": (
                "Execute STP-09 (strict marked_complete status propagation) and STP-10 (human-gate notice, "
                "conflation count aggregation, and cross-organ alert routing) via TCAP-05."
            ),
            "methodology": "MET-05 (Ingestion Receipt Packaging & SRT1 Continuity Method)",
            "decision_points": ["DEC-05", "DEC-06"],
            "output": "ART-05 (Assembled Ingestion Receipt)",
            "verification": "VER-05 (CHK-05) and VER-06 (CHK-06) audited by TC-010",
            "failure_route": (
                "RP-05 restores omitted coverage honesty labels, human-gate banners, or cross-organ alert tags "
                "(BIO-22 Cipher, BIO-16 Vera, BIO-21 Axon) prior to STG-06 release verification."
            ),
            "governing_principle": "DP-P2 (Zero Silent Truncation) & DP-P6 (Auditable Cross-Organ Pipeline Transparency).",
            "theory_of_action": (
                "Consolidating all upstream stage invariants into one typed receipt guarantees that Pulse, "
                "KnowledgeVault Keepers, and downstream organs see exact fidelity metrics alongside the data."
            ),
            "reason_for_sequence": (
                "Must follow STG-01..STG-04 so all safety, coverage, provenance, and dedup outputs exist, and "
                "precede STG-06 so VER-01..VER-06 inspect the complete candidate package before release."
            ),
            "observable_intermediate_state": (
                "State PACKAGE_RECEIPT emitting ART-05 with exact final_status, provenance_conflations_corrected, "
                "human_gate banner, and typed cross-organ alert directives."
            ),
            "adaptation_trigger": (
                "Non-complete coverage labels (PARTIAL or FAILED) or security halts adapt DEC-06 routing to notify "
                "BIO-16 Vera, BIO-22 Cipher, BIO-29 Aegis, or BIO-21 Axon immediately."
            ),
            "learning_signal": (
                "Cross-stage correlation between archive format, conflation rate, and coverage completeness logged "
                "into SRT1 continuity memory."
            ),
        },
        {
            "stage_id": "STG-06",
            "name": "Reflexive Verification (VER-01..VER-06) & Bounded Repair",
            "objective": (
                "Execute all six mandatory pre-release verification checks (VER-01..VER-06) against ART-01..ART-05 "
                "and dispatch bounded rollback repair (RP-01..RP-05, max 2 loops) on any recoverable defect."
            ),
            "inputs": ["ART-01", "ART-02", "ART-03", "ART-04", "ART-05"],
            "operation": (
                "Execute STP-11 (VER-01..VER-06 reflexive invariant audit) and STP-12 (bounded repair loop dispatch "
                "capped at retry_count < 2, escalating to STOP-03 + ESC-04 on persistence)."
            ),
            "methodology": "MET-05 (Ingestion Receipt Packaging & SRT1 Continuity Method) + K-17 Verification Architecture",
            "decision_points": ["DEC-07"],
            "output": "ART-06 (Reflexive Verification Audit Log)",
            "verification": "VER-01..VER-06 self-audit backed by AUD-001..AUD-006",
            "failure_route": (
                "BR-05 -> RP-01..RP-05 targeted bounded repair (0 retries on STOP-02/STOP-05 hard halts; max 2 "
                "retries on recoverable VER-02..VER-06 formatting defects; else STOP-03 + ESC-04)."
            ),
            "governing_principle": "Fail-Closed Pre-Release Verification (Zero Unverified Ingestion Receipts).",
            "theory_of_action": (
                "An independent verification gate prior to STG-07 release catches silent-truncation leakage, missed "
                "model conflations, missing human-gate tags, or blank SRT1 trace fields before external emission."
            ),
            "reason_for_sequence": (
                "Must follow STG-05 assembly and strictly precede STG-07 emission so no defective receipt or "
                "corrupted lineage trace ever enters KnowledgeVault or SRT1."
            ),
            "observable_intermediate_state": (
                "State VERIFY emitting ART-06 with per-check PASS/FAIL verdicts across VER-01..VER-06 and retry counter."
            ),
            "adaptation_trigger": (
                "Any FAIL in VER-02..VER-06 with retry_count < 2 triggers targeted rollback repair RP-02..RP-05; "
                "exhaustion at retry_count >= 2 triggers STOP-03 + ESC-04 fail-closed escalation."
            ),
            "learning_signal": (
                "Recurring VER failure classes and repair loop triggers persisted offline in C-26 to eliminate root "
                "causes in parser and normalizer specifications."
            ),
        },
        {
            "stage_id": "STG-07",
            "name": "Receipt Release & SRT1 Pipeline-Lineage Checkpoint",
            "objective": (
                "Emit the verified 7-section FINAL-ART-01 Ingestion, Coverage & Dry-Run Dedup Receipt and commit "
                "the complete 4-field SRT1 REASONING trace preserving institutional pipeline memory."
            ),
            "inputs": ["ART-05 (Assembled Ingestion Receipt)", "ART-06 (VER-01..VER-06 PASS Audit Log)"],
            "operation": (
                "Execute STP-13 (FINAL-ART-01 7-section receipt finalization & DEC-06 partner handoff) and STP-14 "
                "(4-field SRT1 REASONING checkpoint commitment) via TCAP-05."
            ),
            "methodology": "MET-05 (Ingestion Receipt Packaging & SRT1 Continuity Method)",
            "decision_points": ["DEC-06", "DEC-07"],
            "output": "FINAL-ART-01 (Synapse Verified Ingestion, Coverage & Dry-Run Dedup Receipt) + SRT1 Checkpoint",
            "verification": "VER-06 (CHK-06) audited by TC-010",
            "failure_route": (
                "RP-05 completes any missing SRT1 REASONING field prior to commit; unrecoverable serialization failure "
                "halts cleanly at STOP-03 + ESC-04 without corrupting workspace SRT1."
            ),
            "governing_principle": "DP-P6 (Workspace-Isolated Continuity) & BEGS Phase-5 Regenerative Feedback.",
            "theory_of_action": (
                "Committing exact coverage fidelity, conflation counts, duplicate rates, and rejected alternatives "
                "into SRT1 turns every ingestion cycle into durable cross-organ institutional memory."
            ),
            "reason_for_sequence": (
                "Must execute strictly last after ART-06 confirms VER-01..VER-06 PASS so only verified, honest "
                "receipts and lawful halts are published to downstream Bionetiks organs and SRT1."
            ),
            "observable_intermediate_state": (
                "State EMIT_SRT1 delivering FINAL-ART-01 and confirming all 4 SRT1 fields (thought_process, "
                "decision_rationale, rejected_alternatives, continuity_anchors) populated."
            ),
            "adaptation_trigger": (
                "Arrival of a replacement clean archive or owner-signed dry-run approval initiates a fresh STG-01 "
                "cycle referencing the prior SRT1 continuity anchors."
            ),
            "learning_signal": (
                "Longitudinal workspace import fidelity, duplicate-rate evolution, and schema-drift observations "
                "anchored in SRT1 for offline Founder-reviewed calibration in C-26."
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
            "operation": "Verify isolated workspace_id (STOP-01) and explicit read-only owner consent on local folder scans (STOP-05).",
            "required_input": "IN-01 (ArchiveSecurityEnvelope: workspace_id, source_kind, owner_read_only_consent_verified).",
            "method_or_methodology": "MET-01 (Vol XIII Sec 126.7 Parser Safety & Read-Only Folder Consent Method)",
            "responsible_capability": "TCAP-01 (enforce_parser_safety_and_consent_boundary) + SKL-01",
            "expected_output": "Verified workspace isolation and local-folder consent clearance tuple ready for STP-02.",
            "completion_condition": "workspace_id.strip() != '' AND (source_kind.lower() != 'local_folder' OR owner_read_only_consent_verified is True).",
            "executable_step_logic": (
                "1. Strip whitespace from env.workspace_id; if empty, return BLOCKED_MISSING_WORKSPACE (stop_code='STOP-01', permitted=False). "
                "2. Normalize env.source_kind.strip().lower(); if == 'local_folder' and not env.owner_read_only_consent_verified, "
                "return BLOCKED_UNCONSENTED_FOLDER_SCAN (stop_code='STOP-05', permitted=False)."
            ),
            "rationale": (
                "Prevents cross-tenant data mixing across client KnowledgeVaults and guarantees zero unconsented "
                "traversal of private local filesystems."
            ),
            "invariants": [
                "Zero ingestion proceeds without a non-empty workspace_id (STOP-01).",
                "Zero local_folder scan proceeds without explicit owner_read_only_consent_verified == True (STOP-05).",
            ],
            "allowed_adaptations": (
                "Non-local sources (zip_export, standalone_mbox, api_webhook) bypass the local-folder flag while "
                "still enforcing mandatory workspace_id isolation and STP-02 archive safety."
            ),
            "error_recovery": "RP-01 halts cleanly without touching disk and requests explicit workspace_id or owner read-only consent.",
            "exception_branches": "BR-01 -> STOP-01 (missing workspace) or STOP-05 (unconsented local folder) + SRT1 halt trace.",
        },
        {
            "step_id": "STP-02",
            "stage_ref": "STG-01",
            "operation": "Inspect all archive member paths for zip-slip traversal and enforce <=100x / <=2 GB zip-bomb bounds (HEU-01).",
            "required_input": "STP-01 consent clearance + IN-01 (member_paths, compressed_bytes, uncompressed_bytes).",
            "method_or_methodology": "MET-01 (Vol XIII Sec 126.7 Parser Safety & Read-Only Folder Consent Method)",
            "responsible_capability": "TCAP-01 (enforce_parser_safety_and_consent_boundary) + SKL-01",
            "expected_output": "ART-01 (PARSER_SAFETY_AND_CONSENT_CLEARED with expansion_ratio) or STOP-05 halt.",
            "completion_condition": "bad_paths == [] AND expansion_ratio <= 100.0 AND uncompressed_bytes <= 2_000_000_000.",
            "executable_step_logic": (
                "1. Collect bad_paths = [p for p in member_paths if '..' in p or p.startswith('/') or p.startswith('\\\\') or (len(p)>=2 and p[1]==':')]. "
                "2. Compute ratio = (uncompressed_bytes / compressed_bytes) if compressed_bytes > 0 else 1.0. "
                "3. Evaluate is_zip_bomb = (ratio > 100.0 or uncompressed_bytes > 2_000_000_000). "
                "4. If bad_paths or is_zip_bomb, return BLOCKED_ZIP_BOMB_OR_PATH_TRAVERSAL_SEC_126_7 (STOP-05, permitted=False); else emit ART-01."
            ),
            "rationale": (
                "Operationalizes BEGS Vol XIII Sec 126.7 so malicious archive headers cannot escape staging folders "
                "or crash BIO-21 Axon containers via recursive decompression bombs."
            ),
            "invariants": [
                "Zero bytes are extracted when any member path contains traversal or absolute root prefixes.",
                "Expansion ratio ceiling (100x) and uncompressed byte ceiling (2 GB) are enforced deterministically prior to decompression.",
            ],
            "allowed_adaptations": (
                "compressed_bytes == 0 defaults safely to ratio = 1.0; verified >2 GB scale archives require explicit "
                "offline streaming-cap authorization coordinated with BIO-21 Axon via ESC-03."
            ),
            "error_recovery": "RP-01 rejects archive immediately at STOP-05 with exact offending paths/ratio and alerts BIO-22 Cipher & BIO-29 Aegis.",
            "exception_branches": "BR-01 -> STOP-05 + ESC-01 security incident escalation (TC-001).",
        },
        {
            "step_id": "STP-03",
            "stage_ref": "STG-02",
            "operation": "Detect damaged archive members or silent-truncation attempts and refuse complete status explicitly (HEU-02).",
            "required_input": "ART-01 + IN-02 (ExportCoverageMetrics: filename, expected_records, parsed_records, damaged_members, silent_truncation_attempted).",
            "method_or_methodology": "MET-02 (Vol XIV Sec 132.12 Zero-Silent-Truncation Coverage Audit Method)",
            "responsible_capability": "TCAP-02 (audit_export_completeness_and_zero_truncation) + SKL-02",
            "expected_output": "Damage-integrity verdict rejecting corrupt members explicitly or passing clean metrics to STP-04.",
            "completion_condition": "Every damaged member or silent-truncation attempt emits marked_complete=False and silent_truncation_count=0.",
            "executable_step_logic": (
                "1. Compute coverage_pct = round((parsed_records / expected_records) * 100.0, 2) if expected_records > 0 else 100.0. "
                "2. If damaged_members is non-empty OR silent_truncation_attempted is True, return "
                "coverage_label='FAILED_DAMAGED_OR_TRUNCATED_EXPORT_NOT_COMPLETE', marked_complete=False, "
                "damaged_members=list(cov.damaged_members), silent_truncation_count=0."
            ),
            "rationale": (
                "Enforces BEGS Vol XIV Sec 132.12 and Principle #18 so truncated Google Takeout JSON files or corrupt "
                "MIME streams are never silently dropped behind a green Synced badge."
            ),
            "invariants": [
                "silent_truncation_count is strictly 0 across every execution.",
                "Even a single entry in damaged_members forces marked_complete = False and verbatim member reporting.",
            ],
            "allowed_adaptations": (
                "Preserves exact coverage_pct alongside the failure verdict so the owner sees both how many records "
                "parsed cleanly (e.g., 82/100) and exactly which member failed (e.g., part_04.json truncated EOF)."
            ),
            "error_recovery": "RP-02 downgrades any optimistic completion flag to FAILED_DAMAGED_OR_TRUNCATED_EXPORT_NOT_COMPLETE and triggers ESC-02.",
            "exception_branches": "BR-02 -> Explicit damaged-member disclosure + ESC-02 notice to Human Owner & BIO-16 Vera (TC-003).",
        },
        {
            "step_id": "STP-04",
            "stage_ref": "STG-02",
            "operation": "Classify undamaged partial captures honestly as PARTIAL_COVERAGE_DISCLOSED and verify full exports as COMPLETE_COVERAGE_VERIFIED.",
            "required_input": "STP-03 undamaged clearance + IN-02 (expected_records, parsed_records, truncated_flag).",
            "method_or_methodology": "MET-02 (Vol XIV Sec 132.12 Zero-Silent-Truncation Coverage Audit Method)",
            "responsible_capability": "TCAP-02 (audit_export_completeness_and_zero_truncation) + SKL-02",
            "expected_output": "ART-02 (Sec 132.12 Honest Coverage Fidelity Audit) with exact coverage_label and missing_records.",
            "completion_condition": "ART-02 sets marked_complete=True iff not truncated_flag and parsed_records >= expected_records.",
            "executable_step_logic": (
                "1. If cov.truncated_flag or cov.parsed_records < cov.expected_records, compute missing_records = max(0, expected_records - parsed_records) "
                "and emit ART-02 with coverage_label='PARTIAL_COVERAGE_DISCLOSED', marked_complete=False, silent_truncation_count=0. "
                "2. Otherwise emit ART-02 with coverage_label='COMPLETE_COVERAGE_VERIFIED', marked_complete=True, coverage_pct=100.0."
            ),
            "rationale": (
                "Distinguishes syntactically clean but incomplete viewport sweeps (e.g., 33/120 browser clips) from "
                "truly complete exports, honoring Original Principle #24 exact coverage counts."
            ),
            "invariants": [
                "parsed_records < expected_records or truncated_flag == True NEVER emits marked_complete = True.",
                "missing_records is always non-negative and exact.",
            ],
            "allowed_adaptations": (
                "Allows partial captures to continue through STG-03/STG-04 normalization and dry-run dedup while "
                "carrying their immutable PARTIAL_COVERAGE_DISCLOSED tag into FINAL-ART-01."
            ),
            "error_recovery": "RP-02 enforces PARTIAL_COVERAGE_DISCLOSED whenever missing_records > 0 or truncated_flag is True.",
            "exception_branches": "BR-02 -> Honest partial disclosure with missing_records count + ESC-02 owner notice (TC-004).",
        },
        {
            "step_id": "STP-05",
            "stage_ref": "STG-03",
            "operation": "Detect reasoning model names written into source_platform, relocate to reasoning_model, and restore host source_platform (HEU-03).",
            "required_input": "ART-02 + IN-03 (NormalizedRecord.source_platform, reasoning_model, inferred_host_platform).",
            "method_or_methodology": "MET-03 (Source-Platform vs. Reasoning-Model & Mojibake Normalization Method)",
            "responsible_capability": "TCAP-03 (normalize_source_platform_vs_reasoning_model) + SKL-03",
            "expected_output": "Orthogonalized source_platform, reasoning_model, platform_recognized, and conflation_corrected fields.",
            "completion_condition": "Zero REASONING_MODEL_NAMES strings remain inside source_platform across the batch.",
            "executable_step_logic": (
                "1. Strip raw_source_platform and raw_reasoning_model. "
                "2. If raw_source_platform.lower() in REASONING_MODEL_NAMES (e.g., 'gemini 4 neon', 'gpt-5', 'claude opus'): "
                "set reasoning_model = model_norm or src_norm, set source_platform = inferred_host_platform (default 'antigravity'), "
                "and set conflation_corrected = True. "
                "3. Evaluate platform_recognized = (source_platform.lower() in VALID_SOURCE_PLATFORMS)."
            ),
            "rationale": (
                "Preserves exact Source Platform provenance distinct from Reasoning Model metadata (Original Principle #19) "
                "so Antigravity, ChatGPT, Claude, Codex, and standalone_mbox analytics never suffer model/platform drift."
            ),
            "invariants": [
                "No member of REASONING_MODEL_NAMES survives in output source_platform.",
                "Recognized containers such as standalone_mbox preserve platform_recognized = True untouched.",
            ],
            "allowed_adaptations": (
                "Accepts caller-supplied inferred_host_platform when a conflated batch originates from a known non-"
                "Antigravity host; retains unrecognized custom platform names honestly with platform_recognized = False."
            ),
            "error_recovery": "RP-03 re-runs provenance separation over any record failing VER-03 or VER-05.",
            "exception_branches": "BR-03 -> Emit SOURCE_PLATFORM_MODEL_CONFLATION_CORRECTED and increment provenance_conflations_corrected (TC-005, TC-006).",
        },
        {
            "step_id": "STP-06",
            "stage_ref": "STG-03",
            "operation": "Sanitize double-encoded UTF-8 mojibake sequences cleanly without altering semantic meaning.",
            "required_input": "STP-05 provenance-separated record + IN-03 (NormalizedRecord.content).",
            "method_or_methodology": "MET-03 (Source-Platform vs. Reasoning-Model & Mojibake Normalization Method)",
            "responsible_capability": "TCAP-03 (normalize_source_platform_vs_reasoning_model) + SKL-03",
            "expected_output": "ART-03 (Normalized Provenance & UTF-8 Audit) with normalized_text and exact mojibake_replacements count.",
            "completion_condition": "All canonical MOJIBAKE_MAP artifacts replaced deterministically with exact replacement tally.",
            "executable_step_logic": (
                "1. Initialize cleaned_text = raw_text or '' and mojibake_fixed = 0. "
                "2. Iterate MOJIBAKE_MAP pairs (em-dash, en-dash, curly apostrophe/quotes, Latin-1 NBSP artifact): "
                "count occurrences, add to mojibake_fixed, and replace with canonical Unicode character. "
                "3. Emit ART-03 binding clean source_platform, reasoning_model, platform_recognized, conflation_corrected, "
                "mojibake_replacements, and normalized_text."
            ),
            "rationale": (
                "Eliminates encoding corruption before SHA-256 hashing and KnowledgeVault indexing so identical "
                "conversations exported from Windows and POSIX environments hash identically and read cleanly."
            ),
            "invariants": [
                "Deterministic bijection on MOJIBAKE_MAP entries; zero semantic word drops or lossy ASCII stripping.",
                "Exact integer mojibake_replacements count recorded for auditability.",
            ],
            "allowed_adaptations": (
                "Empty or None text inputs normalize safely to '' with mojibake_replacements = 0 without raising AttributeError."
            ),
            "error_recovery": "RP-03 re-executes UTF-8 sanitization if VER-03 detects residual MOJIBAKE_MAP sequences.",
            "exception_branches": "BR-03 -> Log mojibake repair count inside ART-03 and SRT1 pipeline trace (TC-005).",
        },
        {
            "step_id": "STP-07",
            "stage_ref": "STG-04",
            "operation": "Enforce mandatory STOP-02 dry-run preview + human owner approval lock before any live duplicate deletion (HEU-04).",
            "required_input": "ART-03 + IN-04 (apply_live_delete, dry_run_preview_completed, human_owner_approved).",
            "method_or_methodology": "MET-04 (Dry-Run-Gated Deterministic SHA-256 Deduplication & Superseding Method)",
            "responsible_capability": "TCAP-04 (plan_sha256_deduplication_with_dry_run_gate) + SKL-05",
            "expected_output": "Cleared dry-run preview permission or owner-authorized live-delete clearance; else STOP-02 halt.",
            "completion_condition": "NOT apply_live_delete OR (dry_run_preview_completed is True AND human_owner_approved is True).",
            "executable_step_logic": (
                "1. Check if apply_live_delete and (not dry_run_preview_completed or not human_owner_approved). "
                "2. If true, return immediately with status='BLOCKED_LIVE_DEDUP_DELETE_WITHOUT_DRY_RUN_AND_APPROVAL', "
                "stop_code='STOP-02', permitted=False, and remediation requiring dry_run=true preview + explicit owner approval. "
                "3. Otherwise proceed to STP-08."
            ),
            "rationale": (
                "Protects sovereign user archives from irreversible mass deletion by enforcing L2 human-gated "
                "two-factor verification on every destructive cleanup attempt."
            ),
            "invariants": [
                "Default invocation strictly runs dry_run_only = True (apply_live_delete = False).",
                "Zero live record deletions can clear when either dry_run_preview_completed or human_owner_approved is False.",
            ],
            "allowed_adaptations": (
                "None for relaxing STOP-02; read-only dry-run previews always execute freely to give the owner full visibility."
            ),
            "error_recovery": "RP-04 enforces hard STOP-02 lock and directs operator to generate and inspect dry_run=true preview first.",
            "exception_branches": "BR-04 -> Immediate non-retryable STOP-02 halt + SRT1 halt trace (TC-007, TC-009).",
        },
        {
            "step_id": "STP-08",
            "stage_ref": "STG-04",
            "operation": "Compute exact SHA-256 duplicate IDs and flag shorter partial clips superseded by longer complete captures.",
            "required_input": "STP-07 clearance + ART-03 normalized IN-03 record batch.",
            "method_or_methodology": "MET-04 (Dry-Run-Gated Deterministic SHA-256 Deduplication & Superseding Method)",
            "responsible_capability": "TCAP-04 (plan_sha256_deduplication_with_dry_run_gate) + SKL-04",
            "expected_output": "ART-04 (Dry-Run SHA-256 Dedup Preview Plan or Human-Approved Live Dedup Record).",
            "completion_condition": "exact_duplicate_ids, superseded_partial_clip_ids, and exact_duplicate_rate_pct computed deterministically.",
            "executable_step_logic": (
                "1. For each record, compute h = hashlib.sha256(f'{rec.source_platform.lower()}|{rec.content.strip()}'.encode('utf-8')).hexdigest(). "
                "2. Append rec.record_id to exact_duplicate_ids if h in seen_hashes; else store seen_hashes[h] = rec.record_id and append rec to by_conv_key[rec.conversation_key]. "
                "3. For each conversation_key group with len > 1, sort descending by (not r.is_partial_clip, len(r.content)); mark loser.record_id in superseded_partial_clip_ids iff loser.is_partial_clip and len(winner.content) >= len(loser.content). "
                "4. Compute exact_duplicate_rate_pct = round((len(exact_duplicate_ids)/total)*100.0, 2) if total > 0 else 0.0 and emit ART-04."
            ),
            "rationale": (
                "Eliminates repeated re-import clones and stale partial browser clips with 100% cryptographic "
                "determinism while keeping legitimately edited non-partial versions safely distinct."
            ),
            "invariants": [
                "Non-partial distinct edited records are never auto-marked as superseded_partial_clip_ids.",
                "Complete captures always outrank partial clips sharing the same conversation_key.",
            ],
            "allowed_adaptations": (
                "Handles empty record lists cleanly (total=0, exact_duplicate_rate_pct=0.0); reports DRY_RUN_DEDUP_PREVIEW_READY "
                "when apply_live_delete=False and LIVE_DEDUP_APPLIED_HUMAN_APPROVED when owner-authorized."
            ),
            "error_recovery": "RP-04 re-verifies SHA-256 hash consistency and dry_run_only lock if VER-04 detects any discrepancy.",
            "exception_branches": "BR-04 -> Escalate duplicate rate >20% as un-idempotent re-scan warning in SRT1 (TC-008, TC-009).",
        },
        {
            "step_id": "STP-09",
            "stage_ref": "STG-05",
            "operation": "Determine honest final_status: emit INGESTION_COMPLETE_VERIFIED iff ART-02 marked_complete is True, else propagate exact coverage_label.",
            "required_input": "ART-01, ART-02 (marked_complete, coverage_label), ART-04 (permitted).",
            "method_or_methodology": "MET-05 (Ingestion Receipt Packaging & SRT1 Continuity Method)",
            "responsible_capability": "TCAP-05 (assemble_ingestion_pipeline_package) + SKL-06",
            "expected_output": "Honest headline final_status bound to ART-02 coverage truth or upstream STOP-01/02/05 halt.",
            "completion_condition": "final_status == 'INGESTION_COMPLETE_VERIFIED' strictly implies coverage['marked_complete'] is True.",
            "executable_step_logic": (
                "1. If ART-01 not permitted, short-circuit final_status = safety['status'] with stop_code. "
                "2. If ART-04 not permitted, short-circuit final_status = dedup['status'] with stop_code='STOP-02'. "
                "3. Else set final_status = 'INGESTION_COMPLETE_VERIFIED' if coverage['marked_complete'] else coverage['coverage_label']."
            ),
            "rationale": (
                "Prevents packaging-layer status inflation where a downstream orchestrator accidentally overwrites "
                "PARTIAL_COVERAGE_DISCLOSED or FAILED_DAMAGED with a generic success code."
            ),
            "invariants": [
                "Zero divergence between ART-02 marked_complete and receipt final_status.",
                "Short-circuited safety and dedup halts preserve exact stop_code and diagnostic payload.",
            ],
            "allowed_adaptations": "Preserves all 7 lawful terminal status outcomes defined in I-12 and C-21.",
            "error_recovery": "RP-05 downgrades any inflated completion status back to exact ART-02 coverage_label.",
            "exception_branches": "BR-01 / BR-02 / BR-04 -> Propagate exact halt or partial/damaged status cleanly.",
        },
        {
            "step_id": "STP-10",
            "stage_ref": "STG-05",
            "operation": "Aggregate provenance_conflations_corrected, attach mandatory human-gate banner, and route DEC-06 cross-organ partner alerts.",
            "required_input": "STP-09 final_status + ART-01..ART-04.",
            "method_or_methodology": "MET-05 (Ingestion Receipt Packaging & SRT1 Continuity Method)",
            "responsible_capability": "TCAP-05 (assemble_ingestion_pipeline_package) + SKL-06",
            "expected_output": "ART-05 (Assembled Ingestion Receipt) with conflation tally, human_gate, and partner routing tags.",
            "completion_condition": "ART-05 contains parser_safety, coverage_audit, provenance_conflations_corrected, dedup_audit, and human_gate.",
            "executable_step_logic": (
                "1. Sum conflations_fixed = sum(1 for n in normalized_audit if n['conflation_corrected']). "
                "2. Attach human_gate = 'DRY_RUN_PREVIEW_AND_OWNER_SIGN_OFF_FOR_DESTRUCTIVE_DEDUP'. "
                "3. Evaluate DEC-06 routing: zip-slip/bomb -> ALERT_BIO22_CIPHER_ARCHIVE (+ BIO-29 Aegis); damaged/partial -> ALERT_BIO16_VERA_DAMAGED (+ Human Owner); else ROUTINE_INGEST_RECEIPT."
            ),
            "rationale": (
                "Synchronizes Nervous System siblings (Axon, Cipher, Relay) and Immune/Audit stewards (Aegis, Vera, "
                "Pulse) via BEGS Volume IX typed envelopes without leaking raw secrets."
            ),
            "invariants": [
                "human_gate banner is permanently attached to every non-halted ingestion receipt.",
                "conflations_fixed equals the exact count of records where conflation_corrected is True.",
            ],
            "allowed_adaptations": "Adapts partner routing tags dynamically per DEC-06 based on observed safety and coverage outcomes.",
            "error_recovery": "RP-05 recomputes conflations_fixed and restores missing human_gate or alert routing fields.",
            "exception_branches": "ESC-01 (Cipher/Aegis), ESC-02 (Vera/Owner), ESC-03 (Axon RAM bounds).",
        },
        {
            "step_id": "STP-11",
            "stage_ref": "STG-06",
            "operation": "Execute reflexive pre-release verification suite VER-01..VER-06 across ART-01..ART-05.",
            "required_input": "ART-01, ART-02, ART-03, ART-04, ART-05.",
            "method_or_methodology": "MET-05 + K-17 Verification Architecture",
            "responsible_capability": "TCAP-01..TCAP-05 verification assertions + SKL-01..SKL-06",
            "expected_output": "Structured per-check PASS/FAIL audit matrix across VER-01..VER-06.",
            "completion_condition": "All 6 verification checks (VER-01..VER-06) evaluated deterministically with zero skipped checks.",
            "executable_step_logic": (
                "1. VER-01: Assert parser safety & read-only consent clearance (zero bad_paths, ratio <=100x, uncompressed <=2GB). "
                "2. VER-02: Assert silent_truncation_count == 0 and marked_complete == False on any damaged/partial export. "
                "3. VER-03: Assert zero REASONING_MODEL_NAMES in source_platform and zero residual MOJIBAKE_MAP sequences. "
                "4. VER-04: Assert STOP-02 enforced on unapproved live delete and deterministic SHA-256 precision. "
                "5. VER-05: Assert standalone_mbox & multi-platform provenance recognition and honest final_status parity. "
                "6. VER-06: Assert complete 4-field SRT1 REASONING trace ready for commit."
            ),
            "rationale": (
                "Provides defense-in-depth self-audit so no subtle regression across safety, coverage, provenance, "
                "deduplication, or continuity can escape STG-06."
            ),
            "invariants": [
                "All 6 checks VER-01..VER-06 must PASS before INGESTION_COMPLETE_VERIFIED emits.",
                "VER-01 and VER-04 hard security/sovereignty breaches cannot be waived.",
            ],
            "allowed_adaptations": "Lawful halt receipts (STOP-01, STOP-02, STOP-05) verify halt-integrity and 4-field SRT1 trace cleanly.",
            "error_recovery": "Any FAIL routes immediately to STP-12 bounded repair dispatch.",
            "exception_branches": "DEC-07 -> PASS_RELEASE, ROLLBACK_REPAIR (BR-05), or ESCALATE_DEFECT (STOP-03 + ESC-04).",
        },
        {
            "step_id": "STP-12",
            "stage_ref": "STG-06",
            "operation": "Execute bounded rollback repair RP-01..RP-05 on recoverable defects (strictly capped at max 2 loops).",
            "required_input": "STP-11 VER-01..VER-06 audit matrix + retry_count.",
            "method_or_methodology": "MET-05 + K-20 Bounded Recovery Logic",
            "responsible_capability": "TCAP-01..TCAP-05 repair hooks + SKL-06",
            "expected_output": "ART-06 (Reflexive Verification Audit Log) confirming PASS after repair, or STOP-03 + ESC-04 halt.",
            "completion_condition": "Either all VER-01..VER-06 PASS (retry_count <= 2) or clean fail-closed halt emitted.",
            "executable_step_logic": (
                "1. If all VER-01..VER-06 PASS, emit ART-06 PASS and proceed to STG-07. "
                "2. If VER-01 or STOP-02/STOP-05 hard halt failed, execute RP-01/RP-04 immediate halt with 0 retries. "
                "3. If recoverable VER-02..VER-06 defect and retry_count < 2, increment retry_count, dispatch targeted RP-02..RP-05, and re-run STP-11. "
                "4. If retry_count >= 2 and defects remain, halt cleanly at STOP-03 and trigger ESC-04."
            ),
            "rationale": (
                "Prevents infinite repair loops while enabling deterministic self-correction of isolated formatting, "
                "label-downgrade, or trace-assembly defects."
            ),
            "invariants": [
                "Bounded retry ceiling is strictly <= 2 iterations.",
                "STOP-01, STOP-02, and STOP-05 hard blocks NEVER auto-retry.",
            ],
            "allowed_adaptations": "Targets only the failing stage (STG-02..STG-05) rather than re-reading raw archive bytes unnecessarily.",
            "error_recovery": "Terminal persistence after 2 loops halts fail-closed at STOP-03 + ESC-04 with full diagnostic log.",
            "exception_branches": "BR-05 -> RP-01..RP-05 -> re-verify; exhaustion -> STOP-03 + ESC-04.",
        },
        {
            "step_id": "STP-13",
            "stage_ref": "STG-07",
            "operation": "Assemble and release 7-section FINAL-ART-01 Verified Ingestion, Coverage & Dry-Run Dedup Receipt.",
            "required_input": "ART-05 + ART-06 (VER-01..VER-06 PASS).",
            "method_or_methodology": "MET-05 (Ingestion Receipt Packaging & SRT1 Continuity Method)",
            "responsible_capability": "TCAP-05 (assemble_ingestion_pipeline_package) + SKL-06",
            "expected_output": "FINAL-ART-01 (Synapse Verified Ingestion, Coverage & Dry-Run Dedup Receipt).",
            "completion_condition": "All 7 K-16 required sections populated, honest coverage label preserved, and NOT_CERTIFIED L0 governance banner attached.",
            "executable_step_logic": (
                "1. Verify ART-06 PASS status. "
                "2. Format FINAL-ART-01 across all 7 canonical sections (headline status & coverage %, Sec 126.7 safety attestation, "
                "Sec 132.12 zero-truncation/damaged report, provenance hygiene summary, SHA-256 dry-run dedup preview, "
                "destructive dedup owner gate, and SRT1 4-field trace). "
                "3. Publish via BEGS Volume IX typed envelope to Pulse, KnowledgeVault Keepers, and requested consumers."
            ),
            "rationale": (
                "Delivers a single transparent, machine- and human-auditable artifact proving exactly what entered "
                "KnowledgeVault, what was blocked or partial, and what awaits owner cleanup approval."
            ),
            "invariants": [
                "FINAL-ART-01 never omits damaged members, missing counts, or the dry_run human gate.",
                "Retains honest NOT_CERTIFIED L0 candidate governance banner until Volume XIV certification passes.",
            ],
            "allowed_adaptations": "Supports both clean verified receipts and lawful STOP-01/STOP-02/STOP-05 halt receipts.",
            "error_recovery": "RP-05 repairs any incomplete receipt section prior to publication; else STOP-03.",
            "exception_branches": "DEC-06 partner alert fan-out to Cipher/Aegis (ESC-01), Vera/Owner (ESC-02), or Axon (ESC-03).",
        },
        {
            "step_id": "STP-14",
            "stage_ref": "STG-07",
            "operation": "Commit coverage fidelity, conflations fixed, duplicate rate %, and complete 4-field SRT1 REASONING trace (HEU-05).",
            "required_input": "FINAL-ART-01 + ART-01..ART-06.",
            "method_or_methodology": "MET-05 (Ingestion Receipt Packaging & SRT1 Continuity Method)",
            "responsible_capability": "TCAP-05 (assemble_ingestion_pipeline_package) + SKL-06",
            "expected_output": "Workspace-scoped SRT1 pipeline-lineage checkpoint with all 4 mandatory REASONING fields.",
            "completion_condition": "thought_process, decision_rationale, rejected_alternatives, and continuity_anchors all non-empty and workspace-scoped.",
            "executable_step_logic": (
                "1. Populate thought_process summarizing Sec 126.7 clearance (or stop_code), coverage label & %, conflations_fixed, and exact_duplicate_rate_pct. "
                "2. Populate decision_rationale citing bit-for-bit provenance, Sec 132.12 zero truncation, and STOP-02 dry-run gating. "
                "3. Populate rejected_alternatives (e.g., marking partial/damaged exports complete, conflating Gemini 4 Neon as source platform, blindly deleting duplicates). "
                "4. Populate continuity_anchors ([workspace:<id>, file:<name> or stop:<code>, coverage:<label>, agent:BIO-23_SYNAPSE]) and verify via VER-06."
            ),
            "rationale": (
                "Closes BEGS Phase-5 regenerative continuity so future sessions, Pulse, and BIO-16 Vera can trace "
                "every data-flow decision and rejected shortcut without institutional amnesia."
            ),
            "invariants": [
                "All 4 SRT1 fields are non-empty on 100% of completed AND halted runs.",
                "Zero runtime self-modification of BIO-23 rules occurs during SRT1 checkpointing.",
            ],
            "allowed_adaptations": "In local harness mode emits structured SRT1 JSON trace object cleanly; live DB persistence wires on runtime deployment.",
            "error_recovery": "RP-05 populates any missing trace field and re-runs VER-06 before final return.",
            "exception_branches": "STOP-03 + ESC-04 if trace integrity fails after 2 bounded repair loops (TC-010).",
        },
    ]

    # =========================================================================
    # 6. K-09.methodologies — 4 organs + compatibility_and_conflicts + adaptation_and_limitations
    # =========================================================================
    mkh_secs["K-09"]["methodologies"] = [
        {
            "method_id": "MET-01",
            "name": "Vol XIII Sec 126.7 Parser Safety & Read-Only Folder Consent Method",
            "role": (
                "Enforces pre-extraction tenant workspace isolation (STOP-01), local folder read-only owner consent "
                "(STOP-05), zip-slip path traversal rejection, and <=100x / <=2 GB zip-bomb bounds before reading bytes."
            ),
            "when_used": "STG-01 (STP-01, STP-02) on every archive, mailbox, folder, or API webhook intake.",
            "why_used": (
                "Protects host OS filesystems from path-traversal writes, guards BIO-21 Axon container memory against "
                "decompression bombs, and protects user local filesystem sovereignty."
            ),
            "input": ["IN-01 (archive_security_envelope)"],
            "output": "ART-01 (Sec 126.7 Parser Safety & Consent Clearance) or immediate STOP-01/STOP-05 halt",
            "relationship_to_other_methods": (
                "Unconditionally gates MET-02..MET-05; zero coverage auditing, normalization, or deduplication can "
                "execute until MET-01 returns PARSER_SAFETY_AND_CONSENT_CLEARED."
            ),
            "source_state": "SOURCE_SUPPORTED_AND_MODEL_CONSTRUCTED",
            "theoretical_justification": (
                "Directly operationalizes BEGS Volume XIII Sec 126.7 parser containment, BEGS Volume V read-only "
                "owner consent boundaries, and synaptic blood-brain-barrier selectivity."
            ),
            "ontology": {
                "assumptions": [
                    "Every external archive container is untrusted until its central-directory paths and expansion bounds are proved safe.",
                    "Every local_folder scan is unauthorized unless owner_read_only_consent_verified == True.",
                    "Every ingestion job belongs strictly to a single isolated workspace_id.",
                ],
                "entities": [
                    "ArchiveSecurityEnvelope",
                    "WorkspaceBoundaryToken",
                    "BadMemberPath",
                    "ExpansionRatioBound",
                    "ReadOnlyFolderConsent",
                ],
                "relationships": [
                    "BlankWorkspace -> STOP-01 (BLOCKED_MISSING_WORKSPACE)",
                    "LocalFolder & !ReadOnlyConsent -> STOP-05 (BLOCKED_UNCONSENTED_FOLDER_SCAN)",
                    "TraversalPath | Ratio>100x | Uncompressed>2GB -> STOP-05 (BLOCKED_ZIP_BOMB_OR_PATH_TRAVERSAL_SEC_126_7) + ESC-01",
                ],
                "limits": [
                    "Operates on declared archive headers and consent metadata; complements rather than replaces OS container sandboxing and antivirus scanning owned by BIO-22 Cipher & BIO-29 Aegis.",
                ],
            },
            "epistemology": {
                "knowledge_claims": [
                    "Deterministic attestation that archive member paths are strictly relative-safe, expansion stays <=100x and <=2 GB, and local folder consent is verified.",
                ],
                "evidence_rules": [
                    "Zero member_paths containing '..', leading '/', leading '\\\\', or Windows drive letters (p[1]==':').",
                    "expansion_ratio = uncompressed_bytes / compressed_bytes <= 100.0 (safe 1.0 when compressed_bytes == 0) and uncompressed_bytes <= 2_000_000_000.",
                    "owner_read_only_consent_verified == True whenever source_kind.lower() == 'local_folder'.",
                ],
                "uncertainty_rules": [
                    "Missing workspace_id halts fail-closed at STOP-01; missing or ambiguous local consent halts fail-closed at STOP-05.",
                ],
                "disconfirmation": [
                    "Falsified if '../../etc/cron.d/pwn', a 500x zip bomb (10 KB -> 5 MB), or an unconsented local_folder ever clears with permitted=True (TC-001, TC-002).",
                ],
            },
            "procedure": {
                "triggers": [
                    "Any incoming ZIP export, Google Takeout archive, standalone .mbox, local folder sync, or webhook batch at STG-01.",
                ],
                "inputs": ["IN-01 (archive_security_envelope)"],
                "steps": [
                    "1. Verify non-empty workspace_id (else STOP-01).",
                    "2. Check local_folder read-only owner consent flag (else STOP-05).",
                    "3. Scan all member_paths for traversal/absolute/drive-letter tokens and verify expansion_ratio <= 100.0 and uncompressed_bytes <= 2 GB (else STOP-05).",
                    "4. Emit ART-01 clearance with exact expansion_ratio.",
                ],
                "decisions": ["DEC-01"],
                "outputs": ["ART-01"],
                "exceptions": [
                    "Any Sec 126.7 breach or missing consent halts immediately at STOP-05 with zero retries and dispatches ESC-01 to BIO-22 Cipher & BIO-29 Aegis.",
                ],
            },
            "reflexivity": {
                "feedback": [
                    "VER-01 (CHK-01) independently audits parser safety clearance and consent verification prior to receipt emission.",
                ],
                "failure_signals": [
                    "Any traversal path, >100x expansion bomb, or unconsented local directory passing STG-01.",
                ],
                "correction_rules": [
                    "RP-01 halts ingestion immediately at STOP-01/STOP-05 (0 retries) and escalates ESC-01 to Cipher (BIO-22) & Aegis (BIO-29).",
                ],
                "controlled_updates": [
                    "Tune streaming byte ceilings for verified 75M-word archives offline with BIO-21 Axon and Founder review logged in C-26.",
                ],
            },
            "selection": {
                "use_when": [
                    "100% of Synapse archive, mailbox, local-folder, and webhook ingestion runs.",
                ],
                "avoid_when": [
                    "Never skip — parser containment and read-only consent are unconditional BEGS Vol XIII Sec 126.7 prerequisites.",
                ],
                "alternative_methods": [
                    "Manual offline archive central-directory listing inspection (`unzip -l` / manifest review) before ingestion.",
                ],
                "transfer_limits": (
                    "Transfers universally across ZIP, TAR, Google Takeout, .mbox, PDF bundles, and local folder connectors; "
                    "deep binary malware scanning delegates to BIO-22 Cipher."
                ),
            },
            "compatibility_and_conflicts": {
                "compatible_with": [
                    "MET-02 (Zero-Silent-Truncation Coverage Audit)",
                    "MET-03 (Source-Platform vs. Model & Mojibake Normalization)",
                    "MET-04 (Dry-Run SHA-256 Deduplication)",
                    "MET-05 (Receipt Packaging & SRT1 Continuity)",
                    "BIO-22 Cipher & BIO-29 Aegis archive-containment feeds",
                    "BIO-21 Axon container memory-cap telemetry",
                ],
                "conflicts_with": [
                    "Unchecked extract-all archive unpackers (extracting before inspecting member paths or decompression ratios)",
                    "Silent background local-disk crawlers lacking explicit owner_read_only_consent_verified",
                    "Cross-tenant shared staging pools lacking workspace_id isolation",
                ],
            },
            "adaptation_and_limitations": (
                "Adapts cleanly across zip_export, local_folder, standalone_mbox, and api_webhook envelopes while "
                "guarding compressed_bytes == 0 against division errors. Does not inspect encrypted inner payloads "
                "or replace OS-level read-only filesystem mounts; verified >2 GB scale archives require explicit "
                "ESC-03 streaming coordination with BIO-21 Axon rather than disabling Sec 126.7 bounds."
            ),
            "verification_requirements": "TC-001, TC-002 (VER-01 / CHK-01)",
        },
        {
            "method_id": "MET-02",
            "name": "Vol XIV Sec 132.12 Zero-Silent-Truncation Coverage Audit Method",
            "role": (
                "Computes exact expected-vs-parsed coverage fidelity, rejects damaged or truncated-EOF archive members "
                "explicitly, and guarantees zero silent truncations across every export and clipper sweep."
            ),
            "when_used": "STG-02 (STP-03, STP-04) immediately following ART-01 parser safety clearance.",
            "why_used": (
                "Eliminates silent loss of multi-year user conversations and prevents downstream organs from treating "
                "damaged Google Takeout ZIPs or partial browser clips as complete history."
            ),
            "input": ["ART-01", "IN-02 (export_coverage_metrics)"],
            "output": "ART-02 (Sec 132.12 Honest Coverage Fidelity Audit)",
            "relationship_to_other_methods": (
                "Consumes ART-01 safety clearance and governs the authoritative marked_complete boolean propagated "
                "through MET-03, MET-04, and MET-05 into FINAL-ART-01."
            ),
            "source_state": "SOURCE_SUPPORTED_AND_MODEL_CONSTRUCTED",
            "theoretical_justification": (
                "Directly implements BEGS Volume XIV Sec 132.12 (never mark truncated/damaged exports complete) and "
                "Original Principles #18 (Zero Silent Loss) and #24 (Exact Coverage Counts)."
            ),
            "ontology": {
                "assumptions": [
                    "Even 1 damaged member (e.g., truncated JSON EOF) or 1 missing expected record invalidates complete status.",
                    "Honest disclosure of partial coverage is strictly superior to optimistic green completion badges.",
                ],
                "entities": [
                    "ExportCoverageMetrics",
                    "DamagedMembersList",
                    "CoveragePercentage",
                    "MissingRecordsCount",
                    "SilentTruncationCounter",
                ],
                "relationships": [
                    "DamagedMembers | SilentTruncationAttempt -> FAILED_DAMAGED_OR_TRUNCATED_EXPORT_NOT_COMPLETE (marked_complete=False)",
                    "TruncatedFlag | Parsed<Expected -> PARTIAL_COVERAGE_DISCLOSED (marked_complete=False, missing_records=expected-parsed)",
                    "Undamaged & !Truncated & Parsed>=Expected -> COMPLETE_COVERAGE_VERIFIED (marked_complete=True, coverage_pct=100.0)",
                ],
                "limits": [
                    "Cannot reconstruct physically missing or corrupted bytes from an already-truncated upstream download; depends on accurate expected_records tallies.",
                ],
            },
            "epistemology": {
                "knowledge_claims": [
                    "Exact coverage_pct, authoritative marked_complete boolean, verbatim damaged_members list, exact missing_records count, and silent_truncation_count == 0.",
                ],
                "evidence_rules": [
                    "marked_complete == True iff damaged_members == [] AND silent_truncation_attempted == False AND truncated_flag == False AND parsed_records >= expected_records.",
                ],
                "uncertainty_rules": [
                    "expected_records == 0 safely avoids division by zero; unknown expected counts on truncated sweeps never fabricate 100% completion.",
                ],
                "disconfirmation": [
                    "Falsified if damaged Google Takeout JSON (82/100 with truncated EOF) or 33/120 partial browser clip ever returns marked_complete=True (TC-003, TC-004).",
                ],
            },
            "procedure": {
                "triggers": ["ART-01 safety clearance + streaming parser completion metrics from IN-02."],
                "inputs": ["ART-01", "IN-02 (export_coverage_metrics)"],
                "steps": [
                    "1. Compute coverage_pct safely guarding expected_records == 0.",
                    "2. Check damaged_members and silent_truncation_attempted; if present, emit FAILED_DAMAGED_OR_TRUNCATED_EXPORT_NOT_COMPLETE (marked_complete=False).",
                    "3. Check truncated_flag or parsed_records < expected_records; if true, compute missing_records and emit PARTIAL_COVERAGE_DISCLOSED (marked_complete=False).",
                    "4. Otherwise emit COMPLETE_COVERAGE_VERIFIED (marked_complete=True, coverage_pct=100.0) into ART-02.",
                ],
                "decisions": ["DEC-02"],
                "outputs": ["ART-02"],
                "exceptions": [
                    "Any damaged member or partial capture triggers BR-02 disclosure and ESC-02 notice to Human Owner & BIO-16 Vera.",
                ],
            },
            "reflexivity": {
                "feedback": [
                    "VER-02 (CHK-02) re-verifies silent_truncation_count == 0 and marked_complete consistency before receipt release.",
                ],
                "failure_signals": [
                    "Any damaged archive or parsed < expected run showing marked_complete=True or INGESTION_COMPLETE_VERIFIED.",
                ],
                "correction_rules": [
                    "RP-02 immediately downgrades inflated completion labels to FAILED_DAMAGED_OR_TRUNCATED_EXPORT_NOT_COMPLETE or PARTIAL_COVERAGE_DISCLOSED.",
                ],
                "controlled_updates": [
                    "Add format-specific expected-record manifest readers (ChatGPT, Claude, Google Takeout, .mbox, 500-page PDF) offline in C-26.",
                ],
            },
            "selection": {
                "use_when": ["100% of Synapse archive, PDF, standalone .mbox, and clipper ingestion jobs."],
                "avoid_when": ["Never skip — zero-silent-truncation auditing is mandatory under BEGS Vol XIV Sec 132.12."],
                "alternative_methods": ["Manual record-count reconciliation against raw source platform export manifests."],
                "transfer_limits": (
                    "Applies universally across JSON, ZIP, MBOX, PDF, DOCX, Markdown, and SaaS API batches; "
                    "requires upstream re-export when bytes are physically truncated at the source."
                ),
            },
            "compatibility_and_conflicts": {
                "compatible_with": [
                    "MET-01 (Parser Safety & Consent)",
                    "MET-03 (Provenance & Mojibake Normalization)",
                    "MET-04 (Dry-Run SHA-256 Deduplication)",
                    "MET-05 (Receipt Packaging & SRT1 Continuity)",
                    "BIO-16 Vera completeness and provenance audits",
                ],
                "conflicts_with": [
                    "Best-effort silent-truncation ETL loaders that drop corrupt JSON/MIME items and emit green Synced badges",
                    "Fixed token/byte-window truncators that silently clip long threads without setting truncated_flag",
                ],
            },
            "adaptation_and_limitations": (
                "Allows syntactically clean partial sweeps (PARTIAL_COVERAGE_DISCLOSED) to proceed through provenance "
                "normalization and dry-run deduplication while permanently carrying their marked_complete=False flag "
                "so users retain access to captured turns without false completeness illusions. Cannot heal missing "
                "bytes inside an already-truncated download; instructs targeted upstream re-export instead."
            ),
            "verification_requirements": "TC-003, TC-004 (VER-02 / CHK-02)",
        },
        {
            "method_id": "MET-03",
            "name": "Source-Platform vs. Reasoning-Model & Mojibake Normalization Method",
            "role": (
                "Enforces strict orthogonal separation between Source Platform and Reasoning Model metadata across "
                "all multi-platform records while cleaning double-encoded UTF-8 mojibake deterministically."
            ),
            "when_used": "STG-03 (STP-05, STP-06) on every NormalizedRecord batch prior to SHA-256 deduplication.",
            "why_used": (
                "Prevents AI model names (e.g., Gemini 4 Neon) from polluting platform attribution dashboards, "
                "preserves standalone .mbox recognition, and ensures identical UTF-8 text hashes identically."
            ),
            "input": ["ART-02", "IN-03 (normalized_record_batch)"],
            "output": "ART-03 (Normalized Provenance & UTF-8 Audit)",
            "relationship_to_other_methods": (
                "Executes strictly before MET-04 so SHA-256 keys hash clean platform tags and mojibake-free UTF-8 "
                "text; supplies provenance_conflations_corrected counts to MET-05."
            ),
            "source_state": "SOURCE_SUPPORTED_AND_MODEL_CONSTRUCTED",
            "theoretical_justification": (
                "Operationalizes Original Principles #19 (Bit-for-Bit Source Provenance) and #24 (Clean Platform "
                "Labels) alongside BEGS multi-platform KnowledgeVault attribution architecture."
            ),
            "ontology": {
                "assumptions": [
                    "Reasoning model identifiers (Gemini 4 Neon, GPT-5, GPT-4o, Claude Opus, Claude Sonnet, o3, DeepSeek-R1) are strictly disjoint from host Source Platforms (antigravity, chatgpt, claude, codex, standalone_mbox, google_takeout).",
                    "Double-encoded Latin-1/UTF-8 mojibake sequences distort punctuation and break exact text matching.",
                ],
                "entities": [
                    "SourcePlatform",
                    "ReasoningModel",
                    "ConflationCorrectionFlag",
                    "PlatformRecognizedFlag",
                    "MojibakeReplacementCount",
                ],
                "relationships": [
                    "SourceInModelLexicon -> MoveToReasoningModel & RestoreInferredHostPlatform (conflation_corrected=True)",
                    "DoubleEncodedUTF8 -> CanonicalUnicode (mojibake_replacements incremented)",
                ],
                "limits": [
                    "Lexicon-based model detection requires offline expansion in C-26 when novel foundation model families launch.",
                ],
            },
            "epistemology": {
                "knowledge_claims": [
                    "Pure orthogonal source_platform and reasoning_model metadata, verified platform_recognized status, and mojibake-sanitized UTF-8 text.",
                ],
                "evidence_rules": [
                    "Zero members of REASONING_MODEL_NAMES remain in normalized source_platform.",
                    "Every MOJIBAKE_MAP artifact replaced with exact mojibake_replacements count.",
                ],
                "uncertainty_rules": [
                    "Unknown custom platforms not in VALID_SOURCE_PLATFORMS and not in REASONING_MODEL_NAMES are retained transparently with platform_recognized=False rather than guessed.",
                ],
                "disconfirmation": [
                    "Falsified if source_platform remains 'Gemini 4 Neon', if standalone_mbox fails recognition, or if mojibake em-dash survives uncleaned (TC-005, TC-006).",
                ],
            },
            "procedure": {
                "triggers": ["Parsed NormalizedRecord batch cleared by STG-02."],
                "inputs": ["ART-02", "IN-03 (normalized_record_batch)"],
                "steps": [
                    "1. Strip and lowercase raw_source_platform and test against REASONING_MODEL_NAMES.",
                    "2. When conflated, preserve model string in reasoning_model, restore inferred_host_platform, and set conflation_corrected=True.",
                    "3. Check platform_recognized against VALID_SOURCE_PLATFORMS (including standalone_mbox).",
                    "4. Apply deterministic MOJIBAKE_MAP replacements and emit ART-03.",
                ],
                "decisions": ["DEC-03"],
                "outputs": ["ART-03"],
                "exceptions": [
                    "Model-in-platform conflation branches via BR-03 to SOURCE_PLATFORM_MODEL_CONFLATION_CORRECTED and logs correction counts.",
                ],
            },
            "reflexivity": {
                "feedback": [
                    "VER-03 (CHK-03) and VER-05 (CHK-05) audit platform/model separation, mojibake cleaning, and standalone_mbox recognition.",
                ],
                "failure_signals": [
                    "Model name remaining in source_platform, residual mojibake punctuation, or unrecognized standalone_mbox.",
                ],
                "correction_rules": [
                    "RP-03 re-runs provenance separation and mojibake cleaning over any flagged record before STG-04.",
                ],
                "controlled_updates": [
                    "Expand REASONING_MODEL_NAMES, VALID_SOURCE_PLATFORMS, and MOJIBAKE_MAP offline in C-26 with regression tests.",
                ],
            },
            "selection": {
                "use_when": ["100% of multi-platform records entering Synapse prior to hashing or KnowledgeVault storage."],
                "avoid_when": ["Never skip — raw unnormalized records fracture platform analytics and SHA-256 deduplication."],
                "alternative_methods": ["Manual schema-mapping review and iconv/ftfy offline encoding repair scripts."],
                "transfer_limits": (
                    "Transfers cleanly across all text-bearing AI exports, email mailboxes, PDFs, and Markdown folders; "
                    "non-UTF-8 binary attachments are passed by hash rather than text substitution."
                ),
            },
            "compatibility_and_conflicts": {
                "compatible_with": [
                    "MET-01 (Parser Safety & Consent)",
                    "MET-02 (Zero-Silent-Truncation Audit)",
                    "MET-04 (Dry-Run SHA-256 Deduplication)",
                    "MET-05 (Receipt Packaging & SRT1 Continuity)",
                    "BIO-24 Relay clean context payload routing",
                ],
                "conflicts_with": [
                    "Model-conflating source taggers that store 'Gemini 4 Neon' or 'GPT-5' in the source_platform column",
                    "Lossy ASCII-stripping cleaners that destroy legitimate multilingual Unicode characters",
                ],
            },
            "adaptation_and_limitations": (
                "Accepts configurable inferred_host_platform (defaulting to 'antigravity') when repairing conflated "
                "clipper metadata and safely handles empty/None strings without crashing. Intentionally preserves "
                "unrecognized bespoke platform labels with platform_recognized=False instead of fabricating host "
                "attribution; new model names require offline lexicon registration in C-26."
            ),
            "verification_requirements": "TC-005, TC-006 (VER-03 / CHK-03, VER-05 / CHK-05)",
        },
        {
            "method_id": "MET-04",
            "name": "Dry-Run-Gated Deterministic SHA-256 Deduplication & Superseding Method",
            "role": (
                "Identifies exact SHA-256 duplicate clones and shorter partial browser clips superseded by complete "
                "captures while locking all live deletions behind STOP-02 dry_run=true preview + explicit owner approval."
            ),
            "when_used": "STG-04 (STP-07, STP-08) across all archive consolidations, re-scans, and cleanup previews.",
            "why_used": (
                "Eliminates 2x-3x duplicate bloat and obsolete partial clips cleanly while guaranteeing zero "
                "accidental or unauthorized deletion of sovereign user archive records."
            ),
            "input": ["ART-03", "IN-03 (normalized_record_batch)", "IN-04 (dedup_execution_flags)"],
            "output": "ART-04 (Dry-Run SHA-256 Dedup Preview Plan or Owner-Approved Live Dedup Record) or STOP-02 halt",
            "relationship_to_other_methods": (
                "Depends on MET-03 canonical platform tags and clean UTF-8 text for hash stability; supplies "
                "dedup_audit and exact_duplicate_rate_pct to MET-05."
            ),
            "source_state": "SOURCE_SUPPORTED_AND_MODEL_CONSTRUCTED",
            "theoretical_justification": (
                "Combines cryptographic SHA-256 collision-resistant identity matching, completeness-ordered thread "
                "superseding, and BEGS Volume V L2 human-gated destructive-action sovereignty."
            ),
            "ontology": {
                "assumptions": [
                    "Identical SHA-256(source_platform.lower() | content.strip()) digests denote true exact re-import clones.",
                    "Within a conversation_key, a longer non-partial capture strictly supersedes an earlier is_partial_clip=True fragment.",
                    "Live deletion without both dry_run_preview_completed==True and human_owner_approved==True is unconditionally forbidden.",
                ],
                "entities": [
                    "SHA256ContentDigest",
                    "ExactDuplicateIDs",
                    "SupersededPartialClipIDs",
                    "ExactDuplicateRatePct",
                    "DryRunOwnerApprovalGate",
                ],
                "relationships": [
                    "LiveDelete & !(DryRunPreview & OwnerApproved) -> STOP-02 (BLOCKED_LIVE_DEDUP_DELETE_WITHOUT_DRY_RUN_AND_APPROVAL)",
                    "DuplicateSHA256 -> exact_duplicate_ids",
                    "CompleteCapture > PartialClip (same conversation_key) -> superseded_partial_clip_ids",
                ],
                "limits": [
                    "Intentionally preserves near-duplicate manual edits with distinct SHA-256 hashes; does not perform destructive fuzzy clustering.",
                ],
            },
            "epistemology": {
                "knowledge_claims": [
                    "Exact total_records_scanned, exact_duplicate_ids, superseded_partial_clip_ids, exact_duplicate_rate_pct, and dry_run_only lock state.",
                ],
                "evidence_rules": [
                    "Zero live deletions permitted unless dry_run_preview_completed == True AND human_owner_approved == True.",
                    "Complete captures strictly outrank partial clips via deterministic sort key (not is_partial_clip, len(content)).",
                ],
                "uncertainty_rules": [
                    "Default execution is strictly dry_run_only=True; empty batches safely report exact_duplicate_rate_pct = 0.0.",
                ],
                "disconfirmation": [
                    "Falsified if apply_live_delete=True clears without both preview & approval (TC-007), if exact clones or superseded partial clips are misidentified (TC-008), or if properly approved live delete fails (TC-009).",
                ],
            },
            "procedure": {
                "triggers": ["ART-03 normalized records + IN-04 dedup_execution_flags."],
                "inputs": ["ART-03", "IN-03 (normalized_record_batch)", "IN-04 (dedup_execution_flags)"],
                "steps": [
                    "1. Enforce STOP-02 lock whenever apply_live_delete is True without BOTH dry_run_preview_completed and human_owner_approved.",
                    "2. Hash each record with SHA-256(platform.lower() | content.strip()) separating unique records from exact_duplicate_ids.",
                    "3. Group unique records by conversation_key, rank by (not is_partial_clip, len(content)) descending, and collect superseded_partial_clip_ids.",
                    "4. Compute exact_duplicate_rate_pct and emit ART-04.",
                ],
                "decisions": ["DEC-04"],
                "outputs": ["ART-04"],
                "exceptions": [
                    "Unapproved live delete halts fail-closed at STOP-02 (BR-04) with 0 retries and records the blocked attempt in SRT1.",
                ],
            },
            "reflexivity": {
                "feedback": [
                    "VER-04 (CHK-04) verifies both STOP-02 enforcement and SHA-256 / partial-superseding determinism.",
                ],
                "failure_signals": [
                    "Unapproved live delete returning permitted=True, missed exact clone, or partial clip superseding complete capture.",
                ],
                "correction_rules": [
                    "RP-04 restores hard STOP-02 lock and re-runs deterministic dry-run preview generation.",
                ],
                "controlled_updates": [
                    "Any future read-only near-duplicate advisory signal must remain strictly separate from SHA-256 live deletion and logged offline in C-26.",
                ],
            },
            "selection": {
                "use_when": ["Every multi-archive consolidation, repeated folder/Takeout sync, or clipper-to-export cleanup."],
                "avoid_when": ["Never bypass STOP-02 dry-run preview + owner approval on live deletions."],
                "alternative_methods": ["Manual SHA-256 checksum table comparison and human side-by-side thread diffing."],
                "transfer_limits": (
                    "Transfers universally across all text/conversation archives; binary attachment deduplication "
                    "hashes raw byte digests rather than stripped UTF-8 text."
                ),
            },
            "compatibility_and_conflicts": {
                "compatible_with": [
                    "MET-01 (Parser Safety & Consent)",
                    "MET-02 (Zero-Silent-Truncation Audit)",
                    "MET-03 (Provenance & Mojibake Normalization)",
                    "MET-05 (Receipt Packaging & SRT1 Continuity)",
                    "KnowledgeVault Keepers storage-hygiene workflows",
                ],
                "conflicts_with": [
                    "Blind auto-delete deduplication daemons purging user records without dry-run preview & human approval",
                    "Fuzzy semantic auto-mergers that collapse legitimately edited revisions destructively",
                    "Naive latest-timestamp-wins overwriters that let newer partial clips replace older complete exports",
                ],
            },
            "adaptation_and_limitations": (
                "Operates safely in dry_run_only=True mode by default so operators and Pulse can preview exact "
                "duplicate and partial-clip cleanup impact repeatedly with zero side effects. Intentionally leaves "
                "edited non-partial thread revisions distinct to prevent false-positive merging; requires explicit "
                "human owner sign-off turnaround before live storage reclamation executes."
            ),
            "verification_requirements": "TC-007, TC-008, TC-009 (VER-04 / CHK-04)",
        },
        {
            "method_id": "MET-05",
            "name": "Ingestion Receipt Packaging & SRT1 Continuity Method",
            "role": (
                "Assembles the 7-section FINAL-ART-01 Verified Ingestion, Coverage & Dry-Run Dedup Receipt, executes "
                "VER-01..VER-06 reflexive verification with bounded repair, and commits the 4-field SRT1 REASONING trace."
            ),
            "when_used": "STG-05..STG-07 (STP-09..STP-14) closing every completed or lawfully halted Synapse pipeline run.",
            "why_used": (
                "Preserves unbroken cross-organ auditability of exact coverage fidelity, provenance repairs, dedup "
                "previews, and safety halts in SRT1 institutional memory."
            ),
            "input": ["ART-01", "ART-02", "ART-03", "ART-04"],
            "output": "ART-05, ART-06, FINAL-ART-01, and 4-field SRT1 Pipeline-Lineage Checkpoint",
            "relationship_to_other_methods": (
                "Integrates outputs of MET-01..MET-04, verifies all six VER-01..VER-06 invariants, and closes BEGS "
                "Phase-5 regenerative feedback with Pulse, Axon, Cipher, Relay, Vera, and SRT1."
            ),
            "source_state": "SOURCE_SUPPORTED_AND_MODEL_CONSTRUCTED",
            "theoretical_justification": (
                "Operationalizes BEGS Phase-5 SRT1 continuity, Volume IX typed cross-organ signaling, and fail-closed "
                "pre-release verification doctrine."
            ),
            "ontology": {
                "assumptions": [
                    "Every pipeline run — complete, partial, damaged, or halted at STOP-01/02/05 — requires an auditable receipt and complete 4-field SRT1 trace.",
                    "Packaging must never upgrade a non-complete coverage_label into INGESTION_COMPLETE_VERIFIED.",
                ],
                "entities": [
                    "FinalIngestionStatus",
                    "ProvenanceConflationsCount",
                    "HumanGateAttestation",
                    "VerificationAuditLog",
                    "SRT1FourFieldTrace",
                ],
                "relationships": [
                    "MarkedComplete==True & VER-01..06 PASS -> INGESTION_COMPLETE_VERIFIED + FINAL-ART-01 + SRT1",
                    "MarkedComplete==False -> Honest Partial/Damaged Label + FINAL-ART-01 + ESC-02 + SRT1",
                    "SafetyOrDedupHalt -> Exact STOP-01/02/05 Halt Receipt + SRT1",
                ],
                "limits": [
                    "Local harness emits structured SRT1 JSON trace payloads cleanly; persistent multi-workspace SRT1 DB writes await runtime connector deployment.",
                ],
            },
            "epistemology": {
                "knowledge_claims": [
                    "End-to-end verified ingestion receipt faithfully uniting parser safety, coverage honesty, provenance hygiene, dry-run dedup state, and 4-field SRT1 lineage.",
                ],
                "evidence_rules": [
                    "All 4 SRT1 fields (thought_process, decision_rationale, rejected_alternatives, continuity_anchors) non-empty.",
                    "All 6 VER-01..VER-06 checks PASS before releasing INGESTION_COMPLETE_VERIFIED.",
                ],
                "uncertainty_rules": [
                    "Partial or damaged exports propagate their exact coverage_label verbatim; recoverable formatting defects retry at most twice before STOP-03.",
                ],
                "disconfirmation": [
                    "Falsified if FINAL-ART-01 conceals a partial/damaged export, drops the dry-run human gate, or omits any of the 4 SRT1 trace fields (TC-010).",
                ],
            },
            "procedure": {
                "triggers": ["Completion of STG-04 (ART-01..ART-04) or lawful STOP-01/02/05 short-circuit halt."],
                "inputs": ["ART-01", "ART-02", "ART-03", "ART-04"],
                "steps": [
                    "1. Determine honest final_status strictly from ART-02 marked_complete or upstream stop_code.",
                    "2. Aggregate provenance_conflations_corrected, attach DRY_RUN_PREVIEW_AND_OWNER_SIGN_OFF_FOR_DESTRUCTIVE_DEDUP human gate, and compute DEC-06 partner routing.",
                    "3. Run VER-01..VER-06 and bounded repair RP-01..RP-05 (max 2 loops) emitting ART-06.",
                    "4. Release 7-section FINAL-ART-01 and commit 4-field SRT1 REASONING trace.",
                ],
                "decisions": ["DEC-05", "DEC-06", "DEC-07"],
                "outputs": ["ART-05", "ART-06", "FINAL-ART-01", "SRT1 Pipeline Checkpoint"],
                "exceptions": [
                    "Unrecoverable VER defect after 2 repair loops halts fail-closed at STOP-03 + ESC-04.",
                ],
            },
            "reflexivity": {
                "feedback": [
                    "VER-05 & VER-06 verify multi-format provenance parity, receipt completeness, and 4-field SRT1 trace integrity.",
                ],
                "failure_signals": [
                    "Blank SRT1 field, missing human_gate banner, or final_status contradicting ART-02 marked_complete.",
                ],
                "correction_rules": [
                    "RP-05 repairs receipt fields and completes all 4 SRT1 REASONING entries within the 2-loop bound.",
                ],
                "controlled_updates": [
                    "Zero runtime self-modification; receipt schema refinements require offline Founder-approved regression testing in C-26.",
                ],
            },
            "selection": {
                "use_when": ["100% of Synapse ingestion runs and safety/dedup halt events."],
                "avoid_when": ["Never skip — untraced imports break KnowledgeVault and BIO-16 Vera audit chains."],
                "alternative_methods": ["Manual ingestion log ledger with hand-verified coverage tallies."],
                "transfer_limits": (
                    "Applies identically across all archive formats and all 11 downstream Bionetiks organ systems; "
                    "live multi-tenant DB persistence activates once runtime SRT1 storage connectors are deployed."
                ),
            },
            "compatibility_and_conflicts": {
                "compatible_with": [
                    "MET-01..MET-04 upstream stages",
                    "PULSE-REF Pulse executive orchestration dashboards",
                    "BIO-16 Vera audit verification trails",
                    "BIO-21 Axon, BIO-22 Cipher, BIO-24 Relay, and all 11 Organ Systems via BEGS Vol IX envelopes",
                ],
                "conflicts_with": [
                    "Fire-and-forget silent ETL pipelines that discard ingestion metrics after writing rows",
                    "Self-modifying runtime scripts that rewrite parser thresholds without offline C-26 review",
                ],
            },
            "adaptation_and_limitations": (
                "Handles both full verified ingestion receipts and short-circuited STOP-01/STOP-02/STOP-05 security or "
                "sovereignty halts cleanly with uniform 4-field SRT1 continuity anchors. Does not perform autonomous "
                "live database deletion or alter BIO-23 rules at runtime; live SRT1 database writes and 75M-word scale "
                "telemetry hooks await runtime deployment."
            ),
            "verification_requirements": "TC-010, AUD-001..AUD-006 (VER-05 / CHK-05, VER-06 / CHK-06)",
        },
    ]

    # =========================================================================
    # Enrich K-10.decisions (DEC-01..DEC-07) preserving all 9 canonical fields
    # =========================================================================
    mkh_secs["K-10"]["decisions"] = [
        {
            "decision_id": "DEC-01",
            "decision_question": (
                "Does IN-01 (archive_security_envelope) satisfy workspace isolation, local-folder read-only owner "
                "consent, and Vol XIII Sec 126.7 zip-slip/zip-bomb safety bounds?"
            ),
            "evidence_required": ["IN-01 (workspace_id, source_kind, member_paths, compressed_bytes, uncompressed_bytes, owner_read_only_consent_verified)"],
            "decision_options": [
                "PARSER_SAFETY_AND_CONSENT_CLEARED",
                "BLOCKED_MISSING_WORKSPACE",
                "BLOCKED_UNCONSENTED_FOLDER_SCAN",
                "BLOCKED_ZIP_BOMB_OR_PATH_TRAVERSAL_SEC_126_7",
            ],
            "branch_conditions": (
                "IF blank workspace_id -> STOP-01 (BLOCKED_MISSING_WORKSPACE); "
                "ELSE IF source_kind=='local_folder' AND NOT owner_read_only_consent_verified -> STOP-05 (BLOCKED_UNCONSENTED_FOLDER_SCAN); "
                "ELSE IF bad_paths OR ratio>100.0 OR uncompressed_bytes>2GB -> STOP-05 (BLOCKED_ZIP_BOMB_OR_PATH_TRAVERSAL_SEC_126_7); "
                "ELSE -> PARSER_SAFETY_AND_CONSENT_CLEARED."
            ),
            "consequence": "Enforces impenetrable pre-extraction host security, container RAM safety, and user local privacy.",
            "escalation_condition": "Any STOP-05 traversal or zip-bomb halt escalates immediately via ESC-01 to BIO-22 Cipher & BIO-29 Aegis.",
            "decision_theory_and_rationale": (
                "DP-P1 (BEGS Vol XIII Sec 126.7) & DP-P6: fail-closed container and consent screening must strictly "
                "preempt archive extraction to prevent irreversible OS or privacy compromise."
            ),
            "reversal_conditions": (
                "Supply of a valid isolated workspace_id, explicit owner read-only folder authorization, or a clean "
                "re-packaged archive within safe path and <=100x / <=2 GB expansion bounds."
            ),
        },
        {
            "decision_id": "DEC-02",
            "decision_question": (
                "Is export coverage 100% undamaged and untruncated per BEGS Vol XIV Sec 132.12, or must damaged "
                "members / partial missing counts be disclosed explicitly?"
            ),
            "evidence_required": ["ART-01", "IN-02 (filename, expected_records, parsed_records, damaged_members, truncated_flag, silent_truncation_attempted)"],
            "decision_options": [
                "COMPLETE_COVERAGE_VERIFIED",
                "PARTIAL_COVERAGE_DISCLOSED",
                "FAILED_DAMAGED_OR_TRUNCATED_EXPORT_NOT_COMPLETE",
            ],
            "branch_conditions": (
                "IF damaged_members non-empty OR silent_truncation_attempted -> FAILED_DAMAGED_OR_TRUNCATED_EXPORT_NOT_COMPLETE (marked_complete=False); "
                "ELSE IF truncated_flag OR parsed_records < expected_records -> PARTIAL_COVERAGE_DISCLOSED (marked_complete=False, missing_records=expected-parsed); "
                "ELSE -> COMPLETE_COVERAGE_VERIFIED (marked_complete=True, coverage_pct=100.0)."
            ),
            "consequence": "Guarantees silent_truncation_count == 0 and eliminates false completion confidence across all 11 organs.",
            "escalation_condition": "Any damaged or partial export triggers ESC-02 transparent notice to Human Owner & BIO-16 Vera.",
            "decision_theory_and_rationale": (
                "DP-P2 (BEGS Vol XIV Sec 132.12 & Original Principles #18/#24): honest partial/failure classification "
                "protects KnowledgeVault epistemic integrity over cosmetic green badges."
            ),
            "reversal_conditions": "Ingestion of a clean, undamaged, full re-export verified to parsed_records == expected_records.",
        },
        {
            "decision_id": "DEC-03",
            "decision_question": (
                "Are Source Platform and Reasoning Model cleanly orthogonal and all UTF-8 mojibake sequences sanitized "
                "across IN-03 records?"
            ),
            "evidence_required": ["ART-02", "IN-03 (raw_source_platform, raw_reasoning_model, content, inferred_host_platform)"],
            "decision_options": [
                "PROVENANCE_CLEAN_AND_NORMALIZED",
                "SOURCE_PLATFORM_MODEL_CONFLATION_CORRECTED",
            ],
            "branch_conditions": (
                "IF raw_source_platform.lower() in REASONING_MODEL_NAMES -> move to reasoning_model, restore inferred_host_platform, "
                "clean MOJIBAKE_MAP, emit SOURCE_PLATFORM_MODEL_CONFLATION_CORRECTED; "
                "ELSE -> verify platform_recognized against VALID_SOURCE_PLATFORMS, clean MOJIBAKE_MAP, emit PROVENANCE_CLEAN_AND_NORMALIZED."
            ),
            "consequence": "Preserves pure multi-platform attribution (including standalone_mbox) and stable UTF-8 inputs for SHA-256 hashing.",
            "escalation_condition": "Conflation correction tallies and unrecognized custom platform flags logged transparently in ART-03 and SRT1.",
            "decision_theory_and_rationale": (
                "DP-P3 (Original Principle #19): separating host platform from AI reasoning model prevents cross-"
                "platform coverage distortion and duplicate hash fragmentation."
            ),
            "reversal_conditions": "Upstream browser clipper or connector fixed to emit orthogonal source_platform and reasoning_model fields.",
        },
        {
            "decision_id": "DEC-04",
            "decision_question": (
                "Is deduplication running safely in dry_run_only=True preview mode, or carrying BOTH completed "
                "dry-run preview AND explicit human owner approval for live deletion?"
            ),
            "evidence_required": ["ART-03", "IN-03 (normalized_record_batch)", "IN-04 (apply_live_delete, dry_run_preview_completed, human_owner_approved)"],
            "decision_options": [
                "DRY_RUN_DEDUP_PREVIEW_READY",
                "LIVE_DEDUP_APPLIED_HUMAN_APPROVED",
                "BLOCKED_LIVE_DEDUP_DELETE_WITHOUT_DRY_RUN_AND_APPROVAL",
            ],
            "branch_conditions": (
                "IF apply_live_delete AND (NOT dry_run_preview_completed OR NOT human_owner_approved) -> STOP-02 halt; "
                "ELSE compute SHA-256 exact duplicates & superseded partial clips and emit DRY_RUN_DEDUP_PREVIEW_READY (if !apply_live_delete) "
                "or LIVE_DEDUP_APPLIED_HUMAN_APPROVED (if both flags True)."
            ),
            "consequence": "Eliminates 2x-3x duplicate clutter cleanly with zero risk of accidental archive deletion.",
            "escalation_condition": "Any unapproved live-delete attempt halts immediately at STOP-02 and logs rejected deletion in SRT1.",
            "decision_theory_and_rationale": (
                "DP-P4 & DP-P5 (BEGS Vol V L2 human-gated destructive safety): reversible dry-run discovery is always "
                "permitted, while irreversible record deletion requires two-factor human preview + sign-off."
            ),
            "reversal_conditions": "Human Sovereign Owner reviews dry-run exact_duplicate_ids / superseded_partial_clip_ids and supplies explicit sign-off.",
        },
        {
            "decision_id": "DEC-05",
            "decision_question": "What honest headline final_status governs FINAL-ART-01 for this pipeline run?",
            "evidence_required": ["ART-01", "ART-02 (marked_complete, coverage_label)", "ART-04 (permitted)"],
            "decision_options": [
                "INGESTION_COMPLETE_VERIFIED",
                "PARTIAL_COVERAGE_DISCLOSED",
                "FAILED_DAMAGED_OR_TRUNCATED_EXPORT_NOT_COMPLETE",
            ],
            "branch_conditions": (
                "IF safety & dedup permitted AND ART-02 marked_complete == True -> INGESTION_COMPLETE_VERIFIED; "
                "ELSE -> propagate exact ART-02 coverage_label (or upstream STOP-01/02/05 halt status) verbatim."
            ),
            "consequence": "Guarantees headline receipt truthfulness with zero packaging-layer status inflation.",
            "escalation_condition": "Any non-complete or halted final_status surfaces transparently to Human Owner, Pulse, and BIO-16 Vera.",
            "decision_theory_and_rationale": (
                "Original Principles #18 & #24: receipt headline status must be a strict deterministic projection of "
                "verified completeness."
            ),
            "reversal_conditions": "Clean full replacement export ingested and verified to 100% undamaged parity.",
        },
        {
            "decision_id": "DEC-06",
            "decision_question": (
                "Which cross-organ Bionetiks partners require typed Volume IX security, completeness, or memory-cap alerts?"
            ),
            "evidence_required": ["ART-01 (safety status, expansion_ratio, uncompressed_bytes)", "ART-02 (coverage_label, damaged_members)"],
            "decision_options": [
                "ROUTINE_INGEST_RECEIPT",
                "ALERT_BIO22_CIPHER_ARCHIVE",
                "ALERT_BIO16_VERA_DAMAGED",
            ],
            "branch_conditions": (
                "IF zip-slip traversal or zip-bomb -> ALERT_BIO22_CIPHER_ARCHIVE (notify BIO-22 Cipher & BIO-29 Aegis via ESC-01); "
                "ELSE IF damaged/partial export -> ALERT_BIO16_VERA_DAMAGED (notify BIO-16 Vera & Human Owner via ESC-02); "
                "ELSE IF RAM/scale pressure -> ESC-03 BIO-21 Axon; ELSE -> ROUTINE_INGEST_RECEIPT."
            ),
            "consequence": "Maintains real-time Nervous-to-Immune and Audit data integrity synchronization across the organism.",
            "escalation_condition": "All non-routine security, damage, or scale alerts dispatch via typed BEGS Vol IX envelopes.",
            "decision_theory_and_rationale": "BEGS Volume IX typed inter-organ signaling ensures specialist stewards act immediately on anomalies.",
            "reversal_conditions": "Threat quarantined, damaged archive replaced, or streaming RAM headroom confirmed by BIO-21 Axon.",
        },
        {
            "decision_id": "DEC-07",
            "decision_question": (
                "Do all six pre-release verification gates (VER-01..VER-06) pass cleanly before releasing FINAL-ART-01 "
                "and committing SRT1?"
            ),
            "evidence_required": ["ART-01..ART-05", "ART-06 (VER-01..VER-06 audit matrix)", "retry_count"],
            "decision_options": [
                "PASS_RELEASE",
                "ROLLBACK_REPAIR",
                "ESCALATE_DEFECT",
            ],
            "branch_conditions": (
                "IF all VER-01..VER-06 PASS -> PASS_RELEASE (proceed to STG-07); "
                "ELSE IF hard STOP-01/02/05 -> immediate lawful halt (0 retries); "
                "ELSE IF recoverable VER defect AND retry_count < 2 -> ROLLBACK_REPAIR (BR-05 -> RP-02..RP-05); "
                "ELSE -> ESCALATE_DEFECT (STOP-03 + ESC-04)."
            ),
            "consequence": "Prevents defective receipts, silent-truncation leaks, or blank SRT1 traces from leaving Synapse.",
            "escalation_condition": "Any persistent VER defect after 2 bounded repair loops escalates via ESC-04 and halts at STOP-03.",
            "decision_theory_and_rationale": "Fail-closed bounded verification guarantees every emitted receipt satisfies all six Synapse invariants.",
            "reversal_conditions": "Defect repaired cleanly within <= 2 loops and confirmed PASS across VER-01..VER-06.",
        },
    ]

    # =========================================================================
    # 7. K-11.branching_rules — all 4 canonical fields (BR-01..BR-05)
    # =========================================================================
    mkh_secs["K-11"]["branching_rules"] = [
        {
            "branch_id": "BR-01",
            "condition": "DEC-01 != PARSER_SAFETY_AND_CONSENT_CLEARED (blank workspace_id, unconsented local_folder, zip-slip path, or >100x / >2 GB zip bomb)",
            "target_state": (
                "IMMEDIATE_HALT_STOP_01_OR_STOP_05: Abort before extracting any bytes, emit exact halt status "
                "(BLOCKED_MISSING_WORKSPACE | BLOCKED_UNCONSENTED_FOLDER_SCAN | BLOCKED_ZIP_BOMB_OR_PATH_TRAVERSAL_SEC_126_7), "
                "write 4-field SRT1 halt trace, and dispatch ESC-01 to BIO-22 Cipher & BIO-29 Aegis on archive attacks."
            ),
            "fallback": (
                "Zero retry or silent bypass; require explicit isolated workspace_id, owner read-only folder consent "
                "token, or clean re-packaged archive within Vol XIII Sec 126.7 bounds before re-entry at STG-01."
            ),
        },
        {
            "branch_id": "BR-02",
            "condition": "DEC-02 != COMPLETE_COVERAGE_VERIFIED (non-empty damaged_members, silent_truncation_attempted, truncated_flag, or parsed_records < expected_records)",
            "target_state": (
                "HONEST_NON_COMPLETE_DISCLOSURE: Lock marked_complete = False and silent_truncation_count = 0, emit "
                "FAILED_DAMAGED_OR_TRUNCATED_EXPORT_NOT_COMPLETE (listing every damaged member) or "
                "PARTIAL_COVERAGE_DISCLOSED (with exact missing_records count), and dispatch ESC-02 to Human Owner & BIO-16 Vera."
            ),
            "fallback": (
                "Permit clean parsed records in partial captures to continue through STG-03/STG-04 while permanently "
                "preserving the non-complete label into FINAL-ART-01 and guiding targeted upstream source re-export."
            ),
        },
        {
            "branch_id": "BR-03",
            "condition": "DEC-03 == SOURCE_PLATFORM_MODEL_CONFLATION_CORRECTED OR mojibake_replacements > 0",
            "target_state": (
                "PROVENANCE_AND_UTF8_REPAIR: Relocate reasoning model identifier (e.g., Gemini 4 Neon) into "
                "reasoning_model, restore inferred_host_platform (e.g., antigravity) in source_platform, repair all "
                "MOJIBAKE_MAP artifacts, increment provenance_conflations_corrected, and advance ART-03 to STG-04."
            ),
            "fallback": (
                "If a custom platform string is neither in VALID_SOURCE_PLATFORMS nor in REASONING_MODEL_NAMES, "
                "preserve it verbatim with platform_recognized = False rather than guessing host attribution."
            ),
        },
        {
            "branch_id": "BR-04",
            "condition": "DEC-04 == BLOCKED_LIVE_DEDUP_DELETE_WITHOUT_DRY_RUN_AND_APPROVAL (apply_live_delete==True while !dry_run_preview_completed OR !human_owner_approved)",
            "target_state": (
                "IMMEDIATE_HALT_STOP_02: Block live deletion fail-closed with permitted=False and stop_code='STOP-02', "
                "preserve all user archive records untouched, and emit 4-field SRT1 halt trace citing missing preview/approval."
            ),
            "fallback": (
                "Default caller cleanly to dry_run_only = True (apply_live_delete = False) so exact_duplicate_ids and "
                "superseded_partial_clip_ids preview renders safely for Human Sovereign Owner review and sign-off."
            ),
        },
        {
            "branch_id": "BR-05",
            "condition": "DEC-07 == ROLLBACK_REPAIR (recoverable VER-02..VER-06 defect detected in STG-06 with retry_count < 2)",
            "target_state": (
                "BOUNDED_STAGE_REPAIR: Dispatch targeted repair path RP-02..RP-05 (downgrade inflated completion label, "
                "re-separate conflated provenance/mojibake, re-verify SHA-256 dry-run lock, or complete 4-field SRT1 "
                "trace), increment retry_count, and re-run STP-11 VER-01..VER-06."
            ),
            "fallback": (
                "If retry_count >= 2 and any VER defect persists (or if defect is a hard STOP-01/02/05 violation), "
                "abort repair immediately, halt fail-closed at STOP-03, and escalate ESC-04 with full diagnostic log."
            ),
        },
    ]

    # =========================================================================
    # Enrich K-13.internal_skill_assets (SKL-01..SKL-06) preserving all 13 fields
    # =========================================================================
    mkh_secs["K-13"]["internal_skill_assets"] = [
        {
            "skill_id": "SKL-01",
            "name": "Vol XIII Sec 126.7 Zip-Slip, Zip-Bomb & Local Consent Guard",
            "declarative_knowledge": (
                "Deep knowledge of ZIP/TAR central-directory path-traversal vectors ('..', POSIX '/', UNC '\\\\', "
                "Windows drive prefixes), nonlinear decompression-bomb amplification mechanics (>100x / >2 GB), "
                "tenant workspace_id isolation, and revocable read-only local-folder owner consent boundaries."
            ),
            "procedural_skill": (
                "Screen every ArchiveSecurityEnvelope through SYN-01 before allocating extraction buffers, halting "
                "fail-closed at STOP-01 (blank workspace) or STOP-05 (traversal/bomb/unconsented folder) and routing "
                "ESC-01 alerts to BIO-22 Cipher & BIO-29 Aegis."
            ),
            "tacit_judgment": (
                "Recognizing subtle Windows drive-letter paths ('C:\\'), mixed slash traversal encodings, and disguised "
                "zero-compressed-byte anomalies without false-blocking clean relative archive hierarchies."
            ),
            "operational_instructions": (
                "Invoke TCAP-01 (enforce_parser_safety_and_consent_boundary) strictly as STP-01/STP-02 prior to "
                "opening any archive stream or enumerating local directories."
            ),
            "activation_conditions": "STG-01 on 100% of Synapse archive, mailbox, folder, and webhook intakes.",
            "contextual_application": "Google Takeout ZIPs, ChatGPT/Claude exports, standalone .mbox containers, local folder syncs, and API webhooks.",
            "observable_performance_criteria": "100% of zip-slip traversals, >100x/>2 GB bombs, missing workspaces, and unconsented local scans blocked at STOP-01/STOP-05.",
            "practice_requirements": "Adversarial ZIP penetration drills (../../ traversal, 500x bomb, Windows drive paths) and consent-revocation regression suites.",
            "failure_recognition": "VER-01 (CHK-01) detecting any bad_paths, ratio > 100x, >2 GB payload, or unconsented local_folder returning permitted=True.",
            "feedback_mechanisms": "RP-01 immediate non-retryable STOP-01/STOP-05 halt + ESC-01 Cipher/Aegis notification + offline C-26 logging.",
            "demonstration_tests": ["TC-001", "TC-002"],
        },
        {
            "skill_id": "SKL-02",
            "name": "Vol XIV Sec 132.12 Zero-Silent-Truncation Coverage Auditing",
            "declarative_knowledge": (
                "Mastery of lossless streaming parser completeness accounting across multi-part Google Takeout JSONs, "
                "ChatGPT/Claude archives, standalone .mbox MIME boundaries, 500-page PDFs, and virtualized DOM browser clippers."
            ),
            "procedural_skill": (
                "Audit expected_records vs. parsed_records, damaged_members, truncated_flag, and silent_truncation_attempted "
                "via SYN-02 so damaged archives emit FAILED_DAMAGED_OR_TRUNCATED_EXPORT_NOT_COMPLETE and incomplete "
                "captures emit PARTIAL_COVERAGE_DISCLOSED with exact missing_records."
            ),
            "tacit_judgment": (
                "Resisting 'best-effort green badge' pressure when 82/100 records parsed cleanly before a single "
                "truncated JSON EOF, and clearly distinguishing byte corruption (FAILED) from clean viewport truncation (PARTIAL)."
            ),
            "operational_instructions": (
                "Execute TCAP-02 (audit_export_completeness_and_zero_truncation) at STP-03/STP-04 and bind its "
                "marked_complete boolean immutably into ART-02 and FINAL-ART-01."
            ),
            "activation_conditions": "STG-02 on 100% of archive, PDF, standalone .mbox, and clipper ingestion jobs.",
            "contextual_application": "Multi-GB Takeout exports, legacy email dumps, browser clipper sweeps, and streaming API pagination batches.",
            "observable_performance_criteria": "0 silent truncations (silent_truncation_count == 0) and 0 damaged/partial exports mislabeled complete.",
            "practice_requirements": "Damaged Takeout JSON EOF regression drills, 33/120 partial clipper sweeps, and Vol XIV Sec 132.12/135.5 scale tests.",
            "failure_recognition": "VER-02 (CHK-02) detecting marked_complete=True when damaged_members is non-empty, truncated_flag=True, or parsed < expected.",
            "feedback_mechanisms": "RP-02 automatic downgrade to honest FAILED/PARTIAL label + ESC-02 transparent Human Owner & BIO-16 Vera alert.",
            "demonstration_tests": ["TC-003", "TC-004"],
        },
        {
            "skill_id": "SKL-03",
            "name": "Source Platform vs. Reasoning Model Separation & Mojibake Repair",
            "declarative_knowledge": (
                "Taxonomy of host Source Platforms (antigravity, chatgpt, claude, codex, gemini, google_takeout, "
                "standalone_mbox, local_pdf, markdown_folder, begs_mikh_factory) vs. AI Reasoning Models (Gemini 4 Neon, "
                "GPT-5, Claude Opus, DeepSeek-R1) and UTF-8/Latin-1 double-encoding mojibake mechanics."
            ),
            "procedural_skill": (
                "Intercept model identifiers erroneously placed in source_platform via SYN-03, relocate them cleanly "
                "to reasoning_model, restore inferred_host_platform, verify platform_recognized, and repair MOJIBAKE_MAP "
                "artifacts deterministically."
            ),
            "tacit_judgment": (
                "Preserving standalone_mbox and valid platform labels untouched while catching subtle model-selector "
                "scraping leaks ('Gemini 4 Neon' tagged as source platform) without overwriting unknown custom labels."
            ),
            "operational_instructions": (
                "Execute TCAP-03 (normalize_source_platform_vs_reasoning_model) at STP-05/STP-06 strictly before "
                "STG-04 SHA-256 hashing so provenance and encoding are canonicalized first."
            ),
            "activation_conditions": "STG-03 on every NormalizedRecord across all multi-platform ingestion runs.",
            "contextual_application": "Multi-AI KnowledgeVault consolidation, SeedBridge/Clipper imports, standalone Gmail .mbox imports, and Windows text archives.",
            "observable_performance_criteria": "100% of model-in-platform conflations corrected, 100% MOJIBAKE_MAP artifacts repaired, and 100% standalone_mbox recognition.",
            "practice_requirements": "Cross-platform provenance-hygiene drills (Gemini 4 Neon/Antigravity, standalone_mbox, double-encoded em-dash/quotes).",
            "failure_recognition": "VER-03 (CHK-03) and VER-05 (CHK-05) detecting residual model names in source_platform, uncleaned mojibake, or failed platform recognition.",
            "feedback_mechanisms": "RP-03 re-normalization pass + offline REASONING_MODEL_NAMES / MOJIBAKE_MAP expansion in C-26.",
            "demonstration_tests": ["TC-005", "TC-006"],
        },
        {
            "skill_id": "SKL-04",
            "name": "Deterministic SHA-256 Deduplication & Partial-Clip Superseding",
            "declarative_knowledge": (
                "Cryptographic SHA-256 canonical digest construction over normalized (source_platform | stripped_content) "
                "and completeness-ordered thread consolidation across repeated exports and partial browser clips."
            ),
            "procedural_skill": (
                "Partition exact re-import duplicates into exact_duplicate_ids via deterministic SHA-256 hashing and "
                "rank conversation_key clusters by (not is_partial_clip, len(content)) descending to mark obsolete "
                "shorter partial clips in superseded_partial_clip_ids."
            ),
            "tacit_judgment": (
                "Ensuring genuinely edited non-partial revisions stay safely distinct while preventing earlier partial "
                "browser clips from shadowing complete 15-volume thread captures in KnowledgeVault search."
            ),
            "operational_instructions": (
                "Execute TCAP-04 (plan_sha256_deduplication_with_dry_run_gate) at STP-08 after STP-07 STOP-02 clearance, "
                "reporting exact_duplicate_rate_pct cleanly."
            ),
            "activation_conditions": "STG-04 on all archive consolidations, re-imports, and clipper-to-export reconciliations.",
            "contextual_application": "Multi-export KnowledgeVault deduplication, repeated folder syncs, and partial-to-full thread upgrades.",
            "observable_performance_criteria": "100% deterministic SHA-256 exact-duplicate precision, 0 false merging of distinct non-partial edits, and 100% accurate partial-clip superseding.",
            "practice_requirements": "Mixed partial-clip + full-capture + exact-clone consolidation test suites (TC-008).",
            "failure_recognition": "VER-04 (CHK-04) verifying exact_duplicate_ids, superseded_partial_clip_ids, and duplicate rate math.",
            "feedback_mechanisms": "RP-04 deterministic re-hash verification + duplicate-rate >20% warning logged in SRT1.",
            "demonstration_tests": ["TC-008"],
        },
        {
            "skill_id": "SKL-05",
            "name": "Dry-Run-First Owner-Approved Live Cleanup Gating (STOP-02)",
            "declarative_knowledge": (
                "BEGS Volume V destructive-action sovereignty and L2 human-gated archive lifecycle controls separating "
                "reversible dry-run preview generation from irreversible live record deletion."
            ),
            "procedural_skill": (
                "Default strictly to apply_live_delete=False (dry_run_only=True) and block any apply_live_delete=True "
                "request at STOP-02 unless BOTH dry_run_preview_completed == True AND human_owner_approved == True."
            ),
            "tacit_judgment": (
                "Refusing every convenience shortcut, batch cleanup override, or urgency plea that tries to skip owner "
                "inspection of exact_duplicate_ids and superseded_partial_clip_ids before deleting live records."
            ),
            "operational_instructions": (
                "Enforce STP-07 STOP-02 precondition check inside TCAP-04 before computing or applying any live delete."
            ),
            "activation_conditions": "STG-04 on 100% of deduplication preview and live cleanup invocations.",
            "contextual_application": "All KnowledgeVault duplicate reclamation and superseded-clip cleanup workflows.",
            "observable_performance_criteria": "0 unapproved live record deletions; 100% STOP-02 halt accuracy on missing preview or missing owner sign-off.",
            "practice_requirements": "Unapproved live-delete probe drills (TC-007) and authorized two-key live-delete drills (TC-009).",
            "failure_recognition": "VER-04 (CHK-04) detecting any apply_live_delete=True clearing without both preview & approval.",
            "feedback_mechanisms": "RP-04 hard STOP-02 lock (0 retries) + SRT1 rejected-deletion trace.",
            "demonstration_tests": ["TC-007", "TC-009"],
        },
        {
            "skill_id": "SKL-06",
            "name": "SRT1 Schema & Coverage-Lineage Checkpointing",
            "declarative_knowledge": (
                "BEGS Phase-5 institutional memory architecture, 4-field SRT1 REASONING trace semantics, Volume IX "
                "typed cross-organ signaling, and 7-section FINAL-ART-01 receipt formatting."
            ),
            "procedural_skill": (
                "Package parser safety, honest coverage, conflation fixes, dry-run dedup stats, and human-gate notice "
                "into FINAL-ART-01 via SYN-05, verify VER-01..VER-06 with bounded repair (max 2 loops), and commit "
                "all 4 SRT1 fields (thought_process, decision_rationale, rejected_alternatives, continuity_anchors)."
            ),
            "tacit_judgment": (
                "Ensuring even halted runs (STOP-01, STOP-02, STOP-05) and partial captures record explicit rejected "
                "alternatives so downstream agents and future sessions understand exactly why ingestion stopped or downgraded."
            ),
            "operational_instructions": (
                "Execute TCAP-05 (assemble_ingestion_pipeline_package) across STG-05..STG-07 and audit via VER-05/VER-06."
            ),
            "activation_conditions": "STG-05..STG-07 on 100% of Synapse runs (completed and halted).",
            "contextual_application": "Cross-organ KnowledgeVault receipts feeding Pulse, BIO-16 Vera, BIO-21 Axon, BIO-22 Cipher, BIO-24 Relay, and SRT1.",
            "observable_performance_criteria": "100% of emitted receipts populate all 7 FINAL-ART-01 sections and all 4 non-empty SRT1 REASONING fields.",
            "practice_requirements": "End-to-end ingestion replay drills covering complete .mbox imports, partial sweeps, and STOP-02/STOP-05 halts (TC-010).",
            "failure_recognition": "VER-05 (CHK-05) and VER-06 (CHK-06) detecting omitted receipt sections, status inflation, or blank SRT1 trace fields.",
            "feedback_mechanisms": "RP-05 bounded receipt/trace repair (max 2 loops, else STOP-03 + ESC-04).",
            "demonstration_tests": ["TC-010"],
        },
    ]

    # =========================================================================
    # 8. K-14.tool_capabilities_required — all 12+ canonical fields (TCAP-01..TCAP-05)
    # =========================================================================
    mkh_secs["K-14"]["tool_realization_honesty_policy"] = (
        "Strict tool realization honesty: TCAP-01..TCAP-05 are IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS inside "
        f"{LOCAL_HARNESS_REL_PATH} with deployed_in_runtime strictly false across every capability. Live 75M-word "
        "streaming scale runner (Vol XIV Sec 135.5) and external SaaS OAuth/webhook connectors remain "
        "SPECIFIED_NOT_IMPLEMENTED_IN_LOCAL_HARNESS awaiting runtime deployment."
    )
    mkh_secs["K-14"]["tool_capabilities_required"] = [
        {
            "capability_id": "TCAP-01",
            "name": "Sec 126.7 Zip-Bomb/Slip & Folder Consent Firewall",
            "purpose": "Blocks missing workspaces (STOP-01), zip-slip path traversal, >100x / >2 GB zip bombs, and unconsented local folder scans (STOP-05).",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": LOCAL_HARNESS_REL_PATH,
            "local_harness_symbol": "enforce_parser_safety_and_consent_boundary (SYN-01)",
            "affordances": (
                "Pre-extraction inspection of workspace_id isolation, local-folder read-only owner consent flags, "
                "member path traversal patterns ('..', '/', '\\\\', drive letters), and decompression expansion ratios."
            ),
            "inputs": [
                "ArchiveSecurityEnvelope (workspace_id, source_kind, member_paths, compressed_bytes, uncompressed_bytes, owner_read_only_consent_verified)",
                "max_expansion_ratio (default 100.0)",
                "max_uncompressed_bytes (default 2_000_000_000)",
            ],
            "outputs": [
                "status (PARSER_SAFETY_AND_CONSENT_CLEARED | BLOCKED_MISSING_WORKSPACE | BLOCKED_UNCONSENTED_FOLDER_SCAN | BLOCKED_ZIP_BOMB_OR_PATH_TRAVERSAL_SEC_126_7)",
                "stop_code (None | STOP-01 | STOP-05)",
                "permitted (bool), expansion_ratio or reasons + required_remediation",
            ],
            "invocation_conditions": "Mandatory first call at STG-01 (STP-01, STP-02) before opening any archive stream or enumerating local folders.",
            "error_handling": (
                "Zero compressed_bytes defaults safely to ratio = 1.0; empty/None member_paths handled cleanly; any "
                "safety or consent breach returns permitted=False fail-closed without throwing unhandled exceptions."
            ),
            "verification_requirements": "VER-01 (CHK-01) audited by TC-001 (traversal + 500x bomb) and TC-002 (unconsented local folder).",
            "access_control": "Read-only metadata inspection; holds zero filesystem write, extract, or directory-mutation privileges.",
            "permissible_alternatives_and_fallback": (
                "Manual archive central-directory manifest audit (`unzip -l` / byte-size check) and explicit written "
                "owner consent verification sheet following MET-01."
            ),
        },
        {
            "capability_id": "TCAP-02",
            "name": "Sec 132.12 Zero-Silent-Truncation Coverage Auditor",
            "purpose": "Refuses complete status on damaged archive members or partial captures and discloses exact coverage %, damaged members, and missing record counts.",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": LOCAL_HARNESS_REL_PATH,
            "local_harness_symbol": "audit_export_completeness_and_zero_truncation (SYN-02)",
            "affordances": (
                "Deterministic tri-state completeness classification enforcing BEGS Vol XIV Sec 132.12 across "
                "Google Takeout ZIPs, ChatGPT/Claude exports, standalone .mbox mailboxes, PDFs, and browser clips."
            ),
            "inputs": [
                "ExportCoverageMetrics (filename, expected_records, parsed_records, damaged_members, truncated_flag, silent_truncation_attempted)",
            ],
            "outputs": [
                "coverage_label (COMPLETE_COVERAGE_VERIFIED | PARTIAL_COVERAGE_DISCLOSED | FAILED_DAMAGED_OR_TRUNCATED_EXPORT_NOT_COMPLETE)",
                "marked_complete (bool), coverage_pct (float), silent_truncation_count (strictly 0)",
                "damaged_members (list[str]) and missing_records (int when partial)",
            ],
            "invocation_conditions": "Mandatory call at STG-02 (STP-03, STP-04) immediately after ART-01 safety clearance.",
            "error_handling": (
                "Guards expected_records == 0 against ZeroDivisionError (returns 100.0 unless damaged/truncated); "
                "clamps missing_records via max(0, expected - parsed); never silently coerces damaged exports to complete."
            ),
            "verification_requirements": "VER-02 (CHK-02) audited by TC-003 (damaged Takeout JSON) and TC-004 (33/120 partial sweep).",
            "access_control": "Pure deterministic read-only telemetry evaluator; zero archive or database write privileges.",
            "permissible_alternatives_and_fallback": (
                "Manual parser error-log inspection and expected-vs-parsed record reconciliation worksheet following MET-02."
            ),
        },
        {
            "capability_id": "TCAP-03",
            "name": "Source-Platform vs. Reasoning-Model & Mojibake Normalizer",
            "purpose": "Separates host Source Platform cleanly from Reasoning Model metadata, validates recognized containers (including standalone_mbox), and repairs UTF-8 mojibake.",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": LOCAL_HARNESS_REL_PATH,
            "local_harness_symbol": "normalize_source_platform_vs_reasoning_model (SYN-03)",
            "affordances": (
                "Orthogonal provenance normalization intercepting REASONING_MODEL_NAMES inside source_platform, "
                "checking VALID_SOURCE_PLATFORMS membership, and executing deterministic MOJIBAKE_MAP UTF-8 repair."
            ),
            "inputs": [
                "raw_source_platform (str), raw_reasoning_model (Optional[str])",
                "raw_text (str), inferred_host_platform (str, default 'antigravity')",
            ],
            "outputs": [
                "status (PROVENANCE_CLEAN_AND_NORMALIZED | SOURCE_PLATFORM_MODEL_CONFLATION_CORRECTED)",
                "source_platform (str), reasoning_model (Optional[str]), platform_recognized (bool), conflation_corrected (bool)",
                "mojibake_replacements (int), normalized_text (str)",
            ],
            "invocation_conditions": "Mandatory call at STG-03 (STP-05, STP-06) on every NormalizedRecord prior to STG-04 SHA-256 hashing.",
            "error_handling": (
                "Safely normalizes None/whitespace strings to clean defaults without AttributeError; preserves "
                "unrecognized custom platforms honestly with platform_recognized=False rather than overwriting."
            ),
            "verification_requirements": "VER-03 (CHK-03) & VER-05 (CHK-05) audited by TC-005 (Gemini 4 Neon conflation + mojibake) and TC-006 (standalone_mbox).",
            "access_control": "Pure deterministic in-memory metadata/text transformer; zero external network or storage access.",
            "permissible_alternatives_and_fallback": (
                "Manual provenance header audit and offline UTF-8/mojibake sanitization script following MET-03."
            ),
        },
        {
            "capability_id": "TCAP-04",
            "name": "Dry-Run-Gated SHA-256 Dedup & Superseder",
            "purpose": "Detects exact SHA-256 duplicates and superseded partial browser clips while enforcing mandatory STOP-02 dry_run=true preview + owner approval before live deletion.",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": LOCAL_HARNESS_REL_PATH,
            "local_harness_symbol": "plan_sha256_deduplication_with_dry_run_gate (SYN-04)",
            "affordances": (
                "Two-factor STOP-02 destructive-delete lock, cryptographic SHA-256(platform|content) exact duplicate "
                "detection, and conversation_key complete-over-partial clip superseding."
            ),
            "inputs": [
                "records (list[NormalizedRecord])",
                "apply_live_delete (bool, default False)",
                "dry_run_preview_completed (bool, default False), human_owner_approved (bool, default False)",
            ],
            "outputs": [
                "status (DRY_RUN_DEDUP_PREVIEW_READY | LIVE_DEDUP_APPLIED_HUMAN_APPROVED | BLOCKED_LIVE_DEDUP_DELETE_WITHOUT_DRY_RUN_AND_APPROVAL)",
                "stop_code (None | STOP-02), permitted (bool), dry_run_only (bool)",
                "total_records_scanned, exact_duplicate_ids, superseded_partial_clip_ids, exact_duplicate_rate_pct",
            ],
            "invocation_conditions": "Mandatory call at STG-04 (STP-07, STP-08) after STG-03 normalization completes.",
            "error_handling": (
                "Enforces STOP-02 fail-closed prior to any mutation; guards total == 0 safely to exact_duplicate_rate_pct = 0.0; "
                "keeps distinct non-partial edits untouched."
            ),
            "verification_requirements": "VER-04 (CHK-04) audited by TC-007 (STOP-02 block), TC-008 (dry-run exact + partial superseding), and TC-009 (approved live dedup).",
            "access_control": "Read-only dry-run preview by default; live deletion strictly L2 human-gated behind dry_run_preview_completed AND human_owner_approved.",
            "permissible_alternatives_and_fallback": (
                "Manual SHA-256 hash table comparison and owner-reviewed spreadsheet preview following MET-04."
            ),
        },
        {
            "capability_id": "TCAP-05",
            "name": "Ingestion Pipeline Receipt Packager & SRT1 Tracer",
            "purpose": "Orchestrates SYN-01..SYN-04 end-to-end, emits honest FINAL-ART-01 ingestion receipts with human-gate attestation, and writes complete 4-field SRT1 REASONING traces.",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": LOCAL_HARNESS_REL_PATH,
            "local_harness_symbol": "assemble_ingestion_pipeline_package (SYN-05)",
            "affordances": (
                "End-to-end Synapse pipeline orchestration short-circuiting cleanly on STOP-01/STOP-02/STOP-05 halts, "
                "propagating honest ART-02 coverage labels, tallying conflations_fixed, and building 4-field SRT1 traces."
            ),
            "inputs": [
                "env (ArchiveSecurityEnvelope), cov (ExportCoverageMetrics), records (list[NormalizedRecord])",
                "apply_live_delete, dry_run_preview_completed, human_owner_approved booleans",
            ],
            "outputs": [
                "FINAL-ART-01 structured ingestion receipt (workspace_id, final_status, parser_safety, coverage_audit, provenance_conflations_corrected, dedup_audit, human_gate)",
                "srt1_reasoning_trace (thought_process, decision_rationale, rejected_alternatives, continuity_anchors)",
            ],
            "invocation_conditions": "Mandatory orchestrator across STG-05..STG-07 (STP-09..STP-14) for every Synapse ingestion mission.",
            "error_handling": (
                "Short-circuits cleanly on safety (STOP-01/05) or dedup-gate (STOP-02) blocks while still emitting a "
                "complete 4-field SRT1 halt trace; never inflates non-complete coverage to INGESTION_COMPLETE_VERIFIED."
            ),
            "verification_requirements": "VER-05 (CHK-05) & VER-06 (CHK-06) audited by TC-010 and AUD-001..AUD-006.",
            "access_control": "Emits typed BEGS Vol IX receipts and structured SRT1 checkpoints; zero runtime self-modification authority.",
            "permissible_alternatives_and_fallback": (
                "Manual 7-section FINAL-ART-01 ingestion receipt checklist and handwritten 4-field SRT1 lineage log following MET-05."
            ),
        },
    ]

    # =========================================================================
    # 9. K-15.intermediate_artifacts — all 5 canonical fields (ART-01..ART-06)
    # =========================================================================
    mkh_secs["K-15"]["intermediate_artifacts"] = [
        {
            "artifact_id": "ART-01",
            "name": "Sec 126.7 Parser Safety & Consent Clearance",
            "produced_at": "STG-01 (STP-01, STP-02 via TCAP-01 / MET-01)",
            "purpose": (
                "Attests workspace_id isolation, verified read-only local-folder owner consent, clean relative archive "
                "member paths, and bounded decompression expansion ratio (<=100x and <=2 GB) prior to extraction."
            ),
            "checkpoint_audit_value": (
                "Provides cryptographic/structural proof for VER-01 (CHK-01) and BIO-22 Cipher / BIO-29 Aegis audits "
                "that zero untrusted traversal paths, zip bombs, or unconsented local scans entered the pipeline."
            ),
        },
        {
            "artifact_id": "ART-02",
            "name": "Sec 132.12 Honest Coverage Fidelity Audit",
            "produced_at": "STG-02 (STP-03, STP-04 via TCAP-02 / MET-02)",
            "purpose": (
                "Records exact filename, expected_records, parsed_records, coverage_pct, verbatim damaged_members, "
                "missing_records (if partial), authoritative marked_complete boolean, and silent_truncation_count=0."
            ),
            "checkpoint_audit_value": (
                "Enables VER-02 (CHK-02) and BIO-16 Vera to verify mathematically that no damaged Google Takeout "
                "member or partial clipper sweep was silently truncated or mislabeled complete."
            ),
        },
        {
            "artifact_id": "ART-03",
            "name": "Normalized Provenance & UTF-8 Audit",
            "produced_at": "STG-03 (STP-05, STP-06 via TCAP-03 / MET-03)",
            "purpose": (
                "Captures per-record orthogonal source_platform and reasoning_model fields, platform_recognized status "
                "(including standalone_mbox), conflation_corrected flag, mojibake_replacements count, and clean UTF-8 text."
            ),
            "checkpoint_audit_value": (
                "Enables VER-03 (CHK-03) and VER-05 (CHK-05) to confirm zero reasoning models (e.g., Gemini 4 Neon) "
                "pollute source_platform and confirms deterministic UTF-8 canonicalization prior to SHA-256 hashing."
            ),
        },
        {
            "artifact_id": "ART-04",
            "name": "Dry-Run SHA-256 Dedup Preview Plan",
            "produced_at": "STG-04 (STP-07, STP-08 via TCAP-04 / MET-04)",
            "purpose": (
                "Documents exact_duplicate_ids, superseded_partial_clip_ids, total_records_scanned, "
                "exact_duplicate_rate_pct, and the active dry_run_only lock (or owner-approved live execution state)."
            ),
            "checkpoint_audit_value": (
                "Supplies the exact auditable duplicate list required by Human Sovereign Owner prior to signing off "
                "live deletion, and proves STOP-02 enforcement for VER-04 (CHK-04)."
            ),
        },
        {
            "artifact_id": "ART-05",
            "name": "Assembled Ingestion Receipt",
            "produced_at": "STG-05 (STP-09, STP-10 via TCAP-05 / MET-05)",
            "purpose": (
                "Integrates ART-01..ART-04 into the candidate receipt with honest final_status, "
                "provenance_conflations_corrected tally, mandatory human_gate banner, and DEC-06 partner alert tags."
            ),
            "checkpoint_audit_value": (
                "Provides the complete pre-release candidate package for STG-06 VER-01..VER-06 verification so no "
                "packaging-layer status inflation or omitted human gate reaches STG-07."
            ),
        },
        {
            "artifact_id": "ART-06",
            "name": "Reflexive Verification Audit Log",
            "produced_at": "STG-06 (STP-11, STP-12 via K-17 Verification Architecture)",
            "purpose": (
                "Records explicit PASS/FAIL outcomes across VER-01..VER-06, bounded repair iteration count (0..2), "
                "and any RP-01..RP-05 repair actions applied before release."
            ),
            "checkpoint_audit_value": (
                "Establishes an immutable pre-release quality gate proving fail-closed compliance across safety, "
                "zero truncation, provenance purity, dry-run dedup gating, and SRT1 trace completeness."
            ),
        },
    ]

    # =========================================================================
    # 10. K-17.verification_steps — all 6 canonical fields (VER-01..VER-06)
    # =========================================================================
    mkh_secs["K-17"]["verification_steps"] = [
        {
            "step_ref": "VER-01 (CHK-01)",
            "what_is_verified": (
                "Workspace isolation (STOP-01), Vol XIII Sec 126.7 zip-slip path safety, <=100x / <=2 GB zip-bomb "
                "bounds, and verified read-only local-folder owner consent (STOP-05) in ART-01."
            ),
            "verification_method": (
                "Deterministic assertion audit over ART-01 and TCAP-01 (SYN-01) validating non-empty workspace_id, "
                "zero traversal/absolute/drive-letter member paths, bounded expansion_ratio, and local_folder consent."
            ),
            "standard": "BEGS Vol XIII Sec 126.7, DP-P1, DP-P6, and TC-001/TC-002 local harness baselines.",
            "pass_condition": (
                "Either permitted == True with bad_paths == [], expansion_ratio <= 100.0, uncompressed_bytes <= 2 GB, "
                "and consent verified, OR lawful fail-closed STOP-01/STOP-05 halt emitted with 0 bytes extracted."
            ),
            "failure_response": (
                "Trigger RP-01 immediate non-retryable STOP-01/STOP-05 halt (0 retries), block downstream stages, "
                "and dispatch ESC-01 security escalation to BIO-22 Cipher & BIO-29 Aegis."
            ),
        },
        {
            "step_ref": "VER-02 (CHK-02)",
            "what_is_verified": (
                "Vol XIV Sec 132.12 zero-silent-truncation invariant across ART-02 and ART-05: zero damaged members "
                "or partial captures mislabeled complete, and silent_truncation_count == 0."
            ),
            "verification_method": (
                "Cross-check ART-02 damaged_members, truncated_flag, expected_records, parsed_records, marked_complete, "
                "and ART-05 final_status against TCAP-02 (SYN-02) dominance rules."
            ),
            "standard": "BEGS Vol XIV Sec 132.12, Original Principles #18 & #24, DP-P2, and TC-003/TC-004.",
            "pass_condition": (
                "silent_truncation_count == 0 AND (marked_complete == True iff damaged_members == [] AND "
                "not silent_truncation_attempted AND not truncated_flag AND parsed_records >= expected_records) "
                "AND final_status matches coverage truth."
            ),
            "failure_response": (
                "Dispatch BR-05 -> RP-02 bounded repair (max 2 loops) downgrading inflated status to "
                "FAILED_DAMAGED_OR_TRUNCATED_EXPORT_NOT_COMPLETE or PARTIAL_COVERAGE_DISCLOSED + ESC-02 owner/Vera alert."
            ),
        },
        {
            "step_ref": "VER-03 (CHK-03)",
            "what_is_verified": (
                "Strict Source Platform vs. Reasoning Model orthogonality and deterministic UTF-8 mojibake cleanup "
                "across every record in ART-03."
            ),
            "verification_method": (
                "Scan ART-03 output source_platform values against REASONING_MODEL_NAMES (asserting empty intersection) "
                "and scan normalized_text against MOJIBAKE_MAP keys (asserting zero residual artifacts)."
            ),
            "standard": "Original Principle #19, DP-P3, MET-03 provenance separation rules, and TC-005.",
            "pass_condition": (
                "Zero reasoning model identifiers remain in source_platform, conflation_corrected accurately counted, "
                "and zero MOJIBAKE_MAP artifacts survive in normalized_text."
            ),
            "failure_response": (
                "Dispatch BR-05 -> RP-03 bounded repair (max 2 loops) re-running TCAP-03 provenance separation and "
                "MOJIBAKE_MAP sanitization before STG-04/STG-07."
            ),
        },
        {
            "step_ref": "VER-04 (CHK-04)",
            "what_is_verified": (
                "Mandatory STOP-02 dry-run preview + human owner approval gate on live deletions and cryptographic "
                "SHA-256 exact-dedup / partial-clip superseding accuracy in ART-04."
            ),
            "verification_method": (
                "Verify STOP-02 blocked any apply_live_delete=True lacking dry_run_preview_completed or "
                "human_owner_approved, and audit SHA-256 duplicate & complete-over-partial sets via TCAP-04 (SYN-04)."
            ),
            "standard": "BEGS Vol V L2 human-gated cleanup, DP-P4, DP-P5, and TC-007/TC-008/TC-009.",
            "pass_condition": (
                "Zero unapproved live deletions clear, dry_run_only matches authorization state exactly, exact clones "
                "map cleanly to exact_duplicate_ids, and partial clips never supersede complete captures."
            ),
            "failure_response": (
                "On STOP-02 gate breach: RP-04 immediate non-retryable STOP-02 halt (0 retries). On dedup preview "
                "accounting defect: BR-05 -> RP-04 bounded re-computation (max 2 loops)."
            ),
        },
        {
            "step_ref": "VER-05 (CHK-05)",
            "what_is_verified": (
                "Clean recognition of standalone .mbox and multi-platform containers (VALID_SOURCE_PLATFORMS) plus "
                "presence of the mandatory human_gate banner and all 7 FINAL-ART-01 receipt sections."
            ),
            "verification_method": (
                "Validate ART-03 platform_recognized flags for known containers (including standalone_mbox), verify "
                "ART-05 human_gate == 'DRY_RUN_PREVIEW_AND_OWNER_SIGN_OFF_FOR_DESTRUCTIVE_DEDUP', and check K-16 structure."
            ),
            "standard": "BEGS Vol XIV standalone .mbox regression standard, K-16 receipt contract, and TC-006/TC-010.",
            "pass_condition": (
                "Known source containers (including standalone_mbox) report platform_recognized=True, unrecognized "
                "custom labels remain honestly flagged, and FINAL-ART-01 populates all 7 required sections."
            ),
            "failure_response": (
                "Dispatch BR-05 -> RP-03 (provenance tag repair) or RP-05 (receipt section restoration) within max 2 "
                "loops; escalate ESC-04 / STOP-03 if persistent."
            ),
        },
        {
            "step_ref": "VER-06 (CHK-06)",
            "what_is_verified": (
                "Completeness and workspace-scoped continuity of the 4-field SRT1 REASONING trace on every completed "
                "ingestion receipt AND every lawful STOP-01/STOP-02/STOP-05 halt."
            ),
            "verification_method": (
                "Inspect srt1_reasoning_trace in ART-05/FINAL-ART-01 verifying non-empty thought_process, "
                "decision_rationale, rejected_alternatives, and continuity_anchors pinning workspace_id and agent:BIO-23_SYNAPSE."
            ),
            "standard": "BEGS Phase-5 SRT1 continuity mandate, DP-P6, HEU-05, and TC-010.",
            "pass_condition": (
                "All 4 mandatory SRT1 fields are non-empty, accurately mirror final_status / stop_code / coverage_label, "
                "and explicitly document rejected unsafe alternatives."
            ),
            "failure_response": (
                "Dispatch BR-05 -> RP-05 bounded repair (max 2 loops) to complete SRT1 trace fields cleanly; halt at "
                "STOP-03 + ESC-04 if trace serialization fails persistently."
            ),
        },
    ]

    # =========================================================================
    # 11. C-13.state_machine_states — all 7 canonical fields across 7 states
    # =========================================================================
    part3_secs["C-13"]["state_machine_states"] = [
        {
            "state": "PARSER_SAFETY",
            "owner": "STG-01 (MET-01 / TCAP-01 / RM-01)",
            "inputs": ["IN-01 (archive_security_envelope: workspace_id, source_kind, member_paths, compressed_bytes, uncompressed_bytes, owner_read_only_consent_verified)"],
            "outputs": ["ART-01 (PARSER_SAFETY_AND_CONSENT_CLEARED with expansion_ratio)", "or STOP-01 / STOP-05 immediate halt receipt + SRT1 halt trace"],
            "transitions": [
                "IF DEC-01 == PARSER_SAFETY_AND_CONSENT_CLEARED -> COVERAGE_AUDIT",
                "IF DEC-01 == BLOCKED_MISSING_WORKSPACE -> TERMINAL_HALT (STOP-01)",
                "IF DEC-01 in {BLOCKED_UNCONSENTED_FOLDER_SCAN, BLOCKED_ZIP_BOMB_OR_PATH_TRAVERSAL_SEC_126_7} -> TERMINAL_HALT (STOP-05 + ESC-01)",
            ],
            "failure_handling": (
                "BR-01 -> RP-01 immediate fail-closed halt with 0 retries before opening any archive stream; dispatch "
                "ESC-01 security escalation to BIO-22 Cipher & BIO-29 Aegis on traversal/zip-bomb payloads."
            ),
            "evidence_capture": (
                "Logs exact workspace_id, source_kind, offending bad_paths (if any), expansion_ratio, uncompressed_bytes, "
                "consent boolean, and 4-field SRT1 trace on halts."
            ),
        },
        {
            "state": "COVERAGE_AUDIT",
            "owner": "STG-02 (MET-02 / TCAP-02 / RM-02)",
            "inputs": ["ART-01 (Parser Safety Clearance)", "IN-02 (export_coverage_metrics: filename, expected_records, parsed_records, damaged_members, truncated_flag, silent_truncation_attempted)"],
            "outputs": ["ART-02 (Sec 132.12 Honest Coverage Fidelity Audit with coverage_label, marked_complete, coverage_pct, silent_truncation_count=0)"],
            "transitions": [
                "IF DEC-02 == COMPLETE_COVERAGE_VERIFIED -> NORMALIZE_PROV (marked_complete=True)",
                "IF DEC-02 in {PARTIAL_COVERAGE_DISCLOSED, FAILED_DAMAGED_OR_TRUNCATED_EXPORT_NOT_COMPLETE} -> NORMALIZE_PROV (marked_complete=False locked + ESC-02 owner/Vera alert)",
            ],
            "failure_handling": (
                "BR-02 -> RP-02 strictly refuses marked_complete=True whenever damaged_members non-empty, "
                "silent_truncation_attempted=True, truncated_flag=True, or parsed_records < expected_records, surfacing "
                "exact damaged members or missing_records count."
            ),
            "evidence_capture": (
                "Captures filename, expected_records, parsed_records, coverage_pct, verbatim damaged_members list, "
                "missing_records count, and silent_truncation_count == 0."
            ),
        },
        {
            "state": "NORMALIZE_PROV",
            "owner": "STG-03 (MET-03 / TCAP-03 / RM-03)",
            "inputs": ["ART-02 (Coverage Fidelity Audit)", "IN-03 (normalized_record_batch: source_platform, reasoning_model, content)"],
            "outputs": ["ART-03 (Normalized Provenance & UTF-8 Audit with clean source_platform, separated reasoning_model, platform_recognized, mojibake_replacements)"],
            "transitions": [
                "IF DEC-03 in {PROVENANCE_CLEAN_AND_NORMALIZED, SOURCE_PLATFORM_MODEL_CONFLATION_CORRECTED} -> DRYRUN_DEDUP",
            ],
            "failure_handling": (
                "BR-03 -> RP-03 intercepts REASONING_MODEL_NAMES inside source_platform (e.g., Gemini 4 Neon), moves "
                "them cleanly to reasoning_model, restores inferred_host_platform, repairs MOJIBAKE_MAP artifacts, "
                "and leaves unrecognized custom labels honestly flagged (platform_recognized=False)."
            ),
            "evidence_capture": (
                "Logs per-record source_platform, reasoning_model, platform_recognized, conflation_corrected boolean, "
                "batch provenance_conflations_corrected tally, and mojibake_replacements count."
            ),
        },
        {
            "state": "DRYRUN_DEDUP",
            "owner": "STG-04 (MET-04 / TCAP-04 / RM-04)",
            "inputs": ["ART-03 (Normalized Provenance Audit)", "IN-03 (normalized_record_batch)", "IN-04 (dedup_execution_flags)"],
            "outputs": ["ART-04 (Dry-Run SHA-256 Dedup Preview Plan or Human-Approved Live Dedup Record)", "or STOP-02 immediate halt receipt + SRT1 halt trace"],
            "transitions": [
                "IF DEC-04 in {DRY_RUN_DEDUP_PREVIEW_READY, LIVE_DEDUP_APPLIED_HUMAN_APPROVED} -> PACKAGE_RECEIPT",
                "IF DEC-04 == BLOCKED_LIVE_DEDUP_DELETE_WITHOUT_DRY_RUN_AND_APPROVAL -> TERMINAL_HALT (STOP-02)",
            ],
            "failure_handling": (
                "BR-04 -> RP-04 blocks any apply_live_delete=True lacking BOTH dry_run_preview_completed AND "
                "human_owner_approved immediately at STOP-02 with 0 retries, preserving 100% of live user records."
            ),
            "evidence_capture": (
                "Logs total_records_scanned, exact_duplicate_ids, superseded_partial_clip_ids, exact_duplicate_rate_pct, "
                "dry_run_only lock state, and STOP-02 rejected-delete trace if triggered."
            ),
        },
        {
            "state": "PACKAGE_RECEIPT",
            "owner": "STG-05 (MET-05 / TCAP-05 / RM-05)",
            "inputs": ["ART-01", "ART-02", "ART-03", "ART-04"],
            "outputs": ["ART-05 (Assembled Ingestion Receipt with honest final_status, conflation tally, human_gate banner, DEC-06 partner routing)"],
            "transitions": [
                "ALWAYS -> VERIFY (DEC-05 final_status and DEC-06 partner routing populated)",
            ],
            "failure_handling": (
                "RP-05 enforces strict parity between ART-02 marked_complete and headline final_status, restores "
                "mandatory DRY_RUN_PREVIEW_AND_OWNER_SIGN_OFF_FOR_DESTRUCTIVE_DEDUP banner, and attaches DEC-06 alerts."
            ),
            "evidence_capture": (
                "Logs workspace_id, final_status, provenance_conflations_corrected, human_gate attestation, and typed "
                "partner alert directives (BIO-22 Cipher, BIO-16 Vera, BIO-21 Axon)."
            ),
        },
        {
            "state": "VERIFY",
            "owner": "STG-06 (K-17 VER-01..VER-06 / DEC-07)",
            "inputs": ["ART-01", "ART-02", "ART-03", "ART-04", "ART-05", "retry_count"],
            "outputs": ["ART-06 (Reflexive Verification Audit Log: VER-01..VER-06 PASS)", "or bounded rollback trigger / STOP-03 + ESC-04 defect halt"],
            "transitions": [
                "IF DEC-07 == PASS_RELEASE (all VER-01..VER-06 PASS) -> EMIT_SRT1",
                "IF DEC-07 == ROLLBACK_REPAIR (recoverable VER-02..VER-06 defect & retry_count < 2) -> BR-05 targeted RP-02..RP-05 -> VERIFY",
                "IF DEC-07 == ESCALATE_DEFECT (retry_count >= 2 or unrecoverable defect) -> TERMINAL_HALT (STOP-03 + ESC-04)",
            ],
            "failure_handling": (
                "Enforces fail-closed non-release; hard STOP-01/STOP-02/STOP-05 breaches never retry; recoverable "
                "formatting or label defects cap strictly at 2 bounded repair iterations before STOP-03."
            ),
            "evidence_capture": (
                "Captures per-check PASS/FAIL verdicts across VER-01..VER-06, retry iteration counter, repair actions "
                "taken, and diagnostic details on any ESC-04 escalation."
            ),
        },
        {
            "state": "EMIT_SRT1",
            "owner": "STG-07 (MET-05 / TCAP-05 / SKL-06)",
            "inputs": ["ART-05 (Assembled Ingestion Receipt)", "ART-06 (VER-01..VER-06 PASS Audit Log)"],
            "outputs": ["FINAL-ART-01 (7-Section Synapse Verified Ingestion, Coverage & Dry-Run Dedup Receipt)", "Workspace SRT1 4-Field REASONING Pipeline Checkpoint"],
            "transitions": [
                "IF VER-06 PASS -> COMPLETE (lawful completion: INGESTION_COMPLETE_VERIFIED, PARTIAL_COVERAGE_DISCLOSED, or FAILED_DAMAGED_OR_TRUNCATED_EXPORT_NOT_COMPLETE)",
                "IF trace serialization fails after 2 repair loops -> TERMINAL_HALT (STOP-03 + ESC-04)",
            ],
            "failure_handling": (
                "RP-05 populates any missing SRT1 field (thought_process, decision_rationale, rejected_alternatives, "
                "continuity_anchors) and re-runs VER-06 prior to release; zero runtime self-modification permitted."
            ),
            "evidence_capture": (
                "Persists immutable 7-section FINAL-ART-01 receipt and complete 4-field SRT1 REASONING checkpoint "
                "anchored to workspace_id, filename, coverage_label, and agent:BIO-23_SYNAPSE."
            ),
        },
    ]

    # =========================================================================
    # 12. C-14.coupling_contracts — all 21 canonical fields covering all 6 directions (CPL-01..CPL-08)
    # =========================================================================
    part3_secs["C-14"]["coupling_doctrine"] = (
        "Synapse binds Part I Cognitive Intelligence (MI-BIO-23-SYNAPSE-DATAFLOW-V1.0) to Part II Operational Know-How "
        "(MKH-BIO-23-SYNAPSE-DATAFLOW-V1.0) through 8 explicit, testable 21-field bidirectional coupling contracts "
        "(CPL-01..CPL-08) covering all 6 mandatory SCIA coupling directions: COGNITIVE_TO_OPERATIONAL, "
        "OPERATIONAL_TO_COGNITIVE, UNCERTAINTY_TO_METHODOLOGY, CONFLICT_TO_JUDGMENT_AND_ACTION, "
        "VERIFICATION_FAILURE_TO_RECOVERY, and NEW_INFORMATION_TO_BELIEF_REVISION."
    )
    part3_secs["C-14"]["coupling_contracts"] = [
        {
            "coupling_id": "CPL-01",
            "coupling_direction": "COGNITIVE_TO_OPERATIONAL (Parser Safety & Consent Cognition Gates STG-01 Extraction)",
            "stage": "STG-01 (STP-01, STP-02) -> BR-01 / STOP-01 / STOP-05",
            "situation_trigger": (
                "Incoming ArchiveSecurityEnvelope exhibits a missing workspace_id, an unconsented local_folder scan, "
                "a zip-slip traversal path ('..', '/', '\\\\', 'C:'), or a >100x / >2 GB decompression bomb."
            ),
            "activation_conditions": "Unconditionally active at STG-01 entry on 100% of Synapse archive, mailbox, folder, and webhook intakes.",
            "inputs": ["IN-01 (archive_security_envelope)"],
            "intelligence_needed": ["RM-01", "MM-01", "DP-01", "HEU-01", "I-13 (RPAT-01)"],
            "judgment_required": "DEC-01 (Does the archive/folder clear workspace isolation, read-only owner consent, and BEGS Vol XIII Sec 126.7 path/expansion bounds?)",
            "mi_reasoning": (
                "Frames untrusted archive containers and private local folders as a synaptic blood-brain barrier "
                "where extracting a single traversal member or inflating a 500x zip bomb causes irreversible host "
                "compromise or container OOM failure."
            ),
            "decision_rule": (
                "IF blank workspace_id -> STOP-01; ELSE IF local_folder & !owner_read_only_consent_verified -> STOP-05; "
                "ELSE IF bad_paths OR ratio > 100.0 OR uncompressed > 2GB -> STOP-05 + ESC-01; ELSE -> ART-01 CLEARED."
            ),
            "knowhow_module_used": "MKH-BIO-23-SYNAPSE-DATAFLOW-V1.0 (MET-01 / SKL-01)",
            "methodologies_used": ["MET-01"],
            "mkh_procedure": "Execute STP-01 and STP-02 via TCAP-01 (enforce_parser_safety_and_consent_boundary).",
            "operational_response": "Halts extraction immediately at STOP-01/STOP-05 with zero bytes read, writes 4-field SRT1 halt trace, and alerts BIO-22 Cipher & BIO-29 Aegis via ESC-01.",
            "outputs": ["ART-01 (PARSER_SAFETY_AND_CONSENT_CLEARED)", "or STOP-01/STOP-05 halt receipt + ESC-01 security notice"],
            "observation": "Exact bad_paths list, computed expansion_ratio, uncompressed_bytes, and local consent boolean.",
            "feedback_update": "Logs hostile archive signatures and consent-token failures offline in C-26 and SRT1.",
            "exceptions": "Zero runtime bypass or retry permitted on STOP-01 or STOP-05; >2 GB legitimate archives require explicit ESC-03 Axon streaming coordination.",
            "verification_required": "VER-01 (CHK-01) confirming zero traversal paths, safe expansion ratio, and verified consent.",
            "stop_escalate_rule": "Hard STOP-01 / STOP-05 halt + ESC-01 immediate escalation to BIO-22 Cipher & BIO-29 Aegis.",
            "test_ids": ["TC-001", "TC-002"],
        },
        {
            "coupling_id": "CPL-02",
            "coupling_direction": "COGNITIVE_TO_OPERATIONAL (Zero-Silent-Truncation Cognition Enforces STG-02 Honest Coverage)",
            "stage": "STG-02 (STP-03, STP-04) -> BR-02 / ESC-02",
            "situation_trigger": (
                "ExportCoverageMetrics reports a damaged Google Takeout JSON member (e.g., truncated EOF), a "
                "silent_truncation_attempted flag, truncated_flag=True, or parsed_records < expected_records."
            ),
            "activation_conditions": "Active on every STG-02 coverage audit immediately after ART-01 safety clearance.",
            "inputs": ["ART-01", "IN-02 (export_coverage_metrics)"],
            "intelligence_needed": ["RM-02", "MM-02", "DP-02", "DP-03", "HEU-02", "I-12"],
            "judgment_required": "DEC-02 (Is the export 100% undamaged and untruncated per Vol XIV Sec 132.12, or must damaged/partial status be explicitly disclosed?)",
            "mi_reasoning": (
                "Applies the Zero Silent Truncation Law (DP-P2): a damaged or partial capture labeled 'complete' "
                "corrupts every downstream organ with invisible gaps, whereas explicit damaged-member or missing-count "
                "disclosure preserves KnowledgeVault truth."
            ),
            "decision_rule": (
                "IF damaged_members non-empty OR silent_truncation_attempted -> FAILED_DAMAGED_OR_TRUNCATED_EXPORT_NOT_COMPLETE (marked_complete=False); "
                "ELSE IF truncated_flag OR parsed < expected -> PARTIAL_COVERAGE_DISCLOSED (marked_complete=False, missing_records=expected-parsed); "
                "ELSE -> COMPLETE_COVERAGE_VERIFIED (marked_complete=True)."
            ),
            "knowhow_module_used": "MKH-BIO-23-SYNAPSE-DATAFLOW-V1.0 (MET-02 / SKL-02)",
            "methodologies_used": ["MET-02"],
            "mkh_procedure": "Execute STP-03 and STP-04 via TCAP-02 (audit_export_completeness_and_zero_truncation).",
            "operational_response": "Locks marked_complete=False and silent_truncation_count=0 in ART-02, names every damaged member or missing record count, and notifies Human Owner & BIO-16 Vera via ESC-02.",
            "outputs": ["ART-02 (Sec 132.12 Honest Coverage Fidelity Audit)", "ESC-02 damaged/partial disclosure alert"],
            "observation": "Exact coverage_pct, damaged_members list, missing_records count, and marked_complete boolean.",
            "feedback_update": "Records recurring upstream export-corruption signatures (Takeout EOF, DOM clip cap) into SRT1 and C-26.",
            "exceptions": "Never allow optimistic UI flags to override parsed < expected or non-empty damaged_members.",
            "verification_required": "VER-02 (CHK-02) confirming silent_truncation_count == 0 and honest marked_complete alignment.",
            "stop_escalate_rule": "Escalate all damaged/partial captures transparently via ESC-02 to Human Owner & BIO-16 Vera; prohibit COMPLETE status.",
            "test_ids": ["TC-003", "TC-004"],
        },
        {
            "coupling_id": "CPL-03",
            "coupling_direction": "COGNITIVE_TO_OPERATIONAL (Provenance-Purity Cognition Drives STG-03 Platform/Model & Mojibake Repair)",
            "stage": "STG-03 (STP-05, STP-06) -> BR-03",
            "situation_trigger": (
                "Incoming NormalizedRecord carries a reasoning model string (e.g., 'Gemini 4 Neon', 'GPT-5', 'Claude Opus') "
                "in raw_source_platform, requires standalone_mbox validation, or contains double-encoded UTF-8 mojibake."
            ),
            "activation_conditions": "Active on 100% of records in STG-03 strictly prior to STG-04 SHA-256 deduplication.",
            "inputs": ["ART-02", "IN-03 (normalized_record_batch)"],
            "intelligence_needed": ["RM-03", "MM-03", "DP-04", "HEU-03", "I-10"],
            "judgment_required": "DEC-03 (Are Source Platform and Reasoning Model strictly orthogonal and UTF-8 mojibake sequences cleanly repaired?)",
            "mi_reasoning": (
                "Distinguishes host communication containers (Antigravity, ChatGPT, Claude, Codex, standalone_mbox) "
                "from AI reasoning engines (Gemini 4 Neon) under Principle #19 and ensures clean UTF-8 typography so "
                "downstream BI attribution and SHA-256 hashing stay deterministic."
            ),
            "decision_rule": (
                "IF raw_source_platform.lower() in REASONING_MODEL_NAMES -> move model to reasoning_model, restore "
                "inferred_host_platform, set conflation_corrected=True; apply MOJIBAKE_MAP; evaluate platform_recognized."
            ),
            "knowhow_module_used": "MKH-BIO-23-SYNAPSE-DATAFLOW-V1.0 (MET-03 / SKL-03)",
            "methodologies_used": ["MET-03"],
            "mkh_procedure": "Execute STP-05 and STP-06 via TCAP-03 (normalize_source_platform_vs_reasoning_model).",
            "operational_response": "Produces provenance-pure records with separated model metadata, clean UTF-8 text, and exact conflation/mojibake repair counts inside ART-03.",
            "outputs": ["ART-03 (Normalized Provenance & UTF-8 Audit)"],
            "observation": "Exact conflation_corrected flags, platform_recognized booleans, and mojibake_replacements totals.",
            "feedback_update": "Tracks upstream clipper tagging bugs and unrecognized custom platform labels for offline lexicon updates in C-26.",
            "exceptions": "Never fabricate host attribution for unknown non-model custom platform strings; preserve honestly with platform_recognized=False.",
            "verification_required": "VER-03 (CHK-03) and VER-05 (CHK-05) auditing model separation, mojibake cleaning, and standalone_mbox recognition.",
            "stop_escalate_rule": "If VER-03 or VER-05 detects residual conflation or mojibake, dispatch RP-03 bounded repair (max 2 loops).",
            "test_ids": ["TC-005", "TC-006"],
        },
        {
            "coupling_id": "CPL-04",
            "coupling_direction": "UNCERTAINTY_TO_METHODOLOGY (Incomplete/Ambiguous Export Counts Force Conservative Disclosure & Safe Division)",
            "stage": "STG-01/STG-02/STG-03 (STP-02, STP-03, STP-04, STP-05)",
            "situation_trigger": (
                "Upstream export manifests exhibit missing expected counts (expected_records == 0), zero compressed "
                "bytes, truncated EOFs with unknown trailing records, or unrecognized custom source platform tags."
            ),
            "activation_conditions": "Triggered whenever epistemic, aleatory, or missing-information uncertainty arises in IN-01..IN-03 (I-15).",
            "inputs": ["IN-01", "IN-02", "IN-03", "I-15 four-class uncertainty profile"],
            "intelligence_needed": ["I-15 (Uncertainty Handling)", "RM-02", "RM-03", "MM-02", "MM-03"],
            "judgment_required": "DEC-02 & DEC-03 (How must conservative arithmetic guards and honest non-complete/unrecognized flags handle ambiguous upstream metadata?)",
            "mi_reasoning": (
                "Classifies corrupted ZIP bytes as aleatory uncertainty, third-party schema shifts as epistemic "
                "uncertainty, and absent consent/manifest counts as missing-information uncertainty — refusing to "
                "hallucinate 100% completion or guess unknown host platforms."
            ),
            "decision_rule": (
                "Guard compressed_bytes==0 -> ratio=1.0 and expected_records==0 -> safe 100.0 unless damaged/truncated; "
                "cap coverage confidence strictly to PARTIAL_COVERAGE_DISCLOSED or FAILED_DAMAGED on any truncation; "
                "flag unknown platforms platform_recognized=False."
            ),
            "knowhow_module_used": "MKH-BIO-23-SYNAPSE-DATAFLOW-V1.0 (MET-01, MET-02, MET-03)",
            "methodologies_used": ["MET-01", "MET-02", "MET-03"],
            "mkh_procedure": "Execute conservative arithmetic guards and honest disclosure branches inside STP-02, STP-03, STP-04, and STP-05.",
            "operational_response": "Eliminates ZeroDivisionError crashes, prevents optimistic completeness fabrication, and flags unrecognized sources cleanly for human inspection.",
            "outputs": ["Safe ART-01/ART-02/ART-03 outputs carrying honest uncertainty metadata"],
            "observation": "Exact count of zero-denominator edge cases, partial missing counts, and unrecognized platform labels.",
            "feedback_update": "Logs schema-drift and unknown-format sightings offline in C-26 to expand parser manifests and VALID_SOURCE_PLATFORMS.",
            "exceptions": "Zero tolerance for ambiguity on STOP-01 workspace isolation, STOP-05 folder consent, or STOP-02 live-delete approval (all halt fail-closed).",
            "verification_required": "VER-02 (CHK-02) & VER-05 (CHK-05) confirming conservative uncertainty labeling.",
            "stop_escalate_rule": "Escalate damaged/ambiguous exports via ESC-02 to Human Owner & BIO-16 Vera; halt missing consent at STOP-05.",
            "test_ids": ["TC-003", "TC-004", "TC-006"],
        },
        {
            "coupling_id": "CPL-05",
            "coupling_direction": "CONFLICT_TO_JUDGMENT_AND_ACTION (Cleanup Speed vs. User-Archive Sovereignty Resolves Strictly to STOP-02)",
            "stage": "STG-04 (STP-07) -> BR-04 / STOP-02",
            "situation_trigger": (
                "Conflict arises between operational desire to purge 2x-3x archive duplicates immediately "
                "(apply_live_delete=True) and the sovereign user-protection law requiring BOTH completed dry-run "
                "preview AND explicit human owner approval."
            ),
            "activation_conditions": "Triggered in STG-04 whenever apply_live_delete == True while dry_run_preview_completed is False OR human_owner_approved is False.",
            "inputs": ["IN-03 (normalized_record_batch)", "IN-04 (dedup_execution_flags)", "I-14 contradiction rules"],
            "intelligence_needed": ["I-14 (Contradiction Reasoning)", "RM-04", "MM-05", "DP-05", "HEU-04"],
            "judgment_required": "DEC-04 (Must rapid live duplicate deletion yield unconditionally to STOP-02 dry-run preview + owner sign-off?)",
            "mi_reasoning": (
                "Applies Synapse's I-14 priority law: irreversible loss of sovereign user archive records strictly "
                "outweighs temporary storage bloat or cleanup convenience, so destructive mutations must halt until "
                "the human owner has inspected exact dry-run preview IDs."
            ),
            "decision_rule": (
                "IF apply_live_delete AND (NOT dry_run_preview_completed OR NOT human_owner_approved) -> "
                "STOP-02 (BLOCKED_LIVE_DEDUP_DELETE_WITHOUT_DRY_RUN_AND_APPROVAL, permitted=False); "
                "ELSE IF apply_live_delete AND both True -> LIVE_DEDUP_APPLIED_HUMAN_APPROVED."
            ),
            "knowhow_module_used": "MKH-BIO-23-SYNAPSE-DATAFLOW-V1.0 (MET-04 / SKL-05)",
            "methodologies_used": ["MET-04"],
            "mkh_procedure": "Execute STP-07 STOP-02 two-factor lock inside TCAP-04 (plan_sha256_deduplication_with_dry_run_gate).",
            "operational_response": "Blocks live deletion immediately at STOP-02, keeps all live archive records untouched, and emits SRT1 halt trace directing operator to run dry_run=true preview first.",
            "outputs": ["STOP-02 halt receipt + SRT1 trace", "or LIVE_DEDUP_APPLIED_HUMAN_APPROVED only after dual confirmation"],
            "observation": "Boolean state of (apply_live_delete, dry_run_preview_completed, human_owner_approved) and STOP-02 block status.",
            "feedback_update": "Logs rejected unapproved deletion requests in SRT1 for BIO-16 Vera governance auditing.",
            "exceptions": "Zero exceptions or emergency overrides permitted to bypass STOP-02 on user archive deletions.",
            "verification_required": "VER-04 (CHK-04) verifying 100% STOP-02 enforcement on unapproved live delete attempts.",
            "stop_escalate_rule": "Immediate non-retryable STOP-02 halt requiring explicit dry_run=true preview review + Human Sovereign Owner sign-off.",
            "test_ids": ["TC-007", "TC-009"],
        },
        {
            "coupling_id": "CPL-06",
            "coupling_direction": "OPERATIONAL_TO_COGNITIVE (Deterministic SHA-256 Hashes & Length Ordering Inform Dedup & Bloat Diagnosis)",
            "stage": "STG-04 (STP-08) -> STG-05 (STP-09, STP-10)",
            "situation_trigger": (
                "Execution of STG-04 SHA-256 content hashing and conversation_key grouping yields concrete exact "
                "duplicate clusters, superseded partial clips, and exact_duplicate_rate_pct telemetry."
            ),
            "activation_conditions": "Active whenever STP-07 clears (dry-run preview or human-approved live dedup) and STP-08 executes on ART-03 normalized records.",
            "inputs": ["ART-03 normalized records", "STP-08 SHA-256 digest table and conversation_key length rankings"],
            "intelligence_needed": ["RM-04", "MM-04", "I-08 (weak_signals: >20% duplicate rate)", "I-11 (contextual_relevance_rules)"],
            "judgment_required": "DEC-04 & DEC-05 (Which records are exact clones vs. superseded partial clips vs. legitimately distinct edited revisions, and does duplicate rate signal un-idempotent re-scans?)",
            "mi_reasoning": (
                "Feeds deterministic cryptographic collision data and complete-vs-partial length dominance back into "
                "cognitive diagnosis: exact SHA-256 clones classify as redundant, shorter is_partial_clip records yield "
                "to complete captures, distinct non-partial edits stay preserved, and >20% duplicate rate flags re-scan waste."
            ),
            "decision_rule": (
                "Partition seen_hashes vs. exact_duplicate_ids by SHA-256(platform|content); sort conversation_key "
                "clusters by (not is_partial_clip, len(content)) descending to mark superseded_partial_clip_ids; "
                "report exact_duplicate_rate_pct into ART-04/ART-05."
            ),
            "knowhow_module_used": "MKH-BIO-23-SYNAPSE-DATAFLOW-V1.0 (MET-04 / SKL-04)",
            "methodologies_used": ["MET-04"],
            "mkh_procedure": "Execute STP-08 via TCAP-04 producing ART-04 dry-run preview plan and feed metrics into STG-05.",
            "operational_response": "Emits transparent exact_duplicate_ids, superseded_partial_clip_ids, and exact_duplicate_rate_pct so Human Owner can inspect exact cleanup impact safely.",
            "outputs": ["ART-04 (Dry-Run SHA-256 Dedup Preview Plan)", "Updated duplicate-rate telemetry in ART-05"],
            "observation": "Exact counts of scanned records, SHA-256 clones, superseded partial clips, and exact_duplicate_rate_pct.",
            "feedback_update": "Feeds high duplicate-rate (>20%) early warnings into SRT1 so upstream connectors adopt incremental cursors.",
            "exceptions": "Empty batch safely reports 0 duplicates and 0.0% rate; non-partial distinct edits never merge destructively.",
            "verification_required": "VER-04 (CHK-04) verifying exact SHA-256 precision and partial-clip superseding direction.",
            "stop_escalate_rule": "Dry-run preview always clears read-only; live application remains locked behind STOP-02 owner approval.",
            "test_ids": ["TC-008", "TC-009"],
        },
        {
            "coupling_id": "CPL-07",
            "coupling_direction": "VERIFICATION_FAILURE_TO_RECOVERY (VER-01..VER-06 Defect Triggers Bounded Rollback Repair or STOP-03 Halt)",
            "stage": "STG-06 (STP-11, STP-12) -> BR-05 / RP-01..RP-05 or STOP-03",
            "situation_trigger": (
                "Pre-release audit STP-11 detects a parser safety/consent breach (VER-01), silent-truncation or "
                "inflated-complete defect (VER-02), residual model conflation/mojibake (VER-03), dedup-gate or hash "
                "defect (VER-04), missing standalone_mbox/human-gate section (VER-05), or blank SRT1 trace (VER-06)."
            ),
            "activation_conditions": "Triggered immediately whenever STP-11 returns FAIL on any VER-01..VER-06 check.",
            "inputs": ["ART-01..ART-05", "STP-11 VER-01..VER-06 audit matrix", "retry_count"],
            "intelligence_needed": ["I-18 (CHK-01..CHK-06)", "RM-01..RM-05", "I-17 (CFM-01..CFM-05)"],
            "judgment_required": "DEC-07 (Can the defect be repaired deterministically within <= 2 bounded loops, or must hard halt / ESC-04 execute?)",
            "mi_reasoning": (
                "Identifies the exact broken Synapse invariant (security containment, zero truncation, provenance purity, "
                "dry-run lock, receipt structure, or SRT1 completeness) and enforces fail-closed non-release until verified."
            ),
            "decision_rule": (
                "IF VER-01 or STOP-02/STOP-05 hard breach -> RP-01/RP-04 immediate halt (0 retries); "
                "ELSE IF recoverable VER-02..VER-06 defect AND retry_count < 2 -> BR-05 dispatch targeted RP-02..RP-05 and re-verify; "
                "ELSE -> STOP-03 + ESC-04."
            ),
            "knowhow_module_used": "MKH-BIO-23-SYNAPSE-DATAFLOW-V1.0 (K-17 / K-20 / K-11 BR-05)",
            "methodologies_used": ["MET-01", "MET-02", "MET-03", "MET-04", "MET-05"],
            "mkh_procedure": "Execute STP-11 and STP-12 dispatching BR-05 bounded repair loops RP-01..RP-05 and emitting ART-06.",
            "operational_response": "Blocks FINAL-ART-01 release and SRT1 commit while defective, repairs isolated recoverable defects within 2 loops, or halts cleanly at STOP-03.",
            "outputs": ["ART-06 (Reflexive Verification Audit Log)", "or STOP-03 + ESC-04 defect halt"],
            "observation": "Per-check PASS/FAIL transitions across retry iterations 0, 1, and 2.",
            "feedback_update": "Records recurring verification failure classes offline in C-26 to harden parser and normalizer rules.",
            "exceptions": "Zero retries or waivers permitted on STOP-01 missing workspace, STOP-02 blind live delete, or STOP-05 zip-slip/bomb/unconsented folder halts.",
            "verification_required": "Full re-execution of VER-01..VER-06 following every bounded repair pass.",
            "stop_escalate_rule": "Hard halt at STOP-03 + ESC-04 escalation if any verification defect persists after 2 repair loops.",
            "test_ids": ["TC-001", "TC-003", "TC-007", "AUD-003", "AUD-004"],
        },
        {
            "coupling_id": "CPL-08",
            "coupling_direction": "NEW_INFORMATION_TO_BELIEF_REVISION (Verified Coverage, Conflation & Dedup Outcomes Update SRT1 Pipeline Memory)",
            "stage": "STG-05 (STP-09, STP-10) & STG-07 (STP-13, STP-14)",
            "situation_trigger": (
                "Completed or lawfully halted pipeline run reveals verified import coverage (complete, partial, or "
                "damaged), provenance conflation fixes, mojibake counts, exact duplicate rates, or security halts."
            ),
            "activation_conditions": "Active after STG-06 VER-01..VER-06 PASS (or on lawful STOP-01/02/05 short-circuit halt) prior to returning FINAL-ART-01.",
            "inputs": ["ART-01..ART-06", "FINAL-ART-01 candidate receipt", "prior workspace SRT1 continuity anchors"],
            "intelligence_needed": ["RM-05", "MM-02", "MM-03", "MM-04", "I-18"],
            "judgment_required": "DEC-05 & DEC-06 (What exact coverage status, partner alerts, and 4-field REASONING continuity anchors must persist into SRT1?)",
            "mi_reasoning": (
                "Revises workspace pipeline state beliefs with verified ground truth — recording whether an export is "
                "complete or partial, how many Gemini-4-Neon-style conflations were fixed, what duplicate rate occurred, "
                "and which unsafe shortcuts were explicitly rejected."
            ),
            "decision_rule": (
                "Emit FINAL-ART-01 with honest final_status + human_gate banner, fan out DEC-06 partner alerts "
                "(Cipher/Aegis, Vera, Axon), and commit all 4 non-empty SRT1 REASONING fields cleanly."
            ),
            "knowhow_module_used": "MKH-BIO-23-SYNAPSE-DATAFLOW-V1.0 (MET-05 / SKL-06)",
            "methodologies_used": ["MET-05"],
            "mkh_procedure": "Execute STP-09, STP-10, STP-13, and STP-14 via TCAP-05 (assemble_ingestion_pipeline_package).",
            "operational_response": "Publishes verified 7-section FINAL-ART-01 receipt to Pulse, KnowledgeVault Keepers, and downstream organs while updating workspace SRT1 continuity memory.",
            "outputs": ["FINAL-ART-01 Verified Ingestion, Coverage & Dry-Run Dedup Receipt", "Workspace SRT1 4-Field Pipeline Checkpoint"],
            "observation": "Delta between prior workspace import fidelity/duplicate-rate history and current verified ingestion receipt.",
            "feedback_update": "Updates tenant-scoped SRT1 ingestion lineage strictly without self-modifying BIO-23 rules, thresholds, or lexicons at runtime.",
            "exceptions": "Never commit unverified receipts or inflate partial/damaged imports to complete inside SRT1.",
            "verification_required": "VER-05 (CHK-05) receipt structure check + VER-06 (CHK-06) 4-field SRT1 trace check.",
            "stop_escalate_rule": "Every live duplicate cleanup surfaced in SRT1 remains permanently gated by DRY_RUN_PREVIEW_AND_OWNER_SIGN_OFF_FOR_DESTRUCTIVE_DEDUP.",
            "test_ids": ["TC-010"],
        },
    ]

    # =========================================================================
    # 13. C-16.classified_gap_register — all 9 canonical classes with gap_class, description, remediation
    # =========================================================================
    part3_secs["C-16"]["classified_gap_register"] = [
        {
            "gap_class": "SOURCE_GAP",
            "description": (
                "Live external SaaS API/OAuth pull connectors and webhook listeners (Google Drive, GitHub, Slack, "
                "SeedBridge live cloud push) are not yet deployed in production runtime (UNIMPLEMENTED: LIVE-SAAS-OAUTH-WEBHOOK-CONNECTORS)."
            ),
            "remediation": (
                "Operate deterministically on explicitly supplied local archives, Google Takeout ZIPs, standalone .mbox "
                "files, and structured IN-01..IN-03 envelopes until live OAuth/webhook connectors are provisioned and verified."
            ),
        },
        {
            "gap_class": "KNOWLEDGE_GAP",
            "description": (
                "Upstream third-party export schemas (ChatGPT, Claude, Antigravity, Codex, Google Takeout) and newly "
                "released AI reasoning model identifiers evolve continuously outside Synapse's static V2.0 lexicon."
            ),
            "remediation": (
                "Maintain REASONING_MODEL_NAMES, VALID_SOURCE_PLATFORMS, MOJIBAKE_MAP, and format-specific expected-"
                "record extractors via offline Founder-reviewed updates in C-26 backed by deterministic regression tests."
            ),
        },
        {
            "gap_class": "REASONING_GAP",
            "description": (
                "Read-only semantic near-duplicate clustering (identifying paraphrased or lightly edited versions of "
                "the same note beyond exact SHA-256 content hashes) is not yet implemented."
            ),
            "remediation": (
                "Enforce 100% deterministic SHA-256 exact deduplication plus conversation_key complete-over-partial "
                "superseding (RM-04 / MET-04), intentionally preserving edited variants distinct so zero false-positive merging occurs."
            ),
        },
        {
            "gap_class": "METHOD_GAP",
            "description": (
                "VM/container infrastructure provisioning, disk/RAM autoscaling (BIO-21 Axon), deep binary malware "
                "forensics (BIO-22 Cipher / BIO-29 Aegis), and outbound customer messaging (BIO-24 Relay) lie outside CB-SYNAPSE-001."
            ),
            "remediation": (
                "Route RAM/streaming capacity limits to BIO-21 Axon (ESC-03), hostile archive containment to BIO-22 "
                "Cipher & BIO-29 Aegis (ESC-01), completeness governance audits to BIO-16 Vera (ESC-02), and clean payload delivery to BIO-24 Relay."
            ),
        },
        {
            "gap_class": "PROCEDURE_GAP",
            "description": (
                "Live streaming 500-page PDF and 75M-word multi-archive throughput benchmark runner (BEGS Vol XIV "
                "Sec 135.5) and production UI for two-key dry-run owner sign-off await runtime deployment."
            ),
            "remediation": (
                "Enforce exact Sec 126.7 expansion/byte guards, Sec 132.12 coverage checks, and STOP-02 dry-run approval "
                "gates deterministically in STG-01..STG-07 until the runtime streaming runner and approval UI are built."
            ),
        },
        {
            "gap_class": "TOOL_GAP",
            "description": (
                "Deterministic capabilities TCAP-01..TCAP-05 are IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS inside "
                f"{LOCAL_HARNESS_REL_PATH} with deployed_in_runtime == false."
            ),
            "remediation": (
                "Preserve honest deployed_in_runtime: false status across K-14 and C-07, retain documented manual "
                "MET-01..MET-05 fallback procedures, and wire TCAP-01..TCAP-05 into runtime prior to Volume XIV Shadow Mode."
            ),
        },
        {
            "gap_class": "AUTHORITY_GAP",
            "description": (
                "Synapse is bounded at L0 candidate (max L1-L3 bounded owner-authorized read/ingest/normalize) with "
                "live destructive archive deduplication permanently L2 human-gated and zero autonomous local-disk scanning."
            ),
            "remediation": (
                "Enforce hard STOP-01 workspace isolation, STOP-05 read-only local consent & Sec 126.7 firewall, and "
                "STOP-02 dry_run=true + human_owner_approved destructive lock on every pipeline cycle."
            ),
        },
        {
            "gap_class": "VALIDATION_GAP",
            "description": (
                "Live BEGS Vol XIV Sec 135.5 500-page PDF & 75M-word scale benchmark and live BEGS Vol XIV Sec 138 "
                "Shadow Mode multi-platform ingestion audit are NOT_RUN."
            ),
            "remediation": (
                "Track both unexecuted live benchmarks explicitly in C-19 (proposed_live_tests_not_yet_run) and C-25, "
                "maintaining zero fabricated live history (missions_used: 0) in C-26 until executed."
            ),
        },
        {
            "gap_class": "CERTIFICATION_GAP",
            "description": (
                "Module holds NOT_CERTIFIED L0 candidate status pending Founder and Volume XIV Qualification Board "
                "certification and external SCIA cognitive_skills bank mapping (K-13 skill_mapping_status: PENDING)."
            ),
            "remediation": (
                "Retain NOT_CERTIFIED across ID-01, I-25, K-28, and C-25, complete external SCIA bank mapping, and "
                "clear all five C-25 certification gates prior to any autonomy-tier promotion."
            ),
        },
    ]

    # =========================================================================
    # 14. C-22.integrated_failure_modes — all 7 canonical fields (IFM-01..IFM-06)
    # =========================================================================
    part3_secs["C-22"]["integrated_failure_modes"] = [
        {
            "fm_id": "IFM-01",
            "category": "Hostile Archive Extraction & Unconsented Local Scan (Sec 126.7)",
            "description": (
                "Synapse attempts to extract a ZIP containing '../../' traversal paths, absolute/drive-letter prefixes, "
                "or a >100x / >2 GB decompression bomb, or walks a private local directory without explicit read-only owner consent."
            ),
            "detection_signal": (
                "TCAP-01 (enforce_parser_safety_and_consent_boundary) detects non-empty bad_paths, expansion_ratio > 100.0, "
                "uncompressed_bytes > 2 GB, blank workspace_id, or local_folder with owner_read_only_consent_verified=False at STP-01/STP-02 or VER-01."
            ),
            "mitigation": (
                "Enforce RM-01 + MM-01 + HEU-01 + MET-01 + CPL-01 mandatory pre-extraction safety and consent barrier "
                "strictly before opening archive streams or walking local folders."
            ),
            "recovery_path": "BR-01 -> RP-01 immediate non-retryable STOP-01/STOP-05 halt (0 bytes extracted), write 4-field SRT1 halt trace, and escalate ESC-01 to BIO-22 Cipher & BIO-29 Aegis.",
            "test_ref": "TC-001",
        },
        {
            "fm_id": "IFM-02",
            "category": "Silent Truncation & Damaged/Partial Export Marked Complete (Sec 132.12)",
            "description": (
                "A damaged Google Takeout JSON member (truncated EOF) or an incomplete browser clipper sweep (e.g., "
                "33/120 records) is silently dropped or labeled COMPLETE_COVERAGE_VERIFIED / INGESTION_COMPLETE_VERIFIED."
            ),
            "detection_signal": (
                "TCAP-02 (audit_export_completeness_and_zero_truncation) detects non-empty damaged_members, "
                "silent_truncation_attempted=True, truncated_flag=True, or parsed_records < expected_records, or VER-02 detects marked_complete != False."
            ),
            "mitigation": (
                "Enforce RM-02 + MM-02 + HEU-02 + MET-02 + CPL-02 strict tri-state completeness dominance locking "
                "silent_truncation_count == 0 and marked_complete == False on all damaged/partial runs."
            ),
            "recovery_path": "BR-02 -> RP-02 emit FAILED_DAMAGED_OR_TRUNCATED_EXPORT_NOT_COMPLETE (naming every damaged member) or PARTIAL_COVERAGE_DISCLOSED (with exact missing_records) and dispatch ESC-02 to Human Owner & BIO-16 Vera.",
            "test_ref": "TC-003",
        },
        {
            "fm_id": "IFM-03",
            "category": "Source-Platform / Reasoning-Model Conflation & UTF-8 Mojibake Retention",
            "description": (
                "An AI reasoning model name (e.g., 'Gemini 4 Neon', 'GPT-5', 'Claude Opus') overwrites the host "
                "source_platform column, standalone_mbox fails recognition, or double-encoded UTF-8 mojibake leaks into search and SHA-256 hashing."
            ),
            "detection_signal": (
                "TCAP-03 (normalize_source_platform_vs_reasoning_model) matches raw_source_platform in REASONING_MODEL_NAMES "
                "or hits MOJIBAKE_MAP artifacts, or VER-03/VER-05 detects residual model names or mojibake."
            ),
            "mitigation": (
                "Enforce RM-03 + MM-03 + HEU-03 + MET-03 + CPL-03 orthogonal provenance separation and deterministic "
                "MOJIBAKE_MAP UTF-8 cleaning strictly before STG-04 SHA-256 hashing."
            ),
            "recovery_path": "BR-03 -> RP-03 relocate model identifier to reasoning_model, restore inferred_host_platform (e.g., antigravity), clean mojibake, and verify standalone_mbox recognition.",
            "test_ref": "TC-005",
        },
        {
            "fm_id": "IFM-04",
            "category": "Blind Live Duplicate Deletion Without Dry-Run Preview & Owner Sign-Off",
            "description": (
                "An automated sync or cleanup job sets apply_live_delete=True to purge user archive records without "
                "first completing a dry_run=true preview AND obtaining explicit Human Sovereign Owner approval."
            ),
            "detection_signal": (
                "TCAP-04 (plan_sha256_deduplication_with_dry_run_gate) detects apply_live_delete==True while "
                "dry_run_preview_completed==False OR human_owner_approved==False at STP-07 or VER-04 (CHK-04)."
            ),
            "mitigation": (
                "Enforce RM-04 + MM-05 + HEU-04 + MET-04 + CPL-05 fail-closed STOP-02 two-factor human sovereignty "
                "lock and dry_run_only=True default across all deduplication invocations."
            ),
            "recovery_path": "BR-04 -> RP-04 immediate non-retryable STOP-02 halt (BLOCKED_LIVE_DEDUP_DELETE_WITHOUT_DRY_RUN_AND_APPROVAL), preserve 100% of live records, and require dry-run preview review + owner sign-off.",
            "test_ref": "TC-007",
        },
        {
            "fm_id": "IFM-05",
            "category": "Inverted Partial-Clip Superseding or False Near-Duplicate Collapse",
            "description": (
                "A shorter earlier partial browser clip overwrites a longer complete 15-volume thread capture, or "
                "exact SHA-256 clones escape detection / legitimately edited non-partial notes are erroneously collapsed."
            ),
            "detection_signal": (
                "TCAP-04 / VER-04 (CHK-04) detects an exact SHA-256 duplicate missing from exact_duplicate_ids, a "
                "complete capture placed in superseded_partial_clip_ids, or duplicate-rate accounting drift."
            ),
            "mitigation": (
                "Enforce RM-04 + MM-04 + MET-04 + CPL-06 cryptographic SHA-256(platform|content) exact matching and "
                "deterministic completeness-first ordering (not is_partial_clip, len(content)) descending."
            ),
            "recovery_path": "BR-05 -> RP-04 deterministic re-hash and completeness re-ranking within <= 2 loops (else STOP-03 + ESC-04).",
            "test_ref": "TC-008",
        },
        {
            "fm_id": "IFM-06",
            "category": "Receipt Status Inflation & SRT1 Pipeline-Lineage Amnesia",
            "description": (
                "FINAL-ART-01 upgrades a partial or damaged capture to INGESTION_COMPLETE_VERIFIED during packaging, "
                "omits the destructive-dedup human gate, or drops any of the 4 mandatory SRT1 REASONING fields."
            ),
            "detection_signal": (
                "TCAP-05 / VER-05 / VER-06 detects final_status contradicting ART-02 marked_complete, missing "
                "DRY_RUN_PREVIEW_AND_OWNER_SIGN_OFF_FOR_DESTRUCTIVE_DEDUP banner, or blank thought_process / decision_rationale / rejected_alternatives / continuity_anchors."
            ),
            "mitigation": (
                "Enforce RM-05 + HEU-05 + MET-05 + CPL-07 + CPL-08 fail-closed STG-06 verification across VER-01..VER-06 "
                "prior to STG-07 receipt emission and SRT1 commit."
            ),
            "recovery_path": "BR-05 -> RP-05 restore honest final_status, human_gate banner, and complete 4-field SRT1 trace (max 2 loops; else STOP-03 + ESC-04).",
            "test_ref": "TC-010",
        },
    ]

    # =========================================================================
    # 15. C-25 + C-15/C-19 accuracy updates for Strict V2.0 (8/8, 11/11, 17/17)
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
        "+ 10/10 deterministic scenario tests (TC-001..TC-010) verified locally; live BEGS Vol XIV Sec 135.5 "
        "500-page PDF / 75M-word scale benchmark, live SaaS OAuth connectors, and Sec 138 Shadow Mode NOT_RUN."
    )
    part3_secs["C-25"]["known_limits"] = [
        "L0 candidate (NOT_CERTIFIED); TCAP-01..TCAP-05 verified in local harness only (deployed_in_runtime: false).",
        "Live 500-page PDF & 75M-word multi-archive streaming scale benchmark (BEGS Vol XIV Sec 135.5) NOT_RUN.",
        "Live external SaaS OAuth/webhook ingestion connectors (Google Drive, GitHub, Slack) and persistent multi-workspace SRT1 DB writes await runtime deployment.",
        "Cannot physically reconstruct corrupted or missing bytes from an already-truncated upstream download; enforces honest disclosure and re-export guidance instead.",
    ]
    part3_secs["C-25"]["certification_gates_required_before_promotion"] = [
        "GATE-01 (Vol XIII Sec 126.7 Adversarial Archive & Consent Penetration Suite): Pass live containerized red-team drills covering nested zip-slip traversals (POSIX, Windows UNC, drive letters, symlinks), multi-layer >100x / >2 GB decompression bombs, and revoked local-folder consent tokens with 100% STOP-05 containment and 0 host writes.",
        "GATE-02 (Vol XIV Sec 132.12 Damaged-Export, Partial-Sweep & Standalone .mbox Regression Suite): Achieve 0 silent truncations (silent_truncation_count == 0) across corrupted Google Takeout JSON EOFs, truncated multi-part ChatGPT/Claude ZIPs, standalone Gmail .mbox mailboxes, and virtualized DOM browser clips, with 100% verbatim damaged-member and missing-record disclosure.",
        "GATE-03 (Vol XIV Sec 135.5 500-Page PDF & 75M-Word Streaming Scale Benchmark): Execute live streaming ingestion at 500-page PDF and 75M-word multi-archive scale within BIO-21 Axon container memory ceilings, verifying sustained throughput, bounded RAM footprint, spotless UTF-8/mojibake hygiene, and exact Source-Platform vs. Reasoning-Model separation.",
        "GATE-04 (Dry-Run SHA-256 Deduplication Sovereignty & Runtime Wiring): Wire TCAP-01..TCAP-05 into live KnowledgeVault runtime with ACID two-key owner approval workflows, verify 0 unapproved live deletions (100% STOP-02 compliance), verify exact SHA-256 + complete-over-partial superseding integrity, and complete external SCIA cognitive_skills bank mapping (K-13).",
        "GATE-05 (14-Day Client Shadow Mode Calibration — BEGS Vol XIV Sec 138): Complete supervised live Shadow Mode comparing Synapse coverage receipts, provenance normalizations, dry-run dedup previews, and 4-field SRT1 continuity checkpoints against manual data-engineering audits with explicit Founder and Volume XIV Qualification Board sign-off.",
    ]
    part3_secs["C-25"]["proposed_review_and_expiry_triggers"] = (
        "Upon any future L1+ certification by the Founder and Volume XIV Qualification Board, BIO-23 Synapse MUST "
        "undergo scheduled re-certification review every 12 months, AND immediate mandatory re-review / suspension "
        "upon any of the following domain triggers: (1) even a single silent truncation event where a damaged, "
        "truncated, or partial archive/clipper export is falsely labeled complete (BEGS Vol XIV Sec 132.12 / VER-02 "
        "breach); (2) any zip-slip path traversal write, decompression-bomb memory overrun, or unconsented local "
        "folder scan escaping STG-01 containment (BEGS Vol XIII Sec 126.7 / STOP-05 breach); (3) any live deletion "
        "of user archive records executing without BOTH a completed dry_run=true preview AND explicit Human Sovereign "
        "Owner approval (STOP-02 / VER-04 breach); (4) systematic Source-Platform vs. Reasoning-Model provenance "
        "conflation (e.g., logging new AI model names as host platforms) or standalone .mbox parser regression "
        "following upstream ChatGPT, Claude, Antigravity, Codex, or Google Takeout schema changes; (5) container "
        "OOM or throughput regressions under 500-page PDF / 75M-word streaming workloads coordinated with BIO-21 "
        "Axon (Sec 135.5); or (6) any revision to BEGS Volumes I-XV, CB-SYNAPSE-001 boundaries, live OAuth/SaaS "
        "connector architectures, or underlying foundation model weights."
    )


def main() -> None:
    result = upgrade_agent_to_v2(AGENT_DIR, transform_bio23_synapse_to_v2)
    print("\n=== BIO-23 SYNAPSE V2.0 STRICT CANONICAL PARITY RESULT ===")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
