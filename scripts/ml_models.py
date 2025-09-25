from sklearn.linear_model import LogisticRegression
from sklearn.cluster import KMeans
from sklearn.preprocessing import LabelEncoder
from sentence_transformers import SentenceTransformer
import numpy as np

# Initialize SentenceTransformer model once
embedding_model = SentenceTransformer('all-MiniLM-L6-v2')

def load_role_dataset(resume_texts: list, roles: list):
    """
    Encode resumes with Sentence-BERT and encode role labels.
    Returns: X embeddings, y encoded labels, label encoder
    """
    X = embedding_model.encode(resume_texts)
    le = LabelEncoder()
    y = le.fit_transform(roles)
    return X, y, le

def train_role_classifier(X, y):
    """
    Train logistic regression classifier on embeddings and labels.
    Returns trained classifier.
    """
    clf = LogisticRegression(max_iter=500)
    clf.fit(X, y)
    return clf

def predict_role(resume_text, clf, le):
    """
    Predict role probabilities for a new resume text.
    Returns dict: {role_label: probability}
    """
    emb = embedding_model.encode([resume_text])
    probs = clf.predict_proba(emb)[0]
    role_probs = {le.classes_[i]: float(probs[i]) for i in range(len(probs))}
    return role_probs

def cluster_resumes(resume_texts, n_clusters=3):
    """
    Cluster resumes using embeddings + KMeans.
    Returns cluster labels array and trained KMeans model.
    """
    X = embedding_model.encode(resume_texts)
    kmeans = KMeans(n_clusters=n_clusters, random_state=42)
    clusters = kmeans.fit_predict(X)
    return clusters, kmeans

def skill_gap_predictor(missing_skills: set):
    """
    Simplistic skill gap predictor.
    Return top skills from missing_skills for recommendation (dummy).
    """
    return list(missing_skills)[:3]

if __name__ == "__main__":
    # Example usage
    resumes = [
        "Experienced data scientist with Python and ML skills.",
        "DevOps engineer with expertise in AWS and Kubernetes.",
        "Business analyst skilled in Excel and data visualization."
    ]
    roles = ["Data Scientist", "DevOps Engineer", "Business Analyst"]

    X, y, le = load_role_dataset(resumes, roles)
    clf = train_role_classifier(X, y)

    test_resume = "Skilled in Python, data science, machine learning, and deep learning."
    predictions = predict_role(test_resume, clf, le)
    print("Role prediction probabilities:", predictions)

    clusters, _ = cluster_resumes(resumes, n_clusters=2)
    print("Resume clusters:", clusters)

    missing_skills = {"AWS", "Docker", "TensorFlow"}
    recommendations = skill_gap_predictor(missing_skills)
    print("Recommended skill improvements:", recommendations)
