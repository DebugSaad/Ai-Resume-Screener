from langchain_core.prompts import PromptTemplate
from langchain_groq import ChatGroq
from backend.core.config import settings

explanation_llm = ChatGroq(
    temperature=0.3, 
    groq_api_key=settings.GROQ_API_KEY, 
    model_name="llama-3.3-70b-versatile" 
)

def generate_match_explanation(jd_text: str, structured_resume: dict, scores: dict) -> str:
    """
    Generates a brief, HR-friendly overall summary using the detailed split scores.
    """
    prompt_template = PromptTemplate.from_template(
        """
        You are an AI assistant helping an HR manager screen candidates.
        
        Job Description: {jd_text}
        Candidate Info: {candidate_info}
        
        Match Scores:
        - Overall Match: {overall}%
        - Technical Skills Match: {skills}%
        - Experience Match: {experience}%
        
        Write a concise, 3-to-4 sentence overall summary of this candidate. 
        Explain why they received these specific scores, highlighting their strongest area 
        and explicitly mentioning any gaps (like high skills but low experience). 
        Do not use bullet points. Keep the tone highly professional.
        """
    )
    
    chain = prompt_template | explanation_llm
    
    response = chain.invoke({
        "jd_text": jd_text,
        "candidate_info": str(structured_resume),
        "overall": scores.get("overall_score", 0),
        "skills": scores.get("skills_score", 0),
        "experience": scores.get("experience_score", 0)
    })
    
    return response.content.strip()