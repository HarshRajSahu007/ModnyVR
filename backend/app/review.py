"""After-session case review built from the case file and the clinical knowledge base. No AI call, no guessing."""
from typing import Any, Dict, List

from .agents import shared
from .agents.assistant.agent import CONDITIONS, CONDITION_KEYS

_CHARS = shared.AGENTS_DIR / "assessor" / "knowledge" / "characteristics.md"
AXES = shared.load_knowledge_section(_CHARS, "personality_axes")
PROFILES = shared.load_knowledge_section(_CHARS, "personality_profiles")
_LV = {"moderate": "medium"}


EXAM_VIEWS = {"pterygium": "wing_growth", "blepharitis": "lid_margin"}


def exam_findings(case: Dict[str, Any]) -> Dict[str, Any]:
    """What a slit-lamp style look at the eye shows for this case, from the knowledge base. No condition name."""
    key = CONDITION_KEYS.get(case.get("case_id"))
    kb = CONDITIONS.get(key) if key else None
    if "clinical_state" in case:
        signs = case["clinical_state"]["exam_findings"]
    else:
        signs = list(kb["clinical_signs"].get("general_signs", [])) if kb else []
    return {"instrument": "Slit-lamp view", "view": EXAM_VIEWS.get(case.get("case_id"), "none"),
            "findings": signs or ["No examination findings are recorded for this case."],
            "source": "Draft clinical knowledge base. Not expert reviewed."}


def traits_payload() -> Dict[str, Any]:
    """Anxiety and cooperation descriptions for the setup screen, straight from the knowledge base."""
    axes = {axis: {_LV.get(lvl, lvl): {"description": item["developed_description"], "indicators": item["behavioural_indicators"]}
                   for lvl, item in levels.items()} for axis, levels in AXES.items()}
    profiles = [{"id": p["profile_id"], "name": p["profile_name"], "anxiety": _LV.get(p["anxiety_level"], p["anxiety_level"]),
                 "cooperation": _LV.get(p["cooperation_level"], p["cooperation_level"])} for p in PROFILES]
    return {"axes": axes, "profiles": profiles}


def topic_coverage(case: Dict[str, Any], transcript: List[Dict[str, str]]) -> List[Dict[str, Any]]:
    asked = " ".join(t["content"].lower() for t in transcript if t.get("kind") == "student")
    return [{"topic": topic.replace("_", " "), "asked": any(k.lower() in asked for k in keys)}
            for topic, keys in case.get("disclosure_map", {}).items()]


def _risk_factors(kb: Dict[str, Any]) -> List[str]:
    out = []
    for item in kb.get("risk_factors") or []:
        detail = item.get("example") or ", ".join(item.get("associated_contexts") or [])
        out.append(f'{item["factor"]} ({detail})' if detail else item["factor"])
    return out


def case_review(case: Dict[str, Any], transcript: List[Dict[str, str]]) -> Dict[str, Any]:
    key = CONDITION_KEYS.get(case.get("case_id"))
    kb = CONDITIONS.get(key) if key else None
    cov = topic_coverage(case, transcript)
    out = {
        "condition": case["condition"], "case_id": case["case_id"], "coverage": cov,
        "covered": sum(c["asked"] for c in cov), "total": len(cov),
        "expected_history": case.get("expected_history", []), "expected_examination": case.get("expected_examination", []),
        "red_flags": case.get("red_flags", []), "management_learning_points": case.get("management_learning_points", []),
        "patient_facts": case.get("clinical_facts", {}), "educator_note": case.get("educator_note", ""), "knowledge": None,
        "caveat": "Draft teaching material from the clinical knowledge base. It has not been expert reviewed. Follow educator-approved protocols.",
    }
    if kb:
        out["knowledge"] = {
            "description": (kb.get("description") or {}).get("summary"), "reported_symptoms": kb["symptoms"]["reported_symptoms"],
            "observed_features": kb["symptoms"]["patient_observed_features"], "history_taking": kb["diagnostic_approach"]["history_taking"],
            "differentials": kb["diagnostic_approach"].get("differential_diagnoses") or [], "risk_factors": _risk_factors(kb),
            "limitations": kb["data_limitations"],
        }
    return out
