"""Synthetic patient / scenario generator.

Creates ONE fixed case for a session from the knowledge library: condition,
subtype, severity per eye, lesion parameters, clinician-only signs, symptom
burden, the patient's symptoms (each with its own severity), history, identity
and personality. Every random choice comes from one seeded generator, so a case
can be reproduced from its seed and the library version.
"""
from __future__ import annotations

import random
import re
import secrets
from datetime import date, datetime, timedelta, timezone
from typing import Any, Dict, List, Optional, Sequence

from .library import AXIS_LEVELS, BURDENS, LEVELS, KnowledgeError, Library

EYE_NAMES = ("right", "left")
SIDE_WORDS = {"nasal": "near my nose", "temporal": "on the side nearer my ear", "double-headed": "on both sides"}
LOCATION_WORDS = {"nasal": "nasal", "temporal": "temporal", "double-headed": "nasal and temporal"}
_IRREGULAR = {"have": "has", "are": "is", "do": "does"}
_SUBJECT_VERB = re.compile(r"my \{eyes\} (\w+)(?: or (\w+))?")


# ---- small helpers -------------------------------------------------------------------------

def level_label(level: str) -> str:
    return level.replace("_", " ")


def level_index(level: str) -> int:
    return LEVELS.index(level)


def _weighted(rng: random.Random, options: Dict[Any, float]) -> Any:
    keys = [key for key, weight in options.items() if float(weight) > 0]
    if not keys:
        raise KnowledgeError("No option has a positive weight")
    return rng.choices(keys, weights=[float(options[key]) for key in keys], k=1)[0]


def _pick(rng: random.Random, entries: Sequence[Dict[str, Any]], age: Optional[int] = None) -> Dict[str, Any]:
    usable = [entry for entry in entries
              if age is None or (entry.get("min_age", 0) <= age <= entry.get("max_age", 200))]
    return rng.choices(usable, weights=[float(entry.get("weight", 1)) for entry in usable], k=1)[0]


def _third_person(verb: str) -> str:
    if verb in _IRREGULAR:
        return _IRREGULAR[verb]
    if verb.endswith(("ch", "sh", "s", "x", "z")):
        return verb + "es"
    return verb + "s"


def render_words(text: str, eyes: Sequence[str], location: Optional[str] = None) -> str:
    """Fill {eyes} and {side}, making 'my {eyes} feel' agree when only one eye is affected."""
    if len(eyes) == 1:
        def agree(match: re.Match) -> str:
            first, second = match.group(1), match.group(2)
            joined = _third_person(first) + (f" or {_third_person(second)}" if second else "")
            return f"my {{eyes}} {joined}"
        text = _SUBJECT_VERB.sub(agree, text)
        eye_words = f"{eyes[0]} eye"
    else:
        eye_words = "eyes"
    return text.replace("{eyes}", eye_words).replace("{side}", SIDE_WORDS.get(location or "", "on the eye"))


def _sentence(text: str) -> str:
    text = text.strip()
    return (text[:1].upper() + text[1:]) if text else text


def laterality_text(eyes: Sequence[str]) -> str:
    return "both eyes" if len(eyes) == 2 else f"{eyes[0]} eye"


# ---- main entry point ----------------------------------------------------------------------

