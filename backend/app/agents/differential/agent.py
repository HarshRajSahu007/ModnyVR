from typing import Any, Dict, List

from ...config import ASSESSOR_MODEL
from ...schemas import DifferentialReport
from .. import shared
from ..assistant.agent import CONDITIONS

REFERENCE_RECORDS = [
    {
        "condition_name": item["condition_name"],
        "reported_symptoms": item["symptoms"]["reported_symptoms"],
        "patient_observed_features": item["symptoms"]["patient_observed_features"],
        "clinical_signs": item["clinical_signs"].get("general_signs", []),
        "history_taking": item["diagnostic_approach"]["history_taking"],
    }
    for item in CONDITIONS.values()
]


def patient_settings(case: Dict[str, Any]) -> Dict[str, Any]:
    profile = case.get("patient_profile", {})
    return {key: profile[key] for key in ("anxiety_level", "cooperation_level", "trait_levels", "personality", "behaviour_axes") if key in profile}


async def differential_analysis(
    settings: Dict[str, Any], transcript: List[Dict[str, str]], exam_findings: List[str]
) -> DifferentialReport:
    client = shared.require_client()
    system = f"""
You are the DIAGNOSTIC REASONING AGENT for a simulated optometry consultation used for student practice.
Rank the eye conditions that the EVIDENCE GATHERED SO FAR supports. You do not know the hidden case and must not guess beyond the evidence.
Use ONLY the transcript and the examination findings that were shown to the student.

REFERENCE RECORDS (draft, unreviewed; these are only two of many possible conditions):
{shared.case_context(REFERENCE_RECORDS)}

RULES:
- The condition can be ANY eye condition. The two reference records are only the conditions this tool holds detailed notes for; do not favour them unless the evidence supports them.
  Include any other eye condition the evidence fits (for example dry eye, allergic, bacterial or viral conjunctivitis, pinguecula, chalazion or stye, episcleritis,
  keratitis, subconjunctival haemorrhage, uveitis, glaucoma, cataract, refractive or contact lens related problems) and set in_reference_records to false.
- Set in_reference_records to true only for a condition that matches a reference record name.
- Give 2 to 5 conditions, most likely first. likelihood is relative to the evidence so far: low, moderate or high.
- supporting_evidence and against_or_missing must cite what was actually said or shown, or name the specific information still needed.
- A topic that was not asked is missing information, not a negative finding. Do not treat a question or command as an examination result.
- If little has been asked or examined, say so in the summary and keep likelihoods low or moderate.
- Patient behaviour settings below change how much information a student can obtain; use them only in information_quality_note.
- key_findings: the most useful facts elicited. missing_information: what to ask or examine next. suggested_next_steps: educational, defer to approved protocols.
- No treatment advice. Do not state a definite diagnosis.
- caveat must be exactly: Educational reasoning aid only; not a diagnosis.

PATIENT BEHAVIOUR SETTINGS (not clinical facts):
{shared.case_context(settings)}

EXAMINATION FINDINGS SHOWN TO THE STUDENT:
{shared.case_context(exam_findings) if exam_findings else "The student has not examined the eye yet."}
"""
    result = await shared.fast(
        client.responses.parse, model=ASSESSOR_MODEL,
        input=[{"role": "system", "content": system},
               {"role": "user", "content": "TRANSCRIPT:\n" + shared.format_transcript(transcript)}],
        text_format=DifferentialReport,
    )
    if result.output_parsed is None:
        raise RuntimeError("Diagnostic agent did not return a structured report.")
    return result.output_parsed
