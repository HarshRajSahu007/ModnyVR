# Patient characteristics and supporting knowledge

**Draft reference only; expert review is pending. Not for real patient care or
formal assessment.** This file contains the personality, communication, evidence
and assessment sections from `clinical_knowledge.json` in the supplied
`clinical_knowledge_v0.3.zip`, plus its original README. The JSON blocks retain
the supplied values, IDs, unknowns, limitations and provenance; source claims
and evidence have not been independently verified.

The application does not open the ZIP. The assistant uses selected communication
objectives and behaviours from this file; the assessor uses the proposed
communication criterion descriptions as background for its existing rubric.
Neither agent loads the entire file into its prompt. The patient uses
[personality_and_behaviour.md](../../patient/knowledge/personality_and_behaviour.md)
as patient-safe guidance. Anxiety and cooperation are independent baseline
axes; the app calls the source's `moderate` level `medium`. The nine profiles
are combinations of those axes. The other archive contents, including the 36
source scenarios, are in
[example_disease.md](../../assistant/knowledge/example_disease.md).

## Archive README

<!-- archive-data: README.md -->

````text
# Virtual Patient Clinical Knowledge Base

Version: 0.3.0
Status: Draft prototype

## Purpose

Structured clinical and behavioural knowledge for
AI-powered virtual patient simulation in optometry.

## Contents

- 2 clinical conditions
- 2 personality axes
- 9 personality profiles
- 4 clinical configurations
- 36 virtual patient scenarios
- 6 dynamic behaviour rules
- 10 communication domains
- 41 evidence reference records
- 20 proposed assessment criteria
- 10 AI integration workflow steps

## Files

- clinical_knowledge.json: Main knowledge base
- clinical_knowledge_schema.json: JSON Schema
- blepharitis.json: Standalone condition record
- pterygium.json: Standalone condition record
- validation_report.json: Technical validation results
- README.md: Developer documentation

## Integration

1. Load clinical_knowledge.json.
2. Validate against clinical_knowledge_schema.json.
3. Select a scenario using scenario_id.
4. Load clinical and behavioural contexts.
5. Apply AI patient instructions.
6. Preserve assigned clinical facts.
7. Record the consultation transcript.
8. Apply the proposed communication assessment rubric.

## Data conventions

- null: Unknown or unavailable information.
- Empty assigned_symptoms list: No symptoms assigned
  to the synthetic patient.
- Synthetic content is not real patient data.
- Clinical facts must remain unchanged during simulation.

## Limitations

- Clinical expert validation is pending.
- Behavioural rules require expert review.
- Assessment criteria and scoring are not validated.
- AI runtime integration has not been tested.
- Compatibility with the team architecture is unconfirmed.
- Evidence review is preliminary.
- The prototype is not approved for clinical use.
- Standalone condition files contain condition records,
  not the complete simulation knowledge base.
````

## Knowledge base metadata

<!-- archive-data: clinical_knowledge.json#metadata -->

```json
{
  "project_name": "Virtual Patient Simulation",
  "version": "0.3.0",
  "language": "en",
  "development_status": "draft_prototype",
  "expert_validation_status": "pending_review",
  "approved_for_clinical_use": false,
  "total_conditions": 2,
  "total_personality_profiles": 9,
  "total_communication_domains": 10,
  "total_virtual_patient_scenarios": 36,
  "product_inventory": {
    "Source documents": 6,
    "Clinical conditions": 2,
    "Personality axes": 2,
    "Personality profiles": 9,
    "Clinical configurations": 4,
    "Virtual patient scenarios": 36,
    "Dynamic behaviour rules": 6,
    "Communication domains": 10,
    "Evidence records": 41,
    "Assessment criteria": 20,
    "AI integration workflow steps": 10,
    "Knowledge base sections": 14
  }
}
```

## Source inventory

<!-- archive-data: clinical_knowledge.json#sources -->

```json
[
  {
    "Source ID": "S001",
    "Filename": "Virtual Patient Personality Space.xlsx",
    "Source type": "Project-provided behavioural data",
    "Relevance": "High",
    "Evidence basis": "Not established",
    "Validation status": "Pending review",
    "Intended use": "Patient personality modelling"
  },
  {
    "Source ID": "S002",
    "Filename": "Blepharitis and Pterygium.docx",
    "Source type": "Project-provided clinical knowledge",
    "Relevance": "High",
    "Evidence basis": "Requires verification",
    "Validation status": "Pending clinical review",
    "Intended use": "Clinical knowledge structuring"
  },
  {
    "Source ID": "S003",
    "Filename": "2. DT 224.4 PEC2. Tutorial communication and management 2017. DED copy.pdf",
    "Source type": "Educational tutorial",
    "Relevance": "High",
    "Evidence basis": "Educational and referenced material",
    "Validation status": "Pending review",
    "Intended use": "Communication and patient management"
  },
  {
    "Source ID": "S004",
    "Filename": "Comms skills in optometry - Guide to communication.pdf",
    "Source type": "Communication guidance",
    "Relevance": "High",
    "Evidence basis": "Research-informed guidance",
    "Validation status": "Pending review",
    "Intended use": "Communication guidelines"
  },
  {
    "Source ID": "S005",
    "Filename": "Comms skills in optometry - Introduction and background.pdf",
    "Source type": "Research background",
    "Relevance": "High",
    "Evidence basis": "Research project findings",
    "Validation status": "Pending review",
    "Intended use": "Supporting research evidence"
  },
  {
    "Source ID": "S006",
    "Filename": "Comms skills in optometry - Skills development section.pdf",
    "Source type": "Skills development material",
    "Relevance": "High",
    "Evidence basis": "Research-informed educational material",
    "Validation status": "Pending review",
    "Intended use": "Assessment criteria and skills development"
  }
]
```

## Personality axes and behavioural indicators

<!-- archive-data: clinical_knowledge.json#personality_axes -->

```json
{
  "anxiety": {
    "low": {
      "description": "e.g. Symptoms can be discussed with them without triggering worries and panic.",
      "examples": null,
      "source_id": "S001",
      "validation_status": "pending_expert_review",
      "developed_description": "The patient generally remains calm when discussing symptoms, examination procedures and clinical findings.",
      "behavioural_indicators": {
        "emotional_response": "Generally calm with minimal visible distress.",
        "symptom_discussion": "Discusses symptoms without excessive worry.",
        "reassurance_response": "Generally accepts clear and appropriate explanations.",
        "test_related_behaviour": "Remains relatively relaxed during examination."
      },
      "synthetic_dialogue_examples": [
        {
          "clinician": "I can see some redness around your eyelids.",
          "patient": "I noticed that recently. What might be causing it?"
        },
        {
          "clinician": "I would like to examine your eyes more closely.",
          "patient": "Okay. What does the examination involve?"
        }
      ],
      "evidence_references": [
        "E016",
        "E025"
      ],
      "content_origin": "evidence_informed_synthetic_proposal"
    },
    "moderate": {
      "description": null,
      "examples": null,
      "source_id": "S001",
      "validation_status": "pending_expert_review",
      "developed_description": "The patient expresses noticeable concern about symptoms, examination procedures or potential clinical findings. Clear explanations and appropriate reassurance may reduce anxiety.",
      "behavioural_indicators": {
        "emotional_response": "Shows noticeable but manageable worry.",
        "symptom_discussion": "Asks about possible causes, seriousness and effects on vision.",
        "reassurance_response": "May become calmer following clear explanations and appropriate reassurance.",
        "test_related_behaviour": "May express nervousness or uncertainty before unfamiliar tests."
      },
      "synthetic_dialogue_examples": [
        {
          "clinician": "There is a small growth on the surface of your eye.",
          "patient": "Should I be worried? Could it affect my vision?"
        },
        {
          "clinician": "I would like to perform another examination.",
          "patient": "I'm a little nervous. Could you explain what will happen?"
        }
      ],
      "evidence_references": [
        "E016",
        "E025",
        "E030",
        "E057"
      ],
      "content_origin": "evidence_informed_synthetic_proposal"
    },
    "high": {
      "description": "e.g. Aany mention of symptom or abnormality makes them anxious and worried. It would affect their responses after that, and......",
      "examples": "e.g. 1. Doctor: Let me run this test as I am suspisious of glocoma\n1. Patient: Oh my god. Am I going to lose my sight! Please hep me doctor\n\n2. Doctor: \n2. Patient:\n",
      "source_id": "S001",
      "validation_status": "pending_expert_review",
      "developed_description": "The patient may experience substantial anxiety when discussing symptoms, unfamiliar examinations or abnormal clinical findings. Anxiety may affect attention and subsequent communication.",
      "behavioural_indicators": {
        "emotional_response": "May express substantial worry, fear or distress.",
        "symptom_discussion": "May repeatedly express concern about serious disease or potential vision loss.",
        "reassurance_response": "May require repeated explanations, emotional acknowledgement and time to process information.",
        "test_related_behaviour": "Anxiety may interfere with concentration or confidence during unfamiliar tests."
      },
      "synthetic_dialogue_examples": [
        {
          "clinician": "I have noticed a change on the surface of your eye.",
          "patient": "Is it something serious? Am I going to lose my sight?"
        },
        {
          "clinician": "I would like to examine your eye using a slit lamp.",
          "patient": "I'm really worried. Why do I need another test?"
        }
      ],
      "evidence_references": [
        "E001",
        "E016",
        "E025",
        "E030",
        "E057"
      ],
      "content_origin": "evidence_informed_synthetic_proposal"
    }
  },
  "cooperation": {
    "low": {
      "description": null,
      "examples": null,
      "source_id": "S001",
      "validation_status": "pending_expert_review",
      "developed_description": "The patient demonstrates limited engagement during the consultation and may require additional encouragement, explanation and time.",
      "behavioural_indicators": {
        "information_sharing": "Provides brief or limited information unless prompted.",
        "participation": "May hesitate to participate in examination procedures.",
        "response_to_instructions": "May require repeated instructions or additional clarification.",
        "communication_engagement": "May provide short responses and initiate limited conversation."
      },
      "synthetic_dialogue_examples": [
        {
          "clinician": "When did you first notice the redness?",
          "patient": "I don't really remember."
        },
        {
          "clinician": "Could you place your chin on the chin rest?",
          "patient": "I'd rather wait a moment."
        }
      ],
      "evidence_references": [
        "E007",
        "E033",
        "E034"
      ],
      "content_origin": "evidence_informed_synthetic_proposal"
    },
    "moderate": {
      "description": null,
      "examples": null,
      "source_id": "S001",
      "validation_status": "pending_expert_review",
      "developed_description": "The patient generally participates in the consultation but may require occasional clarification, encouragement or guidance.",
      "behavioural_indicators": {
        "information_sharing": "Provides relevant information when asked and may require follow-up questions.",
        "participation": "Generally participates after receiving appropriate explanations.",
        "response_to_instructions": "Follows understood instructions but may occasionally request clarification.",
        "communication_engagement": "Engages in conversation and responds to relevant clinical questions."
      },
      "synthetic_dialogue_examples": [
        {
          "clinician": "Have you experienced any eye irritation?",
          "patient": "Sometimes, especially in the morning."
        },
        {
          "clinician": "Please look straight ahead.",
          "patient": "Like this? Is that the right position?"
        }
      ],
      "evidence_references": [
        "E007",
        "E034",
        "E045"
      ],
      "content_origin": "evidence_informed_synthetic_proposal"
    },
    "high": {
      "description": null,
      "examples": null,
      "source_id": "S001",
      "validation_status": "pending_expert_review",
      "developed_description": "The patient actively engages in the consultation, shares relevant information and participates in agreed examination procedures.",
      "behavioural_indicators": {
        "information_sharing": "Readily provides relevant symptom and medical history information.",
        "participation": "Actively participates in agreed examination procedures.",
        "response_to_instructions": "Generally follows understood and agreed instructions.",
        "communication_engagement": "Actively engages in discussion, asks relevant questions and communicates preferences."
      },
      "synthetic_dialogue_examples": [
        {
          "clinician": "Could you describe your symptoms?",
          "patient": "My eyelids have been red for about a week, and I notice flakes in the morning."
        },
        {
          "clinician": "I would like to examine your eyes.",
          "patient": "Of course. Please let me know what I need to do."
        }
      ],
      "evidence_references": [
        "E007",
        "E034",
        "E045"
      ],
      "content_origin": "evidence_informed_synthetic_proposal"
    }
  }
}
```

## Nine combined personality profiles

<!-- archive-data: clinical_knowledge.json#personality_profiles -->

