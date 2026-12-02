# Example diseases and scenarios

**Draft reference only; clinical and behavioural review is pending. Do not use
for real patient care or formal assessment.** This file contains all disease,
configuration, scenario and validation data from the supplied
`clinical_knowledge_v0.3.zip`, together with the standalone condition records,
schema and validation report. The assistant uses selected background from the
matching condition record, not the entire file. The patient does not receive
this material: diagnosis, examination findings and management material must not
be given to the patient agent. Patient responses use only their assigned
patient-known case facts and the separate behavioural guidance.

The archive's 36 synthetic scenarios combine nine anxiety/cooperation profiles
with four clinical configurations. These are source proposals, not clinically
validated scenarios. `null` means unknown or unavailable; an empty assigned
symptoms list means no symptoms were assigned, not that every symptom was ruled
out. Possible symptoms or examination findings are not automatically known to
the patient. The app does not currently select or run these source scenarios;
it continues to use its existing synthetic case files.

## Scenario index

| Scenario | Clinical configuration | Condition            | Profile | Anxiety  | Cooperation |  |
| -------- | ---------------------- | -------------------- | ------- | -------- | ----------- | - |
| SCN001   | CC001                  | Anterior Blepharitis | VP001   | low      | low         |  |
| SCN002   | CC001                  | Anterior Blepharitis | VP002   | low      | moderate    |  |
| SCN003   | CC001                  | Anterior Blepharitis | VP003   | low      | high        |  |
| SCN004   | CC001                  | Anterior Blepharitis | VP004   | moderate | low         |  |
| SCN005   | CC001                  | Anterior Blepharitis | VP005   | moderate | moderate    |  |
| SCN006   | CC001                  | Anterior Blepharitis | VP006   | moderate | high        |  |
| SCN007   | CC001                  | Anterior Blepharitis | VP007   | high     | low         |  |
| SCN008   | CC001                  | Anterior Blepharitis | VP008   | high     | moderate    |  |
| SCN009   | CC001                  | Anterior Blepharitis | VP009   | high     | high        |  |
| SCN010   | CC002                  | Pterygium            | VP001   | low      | low         |  |
| SCN011   | CC002                  | Pterygium            | VP002   | low      | moderate    |  |
| SCN012   | CC002                  | Pterygium            | VP003   | low      | high        |  |
| SCN013   | CC002                  | Pterygium            | VP004   | moderate | low         |  |
| SCN014   | CC002                  | Pterygium            | VP005   | moderate | moderate    |  |
| SCN015   | CC002                  | Pterygium            | VP006   | moderate | high        |  |
| SCN016   | CC002                  | Pterygium            | VP007   | high     | low         |  |
| SCN017   | CC002                  | Pterygium            | VP008   | high     | moderate    |  |
| SCN018   | CC002                  | Pterygium            | VP009   | high     | high        |  |
| SCN019   | CC003                  | Pterygium            | VP001   | low      | low         |  |
| SCN020   | CC003                  | Pterygium            | VP002   | low      | moderate    |  |
| SCN021   | CC003                  | Pterygium            | VP003   | low      | high        |  |
| SCN022   | CC003                  | Pterygium            | VP004   | moderate | low         |  |
| SCN023   | CC003                  | Pterygium            | VP005   | moderate | moderate    |  |
| SCN024   | CC003                  | Pterygium            | VP006   | moderate | high        |  |
| SCN025   | CC003                  | Pterygium            | VP007   | high     | low         |  |
| SCN026   | CC003                  | Pterygium            | VP008   | high     | moderate    |  |
| SCN027   | CC003                  | Pterygium            | VP009   | high     | high        |  |
| SCN028   | CC004                  | Pterygium            | VP001   | low      | low         |  |
| SCN029   | CC004                  | Pterygium            | VP002   | low      | moderate    |  |
| SCN030   | CC004                  | Pterygium            | VP003   | low      | high        |  |
| SCN031   | CC004                  | Pterygium            | VP004   | moderate | low         |  |
| SCN032   | CC004                  | Pterygium            | VP005   | moderate | moderate    |  |
| SCN033   | CC004                  | Pterygium            | VP006   | moderate | high        |  |
| SCN034   | CC004                  | Pterygium            | VP007   | high     | low         |  |
| SCN035   | CC004                  | Pterygium            | VP008   | high     | moderate    |  |
| SCN036   | CC004                  | Pterygium            | VP009   | high     | high        |  |

The app uses `medium` where the source says `moderate`. See [characteristics.md](../../assessor/knowledge/characteristics.md) for all personality profiles, communication domains and source references.

## Condition records

<!-- archive-data: clinical_knowledge.json#conditions -->

```json
{
  "anterior_blepharitis": {
    "condition_id": "CND001",
    "condition_name": "Anterior Blepharitis",
    "description": {
      "summary": "Anterior blepharitis affects the outer eyelid margin and eyelash base.",
      "source_id": "S002",
      "source_paragraph": 2
    },
    "subtypes": [
      {
        "subtype_id": "BL001",
        "name": "Staphylococcal blepharitis",
        "associated_factor": "Bacterial overcolonisation",
        "clinical_features": [
          "Sticky eyelids",
          "Red eyelids",
          "Eyelash loss or thinning",
          "Eyelash breakage",
          "Misdirected eyelashes"
        ],
        "source_paragraph": 2
      },
      {
        "subtype_id": "BL002",
        "name": "Seborrheic blepharitis",
        "associated_factor": "Seborrheic dermatitis",
        "clinical_features": [
          "Oily deposits at the base of eyelashes"
        ],
        "source_paragraph": 2
      },
      {
        "subtype_id": "BL003",
        "name": "Demodex blepharitis",
        "associated_factor": "Demodex mite infestation",
        "clinical_features": [
          "Cylindrical dandruff"
        ],
        "source_paragraph": 2
      }
    ],
    "risk_factors": [
      {
        "factor": "Dermatological conditions",
        "example": "Acne rosacea",
        "reported_percentage": {
          "minimum": 20,
          "maximum": 42
        },
        "population": "Patients with all types of blepharitis",
        "source_id": "S002",
        "source_paragraph": 6,
        "validation_status": "pending_clinical_review"
      },
      {
        "factor": "Demodicosis",
        "reported_percentage": {
          "value": 30
        },
        "population": null,
        "source_id": "S002",
        "source_paragraph": 6,
        "validation_status": "pending_clinical_review"
      }
    ],
    "symptoms": {
      "asymptomatic_possible": true,
      "reported_symptoms": [
        "Eye dryness"
      ],
      "patient_observed_features": [
        "Minor redness",
        "Flakes on eyelashes"
      ],
      "reported_percentage": {
        "minimum": 30,
        "maximum": 50
      },
      "percentage_context": "Dry eye symptoms as reported in the source",
      "severity_information": null,
      "source_id": "S002",
      "source_paragraph": 9,
      "validation_status": "pending_clinical_review"
    },
    "clinical_signs": {
      "general_signs": [
        "White flakes attached to eyelashes",
        "Eyelid redness"
      ],
      "subtype_specific_signs": {
        "BL001": [
          "Sticky eyelids",
          "Eyelash loss or thinning",
          "Eyelash breakage",
          "Misdirected eyelashes"
        ],
        "BL002": [
          "Oily deposits at the eyelash base"
        ],
        "BL003": [
          "Cylindrical dandruff"
        ]
      },
      "source_id": "S002",
      "source_paragraphs": [
        2,
        9
      ]
    },
    "severity_grading": {
      "grading_available": false,
      "grading_system": null,
      "grades": null,
      "severity_thresholds": null,
      "limitation": "The source does not provide explicit severity grading or symptom severity criteria.",
      "source_id": "S002",
      "source_paragraph": 9,
      "validation_status": "pending_clinical_review"
    },
    "diagnostic_approach": {
      "history_taking": [
        "History of symptoms",
        "History of flakes along the eyelid"
      ],
      "examinations": [
        {
          "name": "Slit lamp examination",
          "purpose": null,
          "source_paragraph": 12
        }
      ],
      "diagnostic_criteria": null,
      "differential_diagnoses": null,
      "source_id": "S002",
      "source_paragraphs": [
        11,
        12
      ],
      "validation_status": "pending_clinical_review"
    },
    "management": {
      "reported_interventions": [
        {
          "intervention": "Lid wipes",
          "indication": null,
          "frequency": null,
          "duration": null
        },
        {
          "intervention": "Tea tree oil lid wipes",
          "indication": "If Demodex is identified",
          "frequency": null,
          "duration": null
        }
      ],
      "follow_up": null,
      "referral_criteria": null,
      "contraindications": null,
      "source_id": "S002",
      "source_paragraph": 14,
      "validation_status": "pending_clinical_review"
    },
    "symptom_assessment_tool": null,
    "supporting_figures": [
      {
        "figure_id": "FIG001",
        "figure_label": "Figure 1",
        "description": "Different forms of blepharitis",
        "panels": {
          "A": "Seborrheic blepharitis",
          "B": "Staphylococcal blepharitis",
          "C": "Demodex infestation"
        },
        "source_id": "S002",
        "source_paragraph": 5,
        "image_review_status": "pending_review"
      }
    ],
    "source_references": [
      {
        "source_id": "S002",
        "filename": "Blepharitis and Pterygium.docx",
        "section": "Anterior Blepharitis",
        "paragraph_indices": [
          0,
          1,
          2,
          5,
          6,
          8,
          9,
          10,
          11,
          12,
          13,
          14
        ],
        "indexing": "zero_based",
        "original_text": "Anterior Blepharitis\nDescription of condition \nAnterior blepharitis are white flakes attached to the eyelashes. Anterior blepharitis affects the outer eyelid margin and eyelash base, primarily categorized as Staphylococcal blepharitis (bacterial overcolonisation causing sticky, red lids with frequent loss/thinning, breakage or misdirection of eyelashes), Seborrheic blepharitis (oily deposits at the base of the lashes, linked to seborrheic dermatitis) or Demodex blepharitis, causing cylindrical dandruff, related to Demodex mite infestation (Figure 1).\n\n\nFigure 1:\tDifferent forms of blepharitis: (A) seborrheic blepharitis, (B) staphylococcal blepharitis, (C) Demodex infestation\nRisk factors are: dermatological conditions (such as Acne rosacea - reported in 20% to 42% of patients with all types of blepharitis) and demodicosis (demodex in 30% of patients)\n  \nSymptoms: \nNone to dry eye symptoms (dryness, minor redness) in 30-50% - no information is available on severity and symptoms. Patient is likely to have observed their redness. They may also have seen the flakes on their eyelashes\nDiagnoses and examination approach: \nHistory of symptoms or flakes along eyelid\nSlit lamp examination – possible differentiation of time\nTreatment: \nLid wipes – with tea tree oil if Demodex identified\n"
      }
    ],
    "data_limitations": [
      "No explicit severity grading system is provided.",
      "Symptom severity information is limited.",
      "Reported percentages require source verification.",
      "The population underlying the Demodex percentage is not clearly specified.",
      "Diagnostic wording concerning differentiation requires clarification.",
      "Treatment frequency and duration are not specified.",
      "Contraindications and referral criteria are missing.",
      "No symptom assessment tool is specified.",
      "Supporting images require separate review.",
      "Clinical content requires expert validation."
    ],
    "validation_status": "pending_clinical_review"
  },
  "pterygium": {
    "condition_id": "CND002",
    "condition_name": "Pterygium",
    "description": {
      "summary": "Pterygium is an ocular surface lesion originating in the limbal conjunctiva with progressive involvement of the cornea.",
      "anatomical_origin": "Limbal conjunctiva",
      "affected_structure": "Cornea",
      "appearance": "Wing-like growth",
      "common_location": "Nasal limbus",
      "less_common_location": "Temporal limbus",
      "source_id": "S002",
      "source_paragraph": 18
    },
    "subtypes": null,
    "risk_factors": [
      {
        "factor": "Ultraviolet exposure",
        "associated_contexts": [
          "Growing up in a hot country",
          "Living in an area with little ozone",
          "Outdoor occupation"
        ],
        "reported_percentage": null,
        "source_id": "S002",
        "source_paragraph": 20,
        "validation_status": "pending_clinical_review"
      }
    ],
    "symptoms": {
      "asymptomatic_possible": true,
      "reported_symptoms": [
        "Eye dryness",
        "Eye irritation",
        "Blurred vision",
        "Significantly obscured vision"
      ],
      "patient_observed_features": [
        "Visible growth on the eye",
        "Visible blood vessels on the eye"
      ],
      "severity_relationship": "Symptoms are reported to become more common with advanced disease.",
      "reported_percentage": {
        "minimum": 10,
        "maximum": 12
      },
      "percentage_context": "Population percentage reported in the source; the exact measure requires clarification.",
      "source_id": "S002",
      "source_paragraphs": [
        23,
        24,
        25,
        26,
        29
      ],
      "validation_status": "pending_clinical_review"
    },
    "clinical_signs": {
      "general_signs": [
        "Wing-like ocular surface growth",
        "Growth originating in the limbal conjunctiva",
        "Possible extension onto the cornea"
      ],
      "advanced_findings": [
        "Extension towards or across the pupillary axis",
        "Marked irregular astigmatism"
      ],
      "source_id": "S002",
      "source_paragraphs": [
        18,
        24,
        25,
        26
      ]
    },
    "severity_grading": {
      "grading_available": true,
      "grading_system": "Three-grade classification described in the source document text",
      "grades": [
        {
          "grade_id": "PTG001",
          "grade": 1,
          "label": "Atrophic",
          "clinical_description": "Small growth limited to the limbus.",
          "clinical_signs": [
            "Small limbal growth"
          ],
          "symptoms": {
            "asymptomatic_possible": true,
            "possible_symptoms": null
          },
          "patient_observed_features": [
            "May notice the growth"
          ],
          "management_note": "May not require active treatment.",
          "source_paragraph": 24
        },
        {
          "grade_id": "PTG002",
          "grade": 2,
          "label": "Intermediate",
          "clinical_description": "Growth extends onto the cornea without reaching the pupillary margin.",
          "clinical_signs": [
            "Corneal extension",
            "Possible mild astigmatism"
          ],
          "symptoms": {
            "asymptomatic_possible": null,
            "possible_symptoms": [
              "Slightly blurred vision",
              "Eye irritation"
            ]
          },
          "patient_observed_features": null,
          "management_note": null,
          "source_paragraph": 25
        },
        {
          "grade_id": "PTG003",
          "grade": 3,
          "label": "Fleshy/Advanced",
          "clinical_description": "Growth covers a significant portion of the cornea and may reach or cross the pupillary axis.",
          "clinical_signs": [
            "Extensive corneal involvement",
            "Possible pupillary axis involvement",
            "Marked irregular astigmatism"
          ],
          "symptoms": {
            "asymptomatic_possible": null,
            "possible_symptoms": [
              "Significantly obscured vision"
            ]
          },
          "patient_observed_features": null,
          "management_note": null,
          "source_paragraph": 26
        }
      ],
      "severity_thresholds": null,
      "source_id": "S002",
      "source_paragraphs": [
        24,
        25,
        26
      ],
      "validation_status": "pending_clinical_review"
    },
    "diagnostic_approach": {
      "history_taking": [
        "History of eye dryness",
        "Patient observation of blood vessels on the eye"
      ],
      "examinations": [
        {
          "name": "Slit lamp examination",
          "purpose": "Assessment of the size and shape of the growth.",
          "source_paragraph": 30
        }
      ],
      "diagnostic_criteria": null,
      "differential_diagnoses": null,
      "source_id": "S002",
      "source_paragraphs": [
        29,
        30
      ],
      "validation_status": "pending_clinical_review"
    },
    "management": {
      "reported_interventions": [
        {
          "intervention": "Surgical removal",
          "description": "Removal of the growth from the ocular surface.",
          "indication": null,
          "frequency": null,
          "duration": null,
          "source_paragraph": 32
        }
      ],
      "grade_specific_management": [
        {
          "grade": 1,
          "management_note": "Active treatment may not be required.",
          "source_paragraph": 24
        }
      ],
      "recurrence_possible": true,
      "recurrence_rate": null,
      "follow_up": null,
      "referral_criteria": null,
      "contraindications": null,
      "source_id": "S002",
      "source_paragraphs": [
        24,
        32
      ],
      "validation_status": "pending_clinical_review"
    },
    "symptom_assessment_tool": {
      "tool_name": "Ocular Surface Disease Index",
      "abbreviation": "OSDI",
      "tool_type": "Symptom questionnaire",
      "score_interpretation": "Higher scores indicate worse symptoms.",
      "score_range": null,
      "scoring_formula": null,
      "severity_cutoffs": null,
      "questionnaire_items": null,
      "source_id": "S002",
      "source_paragraph": 27,
      "validation_status": "pending_clinical_review"
    },
    "supporting_figures": [
      {
        "figure_id": "FIG002",
        "figure_label": null,
        "description": "Supporting visual material requires separate inspection.",
        "source_id": "S002",
        "image_review_status": "pending_review",
        "structured_data_available": false
      }
    ],
    "source_references": [
      {
        "source_id": "S002",
        "filename": "Blepharitis and Pterygium.docx",
        "section": "Pterygium",
        "paragraph_indices": [
          16,
          17,
          18,
          20,
          22,
          23,
          24,
          25,
          26,
          27,
          28,
          29,
          30,
          31,
          32
        ],
        "indexing": "zero_based",
        "original_text": "Pterygium\nDescription of condition \nPterygium, from the Greek pterygos meaning “wing”, is a common ocular surface lesion originating in the limbal conjunctiva within the palpebral fissure with progressive involvement of the cornea. The lesion occurs more frequently at the nasal (nose side) limbus than the temporal with a characteristic wing-like appearance.\n\nRisk factors are: UV exposure, such as having been brough up in a hot country, one with little ozone or with an outdoors job\n  \nSymptoms: \nMore common the more advanced – occurs in 10-12% of population \nGrade 1 (Atrophic): The growth is small and limited to the limbus (the junction between the cornea and sclera). It is often asymptomatic and may not require active treatment. – no symptoms expected, but the patient may have noticed it\nGrade 2 (Intermediate): The growth extends onto the cornea but does not reach the pupillary margin. It may cause mild astigmatism (slightly blurred vision) or irritation. \nGrade 3 (Fleshy/Advanced): The growth covers a significant portion of the cornea and may reach or cross the pupillary axis, significantly obscuring vision and causing marked irregular astigmatism.\nOSDI = symptom questionnaire – the higher the number the worse the symptoms\nDiagnoses and examination approach: \nHistory of dryness symptoms or patient notices blood vessels on eye\nSlit lamp examination – size and shape\nTreatment: \nSurgery to scrape it off the ocular surface – often reoccurs\n\n"
      }
    ],
    "data_limitations": [
      "The three-grade classification requires clinical verification.",
      "The relationship between textual grading and embedded visual material requires review.",
      "The context of the reported 10-12 percent population figure is unclear.",
      "Grade-specific symptom probabilities are not provided.",
      "Quantitative severity thresholds are not specified.",
      "Surgical indications and referral criteria are not specified.",
      "Recurrence rates are not provided.",
      "OSDI scoring instructions and cutoffs are not provided.",
      "Supporting visual material requires separate review.",
      "Clinical content requires expert validation."
    ],
    "validation_status": "pending_clinical_review"
  }
}
```

## Four clinical configurations

<!-- archive-data: clinical_knowledge.json#clinical_configurations -->

```json
{
  "CC001": {
    "condition_key": "anterior_blepharitis",
    "grade_id": null,
    "subtype_id": null,
    "assigned_symptoms": [
      "Eye dryness"
    ],
    "assigned_patient_observations": [
      "Flakes on eyelashes"
    ],
    "assigned_clinical_signs": [
      "White flakes attached to eyelashes",
      "Eyelid redness"
    ],
    "source_id": "S002",
    "source_paragraphs": [
      2,
      9
    ],
    "content_origin": "source_informed_synthetic_configuration",
    "validation_status": "pending_clinical_review",
    "evidence_id": "CL_CC001"
  },
  "CC002": {
    "condition_key": "pterygium",
    "grade_id": "PTG001",
    "subtype_id": null,
    "assigned_symptoms": [],
    "assigned_patient_observations": [
      "Visible growth on the eye"
    ],
    "assigned_clinical_signs": [
      "Small limbal growth"
    ],
    "source_id": "S002",
    "source_paragraphs": [
      24
    ],
    "content_origin": "source_informed_synthetic_configuration",
    "validation_status": "pending_clinical_review",
    "evidence_id": "CL_CC002"
  },
  "CC003": {
    "condition_key": "pterygium",
    "grade_id": "PTG002",
    "subtype_id": null,
    "assigned_symptoms": [
      "Slightly blurred vision"
    ],
    "assigned_patient_observations": null,
    "assigned_clinical_signs": [
      "Corneal extension",
      "Mild astigmatism"
    ],
    "source_id": "S002",
    "source_paragraphs": [
      25
    ],
    "content_origin": "source_informed_synthetic_configuration",
    "validation_status": "pending_clinical_review",
    "evidence_id": "CL_CC003"
  },
  "CC004": {
    "condition_key": "pterygium",
    "grade_id": "PTG003",
    "subtype_id": null,
    "assigned_symptoms": [
      "Significantly obscured vision"
    ],
    "assigned_patient_observations": null,
    "assigned_clinical_signs": [
      "Extensive corneal involvement",
      "Marked irregular astigmatism"
    ],
    "source_id": "S002",
    "source_paragraphs": [
      26
    ],
    "content_origin": "source_informed_synthetic_configuration",
    "validation_status": "pending_clinical_review",
    "evidence_id": "CL_CC004"
  }
}
```

## All 36 source scenarios

<!-- archive-data: clinical_knowledge.json#virtual_patient_scenarios -->