def generate_case(library: Library, *, pathology_id: Optional[str] = None, subtype: Optional[str] = None,
                  variant: Optional[str] = None, disease_severity: Optional[str] = None,
                  laterality: Optional[str] = None, archetype: Optional[str] = None,
                  symptom_burden: Optional[str] = None, seed: Optional[int] = None,
                  today: Optional[date] = None) -> Dict[str, Any]:
    if not library.pathologies:
        raise KnowledgeError("No pathologies are available in the current knowledge mode.")
    seed = int(seed) if seed is not None else secrets.randbits(32)
    rng = random.Random(seed)
    today = today or datetime.now(timezone.utc).date()
    rules = library.rules.data["rules"]

    if pathology_id is None:
        pathology_id = _weighted(rng, {pid: item.data["pathology"].get("selection_weight", 1)
                                       for pid, item in library.pathologies.items()})
    item = library.pathology(pathology_id)
    data = item.data
    profile = data["pathology"]

    preset: Dict[str, Any] = {}
    if archetype:
        matches = [entry for entry in data.get("archetypes", []) or [] if entry["id"] == archetype]
        if not matches:
            raise KnowledgeError(f"Unknown archetype '{archetype}' for {pathology_id}")
        preset = matches[0]
    subtype = subtype or preset.get("subtype")
    variant = variant or preset.get("variant")
    disease_severity = disease_severity or preset.get("disease_severity")
    laterality = laterality or preset.get("laterality")
    symptom_burden = symptom_burden or preset.get("symptom_burden")

    subtypes = {entry["id"]: entry for entry in data["subtypes"]}
    if subtype is None:
        subtype = _weighted(rng, {sid: entry["weight"] for sid, entry in subtypes.items()})
    if subtype not in subtypes:
        raise KnowledgeError(f"Unknown subtype '{subtype}' for {pathology_id}")
    subtype_entry = subtypes[subtype]
    variants = {entry["id"]: entry for entry in subtype_entry.get("variants", [])}
    if variant is None and variants:
        variant = _weighted(rng, {vid: entry["weight"] for vid, entry in variants.items()})
    if variant is not None and variant not in variants:
        raise KnowledgeError(f"Unknown variant '{variant}' for subtype {subtype}")

    model = data["severity_model"]
    level = disease_severity or _weighted(rng, model["selection_weights"])
    if level not in LEVELS:
        raise KnowledgeError(f"disease_severity must be one of {LEVELS}")

    laterality = laterality or _weighted(rng, profile["laterality_weights"])
    if laterality not in ("both eyes", "right eye", "left eye"):
        raise KnowledgeError("laterality must be 'both eyes', 'right eye' or 'left eye'")
    eyes = list(EYE_NAMES) if laterality == "both eyes" else [laterality.split()[0]]
    location = preset.get("location") or (_weighted(rng, profile["location_weights"]) if profile.get("location_weights") else None)

    # Severity per eye: the worse eye carries the case level; a bilateral fellow eye may be milder.
    primary_eye = rng.choice(eyes)
    eye_levels = {primary_eye: level}
    if len(eyes) == 2:
        fellow = [eye for eye in eyes if eye != primary_eye][0]
        offset = preset.get("fellow_eye_offset")
        if offset is None:
            offset = int(_weighted(rng, profile.get("fellow_eye_offset_weights") or rules["fellow_eye_offset_weights_default"]))
        fellow_index = level_index(level) + int(offset)
        eye_levels[fellow] = LEVELS[max(0, min(fellow_index, len(LEVELS) - 1))]
    eyes = [eye for eye in EYE_NAMES if eye in eye_levels]

    parameters = {eye: _sample_parameters(rng, data, subtype, variant, eye_levels.get(eye),
                                          subtype_entry, preset if eye == primary_eye else {})
                  for eye in EYE_NAMES}
    signs = {eye: (_sample_signs(rng, data, eye_levels[eye], parameters[eye], subtype, variant, location)
                   if eye in eye_levels else {}) for eye in EYE_NAMES}
    _align_render_with_signs(data, parameters, signs)
    findings, structured = _merge_findings(data, signs)

    burden = symptom_burden or _weighted(rng, model["symptom_burden"][level])
    if burden not in BURDENS:
        raise KnowledgeError(f"symptom_burden must be one of {BURDENS}")
    present_sign_ids = {sign_id for eye_signs in signs.values() for sign_id in eye_signs}
    symptoms = _sample_symptoms(rng, data, rules, level, burden, subtype, variant, parameters[primary_eye], present_sign_ids,
                                preset.get("required_symptoms", []))

    identity = _sample_identity(rng, library, profile, today)
    history = _sample_history(rng, library, data, subtype, subtype_entry, variant, identity)

    details = [{
        "id": entry["id"], "symptom": render_words(entry["patient_words"], eyes, location),
        "label": entry["label"], "severity": level_label(severity),
        "description": entry["severity_descriptions"][severity],
        "modality": entry["modality"], "reportability": entry["reportability"],
    } for entry, severity in symptoms]
    chosen_ids = {entry["id"] for entry, _ in symptoms}
    absent = [entry["label"] for entry in data["symptoms"]
              if entry["id"] not in chosen_ids and entry["reportability"] in ("patient", "both")]
    duration = history["duration"]
    opening = _opening(data, rules, details, eyes, duration)

    questions = data["examination"].get("questions_to_ask", [])
    experience_topics = library.experience.data["consultation_topics"]
    core = library.experience.data.get("history_topics", {}).get("core", [])
    disclosure_map = {topic: experience_topics[topic] for topic in core if topic in experience_topics}
    disclosure_map.update(data["examination"].get("consultation_topics", {}) or {})

    management = data["management"]
    case = {
        "case_id": item.id,
        "condition": profile["name"],
        "case_version": f"generated:{item.id}@{item.version}",
        "generated": True,
        "case_frozen_at": datetime.now(timezone.utc).isoformat(),
        "generator": {"seed": seed, "archetype": archetype, "library_version": library.version},
        "knowledge": library.provenance(item.id),
        "patient_profile": identity,
        "opening_statement": opening,
        "clinical_facts": {
            "main_complaint": details[0]["symptom"] if details else "No eye symptoms noticed; attending for a check-up",
            "onset": history["onset"] if details else "Not applicable",
            "duration": duration if details else "Not applicable",
            "laterality": laterality_text(eyes) if details else "No symptoms noticed in either eye",
            "severity": details[0]["severity"] if details else "No symptoms noticed",
            "associated_symptoms": [item_["symptom"] for item_ in details[1:]],
            "symptom_details": details,
            "absent_symptoms": absent,
            "negative_symptoms": list(rules.get("standard_negatives", [])),
            "pattern": history["pattern"],
            "progression": history["progression"],
            "previous_episodes": history["previous_episodes"],
            "previous_treatment": history["previous_treatment"],
            "risk_context": history["risk_context"],
            "past_ocular_history": history["ocular_history"],
            "last_eye_test": history["last_eye_test"],
            "medical_history": history["medical_history"],
            "medications": history["medications"],
            "allergies": history["allergies"],
            "family_history": history["family_eye_history"],
            "lifestyle": history["lifestyle"],
            "concerns": history["concerns"],
            "expectations": history["expectations"],
        },
        "clinical_state": {
            "pathology_id": item.id,
            "subtype": subtype, "subtype_label": subtype_entry.get("label"),
            "variant": variant, "variant_label": variants.get(variant, {}).get("label") if variant else None,
            "disease_severity": level, "eye_levels": eye_levels, "laterality": laterality_text(eyes),
            "location": location, "symptom_burden": burden,
            "present_symptoms": [entry["id"] for entry, _ in symptoms],
            "signs": structured,
            "exam_findings": findings,
        },
        "render": {"exam_view": profile.get("exam_view", "none"), "location": location,
                   "eyes": {eye: parameters[eye] for eye in EYE_NAMES}},
        "expected_history": [question["ask"] for question in questions],
        "expected_examination": [f"{step['action']} Looks for: {step['looks_for']}" for step in data["examination"].get("steps", [])],
        "red_flags": [flag["flag"] for flag in data["examination"].get("red_flags", [])],
        "management_learning_points": list(management.get("teaching_points", [])) + list(management.get("patient_explanation", [])),
        "disclosure_map": disclosure_map,
        "educator_note": ("Synthetic case generated from the draft knowledge library. Clinical content requires "
                          "optometrist approval before teaching or assessment use."),
    }
    return case


