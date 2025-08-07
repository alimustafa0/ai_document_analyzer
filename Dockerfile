# Use an official Python runtime as a parent image
# Updated to Python 3.13-slim-bullseye to match user's local Python version
FROM python:3.13-slim-bullseye

# Set the working directory in the container
WORKDIR /app

# Install system dependencies required for Tesseract OCR, pdf2image (Poppler),
# and build tools needed for some Python packages like sentencepiece.
# apt-get update: Updates the list of available packages and their versions
# apt-get install -y: Installs packages without asking for confirmation
#   tesseract-ocr: The Tesseract OCR engine itself
#   tesseract-ocr-eng: English language data for Tesseract
#   poppler-utils: Utilities for working with PDFs, used by pdf2image for PDF conversion
#   pkg-config: Tool for retrieving information about installed libraries
#   cmake: Cross-platform free software for build automation
#   build-essential: Provides essential build tools like compilers (gcc, g++)
RUN apt-get update && \
    apt-get install -y \
    tesseract-ocr \
    tesseract-ocr-eng \
    poppler-utils \
    pkg-config \
    cmake \
    build-essential && \
    rm -rf /var/lib/apt/lists/*

# Copy the requirements.txt file into the container at /app
COPY requirements.txt .

# Install any specified Python packages
# --no-cache-dir: Prevents pip from storing cached downloads, reducing image size
# -r requirements.txt: Installs packages listed in requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

# Copy the entire application code into the container at /app
# This copies all your Python files, including app/, components/, nlp/, etc.
COPY . .

# Expose the port that Streamlit runs on (default is 8501)
EXPOSE 8501

# Set the command to run the Streamlit application
# We explicitly add the current working directory (/app) to PYTHONPATH
# This allows Python to find 'app' as a top-level package for absolute imports.
CMD ["sh", "-c", "PYTHONPATH=$PYTHONPATH:/app streamlit run app/main.py"]
