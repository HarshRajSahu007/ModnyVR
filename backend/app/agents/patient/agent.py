import json
from pathlib import Path
from typing import Any, Dict, List

from ...config import PATIENT_MODEL
from .. import shared

BEHAVIOUR_GUIDANCE = (Path(__file__).parent / "knowledge" / "personality_and_behaviour.md").read_text(
    encoding="utf-8"
)


def patient_known_context(case: Dict[str, Any]) -> str:
    known_facts = {
        key: case[key]
        for key in ("patient_profile", "opening_statement", "clinical_facts")
        if key in case
    }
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

STRICT RULES:
- Be realistic, concise, human, and consistent with the patient's profile/personality.
- Do not infer, disclose, or pretend to know a diagnosis, rubric, examination plan, or educator-only information.
- Do not recite the whole case file.
- Only disclose a fact when the student asks a relevant question or it naturally follows.
- If a question is broad, answer only what a real patient would understand.
- If unclear, ask what they mean.
- Do not invent clinical facts. If unknown, say you are unsure or do not remember.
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