# ---- parameters and signs ------------------------------------------------------------------

def _sample_parameters(rng, data, subtype, variant, level, subtype_entry, preset) -> Dict[str, Any]:
    render = data.get("render") or {}
    specs = render.get("parameters", {}) or {}
    scope = (render.get("subtype_parameter_scope") or {}).get(subtype)
    multipliers = subtype_entry.get("parameter_multipliers", {}) if level else {}
    values: Dict[str, Any] = {}
    for name, spec in specs.items():
        key = level if (level and (scope is None or name in scope)) else "healthy"
        raw = spec[key]
        if spec["type"] == "range":
            value = rng.uniform(raw[0], raw[1]) if raw[1] > raw[0] else raw[0]
        else:
            value = raw
        if isinstance(value, (int, float)) and not isinstance(value, bool) and name in multipliers:
            value = value * float(multipliers[name])
            if "0-1" in str(spec.get("unit", "")):
                value = min(value, 1.0)
        if level and name in (preset.get("parameter_overrides") or {}):
            value = preset["parameter_overrides"][name]
        values[name] = round(value, 2) if isinstance(value, float) else value
    return values


def _band_text(bands: List[Dict[str, Any]], value: float) -> str:
    for band in bands:
        if value <= band["max"]:
            return band["text"]
    return bands[-1]["text"] if bands else ""


