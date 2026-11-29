from typing import Any, Dict

from ...config import ASSESSOR_MODEL
from ...schemas import CheckupInput, GeneratedScenario
from .. import shared
from ..checkup.agent import checkup_text

# Reference case files that can be reused as-is, keyed by a lower-case name fragment of the condition.
CASE_KEYWORDS = {"pterygium": "pterygium", "blepharitis": "blepharitis"}


def matching_case_id(condition: str, cases: Dict[str, Any]):
    name = condition.lower()
    return next((cid for key, cid in CASE_KEYWORDS.items() if key in name and cid in cases), None)


def to_case(s: GeneratedScenario, case_id: str) -> Dict[str, Any]:
    """Build a case dict shaped like backend/cases/*.json. Patient-known fields stay free of the diagnosis."""
    return {
        "case_id": case_id, "condition": s.condition, "case_version": "generated-synthetic-draft",
        "patient_profile": {"name": s.patient_name, "age": s.age, "pronouns": s.pronouns, "occupation": s.occupation,
                            "personality": "calm", "anxiety_level": "medium", "communication_style": ""},
        "opening_statement": s.opening_statement,
        "clinical_facts": {
            "main_complaint": s.main_complaint, "onset": s.onset, "duration": s.duration, "laterality": s.laterality,
            "severity": s.severity, "associated_symptoms": s.associated_symptoms, "negative_symptoms": s.negative_symptoms,
            "risk_context": s.risk_context, "past_ocular_history": s.past_ocular_history,
            "medical_history": s.medical_history, "medications": s.medications, "allergies": s.allergies,
        },
        "disclosure_map": {
            "duration": ["how long", "when did", "started", "begin"], "laterality": ["one eye", "both eyes", "which eye"],
            "pain": ["pain", "painful", "ache", "sore"], "vision": ["vision", "blurry", "blurred", "sight"],
            "occupation": ["work", "occupation", "job"], "medical_history": ["medical history", "health conditions", "diabetes"],
            "medications": ["medication", "medicine", "tablets", "drops"], "allergies": ["allergies", "allergic"],
        },
        "expected_history": s.expected_history, "expected_examination": s.expected_examination,
        "red_flags": s.red_flags, "management_learning_points": s.management_learning_points,
        "educator_note": "AI-generated synthetic scenario. All clinical content requires clinician approval.",
    }


async def generate_scenario(condition: str, checkup: CheckupInput) -> GeneratedScenario:
    client = shared.require_client()
    system = f"""
You write ONE synthetic patient scenario for an optometry student to practise a consultation with.
The scenario must be consistent with the suspected condition below and with the checkup findings the student entered.
SUSPECTED CONDITION (for teaching fields only): {condition}
CHECKUP FINDINGS:
{shared.case_context(checkup_text(checkup))}

RULES:
- Invent a fictional person. Use no real names of public figures and no real patient data.
- opening_statement, main_complaint and the other patient-known fields describe symptoms in everyday words and must NOT name the condition or any diagnosis, or use clinical jargon.
- Do not contradict the checkup findings (eye, symptoms). Fill gaps with plausible, ordinary details.
- Keep it mild to moderate unless the findings suggest otherwise. No treatment instructions.
- expected_history, expected_examination, red_flags and management_learning_points are teaching-only; keep each to 3-7 short items and defer to approved protocols.
"""
    result = await shared.fast(
        client.responses.parse, model=ASSESSOR_MODEL,
        input=[{"role": "system", "content": system}, {"role": "user", "content": f"Write the scenario for: {condition}"}],
        text_format=GeneratedScenario,
    )
    if result.output_parsed is None:
        raise RuntimeError("Scenario agent did not return a structured scenario.")
    return result.output_parsed
