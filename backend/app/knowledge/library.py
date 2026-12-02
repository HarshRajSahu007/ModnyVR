"""Loads, validates and versions the knowledge library in backend/knowledge.

Each Markdown file has YAML front matter (provenance and approval metadata) and
fenced ```yaml blocks marked with <!-- data:NAME -->. Prose is for reviewers;
the YAML blocks are what the application reads. Invalid files stop the backend
from starting, so a broken edit is caught before a session uses it.
"""
from __future__ import annotations

import hashlib
import math
import os
import re
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional

import yaml

KNOWLEDGE_ROOT = Path(os.getenv("KNOWLEDGE_DIR") or Path(__file__).resolve().parents[2] / "knowledge")
LEVELS = ("very_low", "low", "moderate", "high", "very_high")
BURDENS = ("none", "mild", "moderate", "severe")
WEIGHT_WORDS = ("common", "plausible", "uncommon", "complication")
MODALITIES = ("subjective", "visual", "both")
REPORTABILITY = ("patient", "clinician", "both")
AXIS_LEVELS = ("low", "medium", "high")
METHODS = ("external", "slit_lamp_diffuse", "slit_lamp_focal", "slit_lamp_optical_section", "lid_expression",
           "fluorescein_cobalt_blue", "visual_acuity", "refraction", "topography", "meibography")
FILE_STATUSES = ("draft", "review_requested", "approved", "rejected", "deprecated")
REQUIRED_PATHOLOGY_BLOCKS = ("pathology", "subtypes", "severity_model", "symptoms", "signs", "examination",
                             "management", "history", "dialogue", "render")
_FRONT_MATTER = re.compile(r"\A---\n(.*?)\n---\n", re.S)
_BLOCK = re.compile(r"<!-- data:([a-z_]+) -->\s*\n```yaml\n(.*?)\n```", re.S)


class KnowledgeError(ValueError):
    """Raised when a knowledge file is missing, malformed or fails validation."""


@dataclass
class KnowledgeFile:
    path: Path
    meta: Dict[str, Any]
    data: Dict[str, Any]
    sha256: str

    @property
    def id(self) -> str:
        return self.meta["id"]

    @property
    def status(self) -> str:
        return self.meta.get("content_status", "draft")

    @property
    def version(self) -> str:
        return str(self.meta.get("version", "0"))

    def provenance(self) -> Dict[str, Any]:
        return {"id": self.id, "version": self.version, "status": self.status, "sha256": self.sha256[:12],
                "reviewer": self.meta.get("reviewer"), "reviewer_role": self.meta.get("reviewer_role"),
                "review_date": str(self.meta["review_date"]) if self.meta.get("review_date") else None}


def parse_file(path: Path) -> KnowledgeFile:
    if not path.is_file():
        raise KnowledgeError(f"Missing knowledge file: {path}")
    text = path.read_text(encoding="utf-8")
    front = _FRONT_MATTER.match(text)
    if not front:
        raise KnowledgeError(f"{path}: missing YAML front matter")
    try:
        meta = yaml.safe_load(front.group(1)) or {}
    except yaml.YAMLError as error:
        raise KnowledgeError(f"{path}: invalid front matter ({error})") from error
    for key in ("id", "family", "version", "content_status"):
        if key not in meta:
            raise KnowledgeError(f"{path}: front matter needs '{key}'")
    if meta["content_status"] not in FILE_STATUSES:
        raise KnowledgeError(f"{path}: content_status must be one of {FILE_STATUSES}")
    if meta["content_status"] == "approved":
        missing = [key for key in ("reviewer", "reviewer_role", "review_date") if not meta.get(key)]
        if missing:
            raise KnowledgeError(f"{path}: approved files need {', '.join(missing)}")
    data: Dict[str, Any] = {}
    for name, body in _BLOCK.findall(text):
        if name in data:
            raise KnowledgeError(f"{path}: duplicate data block '{name}'")
        try:
            data[name] = yaml.safe_load(body)
        except yaml.YAMLError as error:
            raise KnowledgeError(f"{path}: invalid YAML in data block '{name}' ({error})") from error
    return KnowledgeFile(path, meta, data, hashlib.sha256(text.encode("utf-8")).hexdigest())


def _usable(item: Any, excluded: Iterable[str]) -> bool:
    return not (isinstance(item, dict) and item.get("status") in set(excluded))