```json
[
  {
    "scenario_id": "SCN001",
    "condition_id": "CND001",
    "condition_key": "anterior_blepharitis",
    "condition_name": "Anterior Blepharitis",
    "severity_grade": null,
    "personality_profile_id": "VP001",
    "anxiety_level": "low",
    "cooperation_level": "low",
    "clinical_context": {
      "description": {
        "summary": "Anterior blepharitis affects the outer eyelid margin and eyelash base.",
        "source_id": "S002",
        "source_paragraph": 2
      },
      "possible_symptoms": {
        "asymptomatic_possible": true,
        "reported_symptoms": [
          "Eye dryness"
        ],
        "patient_observed_features": [
          "Minor redness",
          "Flakes on eyelashes"
        ],
        "reported_percentage": {
          "minimum": 30,
          "maximum": 50
        },
        "percentage_context": "Dry eye symptoms as reported in the source",
        "severity_information": null,
        "source_id": "S002",
        "source_paragraph": 9,
        "validation_status": "pending_clinical_review"
      },
      "possible_clinical_signs": {
        "general_signs": [
          "White flakes attached to eyelashes",
          "Eyelid redness"
        ],
        "subtype_specific_signs": {
          "BL001": [
            "Sticky eyelids",
            "Eyelash loss or thinning",
            "Eyelash breakage",
            "Misdirected eyelashes"
          ],
          "BL002": [
            "Oily deposits at the eyelash base"
          ],
          "BL003": [
            "Cylindrical dandruff"
          ]
        },
        "source_id": "S002",
        "source_paragraphs": [
          2,
          9
        ]
      },
      "assigned_symptoms": [
        "Eye dryness"
      ],
      "assigned_clinical_signs": [
        "White flakes attached to eyelashes",
        "Eyelid redness"
      ],
      "assigned_patient_observations": [
        "Flakes on eyelashes"
      ],
      "subtype_id": null,
      "assignment_status": "synthetic_pending_clinical_review"
    },
    "behavioural_context": {
      "anxiety": {
        "symptom_expression": "Generally calm and factual",
        "concern_expression": "May express limited worry",
        "reassurance_response": "May accept clear explanations",
        "examination_behaviour": "May remain relaxed"
      },
      "cooperation": {
        "information_sharing": "May provide limited information",
        "participation": "May show hesitation",
        "instruction_response": "May require additional guidance",
        "communication_engagement": "May provide brief responses"
      }
    },
    "clinical_facts_locked": true,
    "content_origin": "synthetic_test_configuration",
    "is_real_patient_data": false,
    "validation_status": "pending_expert_review",
    "clinical_configuration_id": "CC001",
    "behavioural_state": {
      "baseline_personality": {
        "anxiety": "low",
        "cooperation": "low"
      },
      "initial_state": {
        "anxiety": "low",
        "engagement": null,
        "trust": null
      },
      "state_change_allowed": true,
      "baseline_personality_change_allowed": false,
      "clinical_facts_change_allowed": false,
      "interaction_history": []
    }
  },
  {
    "scenario_id": "SCN002",
    "condition_id": "CND001",
    "condition_key": "anterior_blepharitis",
    "condition_name": "Anterior Blepharitis",
    "severity_grade": null,
    "personality_profile_id": "VP002",
    "anxiety_level": "low",
    "cooperation_level": "moderate",
    "clinical_context": {
      "description": {
        "summary": "Anterior blepharitis affects the outer eyelid margin and eyelash base.",
        "source_id": "S002",
        "source_paragraph": 2
      },
      "possible_symptoms": {
        "asymptomatic_possible": true,
        "reported_symptoms": [
          "Eye dryness"
        ],
        "patient_observed_features": [
          "Minor redness",
          "Flakes on eyelashes"
        ],
        "reported_percentage": {
          "minimum": 30,
          "maximum": 50
        },
        "percentage_context": "Dry eye symptoms as reported in the source",
        "severity_information": null,
        "source_id": "S002",
        "source_paragraph": 9,
        "validation_status": "pending_clinical_review"
      },
      "possible_clinical_signs": {
        "general_signs": [
          "White flakes attached to eyelashes",
          "Eyelid redness"
        ],
        "subtype_specific_signs": {
          "BL001": [
            "Sticky eyelids",
            "Eyelash loss or thinning",
            "Eyelash breakage",
            "Misdirected eyelashes"
          ],
          "BL002": [
            "Oily deposits at the eyelash base"
          ],
          "BL003": [
            "Cylindrical dandruff"
          ]
        },
        "source_id": "S002",
        "source_paragraphs": [
          2,
          9
        ]
      },
      "assigned_symptoms": [
        "Eye dryness"
      ],
      "assigned_clinical_signs": [
        "White flakes attached to eyelashes",
        "Eyelid redness"
      ],
      "assigned_patient_observations": [
        "Flakes on eyelashes"
      ],
      "subtype_id": null,
      "assignment_status": "synthetic_pending_clinical_review"
    },
    "behavioural_context": {
      "anxiety": {
        "symptom_expression": "Generally calm and factual",
        "concern_expression": "May express limited worry",
        "reassurance_response": "May accept clear explanations",
        "examination_behaviour": "May remain relaxed"
      },
      "cooperation": {
        "information_sharing": "Generally shares relevant information",
        "participation": "Generally participates",
        "instruction_response": "May request occasional clarification",
        "communication_engagement": "Responds with variable engagement"
      }
    },
    "clinical_facts_locked": true,
    "content_origin": "synthetic_test_configuration",
    "is_real_patient_data": false,
    "validation_status": "pending_expert_review",
    "clinical_configuration_id": "CC001",
    "behavioural_state": {
      "baseline_personality": {
        "anxiety": "low",
        "cooperation": "moderate"
      },
      "initial_state": {
        "anxiety": "low",
        "engagement": null,
        "trust": null
      },
      "state_change_allowed": true,
      "baseline_personality_change_allowed": false,
      "clinical_facts_change_allowed": false,
      "interaction_history": []
    }
  },
  {
    "scenario_id": "SCN003",
    "condition_id": "CND001",
    "condition_key": "anterior_blepharitis",
    "condition_name": "Anterior Blepharitis",
    "severity_grade": null,
    "personality_profile_id": "VP003",
    "anxiety_level": "low",
    "cooperation_level": "high",
    "clinical_context": {
      "description": {
        "summary": "Anterior blepharitis affects the outer eyelid margin and eyelash base.",
        "source_id": "S002",
        "source_paragraph": 2
      },
      "possible_symptoms": {
        "asymptomatic_possible": true,
        "reported_symptoms": [
          "Eye dryness"
        ],
        "patient_observed_features": [
          "Minor redness",
          "Flakes on eyelashes"
        ],
        "reported_percentage": {
          "minimum": 30,
          "maximum": 50
        },
        "percentage_context": "Dry eye symptoms as reported in the source",
        "severity_information": null,
        "source_id": "S002",
        "source_paragraph": 9,
        "validation_status": "pending_clinical_review"
      },
      "possible_clinical_signs": {
        "general_signs": [
          "White flakes attached to eyelashes",
          "Eyelid redness"
        ],
        "subtype_specific_signs": {
          "BL001": [
            "Sticky eyelids",
            "Eyelash loss or thinning",
            "Eyelash breakage",
            "Misdirected eyelashes"
          ],
          "BL002": [
            "Oily deposits at the eyelash base"
          ],
          "BL003": [
            "Cylindrical dandruff"
          ]
        },
        "source_id": "S002",
        "source_paragraphs": [
          2,
          9
        ]
      },
      "assigned_symptoms": [
        "Eye dryness"
      ],
      "assigned_clinical_signs": [
        "White flakes attached to eyelashes",
        "Eyelid redness"
      ],
      "assigned_patient_observations": [
        "Flakes on eyelashes"
      ],
      "subtype_id": null,
      "assignment_status": "synthetic_pending_clinical_review"
    },
    "behavioural_context": {
      "anxiety": {
        "symptom_expression": "Generally calm and factual",
        "concern_expression": "May express limited worry",
        "reassurance_response": "May accept clear explanations",
        "examination_behaviour": "May remain relaxed"
      },
      "cooperation": {
        "information_sharing": "May provide detailed relevant information",
        "participation": "May actively participate",
        "instruction_response": "May engage readily with agreed instructions",
        "communication_engagement": "May actively communicate preferences"
      }
    },
    "clinical_facts_locked": true,
    "content_origin": "synthetic_test_configuration",
    "is_real_patient_data": false,
    "validation_status": "pending_expert_review",
    "clinical_configuration_id": "CC001",
    "behavioural_state": {
      "baseline_personality": {
        "anxiety": "low",
        "cooperation": "high"
      },
      "initial_state": {
        "anxiety": "low",
        "engagement": null,
        "trust": null
      },
      "state_change_allowed": true,
      "baseline_personality_change_allowed": false,
      "clinical_facts_change_allowed": false,
      "interaction_history": []
    }
  },
  {
    "scenario_id": "SCN004",
    "condition_id": "CND001",
    "condition_key": "anterior_blepharitis",
    "condition_name": "Anterior Blepharitis",
    "severity_grade": null,
    "personality_profile_id": "VP004",
    "anxiety_level": "moderate",
    "cooperation_level": "low",
    "clinical_context": {
      "description": {
        "summary": "Anterior blepharitis affects the outer eyelid margin and eyelash base.",
        "source_id": "S002",
        "source_paragraph": 2
      },
      "possible_symptoms": {
        "asymptomatic_possible": true,
        "reported_symptoms": [
          "Eye dryness"
        ],
        "patient_observed_features": [
          "Minor redness",
          "Flakes on eyelashes"
        ],
        "reported_percentage": {
          "minimum": 30,
          "maximum": 50
        },
        "percentage_context": "Dry eye symptoms as reported in the source",
        "severity_information": null,
        "source_id": "S002",
        "source_paragraph": 9,
        "validation_status": "pending_clinical_review"
      },
      "possible_clinical_signs": {
        "general_signs": [
          "White flakes attached to eyelashes",
          "Eyelid redness"
        ],
        "subtype_specific_signs": {
          "BL001": [
            "Sticky eyelids",
            "Eyelash loss or thinning",
            "Eyelash breakage",
            "Misdirected eyelashes"
          ],
          "BL002": [
            "Oily deposits at the eyelash base"
          ],
          "BL003": [
            "Cylindrical dandruff"
          ]
        },
        "source_id": "S002",
        "source_paragraphs": [
          2,
          9
        ]
      },
      "assigned_symptoms": [
        "Eye dryness"
      ],
      "assigned_clinical_signs": [
        "White flakes attached to eyelashes",
        "Eyelid redness"
      ],
      "assigned_patient_observations": [
        "Flakes on eyelashes"
      ],
      "subtype_id": null,
      "assignment_status": "synthetic_pending_clinical_review"
    },
    "behavioural_context": {
      "anxiety": {
        "symptom_expression": "May describe symptoms with concern",
        "concern_expression": "May ask about possible consequences",
        "reassurance_response": "May request additional explanations",
        "examination_behaviour": "May show occasional nervousness"
      },
      "cooperation": {
        "information_sharing": "May provide limited information",
        "participation": "May show hesitation",
        "instruction_response": "May require additional guidance",
        "communication_engagement": "May provide brief responses"
      }
    },
    "clinical_facts_locked": true,
    "content_origin": "synthetic_test_configuration",
    "is_real_patient_data": false,
    "validation_status": "pending_expert_review",
    "clinical_configuration_id": "CC001",
    "behavioural_state": {
      "baseline_personality": {
        "anxiety": "moderate",
        "cooperation": "low"
      },
      "initial_state": {
        "anxiety": "moderate",
        "engagement": null,
        "trust": null
      },
      "state_change_allowed": true,
      "baseline_personality_change_allowed": false,
      "clinical_facts_change_allowed": false,
      "interaction_history": []
    }
  },
  {
    "scenario_id": "SCN005",
    "condition_id": "CND001",
    "condition_key": "anterior_blepharitis",
    "condition_name": "Anterior Blepharitis",
    "severity_grade": null,
    "personality_profile_id": "VP005",
    "anxiety_level": "moderate",
    "cooperation_level": "moderate",
    "clinical_context": {
      "description": {
        "summary": "Anterior blepharitis affects the outer eyelid margin and eyelash base.",
        "source_id": "S002",
        "source_paragraph": 2
      },
      "possible_symptoms": {
        "asymptomatic_possible": true,
        "reported_symptoms": [
          "Eye dryness"
        ],
        "patient_observed_features": [
          "Minor redness",
          "Flakes on eyelashes"
        ],
        "reported_percentage": {
          "minimum": 30,
          "maximum": 50
        },
        "percentage_context": "Dry eye symptoms as reported in the source",
        "severity_information": null,
        "source_id": "S002",
        "source_paragraph": 9,
        "validation_status": "pending_clinical_review"
      },
      "possible_clinical_signs": {
        "general_signs": [
          "White flakes attached to eyelashes",
          "Eyelid redness"
        ],
        "subtype_specific_signs": {
          "BL001": [
            "Sticky eyelids",
            "Eyelash loss or thinning",
            "Eyelash breakage",
            "Misdirected eyelashes"
          ],
          "BL002": [
            "Oily deposits at the eyelash base"
          ],
          "BL003": [
            "Cylindrical dandruff"
          ]
        },
        "source_id": "S002",
        "source_paragraphs": [
          2,
          9
        ]
      },
      "assigned_symptoms": [
        "Eye dryness"
      ],
      "assigned_clinical_signs": [
        "White flakes attached to eyelashes",
        "Eyelid redness"
      ],
      "assigned_patient_observations": [
        "Flakes on eyelashes"
      ],
      "subtype_id": null,
      "assignment_status": "synthetic_pending_clinical_review"
    },
    "behavioural_context": {
      "anxiety": {
        "symptom_expression": "May describe symptoms with concern",
        "concern_expression": "May ask about possible consequences",
        "reassurance_response": "May request additional explanations",
        "examination_behaviour": "May show occasional nervousness"
      },
      "cooperation": {
        "information_sharing": "Generally shares relevant information",
        "participation": "Generally participates",
        "instruction_response": "May request occasional clarification",
        "communication_engagement": "Responds with variable engagement"
      }
    },
    "clinical_facts_locked": true,
    "content_origin": "synthetic_test_configuration",
    "is_real_patient_data": false,
    "validation_status": "pending_expert_review",
    "clinical_configuration_id": "CC001",
    "behavioural_state": {
      "baseline_personality": {
        "anxiety": "moderate",
        "cooperation": "moderate"
      },
      "initial_state": {
        "anxiety": "moderate",
        "engagement": null,
        "trust": null
      },
      "state_change_allowed": true,
      "baseline_personality_change_allowed": false,
      "clinical_facts_change_allowed": false,
      "interaction_history": []
    }
  },
  {
    "scenario_id": "SCN006",
    "condition_id": "CND001",
    "condition_key": "anterior_blepharitis",
    "condition_name": "Anterior Blepharitis",
    "severity_grade": null,
    "personality_profile_id": "VP006",
    "anxiety_level": "moderate",
    "cooperation_level": "high",
    "clinical_context": {
      "description": {
        "summary": "Anterior blepharitis affects the outer eyelid margin and eyelash base.",
        "source_id": "S002",
        "source_paragraph": 2
      },
      "possible_symptoms": {
        "asymptomatic_possible": true,
        "reported_symptoms": [
          "Eye dryness"
        ],
        "patient_observed_features": [
          "Minor redness",
          "Flakes on eyelashes"
        ],
        "reported_percentage": {
          "minimum": 30,
          "maximum": 50
        },
        "percentage_context": "Dry eye symptoms as reported in the source",
        "severity_information": null,
        "source_id": "S002",
        "source_paragraph": 9,
        "validation_status": "pending_clinical_review"
      },
      "possible_clinical_signs": {
        "general_signs": [
          "White flakes attached to eyelashes",
          "Eyelid redness"
        ],
        "subtype_specific_signs": {
          "BL001": [
            "Sticky eyelids",
            "Eyelash loss or thinning",
            "Eyelash breakage",
            "Misdirected eyelashes"
          ],
          "BL002": [
            "Oily deposits at the eyelash base"
          ],
          "BL003": [
            "Cylindrical dandruff"
          ]
        },
        "source_id": "S002",
        "source_paragraphs": [
          2,
          9
        ]
      },
      "assigned_symptoms": [
        "Eye dryness"
      ],
      "assigned_clinical_signs": [
        "White flakes attached to eyelashes",
        "Eyelid redness"
      ],
      "assigned_patient_observations": [
        "Flakes on eyelashes"
      ],
      "subtype_id": null,
      "assignment_status": "synthetic_pending_clinical_review"
    },
    "behavioural_context": {
      "anxiety": {
        "symptom_expression": "May describe symptoms with concern",
        "concern_expression": "May ask about possible consequences",
        "reassurance_response": "May request additional explanations",
        "examination_behaviour": "May show occasional nervousness"
      },
      "cooperation": {
        "information_sharing": "May provide detailed relevant information",
        "participation": "May actively participate",
        "instruction_response": "May engage readily with agreed instructions",
        "communication_engagement": "May actively communicate preferences"
      }
    },
    "clinical_facts_locked": true,
    "content_origin": "synthetic_test_configuration",
    "is_real_patient_data": false,
    "validation_status": "pending_expert_review",
    "clinical_configuration_id": "CC001",
    "behavioural_state": {
      "baseline_personality": {
        "anxiety": "moderate",
        "cooperation": "high"
      },
      "initial_state": {
        "anxiety": "moderate",
        "engagement": null,
        "trust": null
      },
      "state_change_allowed": true,
      "baseline_personality_change_allowed": false,
      "clinical_facts_change_allowed": false,
      "interaction_history": []
    }
  },
  {
    "scenario_id": "SCN007",
    "condition_id": "CND001",
    "condition_key": "anterior_blepharitis",
    "condition_name": "Anterior Blepharitis",
    "severity_grade": null,
    "personality_profile_id": "VP007",
    "anxiety_level": "high",
    "cooperation_level": "low",
    "clinical_context": {
      "description": {
        "summary": "Anterior blepharitis affects the outer eyelid margin and eyelash base.",
        "source_id": "S002",
        "source_paragraph": 2
      },
      "possible_symptoms": {
        "asymptomatic_possible": true,
        "reported_symptoms": [
          "Eye dryness"
        ],
        "patient_observed_features": [
          "Minor redness",
          "Flakes on eyelashes"
        ],
        "reported_percentage": {
          "minimum": 30,
          "maximum": 50
        },
        "percentage_context": "Dry eye symptoms as reported in the source",
        "severity_information": null,
        "source_id": "S002",
        "source_paragraph": 9,
        "validation_status": "pending_clinical_review"
      },
      "possible_clinical_signs": {
        "general_signs": [
          "White flakes attached to eyelashes",
          "Eyelid redness"
        ],
        "subtype_specific_signs": {
          "BL001": [
            "Sticky eyelids",
            "Eyelash loss or thinning",
            "Eyelash breakage",
            "Misdirected eyelashes"
          ],
          "BL002": [
            "Oily deposits at the eyelash base"
          ],
          "BL003": [
            "Cylindrical dandruff"
          ]
        },
        "source_id": "S002",
        "source_paragraphs": [
          2,
          9
        ]
      },
      "assigned_symptoms": [
        "Eye dryness"
      ],
      "assigned_clinical_signs": [
        "White flakes attached to eyelashes",
        "Eyelid redness"
      ],
      "assigned_patient_observations": [
        "Flakes on eyelashes"
      ],
      "subtype_id": null,
      "assignment_status": "synthetic_pending_clinical_review"
    },
    "behavioural_context": {
      "anxiety": {
        "symptom_expression": "May express symptoms with heightened concern",
        "concern_expression": "May fear serious consequences",
        "reassurance_response": "May require repeated explanations",
        "examination_behaviour": "May experience test-related anxiety"
      },
      "cooperation": {
        "information_sharing": "May provide limited information",
        "participation": "May show hesitation",
        "instruction_response": "May require additional guidance",
        "communication_engagement": "May provide brief responses"
      }
    },
    "clinical_facts_locked": true,
    "content_origin": "synthetic_test_configuration",
    "is_real_patient_data": false,
    "validation_status": "pending_expert_review",
    "clinical_configuration_id": "CC001",
    "behavioural_state": {
      "baseline_personality": {
        "anxiety": "high",
        "cooperation": "low"
      },
      "initial_state": {
        "anxiety": "high",
        "engagement": null,
        "trust": null
      },
      "state_change_allowed": true,
      "baseline_personality_change_allowed": false,
      "clinical_facts_change_allowed": false,
      "interaction_history": []
    }
  },
  {
    "scenario_id": "SCN008",
    "condition_id": "CND001",
    "condition_key": "anterior_blepharitis",
    "condition_name": "Anterior Blepharitis",
    "severity_grade": null,
    "personality_profile_id": "VP008",
    "anxiety_level": "high",
    "cooperation_level": "moderate",
    "clinical_context": {
      "description": {
        "summary": "Anterior blepharitis affects the outer eyelid margin and eyelash base.",
        "source_id": "S002",
        "source_paragraph": 2
      },
      "possible_symptoms": {
        "asymptomatic_possible": true,
        "reported_symptoms": [
          "Eye dryness"
        ],
        "patient_observed_features": [
          "Minor redness",
          "Flakes on eyelashes"
        ],
        "reported_percentage": {
          "minimum": 30,
          "maximum": 50
        },
        "percentage_context": "Dry eye symptoms as reported in the source",
        "severity_information": null,
        "source_id": "S002",
        "source_paragraph": 9,
        "validation_status": "pending_clinical_review"
      },
      "possible_clinical_signs": {
        "general_signs": [
          "White flakes attached to eyelashes",
          "Eyelid redness"
        ],
        "subtype_specific_signs": {
          "BL001": [
            "Sticky eyelids",
            "Eyelash loss or thinning",
            "Eyelash breakage",
            "Misdirected eyelashes"
          ],
          "BL002": [
            "Oily deposits at the eyelash base"
          ],
          "BL003": [
            "Cylindrical dandruff"
          ]
        },
        "source_id": "S002",
        "source_paragraphs": [
          2,
          9
        ]
      },
      "assigned_symptoms": [
        "Eye dryness"
      ],
      "assigned_clinical_signs": [
        "White flakes attached to eyelashes",
        "Eyelid redness"
      ],
      "assigned_patient_observations": [
        "Flakes on eyelashes"
      ],
      "subtype_id": null,
      "assignment_status": "synthetic_pending_clinical_review"
    },
    "behavioural_context": {
      "anxiety": {
        "symptom_expression": "May express symptoms with heightened concern",
        "concern_expression": "May fear serious consequences",
        "reassurance_response": "May require repeated explanations",
        "examination_behaviour": "May experience test-related anxiety"
      },
      "cooperation": {
        "information_sharing": "Generally shares relevant information",
        "participation": "Generally participates",
        "instruction_response": "May request occasional clarification",
        "communication_engagement": "Responds with variable engagement"
      }
    },
    "clinical_facts_locked": true,
    "content_origin": "synthetic_test_configuration",
    "is_real_patient_data": false,
    "validation_status": "pending_expert_review",
    "clinical_configuration_id": "CC001",
    "behavioural_state": {
      "baseline_personality": {
        "anxiety": "high",
        "cooperation": "moderate"
      },
      "initial_state": {
        "anxiety": "high",
        "engagement": null,
        "trust": null
      },
      "state_change_allowed": true,
      "baseline_personality_change_allowed": false,
      "clinical_facts_change_allowed": false,
      "interaction_history": []
    }
  },
  {
    "scenario_id": "SCN009",
    "condition_id": "CND001",
    "condition_key": "anterior_blepharitis",
    "condition_name": "Anterior Blepharitis",
    "severity_grade": null,
    "personality_profile_id": "VP009",
    "anxiety_level": "high",
    "cooperation_level": "high",
    "clinical_context": {
      "description": {
        "summary": "Anterior blepharitis affects the outer eyelid margin and eyelash base.",
        "source_id": "S002",
        "source_paragraph": 2
      },
      "possible_symptoms": {
        "asymptomatic_possible": true,
        "reported_symptoms": [
          "Eye dryness"
        ],
        "patient_observed_features": [
          "Minor redness",
          "Flakes on eyelashes"
        ],
        "reported_percentage": {
          "minimum": 30,
          "maximum": 50
        },
        "percentage_context": "Dry eye symptoms as reported in the source",
        "severity_information": null,
        "source_id": "S002",
        "source_paragraph": 9,
        "validation_status": "pending_clinical_review"
      },
      "possible_clinical_signs": {
        "general_signs": [
          "White flakes attached to eyelashes",
          "Eyelid redness"
        ],
        "subtype_specific_signs": {
          "BL001": [
            "Sticky eyelids",
            "Eyelash loss or thinning",
            "Eyelash breakage",
            "Misdirected eyelashes"
          ],
          "BL002": [
            "Oily deposits at the eyelash base"
          ],
          "BL003": [
            "Cylindrical dandruff"
          ]
        },
        "source_id": "S002",
        "source_paragraphs": [
          2,
          9
        ]
      },
      "assigned_symptoms": [
        "Eye dryness"
      ],
      "assigned_clinical_signs": [
        "White flakes attached to eyelashes",
        "Eyelid redness"
      ],
      "assigned_patient_observations": [
        "Flakes on eyelashes"
      ],
      "subtype_id": null,
      "assignment_status": "synthetic_pending_clinical_review"
    },
    "behavioural_context": {
      "anxiety": {
        "symptom_expression": "May express symptoms with heightened concern",
        "concern_expression": "May fear serious consequences",
        "reassurance_response": "May require repeated explanations",
        "examination_behaviour": "May experience test-related anxiety"
      },
      "cooperation": {
        "information_sharing": "May provide detailed relevant information",
        "participation": "May actively participate",
        "instruction_response": "May engage readily with agreed instructions",
        "communication_engagement": "May actively communicate preferences"
      }
    },
    "clinical_facts_locked": true,
    "content_origin": "synthetic_test_configuration",
    "is_real_patient_data": false,
    "validation_status": "pending_expert_review",
    "clinical_configuration_id": "CC001",
    "behavioural_state": {
      "baseline_personality": {
        "anxiety": "high",
        "cooperation": "high"
      },
      "initial_state": {
        "anxiety": "high",
        "engagement": null,
        "trust": null
      },
      "state_change_allowed": true,
      "baseline_personality_change_allowed": false,
      "clinical_facts_change_allowed": false,
      "interaction_history": []
    }
  },
  {
    "scenario_id": "SCN010",
    "condition_id": "CND002",
    "condition_key": "pterygium",
    "condition_name": "Pterygium",
    "severity_grade": {
      "grade_id": "PTG001",
      "grade": 1,
      "label": "Atrophic",
      "clinical_description": "Small growth limited to the limbus.",
      "clinical_signs": [
        "Small limbal growth"
      ],
      "symptoms": {
        "asymptomatic_possible": true,
        "possible_symptoms": null
      },
      "patient_observed_features": [
        "May notice the growth"
      ],
      "management_note": "May not require active treatment.",
      "source_paragraph": 24
    },
    "personality_profile_id": "VP001",
    "anxiety_level": "low",
    "cooperation_level": "low",
    "clinical_context": {
      "description": {
        "summary": "Pterygium is an ocular surface lesion originating in the limbal conjunctiva with progressive involvement of the cornea.",
        "anatomical_origin": "Limbal conjunctiva",
        "affected_structure": "Cornea",
        "appearance": "Wing-like growth",
        "common_location": "Nasal limbus",
        "less_common_location": "Temporal limbus",
        "source_id": "S002",
        "source_paragraph": 18
      },
      "possible_symptoms": {
        "asymptomatic_possible": true,
        "reported_symptoms": [
          "Eye dryness",
          "Eye irritation",
          "Blurred vision",
          "Significantly obscured vision"
        ],
        "patient_observed_features": [
          "Visible growth on the eye",
          "Visible blood vessels on the eye"
        ],
        "severity_relationship": "Symptoms are reported to become more common with advanced disease.",
        "reported_percentage": {
          "minimum": 10,
          "maximum": 12
        },
        "percentage_context": "Population percentage reported in the source; the exact measure requires clarification.",
        "source_id": "S002",
        "source_paragraphs": [
          23,
          24,
          25,
          26,
          29
        ],
        "validation_status": "pending_clinical_review"
      },
      "possible_clinical_signs": {
        "general_signs": [
          "Wing-like ocular surface growth",
          "Growth originating in the limbal conjunctiva",
          "Possible extension onto the cornea"
        ],
        "advanced_findings": [
          "Extension towards or across the pupillary axis",
          "Marked irregular astigmatism"
        ],
        "source_id": "S002",
        "source_paragraphs": [
          18,
          24,
          25,
          26
        ]
      },
      "assigned_symptoms": [],
      "assigned_clinical_signs": [
        "Small limbal growth"
      ],
      "assigned_patient_observations": [
        "Visible growth on the eye"
      ],
      "subtype_id": null,
      "assignment_status": "synthetic_pending_clinical_review"
    },
    "behavioural_context": {
      "anxiety": {
        "symptom_expression": "Generally calm and factual",
        "concern_expression": "May express limited worry",
        "reassurance_response": "May accept clear explanations",
        "examination_behaviour": "May remain relaxed"
      },
      "cooperation": {
        "information_sharing": "May provide limited information",
        "participation": "May show hesitation",
        "instruction_response": "May require additional guidance",
        "communication_engagement": "May provide brief responses"
      }
    },
    "clinical_facts_locked": true,
    "content_origin": "synthetic_test_configuration",
    "is_real_patient_data": false,
    "validation_status": "pending_expert_review",
    "clinical_configuration_id": "CC002",
    "behavioural_state": {
      "baseline_personality": {
        "anxiety": "low",
        "cooperation": "low"
      },
      "initial_state": {
        "anxiety": "low",
        "engagement": null,
        "trust": null
      },
      "state_change_allowed": true,
      "baseline_personality_change_allowed": false,
      "clinical_facts_change_allowed": false,
      "interaction_history": []
    }
  },
  {
    "scenario_id": "SCN011",
    "condition_id": "CND002",
    "condition_key": "pterygium",
    "condition_name": "Pterygium",
    "severity_grade": {
      "grade_id": "PTG001",
      "grade": 1,
      "label": "Atrophic",
      "clinical_description": "Small growth limited to the limbus.",
      "clinical_signs": [
        "Small limbal growth"
      ],
      "symptoms": {
        "asymptomatic_possible": true,
        "possible_symptoms": null
      },
      "patient_observed_features": [
        "May notice the growth"
      ],
      "management_note": "May not require active treatment.",
      "source_paragraph": 24
    },
    "personality_profile_id": "VP002",
    "anxiety_level": "low",
    "cooperation_level": "moderate",
    "clinical_context": {
      "description": {
        "summary": "Pterygium is an ocular surface lesion originating in the limbal conjunctiva with progressive involvement of the cornea.",
        "anatomical_origin": "Limbal conjunctiva",
        "affected_structure": "Cornea",
        "appearance": "Wing-like growth",
        "common_location": "Nasal limbus",
        "less_common_location": "Temporal limbus",
        "source_id": "S002",
        "source_paragraph": 18
      },
      "possible_symptoms": {
        "asymptomatic_possible": true,
        "reported_symptoms": [
          "Eye dryness",
          "Eye irritation",
          "Blurred vision",
          "Significantly obscured vision"
        ],
        "patient_observed_features": [
          "Visible growth on the eye",
          "Visible blood vessels on the eye"
        ],
        "severity_relationship": "Symptoms are reported to become more common with advanced disease.",
        "reported_percentage": {
          "minimum": 10,
          "maximum": 12
        },
        "percentage_context": "Population percentage reported in the source; the exact measure requires clarification.",
        "source_id": "S002",
        "source_paragraphs": [
          23,
          24,
          25,
          26,
          29
        ],
        "validation_status": "pending_clinical_review"
      },
      "possible_clinical_signs": {
        "general_signs": [
          "Wing-like ocular surface growth",
          "Growth originating in the limbal conjunctiva",
          "Possible extension onto the cornea"
        ],
        "advanced_findings": [
          "Extension towards or across the pupillary axis",
          "Marked irregular astigmatism"
        ],
        "source_id": "S002",
        "source_paragraphs": [
          18,
          24,
          25,
          26
        ]
      },
      "assigned_symptoms": [],
      "assigned_clinical_signs": [
        "Small limbal growth"
      ],
      "assigned_patient_observations": [
        "Visible growth on the eye"
      ],
      "subtype_id": null,
      "assignment_status": "synthetic_pending_clinical_review"
    },
    "behavioural_context": {
      "anxiety": {
        "symptom_expression": "Generally calm and factual",
        "concern_expression": "May express limited worry",
        "reassurance_response": "May accept clear explanations",
        "examination_behaviour": "May remain relaxed"
      },
      "cooperation": {
        "information_sharing": "Generally shares relevant information",
        "participation": "Generally participates",
        "instruction_response": "May request occasional clarification",
        "communication_engagement": "Responds with variable engagement"
      }
    },
    "clinical_facts_locked": true,
    "content_origin": "synthetic_test_configuration",
    "is_real_patient_data": false,
    "validation_status": "pending_expert_review",
    "clinical_configuration_id": "CC002",
    "behavioural_state": {
      "baseline_personality": {
        "anxiety": "low",
        "cooperation": "moderate"
      },
      "initial_state": {
        "anxiety": "low",
        "engagement": null,
        "trust": null
      },
      "state_change_allowed": true,
      "baseline_personality_change_allowed": false,
      "clinical_facts_change_allowed": false,
      "interaction_history": []
    }
  },
  {
    "scenario_id": "SCN012",
    "condition_id": "CND002",
    "condition_key": "pterygium",
    "condition_name": "Pterygium",
    "severity_grade": {
      "grade_id": "PTG001",
      "grade": 1,
      "label": "Atrophic",
      "clinical_description": "Small growth limited to the limbus.",
      "clinical_signs": [
        "Small limbal growth"
      ],
      "symptoms": {
        "asymptomatic_possible": true,
        "possible_symptoms": null
      },
      "patient_observed_features": [
        "May notice the growth"
      ],
      "management_note": "May not require active treatment.",
      "source_paragraph": 24
    },
    "personality_profile_id": "VP003",
    "anxiety_level": "low",
    "cooperation_level": "high",
    "clinical_context": {
      "description": {
        "summary": "Pterygium is an ocular surface lesion originating in the limbal conjunctiva with progressive involvement of the cornea.",
        "anatomical_origin": "Limbal conjunctiva",
        "affected_structure": "Cornea",
        "appearance": "Wing-like growth",
        "common_location": "Nasal limbus",
        "less_common_location": "Temporal limbus",
        "source_id": "S002",
        "source_paragraph": 18
      },
      "possible_symptoms": {
        "asymptomatic_possible": true,
        "reported_symptoms": [
          "Eye dryness",
          "Eye irritation",
          "Blurred vision",
          "Significantly obscured vision"
        ],
        "patient_observed_features": [
          "Visible growth on the eye",
          "Visible blood vessels on the eye"
        ],
        "severity_relationship": "Symptoms are reported to become more common with advanced disease.",
        "reported_percentage": {
          "minimum": 10,
          "maximum": 12
        },
        "percentage_context": "Population percentage reported in the source; the exact measure requires clarification.",
        "source_id": "S002",
        "source_paragraphs": [
          23,
          24,
          25,
          26,
          29
        ],
        "validation_status": "pending_clinical_review"
      },
      "possible_clinical_signs": {
        "general_signs": [
          "Wing-like ocular surface growth",
          "Growth originating in the limbal conjunctiva",
          "Possible extension onto the cornea"
        ],
        "advanced_findings": [
          "Extension towards or across the pupillary axis",
          "Marked irregular astigmatism"
        ],
        "source_id": "S002",
        "source_paragraphs": [
          18,
          24,
          25,
          26
        ]
      },
      "assigned_symptoms": [],
      "assigned_clinical_signs": [
        "Small limbal growth"
      ],
      "assigned_patient_observations": [
        "Visible growth on the eye"
      ],
      "subtype_id": null,
      "assignment_status": "synthetic_pending_clinical_review"
    },
    "behavioural_context": {
      "anxiety": {
        "symptom_expression": "Generally calm and factual",
        "concern_expression": "May express limited worry",
        "reassurance_response": "May accept clear explanations",
        "examination_behaviour": "May remain relaxed"
      },
      "cooperation": {
        "information_sharing": "May provide detailed relevant information",
        "participation": "May actively participate",
        "instruction_response": "May engage readily with agreed instructions",
        "communication_engagement": "May actively communicate preferences"
      }
    },
    "clinical_facts_locked": true,
    "content_origin": "synthetic_test_configuration",
    "is_real_patient_data": false,
    "validation_status": "pending_expert_review",
    "clinical_configuration_id": "CC002",
    "behavioural_state": {
      "baseline_personality": {
        "anxiety": "low",
        "cooperation": "high"
      },
      "initial_state": {
        "anxiety": "low",
        "engagement": null,
        "trust": null
      },
      "state_change_allowed": true,
      "baseline_personality_change_allowed": false,
      "clinical_facts_change_allowed": false,
      "interaction_history": []
    }
  },
  {
    "scenario_id": "SCN013",
    "condition_id": "CND002",
    "condition_key": "pterygium",
    "condition_name": "Pterygium",
    "severity_grade": {
      "grade_id": "PTG001",
      "grade": 1,
      "label": "Atrophic",
      "clinical_description": "Small growth limited to the limbus.",
      "clinical_signs": [
        "Small limbal growth"
      ],
      "symptoms": {
        "asymptomatic_possible": true,
        "possible_symptoms": null
      },
      "patient_observed_features": [
        "May notice the growth"
      ],
      "management_note": "May not require active treatment.",
      "source_paragraph": 24
    },
    "personality_profile_id": "VP004",
    "anxiety_level": "moderate",
    "cooperation_level": "low",
    "clinical_context": {
      "description": {
        "summary": "Pterygium is an ocular surface lesion originating in the limbal conjunctiva with progressive involvement of the cornea.",
        "anatomical_origin": "Limbal conjunctiva",
        "affected_structure": "Cornea",
        "appearance": "Wing-like growth",
        "common_location": "Nasal limbus",
        "less_common_location": "Temporal limbus",
        "source_id": "S002",
        "source_paragraph": 18
      },
      "possible_symptoms": {
        "asymptomatic_possible": true,
        "reported_symptoms": [
          "Eye dryness",
          "Eye irritation",
          "Blurred vision",
          "Significantly obscured vision"
        ],
        "patient_observed_features": [
          "Visible growth on the eye",
          "Visible blood vessels on the eye"
        ],
        "severity_relationship": "Symptoms are reported to become more common with advanced disease.",
        "reported_percentage": {
          "minimum": 10,
          "maximum": 12
        },
        "percentage_context": "Population percentage reported in the source; the exact measure requires clarification.",
        "source_id": "S002",
        "source_paragraphs": [
          23,
          24,
          25,
          26,
          29
        ],
        "validation_status": "pending_clinical_review"
      },
      "possible_clinical_signs": {
        "general_signs": [
          "Wing-like ocular surface growth",
          "Growth originating in the limbal conjunctiva",
          "Possible extension onto the cornea"
        ],
        "advanced_findings": [
          "Extension towards or across the pupillary axis",
          "Marked irregular astigmatism"
        ],
        "source_id": "S002",
        "source_paragraphs": [
          18,
          24,
          25,
          26
        ]
      },
      "assigned_symptoms": [],
      "assigned_clinical_signs": [
        "Small limbal growth"
      ],
      "assigned_patient_observations": [
        "Visible growth on the eye"
      ],
      "subtype_id": null,
      "assignment_status": "synthetic_pending_clinical_review"
    },
    "behavioural_context": {
      "anxiety": {
        "symptom_expression": "May describe symptoms with concern",
        "concern_expression": "May ask about possible consequences",
        "reassurance_response": "May request additional explanations",
        "examination_behaviour": "May show occasional nervousness"
      },
      "cooperation": {
        "information_sharing": "May provide limited information",
        "participation": "May show hesitation",
        "instruction_response": "May require additional guidance",
        "communication_engagement": "May provide brief responses"
      }
    },
    "clinical_facts_locked": true,
    "content_origin": "synthetic_test_configuration",
    "is_real_patient_data": false,
    "validation_status": "pending_expert_review",
    "clinical_configuration_id": "CC002",
    "behavioural_state": {
      "baseline_personality": {
        "anxiety": "moderate",
        "cooperation": "low"
      },
      "initial_state": {
        "anxiety": "moderate",
        "engagement": null,
        "trust": null
      },
      "state_change_allowed": true,
      "baseline_personality_change_allowed": false,
      "clinical_facts_change_allowed": false,
      "interaction_history": []
    }
  },
  {
    "scenario_id": "SCN014",
    "condition_id": "CND002",
    "condition_key": "pterygium",
    "condition_name": "Pterygium",
    "severity_grade": {
      "grade_id": "PTG001",
      "grade": 1,
      "label": "Atrophic",
      "clinical_description": "Small growth limited to the limbus.",
      "clinical_signs": [
        "Small limbal growth"
      ],
      "symptoms": {
        "asymptomatic_possible": true,
        "possible_symptoms": null
      },
      "patient_observed_features": [
        "May notice the growth"
      ],
      "management_note": "May not require active treatment.",
      "source_paragraph": 24
    },
    "personality_profile_id": "VP005",
    "anxiety_level": "moderate",
    "cooperation_level": "moderate",
    "clinical_context": {
      "description": {
        "summary": "Pterygium is an ocular surface lesion originating in the limbal conjunctiva with progressive involvement of the cornea.",
        "anatomical_origin": "Limbal conjunctiva",
        "affected_structure": "Cornea",
        "appearance": "Wing-like growth",
        "common_location": "Nasal limbus",
        "less_common_location": "Temporal limbus",
        "source_id": "S002",
        "source_paragraph": 18
      },
      "possible_symptoms": {
        "asymptomatic_possible": true,
        "reported_symptoms": [
          "Eye dryness",
          "Eye irritation",
          "Blurred vision",
          "Significantly obscured vision"
        ],
        "patient_observed_features": [
          "Visible growth on the eye",
          "Visible blood vessels on the eye"
        ],
        "severity_relationship": "Symptoms are reported to become more common with advanced disease.",
        "reported_percentage": {
          "minimum": 10,
          "maximum": 12
        },
        "percentage_context": "Population percentage reported in the source; the exact measure requires clarification.",
        "source_id": "S002",
        "source_paragraphs": [
          23,
          24,
          25,
          26,
          29
        ],
        "validation_status": "pending_clinical_review"
      },
      "possible_clinical_signs": {
        "general_signs": [
          "Wing-like ocular surface growth",
          "Growth originating in the limbal conjunctiva",
          "Possible extension onto the cornea"
        ],
        "advanced_findings": [
          "Extension towards or across the pupillary axis",
          "Marked irregular astigmatism"
        ],
        "source_id": "S002",
        "source_paragraphs": [
          18,
          24,
          25,
          26
        ]
      },
      "assigned_symptoms": [],
      "assigned_clinical_signs": [
        "Small limbal growth"
      ],
      "assigned_patient_observations": [
        "Visible growth on the eye"
      ],
      "subtype_id": null,
      "assignment_status": "synthetic_pending_clinical_review"
    },
    "behavioural_context": {
      "anxiety": {
        "symptom_expression": "May describe symptoms with concern",
        "concern_expression": "May ask about possible consequences",
        "reassurance_response": "May request additional explanations",
        "examination_behaviour": "May show occasional nervousness"
      },
      "cooperation": {
        "information_sharing": "Generally shares relevant information",
        "participation": "Generally participates",
        "instruction_response": "May request occasional clarification",
        "communication_engagement": "Responds with variable engagement"
      }
    },
    "clinical_facts_locked": true,
    "content_origin": "synthetic_test_configuration",
    "is_real_patient_data": false,
    "validation_status": "pending_expert_review",
    "clinical_configuration_id": "CC002",
    "behavioural_state": {
      "baseline_personality": {
        "anxiety": "moderate",
        "cooperation": "moderate"
      },
      "initial_state": {
        "anxiety": "moderate",
        "engagement": null,
        "trust": null
      },
      "state_change_allowed": true,
      "baseline_personality_change_allowed": false,
      "clinical_facts_change_allowed": false,
      "interaction_history": []
    }
  },
  {
    "scenario_id": "SCN015",
    "condition_id": "CND002",
    "condition_key": "pterygium",
    "condition_name": "Pterygium",
    "severity_grade": {
      "grade_id": "PTG001",
      "grade": 1,
      "label": "Atrophic",
      "clinical_description": "Small growth limited to the limbus.",
      "clinical_signs": [
        "Small limbal growth"
      ],
      "symptoms": {
        "asymptomatic_possible": true,
        "possible_symptoms": null
      },
      "patient_observed_features": [
        "May notice the growth"
      ],
      "management_note": "May not require active treatment.",
      "source_paragraph": 24
    },
    "personality_profile_id": "VP006",
    "anxiety_level": "moderate",
    "cooperation_level": "high",
    "clinical_context": {
      "description": {
        "summary": "Pterygium is an ocular surface lesion originating in the limbal conjunctiva with progressive involvement of the cornea.",
        "anatomical_origin": "Limbal conjunctiva",
        "affected_structure": "Cornea",
        "appearance": "Wing-like growth",
        "common_location": "Nasal limbus",
        "less_common_location": "Temporal limbus",
        "source_id": "S002",
        "source_paragraph": 18
      },
      "possible_symptoms": {
        "asymptomatic_possible": true,
        "reported_symptoms": [
          "Eye dryness",
          "Eye irritation",
          "Blurred vision",
          "Significantly obscured vision"
        ],
        "patient_observed_features": [
          "Visible growth on the eye",
          "Visible blood vessels on the eye"
        ],
        "severity_relationship": "Symptoms are reported to become more common with advanced disease.",
        "reported_percentage": {
          "minimum": 10,
          "maximum": 12
        },
        "percentage_context": "Population percentage reported in the source; the exact measure requires clarification.",
        "source_id": "S002",
        "source_paragraphs": [
          23,
          24,
          25,
          26,
          29
        ],
        "validation_status": "pending_clinical_review"
      },
      "possible_clinical_signs": {
        "general_signs": [
          "Wing-like ocular surface growth",
          "Growth originating in the limbal conjunctiva",
          "Possible extension onto the cornea"
        ],
        "advanced_findings": [
          "Extension towards or across the pupillary axis",
          "Marked irregular astigmatism"
        ],
        "source_id": "S002",
        "source_paragraphs": [
          18,
          24,
          25,
          26
        ]
      },
      "assigned_symptoms": [],
      "assigned_clinical_signs": [
        "Small limbal growth"
      ],
      "assigned_patient_observations": [
        "Visible growth on the eye"
      ],
      "subtype_id": null,
      "assignment_status": "synthetic_pending_clinical_review"
    },
    "behavioural_context": {
      "anxiety": {
        "symptom_expression": "May describe symptoms with concern",
        "concern_expression": "May ask about possible consequences",
        "reassurance_response": "May request additional explanations",
        "examination_behaviour": "May show occasional nervousness"
      },
      "cooperation": {
        "information_sharing": "May provide detailed relevant information",
        "participation": "May actively participate",
        "instruction_response": "May engage readily with agreed instructions",
        "communication_engagement": "May actively communicate preferences"
      }
    },
    "clinical_facts_locked": true,
    "content_origin": "synthetic_test_configuration",
    "is_real_patient_data": false,
    "validation_status": "pending_expert_review",
    "clinical_configuration_id": "CC002",
    "behavioural_state": {
      "baseline_personality": {
        "anxiety": "moderate",
        "cooperation": "high"
      },
      "initial_state": {
        "anxiety": "moderate",
        "engagement": null,
        "trust": null
      },
      "state_change_allowed": true,
      "baseline_personality_change_allowed": false,
      "clinical_facts_change_allowed": false,
      "interaction_history": []
    }
  },
  {
    "scenario_id": "SCN016",
    "condition_id": "CND002",
    "condition_key": "pterygium",
    "condition_name": "Pterygium",
    "severity_grade": {
      "grade_id": "PTG001",
      "grade": 1,
      "label": "Atrophic",
      "clinical_description": "Small growth limited to the limbus.",
      "clinical_signs": [
        "Small limbal growth"
      ],
      "symptoms": {
        "asymptomatic_possible": true,
        "possible_symptoms": null
      },
      "patient_observed_features": [
        "May notice the growth"
      ],
      "management_note": "May not require active treatment.",
      "source_paragraph": 24
    },
    "personality_profile_id": "VP007",
    "anxiety_level": "high",
    "cooperation_level": "low",
    "clinical_context": {
      "description": {
        "summary": "Pterygium is an ocular surface lesion originating in the limbal conjunctiva with progressive involvement of the cornea.",
        "anatomical_origin": "Limbal conjunctiva",
        "affected_structure": "Cornea",
        "appearance": "Wing-like growth",
        "common_location": "Nasal limbus",
        "less_common_location": "Temporal limbus",
        "source_id": "S002",
        "source_paragraph": 18
      },
      "possible_symptoms": {
        "asymptomatic_possible": true,
        "reported_symptoms": [
          "Eye dryness",
          "Eye irritation",
          "Blurred vision",
          "Significantly obscured vision"
        ],
        "patient_observed_features": [
          "Visible growth on the eye",
          "Visible blood vessels on the eye"
        ],
        "severity_relationship": "Symptoms are reported to become more common with advanced disease.",
        "reported_percentage": {
          "minimum": 10,
          "maximum": 12
        },
        "percentage_context": "Population percentage reported in the source; the exact measure requires clarification.",
        "source_id": "S002",
        "source_paragraphs": [
          23,
          24,
          25,
          26,
          29
        ],
        "validation_status": "pending_clinical_review"
      },
      "possible_clinical_signs": {
        "general_signs": [
          "Wing-like ocular surface growth",
          "Growth originating in the limbal conjunctiva",
          "Possible extension onto the cornea"
        ],
        "advanced_findings": [
          "Extension towards or across the pupillary axis",
          "Marked irregular astigmatism"
        ],
        "source_id": "S002",
        "source_paragraphs": [
          18,
          24,
          25,
          26
        ]
      },
      "assigned_symptoms": [],
      "assigned_clinical_signs": [
        "Small limbal growth"
      ],
      "assigned_patient_observations": [
        "Visible growth on the eye"
      ],
      "subtype_id": null,
      "assignment_status": "synthetic_pending_clinical_review"
    },
    "behavioural_context": {
      "anxiety": {
        "symptom_expression": "May express symptoms with heightened concern",
        "concern_expression": "May fear serious consequences",
        "reassurance_response": "May require repeated explanations",
        "examination_behaviour": "May experience test-related anxiety"
      },
      "cooperation": {
        "information_sharing": "May provide limited information",
        "participation": "May show hesitation",
        "instruction_response": "May require additional guidance",
        "communication_engagement": "May provide brief responses"
      }
    },
    "clinical_facts_locked": true,
    "content_origin": "synthetic_test_configuration",
    "is_real_patient_data": false,
    "validation_status": "pending_expert_review",
    "clinical_configuration_id": "CC002",
    "behavioural_state": {
      "baseline_personality": {
        "anxiety": "high",
        "cooperation": "low"
      },
      "initial_state": {
        "anxiety": "high",
        "engagement": null,
        "trust": null
      },
      "state_change_allowed": true,
      "baseline_personality_change_allowed": false,
      "clinical_facts_change_allowed": false,
      "interaction_history": []
    }
  },
  {
    "scenario_id": "SCN017",
    "condition_id": "CND002",
    "condition_key": "pterygium",
    "condition_name": "Pterygium",
    "severity_grade": {
      "grade_id": "PTG001",
      "grade": 1,
      "label": "Atrophic",
      "clinical_description": "Small growth limited to the limbus.",
      "clinical_signs": [
        "Small limbal growth"
      ],
      "symptoms": {
        "asymptomatic_possible": true,
        "possible_symptoms": null
      },
      "patient_observed_features": [
        "May notice the growth"
      ],
      "management_note": "May not require active treatment.",
      "source_paragraph": 24
    },
    "personality_profile_id": "VP008",
    "anxiety_level": "high",
    "cooperation_level": "moderate",
    "clinical_context": {
      "description": {
        "summary": "Pterygium is an ocular surface lesion originating in the limbal conjunctiva with progressive involvement of the cornea.",
        "anatomical_origin": "Limbal conjunctiva",
        "affected_structure": "Cornea",
        "appearance": "Wing-like growth",
        "common_location": "Nasal limbus",
        "less_common_location": "Temporal limbus",
        "source_id": "S002",
        "source_paragraph": 18
      },
      "possible_symptoms": {
        "asymptomatic_possible": true,
        "reported_symptoms": [
          "Eye dryness",
          "Eye irritation",
          "Blurred vision",
          "Significantly obscured vision"
        ],
        "patient_observed_features": [
          "Visible growth on the eye",
          "Visible blood vessels on the eye"
        ],
        "severity_relationship": "Symptoms are reported to become more common with advanced disease.",
        "reported_percentage": {
          "minimum": 10,
          "maximum": 12
        },
        "percentage_context": "Population percentage reported in the source; the exact measure requires clarification.",
        "source_id": "S002",
        "source_paragraphs": [
          23,
          24,
          25,
          26,
          29
        ],
        "validation_status": "pending_clinical_review"
      },
      "possible_clinical_signs": {
        "general_signs": [
          "Wing-like ocular surface growth",
          "Growth originating in the limbal conjunctiva",
          "Possible extension onto the cornea"
        ],
        "advanced_findings": [
          "Extension towards or across the pupillary axis",
          "Marked irregular astigmatism"
        ],
        "source_id": "S002",
        "source_paragraphs": [
          18,
          24,
          25,
          26
        ]
      },
      "assigned_symptoms": [],
      "assigned_clinical_signs": [
        "Small limbal growth"
      ],
      "assigned_patient_observations": [
        "Visible growth on the eye"
      ],
      "subtype_id": null,
      "assignment_status": "synthetic_pending_clinical_review"
    },
    "behavioural_context": {
      "anxiety": {
        "symptom_expression": "May express symptoms with heightened concern",
        "concern_expression": "May fear serious consequences",
        "reassurance_response": "May require repeated explanations",
        "examination_behaviour": "May experience test-related anxiety"
      },
      "cooperation": {
        "information_sharing": "Generally shares relevant information",
        "participation": "Generally participates",
        "instruction_response": "May request occasional clarification",
        "communication_engagement": "Responds with variable engagement"
      }
    },
    "clinical_facts_locked": true,
    "content_origin": "synthetic_test_configuration",
    "is_real_patient_data": false,
    "validation_status": "pending_expert_review",
    "clinical_configuration_id": "CC002",
    "behavioural_state": {
      "baseline_personality": {
        "anxiety": "high",
        "cooperation": "moderate"
      },
      "initial_state": {
        "anxiety": "high",
        "engagement": null,
        "trust": null
      },
      "state_change_allowed": true,
      "baseline_personality_change_allowed": false,
      "clinical_facts_change_allowed": false,
      "interaction_history": []
    }
  },
  {
    "scenario_id": "SCN018",
    "condition_id": "CND002",
    "condition_key": "pterygium",
    "condition_name": "Pterygium",
    "severity_grade": {
      "grade_id": "PTG001",
      "grade": 1,
      "label": "Atrophic",
      "clinical_description": "Small growth limited to the limbus.",
      "clinical_signs": [
        "Small limbal growth"
      ],
      "symptoms": {
        "asymptomatic_possible": true,
        "possible_symptoms": null
      },
      "patient_observed_features": [
        "May notice the growth"
      ],
      "management_note": "May not require active treatment.",
      "source_paragraph": 24
    },
    "personality_profile_id": "VP009",
    "anxiety_level": "high",
    "cooperation_level": "high",
    "clinical_context": {
      "description": {
        "summary": "Pterygium is an ocular surface lesion originating in the limbal conjunctiva with progressive involvement of the cornea.",
        "anatomical_origin": "Limbal conjunctiva",
        "affected_structure": "Cornea",
        "appearance": "Wing-like growth",
        "common_location": "Nasal limbus",
        "less_common_location": "Temporal limbus",
        "source_id": "S002",
        "source_paragraph": 18
      },
      "possible_symptoms": {
        "asymptomatic_possible": true,
        "reported_symptoms": [
          "Eye dryness",
          "Eye irritation",
          "Blurred vision",
          "Significantly obscured vision"
        ],
        "patient_observed_features": [
          "Visible growth on the eye",
          "Visible blood vessels on the eye"
        ],
        "severity_relationship": "Symptoms are reported to become more common with advanced disease.",
        "reported_percentage": {
          "minimum": 10,
          "maximum": 12
        },
        "percentage_context": "Population percentage reported in the source; the exact measure requires clarification.",
        "source_id": "S002",
        "source_paragraphs": [
          23,
          24,
          25,
          26,
          29
        ],
        "validation_status": "pending_clinical_review"
      },
      "possible_clinical_signs": {
        "general_signs": [
          "Wing-like ocular surface growth",
          "Growth originating in the limbal conjunctiva",
          "Possible extension onto the cornea"
        ],
        "advanced_findings": [
          "Extension towards or across the pupillary axis",
          "Marked irregular astigmatism"
        ],
        "source_id": "S002",
        "source_paragraphs": [
          18,
          24,
          25,
          26
        ]
      },
      "assigned_symptoms": [],
      "assigned_clinical_signs": [
        "Small limbal growth"
      ],
      "assigned_patient_observations": [
        "Visible growth on the eye"
      ],
      "subtype_id": null,
      "assignment_status": "synthetic_pending_clinical_review"
    },
    "behavioural_context": {
      "anxiety": {
        "symptom_expression": "May express symptoms with heightened concern",
        "concern_expression": "May fear serious consequences",
        "reassurance_response": "May require repeated explanations",
        "examination_behaviour": "May experience test-related anxiety"
      },
      "cooperation": {
        "information_sharing": "May provide detailed relevant information",
        "participation": "May actively participate",
        "instruction_response": "May engage readily with agreed instructions",
        "communication_engagement": "May actively communicate preferences"
      }
    },
    "clinical_facts_locked": true,
    "content_origin": "synthetic_test_configuration",
    "is_real_patient_data": false,
    "validation_status": "pending_expert_review",
    "clinical_configuration_id": "CC002",
    "behavioural_state": {
      "baseline_personality": {
        "anxiety": "high",
        "cooperation": "high"
      },
      "initial_state": {
        "anxiety": "high",
        "engagement": null,
        "trust": null
      },
      "state_change_allowed": true,
      "baseline_personality_change_allowed": false,
      "clinical_facts_change_allowed": false,
      "interaction_history": []
    }
  },
  {
    "scenario_id": "SCN019",
    "condition_id": "CND002",
    "condition_key": "pterygium",
    "condition_name": "Pterygium",
    "severity_grade": {
      "grade_id": "PTG002",
      "grade": 2,
      "label": "Intermediate",
      "clinical_description": "Growth extends onto the cornea without reaching the pupillary margin.",
      "clinical_signs": [
        "Corneal extension",
        "Possible mild astigmatism"
      ],
      "symptoms": {
        "asymptomatic_possible": null,
        "possible_symptoms": [
          "Slightly blurred vision",
          "Eye irritation"
        ]
      },
      "patient_observed_features": null,
      "management_note": null,
      "source_paragraph": 25
    },
    "personality_profile_id": "VP001",
    "anxiety_level": "low",
    "cooperation_level": "low",
    "clinical_context": {
      "description": {
        "summary": "Pterygium is an ocular surface lesion originating in the limbal conjunctiva with progressive involvement of the cornea.",
        "anatomical_origin": "Limbal conjunctiva",
        "affected_structure": "Cornea",
        "appearance": "Wing-like growth",
        "common_location": "Nasal limbus",
        "less_common_location": "Temporal limbus",
        "source_id": "S002",
        "source_paragraph": 18
      },
      "possible_symptoms": {
        "asymptomatic_possible": true,
        "reported_symptoms": [
          "Eye dryness",
          "Eye irritation",
          "Blurred vision",
          "Significantly obscured vision"
        ],
        "patient_observed_features": [
          "Visible growth on the eye",
          "Visible blood vessels on the eye"
        ],
        "severity_relationship": "Symptoms are reported to become more common with advanced disease.",
        "reported_percentage": {
          "minimum": 10,
          "maximum": 12
        },
        "percentage_context": "Population percentage reported in the source; the exact measure requires clarification.",
        "source_id": "S002",
        "source_paragraphs": [
          23,
          24,
          25,
          26,
          29
        ],
        "validation_status": "pending_clinical_review"
      },
      "possible_clinical_signs": {
        "general_signs": [
          "Wing-like ocular surface growth",
          "Growth originating in the limbal conjunctiva",
          "Possible extension onto the cornea"
        ],
        "advanced_findings": [
          "Extension towards or across the pupillary axis",
          "Marked irregular astigmatism"
        ],
        "source_id": "S002",
        "source_paragraphs": [
          18,
          24,
          25,
          26
        ]
      },
      "assigned_symptoms": [
        "Slightly blurred vision"
      ],
      "assigned_clinical_signs": [
        "Corneal extension",
        "Mild astigmatism"
      ],
      "assigned_patient_observations": null,
      "subtype_id": null,
      "assignment_status": "synthetic_pending_clinical_review"
    },
    "behavioural_context": {
      "anxiety": {
        "symptom_expression": "Generally calm and factual",
        "concern_expression": "May express limited worry",
        "reassurance_response": "May accept clear explanations",
        "examination_behaviour": "May remain relaxed"
      },
      "cooperation": {
        "information_sharing": "May provide limited information",
        "participation": "May show hesitation",
        "instruction_response": "May require additional guidance",
        "communication_engagement": "May provide brief responses"
      }
    },
    "clinical_facts_locked": true,
    "content_origin": "synthetic_test_configuration",
    "is_real_patient_data": false,
    "validation_status": "pending_expert_review",
    "clinical_configuration_id": "CC003",
    "behavioural_state": {
      "baseline_personality": {
        "anxiety": "low",
        "cooperation": "low"
      },
      "initial_state": {
        "anxiety": "low",
        "engagement": null,
        "trust": null
      },
      "state_change_allowed": true,
      "baseline_personality_change_allowed": false,
      "clinical_facts_change_allowed": false,
      "interaction_history": []
    }
  },
  {
    "scenario_id": "SCN020",
    "condition_id": "CND002",
    "condition_key": "pterygium",
    "condition_name": "Pterygium",
    "severity_grade": {
      "grade_id": "PTG002",
      "grade": 2,
      "label": "Intermediate",
      "clinical_description": "Growth extends onto the cornea without reaching the pupillary margin.",
      "clinical_signs": [
        "Corneal extension",
        "Possible mild astigmatism"
      ],
      "symptoms": {
        "asymptomatic_possible": null,
        "possible_symptoms": [
          "Slightly blurred vision",
          "Eye irritation"
        ]
      },
      "patient_observed_features": null,
      "management_note": null,
      "source_paragraph": 25
    },
    "personality_profile_id": "VP002",
    "anxiety_level": "low",
    "cooperation_level": "moderate",
    "clinical_context": {
      "description": {
        "summary": "Pterygium is an ocular surface lesion originating in the limbal conjunctiva with progressive involvement of the cornea.",
        "anatomical_origin": "Limbal conjunctiva",
        "affected_structure": "Cornea",
        "appearance": "Wing-like growth",
        "common_location": "Nasal limbus",
        "less_common_location": "Temporal limbus",
        "source_id": "S002",
        "source_paragraph": 18
      },
      "possible_symptoms": {
        "asymptomatic_possible": true,
        "reported_symptoms": [
          "Eye dryness",
          "Eye irritation",
          "Blurred vision",
          "Significantly obscured vision"
        ],
        "patient_observed_features": [
          "Visible growth on the eye",
          "Visible blood vessels on the eye"
        ],
        "severity_relationship": "Symptoms are reported to become more common with advanced disease.",
        "reported_percentage": {
          "minimum": 10,
          "maximum": 12
        },
        "percentage_context": "Population percentage reported in the source; the exact measure requires clarification.",
        "source_id": "S002",
        "source_paragraphs": [
          23,
          24,
          25,
          26,
          29
        ],
        "validation_status": "pending_clinical_review"
      },
      "possible_clinical_signs": {
        "general_signs": [
          "Wing-like ocular surface growth",
          "Growth originating in the limbal conjunctiva",
          "Possible extension onto the cornea"
        ],
        "advanced_findings": [
          "Extension towards or across the pupillary axis",
          "Marked irregular astigmatism"
        ],
        "source_id": "S002",
        "source_paragraphs": [
          18,
          24,
          25,
          26
        ]
      },
      "assigned_symptoms": [
        "Slightly blurred vision"
      ],
      "assigned_clinical_signs": [
        "Corneal extension",
        "Mild astigmatism"
      ],
      "assigned_patient_observations": null,
      "subtype_id": null,
      "assignment_status": "synthetic_pending_clinical_review"
    },
    "behavioural_context": {
      "anxiety": {
        "symptom_expression": "Generally calm and factual",
        "concern_expression": "May express limited worry",
        "reassurance_response": "May accept clear explanations",
        "examination_behaviour": "May remain relaxed"
      },
      "cooperation": {
        "information_sharing": "Generally shares relevant information",
        "participation": "Generally participates",
        "instruction_response": "May request occasional clarification",
        "communication_engagement": "Responds with variable engagement"
      }
    },
    "clinical_facts_locked": true,
    "content_origin": "synthetic_test_configuration",
    "is_real_patient_data": false,
    "validation_status": "pending_expert_review",
    "clinical_configuration_id": "CC003",
    "behavioural_state": {
      "baseline_personality": {
        "anxiety": "low",
        "cooperation": "moderate"
      },
      "initial_state": {
        "anxiety": "low",
        "engagement": null,
        "trust": null
      },
      "state_change_allowed": true,
      "baseline_personality_change_allowed": false,
      "clinical_facts_change_allowed": false,
      "interaction_history": []
    }
  },
  {
    "scenario_id": "SCN021",
    "condition_id": "CND002",
    "condition_key": "pterygium",
    "condition_name": "Pterygium",
    "severity_grade": {
      "grade_id": "PTG002",
      "grade": 2,
      "label": "Intermediate",
      "clinical_description": "Growth extends onto the cornea without reaching the pupillary margin.",
      "clinical_signs": [
        "Corneal extension",
        "Possible mild astigmatism"
      ],
      "symptoms": {
        "asymptomatic_possible": null,
        "possible_symptoms": [
          "Slightly blurred vision",
          "Eye irritation"
        ]
      },
      "patient_observed_features": null,
      "management_note": null,
      "source_paragraph": 25
    },
    "personality_profile_id": "VP003",
    "anxiety_level": "low",
    "cooperation_level": "high",
    "clinical_context": {
      "description": {
        "summary": "Pterygium is an ocular surface lesion originating in the limbal conjunctiva with progressive involvement of the cornea.",
        "anatomical_origin": "Limbal conjunctiva",
        "affected_structure": "Cornea",
        "appearance": "Wing-like growth",
        "common_location": "Nasal limbus",
        "less_common_location": "Temporal limbus",
        "source_id": "S002",
        "source_paragraph": 18
      },
      "possible_symptoms": {
        "asymptomatic_possible": true,
        "reported_symptoms": [
          "Eye dryness",
          "Eye irritation",
          "Blurred vision",
          "Significantly obscured vision"
        ],
        "patient_observed_features": [
          "Visible growth on the eye",
          "Visible blood vessels on the eye"
        ],
        "severity_relationship": "Symptoms are reported to become more common with advanced disease.",
        "reported_percentage": {
          "minimum": 10,
          "maximum": 12
        },
        "percentage_context": "Population percentage reported in the source; the exact measure requires clarification.",
        "source_id": "S002",
        "source_paragraphs": [
          23,
          24,
          25,
          26,
          29
        ],
        "validation_status": "pending_clinical_review"
      },
      "possible_clinical_signs": {
        "general_signs": [
          "Wing-like ocular surface growth",
          "Growth originating in the limbal conjunctiva",
          "Possible extension onto the cornea"
        ],
        "advanced_findings": [
          "Extension towards or across the pupillary axis",
          "Marked irregular astigmatism"
        ],
        "source_id": "S002",
        "source_paragraphs": [
          18,
          24,
          25,
          26
        ]
      },
      "assigned_symptoms": [
        "Slightly blurred vision"
      ],
      "assigned_clinical_signs": [
        "Corneal extension",
        "Mild astigmatism"
      ],
      "assigned_patient_observations": null,
      "subtype_id": null,
      "assignment_status": "synthetic_pending_clinical_review"
    },
    "behavioural_context": {
      "anxiety": {
        "symptom_expression": "Generally calm and factual",
        "concern_expression": "May express limited worry",
        "reassurance_response": "May accept clear explanations",
        "examination_behaviour": "May remain relaxed"
      },
      "cooperation": {
        "information_sharing": "May provide detailed relevant information",
        "participation": "May actively participate",
        "instruction_response": "May engage readily with agreed instructions",
        "communication_engagement": "May actively communicate preferences"
      }
    },
    "clinical_facts_locked": true,
    "content_origin": "synthetic_test_configuration",
    "is_real_patient_data": false,
    "validation_status": "pending_expert_review",
    "clinical_configuration_id": "CC003",
    "behavioural_state": {
      "baseline_personality": {
        "anxiety": "low",
        "cooperation": "high"
      },
      "initial_state": {
        "anxiety": "low",
        "engagement": null,
        "trust": null
      },
      "state_change_allowed": true,
      "baseline_personality_change_allowed": false,
      "clinical_facts_change_allowed": false,
      "interaction_history": []
    }
  },
  {
    "scenario_id": "SCN022",
    "condition_id": "CND002",
    "condition_key": "pterygium",
    "condition_name": "Pterygium",
    "severity_grade": {
      "grade_id": "PTG002",
      "grade": 2,
      "label": "Intermediate",
      "clinical_description": "Growth extends onto the cornea without reaching the pupillary margin.",
      "clinical_signs": [
        "Corneal extension",
        "Possible mild astigmatism"
      ],
      "symptoms": {
        "asymptomatic_possible": null,
        "possible_symptoms": [
          "Slightly blurred vision",
          "Eye irritation"
        ]
      },
      "patient_observed_features": null,
      "management_note": null,
      "source_paragraph": 25
    },
    "personality_profile_id": "VP004",
    "anxiety_level": "moderate",
    "cooperation_level": "low",
    "clinical_context": {
      "description": {
        "summary": "Pterygium is an ocular surface lesion originating in the limbal conjunctiva with progressive involvement of the cornea.",
        "anatomical_origin": "Limbal conjunctiva",
        "affected_structure": "Cornea",
        "appearance": "Wing-like growth",
        "common_location": "Nasal limbus",
        "less_common_location": "Temporal limbus",
        "source_id": "S002",
        "source_paragraph": 18
      },
      "possible_symptoms": {
        "asymptomatic_possible": true,
        "reported_symptoms": [
          "Eye dryness",
          "Eye irritation",
          "Blurred vision",
          "Significantly obscured vision"
        ],
        "patient_observed_features": [
          "Visible growth on the eye",
          "Visible blood vessels on the eye"
        ],
        "severity_relationship": "Symptoms are reported to become more common with advanced disease.",
        "reported_percentage": {
          "minimum": 10,
          "maximum": 12
        },
        "percentage_context": "Population percentage reported in the source; the exact measure requires clarification.",
        "source_id": "S002",
        "source_paragraphs": [
          23,
          24,
          25,
          26,
          29
        ],
        "validation_status": "pending_clinical_review"
      },
      "possible_clinical_signs": {
        "general_signs": [
          "Wing-like ocular surface growth",
          "Growth originating in the limbal conjunctiva",
          "Possible extension onto the cornea"
        ],
        "advanced_findings": [
          "Extension towards or across the pupillary axis",
          "Marked irregular astigmatism"
        ],
        "source_id": "S002",
        "source_paragraphs": [
          18,
          24,
          25,
          26
        ]
      },
      "assigned_symptoms": [
        "Slightly blurred vision"
      ],
      "assigned_clinical_signs": [
        "Corneal extension",
        "Mild astigmatism"
      ],
      "assigned_patient_observations": null,
      "subtype_id": null,
      "assignment_status": "synthetic_pending_clinical_review"
    },
    "behavioural_context": {
      "anxiety": {
        "symptom_expression": "May describe symptoms with concern",
        "concern_expression": "May ask about possible consequences",
        "reassurance_response": "May request additional explanations",
        "examination_behaviour": "May show occasional nervousness"
      },
      "cooperation": {
        "information_sharing": "May provide limited information",
        "participation": "May show hesitation",
        "instruction_response": "May require additional guidance",
        "communication_engagement": "May provide brief responses"
      }
    },
    "clinical_facts_locked": true,
    "content_origin": "synthetic_test_configuration",
    "is_real_patient_data": false,
    "validation_status": "pending_expert_review",
    "clinical_configuration_id": "CC003",
    "behavioural_state": {
      "baseline_personality": {
        "anxiety": "moderate",
        "cooperation": "low"
      },
      "initial_state": {
        "anxiety": "moderate",
        "engagement": null,
        "trust": null
      },
      "state_change_allowed": true,
      "baseline_personality_change_allowed": false,
      "clinical_facts_change_allowed": false,
      "interaction_history": []
    }
  },
  {
    "scenario_id": "SCN023",
    "condition_id": "CND002",
    "condition_key": "pterygium",
    "condition_name": "Pterygium",
    "severity_grade": {
      "grade_id": "PTG002",
      "grade": 2,
      "label": "Intermediate",
      "clinical_description": "Growth extends onto the cornea without reaching the pupillary margin.",
      "clinical_signs": [
        "Corneal extension",
        "Possible mild astigmatism"
      ],
      "symptoms": {
        "asymptomatic_possible": null,
        "possible_symptoms": [
          "Slightly blurred vision",
          "Eye irritation"
        ]
      },
      "patient_observed_features": null,
      "management_note": null,
      "source_paragraph": 25
    },
    "personality_profile_id": "VP005",
    "anxiety_level": "moderate",
    "cooperation_level": "moderate",
    "clinical_context": {
      "description": {
        "summary": "Pterygium is an ocular surface lesion originating in the limbal conjunctiva with progressive involvement of the cornea.",
        "anatomical_origin": "Limbal conjunctiva",
        "affected_structure": "Cornea",
        "appearance": "Wing-like growth",
        "common_location": "Nasal limbus",
        "less_common_location": "Temporal limbus",
        "source_id": "S002",
        "source_paragraph": 18
      },
      "possible_symptoms": {
        "asymptomatic_possible": true,
        "reported_symptoms": [
          "Eye dryness",
          "Eye irritation",
          "Blurred vision",
          "Significantly obscured vision"
        ],
        "patient_observed_features": [
          "Visible growth on the eye",
          "Visible blood vessels on the eye"
        ],
        "severity_relationship": "Symptoms are reported to become more common with advanced disease.",
        "reported_percentage": {
          "minimum": 10,
          "maximum": 12
        },
        "percentage_context": "Population percentage reported in the source; the exact measure requires clarification.",
        "source_id": "S002",
        "source_paragraphs": [
          23,
          24,
          25,
          26,
          29
        ],
        "validation_status": "pending_clinical_review"
      },
      "possible_clinical_signs": {
        "general_signs": [
          "Wing-like ocular surface growth",
          "Growth originating in the limbal conjunctiva",
          "Possible extension onto the cornea"
        ],
        "advanced_findings": [
          "Extension towards or across the pupillary axis",
          "Marked irregular astigmatism"
        ],
        "source_id": "S002",
        "source_paragraphs": [
          18,
          24,
          25,
          26
        ]
      },
      "assigned_symptoms": [
        "Slightly blurred vision"
      ],
      "assigned_clinical_signs": [
        "Corneal extension",
        "Mild astigmatism"
      ],
      "assigned_patient_observations": null,
      "subtype_id": null,
      "assignment_status": "synthetic_pending_clinical_review"
    },
    "behavioural_context": {
      "anxiety": {
        "symptom_expression": "May describe symptoms with concern",
        "concern_expression": "May ask about possible consequences",
        "reassurance_response": "May request additional explanations",
        "examination_behaviour": "May show occasional nervousness"
      },
      "cooperation": {
        "information_sharing": "Generally shares relevant information",
        "participation": "Generally participates",
        "instruction_response": "May request occasional clarification",
        "communication_engagement": "Responds with variable engagement"
      }
    },
    "clinical_facts_locked": true,
    "content_origin": "synthetic_test_configuration",
    "is_real_patient_data": false,
    "validation_status": "pending_expert_review",
    "clinical_configuration_id": "CC003",
    "behavioural_state": {
      "baseline_personality": {
        "anxiety": "moderate",
        "cooperation": "moderate"
      },
      "initial_state": {
        "anxiety": "moderate",
        "engagement": null,
        "trust": null
      },
      "state_change_allowed": true,
      "baseline_personality_change_allowed": false,
      "clinical_facts_change_allowed": false,
      "interaction_history": []
    }
  },
  {
    "scenario_id": "SCN024",
    "condition_id": "CND002",
    "condition_key": "pterygium",
    "condition_name": "Pterygium",
    "severity_grade": {
      "grade_id": "PTG002",
      "grade": 2,
      "label": "Intermediate",
      "clinical_description": "Growth extends onto the cornea without reaching the pupillary margin.",
      "clinical_signs": [
        "Corneal extension",
        "Possible mild astigmatism"
      ],
      "symptoms": {
        "asymptomatic_possible": null,
        "possible_symptoms": [
          "Slightly blurred vision",
          "Eye irritation"
        ]
      },
      "patient_observed_features": null,
      "management_note": null,
      "source_paragraph": 25
    },
    "personality_profile_id": "VP006",
    "anxiety_level": "moderate",
    "cooperation_level": "high",
    "clinical_context": {
      "description": {
        "summary": "Pterygium is an ocular surface lesion originating in the limbal conjunctiva with progressive involvement of the cornea.",
        "anatomical_origin": "Limbal conjunctiva",
        "affected_structure": "Cornea",
        "appearance": "Wing-like growth",
        "common_location": "Nasal limbus",
        "less_common_location": "Temporal limbus",
        "source_id": "S002",
        "source_paragraph": 18
      },
      "possible_symptoms": {
        "asymptomatic_possible": true,
        "reported_symptoms": [
          "Eye dryness",
          "Eye irritation",
          "Blurred vision",
          "Significantly obscured vision"
        ],
        "patient_observed_features": [
          "Visible growth on the eye",
          "Visible blood vessels on the eye"
        ],
        "severity_relationship": "Symptoms are reported to become more common with advanced disease.",
        "reported_percentage": {
          "minimum": 10,
          "maximum": 12
        },
        "percentage_context": "Population percentage reported in the source; the exact measure requires clarification.",
        "source_id": "S002",
        "source_paragraphs": [
          23,
          24,
          25,
          26,
          29
        ],
        "validation_status": "pending_clinical_review"
      },
      "possible_clinical_signs": {
        "general_signs": [
          "Wing-like ocular surface growth",
          "Growth originating in the limbal conjunctiva",
          "Possible extension onto the cornea"
        ],
        "advanced_findings": [
          "Extension towards or across the pupillary axis",
          "Marked irregular astigmatism"
        ],
        "source_id": "S002",
        "source_paragraphs": [
          18,
          24,
          25,
          26
        ]
      },
      "assigned_symptoms": [
        "Slightly blurred vision"
      ],
      "assigned_clinical_signs": [
        "Corneal extension",
        "Mild astigmatism"
      ],
      "assigned_patient_observations": null,
      "subtype_id": null,
      "assignment_status": "synthetic_pending_clinical_review"
    },
    "behavioural_context": {
      "anxiety": {
        "symptom_expression": "May describe symptoms with concern",
        "concern_expression": "May ask about possible consequences",
        "reassurance_response": "May request additional explanations",
        "examination_behaviour": "May show occasional nervousness"
      },
      "cooperation": {
        "information_sharing": "May provide detailed relevant information",
        "participation": "May actively participate",
        "instruction_response": "May engage readily with agreed instructions",
        "communication_engagement": "May actively communicate preferences"
      }
    },
    "clinical_facts_locked": true,
    "content_origin": "synthetic_test_configuration",
    "is_real_patient_data": false,
    "validation_status": "pending_expert_review",
    "clinical_configuration_id": "CC003",
    "behavioural_state": {
      "baseline_personality": {
        "anxiety": "moderate",
        "cooperation": "high"
      },
      "initial_state": {
        "anxiety": "moderate",
        "engagement": null,
        "trust": null
      },
      "state_change_allowed": true,
      "baseline_personality_change_allowed": false,
      "clinical_facts_change_allowed": false,
      "interaction_history": []
    }
  },
  {
    "scenario_id": "SCN025",
    "condition_id": "CND002",
    "condition_key": "pterygium",
    "condition_name": "Pterygium",
    "severity_grade": {
      "grade_id": "PTG002",
      "grade": 2,
      "label": "Intermediate",
      "clinical_description": "Growth extends onto the cornea without reaching the pupillary margin.",
      "clinical_signs": [
        "Corneal extension",
        "Possible mild astigmatism"
      ],
      "symptoms": {
        "asymptomatic_possible": null,
        "possible_symptoms": [
          "Slightly blurred vision",
          "Eye irritation"
        ]
      },
      "patient_observed_features": null,
      "management_note": null,
      "source_paragraph": 25
    },
    "personality_profile_id": "VP007",
    "anxiety_level": "high",
    "cooperation_level": "low",
    "clinical_context": {
      "description": {
        "summary": "Pterygium is an ocular surface lesion originating in the limbal conjunctiva with progressive involvement of the cornea.",
        "anatomical_origin": "Limbal conjunctiva",
        "affected_structure": "Cornea",
        "appearance": "Wing-like growth",
        "common_location": "Nasal limbus",
        "less_common_location": "Temporal limbus",
        "source_id": "S002",
        "source_paragraph": 18
      },
      "possible_symptoms": {
        "asymptomatic_possible": true,
        "reported_symptoms": [
          "Eye dryness",
          "Eye irritation",
          "Blurred vision",
          "Significantly obscured vision"
        ],
        "patient_observed_features": [
          "Visible growth on the eye",
          "Visible blood vessels on the eye"
        ],
        "severity_relationship": "Symptoms are reported to become more common with advanced disease.",
        "reported_percentage": {
          "minimum": 10,
          "maximum": 12
        },
        "percentage_context": "Population percentage reported in the source; the exact measure requires clarification.",
        "source_id": "S002",
        "source_paragraphs": [
          23,
          24,
          25,
          26,
          29
        ],
        "validation_status": "pending_clinical_review"
      },
      "possible_clinical_signs": {
        "general_signs": [
          "Wing-like ocular surface growth",
          "Growth originating in the limbal conjunctiva",
          "Possible extension onto the cornea"
        ],
        "advanced_findings": [
          "Extension towards or across the pupillary axis",
          "Marked irregular astigmatism"
        ],
        "source_id": "S002",
        "source_paragraphs": [
          18,
          24,
          25,
          26
        ]
      },
      "assigned_symptoms": [
        "Slightly blurred vision"
      ],
      "assigned_clinical_signs": [
        "Corneal extension",
        "Mild astigmatism"
      ],
      "assigned_patient_observations": null,
      "subtype_id": null,
      "assignment_status": "synthetic_pending_clinical_review"
    },
    "behavioural_context": {
      "anxiety": {
        "symptom_expression": "May express symptoms with heightened concern",
        "concern_expression": "May fear serious consequences",
        "reassurance_response": "May require repeated explanations",
        "examination_behaviour": "May experience test-related anxiety"
      },
      "cooperation": {
        "information_sharing": "May provide limited information",
        "participation": "May show hesitation",
        "instruction_response": "May require additional guidance",
        "communication_engagement": "May provide brief responses"
      }
    },
    "clinical_facts_locked": true,
    "content_origin": "synthetic_test_configuration",
    "is_real_patient_data": false,
    "validation_status": "pending_expert_review",
    "clinical_configuration_id": "CC003",
    "behavioural_state": {
      "baseline_personality": {
        "anxiety": "high",
        "cooperation": "low"
      },
      "initial_state": {
        "anxiety": "high",
        "engagement": null,
        "trust": null
      },
      "state_change_allowed": true,
      "baseline_personality_change_allowed": false,
      "clinical_facts_change_allowed": false,
      "interaction_history": []
    }
  },
  {
    "scenario_id": "SCN026",
    "condition_id": "CND002",
    "condition_key": "pterygium",
    "condition_name": "Pterygium",
    "severity_grade": {
      "grade_id": "PTG002",
      "grade": 2,
      "label": "Intermediate",
      "clinical_description": "Growth extends onto the cornea without reaching the pupillary margin.",
      "clinical_signs": [
        "Corneal extension",
        "Possible mild astigmatism"
      ],
      "symptoms": {
        "asymptomatic_possible": null,
        "possible_symptoms": [
          "Slightly blurred vision",
          "Eye irritation"
        ]
      },
      "patient_observed_features": null,
      "management_note": null,
      "source_paragraph": 25
    },
    "personality_profile_id": "VP008",
    "anxiety_level": "high",
    "cooperation_level": "moderate",
    "clinical_context": {
      "description": {
        "summary": "Pterygium is an ocular surface lesion originating in the limbal conjunctiva with progressive involvement of the cornea.",
        "anatomical_origin": "Limbal conjunctiva",
        "affected_structure": "Cornea",
        "appearance": "Wing-like growth",
        "common_location": "Nasal limbus",
        "less_common_location": "Temporal limbus",
        "source_id": "S002",
        "source_paragraph": 18
      },
      "possible_symptoms": {
        "asymptomatic_possible": true,
        "reported_symptoms": [
          "Eye dryness",
          "Eye irritation",
          "Blurred vision",
          "Significantly obscured vision"
        ],
        "patient_observed_features": [
          "Visible growth on the eye",
          "Visible blood vessels on the eye"
        ],
        "severity_relationship": "Symptoms are reported to become more common with advanced disease.",
        "reported_percentage": {
          "minimum": 10,
          "maximum": 12
        },
        "percentage_context": "Population percentage reported in the source; the exact measure requires clarification.",
        "source_id": "S002",
        "source_paragraphs": [
          23,
          24,
          25,
          26,
          29
        ],
        "validation_status": "pending_clinical_review"
      },
      "possible_clinical_signs": {
        "general_signs": [
          "Wing-like ocular surface growth",
          "Growth originating in the limbal conjunctiva",
          "Possible extension onto the cornea"
        ],
        "advanced_findings": [
          "Extension towards or across the pupillary axis",
          "Marked irregular astigmatism"
        ],
        "source_id": "S002",
        "source_paragraphs": [
          18,
          24,
          25,
          26
        ]
      },
      "assigned_symptoms": [
        "Slightly blurred vision"
      ],
      "assigned_clinical_signs": [
        "Corneal extension",
        "Mild astigmatism"
      ],
      "assigned_patient_observations": null,
      "subtype_id": null,
      "assignment_status": "synthetic_pending_clinical_review"
    },
    "behavioural_context": {
      "anxiety": {
        "symptom_expression": "May express symptoms with heightened concern",
        "concern_expression": "May fear serious consequences",
        "reassurance_response": "May require repeated explanations",
        "examination_behaviour": "May experience test-related anxiety"
      },
      "cooperation": {
        "information_sharing": "Generally shares relevant information",
        "participation": "Generally participates",
        "instruction_response": "May request occasional clarification",
        "communication_engagement": "Responds with variable engagement"
      }
    },
    "clinical_facts_locked": true,
    "content_origin": "synthetic_test_configuration",
    "is_real_patient_data": false,
    "validation_status": "pending_expert_review",
    "clinical_configuration_id": "CC003",
    "behavioural_state": {
      "baseline_personality": {
        "anxiety": "high",
        "cooperation": "moderate"
      },
      "initial_state": {
        "anxiety": "high",
        "engagement": null,
        "trust": null
      },
      "state_change_allowed": true,
      "baseline_personality_change_allowed": false,
      "clinical_facts_change_allowed": false,
      "interaction_history": []
    }
  },
  {
    "scenario_id": "SCN027",
    "condition_id": "CND002",
    "condition_key": "pterygium",
    "condition_name": "Pterygium",
    "severity_grade": {
      "grade_id": "PTG002",
      "grade": 2,
      "label": "Intermediate",
      "clinical_description": "Growth extends onto the cornea without reaching the pupillary margin.",
      "clinical_signs": [
        "Corneal extension",
        "Possible mild astigmatism"
      ],
      "symptoms": {
        "asymptomatic_possible": null,
        "possible_symptoms": [
          "Slightly blurred vision",
          "Eye irritation"
        ]
      },
      "patient_observed_features": null,
      "management_note": null,
      "source_paragraph": 25
    },
    "personality_profile_id": "VP009",
    "anxiety_level": "high",
    "cooperation_level": "high",
    "clinical_context": {
      "description": {
        "summary": "Pterygium is an ocular surface lesion originating in the limbal conjunctiva with progressive involvement of the cornea.",
        "anatomical_origin": "Limbal conjunctiva",
        "affected_structure": "Cornea",
        "appearance": "Wing-like growth",
        "common_location": "Nasal limbus",
        "less_common_location": "Temporal limbus",
        "source_id": "S002",
        "source_paragraph": 18
      },
      "possible_symptoms": {
        "asymptomatic_possible": true,
        "reported_symptoms": [
          "Eye dryness",
          "Eye irritation",
          "Blurred vision",
          "Significantly obscured vision"
        ],
        "patient_observed_features": [
          "Visible growth on the eye",
          "Visible blood vessels on the eye"
        ],
        "severity_relationship": "Symptoms are reported to become more common with advanced disease.",
        "reported_percentage": {
          "minimum": 10,
          "maximum": 12
        },
        "percentage_context": "Population percentage reported in the source; the exact measure requires clarification.",
        "source_id": "S002",
        "source_paragraphs": [
          23,
          24,
          25,
          26,
          29
        ],
        "validation_status": "pending_clinical_review"
      },
      "possible_clinical_signs": {
        "general_signs": [
          "Wing-like ocular surface growth",
          "Growth originating in the limbal conjunctiva",
          "Possible extension onto the cornea"
        ],
        "advanced_findings": [
          "Extension towards or across the pupillary axis",
          "Marked irregular astigmatism"
        ],
        "source_id": "S002",
        "source_paragraphs": [
          18,
          24,
          25,
          26
        ]
      },
      "assigned_symptoms": [
        "Slightly blurred vision"
      ],
      "assigned_clinical_signs": [
        "Corneal extension",
        "Mild astigmatism"
      ],
      "assigned_patient_observations": null,
      "subtype_id": null,
      "assignment_status": "synthetic_pending_clinical_review"
    },
    "behavioural_context": {
      "anxiety": {
        "symptom_expression": "May express symptoms with heightened concern",
        "concern_expression": "May fear serious consequences",
        "reassurance_response": "May require repeated explanations",
        "examination_behaviour": "May experience test-related anxiety"
      },
      "cooperation": {
        "information_sharing": "May provide detailed relevant information",
        "participation": "May actively participate",
        "instruction_response": "May engage readily with agreed instructions",
        "communication_engagement": "May actively communicate preferences"
      }
    },
    "clinical_facts_locked": true,
    "content_origin": "synthetic_test_configuration",
    "is_real_patient_data": false,
    "validation_status": "pending_expert_review",
    "clinical_configuration_id": "CC003",
    "behavioural_state": {
      "baseline_personality": {
        "anxiety": "high",
        "cooperation": "high"
      },
      "initial_state": {
        "anxiety": "high",
        "engagement": null,
        "trust": null
      },
      "state_change_allowed": true,
      "baseline_personality_change_allowed": false,
      "clinical_facts_change_allowed": false,
      "interaction_history": []
    }
  },
  {
    "scenario_id": "SCN028",
    "condition_id": "CND002",
    "condition_key": "pterygium",
    "condition_name": "Pterygium",
    "severity_grade": {
      "grade_id": "PTG003",
      "grade": 3,
      "label": "Fleshy/Advanced",
      "clinical_description": "Growth covers a significant portion of the cornea and may reach or cross the pupillary axis.",
      "clinical_signs": [
        "Extensive corneal involvement",
        "Possible pupillary axis involvement",
        "Marked irregular astigmatism"
      ],
      "symptoms": {
        "asymptomatic_possible": null,
        "possible_symptoms": [
          "Significantly obscured vision"
        ]
      },
      "patient_observed_features": null,
      "management_note": null,
      "source_paragraph": 26
    },
    "personality_profile_id": "VP001",
    "anxiety_level": "low",
    "cooperation_level": "low",
    "clinical_context": {
      "description": {
        "summary": "Pterygium is an ocular surface lesion originating in the limbal conjunctiva with progressive involvement of the cornea.",
        "anatomical_origin": "Limbal conjunctiva",
        "affected_structure": "Cornea",
        "appearance": "Wing-like growth",
        "common_location": "Nasal limbus",
        "less_common_location": "Temporal limbus",
        "source_id": "S002",
        "source_paragraph": 18
      },
      "possible_symptoms": {
        "asymptomatic_possible": true,
        "reported_symptoms": [
          "Eye dryness",
          "Eye irritation",
          "Blurred vision",
          "Significantly obscured vision"
        ],
        "patient_observed_features": [
          "Visible growth on the eye",
          "Visible blood vessels on the eye"
        ],
        "severity_relationship": "Symptoms are reported to become more common with advanced disease.",
        "reported_percentage": {
          "minimum": 10,
          "maximum": 12
        },
        "percentage_context": "Population percentage reported in the source; the exact measure requires clarification.",
        "source_id": "S002",
        "source_paragraphs": [
          23,
          24,
          25,
          26,
          29
        ],
        "validation_status": "pending_clinical_review"
      },
      "possible_clinical_signs": {
        "general_signs": [
          "Wing-like ocular surface growth",
          "Growth originating in the limbal conjunctiva",
          "Possible extension onto the cornea"
        ],
        "advanced_findings": [
          "Extension towards or across the pupillary axis",
          "Marked irregular astigmatism"
        ],
        "source_id": "S002",
        "source_paragraphs": [
          18,
          24,
          25,
          26
        ]
      },
      "assigned_symptoms": [
        "Significantly obscured vision"
      ],
      "assigned_clinical_signs": [
        "Extensive corneal involvement",
        "Marked irregular astigmatism"
      ],
      "assigned_patient_observations": null,
      "subtype_id": null,
      "assignment_status": "synthetic_pending_clinical_review"
    },
    "behavioural_context": {
      "anxiety": {
        "symptom_expression": "Generally calm and factual",
        "concern_expression": "May express limited worry",
        "reassurance_response": "May accept clear explanations",
        "examination_behaviour": "May remain relaxed"
      },
      "cooperation": {
        "information_sharing": "May provide limited information",
        "participation": "May show hesitation",
        "instruction_response": "May require additional guidance",
        "communication_engagement": "May provide brief responses"
      }
    },
    "clinical_facts_locked": true,
    "content_origin": "synthetic_test_configuration",
    "is_real_patient_data": false,
    "validation_status": "pending_expert_review",
    "clinical_configuration_id": "CC004",
    "behavioural_state": {
      "baseline_personality": {
        "anxiety": "low",
        "cooperation": "low"
      },
      "initial_state": {
        "anxiety": "low",
        "engagement": null,
        "trust": null
      },
      "state_change_allowed": true,
      "baseline_personality_change_allowed": false,
      "clinical_facts_change_allowed": false,
      "interaction_history": []
    }
  },
  {
    "scenario_id": "SCN029",
    "condition_id": "CND002",
    "condition_key": "pterygium",
    "condition_name": "Pterygium",
    "severity_grade": {
      "grade_id": "PTG003",
      "grade": 3,
      "label": "Fleshy/Advanced",
      "clinical_description": "Growth covers a significant portion of the cornea and may reach or cross the pupillary axis.",
      "clinical_signs": [
        "Extensive corneal involvement",
        "Possible pupillary axis involvement",
        "Marked irregular astigmatism"
      ],
      "symptoms": {
        "asymptomatic_possible": null,
        "possible_symptoms": [
          "Significantly obscured vision"
        ]
      },
      "patient_observed_features": null,
      "management_note": null,
      "source_paragraph": 26
    },
    "personality_profile_id": "VP002",
    "anxiety_level": "low",
    "cooperation_level": "moderate",
    "clinical_context": {
      "description": {
        "summary": "Pterygium is an ocular surface lesion originating in the limbal conjunctiva with progressive involvement of the cornea.",
        "anatomical_origin": "Limbal conjunctiva",
        "affected_structure": "Cornea",
        "appearance": "Wing-like growth",
        "common_location": "Nasal limbus",
        "less_common_location": "Temporal limbus",
        "source_id": "S002",
        "source_paragraph": 18
      },
      "possible_symptoms": {
        "asymptomatic_possible": true,
        "reported_symptoms": [
          "Eye dryness",
          "Eye irritation",
          "Blurred vision",
          "Significantly obscured vision"
        ],
        "patient_observed_features": [
          "Visible growth on the eye",
          "Visible blood vessels on the eye"
        ],
        "severity_relationship": "Symptoms are reported to become more common with advanced disease.",
        "reported_percentage": {
          "minimum": 10,
          "maximum": 12
        },
        "percentage_context": "Population percentage reported in the source; the exact measure requires clarification.",
        "source_id": "S002",
        "source_paragraphs": [
          23,
          24,
          25,
          26,
          29
        ],
        "validation_status": "pending_clinical_review"
      },
      "possible_clinical_signs": {
        "general_signs": [
          "Wing-like ocular surface growth",
          "Growth originating in the limbal conjunctiva",
          "Possible extension onto the cornea"
        ],
        "advanced_findings": [
          "Extension towards or across the pupillary axis",
          "Marked irregular astigmatism"
        ],
        "source_id": "S002",
        "source_paragraphs": [
          18,
          24,
          25,
          26
        ]
      },
      "assigned_symptoms": [
        "Significantly obscured vision"
      ],
      "assigned_clinical_signs": [
        "Extensive corneal involvement",
        "Marked irregular astigmatism"
      ],
      "assigned_patient_observations": null,
      "subtype_id": null,
      "assignment_status": "synthetic_pending_clinical_review"
    },
    "behavioural_context": {
      "anxiety": {
        "symptom_expression": "Generally calm and factual",
        "concern_expression": "May express limited worry",
        "reassurance_response": "May accept clear explanations",
        "examination_behaviour": "May remain relaxed"
      },
      "cooperation": {
        "information_sharing": "Generally shares relevant information",
        "participation": "Generally participates",
        "instruction_response": "May request occasional clarification",
        "communication_engagement": "Responds with variable engagement"
      }
    },
    "clinical_facts_locked": true,
    "content_origin": "synthetic_test_configuration",
    "is_real_patient_data": false,
    "validation_status": "pending_expert_review",
    "clinical_configuration_id": "CC004",
    "behavioural_state": {
      "baseline_personality": {
        "anxiety": "low",
        "cooperation": "moderate"
      },
      "initial_state": {
        "anxiety": "low",
        "engagement": null,
        "trust": null
      },
      "state_change_allowed": true,
      "baseline_personality_change_allowed": false,
      "clinical_facts_change_allowed": false,
      "interaction_history": []
    }
  },
  {
    "scenario_id": "SCN030",
    "condition_id": "CND002",
    "condition_key": "pterygium",
    "condition_name": "Pterygium",
    "severity_grade": {
      "grade_id": "PTG003",
      "grade": 3,
      "label": "Fleshy/Advanced",
      "clinical_description": "Growth covers a significant portion of the cornea and may reach or cross the pupillary axis.",
      "clinical_signs": [
        "Extensive corneal involvement",
        "Possible pupillary axis involvement",
        "Marked irregular astigmatism"
      ],
      "symptoms": {
        "asymptomatic_possible": null,
        "possible_symptoms": [
          "Significantly obscured vision"
        ]
      },
      "patient_observed_features": null,
      "management_note": null,
      "source_paragraph": 26
    },
    "personality_profile_id": "VP003",
    "anxiety_level": "low",
    "cooperation_level": "high",
    "clinical_context": {
      "description": {
        "summary": "Pterygium is an ocular surface lesion originating in the limbal conjunctiva with progressive involvement of the cornea.",
        "anatomical_origin": "Limbal conjunctiva",
        "affected_structure": "Cornea",
        "appearance": "Wing-like growth",
        "common_location": "Nasal limbus",
        "less_common_location": "Temporal limbus",
        "source_id": "S002",
        "source_paragraph": 18
      },
      "possible_symptoms": {
        "asymptomatic_possible": true,
        "reported_symptoms": [
          "Eye dryness",
          "Eye irritation",
          "Blurred vision",
          "Significantly obscured vision"
        ],
        "patient_observed_features": [
          "Visible growth on the eye",
          "Visible blood vessels on the eye"
        ],
        "severity_relationship": "Symptoms are reported to become more common with advanced disease.",
        "reported_percentage": {
          "minimum": 10,
          "maximum": 12
        },
        "percentage_context": "Population percentage reported in the source; the exact measure requires clarification.",
        "source_id": "S002",
        "source_paragraphs": [
          23,
          24,
          25,
          26,
          29
        ],
        "validation_status": "pending_clinical_review"
      },
      "possible_clinical_signs": {
        "general_signs": [
          "Wing-like ocular surface growth",
          "Growth originating in the limbal conjunctiva",
          "Possible extension onto the cornea"
        ],
        "advanced_findings": [
          "Extension towards or across the pupillary axis",
          "Marked irregular astigmatism"
        ],
        "source_id": "S002",
        "source_paragraphs": [
          18,
          24,
          25,
          26
        ]
      },
      "assigned_symptoms": [
        "Significantly obscured vision"
      ],
      "assigned_clinical_signs": [
        "Extensive corneal involvement",
        "Marked irregular astigmatism"
      ],
      "assigned_patient_observations": null,
      "subtype_id": null,
      "assignment_status": "synthetic_pending_clinical_review"
    },
    "behavioural_context": {
      "anxiety": {
        "symptom_expression": "Generally calm and factual",
        "concern_expression": "May express limited worry",
        "reassurance_response": "May accept clear explanations",
        "examination_behaviour": "May remain relaxed"
      },
      "cooperation": {
        "information_sharing": "May provide detailed relevant information",
        "participation": "May actively participate",
        "instruction_response": "May engage readily with agreed instructions",
        "communication_engagement": "May actively communicate preferences"
      }
    },
    "clinical_facts_locked": true,
    "content_origin": "synthetic_test_configuration",
    "is_real_patient_data": false,
    "validation_status": "pending_expert_review",
    "clinical_configuration_id": "CC004",
    "behavioural_state": {
      "baseline_personality": {
        "anxiety": "low",
        "cooperation": "high"
      },
      "initial_state": {
        "anxiety": "low",
        "engagement": null,
        "trust": null
      },
      "state_change_allowed": true,
      "baseline_personality_change_allowed": false,
      "clinical_facts_change_allowed": false,
      "interaction_history": []
    }
  },
  {
    "scenario_id": "SCN031",
    "condition_id": "CND002",
    "condition_key": "pterygium",
    "condition_name": "Pterygium",
    "severity_grade": {
      "grade_id": "PTG003",
      "grade": 3,
      "label": "Fleshy/Advanced",
      "clinical_description": "Growth covers a significant portion of the cornea and may reach or cross the pupillary axis.",
      "clinical_signs": [
        "Extensive corneal involvement",
        "Possible pupillary axis involvement",
        "Marked irregular astigmatism"
      ],
      "symptoms": {
        "asymptomatic_possible": null,
        "possible_symptoms": [
          "Significantly obscured vision"
        ]
      },
      "patient_observed_features": null,
      "management_note": null,
      "source_paragraph": 26
    },
    "personality_profile_id": "VP004",
    "anxiety_level": "moderate",
    "cooperation_level": "low",
    "clinical_context": {
      "description": {
        "summary": "Pterygium is an ocular surface lesion originating in the limbal conjunctiva with progressive involvement of the cornea.",
        "anatomical_origin": "Limbal conjunctiva",
        "affected_structure": "Cornea",
        "appearance": "Wing-like growth",
        "common_location": "Nasal limbus",
        "less_common_location": "Temporal limbus",
        "source_id": "S002",
        "source_paragraph": 18
      },
      "possible_symptoms": {
        "asymptomatic_possible": true,
        "reported_symptoms": [
          "Eye dryness",
          "Eye irritation",
          "Blurred vision",
          "Significantly obscured vision"
        ],
        "patient_observed_features": [
          "Visible growth on the eye",
          "Visible blood vessels on the eye"
        ],
        "severity_relationship": "Symptoms are reported to become more common with advanced disease.",
        "reported_percentage": {
          "minimum": 10,
          "maximum": 12
        },
        "percentage_context": "Population percentage reported in the source; the exact measure requires clarification.",
        "source_id": "S002",
        "source_paragraphs": [
          23,
          24,
          25,
          26,
          29
        ],
        "validation_status": "pending_clinical_review"
      },
      "possible_clinical_signs": {
        "general_signs": [
          "Wing-like ocular surface growth",
          "Growth originating in the limbal conjunctiva",
          "Possible extension onto the cornea"
        ],
        "advanced_findings": [
          "Extension towards or across the pupillary axis",
          "Marked irregular astigmatism"
        ],
        "source_id": "S002",
        "source_paragraphs": [
          18,
          24,
          25,
          26
        ]
      },
      "assigned_symptoms": [
        "Significantly obscured vision"
      ],
      "assigned_clinical_signs": [
        "Extensive corneal involvement",
        "Marked irregular astigmatism"
      ],
      "assigned_patient_observations": null,
      "subtype_id": null,
      "assignment_status": "synthetic_pending_clinical_review"
    },
    "behavioural_context": {
      "anxiety": {
        "symptom_expression": "May describe symptoms with concern",
        "concern_expression": "May ask about possible consequences",
        "reassurance_response": "May request additional explanations",
        "examination_behaviour": "May show occasional nervousness"
      },
      "cooperation": {
        "information_sharing": "May provide limited information",
        "participation": "May show hesitation",
        "instruction_response": "May require additional guidance",
        "communication_engagement": "May provide brief responses"
      }
    },
    "clinical_facts_locked": true,
    "content_origin": "synthetic_test_configuration",
    "is_real_patient_data": false,
    "validation_status": "pending_expert_review",
    "clinical_configuration_id": "CC004",
    "behavioural_state": {
      "baseline_personality": {
        "anxiety": "moderate",
        "cooperation": "low"
      },
      "initial_state": {
        "anxiety": "moderate",
        "engagement": null,
        "trust": null
      },
      "state_change_allowed": true,
      "baseline_personality_change_allowed": false,
      "clinical_facts_change_allowed": false,
      "interaction_history": []
    }
  },
  {
    "scenario_id": "SCN032",
    "condition_id": "CND002",
    "condition_key": "pterygium",
    "condition_name": "Pterygium",
    "severity_grade": {
      "grade_id": "PTG003",
      "grade": 3,
      "label": "Fleshy/Advanced",
      "clinical_description": "Growth covers a significant portion of the cornea and may reach or cross the pupillary axis.",
      "clinical_signs": [
        "Extensive corneal involvement",
        "Possible pupillary axis involvement",
        "Marked irregular astigmatism"
      ],
      "symptoms": {
        "asymptomatic_possible": null,
        "possible_symptoms": [
          "Significantly obscured vision"
        ]
      },
      "patient_observed_features": null,
      "management_note": null,
      "source_paragraph": 26
    },
    "personality_profile_id": "VP005",
    "anxiety_level": "moderate",
    "cooperation_level": "moderate",
    "clinical_context": {
      "description": {
        "summary": "Pterygium is an ocular surface lesion originating in the limbal conjunctiva with progressive involvement of the cornea.",
        "anatomical_origin": "Limbal conjunctiva",
        "affected_structure": "Cornea",
        "appearance": "Wing-like growth",
        "common_location": "Nasal limbus",
        "less_common_location": "Temporal limbus",
        "source_id": "S002",
        "source_paragraph": 18
      },
      "possible_symptoms": {
        "asymptomatic_possible": true,
        "reported_symptoms": [
          "Eye dryness",
          "Eye irritation",
          "Blurred vision",
          "Significantly obscured vision"
        ],
        "patient_observed_features": [
          "Visible growth on the eye",
          "Visible blood vessels on the eye"
        ],
        "severity_relationship": "Symptoms are reported to become more common with advanced disease.",
        "reported_percentage": {
          "minimum": 10,
          "maximum": 12
        },
        "percentage_context": "Population percentage reported in the source; the exact measure requires clarification.",
        "source_id": "S002",
        "source_paragraphs": [
          23,
          24,
          25,
          26,
          29
        ],
        "validation_status": "pending_clinical_review"
      },
      "possible_clinical_signs": {
        "general_signs": [
          "Wing-like ocular surface growth",
          "Growth originating in the limbal conjunctiva",
          "Possible extension onto the cornea"
        ],
        "advanced_findings": [
          "Extension towards or across the pupillary axis",
          "Marked irregular astigmatism"
        ],
        "source_id": "S002",
        "source_paragraphs": [
          18,
          24,
          25,
          26
        ]
      },
      "assigned_symptoms": [
        "Significantly obscured vision"
      ],
      "assigned_clinical_signs": [
        "Extensive corneal involvement",
        "Marked irregular astigmatism"
      ],
      "assigned_patient_observations": null,
      "subtype_id": null,
      "assignment_status": "synthetic_pending_clinical_review"
    },
    "behavioural_context": {
      "anxiety": {
        "symptom_expression": "May describe symptoms with concern",
        "concern_expression": "May ask about possible consequences",
        "reassurance_response": "May request additional explanations",
        "examination_behaviour": "May show occasional nervousness"
      },
      "cooperation": {
        "information_sharing": "Generally shares relevant information",
        "participation": "Generally participates",
        "instruction_response": "May request occasional clarification",
        "communication_engagement": "Responds with variable engagement"
      }
    },
    "clinical_facts_locked": true,
    "content_origin": "synthetic_test_configuration",
    "is_real_patient_data": false,
    "validation_status": "pending_expert_review",
    "clinical_configuration_id": "CC004",
    "behavioural_state": {
      "baseline_personality": {
        "anxiety": "moderate",
        "cooperation": "moderate"
      },
      "initial_state": {
        "anxiety": "moderate",
        "engagement": null,
        "trust": null
      },
      "state_change_allowed": true,
      "baseline_personality_change_allowed": false,
      "clinical_facts_change_allowed": false,
      "interaction_history": []
    }
  },
  {
    "scenario_id": "SCN033",
    "condition_id": "CND002",
    "condition_key": "pterygium",
    "condition_name": "Pterygium",
    "severity_grade": {
      "grade_id": "PTG003",
      "grade": 3,
      "label": "Fleshy/Advanced",
      "clinical_description": "Growth covers a significant portion of the cornea and may reach or cross the pupillary axis.",
      "clinical_signs": [
        "Extensive corneal involvement",
        "Possible pupillary axis involvement",
        "Marked irregular astigmatism"
      ],
      "symptoms": {
        "asymptomatic_possible": null,
        "possible_symptoms": [
          "Significantly obscured vision"
        ]
      },
      "patient_observed_features": null,
      "management_note": null,
      "source_paragraph": 26
    },
    "personality_profile_id": "VP006",
    "anxiety_level": "moderate",
    "cooperation_level": "high",
    "clinical_context": {
      "description": {
        "summary": "Pterygium is an ocular surface lesion originating in the limbal conjunctiva with progressive involvement of the cornea.",
        "anatomical_origin": "Limbal conjunctiva",
        "affected_structure": "Cornea",
        "appearance": "Wing-like growth",
        "common_location": "Nasal limbus",
        "less_common_location": "Temporal limbus",
        "source_id": "S002",
        "source_paragraph": 18
      },
      "possible_symptoms": {
        "asymptomatic_possible": true,
        "reported_symptoms": [
          "Eye dryness",
          "Eye irritation",
          "Blurred vision",
          "Significantly obscured vision"
        ],
        "patient_observed_features": [
          "Visible growth on the eye",
          "Visible blood vessels on the eye"
        ],
        "severity_relationship": "Symptoms are reported to become more common with advanced disease.",
        "reported_percentage": {
          "minimum": 10,
          "maximum": 12
        },
        "percentage_context": "Population percentage reported in the source; the exact measure requires clarification.",
        "source_id": "S002",
        "source_paragraphs": [
          23,
          24,
          25,
          26,
          29
        ],
        "validation_status": "pending_clinical_review"
      },
      "possible_clinical_signs": {
        "general_signs": [
          "Wing-like ocular surface growth",
          "Growth originating in the limbal conjunctiva",
          "Possible extension onto the cornea"
        ],
        "advanced_findings": [
          "Extension towards or across the pupillary axis",
          "Marked irregular astigmatism"
        ],
        "source_id": "S002",
        "source_paragraphs": [
          18,
          24,
          25,
          26
        ]
      },
      "assigned_symptoms": [
        "Significantly obscured vision"
      ],
      "assigned_clinical_signs": [
        "Extensive corneal involvement",
        "Marked irregular astigmatism"
      ],
      "assigned_patient_observations": null,
      "subtype_id": null,
      "assignment_status": "synthetic_pending_clinical_review"
    },
    "behavioural_context": {
      "anxiety": {
        "symptom_expression": "May describe symptoms with concern",
        "concern_expression": "May ask about possible consequences",
        "reassurance_response": "May request additional explanations",
        "examination_behaviour": "May show occasional nervousness"
      },
      "cooperation": {
        "information_sharing": "May provide detailed relevant information",
        "participation": "May actively participate",
        "instruction_response": "May engage readily with agreed instructions",
        "communication_engagement": "May actively communicate preferences"
      }
    },
    "clinical_facts_locked": true,
    "content_origin": "synthetic_test_configuration",
    "is_real_patient_data": false,
    "validation_status": "pending_expert_review",
    "clinical_configuration_id": "CC004",
    "behavioural_state": {
      "baseline_personality": {
        "anxiety": "moderate",
        "cooperation": "high"
      },
      "initial_state": {
        "anxiety": "moderate",
        "engagement": null,
        "trust": null
      },
      "state_change_allowed": true,
      "baseline_personality_change_allowed": false,
      "clinical_facts_change_allowed": false,
      "interaction_history": []
    }
  },
  {
    "scenario_id": "SCN034",
    "condition_id": "CND002",
    "condition_key": "pterygium",
    "condition_name": "Pterygium",
    "severity_grade": {
      "grade_id": "PTG003",
      "grade": 3,
      "label": "Fleshy/Advanced",
      "clinical_description": "Growth covers a significant portion of the cornea and may reach or cross the pupillary axis.",
      "clinical_signs": [
        "Extensive corneal involvement",
        "Possible pupillary axis involvement",
        "Marked irregular astigmatism"
      ],
      "symptoms": {
        "asymptomatic_possible": null,
        "possible_symptoms": [
          "Significantly obscured vision"
        ]
      },
      "patient_observed_features": null,
      "management_note": null,
      "source_paragraph": 26
    },
    "personality_profile_id": "VP007",
    "anxiety_level": "high",
    "cooperation_level": "low",
    "clinical_context": {
      "description": {
        "summary": "Pterygium is an ocular surface lesion originating in the limbal conjunctiva with progressive involvement of the cornea.",
        "anatomical_origin": "Limbal conjunctiva",
        "affected_structure": "Cornea",
        "appearance": "Wing-like growth",
        "common_location": "Nasal limbus",
        "less_common_location": "Temporal limbus",
        "source_id": "S002",
        "source_paragraph": 18
      },
      "possible_symptoms": {
        "asymptomatic_possible": true,
        "reported_symptoms": [
          "Eye dryness",
          "Eye irritation",
          "Blurred vision",
          "Significantly obscured vision"
        ],
        "patient_observed_features": [
          "Visible growth on the eye",
          "Visible blood vessels on the eye"
        ],
        "severity_relationship": "Symptoms are reported to become more common with advanced disease.",
        "reported_percentage": {
          "minimum": 10,
          "maximum": 12
        },
        "percentage_context": "Population percentage reported in the source; the exact measure requires clarification.",
        "source_id": "S002",
        "source_paragraphs": [
          23,
          24,
          25,
          26,
          29
        ],
        "validation_status": "pending_clinical_review"
      },
      "possible_clinical_signs": {
        "general_signs": [
          "Wing-like ocular surface growth",
          "Growth originating in the limbal conjunctiva",
          "Possible extension onto the cornea"
        ],
        "advanced_findings": [
          "Extension towards or across the pupillary axis",
          "Marked irregular astigmatism"
        ],
        "source_id": "S002",
        "source_paragraphs": [
          18,
          24,
          25,
          26
        ]
      },
      "assigned_symptoms": [
        "Significantly obscured vision"
      ],
      "assigned_clinical_signs": [
        "Extensive corneal involvement",
        "Marked irregular astigmatism"
      ],
      "assigned_patient_observations": null,
      "subtype_id": null,
      "assignment_status": "synthetic_pending_clinical_review"
    },
    "behavioural_context": {
      "anxiety": {
        "symptom_expression": "May express symptoms with heightened concern",
        "concern_expression": "May fear serious consequences",
        "reassurance_response": "May require repeated explanations",
        "examination_behaviour": "May experience test-related anxiety"
      },
      "cooperation": {
        "information_sharing": "May provide limited information",
        "participation": "May show hesitation",
        "instruction_response": "May require additional guidance",
        "communication_engagement": "May provide brief responses"
      }
    },
    "clinical_facts_locked": true,
    "content_origin": "synthetic_test_configuration",
    "is_real_patient_data": false,
    "validation_status": "pending_expert_review",
    "clinical_configuration_id": "CC004",
    "behavioural_state": {
      "baseline_personality": {
        "anxiety": "high",
        "cooperation": "low"
      },
      "initial_state": {
        "anxiety": "high",
        "engagement": null,
        "trust": null
      },
      "state_change_allowed": true,
      "baseline_personality_change_allowed": false,
      "clinical_facts_change_allowed": false,
      "interaction_history": []
    }
  },
  {
    "scenario_id": "SCN035",
    "condition_id": "CND002",
    "condition_key": "pterygium",
    "condition_name": "Pterygium",
    "severity_grade": {
      "grade_id": "PTG003",
      "grade": 3,
      "label": "Fleshy/Advanced",
      "clinical_description": "Growth covers a significant portion of the cornea and may reach or cross the pupillary axis.",
      "clinical_signs": [
        "Extensive corneal involvement",
        "Possible pupillary axis involvement",
        "Marked irregular astigmatism"
      ],
      "symptoms": {
        "asymptomatic_possible": null,
        "possible_symptoms": [
          "Significantly obscured vision"
        ]
      },
      "patient_observed_features": null,
      "management_note": null,
      "source_paragraph": 26
    },
    "personality_profile_id": "VP008",
    "anxiety_level": "high",
    "cooperation_level": "moderate",
    "clinical_context": {
      "description": {
        "summary": "Pterygium is an ocular surface lesion originating in the limbal conjunctiva with progressive involvement of the cornea.",
        "anatomical_origin": "Limbal conjunctiva",
        "affected_structure": "Cornea",
        "appearance": "Wing-like growth",
        "common_location": "Nasal limbus",
        "less_common_location": "Temporal limbus",
        "source_id": "S002",
        "source_paragraph": 18
      },
      "possible_symptoms": {
        "asymptomatic_possible": true,
        "reported_symptoms": [
          "Eye dryness",
          "Eye irritation",
          "Blurred vision",
          "Significantly obscured vision"
        ],
        "patient_observed_features": [
          "Visible growth on the eye",
          "Visible blood vessels on the eye"
        ],
        "severity_relationship": "Symptoms are reported to become more common with advanced disease.",
        "reported_percentage": {
          "minimum": 10,
          "maximum": 12
        },
        "percentage_context": "Population percentage reported in the source; the exact measure requires clarification.",
        "source_id": "S002",
        "source_paragraphs": [
          23,
          24,
          25,
          26,
          29
        ],
        "validation_status": "pending_clinical_review"
      },
      "possible_clinical_signs": {
        "general_signs": [
          "Wing-like ocular surface growth",
          "Growth originating in the limbal conjunctiva",
          "Possible extension onto the cornea"
        ],
        "advanced_findings": [
          "Extension towards or across the pupillary axis",
          "Marked irregular astigmatism"
        ],
        "source_id": "S002",
        "source_paragraphs": [
          18,
          24,
          25,
          26
        ]
      },
      "assigned_symptoms": [
        "Significantly obscured vision"
      ],
      "assigned_clinical_signs": [
        "Extensive corneal involvement",
        "Marked irregular astigmatism"
      ],
      "assigned_patient_observations": null,
      "subtype_id": null,
      "assignment_status": "synthetic_pending_clinical_review"
    },
    "behavioural_context": {
      "anxiety": {
        "symptom_expression": "May express symptoms with heightened concern",
        "concern_expression": "May fear serious consequences",
        "reassurance_response": "May require repeated explanations",
        "examination_behaviour": "May experience test-related anxiety"
      },
      "cooperation": {
        "information_sharing": "Generally shares relevant information",
        "participation": "Generally participates",
        "instruction_response": "May request occasional clarification",
        "communication_engagement": "Responds with variable engagement"
      }
    },
    "clinical_facts_locked": true,
    "content_origin": "synthetic_test_configuration",
    "is_real_patient_data": false,
    "validation_status": "pending_expert_review",
    "clinical_configuration_id": "CC004",
    "behavioural_state": {
      "baseline_personality": {
        "anxiety": "high",
        "cooperation": "moderate"
      },
      "initial_state": {
        "anxiety": "high",
        "engagement": null,
        "trust": null
      },
      "state_change_allowed": true,
      "baseline_personality_change_allowed": false,
      "clinical_facts_change_allowed": false,
      "interaction_history": []
    }
  },
  {
    "scenario_id": "SCN036",
    "condition_id": "CND002",
    "condition_key": "pterygium",
    "condition_name": "Pterygium",
    "severity_grade": {
      "grade_id": "PTG003",
      "grade": 3,
      "label": "Fleshy/Advanced",
      "clinical_description": "Growth covers a significant portion of the cornea and may reach or cross the pupillary axis.",
      "clinical_signs": [
        "Extensive corneal involvement",
        "Possible pupillary axis involvement",
        "Marked irregular astigmatism"
      ],
      "symptoms": {
        "asymptomatic_possible": null,
        "possible_symptoms": [
          "Significantly obscured vision"
        ]
      },
      "patient_observed_features": null,
      "management_note": null,
      "source_paragraph": 26
    },
    "personality_profile_id": "VP009",
    "anxiety_level": "high",
    "cooperation_level": "high",
    "clinical_context": {
      "description": {
        "summary": "Pterygium is an ocular surface lesion originating in the limbal conjunctiva with progressive involvement of the cornea.",
        "anatomical_origin": "Limbal conjunctiva",
        "affected_structure": "Cornea",
        "appearance": "Wing-like growth",
        "common_location": "Nasal limbus",
        "less_common_location": "Temporal limbus",
        "source_id": "S002",
        "source_paragraph": 18
      },
      "possible_symptoms": {
        "asymptomatic_possible": true,
        "reported_symptoms": [
          "Eye dryness",
          "Eye irritation",
          "Blurred vision",
          "Significantly obscured vision"
        ],
        "patient_observed_features": [
          "Visible growth on the eye",
          "Visible blood vessels on the eye"
        ],
        "severity_relationship": "Symptoms are reported to become more common with advanced disease.",
        "reported_percentage": {
          "minimum": 10,
          "maximum": 12
        },
        "percentage_context": "Population percentage reported in the source; the exact measure requires clarification.",
        "source_id": "S002",
        "source_paragraphs": [
          23,
          24,
          25,
          26,
          29
        ],
        "validation_status": "pending_clinical_review"
      },
      "possible_clinical_signs": {
        "general_signs": [
          "Wing-like ocular surface growth",
          "Growth originating in the limbal conjunctiva",
          "Possible extension onto the cornea"
        ],
        "advanced_findings": [
          "Extension towards or across the pupillary axis",
          "Marked irregular astigmatism"
        ],
        "source_id": "S002",
        "source_paragraphs": [
          18,
          24,
          25,
          26
        ]
      },
      "assigned_symptoms": [
        "Significantly obscured vision"
      ],
      "assigned_clinical_signs": [
        "Extensive corneal involvement",
        "Marked irregular astigmatism"
      ],
      "assigned_patient_observations": null,
      "subtype_id": null,
      "assignment_status": "synthetic_pending_clinical_review"
    },
    "behavioural_context": {
      "anxiety": {
        "symptom_expression": "May express symptoms with heightened concern",
        "concern_expression": "May fear serious consequences",
        "reassurance_response": "May require repeated explanations",
        "examination_behaviour": "May experience test-related anxiety"
      },
      "cooperation": {
        "information_sharing": "May provide detailed relevant information",
        "participation": "May actively participate",
        "instruction_response": "May engage readily with agreed instructions",
        "communication_engagement": "May actively communicate preferences"
      }
    },
    "clinical_facts_locked": true,
    "content_origin": "synthetic_test_configuration",
    "is_real_patient_data": false,
    "validation_status": "pending_expert_review",
    "clinical_configuration_id": "CC004",
    "behavioural_state": {
      "baseline_personality": {
        "anxiety": "high",
        "cooperation": "high"
      },
      "initial_state": {
        "anxiety": "high",
        "engagement": null,
        "trust": null
      },
      "state_change_allowed": true,
      "baseline_personality_change_allowed": false,
      "clinical_facts_change_allowed": false,
      "interaction_history": []
    }
  }
]
```

