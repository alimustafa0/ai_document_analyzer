# app/config.py

# --- NLP Model Configurations ---
# Default summarization model.
# 't5-small' is good for quick testing. 'sshleifer/distilbart-cnn-12-6' is a common choice.
DEFAULT_SUMMARIZER_MODEL = "t5-small"

# Default translation source and target languages.
# These models are dynamically loaded based on user selection in the Translator page.
# The format is 'Helsinki-NLP/opus-mt-{source_lang}-{target_lang}'
DEFAULT_TRANSLATION_SOURCE_LANG = "en"

# Default target languages for the translator dropdown
# Key: Display Name, Value: ISO 639-1 code
SUPPORTED_TRANSLATION_TARGET_LANGS = {
    "French (fr)": "fr",
    "Spanish (es)": "es",
    "German (de)": "de",
    "Italian (it)": "it",
    "Portuguese (pt)": "pt",
    "Arabic (ar)": "ar",
    "Chinese (zh)": "zh", # Simplified Chinese
    "Japanese (ja)": "ja",
    "Korean (ko)": "ko",
    "Russian (ru)": "ru",
    "Hindi (hi)": "hi",
}

# spaCy model for NER and keyword extraction
DEFAULT_SPACY_MODEL = "en_core_web_sm"

# --- Document Processing Configurations ---
# Max length for text previews in history/UI
PREVIEW_TEXT_MAX_LENGTH = 150
PREVIEW_SUMMARY_MAX_LENGTH = 150

# --- File Paths (Relative to project root, if applicable) ---
# These are conceptual for now, as current MVP doesn't save files to disk
INPUT_DOCS_DIR = "data/input_docs"
OUTPUT_RESULTS_DIR = "data/output_results"
LOGS_DIR = "data/logs"

# --- Streamlit UI Configurations ---
DEFAULT_PAGE_LAYOUT = "centered" # Can be "centered" or "wide"
APP_TITLE = "AI Document Analyzer"

# --- API Keys (Placeholder - not used in current MVP) ---
# OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
# GOOGLE_TRANSLATE_API_KEY = os.getenv("GOOGLE_TRANSLATE_API_KEY")