class Library:
    """The versioned knowledge library: families A, B and C plus shared rules."""

    def __init__(self, root: Path = KNOWLEDGE_ROOT, mode: Optional[str] = None):
        self.root = Path(root)
        self.mode = (mode or os.getenv("KNOWLEDGE_MODE", "draft")).strip().lower()
        if self.mode not in ("draft", "approved"):
            raise KnowledgeError("KNOWLEDGE_MODE must be 'draft' or 'approved'")
        self.personality = parse_file(self.root / "A_personality" / "personality_and_behaviour.md")
        self.experience = parse_file(self.root / "B_experience_and_examination" / "experience_and_examination.md")
        self.identity = parse_file(self.root / "shared" / "identity_and_history.md")
        self.rules = parse_file(self.root / "shared" / "generation_rules.md")
        self.sources = parse_file(self.root / "sources.md")
        pathology_dir = self.root / "C_pathologies"
        all_pathologies = [parse_file(path) for path in sorted(pathology_dir.glob("*.md")) if not path.name.startswith("_")]
        errors: List[str] = []
        errors += validate_personality(self.personality)
        errors += validate_experience(self.experience)
        errors += validate_identity(self.identity)
        errors += validate_rules(self.rules)
        for item in all_pathologies:
            errors += validate_pathology(item)
        if errors:
            raise KnowledgeError("Knowledge library failed validation:\n- " + "\n- ".join(errors))
        excluded = self.rules.data["governance"].get("excluded_item_statuses", [])
        for item in all_pathologies:
            for block in ("symptoms", "signs"):
                item.data[block] = [entry for entry in item.data[block]
                                    if _usable(entry, excluded)
                                    and (self.mode != "approved" or entry.get("status", "approved") == "approved")]
        usable = ("approved",) if self.mode == "approved" else ("draft", "review_requested", "approved")
        self.pathologies: Dict[str, KnowledgeFile] = {
            item.id: item for item in all_pathologies if item.status in usable
        }
        self.excluded_pathologies = [item.id for item in all_pathologies if item.id not in self.pathologies]
        support = [self.personality, self.experience, self.identity, self.rules, self.sources]
        if self.mode == "approved" and any(item.status != "approved" for item in support):
            self.pathologies = {}
            self.excluded_pathologies = [item.id for item in all_pathologies]
        self.version = hashlib.sha256("|".join(
            f"{item.id}:{item.version}:{item.sha256}" for item in support + all_pathologies
        ).encode("utf-8")).hexdigest()[:12]

    def pathology(self, pathology_id: str) -> KnowledgeFile:
        try:
            return self.pathologies[pathology_id]
        except KeyError:
            raise KnowledgeError(f"Unknown or unavailable pathology: {pathology_id}") from None

    def files(self) -> List[KnowledgeFile]:
        return [self.personality, self.experience, self.identity, self.rules, self.sources, *self.pathologies.values()]

    def provenance(self, pathology_id: Optional[str] = None) -> Dict[str, Any]:
        used = [self.personality, self.experience, self.identity, self.rules, self.sources]
        if pathology_id in self.pathologies:
            used.append(self.pathologies[pathology_id])
        statuses = {item.status for item in used}
        return {"library_version": self.version, "mode": self.mode,
                "all_approved": statuses == {"approved"}, "files": [item.provenance() for item in used]}

    def summary(self) -> Dict[str, Any]:
        def describe(item: KnowledgeFile) -> Dict[str, Any]:
            return {"id": item.id, "title": item.meta.get("title"), "family": item.meta.get("family"),
                    "version": item.version, "content_status": item.status,
                    "reviewer": item.meta.get("reviewer"), "file": str(item.path.relative_to(self.root))}
        return {"library_version": self.version, "mode": self.mode,
                "pathologies": [describe(item) for item in self.pathologies.values()],
                "excluded_pathologies": self.excluded_pathologies,
                "supporting_files": [describe(item) for item in (self.personality, self.experience, self.identity, self.rules, self.sources)]}

    # ---- convenience views -------------------------------------------------------------------
    def diagnosis_terms(self) -> List[str]:
        """Every word that would reveal any condition if the patient said it first."""
        terms = set()
        for item in self.pathologies.values():
            terms.update(term.lower() for term in item.data["pathology"].get("patient_must_not_say", []))
            terms.add(item.data["pathology"]["name"].lower())
        return sorted(terms)

    def traits(self) -> Dict[str, str]:
        return self.personality.data["traits"]

    def behaviour_dimensions(self) -> Dict[str, Any]:
        return self.personality.data["behaviour_dimensions"]


