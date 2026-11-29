# Assessor guidance

**Draft educational guidance; not a validated rubric or clinical protocol.**
This note translates the current assessor's scope and the project knowledge
architecture into transcript-assessment rules. Clinical examples and case
checklists remain subject to optometrist review.

## Assessment scope

The current assessor receives a synthetic case and a text transcript. It does
not receive verified slit-lamp observations, instrument-state telemetry,
independent examiner notes or a structured record that an examination step was
completed. Assess the learner's observable words only. A case fact describes
ground truth; it does not prove that the learner elicited, observed or explained
that fact.

The future assessment concept in the project architecture includes examination
technique and observed findings. Those require trustworthy event or examiner
evidence before they can be scored. Do not treat a spoken action command as
proof that the examination happened or was performed correctly.

## Evidence and scoring principles

- Anchor every claim about learner performance to a learner utterance in the
  transcript. Quote concise evidence where possible; do not invent dialogue.
- Distinguish an omitted question from an incorrect clinical statement. If the
  transcript does not show a topic being assessed, describe it as **not
  assessed**, not as a negative patient finding or demonstrated incompetence.
- Do not infer skill from patient personality, cooperation, anxiety, silence,
  or how much information the patient volunteered.
- Use case expectations only to identify a potentially relevant opportunity.
  The current cases and their clinical checklists are drafts; unapproved
  content is not authoritative clinical guidance.
- Keep feedback specific, balanced, respectful and actionable. Explain why an
  evidenced omission matters in this simulated case without overstating risk or
  giving unsupported real-world advice.
- The runtime requires an integer from 0 to 4 for each category and has no
  category-level "not assessed" value. This is a schema limitation, not
  permission to treat silence as failure. Make uncertainty and lack of
  opportunity explicit in the narrative and do not present the resulting total
  as a formal grade.

## Evidence boundaries by runtime category

| Runtime category | Transcript evidence that may support feedback | Do not infer |
|---|---|---|
| `communication_and_empathy` | Respectful language, acknowledgement of expressed concern, clear turn-taking, response to a stated preference | Empathy from a patient's anxiety level, or a patient's cooperation as learner skill |
| `presenting_complaint_and_symptom_analysis` | Questions and follow-ups about the concern and symptom details that are relevant to this case | Unasked symptoms as absent, or complete history-taking from a brief opening |
| `relevant_ocular_and_general_history` | Questions about relevant prior eye/health history, medicines, allergies and risk context when appropriate | Negative history from missing answers or from facts stored only in the case |
| `red_flag_screening` | Explicit questions about case-relevant warning symptoms and a proportionate response to disclosed answers | A negative red-flag screen when questions were not asked; medical correctness from an unreviewed case list |
| `examination_planning` | A stated, case-relevant proposed examination or explanation of what the learner intends to do | That an examination command was executed, a finding was observed, or technique was correct |
| `clinical_reasoning` | An explicit link between elicited history, stated observations and the learner's expressed interpretation, including acknowledged uncertainty | Hidden case findings as learner observations, an unstated diagnosis, or reasoning inferred only from the known case label |
| `explanation_and_management_communication` | Patient-facing explanation, uncertainty, discussed options and follow-up/next-step communication when present | The clinical appropriateness of advice against an unapproved protocol, or that unmentioned advice was given |

This mapping describes evidence boundaries; it does not add sub-scores or
replace the seven runtime categories.

## Draft scale and feedback shape

The current prompt defines a 0-4 scale from "not demonstrated" through
"thorough and well-reasoned". Treat it as a draft formative aid only. No
psychometric validation, pass threshold, category weighting, inter-rater
reliability or fairness analysis has been established for this implementation.

For each feedback point, prefer this sequence:

1. **Evidence:** what the learner said or what the transcript does not show.
2. **Interpretation:** which relevant behaviour this supports, or why it
   remains unassessed.
3. **Learning action:** one specific next step the learner can practise.

Do not make a formal pass/fail decision. Do not disclose the hidden diagnosis
or scenario label in the assessment response.

## Provenance and review

The assignment pack and the proposed knowledge-architecture report in the
project's parent folder are design inputs, not clinical evidence. The report
calls for clinician approval, traceable sources and separation between
draft and approved knowledge. Keep this note and the existing case checklists
in draft status until an optometry educator reviews the wording and intended
use.

Before any formal assessment use, the team should define category applicability
and scoring anchors, add a machine-readable not-assessed state, validate the
rubric with relevant educators, and evaluate score consistency and feedback
quality across representative transcripts. This note does not claim that those
steps have been completed.

## Supporting references

These references inform communication teaching, assessment design and
feedback. None validates the ModnyVR rubric.

1. Kurtz SM, Silverman JD. The Calgary-Cambridge Referenced Observation
   Guides: an aid to defining the curriculum and organizing the teaching in
   communication training programmes. *Medical Education*. 1996;30(2):83-89.
   [doi:10.1111/j.1365-2923.1996.tb00724.x](https://doi.org/10.1111/j.1365-2923.1996.tb00724.x)
2. Makoul G. The SEGUE Framework for teaching and assessing communication
   skills. *Patient Education and Counseling*. 2001;45(1):23-34.
   [doi:10.1016/S0738-3991(01)00136-7](https://doi.org/10.1016/S0738-3991(01)00136-7)
3. Makoul G. Essential Elements of Communication in Medical Encounters: The
   Kalamazoo Consensus Statement. *Academic Medicine*. 2001;76(4):390-393.
   [doi:10.1097/00001888-200104000-00021](https://doi.org/10.1097/00001888-200104000-00021)
4. Harden RM, Stevenson M, Downie WW, Wilson GM. Assessment of clinical
   competence using objective structured examination. *British Medical
   Journal*. 1975;1(5955):447-451.
   [doi:10.1136/bmj.1.5955.447](https://doi.org/10.1136/bmj.1.5955.447)
5. General Optical Council. *Standards for Optical Students*.
   [Official standards](https://optical.org/standards-and-guidance/standards/standards-for-optical-students.html).
   UK-specific; check the current edition and local requirements.
6. Hattie J, Timperley H. The Power of Feedback. *Review of Educational
   Research*. 2007;77(1):81-112.
   [doi:10.3102/003465430298487](https://doi.org/10.3102/003465430298487)
7. Norcini J, Burch V. Workplace-based assessment as an educational tool:
   AMEE Guide No. 31. *Medical Teacher*. 2007;29(9-10):855-871.
   [doi:10.1080/01421590701775453](https://doi.org/10.1080/01421590701775453)
