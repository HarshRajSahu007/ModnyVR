---
id: pterygium
family: C_pathology
title: Pterygium
schema_version: "2.0"
version: 0.2.0
content_status: draft
reviewer: null
reviewer_role: null
review_date: null
change_note: "Rebuilt from S-BP (incl. Table 4, OSDI by grade) and the full S-CR Part 2: size and activity kept separate, five-level presets, structured symptoms and signs, exam, management, render parameters."
sources: [S-BP, S-CR, S-ARCH, S-COM-GUIDE, R-COO-PTERYGIUM, R-PTERYGIUM-VASC, R-PTERYGIUM-META-2018, R-PTERYGIUM-GLOBAL-2023, R-STATPEARLS-PTERYGIUM, R-PTERYGIUM-REVIEW, R-EYEWIKI-PTERYGIUM, R-GSTT-PTERYGIUM, R-COCHRANE-PTERYGIUM, R-BJO-2023, R-MDPI-2022]
consumers: [generator, patient, assistant, assessor, game]
---

# Pterygium

> **Draft. Not clinically approved.** Numbers marked PSP are engineering choices.
> An optometrist must review this file and set `content_status: approved` before
> teaching or assessment use.

One file for pterygium (source family **C**). Four required areas: **1
Description, 2 Symptoms, 3 Diagnosis and examination, 4 Management**, plus
generator, agent and renderer data. The YAML blocks are what the backend reads.

## 1. Description

The name comes from the Greek *pterygos*, "wing" [S-BP]. A pterygium is a raised,
triangular or wing-shaped **fibrovascular growth of the bulbar conjunctiva** that
starts at the limbus inside the open-eye area (palpebral fissure) and grows onto
the cornea. It is more common on the **nasal** side than the temporal side
[S-BP; S-CR §2.1]. Parts: a conjunctival **body**, a limbal **neck** and a corneal
**head** [S-CR §2.2].

It can be **primary or recurrent**, nasal or temporal, in one or both eyes, and
occasionally **double-headed** (nasal and temporal) [S-CR §2.2]. It may cause no
symptoms, or dryness, redness, irritation, a foreign-body feeling, repeated
inflammation, induced astigmatism and eventually a threat to the visual axis
[S-CR §2.1].

**Size and activity are different things.** A large, thin, quiet lesion can show
little vascular activity, while a small fleshy lesion can be very inflamed. Tan's
T1–T3 translucency grade describes morphology separately from how far the lesion
extends [S-CR §2.2]. The generator therefore samples size, opacity,
vascularity, thickness and inflammation separately.

**Grading systems in the sources** (keep them distinct; mapping is DI/CVR):

| System | Grades | Source |
|---|---|---|
| Project notes (3 grades) | 1 *Atrophic*: small, limited to the limbus; often no symptoms; may need no treatment; patient may have noticed it. 2 *Intermediate*: onto the cornea but not reaching the pupil margin; may cause mild astigmatism (slightly blurred vision) or irritation. 3 *Fleshy/advanced*: covers a large part of the cornea, may reach or cross the pupillary axis, obscures vision, marked irregular astigmatism. | S-BP |
| Corneal extension | 1: 0–2 mm; 2: 2–4 mm; 3: >4 mm from the limbus | S-CR §2.6 |
| Tan translucency | T1 episcleral vessels clearly visible; T2 partly obscured; T3 obscured by fleshy tissue | S-CR §2.6; R-PTERYGIUM-VASC |
| Vascularity | V1 minimal; V2 moderate / enlarged vessels; V3 marked / engorged | S-CR §2.6; R-PTERYGIUM-VASC |
| Measurements | LengthP (limbus to head tip), WidthP (at limbus), AreaP (over cornea) | S-CR §2.6; R-BJO-2023 |

Note: the project notes' "fleshy" grade mixes size with morphology. The
simulator maps S-BP grade 1 ≈ very low, grade 2 ≈ low to high, grade 3 ≈ very
high (DI, CVR), and keeps fleshiness as a separate opacity parameter.

**Epidemiology and risk factors** (context only):

| Finding | Number | Caveat | Source |
|---|---|---|---|
| Population prevalence | 10–12% | Exact measure not stated | S-BP |
| Pooled prevalence (68 studies, 415,911 people) | 12% | Large geographic variation; rises with age | S-CR §2.3; R-PTERYGIUM-META-2018 |
| Global prevalence 2023 (103 studies, >11.7 million people) | 8.22% (95% CI 5.31–12.43); 2.46% at age 10–19 to 19.43% at 80–89 | Different method from the 12% estimate, not a real fall | S-CR §2.3; R-PTERYGIUM-GLOBAL-2023 |
| Risk factors | cumulative UV exposure; outdoor work; rural living; long sun exposure; dry, windy, dusty conditions; growing up in a hot country or one with little ozone | Sunglasses linked to lower risk | S-BP; S-CR §2.2–2.3 |

