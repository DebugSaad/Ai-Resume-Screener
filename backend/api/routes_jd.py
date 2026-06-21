from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from backend.db.database import get_db
from backend.db import models, schemas

router = APIRouter(prefix="/jobs", tags=["Job Descriptions"])

@router.post("/", response_model=schemas.JobDescriptionResponse)
def create_job_description(job: schemas.JobDescriptionCreate, db: Session = Depends(get_db)):
    db_job = models.JobDescription(
        title=job.title,
        description_text=job.description_text
    )
    db.add(db_job)
    db.commit()
    db.refresh(db_job)
    return db_job

@router.get("/", response_model=List[schemas.JobDescriptionResponse])
def get_all_jobs(db: Session = Depends(get_db)):
    return db.query(models.JobDescription).order_by(models.JobDescription.created_at.desc()).all()