import streamlit as st
import os
from PIL import Image
from datetime import datetime

# Import functions from our components
from components.upload_handler import handle_uploaded_file
from components.ocr import perform_ocr
from nlp.summarizer import summarize_text
from config import PREVIEW_TEXT_MAX_LENGTH, PREVIEW_SUMMARY_MAX_LENGTH # Import constants

def main():
    # Centralized page configuration - should only be called once at the very beginning of the app
    st.set_page_config(page_title="AI Document Analyzer", layout="centered")

    st.title("📄 AI Document Analyzer - Home")
    st.markdown(
        """
        Upload an image or PDF document here. The extracted text will be available
        for analysis, summarization, and translation on the other pages.
        """
    )

    uploaded_file = st.file_uploader(
        "Upload a document (Image or PDF)",
        type=["png", "jpg", "jpeg", "pdf"],
        help="Supported formats: PNG, JPG, PDF"
    )

    # Initialize session state variables if they don't exist
    if 'extracted_text' not in st.session_state:
        st.session_state.extracted_text = ""
    if 'uploaded_file_name' not in st.session_state:
        st.session_state.uploaded_file_name = "None"
    if 'processing_history' not in st.session_state:
        st.session_state.processing_history = []

    if uploaded_file is not None:
        file_type = uploaded_file.type
        st.success(f"File uploaded: {uploaded_file.name} (Type: {file_type})")

        # Display a preview of the uploaded file
        if "image" in file_type:
            try:
                image = Image.open(uploaded_file)
                st.image(image, caption="Uploaded Image Preview", use_column_width=True)
            except Exception as e:
                st.error(f"Error displaying image: {e}")
        elif "pdf" in file_type:
            st.write("PDF file uploaded. No direct preview available, but it will be processed.")

        # Process the file on button click
        if st.button("Extract Text and Summarize (for History)"): # Changed button text for clarity
            with st.spinner("Processing document..."):
                try:
                    processed_file_object = handle_uploaded_file(uploaded_file)

                    if processed_file_object:
                        extracted_text = perform_ocr(processed_file_object, file_type)

                        if extracted_text:
                            st.session_state.extracted_text = extracted_text
                            st.session_state.uploaded_file_name = uploaded_file.name
                            st.subheader("Extracted Text Preview")
                            st.expander("Click to view extracted text").write(extracted_text[:1000] + "..." if len(extracted_text) > 1000 else extracted_text)
                            st.success("Text extracted and stored! Now navigate to other pages for analysis.")

                            # Also perform a quick summary for history logging
                            # Using default lengths for history summary, can be configured in config.py
                            history_summary = summarize_text(extracted_text, max_length=100, min_length=20)

                            # Add to history, using constants for preview lengths
                            st.session_state.processing_history.append({
                                "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                                "file_name": uploaded_file.name,
                                "extracted_text_preview": extracted_text[:PREVIEW_TEXT_MAX_LENGTH] + "..." if len(extracted_text) > PREVIEW_TEXT_MAX_LENGTH else extracted_text,
                                "summary_preview": history_summary[:PREVIEW_SUMMARY_MAX_LENGTH] + "..." if len(history_summary) > PREVIEW_SUMMARY_MAX_LENGTH else history_summary
                            })
                            st.info("Document added to history.")

                        else:
                            st.session_state.extracted_text = ""
                            st.session_state.uploaded_file_name = "None"
                            st.warning("No text could be extracted from the document.")
                    else:
                        st.session_state.extracted_text = ""
                        st.session_state.uploaded_file_name = "None"
                        st.error("Failed to process the uploaded file.")

                except Exception as e:
                    st.session_state.extracted_text = ""
                    st.session_state.uploaded_file_name = "None"
                    st.error(f"An error occurred during analysis: {e}")
                    st.exception(e) # Display full traceback for debugging
    else:
        st.info("Upload a document to begin. The extracted text will be available across all analysis pages.")
        if st.session_state.extracted_text:
            st.markdown(f"**Currently loaded text from:** `{st.session_state.uploaded_file_name}` (Length: {len(st.session_state.extracted_text)} characters)")
            st.expander("View current extracted text").write(st.session_state.extracted_text[:1000] + "..." if len(st.session_state.extracted_text) > 1000 else st.session_state.extracted_text)
        else:
            st.markdown("No document loaded yet.")


if __name__ == "__main__":
    main()