<!-- data:pathology -->
```yaml
id: pterygium
name: Pterygium
summary: "Raised, wing-shaped fibrovascular growth of the bulbar conjunctiva from the limbus onto the cornea, usually nasal; linked to cumulative UV exposure. Size and inflammatory activity vary independently."
exam_view: wing_growth
selection_weight: 1.0
age: {min: 22, max: 88, mode: 62}       # prevalence rises with age (S-CR §2.3); PSP shape
laterality_weights:                     # one or both eyes; bilateral often asymmetric (S-CR §2.2, §2.13); PSP numbers
  "right eye": 0.30
  "left eye": 0.30
  "both eyes": 0.40
location_weights:                       # nasal more common (S-BP; S-CR §2.1); PSP numbers
  nasal: 0.85
  temporal: 0.10
  double-headed: 0.05
fellow_eye_offset_weights: {"0": 0.35, "-1": 0.45, "-2": 0.20}   # bilateral cases: the second eye is often milder (PSP)
occupation_tag_multipliers: {outdoor: 3.0}                         # outdoor work is a risk factor (S-CR §2.3)
patient_must_not_say:
  - pterygium
  - pinguecula
  - fibrovascular
  - limbus
  - surfer's eye
  - ocular surface squamous neoplasia
evidence_gaps:                          # S-CR §2.20
  - Only corneal extension in mm is a strong quantitative parameter.
  - Weak evidence for thresholds based on width, area, redness or symptoms.
  - Symptom probabilities by severity are not established; the OSDI table comes from one unnamed study.
  - No fixed size-to-astigmatism rule without an optical model.
  - The five severity levels are simulation categories, not published clinical stages.
evidence_level: [ECE, DI, PSP, CVR]
```

<!-- data:subtypes -->
```yaml
- id: primary
  label: Primary pterygium
  weight: 0.90                           # PSP
  description: First-time lesion, never operated on.
- id: recurrent
  label: Recurrent pterygium after surgery
  weight: 0.10                           # PSP; recurrence after excision is common (S-BP; S-CR §2.16)
  description: Lesion that has grown back after excision; often more inflamed and more likely to limit eye movement.
  history_facts: ["had a growth removed from this eye a few years ago, and it has come back"]
  parameter_multipliers: {Inflammation: 1.3, Opacity: 1.2}
```

## 2. Symptoms

Reliable symptom percentages by pterygium severity are not established. Small
quiet lesions can have no symptoms, while inflammation can cause real symptoms
without the lesion getting bigger [S-CR §2.5]. So symptom burden and lesion size
are only partly linked, on purpose.

**The one real dataset we have** is Table 4 in the project notes: OSDI symptom
groups by pterygium grade in 75 patients [S-BP]. The study is not named and its
grade scale (2–4) differs from the 3-grade text, so its use here is DI/CVR.

| OSDI group | Grade 2 (n=50) | Grade 3 (n=21) | Grade 4 (n=4) | All (n=75) |
|---|---|---|---|---|
| Normal | 10 (20.0%) | 1 (4.8%) | 1 (25.0%) | 12 (16.0%) |
| Mild | 37 (74.0%) | 12 (57.1%) | 2 (50.0%) | 51 (68.0%) |
| Moderate | 2 (4.0%) | 7 (33.3%) | 1 (25.0%) | 10 (13.3%) |
| Severe | 1 (2.0%) | 1 (4.8%) | 0 (0.0%) | 2 (2.7%) |

Most patients had **mild** symptoms at every grade; moderate symptoms were more
common at grade 3. The burden table below uses these counts: low = grade 2;
moderate = grades 2 and 3 pooled; high = grade 3; very high = grades 3 and 4
pooled; very low is extrapolated (PSP).

Symptom severity means frequency plus bother, as in the OSDI (very low = now and
then; very high = nearly all the time and interferes with daily life).

<!-- data:severity_model -->
```yaml
levels: [very_low, low, moderate, high, very_high]
selection_weights: {very_low: 0.15, low: 0.25, moderate: 0.30, high: 0.20, very_high: 0.10}   # PSP
level_meaning:                          # S-CR §2.7 (simulation mapping, not a published scale)
  very_low: "Trace lesion, under about 1 mm onto the cornea, very thin and translucent."
  low: "About 1-2 mm onto the cornea; thin and mostly translucent."
  moderate: "About 2-3 mm; partly obscures underlying vessels; activity varies."
  high: "About 3-4 mm; thicker; activity may be moderate to high."
  very_high: "More than 4 mm and/or threatening the visual axis; often bulky or fibrotic, not necessarily inflamed."
symptom_burden:                         # S-BP Table 4 (DI) + PSP extrapolation for very_low
  very_low:  {none: 0.45, mild: 0.53, moderate: 0.02, severe: 0.00}
  low:       {none: 0.20, mild: 0.74, moderate: 0.04, severe: 0.02}
  moderate:  {none: 0.155, mild: 0.690, moderate: 0.127, severe: 0.028}
  high:      {none: 0.048, mild: 0.571, moderate: 0.333, severe: 0.048}
  very_high: {none: 0.08, mild: 0.56, moderate: 0.32, severe: 0.04}
evidence_level: [DI, PSP, CVR]
```

`{eyes}` becomes "eye", "right eye", "left eye" or "eyes"; `{side}` becomes
"near my nose", "on the side nearer my ear" or "on both sides".
`parameter_weight` lets a symptom follow a lesion parameter (for example,
irritation follows inflammation, not size) [S-CR §2.5, §2.13].