## Knowledge-base validation and limitations

<!-- archive-data: clinical_knowledge.json#validation -->

```json
{
  "clinical_validation_status": "pending_expert_review",
  "behavioural_validation_status": "pending_expert_review",
  "communication_validation_status": "pending_expert_review",
  "technical_validation_status": "passed",
  "data_quality_register": [
    {
      "Issue ID": "P001",
      "Source": "Excel",
      "Dimension": "Completeness",
      "Issue": "9 of 12 content fields are missing",
      "Priority": "High",
      "Action": "Review supporting sources",
      "Status": "Open"
    },
    {
      "Issue ID": "P002",
      "Source": "Excel",
      "Dimension": "Completeness",
      "Issue": "Moderate anxiety information is missing",
      "Priority": "High",
      "Action": "Develop evidence-informed description",
      "Status": "Open"
    },
    {
      "Issue ID": "P003",
      "Source": "Excel",
      "Dimension": "Completeness",
      "Issue": "All cooperation content fields are missing",
      "Priority": "High",
      "Action": "Review evidence and consult domain expert",
      "Status": "Open"
    },
    {
      "Issue ID": "P004",
      "Source": "Excel",
      "Dimension": "Completeness",
      "Issue": "High anxiety description and dialogue are incomplete",
      "Priority": "High",
      "Action": "Review and complete with expert approval",
      "Status": "Open"
    },
    {
      "Issue ID": "P005",
      "Source": "Excel",
      "Dimension": "Consistency",
      "Issue": "Spelling and terminology inconsistencies",
      "Priority": "Low",
      "Action": "Standardise text while preserving raw data",
      "Status": "Open"
    },
    {
      "Issue ID": "C001",
      "Source": "Word",
      "Dimension": "Completeness",
      "Issue": "Blepharitis severity grading is missing",
      "Priority": "High",
      "Action": "Review clinical evidence and consult expert",
      "Status": "Open"
    },
    {
      "Issue ID": "C002",
      "Source": "Word",
      "Dimension": "Completeness",
      "Issue": "Limited symptom severity information for Blepharitis",
      "Priority": "High",
      "Action": "Review supporting clinical evidence",
      "Status": "Open"
    },
    {
      "Issue ID": "C003",
      "Source": "Word",
      "Dimension": "Completeness",
      "Issue": "Limited treatment information for both conditions",
      "Priority": "High",
      "Action": "Review clinical management guidance",
      "Status": "Open"
    },
    {
      "Issue ID": "C004",
      "Source": "Word",
      "Dimension": "Completeness",
      "Issue": "Embedded figures and tables require review",
      "Priority": "High",
      "Action": "Inspect embedded visual information",
      "Status": "Open"
    },
    {
      "Issue ID": "C005",
      "Source": "Word",
      "Dimension": "Accuracy",
      "Issue": "Clinical descriptions require expert validation",
      "Priority": "High",
      "Action": "Request clinical expert review",
      "Status": "Open"
    },
    {
      "Issue ID": "C006",
      "Source": "Word",
      "Dimension": "Traceability",
      "Issue": "Clinical claims require source-level references",
      "Priority": "Medium",
      "Action": "Record references for individual clinical claims",
      "Status": "Open"
    },
    {
      "Issue ID": "D001",
      "Source": "PDF",
      "Dimension": "Completeness",
      "Issue": "Visual content has not been fully extracted",
      "Priority": "High",
      "Action": "Inspect images, tables and diagrams",
      "Status": "Open"
    },
    {
      "Issue ID": "D002",
      "Source": "PDF",
      "Dimension": "Validity",
      "Issue": "Communication guidance is available as unstructured text",
      "Priority": "High",
      "Action": "Convert guidance into structured knowledge",
      "Status": "Open"
    },
    {
      "Issue ID": "D003",
      "Source": "PDF",
      "Dimension": "Completeness",
      "Issue": "Personality-related content requires further investigation",
      "Priority": "High",
      "Action": "Perform targeted content review",
      "Status": "Open"
    },
    {
      "Issue ID": "D004",
      "Source": "PDF",
      "Dimension": "Reliability",
      "Issue": "Currency of professional guidance has not been verified",
      "Priority": "Medium",
      "Action": "Review publication dates and current guidance",
      "Status": "Open"
    },
    {
      "Issue ID": "D005",
      "Source": "PDF",
      "Dimension": "Traceability",
      "Issue": "Extracted knowledge requires page-level references",
      "Priority": "Medium",
      "Action": "Preserve document names and page numbers",
      "Status": "Open"
    },
    {
      "Issue ID": "D006",
      "Source": "PDF",
      "Dimension": "Validity",
      "Issue": "Assessment guidance requires conversion into measurable criteria",
      "Priority": "High",
      "Action": "Develop and validate structured assessment criteria",
      "Status": "Open"
    }
  ],
  "limitations": [
    "Clinical information requires expert validation.",
    "Synthetic dialogues are not real patient data.",
    "Communication evidence review is preliminary.",
    "Missing clinical information must not be invented.",
    "Compatibility with the team schema is not yet confirmed."
  ],
  "runtime_validation_status": "not_tested",
  "team_schema_compatibility": "not_confirmed",
  "formal_schema_validation": {
    "schema_standard": "JSON Schema Draft 2020-12",
    "status": "passed",
    "total_schema_errors": 0,
    "checks": {
      "Schema definition valid": true,
      "Knowledge base conforms to schema": true,
      "All invalid test cases detected": true
    },
    "negative_tests": {
      "Missing required section": true,
      "Invalid anxiety level": true,
      "Invalid symptom data type": true,
      "Invalid clinical approval": true,
      "Incorrect scenario count": true
    }
  },
  "final_validation_summary": [
    {
      "Validation group": "Clinical configurations",
      "Total checks": 8,
      "Passed": 8,
      "Failed": 0,
      "Status": "Passed"
    },
    {
      "Validation group": "Dynamic behaviour",
      "Total checks": 8,
      "Passed": 8,
      "Failed": 0,
      "Status": "Passed"
    },
    {
      "Validation group": "Evidence traceability",
      "Total checks": 8,
      "Passed": 8,
      "Failed": 0,
      "Status": "Passed"
    },
    {
      "Validation group": "Communication assessment",
      "Total checks": 9,
      "Passed": 9,
      "Failed": 0,
      "Status": "Passed"
    },
    {
      "Validation group": "Formal JSON Schema",
      "Total checks": 3,
      "Passed": 3,
      "Failed": 0,
      "Status": "Passed"
    },
    {
      "Validation group": "AI integration",
      "Total checks": 7,
      "Passed": 7,
      "Failed": 0,
      "Status": "Passed"
    }
  ],
  "final_checks": {
    "All validation groups passed": true,
    "Clinical knowledge preserved": true,
    "Personality knowledge preserved": true,
    "Communication knowledge preserved": true,
    "Unique scenario IDs": true,
    "Final schema validation": true,
    "JSON round-trip validation": true,
    "Not approved for clinical use": true
  },
  "assessment_validation_status": "pending_expert_review"
}
```