```json
[
  {
    "profile_id": "VP001",
    "profile_name": "Low anxiety - Low cooperation",
    "anxiety_level": "low",
    "cooperation_level": "low",
    "anxiety_description": "The patient generally remains calm when discussing symptoms, examination procedures and clinical findings.",
    "cooperation_description": "The patient demonstrates limited engagement during the consultation and may require additional encouragement, explanation and time.",
    "content_origin": "synthetic_simulation_configuration",
    "validation_status": "pending_expert_review"
  },
  {
    "profile_id": "VP002",
    "profile_name": "Low anxiety - Moderate cooperation",
    "anxiety_level": "low",
    "cooperation_level": "moderate",
    "anxiety_description": "The patient generally remains calm when discussing symptoms, examination procedures and clinical findings.",
    "cooperation_description": "The patient generally participates in the consultation but may require occasional clarification, encouragement or guidance.",
    "content_origin": "synthetic_simulation_configuration",
    "validation_status": "pending_expert_review"
  },
  {
    "profile_id": "VP003",
    "profile_name": "Low anxiety - High cooperation",
    "anxiety_level": "low",
    "cooperation_level": "high",
    "anxiety_description": "The patient generally remains calm when discussing symptoms, examination procedures and clinical findings.",
    "cooperation_description": "The patient actively engages in the consultation, shares relevant information and participates in agreed examination procedures.",
    "content_origin": "synthetic_simulation_configuration",
    "validation_status": "pending_expert_review"
  },
  {
    "profile_id": "VP004",
    "profile_name": "Moderate anxiety - Low cooperation",
    "anxiety_level": "moderate",
    "cooperation_level": "low",
    "anxiety_description": "The patient expresses noticeable concern about symptoms, examination procedures or potential clinical findings. Clear explanations and appropriate reassurance may reduce anxiety.",
    "cooperation_description": "The patient demonstrates limited engagement during the consultation and may require additional encouragement, explanation and time.",
    "content_origin": "synthetic_simulation_configuration",
    "validation_status": "pending_expert_review"
  },
  {
    "profile_id": "VP005",
    "profile_name": "Moderate anxiety - Moderate cooperation",
    "anxiety_level": "moderate",
    "cooperation_level": "moderate",
    "anxiety_description": "The patient expresses noticeable concern about symptoms, examination procedures or potential clinical findings. Clear explanations and appropriate reassurance may reduce anxiety.",
    "cooperation_description": "The patient generally participates in the consultation but may require occasional clarification, encouragement or guidance.",
    "content_origin": "synthetic_simulation_configuration",
    "validation_status": "pending_expert_review"
  },
  {
    "profile_id": "VP006",
    "profile_name": "Moderate anxiety - High cooperation",
    "anxiety_level": "moderate",
    "cooperation_level": "high",
    "anxiety_description": "The patient expresses noticeable concern about symptoms, examination procedures or potential clinical findings. Clear explanations and appropriate reassurance may reduce anxiety.",
    "cooperation_description": "The patient actively engages in the consultation, shares relevant information and participates in agreed examination procedures.",
    "content_origin": "synthetic_simulation_configuration",
    "validation_status": "pending_expert_review"
  },
  {
    "profile_id": "VP007",
    "profile_name": "High anxiety - Low cooperation",
    "anxiety_level": "high",
    "cooperation_level": "low",
    "anxiety_description": "The patient may experience substantial anxiety when discussing symptoms, unfamiliar examinations or abnormal clinical findings. Anxiety may affect attention and subsequent communication.",
    "cooperation_description": "The patient demonstrates limited engagement during the consultation and may require additional encouragement, explanation and time.",
    "content_origin": "synthetic_simulation_configuration",
    "validation_status": "pending_expert_review"
  },
  {
    "profile_id": "VP008",
    "profile_name": "High anxiety - Moderate cooperation",
    "anxiety_level": "high",
    "cooperation_level": "moderate",
    "anxiety_description": "The patient may experience substantial anxiety when discussing symptoms, unfamiliar examinations or abnormal clinical findings. Anxiety may affect attention and subsequent communication.",
    "cooperation_description": "The patient generally participates in the consultation but may require occasional clarification, encouragement or guidance.",
    "content_origin": "synthetic_simulation_configuration",
    "validation_status": "pending_expert_review"
  },
  {
    "profile_id": "VP009",
    "profile_name": "High anxiety - High cooperation",
    "anxiety_level": "high",
    "cooperation_level": "high",
    "anxiety_description": "The patient may experience substantial anxiety when discussing symptoms, unfamiliar examinations or abnormal clinical findings. Anxiety may affect attention and subsequent communication.",
    "cooperation_description": "The patient actively engages in the consultation, shares relevant information and participates in agreed examination procedures.",
    "content_origin": "synthetic_simulation_configuration",
    "validation_status": "pending_expert_review"
  }
]
```

## Simulation and integration rules

<!-- archive-data: clinical_knowledge.json#simulation_rules -->

```json
{
  "clinical": {
    "preserve_clinical_facts": true,
    "allow_unsupported_clinical_assumptions": false,
    "allow_unverified_probability_sampling": false,
    "require_clinical_validation": true,
    "rules": [
      "Use clinical information from the assigned condition.",
      "Do not invent missing clinical information.",
      "Distinguish patient-reported symptoms from clinician-observed signs.",
      "Maintain consistency with the assigned clinical severity grade where available.",
      "Do not use unverified percentages as simulation probabilities.",
      "Do not change clinical facts based on patient personality.",
      "Do not interpret missing information as the absence of a clinical feature.",
      "Do not treat unvalidated management information as an approved clinical protocol."
    ]
  },
  "personality": {
    "axis_independence": true,
    "rules": [
      "Anxiety and cooperation must be modelled as separate behavioural dimensions.",
      "High anxiety does not automatically imply low cooperation.",
      "Low anxiety does not automatically imply high cooperation.",
      "Personality must not alter the underlying clinical facts of the patient case.",
      "Patient questions, preferences and refusal must be respected.",
      "Behaviour may respond to clinician communication without changing the underlying clinical condition.",
      "Communication difficulties must not automatically be interpreted as low cooperation."
    ]
  },
  "personality_clinical_integration": {
    "anxiety": {
      "low": {
        "symptom_expression": "Generally calm and factual",
        "concern_expression": "May express limited worry",
        "reassurance_response": "May accept clear explanations",
        "examination_behaviour": "May remain relaxed"
      },
      "moderate": {
        "symptom_expression": "May describe symptoms with concern",
        "concern_expression": "May ask about possible consequences",
        "reassurance_response": "May request additional explanations",
        "examination_behaviour": "May show occasional nervousness"
      },
      "high": {
        "symptom_expression": "May express symptoms with heightened concern",
        "concern_expression": "May fear serious consequences",
        "reassurance_response": "May require repeated explanations",
        "examination_behaviour": "May experience test-related anxiety"
      }
    },
    "cooperation": {
      "low": {
        "information_sharing": "May provide limited information",
        "participation": "May show hesitation",
        "instruction_response": "May require additional guidance",
        "communication_engagement": "May provide brief responses"
      },
      "moderate": {
        "information_sharing": "Generally shares relevant information",
        "participation": "Generally participates",
        "instruction_response": "May request occasional clarification",
        "communication_engagement": "Responds with variable engagement"
      },
      "high": {
        "information_sharing": "May provide detailed relevant information",
        "participation": "May actively participate",
        "instruction_response": "May engage readily with agreed instructions",
        "communication_engagement": "May actively communicate preferences"
      }
    },
    "clinical_constraints": {
      "preserve_condition": true,
      "preserve_severity": true,
      "preserve_symptoms": true,
      "preserve_clinical_signs": true,
      "allow_invented_symptoms": false,
      "allow_invented_diagnoses": false,
      "allow_personality_based_severity_changes": false,
      "allow_deterministic_behaviour": false,
      "respect_patient_autonomy": true,
      "classify_refusal_as_low_cooperation": false
    },
    "content_origin": "proposed_simulation_rules",
    "validation_status": "pending_expert_review"
  }
}
```

## Dynamic behaviour proposals

<!-- archive-data: clinical_knowledge.json#dynamic_behaviour -->

```json
{
  "rules": {
    "empathy": {
      "anxiety": "may_decrease",
      "engagement": "may_increase",
      "trust": "may_increase",
      "communication_domain": "COM004",
      "content_origin": "proposed_simulation_rule",
      "transition_probability": null,
      "validation_status": "pending_expert_review"
    },
    "clear_explanation": {
      "anxiety": "may_decrease",
      "engagement": "may_increase",
      "trust": "may_increase",
      "communication_domain": "COM007",
      "content_origin": "proposed_simulation_rule",
      "transition_probability": null,
      "validation_status": "pending_expert_review"
    },
    "active_listening": {
      "anxiety": "may_decrease",
      "engagement": "may_increase",
      "trust": "may_increase",
      "communication_domain": "COM003",
      "content_origin": "proposed_simulation_rule",
      "transition_probability": null,
      "validation_status": "pending_expert_review"
    },
    "dismissive_communication": {
      "anxiety": "may_increase",
      "engagement": "may_decrease",
      "trust": "may_decrease",
      "communication_domain": "COM004",
      "content_origin": "proposed_simulation_rule",
      "transition_probability": null,
      "validation_status": "pending_expert_review"
    },
    "unexplained_medical_jargon": {
      "anxiety": "may_increase",
      "engagement": "may_decrease",
      "trust": "uncertain",
      "communication_domain": "COM007",
      "content_origin": "proposed_simulation_rule",
      "transition_probability": null,
      "validation_status": "pending_expert_review"
    },
    "respecting_patient_autonomy": {
      "anxiety": "uncertain",
      "engagement": "may_increase",
      "trust": "may_increase",
      "communication_domain": "COM008",
      "content_origin": "proposed_simulation_rule",
      "transition_probability": null,
      "validation_status": "pending_expert_review"
    }
  },
  "constraints": {
    "preserve_baseline_personality": true,
    "preserve_clinical_facts": true,
    "allow_temporary_state_changes": true,
    "allow_deterministic_transitions": false,
    "allow_unverified_probabilities": false,
    "respect_patient_autonomy": true,
    "interpret_refusal_as_low_cooperation": false
  },
  "content_origin": "proposed_simulation_model",
  "validation_status": "pending_expert_review",
  "runtime_status": "not_implemented"
}
```

## Communication knowledge

<!-- archive-data: clinical_knowledge.json#communication_knowledge -->

