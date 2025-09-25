import re
from pdfminer.high_level import extract_text_to_fp
import io


def clean_text(text: str) -> str:
    """
    Cleans raw text by removing extra whitespace, newlines, and
    inserting spaces between concatenated words (e.g., 'wordOne' -> 'word One').
    """
    # Remove newlines and tabs
    text = text.replace('\n', ' ').replace('\r', ' ').replace('\t', ' ')
    # Add space between a lowercase letter and an uppercase letter (camelCase)
    text = re.sub(r'(?<=[a-z])(?=[A-Z])', ' ', text)
    # Remove multiple spaces
    text = re.sub(r'\s+', ' ', text).strip()
    return text


def extract_text_from_file(uploaded_file):
    """Extracts and cleans text from uploaded PDF or TXT file."""
    raw_text = ""
    if not uploaded_file:
        return ""

    if uploaded_file.type == "application/pdf":
        try:
            output_string = io.StringIO()
            extract_text_to_fp(uploaded_file, output_string)
            raw_text = output_string.getvalue()
        except Exception as e:
            return f"Error reading PDF: {e}"
    elif uploaded_file.type == "text/plain":
        raw_text = uploaded_file.getvalue().decode('utf-8', errors='ignore')

    # Clean the extracted text before returning
    return clean_text(raw_text)

