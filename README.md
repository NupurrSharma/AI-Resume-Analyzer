```markdown
# Resume and Job Description Analyzer

## Project Overview
The **Resume and Job Description Analyzer** is an AI-powered web application designed to automate and enhance the process of comparing resumes against job descriptions. Leveraging state-of-the-art natural language processing (NLP) techniques and machine learning (ML), the system performs semantic skill matching, role classification, and personalized missing skill recommendations. It provides actionable insights and rich visual reports to help recruiters make informed hiring decisions and candidates identify skill gaps for career growth.

## Features
- **Robust PDF and TXT Parsing:** Extract text from resumes and job descriptions in PDF and plain text formats.
- **Semantic Skill Matching:** Identify exact and semantically related skills using transformer-based embeddings.
- **Role Classification:** Predict candidate roles by fine-tuning BERT models on labeled resume data.
- **Role-Based Missing Skill Insights:** Recommend essential skills missing relative to the predicted job role to guide skill development.
- **Interactive Visual Analytics:** Word clouds, progress bars, radar charts, and skill gap visualizations embedded within an intuitive Streamlit dashboard.
- **Automated Reporting:** Export detailed CSV and PDF reports summarizing skill matches, predictions, and actionable recommendations.
- **Multi-Resume Support:** Batch upload and analyze multiple resumes with aggregated analytics and career trend visualization.

## Project Architecture
- **Text Extraction Module:** Uses `pdfminer.six` for PDF text extraction and native decoding for text files.
- **Skill Matcher Module:** Implements exact and semantic matching methods leveraging `sentence-transformers`.
- **Role Classifier:** Fine-tuned BERT model for classifying resumes into roles such as Data Scientist, DevOps Engineer, and Business Analyst.
- **Visualization:** Matplotlib and WordCloud generate insightful graphics integrated into the UI.
- **Report Generator:** Custom PDF and CSV export using `fpdf` and Python CSV modules.
- **Dashboard:** Streamlit app serves as the interactive front-end with user-friendly file upload and analysis views.

## Setup Instructions

### Prerequisites
- Python 3.8+
- Git

### Installation
1. Clone the repository:

   ```
   git clone https://github.com/your-username/resume-jd-analyzer.git
   cd resume-jd-analyzer
   ```

2. (Optional) Create and activate a virtual environment:

   ```
   python -m venv venv
   source venv/bin/activate  # Linux/macOS
   venv\Scripts\activate     # Windows
   ```

3. Install required packages:

   ```
   pip install -r requirements.txt
   ```

4. Prepare data folder with skills database:

   Ensure `data/skills_db.json` contains the curated list of skills, e.g.:

   ```
   [
     "Python",
     "Machine Learning",
     "SQL",
     "AWS",
     "Docker",
     "Kubernetes",
     "Data Visualization",
     "Deep Learning",
     "Excel",
     "CI/CD"
   ]
   ```

### Running the Application

Launch the Streamlit dashboard with:

```
streamlit run app.py
```

Open the provided local URL (http://localhost:8501) in your browser.

## Usage Guide

1. Upload one or more resumes (PDF or TXT) in the **Resume(s)** uploader.
2. Upload a single job description (PDF or TXT) file.
3. The app analyzes the resume(s) against the job description, displaying:
   - Skill matches (exact and semantic)
   - Recommended keywords for optimization
   - Predicted role with confidence probabilities
   - Role-based missing skill recommendations
   - Interactive visual charts and word clouds
4. Generate downloadable CSV and PDF reports summarizing the analysis.

## Code Structure

```
.
├── app.py               # Main Streamlit application
├── data/
│   └── skills_db.json   # Skills database JSON file
├── outputs/             # Generated images and reports
├── requirements.txt     # Python dependencies
└── scripts/
    ├── extract_text.py
    ├── skill_matcher.py
    ├── keyword_extractor.py
    ├── semantic_match.py
    ├── ml_models.py
    ├── visualizations.py
    └── report_generator.py
```

## Future Work

- Expand labeled datasets for broader role classification coverage.
- Implement advanced clustering and career progression analyses.
- Enhance UI/UX with dynamic filters, multi-resume comparison, and interactive visualizations.
- Integrate with external HR systems and job boards for automated talent pipelines.
- Add support for more document formats and multilingual parsing.

## Contributing

Contributions are welcome! Please open issues or pull requests with suggestions or improvements.

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

## Contact

For questions, feedback, or collaboration opportunities, contact:

**Your Name**  
Email: nynapar03@gmail.com 
GitHub: [NupurrSharma](https://github.com/NupurrSharma)  

---

Thank you for checking out this project! Your feedback and contributions help make it better.
```

***

