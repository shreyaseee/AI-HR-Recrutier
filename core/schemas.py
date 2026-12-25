from pydantic import BaseModel, Field
from typing import List


class CandidateEvaluation(BaseModel):
    candidate_label: str = ""          # filename, not the person's name
    skills_score: int = Field(ge=0, le=100)
    experience_score: int = Field(ge=0, le=100)
    overall_score: int = 0             # we calculate this ourselves from weights
    matched_must_haves: List[str]
    missing_must_haves: List[str]
    nice_to_haves_matched: List[str]
    strengths: List[str]
    red_flags: List[str]
    reasoning: str
    interview_questions: List[str]
    recommendation: str                # Shortlist / Maybe / Reject