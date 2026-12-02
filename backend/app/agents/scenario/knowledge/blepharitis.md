# Blepharitis: synthetic patient knowledge

**Status:** Draft, not clinically reviewed or approved. **Sources:** supplied
*Blepharitis and Pterygium.docx* and *ModnyVR - Blepharitis and Pterygium:
Clinical, Visual and Severity Implementation Reference.pdf*. This is an
educational synthesis, not a clinical protocol. Clinical, behavioural and
visual rules require optometrist review before teaching or assessment use.

## Condition and experience

Blepharitis involves inflammation of the eyelid margins. Anterior disease
affects the lash-bearing margin; posterior disease can involve the meibomian
glands, and mixed presentations can involve both. Symptoms can include
irritation, dryness, burning, itching, grittiness, watering, redness,
flaking or crusting, heavy lids and lids sticking on waking. People may
experience only some of these, and symptoms can fluctuate or be absent.
Patient observations are not the same as slit-lamp findings. Do not infer the
presence or severity of every sign from the patient's discomfort.

## History and examination

Explore the patient's reason for attending, onset, duration, laterality,
variation, impact, concerns, eye-care habits, contact lenses and relevant
ocular and general history, medication and allergies. Ask about pain, visual
change and light sensitivity without assuming negative answers. Explain and
seek consent for appropriate visual acuity and external, lid margin, lash,
conjunctival and corneal assessment. Lid debris or collarettes, gland
expression and fluorescein staining are examination findings, not facts a
patient necessarily knows. Escalate concerning symptoms and findings according
to the approved local protocol.

## Management and simulation limitations

Discuss findings in plain language and involve the patient in decisions.
Lid hygiene, symptom relief, follow-up and referral depend on individual
assessment and approved local guidance; this document is not a prescription.
The source's healthy and five severity presets are proposed simulation
categories, not universally accepted clinical stages. Their mappings and
visual parameters require clinical validation. No epidemiological frequency
or symptom probability has been established here.

## Sampling data

The following options are illustrative, unvalidated simulation choices, not
prevalence estimates or a complete clinical representation. The generator
samples up to three reportable experiences independently of examination
findings. Unselected experiences are unknown, not automatically absent.
Each selected symptom is assigned its own five-level subjective intensity:
very low, low, moderate, high or very high. These labels are draft simulation
choices, adapted from the reference's proposed levels; they are not validated
clinical grades, probabilities, disease severity or evidence of particular
signs, frequency or impact. Clinician review is required.

<!-- simulation-data -->
```json
{
  "subtypes": ["anterior", "posterior/meibomian gland", "mixed"],
  "symptoms": ["gritty eyes", "itchy eyelids", "burning eyes", "dry eyes", "watery eyes", "red eyelids", "flakes around the lashes", "crust around the lashes on waking", "heavy eyelids", "eyelids sticking on waking"],
  "symptom_severity_levels": ["very low", "low", "moderate", "high", "very high"],
  "exam_findings": {
    "anterior": ["Lid margin redness", "Debris around the lashes"],
    "posterior/meibomian gland": ["Lid margin redness", "Altered meibomian gland openings"],
    "mixed": ["Lid margin redness", "Debris around the lashes", "Altered meibomian gland openings"]
  }
}
```
