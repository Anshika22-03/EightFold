from typing import List, Optional, Dict
from pydantic import BaseModel, EmailStr, Field


class Candidate(BaseModel):
    name: Optional[str] = None
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    skills: List[str] = Field(default_factory=list)
    education: Optional[str] = None
    experience: Optional[str] = None


class CandidateProfile(BaseModel):
    candidate: Candidate
    confidence: Dict[str, float]