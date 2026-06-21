from langchain_core.prompts import PromptTemplate
from langchain_groq import ChatGroq
from pydantic import BaseModel, Field
from typing import List, Optional
from backend.core.config import settings

class ResumeData(BaseModel):
    name: Optional[str] = Field(description="Full name of the candidate")
    email: Optional[str] = Field(description="Email address of the candidate")
    phone: Optional[str] = Field(description="Phone number of the candidate")
    linkedin: Optional[str] = Field(description="LinkedIn profile URL if available")
    skills: List[str] = Field(description="List of technical and soft skills")
    education: List[str] = Field(description="List of degrees and universities")
    years_of_experience: Optional[int] = Field(description="Total years of professional experience, estimated if necessary")

llm = ChatGroq(
    temperature=0, 
    groq_api_key=settings.GROQ_API_KEY, 
    model_name="llama-3.1-8b-instant"
)

structured_llm = llm.with_structured_output(ResumeData)

def extract_structured_resume_info(raw_text: str) -> dict:

    prompt = f"""
    You are an expert HR data extractor. Extract the candidate's name, email, phone number, 
    LinkedIn profile URL, skills, education, and total years of experience from the following resume text.
    If a piece of information is missing, leave it null or empty. Ensure URLs are properly formatted.
    
    Resume Text:
    {raw_text}
    """
    
    result = structured_llm.invoke(prompt)
    return result.model_dump()