## Standalone blepharitis record

<!-- archive-data: blepharitis.json -->

```json
{
  "condition_id": "CND001",
  "condition_name": "Anterior Blepharitis",
  "description": {
    "summary": "Anterior blepharitis affects the outer eyelid margin and eyelash base.",
    "source_id": "S002",
    "source_paragraph": 2
  },
  "subtypes": [
    {
      "subtype_id": "BL001",
      "name": "Staphylococcal blepharitis",
      "associated_factor": "Bacterial overcolonisation",
      "clinical_features": [
        "Sticky eyelids",
        "Red eyelids",
        "Eyelash loss or thinning",
        "Eyelash breakage",
        "Misdirected eyelashes"
      ],
      "source_paragraph": 2
    },
    {
      "subtype_id": "BL002",
      "name": "Seborrheic blepharitis",
      "associated_factor": "Seborrheic dermatitis",
      "clinical_features": [
        "Oily deposits at the base of eyelashes"
      ],
      "source_paragraph": 2
    },
    {
      "subtype_id": "BL003",
      "name": "Demodex blepharitis",
      "associated_factor": "Demodex mite infestation",
      "clinical_features": [
        "Cylindrical dandruff"
      ],
      "source_paragraph": 2
    }
  ],
  "risk_factors": [
    {
      "factor": "Dermatological conditions",
      "example": "Acne rosacea",
      "reported_percentage": {
        "minimum": 20,
        "maximum": 42
      },
      "population": "Patients with all types of blepharitis",
      "source_id": "S002",
      "source_paragraph": 6,
      "validation_status": "pending_clinical_review"
    },
    {
      "factor": "Demodicosis",
      "reported_percentage": {
        "value": 30
      },
      "population": null,
      "source_id": "S002",
      "source_paragraph": 6,
      "validation_status": "pending_clinical_review"
    }
  ],
  "symptoms": {
    "asymptomatic_possible": true,
    "reported_symptoms": [
      "Eye dryness"
    ],
    "patient_observed_features": [
      "Minor redness",
      "Flakes on eyelashes"
    ],
    "reported_percentage": {
      "minimum": 30,
      "maximum": 50
    },
    "percentage_context": "Dry eye symptoms as reported in the source",
    "severity_information": null,
    "source_id": "S002",
    "source_paragraph": 9,
    "validation_status": "pending_clinical_review"
  },
  "clinical_signs": {
    "general_signs": [
      "White flakes attached to eyelashes",
      "Eyelid redness"
    ],
    "subtype_specific_signs": {
      "BL001": [
        "Sticky eyelids",
        "Eyelash loss or thinning",
        "Eyelash breakage",
        "Misdirected eyelashes"
      ],
      "BL002": [
        "Oily deposits at the eyelash base"
      ],
      "BL003": [
        "Cylindrical dandruff"
      ]
    },
    "source_id": "S002",
    "source_paragraphs": [
      2,
      9
    ]
  },
  "severity_grading": {
    "grading_available": false,
    "grading_system": null,
    "grades": null,
    "severity_thresholds": null,
    "limitation": "The source does not provide explicit severity grading or symptom severity criteria.",
    "source_id": "S002",
    "source_paragraph": 9,
    "validation_status": "pending_clinical_review"
  },
  "diagnostic_approach": {
    "history_taking": [
      "History of symptoms",
      "History of flakes along the eyelid"
    ],
    "examinations": [
      {
        "name": "Slit lamp examination",
        "purpose": null,
        "source_paragraph": 12
      }
    ],
    "diagnostic_criteria": null,
    "differential_diagnoses": null,
    "source_id": "S002",
    "source_paragraphs": [
      11,
      12
    ],
    "validation_status": "pending_clinical_review"
  },
  "management": {
    "reported_interventions": [
      {
        "intervention": "Lid wipes",
        "indication": null,
        "frequency": null,
        "duration": null
      },
      {
        "intervention": "Tea tree oil lid wipes",
        "indication": "If Demodex is identified",
        "frequency": null,
        "duration": null
      }
    ],
    "follow_up": null,
    "referral_criteria": null,
    "contraindications": null,
    "source_id": "S002",
    "source_paragraph": 14,
    "validation_status": "pending_clinical_review"
  },
  "symptom_assessment_tool": null,
  "supporting_figures": [
    {
      "figure_id": "FIG001",
      "figure_label": "Figure 1",
      "description": "Different forms of blepharitis",
      "panels": {
        "A": "Seborrheic blepharitis",
        "B": "Staphylococcal blepharitis",
        "C": "Demodex infestation"
      },
      "source_id": "S002",
      "source_paragraph": 5,
      "image_review_status": "pending_review"
    }
  ],
  "source_references": [
    {
      "source_id": "S002",
      "filename": "Blepharitis and Pterygium.docx",
      "section": "Anterior Blepharitis",
      "paragraph_indices": [
        0,
        1,
        2,
        5,
        6,
        8,
        9,
        10,
        11,
        12,
        13,
        14
      ],
      "indexing": "zero_based",
      "original_text": "Anterior Blepharitis\nDescription of condition \nAnterior blepharitis are white flakes attached to the eyelashes. Anterior blepharitis affects the outer eyelid margin and eyelash base, primarily categorized as Staphylococcal blepharitis (bacterial overcolonisation causing sticky, red lids with frequent loss/thinning, breakage or misdirection of eyelashes), Seborrheic blepharitis (oily deposits at the base of the lashes, linked to seborrheic dermatitis) or Demodex blepharitis, causing cylindrical dandruff, related to Demodex mite infestation (Figure 1).\n\n\nFigure 1:\tDifferent forms of blepharitis: (A) seborrheic blepharitis, (B) staphylococcal blepharitis, (C) Demodex infestation\nRisk factors are: dermatological conditions (such as Acne rosacea - reported in 20% to 42% of patients with all types of blepharitis) and demodicosis (demodex in 30% of patients)\n  \nSymptoms: \nNone to dry eye symptoms (dryness, minor redness) in 30-50% - no information is available on severity and symptoms. Patient is likely to have observed their redness. They may also have seen the flakes on their eyelashes\nDiagnoses and examination approach: \nHistory of symptoms or flakes along eyelid\nSlit lamp examination – possible differentiation of time\nTreatment: \nLid wipes – with tea tree oil if Demodex identified\n"
    }
  ],
  "data_limitations": [
    "No explicit severity grading system is provided.",
    "Symptom severity information is limited.",
    "Reported percentages require source verification.",
    "The population underlying the Demodex percentage is not clearly specified.",
    "Diagnostic wording concerning differentiation requires clarification.",
    "Treatment frequency and duration are not specified.",
    "Contraindications and referral criteria are missing.",
    "No symptom assessment tool is specified.",
    "Supporting images require separate review.",
    "Clinical content requires expert validation."
  ],
  "validation_status": "pending_clinical_review"
}
```