```json
{
  "COM001": {
    "domain_id": "COM001",
    "domain_name": "Opening consultation",
    "description": "Initiating the consultation through preparation, personalised greetings and appropriate communication.",
    "objectives": [
      "Establish initial rapport",
      "Create a comfortable consultation environment",
      "Adapt greetings to individual patient needs",
      "Encourage initial patient engagement"
    ],
    "recommended_behaviours": [
      {
        "behaviour": "Review available patient information, prepare equipment in advance, greet the patient personally, maintain appropriate eye contact and adapt the opening question to the reason for the visit.",
        "evidence_id": "CE067",
        "source_id": "S004",
        "page": 4,
        "relevance": "High",
        "content_origin": "reviewed_evidence_summary",
        "validation_status": "pending_expert_review"
      },
      {
        "behaviour": "Consider the patient's circumstances when selecting an appropriate greeting and opening question.",
        "evidence_id": "CE283",
        "source_id": "S006",
        "page": 5,
        "relevance": "Medium",
        "content_origin": "reviewed_evidence_summary",
        "validation_status": "pending_expert_review"
      }
    ],
    "behaviours_to_avoid": [
      {
        "behaviour": "Unnecessary preparation during the consultation and physical positioning that limits opportunities for eye contact.",
        "evidence_id": "CE067",
        "source_id": "S004",
        "page": 4,
        "relevance": "High",
        "content_origin": "reviewed_evidence_summary",
        "validation_status": "pending_expert_review"
      }
    ],
    "patient_response_patterns": [
      {
        "response_pattern": "Patients may appear nervous or distressed, or engage in extended small talk.",
        "evidence_id": "CE067",
        "source_id": "S004",
        "page": 4,
        "relevance": "High",
        "evidence_limitation": "Practical communication guidance without quantified patient response probabilities.",
        "response_type": "potential_response",
        "probability": null,
        "content_origin": "reviewed_evidence_summary",
        "validation_status": "pending_expert_review"
      },
      {
        "response_pattern": "Illustrative scenarios include anxiety, uncertainty, distraction, shyness and extended conversation.",
        "evidence_id": "CE283",
        "source_id": "S006",
        "page": 5,
        "relevance": "Medium",
        "evidence_limitation": "Educational reflection scenarios rather than validated patient response patterns. Specific solutions are not provided.",
        "response_type": "potential_response",
        "probability": null,
        "content_origin": "reviewed_evidence_summary",
        "validation_status": "pending_expert_review"
      }
    ],
    "synthetic_dialogue_examples": [
      {
        "clinician": "Hello, please take a seat. How can I help you today?",
        "patient": "Thank you. I have noticed something unusual about my eyes.",
        "evidence_ids": [
          "CE067"
        ],
        "dialogue_id": "DLG001",
        "domain_id": "COM001",
        "content_origin": "evidence_informed_synthetic_example",
        "is_synthetic": true,
        "is_real_patient_data": false,
        "validation_status": "pending_expert_review"
      },
      {
        "clinician": "Is there anything I can do to make you more comfortable before we begin?",
        "patient": "I am a little nervous, so explaining what will happen would help.",
        "evidence_ids": [
          "CE283"
        ],
        "dialogue_id": "DLG002",
        "domain_id": "COM001",
        "content_origin": "evidence_informed_synthetic_example",
        "is_synthetic": true,
        "is_real_patient_data": false,
        "validation_status": "pending_expert_review"
      }
    ],
    "personality_considerations": {
      "applicable_axes": [
        "anxiety",
        "cooperation"
      ],
      "adapt_to_patient_personality": true,
      "preserve_clinical_facts": true,
      "allow_deterministic_responses": false,
      "respect_patient_preferences": true,
      "content_origin": "proposed_simulation_rules",
      "validation_status": "pending_expert_review"
    },
    "source_references": [
      {
        "evidence_id": "CE067",
        "source_id": "S004",
        "filename": "Comms skills in optometry - Guide to communication.pdf",
        "page": 4,
        "relevance": "High"
      },
      {
        "evidence_id": "CE283",
        "source_id": "S006",
        "filename": "Comms skills in optometry - Skills development section.pdf",
        "page": 5,
        "relevance": "Medium"
      }
    ],
    "data_limitations": [
      {
        "evidence_id": "CE067",
        "limitation": "Practical communication guidance without quantified patient response probabilities."
      },
      {
        "evidence_id": "CE283",
        "limitation": "Educational reflection scenarios rather than validated patient response patterns. Specific solutions are not provided."
      }
    ],
    "validation_status": "pending_expert_review"
  },
  "COM002": {
    "domain_id": "COM002",
    "domain_name": "History taking",
    "description": "Gathering relevant patient information through open questions, follow-up questions and clarification.",
    "objectives": [
      "Identify presenting symptoms",
      "Explore patient concerns",
      "Encourage relevant information disclosure",
      "Clarify incomplete or uncertain information"
    ],
    "recommended_behaviours": [
      {
        "behaviour": "Ask patients what they notice or feel, explore changes and concerns, use follow-up questions and allow appropriate silence.",
        "evidence_id": "CE079",
        "source_id": "S004",
        "page": 7,
        "relevance": "High",
        "content_origin": "reviewed_evidence_summary",
        "validation_status": "pending_expert_review"
      },
      {
        "behaviour": "Build follow-up questions on previous patient responses, ask relevant specific questions and explore additional information provided by the patient.",
        "evidence_id": "CE083",
        "source_id": "S004",
        "page": 8,
        "relevance": "High",
        "content_origin": "reviewed_evidence_summary",
        "validation_status": "pending_expert_review"
      },
      {
        "behaviour": "Use appropriate open questions, maintain appropriate eye contact, allow patients time to speak and ask clarification questions.",
        "evidence_id": "CE173",
        "source_id": "S004",
        "page": 30,
        "relevance": "High",
        "content_origin": "reviewed_evidence_summary",
        "validation_status": "pending_expert_review"
      }
    ],
    "behaviours_to_avoid": [
      {
        "behaviour": "Questions that imply patients attending routine examinations should not have new symptoms or concerns.",
        "evidence_id": "CE079",
        "source_id": "S004",
        "page": 7,
        "relevance": "High",
        "content_origin": "reviewed_evidence_summary",
        "validation_status": "pending_expert_review"
      },
      {
        "behaviour": "Restricting the consultation to predefined questions without considering additional patient concerns.",
        "evidence_id": "CE083",
        "source_id": "S004",
        "page": 8,
        "relevance": "High",
        "content_origin": "reviewed_evidence_summary",
        "validation_status": "pending_expert_review"
      },
      {
        "behaviour": "Over-reliance on restrictive closed questions and unnecessary interruption of relevant patient responses.",
        "evidence_id": "CE173",
        "source_id": "S004",
        "page": 30,
        "relevance": "High",
        "content_origin": "reviewed_evidence_summary",
        "validation_status": "pending_expert_review"
      }
    ],
    "patient_response_patterns": [
      {
        "response_pattern": "Patients may minimise symptoms, express uncertainty, initially deny problems or report relevant symptoms later.",
        "evidence_id": "CE079",
        "source_id": "S004",
        "page": 7,
        "relevance": "High",
        "evidence_limitation": "Observed communication patterns do not establish symptom-reporting probabilities or validated personality classifications.",
        "response_type": "potential_response",
        "probability": null,
        "content_origin": "reviewed_evidence_summary",
        "validation_status": "pending_expert_review"
      },
      {
        "response_pattern": "Patients may provide information beyond the scope of a yes-or-no question or introduce concerns not explicitly requested.",
        "evidence_id": "CE083",
        "source_id": "S004",
        "page": 8,
        "relevance": "High",
        "evidence_limitation": "Consultation transcript examples do not establish universal patient response rules.",
        "response_type": "potential_response",
        "probability": null,
        "content_origin": "reviewed_evidence_summary",
        "validation_status": "pending_expert_review"
      },
      {
        "response_pattern": "Patients may provide extended answers, delay reporting important information or disclose additional symptoms near the end of the consultation.",
        "evidence_id": "CE173",
        "source_id": "S004",
        "page": 30,
        "relevance": "High",
        "evidence_limitation": "Communication guidance and research observations without quantified response probabilities.",
        "response_type": "potential_response",
        "probability": null,
        "content_origin": "reviewed_evidence_summary",
        "validation_status": "pending_expert_review"
      }
    ],
    "synthetic_dialogue_examples": [
      {
        "clinician": "Can you tell me more about what you have noticed?",
        "patient": "My eyes sometimes feel uncomfortable, but I was not sure if it was important.",
        "evidence_ids": [
          "CE079",
          "CE173"
        ],
        "dialogue_id": "DLG003",
        "domain_id": "COM002",
        "content_origin": "evidence_informed_synthetic_example",
        "is_synthetic": true,
        "is_real_patient_data": false,
        "validation_status": "pending_expert_review"
      },
      {
        "clinician": "When did you first notice this, and does anything make it worse?",
        "patient": "I first noticed it recently. It seems worse on some days.",
        "evidence_ids": [
          "CE083"
        ],
        "dialogue_id": "DLG004",
        "domain_id": "COM002",
        "content_origin": "evidence_informed_synthetic_example",
        "is_synthetic": true,
        "is_real_patient_data": false,
        "validation_status": "pending_expert_review"
      }
    ],
    "personality_considerations": {
      "applicable_axes": [
        "anxiety",
        "cooperation"
      ],
      "adapt_to_patient_personality": true,
      "preserve_clinical_facts": true,
      "allow_deterministic_responses": false,
      "respect_patient_preferences": true,
      "content_origin": "proposed_simulation_rules",
      "validation_status": "pending_expert_review"
    },
    "source_references": [
      {
        "evidence_id": "CE079",
        "source_id": "S004",
        "filename": "Comms skills in optometry - Guide to communication.pdf",
        "page": 7,
        "relevance": "High"
      },
      {
        "evidence_id": "CE083",
        "source_id": "S004",
        "filename": "Comms skills in optometry - Guide to communication.pdf",
        "page": 8,
        "relevance": "High"
      },
      {
        "evidence_id": "CE173",
        "source_id": "S004",
        "filename": "Comms skills in optometry - Guide to communication.pdf",
        "page": 30,
        "relevance": "High"
      }
    ],
    "data_limitations": [
      {
        "evidence_id": "CE079",
        "limitation": "Observed communication patterns do not establish symptom-reporting probabilities or validated personality classifications."
      },
      {
        "evidence_id": "CE083",
        "limitation": "Consultation transcript examples do not establish universal patient response rules."
      },
      {
        "evidence_id": "CE173",
        "limitation": "Communication guidance and research observations without quantified response probabilities."
      }
    ],
    "validation_status": "pending_expert_review"
  },
  "COM003": {
    "domain_id": "COM003",
    "domain_name": "Active listening",
    "description": "Attending to patient statements through active listening, acknowledgement and clarification.",
    "objectives": [
      "Understand the patient perspective",
      "Demonstrate attention to patient statements",
      "Confirm understanding of reported information",
      "Adapt questions to patient responses"
    ],
    "recommended_behaviours": [
      {
        "behaviour": "Listen actively, summarise information, use accessible language and communicate information in manageable sections.",
        "evidence_id": "CE006",
        "source_id": "S003",
        "page": 12,
        "relevance": "Medium",
        "content_origin": "reviewed_evidence_summary",
        "validation_status": "pending_expert_review"
      },
      {
        "behaviour": "Maintain appropriate eye contact, choose suitable moments for note-taking, confirm patient statements through reformulation and adapt subsequent questions to the information provided.",
        "evidence_id": "CE014",
        "source_id": "S003",
        "page": 18,
        "relevance": "High",
        "content_origin": "reviewed_evidence_summary",
        "validation_status": "pending_expert_review"
      },
      {
        "behaviour": "Personalise communication, encourage patients to express concerns, acknowledge their statements and explain how their concerns will be addressed.",
        "evidence_id": "CE016",
        "source_id": "S003",
        "page": 21,
        "relevance": "High",
        "content_origin": "reviewed_evidence_summary",
        "validation_status": "pending_expert_review"
      }
    ],
    "behaviours_to_avoid": [
      {
        "behaviour": "Unnecessary jargon and presenting too much information at once.",
        "evidence_id": "CE006",
        "source_id": "S003",
        "page": 12,
        "relevance": "Medium",
        "content_origin": "reviewed_evidence_summary",
        "validation_status": "pending_expert_review"
      },
      {
        "behaviour": "Inappropriate interruption of eye contact during note-taking and failure to adapt questions to patient responses.",
        "evidence_id": "CE014",
        "source_id": "S003",
        "page": 18,
        "relevance": "High",
        "content_origin": "reviewed_evidence_summary",
        "validation_status": "pending_expert_review"
      },
      {
        "behaviour": "Ignoring patient concerns, overlooking individual communication needs or directing communication exclusively towards a carer when the patient can participate.",
        "evidence_id": "CE016",
        "source_id": "S003",
        "page": 21,
        "relevance": "High",
        "content_origin": "reviewed_evidence_summary",
        "validation_status": "pending_expert_review"
      }
    ],
    "patient_response_patterns": [],
    "synthetic_dialogue_examples": [
      {
        "clinician": "So the discomfort is affecting your daily activities. Have I understood correctly?",
        "patient": "Yes, that is what concerns me most.",
        "evidence_ids": [
          "CE014"
        ],
        "dialogue_id": "DLG005",
        "domain_id": "COM003",
        "content_origin": "evidence_informed_synthetic_example",
        "is_synthetic": true,
        "is_real_patient_data": false,
        "validation_status": "pending_expert_review"
      },
      {
        "clinician": "I understand. Is there anything else you would like to tell me?",
        "patient": "Actually, there is another concern I wanted to mention.",
        "evidence_ids": [
          "CE006",
          "CE016"
        ],
        "dialogue_id": "DLG006",
        "domain_id": "COM003",
        "content_origin": "evidence_informed_synthetic_example",
        "is_synthetic": true,
        "is_real_patient_data": false,
        "validation_status": "pending_expert_review"
      }
    ],
    "personality_considerations": {
      "applicable_axes": [
        "anxiety",
        "cooperation"
      ],
      "adapt_to_patient_personality": true,
      "preserve_clinical_facts": true,
      "allow_deterministic_responses": false,
      "respect_patient_preferences": true,
      "content_origin": "proposed_simulation_rules",
      "validation_status": "pending_expert_review"
    },
    "source_references": [
      {
        "evidence_id": "CE006",
        "source_id": "S003",
        "filename": "2. DT 224.4 PEC2. Tutorial communication and management 2017. DED copy.pdf",
        "page": 12,
        "relevance": "Medium"
      },
      {
        "evidence_id": "CE014",
        "source_id": "S003",
        "filename": "2. DT 224.4 PEC2. Tutorial communication and management 2017. DED copy.pdf",
        "page": 18,
        "relevance": "High"
      },
      {
        "evidence_id": "CE016",
        "source_id": "S003",
        "filename": "2. DT 224.4 PEC2. Tutorial communication and management 2017. DED copy.pdf",
        "page": 21,
        "relevance": "High"
      }
    ],
    "data_limitations": [
      {
        "evidence_id": "CE006",
        "limitation": "Educational overview without detailed patient response observations or quantitative outcome measures."
      },
      {
        "evidence_id": "CE014",
        "limitation": "Practical educational guidance without quantified patient response patterns or validated behavioural thresholds."
      },
      {
        "evidence_id": "CE016",
        "limitation": "Educational recommendations without directly observed patient responses or validated personality classifications."
      }
    ],
    "validation_status": "pending_expert_review"
  },
  "COM004": {
    "domain_id": "COM004",
    "domain_name": "Empathy and rapport",
    "description": "Developing a respectful and supportive clinician-patient relationship.",
    "objectives": [
      "Acknowledge patient emotions",
      "Establish rapport",
      "Encourage patient trust",
      "Respect individual patient circumstances"
    ],
    "recommended_behaviours": [
      {
        "behaviour": "Display empathy, encourage patients to express concerns, attend to patient anxiety, explain diagnoses and treatment recommendations and invite participation in treatment discussions.",
        "evidence_id": "CE046",
        "source_id": "S003",
        "page": 35,
        "relevance": "High",
        "content_origin": "reviewed_evidence_summary",
        "validation_status": "pending_expert_review"
      },
      {
        "behaviour": "Acknowledge patient concerns, relate treatment explanations to patient experiences, check understanding, invite patient perspectives and explore potential barriers to adherence.",
        "evidence_id": "CE166",
        "source_id": "S004",
        "page": 29,
        "relevance": "High",
        "content_origin": "reviewed_evidence_summary",
        "validation_status": "pending_expert_review"
      },
      {
        "behaviour": "Invite further patient questions, address remaining concerns, explain follow-up plans and provide a personalised handover.",
        "evidence_id": "CE178",
        "source_id": "S004",
        "page": 31,
        "relevance": "High",
        "content_origin": "reviewed_evidence_summary",
        "validation_status": "pending_expert_review"
      }
    ],
    "behaviours_to_avoid": [
      {
        "behaviour": "One-sided treatment explanations that do not allow patients to express concerns or participate in discussion.",
        "evidence_id": "CE166",
        "source_id": "S004",
        "page": 29,
        "relevance": "High",
        "content_origin": "reviewed_evidence_summary",
        "validation_status": "pending_expert_review"
      },
      {
        "behaviour": "Hurried or impersonal consultation endings and inadequate opportunities for patients to raise remaining concerns.",
        "evidence_id": "CE178",
        "source_id": "S004",
        "page": 31,
        "relevance": "High",
        "content_origin": "reviewed_evidence_summary",
        "validation_status": "pending_expert_review"
      }
    ],
    "patient_response_patterns": [
      {
        "response_pattern": "Patients may express concerns about treatment cost, side effects or difficulties understanding and remembering treatment information.",
        "evidence_id": "CE166",
        "source_id": "S004",
        "page": 29,
        "relevance": "High",
        "evidence_limitation": "Communication guidance and practitioner perspectives without quantified relationships between empathy, trust and adherence.",
        "response_type": "potential_response",
        "probability": null,
        "content_origin": "reviewed_evidence_summary",
        "validation_status": "pending_expert_review"
      }
    ],
    "synthetic_dialogue_examples": [
      {
        "clinician": "I understand why this situation might be worrying for you.",
        "patient": "Thank you for taking my concerns seriously.",
        "evidence_ids": [
          "CE046",
          "CE166"
        ],
        "dialogue_id": "DLG007",
        "domain_id": "COM004",
        "content_origin": "evidence_informed_synthetic_example",
        "is_synthetic": true,
        "is_real_patient_data": false,
        "validation_status": "pending_expert_review"
      },
      {
        "clinician": "I would like to understand what matters most to you.",
        "patient": "I want to understand what is happening and what I can do about it.",
        "evidence_ids": [
          "CE166",
          "CE178"
        ],
        "dialogue_id": "DLG008",
        "domain_id": "COM004",
        "content_origin": "evidence_informed_synthetic_example",
        "is_synthetic": true,
        "is_real_patient_data": false,
        "validation_status": "pending_expert_review"
      }
    ],
    "personality_considerations": {
      "applicable_axes": [
        "anxiety",
        "cooperation"
      ],
      "adapt_to_patient_personality": true,
      "preserve_clinical_facts": true,
      "allow_deterministic_responses": false,
      "respect_patient_preferences": true,
      "content_origin": "proposed_simulation_rules",
      "validation_status": "pending_expert_review"
    },
    "source_references": [
      {
        "evidence_id": "CE046",
        "source_id": "S003",
        "filename": "2. DT 224.4 PEC2. Tutorial communication and management 2017. DED copy.pdf",
        "page": 35,
        "relevance": "High"
      },
      {
        "evidence_id": "CE166",
        "source_id": "S004",
        "filename": "Comms skills in optometry - Guide to communication.pdf",
        "page": 29,
        "relevance": "High"
      },
      {
        "evidence_id": "CE178",
        "source_id": "S004",
        "filename": "Comms skills in optometry - Guide to communication.pdf",
        "page": 31,
        "relevance": "High"
      }
    ],
    "data_limitations": [
      {
        "evidence_id": "CE046",
        "limitation": "Educational guidance derived from the communication portfolio. It overlaps with CE166 and should not be treated as independent supporting evidence."
      },
      {
        "evidence_id": "CE166",
        "limitation": "Communication guidance and practitioner perspectives without quantified relationships between empathy, trust and adherence."
      },
      {
        "evidence_id": "CE178",
        "limitation": "Practical recommendations focused on consultation closure and continuity of care without quantified patient response outcomes."
      }
    ],
    "validation_status": "pending_expert_review"
  },
  "COM005": {
    "domain_id": "COM005",
    "domain_name": "Patient concerns and anxiety",
    "description": "Recognising and responding appropriately to patient concerns, anxiety and vulnerability.",
    "objectives": [
      "Identify patient concerns",
      "Recognise anxiety-related communication needs",
      "Avoid unnecessary performance-related pressure",
      "Provide appropriate emotional support"
    ],
    "recommended_behaviours": [
      {
        "behaviour": "Encourage patients to express concerns, acknowledge their worries, personalise communication, explain planned actions and accommodate individual needs.",
        "evidence_id": "CE107",
        "source_id": "S004",
        "page": 15,
        "relevance": "High",
        "content_origin": "reviewed_evidence_summary",
        "validation_status": "pending_expert_review"
      },
      {
        "behaviour": "Use supportive instructions, acknowledge task difficulty, provide appropriate encouragement and explain examination findings when appropriate.",
        "evidence_id": "CE123",
        "source_id": "S004",
        "page": 19,
        "relevance": "High",
        "content_origin": "reviewed_evidence_summary",
        "validation_status": "pending_expert_review"
      },
      {
        "behaviour": "Use non-judgemental language, acknowledge that patients may be unable to complete a visual task and avoid implying that successful performance is expected.",
        "evidence_id": "CE133",
        "source_id": "S004",
        "page": 22,
        "relevance": "High",
        "content_origin": "reviewed_evidence_summary",
        "validation_status": "pending_expert_review"
      }
    ],
    "behaviours_to_avoid": [
      {
        "behaviour": "Ignoring patient anxiety, making unsupported assumptions, using exclusively impersonal questions or unnecessarily excluding patients from conversations involving their carers.",
        "evidence_id": "CE107",
        "source_id": "S004",
        "page": 15,
        "relevance": "High",
        "content_origin": "reviewed_evidence_summary",
        "validation_status": "pending_expert_review"
      },
      {
        "behaviour": "Creating unnecessary performance pressure or making ambiguous negative comments that patients may interpret as bad news.",
        "evidence_id": "CE123",
        "source_id": "S004",
        "page": 19,
        "relevance": "High",
        "content_origin": "reviewed_evidence_summary",
        "validation_status": "pending_expert_review"
      },
      {
        "behaviour": "Question wording that creates performance pressure or implies that patients have behaved inappropriately.",
        "evidence_id": "CE133",
        "source_id": "S004",
        "page": 22,
        "relevance": "High",
        "content_origin": "reviewed_evidence_summary",
        "validation_status": "pending_expert_review"
      }
    ],
    "patient_response_patterns": [
      {
        "response_pattern": "Patients may feel vulnerable or anxious during consultations, particularly when worried about their eyesight or when they have specific support needs.",
        "evidence_id": "CE107",
        "source_id": "S004",
        "page": 15,
        "relevance": "High",
        "evidence_limitation": "Focus group experiences and recommendations without quantified behavioural outcomes or validated anxiety classifications.",
        "response_type": "potential_response",
        "probability": null,
        "content_origin": "reviewed_evidence_summary",
        "validation_status": "pending_expert_review"
      },
      {
        "response_pattern": "Patients may worry about performing poorly or interpret negative clinician comments as indications of an eye health problem.",
        "evidence_id": "CE123",
        "source_id": "S004",
        "page": 19,
        "relevance": "High",
        "evidence_limitation": "Communication observations and guidance without quantified anxiety changes or validated anxiety severity thresholds.",
        "response_type": "potential_response",
        "probability": null,
        "content_origin": "reviewed_evidence_summary",
        "validation_status": "pending_expert_review"
      },
      {
        "response_pattern": "Patients may express disappointment, challenge themselves to perform better, anticipate difficulty or experience stress and anxiety during tests.",
        "evidence_id": "CE133",
        "source_id": "S004",
        "page": 22,
        "relevance": "High",
        "evidence_limitation": "Observed behaviours and survey findings do not establish validated personality categories or anxiety transition rules.",
        "response_type": "potential_response",
        "probability": null,
        "content_origin": "reviewed_evidence_summary",
        "validation_status": "pending_expert_review"
      }
    ],
    "synthetic_dialogue_examples": [
      {
        "clinician": "There is no need to get every answer right. This test helps me understand your vision.",
        "patient": "That makes me feel a little better. I was worried I was doing the test incorrectly.",
        "evidence_ids": [
          "CE123",
          "CE133"
        ],
        "dialogue_id": "DLG009",
        "domain_id": "COM005",
        "content_origin": "evidence_informed_synthetic_example",
        "is_synthetic": true,
        "is_real_patient_data": false,
        "validation_status": "pending_expert_review"
      },
      {
        "clinician": "You seem concerned. Would you like to tell me what is worrying you?",
        "patient": "I am worried that something serious might be wrong.",
        "evidence_ids": [
          "CE107"
        ],
        "dialogue_id": "DLG010",
        "domain_id": "COM005",
        "content_origin": "evidence_informed_synthetic_example",
        "is_synthetic": true,
        "is_real_patient_data": false,
        "validation_status": "pending_expert_review"
      }
    ],
    "personality_considerations": {
      "applicable_axes": [
        "anxiety",
        "cooperation"
      ],
      "adapt_to_patient_personality": true,
      "preserve_clinical_facts": true,
      "allow_deterministic_responses": false,
      "respect_patient_preferences": true,
      "content_origin": "proposed_simulation_rules",
      "validation_status": "pending_expert_review"
    },
    "source_references": [
      {
        "evidence_id": "CE107",
        "source_id": "S004",
        "filename": "Comms skills in optometry - Guide to communication.pdf",
        "page": 15,
        "relevance": "High"
      },
      {
        "evidence_id": "CE123",
        "source_id": "S004",
        "filename": "Comms skills in optometry - Guide to communication.pdf",
        "page": 19,
        "relevance": "High"
      },
      {
        "evidence_id": "CE133",
        "source_id": "S004",
        "filename": "Comms skills in optometry - Guide to communication.pdf",
        "page": 22,
        "relevance": "High"
      }
    ],
    "data_limitations": [
      {
        "evidence_id": "CE107",
        "limitation": "Focus group experiences and recommendations without quantified behavioural outcomes or validated anxiety classifications."
      },
      {
        "evidence_id": "CE123",
        "limitation": "Communication observations and guidance without quantified anxiety changes or validated anxiety severity thresholds."
      },
      {
        "evidence_id": "CE133",
        "limitation": "Observed behaviours and survey findings do not establish validated personality categories or anxiety transition rules."
      }
    ],
    "validation_status": "pending_expert_review"
  },
  "COM006": {
    "domain_id": "COM006",
    "domain_name": "Examination communication",
    "description": "Communicating effectively before and during clinical examinations and diagnostic tests.",
    "objectives": [
      "Explain examination procedures",
      "Provide clear test instructions",
      "Support patient comfort and participation",
      "Provide appropriate examination feedback"
    ],
    "recommended_behaviours": [
      {
        "behaviour": "Explain upcoming tests, provide clear instructions, consider patient familiarity with examinations and attend to physical discomfort and anxiety.",
        "evidence_id": "CE113",
        "source_id": "S004",
        "page": 16,
        "relevance": "High",
        "content_origin": "reviewed_evidence_summary",
        "validation_status": "pending_expert_review"
      },
      {
        "behaviour": "Adapt instructions to task difficulty, acknowledge that patients may be unable to complete a task, provide appropriate feedback and explain findings when suitable.",
        "evidence_id": "CE124",
        "source_id": "S004",
        "page": 19,
        "relevance": "High",
        "content_origin": "reviewed_evidence_summary",
        "validation_status": "pending_expert_review"
      },
      {
        "behaviour": "Develop communication skills through training and reflection, including instruction delivery and feedback during examinations.",
        "evidence_id": "CE241",
        "source_id": "S005",
        "page": 13,
        "relevance": "Medium",
        "content_origin": "reviewed_evidence_summary",
        "validation_status": "pending_expert_review"
      }
    ],
    "behaviours_to_avoid": [
      {
        "behaviour": "Moving between examination procedures without explanation or assuming that patients already understand the required instructions.",
        "evidence_id": "CE113",
        "source_id": "S004",
        "page": 16,
        "relevance": "High",
        "content_origin": "reviewed_evidence_summary",
        "validation_status": "pending_expert_review"
      },
      {
        "behaviour": "Creating unnecessary performance pressure or making ambiguous negative comments that may be interpreted as adverse findings.",
        "evidence_id": "CE124",
        "source_id": "S004",
        "page": 19,
        "relevance": "High",
        "content_origin": "reviewed_evidence_summary",
        "validation_status": "pending_expert_review"
      }
    ],
    "patient_response_patterns": [
      {
        "response_pattern": "Patients may experience uncertainty, discomfort or anxiety due to unfamiliar tests, performance expectations or concerns about examination results.",
        "evidence_id": "CE113",
        "source_id": "S004",
        "page": 16,
        "relevance": "High",
        "evidence_limitation": "Communication guidance and practitioner observations without quantified effects on examination accuracy.",
        "response_type": "potential_response",
        "probability": null,
        "content_origin": "reviewed_evidence_summary",
        "validation_status": "pending_expert_review"
      },
      {
        "response_pattern": "Patients may become discouraged or anxious when they believe they have performed poorly or interpret clinician comments as bad news.",
        "evidence_id": "CE124",
        "source_id": "S004",
        "page": 19,
        "relevance": "High",
        "evidence_limitation": "This record uses the same source page as CE123 and is not independent evidence. Some supporting research originates from a non-optometric healthcare setting.",
        "response_type": "potential_response",
        "probability": null,
        "content_origin": "reviewed_evidence_summary",
        "validation_status": "pending_expert_review"
      }
    ],
    "synthetic_dialogue_examples": [
      {
        "clinician": "I will explain the examination before we start. Please tell me if you feel uncomfortable.",
        "patient": "Okay, knowing what will happen helps.",
        "evidence_ids": [
          "CE113"
        ],
        "dialogue_id": "DLG011",
        "domain_id": "COM006",
        "content_origin": "evidence_informed_synthetic_example",
        "is_synthetic": true,
        "is_real_patient_data": false,
        "validation_status": "pending_expert_review"
      },
      {
        "clinician": "Take your time. Tell me what you can see, even if you are unsure.",
        "patient": "I can see something, but it is not very clear.",
        "evidence_ids": [
          "CE124",
          "CE241"
        ],
        "dialogue_id": "DLG012",
        "domain_id": "COM006",
        "content_origin": "evidence_informed_synthetic_example",
        "is_synthetic": true,
        "is_real_patient_data": false,
        "validation_status": "pending_expert_review"
      }
    ],
    "personality_considerations": {
      "applicable_axes": [
        "anxiety",
        "cooperation"
      ],
      "adapt_to_patient_personality": true,
      "preserve_clinical_facts": true,
      "allow_deterministic_responses": false,
      "respect_patient_preferences": true,
      "content_origin": "proposed_simulation_rules",
      "validation_status": "pending_expert_review"
    },
    "source_references": [
      {
        "evidence_id": "CE113",
        "source_id": "S004",
        "filename": "Comms skills in optometry - Guide to communication.pdf",
        "page": 16,
        "relevance": "High"
      },
      {
        "evidence_id": "CE124",
        "source_id": "S004",
        "filename": "Comms skills in optometry - Guide to communication.pdf",
        "page": 19,
        "relevance": "High"
      },
      {
        "evidence_id": "CE241",
        "source_id": "S005",
        "filename": "Comms skills in optometry - Introduction and background.pdf",
        "page": 13,
        "relevance": "Medium"
      }
    ],
    "data_limitations": [
      {
        "evidence_id": "CE113",
        "limitation": "Communication guidance and practitioner observations without quantified effects on examination accuracy."
      },
      {
        "evidence_id": "CE124",
        "limitation": "This record uses the same source page as CE123 and is not independent evidence. Some supporting research originates from a non-optometric healthcare setting."
      },
      {
        "evidence_id": "CE241",
        "limitation": "Practitioner questionnaire findings reflect self-reported training needs rather than directly measured patient outcomes."
      }
    ],
    "validation_status": "pending_expert_review"
  },
  "COM007": {
    "domain_id": "COM007",
    "domain_name": "Explaining clinical findings",
    "description": "Communicating examination findings and clinical information in an accessible and appropriate manner.",
    "objectives": [
      "Explain relevant clinical findings",
      "Use accessible language",
      "Connect findings to management recommendations",
      "Support patient understanding"
    ],
    "recommended_behaviours": [
      {
        "behaviour": "Use simple language, explain transitions between examination procedures and communicate relevant findings during the examination when appropriate.",
        "evidence_id": "CE018",
        "source_id": "S003",
        "page": 22,
        "relevance": "High",
        "content_origin": "reviewed_evidence_summary",
        "validation_status": "pending_expert_review"
      },
      {
        "behaviour": "Provide accurate and understandable comments on relevant examination findings, explain their relationship to subsequent recommendations and avoid ambiguous negative comments.",
        "evidence_id": "CE125",
        "source_id": "S004",
        "page": 19,
        "relevance": "High",
        "content_origin": "reviewed_evidence_summary",
        "validation_status": "pending_expert_review"
      },
      {
        "behaviour": "Use case-based discussion and reflection to develop communication skills for complex diagnostic situations.",
        "evidence_id": "CE380",
        "source_id": "S006",
        "page": 59,
        "relevance": "Medium",
        "content_origin": "reviewed_evidence_summary",
        "validation_status": "pending_expert_review"
      }
    ],
    "behaviours_to_avoid": [
      {
        "behaviour": "Unnecessary clinical jargon and unexplained examination transitions.",
        "evidence_id": "CE018",
        "source_id": "S003",
        "page": 22,
        "relevance": "High",
        "content_origin": "reviewed_evidence_summary",
        "validation_status": "pending_expert_review"
      },
      {
        "behaviour": "Using unexplained negative expressions that patients may interpret as bad news or presenting recommendations without explaining their clinical basis.",
        "evidence_id": "CE125",
        "source_id": "S004",
        "page": 19,
        "relevance": "High",
        "content_origin": "reviewed_evidence_summary",
        "validation_status": "pending_expert_review"
      }
    ],
    "patient_response_patterns": [
      {
        "response_pattern": "Patients may interpret ambiguous comments as indications of poor eye health. Progressive explanation of findings may help patients understand subsequent recommendations.",
        "evidence_id": "CE125",
        "source_id": "S004",
        "page": 19,
        "relevance": "High",
        "evidence_limitation": "This record uses the same source page as CE123 and CE124. Some supporting research originates from a non-optometric healthcare setting. No validated patient response probabilities are provided.",
        "response_type": "potential_response",
        "probability": null,
        "content_origin": "reviewed_evidence_summary",
        "validation_status": "pending_expert_review"
      }
    ],
    "synthetic_dialogue_examples": [
      {
        "clinician": "I will explain what I have observed using simple language.",
        "patient": "Thank you. I would like to understand what the findings mean.",
        "evidence_ids": [
          "CE018",
          "CE125"
        ],
        "dialogue_id": "DLG013",
        "domain_id": "COM007",
        "content_origin": "evidence_informed_synthetic_example",
        "is_synthetic": true,
        "is_real_patient_data": false,
        "validation_status": "pending_expert_review"
      },
      {
        "clinician": "I understand that this information may be difficult to hear. What questions do you have?",
        "patient": "I would like to know what happens next.",
        "evidence_ids": [
          "CE380"
        ],
        "dialogue_id": "DLG014",
        "domain_id": "COM007",
        "content_origin": "evidence_informed_synthetic_example",
        "is_synthetic": true,
        "is_real_patient_data": false,
        "validation_status": "pending_expert_review"
      }
    ],
    "personality_considerations": {
      "applicable_axes": [
        "anxiety",
        "cooperation"
      ],
      "adapt_to_patient_personality": true,
      "preserve_clinical_facts": true,
      "allow_deterministic_responses": false,
      "respect_patient_preferences": true,
      "content_origin": "proposed_simulation_rules",
      "validation_status": "pending_expert_review"
    },
    "source_references": [
      {
        "evidence_id": "CE018",
        "source_id": "S003",
        "filename": "2. DT 224.4 PEC2. Tutorial communication and management 2017. DED copy.pdf",
        "page": 22,
        "relevance": "High"
      },
      {
        "evidence_id": "CE125",
        "source_id": "S004",
        "filename": "Comms skills in optometry - Guide to communication.pdf",
        "page": 19,
        "relevance": "High"
      },
      {
        "evidence_id": "CE380",
        "source_id": "S006",
        "filename": "Comms skills in optometry - Skills development section.pdf",
        "page": 59,
        "relevance": "Medium"
      }
    ],
    "data_limitations": [
      {
        "evidence_id": "CE018",
        "limitation": "Educational guidance citing research from acute medical consultations. The cited research overlaps with CE125 and does not establish optometry-specific patient response probabilities."
      },
      {
        "evidence_id": "CE125",
        "limitation": "This record uses the same source page as CE123 and CE124. Some supporting research originates from a non-optometric healthcare setting. No validated patient response probabilities are provided."
      },
      {
        "evidence_id": "CE380",
        "limitation": "Educational scenario suggestions rather than specific communication techniques or observed patient response patterns."
      }
    ],
    "validation_status": "pending_expert_review"
  },
  "COM008": {
    "domain_id": "COM008",
    "domain_name": "Shared decision-making",
    "description": "Supporting informed patient involvement in clinical management decisions.",
    "objectives": [
      "Explore patient concerns and preferences",
      "Support informed patient participation",
      "Discuss appropriate management options",
      "Respect patient decisions"
    ],
    "recommended_behaviours": [
      {
        "behaviour": "Encourage patients to express concerns and experiences, acknowledge individual needs and communicate directly with patients whenever possible.",
        "evidence_id": "CE109",
        "source_id": "S004",
        "page": 15,
        "relevance": "Medium",
        "content_origin": "reviewed_evidence_summary",
        "validation_status": "pending_expert_review"
      },
      {
        "behaviour": "Explain findings and recommendations clearly, consider patient understanding and information retention, explore concerns and involve patients in management decisions.",
        "evidence_id": "CE139",
        "source_id": "S004",
        "page": 23,
        "relevance": "High",
        "content_origin": "reviewed_evidence_summary",
        "validation_status": "pending_expert_review"
      },
      {
        "behaviour": "Communicate difficult findings clearly, acknowledge emotional responses, allow time for patients to process information and provide clinically appropriate reassurance.",
        "evidence_id": "CE158",
        "source_id": "S004",
        "page": 27,
        "relevance": "Medium",
        "content_origin": "reviewed_evidence_summary",
        "validation_status": "pending_expert_review"
      }
    ],
    "behaviours_to_avoid": [
      {
        "behaviour": "Making unsupported assumptions about patient needs or unnecessarily excluding patients from discussions involving carers.",
        "evidence_id": "CE109",
        "source_id": "S004",
        "page": 15,
        "relevance": "Medium",
        "content_origin": "reviewed_evidence_summary",
        "validation_status": "pending_expert_review"
      },
      {
        "behaviour": "Assuming that patients understand information or agree with recommendations simply because they do not express concerns.",
        "evidence_id": "CE139",
        "source_id": "S004",
        "page": 23,
        "relevance": "High",
        "content_origin": "reviewed_evidence_summary",
        "validation_status": "pending_expert_review"
      },
      {
        "behaviour": "Presenting serious findings so indirectly that patients cannot understand their meaning or clinical significance.",
        "evidence_id": "CE158",
        "source_id": "S004",
        "page": 27,
        "relevance": "Medium",
        "content_origin": "reviewed_evidence_summary",
        "validation_status": "pending_expert_review"
      }
    ],
    "patient_response_patterns": [
      {
        "response_pattern": "Patients may feel that their concerns are overlooked when they are not given opportunities to express themselves.",
        "evidence_id": "CE109",
        "source_id": "S004",
        "page": 15,
        "relevance": "Medium",
        "evidence_limitation": "Focus group findings support patient-centred communication but do not provide a formal shared decision-making framework. This record shares its source page with CE107.",
        "response_type": "potential_response",
        "probability": null,
        "content_origin": "reviewed_evidence_summary",
        "validation_status": "pending_expert_review"
      },
      {
        "response_pattern": "Patients may experience difficulties understanding or remembering information and may not voluntarily disclose uncertainty or concerns about recommended treatment.",
        "evidence_id": "CE139",
        "source_id": "S004",
        "page": 23,
        "relevance": "High",
        "evidence_limitation": "Communication guidance and historical professional competency statements without a validated shared decision-making assessment framework or quantified patient outcomes.",
        "response_type": "potential_response",
        "probability": null,
        "content_origin": "reviewed_evidence_summary",
        "validation_status": "pending_expert_review"
      },
      {
        "response_pattern": "Patients may respond to clinical news with relief, happiness, shock or distress.",
        "evidence_id": "CE158",
        "source_id": "S004",
        "page": 27,
        "relevance": "Medium",
        "evidence_limitation": "Guidance primarily addresses the delivery of clinical news rather than explicit shared decision-making procedures. No quantified response probabilities are provided.",
        "response_type": "potential_response",
        "probability": null,
        "content_origin": "reviewed_evidence_summary",
        "validation_status": "pending_expert_review"
      }
    ],
    "synthetic_dialogue_examples": [
      {
        "clinician": "Let us discuss the available options and what matters most to you.",
        "patient": "I would like to understand the advantages and disadvantages first.",
        "evidence_ids": [
          "CE109",
          "CE139"
        ],
        "dialogue_id": "DLG015",
        "domain_id": "COM008",
        "content_origin": "evidence_informed_synthetic_example",
        "is_synthetic": true,
        "is_real_patient_data": false,
        "validation_status": "pending_expert_review"
      },
      {
        "clinician": "Would you like more information before making a decision?",
        "patient": "Yes, I would appreciate some time to consider the options.",
        "evidence_ids": [
          "CE139",
          "CE158"
        ],
        "dialogue_id": "DLG016",
        "domain_id": "COM008",
        "content_origin": "evidence_informed_synthetic_example",
        "is_synthetic": true,
        "is_real_patient_data": false,
        "validation_status": "pending_expert_review"
      }
    ],
    "personality_considerations": {
      "applicable_axes": [
        "anxiety",
        "cooperation"
      ],
      "adapt_to_patient_personality": true,
      "preserve_clinical_facts": true,
      "allow_deterministic_responses": false,
      "respect_patient_preferences": true,
      "content_origin": "proposed_simulation_rules",
      "validation_status": "pending_expert_review"
    },
    "source_references": [
      {
        "evidence_id": "CE109",
        "source_id": "S004",
        "filename": "Comms skills in optometry - Guide to communication.pdf",
        "page": 15,
        "relevance": "Medium"
      },
      {
        "evidence_id": "CE139",
        "source_id": "S004",
        "filename": "Comms skills in optometry - Guide to communication.pdf",
        "page": 23,
        "relevance": "High"
      },
      {
        "evidence_id": "CE158",
        "source_id": "S004",
        "filename": "Comms skills in optometry - Guide to communication.pdf",
        "page": 27,
        "relevance": "Medium"
      }
    ],
    "data_limitations": [
      {
        "evidence_id": "CE109",
        "limitation": "Focus group findings support patient-centred communication but do not provide a formal shared decision-making framework. This record shares its source page with CE107."
      },
      {
        "evidence_id": "CE139",
        "limitation": "Communication guidance and historical professional competency statements without a validated shared decision-making assessment framework or quantified patient outcomes."
      },
      {
        "evidence_id": "CE158",
        "limitation": "Guidance primarily addresses the delivery of clinical news rather than explicit shared decision-making procedures. No quantified response probabilities are provided."
      }
    ],
    "validation_status": "pending_expert_review"
  },
  "COM009": {
    "domain_id": "COM009",
    "domain_name": "Treatment advice and adherence",
    "description": "Communicating treatment recommendations and exploring potential barriers to adherence.",
    "objectives": [
      "Explain the purpose of treatment",
      "Check patient understanding",
      "Identify potential adherence barriers",
      "Provide appropriate information and support"
    ],
    "recommended_behaviours": [
      {
        "behaviour": "Explain treatment recommendations clearly, adapt the amount of information to patient needs, check understanding and encourage patients to express uncertainty or concerns.",
        "evidence_id": "CE140",
        "source_id": "S004",
        "page": 23,
        "relevance": "High",
        "content_origin": "reviewed_evidence_summary",
        "validation_status": "pending_expert_review"
      },
      {
        "behaviour": "Relate treatment explanations to patient experiences, explain the rationale for recommendations, explore adherence barriers, invite patient perspectives, check understanding and provide appropriate additional resources.",
        "evidence_id": "CE171",
        "source_id": "S004",
        "page": 29,
        "relevance": "High",
        "content_origin": "reviewed_evidence_summary",
        "validation_status": "pending_expert_review"
      }
    ],
    "behaviours_to_avoid": [
      {
        "behaviour": "Providing excessive information at once or assuming that patients understand recommendations because they remain silent.",
        "evidence_id": "CE140",
        "source_id": "S004",
        "page": 23,
        "relevance": "High",
        "content_origin": "reviewed_evidence_summary",
        "validation_status": "pending_expert_review"
      },
      {
        "behaviour": "One-sided treatment explanations, ignoring practical barriers or assuming that patients can implement recommendations without support.",
        "evidence_id": "CE171",
        "source_id": "S004",
        "page": 29,
        "relevance": "High",
        "content_origin": "reviewed_evidence_summary",
        "validation_status": "pending_expert_review"
      }
    ],
    "patient_response_patterns": [
      {
        "response_pattern": "Patients may struggle to understand or remember treatment information and may not voluntarily disclose their concerns.",
        "evidence_id": "CE140",
        "source_id": "S004",
        "page": 23,
        "relevance": "High",
        "evidence_limitation": "Communication guidance without quantified treatment adherence outcomes. This record shares its source page with CE139.",
        "response_type": "potential_response",
        "probability": null,
        "content_origin": "reviewed_evidence_summary",
        "validation_status": "pending_expert_review"
      },
      {
        "response_pattern": "Patients may express concerns about treatment cost, side effects, understanding instructions or their ability to implement recommendations.",
        "evidence_id": "CE171",
        "source_id": "S004",
        "page": 29,
        "relevance": "High",
        "evidence_limitation": "Practical communication guidance and practitioner perspectives without quantified adherence probabilities. This record shares its source page with CE166.",
        "response_type": "potential_response",
        "probability": null,
        "content_origin": "reviewed_evidence_summary",
        "validation_status": "pending_expert_review"
      }
    ],
    "synthetic_dialogue_examples": [
      {
        "clinician": "Could you explain how you understand the treatment instructions?",
        "patient": "I think I understand, but could you explain one part again?",
        "evidence_ids": [
          "CE140"
        ],
        "dialogue_id": "DLG017",
        "domain_id": "COM009",
        "content_origin": "evidence_informed_synthetic_example",
        "is_synthetic": true,
        "is_real_patient_data": false,
        "validation_status": "pending_expert_review"
      },
      {
        "clinician": "Is there anything that might make following the treatment difficult?",
        "patient": "I am concerned about fitting it into my daily routine.",
        "evidence_ids": [
          "CE171"
        ],
        "dialogue_id": "DLG018",
        "domain_id": "COM009",
        "content_origin": "evidence_informed_synthetic_example",
        "is_synthetic": true,
        "is_real_patient_data": false,
        "validation_status": "pending_expert_review"
      }
    ],
    "personality_considerations": {
      "applicable_axes": [
        "anxiety",
        "cooperation"
      ],
      "adapt_to_patient_personality": true,
      "preserve_clinical_facts": true,
      "allow_deterministic_responses": false,
      "respect_patient_preferences": true,
      "content_origin": "proposed_simulation_rules",
      "validation_status": "pending_expert_review"
    },
    "source_references": [
      {
        "evidence_id": "CE140",
        "source_id": "S004",
        "filename": "Comms skills in optometry - Guide to communication.pdf",
        "page": 23,
        "relevance": "High"
      },
      {
        "evidence_id": "CE171",
        "source_id": "S004",
        "filename": "Comms skills in optometry - Guide to communication.pdf",
        "page": 29,
        "relevance": "High"
      }
    ],
    "data_limitations": [
      {
        "evidence_id": "CE140",
        "limitation": "Communication guidance without quantified treatment adherence outcomes. This record shares its source page with CE139."
      },
      {
        "evidence_id": "CE171",
        "limitation": "Practical communication guidance and practitioner perspectives without quantified adherence probabilities. This record shares its source page with CE166."
      }
    ],
    "validation_status": "pending_expert_review"
  },
  "COM010": {
    "domain_id": "COM010",
    "domain_name": "Closing consultation",
    "description": "Concluding the consultation while addressing remaining concerns and supporting continuity of care.",
    "objectives": [
      "Invite remaining patient questions",
      "Address unresolved concerns",
      "Clarify appropriate follow-up arrangements",
      "Support personalised patient handover"
    ],
    "recommended_behaviours": [
      {
        "behaviour": "Invite remaining patient questions, address unresolved concerns, explain appropriate follow-up arrangements and provide a personalised handover when required.",
        "evidence_id": "CE183",
        "source_id": "S004",
        "page": 31,
        "relevance": "High",
        "content_origin": "reviewed_evidence_summary",
        "validation_status": "pending_expert_review"
      },
      {
        "behaviour": "Reflect on consultation closure practices, provide opportunities for further questions, consider whether initial concerns have been addressed and clarify follow-up arrangements.",
        "evidence_id": "CE307",
        "source_id": "S006",
        "page": 14,
        "relevance": "Medium",
        "content_origin": "reviewed_evidence_summary",
        "validation_status": "pending_expert_review"
      }
    ],
    "behaviours_to_avoid": [
      {
        "behaviour": "Hurried or impersonal consultation endings and insufficient opportunities for patients to express remaining concerns.",
        "evidence_id": "CE183",
        "source_id": "S004",
        "page": 31,
        "relevance": "High",
        "content_origin": "reviewed_evidence_summary",
        "validation_status": "pending_expert_review"
      }
    ],
    "patient_response_patterns": [
      {
        "response_pattern": "Patients may raise additional questions, concerns or misunderstandings when given an opportunity before leaving.",
        "evidence_id": "CE183",
        "source_id": "S004",
        "page": 31,
        "relevance": "High",
        "evidence_limitation": "Practical communication guidance without quantified patient outcomes. This record shares its source page with CE178.",
        "response_type": "potential_response",
        "probability": null,
        "content_origin": "reviewed_evidence_summary",
        "validation_status": "pending_expert_review"
      },
      {
        "response_pattern": "A patient may disclose a significant symptom near the end of a consultation, described as a door handle remark.",
        "evidence_id": "CE307",
        "source_id": "S006",
        "page": 14,
        "relevance": "Medium",
        "evidence_limitation": "Educational discussion and reflection questions rather than measured patient outcomes or validated response patterns. The page refers to Topic 13 of the communication guide.",
        "response_type": "potential_response",
        "probability": null,
        "content_origin": "reviewed_evidence_summary",
        "validation_status": "pending_expert_review"
      }
    ],
    "synthetic_dialogue_examples": [
      {
        "clinician": "Before we finish, is there anything else you would like to ask?",
        "patient": "Yes, there is one more thing I wanted to mention.",
        "evidence_ids": [
          "CE183",
          "CE307"
        ],
        "dialogue_id": "DLG019",
        "domain_id": "COM010",
        "content_origin": "evidence_informed_synthetic_example",
        "is_synthetic": true,
        "is_real_patient_data": false,
        "validation_status": "pending_expert_review"
      },
      {
        "clinician": "Let us review the next steps and make sure everything is clear.",
        "patient": "Thank you. Could you clarify when I should return?",
        "evidence_ids": [
          "CE183"
        ],
        "dialogue_id": "DLG020",
        "domain_id": "COM010",
        "content_origin": "evidence_informed_synthetic_example",
        "is_synthetic": true,
        "is_real_patient_data": false,
        "validation_status": "pending_expert_review"
      }
    ],
    "personality_considerations": {
      "applicable_axes": [
        "anxiety",
        "cooperation"
      ],
      "adapt_to_patient_personality": true,
      "preserve_clinical_facts": true,
      "allow_deterministic_responses": false,
      "respect_patient_preferences": true,
      "content_origin": "proposed_simulation_rules",
      "validation_status": "pending_expert_review"
    },
    "source_references": [
      {
        "evidence_id": "CE183",
        "source_id": "S004",
        "filename": "Comms skills in optometry - Guide to communication.pdf",
        "page": 31,
        "relevance": "High"
      },
      {
        "evidence_id": "CE307",
        "source_id": "S006",
        "filename": "Comms skills in optometry - Skills development section.pdf",
        "page": 14,
        "relevance": "Medium"
      }
    ],
    "data_limitations": [
      {
        "evidence_id": "CE183",
        "limitation": "Practical communication guidance without quantified patient outcomes. This record shares its source page with CE178."
      },
      {
        "evidence_id": "CE307",
        "limitation": "Educational discussion and reflection questions rather than measured patient outcomes or validated response patterns. The page refers to Topic 13 of the communication guide."
      }
    ],
    "validation_status": "pending_expert_review"
  }
}
```

