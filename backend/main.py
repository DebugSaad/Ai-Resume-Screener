from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.core.config import settings
from backend.db.database import engine
from backend.db import models
from backend.api import routes_jd, routes_candidate

models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    description="Backend API for AI-powered resume screening"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(routes_jd.router)
app.include_router(routes_candidate.router)

@app.get("/")
def root():
    return {"message": "AI Resume Screener API is running. Visit /docs for the Swagger UI."}