# ---- validation ----------------------------------------------------------------------------

def _need(errors: List[str], where: str, condition: bool, message: str) -> None:
    if not condition:
        errors.append(f"{where}: {message}")


def _valid_weights(weights: Any, keys: Iterable[str], probability: bool = False) -> bool:
    if not isinstance(weights, dict) or set(weights) != set(keys):
        return False
    return all(isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value)
               and 0 <= value <= (1 if probability else math.inf) for value in weights.values())


def _weighted_pool(errors: List[str], where: str, pool: Any) -> None:
    _need(errors, where, isinstance(pool, list) and pool, "must be a non-empty list")
    for entry in pool or []:
        _need(errors, where, isinstance(entry, dict) and "value" in entry and float(entry.get("weight", 0)) > 0,
              f"entry {entry!r} needs 'value' and a positive 'weight'")


def validate_pathology(item: KnowledgeFile) -> List[str]:
    errors: List[str] = []
    where = item.path.name
    for block in REQUIRED_PATHOLOGY_BLOCKS:
        _need(errors, where, block in item.data, f"missing data block '{block}'")
    if errors:
        return errors
    data = item.data
    profile = data["pathology"]
    _need(errors, where, profile.get("id") == item.id == item.path.stem, "pathology id, front-matter id and file name must match")
    for key in ("name", "summary", "exam_view", "age", "laterality_weights"):
        _need(errors, where, key in profile, f"pathology needs '{key}'")
    age = profile.get("age", {})
    _need(errors, where, age.get("min", 0) <= age.get("mode", 0) <= age.get("max", 0), "age needs min <= mode <= max")
    forbidden = [term.lower() for term in profile.get("patient_must_not_say", [])] + [str(profile.get("name", "")).lower()]

    subtypes = data["subtypes"]
    subtype_ids = [entry.get("id") for entry in subtypes]
    _need(errors, where, len(subtype_ids) == len(set(subtype_ids)) and subtype_ids, "subtype ids must be unique and non-empty")
    variant_ids = set()
    for entry in subtypes:
        _need(errors, where, float(entry.get("weight", 0)) > 0, f"subtype {entry.get('id')} needs a positive weight")
        for variant in entry.get("variants", []):
            variant_ids.add(variant.get("id"))
            _need(errors, where, float(variant.get("weight", 0)) > 0, f"variant {variant.get('id')} needs a positive weight")

    model = data["severity_model"]
    _need(errors, where, tuple(model.get("levels", ())) == LEVELS, f"severity_model.levels must be {list(LEVELS)}")
    weights = model.get("selection_weights")
    valid_selection = _valid_weights(weights, LEVELS)
    _need(errors, where, valid_selection and sum(weights.values()) > 0,
          "selection_weights needs all five levels with finite non-negative weights and at least one positive weight")
    for level in LEVELS:
        burden = model.get("symptom_burden", {}).get(level)
        valid_burden = _valid_weights(burden, BURDENS, probability=True)
        _need(errors, where, valid_burden, f"symptom_burden.{level} needs {list(BURDENS)} with finite probabilities from 0 to 1")
        if valid_burden:
            _need(errors, where, abs(sum(burden.values()) - 1.0) < 0.011, f"symptom_burden.{level} must sum to 1")

    render_parameters = (data["render"] or {}).get("parameters", {}) or {}
    for name, spec in render_parameters.items():
        _need(errors, where, spec.get("type") in ("float", "range", "int", "enum", "bool"), f"render parameter {name} has an unknown type")
        for level in ("healthy",) + LEVELS:
            _need(errors, where, level in spec, f"render parameter {name} needs a value for {level}")
            if spec.get("type") == "range" and level in spec:
                low, high = spec[level]
                _need(errors, where, low <= high, f"render parameter {name}.{level} needs min <= max")

    sign_ids = [entry.get("id") for entry in data["signs"]]
    symptom_ids = []
    for entry in data["symptoms"]:
        sid = entry.get("id")
        symptom_ids.append(sid)
        here = f"{where} symptom {sid}"
        for key in ("label", "patient_words", "modality", "reportability", "weight", "severity_descriptions"):
            _need(errors, here, key in entry, f"needs '{key}'")
        _need(errors, here, entry.get("modality") in MODALITIES, f"modality must be one of {MODALITIES}")
        _need(errors, here, entry.get("reportability") in REPORTABILITY, f"reportability must be one of {REPORTABILITY}")
        _need(errors, here, entry.get("weight") in WEIGHT_WORDS, f"weight must be one of {WEIGHT_WORDS}")
        _need(errors, here, set(entry.get("severity_descriptions", {})) == set(LEVELS), "needs a description for all five levels")
        _need(errors, here, set(entry.get("subtype_affinity", {})) <= set(subtype_ids), "subtype_affinity keys must be subtype ids")
        _need(errors, here, entry.get("min_disease_severity", "very_low") in LEVELS, "min_disease_severity must be a level")
        _need(errors, here, entry.get("requires_sign") in (None, *sign_ids), "requires_sign must be a sign id")
        awareness = entry.get("awareness_probability", {})
        _need(errors, here, isinstance(awareness, dict) and set(awareness) <= set(LEVELS)
              and _valid_weights(awareness, awareness.keys(), probability=True),
              "awareness_probability must use levels and finite probabilities from 0 to 1")
        weight = entry.get("parameter_weight")
        if weight:
            _need(errors, here, weight.get("parameter") in render_parameters, "parameter_weight must name a render parameter")
        patient_text = " ".join([entry.get("patient_words", "")] + list(entry.get("severity_descriptions", {}).values())).lower()
        for term in forbidden:
            _need(errors, here, term not in patient_text, f"patient wording must not contain the diagnosis term '{term}'")
    _need(errors, where, len(symptom_ids) == len(set(symptom_ids)), "symptom ids must be unique")

    _need(errors, where, len(sign_ids) == len(set(sign_ids)), "sign ids must be unique")
    for entry in data["signs"]:
        here = f"{where} sign {entry.get('id')}"
        _need(errors, here, "label" in entry and "detect_with" in entry, "needs 'label' and 'detect_with'")
        _need(errors, here, set(entry.get("detect_with", [])) <= set(METHODS), f"detect_with must use {METHODS}")
        _need(errors, here, set(entry.get("subtypes", subtype_ids)) <= set(subtype_ids), "subtypes must be subtype ids")
        _need(errors, here, set(entry.get("variants", [])) <= variant_ids, "variants must be variant ids")
        if "parameter" in entry:
            _need(errors, here, entry["parameter"] in render_parameters, "parameter must be a render parameter")
            _need(errors, here, "template" in entry, "parameter signs need a template")
            bands = [band["max"] for band in entry.get("bands", [])]
            _need(errors, here, bands == sorted(bands), "bands must be in ascending order")
        else:
            _need(errors, here, set(entry.get("by_severity", {})) == set(LEVELS), "by_severity needs all five levels")
        probabilities = entry.get("presence_probability", {})
        _need(errors, here, isinstance(probabilities, dict) and set(probabilities) <= set(LEVELS)
              and _valid_weights(probabilities, probabilities.keys(), probability=True),
              "presence_probability must use levels and finite probabilities from 0 to 1")
        _need(errors, here, entry.get("requires_sign") in (None, *sign_ids), "requires_sign must be a sign id")
        _need(errors, here, set(entry.get("min_level_by_subtype", {})) <= set(subtype_ids), "min_level_by_subtype keys must be subtypes")

    exam = data["examination"]
    for step in exam.get("steps", []):
        _need(errors, where, step.get("method") in METHODS, f"step {step.get('id')} has unknown method")
        _need(errors, where, set(step.get("reveals", [])) <= set(sign_ids), f"step {step.get('id')} reveals unknown signs")
    _need(errors, where, isinstance(exam.get("questions_to_ask"), list), "examination needs questions_to_ask")

    history = data["history"]
    for pool in ("onset", "duration", "pattern", "progression", "previous_episodes", "previous_treatment"):
        _weighted_pool(errors, f"{where} history.{pool}", history.get(pool))
    for archetype in data.get("archetypes", []) or []:
        here = f"{where} archetype {archetype.get('id')}"
        _need(errors, here, archetype.get("disease_severity", "moderate") in LEVELS, "disease_severity must be a level")
        _need(errors, here, archetype.get("symptom_burden", "mild") in BURDENS, "symptom_burden must be a burden")
        _need(errors, here, archetype.get("subtype", subtype_ids[0]) in subtype_ids, "subtype must be a subtype id")
        _need(errors, here, set(archetype.get("required_symptoms", [])) <= set(symptom_ids), "required_symptoms must be symptom ids")
    return errors