def _sample_signs(rng, data, level, params, subtype, variant, location) -> Dict[str, str]:
    present: Dict[str, str] = {}
    for sign in data["signs"]:
        if subtype not in sign.get("subtypes", [subtype]):
            continue
        if sign.get("variants") and variant not in sign["variants"]:
            continue
        minimum = (sign.get("min_level_by_subtype") or {}).get(subtype)
        if minimum and level_index(level) < level_index(minimum):
            continue
        if "parameter" in sign:
            value = params.get(sign["parameter"])
            if not isinstance(value, (int, float)) or value <= 0:
                continue
            text = sign["template"].format(value=value, band=_band_text(sign.get("bands", []), value),
                                           location=LOCATION_WORDS.get(location or "", "nasal"))
        else:
            text = sign["by_severity"].get(level)
            if not text:
                continue
        probabilities = sign.get("presence_probability")
        if probabilities:
            chance = float(probabilities.get(level, 0))
            chance *= float((sign.get("variant_multiplier") or {}).get(variant, 1))
            chance *= float((sign.get("subtype_multiplier") or {}).get(subtype, 1))
            if rng.random() >= min(chance, 0.95):
                continue
        present[sign["id"]] = text
    for sign in data["signs"]:
        if sign.get("requires_sign") and sign["id"] in present and sign["requires_sign"] not in present:
            del present[sign["id"]]
    return present


def _align_render_with_signs(data, parameters, signs) -> None:
    """A sign that is absent in an eye must not be drawn in that eye."""
    specs = (data.get("render") or {}).get("parameters", {}) or {}
    for sign in data["signs"]:
        name = sign.get("render_parameter")
        if not name or name not in specs:
            continue
        for eye in EYE_NAMES:
            if sign["id"] not in signs[eye]:
                healthy = specs[name]["healthy"]
                parameters[eye][name] = healthy[0] if isinstance(healthy, list) else healthy


def _merge_findings(data, signs):
    findings: List[str] = []
    structured: List[Dict[str, Any]] = []
    for sign in data["signs"]:
        per_eye = {eye: signs[eye][sign["id"]] for eye in EYE_NAMES if sign["id"] in signs[eye]}
        if not per_eye:
            continue
        for eye, text in per_eye.items():
            structured.append({"sign_id": sign["id"], "label": sign["label"], "eye": eye, "finding": text,
                               "detect_with": sign["detect_with"], "reportability": sign.get("reportability", "clinician")})
        if len(per_eye) == 2 and len(set(per_eye.values())) == 1:
            findings.append(f"Both eyes: {per_eye['right']}")
        else:
            findings.extend(f"{eye.capitalize()} eye: {text}" for eye, text in per_eye.items())
    return findings, structured


# ---- symptoms ------------------------------------------------------------------------------

def _symptom_weight(entry, rules, subtype, variant, params) -> float:
    weight = float(rules["weight_to_probability"][entry["weight"]])
    weight *= float((entry.get("subtype_affinity") or {}).get(subtype, 1))
    weight *= float((entry.get("variant_affinity") or {}).get(variant, 1))
    link = entry.get("parameter_weight")
    if link:
        value = params.get(link["parameter"], 0) or 0
        scaled = max(0.0, min(1.0, float(value) / float(link.get("scale_max", 1.0))))
        weight *= float(link["min_factor"]) + (float(link["max_factor"]) - float(link["min_factor"])) * scaled
    return weight


def _symptom_severity(rng, rules, burden) -> str:
    centre = rules["burden_severity_centre"].get(burden, "low")
    if rng.random() < float(rules.get("discordant_symptom_probability", 0)):
        return rng.choice(LEVELS)
    offset = int(_weighted(rng, rules["severity_spread"]))
    return LEVELS[max(0, min(len(LEVELS) - 1, level_index(centre) + offset))]


