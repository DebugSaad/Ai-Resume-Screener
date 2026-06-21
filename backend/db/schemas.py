from pydantic import BaseModel, ConfigDict, Field
from typing import Optional, Dict, Any
from datetime import datetime

class JobDescriptionBase(BaseModel):
    title: str = Field(..., example="Senior Software Engineer")
    description_text: str = Field(..., example="We are looking for a Python expert...")

class JobDescriptionCreate(JobDescriptionBase):
    pass

class JobDescriptionResponse(JobDescriptionBase):
    id: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class CandidateBase(BaseModel):
    job_id: int
    
    name: Optional[str] = None
    email: Optional[str] = None

class CandidateCreate(CandidateBase):
    
    raw_resume_text: str

class CandidateResponse(CandidateBase):

    id: int
    raw_resume_text: str
    structured_info: Optional[Dict[str, Any]] = None  
    overall_score: Optional[float] = None
    skills_score: Optional[float] = None
    experience_score: Optional[float] = None
    ai_explanation: Optional[str] = None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)