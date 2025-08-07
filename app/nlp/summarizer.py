import streamlit as st
from transformers import pipeline
from app.config import DEFAULT_SUMMARIZER_MODEL # Changed to absolute import

# Load the summarization pipeline
@st.cache_resource
def load_summarizer_model():
    """
    Loads the HuggingFace summarization pipeline.
    Uses st.cache_resource to cache the model, preventing it from reloading
    every time the Streamlit app reruns.
    """
    st.info(f"Loading summarization model: `{DEFAULT_SUMMARIZER_MODEL}`. This may take a moment.")
    try:
        summarizer = pipeline("summarization", model=DEFAULT_SUMMARIZER_MODEL)
        st.success("Summarization model loaded successfully!")
        return summarizer
    except Exception as e:
        st.error(f"Error loading summarization model: {e}")
        st.markdown(
            "Please ensure you have an active internet connection to download the model, "
            "or check your `transformers` and `torch` installations."
        )
        return None

summarizer_pipeline = load_summarizer_model()

def summarize_text(text, max_length=150, min_length=30):
    """
    Summarizes the given text using the loaded HuggingFace summarization model.

    Args:
        text (str): The input text to be summarized.
        max_length (int): The maximum length of the generated summary.
        min_length (int): The minimum length of the generated summary.

    Returns:
        str: The summarized text, or an error message if summarization fails.
    """
    if not summarizer_pipeline:
        return "Summarization model not loaded. Please check logs for errors."

    if not text or len(text.strip()) < min_length:
        return "Not enough text to summarize effectively."

    try:
        # The summarizer pipeline expects a list of texts
        summary = summarizer_pipeline(
            text,
            max_length=max_length,
            min_length=min_length,
            do_sample=False # Set to False for deterministic output
        )
        # The result is a list of dictionaries, extract the summary text
        return summary[0]['summary_text']
    except Exception as e:
        st.error(f"An error occurred during summarization: {e}")
        st.exception(e)
        return "Summarization failed."