def validate_personality(item: KnowledgeFile) -> List[str]:
    errors: List[str] = []
    where = item.path.name
    axes = item.data.get("axes", {})
    for axis in ("anxiety", "cooperation"):
        levels = axes.get(axis, {}).get("levels", {})
        _need(errors, where, set(levels) == set(AXIS_LEVELS), f"axis {axis} needs levels {AXIS_LEVELS}")
        for level, body in levels.items():
            _need(errors, where, bool(body.get("description")), f"{axis}.{level} needs a description")
    for name, dimension in item.data.get("behaviour_dimensions", {}).items():
        _need(errors, where, set(dimension.get("levels", {})) == set(AXIS_LEVELS), f"dimension {name} needs levels {AXIS_LEVELS}")
    _need(errors, where, bool(item.data.get("traits")), "needs traits")
    _need(errors, where, bool(item.data.get("global_rules")), "needs global_rules")
    return errors


def validate_experience(item: KnowledgeFile) -> List[str]:
    errors: List[str] = []
    where = item.path.name
    stages = item.data.get("stages", [])
    ids = [stage.get("id") for stage in stages]
    _need(errors, where, stages and len(ids) == len(set(ids)), "stage ids must be unique")
    for stage in stages:
        for key in ("goals", "student_good", "student_poor", "patient_behaviour", "assistant_prompts", "assessment_evidence"):
            _need(errors, where, key in stage, f"stage {stage.get('id')} needs '{key}'")
        for key in ("goals", "student_good", "student_poor", "patient_behaviour"):
            for entry in stage.get(key, []):
                _need(errors, where, isinstance(entry, str),
                      f"stage {stage.get('id')}.{key} item is not plain text (quote lines containing ': '): {entry!r}")
    for key in ("patient_realism", "voice_only_limits", "feedback_method", "active_listening"):
        for entry in item.data.get(key, []) or []:
            _need(errors, where, isinstance(entry, str), f"{key} item is not plain text: {entry!r}")
    for key in ("consultation_topics", "examination_commands", "assistant_intents", "jargon", "out_of_scope", "assessment_map"):
        _need(errors, where, key in item.data, f"missing data block '{key}'")
    for command in item.data.get("examination_commands", []):
        try:
            re.compile(command["pattern"])
        except (KeyError, re.error) as error:
            errors.append(f"{where}: bad command pattern {command!r} ({error})")
    for category, stage_ids in item.data.get("assessment_map", {}).items():
        _need(errors, where, set(stage_ids) <= set(ids), f"assessment_map.{category} names unknown stages")
    return errors


