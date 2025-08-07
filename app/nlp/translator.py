import streamlit as st
from transformers import pipeline
from app.config import DEFAULT_TRANSLATION_SOURCE_LANG # Changed to absolute import

# Define a dictionary of common language codes and their corresponding MarianMT models
# You can expand this list based on your needs.
# Format: {target_language_code: model_name}
# Note: For multi-directional translation, you might need models like 'Helsinki-NLP/opus-mt-en-fr'
# For simplicity, we'll assume translation from English to target languages for now.
# If you need to translate from other source languages, the model name format changes,
# e.g., 'Helsinki-NLP/opus-mt-fr-en' for French to English.

# Cache the pipeline loading to prevent re-downloads/re-initializations
@st.cache_resource
def load_translator_pipeline(src_lang, tgt_lang):
    """
    Loads a HuggingFace translation pipeline for a specific language pair.
    Uses st.cache_resource to cache the model.
    """
    model_name = f"Helsinki-NLP/opus-mt-{src_lang}-{tgt_lang}"
    st.info(f"Loading translation model: `{model_name}`. This may take a moment.")
    try:
        translator = pipeline("translation", model=model_name)
        st.success(f"Translation model `{model_name}` loaded successfully!")
        return translator
    except Exception as e:
        st.error(f"Error loading translation model `{model_name}`: {e}")
        st.markdown(
            "Please ensure you have an active internet connection to download the model, "
            "or check your `transformers` and `torch` installations."
        )
        return None

def translate_text(text, target_language, source_language=DEFAULT_TRANSLATION_SOURCE_LANG):
    """
    Translates the given text to the target language.

    Args:
        text (str): The input text to be translated.
        target_language (str): The ISO 639-1 code of the target language (e.g., 'fr', 'es').
        source_language (str): The ISO 639-1 code of the source language (default from config).

    Returns:
        str: The translated text, or an error message if translation fails.
    """
    if not text.strip():
        return "No text provided for translation."

    # Added explicit check for same source and target language
    if source_language == target_language:
        st.info(f"Source language '{source_language}' is same as target language. Returning original text.")
        return text

    # Load the specific translator pipeline for the selected language pair
    translator_pipeline = load_translator_pipeline(source_language, target_language)

    if not translator_pipeline:
        return "Translation model not loaded. Please check logs for errors."

    try:
        # The translation pipeline expects a list of texts
        translated_result = translator_pipeline(text)
        # The result is a list of dictionaries, extract the translated text
        return translated_result[0]['translation_text']
    except Exception as e:
        st.error(f"An error occurred during translation: {e}")
        st.exception(e)
        return "Failed to translate text."
