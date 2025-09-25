from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def calculate_similarity(resume_text, jd_text):
    """Cosine similarity between Resume and JD"""
    documents = [resume_text, jd_text]
    tfidf = TfidfVectorizer().fit_transform(documents)
    similarity = cosine_similarity(tfidf[0:1], tfidf[1:2])
    return float(similarity[0][0] * 100)  # Return percentage
