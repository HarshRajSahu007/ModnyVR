# Pterygium: synthetic patient knowledge

**Status:** Draft, not clinically reviewed or approved. **Sources:** supplied
*Blepharitis and Pterygium.docx* and *ModnyVR - Blepharitis and Pterygium:
Clinical, Visual and Severity Implementation Reference.pdf*. This is an
educational synthesis, not a clinical protocol. Clinical, behavioural and
visual rules require optometrist review before teaching or assessment use.

## Condition and experience

A pterygium is a fibrovascular growth of conjunctival tissue extending onto
the cornea, commonly from the nasal side, often with a triangular appearance.
Patients may notice an appearance change or experience irritation, dryness,
redness, watering, a foreign-body sensation or visual changes; some have no
symptoms. Exposure to sunlight, wind and dust can be relevant history, but
must not be assumed for an individual. Lesion size, opacity, vascularity,
inflammation and symptoms vary and are not interchangeable. Do not derive a
specific optical effect from size alone.

## History and examination

Ask about onset, change over time, side, discomfort, appearance, vision,
effect on daily life, concerns and relevant environmental and ocular history.
Ask about pain and light sensitivity without inventing negative answers.
Explain and seek consent for appropriate visual acuity and external,
conjunctival and corneal examination. Document the appearance, location and
extent when actually examined; observations of corneal or visual-axis
involvement are not automatically patient-known facts. Atypical or rapidly
changing lesions, concerning pain or visual change require assessment and
escalation in line with local approved guidance.

## Management and simulation limitations

Explain findings in understandable language and agree a plan with the patient.
Monitoring, environmental protection, symptom relief, referral and treatment
depend on the individual assessment and approved local guidance. The source's
healthy and five severity presets are proposed simulation categories, not
universally accepted clinical stages. Their mappings and visual parameters
require clinical validation. No epidemiological frequency or symptom
probability has been established here.

## Sampling data

The following options are illustrative, unvalidated simulation choices, not
prevalence estimates or a complete clinical representation. The generator
samples up to three reportable experiences independently of examination
findings. Unselected experiences are unknown, not automatically absent.
Each selected symptom is assigned its own five-level subjective intensity:
very low, low, moderate, high or very high. These labels are draft simulation
choices, adapted from the reference's proposed levels; they are not validated
clinical grades, probabilities, disease severity or evidence of a particular
sign, lesion size, frequency or impact. Clinician review is required.

<!-- simulation-data -->
```json
{
  "subtypes": ["nasal"],
  "symptoms": ["gritty eyes", "dry eyes", "watery eyes", "intermittent redness", "a feeling that something is in the eye", "concern about the eye's appearance", "intermittent blurred vision"],
  "symptom_severity_levels": ["very low", "low", "moderate", "high", "very high"],
  "exam_findings": {
    "nasal": ["A triangular fibrovascular growth extending from the nasal conjunctiva onto the cornea"]
  }
}
```
