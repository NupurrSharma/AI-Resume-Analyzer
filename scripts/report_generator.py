import csv
import os
from fpdf import FPDF

def export_skills_to_csv(matched_skills: set, missing_skills: set, output_file: str):
    with open(output_file, mode='w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['Matched Skills'])
        for skill in sorted(matched_skills):
            writer.writerow([skill])
        writer.writerow([])
        writer.writerow(['Missing Skills'])
        for skill in sorted(missing_skills):
            writer.writerow([skill])

class PDFReport(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 16)
        self.cell(0, 10, 'Resume Analysis Report', ln=True, align='C')

    def chapter_title(self, title):
        self.set_font('Arial', 'B', 12)
        self.cell(0, 10, title, ln=True)
        self.ln(4)

    def chapter_body(self, text):
        self.set_font('Arial', '', 12)
        self.multi_cell(0, 10, text)
        self.ln()

    def add_image(self, image_path, w=0, h=0):
        if os.path.exists(image_path):
            self.image(image_path, x=None, y=None, w=w, h=h)
            self.ln()

def generate_pdf_report(output_path: str,
                        semantic_score: float,
                        skill_match_percent: float,
                        matched_skills: set,
                        missing_skills: set,
                        wordcloud_img_path: str,
                        recommended_keywords: list,
                        role_predictions: dict,
                        progress_bar_img_path: str,
                        missing_essential_skills: set = None):
    pdf = PDFReport()
    pdf.add_page()

    pdf.chapter_title('Semantic Similarity Score')
    pdf.chapter_body(f"{semantic_score:.2f}")

    pdf.chapter_title('Skill Match Percentage')
    pdf.chapter_body(f"{skill_match_percent:.2f}%")

    pdf.chapter_title('Top Matched Skills')
    pdf.chapter_body(', '.join(sorted(matched_skills)))

    pdf.chapter_title('Top Missing Skills')
    pdf.chapter_body(', '.join(sorted(missing_skills)))

    pdf.chapter_title('WordCloud of Missing Skills')
    pdf.add_image(wordcloud_img_path, w=150)

    pdf.chapter_title('Recommended Keywords')
    keywords_text = ', '.join([kw for kw, _ in recommended_keywords])
    pdf.chapter_body(keywords_text)

    pdf.chapter_title('Role Prediction Probabilities')
    for role, prob in sorted(role_predictions.items(), key=lambda x: x[1], reverse=True):
        pdf.chapter_body(f"{role}: {prob*100:.2f}%")

    if missing_essential_skills:
        pdf.chapter_title('Important Missing Skills for Predicted Role')
        pdf.chapter_body(', '.join(sorted(missing_essential_skills)))

    pdf.chapter_title('Skill Match Progress')
    pdf.add_image(progress_bar_img_path, w=100)

    pdf.output(output_path)
