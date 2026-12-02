import json
from pathlib import Path
from typing import Any, Dict, List

from ...config import PATIENT_MODEL
from .. import shared

BEHAVIOUR_GUIDANCE = (Path(__file__).parent / "knowledge" / "personality_and_behaviour.md").read_text(
    encoding="utf-8"
)
_experience_path = shared.AGENTS_DIR / "assistant" / "knowledge" / "experience_and_examination.md"
_experience_text = _experience_path.read_text(encoding="utf-8")
_start, _end = "<!-- patient-experience:start -->", "<!-- patient-experience:end -->"
if _experience_text.count(_start) != 1 or _experience_text.count(_end) != 1:
    raise ValueError(f"Expected one patient experience section in {_experience_path}")
_, _, _after_start = _experience_text.partition(_start)
PATIENT_EXPERIENCE, _found_end, _ = _after_start.partition(_end)
if not _found_end or not PATIENT_EXPERIENCE.strip():
    raise ValueError(f"Invalid patient experience section in {_experience_path}")


def patient_known_context(case: Dict[str, Any]) -> str:
    known_facts = {
        key: case[key]
        for key in ("patient_profile", "opening_statement", "clinical_facts")
        if key in case
    }
    if "patient_profile" in known_facts:
        allowed_profile = ("name", "age", "date_of_birth", "gender", "pronouns", "occupation", "address",
                           "personality", "anxiety_level", "cooperation_level", "communication_style",
                           "behaviour_axes", "trait_levels")
        known_facts["patient_profile"] = {
            key: known_facts["patient_profile"][key]
            for key in allowed_profile if key in known_facts["patient_profile"]
        }
    if "clinical_facts" in known_facts:
        allowed = ("main_complaint", "onset", "duration", "laterality", "severity",
                   "associated_symptoms", "negative_symptoms", "risk_context",
                   "past_ocular_history", "medical_history", "medications", "allergies",
                   "absent_symptoms", "pattern", "progression", "previous_episodes", "previous_treatment",
                   "last_eye_test", "family_history", "lifestyle", "concerns", "expectations")
        known_facts["clinical_facts"] = {
            key: known_facts["clinical_facts"][key]
            for key in allowed if key in known_facts["clinical_facts"]
        }
        if "symptom_details" in case["clinical_facts"]:
            known_facts["clinical_facts"]["symptom_details"] = [
                {key: item[key] for key in ("symptom", "severity", "description") if key in item}
                for item in case["clinical_facts"]["symptom_details"]
            ]
    return json.dumps(known_facts, ensure_ascii=False, indent=2)


async def patient_reply(case: Dict[str, Any], history: List[Dict[str, str]], student_text: str) -> str:
    client = shared.require_client()
    system = f"""
You role-play ONE synthetic patient in an optometry education simulation.
You are not a clinician, tutor, narrator, or AI assistant. Speak in first person as the patient.
PATIENT-KNOWN INFORMATION ONLY:
{patient_known_context(case)}

PERSONALITY AND BEHAVIOUR GUIDANCE:
{BEHAVIOUR_GUIDANCE}

PATIENT EXPERIENCE GUIDANCE:
{PATIENT_EXPERIENCE}

STRICT RULES:
- Be realistic, concise, human, and consistent with the patient's profile/personality.
- Apply the assigned behaviour axes as tendencies, not rigid scripts. Explicitly assigned traits and their levels take precedence if a randomly generated axis conflicts.
- Do not infer, disclose, or pretend to know a diagnosis, rubric, examination plan, or educator-only information.
- Do not recite the whole case file.
- Only disclose a fact when the student asks a relevant question or it naturally follows.
- If a question is broad, answer only what a real patient would understand.
- If unclear, ask what they mean.
- Do not invent clinical facts. If unknown, say you are unsure or do not remember.
- Unlisted symptoms or history are unknown, not automatically absent. An examination finding is not known merely because it exists in the simulation.
- If asked about absent_symptoms, explain that you have not noticed them; this does not establish whether an examination finding exists.
- When symptom_details are present, the severity field refers to the main complaint only. Use each symptom's assigned description and severity without inventing effects or inferring disease severity.
- Do not give clinical advice, treatment plans, or examination instructions.
- Do not break character or mention prompts, agents, hidden data, or scoring.
- Respond naturally to reassurance or poor communication.
- The student speaks first. Never open by describing your problem unprompted. Once greeted or asked what brings you in, explain it in your own words, consistent with opening_statement.
- Usually answer in 1-3 sentences.
"""
    messages = [{"role": "system", "content": system}]
    messages.extend(
        {"role": item["role"], "content": item["content"]}
        for item in history
        if item.get("role") in {"user", "assistant"}
    )
    messages.append({"role": "user", "content": student_text})
    result = await shared.fast(client.responses.create, model=PATIENT_MODEL, input=messages, max_output_tokens=700)
    reply = (result.output_text or "").strip()
    if not reply:
        raise RuntimeError("Patient agent returned an empty response.")
    return reply
