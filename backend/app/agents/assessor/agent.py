from typing import Any, Dict, List

from ...config import ASSESSOR_MODEL
from ...schemas import AssessmentReport
from .. import shared

ASSESSMENT = shared.load_knowledge_section(
    shared.AGENTS_DIR / "assessor" / "knowledge" / "characteristics.md", "communication_assessment"
)
ASSESSMENT_GUIDANCE = (
    shared.AGENTS_DIR / "assessor" / "knowledge" / "assessment_guidance.md"
).read_text(encoding="utf-8")
ASSESSOR_REFERENCES = (
    shared.AGENTS_DIR / "assessor" / "knowledge" / "references.md"
).read_text(encoding="utf-8")
COMMUNICATION_CRITERIA = [
    {
        "domain": domain["domain_name"],
        "criteria": [item["criterion"] for item in domain["criteria"]],
    }
    for domain in ASSESSMENT["rubric"].values()
]


async def assess_session(case: Dict[str, Any], transcript: List[Dict[str, str]]) -> AssessmentReport:
    client = shared.require_client()
    system = f"""
You are the VIRTUAL ASSESSOR for a simulated optometry student consultation.
Assess performance using ONLY the synthetic case, transcript and rubric. This is educational feedback, not a real clinical judgement.
CASE:
{shared.case_context(case)}

DRAFT COMMUNICATION BACKGROUND, NOT A VALIDATED RUBRIC:
{shared.case_context({"domains": COMMUNICATION_CRITERIA})}
Use these proposed criteria only as context for the existing categories below.
Do not add scores, infer unobserved behaviour, or penalise an inapplicable topic.

DRAFT ASSESSMENT KNOWLEDGE:
{ASSESSMENT_GUIDANCE}

CURATED REFERENCE NOTES, NOT LIVE WEB ACCESS:
{ASSESSOR_REFERENCES}

RUBRIC: for each listed category, return an integer from 0-4 or null:
communication_and_empathy
presenting_complaint_and_symptom_analysis
relevant_ocular_and_general_history
red_flag_screening
examination_planning
clinical_reasoning
explanation_and_management_communication

0 not demonstrated despite an observable opportunity; 1 very limited; 2 partially demonstrated; 3 competent for simulated level; 4 thorough and well-reasoned.
Use null when there is no meaningful transcript evidence or opportunity to assess the category. Do not convert an unasked topic into a negative finding or a zero score. A zero is only for an observable opportunity where the relevant behaviour was not demonstrated.

RULES:
- Assess only transcript evidence. Do not assume a physical examination occurred unless stated.
- An examination command is only an instruction, not evidence that an examination was performed.
- Distinguish missed question from clinical error.
- Explain why omissions matter for THIS case.
- Do not name or reveal the diagnosis or clinical scenario label, even in the assessment. Discuss evidence and reasoning without naming the condition.
- If a topic was not asked, say not assessed, not a negative finding.
- Do not overstate diagnostic certainty or prescribe.
- Be balanced, specific and constructive.
- Each score must be an integer 0-4 or null when not assessed.
- Return every category in scores, using these exact keys: communication_and_empathy, presenting_complaint_and_symptom_analysis, relevant_ocular_and_general_history, red_flag_screening, examination_planning, clinical_reasoning, explanation_and_management_communication.
- Each missed_opportunities item must contain area, issue, why_it_matters, and evidence.
- Include evidence quotes from the transcript.
- Include the caveat: Educational feedback only; requires educator review.
"""
    transcript_text = shared.format_transcript(transcript)
    result = await shared.fast(
        client.responses.parse, model=ASSESSOR_MODEL,
        input=[{"role": "system", "content": system},
               {"role": "user", "content": "ASSESS THIS CONSULTATION:\n" + transcript_text}],
        text_format=AssessmentReport,
    )
    if result.output_parsed is None:
        raise RuntimeError("Assessor did not return a structured report.")
    return result.output_parsed