def validate_identity(item: KnowledgeFile) -> List[str]:
    errors: List[str] = []
    where = item.path.name
    identity = item.data.get("identity", {})
    for gender in identity.get("gender_weights", {}):
        _need(errors, where, identity.get("first_names", {}).get(gender), f"needs first names for {gender}")
        _need(errors, where, gender in identity.get("pronouns", {}), f"needs pronouns for {gender}")
    _need(errors, where, bool(identity.get("surnames")) and bool(identity.get("occupations")), "needs surnames and occupations")
    history = item.data.get("general_history", {})
    for pool in ("medical_history", "allergies", "family_eye_history", "ocular_history", "last_eye_test", "smoking", "driving", "screen_use"):
        _weighted_pool(errors, f"{where} general_history.{pool}", history.get(pool))
    return errors


def validate_rules(item: KnowledgeFile) -> List[str]:
    errors: List[str] = []
    where = item.path.name
    rules = item.data.get("rules", {})
    _need(errors, where, set(rules.get("weight_to_probability", {})) == set(WEIGHT_WORDS), "weight_to_probability needs every weight word")
    _need(errors, where, set(rules.get("burden_symptom_count", {})) == set(BURDENS), "burden_symptom_count needs every burden")
    _need(errors, where, "governance" in item.data, "missing governance block")
    return errors


@lru_cache(maxsize=1)
def get_library() -> Library:
    return Library()
