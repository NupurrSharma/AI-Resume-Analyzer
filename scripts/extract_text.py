import os
from pdfminer.high_level import extract_text as pdf_extract_text

def extract_text_from_pdf(file_path: str) -> str:
    """Extract text content from PDF file."""
    try:
        text = pdf_extract_text(file_path)
        return text
    except Exception as e:
        print(f"Error reading PDF {file_path}: {e}")
        return ""

def extract_text_from_txt(file_path: str) -> str:
    """Extract text content from plain text file."""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            text = f.read()
        return text
    except Exception as e:
        print(f"Error reading TXT {file_path}: {e}")
        return ""

def extract_text(file_path: str) -> str:
    """Auto-detect file type and extract text."""
    _, ext = os.path.splitext(file_path)
    ext = ext.lower()
    if ext == '.pdf':
        return extract_text_from_pdf(file_path)
    elif ext == '.txt':
        return extract_text_from_txt(file_path)
    else:
        print(f"Unsupported file type: {ext}")
        return ""

if __name__ == "__main__":
    # Simple test on sample files - update paths as needed
    test_pdf = "../data/sample_resumes/sample_resume.pdf"
    test_txt = "../data/sample_jds/sample_jd.txt"
    print("PDF Text Extract:", extract_text(test_pdf)[:500])
    print("TXT Text Extract:", extract_text(test_txt)[:500])
