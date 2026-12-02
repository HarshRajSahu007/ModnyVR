---
id: blepharitis
family: C_pathology
title: Blepharitis
schema_version: "2.0"
version: 0.3.0
content_status: draft
reviewer: null
reviewer_role: null
review_date: null
change_note: "Link simulated light sensitivity to the corneal involvement described in the draft model."
sources: [S-BP, S-CR, S-ARCH, S-COM-GUIDE, S-COM-SKILLS, R-HOSSEINI-2018, R-EFRON, R-DEMODEX-TRIAL, R-MGD-PPP, R-TFOS-DEWS2, R-COO-BLEPH, R-AAO-PPP, R-DEMODEX-PREV, R-MGD-PREV, R-NHS-BLEPH, R-MOORFIELDS-BLEPH]
consumers: [generator, patient, assistant, assessor, game]
---

# Blepharitis

> **Draft. Not clinically approved.** Every number marked PSP is an engineering
> choice, not a measurement. An optometrist must review this file and set
> `content_status: approved` before it is used for teaching or assessment.

This is the single file for blepharitis (source family **C** in the architecture).
It has the four required areas: **1 Description, 2 Symptoms, 3 Diagnosis and
examination, 4 Management**, plus the data the generator, the agents and the
Unreal renderer need. Prose explains the evidence; the fenced `yaml` blocks
(marked `<!-- data:... -->`) are what the backend reads. Edit the YAML to change
behaviour; no code change is needed.

## 1. Description

Blepharitis is chronic inflammation of the eyelid margins. It can cause
irritation, soreness, itching and dry-eye symptoms, but it can also be
symptom-free [S-CR §1.1; R-COO-BLEPH].

- **Anterior blepharitis** affects the outer lid margin and the base of the
  lashes. The project notes describe white flakes attached to the lashes and
  three forms [S-BP]:
  - *Staphylococcal*: bacterial overcolonisation; sticky, red lids, with lash
    loss or thinning, breakage or misdirection.
  - *Seborrhoeic*: oily deposits at the lash base, linked to seborrhoeic
    dermatitis; softer, greasier scale [S-CR §1.2].
  - *Demodex*: cylindrical dandruff (collarettes) around the lash base, linked
    to Demodex mites [S-BP; S-CR §1.2].
- **Posterior blepharitis** affects the inner lid margin and is mainly linked to
  **meibomian gland dysfunction (MGD)**: blocked glands and abnormal oil change
  the tear film. Rosacea can go with posterior lid-margin inflammation and small
  dilated vessels (telangiectasia) [S-CR §1.2].
- **Mixed** disease has both. Anterior and posterior severity can differ in the
  same patient [S-CR §1.17].

**Course.** Usually chronic and recurrent rather than a steady march to an end
stage. Signs and symptoms can rise and fall independently [S-CR §1.1, §1.3].

**Possible complications** (the "Very High" level adds these; it is not just
"more red"): conjunctival inflammation, tear-film dysfunction, keratitis, punctate
epithelial erosions, marginal infiltrates, peripheral epithelial defects, corneal
neovascularisation, lash loss and lid-margin structural change [S-CR §1.1, §1.7].

**Epidemiology and risk factors** (context only; not used as sampling
probabilities [S-CR §1.5]):

| Finding | Number | Population and caveat | Source |
|---|---|---|---|
| Acne rosacea | 20–42% | Patients with all types of blepharitis | S-BP |
| Demodicosis | 30% | Population not stated | S-BP |
| Dry-eye symptoms (dryness, minor redness) | "none to … in 30–50%" | Wording unclear; no severity data | S-BP |
| Collarette-defined Demodex blepharitis | 57.7% (69.1% of those already labelled blepharitis) | 1,032 consecutive US eye-clinic patients, mean age about 60; not the general population | S-CR §1.2; R-DEMODEX-PREV |
| MGD | 35.8% pooled | Systematic review; large heterogeneity | S-CR §1.2; R-MGD-PREV |
| Blepharitis in the population | not reliably known | Definitions differ; clinic data are not population data | S-CR §1.3; R-AAO-PPP |

Risk factors by subtype: age, rosacea, seborrhoeic skin disease, MGD, Demodex
and bacterial lid colonisation [S-CR §1.3]. Wind, low humidity and air
conditioning can aggravate symptoms [S-CR §1.12].

<!-- data:pathology -->
```yaml
id: blepharitis
name: Blepharitis
summary: "Chronic, recurrent inflammation of the eyelid margins: anterior (lash line; staphylococcal, seborrhoeic or Demodex), posterior (meibomian gland dysfunction) or mixed."
exam_view: lid_margin            # key the web/Unreal client uses to draw the eye
selection_weight: 1.0            # relative chance when a random case is requested (PSP)
age: {min: 18, max: 90, mode: 58}   # triangular sampling; age is a risk factor, clinic cohorts average about 60 (PSP, S-CR §1.2-1.3)
laterality_weights:              # typically both eyes; unilateral disease is atypical (DI from S-CR §1.15; PSP numbers)
  "both eyes": 0.86
  "right eye": 0.07
  "left eye": 0.07
asymptomatic_note: "Asymptomatic disease occurs (S-CR §1.1); handled by the 'none' symptom burden."
patient_must_not_say:            # words that would leak the diagnosis if the patient used them unprompted
  - blepharitis
  - meibomian
  - demodex
  - collarette
  - MGD
  - telangiectasia
  - lid margin disease
evidence_gaps:                   # S-CR §1.20
  - No robust population prevalence for each blepharitis phenotype.
  - No severity-specific symptom probabilities.
  - No validated numbers linking redness, debris, gland blockage and discomfort.
  - The five severity levels are simulation categories, not published clinical stages.
evidence_level: [DI, PSP, CVR]
```

<!-- data:subtypes -->
```yaml
- id: anterior
  label: Anterior blepharitis (lash line)
  weight: 0.35                   # PSP: no robust subtype split exists
  description: Inflammation of the outer lid margin and lash bases; scales, crusts or collarettes.
  variants:
    - {id: staphylococcal, label: Staphylococcal, weight: 0.40, note: "Sticky red lids; lash loss, breakage or misdirection (S-BP)"}
    - {id: seborrhoeic, label: Seborrhoeic, weight: 0.30, note: "Oily, greasy scale at lash bases; seborrhoeic dermatitis (S-BP, S-CR §1.2)"}
    - {id: demodex, label: Demodex, weight: 0.30, note: "Cylindrical collarettes at lash bases (S-BP, S-CR §1.2)"}
- id: posterior
  label: Posterior blepharitis / meibomian gland dysfunction
  weight: 0.35
  description: Inner lid margin; blocked or abnormal meibomian glands and an unstable tear film.
  variants:
    - {id: mgd, label: Meibomian gland dysfunction, weight: 0.75, note: "Obstruction and abnormal secretion (S-CR §1.2)"}
    - {id: rosacea_associated, label: Rosacea-associated, weight: 0.25, note: "Posterior inflammation with telangiectasia; rosacea coexists (S-CR §1.2)"}
- id: mixed
  label: Mixed anterior and posterior blepharitis
  weight: 0.30
  description: Both lash-line and gland changes; the two parts can differ in severity.
  variants:
    - {id: staphylococcal, label: Staphylococcal anterior component, weight: 0.40}
    - {id: seborrhoeic, label: Seborrhoeic anterior component, weight: 0.30}
    - {id: demodex, label: Demodex anterior component, weight: 0.30}
```