<!-- data:symptoms -->
```yaml
- id: visible_growth
  label: A visible patch or growth on the eye
  patient_words: "I've noticed a fleshy patch on the white of my {eyes}, {side}"
  modality: visual
  reportability: both
  weight: common
  visual_awareness: true                # can be noticed even with no discomfort (S-BP grade 1)
  awareness_probability: {very_low: 0.30, low: 0.50, moderate: 0.70, high: 0.85, very_high: 0.95}   # PSP
  severity_descriptions:
    very_low: "Someone pointed out a tiny patch. I hadn't really noticed it myself."
    low: "I can see a small patch in the mirror if I look for it."
    moderate: "I can see it quite clearly, and I think it's got a bit bigger."
    high: "It's obvious now, and I'm sure it's growing across my eye."
    very_high: "It's grown a long way across my eye. People notice it straight away."
  evidence: [S-BP, S-CR §2.4]
  evidence_level: [ECE, PSP]

- id: redness
  label: Red eye at times
  patient_words: "my {eyes} keep going red"
  modality: both
  reportability: both
  weight: common
  parameter_weight: {parameter: Inflammation, min_factor: 0.3, max_factor: 1.8}
  severity_descriptions:
    very_low: "Once in a while it looks a bit pink."
    low: "It goes red now and then, mostly after being outside."
    moderate: "It's red quite often, maybe every week or two."
    high: "It looks red most days."
    very_high: "It's red nearly all the time and it really bothers me."
  evidence: [S-CR §2.4, S-CR §2.8]
  evidence_level: [ECE, PSP]

- id: irritation
  label: Irritation
  patient_words: "my {eyes} feel irritated"
  modality: subjective
  reportability: patient
  weight: common
  parameter_weight: {parameter: Inflammation, min_factor: 0.4, max_factor: 1.6}
  severity_descriptions:
    very_low: "Very occasionally it feels a little irritated."
    low: "It gets a bit irritated when it's dry or windy."
    moderate: "It feels irritated quite often."
    high: "It's irritated most days."
    very_high: "It's irritated nearly all the time, and it's hard to concentrate."
  evidence: [S-CR §2.4, S-CR §2.12]
  evidence_level: [ECE, PSP]

- id: foreign_body_sensation
  label: Feeling of something in the eye
  patient_words: "it feels like there's something in my {eyes}"
  modality: subjective
  reportability: patient
  weight: plausible
  parameter_weight: {parameter: Elevation, min_factor: 0.5, max_factor: 1.5}
  severity_descriptions:
    very_low: "Once or twice it's felt like there was a speck in it."
    low: "Sometimes it feels like there's something in my eye."
    moderate: "It often feels like something's in there when I blink."
    high: "Most days it feels like there's grit in it."
    very_high: "It constantly feels like something is stuck in my eye."
  evidence: [S-CR §2.4, S-CR §2.12]
  evidence_level: [ECE, PSP]

- id: dryness
  label: Dry-feeling eye
  patient_words: "my {eyes} feel dry"
  modality: subjective
  reportability: patient
  weight: plausible                     # S-BP: history of dryness symptoms
  severity_descriptions:
    very_low: "Occasionally it feels a little dry."
    low: "It feels dry now and then, especially outdoors."
    moderate: "It often feels dry, so I use drops sometimes."
    high: "It feels dry most days."
    very_high: "It feels dry all the time, even with drops."
  evidence: [S-BP, S-CR §2.4]
  evidence_level: [ECE, PSP]

- id: watering
  label: Watering
  patient_words: "my {eyes} water"
  modality: both
  reportability: both
  weight: plausible
  parameter_weight: {parameter: Inflammation, min_factor: 0.6, max_factor: 1.4}
  severity_descriptions:
    very_low: "It waters a little in the cold wind, that's all."
    low: "It waters now and then."
    moderate: "It waters quite often."
    high: "It waters most days."
    very_high: "It waters nearly all the time."
  evidence: [S-CR §2.4]
  evidence_level: [ECE, PSP]

- id: burning_itching
  label: Burning or itching
  patient_words: "my {eyes} burn or itch a bit"
  modality: subjective
  reportability: patient
  weight: uncommon                      # "variable" (S-CR §2.4)
  severity_descriptions:
    very_low: "It itches very occasionally."
    low: "It burns or itches a little now and then."
    moderate: "It often burns or itches."
    high: "It burns or itches most days."
    very_high: "It burns nearly all the time."
  evidence: [S-CR §2.4]
  evidence_level: [ECE, PSP]

- id: noticed_vessels
  label: Visible red blood vessels on the eye
  patient_words: "I can see red blood vessels on the white of my {eyes}"
  modality: visual
  reportability: both
  weight: plausible                     # S-BP: patient notices blood vessels on the eye
  parameter_weight: {parameter: Vascularisation, min_factor: 0.3, max_factor: 1.7}
  severity_descriptions:
    very_low: "I think I saw a red thread on my eye once."
    low: "I can see a few red vessels if I look closely."
    moderate: "There are some obvious red vessels on that part of my eye."
    high: "The vessels are quite red and thick-looking."
    very_high: "That part of my eye is full of angry-looking red vessels."
  evidence: [S-BP]
  evidence_level: [ECE, PSP]

- id: blurred_vision
  label: Less crisp vision
  patient_words: "my vision in that eye isn't as crisp as it used to be"
  modality: subjective
  reportability: patient
  weight: plausible
  min_disease_severity: moderate        # S-BP grade 2: mild astigmatism; grade 3: obscured vision
  parameter_weight: {parameter: CornealExtension_mm, min_factor: 0.2, max_factor: 2.0, scale_max: 5.5}
  severity_descriptions:
    very_low: "Maybe things are a tiny bit less sharp, I'm not sure."
    low: "Things look slightly blurry with that eye sometimes."
    moderate: "My vision isn't as crisp as it used to be."
    high: "My vision is noticeably blurry with that eye, and my glasses don't help as much."
    very_high: "I can't see clearly with that eye any more. It's affecting everyday things."
  evidence: [S-BP, S-CR §2.4, S-CR §2.12]
  evidence_level: [ECE, PSP]

- id: cosmetic_concern
  label: Worry about how the eye looks
  patient_words: "I don't like how my eye looks"
  modality: both
  reportability: patient
  weight: plausible                     # can drive the consultation (S-CR §2.4)
  severity_descriptions:
    very_low: "It doesn't really bother me how it looks."
    low: "I'm a bit conscious of it in photos."
    moderate: "I'm quite self-conscious about how it looks."
    high: "I hate how it looks. I'm aware of it all the time."
    very_high: "It really affects my confidence. I avoid people looking at me closely."
  evidence: [S-CR §2.4, S-CR §2.12]
  evidence_level: [ECE, PSP]

- id: double_vision
  label: Double vision when looking to the side
  patient_words: "I sometimes see double when I look to the side"
  modality: subjective
  reportability: patient
  weight: complication                  # advanced or recurrent cases (S-CR §2.4)
  min_disease_severity: very_high
  subtype_affinity: {primary: 0.5, recurrent: 3.0}
  red_flag: true
  severity_descriptions:
    very_low: "Once or twice things looked doubled when I glanced sideways."
    low: "Occasionally I see double looking to one side."
    moderate: "I often see double when I look to the side."
    high: "Most days I get double vision looking sideways."
    very_high: "I get double vision a lot, and it makes driving difficult."
  evidence: [S-CR §2.4, S-CR §2.12]
  evidence_level: [ECE, DI, CVR]
```

