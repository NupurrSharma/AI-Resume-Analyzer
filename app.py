import streamlit as st
import pandas as pd
import plotly.express as px
import os

# This structure assumes your logic files are in a 'scripts' directory.
# For best practice, ensure you have an empty __init__.py file in the 'scripts' folder.
from scripts.skill_matcher import load_skills_db, exact_skill_match, semantic_skill_match, generate_wordcloud
from scripts.keyword_extractor import extract_keywords
from scripts.semantic_match import semantic_similarity_score
from scripts.ml_models import load_role_dataset, train_role_classifier, predict_role
from scripts.utils import extract_text_from_file  # Import the extractor with the cleaning function

# --- App Configuration ---
st.set_page_config(page_title="AI Resume Analyzer", layout="wide", page_icon="📄")

# --- Hardcoded Data & Mappings ---
# For a real-world app, this would be managed in a database or external config file.
role_skills_map = {
    "Data Scientist": {"Python", "Machine Learning", "Statistics", "Data Visualization", "Deep Learning", "SQL",
                       "Pandas", "NumPy"},
    "DevOps Engineer": {"AWS", "Docker", "Kubernetes", "CI/CD", "Linux", "Terraform", "Ansible", "Jenkins"},
    "Business Analyst": {"Excel", "Data Analysis", "Communication", "Reporting", "SQL", "Tableau", "Power BI"},
}


# --- Cached Functions for Performance ---
@st.cache_data
def get_trained_role_classifier():
    """Loads sample data and trains a classifier. In a production app, you would load a pre-trained model file."""
    roles = ["Data Scientist", "DevOps Engineer", "Business Analyst"]
    sample_resumes = [
        "Experienced data scientist with Python and ML skills, pandas, numpy, and deep learning.",
        "DevOps engineer with AWS and Kubernetes, CI/CD, Jenkins, and Terraform experience.",
        "Business analyst skilled in Excel and reporting, Tableau, Power BI, and SQL."
    ]
    X, y, le = load_role_dataset(sample_resumes, roles)
    clf = train_role_classifier(X, y)
    return clf, le


def get_role_based_missing_skills(role_probs, matched_skills, role_skills_map):
    """Identifies essential skills that are missing for the top predicted role."""
    if not role_probs: return None, set()
    top_role = max(role_probs, key=role_probs.get)
    essential_skills = role_skills_map.get(top_role, set())
    return top_role, essential_skills - matched_skills


# --- Main App UI ---
st.title("📄 AI Resume & Job Description Analyzer")
st.markdown(
    "Upload a resume and a job description to generate an in-depth analysis of skill matches, role predictions, and more.")

# --- File Uploader Section ---
col1, col2 = st.columns(2)
with col1:
    uploaded_resume = st.file_uploader("1. Upload Your Resume (PDF/TXT)", type=['pdf', 'txt'])
with col2:
    uploaded_jd = st.file_uploader("2. Upload the Job Description (PDF/TXT)", type=['pdf', 'txt'])

# --- Analysis Trigger ---
if uploaded_resume and uploaded_jd:
    os.makedirs('outputs', exist_ok=True)

    with st.spinner('Performing deep analysis... this might take a moment...'):
        # --- 1. PROCESSING & ANALYSIS ---
        jd_text = extract_text_from_file(uploaded_jd)
        resume_text = extract_text_from_file(uploaded_resume)  # This now uses the cleaning function
        skills_db = load_skills_db('data/skills_db.json')

        matched_skills = exact_skill_match(resume_text, skills_db).union(semantic_skill_match(resume_text, skills_db))
        missing_skills_from_db = set(skills_db) - matched_skills
        keywords_from_resume = extract_keywords(resume_text)  # This will now use the clean text
        semantic_score = semantic_similarity_score(resume_text, jd_text)
        skill_match_percent = len(matched_skills) / len(skills_db) * 100 if skills_db else 0

        clf, le = get_trained_role_classifier()
        role_probs = predict_role(resume_text, clf, le)
        top_role, missing_essentials = get_role_based_missing_skills(role_probs, matched_skills, role_skills_map)

    # --- 4. POLISHED REPORTING SECTION ---
    st.markdown("---")
    st.header("📊 Analysis Report")

    # --- Top KPIs ---
    st.subheader("Key Performance Indicators (KPIs)")
    kpi1, kpi2 = st.columns(2)
    kpi1.metric(label="Semantic Similarity Score", value=f"{semantic_score:.1%}")
    kpi2.metric(label="Keyword Skill Match", value=f"{skill_match_percent:.1f}%")
    st.progress(int(skill_match_percent))

    st.markdown("---")

    # --- Role Prediction & Essential Skills ---
    st.subheader("AI Role Prediction")
    pred_col1, pred_col2 = st.columns([2, 1])
    with pred_col1:
        role_df = pd.DataFrame(list(role_probs.items()), columns=['Role', 'Probability']).sort_values(by='Probability',
                                                                                                      ascending=True)
        role_df['Probability'] *= 100

        # FIXED CHART: Set the x-axis range from 0 to 100 for accurate scaling
        fig = px.bar(role_df, x='Probability', y='Role', orientation='h',
                     text=role_df['Probability'].apply(lambda x: f'{x:.1f}%'),
                     color_discrete_sequence=['#4B8BBE'])  # A more formal color
        fig.update_layout(showlegend=False, yaxis_title="", xaxis_title="Probability (%)",
                          margin=dict(l=0, r=0, t=0, b=0), height=250,
                          xaxis_range=[0, 100])  # <-- THE FIX IS HERE
        st.plotly_chart(fig, use_container_width=True)

    with pred_col2:
        st.markdown(f"**Top Predicted Role:**")
        st.success(f"### {top_role}")
        st.markdown(f"**Important Missing Skills for this Role:**")
        if missing_essentials:
            st.warning(', '.join(sorted(missing_essentials)))
        else:
            st.success("No essential skills missing!")

    st.markdown("---")

    # --- Detailed Skill Analysis in Tabs ---
    st.subheader("Detailed Skill Analysis")
    tab1, tab2, tab3 = st.tabs(["✅ Matched Skills", "❌ Missing Skills", "🧠 AI Recommended Keywords"])

    with tab1:
        st.write(f"**Total Matched Skills: {len(matched_skills)}**")
        st.info(', '.join(sorted(matched_skills)))

    with tab2:
        st.write(f"**Missing Skills (from our database): {len(missing_skills_from_db)}**")
        st.warning(', '.join(sorted(missing_skills_from_db)))

        wc_file = "outputs/wordcloud_missing.png"
        if missing_skills_from_db:
            generate_wordcloud(missing_skills_from_db, wc_file)
            st.image(wc_file, caption="WordCloud of skills missing from your resume.")

    with tab3:
        st.write("**Top 15 keywords extracted by the AI from your resume:**")
        # Display keywords as nice "pills" for a cleaner look
        keyword_pills = " ".join([
                                     f"<span style='background-color: #2a3a57; border-radius: 5px; padding: 5px; margin: 2px; display: inline-block;'>{kw[0]}</span>"
                                     for kw in keywords_from_resume])
        st.markdown(keyword_pills, unsafe_allow_html=True)
        st.info("These are terms the AI found important in your resume. Ensure they align with the target job!")
else:
    st.info("Please upload a resume and a job description to begin the analysis.")

