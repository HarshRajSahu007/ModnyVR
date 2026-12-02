---
id: generation_rules
family: shared
title: Synthetic patient generation rules
schema_version: "2.0"
version: 0.3.0
content_status: draft
reviewer: null
reviewer_role: null
review_date: null
change_note: "Document bilateral severity bounds and patient-reportability filtering."
sources: [S-ARCH, S-CR]
consumers: [generator]
---

# How a synthetic patient is generated

The generator follows the architecture's session-setup step [S-ARCH §7.1]: one
condition and the knowledge library produce **one** fixed patient for the
session. The source files define *possible* cases; the generated profile is one
*actual* case.

**Order of steps** (each step can be fixed by the educator in the API request):

1. **Condition**: random from the approved library, weighted by each file's
   `selection_weight`.
2. **Subtype and variant** (for example posterior / MGD; primary / recurrent).
3. **Disease severity** for the worse eye: very low to very high.
4. **Laterality**, location (pterygium) and the second eye's severity. A
   bilateral selection keeps both eyes affected; the fellow-eye level is
   clamped to the lowest level if its sampled offset goes below it.
5. **Lesion parameters** per eye (render values; pterygium size, opacity,
   vessels, inflammation are sampled separately).
6. **Signs** per eye from the parameters and severity (clinician-only facts).
7. **Symptom burden** (none, mild, moderate, severe) from the condition's table,
   then **which symptoms** and **each symptom's own severity**. Symptoms not
   chosen and reportable by the patient are recorded as **not noticed**. This
   does not establish that a clinician-observable sign is absent. Clinician-only
   symptoms are never included in the patient profile.
8. **History**: onset, duration, pattern, progression, treatment, risk context,
   general health, medicines, allergies, family history, lifestyle, concerns.
9. **Identity**: fictional name, gender and pronouns, age and date of birth,
   occupation, optional address.
10. **Personality**: anxiety, cooperation and eight behaviour dimensions.
11. **Freeze** the case (`case_frozen_at`) with the knowledge versions used.

Symptoms and signs are linked only loosely on purpose, because the evidence
shows weak sign–symptom coupling [S-CR §1, §2.5]. Every number below is PSP and
needs clinical review.

<!-- data:rules -->
```yaml
weight_to_probability:              # qualitative weights (S-CR §1.5) -> base sampling weight
  common: 0.60
  plausible: 0.35
  uncommon: 0.15
  complication: 0.05
burden_symptom_count:               # how many symptoms at each burden (min, max)
  none: [0, 0]
  mild: [1, 2]
  moderate: [2, 3]
  severe: [3, 4]
burden_severity_centre:             # each symptom's severity is centred here, then spread
  mild: low
  moderate: moderate
  severe: high
severity_spread:                    # offset from the centre for each symptom, in levels
  "-1": 0.25
  "0": 0.50
  "+1": 0.25
discordant_symptom_probability: 0.10   # chance one symptom ignores the centre (sign-symptom decoupling)
max_symptoms: 4
fellow_eye_offset_weights_default: {"0": 0.80, "-1": 0.20}   # bilateral cases when the condition file sets none
asymptomatic_opening: "I'm just here for a check-up, really. I haven't noticed anything much."
opening_duration_template_default: "It's been going on for {duration}."
standard_negatives:                 # patient-known 'no' answers for urgent symptoms that the modelled cases do not have
  - "no severe eye pain"
  - "no sudden loss or change of vision"
  - "no recent injury to the eye"
  - "no flashes of light or new floaters"
```

<!-- data:governance -->
```yaml
# KNOWLEDGE_MODE environment variable:
#   draft    -> use draft and approved files; every session is marked as using draft content (default for the hackathon)
#   approved -> use only files and items with content_status 'approved'; refuse to start if none
excluded_item_statuses: [quarantined, rejected, deprecated]   # items with these statuses are never used
```