## 3. Diagnosis and examination

Under **diffuse** light, show the overall triangular form, redness and vessels.
**Focal** light and higher magnification show elevation, head and body,
vessels and translucency; an **optical section** shows thickness. Fluorescein
with cobalt-blue light is **not** the main way to see the lesion itself
[S-CR §2.9]. Measure the size for future comparison [S-CR §2.14; R-COO-PTERYGIUM].

Signs below that name a `parameter` are worded from the sampled lesion value
(bands), so size, opacity, vessels and inflammation vary independently.

<!-- data:signs -->
```yaml
- id: lesion_extension
  label: Lesion and corneal extension
  modality: visual
  reportability: both                   # the patient can see the growth, not its size in mm
  detect_with: [external, slit_lamp_diffuse, slit_lamp_focal]
  parameter: CornealExtension_mm
  template: "Triangular fibrovascular growth from the {location} conjunctiva, extending about {value:.1f} mm onto the cornea ({band})"
  bands:
    - {max: 2.0, text: "extension grade 1, 0-2 mm"}
    - {max: 4.0, text: "extension grade 2, 2-4 mm"}
    - {max: 99, text: "extension grade 3, over 4 mm"}
  evidence: [S-CR §2.6, S-CR §2.7]
  evidence_level: [ECE, PSP]

- id: lesion_width
  label: Base width at the limbus
  modality: visual
  reportability: clinician
  detect_with: [slit_lamp_focal]
  parameter: LimbalWidth_mm
  template: "Base width at the limbus about {value:.1f} mm"
  evidence: [S-CR §2.6, S-CR §2.9]
  evidence_level: [ECE, IE, PSP]

- id: translucency
  label: Translucency (Tan grade)
  modality: visual
  reportability: clinician
  detect_with: [slit_lamp_focal]
  parameter: Opacity
  template: "{band}"
  bands:
    - {max: 0.34, text: "Thin, translucent tissue; underlying episcleral vessels clearly visible (Tan T1)"}
    - {max: 0.67, text: "Intermediate tissue; episcleral vessels partly obscured (Tan T2)"}
    - {max: 1.01, text: "Fleshy, opaque tissue obscuring the episcleral vessels (Tan T3)"}
  evidence: [S-CR §2.6, R-PTERYGIUM-VASC]
  evidence_level: [ECE, PSP]

- id: vascularity
  label: Vascularity
  modality: visual
  reportability: both
  detect_with: [slit_lamp_diffuse, slit_lamp_focal]
  parameter: Vascularisation
  template: "{band}"
  bands:
    - {max: 0.34, text: "Minimal vascularity (V1)"}
    - {max: 0.67, text: "Moderate, enlarged vessels within the lesion (V2)"}
    - {max: 1.01, text: "Marked, engorged vessels within the lesion (V3)"}
  evidence: [S-CR §2.6, R-PTERYGIUM-VASC]
  evidence_level: [ECE, PSP]

- id: elevation
  label: Elevation and thickness of the head
  modality: visual
  reportability: clinician
  detect_with: [slit_lamp_focal, slit_lamp_optical_section]
  parameter: Elevation
  template: "{band}"
  bands:
    - {max: 0.12, text: "Head barely raised"}
    - {max: 0.25, text: "Head slightly raised"}
    - {max: 0.45, text: "Obviously raised head"}
    - {max: 0.70, text: "Thick, raised head"}
    - {max: 1.01, text: "Bulky, elevated head"}
  evidence: [S-CR §2.8, S-CR §2.9]
  evidence_level: [DI, PSP]

- id: inflammation
  label: Inflammatory activity around the lesion
  modality: visual
  reportability: both                   # the patient sees redness
  detect_with: [external, slit_lamp_diffuse]
  parameter: Inflammation
  template: "{band}"
  bands:
    - {max: 0.10, text: "No obvious surrounding redness; surrounding conjunctiva nearly white"}
    - {max: 0.35, text: "Mild redness around the lesion"}
    - {max: 0.60, text: "Moderate redness around the lesion"}
    - {max: 0.85, text: "Prominent local conjunctival injection"}
    - {max: 1.01, text: "Intense redness and marked local hyperaemia"}
  evidence: [S-CR §2.8, S-CR §2.9]
  evidence_level: [DI, PSP]

- id: visual_axis
  label: Relation to the visual axis
  modality: visual
  reportability: clinician
  detect_with: [slit_lamp_diffuse]
  by_severity:
    very_low: null
    low: null
    moderate: Visual axis clear
    high: Approaching but not covering the visual axis
    very_high: Close to, or threatening, the visual axis
  note: "Distance to the visual axis should be computed from the Unreal eye model, not from a generic corneal diameter (S-CR §2.9)."
  evidence: [S-CR §2.7, S-CR §2.11]
  evidence_level: [DI, PSP, CVR]

- id: refraction_effect
  label: Effect on vision and refraction
  modality: visual
  reportability: clinician
  detect_with: [visual_acuity, refraction]
  by_severity:
    very_low: null
    low: null
    moderate: Possible small change in astigmatism on refraction
    high: Increased astigmatism; vision may be less crisp in this eye
    very_high: Reduced vision or marked irregular astigmatism possible
  note: "No fixed 'x mm = y dioptres' rule is justified without an optical model (S-CR §2.20)."
  evidence: [S-BP, S-CR §2.8, S-CR §2.20]
  evidence_level: [ECE, DI, CVR]

- id: motility_restriction
  label: Restricted eye movement
  modality: visual
  reportability: clinician
  detect_with: [external]
  presence_probability: {very_high: 0.10}
  subtype_multiplier: {recurrent: 3.0}
  by_severity:
    very_low: null
    low: null
    moderate: null
    high: null
    very_high: Restricted movement when looking away from the lesion side
  evidence: [S-CR §2.4]
  evidence_level: [ECE, PSP, CVR]
```

