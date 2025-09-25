import json
from sentence_transformers import SentenceTransformer, util
from wordcloud import WordCloud
import matplotlib.pyplot as plt

# Load master skill database from JSON
def load_skills_db(db_path: str) -> list:
    with open(db_path, 'r', encoding='utf-8') as f:
        skills = json.load(f)
    return skills  # List of skill strings

# Exact skill matching
def exact_skill_match(text: str, skills_db: list) -> set:
    text_lower = text.lower()
    matched = set()
    for skill in skills_db:
        if skill.lower() in text_lower:
            matched.add(skill)
    return matched

# Semantic skill matching using Sentence-BERT
model = SentenceTransformer('all-MiniLM-L6-v2')

def semantic_skill_match(text: str, skills_db: list, threshold=0.7) -> set:
    text_emb = model.encode([text], convert_to_tensor=True)
    skills_emb = model.encode(skills_db, convert_to_tensor=True)
    cosine_scores = util.cos_sim(text_emb, skills_emb)[0]
    matched = {skills_db[i] for i, score in enumerate(cosine_scores) if score > threshold}
    return matched

# Generate WordCloud for missing skills
def generate_wordcloud(missing_skills: set, output_file: str):
    text = ' '.join(missing_skills)
    wc = WordCloud(width=800, height=400, background_color='white').generate(text)
    plt.figure(figsize=(10, 5))
    plt.imshow(wc, interpolation='bilinear')
    plt.axis('off')
    plt.savefig(output_file)
    plt.close()

if __name__ == "__main__":
    skills_db = load_skills_db('../data/skills_db.json')
    sample_text = "Python, data analysis, SQL, machine learning"
    exact_matches = exact_skill_match(sample_text, skills_db)
    sem_matches = semantic_skill_match(sample_text, skills_db)
    missing_skills = set(skills_db) - (exact_matches | sem_matches)
    print("Exact Matches:", exact_matches)
    print("Semantic Matches:", sem_matches)
    print("Missing Skills:", missing_skills)
    generate_wordcloud(missing_skills, 'missing_skills_wordcloud.png')
