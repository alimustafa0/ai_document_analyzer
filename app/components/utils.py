import re

def clean_text(text):
    """
    Performs basic text cleaning:
    - Removes extra whitespace
    - Removes common non-alphanumeric characters (keeps punctuation for NLP)

    Args:
        text (str): The input text to be cleaned.

    Returns:
        str: The cleaned text.
    """
    if not isinstance(text, str):
        return "" # Return empty string if input is not a string

    # Remove multiple spaces, tabs, newlines with single space
    text = re.sub(r'\s+', ' ', text).strip()
    
    # Optional: Remove specific unwanted characters if needed
    # For example, to remove all non-alphanumeric except spaces:
    # text = re.sub(r'[^a-zA-Z0-9\s.,;!?-]', '', text)

    return text

# You can add more utility functions here as needed, e.g.,
# def save_to_json(data, file_path):
#     import json
#     with open(file_path, 'w', encoding='utf-8') as f:
#         json.dump(data, f, ensure_ascii=False, indent=4)

# def load_from_json(file_path):
#     import json
#     with open(file_path, 'r', encoding='utf-8') as f:
#         return json.load(f)