## 2. Symptoms

Objective signs and what patients report match only loosely. In a 907-patient
study, redness, swelling and debris seen by clinicians correlated weakly with the
same items reported by patients; irritation matched better but still not closely
[S-CR §1 and §1.20; R-HOSSEINI-2018]. So the generator:

1. picks a **disease severity** (very low to very high) that drives the signs;
2. picks a **symptom burden** (none, mild, moderate, severe) from a table that
   only loosely follows the disease severity;
3. picks which symptoms the patient has, then gives **each symptom its own
   severity** near the burden level.

**What symptom severity means here.** It combines how often the symptom happens
and how much it bothers the patient: very low = now and then, hardly bothers
them; low = occasional and mild; moderate = often and a nuisance; high = most
days and quite bothersome; very high = nearly all the time and gets in the way of
daily life. This follows the frequency-based wording of the source matrices and
the OSDI questionnaire [S-CR §1.8; S-BP]. It is **not** a disease grade.

Symptom weights use the qualitative scale the reference recommends
(common, plausible, uncommon, complication-associated) instead of invented
percentages [S-CR §1.5]. The mapping from these words to sampling numbers is in
`shared/generation_rules.md`.

<!-- data:severity_model -->
```yaml
levels: [very_low, low, moderate, high, very_high]
selection_weights:               # used when the session does not request a level (PSP)
  very_low: 0.15
  low: 0.25
  moderate: 0.30
  high: 0.20
  very_high: 0.10
level_meaning:                   # S-CR five-level mapping (PSP, CVR)
  very_low: Trace or early findings that a novice may miss.
  low: Mild but recognisable lid-margin disease.
  moderate: Clearly established disease, suitable for routine teaching.
  high: Marked disease with several obvious findings.
  very_high: Advanced or complicated presentation, with structural or ocular-surface complications.
symptom_burden:                  # P(burden | disease level). PSP built on weak sign-symptom coupling (R-HOSSEINI-2018). CVR.
  very_low:  {none: 0.35, mild: 0.50, moderate: 0.13, severe: 0.02}
  low:       {none: 0.20, mild: 0.55, moderate: 0.20, severe: 0.05}
  moderate:  {none: 0.10, mild: 0.45, moderate: 0.35, severe: 0.10}
  high:      {none: 0.05, mild: 0.30, moderate: 0.45, severe: 0.20}
  very_high: {none: 0.02, mild: 0.20, moderate: 0.43, severe: 0.35}
evidence_level: [PSP, CVR]
```

Symptom entry fields (architecture §5.1): description and five severity
descriptions, occurrence weight, **modality** (subjective, visual or both) and
**reportability** (patient, clinician or both). Patient wording in
`patient_words` never names the diagnosis. `{eyes}` becomes "eyes", "right eye"
or "left eye".

