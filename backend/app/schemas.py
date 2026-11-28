from typing import List, Literal, Optional

from pydantic import BaseModel, ConfigDict, StrictInt, field_validator


class StructuredOutputModel(BaseModel):
    model_config = ConfigDict(extra="forbid")


PersonalityTrait = Literal[
    "calm", "anxious", "reserved", "talkative", "confused", "conservative", "uncooperative"
]


class StartSessionRequest(BaseModel):
    case_id: Optional[str] = None
    personality: PersonalityTrait = "anxious"
    personality_traits: Optional[List[PersonalityTrait]] = None
    anxiety_level: Literal["low", "medium", "high"] = "high"
    cooperation_level: Optional[Literal["low", "medium", "high"]] = None
    student_name: Optional[str] = "Student optometrist"


class AssistantGuidance(StructuredOutputModel):
    observation: str
    missed_questions: List[str]
    suggested_next_question: str
    examination_prompt: str
    safety_note: str
    confidence: str


class ScoreBreakdown(StructuredOutputModel):
    communication_and_empathy: StrictInt
    presenting_complaint_and_symptom_analysis: StrictInt
    relevant_ocular_and_general_history: StrictInt
    red_flag_screening: StrictInt
    examination_planning: StrictInt
    clinical_reasoning: StrictInt
    explanation_and_management_communication: StrictInt

    @field_validator("*")
    @classmethod
    def score_must_be_between_zero_and_four(cls, score: int) -> int:
        if not 0 <= score <= 4:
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
