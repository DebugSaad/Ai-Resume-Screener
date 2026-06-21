import streamlit as st

# Must be the first Streamlit command
st.set_page_config(
    page_title="AI Resume Screener",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 AI-Powered Resume Screener")

st.markdown("""
### Welcome to the HR Dashboard
This system uses Retrieval-Augmented Generation (RAG) and LLMs to automate the tedious parts of resume screening.

**How to use this tool:**
1. **Add a Job Description:** Navigate to the `Add JD` page on the left sidebar to paste the requirements for an open role.
2. **Screen Candidates:** Navigate to the `Rankings` page to select a job, upload PDF resumes, and let the AI score and rank them instantly.

---
**Tech Stack Powered By:** FastAPI, PostgreSQL, LangChain, Groq (Llama-3), and Streamlit.
""")