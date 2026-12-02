from typing import Dict, List, Literal, Optional

from pydantic import BaseModel, ConfigDict, StrictInt, field_validator


class StructuredOutputModel(BaseModel):
    model_config = ConfigDict(extra="forbid")


PersonalityTrait = Literal[
    "calm", "anxious", "reserved", "talkative", "confused", "conservative", "uncooperative",
    "impatient", "forgetful", "hard_of_hearing", "embarrassed",
]
BehaviourAxis = Literal[
    "verbosity", "openness", "information_preference", "decision_involvement",
    "initial_trust", "time_pressure", "emotional_expression", "reassurance_preference",
]
BehaviourLevel = Literal["low", "medium", "high"]


class StartSessionRequest(BaseModel):
    case_id: Optional[str] = None
    scenario_id: Optional[str] = None
    personality: PersonalityTrait = "anxious"
    personality_traits: Optional[List[PersonalityTrait]] = None
    anxiety_level: Literal["low", "medium", "high"] = "high"
    cooperation_level: Optional[Literal["low", "medium", "high"]] = None
    trait_levels: Optional[Dict[PersonalityTrait, Literal["low", "medium", "high"]]] = None
    behaviour_axes: Optional[Dict[BehaviourAxis, BehaviourLevel]] = None
    student_name: Optional[str] = "Student optometrist"


class AssistantGuidance(StructuredOutputModel):
    observation: str
    missed_questions: List[str]
    suggested_next_question: str
    examination_prompt: str
    safety_note: str
    confidence: str


class ScoreBreakdown(StructuredOutputModel):
    communication_and_empathy: Optional[StrictInt]
    presenting_complaint_and_symptom_analysis: Optional[StrictInt]
    relevant_ocular_and_general_history: Optional[StrictInt]
    red_flag_screening: Optional[StrictInt]
    examination_planning: Optional[StrictInt]
    clinical_reasoning: Optional[StrictInt]
    explanation_and_management_communication: Optional[StrictInt]

    @field_validator("*")
    @classmethod
    def score_must_be_between_zero_and_four(cls, score: Optional[int]) -> Optional[int]:
        if score is not None and not 0 <= score <= 4:
            raise ValueError("Scores must be integers from 0 to 4.")
        return score


class MissedOpportunity(StructuredOutputModel):
    area: str
    issue: str
    why_it_matters: str
    evidence: str


class AssessmentReport(StructuredOutputModel):
    overall_summary: str
    scores: ScoreBreakdown
    strengths: List[str]
    missed_opportunities: List[MissedOpportunity]
    clinical_reasoning: str
    communication_feedback: str
    examination_feedback: str
    red_flag_review: str
    suggested_learning_plan: List[str]
    evidence_quotes: List[str]
    assessor_caveat: str


class ConditionLikelihood(StructuredOutputModel):
    condition: str
    likelihood: Literal["low", "moderate", "high"]
    supporting_evidence: List[str]
    against_or_missing: List[str]
    in_reference_records: bool


class DifferentialReport(StructuredOutputModel):
    summary: str
    conditions: List[ConditionLikelihood]
    key_findings: List[str]
    missing_information: List[str]
    suggested_next_steps: List[str]
    information_quality_note: str
    caveat: str


# ---- Checkup -> AI results -> scenario flow -------------------------------------------------

class CheckupInput(BaseModel):
    """Step 1: what the student found or was given at the eye checkup. All fields are free text."""
    model_config = ConfigDict(extra="forbid")
    eye: Optional[Literal["right", "left", "both", "not stated"]] = "not stated"
    presenting_symptoms: Optional[str] = ""
    visual_acuity: Optional[str] = ""
    lids_and_lashes: Optional[str] = ""
    conjunctiva_and_sclera: Optional[str] = ""
    cornea: Optional[str] = ""
    pupils_and_anterior_chamber: Optional[str] = ""
    other_findings: Optional[str] = ""

    def has_content(self) -> bool:
        return any((getattr(self, name) or "").strip() for name in type(self).model_fields if name != "eye")


class SuspectedCondition(StructuredOutputModel):
    condition: str
    likelihood: Literal["low", "moderate", "high"]
    severity: Literal["mild", "moderate", "severe", "unclear"]
    typical_symptoms: List[str]
    severity_indicators: List[str]
    supporting_findings: List[str]
    against_or_missing: List[str]
    differential_diagnoses: List[str]
    in_reference_records: bool


class ClinicalResultsReport(StructuredOutputModel):
    summary: str
    urgency: Literal["routine", "soon", "urgent", "unclear"]
    conditions: List[SuspectedCondition]
    red_flags_noted: List[str]
    missing_information: List[str]
    suggested_next_steps: List[str]
    information_quality_note: str
    caveat: str


class ScenarioRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    condition: Optional[str] = None  # one of the report's suspected conditions; defaults to the first


class GeneratedScenario(StructuredOutputModel):
    """A synthetic patient case in the same shape as backend/cases/*.json."""
    condition: str
    patient_name: str
    age: StrictInt
    pronouns: str
    occupation: str
    opening_statement: str
    main_complaint: str
    onset: str
    duration: str
    laterality: str
    severity: str
    associated_symptoms: List[str]
    negative_symptoms: List[str]
    risk_context: List[str]
    past_ocular_history: str
    medical_history: str
    medications: str
    allergies: str
    expected_history: List[str]
    expected_examination: List[str]
    red_flags: List[str]
    management_learning_points: List[str]