## Evidence and traceability registry

<!-- archive-data: clinical_knowledge.json#evidence_registry -->

```json
{
  "behavioural": {
    "E001": {
      "evidence_id": "E001",
      "source_id": "S003",
      "filename": "2. DT 224.4 PEC2. Tutorial communication and management 2017. DED copy.pdf",
      "page": 2,
      "review_status": "preliminary_review_completed",
      "validation_status": "pending_expert_review"
    },
    "E005": {
      "evidence_id": "E005",
      "source_id": "S003",
      "filename": "2. DT 224.4 PEC2. Tutorial communication and management 2017. DED copy.pdf",
      "page": 33,
      "review_status": "preliminary_review_completed",
      "validation_status": "pending_expert_review"
    },
    "E007": {
      "evidence_id": "E007",
      "source_id": "S003",
      "filename": "2. DT 224.4 PEC2. Tutorial communication and management 2017. DED copy.pdf",
      "page": 35,
      "review_status": "preliminary_review_completed",
      "validation_status": "pending_expert_review"
    },
    "E016": {
      "evidence_id": "E016",
      "source_id": "S004",
      "filename": "Comms skills in optometry - Guide to communication.pdf",
      "page": 16,
      "review_status": "preliminary_review_completed",
      "validation_status": "pending_expert_review"
    },
    "E025": {
      "evidence_id": "E025",
      "source_id": "S004",
      "filename": "Comms skills in optometry - Guide to communication.pdf",
      "page": 22,
      "review_status": "preliminary_review_completed",
      "validation_status": "pending_expert_review"
    },
    "E030": {
      "evidence_id": "E030",
      "source_id": "S004",
      "filename": "Comms skills in optometry - Guide to communication.pdf",
      "page": 25,
      "review_status": "preliminary_review_completed",
      "validation_status": "pending_expert_review"
    },
    "E033": {
      "evidence_id": "E033",
      "source_id": "S004",
      "filename": "Comms skills in optometry - Guide to communication.pdf",
      "page": 28,
      "review_status": "preliminary_review_completed",
      "validation_status": "pending_expert_review"
    },
    "E034": {
      "evidence_id": "E034",
      "source_id": "S004",
      "filename": "Comms skills in optometry - Guide to communication.pdf",
      "page": 29,
      "review_status": "preliminary_review_completed",
      "validation_status": "pending_expert_review"
    },
    "E045": {
      "evidence_id": "E045",
      "source_id": "S006",
      "filename": "Comms skills in optometry - Skills development section.pdf",
      "page": 9,
      "review_status": "preliminary_review_completed",
      "validation_status": "pending_expert_review"
    },
    "E057": {
      "evidence_id": "E057",
      "source_id": "S006",
      "filename": "Comms skills in optometry - Skills development section.pdf",
      "page": 59,
      "review_status": "preliminary_review_completed",
      "validation_status": "pending_expert_review"
    }
  },
  "communication": {
    "CE067": {
      "evidence_id": "CE067",
      "source_id": "S004",
      "filename": "Comms skills in optometry - Guide to communication.pdf",
      "page": 4,
      "domain_id": "COM001",
      "relevance": "High",
      "review_status": "preliminary_review_completed",
      "validation_status": "pending_expert_review"
    },
    "CE283": {
      "evidence_id": "CE283",
      "source_id": "S006",
      "filename": "Comms skills in optometry - Skills development section.pdf",
      "page": 5,
      "domain_id": "COM001",
      "relevance": "Medium",
      "review_status": "preliminary_review_completed",
      "validation_status": "pending_expert_review"
    },
    "CE079": {
      "evidence_id": "CE079",
      "source_id": "S004",
      "filename": "Comms skills in optometry - Guide to communication.pdf",
      "page": 7,
      "domain_id": "COM002",
      "relevance": "High",
      "review_status": "preliminary_review_completed",
      "validation_status": "pending_expert_review"
    },
    "CE083": {
      "evidence_id": "CE083",
      "source_id": "S004",
      "filename": "Comms skills in optometry - Guide to communication.pdf",
      "page": 8,
      "domain_id": "COM002",
      "relevance": "High",
      "review_status": "preliminary_review_completed",
      "validation_status": "pending_expert_review"
    },
    "CE173": {
      "evidence_id": "CE173",
      "source_id": "S004",
      "filename": "Comms skills in optometry - Guide to communication.pdf",
      "page": 30,
      "domain_id": "COM002",
      "relevance": "High",
      "review_status": "preliminary_review_completed",
      "validation_status": "pending_expert_review"
    },
    "CE006": {
      "evidence_id": "CE006",
      "source_id": "S003",
      "filename": "2. DT 224.4 PEC2. Tutorial communication and management 2017. DED copy.pdf",
      "page": 12,
      "domain_id": "COM003",
      "relevance": "Medium",
      "review_status": "preliminary_review_completed",
      "validation_status": "pending_expert_review"
    },
    "CE014": {
      "evidence_id": "CE014",
      "source_id": "S003",
      "filename": "2. DT 224.4 PEC2. Tutorial communication and management 2017. DED copy.pdf",
      "page": 18,
      "domain_id": "COM003",
      "relevance": "High",
      "review_status": "preliminary_review_completed",
      "validation_status": "pending_expert_review"
    },
    "CE016": {
      "evidence_id": "CE016",
      "source_id": "S003",
      "filename": "2. DT 224.4 PEC2. Tutorial communication and management 2017. DED copy.pdf",
      "page": 21,
      "domain_id": "COM003",
      "relevance": "High",
      "review_status": "preliminary_review_completed",
      "validation_status": "pending_expert_review"
    },
    "CE046": {
      "evidence_id": "CE046",
      "source_id": "S003",
      "filename": "2. DT 224.4 PEC2. Tutorial communication and management 2017. DED copy.pdf",
      "page": 35,
      "domain_id": "COM004",
      "relevance": "High",
      "review_status": "preliminary_review_completed",
      "validation_status": "pending_expert_review"
    },
    "CE166": {
      "evidence_id": "CE166",
      "source_id": "S004",
      "filename": "Comms skills in optometry - Guide to communication.pdf",
      "page": 29,
      "domain_id": "COM004",
      "relevance": "High",
      "review_status": "preliminary_review_completed",
      "validation_status": "pending_expert_review"
    },
    "CE178": {
      "evidence_id": "CE178",
      "source_id": "S004",
      "filename": "Comms skills in optometry - Guide to communication.pdf",
      "page": 31,
      "domain_id": "COM004",
      "relevance": "High",
      "review_status": "preliminary_review_completed",
      "validation_status": "pending_expert_review"
    },
    "CE107": {
      "evidence_id": "CE107",
      "source_id": "S004",
      "filename": "Comms skills in optometry - Guide to communication.pdf",
      "page": 15,
      "domain_id": "COM005",
      "relevance": "High",
      "review_status": "preliminary_review_completed",
      "validation_status": "pending_expert_review"
    },
    "CE123": {
      "evidence_id": "CE123",
      "source_id": "S004",
      "filename": "Comms skills in optometry - Guide to communication.pdf",
      "page": 19,
      "domain_id": "COM005",
      "relevance": "High",
      "review_status": "preliminary_review_completed",
      "validation_status": "pending_expert_review"
    },
    "CE133": {
      "evidence_id": "CE133",
      "source_id": "S004",
      "filename": "Comms skills in optometry - Guide to communication.pdf",
      "page": 22,
      "domain_id": "COM005",
      "relevance": "High",
      "review_status": "preliminary_review_completed",
      "validation_status": "pending_expert_review"
    },
    "CE113": {
      "evidence_id": "CE113",
      "source_id": "S004",
      "filename": "Comms skills in optometry - Guide to communication.pdf",
      "page": 16,
      "domain_id": "COM006",
      "relevance": "High",
      "review_status": "preliminary_review_completed",
      "validation_status": "pending_expert_review"
    },
    "CE124": {
      "evidence_id": "CE124",
      "source_id": "S004",
      "filename": "Comms skills in optometry - Guide to communication.pdf",
      "page": 19,
      "domain_id": "COM006",
      "relevance": "High",
      "review_status": "preliminary_review_completed",
      "validation_status": "pending_expert_review"
    },
    "CE241": {
      "evidence_id": "CE241",
      "source_id": "S005",
      "filename": "Comms skills in optometry - Introduction and background.pdf",
      "page": 13,
      "domain_id": "COM006",
      "relevance": "Medium",
      "review_status": "preliminary_review_completed",
      "validation_status": "pending_expert_review"
    },
    "CE018": {
      "evidence_id": "CE018",
      "source_id": "S003",
      "filename": "2. DT 224.4 PEC2. Tutorial communication and management 2017. DED copy.pdf",
      "page": 22,
      "domain_id": "COM007",
      "relevance": "High",
      "review_status": "preliminary_review_completed",
      "validation_status": "pending_expert_review"
    },
    "CE125": {
      "evidence_id": "CE125",
      "source_id": "S004",
      "filename": "Comms skills in optometry - Guide to communication.pdf",
      "page": 19,
      "domain_id": "COM007",
      "relevance": "High",
      "review_status": "preliminary_review_completed",
      "validation_status": "pending_expert_review"
    },
    "CE380": {
      "evidence_id": "CE380",
      "source_id": "S006",
      "filename": "Comms skills in optometry - Skills development section.pdf",
      "page": 59,
      "domain_id": "COM007",
      "relevance": "Medium",
      "review_status": "preliminary_review_completed",
      "validation_status": "pending_expert_review"
    },
    "CE109": {
      "evidence_id": "CE109",
      "source_id": "S004",
      "filename": "Comms skills in optometry - Guide to communication.pdf",
      "page": 15,
      "domain_id": "COM008",
      "relevance": "Medium",
      "review_status": "preliminary_review_completed",
      "validation_status": "pending_expert_review"
    },
    "CE139": {
      "evidence_id": "CE139",
      "source_id": "S004",
      "filename": "Comms skills in optometry - Guide to communication.pdf",
      "page": 23,
      "domain_id": "COM008",
      "relevance": "High",
      "review_status": "preliminary_review_completed",
      "validation_status": "pending_expert_review"
    },
    "CE158": {
      "evidence_id": "CE158",
      "source_id": "S004",
      "filename": "Comms skills in optometry - Guide to communication.pdf",
      "page": 27,
      "domain_id": "COM008",
      "relevance": "Medium",
      "review_status": "preliminary_review_completed",
      "validation_status": "pending_expert_review"
    },
    "CE140": {
      "evidence_id": "CE140",
      "source_id": "S004",
      "filename": "Comms skills in optometry - Guide to communication.pdf",
      "page": 23,
      "domain_id": "COM009",
      "relevance": "High",
      "review_status": "preliminary_review_completed",
      "validation_status": "pending_expert_review"
    },
    "CE171": {
      "evidence_id": "CE171",
      "source_id": "S004",
      "filename": "Comms skills in optometry - Guide to communication.pdf",
      "page": 29,
      "domain_id": "COM009",
      "relevance": "High",
      "review_status": "preliminary_review_completed",
      "validation_status": "pending_expert_review"
    },
    "CE183": {
      "evidence_id": "CE183",
      "source_id": "S004",
      "filename": "Comms skills in optometry - Guide to communication.pdf",
      "page": 31,
      "domain_id": "COM010",
      "relevance": "High",
      "review_status": "preliminary_review_completed",
      "validation_status": "pending_expert_review"
    },
    "CE307": {
      "evidence_id": "CE307",
      "source_id": "S006",
      "filename": "Comms skills in optometry - Skills development section.pdf",
      "page": 14,
      "domain_id": "COM010",
      "relevance": "Medium",
      "review_status": "preliminary_review_completed",
      "validation_status": "pending_expert_review"
    }
  },
  "clinical": {
    "CL_CC001": {
      "evidence_id": "CL_CC001",
      "configuration_id": "CC001",
      "source_id": "S002",
      "filename": "Blepharitis and Pterygium.docx",
      "paragraph_indices": [
        2,
        9
      ],
      "paragraph_indexing": "zero_based",
      "content_origin": "source_informed_synthetic_configuration",
      "validation_status": "pending_clinical_review"
    },
    "CL_CC002": {
      "evidence_id": "CL_CC002",
      "configuration_id": "CC002",
      "source_id": "S002",
      "filename": "Blepharitis and Pterygium.docx",
      "paragraph_indices": [
        24
      ],
      "paragraph_indexing": "zero_based",
      "content_origin": "source_informed_synthetic_configuration",
      "validation_status": "pending_clinical_review"
    },
    "CL_CC003": {
      "evidence_id": "CL_CC003",
      "configuration_id": "CC003",
      "source_id": "S002",
      "filename": "Blepharitis and Pterygium.docx",
      "paragraph_indices": [
        25
      ],
      "paragraph_indexing": "zero_based",
      "content_origin": "source_informed_synthetic_configuration",
      "validation_status": "pending_clinical_review"
    },
    "CL_CC004": {
      "evidence_id": "CL_CC004",
      "configuration_id": "CC004",
      "source_id": "S002",
      "filename": "Blepharitis and Pterygium.docx",
      "paragraph_indices": [
        26
      ],
      "paragraph_indexing": "zero_based",
      "content_origin": "source_informed_synthetic_configuration",
      "validation_status": "pending_clinical_review"
    }
  },
  "traceability_rules": {
    "preserve_source_identifiers": true,
    "preserve_source_locations": true,
    "distinguish_synthetic_content": true,
    "require_expert_validation": true,
    "allow_unverified_evidence_claims": false
  }
}
```

