# AI Resume Screener

## Overview
The AI Resume Screener is a robust, Retrieval-Augmented Generation (RAG) based application designed to automate the resume screening process for HR professionals. It parses PDF resumes, extracts structured candidate data, calculates mathematical similarity scores against job descriptions, and provides AI-generated summaries to justify candidate rankings.

## Features
* **Automated PDF Parsing:** Rapidly extracts raw text from uploaded candidate resumes using PyMuPDF.
* **Structured Data Extraction:** Leverages LangChain and Groq LLMs to extract exact data points: Name, Email, Phone, LinkedIn, Skills, Education, and Years of Experience.
* **Granular Similarity Scoring:** Uses local Sentence Transformer models to calculate distinct cosine similarity scores for Overall Match, Skills Match, and Experience Match.
* **AI-Powered Summaries:** Generates a concise, highly professional summary explaining the candidate's strengths and potential gaps compared to the job description.
* **Interactive HR Dashboard:** A clean, multi-page Streamlit interface for adding job descriptions and processing/ranking candidates.

## Tech Stack
* **Frontend:** Streamlit
* **Backend:** FastAPI, Uvicorn
* **Database:** PostgreSQL, SQLAlchemy, Pydantic
* **AI & Machine Learning:** LangChain, Groq API (Llama-3.1 and Llama-3.3), `sentence-transformers` (`all-MiniLM-L6-v2`), `scikit-learn`
* **Document Processing:** PyMuPDF (`fitz`)

---

## Prerequisites
1. **Python 3.10+** installed on your system.
2. **PostgreSQL** installed and running locally.
3. A **Groq API Key** (Free tier is sufficient).

---

## Setup & Installation

### 1. Database Configuration
Open pgAdmin (or your PostgreSQL CLI) and create a new, empty database named `resume_screening`.

### 2. Environment Variables
Create a `.env` file in the root directory of the project and add the following variables. Ensure the database URL matches your local PostgreSQL credentials:

```env
DATABASE_URL=postgresql://postgres:your_password@localhost:5432/resume_screening
GROQ_API_KEY=your_groq_api_key_here