<!-- data:examination -->
```yaml
questions_to_ask:                       # S-CR §2.14 unless stated
  - {topic: main_concern, ask: "What have you noticed about your eye?", why: "Open question (S-COM-GUIDE p5-7)."}
  - {topic: onset_duration, ask: "When did you first notice it?", why: "Duration and history."}
  - {topic: growth_change, ask: "Has it changed in size or look?", why: "Progression drives referral and surgery decisions."}
  - {topic: redness_episodes, ask: "Does it go red or inflamed, and how often?", why: "Activity is separate from size."}
  - {topic: symptom_character, ask: "Does it feel irritated, dry or gritty, or like something's in your eye?", why: "Common symptoms."}
  - {topic: vision, ask: "Has your vision changed, or do your glasses not seem right?", why: "Induced astigmatism; visual-axis threat."}
  - {topic: pain_light, ask: "Any pain or light sensitivity?", why: "Red-flag screen."}
  - {topic: contact_lenses, ask: "Do you wear contact lenses?", why: "Lens comfort and fitting issues."}
  - {topic: uv_outdoor, ask: "How much time do you spend outdoors, and do you wear sunglasses?", why: "Main risk factor (S-CR §2.2-2.3)."}
  - {topic: occupation, ask: "What do you do for work?", why: "Outdoor, dusty or windy work."}
  - {topic: previous_surgery, ask: "Have you had anything done to this eye before?", why: "Recurrence after surgery."}
  - {topic: double_vision, ask: "Any double vision, especially looking to the side?", why: "Advanced or recurrent disease."}
  - {topic: general_health, ask: "How is your general health? Any medicines or allergies?", why: "Standard history."}
  - {topic: impact_concerns, ask: "How does it affect you, and what worries you about it?", why: "Cosmetic and health worries (S-COM-GUIDE topic 6)."}
steps:
  - {id: visual_acuity, method: visual_acuity, action: "Measure vision in each eye.", looks_for: "Baseline; any drop in the affected eye.", reveals: [refraction_effect]}
  - {id: refraction, method: refraction, action: "Check refraction, especially astigmatism.", looks_for: "Induced astigmatism.", reveals: [refraction_effect]}
  - {id: external_diffuse, method: external, action: "Look at both eyes in diffuse light, in primary gaze and side gaze.", looks_for: "Triangular form, side, redness, eye movements.", reveals: [lesion_extension, inflammation, motility_restriction]}
  - {id: slit_lamp_diffuse, method: slit_lamp_diffuse, action: "Slit lamp, diffuse illumination.", looks_for: "Overall shape, redness, vascularity, relation to the visual axis.", reveals: [lesion_extension, vascularity, inflammation, visual_axis]}
  - {id: slit_lamp_focal, method: slit_lamp_focal, action: "Focal illumination at higher magnification; measure length and width.", looks_for: "Head and body, elevation, vessels, translucency (Tan grade), size for future comparison.", reveals: [lesion_extension, lesion_width, translucency, vascularity, elevation]}
  - {id: optical_section, method: slit_lamp_optical_section, action: "Optical section across the head.", looks_for: "Thickness and elevation.", reveals: [elevation]}
  - {id: topography, method: topography, action: "Corneal topography if astigmatism matters.", looks_for: "Irregular astigmatism.", reveals: [refraction_effect]}
red_flags:                              # concern rather than automatic classification (S-CR §2.15)
  - {flag: "Atypical look: leucoplakia (white plaque), a gelatinous mass, prominent feeder vessels or unusual shape (consider ocular surface squamous neoplasia)", source: "S-CR §2.15"}
  - {flag: "Rapid change in size or appearance", source: "case draft"}
  - {flag: "Growth towards the centre of the cornea or threat to vision", source: "S-CR §2.16; R-COO-PTERYGIUM"}
  - {flag: "Uncontrolled inflammation", source: "S-CR §2.16"}
  - {flag: "Significant pain or new, progressive loss of vision", source: "case draft"}
  - {flag: "Double vision or restricted eye movement", source: "S-CR §2.4"}
differentials:                          # S-CR §2.15
  - Pinguecula
  - Pseudopterygium
  - Ocular surface squamous neoplasia (OSSN)
consultation_topics:
  growth_change: [growth, grown, bigger, size, changed, lump, patch, spot]
  uv_outdoor: [sun, sunlight, outdoors, outside, sunglasses, uv, hat]
  occupation: [work, job, occupation]
  wind_dust: [wind, windy, dust, dusty]
  previous_surgery: [surgery, operation, removed, operated]
  double_vision: [double, two of]
```

