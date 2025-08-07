import streamlit as st
from datetime import datetime
from nlp.summarizer import summarize_text
from config import PREVIEW_TEXT_MAX_LENGTH, PREVIEW_SUMMARY_MAX_LENGTH # Import constants

def summarizer_page():
    # st.set_page_config(page_title="Summarizer", layout="centered") # REMOVED: Centralized in main.py

    st.title("🧠 Document Summarizer")
    st.markdown(
        """
        This page allows you to summarize the text extracted from your uploaded document.
        """
    )

    # Initialize history list in session state if it doesn't exist
    if 'processing_history' not in st.session_state:
        st.session_state.processing_history = []

    # Check if extracted text is available in session state
    if 'extracted_text' in st.session_state and st.session_state.extracted_text:
        text_to_summarize = st.session_state.extracted_text
        uploaded_file_name = st.session_state.uploaded_file_name

        st.info(f"Summarizing text from: `{uploaded_file_name}` (Length: {len(text_to_summarize)} characters)")

        st.subheader("Extracted Text (for Summarization)")
        # Allow user to edit the text before summarizing
        edited_text = st.text_area(
            "Review and edit text before summarizing:",
            text_to_summarize,
            height=300
        )

        st.markdown("---")
        st.subheader("Summarization Options")

        # Sliders for max_length and min_length
        max_length = st.slider(
            "Maximum summary length (words)",
            min_value=50,
            max_value=500,
            value=150,
            step=10,
            help="Controls the upper limit of the summary's length."
        )
        min_length = st.slider(
            "Minimum summary length (words)",
            min_value=10,
            max_value=max_length - 10, # Ensure min_length is less than max_length
            value=30,
            step=5,
            help="Controls the lower limit of the summary's length."
        )

        if st.button("Generate Summary"):
            if len(edited_text.strip()) < min_length:
                st.warning(f"Please provide more text (at least {min_length} characters) to summarize effectively.")
            else:
                with st.spinner("Generating summary..."):
                    summary = summarize_text(edited_text, max_length=max_length, min_length=min_length)
                    st.subheader("Generated Summary")
                    st.success(summary)

                    # Add to history, using constants for preview lengths
                    st.session_state.processing_history.append({
                        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                        "file_name": uploaded_file_name, # Use original uploaded file name
                        "extracted_text_preview": edited_text[:PREVIEW_TEXT_MAX_LENGTH] + "..." if len(edited_text) > PREVIEW_TEXT_MAX_LENGTH else edited_text,
                        "summary_preview": summary[:PREVIEW_SUMMARY_MAX_LENGTH] + "..." if len(summary) > PREVIEW_SUMMARY_MAX_LENGTH else summary
                    })
                    st.info("Summary added to history.")

    else:
        st.warning(
            "No text available for summarization. "
            "Please go to the 'Home' page to upload a document and extract text first."
        )
        if st.button("Go to Home Page"):
            st.markdown("[Click here to go to Home Page](/)")


if __name__ == "__main__":
    summarizer_page()
