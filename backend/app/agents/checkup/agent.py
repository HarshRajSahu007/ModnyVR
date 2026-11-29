from typing import Dict

from ...config import ASSESSOR_MODEL
from ...schemas import CheckupInput, ClinicalResultsReport
from .. import shared
from ..differential.agent import REFERENCE_RECORDS

CAVEAT = "Educational reasoning aid only; not a diagnosis."


def checkup_text(checkup: CheckupInput) -> Dict[str, str]:
    return {k: v.strip() for k, v in checkup.model_dump().items() if isinstance(v, str) and v.strip() and v != "not stated"}


async def analyse_checkup(checkup: CheckupInput) -> ClinicalResultsReport:
    """Steps 2-3: turn the student's checkup input into a clinical results report. Any eye condition is allowed."""
    client = shared.require_client()
    system = f"""
You are the CLINICAL RESULTS AGENT for an optometry teaching tool. A student has entered eye-checkup findings for a SYNTHETIC patient.
Produce a results report from ONLY those findings. Do not invent findings, measurements or history that were not entered.

REFERENCE RECORDS (draft, unreviewed; only two of many possible conditions):
{shared.case_context(REFERENCE_RECORDS)}

RULES:
- The condition can be ANY eye condition (for example dry eye, allergic, bacterial or viral conjunctivitis, pinguecula, chalazion or stye, episcleritis, keratitis, subconjunctival haemorrhage, uveitis, glaucoma, cataract, refractive or contact-lens problems). Do not favour the two reference records unless the findings support them.
- in_reference_records is true only for a condition matching a reference record name.
- Give 2 to 5 suspected conditions, most likely first. likelihood is relative to the findings entered: low, moderate or high.
- For each condition: typical_symptoms (what patients usually report), severity_indicators (signs that would make it more or less severe, and the severity you infer from the findings, or 'unclear'), supporting_findings (quote the entered findings), against_or_missing (what argues against it, or the specific information still needed) and differential_diagnoses (conditions to rule out).
- Information that was not entered is missing information, not a negative finding.
- If very little was entered, say so in summary and information_quality_note, keep likelihoods low or moderate, and set urgency to unclear.
- urgency: routine, soon, urgent or unclear, based only on entered findings; list anything alarming in red_flags_noted. Defer to approved protocols.
- No treatment advice. Never state a definite diagnosis.
- caveat must be exactly: {CAVEAT}
"""
    result = await shared.fast(
        client.responses.parse, model=ASSESSOR_MODEL,
        input=[{"role": "system", "content": system},
               {"role": "user", "content": "CHECKUP INPUT:\n" + shared.case_context(checkup_text(checkup))}],
        text_format=ClinicalResultsReport,
    )
    if result.output_parsed is None:
        raise RuntimeError("Clinical results agent did not return a structured report.")
    report = result.output_parsed
    report.caveat = CAVEAT
    return report