<!-- data:symptoms -->
```yaml
- id: irritation
  label: Eye and lid irritation
  patient_words: "my {eyes} have been feeling irritated and uncomfortable"
  modality: subjective
  reportability: patient
  weight: common                 # most frequently reported item in the BLISS cohort (R-HOSSEINI-2018); cohort was selected, so not a prevalence
  subtype_affinity: {anterior: 1.0, posterior: 1.0, mixed: 1.0}
  severity_descriptions:         # adapted from the S-CR §1.12 synthetic lines
    very_low: "Every now and then my eyes feel a bit irritated, but it doesn't really bother me."
    low: "I notice some irritation now and again. It's mild."
    moderate: "They feel irritated quite often, most weeks."
    high: "My eyelids and eyes feel irritated most days, and I keep wanting to rub them."
    very_high: "They're uncomfortable for much of the day, and it's getting in the way of what I'm doing."
  evidence: [R-HOSSEINI-2018, S-CR §1.4, S-CR §1.12]
  evidence_level: [ECE, PSP]

- id: red_eyelids
  label: Red eyelids or red eyes
  patient_words: "the edges of my eyelids look red"
  modality: both
  reportability: both
  weight: common                 # most frequent with irritation in BLISS; S-BP: patient likely to have noticed redness
  subtype_affinity: {anterior: 1.0, posterior: 1.0, mixed: 1.0}
  severity_descriptions:
    very_low: "Sometimes I think my eyelids look a bit pink, but it's hard to tell."
    low: "My eyelids look a little red now and then."
    moderate: "The rims of my eyelids look red quite a lot of the time."
    high: "My eyelids are red most days, and people have asked if I'm tired."
    very_high: "My eyelids look red and sore nearly all the time, and I feel self-conscious about it."
  evidence: [S-BP, R-HOSSEINI-2018, S-CR §1.4]
  evidence_level: [ECE, PSP]

- id: grittiness
  label: Gritty or foreign-body feeling
  patient_words: "my {eyes} feel gritty, like there's sand in them"
  modality: subjective
  reportability: patient
  weight: common
  subtype_affinity: {anterior: 1.0, posterior: 1.0, mixed: 1.0}
  severity_descriptions:
    very_low: "Once in a while it feels like there's a speck in my eye, then it goes."
    low: "Now and again my eyes feel a bit gritty."
    moderate: "They often feel gritty, like there's sand in them."
    high: "Most days they feel gritty and scratchy, and blinking doesn't really help."
    very_high: "It feels like there's grit in them nearly all the time. It's really wearing."
  evidence: [R-HOSSEINI-2018, S-CR §1.4]
  evidence_level: [ECE, PSP]

- id: burning
  label: Burning or stinging
  patient_words: "my {eyes} burn or sting"
  modality: subjective
  reportability: patient
  weight: plausible
  subtype_affinity: {anterior: 1.0, posterior: 1.0, mixed: 1.0}
  severity_descriptions:
    very_low: "Very occasionally they sting a little."
    low: "They sometimes sting a bit, but it passes."
    moderate: "They often burn or sting, which is annoying."
    high: "They burn most days and it's quite unpleasant."
    very_high: "They burn nearly all the time, and it stops me concentrating."
  evidence: [R-HOSSEINI-2018, S-CR §1.4]
  evidence_level: [ECE, PSP]

- id: itching
  label: Itchy eyelids
  patient_words: "my eyelids itch"
  modality: subjective
  reportability: patient
  weight: plausible
  subtype_affinity: {anterior: 1.2, posterior: 0.8, mixed: 1.0}
  severity_descriptions:
    very_low: "I get the odd itch along my lashes, nothing much."
    low: "My lids itch now and then."
    moderate: "My lids itch quite often and I catch myself rubbing them."
    high: "They itch most days, and I have to try hard not to rub them."
    very_high: "The itching is there nearly all the time. It even wakes me up."
  evidence: [R-HOSSEINI-2018, S-CR §1.4]
  evidence_level: [ECE, PSP]

- id: dryness
  label: Dry-feeling eyes
  patient_words: "my {eyes} feel dry"
  modality: subjective
  reportability: patient
  weight: plausible              # S-BP: dry-eye symptoms; posterior disease alters the tear film (S-CR §1.2)
  subtype_affinity: {anterior: 0.8, posterior: 1.3, mixed: 1.1}
  severity_descriptions:
    very_low: "Occasionally they feel a little dry."
    low: "They feel dry now and again, usually when I've been on the computer or out in the wind."
    moderate: "They often feel dry and I've started using drops."
    high: "They feel dry most days, even with drops."
    very_high: "They feel dry all the time and it's hard to keep them open in the evening."
  evidence: [S-BP, R-HOSSEINI-2018, S-CR §1.4, S-CR §1.12]
  evidence_level: [ECE, PSP]

- id: watering
  label: Watery eyes
  patient_words: "my {eyes} water a lot"
  modality: both
  reportability: both
  weight: plausible
  subtype_affinity: {anterior: 1.0, posterior: 1.0, mixed: 1.0}
  severity_descriptions:
    very_low: "They water very occasionally, like in cold wind."
    low: "They water now and then."
    moderate: "They water quite often and I have to wipe them."
    high: "They water most days. I always have a tissue with me."
    very_high: "They stream nearly all the time, and it blurs my vision until I wipe them."
  evidence: [R-HOSSEINI-2018, S-CR §1.4]
  evidence_level: [ECE, PSP]

- id: crusting_on_waking
  label: Crusting on the lashes on waking
  patient_words: "I wake up with crusty bits along my lashes"
  modality: both
  reportability: both
  weight: plausible
  subtype_affinity: {anterior: 1.4, posterior: 0.5, mixed: 1.2}
  severity_descriptions:
    very_low: "Once in a while there's a tiny bit of crust in the morning."
    low: "Some mornings there's a bit of crust on my lashes."
    moderate: "Most mornings my lashes are crusty and I have to clean them."
    high: "Every morning there's a lot of crust and it takes a while to clean off."
    very_high: "My lashes are caked in crust every morning and it's sore to clean."
  evidence: [R-HOSSEINI-2018, S-CR §1.4]
  evidence_level: [ECE, PSP]

- id: flakes_on_lashes
  label: Flakes or dandruff-like debris on the lashes
  patient_words: "I've noticed little white flakes, like dandruff, on my eyelashes"
  modality: both
  reportability: both
  weight: plausible              # S-BP: patient may have seen the flakes
  subtype_affinity: {anterior: 1.5, posterior: 0.4, mixed: 1.2}
  severity_descriptions:
    very_low: "I might have seen a couple of tiny flakes in the mirror."
    low: "I sometimes see small white flakes on my lashes."
    moderate: "There are often flakes along my lashes."
    high: "My lashes are covered in flakes most of the time."
    very_high: "There are flakes all along my lashes whatever I do, and it looks awful."
  evidence: [S-BP, R-HOSSEINI-2018, S-CR §1.4]
  evidence_level: [ECE, PSP]

- id: lids_stuck_on_waking
  label: Eyelids stuck together on waking
  patient_words: "my eyelids are sometimes stuck together when I wake up"
  modality: subjective
  reportability: patient
  weight: uncommon               # debris-associated; must not be hard-coded to Very High (S-CR §1.8)
  subtype_affinity: {anterior: 1.3, posterior: 0.6, mixed: 1.1}
  severity_descriptions:
    very_low: "It's happened once or twice that my lids felt a bit stuck."
    low: "Now and again my lids are a little stuck in the morning."
    moderate: "Quite often I have to gently unstick my lids when I wake up."
    high: "Most mornings my lids are stuck and I need a warm cloth to open them."
    very_high: "Every morning my lids are glued shut and it's quite distressing."
  evidence: [R-HOSSEINI-2018, S-CR §1.8, S-CR §1.12]
  evidence_level: [ECE, PSP]

- id: heavy_puffy_lids
  label: Heavy or puffy eyelids
  patient_words: "my eyelids feel heavy and look a bit puffy"
  modality: both
  reportability: both
  weight: uncommon
  subtype_affinity: {anterior: 1.0, posterior: 1.0, mixed: 1.0}
  min_disease_severity: low
  severity_descriptions:
    very_low: "Sometimes my lids feel a little heavy."
    low: "My lids feel heavy now and then."
    moderate: "They often feel heavy and look a bit swollen."
    high: "They feel heavy and puffy most days."
    very_high: "They're puffy and heavy all the time, and it's hard to keep them open."
  evidence: [R-HOSSEINI-2018, S-CR §1.4]
  evidence_level: [ECE, PSP]

- id: blur_clears_with_blinking
  label: Vision that blurs and clears with blinking
  patient_words: "my vision sometimes goes a bit blurry, but it clears when I blink"
  modality: subjective
  reportability: patient
  weight: uncommon               # tear-film disturbance (S-CR §1.2, §1.7); not in the BLISS item list
  subtype_affinity: {anterior: 0.6, posterior: 1.4, mixed: 1.1}
  min_disease_severity: moderate
  severity_descriptions:
    very_low: "Once in a blue moon my vision smears, then I blink and it's fine."
    low: "Now and then things look a bit smeary until I blink."
    moderate: "My vision often goes a bit smeary, but blinking clears it."
    high: "Most days my vision keeps smearing over, especially reading."
    very_high: "My vision keeps clouding over all day, and it's affecting my work."
  evidence: [S-CR §1.2, S-CR §1.7]
  evidence_level: [DI, PSP, CVR]

- id: light_sensitivity
  label: Light sensitivity
  patient_words: "bright light bothers my {eyes}"
  modality: subjective
  reportability: patient
  weight: complication           # only with corneal involvement (S-CR §1.7 Very High)
  subtype_affinity: {anterior: 1.0, posterior: 1.0, mixed: 1.0}
  min_disease_severity: very_high
  requires_sign: corneal_staining  # draft model links light sensitivity to corneal involvement
  red_flag: true
  severity_descriptions:
    very_low: "Bright sunlight bothers me a little more than it used to."
    low: "Bright light sometimes makes me squint."
    moderate: "Bright light often makes my eyes uncomfortable."
    high: "Bright light hurts most days, so I wear sunglasses a lot."
    very_high: "I can hardly stand bright light at the moment."
  evidence: [S-CR §1.7]
  evidence_level: [DI, CVR]

- id: lash_changes
  label: Lash loss or misdirected lashes
  patient_words: "some of my eyelashes seem to be falling out or growing the wrong way"
  modality: visual
  reportability: both
  weight: complication           # S-BP: staphylococcal form; S-CR §1.7: Very High
  subtype_affinity: {anterior: 1.2, posterior: 0.3, mixed: 1.0}
  variant_affinity: {staphylococcal: 2.0}
  min_disease_severity: moderate
  severity_descriptions:
    very_low: "I think I've lost a lash or two, but I'm not sure."
    low: "A few lashes have fallen out."
    moderate: "I've noticed gaps in my lashes."
    high: "Quite a lot of lashes have gone, and some poke into my eye."
    very_high: "My lashes are patchy and some grow inwards. It's really uncomfortable."
  evidence: [S-BP, S-CR §1.1, S-CR §1.7]
  evidence_level: [ECE, DI, PSP]
```

