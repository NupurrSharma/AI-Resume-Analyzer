# scripts/keyword_extractor.py
from keybert import KeyBERT

# Initialize KeyBERT model
kw_model = KeyBERT()

def extract_keywords(text: str, top_n=15) -> list:
    """
    Extract keywords using KeyBERT from input text.
    Returns a list of keywords with scores.
    """
    # We constrain the model to find phrases of 1, 2, or 3 words.
    keywords = kw_model.extract_keywords(
        text,
        keyphrase_ngram_range=(1, 3),
        stop_words='english',
        top_n=top_n
    )
    return keywords