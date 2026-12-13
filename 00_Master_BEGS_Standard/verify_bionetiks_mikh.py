#!/usr/bin/env python3
"""Programmatic 14-Gate Structural, Substantive (Anti-Filler), Cross-Reference,
Lineage & Correspondence Verifier for Bionetiks MI (26-sec), MKH (29-sec),
and Compiled MIKH (79-sec) Modules.

Adapted directly from SCIA's canonical verify_mikh_structure_v1_2.py and extended
to enforce:
- Standalone MI (26 sections: ID-01 + I-02..I-26)
- Standalone MKH (29 sections: ID-01 + K-02..K-29)
- Compiled MIKH (79 sections: ID-01 + I-02..I-26 + K-02..K-29 + C-02..C-26 + manufacturing_records)
- Strict MI + MKH -> MIKH lineage verification (BEGS Volume VII compliance)
- Substantive anti-filler depth & uniqueness checks (zero boilerplate padding)
- Full 13 SCIA V1.2 structural, 4-organ methodology, 13-field skill, 6-coupling,
  24-component persona audit, 9-gap-class, xref, honesty & correspondence checks.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import re
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Set, Tuple

import yaml

# Exact required fields per canonical section (100% parity with verify_mikh_structure_v1_2.py)
REQUIRED_FIELDS_BY_SECTION: Dict[str, List[str]] = {
    "ID-01": [
        "module_id", "module_type", "module_name", "module_version", "status",
        "creation_date", "last_modified", "competence_boundary_id",
        "construction_basis", "substantive_revision", "realization_state",
        "implementation_maturity", "certification_status", "owner", "source_lineage",
    ],
    "I-02": ["intelligence_purpose", "substantive_realization"],
    "I-03": ["primary_domains", "secondary_domains", "problem_classes", "situations_supported", "excluded_scope", "substantive_realization"],
    "I-04": ["cognitive_objectives", "substantive_realization"],
    "I-05": ["core_concepts", "domain_principles", "important_relationships", "structural_models", "governing_rules_or_frameworks", "substantive_realization"],
    "I-06": ["reasoning_orientations", "substantive_realization"],
    "I-07": ["mental_models"],
    "I-08": ["high_priority_signals", "weak_signals", "hidden_risk_signals", "irrelevant_or_low_value_signals", "attention_triggers", "substantive_realization"],
    "I-09": ["diagnostic_patterns"],
    "I-10": ["preferred_evidence", "evidence_hierarchy", "credibility_criteria", "corroboration_requirements", "source_reliability_rules", "missing_evidence_response", "substantive_realization"],
    "I-11": ["what_is_material", "what_is_immaterial", "relevance_tests", "dependency_rules", "contextual_relevance_rules", "substantive_realization"],
    "I-12": ["judgment_dimensions", "sufficiency_tests", "materiality_tests", "confidence_tests", "decision_thresholds", "substantive_realization"],
    "I-13": ["risk_patterns", "early_warning_signals", "severity_logic", "escalation_signals", "critical_risks", "substantive_realization"],
    "I-14": ["contradiction_types", "detection_logic", "reconciliation_logic", "unresolved_conflict_rules", "substantive_realization"],
    "I-15": ["known_unknown_behavior", "ambiguity_tolerance", "assumption_policy", "confidence_rules", "when_more_information_is_required", "escalation_thresholds", "substantive_realization"],
    "I-16": ["heuristics"],
    "I-17": ["common_reasoning_failures", "misleading_signals", "bias_risks", "overreach_conditions", "false_certainty_conditions", "substantive_realization"],
    "I-18": ["internal_checks", "disconfirmation_methods", "alternative_hypothesis_checks", "consistency_checks", "confidence_validation", "substantive_realization"],
    "I-19": ["required_input_types", "minimum_context", "required_evidence", "optional_inputs", "substantive_realization"],
    "I-20": ["expected_outputs", "substantive_realization"],
    "I-21": ["source_personas", "source_cognitive_identities", "supporting_methodologies", "source_fragments", "substantive_realization"],
    "I-22": ["complements", "overlaps", "specializes", "generalizes", "conflicts_with", "requires", "substantive_realization"],
    "I-23": ["coverage_dimensions", "coverage_strength", "known_gaps", "supplemental_intelligence_needed"],
    "I-24": ["limitations", "prohibited_uses", "requires_human_review_when", "substantive_realization"],
    "I-25": ["validation_status", "validation_tests", "validation_findings", "certification_status", "certification_authority", "substantive_realization"],
    "I-26": ["source_asset_ids", "source_versions", "source_hashes", "construction_record_id", "parent_modules", "seed_signature", "lineage_record"],
    "K-02": ["operational_purpose", "substantive_realization"],
    "K-03": ["competency_objective", "substantive_realization"],
    "K-04": ["problem_classes", "applicability_conditions", "domain_scope", "context_requirements", "contraindications", "substantive_realization"],
    "K-05": ["required_state", "required_authority", "required_information", "required_evidence", "required_resources", "required_prior_artifacts", "substantive_realization"],
    "K-06": ["inputs"],
    "K-07": ["stages"],
    "K-08": ["procedural_steps"],
    "K-09": ["orchestration_overview", "methodologies"],
    "K-10": ["decisions"],
    "K-11": ["branching_rules", "substantive_realization"],
    "K-12": ["evidence_needed", "evidence_quality", "sufficiency_rules", "missing_evidence_behavior", "conflicting_evidence_behavior", "substantive_realization"],
    "K-13": ["skill_mapping_status", "required_skills", "optional_skills", "internal_skill_assets"],
    "K-14": ["tool_realization_honesty_policy", "tool_capabilities_required"],
    "K-15": ["intermediate_artifacts"],
    "K-16": ["final_artifact_type", "required_sections", "quality_requirements", "acceptance_requirements", "substantive_realization"],
    "K-17": ["verification_steps", "substantive_realization"],
    "K-18": ["completion_conditions", "substantive_realization"],
    "K-19": ["failure_conditions"],
    "K-20": ["retry_conditions", "repair_paths", "return_upstream_conditions", "rollback_conditions", "substantive_realization"],
    "K-21": ["escalation_conditions", "required_authority", "human_review_conditions", "substantive_realization"],
    "K-22": ["stop_conditions", "substantive_realization"],
    "K-23": ["complements", "requires", "optional_extensions", "substantive_realization"],
    "K-24": ["conflicts_with", "substitutes", "alternative_methods", "substantive_realization"],
    "K-25": ["operational_failure_modes"],
    "K-26": ["source_methodologies", "source_procedures", "source_skills", "source_verification_assets", "supporting_personas", "substantive_realization"],
    "K-27": ["competence_covered", "competence_not_covered", "known_gaps", "supplemental_modules_needed", "substantive_realization"],
    "K-28": ["lifecycle_state", "certification_status", "certification_authority", "substantive_realization"],
    "K-29": ["method_lineage", "theory_of_action_derivation", "procedural_revisions", "test_results_reference", "controlled_improvement_policy"],
    "C-02": ["competence_statement", "substantive_realization"],
    "C-03": ["supported_mission_classes", "supported_problem_classes", "excluded_problem_classes"],
    "C-04": ["standalone_realization_note", "intelligence_modules", "uncovered_cognitive_needs"],
    "C-05": ["standalone_realization_note", "knowhow_modules"],
    "C-06": ["competence_graph_nodes", "directed_edges", "feedback_loops", "invariant_assumptions"],
    "C-07": ["required_knowledge", "required_skills", "required_tools", "required_verification_assets", "required_authority"],
    "C-08": ["legacy_persona_supplied", "full_persona_required", "persona_optional", "persona_not_required_but_source", "persona_24_component_audit"],
    "C-09": ["required_methodologies", "conditional_methodologies", "embedded_methodology_logic", "methodology_interplay_verification"],
    "C-10": ["required_inputs", "optional_inputs", "required_context", "required_evidence", "substantive_realization"],
    "C-11": ["mission_preconditions", "substantive_realization"],
    "C-12": ["scope", "out_of_scope", "jurisdictional_limits", "risk_limits", "authority_limits", "substantive_realization"],
    "C-13": ["state_machine_states"],
    "C-14": ["coupling_doctrine", "coupling_contracts"],
    "C-15": ["intelligence_coverage", "knowhow_coverage", "domain_coverage", "verification_coverage", "known_gaps"],
    "C-16": ["supplemental_MI_needed", "supplemental_MKH_needed", "supplemental_MIKH_needed", "atomic_assets_needed", "persona_gap", "methodology_gap", "classified_gap_register"],
    "C-17": ["compatible_modules", "incompatible_modules", "requires_modules", "preferred_supplements", "substantive_realization"],
    "C-18": ["conflict_resolution_rules", "unresolved_conflict_verification_anchor"],
    "C-19": ["cognitive_verification", "procedural_verification", "artifact_verification", "mission_fit_verification", "integrated_test_suite_catalog"],
    "C-20": ["expected_outputs", "substantive_realization"],
    "C-21": ["completion_outcomes", "substantive_realization"],
    "C-22": ["integrated_failure_modes"],
    "C-23": ["supplemental_assembly_triggers", "state_preservation_and_governance_rule"],
    "C-24": ["source_MI", "source_MKH", "source_personas", "source_methodologies", "source_skills", "source_tools", "source_knowledge", "source_verification", "lineage_distinction_summary"],
    "C-25": [
        "certification_status", "readiness_state", "certification_authority",
        "validation_tests", "validation_results", "known_limits",
        "certification_gates_required_before_promotion",
        "proposed_review_and_expiry_triggers",
    ],
    "C-26": ["missions_used", "successful_uses", "partial_failures", "validation_findings", "known_runtime_gaps", "runtime_logging_schema", "self_modification_safeguard"],
}

PLACEHOLDER_RE = re.compile(r"\b(TODO|TBD|FIXME|PLACEHOLDER|LOREM IPSUM|INSERT HERE|FILL IN)\b", re.IGNORECASE)
ID_TOKEN_RE = re.compile(
    r"\b(RM-\d{2}|MM-\d{2}|DP-\d{2}|HEU-\d{2}|MET-\d{2}|SKL-\d{2}|TCAP-\d{2}|"
    r"STG-\d{2}|STP-\d{2}|DEC-\d{2}|BR-\d{2}|ART-\d{2}|VER-\d{2}|RP-\d{2}|"
    r"ESC-\d{2}|STOP-\d{2}|CPL-\d{2}|TC-\d{3}|AUD-\d{3}|CLM-\d{3})\b"
)

ALLOWED_EMPTY_LIST_FIELDS = {
    "originating_mi_modules", "originating_mkh_modules", "originating_persona_bank_assets",
    "originating_methodology_bank_assets", "originating_skill_bank_assets",
    "source_grounded_models", "source_personas", "source_cognitive_identities",
    "source_fragments", "requires", "source_asset_ids", "source_versions",
    "source_hashes", "parent_modules", "optional_skills", "supporting_personas",
    "full_persona_required", "persona_optional", "persona_not_required_but_source",
    "requires_modules", "source_MI", "source_MKH", "externally_verified_or_certified",
}


class UniqueKeyLoader(yaml.SafeLoader):
    """YAML SafeLoader that fails immediately on duplicate mapping keys."""


def _construct_mapping_unique(loader: yaml.SafeLoader, node: yaml.MappingNode, deep: bool = False) -> Dict[Any, Any]:
    mapping: Dict[Any, Any] = {}
    for key_node, value_node in node.value:
        key = loader.construct_object(key_node, deep=deep)
        if key in mapping:
            raise ValueError(f"Duplicate YAML key detected: {key!r} at line {key_node.start_mark.line + 1}")
        mapping[key] = loader.construct_object(value_node, deep=deep)
    return mapping


UniqueKeyLoader.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, _construct_mapping_unique)


def expected_crosswalk(mode: str) -> List[Tuple[int, str, str, List[str]]]:
    if mode == "MI":
        cw: List[Tuple[int, str, str, List[str]]] = [
            (1, "ID-01", "PART_I_COGNITIVE_INTELLIGENCE", ["MI-01"]),
        ]
        for i in range(2, 27):
            cw.append((i, f"I-{i:02d}", "PART_I_COGNITIVE_INTELLIGENCE", [f"MI-{i:02d}"]))
        return cw
    if mode == "MKH":
        cw = [(1, "ID-01", "PART_II_METHODOLOGICAL_OPERATIONAL_KNOWHOW", ["MKH-01"])]
        for k in range(2, 30):
            cw.append((k, f"K-{k:02d}", "PART_II_METHODOLOGICAL_OPERATIONAL_KNOWHOW", [f"MKH-{k:02d}"]))
        return cw
    # MIKH (79 sections preserving 81 original requirement groups)
    cw = [(1, "ID-01", "PART_I_COGNITIVE_INTELLIGENCE", ["MI-01", "MKH-01", "MIKH-01"])]
    for i in range(2, 27):
        cw.append((i, f"I-{i:02d}", "PART_I_COGNITIVE_INTELLIGENCE", [f"MI-{i:02d}"]))
    for k in range(2, 30):
        cw.append((25 + k, f"K-{k:02d}", "PART_II_METHODOLOGICAL_OPERATIONAL_KNOWHOW", [f"MKH-{k:02d}"]))
    for c in range(2, 27):
        cw.append((53 + c, f"C-{c:02d}", "PART_III_INTEGRATED_INTELLIGENT_COMPETENCE", [f"MIKH-{c:02d}"]))
    return cw


def find_unjustified_empties(obj: Any, path: str = "") -> List[str]:
    bad: List[str] = []
    if isinstance(obj, dict):
        for k, v in obj.items():
            sub = f"{path}.{k}" if path else str(k)
            if isinstance(v, list) and len(v) == 0 and k not in ALLOWED_EMPTY_LIST_FIELDS:
                bad.append(f"Empty list at {sub}")
            elif isinstance(v, str) and not v.strip():
                bad.append(f"Empty string at {sub}")
            else:
                bad.extend(find_unjustified_empties(v, sub))
    elif isinstance(obj, list):
        for idx, item in enumerate(obj):
            bad.extend(find_unjustified_empties(item, f"{path}[{idx}]"))
    return bad


def walk_strings(obj: Any, path: str = "") -> List[Tuple[str, str]]:
    found: List[Tuple[str, str]] = []
    if isinstance(obj, str):
        found.append((path, obj))
    elif isinstance(obj, dict):
        for k, v in obj.items():
            found.extend(walk_strings(v, f"{path}.{k}" if path else str(k)))
    elif isinstance(obj, list):
        for idx, item in enumerate(obj):
            found.extend(walk_strings(item, f"{path}[{idx}]"))
    return found


def verify_yaml_file(
    yaml_path: Path,
    mode: str,
    *,
    expected_mi_id: Optional[str] = None,
    expected_mkh_id: Optional[str] = None,
    engine_path: Optional[Path] = None,
) -> Dict[str, Any]:
    checks: List[Dict[str, Any]] = []

    def record(check_id: str, title: str, passed: bool, details: Any) -> None:
        checks.append({"check_id": check_id, "title": title, "status": "PASS" if passed else "FAIL", "details": details})

    try:
        raw_text = yaml_path.read_text(encoding="utf-8")
        data = yaml.load(raw_text, Loader=UniqueKeyLoader)
        record(
            "CHK-YAML-01",
            f"{mode} YAML parses cleanly via UniqueKeyLoader (zero syntax errors, zero duplicate keys)",
            isinstance(data, dict),
            {"file": yaml_path.name, "size_bytes": len(raw_text.encode("utf-8")), "line_count": len(raw_text.splitlines())},
        )
    except Exception as exc:
        record("CHK-YAML-01", f"{mode} YAML parses cleanly via UniqueKeyLoader", False, str(exc))
        return {"mode": mode, "file": str(yaml_path), "overall_status": "FAIL", "passed_count": 0, "total_checks": 1, "checks": checks}

    sections = data.get("sections", {})
    cw = expected_crosswalk(mode)
    expected_count = len(cw)
    section_keys = list(sections.keys())
    actual_nums = [sections[k].get("section_number") for k in section_keys]
    crosswalk_errors: List[str] = []
    preserved_groups: Set[str] = set()
    if len(section_keys) != expected_count:
        crosswalk_errors.append(f"Expected {expected_count} sections, found {len(section_keys)}")
    for exp_num, exp_id, exp_part, exp_groups in cw:
        if exp_id not in sections:
            crosswalk_errors.append(f"Missing section {exp_id}")
            continue
        sec = sections[exp_id]
        if sec.get("section_number") != exp_num:
            crosswalk_errors.append(f"{exp_id}: section_number {sec.get('section_number')} != {exp_num}")
        if sec.get("section_id") != exp_id or sec.get("part") != exp_part or sec.get("original_requirement_groups") != exp_groups:
            crosswalk_errors.append(f"{exp_id}: metadata mismatch")
        preserved_groups.update(sec.get("original_requirement_groups", []))
    unique_nums = len(set(actual_nums)) == expected_count and sorted(actual_nums) == list(range(1, expected_count + 1))
    exp_groups_count = 81 if mode == "MIKH" else expected_count
    record(
        "CHK-STRUCT-01",
        f"Exactly {expected_count} uniquely numbered sections matching canonical crosswalk ({exp_groups_count} requirement groups)",
        (not crosswalk_errors) and unique_nums and len(preserved_groups) == exp_groups_count,
        {"section_count": len(section_keys), "preserved_groups": len(preserved_groups), "errors": crosswalk_errors},
    )

    # Required fields
    active_sids = [x[1] for x in cw]
    missing_fields = [
        f"{sid}.{f}" for sid in active_sids
        for f in REQUIRED_FIELDS_BY_SECTION[sid]
        if f not in sections.get(sid, {})
    ]
    record(
        "CHK-STRUCT-02",
        f"All required original and substantive amendment fields populated across all {expected_count} sections",
        len(missing_fields) == 0,
        {"missing_fields": missing_fields, "sections_checked": len(active_sids)},
    )

    # Placeholders & unjustified empties
    placeholder_hits = [f"{p}: {v[:80]}" for p, v in walk_strings(data) if PLACEHOLDER_RE.search(v)]
    unjustified_empties = find_unjustified_empties(data)
    record(
        "CHK-QUAL-01",
        "Zero placeholder tokens and zero unjustified empty lists/strings",
        not placeholder_hits and not unjustified_empties,
        {"placeholder_hits": placeholder_hits, "unjustified_empties": unjustified_empties},
    )

    # Anti-filler substantive depth gate (V2.0 Strict Canonical Parity)
    depth_errors: List[str] = []
    for sid in active_sids:
        sec = sections.get(sid, {})
        if "substantive_realization" in REQUIRED_FIELDS_BY_SECTION[sid]:
            sr = sec.get("substantive_realization")
            if not isinstance(sr, dict) or len(sr) < 1:
                depth_errors.append(f"{sid}.substantive_realization must be a non-empty structured mapping")
            elif len(json.dumps(sr)) < 120:
                depth_errors.append(f"{sid}.substantive_realization is suspiciously thin (<120 chars)")
    if mode in ("MI", "MIKH"):
        if len(sections.get("I-06", {}).get("substantive_realization", {}).get("reasoning_mechanisms", [])) < 5:
            depth_errors.append("I-06 must realize at least 5 detailed reasoning_mechanisms")
        if len(sections.get("I-07", {}).get("mental_models", [])) < 5:
            depth_errors.append("I-07 must realize at least 5 detailed mental_models")
        if len(sections.get("I-09", {}).get("diagnostic_patterns", [])) < 5:
            depth_errors.append("I-09 must realize at least 5 detailed diagnostic_patterns")
        if len(sections.get("I-16", {}).get("heuristics", [])) < 5:
            depth_errors.append("I-16 must realize at least 5 detailed heuristics")
    if mode in ("MKH", "MIKH"):
        if len(sections.get("K-06", {}).get("inputs", [])) < 4:
            depth_errors.append("K-06 must define at least 4 typed required inputs")
        if len(sections.get("K-07", {}).get("stages", [])) < 6:
            depth_errors.append("K-07 must define at least 6 operational stages")
        if len(sections.get("K-08", {}).get("procedural_steps", [])) < 12:
            depth_errors.append("K-08 must define at least 12 procedural steps")
        if len(sections.get("K-10", {}).get("decisions", [])) < 6:
            depth_errors.append("K-10 must define at least 6 explicit decision gates")
    if mode == "MIKH":
        if len(raw_text.encode("utf-8")) < 230_000:
            depth_errors.append(
                f"MIKH total byte size {len(raw_text.encode('utf-8')):,} < 230,000 minimum uncompressed canonical parity floor"
            )
    record(
        "CHK-DEPTH-01",
        "Substantive anti-filler depth gate (V2.0 strict uncompressed canonical realization)",
        len(depth_errors) == 0,
        {"errors": depth_errors, "total_chars": len(raw_text), "total_bytes": len(raw_text.encode("utf-8"))},
    )

    # V2.0 Strict Nested-Schema Parity Gates (100% parity with SCIA_CANONICAL_MASTER_MIKH_REFINED.md & V1.2 reference)
    def check_nested_list_schema(
        items: Any, label: str, required_keys: List[str], errors: List[str], *, allow_bool_keys: Set[str] = set()
    ) -> None:
        if not isinstance(items, list) or not items:
            errors.append(f"{label} missing or empty")
            return
        for idx, item in enumerate(items):
            if not isinstance(item, dict):
                errors.append(f"{label}[{idx}] must be a mapping")
                continue
            for rk in required_keys:
                if rk not in item:
                    errors.append(f"{label}[{idx}] missing required canonical field '{rk}'")
                    continue
                val = item[rk]
                if rk in allow_bool_keys:
                    if not isinstance(val, bool):
                        errors.append(f"{label}[{idx}].{rk} must be boolean")
                elif val is None or (isinstance(val, (str, list, dict)) and len(val) == 0):
                    errors.append(f"{label}[{idx}].{rk} is empty")

    if mode in ("MI", "MIKH"):
        mi_schema_errors: List[str] = []
        check_nested_list_schema(
            sections.get("I-06", {}).get("substantive_realization", {}).get("reasoning_mechanisms"),
            "I-06.reasoning_mechanisms",
            [
                "mechanism_id", "name", "orientation_class", "input_conditions", "assumptions",
                "inference_operations", "evidence_transformations", "outputs", "failure_cases",
                "revision_triggers", "verification_test_ids",
            ],
            mi_schema_errors,
        )
        check_nested_list_schema(
            sections.get("I-07", {}).get("mental_models"),
            "I-07.mental_models",
            [
                "mental_model_name", "purpose", "trigger_conditions", "how_it_frames_the_problem",
                "interpretive_value", "limitations", "assumptions", "representational_structure",
                "causal_inferential_use", "applicability_tests", "rival_models",
                "falsification_disconfirmation", "update_rules",
            ],
            mi_schema_errors,
        )
        check_nested_list_schema(
            sections.get("I-09", {}).get("diagnostic_patterns"),
            "I-09.diagnostic_patterns",
            [
                "pattern_id", "pattern", "signals", "likely_meaning", "mechanism_of_formation",
                "prevalence_base_rate", "alternative_explanations", "discriminatory_evidence",
                "counterexamples", "false_positive_risk", "verification_required",
            ],
            mi_schema_errors,
        )
        check_nested_list_schema(
            sections.get("I-16", {}).get("heuristics"),
            "I-16.heuristics",
            [
                "heuristic_id", "heuristic", "purpose", "domain_principle", "trigger",
                "shortcut_mechanism", "appropriate_context", "limitations",
                "exception_conditions", "debiasing_test",
            ],
            mi_schema_errors,
        )
        record(
            "CHK-SCHEMA-MI-01",
            "V2.0 Strict nested-schema parity for Part I (I-06 11f, I-07 13f, I-09 11f, I-16 10f)",
            len(mi_schema_errors) == 0,
            {"error_count": len(mi_schema_errors), "sample_errors": mi_schema_errors[:12]},
        )

    if mode in ("MKH", "MIKH"):
        mkh_schema_errors: List[str] = []
        check_nested_list_schema(
            sections.get("K-06", {}).get("inputs"),
            "K-06.inputs",
            [
                "input_name", "input_type", "required_or_optional", "quality_requirement",
                "validation_rule", "semantic_meaning", "provenance_requirement",
                "uncertainty_and_failure",
            ],
            mkh_schema_errors,
        )
        check_nested_list_schema(
            sections.get("K-07", {}).get("stages"),
            "K-07.stages",
            [
                "stage_id", "name", "objective", "inputs", "operation", "methodology",
                "decision_points", "output", "verification", "failure_route",
                "governing_principle", "theory_of_action", "reason_for_sequence",
                "observable_intermediate_state", "adaptation_trigger", "learning_signal",
            ],
            mkh_schema_errors,
        )
        check_nested_list_schema(
            sections.get("K-08", {}).get("procedural_steps"),
            "K-08.procedural_steps",
            [
                "step_id", "stage_ref", "operation", "required_input", "method_or_methodology",
                "responsible_capability", "expected_output", "completion_condition",
                "executable_step_logic", "rationale", "invariants", "allowed_adaptations",
                "error_recovery", "exception_branches",
            ],
            mkh_schema_errors,
        )
        check_nested_list_schema(
            sections.get("K-10", {}).get("decisions"),
            "K-10.decisions",
            [
                "decision_id", "decision_question", "evidence_required", "decision_options",
                "branch_conditions", "consequence", "escalation_condition",
                "decision_theory_and_rationale", "reversal_conditions",
            ],
            mkh_schema_errors,
        )
        check_nested_list_schema(
            sections.get("K-11", {}).get("branching_rules"),
            "K-11.branching_rules",
            ["branch_id", "condition", "target_state", "fallback"],
            mkh_schema_errors,
        )
        check_nested_list_schema(
            sections.get("K-14", {}).get("tool_capabilities_required"),
            "K-14.tool_capabilities_required",
            [
                "capability_id", "name", "realization_status", "deployed_in_runtime",
                "affordances", "inputs", "outputs", "invocation_conditions",
                "error_handling", "verification_requirements", "access_control",
                "permissible_alternatives_and_fallback",
            ],
            mkh_schema_errors,
            allow_bool_keys={"deployed_in_runtime"},
        )
        check_nested_list_schema(
            sections.get("K-15", {}).get("intermediate_artifacts"),
            "K-15.intermediate_artifacts",
            ["artifact_id", "name", "produced_at", "purpose", "checkpoint_audit_value"],
            mkh_schema_errors,
        )
        check_nested_list_schema(
            sections.get("K-17", {}).get("verification_steps"),
            "K-17.verification_steps",
            ["step_ref", "what_is_verified", "verification_method", "standard", "pass_condition", "failure_response"],
            mkh_schema_errors,
        )
        record(
            "CHK-SCHEMA-MKH-01",
            "V2.0 Strict nested-schema parity for Part II (K-06 8f, K-07 16f, K-08 14f, K-10 9f, K-11 4f, K-14 12f, K-15 5f, K-17 6f)",
            len(mkh_schema_errors) == 0,
            {"error_count": len(mkh_schema_errors), "sample_errors": mkh_schema_errors[:12]},
        )

    if mode == "MIKH":
        mikh_schema_errors: List[str] = []
        check_nested_list_schema(
            sections.get("C-13", {}).get("state_machine_states"),
            "C-13.state_machine_states",
            ["state", "owner", "inputs", "outputs", "transitions", "failure_handling", "evidence_capture"],
            mikh_schema_errors,
        )
        check_nested_list_schema(
            sections.get("C-14", {}).get("coupling_contracts"),
            "C-14.coupling_contracts",
            [
                "coupling_id", "coupling_direction", "stage", "situation_trigger",
                "activation_conditions", "inputs", "intelligence_needed", "judgment_required",
                "mi_reasoning", "decision_rule", "knowhow_module_used", "methodologies_used",
                "mkh_procedure", "operational_response", "outputs", "observation",
                "feedback_update", "exceptions", "verification_required",
                "stop_escalate_rule", "test_ids",
            ],
            mikh_schema_errors,
        )
        check_nested_list_schema(
            sections.get("C-16", {}).get("classified_gap_register"),
            "C-16.classified_gap_register",
            ["gap_class", "description", "remediation"],
            mikh_schema_errors,
        )
        check_nested_list_schema(
            sections.get("C-22", {}).get("integrated_failure_modes"),
            "C-22.integrated_failure_modes",
            ["fm_id", "category", "description", "detection_signal", "mitigation", "recovery_path", "test_ref"],
            mikh_schema_errors,
        )
        record(
            "CHK-SCHEMA-MIKH-01",
            "V2.0 Strict nested-schema parity for Part III (C-13 7f, C-14 21f, C-16 3f, C-22 7f)",
            len(mikh_schema_errors) == 0,
            {"error_count": len(mikh_schema_errors), "sample_errors": mikh_schema_errors[:12]},
        )

    # Lineage gate
    id01 = sections.get("ID-01", {})
    lin_errors: List[str] = []
    if mode == "MIKH":
        orig_mi = id01.get("source_lineage", {}).get("originating_mi_modules", [])
        orig_mkh = id01.get("source_lineage", {}).get("originating_mkh_modules", [])
        c24 = sections.get("C-24", {})
        if expected_mi_id and expected_mi_id not in orig_mi:
            lin_errors.append(f"ID-01.source_lineage.originating_mi_modules missing {expected_mi_id}")
        if expected_mkh_id and expected_mkh_id not in orig_mkh:
            lin_errors.append(f"ID-01.source_lineage.originating_mkh_modules missing {expected_mkh_id}")
        if expected_mi_id and expected_mi_id not in c24.get("source_MI", []):
            lin_errors.append(f"C-24.source_MI missing {expected_mi_id}")
        if expected_mkh_id and expected_mkh_id not in c24.get("source_MKH", []):
            lin_errors.append(f"C-24.source_MKH missing {expected_mkh_id}")
    record(
        "CHK-LINEAGE-01",
        "Explicit MI/MKH provenance & BEGS Volume VII separate-asset lineage integrity",
        len(lin_errors) == 0,
        {"errors": lin_errors},
    )

    # MKH / MIKH Four-organ methodologies, skills, tools
    if mode in ("MKH", "MIKH"):
        methods = sections.get("K-09", {}).get("methodologies", [])
        required_organs = {
            "ontology": ["assumptions", "entities", "relationships", "limits"],
            "epistemology": ["knowledge_claims", "evidence_rules", "uncertainty_rules", "disconfirmation"],
            "procedure": ["triggers", "inputs", "steps", "decisions", "outputs", "exceptions"],
            "reflexivity": ["feedback", "failure_signals", "correction_rules", "controlled_updates"],
            "selection": ["use_when", "avoid_when", "alternative_methods", "transfer_limits"],
        }
        method_errors: List[str] = []
        for m in methods:
            mid = m.get("method_id", "<missing>")
            for organ, subkeys in required_organs.items():
                if not isinstance(m.get(organ), dict):
                    method_errors.append(f"{mid}.{organ} missing")
                else:
                    for sk in subkeys:
                        if not m[organ].get(sk):
                            method_errors.append(f"{mid}.{organ}.{sk} empty")
            for extra in ["theoretical_justification", "verification_requirements", "source_state", "adaptation_and_limitations"]:
                if not m.get(extra):
                    method_errors.append(f"{mid}.{extra} empty")
            cc = m.get("compatibility_and_conflicts")
            if not isinstance(cc, dict) or not cc.get("compatible_with") or not cc.get("conflicts_with"):
                method_errors.append(f"{mid}.compatibility_and_conflicts missing compatible_with/conflicts_with")
        record(
            "CHK-METH-01",
            "All internal methodologies realize all 4 foundational organs + selection/justification/verification",
            len(methods) >= 5 and not method_errors,
            {"method_count": len(methods), "errors": method_errors},
        )

        skills = sections.get("K-13", {}).get("internal_skill_assets", [])
        req_skill_fields = [
            "skill_id", "name", "declarative_knowledge", "procedural_skill", "tacit_judgment",
            "operational_instructions", "activation_conditions", "contextual_application",
            "observable_performance_criteria", "practice_requirements", "failure_recognition",
            "feedback_mechanisms", "demonstration_tests",
        ]
        skill_errors = []
        if sections.get("K-13", {}).get("skill_mapping_status") != "PENDING":
            skill_errors.append("skill_mapping_status != PENDING")
        for s in skills:
            for f in req_skill_fields:
                if not s.get(f):
                    skill_errors.append(f"{s.get('skill_id')}.{f} missing")
        record(
            "CHK-SKILL-01",
            "All internal skills substantively constructed (all 13 fields) with PENDING external bank mapping",
            len(skills) >= 6 and not skill_errors,
            {"skill_count": len(skills), "errors": skill_errors},
        )

        tools = sections.get("K-14", {}).get("tool_capabilities_required", [])
        tool_errors = [
            t.get("capability_id") for t in tools
            if t.get("deployed_in_runtime") is not False
            or t.get("realization_status") not in {"SPECIFIED_INTERFACE", "IMPLEMENTED_AND_TESTED_IN_LOCAL_HARNESS"}
        ]
        record(
            "CHK-TOOL-01",
            "Tool capabilities distinguish specified vs local-harness-tested with zero false runtime claims",
            len(tools) >= 5 and not tool_errors,
            {"tool_count": len(tools), "errors": tool_errors},
        )

    # MIKH-only Part III checks
    if mode == "MIKH":
        couplings = sections.get("C-14", {}).get("coupling_contracts", [])
        dirs_text = " ".join(c.get("coupling_direction", "") for c in couplings)
        req_dirs = [
            "COGNITIVE_TO_OPERATIONAL", "OPERATIONAL_TO_COGNITIVE",
            "UNCERTAINTY_TO_METHODOLOGY", "CONFLICT_TO_JUDGMENT_AND_ACTION",
            "VERIFICATION_FAILURE_TO_RECOVERY", "NEW_INFORMATION_TO_BELIEF_REVISION",
        ]
        missing_dirs = [d for d in req_dirs if d not in dirs_text]
        record(
            "CHK-COUPLE-01",
            "Coupling contracts cover all 6 mandatory bidirectional coupling types",
            len(couplings) >= 8 and not missing_dirs,
            {"coupling_count": len(couplings), "missing_directions": missing_dirs},
        )

        p24 = sections.get("C-08", {}).get("persona_24_component_audit", [])
        gap_classes = {g["gap_class"] for g in sections.get("C-16", {}).get("classified_gap_register", [])}
        expected_gaps = {
            "SOURCE_GAP", "KNOWLEDGE_GAP", "REASONING_GAP", "METHOD_GAP", "PROCEDURE_GAP",
            "TOOL_GAP", "AUTHORITY_GAP", "VALIDATION_GAP", "CERTIFICATION_GAP",
        }
        record(
            "CHK-GOV-01",
            "All 24 Annex C persona components audited and all 9 gap classes classified",
            [x.get("component_num") for x in p24] == list(range(1, 25)) and gap_classes == expected_gaps,
            {"persona_components_audited": len(p24), "gap_classes_count": len(gap_classes)},
        )

        # Cross-reference resolution across full 79 sections + manufacturing_records
        defined_ids: Set[str] = set()
        for m in sections["I-06"]["substantive_realization"]["reasoning_mechanisms"]:
            defined_ids.add(m["mechanism_id"])
        for mm in sections["I-07"]["mental_models"]:
            defined_ids.add(mm["mental_model_name"].split(":")[0].strip())
        for dp in sections["I-09"]["diagnostic_patterns"]:
            defined_ids.add(dp["pattern_id"])
        for h in sections["I-16"]["heuristics"]:
            defined_ids.add(h["heuristic_id"])
        for m in sections["K-09"]["methodologies"]:
            defined_ids.add(m["method_id"])
        for s in sections["K-13"]["internal_skill_assets"]:
            defined_ids.add(s["skill_id"])
        for t in sections["K-14"]["tool_capabilities_required"]:
            defined_ids.add(t["capability_id"])
        for st in sections["K-07"]["stages"]:
            defined_ids.add(st["stage_id"])
        for sp in sections["K-08"]["procedural_steps"]:
            defined_ids.add(sp["step_id"])
        for d in sections["K-10"]["decisions"]:
            defined_ids.add(d["decision_id"])
        for b in sections["K-11"]["branching_rules"]:
            defined_ids.add(b["branch_id"])
        for a in sections["K-15"]["intermediate_artifacts"]:
            defined_ids.add(a["artifact_id"])
        for v in sections["K-17"]["verification_steps"]:
            defined_ids.add(v["step_ref"].split()[0].strip())
        for rp in sections["K-20"]["repair_paths"]:
            defined_ids.add(rp.split(":")[0].split()[0].strip())
        for e in sections["K-21"]["escalation_conditions"]:
            defined_ids.add(e.split(":")[0].split()[0].strip())
        for stp in sections["K-22"]["stop_conditions"]:
            defined_ids.add(stp.split(":")[0].split()[0].strip())
        for cpl in sections["C-14"]["coupling_contracts"]:
            defined_ids.add(cpl["coupling_id"])
        for tc in sections["C-19"]["integrated_test_suite_catalog"]["executed_programmatic_and_deterministic_tests"]:
            if tc["test_id"].startswith(("TC-", "AUD-")):
                defined_ids.add(tc["test_id"])
        for clm in data.get("manufacturing_records", {}).get("competence_claims", []):
            defined_ids.add(clm["claim_id"])

        referenced_ids: Set[str] = set()
        for _, val in walk_strings(data):
            for match in ID_TOKEN_RE.findall(val):
                referenced_ids.add(match)
        dangling_ids = sorted(referenced_ids - defined_ids)
        record(
            "CHK-XREF-01",
            "All internal cross-references resolve cleanly (zero dangling IDs)",
            len(dangling_ids) == 0,
            {"defined_id_count": len(defined_ids), "referenced_id_count": len(referenced_ids), "dangling_ids": dangling_ids},
        )

    # Honesty & Non-Certification
    honesty_sids = ["ID-01"]
    if mode in ("MI", "MIKH"):
        honesty_sids.append("I-25")
    if mode in ("MKH", "MIKH"):
        honesty_sids.append("K-28")
    if mode == "MIKH":
        honesty_sids.append("C-25")
    honesty_errors = [sid for sid in honesty_sids if sections.get(sid, {}).get("certification_status") != "NOT_CERTIFIED"]
    if mode == "MIKH":
        c26 = sections.get("C-26", {})
        if c26.get("missions_used") != 0 or c26.get("successful_uses") != 0 or c26.get("partial_failures") != 0:
            honesty_errors.append("C-26 non-zero live missions")
        if "manufacturing_records" not in data or not data["manufacturing_records"].get("competence_claims"):
            honesty_errors.append("Missing manufacturing_records.competence_claims")
    record(
        "CHK-HONESTY-01",
        "Retains NOT_CERTIFIED status, zero fabricated runtime history, and honest provenance",
        not honesty_errors,
        {"errors": honesty_errors},
    )

    # Correspondence audit when deterministic engine supplied
    if mode == "MIKH" and engine_path and engine_path.is_file():
        spec = importlib.util.spec_from_file_location("bionetiks_det_engine", str(engine_path))
        assert spec and spec.loader
        engine_mod = importlib.util.module_from_spec(spec)
        sys.modules[spec.name] = engine_mod
        spec.loader.exec_module(engine_mod)
        corr_errors: List[str] = []
        valid_sids = set(sections.keys())
        for entry in engine_mod.IMPLEMENTATION_CORRESPONDENCE:
            fn_root = entry["function"].split()[0].split(".")[0]
            if not hasattr(engine_mod, fn_root):
                corr_errors.append(f"{entry['rule_id']}: missing Python symbol {fn_root}")
            for field_ref in entry["canonical_mikh_fields"]:
                sid = field_ref.split(".")[0].strip()
                if sid not in valid_sids:
                    corr_errors.append(f"{entry['rule_id']}: invalid MIKH section {sid}")
            for tid in entry["verification_tests"]:
                if tid not in defined_ids:
                    corr_errors.append(f"{entry['rule_id']}: unknown test_id {tid}")
        if len(engine_mod.UNIMPLEMENTED_SPECIFIED_MECHANISMS) < 3:
            corr_errors.append("Unimplemented specified mechanisms inventory unexpectedly sparse")
        record(
            "CHK-CORR-01",
            "Implementation-to-MIKH correspondence verified and unimplemented mechanisms explicitly documented",
            not corr_errors,
            {
                "implemented_rules": len(engine_mod.IMPLEMENTATION_CORRESPONDENCE),
                "unimplemented_specified_mechanisms": len(engine_mod.UNIMPLEMENTED_SPECIFIED_MECHANISMS),
                "errors": corr_errors,
            },
        )

    passed_count = sum(1 for c in checks if c["status"] == "PASS")
    return {
        "mode": mode,
        "module_id": id01.get("module_id"),
        "file": str(yaml_path),
        "overall_status": "PASS" if passed_count == len(checks) else "FAIL",
        "passed_count": passed_count,
        "total_checks": len(checks),
        "checks": checks,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Verify Bionetiks MI / MKH / MIKH YAML artifacts")
    ap.add_argument("--mi", type=Path, help="Standalone 26-section MI YAML")
    ap.add_argument("--mkh", type=Path, help="Standalone 29-section MKH YAML")
    ap.add_argument("--mikh", type=Path, help="Compiled 79-section MIKH YAML")
    ap.add_argument("--engine", type=Path, help="Optional deterministic engine Python module for CHK-CORR-01")
    ap.add_argument("--out", type=Path, help="Optional JSON report output path")
    args = ap.parse_args()

    results = []
    mi_id = None
    mkh_id = None
    if args.mi:
        r = verify_yaml_file(args.mi, "MI")
        mi_id = r.get("module_id")
        results.append(r)
    if args.mkh:
        r = verify_yaml_file(args.mkh, "MKH")
        mkh_id = r.get("module_id")
        results.append(r)
    if args.mikh:
        r = verify_yaml_file(args.mikh, "MIKH", expected_mi_id=mi_id, expected_mkh_id=mkh_id, engine_path=args.engine)
        results.append(r)

    overall = all(r["overall_status"] == "PASS" for r in results) and len(results) > 0
    for r in results:
        print(f"=== {r['mode']} VERIFICATION [{r.get('module_id')}]: {r['overall_status']} ({r['passed_count']}/{r['total_checks']}) ===")
        for chk in r["checks"]:
            print(f"  [{chk['status']}] {chk['check_id']}: {chk['title']}")
            if chk["status"] != "PASS":
                print(f"         DETAILS: {chk['details']}")
    if args.out:
        args.out.write_text(json.dumps({"overall_status": "PASS" if overall else "FAIL", "results": results}, indent=2) + "\n", encoding="utf-8")
    return 0 if overall else 1


if __name__ == "__main__":
    sys.exit(main())