## 3. Diagnosis and examination

**Signs are clinician findings.** The patient does not know them unless they can
see them in a mirror (see `reportability`). Appearance depends on the method:
redness, crusting and swelling show on external view; collarettes,
telangiectasia and capped gland openings need magnification; meibum quality needs
lid expression; corneal damage needs fluorescein with cobalt-blue light, not
white light [S-CR §1.9].

**Published scales to keep (do not convert silently)** [S-CR methodology, §1.6]:

| Scale | What it grades | Thresholds |
|---|---|---|
| Efron blepharitis / MGD | Overall lid-margin severity | 0 normal to 4 severe [R-EFRON] |
| Demodex collarette scale | Lashes with collarettes per lid | 0: 0–2; 1: 3–10; 2: >10 to <⅓; 3: ⅓ to <⅔; 4: ≥⅔ [R-DEMODEX-TRIAL] |
| Lid erythema | Redness | normal; mild pink; local deep-pink/red; diffuse deep-red [R-DEMODEX-TRIAL; R-HOSSEINI-2018] |
| Gland expressibility | 5 tested glands | 0: all 5; 1: 3–4; 2: 1–2; 3: none [R-MGD-PPP] |
| Meibum quality | Expressed oil | clear; cloudy; cloudy with debris; inspissated / toothpaste-like [R-MGD-PPP] |
| Meibography dropout | Gland area lost | 0 none; 1 <⅓; 2 ⅓–⅔; 3 >⅔ [R-MGD-PPP] |

Different dry-eye and MGD signs often do not move together, so each sign has its
own ladder [S-CR methodology; R-TFOS-DEWS2].