## 4. Management and treatment

<!-- data:management -->
```yaml
tiers:
  - tier: self_care
    who: Patient, with optometrist advice
    options:
      - {option: "Protect from UV: sunglasses and a brimmed hat outdoors.", source: "S-CR §2.16; R-COO-PTERYGIUM", evidence_level: ECE}
      - {option: "Lubricating drops or ointment for irritation.", source: "R-COO-PTERYGIUM via S-CR §2.16", evidence_level: ECE}
  - tier: optometrist
    who: Optometrist within scope
    options:
      - {option: "Small or mildly symptomatic lesions: manage conservatively and monitor.", source: "S-CR §2.16", evidence_level: ECE}
      - {option: "Measure and record the size (and photograph if possible) for future comparison.", source: "S-CR §2.14; R-COO-PTERYGIUM", evidence_level: ECE}
      - {option: "Check vision and refraction for induced astigmatism.", source: "S-CR §2.14", evidence_level: ECE}
  - tier: independent_prescriber
    who: Optometrist independent prescriber (or equivalent)
    options:
      - {option: "Short-course topical steroid for inflammation when clinically appropriate.", source: "R-COO-PTERYGIUM via S-CR §2.16", evidence_level: ECE}
  - tier: medical_referral
    who: Ophthalmology
    options:
      - {option: "Refer if growing towards the centre of the cornea, inflammation is uncontrolled, or vision is threatened.", source: "R-COO-PTERYGIUM via S-CR §2.16", evidence_level: ECE}
      - {option: "Refer atypical lesions (possible OSSN) per local urgency rules.", source: "S-CR §2.15", evidence_level: ECE}
      - {option: "Surgery is considered for reduced vision or induced astigmatism, documented growth, persistent irritation despite treatment, restricted eye movement, and selected cosmetic concerns.", source: "S-CR §2.16; R-STATPEARLS-PTERYGIUM; R-PTERYGIUM-REVIEW", evidence_level: ECE}
      - {option: "Common UK approach: excision with a conjunctival graft; antibiotic and steroid drops afterwards. NHS service information quotes regrowth in about 5-10 of every 100 patients.", source: "R-GSTT-PTERYGIUM via S-CR §2.16", evidence_level: ECE}
      - {option: "Trial evidence: 6-month recurrence 3.3-16.7% with conjunctival autograft vs 6.4-42.3% with amniotic membrane; lower risk with autograft. Study evidence, not a promise for one patient.", source: "R-COCHRANE-PTERYGIUM via S-CR §2.16", evidence_level: ECE}
      - {option: "Project note: surgery 'scrapes it off the surface' and it often comes back.", source: "S-BP", evidence_level: DI}
patient_explanation:                    # plain-language points (CVR wording)
  - "It's a fleshy growth of the thin clear skin over the white of the eye, growing a little way onto the clear window at the front."
  - "It's linked to years of sunlight, wind and dust."
  - "Many need no treatment. We measure it so we can tell if it changes."
  - "Sunglasses and a hat outdoors, and lubricating drops, can help."
  - "If it grows towards the middle or affects your vision, an eye surgeon can remove it, but it can grow back."
  - "Come back sooner if it changes quickly, looks different, becomes painful, or your vision changes."
jargon_to_explain: [pterygium, conjunctiva, cornea, limbus, astigmatism, inflammation, slit lamp, OSSN]
follow_up: "Monitor according to the approved local protocol; measure at each visit to detect growth."
teaching_points:
  - Size and activity are separate; do not assume a big lesion is inflamed or a small one is quiet.
  - Measure and document size for comparison.
  - Look for atypical features before calling it an ordinary pterygium.
  - Explain that surgery is possible but recurrence happens.
```

## 5. Synthetic history pools

