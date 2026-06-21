import streamlit as st
import requests
from components.ui_cards import display_candidate_card

API_URL = "http://localhost:8000"

st.set_page_config(page_title="Rankings", page_icon="📊", layout="wide")
st.title("📊 Screen & Rank Candidates")

# --- 1. Fetch available jobs ---
@st.cache_data(ttl=10) # Cache briefly to prevent spamming the API
def fetch_jobs():
    try:
        response = requests.get(f"{API_URL}/jobs/")
        if response.status_code == 200:
            return response.json()
    except requests.exceptions.ConnectionError:
        st.error("🚨 Could not connect to the backend API.")
    return []

jobs = fetch_jobs()

if not jobs:
    st.info("No Job Descriptions found. Please add one first using the sidebar.")
else:
    # --- 2. Select a Job ---
    # Create a dictionary to map job titles to their IDs for the dropdown
    job_options = {f"{job['title']} (ID: {job['id']})": job['id'] for job in jobs}
    selected_job_label = st.selectbox("Select a Job Position", options=list(job_options.keys()))
    selected_job_id = job_options[selected_job_label]

    st.divider()

    # --- 3. Upload Candidate Resume ---
    st.subheader("Upload Resume for Processing")
    uploaded_file = st.file_uploader("Upload a PDF Resume", type=["pdf"])

    if st.button("Process Candidate", type="primary") and uploaded_file:
        with st.spinner("🤖 AI is reading, extracting, and scoring the resume. Please wait..."):
            # Prepare file for upload
            files = {"file": (uploaded_file.name, uploaded_file.getvalue(), "application/pdf")}
            data = {"job_id": selected_job_id}
            
            response = requests.post(f"{API_URL}/candidates/upload", files=files, data=data)
            
            if response.status_code == 200:
                st.success("✅ Resume processed successfully!")
            else:
                st.error(f"❌ Processing failed: {response.text}")

    st.divider()

    # --- 4. Display Ranked Candidates ---
    st.subheader("Leaderboard")
    
    if st.button("🔄 Refresh Rankings"):
        # Clear cache to ensure fresh data
        st.cache_data.clear()

    # Fetch ranked candidates for the selected job
    response = requests.get(f"{API_URL}/candidates/job/{selected_job_id}")
    
    if response.status_code == 200:
        candidates = response.json()
        if not candidates:
            st.info("No candidates processed for this job yet.")
        else:
            # Display each candidate using our reusable UI component
            for candidate in candidates:
                display_candidate_card(candidate)