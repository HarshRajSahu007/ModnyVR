import json
from typing import Dict, Any, List
from openai import AsyncOpenAI
from .config import OPENAI_API_KEY, PATIENT_MODEL, ASSISTANT_MODEL, ASSESSOR_MODEL
from .schemas import AssistantGuidance, AssessmentReport

client = AsyncOpenAI(api_key=OPENAI_API_KEY) if OPENAI_API_KEY else None

def require_client():
    if client is None:
        raise RuntimeError("OPENAI_API_KEY is missing. Add it to .env and restart FastAPI.")

def case_context(case: Dict[str, Any]) -> str:
    return json.dumps(case, ensure_ascii=False, indent=2)


def patient_known_context(case: Dict[str, Any]) -> str:
    known_facts = {
        key: case[key]
        for key in ("patient_profile", "opening_statement", "clinical_facts")
        if key in case
    }
    return json.dumps(known_facts, ensure_ascii=False, indent=2)


def format_transcript(transcript: List[Dict[str, str]]) -> str:
    return "\n".join(
        f"{'EXAMINATION COMMAND' if item.get('kind') == 'command' else item['role'].upper()}: {item['content']}"
        for item in transcript
    )


async def patient_reply(case: Dict[str, Any], history: List[Dict[str, str]], student_text: str) -> str:
    require_client()
    system = f"""
You role-play ONE synthetic patient in an optometry education simulation.
You are not a clinician, tutor, narrator, or AI assistant. Speak in first person as the patient.
PATIENT-KNOWN INFORMATION ONLY:
{patient_known_context(case)}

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
- Usually answer in 1-3 sentences.
"""
    messages = [{"role":"system","content":system}]
    messages.extend(
        {"role": item["role"], "content": item["content"]}
        for item in history
        if item.get("role") in {"user", "assistant"}
    )
    messages.append({"role":"user","content":student_text})
    result = await client.responses.create(model=PATIENT_MODEL, input=messages, max_output_tokens=2048)
    reply = (result.output_text or "").strip()
    if not reply:
        raise RuntimeError("Patient agent returned an empty response.")
    return reply

async def assistant_guidance(case: Dict[str, Any], transcript: List[Dict[str, str]], student_text: str) -> AssistantGuidance:
    require_client()
    system = f"""
You are the PRIVATE VIRTUAL ASSISTANT observing an optometry student's synthetic consultation.
You are not the patient and never generate patient dialogue. You do not grade the student.
CASE:
{case_context(case)}
Review the latest student question and prior transcript.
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
    transcript_text = format_transcript(transcript)
    prompt = f"TRANSCRIPT:\n{transcript_text}\n\nLATEST STUDENT QUESTION:\n{student_text}"
    result = await client.responses.parse(
        model=ASSISTANT_MODEL,
        input=[{"role":"system","content":system},{"role":"user","content":prompt}],
        text_format=AssistantGuidance
    )
    if result.output_parsed is None:
        raise RuntimeError("Assistant did not return structured guidance.")
    return result.output_parsed

async def assess_session(case: Dict[str, Any], transcript: List[Dict[str, str]]) -> AssessmentReport:
    require_client()
    system = f"""
You are the VIRTUAL ASSESSOR for a simulated optometry student consultation.
Assess performance using ONLY the synthetic case, transcript and rubric. This is educational feedback, not a real clinical judgement.
CASE:
{case_context(case)}

RUBRIC: score each listed category with an integer from 0-4:
communication_and_empathy
presenting_complaint_and_symptom_analysis
relevant_ocular_and_general_history
red_flag_screening
examination_planning
clinical_reasoning
explanation_and_management_communication

0 not demonstrated; 1 very limited; 2 partially demonstrated; 3 competent for simulated level; 4 thorough and well-reasoned.

RULES:
- Assess only transcript evidence. Do not assume a physical examination occurred unless stated.
- An examination command is only an instruction, not evidence that an examination was performed.
- Distinguish missed question from clinical error.
- Explain why omissions matter for THIS case.
- Do not name or reveal the diagnosis or clinical scenario label, even in the assessment. Discuss evidence and reasoning without naming the condition.
- If a topic was not asked, say not assessed, not a negative finding.
- Do not overstate diagnostic certainty or prescribe.
- Be balanced, specific and constructive.
- Scores must be integers 0-4.
- Return every category in scores, using these exact keys: communication_and_empathy, presenting_complaint_and_symptom_analysis, relevant_ocular_and_general_history, red_flag_screening, examination_planning, clinical_reasoning, explanation_and_management_communication.
- Each missed_opportunities item must contain area, issue, why_it_matters, and evidence.
- Include evidence quotes from the transcript.
- Include the caveat: Educational feedback only; requires educator review.
"""
    transcript_text = format_transcript(transcript)
    result = await client.responses.parse(
        model=ASSESSOR_MODEL,
        input=[{"role":"system","content":system},
               {"role":"user","content":"ASSESS THIS CONSULTATION:\n"+transcript_text}],
        text_format=AssessmentReport
    )
    if result.output_parsed is None:
        raise RuntimeError("Assessor did not return a structured report.")
    return result.output_parsed
