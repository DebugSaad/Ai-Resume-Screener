from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

model = SentenceTransformer('all-MiniLM-L6-v2')

def _get_similarity(text1: str, text2: str) -> float:
    """Helper function to calculate math similarity between two strings."""
    if not text1 or not text2:
        return 0.0
    embeddings = model.encode([text1, text2])
    score = float(cosine_similarity(embeddings[0].reshape(1, -1), embeddings[1].reshape(1, -1))[0][0])
    return max(0.0, round(score * 100, 2))

def calculate_detailed_scores(jd_text: str, raw_resume: str, structured_data: dict) -> dict:

    overall = _get_similarity(jd_text, raw_resume)

    skills_list = structured_data.get("skills", [])
    skills_text = ", ".join(skills_list) if skills_list else "No skills provided"
    skills_score = _get_similarity(jd_text, skills_text)

    years = structured_data.get("years_of_experience")
    exp_text = f"Candidate has {years} years of professional experience." if years else "Entry level, no experience."
    exp_score = _get_similarity(jd_text, exp_text)
    
    return {
        "overall_score": overall,
        "skills_score": skills_score,
        "experience_score": exp_score
    }