import streamlit as st
import spacy
from collections import Counter
from app.config import DEFAULT_SPACY_MODEL # Changed to absolute import

# Load spaCy model for tokenization and stop word removal (cache it)
@st.cache_resource
def load_spacy_model_for_topics():
    """
    Loads the spaCy English language model for tokenization and stop word removal.
    This is used for extracting top keywords/phrases.
    """
    st.info(f"Loading spaCy model for topic modeling... ({DEFAULT_SPACY_MODEL})")
    try:
        nlp = spacy.load(DEFAULT_SPACY_MODEL)
        st.success("spaCy model loaded for topic modeling!")
        return nlp
    except Exception as e:
        st.error(f"Error loading spaCy model for topic modeling: {e}")
        st.markdown(
            f"Please ensure you have installed the spaCy model by running: "
            f"`python -m spacy download {DEFAULT_SPACY_MODEL}` in your terminal."
        )
        return None

nlp_topic_model = load_spacy_model_for_topics()

def get_top_n_words(text, n=20):
    """
    Extracts the top N most common words from the text,
    excluding stop words and punctuation, using spaCy.

    Args:
        text (str): The input text to analyze.
        n (int): The number of top words to return.

    Returns:
        list: A list of tuples, where each tuple is (word, frequency).
    """
    if not nlp_topic_model:
        return []
    if not text.strip():
        return []

    doc = nlp_topic_model(text.lower()) # Process the text
    
    # Filter out stop words and punctuation, and count word frequencies
    words = [token.text for token in doc if token.is_alpha and not token.is_stop]
    word_counts = Counter(words)
    
    return word_counts.most_common(n)
