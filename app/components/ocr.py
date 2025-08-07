import streamlit as st
from PIL import Image
import pytesseract
from pdf2image import convert_from_bytes
import io

# Import the clean_text function from utils
from .utils import clean_text

# Optional: Set the path to the Tesseract executable if it's not in your PATH
# pytesseract.pytesseract.tesseract_cmd = r'/usr/local/bin/tesseract' # Example for macOS/Linux
# pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe' # Example for Windows

def perform_ocr(file_object, file_type):
    """
    Performs Optical Character Recognition (OCR) on an uploaded file.
    Supports image files (PNG, JPG) and PDF files.
    The extracted text is then cleaned using the clean_text utility function.

    Args:
        file_object (streamlit.runtime.uploaded_file_manager.UploadedFile):
            The file object uploaded via st.file_uploader.
        file_type (str): The MIME type of the uploaded file (e.g., "image/png", "application/pdf").

    Returns:
        str: The extracted and cleaned text from the document, or an empty string if OCR fails or type is unsupported.
    """
    extracted_text = ""
    try:
        if "image" in file_type:
            # For image files (PNG, JPG, JPEG)
            image = Image.open(file_object)
            extracted_text = pytesseract.image_to_string(image)
            st.success("OCR completed for image.")
        elif "pdf" in file_type:
            # For PDF files
            # Convert PDF to a list of PIL images
            # Use file_object.getvalue() to get bytes from UploadedFile
            images = convert_from_bytes(file_object.getvalue())
            st.info(f"Processing {len(images)} page(s) from PDF...")
            for i, image in enumerate(images):
                page_text = pytesseract.image_to_string(image)
                extracted_text += page_text + "\n\n" # Add double newline for separation between pages
            st.success("OCR completed for PDF.")
        else:
            st.error("Unsupported file type for OCR. Please upload an image or PDF.")
            return "" # Return empty string immediately for unsupported types

    except pytesseract.TesseractNotFoundError:
        st.error(
            "Tesseract OCR engine not found. "
            "Please install Tesseract and ensure it's in your system's PATH, "
            "or specify its path in ocr.py."
        )
        st.markdown(
            "See [Tesseract installation guide](https://tesseract-ocr.github.io/tessdoc/Installation.html)"
        )
        return "" # Return empty string on Tesseract not found error
    except Exception as e:
        st.error(f"An error occurred during OCR: {e}")
        st.exception(e) # Display full traceback for debugging
        return "" # Return empty string on other general errors

    # Clean the extracted text only if it's not empty (i.e., OCR was successful)
    if extracted_text:
        return clean_text(extracted_text)
    return "" # Return empty string if extracted_text was empty after OCR

if __name__ == '__main__':
    # This block is for testing the OCR function independently (optional)
    st.title("OCR Test (Standalone)")
    st.write("This is a standalone test for the OCR component.")

    test_file = st.file_uploader("Upload an image or PDF for OCR test", type=["png", "jpg", "jpeg", "pdf"])

    if test_file:
        text = perform_ocr(test_file, test_file.type)
        if text:
            st.subheader("Extracted Text:")
            st.text_area("OCR Result", text, height=300)
        else:
            st.warning("No text extracted.")