def _sample_symptoms(rng, data, rules, level, burden, subtype, variant, params, present_sign_ids, required):
    eligible = [entry for entry in data["symptoms"]
                if entry["reportability"] in ("patient", "both")
                and level_index(level) >= level_index(entry.get("min_disease_severity", "very_low"))
                and (not entry.get("requires_sign") or entry["requires_sign"] in present_sign_ids)]
    unavailable = set(required) - {entry["id"] for entry in eligible}
    if unavailable:
        raise KnowledgeError(f"Required symptoms unavailable for the selected severity: {sorted(unavailable)}")
    regular = [entry for entry in eligible if not entry.get("visual_awareness")]
    awareness = [entry for entry in eligible if entry.get("visual_awareness")]
    low, high = rules["burden_symptom_count"][burden]
    chosen = [entry for entry in regular if entry["id"] in required]
    max_count = min(high, int(rules.get("max_symptoms", 4)), len(regular))
    if len(chosen) > max_count:
        raise KnowledgeError(f"Required symptoms conflict with symptom burden '{burden}'")
    count = max(len(chosen), min(rng.randint(low, high), max_count))
    pool = [entry for entry in regular if entry["id"] not in required]
    while len(chosen) < count and pool:
        weights = [_symptom_weight(entry, rules, subtype, variant, params) for entry in pool]
        if sum(weights) <= 0:
            break
        pick = rng.choices(pool, weights=weights, k=1)[0]
        chosen.append(pick)
        pool.remove(pick)
    with_severity = [(entry, _symptom_severity(rng, rules, burden if burden != "none" else "mild")) for entry in chosen]
    with_severity.sort(key=lambda pair: -level_index(pair[1]))
    for entry in awareness:
        if entry["id"] in required or rng.random() < float((entry.get("awareness_probability") or {}).get(level, 0)):
            with_severity.append((entry, level))
    return with_severity


def _opening(data, rules, details, eyes, duration) -> str:
    if not details:
        return rules.get("asymptomatic_opening", "I'm here for a check-up.")
    template = (data.get("dialogue") or {}).get("opening_duration_template") or rules.get(
        "opening_duration_template_default", "It's been going on for {duration}.")
    first = _sentence(details[0]["symptom"])
    if len(details) > 1:
        first += f", and {details[1]['symptom']}"
    return f"{first}. {template.format(duration=duration)}"


# ---- identity and history ------------------------------------------------------------------

def _date_of_birth(rng, age: int, today: date) -> date:
    def shift(years: int) -> date:
        try:
            return today.replace(year=today.year - years)
        except ValueError:  # 29 February
            return today.replace(year=today.year - years, day=28)
    latest = shift(age)
    earliest = shift(age + 1) + timedelta(days=1)
    return earliest + timedelta(days=rng.randint(0, max(0, (latest - earliest).days)))


def _sample_identity(rng, library, profile, today) -> Dict[str, Any]:
    identity = library.identity.data["identity"]
    gender = _weighted(rng, identity["gender_weights"])
    first = rng.choice(identity["first_names"][gender])
    surname = rng.choice(identity["surnames"])
    age_range = profile["age"]
    age = int(round(rng.triangular(age_range["min"], age_range["max"], age_range["mode"])))
    jobs = identity["occupations"]
    if age >= int(identity.get("retirement_age", 66)) and rng.random() < 0.85:
        occupation = next(job for job in jobs if "retired" in job["tags"])
    else:
        multipliers = profile.get("occupation_tag_multipliers") or {}
        candidates, weights = [], []
        for job in jobs:
            if "retired" in job["tags"] or (job["job"] == "university student" and age > 30):
                continue
            weight = 1.0
            for tag in job["tags"]:
                weight *= float(multipliers.get(tag, 1))
            candidates.append(job)
            weights.append(weight)
        occupation = rng.choices(candidates, weights=weights, k=1)[0]
    person = {
        "name": f"{first} {surname}", "first_name": first, "surname": surname,
        "gender": gender.replace("_", "-"), "pronouns": identity["pronouns"][gender],
        "age": age, "date_of_birth": _date_of_birth(rng, age, today).isoformat(),
        "occupation": occupation["job"], "occupation_tags": list(occupation["tags"]),
    }
    if identity.get("include_address"):
        address = identity["address"]
        person["address"] = f"{rng.randint(2, 98)} {rng.choice(address['streets'])}, {rng.choice(address['towns'])} (synthetic)"
    return person


