import streamlit as st
from textblob import TextBlob

def analyze_sentiment(text):
    """
    Performs sentiment analysis using TextBlob.

    Args:
        text (str): The input text to analyze.

    Returns:
        str: A string indicating the sentiment (Positive, Negative, or Neutral)
             along with an emoji.
    """
    if not text.strip():
        return "No text provided for sentiment analysis."

    analysis = TextBlob(text)
    # Classify sentiment based on polarity
    if analysis.sentiment.polarity > 0:
        return "Positive 😊"
    elif analysis.sentiment.polarity < 0:
        return "Negative 😞"
    else:
        return "Neutral 😐"

