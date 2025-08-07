import streamlit as st
from nlp.translator import translate_text # Import the translation function
from config import SUPPORTED_TRANSLATION_TARGET_LANGS # Import supported languages from config

def translator_page():
    # st.set_page_config(page_title="Translator", layout="centered") # REMOVED: Centralized in main.py

    st.title("🌐 Document Translator")
    st.markdown(
        """
        Translate the extracted text into various languages.
        """
    )

    # Check if extracted text is available in session state
    if 'extracted_text' in st.session_state and st.session_state.extracted_text:
        text_to_translate = st.session_state.extracted_text
        uploaded_file_name = st.session_state.uploaded_file_name

        st.info(f"Translating text from: `{uploaded_file_name}` (Length: {len(text_to_translate)} characters)")

        st.subheader("Extracted Text (for Translation)")
        # Allow user to edit the text before translating
        edited_text = st.text_area(
            "Review and edit text before translating:",
            text_to_translate,
            height=300
        )

        st.markdown("---")
        st.subheader("Translation Options")

        # Use SUPPORTED_TRANSLATION_TARGET_LANGS from config.py
        selected_lang_name = st.selectbox(
            "Select Target Language:",
            options=list(SUPPORTED_TRANSLATION_TARGET_LANGS.keys()),
            help="Choose the language you want to translate the text into."
        )
        target_lang_code = SUPPORTED_TRANSLATION_TARGET_LANGS[selected_lang_name]

        if st.button("Translate Text"):
            if not edited_text.strip():
                st.warning("Please provide text to translate.")
            else:
                with st.spinner(f"Translating to {selected_lang_name}..."):
                    # Assuming source language is English ("en") for now as per nlp/translator.py
                    translated_text = translate_text(edited_text, target_lang_code, source_language="en")
                    st.subheader(f"Translated Text ({selected_lang_name})")
                    st.success(translated_text)
    else:
        st.warning(
            "No text available for translation. "
            "Please go to the 'Home' page to upload a document and extract text first."
        )
        if st.button("Go to Home Page"):
            st.markdown("[Click here to go to Home Page](/)")


if __name__ == "__main__":
    translator_page()
