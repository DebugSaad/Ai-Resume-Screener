import streamlit as st

def display_candidate_card(candidate: dict):
    """Renders a clean visual card for a ranked candidate."""
    with st.container(border=True):
        col1, col2 = st.columns([2.5, 1.5])
        
        with col1:
            name = candidate.get("name") or "Unknown Candidate"
            st.subheader(f"Candidate name: {name}")
            
            email = candidate.get("email") or "No email extracted"
            st.write(f"**Email:** {email}")
            
            structured_info = candidate.get("structured_info") or {}
            skills = structured_info.get("skills", [])
            if skills:
                st.write(f"**Skills:** {', '.join(skills)}")
                
        with col2:
            st.markdown("### Match Scores")
            score_col1, score_col2, score_col3 = st.columns(3)
            
            with score_col1:
                st.metric("Overall", f"{candidate.get('overall_score', 0):.1f}%")
            with score_col2:
                st.metric("Skills", f"{candidate.get('skills_score', 0):.1f}%")
            with score_col3:
                st.metric("Experience", f"{candidate.get('experience_score', 0):.1f}%")
        
        st.divider()
        st.markdown("#### Overall AI Summary")

        summary = candidate.get("ai_explanation")
        if summary:
            st.info(summary)
        else:
            st.warning("No summary was generated for this candidate.")