from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Form
from sqlalchemy.orm import Session
from typing import List

from backend.db.database import get_db
from backend.db import models, schemas
from backend.services import extraction, langchain_agent, embeddings, groq_reviewer

router = APIRouter(prefix="/candidates", tags=["Candidates"])

@router.post("/upload", response_model=schemas.CandidateResponse)
async def upload_and_process_resume(
    job_id: int = Form(...), 
    file: UploadFile = File(...), 
    db: Session = Depends(get_db)
):
    """Handles PDF upload, runs the AI extraction/scoring pipeline, and saves to DB."""
    if not file.filename.endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files are supported.")

    job = db.query(models.JobDescription).filter(models.JobDescription.id == job_id).first()
    if not job:
        raise HTTPException(status_code=404, detail="Job Description not found.")

    try:
        pdf_bytes = await file.read()
        raw_text = extraction.extract_text_from_pdf(pdf_bytes)

        structured_data = langchain_agent.extract_structured_resume_info(raw_text)

        scores = embeddings.calculate_detailed_scores(job.description_text, raw_text, structured_data)
        explanation = groq_reviewer.generate_match_explanation(
            jd_text=job.description_text,
            structured_resume=structured_data,
            scores=scores 
        )

        db_candidate = models.Candidate(
            job_id=job_id,
            name=structured_data.get("name"),
            email=structured_data.get("email"),
            raw_resume_text=raw_text,
            structured_info=structured_data,
            overall_score=scores["overall_score"],
            skills_score=scores["skills_score"],
            experience_score=scores["experience_score"],
            ai_explanation=explanation
        )
        
        db.add(db_candidate)
        db.commit()
        db.refresh(db_candidate)
        
        return db_candidate

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"AI Processing failed: {str(e)}")

@router.get("/job/{job_id}", response_model=List[schemas.CandidateResponse])
def get_ranked_candidates(job_id: int, db: Session = Depends(get_db)):
    """Returns all candidates for a specific job, ordered by highest overall match score."""
    candidates = db.query(models.Candidate)\
        .filter(models.Candidate.job_id == job_id)\
        .order_by(models.Candidate.overall_score.desc())\
        .all()
    return candidates