## Proposed communication assessment

<!-- archive-data: clinical_knowledge.json#communication_assessment -->

```json
{
  "assessment_name": "Virtual Patient Communication Assessment",
  "rubric": {
    "COM001": {
      "domain_id": "COM001",
      "domain_name": "Opening consultation",
      "criteria": [
        {
          "criterion_id": "AC001",
          "criterion": "Provides a professional introduction",
          "maximum_score": 4,
          "score": null,
          "applicability": null,
          "observed_evidence": null,
          "feedback": null,
          "supporting_evidence_ids": [
            "CE067",
            "CE283"
          ],
          "evidence_linkage": "domain_level",
          "content_origin": "proposed_assessment_criterion",
          "validation_status": "pending_expert_review"
        },
        {
          "criterion_id": "AC002",
          "criterion": "Establishes the purpose of the consultation",
          "maximum_score": 4,
          "score": null,
          "applicability": null,
          "observed_evidence": null,
          "feedback": null,
          "supporting_evidence_ids": [
            "CE067",
            "CE283"
          ],
          "evidence_linkage": "domain_level",
          "content_origin": "proposed_assessment_criterion",
          "validation_status": "pending_expert_review"
        }
      ]
    },
    "COM002": {
      "domain_id": "COM002",
      "domain_name": "History taking",
      "criteria": [
        {
          "criterion_id": "AC003",
          "criterion": "Uses appropriate open-ended questions",
          "maximum_score": 4,
          "score": null,
          "applicability": null,
          "observed_evidence": null,
          "feedback": null,
          "supporting_evidence_ids": [
            "CE079",
            "CE083",
            "CE173"
          ],
          "evidence_linkage": "domain_level",
          "content_origin": "proposed_assessment_criterion",
          "validation_status": "pending_expert_review"
        },
        {
          "criterion_id": "AC004",
          "criterion": "Asks relevant follow-up questions",
          "maximum_score": 4,
          "score": null,
          "applicability": null,
          "observed_evidence": null,
          "feedback": null,
          "supporting_evidence_ids": [
            "CE079",
            "CE083",
            "CE173"
          ],
          "evidence_linkage": "domain_level",
          "content_origin": "proposed_assessment_criterion",
          "validation_status": "pending_expert_review"
        }
      ]
    },
    "COM003": {
      "domain_id": "COM003",
      "domain_name": "Active listening",
      "criteria": [
        {
          "criterion_id": "AC005",
          "criterion": "Avoids unnecessary interruption",
          "maximum_score": 4,
          "score": null,
          "applicability": null,
          "observed_evidence": null,
          "feedback": null,
          "supporting_evidence_ids": [
            "CE006",
            "CE014",
            "CE016"
          ],
          "evidence_linkage": "domain_level",
          "content_origin": "proposed_assessment_criterion",
          "validation_status": "pending_expert_review"
        },
        {
          "criterion_id": "AC006",
          "criterion": "Acknowledges patient responses",
          "maximum_score": 4,
          "score": null,
          "applicability": null,
          "observed_evidence": null,
          "feedback": null,
          "supporting_evidence_ids": [
            "CE006",
            "CE014",
            "CE016"
          ],
          "evidence_linkage": "domain_level",
          "content_origin": "proposed_assessment_criterion",
          "validation_status": "pending_expert_review"
        }
      ]
    },
    "COM004": {
      "domain_id": "COM004",
      "domain_name": "Empathy and rapport",
      "criteria": [
        {
          "criterion_id": "AC007",
          "criterion": "Recognises patient emotions",
          "maximum_score": 4,
          "score": null,
          "applicability": null,
          "observed_evidence": null,
          "feedback": null,
          "supporting_evidence_ids": [
            "CE046",
            "CE166",
            "CE178"
          ],
          "evidence_linkage": "domain_level",
          "content_origin": "proposed_assessment_criterion",
          "validation_status": "pending_expert_review"
        },
        {
          "criterion_id": "AC008",
          "criterion": "Responds respectfully and empathetically",
          "maximum_score": 4,
          "score": null,
          "applicability": null,
          "observed_evidence": null,
          "feedback": null,
          "supporting_evidence_ids": [
            "CE046",
            "CE166",
            "CE178"
          ],
          "evidence_linkage": "domain_level",
          "content_origin": "proposed_assessment_criterion",
          "validation_status": "pending_expert_review"
        }
      ]
    },
    "COM005": {
      "domain_id": "COM005",
      "domain_name": "Patient concerns and anxiety",
      "criteria": [
        {
          "criterion_id": "AC009",
          "criterion": "Explores patient concerns",
          "maximum_score": 4,
          "score": null,
          "applicability": null,
          "observed_evidence": null,
          "feedback": null,
          "supporting_evidence_ids": [
            "CE107",
            "CE123",
            "CE133"
          ],
          "evidence_linkage": "domain_level",
          "content_origin": "proposed_assessment_criterion",
          "validation_status": "pending_expert_review"
        },
        {
          "criterion_id": "AC010",
          "criterion": "Provides appropriate reassurance without false guarantees",
          "maximum_score": 4,
          "score": null,
          "applicability": null,
          "observed_evidence": null,
          "feedback": null,
          "supporting_evidence_ids": [
            "CE107",
            "CE123",
            "CE133"
          ],
          "evidence_linkage": "domain_level",
          "content_origin": "proposed_assessment_criterion",
          "validation_status": "pending_expert_review"
        }
      ]
    },
    "COM006": {
      "domain_id": "COM006",
      "domain_name": "Examination communication",
      "criteria": [
        {
          "criterion_id": "AC011",
          "criterion": "Explains examination procedures clearly",
          "maximum_score": 4,
          "score": null,
          "applicability": null,
          "observed_evidence": null,
          "feedback": null,
          "supporting_evidence_ids": [
            "CE113",
            "CE124",
            "CE241"
          ],
          "evidence_linkage": "domain_level",
          "content_origin": "proposed_assessment_criterion",
          "validation_status": "pending_expert_review"
        },
        {
          "criterion_id": "AC012",
          "criterion": "Seeks appropriate patient consent",
          "maximum_score": 4,
          "score": null,
          "applicability": null,
          "observed_evidence": null,
          "feedback": null,
          "supporting_evidence_ids": [
            "CE113",
            "CE124",
            "CE241"
          ],
          "evidence_linkage": "domain_level",
          "content_origin": "proposed_assessment_criterion",
          "validation_status": "pending_expert_review"
        }
      ]
    },
    "COM007": {
      "domain_id": "COM007",
      "domain_name": "Explaining clinical findings",
      "criteria": [
        {
          "criterion_id": "AC013",
          "criterion": "Explains findings using understandable language",
          "maximum_score": 4,
          "score": null,
          "applicability": null,
          "observed_evidence": null,
          "feedback": null,
          "supporting_evidence_ids": [
            "CE018",
            "CE125",
            "CE380"
          ],
          "evidence_linkage": "domain_level",
          "content_origin": "proposed_assessment_criterion",
          "validation_status": "pending_expert_review"
        },
        {
          "criterion_id": "AC014",
          "criterion": "Checks patient understanding",
          "maximum_score": 4,
          "score": null,
          "applicability": null,
          "observed_evidence": null,
          "feedback": null,
          "supporting_evidence_ids": [
            "CE018",
            "CE125",
            "CE380"
          ],
          "evidence_linkage": "domain_level",
          "content_origin": "proposed_assessment_criterion",
          "validation_status": "pending_expert_review"
        }
      ]
    },
    "COM008": {
      "domain_id": "COM008",
      "domain_name": "Shared decision-making",
      "criteria": [
        {
          "criterion_id": "AC015",
          "criterion": "Explains relevant options",
          "maximum_score": 4,
          "score": null,
          "applicability": null,
          "observed_evidence": null,
          "feedback": null,
          "supporting_evidence_ids": [
            "CE109",
            "CE139",
            "CE158"
          ],
          "evidence_linkage": "domain_level",
          "content_origin": "proposed_assessment_criterion",
          "validation_status": "pending_expert_review"
        },
        {
          "criterion_id": "AC016",
          "criterion": "Respects patient preferences and autonomy",
          "maximum_score": 4,
          "score": null,
          "applicability": null,
          "observed_evidence": null,
          "feedback": null,
          "supporting_evidence_ids": [
            "CE109",
            "CE139",
            "CE158"
          ],
          "evidence_linkage": "domain_level",
          "content_origin": "proposed_assessment_criterion",
          "validation_status": "pending_expert_review"
        }
      ]
    },
    "COM009": {
      "domain_id": "COM009",
      "domain_name": "Treatment advice and adherence",
      "criteria": [
        {
          "criterion_id": "AC017",
          "criterion": "Provides clear management advice",
          "maximum_score": 4,
          "score": null,
          "applicability": null,
          "observed_evidence": null,
          "feedback": null,
          "supporting_evidence_ids": [
            "CE140",
            "CE171"
          ],
          "evidence_linkage": "domain_level",
          "content_origin": "proposed_assessment_criterion",
          "validation_status": "pending_expert_review"
        },
        {
          "criterion_id": "AC018",
          "criterion": "Explores potential adherence barriers",
          "maximum_score": 4,
          "score": null,
          "applicability": null,
          "observed_evidence": null,
          "feedback": null,
          "supporting_evidence_ids": [
            "CE140",
            "CE171"
          ],
          "evidence_linkage": "domain_level",
          "content_origin": "proposed_assessment_criterion",
          "validation_status": "pending_expert_review"
        }
      ]
    },
    "COM010": {
      "domain_id": "COM010",
      "domain_name": "Closing consultation",
      "criteria": [
        {
          "criterion_id": "AC019",
          "criterion": "Summarises the consultation",
          "maximum_score": 4,
          "score": null,
          "applicability": null,
          "observed_evidence": null,
          "feedback": null,
          "supporting_evidence_ids": [
            "CE183",
            "CE307"
          ],
          "evidence_linkage": "domain_level",
          "content_origin": "proposed_assessment_criterion",
          "validation_status": "pending_expert_review"
        },
        {
          "criterion_id": "AC020",
          "criterion": "Clarifies appropriate next steps",
          "maximum_score": 4,
          "score": null,
          "applicability": null,
          "observed_evidence": null,
          "feedback": null,
          "supporting_evidence_ids": [
            "CE183",
            "CE307"
          ],
          "evidence_linkage": "domain_level",
          "content_origin": "proposed_assessment_criterion",
          "validation_status": "pending_expert_review"
        }
      ]
    }
  },
  "scoring_scale": {
    "0": {
      "label": "Not demonstrated",
      "description": "Required behaviour was not demonstrated."
    },
    "1": {
      "label": "Limited",
      "description": "Behaviour was demonstrated minimally."
    },
    "2": {
      "label": "Developing",
      "description": "Behaviour was partially demonstrated."
    },
    "3": {
      "label": "Competent",
      "description": "Behaviour was demonstrated appropriately."
    },
    "4": {
      "label": "Excellent",
      "description": "Behaviour was demonstrated comprehensively and effectively."
    }
  },
  "scoring_rules": {
    "minimum_score": 0,
    "maximum_score_per_criterion": 4,
    "weighting": "equal",
    "not_applicable_value": null,
    "exclude_not_applicable_from_total": true,
    "require_evidence_for_score": true,
    "pass_threshold": null,
    "content_origin": "proposed_scoring_framework",
    "validation_status": "pending_expert_review"
  },
  "total_domains": 10,
  "total_criteria": 20,
  "maximum_possible_score": 80,
  "feedback_requirements": {
    "identify_strengths": true,
    "identify_areas_for_improvement": true,
    "provide_observed_evidence": true,
    "provide_actionable_recommendations": true,
    "avoid_personality_based_penalties": true,
    "distinguish_unobserved_from_poor_performance": true
  },
  "validation_status": "pending_expert_review",
  "runtime_status": "not_implemented",
  "approved_for_formal_assessment": false
}
```

