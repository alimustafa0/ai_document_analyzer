import streamlit as st
import pandas as pd
import plotly.express as px

# Import refactored NLP functions
from nlp.ner import perform_ner
from nlp.sentiment import analyze_sentiment
from nlp.topic_modeling import get_top_n_words
# No longer need to import spacy directly or define these functions here
# No longer need to import TextBlob or Counter directly here

def text_analyzer_page():
    # st.set_page_config(page_title="Text Analyzer", layout="centered") # REMOVED: Centralized in main.py

    st.title("📝 Text Analyzer")
    st.markdown(
        """
        Analyze the extracted text for Named Entities, Sentiment, and Topics.
        """
    )

    if 'extracted_text' in st.session_state and st.session_state.extracted_text:
        text_to_analyze = st.session_state.extracted_text
        uploaded_file_name = st.session_state.uploaded_file_name

        st.info(f"Analyzing text from: `{uploaded_file_name}` (Length: {len(text_to_analyze)} characters)")

        st.subheader("Extracted Text (for Analysis)")
        # Allow user to review the text
        st.text_area(
            "Review text:",
            text_to_analyze,
            height=300,
            disabled=True # Disable editing for analysis page, only for review
        )

        st.markdown("---")
        st.subheader("Analysis Results")

        # Sentiment Analysis
        st.markdown("#### Sentiment Analysis")
        sentiment = analyze_sentiment(text_to_analyze)
        st.write(f"Overall Sentiment: **{sentiment}**")
        st.markdown("---")

        # Named Entity Recognition (NER)
        st.markdown("#### Named Entity Recognition (NER)")
        entities = perform_ner(text_to_analyze)
        if entities:
            # Group entities by type for better display
            entity_types = {}
            for text, label in entities:
                if label not in entity_types:
                    entity_types[label] = []
                entity_types[label].append(text)

            for label, texts in entity_types.items():
                st.write(f"**{label}**: {', '.join(list(set(texts)))}") # Use set to show unique entities
        else:
            st.info("No named entities found in the text, or spaCy model failed to load.")
        st.markdown("---")

        # Topic Modeling / Top Words
        st.markdown("#### Top Keywords/Phrases")
        top_words = get_top_n_words(text_to_analyze, n=20)
        if top_words:
            df_words = pd.DataFrame(top_words, columns=['Word', 'Frequency'])
            fig = px.bar(df_words, x='Word', y='Frequency', title='Top 20 Most Frequent Words')
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No significant keywords found, text is too short, or spaCy model failed to load.")
        st.markdown("---")

    else:
        st.warning(
            "No text available for analysis. "
            "Please go to the 'Home' page to upload a document and extract text first."
        )
        if st.button("Go to Home Page"):
            st.markdown("[Click here to go to Home Page](/)")


if __name__ == "__main__":
    text_analyzer_page()