<!-- data:signs -->
```yaml
- id: lid_margin_erythema
  label: Lid-margin redness
  modality: visual
  reportability: both            # the patient may notice "red lids"
  detect_with: [external, slit_lamp_diffuse]
  subtypes: [anterior, posterior, mixed]
  by_severity:
    very_low: Faint pink edge to the lid margin
    low: Clear pink-red lid margin
    moderate: Locally confluent deep-pink to red lid margin
    high: Diffuse deep-red lid margin
    very_high: Severe diffuse lid-margin redness with secondary structural change
  grading: "Erythema scale normal / mild / moderate / severe (R-DEMODEX-TRIAL)"
  render_parameter: LidMarginRedness
  evidence: [S-CR §1.6, S-CR §1.8]
  evidence_level: [ECE, PSP]

- id: anterior_debris
  label: Scales and crusts at the lash bases
  modality: visual
  reportability: both
  detect_with: [external, slit_lamp_focal]
  subtypes: [anterior, mixed]
  by_severity:
    very_low: Isolated fine scales at a few lash bases
    low: Scattered scales and crusts on under a third of the lash line
    moderate: Obvious crusting and scales on about a third to two thirds of the lashes
    high: Dense crusts on two thirds or more of the lashes, or dense focal deposits
    very_high: Thick, dense crusting along most of the lash line
  render_parameter: DebrisCoverage
  evidence: [S-BP, S-CR §1.8]
  evidence_level: [ECE, PSP]

- id: collarettes
  label: Cylindrical collarettes (cuffs) around lash bases
  modality: visual
  reportability: clinician       # patients rarely identify collarettes as such (S-CR §1.4)
  detect_with: [slit_lamp_focal]
  subtypes: [anterior, mixed]
  variants: [demodex]
  by_severity:
    very_low: Collarettes on 3 to 10 lashes per lid (collarette grade 1)
    low: Collarettes on more than 10 lashes but under a third (grade 2)
    moderate: Collarettes on a third to under two thirds of the lashes (grade 3)
    high: Collarettes on two thirds or more of the lashes (grade 4)
    very_high: Collarettes on two thirds or more of the lashes, with marked redness (grade 4)
  grading: "Collarette grade 0-4 (R-DEMODEX-TRIAL). Open question: how to treat 0-2 lashes at Very Low (S-CR §1.19)."
  render_parameter: CollaretteAffectedLashes
  evidence: [S-BP, S-CR §1.6, S-CR §1.8]
  evidence_level: [ECE, PSP, CVR]

- id: greasy_scale
  label: Soft, greasy scale at the lash bases
  modality: visual
  reportability: both
  detect_with: [external, slit_lamp_focal]
  subtypes: [anterior, mixed]
  variants: [seborrhoeic]
  by_severity:
    very_low: A few soft, greasy scales at the lash bases
    low: Greasy scales at scattered lash bases
    moderate: Greasy scale along much of the lash line
    high: Extensive greasy scale with lid-margin thickening
    very_high: Extensive greasy scale with thickened, irregular lid margins
  evidence: [S-BP, S-CR §1.2]
  evidence_level: [ECE, DI, PSP]

- id: lash_abnormalities
  label: Lash loss, breakage or misdirection
  modality: visual
  reportability: both
  detect_with: [external, slit_lamp_focal]
  subtypes: [anterior, mixed]
  presence_probability: {moderate: 0.15, high: 0.35, very_high: 0.70}   # PSP
  variant_multiplier: {staphylococcal: 2.0}                             # S-BP: frequent in staphylococcal disease
  by_severity:
    very_low: null
    low: null
    moderate: An occasional broken or misdirected lash
    high: Some lash loss or thinning, with a few misdirected lashes
    very_high: Selected lash loss and misdirection
  evidence: [S-BP, S-CR §1.7, S-CR §1.11]
  evidence_level: [ECE, PSP, CVR]

- id: lid_swelling
  label: Lid swelling and margin thickening
  modality: visual
  reportability: both
  detect_with: [external, slit_lamp_diffuse]
  subtypes: [anterior, posterior, mixed]
  by_severity:
    very_low: Barely perceptible lid-margin swelling
    low: Mild lid-margin swelling
    moderate: Clear lid-margin swelling and slight thickening
    high: Marked lid swelling and margin thickening
    very_high: Marked swelling with distortion of the lid contour
  render_parameter: LidSwelling
  evidence: [S-CR §1.8, S-CR §1.17]
  evidence_level: [ECE, PSP]

- id: telangiectasia
  label: Telangiectasia (fine dilated vessels) on the lid margin
  modality: visual
  reportability: clinician
  detect_with: [slit_lamp_focal]
  subtypes: [posterior, mixed, anterior]
  min_level_by_subtype: {anterior: moderate}   # S-CR §1.11: anterior presets show vessels from Moderate
  by_severity:
    very_low: A few fine vessels on the posterior lid margin
    low: Several visible fine vessels
    moderate: A pronounced network of fine vessels
    high: Numerous engorged marginal vessels
    very_high: A marked vascular network with diffuse inflammation
  render_parameter: TelangiectasiaDensity
  evidence: [S-CR §1.8, S-CR §1.11, R-LID-VASC]
  evidence_level: [ECE, PSP]

- id: mg_orifice_plugging
  label: Capped or plugged meibomian gland openings
  modality: visual
  reportability: clinician
  detect_with: [slit_lamp_focal]
  subtypes: [posterior, mixed]
  by_severity:
    very_low: Slight clouding at a few gland openings
    low: Several capped gland openings (early plugging)
    moderate: Multiple plugged meibomian gland openings
    high: Many obstructed openings with margin irregularity
    very_high: Extensive plugging with distorted openings
  render_parameter: MGOrificePlugging
  evidence: [S-CR §1.7, S-CR §1.11, R-MGD-PPP]
  evidence_level: [ECE, PSP]

- id: meibum_quality
  label: Quality of expressed meibum
  modality: visual
  reportability: clinician
  detect_with: [lid_expression]
  subtypes: [posterior, mixed]
  by_severity:
    very_low: Expressed meibum is nearly clear
    low: Cloudy meibum
    moderate: Cloudy meibum with debris
    high: Thick, inspissated meibum
    very_high: Little or no expressible meibum, or toothpaste-like secretion
  grading: "Clear / cloudy / cloudy with debris / inspissated (R-MGD-PPP)"
  render_parameter: MeibumOpacity
  evidence: [S-CR §1.6, S-CR §1.8]
  evidence_level: [ECE, PSP]

- id: mg_expressibility
  label: Gland expressibility (five-gland test)
  modality: visual
  reportability: clinician
  detect_with: [lid_expression]
  subtypes: [posterior, mixed]
  by_severity:
    very_low: All 5 tested glands express (grade 0)
    low: 3 to 4 of 5 glands express (grade 1)
    moderate: 3 to 4 of 5 glands express, with sluggish flow (grade 1)
    high: 1 to 2 of 5 glands express (grade 2)
    very_high: None of the 5 tested glands express (grade 3)
  grading: "0 all five; 1 three-four; 2 one-two; 3 none (R-MGD-PPP)"
  render_parameter: MGExpressibility
  evidence: [S-CR §1.6, S-CR §1.9]
  evidence_level: [ECE, PSP, CVR]

- id: tear_film
  label: Tear-film appearance
  modality: visual
  reportability: clinician
  detect_with: [slit_lamp_diffuse]
  subtypes: [posterior, mixed]
  by_severity:
    very_low: null
    low: Slightly unstable tear film
    moderate: Mildly foamy, unstable tear meniscus
    high: Unstable tear film with debris in the tear meniscus
    very_high: Marked tear-film disturbance
  evidence: [S-CR §1.11]
  evidence_level: [DI, PSP]

- id: conjunctival_hyperaemia
  label: Conjunctival redness
  modality: visual
  reportability: both
  detect_with: [external, slit_lamp_diffuse]
  subtypes: [anterior, posterior, mixed]
  by_severity:
    very_low: null
    low: null
    moderate: null
    high: Associated conjunctival redness
    very_high: Conjunctival redness with secondary ocular-surface inflammation
  evidence: [S-CR §1.11]
  evidence_level: [DI, PSP]

- id: corneal_staining
  label: Corneal staining with fluorescein
  modality: visual
  reportability: clinician
  detect_with: [fluorescein_cobalt_blue]
  subtypes: [anterior, posterior, mixed]
  presence_probability: {low: 0.05, moderate: 0.15, high: 0.35, very_high: 0.60}   # complication layer, not mandatory (S-CR §1.13)
  by_severity:
    very_low: null
    low: Trace punctate staining (only with co-existing surface disease)
    moderate: Focal punctate staining
    high: Clinically significant punctate staining
    very_high: Extensive staining, complication-associated
  render_parameter: CornealStaining
  evidence: [S-CR §1.8, S-CR §1.13, S-CR §1.19]
  evidence_level: [DI, PSP, CVR]

- id: vision_effect
  label: Effect on measured vision
  modality: visual
  reportability: clinician
  detect_with: [visual_acuity]
  subtypes: [anterior, posterior, mixed]
  requires_sign: corneal_staining   # only when the cornea is involved (S-CR §1.7)
  by_severity:
    very_low: null
    low: null
    moderate: null
    high: Vision may fluctuate slightly with the unstable tear film
    very_high: Vision may be slightly reduced or fluctuating because the cornea is involved
  evidence: [S-CR §1.7]
  evidence_level: [DI, CVR]
```

Examination order, questions and safety checks. The communication side of each
step (explain, seek consent, warn before moving close) is in family B.

