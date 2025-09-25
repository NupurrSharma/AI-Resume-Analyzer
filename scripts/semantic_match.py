from sentence_transformers import SentenceTransformer, util

model = SentenceTransformer('all-MiniLM-L6-v2')

def semantic_similarity_score(text1: str, text2: str) -> float:
    """
    Calculate semantic similarity score between two texts
    using Sentence-BERT embeddings and cosine similarity.
    Returns score between 0 and 1.
    """
    emb1 = model.encode(text1, convert_to_tensor=True)
    emb2 = model.encode(text2, convert_to_tensor=True)
    score = util.cos_sim(emb1, emb2).item()
    return score

if __name__ == "__main__":
    resume_text = "Experienced software engineer with expertise in Python and cloud computing."
    jd_text = "Looking for a software developer skilled in Python and AWS cloud."
    score = semantic_similarity_score(resume_text, jd_text)
    print(f"Semantic Similarity Score: {score:.4f}")
