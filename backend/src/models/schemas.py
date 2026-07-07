from pydantic import BaseModel, Field
from typing import List, Literal, Optional

SuggestionMatchType = Literal[
    "exact-primary",
    "exact-secondary",
    "similar-primary",
    "similar-secondary",
]
SimilarityStatus = Literal["success", "unavailable", "not-needed"]

class SuggestionsRequest(BaseModel):
    """Request schema for employee suggestions"""
    technologies: List[str] = Field(
        ..., 
        description="List of technology names",
        min_length=1
    )

class EmployeeSuggestion(BaseModel):
    """Individual employee suggestion"""
    employeeId: str
    name: str
    matchType: SuggestionMatchType
    matchedSkill: str
    matchedVia: Optional[str] = None
    similarityReason: Optional[str] = None

class TechnologyResult(BaseModel):
    """Results for a single technology"""
    technology: str
    similarityStatus: SimilarityStatus = "not-needed"
    suggestions: List[EmployeeSuggestion]

class SuggestionsResponse(BaseModel):
    """Response schema for employee suggestions"""
    results: List[TechnologyResult]