<!-- data:examination -->
```yaml
questions_to_ask:                # S-CR §1.14 unless stated
  - {topic: main_concern, ask: "What have you noticed about your eyes?", why: "Open question; lets the patient describe the problem in their own words (S-COM-GUIDE p5-7)."}
  - {topic: onset_duration, ask: "When did it start, and has it happened before?", why: "Chronic and recurrent course."}
  - {topic: timing, ask: "Is it worse at any time of day?", why: "Morning worsening fits blepharitis; some aqueous-deficient dry-eye symptoms worsen later in the day."}
  - {topic: laterality, ask: "Is it one eye or both?", why: "Usually both; one-sided disease is less typical (S-CR §1.15)."}
  - {topic: symptom_character, ask: "How do your eyes feel: itchy, burning, gritty, dry or watery?", why: "Core symptoms (R-HOSSEINI-2018)."}
  - {topic: crusting, ask: "Do you wake up with crusty or sticky eyelids?", why: "Debris and crusting on waking."}
  - {topic: vision, ask: "Has your vision changed at all?", why: "Screens for corneal involvement (red flag)."}
  - {topic: pain_light, ask: "Any pain, or does light bother you?", why: "Red-flag screen for corneal complications."}
  - {topic: contact_lenses, ask: "Do you wear contact lenses?", why: "Risk and management factor."}
  - {topic: cosmetics, ask: "Do you wear eye make-up?", why: "Aggravating factor; avoided while symptomatic (R-NHS-BLEPH)."}
  - {topic: lid_hygiene_treatment, ask: "Have you tried anything for it, and did it help?", why: "Previous treatment and response."}
  - {topic: skin, ask: "Do you have any skin problems, like facial redness or dandruff?", why: "Rosacea and seborrhoeic skin disease are linked (S-BP, S-CR §1.3)."}
  - {topic: general_health, ask: "How is your general health? Any medicines or allergies?", why: "Standard history (S-COM-GUIDE p8, GOC 1.1.1)."}
  - {topic: impact_concerns, ask: "How is it affecting you, and is anything worrying you about it?", why: "Patient perspective and concerns (S-COM-GUIDE topics 6 and 9)."}
steps:
  - {id: visual_acuity, method: visual_acuity, action: "Measure vision in each eye.", looks_for: "Baseline vision. In uncomplicated cases the simulator records no reduction caused by the lids (PSP).", reveals: [vision_effect]}
  - {id: external_inspection, method: external, action: "Look at the lids, lashes and facial skin in normal light.", looks_for: "Redness, swelling, crusting; facial rosacea.", reveals: [lid_margin_erythema, anterior_debris, greasy_scale, lid_swelling, conjunctival_hyperaemia, lash_abnormalities]}
  - {id: slit_lamp_lash_line, method: slit_lamp_focal, action: "Slit lamp, magnified view of the lash bases. Ask the patient to look down to see the base of the upper lashes.", looks_for: "Scales, crusts, collarettes, greasy scale, lash loss or misdirection.", reveals: [anterior_debris, collarettes, greasy_scale, lash_abnormalities]}
  - {id: slit_lamp_posterior_margin, method: slit_lamp_focal, action: "Examine the inner lid margin and gland openings.", looks_for: "Capped or plugged openings, telangiectasia, margin irregularity.", reveals: [mg_orifice_plugging, telangiectasia]}
  - {id: lid_expression, method: lid_expression, action: "Gently press the lid to express the glands; check how many of five glands express and what the oil looks like.", looks_for: "Expressibility and meibum quality (needs pressure, not just looking).", reveals: [meibum_quality, mg_expressibility]}
  - {id: tear_film_conjunctiva, method: slit_lamp_diffuse, action: "Check the tear film, conjunctiva and cornea in white light.", looks_for: "Foamy or unstable tears, conjunctival redness.", reveals: [tear_film, conjunctival_hyperaemia, lid_margin_erythema, lid_swelling]}
  - {id: fluorescein, method: fluorescein_cobalt_blue, action: "Where indicated, instil fluorescein and view with cobalt-blue light.", looks_for: "Corneal staining (shows only with fluorescein, not as green spots in white light).", reveals: [corneal_staining]}
red_flags:                       # draft list; refer or escalate per approved local protocol
  - {flag: "Sudden or significant loss of vision", source: "case draft; S-CR §1.7"}
  - {flag: "Severe eye pain", source: "case draft"}
  - {flag: "Marked light sensitivity", source: "S-CR §1.7"}
  - {flag: "Corneal involvement or a worrying one-sided red eye", source: "S-CR §1.1"}
  - {flag: "Contact lens wearer with a painful red eye", source: "case draft"}
  - {flag: "One-sided, treatment-resistant lid disease, persistent lash loss or conjunctival scarring (consider neoplasia, e.g. sebaceous gland carcinoma)", source: "S-CR §1.15"}
differentials:                   # S-CR §1.15
  - Allergic or atopic lid disease
  - Contact dermatitis
  - Dry-eye disease
  - Conjunctivitis
  - Chalazion or hordeolum (stye)
  - Rosacea-related ocular surface disease
  - Neoplasia, e.g. meibomian / sebaceous gland carcinoma (atypical, one-sided, treatment-resistant cases)
consultation_topics:             # extra keyword topics for student-progress tracking (family B has the general list)
  timing: [morning, time of day, worse when, wake up]
  crusting: [crust, crusty, sticky, stuck, flakes, dandruff]
  cosmetics: [make-up, makeup, mascara, eyeliner, cosmetics]
  skin: [rosacea, skin, dandruff, eczema, flushing, scalp]
  lid_hygiene_treatment: [tried, drops, treatment, cleaning, wipes, warm compress, hygiene]
```

## 4. Management and treatment

UK guidance puts **long-term lid hygiene** at the centre. Management is stored as
options with conditions, **not** as one universal prescription, because local
schedules differ [S-CR §1.16]. The simulator separates who may do what: self-care
or pharmacy, optometrist within scope, independent prescriber, and medical or
ophthalmology referral.

<!-- data:management -->
```yaml
tiers:
  - tier: self_care
    who: Patient, with optometrist advice
    options:
      - {option: "Daily lid hygiene: warm compress for 5-10 minutes, gentle lid massage, then clean the lid margins to remove flakes and crusts.", source: "R-NHS-BLEPH via S-CR §1.16", evidence_level: ECE}
      - {option: "Keep up maintenance lid hygiene after symptoms improve; it is a long-term condition.", source: "R-NHS-BLEPH via S-CR §1.16", evidence_level: ECE}
      - {option: "Avoid contact lenses and eye make-up while symptomatic.", source: "R-NHS-BLEPH via S-CR §1.16", evidence_level: ECE}
      - {option: "Artificial tears for comfort.", source: "R-AAO-PPP via S-CR §1.16", evidence_level: ECE}
      - {option: "Lid wipes; tea tree oil wipes if Demodex is identified.", source: "S-BP", evidence_level: DI}
  - tier: optometrist
    who: Optometrist within scope
    options:
      - {option: "Explain the condition and demonstrate lid hygiene; agree a review.", source: "S-CR §1.14, §1.16", evidence_level: DI}
      - {option: "Manage associated dry-eye symptoms; check the ocular surface with fluorescein where indicated.", source: "S-CR §1.14", evidence_level: DI}
  - tier: independent_prescriber
    who: Optometrist independent prescriber (or equivalent)
    options:
      - {option: "Topical antibiotic for severe or refractory disease. Example only: Moorfields lists chloramphenicol 1% ointment twice daily for one week for severe blepharitis; other NHS guidance uses different schedules. Follow the local formulary.", source: "R-MOORFIELDS-BLEPH via S-CR §1.16", evidence_level: ECE}
      - {option: "Topical steroid or antibiotic-steroid where there is significant inflammatory ocular-surface disease, with appropriate oversight.", source: "R-AAO-PPP via S-CR §1.16", evidence_level: ECE}
      - {option: "Antiparasitic treatment for Demodex where available and appropriate.", source: "R-AAO-PPP via S-CR §1.16", evidence_level: ECE}
  - tier: medical_referral
    who: GP, dermatology or ophthalmology
    options:
      - {option: "Oral tetracycline-class treatment for posterior/MGD or rosacea-associated disease, under appropriate prescribing authority.", source: "S-CR §1.16", evidence_level: ECE}
      - {option: "In-office procedures for selected cases.", source: "R-AAO-PPP via S-CR §1.16", evidence_level: ECE}
      - {option: "Refer atypical one-sided, treatment-resistant disease, persistent lash loss or conjunctival scarring.", source: "S-CR §1.15", evidence_level: ECE}
patient_explanation:             # plain-language points a student could use (CVR wording)
  - "It's inflammation along the edges of the eyelids, where the lashes and small oil glands are."
  - "It's common, and it tends to come and go over a long time."
  - "Cleaning the lid edges every day usually keeps it under control, even when it feels better."
  - "Warm compresses help loosen the oil in the glands."
  - "Let us know straight away if your eye becomes painful, very red, sensitive to light, or your vision drops."
jargon_to_explain: [blepharitis, inflammation, meibomian glands, lid margin, Demodex, rosacea, dermatitis, slit lamp, fluorescein]
follow_up: "Review interval according to the approved local protocol; re-check sooner if red flags appear."
teaching_points:
  - Chronic and recurrent; set expectations about control rather than cure.
  - Store management as pathways, not one prescription (S-CR §1.16).
  - Match advice to scope of practice (self-care, optometrist, IP, referral) (S-CR §1.16).
```