## Standalone pterygium record

<!-- archive-data: pterygium.json -->

```json
{
  "condition_id": "CND002",
  "condition_name": "Pterygium",
  "description": {
    "summary": "Pterygium is an ocular surface lesion originating in the limbal conjunctiva with progressive involvement of the cornea.",
    "anatomical_origin": "Limbal conjunctiva",
    "affected_structure": "Cornea",
    "appearance": "Wing-like growth",
    "common_location": "Nasal limbus",
    "less_common_location": "Temporal limbus",
    "source_id": "S002",
    "source_paragraph": 18
  },
  "subtypes": null,
  "risk_factors": [
    {
      "factor": "Ultraviolet exposure",
      "associated_contexts": [
        "Growing up in a hot country",
        "Living in an area with little ozone",
        "Outdoor occupation"
      ],
      "reported_percentage": null,
      "source_id": "S002",
      "source_paragraph": 20,
      "validation_status": "pending_clinical_review"
    }
  ],
  "symptoms": {
    "asymptomatic_possible": true,
    "reported_symptoms": [
      "Eye dryness",
      "Eye irritation",
      "Blurred vision",
      "Significantly obscured vision"
    ],
    "patient_observed_features": [
      "Visible growth on the eye",
      "Visible blood vessels on the eye"
    ],
    "severity_relationship": "Symptoms are reported to become more common with advanced disease.",
    "reported_percentage": {
      "minimum": 10,
      "maximum": 12
    },
    "percentage_context": "Population percentage reported in the source; the exact measure requires clarification.",
    "source_id": "S002",
    "source_paragraphs": [
      23,
      24,
      25,
      26,
      29
    ],
    "validation_status": "pending_clinical_review"
  },
  "clinical_signs": {
    "general_signs": [
      "Wing-like ocular surface growth",
      "Growth originating in the limbal conjunctiva",
      "Possible extension onto the cornea"
    ],
    "advanced_findings": [
      "Extension towards or across the pupillary axis",
      "Marked irregular astigmatism"
    ],
    "source_id": "S002",
    "source_paragraphs": [
      18,
      24,
      25,
      26
    ]
  },
  "severity_grading": {
    "grading_available": true,
    "grading_system": "Three-grade classification described in the source document text",
    "grades": [
      {
        "grade_id": "PTG001",
        "grade": 1,
        "label": "Atrophic",
        "clinical_description": "Small growth limited to the limbus.",
        "clinical_signs": [
          "Small limbal growth"
        ],
        "symptoms": {
          "asymptomatic_possible": true,
          "possible_symptoms": null
        },
        "patient_observed_features": [
          "May notice the growth"
        ],
        "management_note": "May not require active treatment.",
        "source_paragraph": 24
      },
      {
        "grade_id": "PTG002",
        "grade": 2,
        "label": "Intermediate",
        "clinical_description": "Growth extends onto the cornea without reaching the pupillary margin.",
        "clinical_signs": [
          "Corneal extension",
          "Possible mild astigmatism"
        ],
        "symptoms": {
          "asymptomatic_possible": null,
          "possible_symptoms": [
            "Slightly blurred vision",
            "Eye irritation"
          ]
        },
        "patient_observed_features": null,
        "management_note": null,
        "source_paragraph": 25
      },
      {
        "grade_id": "PTG003",
        "grade": 3,
        "label": "Fleshy/Advanced",
        "clinical_description": "Growth covers a significant portion of the cornea and may reach or cross the pupillary axis.",
        "clinical_signs": [
          "Extensive corneal involvement",
          "Possible pupillary axis involvement",
          "Marked irregular astigmatism"
        ],
        "symptoms": {
          "asymptomatic_possible": null,
          "possible_symptoms": [
            "Significantly obscured vision"
          ]
        },
        "patient_observed_features": null,
        "management_note": null,
        "source_paragraph": 26
      }
    ],
    "severity_thresholds": null,
    "source_id": "S002",
    "source_paragraphs": [
      24,
      25,
      26
    ],
    "validation_status": "pending_clinical_review"
  },
  "diagnostic_approach": {
    "history_taking": [
      "History of eye dryness",
      "Patient observation of blood vessels on the eye"
    ],
    "examinations": [
      {
        "name": "Slit lamp examination",
        "purpose": "Assessment of the size and shape of the growth.",
        "source_paragraph": 30
      }
    ],
    "diagnostic_criteria": null,
    "differential_diagnoses": null,
    "source_id": "S002",
    "source_paragraphs": [
      29,
      30
    ],
    "validation_status": "pending_clinical_review"
  },
  "management": {
    "reported_interventions": [
      {
        "intervention": "Surgical removal",
        "description": "Removal of the growth from the ocular surface.",
        "indication": null,
        "frequency": null,
        "duration": null,
        "source_paragraph": 32
      }
    ],
    "grade_specific_management": [
      {
        "grade": 1,
        "management_note": "Active treatment may not be required.",
        "source_paragraph": 24
      }
    ],
    "recurrence_possible": true,
    "recurrence_rate": null,
    "follow_up": null,
    "referral_criteria": null,
    "contraindications": null,
    "source_id": "S002",
    "source_paragraphs": [
      24,
      32
    ],
    "validation_status": "pending_clinical_review"
  },
  "symptom_assessment_tool": {
    "tool_name": "Ocular Surface Disease Index",
    "abbreviation": "OSDI",
    "tool_type": "Symptom questionnaire",
    "score_interpretation": "Higher scores indicate worse symptoms.",
    "score_range": null,
    "scoring_formula": null,
    "severity_cutoffs": null,
    "questionnaire_items": null,
    "source_id": "S002",
    "source_paragraph": 27,
    "validation_status": "pending_clinical_review"
  },
  "supporting_figures": [
    {
      "figure_id": "FIG002",
      "figure_label": null,
      "description": "Supporting visual material requires separate inspection.",
      "source_id": "S002",
      "image_review_status": "pending_review",
      "structured_data_available": false
    }
  ],
  "source_references": [
    {
      "source_id": "S002",
      "filename": "Blepharitis and Pterygium.docx",
      "section": "Pterygium",
      "paragraph_indices": [
        16,
        17,
        18,
        20,
        22,
        23,
        24,
        25,
        26,
        27,
        28,
        29,
        30,
        31,
        32
      ],
      "indexing": "zero_based",
      "original_text": "Pterygium\nDescription of condition \nPterygium, from the Greek pterygos meaning “wing”, is a common ocular surface lesion originating in the limbal conjunctiva within the palpebral fissure with progressive involvement of the cornea. The lesion occurs more frequently at the nasal (nose side) limbus than the temporal with a characteristic wing-like appearance.\n\nRisk factors are: UV exposure, such as having been brough up in a hot country, one with little ozone or with an outdoors job\n  \nSymptoms: \nMore common the more advanced – occurs in 10-12% of population \nGrade 1 (Atrophic): The growth is small and limited to the limbus (the junction between the cornea and sclera). It is often asymptomatic and may not require active treatment. – no symptoms expected, but the patient may have noticed it\nGrade 2 (Intermediate): The growth extends onto the cornea but does not reach the pupillary margin. It may cause mild astigmatism (slightly blurred vision) or irritation. \nGrade 3 (Fleshy/Advanced): The growth covers a significant portion of the cornea and may reach or cross the pupillary axis, significantly obscuring vision and causing marked irregular astigmatism.\nOSDI = symptom questionnaire – the higher the number the worse the symptoms\nDiagnoses and examination approach: \nHistory of dryness symptoms or patient notices blood vessels on eye\nSlit lamp examination – size and shape\nTreatment: \nSurgery to scrape it off the ocular surface – often reoccurs\n\n"
    }
  ],
  "data_limitations": [
    "The three-grade classification requires clinical verification.",
    "The relationship between textual grading and embedded visual material requires review.",
    "The context of the reported 10-12 percent population figure is unclear.",
    "Grade-specific symptom probabilities are not provided.",
    "Quantitative severity thresholds are not specified.",
    "Surgical indications and referral criteria are not specified.",
    "Recurrence rates are not provided.",
    "OSDI scoring instructions and cutoffs are not provided.",
    "Supporting visual material requires separate review.",
    "Clinical content requires expert validation."
  ],
  "validation_status": "pending_clinical_review"
}
```

