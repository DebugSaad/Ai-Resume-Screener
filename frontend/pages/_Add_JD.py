import streamlit as st
import requests

API_URL = "http://localhost:8000"

st.set_page_config(page_title="Add JD", page_icon="📝")
st.title("📝 Add New Job Description")

with st.form("jd_form"):
    title = st.text_input("Job Title", placeholder="e.g., Senior Python Backend Developer")
    description = st.text_area("Job Requirements & Description", height=250)
    
    submitted = st.form_submit_button("Save Job Description", type="primary")

    if submitted:
        if not title or not description:
            st.warning("⚠️ Please provide both a title and a description.")
        else:
            with st.spinner("Saving to database..."):
                try:
                    response = requests.post(
                        f"{API_URL}/jobs/",
                        json={"title": title, "description_text": description}
                    )
                    
                    if response.status_code == 200:
                        st.success("✅ Job Description saved successfully!")
                    else:
                        st.error(f"❌ Failed to save: {response.text}")
                except requests.exceptions.ConnectionError:
                    st.error("🚨 Could not connect to the backend. Is FastAPI running?")