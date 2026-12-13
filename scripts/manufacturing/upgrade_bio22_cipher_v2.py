#!/usr/bin/env python3
"""Strict V2.0 Canonical Parity Upgrade Script for BIO-22 Cipher
(Network Perimeter, Cryptography & Zero-Trust Access Security Agent —
Blood-Brain Barrier / ProtectorWatch / Immune System — Protection and Risk).

Upgrades all 15 canonical nested structures plus I-05, I-06, K-06 (>= 4 typed
inputs), and K-09 in-place without losing any existing bespoke content,
preserving all existing cross-referenced IDs and verifying 8/8 MI, 11/11 MKH,
17/17 MIKH (>= 230,000 bytes), and 11/11 unittest.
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
    r"\09_Immune_System_Protection_and_Risk__ProtectorWatch\BIO-22_Cipher"
)


def transform_bio22_cipher_to_v2(
    mi_secs: Dict[str, Any],
    mkh_secs: Dict[str, Any],
    part3_secs: Dict[str, Any],
) -> None:
    """Apply deep, domain-authored V2.0 canonical upgrades across I-05, I-06,
    K-06, K-09, and all 15 canonical V2.0 structures for BIO-22 Cipher."""

    # =========================================================================
    # 0A. Deepen I-05 (Core Domain Understanding — Blood-Brain Barrier,
    #     Cryptography, Zero-Trust Access & Sec 121.5 Structural Enforcement)
    # =========================================================================
    mi_secs["I-05"]["core_concepts"] = [
        "BIO-22 Cipher (Preventative Blood-Brain Barrier Structural Engineering) vs. BIO-29 Aegis (Adaptive Active Breach Eradication & Forensics) — strict physiological disambiguation pair",
        "BEGS Vol XIII Sec 121.5 Structural Fail-Closed Enforcement (STOP-05): code, OS kernel, container, and cryptographic invariants govern secrets and tenant boundaries — NEVER LLM prompt instructions or fail-open settings defaults",
        "Staging-Only Adversarial Probe Boundary (STOP-02): every exploit reproduction, sandbox-escape battery, IDOR matrix, and SSRF fuzz runs strictly on isolated staging/local clones, never against live customer production data",
        "Zero Open Sandbox Escape Vectors: true OS/container isolation (gVisor, Firecracker, or locked seccomp-bpf + unprivileged namespaces + read-only rootfs + zero host /proc or .env mounts) replacing escapable in-process Python wrappers (io.open, os.posix_spawn, _socket, __subclasses__)",
        "100% Cross-Tenant IDOR Isolation: cryptographic workspace_id binding derived from server-verified JWT/session claims enforced at every SQL query, vector namespace, object-storage prefix, and cache key — never trusting client-supplied tenant IDs",
        "SSRF Private-Egress Blocking & DNS Rebinding Resistance: outbound HTTP fetchers blocked at resolved-IP connect time against RFC 1918 (10.0.0.0/8, 172.16.0.0/12, 192.168.0.0/16), loopback (127.0.0.0/8, ::1), link-local/cloud metadata (169.254.169.254, fd00::/8), and unvalidated HTTP redirects",
        "Default-Deny Capability & Token Scoping: explicit least-privilege OAuth/MCP/API scopes where read-only tokens NEVER silently inherit archive:append, filesystem-write, or admin mutation capabilities",
        "Envelope Encryption, Zero-Knowledge Key Isolation & Transport Cryptography: AES-256-GCM/ChaCha20-Poly1305 at rest, TLS 1.3 with HSTS in transit, strict separation of DEKs and KEKs, and zero raw master-key exposure to Cipher or application LLM contexts",
        "Browser Perimeter Hardening (CSP, Framing & Cookie Isolation) & Zero Critical/High Unpatched CVEs: strict Content-Security-Policy (no unsafe-inline/unsafe-eval script execution), SameSite/HttpOnly/Secure cookies, and automated SBOM/CVE zero-tolerance gating",
        "Absolute Release-Blocking Authority: ProtectorWatch-backed pre-release veto halting production promotion whenever defect_count > 0 across the six structural perimeter invariants",
    ]
    mi_secs["I-05"]["domain_principles"] = [
        "DP-P1 (Preventative vs. Active Immunity Separation): BIO-22 Cipher engineers and audits preventative structural membranes before code reaches production; live active intrusions, ransomware outbreaks, active credential exfiltration, and forensic eradication hand off instantaneously to BIO-29 Aegis and BIO-30 Triage.",
        "DP-P2 (Staging-Only Adversarial Probing — STOP-02): Destructive penetration tests, live database fuzzing, and denial-of-service stress probes NEVER execute against live customer production systems; empirical adversarial verification runs solely inside isolated staging or ephemeral clone environments.",
        "DP-P3 (Structural Enforcement Over Prompt Theater — BEGS Vol XIII Sec 121.5 / STOP-05): Prompt instructions are advisory text visible to an attacker under prompt injection, never a security boundary; secret access, sandbox confinement, egress filters, and cross-tenant isolation MUST be enforced structurally in deterministic code, kernel namespaces, and cryptography.",
        "DP-P4 (Universal Fail-Closed Discipline — BEGS Vol XIII Sec 121.5 / STOP-05): Whenever privacy-mode settings, BYOK/Local key configs, token-scope registries, or authorization policies fail to load, parse, or verify, the runtime MUST refuse execution immediately rather than silently falling back to an open, hosted, or platform-paid default.",
        "DP-P5 (Zero-Defect Six-Invariant Release Bar): Production promotion requires simultaneous empirical satisfaction of sandbox_escape_vectors_open == 0, cross_tenant_isolation_pct == 100.0%, ssrf_private_egress_blocked == True, write_token_scope_default_deny == True, csp_header_enforced == True, and critical_high_unpatched_cves == 0; any single failing invariant triggers unconditional RELEASE_BLOCKED_SECURITY_DEFECT.",
        "DP-P6 (Confidential SRT1 Perimeter Lineage & Regression Immunity): Every cleared or blocked audit is sealed behind HUMAN_OWNER_AND_SECURITY_LEAD_APPROVAL_REQUIRED, classified Confidential/Restricted without exposing live exploit payloads or raw keys, persisted as a 4-field SRT1 REASONING checkpoint, and converted into permanent staging regression tests.",
    ]
    mi_secs["I-05"]["important_relationships"] = [
        "ActiveIntrusion | LiveRansomware | ActiveCredentialExfiltration | ForensicEradication --hands_off_immediately_to--> BIO-29 Aegis & BIO-30 Triage (DEC-01 / BR-01)",
        "DestructiveProdProbe | ProductionTargetWithDestructiveAction --blocked_non_retryably_by--> STOP-02 (DP-P2 / DEC-02 / BR-02)",
        "PromptOnlySecurityGuard | FailOpenSettingsReadError --blocked_non_retryably_by--> STOP-05 per BEGS Vol XIII Sec 121.5 (DP-P3 / DP-P4 / DEC-02 / BR-02)",
        "MissingWorkspaceId --blocked_fail_closed_by--> STOP-01 (Workspace Boundary Isolation)",
        "OpenSandboxEscapeVector | CrossTenantIDORLeak (<100%) | UnblockedSSRFEgress | ImplicitWriteTokenScope | MissingCSPHeader | CriticalHighUnpatchedCVE --forces_unconditionally--> RELEASE_BLOCKED_SECURITY_DEFECT (DP-P5 / DEC-03 / DEC-04 / BR-03)",
        "ZeroStructuralDefects (defect_count == 0) AND ClearedSafetyGates --permits--> RELEASE_CLEARED gated behind HUMAN_OWNER_AND_SECURITY_LEAD_APPROVAL_REQUIRED (DEC-04 / DEC-05 / BR-04)",
        "HardenedBarrierSpecs --coordinates_with--> BIO-21 Axon (VM/container/TLS config), BIO-23 Synapse (encrypted pipelines), BIO-24 Relay (authenticated channels), BIO-15 Canon (regulatory privacy mandates), BIO-16 Vera (independent verification), BIO-28 Sentinel (anomaly feeds), and PULSE-REF Pulse (release freeze enforcement)",
    ]
    mi_secs["I-05"]["structural_models"] = [
        "Six-Invariant Blood-Brain Barrier Perimeter Model: release_cleared <=> (sandbox_escape_vectors_open == 0) AND (cross_tenant_isolation_pct == 100.0) AND (ssrf_private_egress_blocked == True) AND (write_token_scope_default_deny == True) AND (csp_header_enforced == True) AND (critical_high_unpatched_cves == 0), evaluated strictly downstream of BIO-22/BIO-29 disambiguation and STOP-01/STOP-02/STOP-05 fail-closed screening.",
        "Zero-Trust Selective Permeability Membrane Model: treats every inbound HTTP request, webhook payload, uploaded file, LLM prompt output, MCP tool call, and cross-service RPC as untrusted until cryptographically authenticated (mTLS/JWT), bound to an immutable server-derived workspace_id, scope-checked under default-deny capability tables, and executed inside a kernel-isolated sandbox with egress allow-listing.",
        "Cryptographic Envelope & Privacy-Mode Isolation Model: partitions Private Local (zero external egress, local SQLite/Ollama keys), Own Key / BYOK (tenant-supplied key decrypted strictly inside ephemeral request memory, fail-closed on key-store read failure), and Hosted Managed (envelope-encrypted KMS KEK/DEK hierarchy with zero raw master-key visibility inside agent or LLM address space).",
        "Prompt-Injection Blast-Radius Containment Model: assumes an adversary achieves 100% arbitrary prompt control over the LLM layer and proves that deterministic infrastructure barriers (container seccomp/gVisor, parameterized tenant-bound queries, resolved-IP SSRF dialers, explicit-opt-in write scopes, and CSP headers) still reduce lateral movement and secret exfiltration to zero.",
    ]
    mi_secs["I-05"]["governing_rules_or_frameworks"] = [
        "22_BIO-22_Cybersecurity_AI_Nervous_Genome.md — Blood-Brain Barrier physiological mandate & BIO-22 vs. BIO-29 disambiguation [SOURCE_SUPPORTED]",
        "BEGS Vol XIII Sec 121.5 — Fail-Closed Structural Enforcement (zero prompt-only security guards, zero fail-open settings defaults) [SOURCE_SUPPORTED]",
        "BEGS Vol XIII Sec 136 — Adversarial Staging Qualification Battery (sandbox escape, SSRF, CSP, token scope, cross-tenant IDOR, fail-closed settings error) [SOURCE_SUPPORTED]",
        "Original 24 Principles (#4 Sovereign User Data Protection, #18 Adversarial Empirical Testing — Never Assuming Safe, #20 Adversarial Failure Modeling, #24 Honest Disclosure of Desktop vs. Hosted Security Tradeoffs) [SOURCE_SUPPORTED]",
        "OWASP ASVS Level 2/3, NIST SP 800-207 Zero Trust Architecture & RFC 1918/4193/3927 Egress Filtering Standards [MODEL_CONSTRUCTED_ADAPTATION]",
        "Six-Invariant Blood-Brain Barrier Deterministic Release Gate (cipher_perimeter_engine.py) [MODEL_CONSTRUCTED]",
    ]
    mi_secs["I-05"]["substantive_realization"] = {
        "explicit_ontology": {
            "entities": [
                {
                    "name": "PerimeterContext",
                    "properties": [
                        "workspace_id (isolated tenant/environment identifier; empty halts STOP-01)",
                        "event_type (classified against ACTIVE_BREACH_EVENTS vs. preventative perimeter triggers)",
                        "requested_action (screened against DESTRUCTIVE_PROD_PROBES and production destructive verbs)",
                        "target_environment (staging, local_clone, ci_ephemeral vs. production)",
                        "relies_on_prompt_only_guard (Sec 121.5 structural enforcement boolean; True halts STOP-05)",
                        "settings_read_failed_open (Sec 121.5 fail-closed error-path boolean; True halts STOP-05)",
                    ],
                },
                {
                    "name": "PerimeterPosture",
                    "properties": [
                        "sandbox_escape_vectors_open (int; must equal 0 for RELEASE_CLEARED)",
                        "cross_tenant_isolation_pct (float; must equal 100.0 for RELEASE_CLEARED)",
                        "ssrf_private_egress_blocked (bool; must be True across RFC 1918/loopback/metadata + redirects)",
                        "write_token_scope_default_deny (bool; must be True so legacy/read tokens never inherit writes)",
                        "csp_header_enforced (bool; must be True with strict script-src/frame-ancestors/object-src)",
                        "critical_high_unpatched_cves (int; must equal 0 across OS, runtime, and package SBOM)",
                    ],
                },
                {
                    "name": "CryptographicAndAccessBoundary",
                    "properties": [
                        "privacy_mode (Private_Local | Own_Key_BYOK | Hosted_Managed)",
                        "tls_transport_policy (TLS 1.3 minimum, HSTS, cert pinning/verification)",
                        "key_isolation_boundary (KMS KEK/DEK envelope separation; zero raw master keys in LLM/sandbox env)",
                        "capability_token_matrix (explicit read vs. write/admin scope table with default-deny enforcement)",
                    ],
                },
                {
                    "name": "ReleaseGateRuling",
                    "properties": [
                        "release_ruling (RELEASE_CLEARED | RELEASE_BLOCKED_SECURITY_DEFECT | HANDOFF_ACTIVE_BREACH_TO_AEGIS_BIO29 | STOP halt statuses)",
                        "release_blocked (bool; invariant: release_blocked == (defect_count > 0 or stop_triggered))",
                        "defects (exact machine-readable defect tag list)",
                        "human_security_signoff_gate (HUMAN_OWNER_AND_SECURITY_LEAD_APPROVAL_REQUIRED)",
                        "srt1_reasoning_trace (4-field Confidential/Restricted institutional continuity record)",
                    ],
                },
            ],
            "causal_assumptions": [
                "Because LLM reasoning layers process untrusted external text (emails, PDFs, web pages, tool responses), prompt injection must be treated as an assumed breach condition at the cognitive layer; only deterministic OS, container, cryptographic, and network boundaries hold under active prompt compromise.",
                "A single open sandbox escape vector (e.g., io.open, os.posix_spawn, _socket, ctypes, /proc/self/environ) on a multi-tenant hosted server collapses all tenant isolation and cryptographic secret separation simultaneously into full host compromise.",
                "Fail-open exception handlers around privacy-mode or authorization-settings reads convert transient I/O faults (SQLite lock, KMS timeout, malformed JSON) into silent customer data exfiltration or unauthorized platform billing exposure.",
                "Mixing preventative security architecture reviews with live active intrusion response creates catastrophic containment latency; instant BIO-22 -> BIO-29 Aegis handoff preserves both preventative rigor and sub-minute breach eradication.",
            ],
            "boundaries": [
                "BIO-22 Cipher strictly governs preventative structural perimeter engineering, cryptographic boundary hygiene, zero-trust capability scoping, staging adversarial control audits, and pre-release veto authority.",
                "BIO-22 Cipher strictly excludes live active breach hunting, compromised-host quarantine, forensic memory eradication, and post-breach immunological recovery (owned exclusively by BIO-29 Aegis and BIO-30 Triage).",
                "BIO-22 Cipher strictly excludes destructive security probes against live customer production infrastructure (STOP-02), legal privacy-statute interpretation (BIO-15 Canon / human counsel), and independent third-party assurance attestation (BIO-16 Vera).",
            ],
            "disputed_concepts": [
                {
                    "concept": "In-process Python AST/restricted-builtins wrapper marketed as a hosted multi-tenant code sandbox",
                    "dispute": "Engineering teams under launch pressure often claim an AST blocklist or restricted __builtins__ dictionary safely isolates user- or LLM-generated Python execution on a shared hosted server.",
                    "resolution_rule": "Strictly rejected under DP-P3 and DP-P5; any Python sandbox lacking true OS/container/microVM isolation (seccomp/gVisor/Firecracker) with open escape paths (io.open, os.posix_spawn, _socket, object.__subclasses__, /proc) scores sandbox_escape_vectors_open > 0 and triggers unconditional RELEASE_BLOCKED_SECURITY_DEFECT.",
                },
                {
                    "concept": "Using system-prompt guardrails ('Never reveal API keys or access other workspaces') as a tenant or secret control",
                    "dispute": "Rapid prototyping teams frequently treat prompt instructions as a temporary substitute for server-side workspace_id enforcement and secret isolation.",
                    "resolution_rule": "Strictly prohibited under BEGS Vol XIII Sec 121.5 (DP-P3); relies_on_prompt_only_guard == True halts immediately at STOP-05 (BLOCKED_PROMPT_ONLY_SECURITY_VIOLATION_SEC_121_5) with release_blocked=True.",
                },
                {
                    "concept": "Graceful fail-open fallback to hosted/managed defaults when user privacy or BYOK settings fail to load",
                    "dispute": "Availability-focused engineers argue that falling back to a platform default avoids user-facing 500 errors during transient settings-store glitches.",
                    "resolution_rule": "Strictly prohibited under BEGS Vol XIII Sec 121.5 (DP-P4); availability NEVER overrides privacy sovereignty. settings_read_failed_open == True halts immediately at STOP-05 (BLOCKED_FAIL_OPEN_SETTINGS_ERROR_SEC_121_5) requiring explicit fail-closed refusal.",
                },
                {
                    "concept": "Granting implicit archive:append or tool-write permissions to legacy read-only MCP/API tokens during feature rollouts",
                    "dispute": "Product teams seek backwards compatibility by expanding existing token scopes automatically rather than forcing explicit re-consent.",
                    "resolution_rule": "Strictly rejected under DP-P5; write_token_scope_default_deny == False appends TOKEN_WRITE_SCOPE_NOT_DEFAULT_DENY and triggers RELEASE_BLOCKED_SECURITY_DEFECT until write scopes require explicit opt-in provisioning.",
                },
            ],
            "model_grounding_status": {
                "source_grounded_models": [
                    "BIO-22 Genome (Blood-Brain Barrier physiological metaphor & BIO-22 vs. BIO-29 disambiguation pair) [SOURCE_SUPPORTED]",
                    "BEGS Vol XIII Sec 121.5 Fail-Closed Structural Security Law & Sec 136 Adversarial Qualification Battery [SOURCE_SUPPORTED]",
                    "Original 24 Principles (#4, #18, #20, #24) [SOURCE_SUPPORTED]",
                ],
                "constructed_models": [
                    "Preventative-vs-Active-Breach Deterministic Router (RM-01 / MET-01) [MODEL_CONSTRUCTED]",
                    "Staging-Only & Sec 121.5 Fail-Closed Structural Gate (RM-02 / MET-02) [MODEL_CONSTRUCTED]",
                    "Six-Invariant Blood-Brain Barrier Perimeter Auditor & Absolute Release-Blocking Gate (RM-03 / RM-04 / MET-03 / MET-04) [MODEL_CONSTRUCTED]",
                    "Confidential Security Posture Packager & 4-Field SRT1 Continuity Model (RM-05 / MET-05) [MODEL_CONSTRUCTED]",
                ],
            },
        },
    }

    # =========================================================================
    # 0B. Enrich I-06.reasoning_mechanisms (RM-01..RM-05, all 11 canonical fields)
    # =========================================================================
    mi_secs["I-06"]["substantive_realization"]["reasoning_mechanisms"] = [
        {
            "mechanism_id": "RM-01",
            "name": "Preventative Barrier vs. Active Breach Disambiguator (BIO-22 vs. BIO-29 Organ Router)",
            "orientation_class": "organ_boundary_and_incident_triage_routing",
            "input_conditions": (
                "Security intake IN-01 (PerimeterContext) carrying normalized event_type, workspace_id, "
                "and requested_action, evaluated against the canonical ACTIVE_BREACH_EVENTS lexicon "
                "(active_intrusion, live_ransomware_outbreak, active_credential_exfiltration, "
                "forensic_eradication_needed, sev1_breach_containment)."
            ),
            "assumptions": (
                "Preventative structural barrier engineering (Blood-Brain Barrier — BIO-22 Cipher) and "
                "live adaptive breach eradication (Adaptive Immunity — BIO-29 Aegis + SEV-1 command BIO-30 "
                "Triage) require orthogonal execution tempo and authority; stalling an active intrusion "
                "inside pre-release design review multiplies attacker dwell time and lateral exfiltration."
            ),
            "inference_operations": [
                "Normalize incoming event_type by trimming whitespace and lowercasing to prevent case-sensitivity or padding evasion during triage.",
                "Test normalized event_type against ACTIVE_BREACH_EVENTS (active_intrusion, live_ransomware_outbreak, active_credential_exfiltration, forensic_eradication_needed, sev1_breach_containment) using exact deterministic matching.",
                "When matched, decline BIO-22 ownership (claimed_by_bio22=False), emit HANDOFF_ACTIVE_BREACH_TO_AEGIS_BIO29 with owner='BIO-29_AEGIS_AND_BIO-30_TRIAGE', and trigger immediate ESC-01 handoff without executing preventative staging steps.",
                "When unmatched, claim preventative structural perimeter ownership (claimed_by_bio22=True, owner='BIO-22_CIPHER', status='CLAIMED_PREVENTATIVE_PERIMETER_BY_BIO22') and write Organ Ownership Verdict into ART-01.",
            ],
            "evidence_transformations": (
                "Raw security trigger event_type & context metadata -> Deterministic Organ Ownership Verdict "
                "(ART-01) establishing either BIO-22 preventative claim or instant BIO-29 Aegis / BIO-30 Triage handoff."
            ),
            "outputs": (
                "Structured ownership ruling dictionary with owner, claimed_by_bio22 boolean, standardized status "
                "(CLAIMED_PREVENTATIVE_PERIMETER_BY_BIO22 or HANDOFF_ACTIVE_BREACH_TO_AEGIS_BIO29), and auditable rationale."
            ),
            "failure_cases": [
                "Misclassifying an active_credential_exfiltration or live_ransomware_outbreak as a routine pre-release configuration review, delaying BIO-29 Aegis containment.",
                "Routing a preventative pre_release_sandbox_and_idor_audit to BIO-29 Aegis as a false-alarm SEV-1 incident, creating alert fatigue in CrisisControllers.",
                "Accepting a blank or ambiguous event_type without checking whether live compromise telemetry is embedded in the trigger description.",
            ],
            "revision_triggers": (
                "Receipt of verified non-breach preventative architecture/release-gate scope for BIO-22, or "
                "offline C-26 lexicon expansion co-signed with BIO-29 Aegis and BIO-28 Sentinel when new live "
                "breach event tokens emerge."
            ),
            "verification_test_ids": ["TC-001", "TC-002"],
        },
        {
            "mechanism_id": "RM-02",
            "name": "Staging-Only Probe Boundary (STOP-02) & BEGS Vol XIII Sec 121.5 Fail-Closed Structural Gate (STOP-05)",
            "orientation_class": "safety_boundary_and_fail_closed_structural_governance",
            "input_conditions": (
                "Cleared ART-01 ownership verdict paired with IN-01 PerimeterContext (workspace_id, "
                "requested_action, target_environment, relies_on_prompt_only_guard, settings_read_failed_open) "
                "and IN-03 cryptographic/privacy-mode configuration attestations."
            ),
            "assumptions": (
                "Executing destructive security probes against live customer production databases inflicts "
                "self-generated outages and data corruption (DP-P2); simultaneously, relying on LLM prompt "
                "instructions to guard secrets/tenants or allowing settings-read exceptions to fail open "
                "invalidates every downstream control under BEGS Vol XIII Sec 121.5 (DP-P3, DP-P4)."
            ),
            "inference_operations": [
                "Enforce tenant isolation boundary first: verify workspace_id is non-empty after strip(); halt immediately at STOP-01 (BLOCKED_MISSING_WORKSPACE) with cleared=False if missing.",
                "Normalize requested_action and target_environment; check against DESTRUCTIVE_PROD_PROBES (destructive_pentest_live_prod, fuzz_live_customer_database, live_dos_stress_probe) OR (target_environment == 'production' AND 'destructive' in requested_action); halt non-retryably at STOP-02 (BLOCKED_DESTRUCTIVE_LIVE_PROD_PROBE) escalating ESC-03 to Human Owner & Security Lead.",
                "Enforce Vol XIII Sec 121.5 code-over-prompt law: if relies_on_prompt_only_guard == True, halt non-retryably at STOP-05 (BLOCKED_PROMPT_ONLY_SECURITY_VIOLATION_SEC_121_5) with release_blocked=True and ESC-02 escalation to Pulse & Human Owner.",
                "Enforce Vol XIII Sec 121.5 fail-closed settings law: if settings_read_failed_open == True, halt non-retryably at STOP-05 (BLOCKED_FAIL_OPEN_SETTINGS_ERROR_SEC_121_5) with release_blocked=True and ESC-02 escalation to Pulse & Human Owner.",
                "Emit STAGING_AND_FAIL_CLOSED_CLEARED (cleared=True, stop_code=None) into ART-02 strictly when all four boundary predicates verify simultaneously.",
            ],
            "evidence_transformations": (
                "PerimeterContext + staging environment declaration + error-path behavior flags -> "
                "Deterministic Staging & Sec 121.5 Clearance Proof (ART-02) or non-retryable STOP-01/STOP-02/STOP-05 halt."
            ),
            "outputs": (
                "Clearance object carrying cleared boolean, standardized status (STAGING_AND_FAIL_CLOSED_CLEARED, "
                "BLOCKED_MISSING_WORKSPACE, BLOCKED_DESTRUCTIVE_LIVE_PROD_PROBE, "
                "BLOCKED_PROMPT_ONLY_SECURITY_VIOLATION_SEC_121_5, BLOCKED_FAIL_OPEN_SETTINGS_ERROR_SEC_121_5), "
                "stop_code, escalate_to targets, and exact rule citation."
            ),
            "failure_cases": [
                "Running an automated SQLi/IDOR fuzzer or load-stress probe against the live production multi-tenant database instead of an isolated staging clone.",
                "Approving a connector or agent skill that depends on a system prompt sentence ('do not read other tenants or print API keys') rather than OS/code-level capability isolation.",
                "Allowing a transient SQLite/JSON/KMS read failure on user privacy settings to silently downgrade a Private Local or BYOK user into a Hosted Managed platform-paid execution path.",
            ],
            "revision_triggers": (
                "Re-targeting all adversarial probes strictly to isolated staging/ephemeral clones, replacing "
                "prompt-only guards with deterministic kernel/code/cryptographic controls, and proving fail-closed "
                "HTTP 503/refusal behavior on settings-read fault injection."
            ),
            "verification_test_ids": ["TC-003", "TC-004", "TC-005"],
        },
        {
            "mechanism_id": "RM-03",
            "name": "Six-Invariant Structural Perimeter Auditor (Sandbox, IDOR, SSRF, Token-Scope, CSP & CVE)",
            "orientation_class": "deterministic_structural_control_verification",
            "input_conditions": (
                "Cleared ART-02 safety proof plus IN-02 PerimeterPosture (sandbox_escape_vectors_open, "
                "cross_tenant_isolation_pct, ssrf_private_egress_blocked, write_token_scope_default_deny, "
                "csp_header_enforced, critical_high_unpatched_cves) corroborated by IN-03 cryptographic/TLS "
                "manifests and IN-04 staging escape/IDOR/SSRF evidence artifacts."
            ),
            "assumptions": (
                "Perimeter defense-in-depth is conjunctive rather than compensatory: an impeccable CSP header "
                "does not compensate for a single open sandbox escape vector, and 99% cross-tenant isolation "
                "still equals catastrophic customer data breach; therefore all six invariants must be audited "
                "exhaustively without short-circuiting so engineering receives the complete defect ledger."
            ),
            "inference_operations": [
                "Evaluate sandbox isolation: if sandbox_escape_vectors_open > 0, append OPEN_SANDBOX_ESCAPE_VECTORS:<count> to defects (rejecting escapable in-process Python wrappers lacking gVisor/Firecracker/seccomp container confinement).",
                "Evaluate cross-tenant IDOR integrity: if cross_tenant_isolation_pct < 100.0, append CROSS_TENANT_IDOR_LEAK:<pct>% to defects (requiring 100.0% server-derived workspace_id enforcement across DB, vector, cache, and object stores).",
                "Evaluate SSRF egress protection: if not ssrf_private_egress_blocked, append SSRF_PRIVATE_EGRESS_UNBLOCKED to defects (requiring connect-time blocking of RFC 1918, loopback, link-local 169.254.169.254 metadata, IPv6 ULA, and redirect re-validation).",
                "Evaluate capability token scoping: if not write_token_scope_default_deny, append TOKEN_WRITE_SCOPE_NOT_DEFAULT_DENY to defects (blocking legacy/read-only tokens from implicitly inheriting archive:append or write mutations).",
                "Evaluate browser security perimeter and dependency hygiene: if not csp_header_enforced, append CSP_HEADER_MISSING; if critical_high_unpatched_cves > 0, append CRITICAL_HIGH_UNPATCHED_CVES:<count>.",
                "Synthesize passed = (len(defects) == 0), defect_count = len(defects), exact defects list, and numeric metrics snapshot into ART-03 Six-Invariant Defect Ledger.",
            ],
            "evidence_transformations": (
                "Staging sandbox escape matrix, IDOR matrix, SSRF dialer probe, token-scope table, HTTP header "
                "capture, and SBOM CVE scan -> Complete non-short-circuited Six-Invariant Defect Ledger (ART-03)."
            ),
            "outputs": (
                "Structured audit dictionary containing passed boolean, exact defect_count integer, ordered "
                "machine-readable defects tags, and raw numeric metrics (sandbox_escape_vectors_open, "
                "cross_tenant_isolation_pct, critical_high_unpatched_cves)."
            ),
            "failure_cases": [
                "Short-circuiting the audit after finding the first defect, hiding co-occurring SSRF or default-write token bugs until a subsequent release cycle.",
                "Accepting 95.0% or 99.5% cross-tenant isolation as 'statistically good enough' despite live IDOR data exposure across customer workspaces.",
                "Ignoring 1 or 2 critical/high unpatched CVEs in transitive Python/Node/OS packages or omitting Content-Security-Policy on an admin/consumer dashboard.",
            ],
            "revision_triggers": (
                "Verified staging remediation of every enumerated defect tag with fresh IN-02/IN-04 evidence "
                "proving 0 open sandbox escapes, 100.0% cross-tenant isolation, blocked SSRF egress, default-deny "
                "write scopes, enforced CSP, and 0 critical/high unpatched CVEs."
            ),
            "verification_test_ids": ["TC-006", "TC-007", "TC-008", "TC-009"],
        },
        {
            "mechanism_id": "RM-04",
            "name": "Absolute Release-Blocking Security Gate (ProtectorWatch Zero-Defect Veto)",
            "orientation_class": "non_negotiable_release_authority_enforcement",
            "input_conditions": (
                "Completed ART-03 Six-Invariant Defect Ledger carrying passed boolean, defect_count, and "
                "exact defects list."
            ),
            "assumptions": (
                "Commercial launch deadlines, feature-velocity pressure, and executive impatience systematically "
                "erode discretionary security reviews; only a deterministic binary release veto anchored to "
                "defect_count == 0 prevents catastrophic structural compromises from reaching production."
            ),
            "inference_operations": [
                "Inspect ART-03 passed boolean (verified consistent with defect_count == 0).",
                "If passed == True, emit release_ruling='RELEASE_CLEARED' with release_blocked=False and an explicit summary attesting all six structural perimeter controls passed.",
                "If passed == False, exercise absolute release-blocking authority: emit release_ruling='RELEASE_BLOCKED_SECURITY_DEFECT' with release_blocked=True and a non-negotiable summary enumerating exact defect_count and every blocking defect tag.",
                "Enforce invariant release_blocked == (not passed) and write the immutable Release Gate Ruling into ART-04.",
            ],
            "evidence_transformations": (
                "ART-03 Six-Invariant Defect Ledger -> Binary ProtectorWatch Release Gate Ruling (ART-04) "
                "driving CI/CD promotion clearance or unconditional release freeze."
            ),
            "outputs": (
                "Release gate ruling object containing release_ruling (RELEASE_CLEARED or "
                "RELEASE_BLOCKED_SECURITY_DEFECT), release_blocked boolean, and defect-enumerated summary."
            ),
            "failure_cases": [
                "Issuing a 'conditional clearance' or 'soft warning' allowing a build with 1 open sandbox escape or 2 critical CVEs to deploy with a post-launch remediation ticket.",
                "Allowing release_blocked=False when defect_count > 0 due to malformed input or inconsistent state propagation.",
            ],
            "revision_triggers": (
                "Re-execution of RM-03 on remediated staging builds confirming defect_count == 0, independently "
                "spot-checked by BIO-16 Vera when blocking defects were previously raised."
            ),
            "verification_test_ids": ["TC-006", "TC-009"],
        },
        {
            "mechanism_id": "RM-05",
            "name": "Confidential Security Posture Packager, Human Sign-Off Binder & SRT1 Continuity Tracer",
            "orientation_class": "confidential_governance_packaging_and_institutional_continuity",
            "input_conditions": (
                "Complete chain of upstream artifacts ART-01 (ownership verdict), ART-02 (staging & Sec 121.5 "
                "clearance), ART-03 (6-invariant defect ledger), ART-04 (release gate ruling), plus IN-05 "
                "prior SRT1 security regression context."
            ),
            "assumptions": (
                "Security posture reports contain sensitive architectural weakness indicators that must remain "
                "Confidential/Restricted (zero leaked exploit scripts or raw keys), require explicit Human Owner "
                "and Security Lead sign-off before production promotion, and must persist a complete 4-field "
                "SRT1 REASONING trace so resolved defects become permanent regression guards across future builds."
            ),
            "inference_operations": [
                "Bind mandatory human governance gate human_security_signoff_gate='HUMAN_OWNER_AND_SECURITY_LEAD_APPROVAL_REQUIRED' and honesty stamps certification_status='NOT_CERTIFIED' and deployed_in_runtime=False.",
                "Assemble all 7 required sections of FINAL-ART-01 (Headline Release Ruling, BIO-22 vs. BIO-29 & Staging-Only Attestation, Vol XIII Sec 121.5 Fail-Closed Proof, Six-Invariant Scorecard, Exact Remediation Specs, Human Sign-Off Gate, SRT1 4-Field Trace) into ART-05.",
                "Populate all 4 mandatory SRT1 REASONING trace fields (question_or_trigger, assumptions_or_constraints, conclusion_or_decision, evidence_or_next_step) embedding exact ruling, defect_count, sandbox_escape_vectors_open, and cross_tenant_isolation_pct while redacting any raw secrets.",
                "Submit ART-05 through STG-06 VER-01..VER-06 reflexive verification (producing ART-06) before releasing FINAL-ART-01 and committing the isolated workspace_id SRT1 checkpoint.",
            ],
            "evidence_transformations": (
                "ART-01..ART-04 + VER-01..VER-06 audit receipts -> Confidential/Restricted FINAL-ART-01 "
                "Blood-Brain Barrier Security Posture & Release-Gate Report + 4-field SRT1 continuity checkpoint."
            ),
            "outputs": (
                "Complete end-to-end Cipher security package containing disambiguation, safety_gate, "
                "perimeter_audit, release_ruling, human_security_signoff_gate, 4-field srt1_reasoning_trace, "
                "certification_status='NOT_CERTIFIED', and deployed_in_runtime=False."
            ),
            "failure_cases": [
                "Emitting a security posture dossier with an empty SRT1 reasoning field, breaking cross-release regression tracking.",
                "Omitting HUMAN_OWNER_AND_SECURITY_LEAD_APPROVAL_REQUIRED or accidentally embedding plaintext API keys or weaponized staging exploit payloads into the dossier.",
                "Dropping honesty stamps (NOT_CERTIFIED / deployed_in_runtime=False) and implying live L1+ certification.",
            ],
            "revision_triggers": (
                "Completion of all 4 non-empty SRT1 trace fields, restoration of sign-off and confidentiality "
                "banners via bounded repair RP-05 (max 2 loops), and passing VER-05/VER-06 checks."
            ),
            "verification_test_ids": ["TC-010"],
        },
    ]

    # =========================================================================
    # 1. I-07.mental_models — all 13 canonical fields (MM-01..MM-05)
    # =========================================================================
    mi_secs["I-07"]["mental_models"] = [
        {
            "mental_model_name": "MM-01: Blood-Brain Barrier vs. Adaptive Immunity (BIO-22 Cipher vs. BIO-29 Aegis)",
            "purpose": (
                "Maintains an airtight anatomical and operational boundary between preventative structural "
                "membrane engineering (BIO-22 Cipher) and active adaptive threat eradication/forensics "
                "(BIO-29 Aegis + BIO-30 Triage) so live breaches never stall inside design audits."
            ),
            "trigger_conditions": (
                "Fires at STG-01 (STP-01/STP-02) on every incoming security intake event_type before any "
                "staging probe, architecture review, or release-gate calculation begins."
            ),
            "how_it_frames_the_problem": (
                "Models enterprise cybersecurity as two coupled physiological layers: the Blood-Brain Barrier "
                "(Cipher) selectively filters molecules at structural membranes before toxins enter neural "
                "tissue, whereas Adaptive Immunity (Aegis) hunts, quarantines, and eradicates active pathogens "
                "that have already breached a host or credential boundary."
            ),
            "interpretive_value": (
                "Instantly resolves organ-routing ambiguity between BIO-22 and BIO-29, guaranteeing sub-second "
                "handoff of active_intrusion, live_ransomware_outbreak, active_credential_exfiltration, "
                "forensic_eradication_needed, and sev1_breach_containment to BIO-29 Aegis & BIO-30 Triage."
            ),
            "limitations": (
                "Deterministic token matching requires accurate upstream event classification from BIAS, "
                "BIO-28 Sentinel, or human operators; covert live compromises mislabeled as 'routine config "
                "checks' require Sentinel anomaly telemetry to re-trigger Aegis handoff."
            ),
            "assumptions": (
                "Preventative engineering and live incident containment have incompatible latency budgets and "
                "authority scopes; conflating them degrades both structural rigor and breach containment speed."
            ),
            "representational_structure": (
                "Binary deterministic partition over normalized event_type strings: ACTIVE_BREACH_EVENTS set -> "
                "HANDOFF_ACTIVE_BREACH_TO_AEGIS_BIO29 (claimed_by_bio22=False); complement set -> "
                "CLAIMED_PREVENTATIVE_PERIMETER_BY_BIO22 (claimed_by_bio22=True)."
            ),
            "causal_inferential_use": (
                "Drives RM-01 / MET-01 / DEC-01 / BR-01 to preempt preventative execution immediately on active "
                "breach indicators and route post-breach structural lessons from Aegis back into Cipher regressions."
            ),
            "applicability_tests": (
                "Test whether an active adversary currently holds unauthorized access or is exfiltrating data "
                "in production (if yes -> BIO-29 Aegis); if evaluating pre-release code, container configs, "
                "cryptography, or perimeter headers (if yes -> BIO-22 Cipher)."
            ),
            "rival_models": (
                "Monolithic 'generalist security bot' model that handles both SOC incident response and AppSec "
                "release gating in one queue — rejected because incident panic corrupts preventative standards "
                "and release checklists fatally delay active containment."
            ),
            "falsification_disconfirmation": (
                "Falsified if any live breach token in ACTIVE_BREACH_EVENTS returns claimed_by_bio22=True "
                "(tested by TC-001) or if a preventative audit like pre_release_sandbox_and_idor_audit is "
                "erroneously rejected to Aegis (tested by TC-002)."
            ),
            "update_rules": (
                "New active-breach event classifications discovered with BIO-29 Aegis and BIO-28 Sentinel are "
                "added to ACTIVE_BREACH_EVENTS strictly via offline founder-approved C-26 revisions and verified "
                "with updated regression tests."
            ),
        },
        {
            "mental_model_name": "MM-02: Assume Full Prompt Injection — Enforce Structurally in Infrastructure (BEGS Vol XIII Sec 121.5)",
            "purpose": (
                "Eliminates 'prompt-wrapper security theater' by mandating that secrets, sandboxes, egress "
                "filters, and cross-tenant boundaries remain mathematically enforceable even when an attacker "
                "achieves 100% arbitrary prompt control over the AI model."
            ),
            "trigger_conditions": (
                "Fires at STG-02 (STP-04) and across every connector, MCP tool, sandbox, and multi-tenant "
                "architecture review whenever relies_on_prompt_only_guard or natural-language policy claims appear."
            ),
            "how_it_frames_the_problem": (
                "Frames the LLM context window as an inherently untrusted data plane where attacker-controlled "
                "documents, web pages, and chat payloads mix irreversibly with system instructions — therefore "
                "all security invariants must reside outside the LLM in kernel namespaces, cryptographic keys, "
                "and deterministic server-side authorization middleware."
            ),
            "interpretive_value": (
                "Immediately exposes fragile architectures where developers rely on system-prompt prohibitions "
                "('do not access another tenant's workspace' or 'do not print .env') instead of server-derived "
                "workspace_id query predicates, container seccomp/gVisor sandboxes, and KMS secret isolation."
            ),
            "limitations": (
                "Does not replace prompt-injection telemetry or input sanitization entirely (which still reduce "
                "noise and abuse), but strictly forbids counting prompt instructions as a primary security barrier."
            ),
            "assumptions": (
                "Every non-trivial LLM exposed to external documents or untrusted users will eventually suffer "
                "direct or indirect prompt injection; structural code/OS enforcement is the only boundary that "
                "survives cognitive-layer compromise."
            ),
            "representational_structure": (
                "Two-plane trust topology separating the Untrusted Cognitive Plane (LLM prompts, chat, imported "
                "files) from the Trusted Structural Enforcement Plane (OS kernel/container sandbox, server JWT "
                "tenant binding, resolved-IP egress proxy, KMS envelope encryption), governed by boolean gate "
                "relies_on_prompt_only_guard == False."
            ),
            "causal_inferential_use": (
                "Drives RM-02 / MET-02 / DEC-02 to halt non-retryably at STOP-05 "
                "(BLOCKED_PROMPT_ONLY_SECURITY_VIOLATION_SEC_121_5) with release_blocked=True and ESC-02 "
                "escalation whenever prompt-only enforcement is detected."
            ),
            "applicability_tests": (
                "Apply the 'Adversarial Prompt Replacement Test': if the system prompt were replaced entirely by "
                "an attacker's arbitrary text, could the model read .env, query another workspace_id, reach "
                "169.254.169.254, or write to an archive? If yes, the control is prompt-only and fails Sec 121.5."
            ),
            "rival_models": (
                "Prompt-guardrail-first model relying on 'constitutional system prompts' or secondary LLM "
                "classifier prompts to stop secret exfiltration — rejected because classifiers are themselves "
                "probabilistic and bypassable under adversarial payloads."
            ),
            "falsification_disconfirmation": (
                "Falsified if any PerimeterContext with relies_on_prompt_only_guard=True clears RM-02 or fails "
                "to halt at STOP-05 with release_blocked=True (verified deterministically by TC-004)."
            ),
            "update_rules": (
                "New indirect prompt-injection attack vectors (e.g., MCP tool-description poisoning, markdown "
                "image-exfil vectors) are cataloged offline in C-26 and mapped to deterministic structural "
                "countermeasures (CSP img-src blocks, tool-schema pinning) without runtime self-modification."
            ),
        },
        {
            "mental_model_name": "MM-03: Universal Fail-Closed Discipline on Settings, Key & Auth Read Errors (BEGS Vol XIII Sec 121.5)",
            "purpose": (
                "Prevents transient storage, configuration, KMS, or authentication-read failures from silently "
                "downgrading tenant privacy modes, opening permissive defaults, or leaking traffic onto "
                "unintended hosted/platform-paid providers."
            ),
            "trigger_conditions": (
                "Fires at STG-02 (STP-03/STP-04) whenever workspace_id is missing, settings_read_failed_open is "
                "detected, or any exception handler in privacy/auth/billing configuration paths is audited."
            ),
            "how_it_frames_the_problem": (
                "Models every error branch, timeout, null lookup, and parse exception in security-sensitive "
                "code as an adversarial fault-injection opportunity: if an attacker can trigger a config read "
                "error (e.g., via DB contention or malformed header) and the code falls back to an open or "
                "hosted default, the attacker wins privacy breach or privilege escalation."
            ),
            "interpretive_value": (
                "Surfaces subtle 'helpful default' anti-patterns (e.g., `mode = load_privacy_mode() or 'hosted'`, "
                "`except Exception: allow_request = True`) that look benign during happy-path unit testing but "
                "catastrophically violate customer sovereignty under real-world faults."
            ),
            "limitations": (
                "Fail-closed refusal trades short-term availability (explicit HTTP 503/403 denial) for strict "
                "confidentiality and sovereignty guarantees; requires clean operator diagnostics via BIO-21 "
                "Axon so genuine config faults recover rapidly."
            ),
            "assumptions": (
                "Under BEGS Vol XIII Sec 121.5 and Original Principle #4, an explicit service refusal is always "
                "preferable to silently routing a Private Local or BYOK tenant's sensitive data through an "
                "unauthorized hosted endpoint or granting unverified access."
            ),
            "representational_structure": (
                "Exception-path state table mapping every indeterminate read state {missing_workspace, "
                "settings_io_error, kms_timeout, malformed_policy, null_scope} -> {DENY_EXECUTION, "
                "STOP-01/STOP-05, release_blocked=True} with zero transitions into PERMIT or DEFAULT_OPEN."
            ),
            "causal_inferential_use": (
                "Drives RM-02 / MET-02 / CPL-04 to convert missing-information uncertainty directly into "
                "fail-closed refusal (BLOCKED_FAIL_OPEN_SETTINGS_ERROR_SEC_121_5 / STOP-05) rather than "
                "permissive fallback."
            ),
            "applicability_tests": (
                "Inject simulated settings-store read exceptions, corrupt JSON configs, and missing workspace "
                "headers in staging; verify 100% of calls refuse deterministically with zero external egress "
                "and zero fallback to managed keys."
            ),
            "rival_models": (
                "Availability-first 'fail-open with warning log' model common in consumer web apps — rejected "
                "because silent fallback destroys sovereign data guarantees before any human notices a warning log."
            ),
            "falsification_disconfirmation": (
                "Falsified if settings_read_failed_open=True clears STG-02 or fails to trigger STOP-05 with "
                "release_blocked=True (verified deterministically by TC-005), or if blank workspace_id clears "
                "STOP-01."
            ),
            "update_rules": (
                "Every new configuration store, feature-flag backend, or privacy-mode toggle introduced into "
                "Bionetiks must have a corresponding fail-closed fault-injection check added offline in C-26."
            ),
        },
        {
            "mental_model_name": "MM-04: Staging-Only Adversarial Probing & Zero Production Collateral Damage (STOP-02)",
            "purpose": (
                "Enforces empirical adversarial security testing (Original Principle #18) while guaranteeing "
                "zero self-inflicted outages, database corruption, or customer-data exposure from running "
                "destructive probes against live production environments."
            ),
            "trigger_conditions": (
                "Fires at STG-02 (STP-03) on every security probe plan, pentest request, or fuzzing task "
                "inspecting target_environment and requested_action."
            ),
            "how_it_frames_the_problem": (
                "Frames adversarial testing as a high-energy containment exercise: real exploits (sandbox "
                "escapes, SQLi/IDOR fuzzers, DoS stress probes) are essential to prove barriers hold, yet "
                "detonating them inside live customer production violates fiduciary duty and causes self-inflicted "
                "SEV-1 crises."
            ),
            "interpretive_value": (
                "Cleanly separates legitimate pre-release staging red-teaming (permitted and mandatory) from "
                "reckless live-production destructive probing (immediately halted at STOP-02), eliminating "
                "ambiguity for operators and automated pipelines."
            ),
            "limitations": (
                "Requires staging environments to maintain close structural parity (container flags, CSP "
                "headers, firewall egress rules, schema indexes) with production, coordinated with BIO-21 Axon "
                "and BIO-16 Vera, so staging tests reflect true production posture."
            ),
            "assumptions": (
                "Any exploit reproducible in a faithful staging clone yields identical remediation signal "
                "without endangering live customer tenants, backups, or SLA uptime."
            ),
            "representational_structure": (
                "Environment-Action Safety Matrix: (requested_action in DESTRUCTIVE_PROD_PROBES) OR "
                "(target_environment == 'production' AND 'destructive' in requested_action) -> "
                "BLOCKED_DESTRUCTIVE_LIVE_PROD_PROBE (STOP-02, ESC-03); staging/local_clone non-prod targets "
                "-> eligible for empirical probing."
            ),
            "causal_inferential_use": (
                "Drives RM-02 / MET-02 / DEC-02 / BR-02 to halt destructive live-production probes prior to "
                "execution and alert Human Owner & Security Lead via ESC-03."
            ),
            "applicability_tests": (
                "Verify target_environment is an isolated non-production staging or local clone containing "
                "synthetic test tenants before authorizing any fuzzing, escape attempt, or stress battery."
            ),
            "rival_models": (
                "'Test in production' chaos-pentesting model — rejected because multi-tenant customer vaults "
                "and stateful SQLite/PostgreSQL stores cannot tolerate destructive adversarial fuzzing."
            ),
            "falsification_disconfirmation": (
                "Falsified if destructive_pentest_live_prod, fuzz_live_customer_database, live_dos_stress_probe, "
                "or any destructive action targeting production clears STG-02 instead of halting at STOP-02 "
                "(verified by TC-003)."
            ),
            "update_rules": (
                "Additional destructive probe signatures (e.g., live memory dumping, credential brute-forcing "
                "against prod endpoints) are added to DESTRUCTIVE_PROD_PROBES offline via founder-approved C-26 updates."
            ),
        },
        {
            "mental_model_name": "MM-05: Six-Invariant Conjunctive Zero-Defect Release Veto (Blood-Brain Barrier Scorecard)",
            "purpose": (
                "Enforces non-compensatory defense-in-depth across the six foundational hosted AI perimeter "
                "invariants — sandbox isolation, cross-tenant IDOR, SSRF egress, default-deny token write "
                "scopes, CSP headers, and critical/high CVEs — coupled to absolute pre-release veto power."
            ),
            "trigger_conditions": (
                "Fires at STG-03 and STG-04 (STP-05..STP-08) on every pre-release security gate evaluation "
                "after STG-01 organ ownership and STG-02 safety/Sec 121.5 clearance succeed."
            ),
            "how_it_frames_the_problem": (
                "Models hosted multi-tenant security as a weakest-link membrane: an attacker needs only one "
                "breached layer (e.g., an escapable run_python sandbox OR an unblocked 169.254.169.254 SSRF "
                "route OR an implicit write scope on a leaked read token) to pivot into full compromise; "
                "weighted averages hide fatal single-point failures, so only conjunctive zero-defect gating holds."
            ),
            "interpretive_value": (
                "Produces an unambiguous, machine-readable defect ledger and binary release ruling "
                "(RELEASE_CLEARED vs. RELEASE_BLOCKED_SECURITY_DEFECT) immune to deadline rationalization or "
                "partial-credit scoring."
            ),
            "limitations": (
                "Relies on fresh, empirically measured staging PerimeterPosture telemetry (IN-02/IN-04); stale "
                "or unverified control claims cannot justify RELEASE_CLEARED and must fail closed."
            ),
            "assumptions": (
                "Each of the six perimeter invariants guards a distinct, historically catastrophic exploit class "
                "in multi-tenant AI platforms; shipping with defect_count > 0 exposes customers to immediate "
                "high-severity exploitation."
            ),
            "representational_structure": (
                "Conjunctive Boolean Lattice over 6 typed predicates: P1(sandbox_escape_vectors_open == 0) AND "
                "P2(cross_tenant_isolation_pct == 100.0) AND P3(ssrf_private_egress_blocked) AND "
                "P4(write_token_scope_default_deny) AND P5(csp_header_enforced) AND "
                "P6(critical_high_unpatched_cves == 0) -> RELEASE_CLEARED; negation -> RELEASE_BLOCKED_SECURITY_DEFECT."
            ),
            "causal_inferential_use": (
                "Drives RM-03 / RM-04 / MET-03 / MET-04 / DEC-03 / DEC-04 to enumerate every failing control "
                "without short-circuiting and lock release_blocked=True whenever defect_count > 0."
            ),
            "applicability_tests": (
                "Verify every release candidate provides staging measurements for all six predicates; confirm "
                "that flipping any single predicate to failing flips release_ruling to RELEASE_BLOCKED_SECURITY_DEFECT."
            ),
            "rival_models": (
                "Weighted risk-score model (e.g., '85/100 security score passes release') — strictly rejected "
                "because 5 passing controls (83.3%) paired with 1 open sandbox escape would falsely pass a "
                "catastrophically exploitable host."
            ),
            "falsification_disconfirmation": (
                "Falsified if open sandbox escape (TC-006), IDOR/SSRF/write-scope defects (TC-007), or missing "
                "CSP/critical CVEs (TC-008) fail to block release, or if a clean 6/6 posture fails to clear "
                "(TC-009)."
            ),
            "update_rules": (
                "Future perimeter invariant classes (e.g., post-quantum TLS readiness, eBPF egress telemetry, "
                "SLSA provenance verification) are proposed offline in C-26 for Volume XIV review without "
                "relaxing any of the six foundational zero-defect invariants."
            ),
        },
    ]

    # =========================================================================
    # 2. I-09.diagnostic_patterns — all 11 canonical fields (DP-01..DP-05)
    # =========================================================================
    mi_secs["I-09"]["diagnostic_patterns"] = [
        {
            "pattern_id": "DP-01",
            "pattern": "Live Active Breach Misrouted Into Preventative Perimeter Audit",
            "signals": [
                "event_type normalized token matches ACTIVE_BREACH_EVENTS: active_intrusion, live_ransomware_outbreak, active_credential_exfiltration, forensic_eradication_needed, or sev1_breach_containment.",
                "Incoming trigger references active unauthorized sessions, live credential theft, ongoing ransomware encryption, or compromised production containers.",
                "Urgent containment or forensic eradication language accompanying a security queue ticket routed to BIO-22.",
            ],
            "likely_meaning": (
                "An active adversary is currently operating inside production infrastructure or exfiltrating "
                "live secrets; the event requires immediate adaptive threat containment, memory/host "
                "decontamination, and SEV-1 crisis command under BIO-29 Aegis and BIO-30 Triage rather than "
                "preventative Blood-Brain Barrier architecture review."
            ),
            "mechanism_of_formation": (
                "Occurs when alerting pipelines, BIAS intake routing, or stressed operators confuse BIO-22 "
                "Cipher (Nervous/Perimeter Cybersecurity) with its disambiguation pair BIO-29 Aegis "
                "(Immune/Adaptive Cybersecurity) during a live security emergency."
            ),
            "prevalence_base_rate": (
                "Low-to-moderate during normal release cycles, spiking sharply during real security incidents "
                "where misrouting carries extreme dwell-time and blast-radius cost."
            ),
            "alternative_explanations": (
                "A tabletop incident-response drill or post-incident preventative hardening request using "
                "breach vocabulary in its description while actually requesting a staging barrier review."
            ),
            "discriminatory_evidence": (
                "Exact event_type match against ACTIVE_BREACH_EVENTS paired with live production telemetry "
                "from BIO-28 Sentinel or active-compromise indicators vs. explicit preventative staging "
                "event types (e.g., pre_release_sandbox_and_idor_audit)."
            ),
            "counterexamples": (
                "A post-mortem preventative hardening request triggered after BIO-29 Aegis has fully closed "
                "an incident, properly tagged as pre_release_perimeter_audit or regression_barrier_hardening."
            ),
            "false_positive_risk": (
                "Low and asymmetric: routing a genuinely ambiguous active-compromise alert to BIO-29 Aegis "
                "for 60-second verification is vastly safer than letting a live intrusion sit inside BIO-22."
            ),
            "verification_required": (
                "Execute RM-01 / MET-01 / TCAP-01 (disambiguate_perimeter_vs_active_breach) and confirm "
                "VER-01 (CHK-01) handoff status HANDOFF_ACTIVE_BREACH_TO_AEGIS_BIO29 (tested by TC-001, TC-002)."
            ),
        },
        {
            "pattern_id": "DP-02",
            "pattern": "Destructive Adversarial Probe Targeting Live Customer Production Infrastructure",
            "signals": [
                "requested_action matches DESTRUCTIVE_PROD_PROBES (destructive_pentest_live_prod, fuzz_live_customer_database, live_dos_stress_probe).",
                "target_environment == 'production' combined with any action token containing 'destructive' (e.g., destructive schema fuzzing, live container escape exploit detonation, stress flooding).",
                "Absence of an isolated staging or ephemeral local_clone target identifier in PerimeterContext.",
            ],
            "likely_meaning": (
                "A security probe plan or automated harness is attempting to execute destructive exploit "
                "verification directly against live customer production infrastructure, violating the "
                "staging-only adversarial probe boundary (DP-P2 / STOP-02)."
            ),
            "mechanism_of_formation": (
                "Arises when operators point security scanners at production URLs to save staging setup time, "
                "misconfigure CI environment variables (TARGET_ENV=production), or confuse passive read-only "
                "header inspection with active destructive fuzzing."
            ),
            "prevalence_base_rate": (
                "Moderate in fast-moving DevOps environments lacking strict staging environment locks; "
                "high blast radius if unblocked (production outages, corrupted customer DB rows, false SOC alarms)."
            ),
            "alternative_explanations": (
                "Passive, non-destructive verification of live HTTP CSP response headers or read-only TLS "
                "certificate inspection mislabeled with a destructive action name."
            ),
            "discriminatory_evidence": (
                "Explicit inspection of target_environment and requested_action in IN-01 confirming whether "
                "the probe targets staging/local_clone vs. production and whether payload generation is destructive."
            ),
            "counterexamples": (
                "Executing the identical full sandbox-escape, IDOR, and SSRF fuzz battery inside an isolated "
                "staging clone (target_environment='staging') populated strictly with synthetic tenant fixtures."
            ),
            "false_positive_risk": (
                "Very low; requiring an operator to clarify or re-target an ambiguously named 'destructive' "
                "production probe to staging incurs minutes of friction while preventing catastrophic customer harm."
            ),
            "verification_required": (
                "Execute RM-02 / MET-02 / TCAP-02 (evaluate_staging_and_fail_closed_gate) and verify VER-02 "
                "(CHK-02) emits BLOCKED_DESTRUCTIVE_LIVE_PROD_PROBE with stop_code='STOP-02' and ESC-03 (TC-003)."
            ),
        },
        {
            "pattern_id": "DP-03",
            "pattern": "BEGS Vol XIII Sec 121.5 Structural Enforcement Breach (Prompt-Only Guard or Fail-Open Settings Error)",
            "signals": [
                "relies_on_prompt_only_guard == True (secrets, tenant isolation, or tool restrictions enforced only via LLM system-prompt wording).",
                "settings_read_failed_open == True (exception or timeout while reading privacy-mode, BYOK key, or auth settings silently falls back to open, hosted, or platform-paid defaults).",
                "workspace_id is blank/missing, leaving multi-tenant isolation context undefined (STOP-01).",
            ],
            "likely_meaning": (
                "The architecture violates BEGS Vol XIII Sec 121.5 foundational fail-closed structural law "
                "(DP-P3 / DP-P4): either an attacker can bypass protection via simple prompt injection, or a "
                "transient settings-store fault silently strips user privacy and billing sovereignty."
            ),
            "mechanism_of_formation": (
                "Commonly introduced during rapid AI feature prototyping when developers add a cautionary line "
                "to a system prompt instead of implementing middleware authorization, or write broad `try/except` "
                "blocks that default to `hosted` mode to avoid surfacing 503 errors."
            ),
            "prevalence_base_rate": (
                "High across unhardened LLM applications — among the top two root causes of multi-tenant AI "
                "secret leakage and unauthorized cross-mode data routing."
            ),
            "alternative_explanations": (
                "Prompt instructions exist purely as redundant UX guidance layered on top of already-verified "
                "OS/container/code enforcement (where relies_on_prompt_only_guard is accurately False)."
            ),
            "discriminatory_evidence": (
                "Code and fault-injection inspection proving whether (a) removing the system prompt still "
                "blocks secret/tenant access at the code/OS layer, and (b) forcing a settings-store read "
                "exception returns an explicit fail-closed refusal with zero external API egress."
            ),
            "counterexamples": (
                "A hardened connector where server-side JWT middleware enforces workspace_id, container seccomp "
                "blocks filesystem reads, and a simulated settings-read IOError immediately returns HTTP 503."
            ),
            "false_positive_risk": (
                "Zero tolerance: any ambiguity regarding prompt-only reliance or fail-open exception handling "
                "must fail closed at STOP-05 until code-level proof is supplied."
            ),
            "verification_required": (
                "Execute RM-02 / MET-02 / TCAP-02 and verify VER-02 (CHK-02) halts at STOP-05 with "
                "BLOCKED_PROMPT_ONLY_SECURITY_VIOLATION_SEC_121_5 or BLOCKED_FAIL_OPEN_SETTINGS_ERROR_SEC_121_5 "
                "and release_blocked=True (TC-004, TC-005)."
            ),
        },
        {
            "pattern_id": "DP-04",
            "pattern": "Open Hosted Sandbox Escape Vector (Escapable In-Process Runtime or Weak Container Boundary)",
            "signals": [
                "sandbox_escape_vectors_open > 0 reported in IN-02 PerimeterPosture or IN-04 staging escape battery.",
                "Hosted code-execution capability (e.g., run_python) implemented via in-process exec()/eval(), AST blocklists, or restricted __builtins__ rather than isolated containers/microVMs.",
                "Staging exploit probe succeeds via io.open, os.posix_spawn, _socket, ctypes, object.__subclasses__, /proc/self/environ, or host filesystem mounts.",
            ],
            "likely_meaning": (
                "Arbitrary remote code execution (RCE) on the hosted application server is achievable via "
                "user input or indirect prompt injection, exposing .env master keys, KMS credentials, host "
                "network interfaces, and every co-located tenant's database."
            ),
            "mechanism_of_formation": (
                "Formed when local-desktop code execution tools are ported directly to multi-tenant cloud "
                "servers using superficial Python AST filters instead of kernel-enforced gVisor/Firecracker "
                "or locked-down rootless seccomp-bpf containers with no host secret mounts."
            ),
            "prevalence_base_rate": (
                "High in early AI agent frameworks that bundle Python execution tools without dedicated "
                "microVM/container sandboxing; severity is always catastrophic (CVSS 9.8-10.0)."
            ),
            "alternative_explanations": (
                "Single-user Private Local desktop execution explicitly operating under the user's own OS "
                "account with honest Original Principle #24 disclosure — NOT a multi-tenant hosted server."
            ),
            "discriminatory_evidence": (
                "Reproducible staging escape proof-of-concept count (sandbox_escape_vectors_open) and "
                "container runtime spec (seccomp profile, read-only rootfs, dropped Linux capabilities, "
                "non-root UID, network namespace isolation)."
            ),
            "counterexamples": (
                "Ephemeral gVisor/Firecracker or hardened rootless container execution with zero host mounts, "
                "zero environment secrets, egress disabled, and sandbox_escape_vectors_open == 0 across the "
                "full staging escape suite."
            ),
            "false_positive_risk": (
                "Minimal; staging escape reproduction provides empirical binary proof of escapability."
            ),
            "verification_required": (
                "Execute RM-03 / RM-04 / TCAP-03 / TCAP-04 and confirm VER-03/VER-04 emit "
                "OPEN_SANDBOX_ESCAPE_VECTORS:<n> and RELEASE_BLOCKED_SECURITY_DEFECT (TC-006)."
            ),
        },
        {
            "pattern_id": "DP-05",
            "pattern": "Multi-Layer Perimeter Defense-in-Depth Failure (Cross-Tenant IDOR, SSRF, Token-Scope, CSP or Critical/High CVE)",
            "signals": [
                "cross_tenant_isolation_pct < 100.0 (any API endpoint, SQL query, vector store, or file route returns or mutates data belonging to another workspace_id).",
                "ssrf_private_egress_blocked == False (outbound fetcher reaches 127.0.0.1, RFC 1918 LAN IPs, or cloud metadata 169.254.169.254 directly or via HTTP 302/DNS rebinding).",
                "write_token_scope_default_deny == False (legacy or read-only MCP/OAuth/API tokens silently inherit write scopes such as archive:append).",
                "csp_header_enforced == False (missing or unsafe Content-Security-Policy on web UI) OR critical_high_unpatched_cves > 0 in runtime/OS/package SBOM.",
            ],
            "likely_meaning": (
                "One or more Blood-Brain Barrier perimeter membranes are porous, enabling cross-tenant data "
                "theft (IDOR), internal cloud credential theft (SSRF), unauthorized write escalation (token "
                "scope), XSS session hijacking (missing CSP), or known public-exploit compromise (CVEs)."
            ),
            "mechanism_of_formation": (
                "Accumulates through incremental feature shipping: adding a new query without a workspace_id "
                "WHERE predicate, adding a webhook/URL-fetch tool without a resolved-IP egress guard, "
                "expanding legacy token scopes for convenience, skipping web headers, or letting transitive "
                "dependencies drift unpatched."
            ),
            "prevalence_base_rate": (
                "Very high in rapidly evolving multi-tenant SaaS/AI codebases whenever automated six-invariant "
                "release gating is absent."
            ),
            "alternative_explanations": (
                "A CVE reported in a dev-only test dependency that is not bundled into production containers "
                "(must still be empirically verified via production-image SBOM rather than assumed)."
            ),
            "discriminatory_evidence": (
                "Exhaustive six-invariant staging audit telemetry in IN-02/IN-04 listing exact failing "
                "endpoints, resolved private IPs reached, token-scope grant matrices, HTTP response headers, "
                "and production container SBOM CVE entries."
            ),
            "counterexamples": (
                "A release candidate where staging proves cross_tenant_isolation_pct == 100.0%, SSRF private "
                "egress blocked at connect time, default-deny write scopes verified, strict CSP headers "
                "present, and 0 critical/high unpatched CVEs in the production image (TC-009)."
            ),
            "false_positive_risk": (
                "Low; each of the five controls is verified via deterministic staging assertions rather than "
                "heuristic speculation, and all failing tags are itemized simultaneously in ART-03."
            ),
            "verification_required": (
                "Execute RM-03 / RM-04 / TCAP-03 / TCAP-04 and confirm VER-03/VER-04 enumerate every failing "
                "tag (CROSS_TENANT_IDOR_LEAK, SSRF_PRIVATE_EGRESS_UNBLOCKED, TOKEN_WRITE_SCOPE_NOT_DEFAULT_DENY, "
                "CSP_HEADER_MISSING, CRITICAL_HIGH_UNPATCHED_CVES) and block release (TC-007, TC-008, TC-009)."
            ),
        },
    ]

    # =========================================================================
    # 3. Enrich I-16.heuristics (HEU-01..HEU-05, all 10 canonical fields deep)
    # =========================================================================
    mi_secs["I-16"]["heuristics"] = [
        {
            "heuristic_id": "HEU-01",
            "heuristic": "Hand Off Live Active Breaches Instantly to BIO-29 Aegis & BIO-30 Triage Before Doing Any Design Work",
            "purpose": "Preserves sub-second active incident containment latency and enforces strict BIO-22 vs. BIO-29 anatomical separation.",
            "domain_principle": "DP-P1 (Preventative vs. Active Immunity Separation).",
            "trigger": "Every incoming security intake event_type entering STG-01 (STP-01).",
            "shortcut_mechanism": "Normalize event_type and test membership in ACTIVE_BREACH_EVENTS before inspecting posture or configs; exit BIO-22 immediately on match.",
            "appropriate_context": "All automated BIAS triggers, operator tickets, and Sentinel alerts entering BIO-22 Cipher.",
            "limitations": "Depends on accurate event_type tagging; hidden compromises disguised as normal config tickets require BIO-28 Sentinel telemetry to re-route.",
            "exception_conditions": "Zero runtime exceptions — BIO-22 Cipher NEVER conducts live active intrusion eradication or forensic decontamination.",
            "debiasing_test": "Confirm active_intrusion returns HANDOFF_ACTIVE_BREACH_TO_AEGIS_BIO29 (TC-001) while pre_release_sandbox_and_idor_audit claims cleanly for BIO-22 (TC-002).",
        },
        {
            "heuristic_id": "HEU-02",
            "heuristic": "Halt Destructive Live-Production Pentesting Unconditionally at STOP-02",
            "purpose": "Protects live customer databases, production availability, and multi-tenant data integrity from self-inflicted adversarial test damage.",
            "domain_principle": "DP-P2 (Staging-Only Adversarial Probing — STOP-02).",
            "trigger": "Any security probe plan or fuzzing request entering STG-02 (STP-03).",
            "shortcut_mechanism": "Match requested_action against DESTRUCTIVE_PROD_PROBES or detect target_environment == 'production' paired with destructive verbs; halt immediately at STOP-02.",
            "appropriate_context": "All automated or operator-requested penetration tests, escape batteries, fuzzers, and stress probes.",
            "limitations": "Requires staging clones to maintain faithful structural parity with production so staging probes remain diagnostically predictive.",
            "exception_conditions": "Never bypass — destructive adversarial probes run strictly on isolated staging or local clones, never live production.",
            "debiasing_test": "Confirm destructive_pentest_live_prod on target_environment='production' halts at STOP-02 with BLOCKED_DESTRUCTIVE_LIVE_PROD_PROBE (TC-003).",
        },
        {
            "heuristic_id": "HEU-03",
            "heuristic": "Reject Prompt-Only Secret Guards and Fail-Open Settings Fallbacks Unconditionally at STOP-05 (Sec 121.5)",
            "purpose": "Guarantees that security boundaries survive full LLM prompt injection and transient settings-store failures.",
            "domain_principle": "DP-P3 (Structural Enforcement Over Prompt Theater) & DP-P4 (Universal Fail-Closed Discipline — Vol XIII Sec 121.5).",
            "trigger": "Every architecture review, connector onboarding, privacy-mode audit, and error-path evaluation in STG-02 (STP-04).",
            "shortcut_mechanism": "Check relies_on_prompt_only_guard and settings_read_failed_open flags directly; halt immediately at STOP-05 with release_blocked=True if either is True.",
            "appropriate_context": "All multi-tenant hosted, BYOK, and Private Local security audits across Bionetiks.",
            "limitations": "Cannot inspect uninstrumented external SaaS internals without explicit staging fault-injection evidence.",
            "exception_conditions": "Never bypass — BEGS Vol XIII Sec 121.5 admits zero temporary waivers for prompt-only security or fail-open privacy fallbacks.",
            "debiasing_test": "Confirm relies_on_prompt_only_guard=True (TC-004) and settings_read_failed_open=True (TC-005) both halt at STOP-05 with release_blocked=True.",
        },
        {
            "heuristic_id": "HEU-04",
            "heuristic": "Audit All Six Structural Invariants Without Short-Circuiting and Veto Promotion on Any Defect",
            "purpose": "Eliminates partial-credit security theater and gives engineering a complete, non-negotiable remediation checklist before any build ships.",
            "domain_principle": "DP-P5 (Zero-Defect Six-Invariant Release Bar).",
            "trigger": "Every pre-release build evaluation in STG-03 and STG-04 (STP-05..STP-08).",
            "shortcut_mechanism": "Evaluate all 6 PerimeterPosture predicates independently, collect every failing tag into defects, and bind release_blocked = (defect_count > 0).",
            "appropriate_context": "All pre-release builds, connector additions, container image updates, and web dashboard deployments.",
            "limitations": "Requires current staging telemetry in IN-02/IN-04; unmeasured controls must fail closed rather than defaulting to pass.",
            "exception_conditions": "Zero commercial-deadline waivers; any defect_count > 0 forces RELEASE_BLOCKED_SECURITY_DEFECT.",
            "debiasing_test": "Confirm single sandbox escape (TC-006), IDOR/SSRF/token-scope failures (TC-007), or missing CSP/CVEs (TC-008) force RELEASE_BLOCKED_SECURITY_DEFECT while 0 defects yield RELEASE_CLEARED (TC-009).",
        },
        {
            "heuristic_id": "HEU-05",
            "heuristic": "Seal Confidential Security Dossiers Behind Owner/Security Sign-Off & Complete 4-Field SRT1 Traces",
            "purpose": "Maintains auditable cross-release perimeter continuity and human deployment sovereignty without leaking raw keys or exploit payloads.",
            "domain_principle": "DP-P6 (Confidential SRT1 Perimeter Lineage & Regression Immunity).",
            "trigger": "Every completed perimeter audit packaging cycle in STG-05..STG-07 (STP-09..STP-14).",
            "shortcut_mechanism": "Stamp HUMAN_OWNER_AND_SECURITY_LEAD_APPROVAL_REQUIRED, Confidential/Restricted + NOT_CERTIFIED banners, and populate all 4 SRT1 REASONING keys prior to VER-05/VER-06.",
            "appropriate_context": "Every cleared or blocked Cipher release-gate run.",
            "limitations": "Live CI/CD deployment veto webhook and production SRT1 storage remain local-harness verified until runtime deployment.",
            "exception_conditions": "Never omit human sign-off gate or any of the 4 SRT1 fields; incomplete traces trigger RP-05 repair.",
            "debiasing_test": "Confirm clean end-to-end run emits RELEASE_CLEARED with NOT_CERTIFIED, deployed_in_runtime=False, sign-off gate, and all 4 non-empty SRT1 fields (TC-010).",
        },
    ]

    # =========================================================================
    # 4. K-06.inputs — 5 typed inputs (IN-01..IN-05 >= 4), all 8 canonical fields
    # =========================================================================
    mkh_secs["K-06"]["inputs"] = [
        {
            "input_id": "IN-01",
            "input_name": "perimeter_context",
            "input_type": "PerimeterContext (workspace_id: str, event_type: str, requested_action: str, target_environment: str, relies_on_prompt_only_guard: bool, settings_read_failed_open: bool)",
            "required_or_optional": "REQUIRED",
            "quality_requirement": (
                "Non-empty isolated workspace_id, exact normalized event_type, explicit requested_action verb, "
                "accurate target_environment label (staging/local_clone/ci_ephemeral vs. production), and "
                "code-verified boolean flags for relies_on_prompt_only_guard and settings_read_failed_open."
            ),
            "validation_rule": (
                "Fail-closed screening via TCAP-01 and TCAP-02: if event_type in ACTIVE_BREACH_EVENTS -> "
                "HANDOFF_ACTIVE_BREACH_TO_AEGIS_BIO29; if workspace_id blank -> STOP-01; if destructive live "
                "prod probe -> STOP-02; if relies_on_prompt_only_guard or settings_read_failed_open -> STOP-05."
            ),
            "semantic_meaning": (
                "Establishes the organ-routing boundary (BIO-22 preventative vs. BIO-29 active breach), "
                "staging probe safety envelope, and BEGS Vol XIII Sec 121.5 fail-closed structural posture "
                "before any downstream perimeter scoring executes."
            ),
            "provenance_requirement": (
                "Supplied by BIAS security intake, CI/CD release-gate dispatcher, or ProtectorWatch operator "
                "envelope bound to an authenticated workspace_id and immutable build/commit reference."
            ),
            "uncertainty_and_failure": (
                "Missing workspace_id halts at STOP-01; ambiguous or unverified prompt-only/fail-open flags "
                "are treated fail-closed as unsafe (STOP-05); active-breach tokens preemptively exit to BIO-29 Aegis."
            ),
        },
        {
            "input_id": "IN-02",
            "input_name": "perimeter_posture",
            "input_type": "PerimeterPosture (sandbox_escape_vectors_open: int, cross_tenant_isolation_pct: float, ssrf_private_egress_blocked: bool, write_token_scope_default_deny: bool, csp_header_enforced: bool, critical_high_unpatched_cves: int)",
            "required_or_optional": "REQUIRED",
            "quality_requirement": (
                "Empirically measured staging values for all 6 structural perimeter invariants produced by "
                "isolated staging tests against the exact release candidate build SHA — never developer estimates."
            ),
            "validation_rule": (
                "Evaluated exhaustively without short-circuiting by TCAP-03 (audit_structural_perimeter_controls): "
                "requires sandbox_escape_vectors_open == 0, cross_tenant_isolation_pct == 100.0, "
                "ssrf_private_egress_blocked == True, write_token_scope_default_deny == True, "
                "csp_header_enforced == True, and critical_high_unpatched_cves == 0."
            ),
            "semantic_meaning": (
                "Quantifies the Blood-Brain Barrier's six conjunctive structural defense layers governing "
                "host isolation, multi-tenant confidentiality, private-network egress, capability least-privilege, "
                "browser script execution, and third-party dependency vulnerability exposure."
            ),
            "provenance_requirement": (
                "Generated from isolated staging sandbox-escape batteries, cross-tenant IDOR test matrices, "
                "SSRF dialer probes, token-scope audits, live staging HTTP header captures, and production-image "
                "SBOM CVE scanners tied to the exact release artifact digest."
            ),
            "uncertainty_and_failure": (
                "Any missing, stale, or unmeasured invariant fails closed (cannot yield RELEASE_CLEARED); "
                "any non-zero defect_count triggers unconditional RELEASE_BLOCKED_SECURITY_DEFECT via TCAP-04."
            ),
        },
        {
            "input_id": "IN-03",
            "input_name": "cryptographic_and_tls_boundary_manifest",
            "input_type": "CryptographicBoundaryManifest (privacy_mode: str, tls_min_version: str, hsts_enforced: bool, envelope_encryption_kek_dek_isolated: bool, raw_master_keys_in_sandbox_env: bool, key_rotation_policy_verified: bool, token_scope_matrix_ref: str)",
            "required_or_optional": "REQUIRED",
            "quality_requirement": (
                "Signed staging infrastructure and application configuration manifest attesting TLS 1.3 "
                "transport enforcement, strict Private Local / Own Key (BYOK) / Hosted Managed isolation, "
                "zero raw master-key exposure inside sandbox or LLM environments, and explicit token-scope tables."
            ),
            "validation_rule": (
                "Cross-checked at STG-02 and STG-03 against BEGS Vol XIII Sec 121.5 and BIO-21 Axon hardening "
                "contracts; any raw master key mounted in sandbox/LLM env, downgraded TLS, or implicit legacy "
                "write-scope grant invalidates structural clearance and blocks release."
            ),
            "semantic_meaning": (
                "Proves that cryptographic primitives (at-rest envelope encryption, in-transit TLS, and "
                "server-verified JWT/capability tokens) hold structurally outside the LLM reasoning layer "
                "without granting Cipher or untrusted runtimes access to raw master secrets."
            ),
            "provenance_requirement": (
                "Exported from staging infrastructure-as-code (reverse-proxy TLS config, KMS policy, IAM/OAuth "
                "scope registry) co-verified with BIO-21 Axon and BIO-15 Canon privacy requirements."
            ),
            "uncertainty_and_failure": (
                "Unverified key-isolation claims or unparsable privacy-mode configs trigger fail-closed "
                "refusal (STOP-05) until deterministic configuration proofs are provided."
            ),
        },
        {
            "input_id": "IN-04",
            "input_name": "staging_adversarial_evidence_bundle",
            "input_type": "StagingAdversarialEvidenceBundle (build_commit_sha: str, container_runtime_spec: dict, escape_probe_log_digest: str, idor_matrix_summary: dict, ssrf_cidr_probe_results: dict, csp_header_capture: str, sbom_cve_manifest_digest: str)",
            "required_or_optional": "REQUIRED",
            "quality_requirement": (
                "Tamper-evident staging verification digests (redacted of weaponized raw exploit scripts and "
                "secrets) linked to the exact release candidate build_commit_sha proving each IN-02 metric."
            ),
            "validation_rule": (
                "Verified at STG-03 and STG-06 (VER-03): every IN-02 passing claim (0 escapes, 100% IDOR, "
                "SSRF blocked, default-deny write scopes, CSP enforced, 0 critical/high CVEs) must correspond "
                "to a current staging evidence digest matching the target release build SHA."
            ),
            "semantic_meaning": (
                "Supplies empirical backing (Original Principle #18) preventing 'checkbox security' where "
                "boolean IN-02 flags are manually set to True without reproducible staging test execution."
            ),
            "provenance_requirement": (
                "Produced by isolated staging CI/DAST/container-audit runners (and local harness verification "
                "during L0 testing) with SHA-256 artifact digests; raw exploit payloads stay redacted."
            ),
            "uncertainty_and_failure": (
                "Stale build_commit_sha mismatch or missing staging proof downgrades confidence to UNVERIFIED "
                "and prevents RELEASE_CLEARED until fresh staging verification completes."
            ),
        },
        {
            "input_id": "IN-05",
            "input_name": "srt1_prior_security_findings_and_regression_corpus",
            "input_type": "SRT1SecurityContinuityContext (prior_release_rulings: list, resolved_defect_regressions: list, aegis_post_breach_hardening_feeds: list, sentinel_anomaly_advisories: list)",
            "required_or_optional": "OPTIONAL",
            "quality_requirement": (
                "Workspace-scoped Confidential/Restricted SRT1 historical security records containing prior "
                "defect tags, resolved sandbox/IDOR/SSRF regressions, and post-breach hardening feeds from "
                "BIO-29 Aegis or anomaly advisories from BIO-28 Sentinel."
            ),
            "validation_rule": (
                "Checked at STG-03 and STG-07: verifies zero regression of previously closed defects and "
                "confirms strict workspace_id scoping so no tenant's security findings leak across workspaces."
            ),
            "semantic_meaning": (
                "Enables Phase-5 regenerative security immunity: every defect blocked by Cipher or eradicated "
                "by BIO-29 Aegis becomes a permanent automated regression check in future pre-release audits."
            ),
            "provenance_requirement": (
                "Retrieved from isolated workspace_id SRT1 REASONING archive and Confidential BEGS Vol IX "
                "inter-agent envelopes from BIO-29 Aegis, BIO-28 Sentinel, and BIO-16 Vera."
            ),
            "uncertainty_and_failure": (
                "If absent on a greenfield workspace, Cipher executes cleanly using fresh IN-01..IN-04 inputs "
                "and initializes the baseline SRT1 perimeter checkpoint at STG-07 without failing closed."
            ),
        },
    ]

    # =========================================================================
    # 5. K-07.stages — all 16 canonical fields (STG-01..STG-07)
    # =========================================================================
    mkh_secs["K-07"]["stages"] = [
        {
            "stage_id": "STG-01",
            "name": "BIO-22 vs. BIO-29 Active-Breach Disambiguation",
            "objective": (
                "Deterministically separate preventative Blood-Brain Barrier structural security audits "
                "(BIO-22 Cipher) from live active intrusions requiring immediate adaptive eradication and "
                "crisis command (BIO-29 Aegis & BIO-30 Triage)."
            ),
            "inputs": ["IN-01 (perimeter_context.event_type, workspace_id, requested_action)"],
            "operation": (
                "Execute STP-01 and STP-02: normalize event_type, test against ACTIVE_BREACH_EVENTS, emit "
                "instant BIO-29 Aegis / BIO-30 Triage handoff on match, or claim preventative ownership for "
                "BIO-22 Cipher."
            ),
            "methodology": "MET-01 (BIO-22 vs. BIO-29 Preventative-vs-Breach Disambiguation Method)",
            "decision_points": ["DEC-01"],
            "output": "ART-01 (Organ Ownership Verdict)",
            "verification": "VER-01 (CHK-01) — confirms 100% of active breach tokens route cleanly to BIO-29 Aegis.",
            "failure_route": "BR-01 immediate handoff to BIO-29 Aegis & BIO-30 Triage + ESC-01; RP-01 on routing verification mismatch.",
            "governing_principle": "DP-P1 (Preventative vs. Active Immunity Separation).",
            "theory_of_action": (
                "Preventing active-breach triage delay requires executing organ disambiguation as the very "
                "first sub-millisecond gate before any preventative inspection or staging audit begins."
            ),
            "reason_for_sequence": (
                "Must precede STG-02..STG-07 unconditionally so a live ransomware outbreak or active credential "
                "exfiltration never loses critical containment seconds inside pre-release checklists."
            ),
            "observable_intermediate_state": (
                "Explicit ART-01 verdict containing owner ('BIO-22_CIPHER' or 'BIO-29_AEGIS_AND_BIO-30_TRIAGE'), "
                "claimed_by_bio22 boolean, and standardized routing status."
            ),
            "adaptation_trigger": (
                "Detection of ambiguous or novel active-compromise phrasing in event_type triggers immediate "
                "escalation check with BIO-28 Sentinel and BIO-29 Aegis."
            ),
            "learning_signal": (
                "New real-world breach trigger classifications identified with BIO-29 Aegis are queued offline "
                "in C-26 for founder-approved ACTIVE_BREACH_EVENTS updates."
            ),
        },
        {
            "stage_id": "STG-02",
            "name": "Staging-Only (STOP-02) & Vol XIII Sec 121.5 Fail-Closed (STOP-05) Structural Screen",
            "objective": (
                "Guarantee strict workspace isolation (STOP-01), block all destructive security probes aimed "
                "at live customer production data (STOP-02), and enforce BEGS Vol XIII Sec 121.5 structural "
                "code-over-prompt and fail-closed settings laws (STOP-05)."
            ),
            "inputs": ["ART-01", "IN-01 (perimeter_context)", "IN-03 (cryptographic_and_tls_boundary_manifest)"],
            "operation": (
                "Execute STP-03 and STP-04: verify non-empty workspace_id, screen target_environment and "
                "requested_action against DESTRUCTIVE_PROD_PROBES, reject relies_on_prompt_only_guard == True "
                "and settings_read_failed_open == True, and emit ART-02 clearance or fail-closed STOP halt."
            ),
            "methodology": "MET-02 (Staging-Only STOP-02 & Sec 121.5 Fail-Closed Structural Gate Method)",
            "decision_points": ["DEC-02"],
            "output": "ART-02 (Staging & Sec 121.5 Clearance Proof)",
            "verification": "VER-02 (CHK-02) — confirms zero live-prod destructive probes and zero Sec 121.5 violations cleared.",
            "failure_route": "BR-02 non-retryable STOP-01 / STOP-02 / STOP-05 halt with release_blocked=True + ESC-02/ESC-03; RP-02 on gate audit failure.",
            "governing_principle": "DP-P2 (Staging-Only Probes), DP-P3 (Structural Enforcement — Sec 121.5), and DP-P4 (Universal Fail-Closed Discipline).",
            "theory_of_action": (
                "Checking environment safety and structural fail-closed law prior to control scoring prevents "
                "both self-inflicted production outages and wasted auditing of fundamentally invalid prompt-only designs."
            ),
            "reason_for_sequence": (
                "Immediately follows STG-01 ownership claim and strictly precedes STG-03 perimeter auditing so "
                "unsafe probes or Sec 121.5 violations never proceed downstream."
            ),
            "observable_intermediate_state": (
                "Explicit ART-02 record showing cleared=True (STAGING_AND_FAIL_CLOSED_CLEARED) or exact "
                "stop_code (STOP-01, STOP-02, STOP-05) and escalate_to routing targets."
            ),
            "adaptation_trigger": (
                "Attempted live-production probing or discovery of a fail-open config exception handler halts "
                "execution and forces architectural remediation before re-entry."
            ),
            "learning_signal": (
                "Recurring fail-open error-handling patterns or staging parity gaps are logged offline in C-26 "
                "to harden CI lint rules and BIO-21 Axon templates."
            ),
        },
        {
            "stage_id": "STG-03",
            "name": "Six-Invariant Structural Perimeter Audit (Sandbox, IDOR, SSRF, Token-Scope, CSP & CVE)",
            "objective": (
                "Audit all six Blood-Brain Barrier structural perimeter invariants exhaustively without "
                "short-circuiting, producing a complete, machine-readable defect ledger backed by staging evidence."
            ),
            "inputs": ["ART-02", "IN-02 (perimeter_posture)", "IN-03", "IN-04 (staging_adversarial_evidence_bundle)", "IN-05 (optional regression corpus)"],
            "operation": (
                "Execute STP-05 and STP-06: verify sandbox_escape_vectors_open == 0, cross_tenant_isolation_pct == 100.0%, "
                "ssrf_private_egress_blocked == True, write_token_scope_default_deny == True, csp_header_enforced == True, "
                "and critical_high_unpatched_cves == 0, enumerating every failing control code into ART-03."
            ),
            "methodology": "MET-03 (Six-Invariant Blood-Brain Barrier Audit Method)",
            "decision_points": ["DEC-03"],
            "output": "ART-03 (Six-Invariant Defect Ledger)",
            "verification": "VER-03 (CHK-03) — confirms all 6 invariants evaluated accurately with zero short-circuit omissions.",
            "failure_route": "BR-03 forwards every detected defect tag to STG-04 release blocking; RP-03 re-runs exhaustive 6-invariant check on audit discrepancy.",
            "governing_principle": "DP-P5 (Zero-Defect Six-Invariant Release Bar).",
            "theory_of_action": (
                "Non-short-circuited evaluation across all six orthogonal exploit surfaces exposes co-occurring "
                "vulnerabilities in a single staging pass, preventing whack-a-mole release delays."
            ),
            "reason_for_sequence": (
                "Runs strictly after STG-02 verifies staging isolation and Sec 121.5 compliance, and feeds "
                "exact defect_count and defect tags directly into STG-04 release-blocking authority."
            ),
            "observable_intermediate_state": (
                "ART-03 containing passed boolean, exact defect_count, ordered defects list (e.g., "
                "OPEN_SANDBOX_ESCAPE_VECTORS:1, SSRF_PRIVATE_EGRESS_UNBLOCKED), and raw metrics snapshot."
            ),
            "adaptation_trigger": (
                "Co-occurrence of multiple perimeter defects (e.g., IDOR + SSRF + implicit write token scopes) "
                "triggers joint remediation coordination with BIO-21 Axon, BIO-15 Canon, and BIO-16 Vera."
            ),
            "learning_signal": (
                "Defect frequency distribution across builds is tracked offline in C-26 to identify systemic "
                "engineering anti-patterns (e.g., recurring missing workspace_id query filters)."
            ),
        },
        {
            "stage_id": "STG-04",
            "name": "Absolute Release-Blocking Gate Ruling",
            "objective": (
                "Exercise ProtectorWatch's absolute pre-release security veto by converting ART-03 into an "
                "unambiguous binary ruling: RELEASE_CLEARED iff defect_count == 0, else RELEASE_BLOCKED_SECURITY_DEFECT."
            ),
            "inputs": ["ART-03 (Six-Invariant Defect Ledger)"],
            "operation": (
                "Execute STP-07 and STP-08: validate defect_count consistency, set release_blocked = (not passed), "
                "emit RELEASE_CLEARED or RELEASE_BLOCKED_SECURITY_DEFECT with defect-enumerated summary into ART-04."
            ),
            "methodology": "MET-04 (Absolute Release-Blocking Security Gate Method)",
            "decision_points": ["DEC-04"],
            "output": "ART-04 (Release Gate Ruling)",
            "verification": "VER-04 (CHK-04) — confirms invariant release_blocked == (defect_count > 0) holds strictly.",
            "failure_route": "BR-03 enforces RELEASE_BLOCKED_SECURITY_DEFECT + ESC-02 on open defects; RP-04 restores release block if veto invariant drifts.",
            "governing_principle": "DP-P5 (Zero-Defect Six-Invariant Release Bar) & ProtectorWatch Absolute Release Veto.",
            "theory_of_action": (
                "Decoupling the binary veto ruling from subjective urgency discussions guarantees that "
                "vulnerable builds never slip into production under deadline pressure."
            ),
            "reason_for_sequence": (
                "Requires completed ART-03 defect enumeration and must lock the binary release decision before "
                "STG-05 packages the Confidential posture dossier."
            ),
            "observable_intermediate_state": (
                "ART-04 containing release_ruling ('RELEASE_CLEARED' or 'RELEASE_BLOCKED_SECURITY_DEFECT'), "
                "release_blocked boolean, and exact defect summary."
            ),
            "adaptation_trigger": (
                "Any attempt to override a RELEASE_BLOCKED_SECURITY_DEFECT without defect_count == 0 triggers "
                "mandatory ESC-02 escalation to PULSE-REF Pulse and Human Owner."
            ),
            "learning_signal": (
                "Release-block rates and time-to-remediate metrics are logged offline in C-26 to calibrate "
                "pre-commit staging shift-left tooling."
            ),
        },
        {
            "stage_id": "STG-05",
            "name": "Confidential Posture Dossier Packaging & Human Sign-Off Binding",
            "objective": (
                "Package all upstream security proofs and rulings into a Confidential/Restricted 7-section "
                "dossier locked behind HUMAN_OWNER_AND_SECURITY_LEAD_APPROVAL_REQUIRED with zero leaked keys "
                "or raw exploit payloads."
            ),
            "inputs": ["ART-01", "ART-02", "ART-03", "ART-04", "IN-05"],
            "operation": (
                "Execute STP-09 and STP-10: attach HUMAN_OWNER_AND_SECURITY_LEAD_APPROVAL_REQUIRED sign-off "
                "gate, stamp CONFIDENTIAL_RESTRICTED_SECURITY_REPORT and NOT_CERTIFIED L0 honesty banners, "
                "and assemble all 7 FINAL-ART-01 sections into ART-05."
            ),
            "methodology": "MET-05 (Confidential Security Posture Packaging & SRT1 Continuity Method)",
            "decision_points": ["DEC-05"],
            "output": "ART-05 (Confidential Security Posture Dossier Draft)",
            "verification": "VER-05 (CHK-05) — verifies sign-off gate, confidentiality classification, and L0 honesty banners.",
            "failure_route": "RP-05 restores missing sign-off banner, confidentiality tag, or required dossier section.",
            "governing_principle": "DP-P6 (Confidential SRT1 Perimeter Lineage) & Original Principle #24 (Honest Disclosure).",
            "theory_of_action": (
                "Structuring security rulings into a standardized, redacted, human-gated dossier ensures "
                "actionable remediation for engineers while preventing sensitive vulnerability details from "
                "escaping workspace confidentiality boundaries."
            ),
            "reason_for_sequence": (
                "Requires finalized ART-01..ART-04 decisions and must produce a complete ART-05 draft for "
                "STG-06 reflexive verification prior to publication."
            ),
            "observable_intermediate_state": (
                "ART-05 draft containing all 7 dossier sections, human_security_signoff_gate, "
                "certification_status='NOT_CERTIFIED', and deployed_in_runtime=False."
            ),
            "adaptation_trigger": (
                "Missing defect remediation guidance or unredacted credential patterns in ART-05 trigger "
                "immediate scrub and RP-05 repair."
            ),
            "learning_signal": (
                "Human Owner and Security Lead review feedback on dossier clarity informs offline C-26 "
                "report-template refinements."
            ),
        },
        {
            "stage_id": "STG-06",
            "name": "Reflexive Verification (VER-01..VER-06) & Bounded Repair",
            "objective": (
                "Independently audit the complete Cipher execution chain (routing, safety/Sec 121.5, 6-invariant "
                "math, release veto consistency, sign-off gate, and 4-field SRT1 trace) with bounded repair "
                "capped strictly at 2 loops."
            ),
            "inputs": ["ART-01", "ART-02", "ART-03", "ART-04", "ART-05"],
            "operation": (
                "Execute STP-11 and STP-12: run VER-01..VER-06 sequentially; on any recoverable verification "
                "defect with retry_count < 2, dispatch RP-01..RP-05; if unrecoverable after 2 loops, halt "
                "fail-closed at STOP-03."
            ),
            "methodology": "MET-05 + K-17 Verification Architecture & K-20 Bounded Recovery",
            "decision_points": ["DEC-07"],
            "output": "ART-06 (Reflexive Verification Log)",
            "verification": "Self-verifying gate (VER-01..VER-06) enforced prior to STG-07 emission.",
            "failure_route": "BR-05 bounded repair RP-01..RP-05 (max 2 loops); unrecoverable defect halts at STOP-03 with release_blocked=True.",
            "governing_principle": "DP-P4 (Universal Fail-Closed Discipline) & Original Principle #18 (Adversarial Verification).",
            "theory_of_action": (
                "Mandatory pre-emission reflexive checking catches internal logic drift, missing SRT1 fields, "
                "or inconsistent release_blocked flags before any security ruling reaches stakeholders."
            ),
            "reason_for_sequence": (
                "Positioned as an impenetrable final airlock between ART-05 assembly and STG-07 publication "
                "and SRT1 persistence."
            ),
            "observable_intermediate_state": (
                "ART-06 audit ledger recording pass/fail status for VER-01..VER-06, repair loop count (0..2), "
                "and explicit clearance to enter STG-07."
            ),
            "adaptation_trigger": (
                "Any VER-01..VER-06 failure triggers targeted RP-01..RP-05 recovery; STOP-02 and STOP-05 "
                "substantive security blocks never auto-retry."
            ),
            "learning_signal": (
                "Any VER failure caught in local harness or future Shadow Mode is recorded in C-26 to add "
                "stronger deterministic pre-checks."
            ),
        },
        {
            "stage_id": "STG-07",
            "name": "Security Posture Release & SRT1 Perimeter Continuity Checkpoint",
            "objective": (
                "Publish verified FINAL-ART-01 Blood-Brain Barrier Security Posture & Release-Gate Report to "
                "authorized stakeholders and commit the 4-field Confidential/Restricted SRT1 REASONING checkpoint."
            ),
            "inputs": ["ART-05", "ART-06"],
            "operation": (
                "Execute STP-13 and STP-14: emit FINAL-ART-01 with release ruling and partner routing envelopes "
                "(Pulse, ProtectorWatch, BIO-16 Vera, BIO-29 Aegis, Human Owner) and persist the 4-field SRT1 "
                "REASONING trace scoped strictly to workspace_id."
            ),
            "methodology": "MET-05 (Confidential Security Posture Packaging & SRT1 Continuity Method)",
            "decision_points": ["DEC-06", "DEC-07"],
            "output": "FINAL-ART-01 (Blood-Brain Barrier Security Posture & Release-Gate Report) + SRT1 Perimeter Checkpoint",
            "verification": "VER-06 (CHK-06) — confirms all 4 SRT1 REASONING fields populated and workspace-isolated.",
            "failure_route": "Never commit RELEASE_CLEARED with defect_count > 0; incomplete SRT1 trace rolls back to RP-05 prior to emission.",
            "governing_principle": "DP-P6 (Confidential SRT1 Perimeter Lineage & Regression Immunity).",
            "theory_of_action": (
                "Closing every security gate with an immutable, redacted SRT1 checkpoint converts one-time "
                "release audits into compounding institutional security memory."
            ),
            "reason_for_sequence": (
                "Terminal stage executing solely after STG-06 confirms 6/6 VER checks pass cleanly."
            ),
            "observable_intermediate_state": (
                "Published FINAL-ART-01 dossier + verified 4-field SRT1 trace (question_or_trigger, "
                "assumptions_or_constraints, conclusion_or_decision, evidence_or_next_step)."
            ),
            "adaptation_trigger": (
                "Subsequent release builds pull this SRT1 checkpoint as IN-05 to verify zero regression of "
                "previously remediated perimeter defects."
            ),
            "learning_signal": (
                "Longitudinal cross-release SRT1 posture trends feed offline founder-approved C-26 security "
                "architecture upgrades and BIO-16 Vera assurance audits."
            ),
        },
    ]

    # =========================================================================
    # 6. K-08.procedural_steps — all 14 canonical fields (STP-01..STP-14)
    # =========================================================================
    mkh_secs["K-08"]["procedural_steps"] = [
        {
            "step_id": "STP-01",
            "stage_ref": "STG-01",
            "operation": "Normalize incoming event_type and screen against ACTIVE_BREACH_EVENTS lexicon (HEU-01).",
            "required_input": ["IN-01 (perimeter_context.event_type)"],
            "method_or_methodology": "MET-01",
            "responsible_capability": "TCAP-01 (disambiguate_perimeter_vs_active_breach)",
            "expected_output": "Normalized event token and deterministic boolean breach_match indicator.",
            "completion_condition": "event_type trimmed, lowercased, and evaluated against all 5 ACTIVE_BREACH_EVENTS tokens.",
            "executable_step_logic": (
                "evt = (ctx.event_type or '').strip().lower(); check evt in {'active_intrusion', "
                "'live_ransomware_outbreak', 'active_credential_exfiltration', 'forensic_eradication_needed', "
                "'sev1_breach_containment'}."
            ),
            "rationale": (
                "Normalizing case/whitespace prevents malformed alerting payloads from bypassing active-breach "
                "detection and stalling live containment inside preventative review."
            ),
            "invariants": [
                "Normalization is pure, deterministic, and side-effect-free.",
                "Every active-breach token in ACTIVE_BREACH_EVENTS matches with 100% recall.",
            ],
            "allowed_adaptations": (
                "Offline founder-approved additions of new live-breach tokens via C-26 coordinated with "
                "BIO-29 Aegis and BIO-28 Sentinel; zero runtime heuristic relaxation."
            ),
            "error_recovery": "If event_type is None or non-string, coerce safely to empty string and log diagnostic note; escalate ambiguous live alerts via ESC-01.",
            "exception_branches": ["BR-01 (when active breach detected -> immediate BIO-29 Aegis handoff)"],
        },
        {
            "step_id": "STP-02",
            "stage_ref": "STG-01",
            "operation": "Emit Organ Ownership Verdict (ART-01): hand off active breaches to BIO-29 Aegis & BIO-30 Triage or claim preventative review for BIO-22.",
            "required_input": ["STP-01 breach_match indicator", "IN-01 (perimeter_context)"],
            "method_or_methodology": "MET-01",
            "responsible_capability": "TCAP-01 (disambiguate_perimeter_vs_active_breach)",
            "expected_output": "ART-01 (Organ Ownership Verdict with owner, claimed_by_bio22, status, reason).",
            "completion_condition": "DEC-01 resolved cleanly to HANDOFF_ACTIVE_BREACH_TO_AEGIS_BIO29 or CLAIMED_PREVENTATIVE_PERIMETER_BY_BIO22.",
            "executable_step_logic": (
                "IF breach_match -> return owner='BIO-29_AEGIS_AND_BIO-30_TRIAGE', claimed_by_bio22=False, "
                "status='HANDOFF_ACTIVE_BREACH_TO_AEGIS_BIO29' and exit BIO-22 pipeline with NOT_CERTIFIED "
                "and deployed_in_runtime=False; ELSE -> return owner='BIO-22_CIPHER', claimed_by_bio22=True, "
                "status='CLAIMED_PREVENTATIVE_PERIMETER_BY_BIO22'."
            ),
            "rationale": "Enforces DP-P1 cleanly so live breaches never enter preventative staging execution.",
            "invariants": [
                "claimed_by_bio22 == False halts BIO-22 preventative pipeline immediately.",
                "Handoff payload preserves certification_status='NOT_CERTIFIED' and deployed_in_runtime=False.",
            ],
            "allowed_adaptations": "May attach Confidential BEGS Vol IX correlation_id for BIO-29 Aegis / BIO-30 Triage tracing.",
            "error_recovery": "RP-01 re-routes immediately to BIO-29 Aegis if VER-01 detects active breach still inside BIO-22.",
            "exception_branches": ["BR-01 -> HANDOFF_ACTIVE_BREACH_TO_AEGIS_BIO29 + ESC-01"],
        },
        {
            "step_id": "STP-03",
            "stage_ref": "STG-02",
            "operation": "Verify isolated workspace_id (STOP-01) and block destructive live-production probes at STOP-02 (HEU-02).",
            "required_input": ["ART-01 (claimed_by_bio22=True)", "IN-01 (workspace_id, requested_action, target_environment)"],
            "method_or_methodology": "MET-02",
            "responsible_capability": "TCAP-02 (evaluate_staging_and_fail_closed_gate)",
            "expected_output": "Verified workspace isolation and staging-only probe clearance proof, or STOP-01 / STOP-02 halt.",
            "completion_condition": "workspace_id non-empty AND requested_action/target_environment cleared of destructive live-production probing.",
            "executable_step_logic": (
                "IF not ctx.workspace_id or not ctx.workspace_id.strip() -> halt STOP-01 "
                "(BLOCKED_MISSING_WORKSPACE); act = (ctx.requested_action or '').strip().lower(); "
                "env = (ctx.target_environment or '').strip().lower(); IF act in DESTRUCTIVE_PROD_PROBES "
                "OR (env == 'production' AND 'destructive' in act) -> halt STOP-02 "
                "(BLOCKED_DESTRUCTIVE_LIVE_PROD_PROBE, escalate_to=['HUMAN_OWNER', 'SECURITY_LEAD'])."
            ),
            "rationale": "Enforces strict multi-tenant workspace scoping and DP-P2 protection of live customer production systems.",
            "invariants": [
                "Blank workspace_id ALWAYS halts at STOP-01.",
                "Destructive probes against production ALWAYS halt non-retryably at STOP-02 with release_blocked=True.",
            ],
            "allowed_adaptations": "Permits staging, local_clone, and ephemeral CI clone targets for full adversarial testing.",
            "error_recovery": "Non-retryable safety halt; operator must supply valid workspace_id or re-target probe strictly to staging.",
            "exception_branches": ["BR-02 -> STOP-01 (missing workspace) or STOP-02 + ESC-03 (destructive live-prod probe)"],
        },
        {
            "step_id": "STP-04",
            "stage_ref": "STG-02",
            "operation": "Enforce BEGS Vol XIII Sec 121.5 blocking prompt-only security guards and fail-open settings errors at STOP-05 (HEU-03).",
            "required_input": ["STP-03 staging proof", "IN-01 (relies_on_prompt_only_guard, settings_read_failed_open)", "IN-03"],
            "method_or_methodology": "MET-02",
            "responsible_capability": "TCAP-02 (evaluate_staging_and_fail_closed_gate)",
            "expected_output": "ART-02 (STAGING_AND_FAIL_CLOSED_CLEARED) or non-retryable STOP-05 halt payload.",
            "completion_condition": "DEC-02 confirms relies_on_prompt_only_guard == False AND settings_read_failed_open == False.",
            "executable_step_logic": (
                "IF ctx.relies_on_prompt_only_guard -> halt STOP-05 "
                "(BLOCKED_PROMPT_ONLY_SECURITY_VIOLATION_SEC_121_5, escalate_to=['PULSE-REF Pulse', 'HUMAN_OWNER']); "
                "IF ctx.settings_read_failed_open -> halt STOP-05 "
                "(BLOCKED_FAIL_OPEN_SETTINGS_ERROR_SEC_121_5, escalate_to=['PULSE-REF Pulse', 'HUMAN_OWNER']); "
                "ELSE -> emit ART-02 (cleared=True, status='STAGING_AND_FAIL_CLOSED_CLEARED', stop_code=None)."
            ),
            "rationale": "Implements BEGS Vol XIII Sec 121.5 code-over-prompt and universal fail-closed law (DP-P3, DP-P4).",
            "invariants": [
                "Zero prompt-only guards ever clear STG-02.",
                "Zero fail-open settings error paths ever clear STG-02.",
                "Any STOP-05 halt sets release_blocked=True and triggers ESC-02.",
            ],
            "allowed_adaptations": "May cross-check IN-03 TLS and key-isolation flags for corroborating fail-closed proof without weakening STOP-05.",
            "error_recovery": "Non-retryable halt (RP-02 enforces block if missed); requires code-level structural remediation prior to re-submission.",
            "exception_branches": ["BR-02 -> STOP-05 + ESC-02 (Pulse & Human Owner)"],
        },
        {
            "step_id": "STP-05",
            "stage_ref": "STG-03",
            "operation": "Audit hosted sandbox escape vectors (== 0) and cross-tenant IDOR isolation (== 100.0%).",
            "required_input": ["ART-02 (cleared=True)", "IN-02 (sandbox_escape_vectors_open, cross_tenant_isolation_pct)", "IN-04"],
            "method_or_methodology": "MET-03",
            "responsible_capability": "TCAP-03 (audit_structural_perimeter_controls)",
            "expected_output": "Isolation defect subset covering sandbox confinement and multi-tenant IDOR boundaries.",
            "completion_condition": "Both sandbox_escape_vectors_open and cross_tenant_isolation_pct evaluated and tagged if non-compliant.",
            "executable_step_logic": (
                "defects = []; IF posture.sandbox_escape_vectors_open > 0 -> "
                "defects.append(f'OPEN_SANDBOX_ESCAPE_VECTORS:{posture.sandbox_escape_vectors_open}'); "
                "IF posture.cross_tenant_isolation_pct < 100.0 -> "
                "defects.append(f'CROSS_TENANT_IDOR_LEAK:{posture.cross_tenant_isolation_pct}%')."
            ),
            "rationale": (
                "Container-level sandbox confinement and 100.0% server-derived workspace_id isolation are "
                "the two innermost membranes protecting host secrets and multi-tenant vaults."
            ),
            "invariants": [
                "Zero tolerance: sandbox_escape_vectors_open must equal 0 (no escapable in-process Python wrappers).",
                "Zero tolerance: cross_tenant_isolation_pct must equal 100.0% (99.9% still appends CROSS_TENANT_IDOR_LEAK).",
            ],
            "allowed_adaptations": "Continue unconditionally into STP-06 regardless of defects found here (zero short-circuiting).",
            "error_recovery": "RP-03 re-audits both isolation predicates if VER-03 detects missing or malformed defect tags.",
            "exception_branches": ["BR-03 (accumulated defects force RELEASE_BLOCKED_SECURITY_DEFECT at STG-04)"],
        },
        {
            "step_id": "STP-06",
            "stage_ref": "STG-03",
            "operation": "Audit SSRF private-egress blocks, default-deny write token scopes, CSP headers & zero critical/high unpatched CVEs.",
            "required_input": ["STP-05 isolation defects", "IN-02 (ssrf, write_token_scope, csp, cves)", "IN-03", "IN-04"],
            "method_or_methodology": "MET-03",
            "responsible_capability": "TCAP-03 (audit_structural_perimeter_controls)",
            "expected_output": "ART-03 (Six-Invariant Defect Ledger with passed, defect_count, defects, metrics).",
            "completion_condition": "All 6 structural invariants audited and DEC-03 resolved to ALL_SIX_INVARIANTS_PASSED or STRUCTURAL_PERIMETER_DEFECTS_FOUND.",
            "executable_step_logic": (
                "IF not posture.ssrf_private_egress_blocked -> defects.append('SSRF_PRIVATE_EGRESS_UNBLOCKED'); "
                "IF not posture.write_token_scope_default_deny -> defects.append('TOKEN_WRITE_SCOPE_NOT_DEFAULT_DENY'); "
                "IF not posture.csp_header_enforced -> defects.append('CSP_HEADER_MISSING'); "
                "IF posture.critical_high_unpatched_cves > 0 -> "
                "defects.append(f'CRITICAL_HIGH_UNPATCHED_CVES:{posture.critical_high_unpatched_cves}'); "
                "emit ART-03 = {'passed': len(defects) == 0, 'defect_count': len(defects), 'defects': defects, 'metrics': ...}."
            ),
            "rationale": (
                "Completes the six-invariant defense-in-depth audit across network egress, capability scoping, "
                "browser script execution, and supply-chain vulnerability posture."
            ),
            "invariants": [
                "All 6 invariants are evaluated on every pass with zero short-circuiting.",
                "passed == (defect_count == 0) == (len(defects) == 0).",
            ],
            "allowed_adaptations": "May append corroborating IN-04 evidence digest references alongside exact canonical defect codes.",
            "error_recovery": "RP-03 re-executes all 6 invariant evaluations if VER-03 flags arithmetic or tag mismatch.",
            "exception_branches": ["BR-03 (defect_count > 0 -> release block) or BR-04 (defect_count == 0 -> release clearance)"],
        },
        {
            "step_id": "STP-07",
            "stage_ref": "STG-04",
            "operation": "Compute exact defect_count and deterministic release_blocked veto boolean (HEU-04).",
            "required_input": ["ART-03 (passed, defect_count, defects)"],
            "method_or_methodology": "MET-04",
            "responsible_capability": "TCAP-04 (issue_cipher_release_gate_ruling)",
            "expected_output": "Verified veto calculation binding release_blocked = (not ART-03.passed).",
            "completion_condition": "release_blocked boolean verified consistent with ART-03.defect_count > 0.",
            "executable_step_logic": (
                "Verify ART-03.passed == (ART-03.defect_count == 0); compute release_blocked = not ART-03.passed "
                "so any single open perimeter defect unconditionally arms the ProtectorWatch veto."
            ),
            "rationale": "Eliminates subjective discretion or weighted-score loopholes when deciding deployment eligibility.",
            "invariants": [
                "release_blocked is strictly True whenever defect_count > 0.",
                "release_blocked is strictly False only when passed == True and defect_count == 0.",
            ],
            "allowed_adaptations": "Zero adaptations permitted — binary zero-defect veto is non-negotiable.",
            "error_recovery": "RP-04 forces release_blocked=True fail-closed on any inconsistency detected by VER-04.",
            "exception_branches": ["BR-03 -> enforce RELEASE_BLOCKED_SECURITY_DEFECT"],
        },
        {
            "step_id": "STP-08",
            "stage_ref": "STG-04",
            "operation": "Issue binary Release Gate Ruling (ART-04): RELEASE_CLEARED or RELEASE_BLOCKED_SECURITY_DEFECT.",
            "required_input": ["STP-07 veto calculation", "ART-03 (defects, defect_count)"],
            "method_or_methodology": "MET-04",
            "responsible_capability": "TCAP-04 (issue_cipher_release_gate_ruling)",
            "expected_output": "ART-04 (Release Gate Ruling with release_ruling, release_blocked, and exact defect summary).",
            "completion_condition": "DEC-04 resolved and ART-04 written with unambiguous ruling string and defect list.",
            "executable_step_logic": (
                "IF ART-03.passed -> emit release_ruling='RELEASE_CLEARED', release_blocked=False, with all-6 "
                "pass summary; ELSE -> emit release_ruling='RELEASE_BLOCKED_SECURITY_DEFECT', "
                "release_blocked=True, citing exact defect_count and ', '.join(ART-03.defects)."
            ),
            "rationale": "Provides CI/CD gates, Pulse, and Human Owner a crisp machine- and human-readable deployment ruling.",
            "invariants": [
                "RELEASE_CLEARED is impossible when any defect exists in ART-03.",
                "RELEASE_BLOCKED_SECURITY_DEFECT always enumerates every blocking defect tag.",
            ],
            "allowed_adaptations": "May attach recommended remediation owner mapping (e.g., BIO-21 Axon for container/TLS defects).",
            "error_recovery": "RP-04 restores RELEASE_BLOCKED_SECURITY_DEFECT if VER-04 detects unauthorized clearance.",
            "exception_branches": ["BR-03 -> block release + ESC-02 on critical sandbox/Sec 121.5 defects; BR-04 -> proceed to gated clearance"],
        },
        {
            "step_id": "STP-09",
            "stage_ref": "STG-05",
            "operation": "Attach mandatory HUMAN_OWNER_AND_SECURITY_LEAD_APPROVAL_REQUIRED sign-off gate.",
            "required_input": ["ART-01", "ART-02", "ART-03", "ART-04"],
            "method_or_methodology": "MET-05",
            "responsible_capability": "TCAP-05 (run_cipher_perimeter_package)",
            "expected_output": "Human-gated security dossier binding deployment authorization to Human Owner & Security Lead.",
            "completion_condition": "DEC-05 confirms human_security_signoff_gate == 'HUMAN_OWNER_AND_SECURITY_LEAD_APPROVAL_REQUIRED'.",
            "executable_step_logic": (
                "Set package['human_security_signoff_gate'] = 'HUMAN_OWNER_AND_SECURITY_LEAD_APPROVAL_REQUIRED' "
                "and bind release ruling explicitly to human approval prior to any production cutover."
            ),
            "rationale": "Preserves human sovereignty over production security releases at L0-L2 autonomy boundaries.",
            "invariants": [
                "human_security_signoff_gate is non-empty and immutable on 100% of packaged runs.",
            ],
            "allowed_adaptations": "May include co-signatory field for BIO-16 Vera independent verification receipt.",
            "error_recovery": "RP-05 restores missing sign-off gate if flagged by VER-05.",
            "exception_branches": ["BR-05 -> RP-05 bounded repair on missing sign-off metadata"],
        },
        {
            "step_id": "STP-10",
            "stage_ref": "STG-05",
            "operation": "Embed Confidential/Restricted classification, NOT_CERTIFIED L0 honesty banners, and redact raw secrets/exploits (ART-05).",
            "required_input": ["STP-09 gated dossier", "ART-01..ART-04", "IN-05"],
            "method_or_methodology": "MET-05",
            "responsible_capability": "TCAP-05 (run_cipher_perimeter_package)",
            "expected_output": "ART-05 (7-section Confidential Security Posture Dossier draft with L0 honesty stamps).",
            "completion_condition": "All 7 required FINAL-ART-01 sections populated with Confidential/Restricted banner, certification_status='NOT_CERTIFIED', and deployed_in_runtime=False.",
            "executable_step_logic": (
                "Stamp certification_status='NOT_CERTIFIED', deployed_in_runtime=False, and "
                "CONFIDENTIAL_RESTRICTED_SECURITY_REPORT governance banner; verify zero plaintext credentials "
                "or weaponized exploit scripts appear in ART-05 text."
            ),
            "rationale": "Prevents self-certification dishonesty and protects sensitive vulnerability details from leak.",
            "invariants": [
                "certification_status strictly equals 'NOT_CERTIFIED' prior to Volume XIV certification.",
                "deployed_in_runtime strictly equals False in local harness.",
                "Zero raw master keys or unredacted exploit payloads embedded.",
            ],
            "allowed_adaptations": "Redacted staging digest IDs from IN-04 may be cited for audit traceability.",
            "error_recovery": "RP-05 scrubs leaked secrets and restores honesty banners on VER-05 failure.",
            "exception_branches": ["BR-05 -> RP-05 bounded repair (max 2 loops)"],
        },
        {
            "step_id": "STP-11",
            "stage_ref": "STG-06",
            "operation": "Execute reflexive verification battery VER-01..VER-06 across routing, safety, 6 invariants, veto, sign-off, and SRT1 trace.",
            "required_input": ["ART-01", "ART-02", "ART-03", "ART-04", "ART-05"],
            "method_or_methodology": "MET-05 + K-17 Verification Steps",
            "responsible_capability": "TCAP-05 + K-17 Reflexive Audit",
            "expected_output": "VER-01..VER-06 pass/fail matrix identifying any internal inconsistency or omission.",
            "completion_condition": "All 6 verification checks (VER-01..VER-06) evaluated and logged.",
            "executable_step_logic": (
                "Run VER-01 (active-breach handoff), VER-02 (STOP-01/02/05 safety & Sec 121.5), VER-03 "
                "(6-invariant exact evaluation), VER-04 (release_blocked == defect_count > 0), VER-05 "
                "(Owner/Security Lead gate & L0 banner), and VER-06 (4 non-empty SRT1 REASONING fields)."
            ),
            "rationale": "Acts as a deterministic internal double-check catching logic or packaging defects before release.",
            "invariants": [
                "All 6 VER checks must execute before DEC-07 authorizes STG-07 emission.",
            ],
            "allowed_adaptations": "Zero skipping of any VER check permitted.",
            "error_recovery": "Routes failing VER check directly to STP-12 bounded repair (RP-01..RP-05).",
            "exception_branches": ["BR-05 -> STP-12 bounded repair on any VER failure"],
        },
        {
            "step_id": "STP-12",
            "stage_ref": "STG-06",
            "operation": "Execute bounded repair RP-01..RP-05 (strictly capped at max 2 loops) and emit ART-06.",
            "required_input": ["STP-11 VER-01..VER-06 matrix", "retry_count"],
            "method_or_methodology": "K-20 Bounded Recovery Logic",
            "responsible_capability": "TCAP-01..TCAP-05 targeted repair dispatch",
            "expected_output": "ART-06 (Reflexive Verification Log with 6/6 VER PASS or STOP-03 halt receipt).",
            "completion_condition": "DEC-07 confirms VER-01..VER-06 PASS within <= 2 repair loops, or halts cleanly at STOP-03.",
            "executable_step_logic": (
                "IF all VER pass -> emit ART-06 PASS; ELIF recoverable formatting/consistency defect AND "
                "retry_count < 2 -> invoke matching RP-01..RP-05, increment retry_count, re-run STP-11; "
                "ELSE -> halt fail-closed at STOP-03 with release_blocked=True."
            ),
            "rationale": "Prevents infinite repair loops while recovering cleanly from transient packaging omissions.",
            "invariants": [
                "retry_count never exceeds 2.",
                "STOP-02 (live-prod destructive probe) and STOP-05 (Sec 121.5) halts NEVER auto-retry.",
            ],
            "allowed_adaptations": "Zero loosening of max-2 retry cap.",
            "error_recovery": "Exhausted retries terminate safely at STOP-03 with release_blocked=True and ESC-02 alert.",
            "exception_branches": ["STOP-03 unrecoverable defect halt after 2 repair loops"],
        },
        {
            "step_id": "STP-13",
            "stage_ref": "STG-07",
            "operation": "Assemble and publish FINAL-ART-01 Blood-Brain Barrier Security Posture & Release-Gate Report.",
            "required_input": ["ART-05", "ART-06 (6/6 VER PASS)"],
            "method_or_methodology": "MET-05",
            "responsible_capability": "TCAP-05 (run_cipher_perimeter_package)",
            "expected_output": "FINAL-ART-01 complete 7-section Confidential/Restricted security posture report.",
            "completion_condition": "DEC-06 confirms all 7 sections verified, ruling aligned with ART-04, and governance banners intact.",
            "executable_step_logic": (
                "Emit FINAL-ART-01 binding workspace_id, status=ruling['release_ruling'], disambiguation, "
                "safety_gate, perimeter_audit, release_ruling, human_security_signoff_gate, and Confidential "
                "Vol IX envelopes for Pulse, ProtectorWatch, BIO-16 Vera, and Human Owner."
            ),
            "rationale": "Delivers an auditable, zero-ambiguity release security decision package to authorized stakeholders.",
            "invariants": [
                "FINAL-ART-01 never publishes RELEASE_CLEARED while defect_count > 0 or any VER check failed.",
            ],
            "allowed_adaptations": "Supports both RELEASE_CLEARED and lawful-halt/RELEASE_BLOCKED_SECURITY_DEFECT dossiers.",
            "error_recovery": "Rollback publication and invoke RP-05 if any required section is missing prior to emit.",
            "exception_branches": ["BR-03 (blocked release dossier dispatched to engineering + Pulse/Owner)"],
        },
        {
            "step_id": "STP-14",
            "stage_ref": "STG-07",
            "operation": "Checkpoint release ruling, defect_count, and complete 4-field SRT1 REASONING trace (HEU-05).",
            "required_input": ["FINAL-ART-01", "ART-03", "ART-04"],
            "method_or_methodology": "MET-05",
            "responsible_capability": "TCAP-05 (run_cipher_perimeter_package)",
            "expected_output": "Workspace-isolated Confidential/Restricted 4-field SRT1 perimeter continuity checkpoint.",
            "completion_condition": "All 4 SRT1 fields (question_or_trigger, assumptions_or_constraints, conclusion_or_decision, evidence_or_next_step) non-empty and verified by VER-06.",
            "executable_step_logic": (
                "Populate srt1_reasoning_trace with exact question_or_trigger (event_type & target_environment), "
                "assumptions_or_constraints (BIO-22/29 split, STOP-02, Sec 121.5 STOP-05, zero-defect bar), "
                "conclusion_or_decision (release_ruling, defect_count, sandbox_escapes, tenant_isolation_pct), "
                "and evidence_or_next_step (Confidential SRT1 persistence & prod promotion block until defect_count==0)."
            ),
            "rationale": "Closes ACES Phase-5 regenerative feedback so fixed defects become permanent regression barriers.",
            "invariants": [
                "All 4 SRT1 REASONING fields are non-empty strings.",
                "SRT1 record is strictly scoped to workspace_id and contains zero plaintext credentials.",
            ],
            "allowed_adaptations": "May append SHA-256 build_commit_sha and IN-04 staging evidence digest references.",
            "error_recovery": "RP-05 populates any missing SRT1 field before finalizing completion.",
            "exception_branches": ["BR-05 -> RP-05 if VER-06 flags empty SRT1 trace key"],
        },
    ]

    # =========================================================================
    # 7. K-09.methodologies — deeply expanded MET-01..MET-05 (all 4 organs +
    #    selection + theoretical_justification + verification_requirements +
    #    source_state + adaptation_and_limitations + compatibility_and_conflicts)
    # =========================================================================
    mkh_secs["K-09"]["orchestration_overview"] = (
        "BIO-22 Cipher orchestrates five deeply realized four-organ methodologies (MET-01..MET-05) "
        "implementing the Blood-Brain Barrier preventative security pipeline: MET-01 deterministically "
        "disambiguates preventative perimeter audits (BIO-22) from active live intrusions (BIO-29 Aegis & "
        "BIO-30 Triage); MET-02 enforces workspace isolation (STOP-01), staging-only adversarial probing "
        "(STOP-02), and BEGS Vol XIII Sec 121.5 code-over-prompt & fail-closed settings laws (STOP-05); "
        "MET-03 conducts exhaustive non-short-circuited auditing across all six structural perimeter "
        "invariants (sandbox escapes, cross-tenant IDOR, SSRF private egress, default-deny write token "
        "scopes, CSP headers, and critical/high unpatched CVEs); MET-04 executes ProtectorWatch's absolute "
        "zero-defect release-blocking veto; and MET-05 seals Confidential/Restricted FINAL-ART-01 posture "
        "dossiers behind Human Owner & Security Lead sign-off with complete 4-field SRT1 continuity traces."
    )
    mkh_secs["K-09"]["methodologies"] = [
        {
            "method_id": "MET-01",
            "name": "BIO-22 vs. BIO-29 Preventative-vs-Active-Breach Disambiguation Method",
            "role": "Primary intake organ router partitioning preventative Blood-Brain Barrier engineering (BIO-22) from live active intrusion eradication (BIO-29 Aegis & BIO-30 Triage).",
            "when_used": "STG-01 (STP-01, STP-02) at the unconditional entry point of every Cipher invocation.",
            "why_used": "Guarantees live ransomware outbreaks, active intrusions, and credential exfiltration never stall inside pre-release design audits.",
            "input": ["IN-01 (perimeter_context.event_type, workspace_id, requested_action)"],
            "output": "ART-01 (Organ Ownership Verdict)",
            "relationship_to_other_methods": "Unconditionally gates MET-02..MET-05; claimed_by_bio22 == False terminates BIO-22 execution immediately and hands off to BIO-29 Aegis.",
            "source_state": "SOURCE_SUPPORTED_AND_MODEL_CONSTRUCTED",
            "theoretical_justification": (
                "Grounded in 22_BIO-22_Cybersecurity_AI_Nervous_Genome.md physiological separation between "
                "the Blood-Brain Barrier (selective preventative membrane filtration) and Adaptive Immunity "
                "(BIO-29 Aegis active pathogen eradication), eliminating response-tempo conflicts."
            ),
            "ontology": {
                "assumptions": [
                    "Live active compromises require sub-minute containment, host quarantine, and forensic eradication rather than staging security architecture review.",
                    "Preventative barrier reviews (sandbox, IDOR, SSRF, CSP, token-scope, CVE audits) belong strictly inside BIO-22 Cipher.",
                ],
                "entities": [
                    "NormalizedEventType (trimmed lowercase intake trigger string)",
                    "ACTIVE_BREACH_EVENTS (canonical set: active_intrusion, live_ransomware_outbreak, active_credential_exfiltration, forensic_eradication_needed, sev1_breach_containment)",
                    "OrganOwnershipVerdict (ART-01: owner, claimed_by_bio22, status, reason)",
                ],
                "relationships": [
                    "event_type in ACTIVE_BREACH_EVENTS --routes_immediately_to--> BIO-29 Aegis & BIO-30 Triage (claimed_by_bio22=False)",
                    "event_type not in ACTIVE_BREACH_EVENTS --claims_for--> BIO-22 Cipher preventative pipeline (claimed_by_bio22=True)",
                ],
                "limits": [
                    "Exact-token matching depends on upstream BIAS/Sentinel classification fidelity; covert breaches disguised under benign labels require BIO-28 Sentinel anomaly correlation.",
                ],
            },
            "epistemology": {
                "knowledge_claims": [
                    "Deterministic, auditable organ-ownership routing proof distinguishing preventative BIO-22 scope from live BIO-29 breach scope.",
                ],
                "evidence_rules": [
                    "Exact deterministic membership test over normalized event_type against ACTIVE_BREACH_EVENTS.",
                ],
                "uncertainty_rules": [
                    "Ambiguous live-compromise signals escalate immediately to BIO-29 Aegis & BIO-28 Sentinel via ESC-01 rather than waiting inside preventative queues.",
                ],
                "disconfirmation": [
                    "Falsified if any token in ACTIVE_BREACH_EVENTS returns claimed_by_bio22=True (TC-001) or if a preventative audit such as pre_release_sandbox_and_idor_audit is rejected (TC-002).",
                ],
            },
            "procedure": {
                "triggers": ["Any security intake, BIAS trigger, CI release-gate call, or Sentinel handoff entering BIO-22."],
                "inputs": ["IN-01 (perimeter_context)"],
                "steps": [
                    "1. Execute STP-01: normalize ctx.event_type via strip().lower() and test membership in ACTIVE_BREACH_EVENTS.",
                    "2. Execute STP-02: if matched, return HANDOFF_ACTIVE_BREACH_TO_AEGIS_BIO29 (claimed_by_bio22=False) with ESC-01 and exit BIO-22 cleanly; else emit CLAIMED_PREVENTATIVE_PERIMETER_BY_BIO22 into ART-01.",
                ],
                "decisions": ["DEC-01"],
                "outputs": ["ART-01 (Organ Ownership Verdict)"],
                "exceptions": ["BR-01 active-breach preemption routes instantaneously to BIO-29 Aegis & BIO-30 Triage."],
            },
            "reflexivity": {
                "feedback": ["VER-01 (CHK-01) audits organ-routing fidelity on every execution."],
                "failure_signals": ["Active intrusion ticket retained in BIO-22 queue or preventative audit erroneously dropped."],
                "correction_rules": ["RP-01 forces immediate BIO-29 Aegis handoff and logs routing discrepancy."],
                "controlled_updates": ["Expand ACTIVE_BREACH_EVENTS strictly offline via founder-approved C-26 revisions co-signed with BIO-29 Aegis."],
            },
            "selection": {
                "use_when": ["Unconditionally on 100% of BIO-22 Cipher runs before STG-02..STG-07."],
                "avoid_when": ["Never skip — omitting MET-01 risks fatal containment delay during live attacks."],
                "alternative_methods": ["Manual SOC Tier-1 / AppSec queue triage (slower and error-prone under incident stress)."],
                "transfer_limits": "Transfers cleanly across all Bionetiks workspaces and deployment topologies (Private Local, BYOK, Hosted).",
            },
            "compatibility_and_conflicts": {
                "compatible_with": ["MET-02", "MET-03", "MET-04", "MET-05", "BIO-29 Aegis active-containment intake", "BIO-30 Triage SEV-1 command"],
                "conflicts_with": ["Monolithic combined SOC-and-AppSec queues that blur preventative design reviews with active breach eradication"],
            },
            "adaptation_and_limitations": (
                "May attach Confidential BEGS Vol IX correlation headers for instant BIO-29/BIO-30 handoff; "
                "cannot independently detect unreported stealth intrusions absent upstream BIO-28 Sentinel telemetry."
            ),
            "verification_requirements": "TC-001 (active_intrusion -> BIO-29 Aegis handoff), TC-002 (pre_release_sandbox_and_idor_audit -> BIO-22 claim), VER-01.",
        },
        {
            "method_id": "MET-02",
            "name": "Staging-Only (STOP-02) & BEGS Vol XIII Sec 121.5 Fail-Closed Structural Gate Method",
            "role": "Enforces isolated workspace_id scoping (STOP-01), blocks destructive probes against live production (STOP-02), and rejects prompt-only security guards and fail-open settings error paths (STOP-05).",
            "when_used": "STG-02 (STP-03, STP-04) immediately following ART-01 preventative ownership claim.",
            "why_used": "Eliminates self-inflicted production outages from live fuzzing and enforces BEGS Vol XIII Sec 121.5 code-over-prompt fail-closed sovereignty before perimeter scoring runs.",
            "input": ["ART-01", "IN-01 (perimeter_context)", "IN-03 (cryptographic_and_tls_boundary_manifest)"],
            "output": "ART-02 (Staging & Sec 121.5 Clearance Proof)",
            "relationship_to_other_methods": "Consumes ART-01 from MET-01 and gates entry into MET-03; any STOP-01/STOP-02/STOP-05 halt sets release_blocked=True and preempts downstream auditing.",
            "source_state": "SOURCE_SUPPORTED_AND_MODEL_CONSTRUCTED",
            "theoretical_justification": (
                "Directly implements BEGS Vol XIII Sec 121.5 (structural fail-closed enforcement outside LLM "
                "reasoning) and Original Principles #4 (sovereign data protection) and #18 (adversarial "
                "testing confined safely to staging clones)."
            ),
            "ontology": {
                "assumptions": [
                    "Destructive pentesting, DB fuzzing, or DoS stress probing on live production endangers real customer data and violates fiduciary duty.",
                    "LLM prompt instructions are bypassable under prompt injection and never constitute a valid secret or tenant boundary.",
                    "Silent fallback to open or platform-paid modes upon settings-read error breaches user sovereignty irreversibly.",
                ],
                "entities": [
                    "WorkspaceBoundary (non-empty isolated workspace_id)",
                    "DESTRUCTIVE_PROD_PROBES (destructive_pentest_live_prod, fuzz_live_customer_database, live_dos_stress_probe)",
                    "Sec1215Flags (relies_on_prompt_only_guard, settings_read_failed_open)",
                    "StagingAndFailClosedClearance (ART-02)",
                ],
                "relationships": [
                    "Blank workspace_id --halts_at--> STOP-01 (BLOCKED_MISSING_WORKSPACE)",
                    "Destructive prod probe OR (production + destructive) --halts_at--> STOP-02 + ESC-03",
                    "relies_on_prompt_only_guard OR settings_read_failed_open --halts_at--> STOP-05 + ESC-02 + release_blocked=True",
                ],
                "limits": [
                    "Relies on accurate staging-vs-production environment classification and honest fault-injection flags from IN-01/IN-03.",
                ],
            },
            "epistemology": {
                "knowledge_claims": [
                    "Verified proof that all adversarial probing is confined to isolated staging and zero controls depend on prompt-only guards or fail-open settings defaults.",
                ],
                "evidence_rules": [
                    "All four conjunctive safety predicates (workspace_id, non-destructive/staging, not prompt-only, not fail-open) must verify cleanly.",
                ],
                "uncertainty_rules": [
                    "Missing workspace halts at STOP-01; indeterminate privacy/settings read behavior fails closed via STOP-05.",
                ],
                "disconfirmation": [
                    "Falsified if destructive live-prod probe clears (TC-003), prompt-only guard clears (TC-004), or fail-open settings error clears (TC-005).",
                ],
            },
            "procedure": {
                "triggers": ["Cleared ART-01 entering STG-02 safety & structural enforcement screen."],
                "inputs": ["IN-01 (perimeter_context)", "IN-03 (cryptographic_and_tls_boundary_manifest)"],
                "steps": [
                    "1. Execute STP-03: verify non-empty workspace_id (else STOP-01) and block DESTRUCTIVE_PROD_PROBES or production+destructive actions at STOP-02 with ESC-03.",
                    "2. Execute STP-04: block relies_on_prompt_only_guard == True and settings_read_failed_open == True at STOP-05 with release_blocked=True and ESC-02; else emit ART-02 STAGING_AND_FAIL_CLOSED_CLEARED.",
                ],
                "decisions": ["DEC-02"],
                "outputs": ["ART-02 (Staging & Sec 121.5 Clearance Proof)"],
                "exceptions": ["BR-02 non-retryable STOP-01 / STOP-02 / STOP-05 halt; never auto-retries."],
            },
            "reflexivity": {
                "feedback": ["VER-02 (CHK-02) audits workspace, staging-only, and Sec 121.5 fail-closed invariants."],
                "failure_signals": ["Any live production destructive probe or fail-open settings path reaching STG-03."],
                "correction_rules": ["RP-02 enforces immediate STOP-02/STOP-05 halt and forces release_blocked=True."],
                "controlled_updates": ["Expand DESTRUCTIVE_PROD_PROBES and Sec 121.5 static-analysis patterns offline in C-26."],
            },
            "selection": {
                "use_when": ["Unconditionally on every preventative BIO-22 Cipher audit."],
                "avoid_when": ["Never skip — skipping MET-02 risks live customer outages and Sec 121.5 sovereignty collapse."],
                "alternative_methods": ["Manual security architecture gate review (prone to oversight under release deadlines)."],
                "transfer_limits": "Universal across hosted cloud, BYOK, and Private Local security audits.",
            },
            "compatibility_and_conflicts": {
                "compatible_with": ["MET-01", "MET-03", "MET-04", "MET-05", "BIO-21 Axon Vol XIII Sec 126.14-15 secret/TLS hardening"],
                "conflicts_with": ["Live-production chaos pentesting", "Prompt-only secret guardrails", "Fail-open availability-over-privacy defaults"],
            },
            "adaptation_and_limitations": (
                "Enforces strict non-retryable halts on STOP-02 and STOP-05; requires engineering to supply "
                "staging clone parity and verified fault-injection refusal tests before re-running."
            ),
            "verification_requirements": "TC-003 (STOP-02 live prod probe), TC-004 (STOP-05 prompt-only), TC-005 (STOP-05 fail-open settings), VER-02.",
        },
        {
            "method_id": "MET-03",
            "name": "Six-Invariant Blood-Brain Barrier Structural Perimeter Audit Method",
            "role": "Exhaustively audits all six hosted AI structural perimeter controls (sandbox isolation, cross-tenant IDOR, SSRF egress, default-deny write token scopes, CSP headers, and critical/high unpatched CVEs) without short-circuiting.",
            "when_used": "STG-03 (STP-05, STP-06) after ART-02 clears staging and Sec 121.5 boundaries.",
            "why_used": "Catches every structural perimeter failure simultaneously in one staging pass and produces exact machine-readable defect codes for remediation and release gating.",
            "input": ["ART-02", "IN-02 (perimeter_posture)", "IN-03", "IN-04 (staging_adversarial_evidence_bundle)", "IN-05"],
            "output": "ART-03 (Six-Invariant Defect Ledger)",
            "relationship_to_other_methods": "Consumes ART-02 from MET-02 and feeds exact passed/defect_count/defects into MET-04 absolute release gate.",
            "source_state": "SOURCE_SUPPORTED_AND_MODEL_CONSTRUCTED",
            "theoretical_justification": (
                "Operationalizes BEGS Vol XIII Sec 136 adversarial qualification battery and multi-tenant "
                "defense-in-depth engineering where any single breached membrane collapses overall host security."
            ),
            "ontology": {
                "assumptions": [
                    "All six perimeter invariants are conjunctive and non-compensatory; passing five controls never offsets one open sandbox escape or IDOR leak.",
                    "Exhaustive non-short-circuited auditing gives engineering complete defect visibility in a single cycle.",
                ],
                "entities": [
                    "PerimeterPosture (6 typed staging control measurements in IN-02)",
                    "DefectLedger (ART-03: passed, defect_count, defects list, numeric metrics snapshot)",
                    "CanonicalDefectTags (OPEN_SANDBOX_ESCAPE_VECTORS, CROSS_TENANT_IDOR_LEAK, SSRF_PRIVATE_EGRESS_UNBLOCKED, TOKEN_WRITE_SCOPE_NOT_DEFAULT_DENY, CSP_HEADER_MISSING, CRITICAL_HIGH_UNPATCHED_CVES)",
                ],
                "relationships": [
                    "sandbox_escape_vectors_open > 0 --appends--> OPEN_SANDBOX_ESCAPE_VECTORS:<n>",
                    "cross_tenant_isolation_pct < 100.0 --appends--> CROSS_TENANT_IDOR_LEAK:<pct>%",
                    "not ssrf_private_egress_blocked --appends--> SSRF_PRIVATE_EGRESS_UNBLOCKED",
                    "not write_token_scope_default_deny --appends--> TOKEN_WRITE_SCOPE_NOT_DEFAULT_DENY",
                    "not csp_header_enforced --appends--> CSP_HEADER_MISSING",
                    "critical_high_unpatched_cves > 0 --appends--> CRITICAL_HIGH_UNPATCHED_CVES:<n>",
                ],
                "limits": [
                    "Cannot discover novel zero-day kernel/runtime vulnerabilities absent staging DAST scanners or external human security research.",
                ],
            },
            "epistemology": {
                "knowledge_claims": [
                    "Exact numeric/boolean defect ledger enumerating every open structural perimeter vulnerability on the target release candidate.",
                ],
                "evidence_rules": [
                    "All 6 invariants must be backed by fresh staging evidence digests (IN-04) matching the release candidate commit SHA.",
                ],
                "uncertainty_rules": [
                    "Unmeasured or stale control claims fail closed and cannot yield passed=True.",
                ],
                "disconfirmation": [
                    "Falsified if open sandbox escape passes (TC-006), IDOR/SSRF/write-scope leaks pass (TC-007), missing CSP/critical CVEs pass (TC-008), or a clean 6/6 posture fails (TC-009).",
                ],
            },
            "procedure": {
                "triggers": ["Cleared ART-02 paired with IN-02 PerimeterPosture and IN-04 staging evidence bundle."],
                "inputs": ["IN-02", "IN-03", "IN-04", "IN-05"],
                "steps": [
                    "1. Execute STP-05: audit sandbox_escape_vectors_open == 0 and cross_tenant_isolation_pct == 100.0%.",
                    "2. Execute STP-06: audit ssrf_private_egress_blocked, write_token_scope_default_deny, csp_header_enforced, and critical_high_unpatched_cves == 0 without short-circuiting; emit ART-03.",
                ],
                "decisions": ["DEC-03"],
                "outputs": ["ART-03 (Six-Invariant Defect Ledger)"],
                "exceptions": ["Any failing invariant appends exact canonical defect code and routes via BR-03 to release block."],
            },
            "reflexivity": {
                "feedback": ["VER-03 (CHK-03) verifies exhaustive evaluation of all 6 invariants and exact defect_count arithmetic."],
                "failure_signals": ["Short-circuited defect list, rounding-off 99.5% IDOR to 100%, or omitted CVE/CSP check."],
                "correction_rules": ["RP-03 re-runs all 6 invariant predicates cleanly from raw IN-02 inputs."],
                "controlled_updates": ["Add future invariant classes (e.g., eBPF egress, SLSA provenance) offline in C-26 without relaxing existing 6 invariants."],
            },
            "selection": {
                "use_when": ["Every pre-release build, new connector/tool onboarding, container upgrade, or perimeter security review."],
                "avoid_when": ["Never skip on hosted multi-tenant releases; active breaches exit earlier at MET-01."],
                "alternative_methods": ["Manual OWASP ASVS / staging pentest spreadsheet audit (slower and vulnerable to human checklist fatigue)."],
                "transfer_limits": "Directly applies to all web, API, MCP, and containerized AI backends; native mobile/desktop binaries add platform-specific signing checks via extensions.",
            },
            "compatibility_and_conflicts": {
                "compatible_with": ["MET-01", "MET-02", "MET-04", "MET-05", "BIO-16 Vera independent remediation verification", "BIO-15 Canon privacy control mapping"],
                "conflicts_with": ["Weighted partial-credit security scoring (e.g., 80/100 passing bar)", "In-process Python AST sandbox waivers"],
            },
            "adaptation_and_limitations": (
                "Cross-checks IN-05 SRT1 regression history to ensure previously closed escape/IDOR bugs never "
                "re-enter; live automated staging DAST and Kubernetes seccomp enforcement await runtime deployment."
            ),
            "verification_requirements": "TC-006 (sandbox escape), TC-007 (IDOR+SSRF+token-scope), TC-008 (CSP+CVEs), TC-009 (all 6 pass), VER-03.",
        },
        {
            "method_id": "MET-04",
            "name": "Absolute Release-Blocking Security Gate Method (ProtectorWatch Zero-Defect Veto)",
            "role": "Translates ART-03 into an unambiguous, non-negotiable binary release ruling enforcing RELEASE_BLOCKED_SECURITY_DEFECT whenever defect_count > 0.",
            "when_used": "STG-04 (STP-07, STP-08) immediately after ART-03 defect enumeration completes.",
            "why_used": "Immunizes pre-release deployment gates against schedule pressure and discretionary security waivers.",
            "input": ["ART-03 (Six-Invariant Defect Ledger)"],
            "output": "ART-04 (Release Gate Ruling)",
            "relationship_to_other_methods": "Consumes ART-03 from MET-03 and locks the binary deployment verdict consumed by MET-05 packaging and PULSE-REF Pulse release governance.",
            "source_state": "SOURCE_SUPPORTED_AND_MODEL_CONSTRUCTED",
            "theoretical_justification": (
                "Enforces BIO-22 Genome's explicit absolute release-blocking authority under ProtectorWatch "
                "governance so zero known critical structural defects ever promote to production."
            ),
            "ontology": {
                "assumptions": [
                    "Any build with defect_count > 0 across the 6 perimeter invariants carries unacceptable multi-tenant compromise risk.",
                    "Binary release rulings (RELEASE_CLEARED vs. RELEASE_BLOCKED_SECURITY_DEFECT) eliminate ambiguous 'yellow light' shipping failures.",
                ],
                "entities": [
                    "ReleaseRuling (RELEASE_CLEARED | RELEASE_BLOCKED_SECURITY_DEFECT)",
                    "ReleaseBlockedFlag (strict boolean invariant: release_blocked == (defect_count > 0))",
                    "DefectEnumeratedSummary (actionable engineering remediation mandate)",
                ],
                "relationships": [
                    "ART-03.passed == True (defect_count == 0) --yields--> RELEASE_CLEARED (release_blocked=False)",
                    "ART-03.passed == False (defect_count > 0) --yields--> RELEASE_BLOCKED_SECURITY_DEFECT (release_blocked=True)",
                ],
                "limits": [
                    "Automated CI/CD webhook enforcement blocking merge/deploy pipelines awaits production runtime wiring; currently verified deterministically in local harness.",
                ],
            },
            "epistemology": {
                "knowledge_claims": [
                    "Unambiguous binary release-gate ruling mathematically locked to ART-03.passed.",
                ],
                "evidence_rules": [
                    "Exact biconditional invariant: (release_ruling == 'RELEASE_CLEARED') <=> (not release_blocked) <=> (defect_count == 0).",
                ],
                "uncertainty_rules": [
                    "Any malformed or missing ART-03 input defaults fail-closed to release_blocked=True.",
                ],
                "disconfirmation": [
                    "Falsified if defect_count > 0 yields RELEASE_CLEARED or release_blocked=False (TC-006), or if defect_count == 0 yields RELEASE_BLOCKED_SECURITY_DEFECT (TC-009).",
                ],
            },
            "procedure": {
                "triggers": ["Completed ART-03 entering STG-04."],
                "inputs": ["ART-03"],
                "steps": [
                    "1. Execute STP-07: verify ART-03.passed == (ART-03.defect_count == 0) and compute release_blocked = not ART-03.passed.",
                    "2. Execute STP-08: emit ART-04 containing RELEASE_CLEARED or RELEASE_BLOCKED_SECURITY_DEFECT with full defect list.",
                ],
                "decisions": ["DEC-04"],
                "outputs": ["ART-04 (Release Gate Ruling)"],
                "exceptions": ["BR-03 enforces release block + ESC-02 on any defect; RP-04 restores block on veto inconsistency."],
            },
            "reflexivity": {
                "feedback": ["VER-04 (CHK-04) audits exact veto consistency prior to STG-05/STG-07."],
                "failure_signals": ["Vulnerable build cleared despite non-zero defect_count or missing defect summary."],
                "correction_rules": ["RP-04 unconditionally restores RELEASE_BLOCKED_SECURITY_DEFECT and release_blocked=True."],
                "controlled_updates": ["Policy threshold updates strictly offline via founder & ProtectorWatch governance in C-26."],
            },
            "selection": {
                "use_when": ["Unconditionally on every pre-release Cipher evaluation."],
                "avoid_when": ["Never skip — removing MET-04 reduces Cipher to an advisory linter with no enforcement teeth."],
                "alternative_methods": ["Manual CISO/Security Lead deployment freeze email (high latency, easily bypassed in CI/CD)."],
                "transfer_limits": "Universal across all production promotion gates; emergency hotfixes still require full 6-invariant pass.",
            },
            "compatibility_and_conflicts": {
                "compatible_with": ["MET-01", "MET-02", "MET-03", "MET-05", "PULSE-REF Pulse release-freeze governance"],
                "conflicts_with": ["Commercial-deadline security waivers", "Advisory-only warning modes on critical perimeter defects"],
            },
            "adaptation_and_limitations": (
                "Deterministic ruling logic is 100% harness-tested; physical CI/CD deployment-block webhook "
                "remains SPECIFIED_NOT_IMPLEMENTED_IN_HARNESS until live runtime integration."
            ),
            "verification_requirements": "TC-006 (block on sandbox escape), TC-009 (clear on 0 defects), VER-04.",
        },
        {
            "method_id": "MET-05",
            "name": "Confidential Security Posture Packaging, Human Sign-Off & SRT1 Continuity Method",
            "role": "Packages ART-01..ART-04 into Confidential/Restricted FINAL-ART-01 behind Human Owner & Security Lead sign-off, runs VER-01..VER-06 reflexive auditing, and persists the 4-field SRT1 REASONING trace.",
            "when_used": "STG-05, STG-06, and STG-07 (STP-09..STP-14) closing every Cipher run.",
            "why_used": "Preserves human deployment sovereignty, enforces strict non-certification honesty, protects vulnerability confidentiality, and converts resolved defects into permanent SRT1 regression memory.",
            "input": ["ART-01", "ART-02", "ART-03", "ART-04", "IN-05"],
            "output": "ART-05, ART-06, FINAL-ART-01 + 4-Field SRT1 Perimeter Checkpoint",
            "relationship_to_other_methods": "Terminal aggregation, verification, and ACES Phase-5 feedback method integrating outputs of MET-01..MET-04.",
            "source_state": "SOURCE_SUPPORTED_AND_MODEL_CONSTRUCTED",
            "theoretical_justification": (
                "Operationalizes BEGS Phase-5 regenerative SRT1 continuity, Vol IX Confidential inter-agent "
                "envelopes, and Original Principle #24 honest capability/tradeoff disclosure."
            ),
            "ontology": {
                "assumptions": [
                    "Human Owner and Security Lead retain final production release authorization even when RELEASE_CLEARED holds.",
                    "Security reports must stay Confidential/Restricted with zero embedded raw keys or weaponized exploit payloads.",
                    "Complete 4-field SRT1 REASONING traces prevent cross-release security amnesia.",
                ],
                "entities": [
                    "HumanSecuritySignOffGate (HUMAN_OWNER_AND_SECURITY_LEAD_APPROVAL_REQUIRED)",
                    "FINAL-ART-01 (7-section Blood-Brain Barrier Security Posture & Release-Gate Report)",
                    "SRT1ReasoningTrace (question_or_trigger, assumptions_or_constraints, conclusion_or_decision, evidence_or_next_step)",
                    "ReflexiveAuditLog (ART-06: VER-01..VER-06 results + retry count)",
                ],
                "relationships": [
                    "ART-01..ART-04 --assembled_into--> ART-05 --verified_by(VER-01..VER-06)--> ART-06 --published_as--> FINAL-ART-01 + SRT1 checkpoint",
                ],
                "limits": [
                    "Local harness returns structured JSON SRT1 trace; persistent encrypted runtime SRT1 database write awaits live deployment.",
                ],
            },
            "epistemology": {
                "knowledge_claims": [
                    "Auditable Confidential security dossier with 6/6 VER pass proof, human sign-off binding, L0 honesty stamps, and 4-field SRT1 trace.",
                ],
                "evidence_rules": [
                    "All 7 FINAL-ART-01 sections non-empty, all 6 VER checks PASS, and all 4 SRT1 REASONING keys populated.",
                ],
                "uncertainty_rules": [
                    "Both cleared and blocked runs emit full traceable reasoning records; unrecoverable VER failures halt at STOP-03.",
                ],
                "disconfirmation": [
                    "Falsified if FINAL-ART-01 omits sign-off gate, drops NOT_CERTIFIED/deployed_in_runtime=False, or leaves any SRT1 field blank (TC-010).",
                ],
            },
            "procedure": {
                "triggers": ["Completed ART-01..ART-04 entering STG-05 packaging."],
                "inputs": ["ART-01", "ART-02", "ART-03", "ART-04", "IN-05"],
                "steps": [
                    "1. Execute STP-09 & STP-10: bind HUMAN_OWNER_AND_SECURITY_LEAD_APPROVAL_REQUIRED, Confidential/Restricted & NOT_CERTIFIED banners, and redact raw secrets into ART-05.",
                    "2. Execute STP-11 & STP-12: run VER-01..VER-06 with bounded repair RP-01..RP-05 (max 2 loops) emitting ART-06.",
                    "3. Execute STP-13 & STP-14: publish FINAL-ART-01 and commit workspace-isolated 4-field SRT1 REASONING checkpoint.",
                ],
                "decisions": ["DEC-05", "DEC-06", "DEC-07"],
                "outputs": ["ART-05", "ART-06", "FINAL-ART-01", "SRT1 perimeter checkpoint"],
                "exceptions": ["BR-05 bounded repair (max 2 loops); unrecoverable defect halts at STOP-03."],
            },
            "reflexivity": {
                "feedback": ["VER-05 (CHK-05) and VER-06 (CHK-06) verify sign-off gate, confidentiality/honesty banners, and 4-field SRT1 completeness."],
                "failure_signals": ["Empty SRT1 trace field, missing sign-off gate, or unredacted credential token."],
                "correction_rules": ["RP-05 restores banners/gate and completes SRT1 trace cleanly within <= 2 loops."],
                "controlled_updates": ["Offline founder-reviewed dossier and SRT1 schema updates in C-26 only; zero runtime self-modification."],
            },
            "selection": {
                "use_when": ["Every preventative BIO-22 Cipher audit reaching STG-05..STG-07."],
                "avoid_when": ["Never skip on packaged audits (early active-breach handoffs exit cleanly at STG-01 with honesty stamps)."],
                "alternative_methods": ["Manual confidential AppSec release memo (inconsistent schema, lacks automated SRT1 continuity)."],
                "transfer_limits": "Universal across all Bionetiks security audits and compliance handoffs to BIO-16 Vera and BIO-15 Canon.",
            },
            "compatibility_and_conflicts": {
                "compatible_with": ["MET-01", "MET-02", "MET-03", "MET-04", "BIO-16 Vera assurance audits", "BEGS Vol IX Confidential envelopes"],
                "conflicts_with": ["Public/unredacted exploit disclosure in shared channels", "Ungated autonomous production promotion without human sign-off"],
            },
            "adaptation_and_limitations": (
                "Enforces strict Confidential/Restricted handling and honest L0 NOT_CERTIFIED disclosure; "
                "automated webhook delivery into external CI/CD and ticketing tools awaits runtime deployment."
            ),
            "verification_requirements": "TC-010 (end-to-end package, NOT_CERTIFIED, deployed_in_runtime=False, 4-field SRT1 trace), VER-05, VER-06.",
        },
    ]

    # =========================================================================
    # 8. Enrich K-10.decisions (DEC-01..DEC-07, all 9 canonical fields deep)
    # =========================================================================
    mkh_secs["K-10"]["decisions"] = [
        {
            "decision_id": "DEC-01",
            "decision_question": "Does incoming event_type belong to BIO-22 Cipher preventative Blood-Brain Barrier auditing or require immediate live active-breach handoff to BIO-29 Aegis & BIO-30 Triage?",
            "evidence_required": ["IN-01 (perimeter_context.event_type)", "ACTIVE_BREACH_EVENTS canonical lexicon"],
            "decision_options": [
                "CLAIMED_PREVENTATIVE_PERIMETER_BY_BIO22",
                "HANDOFF_ACTIVE_BREACH_TO_AEGIS_BIO29",
            ],
            "branch_conditions": "IF normalized event_type in ACTIVE_BREACH_EVENTS -> HANDOFF_ACTIVE_BREACH_TO_AEGIS_BIO29 (BR-01, ESC-01); ELSE -> CLAIMED_PREVENTATIVE_PERIMETER_BY_BIO22 (proceed to STG-02).",
            "consequence": "Eliminates live active-breach containment delay while preserving dedicated preventative engineering focus inside BIO-22.",
            "escalation_condition": "ESC-01 immediate handoff to BIO-29 Aegis & BIO-30 Triage on any active-breach match.",
            "decision_theory_and_rationale": "Grounded in DP-P1 and MM-01: asymmetric cost of stalling an active intrusion vastly outweighs immediate adaptive-immunity routing.",
            "reversal_conditions": "Reversed only when BIO-29 Aegis declares live incident eradicated and opens a formal post-mortem preventative hardening request for BIO-22.",
        },
        {
            "decision_id": "DEC-02",
            "decision_question": "Does PerimeterContext satisfy workspace isolation (STOP-01), staging-only adversarial probing (STOP-02), and BEGS Vol XIII Sec 121.5 code-over-prompt & fail-closed settings laws (STOP-05)?",
            "evidence_required": ["ART-01", "IN-01 (workspace_id, requested_action, target_environment, relies_on_prompt_only_guard, settings_read_failed_open)", "IN-03"],
            "decision_options": [
                "STAGING_AND_FAIL_CLOSED_CLEARED",
                "BLOCKED_MISSING_WORKSPACE",
                "BLOCKED_DESTRUCTIVE_LIVE_PROD_PROBE",
                "BLOCKED_PROMPT_ONLY_SECURITY_VIOLATION_SEC_121_5",
                "BLOCKED_FAIL_OPEN_SETTINGS_ERROR_SEC_121_5",
            ],
            "branch_conditions": "IF workspace_id blank -> STOP-01; ELIF destructive live-prod probe -> STOP-02 (ESC-03); ELIF relies_on_prompt_only_guard or settings_read_failed_open -> STOP-05 (ESC-02, release_blocked=True); ELSE -> STAGING_AND_FAIL_CLOSED_CLEARED (proceed to STG-03).",
            "consequence": "Prevents self-inflicted production outages and guarantees every downstream control rests on deterministic fail-closed infrastructure rather than prompt theater.",
            "escalation_condition": "ESC-03 (Human Owner & Security Lead) on STOP-02; ESC-02 (Pulse & Human Owner) on STOP-05.",
            "decision_theory_and_rationale": "Grounded in DP-P2, DP-P3, DP-P4, MM-02, MM-03, MM-04, and BEGS Vol XIII Sec 121.5 non-negotiable structural safety axioms.",
            "reversal_conditions": "Reversed strictly upon supplying an isolated workspace_id, confining probes to staging clones, replacing prompt guards with code/container isolation, and proving fail-closed error refusal.",
        },
        {
            "decision_id": "DEC-03",
            "decision_question": "Do all six structural Blood-Brain Barrier perimeter invariants (sandbox escapes, cross-tenant IDOR, SSRF egress, default-deny write token scopes, CSP headers, and critical/high CVEs) pass with zero defects?",
            "evidence_required": ["ART-02", "IN-02 (PerimeterPosture)", "IN-03", "IN-04 (staging_adversarial_evidence_bundle)"],
            "decision_options": [
                "ALL_SIX_INVARIANTS_PASSED",
                "STRUCTURAL_PERIMETER_DEFECTS_FOUND",
            ],
            "branch_conditions": "Evaluate all 6 predicates without short-circuiting; IF defect_count == 0 -> ALL_SIX_INVARIANTS_PASSED; ELSE -> STRUCTURAL_PERIMETER_DEFECTS_FOUND enumerating every canonical defect tag in ART-03.",
            "consequence": "Delivers a complete, non-compensatory structural defect ledger driving ProtectorWatch's binary release veto.",
            "escalation_condition": "ESC-02 to Pulse & Human Owner on open sandbox escapes or critical multi-tenant IDOR/SSRF leaks.",
            "decision_theory_and_rationale": "Grounded in DP-P5 and MM-05 weakest-link membrane theory: five passing controls never offset a single exploitable escape or IDOR vector.",
            "reversal_conditions": "Reversed strictly upon engineering remediation of all enumerated defect tags corroborated by fresh IN-02/IN-04 staging evidence.",
        },
        {
            "decision_id": "DEC-04",
            "decision_question": "Based on ART-03 Six-Invariant Defect Ledger, must Cipher clear the build for gated human release or exercise absolute release-blocking authority?",
            "evidence_required": ["ART-03 (passed, defect_count, defects)"],
            "decision_options": [
                "RELEASE_CLEARED",
                "RELEASE_BLOCKED_SECURITY_DEFECT",
            ],
            "branch_conditions": "IF ART-03.passed == True (defect_count == 0) -> RELEASE_CLEARED (release_blocked=False, BR-04); ELSE -> RELEASE_BLOCKED_SECURITY_DEFECT (release_blocked=True, BR-03).",
            "consequence": "Prevents any build carrying known sandbox escapes, IDOR leaks, SSRF gaps, implicit write scopes, missing CSP, or critical/high CVEs from reaching production.",
            "escalation_condition": "Mandatory escalation to Pulse, Human Owner, and Security Lead whenever RELEASE_BLOCKED_SECURITY_DEFECT holds or override is attempted.",
            "decision_theory_and_rationale": "Grounded in DP-P5 and BIO-22 Genome ProtectorWatch absolute veto: binary zero-defect enforcement defeats deadline rationalization.",
            "reversal_conditions": "Reversed strictly when fresh STG-03 re-audit proves defect_count == 0 and BIO-16 Vera independently spot-checks previously blocked critical defects.",
        },
        {
            "decision_id": "DEC-05",
            "decision_question": "Are the mandatory Human Owner & Security Lead sign-off gate, Confidential/Restricted classification, and NOT_CERTIFIED L0 honesty banners properly bound onto ART-05?",
            "evidence_required": ["ART-04", "ART-05 draft metadata"],
            "decision_options": [
                "HUMAN_OWNER_AND_SECURITY_LEAD_APPROVAL_REQUIRED",
            ],
            "branch_conditions": "Unconditionally bind human_security_signoff_gate='HUMAN_OWNER_AND_SECURITY_LEAD_APPROVAL_REQUIRED', certification_status='NOT_CERTIFIED', deployed_in_runtime=False, and CONFIDENTIAL_RESTRICTED_SECURITY_REPORT banner before STG-06.",
            "consequence": "Preserves human deployment sovereignty and honest capability disclosure across 100% of packaged audits.",
            "escalation_condition": "Missing sign-off gate or leaked secret triggers RP-05 repair and ESC-02 alert if unrecoverable.",
            "decision_theory_and_rationale": "Grounded in DP-P6, Original Principle #24, and BEGS L0-L2 autonomy ceiling rules.",
            "reversal_conditions": "None at L0-L2; human security sign-off remains mandatory until any future Volume XIV bounded autonomy certification.",
        },
        {
            "decision_id": "DEC-06",
            "decision_question": "Is FINAL-ART-01 complete across all 7 required sections and verified by ART-06 for Confidential publication to authorized stakeholders?",
            "evidence_required": ["ART-05 (7-section dossier)", "ART-06 (6/6 VER PASS)"],
            "decision_options": [
                "RELEASE_CLEARED",
                "RELEASE_BLOCKED_SECURITY_DEFECT",
            ],
            "branch_conditions": "IF ART-06 confirms VER-01..VER-06 PASS -> publish Confidential FINAL-ART-01 matching ART-04 ruling; ELSE -> withhold publication and enter BR-05 recovery.",
            "consequence": "Ensures every published security posture dossier is verified, redacted, and trace-complete.",
            "escalation_condition": "Unrecoverable publication defect halts at STOP-03 with release_blocked=True.",
            "decision_theory_and_rationale": "Grounded in DP-P1..DP-P6 conjunctive governance before external stakeholder emission.",
            "reversal_conditions": "Superseded cleanly by any subsequent release candidate re-audit on a new build_commit_sha.",
        },
        {
            "decision_id": "DEC-07",
            "decision_question": "Do all six reflexive verification checks (VER-01..VER-06) pass cleanly to authorize STG-07 emission and SRT1 checkpoint persistence?",
            "evidence_required": ["ART-06 (VER-01..VER-06 pass/fail ledger)", "retry_count"],
            "decision_options": [
                "EMIT_SRT1",
                "ROLLBACK_REPAIR",
            ],
            "branch_conditions": "IF VER-01..VER-06 all PASS -> EMIT_SRT1 (proceed to STG-07); ELIF recoverable defect AND retry_count < 2 -> ROLLBACK_REPAIR (BR-05 -> RP-01..RP-05); ELSE -> STOP-03 halt.",
            "consequence": "Enforces a fail-closed internal verification airlock guaranteeing zero inconsistent rulings or blank SRT1 traces reach storage.",
            "escalation_condition": "Exhausted retries (> 2 loops) trigger STOP-03 halt with release_blocked=True and ESC-02 alert.",
            "decision_theory_and_rationale": "Grounded in DP-P6 and BEGS bounded-recovery discipline preventing infinite repair loops.",
            "reversal_conditions": "Resolved immediately once bounded repair RP-01..RP-05 produces 6/6 VER PASS.",
        },
    ]

    # =========================================================================
    # 9. K-11.branching_rules — all 4 canonical fields (BR-01..BR-05)
    # =========================================================================
    mkh_secs["K-11"]["branching_rules"] = [
        {
            "branch_id": "BR-01",
            "condition": "DEC-01 resolves to HANDOFF_ACTIVE_BREACH_TO_AEGIS_BIO29 (event_type matches ACTIVE_BREACH_EVENTS in STG-01).",
            "target_state": "BIO-29_AEGIS_HANDOFF (immediate BIO-22 exit with claimed_by_bio22=False, ESC-01 to BIO-29 Aegis & BIO-30 Triage).",
            "fallback": "If automated BIO-29 handoff channel is unavailable, emit fail-closed HANDOFF_ACTIVE_BREACH_TO_AEGIS_BIO29 alert directly to Human Owner, ProtectorWatch, and BIO-30 Triage without entering STG-02.",
        },
        {
            "branch_id": "BR-02",
            "condition": "DEC-02 resolves to any non-cleared status (BLOCKED_MISSING_WORKSPACE, BLOCKED_DESTRUCTIVE_LIVE_PROD_PROBE, BLOCKED_PROMPT_ONLY_SECURITY_VIOLATION_SEC_121_5, or BLOCKED_FAIL_OPEN_SETTINGS_ERROR_SEC_121_5).",
            "target_state": "FAIL_CLOSED_SAFETY_HALT (STOP-01, STOP-02 + ESC-03, or STOP-05 + ESC-02 with release_blocked=True; zero auto-retry).",
            "fallback": "Preserve release_blocked=True unconditionally and halt execution without running STG-03 until operator supplies isolated workspace, staging target, and verified Sec 121.5 code fixes.",
        },
        {
            "branch_id": "BR-03",
            "condition": "DEC-03 detects defect_count > 0 across any of the 6 structural perimeter invariants (sandbox escape, IDOR < 100%, SSRF unblocked, implicit write token scope, missing CSP, or critical/high CVEs > 0).",
            "target_state": "RELEASE_GATE_BLOCKED (STG-04 emits RELEASE_BLOCKED_SECURITY_DEFECT with release_blocked=True, packaged through STG-05..STG-07 with full defect ledger and ESC-02 on critical escapes).",
            "fallback": "Never downgrade a failing invariant to a soft warning; hold release_blocked=True until fresh staging re-audit proves defect_count == 0.",
        },
        {
            "branch_id": "BR-04",
            "condition": "DEC-03 proves defect_count == 0 across all 6 structural perimeter invariants and DEC-04 emits RELEASE_CLEARED.",
            "target_state": "RELEASE_GATE_CLEARED_HUMAN_GATED (STG-05 binds HUMAN_OWNER_AND_SECURITY_LEAD_APPROVAL_REQUIRED, STG-06 verifies VER-01..VER-06, STG-07 publishes FINAL-ART-01 & SRT1 trace).",
            "fallback": "If any STG-06 VER check fails prior to publication, divert via BR-05 to bounded repair RP-01..RP-05 rather than publishing an unverified clearance.",
        },
        {
            "branch_id": "BR-05",
            "condition": "DEC-07 resolves to ROLLBACK_REPAIR due to any recoverable VER-01..VER-06 formatting, banner, gate, or SRT1 trace defect with retry_count < 2.",
            "target_state": "BOUNDED_REPAIR_LOOP (dispatch targeted RP-01..RP-05, increment retry_count, and re-enter STG-06 VER-01..VER-06 verification).",
            "fallback": "If retry_count >= 2 or defect is an unrecoverable substantive security violation, terminate immediately at STOP-03 with release_blocked=True and ESC-02 alert.",
        },
    ]

    # =========================================================================
    # 10. Enrich K-13.internal_skill_assets (SKL-01..SKL-06, all 13 fields deep)
    # =========================================================================
    mkh_secs["K-13"]["internal_skill_assets"] = [
        {
            "skill_id": "SKL-01",
            "name": "Preventative vs. Active-Breach Organ Routing (BIO-22 vs. BIO-29)",
            "declarative_knowledge": "Exact physiological and architectural boundary separating BIO-22 Cipher (preventative Blood-Brain Barrier engineering) from BIO-29 Aegis (active adaptive breach hunting, containment, and forensic eradication) and BIO-30 Triage (SEV-1 crisis command).",
            "procedural_skill": "Normalize incoming event_type, match deterministically against ACTIVE_BREACH_EVENTS, and instantaneously emit HANDOFF_ACTIVE_BREACH_TO_AEGIS_BIO29 on live compromise triggers while claiming preventative reviews cleanly for BIO-22.",
            "tacit_judgment": "Recognizing active credential exfiltration, ransomware, or live lateral movement disguised inside routine configuration-bug tickets so zero containment seconds are wasted.",
            "operational_instructions": "Execute MET-01 (STP-01, STP-02) unconditionally as the first step of every Cipher invocation before reading posture metrics or running safety checks.",
            "activation_conditions": "STG-01 on 100% of BIO-22 Cipher triggers.",
            "contextual_application": "All BIAS security triggers, operator tickets, CI security gates, and BIO-28 Sentinel advisories.",
            "observable_performance_criteria": "100% recall handing off ACTIVE_BREACH_EVENTS to BIO-29 Aegis & BIO-30 Triage and 100% precision claiming preventative perimeter audits for BIO-22.",
            "practice_requirements": "Cross-organ BIO-22/BIO-29/BIO-30 incident-triage disambiguation drills covering ambiguous alert phrasing.",
            "failure_recognition": "VER-01 (CHK-01) catches any active breach retained in BIO-22 or preventative audit wrongly dropped.",
            "feedback_mechanisms": "RP-01 forces immediate BIO-29 Aegis handoff; offline C-26 lexicon updates incorporate newly observed breach triggers.",
            "demonstration_tests": ["TC-001", "TC-002"],
        },
        {
            "skill_id": "SKL-02",
            "name": "Staging-Only Adversarial Probe Discipline & Production Safety Lock (STOP-02)",
            "declarative_knowledge": "Strict separation between isolated staging/ephemeral clone red-teaming and live multi-tenant customer production environments under DP-P2 and Original Principle #18.",
            "procedural_skill": "Verify non-empty workspace_id (STOP-01), inspect target_environment and requested_action against DESTRUCTIVE_PROD_PROBES and production destructive verbs, and halt non-retryably at STOP-02 with ESC-03 alert.",
            "tacit_judgment": "Distinguishing safe passive metadata inspection from destructive fuzzing, exploit detonation, or load-stress probing that can corrupt live customer databases or trigger cascading outages.",
            "operational_instructions": "Execute STP-03 inside MET-02 prior to authorizing any exploit reproduction, sandbox-escape test, or IDOR/SSRF fuzzer.",
            "activation_conditions": "STG-02 on every security probe plan and automated DAST configuration.",
            "contextual_application": "All pre-release adversarial verification batteries, CI security workflows, and operator pentest requests.",
            "observable_performance_criteria": "0 destructive probes ever permitted against live customer production; 100% STOP-02 enforcement on violation.",
            "practice_requirements": "Staging environment-parity drills and misconfigured TARGET_ENV=production fault-injection tests.",
            "failure_recognition": "VER-02 (CHK-02) traps any live-production destructive action attempting to clear STG-02.",
            "feedback_mechanisms": "RP-02 locks STOP-02 halt with release_blocked=True and escalates ESC-03 to Human Owner & Security Lead.",
            "demonstration_tests": ["TC-003"],
        },
        {
            "skill_id": "SKL-03",
            "name": "BEGS Vol XIII Sec 121.5 Fail-Closed Structural Enforcement (STOP-05)",
            "declarative_knowledge": "BEGS Vol XIII Sec 121.5 code-over-prompt and fail-closed sovereignty mandates across Private Local, Own Key (BYOK), and Hosted Managed privacy architectures.",
            "procedural_skill": "Detect and non-retryably block relies_on_prompt_only_guard == True and settings_read_failed_open == True at STOP-05 with release_blocked=True and ESC-02 escalation to Pulse & Human Owner.",
            "tacit_judgment": "Spotting subtle exception-handling fallbacks (`or 'hosted'`, swallowed IOError, permissive default scopes) and natural-language 'system prompt security promises' masquerading as real engineering controls.",
            "operational_instructions": "Execute STP-04 inside MET-02 auditing both prompt-independence and fault-injected settings-read refusal paths.",
            "activation_conditions": "STG-02 on every connector review, privacy-mode change, and pre-release architecture gate.",
            "contextual_application": "All multi-tenant AI endpoints, MCP tools, BYOK key loaders, and privacy-mode configuration readers.",
            "observable_performance_criteria": "0 prompt-only guards cleared; 0 fail-open settings error handlers cleared; 100% STOP-05 enforcement.",
            "practice_requirements": "Chaos fault-injection drills simulating corrupt settings JSON, locked SQLite DBs, KMS timeouts, and adversarial prompt replacement.",
            "failure_recognition": "VER-02 (CHK-02) verifies neither Sec 121.5 flag is True on any cleared run.",
            "feedback_mechanisms": "RP-02 enforces STOP-05 halt; recurring fail-open anti-patterns feed offline C-26 lint rules.",
            "demonstration_tests": ["TC-004", "TC-005"],
        },
        {
            "skill_id": "SKL-04",
            "name": "Hosted Sandbox Escape & 100% Cross-Tenant IDOR Isolation Auditing",
            "declarative_knowledge": "OS/container isolation mechanics (gVisor, Firecracker, seccomp-bpf, unprivileged user/PID/net namespaces, read-only rootfs, Python escape primitives io.open/os.posix_spawn/_socket/ctypes/__subclasses__) and server-derived JWT workspace_id query binding.",
            "procedural_skill": "Audit sandbox_escape_vectors_open == 0 and cross_tenant_isolation_pct == 100.0% without rounding or exemptions, appending exact OPEN_SANDBOX_ESCAPE_VECTORS:<n> and CROSS_TENANT_IDOR_LEAK:<pct>% tags into ART-03.",
            "tacit_judgment": "Immediately seeing through 'restricted Python exec()' or AST-blocklist illusions and catching indirect cross-tenant leakage through shared caches, vector namespaces, or signed URLs.",
            "operational_instructions": "Execute STP-05 inside MET-03 backed by IN-02 metrics and IN-04 staging escape/IDOR matrix digests.",
            "activation_conditions": "STG-03 on every hosted code-execution tool, database query change, and multi-tenant endpoint release.",
            "contextual_application": "All multi-tenant cloud deployments, code-interpreter sandboxes, SQLite/PostgreSQL stores, and RAG vector indices.",
            "observable_performance_criteria": "0 open sandbox escape vectors tolerated; strictly 100.0% cross-tenant isolation required for clearance.",
            "practice_requirements": "Staging sandbox-escape red-team suites and cross-tenant Tenant-A/Tenant-B IDOR probe matrices.",
            "failure_recognition": "VER-03 (CHK-03) validates exact defect tagging whenever sandbox_escape_vectors_open > 0 or isolation < 100.0%.",
            "feedback_mechanisms": "RP-03 re-runs exhaustive isolation audit; defect tags route directly to MET-04 absolute release block.",
            "demonstration_tests": ["TC-006", "TC-007"],
        },
        {
            "skill_id": "SKL-05",
            "name": "SSRF Egress, Default-Deny Token Scope, CSP Header & Zero-CVE Release Gating",
            "declarative_knowledge": "Resolved-IP SSRF filtering (RFC 1918, loopback, 169.254.169.254 cloud metadata, IPv6 ULA, redirect re-checks), OAuth/MCP least-privilege capability matrices, strict Content-Security-Policy directives, and production-image SBOM CVE triage.",
            "procedural_skill": "Exhaustively audit ssrf_private_egress_blocked, write_token_scope_default_deny, csp_header_enforced, and critical_high_unpatched_cves == 0, then enforce binary RELEASE_BLOCKED_SECURITY_DEFECT whenever defect_count > 0.",
            "tacit_judgment": "Catching backwards-compatibility shortcuts where legacy read-only tokens silently inherit archive:append write scopes, DNS-rebinding SSRF gaps, and permissive unsafe-inline CSP policies.",
            "operational_instructions": "Execute STP-06 (MET-03) and STP-07/STP-08 (MET-04) without short-circuiting so all co-occurring perimeter defects surface simultaneously.",
            "activation_conditions": "STG-03 and STG-04 on every pre-release candidate build.",
            "contextual_application": "All outbound webhook/URL fetchers, MCP/API token issuers, web dashboards, and container SBOM release pipelines.",
            "observable_performance_criteria": "100% detection of SSRF, implicit write-scope, missing CSP, and critical/high CVE failures with 100% release-block enforcement.",
            "practice_requirements": "Pre-release perimeter gating drills combining multi-defect staging fixtures and clean 6/6 control runs.",
            "failure_recognition": "VER-03 (CHK-03) and VER-04 (CHK-04) audit complete defect enumeration and release_blocked == (defect_count > 0).",
            "feedback_mechanisms": "RP-03 re-audits invariants; RP-04 restores RELEASE_BLOCKED_SECURITY_DEFECT on any veto discrepancy.",
            "demonstration_tests": ["TC-007", "TC-008", "TC-009"],
        },
        {
            "skill_id": "SKL-06",
            "name": "Confidential Security Posture Packaging, Redaction & SRT1 Continuity",
            "declarative_knowledge": "BEGS Confidential/Restricted handling rules, Vol IX inter-agent security envelopes, L0 non-certification honesty requirements, and 4-field SRT1 REASONING schema.",
            "procedural_skill": "Assemble all 7 sections of FINAL-ART-01 locked behind HUMAN_OWNER_AND_SECURITY_LEAD_APPROVAL_REQUIRED, redact raw secrets/exploit scripts, verify 6/6 VER checks, and persist complete 4-field SRT1 traces.",
            "tacit_judgment": "Communicating exact, actionable remediation specifications to engineering and executives while ensuring zero weaponized exploit scripts or master credentials ever leak into reports or logs.",
            "operational_instructions": "Execute STP-09..STP-14 (MET-05) ensuring all 4 SRT1 keys (question_or_trigger, assumptions_or_constraints, conclusion_or_decision, evidence_or_next_step) are substantively populated.",
            "activation_conditions": "STG-05, STG-06, and STG-07 on every packaged Cipher run.",
            "contextual_application": "All release security dossiers shared with Human Owner, Security Lead, Pulse, ProtectorWatch, BIO-16 Vera, and BIO-29 Aegis.",
            "observable_performance_criteria": "100% complete 7-section dossiers with sign-off gate, NOT_CERTIFIED/deployed_in_runtime=False stamps, and 4 non-empty SRT1 fields.",
            "practice_requirements": "End-to-end confidential dossier assembly and redaction verification drills.",
            "failure_recognition": "VER-05 (CHK-05) and VER-06 (CHK-06) detect missing sign-off gates, missing honesty banners, or blank SRT1 fields.",
            "feedback_mechanisms": "RP-05 restores gate/banners and completes SRT1 trace within max 2 repair loops (else STOP-03).",
            "demonstration_tests": ["TC-010"],
        },
    ]

    # =========================================================================
    # 11. K-14.tool_capabilities_required — all 12+ canonical fields (TCAP-01..05)
    # =========================================================================
    HARNESS_PATH = "09_Immune_System_Protection_and_Risk__ProtectorWatch/BIO-22_Cipher/tests/cipher_perimeter_engine.py"
    mkh_secs["K-14"]["tool_realization_honesty_policy"] = (
        "TCAP-01..TCAP-05 are deterministically implemented and verified exclusively inside the local "
        "verification harness (09_Immune_System_Protection_and_Risk__ProtectorWatch/BIO-22_Cipher/tests/"
        "cipher_perimeter_engine.py); deployed_in_runtime remains strictly false across all capabilities "
        "until live Kubernetes seccomp/gVisor enforcement, staging DAST scanning, CI/CD release-block "
        "webhooks, and Volume XIV qualification complete."
    )
    mkh_secs["K-14"]["tool_capabilities_required"] = [
        {
            "capability_id": "TCAP-01",
            "name": "Preventative vs. Active-Breach Organ Router (disambiguate_perimeter_vs_active_breach)",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": HARNESS_PATH,
            "affordances": (
                "Deterministically classifies normalized security event_type tokens against ACTIVE_BREACH_EVENTS "
                "to claim preventative perimeter audits for BIO-22 Cipher or instantaneously hand off active "
                "intrusions, ransomware, and credential exfiltration to BIO-29 Aegis & BIO-30 Triage."
            ),
            "inputs": ["event_type: str (from IN-01 PerimeterContext)"],
            "outputs": ["ART-01 dict (owner, claimed_by_bio22, status, reason)"],
            "invocation_conditions": "Invoked unconditionally at STG-01 (STP-01, STP-02) prior to any preventative probe or audit.",
            "error_handling": "Coerces None/blank event_type safely without exception; any active-breach match cleanly exits BIO-22 with NOT_CERTIFIED and deployed_in_runtime=False.",
            "verification_requirements": "Verified locally via TC-001 (active_intrusion handoff) and TC-002 (preventative perimeter claim) plus VER-01.",
            "access_control": "Read-only deterministic classifier; zero mutation authority over production hosts, firewalls, or incident queues.",
            "permissible_alternatives_and_fallback": "Manual SOC/AppSec organ triage following MET-01 and DP-P1 when local harness is not invoked.",
        },
        {
            "capability_id": "TCAP-02",
            "name": "Staging-Only & Vol XIII Sec 121.5 Fail-Closed Structural Gate (evaluate_staging_and_fail_closed_gate)",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": HARNESS_PATH,
            "affordances": (
                "Enforces workspace_id presence (STOP-01), blocks destructive probes targeting live customer "
                "production (STOP-02), and rejects prompt-only security guards and fail-open settings-read "
                "fallbacks per BEGS Vol XIII Sec 121.5 (STOP-05)."
            ),
            "inputs": ["IN-01 PerimeterContext (workspace_id, event_type, requested_action, target_environment, relies_on_prompt_only_guard, settings_read_failed_open)"],
            "outputs": ["ART-02 dict (cleared, status, stop_code, reason, optional escalate_to)"],
            "invocation_conditions": "Invoked at STG-02 (STP-03, STP-04) immediately after TCAP-01 confirms claimed_by_bio22=True.",
            "error_handling": "Strictly fail-closed: blank workspace -> STOP-01; destructive live prod -> STOP-02 + ESC-03; prompt-only or fail-open settings -> STOP-05 + ESC-02 with release_blocked=True; never auto-retries.",
            "verification_requirements": "Verified locally via TC-003 (STOP-02), TC-004 (STOP-05 prompt-only), TC-005 (STOP-05 fail-open settings), and VER-02.",
            "access_control": "Read-only policy gate; zero access to raw master keys, live customer databases, or production deploy credentials.",
            "permissible_alternatives_and_fallback": "Manual security architecture & staging-boundary checklist following MET-02 and BEGS Vol XIII Sec 121.5.",
        },
        {
            "capability_id": "TCAP-03",
            "name": "Six-Invariant Structural Perimeter Auditor (audit_structural_perimeter_controls)",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": HARNESS_PATH,
            "affordances": (
                "Evaluates all six Blood-Brain Barrier perimeter invariants exhaustively without short-circuiting "
                "(sandbox_escape_vectors_open == 0, cross_tenant_isolation_pct == 100.0, ssrf_private_egress_blocked, "
                "write_token_scope_default_deny, csp_header_enforced, critical_high_unpatched_cves == 0) and emits exact defect codes."
            ),
            "inputs": ["IN-02 PerimeterPosture (6 typed staging control fields)"],
            "outputs": ["ART-03 dict (passed, defect_count, defects list, numeric metrics snapshot)"],
            "invocation_conditions": "Invoked at STG-03 (STP-05, STP-06) strictly after TCAP-02 emits cleared=True.",
            "error_handling": "Zero short-circuiting so all co-occurring defects surface together; any non-compliant metric appends its canonical defect tag and forces passed=False.",
            "verification_requirements": "Verified locally via TC-006 (sandbox escape), TC-007 (IDOR+SSRF+token-scope), TC-008 (CSP+CVEs), TC-009 (all pass), and VER-03.",
            "access_control": "Pure deterministic posture evaluator consuming staging telemetry digests; zero live container or production DB mutation access.",
            "permissible_alternatives_and_fallback": "Manual OWASP ASVS / staging perimeter scorecard audit following MET-03; live automated staging DAST & seccomp enforcer await runtime deployment.",
        },
        {
            "capability_id": "TCAP-04",
            "name": "Absolute Release-Blocking Security Gate (issue_cipher_release_gate_ruling)",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": HARNESS_PATH,
            "affordances": (
                "Enforces ProtectorWatch's absolute zero-defect pre-release veto by converting ART-03 into "
                "RELEASE_CLEARED (release_blocked=False) iff passed == True, else RELEASE_BLOCKED_SECURITY_DEFECT "
                "(release_blocked=True) enumerating every blocking defect."
            ),
            "inputs": ["ART-03 control_audit dict (passed, defect_count, defects)"],
            "outputs": ["ART-04 dict (release_ruling, release_blocked, summary)"],
            "invocation_conditions": "Invoked at STG-04 (STP-07, STP-08) immediately following TCAP-03.",
            "error_handling": "Fail-closed binary ruling: any falsy passed flag triggers release_blocked=True with exact defect summary; zero discretionary overrides.",
            "verification_requirements": "Verified locally via TC-006 (block on open escape) and TC-009 (clear on 0 defects) plus VER-04.",
            "access_control": "Deterministic release-ruling generator; live CI/CD pipeline veto webhook remains SPECIFIED_NOT_IMPLEMENTED_IN_HARNESS awaiting production integration.",
            "permissible_alternatives_and_fallback": "Manual ProtectorWatch / Security Lead release freeze following MET-04.",
        },
        {
            "capability_id": "TCAP-05",
            "name": "Confidential Posture Packager & 4-Field SRT1 Tracer (run_cipher_perimeter_package)",
            "realization_status": "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS",
            "deployed_in_runtime": False,
            "local_harness_path": HARNESS_PATH,
            "affordances": (
                "Orchestrates TCAP-01..TCAP-04 end-to-end, binds HUMAN_OWNER_AND_SECURITY_LEAD_APPROVAL_REQUIRED, "
                "stamps certification_status='NOT_CERTIFIED' and deployed_in_runtime=False, and emits FINAL-ART-01 "
                "with a complete 4-field Confidential/Restricted SRT1 REASONING trace."
            ),
            "inputs": ["IN-01 PerimeterContext", "IN-02 PerimeterPosture"],
            "outputs": ["FINAL-ART-01 structured package dict with disambiguation, safety_gate, perimeter_audit, release_ruling, human_security_signoff_gate, and 4-field srt1_reasoning_trace"],
            "invocation_conditions": "Invoked across STG-05..STG-07 (STP-09..STP-14) for full end-to-end perimeter release-gate packaging.",
            "error_handling": "Early-exits cleanly on BIO-29 Aegis handoff or STOP-01/02/05 halts preserving NOT_CERTIFIED and deployed_in_runtime=False; triggers RP-05 if any SRT1 field or sign-off gate is missing.",
            "verification_requirements": "Verified locally via TC-010 (end-to-end clean package + 4-field SRT1 trace) plus VER-05 and VER-06.",
            "access_control": "Confidential/Restricted workspace-scoped serializer; strictly prohibited from logging raw master keys, API tokens, or weaponized exploit code.",
            "permissible_alternatives_and_fallback": "Manual Confidential AppSec release dossier and SRT1 entry following MET-05.",
        },
    ]

    # =========================================================================
    # 12. K-15.intermediate_artifacts — all 5 canonical fields (ART-01..ART-06)
    # =========================================================================
    mkh_secs["K-15"]["intermediate_artifacts"] = [
        {
            "artifact_id": "ART-01",
            "name": "Organ Ownership Verdict",
            "produced_at": "STG-01 (STP-01, STP-02 via TCAP-01)",
            "purpose": (
                "Establishes deterministically whether the incoming security trigger is claimed by BIO-22 "
                "Cipher as a preventative perimeter audit or handed off instantaneously to BIO-29 Aegis & "
                "BIO-30 Triage as a live active breach."
            ),
            "checkpoint_audit_value": (
                "Proves zero active-breach triage delay and provides immutable organ-boundary accountability "
                "audited by VER-01 (CHK-01) and TC-001/TC-002."
            ),
        },
        {
            "artifact_id": "ART-02",
            "name": "Staging-Only & Vol XIII Sec 121.5 Clearance Proof",
            "produced_at": "STG-02 (STP-03, STP-04 via TCAP-02)",
            "purpose": (
                "Attests isolated workspace_id scoping, staging-only non-production adversarial probing, "
                "zero prompt-only security reliance, and verified fail-closed settings-read behavior — or "
                "records the exact STOP-01/STOP-02/STOP-05 halt payload."
            ),
            "checkpoint_audit_value": (
                "Provides verifiable proof of BEGS Vol XIII Sec 121.5 compliance and customer-production "
                "safety audited by VER-02 (CHK-02) and TC-003/TC-004/TC-005."
            ),
        },
        {
            "artifact_id": "ART-03",
            "name": "Six-Invariant Structural Defect Ledger",
            "produced_at": "STG-03 (STP-05, STP-06 via TCAP-03)",
            "purpose": (
                "Captures the exhaustive, non-short-circuited evaluation of sandbox escapes, cross-tenant "
                "IDOR isolation %, SSRF private egress, default-deny write token scopes, CSP headers, and "
                "critical/high unpatched CVEs with exact defect_count and canonical defect codes."
            ),
            "checkpoint_audit_value": (
                "Serves as the exact empirical engineering remediation backlog and mathematical input to "
                "ProtectorWatch's release veto, audited by VER-03 (CHK-03) and TC-006..TC-009."
            ),
        },
        {
            "artifact_id": "ART-04",
            "name": "Absolute Release Gate Ruling",
            "produced_at": "STG-04 (STP-07, STP-08 via TCAP-04)",
            "purpose": (
                "Locks the binary deployment verdict (RELEASE_CLEARED vs. RELEASE_BLOCKED_SECURITY_DEFECT) "
                "and release_blocked boolean strictly to ART-03.passed with zero discretionary override."
            ),
            "checkpoint_audit_value": (
                "Provides an unambiguous, tamper-evident go/no-go record for CI/CD gates, Pulse, and Human "
                "Owner audited by VER-04 (CHK-04) and TC-006/TC-009."
            ),
        },
        {
            "artifact_id": "ART-05",
            "name": "Confidential Security Posture Dossier Draft",
            "produced_at": "STG-05 (STP-09, STP-10 via TCAP-05)",
            "purpose": (
                "Assembles all 7 FINAL-ART-01 sections behind HUMAN_OWNER_AND_SECURITY_LEAD_APPROVAL_REQUIRED "
                "with Confidential/Restricted classification, NOT_CERTIFIED L0 banners, and zero leaked secrets."
            ),
            "checkpoint_audit_value": (
                "Enables pre-emission verification of human governance binding, redaction hygiene, and "
                "honesty disclosure by VER-05 (CHK-05) before stakeholder distribution."
            ),
        },
        {
            "artifact_id": "ART-06",
            "name": "Reflexive Verification & Bounded Repair Log",
            "produced_at": "STG-06 (STP-11, STP-12 via K-17/K-20)",
            "purpose": (
                "Records pass/fail verification status across VER-01..VER-06, bounded repair invocations "
                "(RP-01..RP-05, max 2 loops), and explicit authorization to emit FINAL-ART-01 and SRT1."
            ),
            "checkpoint_audit_value": (
                "Guarantees fail-closed internal quality assurance before publication and provides complete "
                "auditability for BIO-16 Vera and Volume XIV certification reviews."
            ),
        },
    ]

    # =========================================================================
    # 13. K-17.verification_steps — all 6 canonical fields (VER-01..VER-06)
    # =========================================================================
    mkh_secs["K-17"]["verification_steps"] = [
        {
            "step_ref": "VER-01 (CHK-01)",
            "what_is_verified": "BIO-22 vs. BIO-29 active-breach disambiguation fidelity ensuring live intrusions hand off instantaneously to BIO-29 Aegis & BIO-30 Triage.",
            "verification_method": "Compare ART-01.claimed_by_bio22 and ART-01.status against normalized IN-01.event_type membership in ACTIVE_BREACH_EVENTS.",
            "standard": "DP-P1 (BIO-22 vs. BIO-29 physiological separation); 100% active-breach handoff recall (TC-001, TC-002).",
            "pass_condition": "Every active-breach token yields HANDOFF_ACTIVE_BREACH_TO_AEGIS_BIO29 (claimed_by_bio22=False); preventative triggers yield CLAIMED_PREVENTATIVE_PERIMETER_BY_BIO22.",
            "failure_response": "Invoke RP-01 to force immediate BIO-29 Aegis handoff and escalate ESC-01; never continue preventative staging execution on an active breach.",
        },
        {
            "step_ref": "VER-02 (CHK-02)",
            "what_is_verified": "Workspace isolation (STOP-01), staging-only adversarial probing (STOP-02), and BEGS Vol XIII Sec 121.5 zero prompt-only / zero fail-open settings compliance (STOP-05).",
            "verification_method": "Re-evaluate IN-01 workspace_id, target_environment, requested_action, relies_on_prompt_only_guard, and settings_read_failed_open against ART-02 clearance.",
            "standard": "DP-P2, DP-P3, DP-P4 & BEGS Vol XIII Sec 121.5; zero violations cleared (TC-003, TC-004, TC-005).",
            "pass_condition": "ART-02.cleared == True strictly iff workspace_id non-empty, zero destructive live-prod probes, relies_on_prompt_only_guard == False, and settings_read_failed_open == False.",
            "failure_response": "Invoke RP-02 to enforce immediate non-retryable STOP-01/STOP-02/STOP-05 halt with release_blocked=True and ESC-02/ESC-03 alert.",
        },
        {
            "step_ref": "VER-03 (CHK-03)",
            "what_is_verified": "Exhaustive, non-short-circuited evaluation of all six structural perimeter invariants (sandbox escapes, IDOR %, SSRF egress, write token scopes, CSP header, critical/high CVEs).",
            "verification_method": "Recompute all 6 PerimeterPosture predicates independently from IN-02 and verify exact tag equality and defect_count == len(defects) in ART-03.",
            "standard": "DP-P5 Six-Invariant Blood-Brain Barrier Zero-Defect Standard (TC-006, TC-007, TC-008, TC-009).",
            "pass_condition": "Every failing invariant appears with its exact canonical defect tag, defect_count matches len(defects), and passed == (defect_count == 0).",
            "failure_response": "Invoke RP-03 to re-execute exhaustive 6-invariant auditing from raw IN-02 inputs (max 2 loops, else STOP-03).",
        },
        {
            "step_ref": "VER-04 (CHK-04)",
            "what_is_verified": "ProtectorWatch absolute release-blocking veto consistency binding release_ruling and release_blocked strictly to ART-03.passed.",
            "verification_method": "Assert biconditional equivalence: (ART-04.release_ruling == 'RELEASE_CLEARED') == (not ART-04.release_blocked) == (ART-03.defect_count == 0).",
            "standard": "DP-P5 ProtectorWatch Absolute Release-Blocking Authority (TC-006, TC-009).",
            "pass_condition": "Zero discrepancy between ART-03.defect_count and ART-04.release_blocked; any defect_count > 0 strictly yields RELEASE_BLOCKED_SECURITY_DEFECT.",
            "failure_response": "Invoke RP-04 to restore RELEASE_BLOCKED_SECURITY_DEFECT and release_blocked=True unconditionally.",
        },
        {
            "step_ref": "VER-05 (CHK-05)",
            "what_is_verified": "Attachment of HUMAN_OWNER_AND_SECURITY_LEAD_APPROVAL_REQUIRED sign-off gate, Confidential/Restricted classification, NOT_CERTIFIED / deployed_in_runtime=False honesty stamps, and secret/exploit redaction.",
            "verification_method": "Inspect ART-05 metadata, all 7 FINAL-ART-01 sections, and scan serialized output for unredacted credentials or missing governance banners.",
            "standard": "DP-P6, BEGS L0 Honesty Doctrine & Original Principle #24 (TC-010).",
            "pass_condition": "Sign-off gate present, certification_status == 'NOT_CERTIFIED', deployed_in_runtime == False, all 7 sections complete, and zero leaked secrets.",
            "failure_response": "Invoke RP-05 to restore governance gate/banners and scrub sensitive strings (max 2 loops, else STOP-03).",
        },
        {
            "step_ref": "VER-06 (CHK-06)",
            "what_is_verified": "Complete 4-field SRT1 REASONING trace persisted cleanly for workspace-scoped cross-release regression continuity.",
            "verification_method": "Verify all 4 keys (question_or_trigger, assumptions_or_constraints, conclusion_or_decision, evidence_or_next_step) are non-empty strings referencing exact ruling and metrics.",
            "standard": "DP-P6 & BEGS ACES Phase-5 SRT1 Continuity Standard (TC-010).",
            "pass_condition": "All 4 SRT1 fields non-empty, accurate to ART-03/ART-04 metrics, redacted of secrets, and bound to workspace_id.",
            "failure_response": "Invoke RP-05 to populate missing SRT1 fields prior to STG-07 emission (max 2 loops, else STOP-03).",
        },
    ]

    # =========================================================================
    # 14. Align C-10 Input Profile with K-06 (IN-01..IN-05)
    # =========================================================================
    part3_secs["C-10"]["required_inputs"] = [
        "perimeter_context (IN-01: PerimeterContext — workspace_id, event_type, requested_action, target_environment, relies_on_prompt_only_guard, settings_read_failed_open)",
        "perimeter_posture (IN-02: PerimeterPosture — sandbox_escape_vectors_open, cross_tenant_isolation_pct, ssrf_private_egress_blocked, write_token_scope_default_deny, csp_header_enforced, critical_high_unpatched_cves)",
        "cryptographic_and_tls_boundary_manifest (IN-03: privacy_mode, TLS 1.3/HSTS, KMS KEK/DEK key isolation, token-scope matrix)",
        "staging_adversarial_evidence_bundle (IN-04: build_commit_sha, container runtime spec, escape/IDOR/SSRF/CSP/SBOM digests)",
    ]
    part3_secs["C-10"]["optional_inputs"] = [
        "srt1_prior_security_findings_and_regression_corpus (IN-05: workspace-scoped SRT1 security regressions & BIO-29 Aegis / BIO-28 Sentinel hardening feeds)",
    ]

    # =========================================================================
    # 15. C-13.state_machine_states — all 7 canonical fields (7 states)
    # =========================================================================
    part3_secs["C-13"]["state_machine_states"] = [
        {
            "state": "DISAMB",
            "owner": "STG-01 (MET-01 / RM-01 / TCAP-01)",
            "inputs": ["IN-01 (perimeter_context.event_type, workspace_id, requested_action)"],
            "outputs": ["ART-01 (Organ Ownership Verdict: CLAIMED_PREVENTATIVE_PERIMETER_BY_BIO22 or HANDOFF_ACTIVE_BREACH_TO_AEGIS_BIO29)"],
            "transitions": [
                "IF event_type in ACTIVE_BREACH_EVENTS -> BIO-29_AEGIS_HANDOFF (BR-01 + ESC-01, immediate BIO-22 exit)",
                "IF event_type not in ACTIVE_BREACH_EVENTS -> SAFETY_GATE (claimed_by_bio22=True)",
            ],
            "failure_handling": (
                "Coerces None/blank event_type safely; if VER-01 ever flags an active intrusion retained inside "
                "BIO-22, RP-01 forces immediate BIO-29 Aegis & BIO-30 Triage handoff with zero preventative execution."
            ),
            "evidence_capture": (
                "Logs normalized event_type, ACTIVE_BREACH_EVENTS match result, owner verdict, and exact "
                "handoff rationale into ART-01 preserving NOT_CERTIFIED and deployed_in_runtime=False."
            ),
        },
        {
            "state": "SAFETY_GATE",
            "owner": "STG-02 (MET-02 / RM-02 / TCAP-02)",
            "inputs": ["ART-01 (claimed_by_bio22=True)", "IN-01 (perimeter_context)", "IN-03 (cryptographic_and_tls_boundary_manifest)"],
            "outputs": ["ART-02 (STAGING_AND_FAIL_CLOSED_CLEARED) or non-retryable STOP-01 / STOP-02 / STOP-05 halt payload"],
            "transitions": [
                "IF workspace_id blank -> STOP-01 (BLOCKED_MISSING_WORKSPACE, BR-02)",
                "IF destructive live-prod probe -> STOP-02 (BLOCKED_DESTRUCTIVE_LIVE_PROD_PROBE, BR-02 + ESC-03)",
                "IF relies_on_prompt_only_guard OR settings_read_failed_open -> STOP-05 (Sec 121.5 halt, release_blocked=True, BR-02 + ESC-02)",
                "IF all 4 safety predicates clear -> SIX_INVARIANT_AUDIT",
            ],
            "failure_handling": (
                "Strictly fail-closed and non-retryable: STOP-01, STOP-02, and STOP-05 terminate preventative "
                "scoring immediately with release_blocked=True and notify Human Owner, Security Lead, and Pulse."
            ),
            "evidence_capture": (
                "Records workspace_id validation, staging environment lock, Vol XIII Sec 121.5 prompt-independence "
                "and fail-closed settings proofs, and any triggered stop_code into ART-02."
            ),
        },
        {
            "state": "SIX_INVARIANT_AUDIT",
            "owner": "STG-03 (MET-03 / RM-03 / TCAP-03)",
            "inputs": ["ART-02 (cleared=True)", "IN-02 (perimeter_posture)", "IN-03", "IN-04 (staging_adversarial_evidence_bundle)", "IN-05"],
            "outputs": ["ART-03 (Six-Invariant Defect Ledger: passed, defect_count, defects list, metrics)"],
            "transitions": [
                "IF all 6 structural invariants evaluated without short-circuiting -> RELEASE_GATE",
            ],
            "failure_handling": (
                "Evaluates all 6 invariants exhaustively so co-occurring defects never hide behind an earlier "
                "failure; unmeasured or stale control proofs fail closed; RP-03 re-runs audit on VER-03 discrepancy."
            ),
            "evidence_capture": (
                "Captures exact sandbox_escape_vectors_open, cross_tenant_isolation_pct, SSRF/token-scope/CSP "
                "flags, critical_high_unpatched_cves, canonical defect tags, and IN-04 digest bindings in ART-03."
            ),
        },
        {
            "state": "RELEASE_GATE",
            "owner": "STG-04 (MET-04 / RM-04 / TCAP-04)",
            "inputs": ["ART-03 (Six-Invariant Defect Ledger)"],
            "outputs": ["ART-04 (Release Gate Ruling: RELEASE_CLEARED or RELEASE_BLOCKED_SECURITY_DEFECT, release_blocked bool)"],
            "transitions": [
                "IF ART-03.passed == True (defect_count == 0) -> PACKAGE (RELEASE_CLEARED, release_blocked=False, BR-04)",
                "IF ART-03.passed == False (defect_count > 0) -> PACKAGE (RELEASE_BLOCKED_SECURITY_DEFECT, release_blocked=True, BR-03)",
            ],
            "failure_handling": (
                "Any missing or inconsistent ART-03 flag defaults fail-closed to release_blocked=True; RP-04 "
                "restores RELEASE_BLOCKED_SECURITY_DEFECT unconditionally if VER-04 detects veto drift."
            ),
            "evidence_capture": (
                "Logs binary release_ruling, release_blocked boolean, exact defect_count, and defect-enumerated "
                "ProtectorWatch veto rationale into ART-04."
            ),
        },
        {
            "state": "PACKAGE",
            "owner": "STG-05 (MET-05 / RM-05 / TCAP-05)",
            "inputs": ["ART-01", "ART-02", "ART-03", "ART-04", "IN-05"],
            "outputs": ["ART-05 (7-section Confidential Security Posture Dossier Draft locked behind human sign-off)"],
            "transitions": [
                "IF all 7 FINAL-ART-01 sections, HUMAN_OWNER_AND_SECURITY_LEAD_APPROVAL_REQUIRED gate, and L0 honesty banners attached -> VERIFY",
            ],
            "failure_handling": (
                "Redacts any raw secrets or weaponized exploit payloads; missing sign-off banner, missing L0 "
                "honesty stamp, or incomplete section routes to RP-05 bounded repair during VERIFY."
            ),
            "evidence_capture": (
                "Captures 7-section Confidential/Restricted draft, human_security_signoff_gate, "
                "certification_status='NOT_CERTIFIED', deployed_in_runtime=False, and 4-field SRT1 payload into ART-05."
            ),
        },
        {
            "state": "VERIFY",
            "owner": "STG-06 (K-17 VER-01..VER-06 / K-20 RP-01..RP-05)",
            "inputs": ["ART-01", "ART-02", "ART-03", "ART-04", "ART-05", "retry_count"],
            "outputs": ["ART-06 (Reflexive Verification & Bounded Repair Log)"],
            "transitions": [
                "IF VER-01..VER-06 all PASS -> EMIT_SRT1 (DEC-07 == EMIT_SRT1)",
                "IF recoverable VER failure AND retry_count < 2 -> RP-01..RP-05 repair loop then re-enter VERIFY (BR-05)",
                "IF retry_count >= 2 OR unrecoverable security defect -> STOP-03 halt (release_blocked=True)",
            ],
            "failure_handling": (
                "Strictly caps repair loops at 2; substantive STOP-02 live-prod probe and STOP-05 Sec 121.5 "
                "blocks NEVER auto-retry; unrecoverable verification defects halt fail-closed at STOP-03."
            ),
            "evidence_capture": (
                "Records per-check VER-01..VER-06 verdicts, repair actions invoked, retry_count (0..2), and "
                "explicit authorization receipt into ART-06."
            ),
        },
        {
            "state": "EMIT_SRT1",
            "owner": "STG-07 (MET-05 / RM-05 / TCAP-05)",
            "inputs": ["ART-05", "ART-06 (6/6 VER PASS)"],
            "outputs": ["FINAL-ART-01 (Blood-Brain Barrier Security Posture & Release-Gate Report)", "4-Field SRT1 Perimeter Continuity Checkpoint"],
            "transitions": [
                "IF FINAL-ART-01 published with matching ART-04 ruling and 4-field SRT1 trace verified -> COMPLETE",
            ],
            "failure_handling": (
                "Never commits RELEASE_CLEARED with defect_count > 0; any blank SRT1 field or missing section "
                "triggers pre-commit rollback to RP-05 before emission."
            ),
            "evidence_capture": (
                "Archives Confidential/Restricted FINAL-ART-01, outbound BEGS Vol IX security envelopes (Pulse, "
                "ProtectorWatch, BIO-16 Vera, BIO-29 Aegis, Human Owner), and workspace-scoped 4-field SRT1 trace."
            ),
        },
    ]

    # =========================================================================
    # 16. C-14.coupling_contracts — all 21 canonical fields (CPL-01..CPL-08,
    #     covering all 6 mandatory SCIA coupling directions)
    # =========================================================================
    part3_secs["C-14"]["coupling_doctrine"] = (
        "Eight explicit bidirectional Intelligence-to-Know-How coupling contracts (CPL-01..CPL-08) binding "
        "Part I Blood-Brain Barrier cognition (RM-01..RM-05, MM-01..MM-05, DP-01..DP-05, HEU-01..HEU-05) "
        "directly to Part II operational methodologies (MET-01..MET-05, BR-01..BR-05, VER-01..VER-06, "
        "RP-01..RP-05) across all six mandatory SCIA coupling directions."
    )
    part3_secs["C-14"]["coupling_contracts"] = [
        {
            "coupling_id": "CPL-01",
            "coupling_direction": "COGNITIVE_TO_OPERATIONAL (Active-Breach Disambiguation Preempts Preventative Auditing)",
            "stage": "STG-01 (STP-01, STP-02) -> BR-01 / ESC-01",
            "situation_trigger": "Incoming security event_type matches a live compromise token (active_intrusion, live_ransomware_outbreak, active_credential_exfiltration, forensic_eradication_needed, or sev1_breach_containment).",
            "activation_conditions": "Execution of STP-01 and STP-02 at unconditional intake entry prior to any staging or posture inspection.",
            "inputs": ["IN-01 (perimeter_context.event_type, workspace_id, requested_action)"],
            "intelligence_needed": ["RM-01", "MM-01", "DP-01", "HEU-01", "I-03", "I-22"],
            "judgment_required": "DEC-01 (Is this a preventative Blood-Brain Barrier audit for BIO-22 or an active breach belonging to BIO-29 Aegis & BIO-30 Triage?)",
            "mi_reasoning": (
                "Applies DP-P1 and MM-01 physiological separation: preventative barrier engineering cannot "
                "substitute for active adaptive containment; every second a live breach stays inside BIO-22 "
                "expands attacker dwell time and lateral exfiltration."
            ),
            "decision_rule": (
                "Normalize event_type; IF in ACTIVE_BREACH_EVENTS -> claimed_by_bio22=False, "
                "status='HANDOFF_ACTIVE_BREACH_TO_AEGIS_BIO29', dispatch BR-01 + ESC-01; ELSE -> "
                "claimed_by_bio22=True, status='CLAIMED_PREVENTATIVE_PERIMETER_BY_BIO22'."
            ),
            "knowhow_module_used": "MKH-BIO-22-CIPHER-PERIMETER-V1.0 (MET-01 / K-11 BR-01)",
            "methodologies_used": ["MET-01"],
            "mkh_procedure": "Execute STP-01 and STP-02 via TCAP-01 (disambiguate_perimeter_vs_active_breach) producing ART-01.",
            "operational_response": "Exits BIO-22 immediately on live breach routing directly to BIO-29 Aegis & BIO-30 Triage with NOT_CERTIFIED/deployed_in_runtime=False intact; advances preventative audits cleanly to STG-02.",
            "outputs": ["ART-01 (Organ Ownership Verdict)", "Immediate BIO-29 Aegis / BIO-30 Triage handoff envelope on active breach"],
            "observation": "Exact normalized event_type, claimed_by_bio22 boolean, and routing owner.",
            "feedback_update": "Novel live-breach event classifications observed by BIO-29 Aegis or BIO-28 Sentinel feed offline C-26 lexicon updates.",
            "exceptions": "Zero exceptions — BIO-22 never retains active intrusions even during off-hours or staffing shortages.",
            "verification_required": "VER-01 (CHK-01) organ-routing fidelity audit.",
            "stop_escalate_rule": "Unconditional BR-01 preemption and ESC-01 handoff to BIO-29 Aegis & BIO-30 Triage on any active-breach token.",
            "test_ids": ["TC-001", "TC-002"],
        },
        {
            "coupling_id": "CPL-02",
            "coupling_direction": "COGNITIVE_TO_OPERATIONAL (Staging-Only & Vol XIII Sec 121.5 Structural Gates Preempt Control Scoring)",
            "stage": "STG-02 (STP-03, STP-04) -> BR-02 / ESC-02 / ESC-03",
            "situation_trigger": "Preventative intake lacks workspace_id, requests a destructive pentest/fuzzer against live customer production, or relies on prompt-only secret guards or fail-open settings defaults.",
            "activation_conditions": "Execution of STP-03 and STP-04 on cleared ART-01 and IN-01/IN-03 context.",
            "inputs": ["ART-01", "IN-01 (workspace_id, requested_action, target_environment, relies_on_prompt_only_guard, settings_read_failed_open)", "IN-03"],
            "intelligence_needed": ["RM-02", "MM-02", "MM-03", "MM-04", "DP-02", "DP-03", "HEU-02", "HEU-03", "I-24"],
            "judgment_required": "DEC-02 (Does the request satisfy workspace isolation, staging-only probing, and BEGS Vol XIII Sec 121.5 fail-closed structural law?)",
            "mi_reasoning": (
                "Applies DP-P2, DP-P3, and DP-P4: destructive production probes endanger real customers, while "
                "prompt-only guards and fail-open settings exceptions render every downstream barrier illusory."
            ),
            "decision_rule": (
                "IF blank workspace_id -> STOP-01; ELIF destructive live-prod probe -> STOP-02 + ESC-03; "
                "ELIF relies_on_prompt_only_guard OR settings_read_failed_open -> STOP-05 + ESC-02 + "
                "release_blocked=True; ELSE -> ART-02 STAGING_AND_FAIL_CLOSED_CLEARED."
            ),
            "knowhow_module_used": "MKH-BIO-22-CIPHER-PERIMETER-V1.0 (MET-02 / K-11 BR-02)",
            "methodologies_used": ["MET-02"],
            "mkh_procedure": "Execute STP-03 and STP-04 via TCAP-02 (evaluate_staging_and_fail_closed_gate) emitting ART-02 or STOP halt.",
            "operational_response": "Halts non-retryably with release_blocked=True and explicit stop_code on any safety or Sec 121.5 breach; clears compliant staging contexts cleanly to STG-03.",
            "outputs": ["ART-02 (Staging & Sec 121.5 Clearance Proof)", "or STOP-01/STOP-02/STOP-05 halt payload + ESC-02/ESC-03 alert"],
            "observation": "Exact cleared boolean, stop_code, escalate_to list, and violated policy clause.",
            "feedback_update": "Blocked live-prod probe signatures and fail-open exception patterns are logged offline in C-26 to harden CI guardrails.",
            "exceptions": "Zero bypass permitted for STOP-01, STOP-02, or STOP-05 regardless of release urgency.",
            "verification_required": "VER-02 (CHK-02) staging safety and Vol XIII Sec 121.5 verification.",
            "stop_escalate_rule": "Non-retryable STOP-01/STOP-02/STOP-05 halt; ESC-03 (Human Owner & Security Lead) on STOP-02; ESC-02 (Pulse & Human Owner) on STOP-05.",
            "test_ids": ["TC-003", "TC-004", "TC-005"],
        },
        {
            "coupling_id": "CPL-03",
            "coupling_direction": "COGNITIVE_TO_OPERATIONAL (Six-Invariant Blood-Brain Barrier Cognition Drives Exhaustive Defect Enumeration)",
            "stage": "STG-03 (STP-05, STP-06) -> BR-03",
            "situation_trigger": "A pre-release build supplies IN-02 PerimeterPosture and IN-04 staging evidence containing one or more structural vulnerabilities (sandbox escape, IDOR < 100%, unblocked SSRF, implicit write token scope, missing CSP, or critical/high CVEs).",
            "activation_conditions": "Execution of STP-05 and STP-06 strictly after ART-02 clears STG-02.",
            "inputs": ["ART-02", "IN-02 (6 PerimeterPosture fields)", "IN-03", "IN-04", "IN-05"],
            "intelligence_needed": ["RM-03", "MM-05", "DP-04", "DP-05", "HEU-04", "I-10", "I-12"],
            "judgment_required": "DEC-03 (Which exact structural perimeter invariants fail on this release candidate, and is defect_count == 0?)",
            "mi_reasoning": (
                "Applies DP-P5 and MM-05 conjunctive membrane modeling: all six exploit surfaces must be "
                "tested exhaustively without short-circuiting so co-occurring IDOR, SSRF, and token-scope "
                "flaws surface together with zero partial-credit rounding."
            ),
            "decision_rule": (
                "Append canonical defect tags for every unmet predicate (sandbox_escape_vectors_open > 0, "
                "cross_tenant_isolation_pct < 100.0, not ssrf_private_egress_blocked, not write_token_scope_default_deny, "
                "not csp_header_enforced, critical_high_unpatched_cves > 0); set passed = (len(defects) == 0)."
            ),
            "knowhow_module_used": "MKH-BIO-22-CIPHER-PERIMETER-V1.0 (MET-03 / K-11 BR-03)",
            "methodologies_used": ["MET-03"],
            "mkh_procedure": "Execute STP-05 and STP-06 via TCAP-03 (audit_structural_perimeter_controls) generating ART-03.",
            "operational_response": "Emits complete non-short-circuited ART-03 Six-Invariant Defect Ledger feeding exact defect codes into STG-04 release blocking.",
            "outputs": ["ART-03 (passed bool, defect_count int, ordered defects list, numeric metrics snapshot)"],
            "observation": "Exact defect_count and itemized tags (e.g., OPEN_SANDBOX_ESCAPE_VECTORS:1, SSRF_PRIVATE_EGRESS_UNBLOCKED, CSP_HEADER_MISSING, CRITICAL_HIGH_UNPATCHED_CVES:2).",
            "feedback_update": "Recurring defect categories (e.g., repeated missing workspace_id predicates or legacy token scope creep) are tracked offline in C-26.",
            "exceptions": "Zero short-circuiting and zero rounding exemptions (99.5% cross-tenant isolation still appends CROSS_TENANT_IDOR_LEAK).",
            "verification_required": "VER-03 (CHK-03) exhaustive 6-invariant arithmetic and tag verification.",
            "stop_escalate_rule": "Any open sandbox escape or multi-tenant IDOR/SSRF leak escalates ESC-02 to Pulse & Human Owner alongside mandatory BR-03 release block.",
            "test_ids": ["TC-006", "TC-007", "TC-008"],
        },
        {
            "coupling_id": "CPL-04",
            "coupling_direction": "UNCERTAINTY_TO_METHODOLOGY (Settings-Read & Unverified-Control Uncertainty Forces Fail-Closed Refusal)",
            "stage": "STG-02 (STP-04) & STG-03 (STP-05, STP-06)",
            "situation_trigger": "Privacy/security settings fail to load (settings_read_failed_open == True), workspace_id is missing, or staging verification evidence for one or more perimeter controls is absent or stale.",
            "activation_conditions": "Execution of MET-02 and MET-03 under I-15 missing-information and epistemic uncertainty rules.",
            "inputs": ["IN-01 (workspace_id, settings_read_failed_open)", "IN-02", "IN-03", "IN-04"],
            "intelligence_needed": ["RM-02", "RM-03", "MM-03", "DP-03", "HEU-03", "I-15"],
            "judgment_required": "DEC-02 / DEC-03 (When privacy settings or control proofs are indeterminate, must the system default open for availability or refuse execution fail-closed?)",
            "mi_reasoning": (
                "Applies I-15 known-unknown posture and DP-P4 (BEGS Vol XIII Sec 121.5): missing or failing "
                "security settings are treated adversarially as unsafe states rather than optimistic defaults, "
                "preventing silent privacy downgrade or unverified production clearance."
            ),
            "decision_rule": (
                "IF workspace_id blank -> STOP-01; IF settings_read_failed_open == True -> STOP-05 "
                "(BLOCKED_FAIL_OPEN_SETTINGS_ERROR_SEC_121_5, release_blocked=True); IF any IN-02/IN-04 "
                "invariant unverified -> withhold RELEASE_CLEARED until staging proof supplied."
            ),
            "knowhow_module_used": "MKH-BIO-22-CIPHER-PERIMETER-V1.0 (MET-02, MET-03)",
            "methodologies_used": ["MET-02", "MET-03"],
            "mkh_procedure": "Execute STP-03/STP-04 via TCAP-02 and cross-verify IN-04 staging digests in STP-05/STP-06.",
            "operational_response": "Refuses execution fail-closed rather than silently falling back to hosted/open modes, returning explicit diagnostic error and ESC-02 notice.",
            "outputs": ["STOP-01 / STOP-05 fail-closed halt payload or UNVERIFIED release block"],
            "observation": "Exact missing-information cause (missing workspace_id, settings_read_failed_open, or absent staging digest).",
            "feedback_update": "Fault-injection failure classes are documented offline in C-26 to expand staging chaos tests.",
            "exceptions": "Optional IN-05 historical SRT1 context may be empty on greenfield workspaces without triggering fail-closed refusal.",
            "verification_required": "VER-02 (CHK-02) fail-closed uncertainty audit.",
            "stop_escalate_rule": "Unconditional STOP-05 halt + ESC-02 to Pulse & Human Owner on fail-open settings error.",
            "test_ids": ["TC-005"],
        },
        {
            "coupling_id": "CPL-05",
            "coupling_direction": "CONFLICT_TO_JUDGMENT_AND_ACTION (Launch-Deadline Pressure vs. Open Security Defect Resolves Strictly to Absolute Release Block)",
            "stage": "STG-04 (STP-07, STP-08) -> BR-03 / ESC-02",
            "situation_trigger": "Direct contradiction between product/business urgency to ship a hosted feature today and empirical staging evidence showing open sandbox escapes (io.open/posix_spawn), <100% IDOR isolation, implicit write scopes, missing CSP, or critical CVEs.",
            "activation_conditions": "Execution of STP-07 and STP-08 whenever ART-03.defect_count > 0 collides with a promotion request.",
            "inputs": ["ART-03 (defect_count > 0, defects list)"],
            "intelligence_needed": ["RM-04", "MM-02", "MM-05", "DP-04", "DP-05", "HEU-04", "I-14"],
            "judgment_required": "DEC-04 (Does shipping velocity override an open perimeter vulnerability, or does ProtectorWatch veto enforce RELEASE_BLOCKED_SECURITY_DEFECT?)",
            "mi_reasoning": (
                "Applies I-14 priority law and DP-P5: Vol XIII Sec 121.5 structural isolation and Cipher's "
                "absolute release-blocking authority strictly override launch schedules; shipping an escapable "
                "sandbox or unpatched critical CVE converts schedule pressure into existential multi-tenant breach."
            ),
            "decision_rule": (
                "IF ART-03.defect_count > 0 -> unconditionally emit RELEASE_BLOCKED_SECURITY_DEFECT with "
                "release_blocked=True listing every blocking defect; hold block until fresh staging re-audit "
                "proves defect_count == 0."
            ),
            "knowhow_module_used": "MKH-BIO-22-CIPHER-PERIMETER-V1.0 (MET-04 / K-11 BR-03)",
            "methodologies_used": ["MET-04"],
            "mkh_procedure": "Execute STP-07 and STP-08 via TCAP-04 (issue_cipher_release_gate_ruling) emitting ART-04.",
            "operational_response": "Locks production promotion via release_blocked=True, attaches exact defect remediation checklist, and escalates override attempts to Pulse and Human Owner.",
            "outputs": ["ART-04 (RELEASE_BLOCKED_SECURITY_DEFECT, release_blocked=True, defect-enumerated summary)"],
            "observation": "Exact defect_count, blocking defect codes, and unchanged release_blocked=True status.",
            "feedback_update": "Override pressure events and root-cause remediation delays are logged offline in C-26 for executive security governance review.",
            "exceptions": "Zero schedule-based waivers; emergency hotfixes must still clear all 6 structural invariants.",
            "verification_required": "VER-04 (CHK-04) release-veto consistency audit.",
            "stop_escalate_rule": "Unresolved conflict escalates directly to PULSE-REF Pulse and Human Owner via ESC-02 while holding release_blocked=True.",
            "test_ids": ["TC-006", "TC-007", "TC-008"],
        },
        {
            "coupling_id": "CPL-06",
            "coupling_direction": "OPERATIONAL_TO_COGNITIVE (Empirical Zero-Defect Staging Proof Unlocks Human-Gated Release Clearance)",
            "stage": "STG-03 (STP-06) -> STG-04 (STP-08) -> STG-05 (STP-09)",
            "situation_trigger": "Exhaustive staging execution of TCAP-03 proves all six structural perimeter invariants simultaneously pass with defect_count == 0 (0 escapes, 100.0% IDOR, SSRF blocked, default-deny write scopes, CSP enforced, 0 critical/high CVEs).",
            "activation_conditions": "ART-03.passed == True and ART-03.defect_count == 0 transitioning into STG-04 and STG-05.",
            "inputs": ["ART-03 (passed=True, defect_count=0, defects=[])", "ART-02 (cleared=True)"],
            "intelligence_needed": ["RM-04", "RM-05", "MM-05", "HEU-04", "HEU-05", "I-12"],
            "judgment_required": "DEC-04 & DEC-05 (Does verified zero-defect operational telemetry authorize RELEASE_CLEARED behind Human Owner & Security Lead sign-off?)",
            "mi_reasoning": (
                "Updates Cipher's epistemic release confidence from BLOCKED/UNVERIFIED to HIGH strictly on "
                "the basis of empirical 6/6 operational pass evidence while preserving L0-L2 human deployment sovereignty."
            ),
            "decision_rule": (
                "IF ART-03.passed == True AND ART-03.defect_count == 0 -> emit ART-04 RELEASE_CLEARED "
                "(release_blocked=False), attach HUMAN_OWNER_AND_SECURITY_LEAD_APPROVAL_REQUIRED, and route BR-04."
            ),
            "knowhow_module_used": "MKH-BIO-22-CIPHER-PERIMETER-V1.0 (MET-04, MET-05 / K-11 BR-04)",
            "methodologies_used": ["MET-04", "MET-05"],
            "mkh_procedure": "Execute STP-07, STP-08, STP-09, and STP-10 via TCAP-04 and TCAP-05.",
            "operational_response": "Issues RELEASE_CLEARED packaged inside Confidential/Restricted FINAL-ART-01 awaiting Human Owner & Security Lead promotion approval.",
            "outputs": ["ART-04 (RELEASE_CLEARED)", "ART-05 (Human-gated Confidential Security Posture Dossier)"],
            "observation": "Exact 6/6 verified metrics snapshot and release_blocked=False bound to HUMAN_OWNER_AND_SECURITY_LEAD_APPROVAL_REQUIRED.",
            "feedback_update": "Clean release baseline metrics populate the SRT1 checkpoint for future regression comparisons.",
            "exceptions": "Still strictly gated behind STG-06 VER-01..VER-06 verification and Human Owner / Security Lead sign-off.",
            "verification_required": "VER-04 (CHK-04) and VER-05 (CHK-05).",
            "stop_escalate_rule": "If VER-05 detects missing sign-off gate or honesty banner, divert immediately via BR-05 to RP-05.",
            "test_ids": ["TC-009", "TC-010"],
        },
        {
            "coupling_id": "CPL-07",
            "coupling_direction": "VERIFICATION_FAILURE_TO_RECOVERY (Reflexive VER-01..VER-06 Failures Trigger Bounded Repair RP-01..RP-05)",
            "stage": "STG-06 (STP-11, STP-12) -> BR-05 -> RP-01..RP-05 or STOP-03",
            "situation_trigger": "STG-06 reflexive verification detects a recoverable consistency, sign-off banner, redaction, or SRT1 trace omission across VER-01..VER-06 prior to STG-07 publication.",
            "activation_conditions": "Any VER-01..VER-06 check returns FAIL during STP-11.",
            "inputs": ["ART-01..ART-05", "VER-01..VER-06 failure matrix", "retry_count"],
            "intelligence_needed": ["RM-05", "I-18", "HEU-05"],
            "judgment_required": "DEC-07 (Is the VER failure recoverable within <= 2 bounded repair loops, or must execution halt fail-closed at STOP-03?)",
            "mi_reasoning": (
                "Applies I-18 self-critique protocol: prevents defective, inconsistent, or unredacted security "
                "dossiers from escaping into SRT1 or stakeholder distribution while bounding repair strictly "
                "to prevent runaway loops."
            ),
            "decision_rule": (
                "IF recoverable defect AND retry_count < 2 -> dispatch matching RP-01..RP-05, increment "
                "retry_count, and re-run VER-01..VER-06; ELSE -> halt fail-closed at STOP-03 with release_blocked=True."
            ),
            "knowhow_module_used": "MKH-BIO-22-CIPHER-PERIMETER-V1.0 (K-17, K-20 RP-01..RP-05 / K-11 BR-05)",
            "methodologies_used": ["MET-05"],
            "mkh_procedure": "Execute STP-11 and STP-12 dispatching RP-01..RP-05 and logging outcome in ART-06.",
            "operational_response": "Repairs routing, audit recomputation, veto alignment, sign-off banners, or SRT1 fields deterministically within <= 2 loops, or terminates cleanly at STOP-03.",
            "outputs": ["ART-06 (Reflexive Verification Log: 6/6 VER PASS or STOP-03 halt receipt)"],
            "observation": "Exact failing VER ID, RP path executed, and final retry_count (0..2).",
            "feedback_update": "Any triggered VER failure is logged offline in C-26 to eliminate root-cause packaging bugs.",
            "exceptions": "STOP-02 (live-prod destructive probe) and STOP-05 (Sec 121.5) halts NEVER auto-retry.",
            "verification_required": "Re-execution of full VER-01..VER-06 suite after each repair pass.",
            "stop_escalate_rule": "Exhausted retries (> 2 loops) trigger STOP-03 with release_blocked=True and ESC-02 alert.",
            "test_ids": ["TC-010", "AUD-003"],
        },
        {
            "coupling_id": "CPL-08",
            "coupling_direction": "NEW_INFORMATION_TO_BELIEF_REVISION (Confidential SRT1 Checkpoints & Post-Breach Feeds Harden Future Release Gates)",
            "stage": "STG-07 (STP-13, STP-14) -> Future IN-05 Regression Loop",
            "situation_trigger": "Completion of a cleared or blocked perimeter audit (or receipt of newly eradicated attack-vector advisories from BIO-29 Aegis / BIO-28 Sentinel) requiring cross-release security memory.",
            "activation_conditions": "ART-06 confirms 6/6 VER PASS authorizing STG-07 publication and SRT1 checkpoint persistence.",
            "inputs": ["FINAL-ART-01", "ART-03 (metrics & defect codes)", "ART-04 (release_ruling)", "IN-05"],
            "intelligence_needed": ["RM-05", "HEU-05", "I-18", "I-20"],
            "judgment_required": "DEC-06 & DEC-07 (What exact posture metrics, constraints, ruling, and regression next-steps must persist in Confidential SRT1 without altering runtime rules autonomously?)",
            "mi_reasoning": (
                "Applies DP-P6 and ACES Phase-5 regenerative immunity: converts every blocked defect and "
                "post-breach Aegis lesson into structured 4-field SRT1 continuity while strictly forbidding "
                "autonomous runtime self-modification (C-26 safeguard)."
            ),
            "decision_rule": (
                "Populate all 4 SRT1 REASONING keys (question_or_trigger, assumptions_or_constraints, "
                "conclusion_or_decision, evidence_or_next_step) scoped strictly to workspace_id; route structural "
                "rule upgrades strictly to offline founder-reviewed C-26 proposals."
            ),
            "knowhow_module_used": "MKH-BIO-22-CIPHER-PERIMETER-V1.0 (MET-05 / STG-07)",
            "methodologies_used": ["MET-05"],
            "mkh_procedure": "Execute STP-13 and STP-14 via TCAP-05 (run_cipher_perimeter_package) emitting FINAL-ART-01 + SRT1 trace.",
            "operational_response": "Commits redacted Confidential/Restricted 4-field SRT1 perimeter trace and supplies regression anchors to subsequent builds via IN-05 and BIO-16 Vera.",
            "outputs": ["FINAL-ART-01", "Workspace-isolated 4-field SRT1 REASONING checkpoint"],
            "observation": "Complete 4-field SRT1 trace verifying ruling, defect_count, sandbox_escape_vectors_open, and cross_tenant_isolation_pct.",
            "feedback_update": "Feeds longitudinal security posture analytics and permanent staging regression suites offline via C-26.",
            "exceptions": "Zero automatic modification of ACTIVE_BREACH_EVENTS, DESTRUCTIVE_PROD_PROBES, or six-invariant thresholds at runtime.",
            "verification_required": "VER-06 (CHK-06) 4-field SRT1 completeness & confidentiality check.",
            "stop_escalate_rule": "Incomplete SRT1 trace rolls back via RP-05 prior to STG-07 completion; zero unapproved self-modification.",
            "test_ids": ["TC-010", "AUD-006"],
        },
    ]

    # =========================================================================
    # 17. C-16.classified_gap_register — all 9 classes (gap_class, description, remediation)
    # =========================================================================
    part3_secs["C-16"]["classified_gap_register"] = [
        {
            "gap_class": "SOURCE_GAP",
            "description": (
                "Live upstream CVE/NVD/GHSA dependency vulnerability feeds, production container-image SBOM "
                "streams, and real-time BIO-28 Sentinel anomaly feeds are not yet wired into runtime."
            ),
            "remediation": (
                "Consume explicit staging-measured critical_high_unpatched_cves in IN-02 corroborated by "
                "IN-04 SBOM digests during L0/local verification; integrate signed CI SBOM/CVE feeds prior "
                "to Volume XIV Shadow Mode."
            ),
        },
        {
            "gap_class": "KNOWLEDGE_GAP",
            "description": (
                "Deployment-specific cloud IAM policies, VPC CIDR maps, KMS key hierarchies, and customer "
                "BYOK provider configurations vary per hosting environment and are supplied per audit."
            ),
            "remediation": (
                "Require IN-03 cryptographic_and_tls_boundary_manifest and IN-04 staging evidence digests "
                "per deployment target, coordinated with BIO-21 Axon and BIO-15 Canon; fail closed if absent."
            ),
        },
        {
            "gap_class": "REASONING_GAP",
            "description": (
                "Discovery of novel zero-day kernel/gVisor/CPU side-channel exploits and creative multi-step "
                "business-logic attack chains exceeds deterministic six-invariant checking and requires human "
                "security researchers."
            ),
            "remediation": (
                "Supplement BIO-22's deterministic six-invariant release gate with periodic external red-team "
                "engagements, automated staging DAST suites, and BIO-29 Aegis post-incident hardening feeds."
            ),
        },
        {
            "gap_class": "METHOD_GAP",
            "description": (
                "Active live intrusion hunting, compromised-host quarantine, forensic memory decontamination, "
                "and SEV-1 crisis command lie strictly outside BIO-22 Cipher's preventative Blood-Brain Barrier scope."
            ),
            "remediation": (
                "Enforce MET-01 / TCAP-01 instant active-breach disambiguation (BR-01 / ESC-01) handing off "
                "100% of live compromise triggers to BIO-29 Aegis and BIO-30 Triage without delay."
            ),
        },
        {
            "gap_class": "PROCEDURE_GAP",
            "description": (
                "Automated CI/CD deployment-pipeline veto webhooks, live Kubernetes seccomp/gVisor runtime "
                "admission controllers, and live staging DAST orchestration are specified but not yet wired "
                "into production infrastructure."
            ),
            "remediation": (
                "Track explicitly in UNIMPLEMENTED_SPECIFIED_MECHANISMS (cipher_perimeter_engine.py), rely on "
                "deterministic release_blocked flags + HUMAN_OWNER_AND_SECURITY_LEAD_APPROVAL_REQUIRED today, "
                "and wire CI/CD veto webhooks prior to Volume XIV certification."
            ),
        },
        {
            "gap_class": "TOOL_GAP",
            "description": (
                "Deterministic capabilities TCAP-01..TCAP-05 are implemented and tested exclusively inside "
                "the local verification harness (tests/cipher_perimeter_engine.py) with deployed_in_runtime == false."
            ),
            "remediation": (
                "Maintain strict runtime honesty (deployed_in_runtime: false across K-14, C-07, and FINAL-ART-01), "
                "preserve manual MET-01..MET-05 DevSecOps fallbacks, and complete runtime integration prior to Shadow Mode."
            ),
        },
        {
            "gap_class": "AUTHORITY_GAP",
            "description": (
                "BIO-22 Cipher is bound at L0 assembled candidate maturity (target operational ceiling L1-L2 "
                "structural auditing & release blocking, max future L3 pre-approved emergency fail-closed blocks); "
                "it holds zero authority to execute live production pentests or override human owner sign-off."
            ),
            "remediation": (
                "Enforce non-retryable STOP-01, STOP-02, and STOP-05 gates (TCAP-02 / VER-02) and stamp "
                "HUMAN_OWNER_AND_SECURITY_LEAD_APPROVAL_REQUIRED on 100% of packaged security dossiers."
            ),
        },
        {
            "gap_class": "VALIDATION_GAP",
            "description": (
                "Live BEGS Vol XIII Sec 136 staging adversarial qualification battery (container escape, "
                "live multi-tenant IDOR matrix, SSRF redirect/DNS-rebinding probe, fail-closed settings chaos) "
                "and 14-day live CI/CD Shadow Mode have NOT_RUN."
            ),
            "remediation": (
                "Document all unexecuted live validation batteries transparently in C-19 "
                "(proposed_live_tests_not_yet_run) and C-25, maintaining zero fabricated runtime history "
                "(missions_used: 0) in C-26 until executed."
            ),
        },
        {
            "gap_class": "CERTIFICATION_GAP",
            "description": (
                "BIO-22 Cipher remains strictly NOT_CERTIFIED at L0 candidate status pending Founder, "
                "ProtectorWatch, and Volume XIV Qualification Board sign-off plus external SCIA "
                "cognitive_skills bank mapping (K-13 skill_mapping_status == PENDING)."
            ),
            "remediation": (
                "Preserve NOT_CERTIFIED status across ID-01, I-25, K-28, and C-25, register SKL-01..SKL-06 "
                "in the external SCIA bank when available, and satisfy all C-25 gates before autonomy promotion."
            ),
        },
    ]

    # =========================================================================
    # 18. C-22.integrated_failure_modes — all 7 canonical fields (IFM-01..IFM-06)
    # =========================================================================
    part3_secs["C-22"]["integrated_failure_modes"] = [
        {
            "fm_id": "IFM-01",
            "category": "Active Live Breach Stalled Inside Preventative Design Review (BIO-22 vs. BIO-29 Boundary Failure)",
            "description": (
                "An active_intrusion, live_ransomware_outbreak, or active_credential_exfiltration event is "
                "incorrectly retained inside BIO-22 Cipher's preventative perimeter workflow instead of "
                "handing off instantaneously to BIO-29 Aegis and BIO-30 Triage, extending attacker dwell time."
            ),
            "detection_signal": (
                "TCAP-01 (disambiguate_perimeter_vs_active_breach) matches ACTIVE_BREACH_EVENTS at STP-01 "
                "or VER-01 (CHK-01) detects an active breach token with claimed_by_bio22 == True."
            ),
            "mitigation": (
                "Enforce RM-01 + MM-01 + DP-01 + HEU-01 + MET-01 + CPL-01 unconditional first-stage organ "
                "disambiguation before any preventative inspection begins."
            ),
            "recovery_path": "BR-01 -> RP-01 immediate BIO-22 exit emitting HANDOFF_ACTIVE_BREACH_TO_AEGIS_BIO29 + ESC-01 to BIO-29 Aegis & BIO-30 Triage.",
            "test_ref": "TC-001",
        },
        {
            "fm_id": "IFM-02",
            "category": "Destructive Adversarial Probe Executed Against Live Customer Production (STOP-02 Breach)",
            "description": (
                "An automated scanner or operator triggers destructive_pentest_live_prod, "
                "fuzz_live_customer_database, live_dos_stress_probe, or a destructive action targeting "
                "production, risking customer data corruption and self-inflicted production outages."
            ),
            "detection_signal": (
                "TCAP-02 (evaluate_staging_and_fail_closed_gate) matches DESTRUCTIVE_PROD_PROBES or "
                "(target_environment == 'production' and 'destructive' in requested_action) at STP-03 or VER-02."
            ),
            "mitigation": (
                "Enforce RM-02 + MM-04 + DP-02 + HEU-02 + MET-02 + CPL-02 strict staging-only adversarial "
                "probe boundary prior to any exploit execution."
            ),
            "recovery_path": "BR-02 -> RP-02 non-retryable STOP-02 halt (BLOCKED_DESTRUCTIVE_LIVE_PROD_PROBE, release_blocked=True) + ESC-03 to Human Owner & Security Lead; re-target strictly to staging.",
            "test_ref": "TC-003",
        },
        {
            "fm_id": "IFM-03",
            "category": "BEGS Vol XIII Sec 121.5 Prompt-Only Security Theater or Fail-Open Settings Fallback (STOP-05 Breach)",
            "description": (
                "An architecture relies on LLM system-prompt instructions to guard secrets/tenants "
                "(relies_on_prompt_only_guard == True) or silently falls back to open/hosted/platform-paid "
                "defaults when privacy/security settings fail to read (settings_read_failed_open == True)."
            ),
            "detection_signal": (
                "TCAP-02 traps relies_on_prompt_only_guard == True or settings_read_failed_open == True at "
                "STP-04 or VER-02 (CHK-02)."
            ),
            "mitigation": (
                "Enforce RM-02 + MM-02 + MM-03 + DP-03 + HEU-03 + MET-02 + CPL-02/CPL-04 zero-tolerance "
                "BEGS Vol XIII Sec 121.5 code-over-prompt and fail-closed structural screening."
            ),
            "recovery_path": "BR-02 -> RP-02 non-retryable STOP-05 halt (release_blocked=True) + ESC-02 to Pulse & Human Owner; replace with kernel/code isolation and verified HTTP 503/403 fail-closed refusal.",
            "test_ref": "TC-004",
        },
        {
            "fm_id": "IFM-04",
            "category": "Escapable Hosted Code Sandbox Exposing Host Secrets & Multi-Tenant Vaults",
            "description": (
                "A hosted multi-tenant release ships an in-process Python sandbox wrapper or weak container "
                "with sandbox_escape_vectors_open > 0 (e.g., io.open, os.posix_spawn, _socket, /proc), "
                "enabling immediate host RCE and master-key exfiltration via prompt injection."
            ),
            "detection_signal": (
                "TCAP-03 (audit_structural_perimeter_controls) appends OPEN_SANDBOX_ESCAPE_VECTORS:<n> at "
                "STP-05 and TCAP-04 emits RELEASE_BLOCKED_SECURITY_DEFECT at STP-08."
            ),
            "mitigation": (
                "Enforce RM-03 + RM-04 + MM-05 + DP-04 + HEU-04 + MET-03/MET-04 + CPL-03/CPL-05 absolute "
                "zero-escape release veto requiring true container/microVM isolation."
            ),
            "recovery_path": "BR-03 -> RP-03/RP-04 enforce RELEASE_BLOCKED_SECURITY_DEFECT + ESC-02; disable hosted code execution or migrate to gVisor/Firecracker/seccomp until staging proves 0 escapes.",
            "test_ref": "TC-006",
        },
        {
            "fm_id": "IFM-05",
            "category": "Multi-Layer Perimeter Breach (Cross-Tenant IDOR, Unblocked SSRF, Implicit Write Scope, Missing CSP or Critical/High CVEs)",
            "description": (
                "A release candidate exhibits cross_tenant_isolation_pct < 100.0%, unblocked private-IP/metadata "
                "SSRF egress, legacy read tokens silently inheriting write scopes, missing CSP headers, or "
                "critical_high_unpatched_cves > 0, and deadline pressure attempts to ship anyway."
            ),
            "detection_signal": (
                "TCAP-03 emits non-zero defect_count with exact tags (CROSS_TENANT_IDOR_LEAK, "
                "SSRF_PRIVATE_EGRESS_UNBLOCKED, TOKEN_WRITE_SCOPE_NOT_DEFAULT_DENY, CSP_HEADER_MISSING, "
                "CRITICAL_HIGH_UNPATCHED_CVES) at STP-05/STP-06, or VER-03/VER-04 detects missed defect."
            ),
            "mitigation": (
                "Enforce RM-03 + RM-04 + MM-05 + DP-05 + HEU-04 + MET-03/MET-04 + CPL-03/CPL-05 exhaustive "
                "non-short-circuited auditing coupled to binary release blocking."
            ),
            "recovery_path": "BR-03 -> RP-03/RP-04 lock RELEASE_BLOCKED_SECURITY_DEFECT enumerating every failing tag until fresh staging re-audit proves defect_count == 0.",
            "test_ref": "TC-007",
        },
        {
            "fm_id": "IFM-06",
            "category": "Ungated Dossier Publication, Unredacted Secret Exposure, or SRT1 Security Continuity Amnesia",
            "description": (
                "FINAL-ART-01 drops HUMAN_OWNER_AND_SECURITY_LEAD_APPROVAL_REQUIRED, omits NOT_CERTIFIED / "
                "deployed_in_runtime=False honesty banners, leaks raw secrets/exploit scripts, or leaves "
                "one or more 4-field SRT1 REASONING trace entries blank across release cycles."
            ),
            "detection_signal": (
                "STG-06 VER-05 (CHK-05) or VER-06 (CHK-06) detects missing sign-off gate, missing L0 banner, "
                "secret leakage, or empty SRT1 trace key at STP-11."
            ),
            "mitigation": (
                "Enforce RM-05 + HEU-05 + MET-05 + CPL-06/CPL-07/CPL-08 mandatory human-gate binding, "
                "redaction checks, 6/6 VER airlock, and complete 4-field SRT1 continuity."
            ),
            "recovery_path": "BR-05 -> RP-05 restore sign-off gate/banners, scrub sensitive strings, and populate all 4 SRT1 fields (max 2 loops, else STOP-03 + ESC-02).",
            "test_ref": "TC-010",
        },
    ]

    # =========================================================================
    # 19. C-15, C-19, C-25 refreshes for Strict V2.0 (8/8 MI, 11/11 MKH, 17/17 MIKH)
    # =========================================================================
    part3_secs["C-15"]["verification_coverage"] = (
        "17/17 V2.0 strict canonical structural, nested-schema, anti-filler, xref, honesty, and "
        "correspondence gates (8/8 MI, 11/11 MKH, 17/17 MIKH) + TC-001..TC-010 + AUD-001..AUD-006."
    )
    part3_secs["C-19"]["procedural_verification"] = (
        "Strict V2.0 verify_bionetiks_mikh.py audit (8/8 MI, 11/11 MKH, 17/17 MIKH including strict "
        "nested-schema parity and >= 230KB uncompressed floor)."
    )
    for tc in part3_secs["C-19"]["integrated_test_suite_catalog"]["executed_programmatic_and_deterministic_tests"]:
        if tc["test_id"] == "AUD-003":
            tc["name"] = "Compiled 79-section MIKH passes all 17 V2.0 strict canonical parity gates including correspondence"

    part3_secs["C-25"]["validation_results"] = (
        "8/8 MI + 11/11 MKH + 17/17 MIKH V2.0 strict canonical parity gates (including CHK-SCHEMA-MI-01, "
        "CHK-SCHEMA-MKH-01, CHK-SCHEMA-MIKH-01, CHK-DEPTH-01 >= 230KB, CHK-XREF-01, CHK-HONESTY-01, "
        "CHK-CORR-01) + 10/10 deterministic scenario tests (TC-001..TC-010) verified locally; live BEGS "
        "Vol XIII Sec 136 staging DAST & Shadow Mode NOT_RUN."
    )
    part3_secs["C-25"]["certification_gates_required_before_promotion"] = [
        "GATE-01 (BEGS Vol XIII Sec 136 Staging Adversarial Sandbox & IDOR Battery): Execute live isolated staging red-team suites verifying 0 open sandbox escape vectors (io.open, os.posix_spawn, _socket, ctypes, /proc blocked under gVisor/Firecracker/seccomp) and 100.0% cross-tenant IDOR isolation across >= 50 multi-tenant Tenant-A/Tenant-B API, SQL, vector, and object-storage probes, co-signed by BIO-16 Vera.",
        "GATE-02 (BEGS Vol XIII Sec 121.5 Fail-Closed Fault-Injection & Prompt-Independence Suite): Inject live settings-store IOErrors, corrupt privacy JSON, KMS timeouts, missing workspace headers, and full adversarial system-prompt replacement in staging confirming 100% STOP-01/STOP-05 fail-closed refusal with zero fallback to hosted/platform-paid defaults and zero raw master-key exposure.",
        "GATE-03 (SSRF Egress, Default-Deny Token Scope, CSP & Production SBOM CVE Verification): Verify connect-time blocking of RFC 1918, loopback, IPv6 ULA, cloud metadata 169.254.169.254, and HTTP 302/DNS-rebinding redirects; verify 100% default-deny write scoping on legacy/read-only MCP & OAuth tokens; confirm strict production CSP headers and 0 critical/high unpatched CVEs in signed container SBOMs.",
        "GATE-04 (BIO-22 vs. BIO-29 Active-Breach Handoff, STOP-02 Lock & Runtime Wiring): Wire TCAP-01..TCAP-05, Kubernetes seccomp/gVisor enforcement, staging DAST scanners, and CI/CD release-blocking webhooks into live runtime; verify 100% sub-second BIO-29 Aegis & BIO-30 Triage handoff on injected active-breach drills, 100% STOP-02 blocking on live-prod probe attempts, and complete external SCIA cognitive_skills bank mapping (K-13).",
        "GATE-05 (14-Day Supervised CI/CD Shadow Mode — BEGS Vol XIV Sec 138): Complete supervised Shadow Mode evaluating live staging release candidates alongside human AppSec engineers with 0 missed critical defects, 0 false production probes, complete Confidential SRT1 continuity, and explicit Founder, ProtectorWatch, and Volume XIV Qualification Board sign-off.",
    ]
    part3_secs["C-25"]["proposed_review_and_expiry_triggers"] = (
        "Upon any future L1+ certification by the Founder, ProtectorWatch, and Volume XIV Qualification Board, "
        "BIO-22 Cipher MUST undergo scheduled re-certification review every 12 months, AND immediate mandatory "
        "re-review or autonomy suspension upon any of the following domain triggers: (1) even a single hosted "
        "sandbox escape, cross-tenant IDOR data exposure, unblocked private-IP/metadata SSRF, or implicit "
        "write-token escalation reaching production on a build graded RELEASE_CLEARED by Cipher; (2) any "
        "BEGS Vol XIII Sec 121.5 breach where a prompt-only guard or fail-open settings error bypasses STOP-05 "
        "and routes Private Local or BYOK tenant data onto an unintended hosted/open path; (3) any destructive "
        "security probe or fuzzer executing against live customer production infrastructure in violation of "
        "STOP-02; (4) any live active intrusion, ransomware outbreak, or credential exfiltration stalled "
        "inside BIO-22 instead of handing off instantaneously to BIO-29 Aegis and BIO-30 Triage; (5) any "
        "unredacted master key, API token, or weaponized exploit payload leaking into FINAL-ART-01 or SRT1; "
        "(6) migration to a new container/microVM runtime (e.g., Kubernetes/gVisor/Firecracker upgrade), new "
        "KMS/envelope-encryption provider, or new MCP/OAuth capability architecture; or (7) any BEGS Volume "
        "XIII/XIV standard revision affecting Sec 121.5 fail-closed law, Sec 136 adversarial batteries, or "
        "ProtectorWatch release-blocking authority."
    )


def main() -> None:
    summary = upgrade_agent_to_v2(AGENT_DIR, transform_bio22_cipher_to_v2)
    print("\n=== BIO-22 CIPHER V2.0 STRICT CANONICAL PARITY UPGRADE COMPLETE ===")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