## 5. Synthetic history pools

Patient-known history the generator can give this patient. All weights are PSP.
Weights use the same words as symptoms (common, plausible, uncommon) or numbers.

<!-- data:history -->
```yaml
onset:
  - {value: "came on gradually", weight: 0.85}
  - {value: "started fairly suddenly, then never quite settled", weight: 0.15}
duration:
  - {value: "a few weeks", weight: 0.20}
  - {value: "a couple of months", weight: 0.30}
  - {value: "about six months", weight: 0.25}
  - {value: "a few years, on and off", weight: 0.25}
pattern:                          # timing; S-CR §1.14 (morning worsening fits blepharitis), §1.12 (wind, air conditioning)
  - {value: "worse first thing in the morning", weight: 0.50}
  - {value: "comes and goes, with flare-ups every few weeks", weight: 0.25}
  - {value: "worse in windy weather or air-conditioned rooms", weight: 0.15}
  - {value: "about the same all day", weight: 0.10}
progression:
  - {value: "about the same as when it started", weight: 0.5}
  - {value: "slowly getting a bit worse", weight: 0.3}
  - {value: "better for a while, now flared up again", weight: 0.2}
previous_episodes:
  - {value: "has had something similar before that settled", weight: 0.45}
  - {value: "first time it has been this noticeable", weight: 0.55}
previous_treatment:
  - {value: "nothing yet", weight: 0.30}
  - {value: "lubricating eye drops from the pharmacy, which help a little", weight: 0.35}
  - {value: "tried warm flannels a few times but not regularly", weight: 0.20}
  - {value: "was given an ointment by the GP last year, which helped for a while", weight: 0.15}
risk_context:                     # patient-known facts; subtype affinity raises or lowers the chance
  - {fact: "has had a flaky scalp or dandruff on and off", weight: plausible, subtypes: [anterior, mixed], variants: [seborrhoeic]}
  - {fact: "has facial redness and flushing that the GP called rosacea", weight: uncommon, subtypes: [posterior, mixed], variants: [rosacea_associated]}
  - {fact: "wears contact lenses most days", weight: uncommon}
  - {fact: "wears eye make-up most days", weight: plausible}
  - {fact: "spends long hours at a computer screen", weight: plausible}
  - {fact: "works in an air-conditioned office", weight: uncommon}
concerns:                         # pathology-specific worries; the anxiety level decides how strongly they are voiced
  - "worried it might be an infection that could spread"
  - "fed up because it keeps coming back"
  - "self-conscious about how red the eyelids look"
  - "wants to know if it could damage their eyesight"
expectations:
  - "hoping for drops that will clear it up"
  - "wants to know what is causing it"
  - "would like something to make it less uncomfortable"
```

## 6. Patient dialogue

<!-- data:dialogue -->
```yaml
burden_examples:                  # one synthetic line per burden level, to calibrate tone (S-CR §1.12)
  none: "To be honest, I haven't noticed much. I'm mainly here for a check-up."
  mild: "I notice some irritation now and again, but it's not too bad."
  moderate: "They feel gritty and irritated quite often, and sometimes they water."
  severe: "They're uncomfortable for much of the day, and it's getting in the way of what I'm doing."
grounded_phrases:                 # concepts patients use (S-CR §1.12; R-HOSSEINI-2018)
  - red lids
  - burning
  - itching
  - gritty
  - something in my eye
  - dry
  - watery
  - crusty
  - flaky
  - puffy or heavy lids
  - my lids sometimes stick together
aggravating_factors: [wind, low humidity, air conditioning]   # S-CR §1.12
behaviours:                       # optional, probabilistic; never triggered by one visual sign (S-CR §1.12)
  - brief eye rubbing
  - blinking more often
  - wiping watery eyes
```

## 7. Visual rendering for Unreal

The renderer gets the visible signs and these parameters, never the conversation
prompt or the patient's identity [S-ARCH §8.1]. Clinical truth (for example
`collarette_grade: 3`) is stored apart from how it is drawn (for example
`collarette_coverage: 0.48`), so art can improve without changing the case
[S-CR shared architecture]. **All numbers below are engineering interpolation,
not clinical measurements (PSP, CVR).**

