import streamlit as st
import spacy
from app.config import DEFAULT_SPACY_MODEL # Changed to absolute import

# Load spaCy model for NER (cache it to avoid reloading on every rerun)
@st.cache_resource
def load_spacy_model():
    """
    Loads the spaCy English language model for Named Entity Recognition.
    Uses st.cache_resource to cache the model.
    """
    st.info(f"Loading spaCy model for NER... ({DEFAULT_SPACY_MODEL})")
    try:
        # Download if not present, then load
        # You might need to run: python -m spacy download en_core_web_sm
        nlp = spacy.load(DEFAULT_SPACY_MODEL)
        st.success("spaCy model loaded successfully!")
        return nlp
    except Exception as e:
        st.error(f"Error loading spaCy model: {e}")
        st.markdown(
            f"Please ensure you have installed the spaCy model by running: "
            f"`python -m spacy download {DEFAULT_SPACY_MODEL}` in your terminal."
        )
        return None

nlp_model = load_spacy_model()

def perform_ner(text):
    """
    Performs Named Entity Recognition using spaCy.

    Args:
        text (str): The input text to analyze.

    Returns:
        list: A list of tuples, where each tuple contains (entity_text, entity_label).
    """
    if not text or not text.strip(): # Added check for empty or whitespace-only text
        return []
    if not nlp_model:
        return []
    doc = nlp_model(text)
    entities = [(ent.text, ent.label_) for ent in doc.ents]
    return entities