def _sample_history(rng, library, data, subtype, subtype_entry, variant, identity) -> Dict[str, Any]:
    rules = library.rules.data["rules"]
    history = data["history"]
    general = library.identity.data["general_history"]
    age = identity["age"]
    result = {key: _pick(rng, history[key])["value"] for key in
              ("onset", "duration", "pattern", "progression", "previous_episodes", "previous_treatment")}
    facts: List[str] = []
    for fact in history.get("risk_context", []):
        if fact.get("occupation_tag"):
            if fact["occupation_tag"] in identity["occupation_tags"]:
                facts.append(fact["fact"])
            continue
        weight = fact.get("weight", "plausible")
        chance = float(rules["weight_to_probability"].get(weight, weight) if isinstance(weight, str) else weight)
        if fact.get("subtypes") and subtype not in fact["subtypes"]:
            chance *= 0.3
        if fact.get("variants") and variant in fact["variants"]:
            chance = min(0.95, chance * 2.5)
        if rng.random() < chance:
            facts.append(fact["fact"])
    result["risk_context"] = facts
    medical = _pick(rng, general["medical_history"], age)
    ocular = [_pick(rng, general["ocular_history"], age)["value"]] + list(subtype_entry.get("history_facts", []))
    tags = identity["occupation_tags"]
    result.update({
        "medical_history": medical["value"],
        "medications": medical.get("medication", "no regular medicines"),
        "allergies": _pick(rng, general["allergies"], age)["value"],
        "family_eye_history": _pick(rng, general["family_eye_history"], age)["value"],
        "ocular_history": "; ".join(ocular),
        "last_eye_test": _pick(rng, general["last_eye_test"], age)["value"],
        "lifestyle": {
            "occupation": identity["occupation"],
            "smoking": _pick(rng, general["smoking"], age)["value"],
            "driving": "drives for work" if "driving" in tags else _pick(rng, general["driving"], age)["value"],
            "screen_use": ("uses a computer for most of the working day" if "screen" in tags
                           else _pick(rng, general["screen_use"], age)["value"]),
        },
        "concerns": [rng.choice(history["concerns"])] if history.get("concerns") else [],
        "expectations": [rng.choice(history["expectations"])] if history.get("expectations") else [],
    })
    return result


# ---- personality ---------------------------------------------------------------------------

def assign_personality(case: Dict[str, Any], library: Library, traits: Sequence[str],
                       anxiety_level: Optional[str] = None, cooperation_level: Optional[str] = None,
                       trait_levels: Optional[Dict[str, str]] = None,
                       behaviour_axes: Optional[Dict[str, str]] = None,
                       rng: Optional[random.Random] = None) -> Dict[str, Any]:
    """Sets the personality part of the session profile (family A). Missing levels are sampled."""
    rng = rng or random.SystemRandom()
    sampling = library.personality.data.get("sampling", {})
    known_traits = library.traits()
    unknown = [trait for trait in traits if trait not in known_traits]
    if unknown:
        raise KnowledgeError(f"Unknown personality traits: {unknown}")
    profile = case["patient_profile"]
    profile["personality"] = list(traits)
    profile["anxiety_level"] = anxiety_level or _weighted(rng, sampling.get("anxiety", {level: 1 for level in AXIS_LEVELS}))
    profile["cooperation_level"] = cooperation_level or _weighted(rng, sampling.get("cooperation", {level: 1 for level in AXIS_LEVELS}))
    overrides = behaviour_axes or {}
    dimension_weights = sampling.get("behaviour_dimensions", {level: 1 for level in AXIS_LEVELS})
    profile["behaviour_axes"] = {axis: overrides.get(axis) or _weighted(rng, dimension_weights)
                                 for axis in library.behaviour_dimensions()}
    levels = {trait: (trait_levels or {}).get(trait, "medium") for trait in traits}
    if trait_levels:
        profile["trait_levels"] = levels
    strength = {"low": "[mild] ", "high": "[strong] "}
    profile["communication_style"] = " ".join(
        strength.get(levels[trait], "") + known_traits[trait] for trait in traits
    ) or "Cooperative and natural. Answers questions without volunteering everything."
    return case
