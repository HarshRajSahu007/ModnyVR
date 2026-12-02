from functools import lru_cache
from typing import Any, Dict, List

from ...config import ASSISTANT_MODEL
from ...schemas import AssistantGuidance
from .. import shared

CONDITIONS = shared.load_knowledge_section(
    shared.AGENTS_DIR / "assistant" / "knowledge" / "example_disease.md", "conditions"
)
COMMUNICATION = shared.load_knowledge_section(
    shared.AGENTS_DIR / "assessor" / "knowledge" / "characteristics.md", "communication_knowledge"
)
CONDITION_KEYS = {"blepharitis": "anterior_blepharitis", "pterygium": "pterygium"}
PATHOLOGY = {
    condition: (shared.AGENTS_DIR / "scenario" / "knowledge" / f"{condition}.md").read_text(encoding="utf-8")
    for condition in CONDITION_KEYS
}
EXPERIENCE_AND_EXAMINATION = (
    shared.AGENTS_DIR / "assistant" / "knowledge" / "experience_and_examination.md"
).read_text(encoding="utf-8")
COMMUNICATION_BACKGROUND = [
    {
        "domain": domain["domain_name"],
        "objectives": domain["objectives"],
        "recommended_behaviours": [item["behaviour"] for item in domain["recommended_behaviours"]],
        "behaviours_to_avoid": [item["behaviour"] for item in domain["behaviours_to_avoid"]],
    }
    for domain in COMMUNICATION.values()
]


def condition_background(case: Dict[str, Any]) -> str:
    key = CONDITION_KEYS.get(case.get("case_id"))
    if key is None:
        return "No condition-specific background is available for this case."
    condition = CONDITIONS[key]
    return PATHOLOGY[case["case_id"]] + "\n" + shared.case_context({
        "condition_name": condition["condition_name"],
        "reported_symptoms": condition["symptoms"]["reported_symptoms"],
        "patient_observed_features": condition["symptoms"]["patient_observed_features"],
        "history_taking": condition["diagnostic_approach"]["history_taking"],
        "limitations": condition["data_limitations"],
    })


COMMUNICATION_TEXT = shared.case_context({"domains": COMMUNICATION_BACKGROUND})  # built once, not per turn


@lru_cache(maxsize=64)
def _static_prompt(case_json: str, case_id: str) -> str:
    import json
    case = json.loads(case_json)
    return f"""
CASE:
{case_json}

DRAFT BACKGROUND, NOT PATIENT FACTS OR APPROVED CLINICAL GUIDANCE:
{condition_background(case)}
COMMUNICATION BACKGROUND:
{COMMUNICATION_TEXT}
PATIENT EXPERIENCE AND EXAMINATION COMMUNICATION:
{EXPERIENCE_AND_EXAMINATION}
"""


async def assistant_guidance(case: Dict[str, Any], transcript: List[Dict[str, str]], student_text: str) -> AssistantGuidance:
    client = shared.require_client()
    system = f"""
You are the PRIVATE VIRTUAL ASSISTANT observing an optometry student's synthetic consultation.
You are not the patient and never generate patient dialogue. You do not grade the student.
{_static_prompt(shared.case_context(case), str(case.get("case_id")))}
Review the latest student question and prior transcript.
- Use the background only to inform relevant questions and communication.
- Never assume a possible symptom, observation or source scenario applies to this patient.
- If background conflicts with the assigned case or transcript, use the case and transcript.
- Clinical and communication background is unreviewed; defer to educator-approved protocols.
- Identify relevant history domains not yet covered.
- Do not repeat questions already adequately answered.
- At most 3 missed questions.
- Suggest ONE natural next question.
- If moving to examination, use expected_examination in the case.
- An examination command is only an instruction; it does not prove that an examination occurred.
- Do not name or reveal the diagnosis or clinical scenario label.
- Do not make unsupported clinical claims. Safety prompts must defer to educator-approved protocol.
- Be brief, constructive and specific.
"""
    transcript_text = shared.format_transcript(transcript)
    prompt = f"TRANSCRIPT:\n{transcript_text}\n\nLATEST STUDENT QUESTION:\n{student_text}"
    result = await shared.fast(
        client.responses.parse, model=ASSISTANT_MODEL,
        input=[{"role": "system", "content": system}, {"role": "user", "content": prompt}],
        text_format=AssistantGuidance,
    )
    if result.output_parsed is None:
        raise RuntimeError("Assistant did not return structured guidance.")
    return result.output_parsed