<!-- data:history -->
```yaml
onset:
  - {value: "noticed it gradually", weight: 0.9}
  - {value: "noticed it fairly suddenly, though it may have been there a while", weight: 0.1}
duration:
  - {value: "a few months", weight: 0.20}
  - {value: "about a year", weight: 0.35}
  - {value: "a couple of years", weight: 0.30}
  - {value: "several years", weight: 0.15}
pattern:
  - {value: "flares up red and irritated after time in the sun, wind or dust", weight: 0.45}
  - {value: "worse at the end of a day outdoors", weight: 0.25}
  - {value: "about the same most of the time", weight: 0.30}
progression:
  - {value: "seems to be slowly getting bigger", weight: 0.40}
  - {value: "hasn't changed that they can tell", weight: 0.40}
  - {value: "not sure; a family member thinks it is bigger", weight: 0.20}
previous_episodes:
  - {value: "has had red flare-ups that settled on their own", weight: 0.40}
  - {value: "no previous episodes they know of", weight: 0.60}
previous_treatment:
  - {value: "nothing yet", weight: 0.55}
  - {value: "uses lubricating drops now and then", weight: 0.35}
  - {value: "was told at a previous eye test there was a small growth to keep an eye on", weight: 0.10}
risk_context:                           # patient-known facts (S-BP; S-CR §2.2-2.3)
  - {fact: "works outdoors most days", weight: common, occupation_tag: outdoor}
  - {fact: "grew up in a hot, sunny climate and spent a lot of time outside", weight: plausible}
  - {fact: "rarely wears sunglasses", weight: common}
  - {fact: "lives or has worked in the countryside", weight: plausible}
  - {fact: "often works in windy or dusty conditions", weight: plausible}
concerns:
  - "worried it might be something serious"
  - "doesn't like how it looks"
  - "worried it will grow over the eye and affect their sight"
  - "worried they might need an operation"
expectations:
  - "wants to know what it is"
  - "hopes it can be removed"
  - "wants to know if it will keep growing"
```

## 6. Patient dialogue

<!-- data:dialogue -->
```yaml
opening_duration_template: "I first noticed it {duration} ago."
level_examples:                         # S-CR §2.12, one synthetic line per disease preset
  very_low: "I hadn't really noticed anything until someone pointed out the little patch."
  low: "It gets a bit irritated when it's dry or windy."
  moderate: "It sometimes feels like there's something in the eye, and it looks red now and again."
  high: "The eye gets quite irritated and I've noticed my vision isn't as crisp as it used to be."
  very_high: "It's grown further across the eye and my vision seems affected."
burden_examples:
  none: "It doesn't hurt or anything. I just noticed it and wanted it checked."
  mild: "It's a bit irritating now and then, mostly when it's windy."
  moderate: "It gets red and gritty quite often, and I'm a bit worried about it."
  severe: "It's sore and red most days and it's really getting me down."
grounded_phrases: [redness, irritation, burning, dryness, watering, something in my eye, the patch, blurry, glasses not right, how it looks]
```

## 7. Visual rendering for Unreal

Six stored properties at least: extension, width, thickness, opacity,
vascularity and inflammation [S-CR §2.17]. Only the extension bands are
clinically anchored; other ranges are PSP/CVR. Ranges are deliberately broad at
Very High so an advanced lesion need not be maximally red. Length, width and
area should come from the simulated cornea, not a generic diameter [S-CR §2.9].

