import streamlit as st
import os

def handle_uploaded_file(uploaded_file):
    """
    Handles the uploaded file. For the MVP, it simply returns the file object.
    In a more complex scenario, this function could save the file to a temporary
    location, a specific input directory, or cloud storage.

    Args:
        uploaded_file (streamlit.runtime.uploaded_file_manager.UploadedFile):
            The file object uploaded via st.file_uploader.

    Returns:
        streamlit.runtime.uploaded_file_manager.UploadedFile or None:
            The uploaded file object if valid, otherwise None.
    """
    if uploaded_file is not None:
        # In this MVP, we are directly passing the file object to the OCR function.
        # This avoids saving to disk unless explicitly needed by the OCR library.
        # If you needed to save it, you would do something like:
        # file_path = os.path.join("data", "input_docs", uploaded_file.name)
        # with open(file_path, "wb") as f:
        #     f.write(uploaded_file.getbuffer())
        # return file_path
        return uploaded_file
    return None