## Original JSON Schema

<!-- archive-data: clinical_knowledge_schema.json -->

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "Virtual Patient Clinical Knowledge Base",
  "description": "Schema for the virtual patient simulation prototype.",
  "type": "object",
  "required": [
    "metadata",
    "sources",
    "personality_axes",
    "personality_profiles",
    "conditions",
    "communication_knowledge",
    "simulation_rules",
    "validation",
    "virtual_patient_scenarios",
    "clinical_configurations",
    "dynamic_behaviour",
    "evidence_registry",
    "communication_assessment",
    "ai_integration"
  ],
  "properties": {
    "metadata": {
      "type": "object",
      "required": [
        "project_name",
        "version",
        "language",
        "approved_for_clinical_use"
      ],
      "properties": {
        "version": {
          "type": "string",
          "pattern": "^[0-9]+\\.[0-9]+\\.[0-9]+$"
        },
        "approved_for_clinical_use": {
          "const": false
        }
      }
    },
    "sources": {
      "type": "array",
      "minItems": 6,
      "items": {
        "type": "object"
      }
    },
    "personality_axes": {
      "type": "object",
      "required": [
        "anxiety",
        "cooperation"
      ]
    },
    "personality_profiles": {
      "type": "array",
      "minItems": 9,
      "maxItems": 9
    },
    "conditions": {
      "type": "object",
      "required": [
        "anterior_blepharitis",
        "pterygium"
      ],
      "properties": {
        "anterior_blepharitis": {
          "type": "object",
          "required": [
            "condition_id",
            "condition_name",
            "description",
            "subtypes",
            "risk_factors",
            "symptoms",
            "clinical_signs",
            "severity_grading",
            "diagnostic_approach",
            "management",
            "symptom_assessment_tool",
            "supporting_figures",
            "source_references",
            "data_limitations",
            "validation_status"
          ],
          "properties": {
            "condition_id": {
              "type": "string",
              "pattern": "^CND[0-9]{3}$"
            },
            "condition_name": {
              "type": "string",
              "minLength": 1
            },
            "subtypes": {
              "type": [
                "array",
                "null"
              ]
            },
            "symptoms": {
              "type": "object"
            },
            "clinical_signs": {
              "type": "object"
            },
            "severity_grading": {
              "type": "object",
              "required": [
                "grading_available",
                "grades"
              ],
              "properties": {
                "grading_available": {
                  "type": "boolean"
                },
                "grades": {
                  "type": [
                    "array",
                    "null"
                  ]
                }
              }
            },
            "source_references": {
              "type": "array",
              "minItems": 1
            },
            "data_limitations": {
              "type": "array"
            },
            "validation_status": {
              "type": "string"
            }
          }
        },
        "pterygium": {
          "type": "object",
          "required": [
            "condition_id",
            "condition_name",
            "description",
            "subtypes",
            "risk_factors",
            "symptoms",
            "clinical_signs",
            "severity_grading",
            "diagnostic_approach",
            "management",
            "symptom_assessment_tool",
            "supporting_figures",
            "source_references",
            "data_limitations",
            "validation_status"
          ],
          "properties": {
            "condition_id": {
              "type": "string",
              "pattern": "^CND[0-9]{3}$"
            },
            "condition_name": {
              "type": "string",
              "minLength": 1
            },
            "subtypes": {
              "type": [
                "array",
                "null"
              ]
            },
            "symptoms": {
              "type": "object"
            },
            "clinical_signs": {
              "type": "object"
            },
            "severity_grading": {
              "type": "object",
              "required": [
                "grading_available",
                "grades"
              ],
              "properties": {
                "grading_available": {
                  "type": "boolean"
                },
                "grades": {
                  "type": [
                    "array",
                    "null"
                  ]
                }
              }
            },
            "source_references": {
              "type": "array",
              "minItems": 1
            },
            "data_limitations": {
              "type": "array"
            },
            "validation_status": {
              "type": "string"
            }
          }
        }
      },
      "additionalProperties": false
    },
    "communication_knowledge": {
      "type": "object",
      "minProperties": 10,
      "maxProperties": 10
    },
    "simulation_rules": {
      "type": "object"
    },
    "validation": {
      "type": "object"
    },
    "virtual_patient_scenarios": {
      "type": "array",
      "minItems": 36,
      "maxItems": 36,
      "items": {
        "type": "object",
        "required": [
          "scenario_id",
          "condition_id",
          "condition_key",
          "condition_name",
          "severity_grade",
          "personality_profile_id",
          "anxiety_level",
          "cooperation_level",
          "clinical_configuration_id",
          "clinical_context",
          "behavioural_context",
          "behavioural_state",
          "clinical_facts_locked",
          "content_origin",
          "is_real_patient_data",
          "validation_status"
        ],
        "properties": {
          "scenario_id": {
            "type": "string",
            "pattern": "^SCN[0-9]{3}$"
          },
          "condition_id": {
            "type": "string",
            "pattern": "^CND[0-9]{3}$"
          },
          "condition_key": {
            "enum": [
              "anterior_blepharitis",
              "pterygium"
            ]
          },
          "personality_profile_id": {
            "type": "string",
            "pattern": "^VP[0-9]{3}$"
          },
          "anxiety_level": {
            "type": "string",
            "enum": [
              "low",
              "moderate",
              "high"
            ]
          },
          "cooperation_level": {
            "type": "string",
            "enum": [
              "low",
              "moderate",
              "high"
            ]
          },
          "severity_grade": {
            "type": [
              "object",
              "null"
            ]
          },
          "clinical_configuration_id": {
            "type": "string",
            "pattern": "^CC[0-9]{3}$"
          },
          "clinical_context": {
            "type": "object",
            "required": [
              "assigned_symptoms",
              "assigned_patient_observations",
              "assigned_clinical_signs"
            ],
            "properties": {
              "assigned_symptoms": {
                "type": "array",
                "items": {
                  "type": "string"
                }
              },
              "assigned_patient_observations": {
                "type": [
                  "array",
                  "null"
                ],
                "items": {
                  "type": "string"
                }
              },
              "assigned_clinical_signs": {
                "type": "array",
                "minItems": 1,
                "items": {
                  "type": "string"
                }
              }
            }
          },
          "behavioural_context": {
            "type": "object"
          },
          "behavioural_state": {
            "type": "object"
          },
          "clinical_facts_locked": {
            "const": true
          },
          "is_real_patient_data": {
            "const": false
          }
        }
      }
    },
    "clinical_configurations": {
      "type": "object",
      "minProperties": 4,
      "maxProperties": 4
    },
    "dynamic_behaviour": {
      "type": "object"
    },
    "evidence_registry": {
      "type": "object",
      "required": [
        "behavioural",
        "communication",
        "clinical"
      ]
    },
    "communication_assessment": {
      "type": "object",
      "required": [
        "rubric",
        "scoring_scale",
        "scoring_rules",
        "total_criteria",
        "maximum_possible_score"
      ]
    },
    "ai_integration": {
      "type": "object",
      "required": [
        "patient_instructions",
        "assessor_instructions",
        "workflow",
        "scenario_selection",
        "runtime_requirements",
        "runtime_status",
        "validation_status"
      ],
      "properties": {
        "patient_instructions": {
          "type": "object"
        },
        "assessor_instructions": {
          "type": "object"
        },
        "workflow": {
          "type": "array",
          "minItems": 10,
          "maxItems": 10
        },
        "scenario_selection": {
          "type": "object"
        },
        "runtime_requirements": {
          "type": "object"
        }
      }
    }
  },
  "additionalProperties": false
}
```

## Original validation report

<!-- archive-data: validation_report.json -->

```json
{
  "clinical_validation_status": "pending_expert_review",
  "behavioural_validation_status": "pending_expert_review",
  "communication_validation_status": "pending_expert_review",
  "technical_validation_status": "passed",
  "data_quality_register": [
    {
      "Issue ID": "P001",
      "Source": "Excel",
      "Dimension": "Completeness",
      "Issue": "9 of 12 content fields are missing",
      "Priority": "High",
      "Action": "Review supporting sources",
      "Status": "Open"
    },
    {
      "Issue ID": "P002",
      "Source": "Excel",
      "Dimension": "Completeness",
      "Issue": "Moderate anxiety information is missing",
      "Priority": "High",
      "Action": "Develop evidence-informed description",
      "Status": "Open"
    },
    {
      "Issue ID": "P003",
      "Source": "Excel",
      "Dimension": "Completeness",
      "Issue": "All cooperation content fields are missing",
      "Priority": "High",
      "Action": "Review evidence and consult domain expert",
      "Status": "Open"
    },
    {
      "Issue ID": "P004",
      "Source": "Excel",
      "Dimension": "Completeness",
      "Issue": "High anxiety description and dialogue are incomplete",
      "Priority": "High",
      "Action": "Review and complete with expert approval",
      "Status": "Open"
    },
    {
      "Issue ID": "P005",
      "Source": "Excel",
      "Dimension": "Consistency",
      "Issue": "Spelling and terminology inconsistencies",
      "Priority": "Low",
      "Action": "Standardise text while preserving raw data",
      "Status": "Open"
    },
    {
      "Issue ID": "C001",
      "Source": "Word",
      "Dimension": "Completeness",
      "Issue": "Blepharitis severity grading is missing",
      "Priority": "High",
      "Action": "Review clinical evidence and consult expert",
      "Status": "Open"
    },
    {
      "Issue ID": "C002",
      "Source": "Word",
      "Dimension": "Completeness",
      "Issue": "Limited symptom severity information for Blepharitis",
      "Priority": "High",
      "Action": "Review supporting clinical evidence",
      "Status": "Open"
    },
    {
      "Issue ID": "C003",
      "Source": "Word",
      "Dimension": "Completeness",
      "Issue": "Limited treatment information for both conditions",
      "Priority": "High",
      "Action": "Review clinical management guidance",
      "Status": "Open"
    },
    {
      "Issue ID": "C004",
      "Source": "Word",
      "Dimension": "Completeness",
      "Issue": "Embedded figures and tables require review",
      "Priority": "High",
      "Action": "Inspect embedded visual information",
      "Status": "Open"
    },
    {
      "Issue ID": "C005",
      "Source": "Word",
      "Dimension": "Accuracy",
      "Issue": "Clinical descriptions require expert validation",
      "Priority": "High",
      "Action": "Request clinical expert review",
      "Status": "Open"
    },
    {
      "Issue ID": "C006",
      "Source": "Word",
      "Dimension": "Traceability",
      "Issue": "Clinical claims require source-level references",
      "Priority": "Medium",
      "Action": "Record references for individual clinical claims",
      "Status": "Open"
    },
    {
      "Issue ID": "D001",
      "Source": "PDF",
      "Dimension": "Completeness",
      "Issue": "Visual content has not been fully extracted",
      "Priority": "High",
      "Action": "Inspect images, tables and diagrams",
      "Status": "Open"
    },
    {
      "Issue ID": "D002",
      "Source": "PDF",
      "Dimension": "Validity",
      "Issue": "Communication guidance is available as unstructured text",
      "Priority": "High",
      "Action": "Convert guidance into structured knowledge",
      "Status": "Open"
    },
    {
      "Issue ID": "D003",
      "Source": "PDF",
      "Dimension": "Completeness",
      "Issue": "Personality-related content requires further investigation",
      "Priority": "High",
      "Action": "Perform targeted content review",
      "Status": "Open"
    },
    {
      "Issue ID": "D004",
      "Source": "PDF",
      "Dimension": "Reliability",
      "Issue": "Currency of professional guidance has not been verified",
      "Priority": "Medium",
      "Action": "Review publication dates and current guidance",
      "Status": "Open"
    },
    {
      "Issue ID": "D005",
      "Source": "PDF",
      "Dimension": "Traceability",
      "Issue": "Extracted knowledge requires page-level references",
      "Priority": "Medium",
      "Action": "Preserve document names and page numbers",
      "Status": "Open"
    },
    {
      "Issue ID": "D006",
      "Source": "PDF",
      "Dimension": "Validity",
      "Issue": "Assessment guidance requires conversion into measurable criteria",
      "Priority": "High",
      "Action": "Develop and validate structured assessment criteria",
      "Status": "Open"
    }
  ],
  "limitations": [
    "Clinical information requires expert validation.",
    "Synthetic dialogues are not real patient data.",
    "Communication evidence review is preliminary.",
    "Missing clinical information must not be invented.",
    "Compatibility with the team schema is not yet confirmed."
  ],
  "runtime_validation_status": "not_tested",
  "team_schema_compatibility": "not_confirmed",
  "formal_schema_validation": {
    "schema_standard": "JSON Schema Draft 2020-12",
    "status": "passed",
    "total_schema_errors": 0,
    "checks": {
      "Schema definition valid": true,
      "Knowledge base conforms to schema": true,
      "All invalid test cases detected": true
    },
    "negative_tests": {
      "Missing required section": true,
      "Invalid anxiety level": true,
      "Invalid symptom data type": true,
      "Invalid clinical approval": true,
      "Incorrect scenario count": true
    }
  },
  "final_validation_summary": [
    {
      "Validation group": "Clinical configurations",
      "Total checks": 8,
      "Passed": 8,
      "Failed": 0,
      "Status": "Passed"
    },
    {
      "Validation group": "Dynamic behaviour",
      "Total checks": 8,
      "Passed": 8,
      "Failed": 0,
      "Status": "Passed"
    },
    {
      "Validation group": "Evidence traceability",
      "Total checks": 8,
      "Passed": 8,
      "Failed": 0,
      "Status": "Passed"
    },
    {
      "Validation group": "Communication assessment",
      "Total checks": 9,
      "Passed": 9,
      "Failed": 0,
      "Status": "Passed"
    },
    {
      "Validation group": "Formal JSON Schema",
      "Total checks": 3,
      "Passed": 3,
      "Failed": 0,
      "Status": "Passed"
    },
    {
      "Validation group": "AI integration",
      "Total checks": 7,
      "Passed": 7,
      "Failed": 0,
      "Status": "Passed"
    }
  ],
  "final_checks": {
    "All validation groups passed": true,
    "Clinical knowledge preserved": true,
    "Personality knowledge preserved": true,
    "Communication knowledge preserved": true,
    "Unique scenario IDs": true,
    "Final schema validation": true,
    "JSON round-trip validation": true,
    "Not approved for clinical use": true
  },
  "assessment_validation_status": "pending_expert_review"
}
```