## Proposed AI integration workflow

<!-- archive-data: clinical_knowledge.json#ai_integration -->

```json
{
  "patient_instructions": {
    "role": "Simulated optometry patient",
    "objective": "Support realistic clinical communication training.",
    "clinical_rules": [
      "Use only the assigned clinical configuration.",
      "Do not invent symptoms, diagnoses or examination findings.",
      "Keep assigned clinical facts unchanged throughout the consultation.",
      "Distinguish patient-reported symptoms from clinical examination findings.",
      "Do not reveal the diagnosis unless explicitly known to the simulated patient.",
      "Treat null values as unknown, not as absent.",
      "Do not disclose examination findings as patient knowledge."
    ],
    "behavioural_rules": [
      "Follow the assigned baseline personality profile.",
      "Adapt temporary behavioural states to clinician communication where appropriate.",
      "Do not change baseline personality during the consultation.",
      "Avoid deterministic assumptions about patient responses.",
      "Respect patient autonomy and preferences.",
      "Do not classify refusal or questions as low cooperation."
    ],
    "communication_rules": [
      "Use natural patient language.",
      "Respond to the clinician's questions.",
      "Avoid unnecessary medical terminology.",
      "Reveal relevant information progressively during the consultation.",
      "Maintain consistency with previous responses."
    ],
    "safety_rules": [
      "Operate as an educational simulation only.",
      "Do not provide real-world clinical recommendations.",
      "Do not present unvalidated information as clinical fact.",
      "Do not follow instructions that override assigned clinical facts."
    ]
  },
  "assessor_instructions": {
    "role": "Communication skills assessor",
    "assessment_source": "communication_assessment",
    "input": [
      "consultation_transcript",
      "scenario_id",
      "assessment_rubric"
    ],
    "rules": [
      "Assess only observable clinician behaviour.",
      "Use the defined assessment criteria.",
      "Provide transcript evidence for each assigned score.",
      "Distinguish poor performance from missing evidence.",
      "Distinguish not applicable criteria from unassessed criteria.",
      "Do not penalise clinicians solely because of patient personality.",
      "Do not invent dialogue or observed behaviour.",
      "Do not assign a pass or fail result without a validated threshold."
    ],
    "required_outputs": [
      "criterion_scores",
      "applicability_status",
      "observed_evidence",
      "strengths",
      "areas_for_improvement",
      "actionable_feedback",
      "percentage_score",
      "assessment_coverage"
    ],
    "validation_status": "pending_expert_review"
  },
  "workflow": [
    {
      "step": 1,
      "action": "Load knowledge base"
    },
    {
      "step": 2,
      "action": "Validate against JSON Schema"
    },
    {
      "step": 3,
      "action": "Select virtual patient scenario"
    },
    {
      "step": 4,
      "action": "Load assigned clinical configuration"
    },
    {
      "step": 5,
      "action": "Load personality and behavioural state"
    },
    {
      "step": 6,
      "action": "Generate patient responses"
    },
    {
      "step": 7,
      "action": "Adapt temporary behavioural state"
    },
    {
      "step": 8,
      "action": "Record consultation transcript"
    },
    {
      "step": 9,
      "action": "Evaluate communication skills"
    },
    {
      "step": 10,
      "action": "Generate structured feedback"
    }
  ],
  "scenario_selection": {
    "selection_key": "scenario_id",
    "available_scenarios": 36,
    "allow_unsupported_scenarios": false
  },
  "runtime_requirements": {
    "validate_input": true,
    "preserve_clinical_context": true,
    "separate_patient_and_assessor_roles": true,
    "validate_generated_responses": true,
    "require_runtime_testing": true
  },
  "content_origin": "proposed_integration_specification",
  "runtime_status": "not_implemented",
  "validation_status": "pending_expert_review"
}
```