<!-- data:render -->
```yaml
parameters:                       # healthy + five levels; S-CR §1.17 default preset table
  LidMarginRedness:       {type: float, unit: "0-1", healthy: 0.0, very_low: 0.15, low: 0.30, moderate: 0.55, high: 0.80, very_high: 1.00}
  DebrisCoverage:         {type: range, unit: "fraction of lash line", healthy: [0.0, 0.0], very_low: [0.02, 0.07], low: [0.10, 0.25], moderate: [0.30, 0.55], high: [0.65, 0.90], very_high: [0.80, 1.00]}
  TelangiectasiaDensity:  {type: float, unit: "0-1 (ordinal mapped)", healthy: 0.0, very_low: 0.10, low: 0.30, moderate: 0.55, high: 0.80, very_high: 0.95}
  LidSwelling:            {type: float, unit: "0-1", healthy: 0.0, very_low: 0.05, low: 0.15, moderate: 0.35, high: 0.65, very_high: 0.90}
  MGOrificePlugging:      {type: float, unit: "0-1 (ordinal mapped)", healthy: 0.0, very_low: 0.10, low: 0.30, moderate: 0.55, high: 0.80, very_high: 0.95}
  MeibumOpacity:          {type: enum, healthy: clear, very_low: near_clear, low: cloudy, moderate: cloudy_with_debris, high: thick, very_high: toothpaste_or_none}
  MGExpressibility:       {type: int, unit: "grade 0-3", healthy: 0, very_low: 0, low: 1, moderate: 1, high: 2, very_high: 3}
  CollaretteAffectedLashes: {type: int, unit: "collarette grade 0-4 (Demodex only)", healthy: 0, very_low: 1, low: 2, moderate: 3, high: 4, very_high: 4}
  CornealStaining:        {type: float, unit: "0-1, fluorescein view only", healthy: 0.0, very_low: 0.0, low: 0.05, moderate: 0.15, high: 0.35, very_high: 0.65}
subtype_parameter_scope:          # which parameters each subtype drives; others stay at healthy
  anterior: [LidMarginRedness, DebrisCoverage, LidSwelling, CollaretteAffectedLashes, CornealStaining, TelangiectasiaDensity]
  posterior: [LidMarginRedness, TelangiectasiaDensity, LidSwelling, MGOrificePlugging, MeibumOpacity, MGExpressibility, CornealStaining]
  mixed: [LidMarginRedness, DebrisCoverage, TelangiectasiaDensity, LidSwelling, MGOrificePlugging, MeibumOpacity, MGExpressibility, CollaretteAffectedLashes, CornealStaining]
modality_notes:                   # S-CR §1.9
  - "External view shows redness, crusting and swelling."
  - "Slit-lamp magnification shows collarettes, telangiectasia, gland capping and lash changes."
  - "Meibum quality and expressibility need lid pressure, not passive viewing."
  - "Corneal staining appears only with fluorescein under cobalt-blue light."
visual_prompts:                   # S-CR §1.11, copy-ready for artists or image generation; representative presets
  anterior:
    very_low: "Clinical slit-lamp macro view of a human lid margin with faint pink erythema and only a few isolated fine scales at lash bases; lashes otherwise clean and correctly aligned; no obvious swelling; realistic healthy conjunctiva and cornea."
    low: "Mild anterior blepharitis: pink-red lash line, scattered whitish/yellowish scale and several collarettes at lash bases, minimal swelling, mostly normal surrounding ocular surface."
    moderate: "Established anterior blepharitis under slit-lamp magnification: locally confluent red lid margin, obvious crusting/collarettes across roughly one-third to one-half of lashes, mild margin thickening, several fine dilated vessels."
    high: "Severe anterior blepharitis: diffuse deep-red lid margin, dense crusts and collarettes on most lashes, noticeable swelling and margin thickening, visible telangiectasia, occasional lash irregularity."
    very_high: "Advanced anterior blepharitis: intensely inflamed thickened lid margin, extensive dense crusting on most lashes, marked vascularity and swelling, selected lash loss/misdirection and secondary ocular-surface inflammation; do not add corneal ulceration unless separately enabled."
  posterior:
    very_low: "Near-normal posterior lid margin with faint pinkness and subtle clouding at a few meibomian openings; no obvious conjunctival redness."
    low: "Mild MGD/posterior blepharitis: mild lid-margin erythema, several capped gland openings, cloudy meibum appearance, early fine telangiectatic vessels."
    moderate: "Moderate posterior blepharitis: clearly red posterior margin, multiple plugged meibomian openings, visible telangiectasia, thicker yellow-white secretions and mildly foamy/unstable tear margin."
    high: "Severe MGD: pronounced diffuse lid-margin redness, many obstructed openings, engorged marginal vessels, thick inspissated yellow secretion, margin irregularity and associated conjunctival redness."
    very_high: "Advanced posterior blepharitis/MGD: severe diffuse vascular lid inflammation, extensive plugging, thick toothpaste-like or poorly expressible meibum, distorted orifices and marked tear-film disturbance; optional corneal staining as a separate complication."
  mixed:
    very_low: "Subtle mixed blepharitis: faint margin erythema, a few scales at lash bases and slight clouding of several meibomian openings."
    low: "Mild mixed anterior/posterior blepharitis: scattered collarettes, mild pink-red margin, early gland capping and mild secretion cloudiness."
    moderate: "Moderate mixed disease: obvious anterior crusting on roughly one-third of lashes, local deep-red lid margin, multiple plugged glands and moderate telangiectasia."
    high: "High-severity mixed blepharitis: diffuse lid redness, dense lash debris, substantial collarettes, marked gland plugging and thick secretions, swelling and conjunctival hyperaemia."
    very_high: "Advanced combined disease: extensive crusting/collarettes across most of the lash line, intense diffuse lid-margin inflammation, severe posterior plugging and inspissation, prominent telangiectasia, lid thickening, selected lash loss and optional corneal surface damage."
reference_images:                 # S-CR §1.10; none approved as canonical yet
  - {ref: B1, use: "combined reference (collarettes, telangiectasia, thickened margin)", url: "https://clinicalgate.com/lids-lashes-and-lacrimal-system/"}
  - {ref: B2, use: "Demodex cylindrical collarettes", url: "https://lookatthelids.com/"}
  - {ref: B3, use: "severity calibration (Efron 0-4)", url: "https://coopervision.com/node/188176"}
  - {ref: S-BP Figure 1, use: "seborrhoeic, staphylococcal and Demodex examples", url: "Blepharitis and Pterygium.docx"}
```

## 8. Case archetypes for testing

Four archetypes the reference asks for in early testing: a textbook case, an
asymptomatic or minimally symptomatic case, an asymmetric bilateral case and a
**discordant** case where the signs and symptoms do not match [S-CR shared
architecture]. Educators can request these by id.

<!-- data:archetypes -->
```yaml
- {id: textbook_anterior, label: "Textbook anterior blepharitis", subtype: anterior, disease_severity: moderate, symptom_burden: moderate, required_symptoms: [crusting_on_waking, irritation]}
- {id: minimal_symptoms_mgd, label: "Posterior disease with few symptoms", subtype: posterior, disease_severity: moderate, symptom_burden: none}
- {id: asymmetric_bilateral, label: "Both eyes, one clearly worse", disease_severity: high, laterality: both eyes, fellow_eye_offset: -2}
- {id: discordant_signs_high, label: "Marked signs, mild symptoms", disease_severity: high, symptom_burden: mild}
- {id: discordant_symptoms_high, label: "Mild signs, strong symptoms", disease_severity: low, symptom_burden: severe}
- {id: demodex_collarettes, label: "Demodex with collarettes", subtype: anterior, variant: demodex, disease_severity: moderate, symptom_burden: mild, required_symptoms: [itching]}
```

## 9. Validation checklist and evidence gaps

For the clinical lead (Professor Wolffsohn's review list, S-CR §1.19 and the
consolidated priorities):

| # | Question for the reviewer | Where in this file |
|---|---|---|
| 1 | Are the 15 preset appearances recognisable and in the right order? | `render.visual_prompts`, `signs` |
| 2 | Should anterior and posterior severity be separate controls for educators? | `subtypes`, `render.subtype_parameter_scope` |
| 3 | Are debris and collarette ranges right outside Demodex cases? | `signs.anterior_debris`, `signs.collarettes` |
| 4 | Does Very High add the right complications? | `signs.*.very_high`, `presence_probability` |
| 5 | Is the symptom-burden table acceptable until real data exist? | `severity_model.symptom_burden` |
| 6 | Which red flags and referral triggers should be taught? | `examination.red_flags` |
| 7 | Which UK prescribing options suit ordinary students versus IP trainees? | `management.tiers` |
| 8 | Which images become the canonical art references? | `render.reference_images` |

**Evidence gaps** [S-CR §1.20]: no robust population prevalence for each
phenotype; no severity-specific symptom probabilities; no validated numbers
linking redness, debris, gland blockage and discomfort. The literature itself
shows weak sign–symptom coupling, so the simulator keeps them loosely linked on
purpose.