<!-- data:render -->
```yaml
parameters:                             # values are [min, max] ranges sampled per eye; S-CR §2.17
  CornealExtension_mm: {type: range, unit: mm, healthy: [0.0, 0.0], very_low: [0.3, 0.9], low: [1.0, 1.9], moderate: [2.0, 2.9], high: [3.0, 4.0], very_high: [4.1, 5.5]}
  LimbalWidth_mm:      {type: range, unit: mm, healthy: [0.0, 0.0], very_low: [1.0, 2.5], low: [2.0, 3.5], moderate: [3.0, 4.5], high: [3.5, 5.5], very_high: [4.5, 7.0]}
  Opacity:             {type: range, unit: "0-1 (Tan T1-T3 concept)", healthy: [0.0, 0.0], very_low: [0.05, 0.15], low: [0.10, 0.30], moderate: [0.25, 0.55], high: [0.45, 0.80], very_high: [0.55, 1.00]}
  Vascularisation:     {type: range, unit: "0-1 (V1-V3 concept)", healthy: [0.0, 0.0], very_low: [0.05, 0.15], low: [0.10, 0.30], moderate: [0.20, 0.60], high: [0.30, 0.85], very_high: [0.20, 1.00]}
  Elevation:           {type: range, unit: "0-1", healthy: [0.0, 0.0], very_low: [0.05, 0.05], low: [0.10, 0.20], moderate: [0.25, 0.45], high: [0.45, 0.70], very_high: [0.50, 1.00]}
  Inflammation:        {type: range, unit: "0-1", healthy: [0.0, 0.0], very_low: [0.00, 0.10], low: [0.05, 0.30], moderate: [0.10, 0.60], high: [0.15, 0.85], very_high: [0.10, 1.00]}
  Fibrosis:            {type: range, unit: "0-1", healthy: [0.0, 0.0], very_low: [0.0, 0.1], low: [0.0, 0.2], moderate: [0.1, 0.4], high: [0.3, 0.7], very_high: [0.4, 1.0]}
  StockersLine:        {type: bool, healthy: false, very_low: false, low: false, moderate: false, high: false, very_high: false, note: "Optional iron line ahead of the head; enable manually (IE)"}
derived_by_renderer: [PterygiumProjectedArea_mm2, DistanceToVisualAxis_mm]   # compute from the actual eye mesh (S-CR §2.9)
modality_notes:
  - "Diffuse illumination: overall triangular form, redness and vascularity."
  - "Focal illumination and higher magnification: elevation, head/body, vessels, translucency."
  - "Optical section: thickness and elevation."
  - "Fluorescein and cobalt blue are not the main display for the lesion itself."
visual_prompts:                         # S-CR §2.11
  very_low: "High-resolution clinical slit-lamp image of a very early nasal pterygium: tiny triangular translucent fibrovascular tissue crossing just beyond the nasal limbus, less than approximately 1 mm corneal extension, underlying vessels fully visible, minimal vessel enlargement, surrounding conjunctiva nearly white."
  low: "Mild nasal pterygium with a thin triangular translucent body extending approximately 1-2 mm onto the cornea, clearly visible underlying episcleral vessels, slight pink vascularity, low tissue elevation, visual axis completely clear."
  moderate: "Established nasal pterygium extending approximately 2-3 mm beyond the limbus; triangular fibrovascular head and body, underlying vessels partly obscured, moderate visible vascular network and slight-to-moderate elevation; no central visual-axis obstruction."
  high: "Large nasal pterygium extending approximately 3-4 mm onto the cornea, broad triangular head, moderately thick fibrovascular tissue, prominent enlarged vessels, partial-to-marked opacity and visible local conjunctival injection; approaching but not covering the visual axis."
  very_high: "Advanced pterygium extending more than 4 mm from the limbus toward the central cornea, large elevated fibrovascular head, substantial tissue opacity/fibrosis and possible prominent engorged vessels; lesion close to or threatening the visual axis. Keep vascular activity independently adjustable rather than automatically maximal."
  inactive_large: "Large 4 mm nasal pterygium, thin-to-intermediate relatively pale tissue, low conjunctival injection and sparse non-engorged vessels, illustrating substantial geometric extension without high inflammatory activity."
  active_small: "2 mm nasal pterygium with fleshy elevated head, dense engorged vascular network and marked local hyperaemia despite comparatively limited corneal extension."
reference_images:                       # S-CR §2.10; none approved as canonical yet
  - {ref: P1, use: "0-2, 2-4, >4 mm grading and LengthP/WidthP/AreaP", url: "https://bjo.bmj.com/content/early/2023/02/28/bjo-2022-322552"}
  - {ref: P2, use: "trace / mild / moderate / severe examples", url: "https://www.mdpi.com/2075-4418/12/3/639"}
  - {ref: P3, use: "Tan T1-T3 translucency examples", url: "R-PTERYGIUM-VASC"}
  - {ref: S-BP image, use: "inflamed nasal pterygium photograph", url: "Blepharitis and Pterygium.docx"}
```

## 8. Case archetypes for testing

The reference asks for early test cases that include a textbook case, a
minimally symptomatic case, an asymmetric bilateral case and a **discordant**
case (big lesion, few symptoms, or the reverse) [S-CR shared architecture,
§2.13]. Educators can request these by id.

<!-- data:archetypes -->
```yaml
- {id: small_quiet_nasal, label: "Small asymptomatic nasal lesion", disease_severity: very_low, symptom_burden: none, location: nasal}
- {id: inflamed_small, label: "Small but inflamed lesion with irritation", disease_severity: low, symptom_burden: moderate, parameter_overrides: {Inflammation: 0.8, Vascularisation: 0.75, Opacity: 0.6, Elevation: 0.5}}
- {id: broad_stable_translucent, label: "Broad, stable, translucent lesion", disease_severity: high, symptom_burden: mild, parameter_overrides: {Opacity: 0.15, Inflammation: 0.05, Vascularisation: 0.15}}
- {id: bilateral_asymmetric, label: "Bilateral, asymmetric", disease_severity: moderate, laterality: both eyes, fellow_eye_offset: -2}
- {id: astigmatic_large, label: "Large lesion with blurred vision", disease_severity: high, symptom_burden: moderate, required_symptoms: [blurred_vision]}
- {id: advanced_visual_axis, label: "Advanced lesion approaching the visual axis", disease_severity: very_high, symptom_burden: moderate}
```

## 9. Validation checklist and evidence gaps

| # | Question for the reviewer | Where |
|---|---|---|
| 1 | Are the five extension bands right for teaching, especially the splits inside 0–2 and 2–4 mm? | `render.parameters.CornealExtension_mm` |
| 2 | Should activity (vascularity, inflammation) be a second educator control? | `render.parameters`, `archetypes` |
| 3 | What combination of size, distance to the visual axis and refraction makes a case "vision-threatening"? | `signs.visual_axis`, `signs.refraction_effect` |
| 4 | Is the OSDI-based burden table acceptable? | `severity_model.symptom_burden` |
| 5 | Is the S-BP 3-grade ↔ five-level mapping right? | Section 1 |
| 6 | Which referral and surgery points should students be taught? | `management.tiers` |
| 7 | Realistic share of bilateral and double-headed cases? | `pathology.laterality_weights`, `location_weights` |
| 8 | Which images become the canonical art references? | `render.reference_images` |

**Evidence gaps** [S-CR §2.20]: corneal extension in mm is the strongest
quantitative parameter. Evidence is weak for thresholds based on width, area,
redness or symptoms. The size–astigmatism link is real but not fixed enough for
an "x mm = y dioptres" rule without an optical model.