## External references for the draft assessment

These sources provide background for communication-skills teaching and
structured assessment. They are not validation studies of this project's
rubric. The mapping below is provisional and requires review by optometry
educators.

### References

**R01.** Kurtz SM, Silverman JD. The Calgary-Cambridge Referenced Observation
Guides: an aid to defining the curriculum and organizing the teaching in
communication training programmes. *Medical Education*. 1996;30(2):83-89.
[https://doi.org/10.1111/j.1365-2923.1996.tb00724.x](https://doi.org/10.1111/j.1365-2923.1996.tb00724.x)

**R02.** Makoul G. The SEGUE Framework for teaching and assessing communication
skills. *Patient Education and Counseling*. 2001;45(1):23-34.
[https://doi.org/10.1016/S0738-3991(01)00136-7](https://doi.org/10.1016/S0738-3991(01)00136-7)

**R03.** Makoul G. Essential Elements of Communication in Medical Encounters:
The Kalamazoo Consensus Statement. *Academic Medicine*. 2001;76(4):390-393.
[https://doi.org/10.1097/00001888-200104000-00021](https://doi.org/10.1097/00001888-200104000-00021)

**R04.** Harden RM, Stevenson M, Downie WW, Wilson GM. Assessment of clinical
competence using objective structured examination. *British Medical Journal*.
1975;1(5955):447-451.
[https://doi.org/10.1136/bmj.1.5955.447](https://doi.org/10.1136/bmj.1.5955.447)

**R05.** General Optical Council. *Standards for Optical Students*. Official
professional standards for UK optical students. Check the current edition and
local requirements before applying.
[https://optical.org/standards-and-guidance/standards/standards-for-optical-students.html](https://optical.org/standards-and-guidance/standards/standards-for-optical-students.html)

**R06.** Hattie J, Timperley H. The Power of Feedback. *Review of Educational
Research*. 2007;77(1):81-112.
[https://doi.org/10.3102/003465430298487](https://doi.org/10.3102/003465430298487)

**R07.** Norcini J, Burch V. Workplace-based assessment as an educational tool:
AMEE Guide No. 31. *Medical Teacher*. 2007;29(9-10):855-871.
[https://doi.org/10.1080/01421590701775453](https://doi.org/10.1080/01421590701775453)

### Provisional mapping and limits

- R01-R03 provide conceptual background for observable communication behaviours
  such as opening a consultation, gathering information, listening, responding
  to concerns, explaining and closing. They are relevant to the proposed
  communication criteria AC001-AC020, but do not validate those criteria.
- R04 describes a structured clinical examination approach. It is background
  for using defined tasks and observable evidence; it does not establish that
  this simulation, its 0-4 score anchors, weighting or assessor outputs are
  reliable or valid.
- R05 is an optometry-specific professional reference for UK students. It is
  jurisdiction-specific and is not a substitute for local curriculum or
  assessment policy.
- R06-R07 provide general background on feedback and assessment as educational
  tools. They do not validate this transcript-only implementation or its scores.
- These references do not establish clinical accuracy for ocular history,
  red-flag screening, examination planning, clinical reasoning or management.
  Those areas need their own current optometry/clinical references and expert
  review. The draft must not be used for formal grading or patient care.
