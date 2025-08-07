import pytest
from unittest.mock import MagicMock, patch

# --- Fixtures for common test setup ---

@pytest.fixture
def mock_streamlit_functions(monkeypatch):
    """
    Mocks specific streamlit functions (st.info, st.success, st.error, st.markdown, st.exception)
    to prevent errors when running tests outside a Streamlit context.
    """
    mock_info = MagicMock()
    mock_success = MagicMock()
    mock_error = MagicMock()
    mock_markdown = MagicMock()
    mock_exception = MagicMock()

    monkeypatch.setattr("streamlit.info", mock_info)
    monkeypatch.setattr("streamlit.success", mock_success)
    monkeypatch.setattr("streamlit.error", mock_error)
    monkeypatch.setattr("streamlit.markdown", mock_markdown)
    monkeypatch.setattr("streamlit.exception", mock_exception)

    return {
        "info": mock_info,
        "success": mock_success,
        "error": mock_error,
        "markdown": mock_markdown,
        "exception": mock_exception
    }

# --- Tests for Named Entity Recognition (ner.py) ---
# The perform_ner function uses 'nlp_model' which is a module-level variable.
# We will patch this module-level variable directly.
@patch('app.nlp.ner.nlp_model') # Patch the 'nlp_model' instance directly in ner.py
def test_ner_perform_ner_basic(mock_nlp_model, mock_streamlit_functions):
    """
    Tests basic named entity extraction using perform_ner.
    """
    # Configure the mock nlp_model to return a mock Doc object with entities
    mock_doc = MagicMock()
    mock_doc.ents = [
        MagicMock(text='Sundar Pichai', label_='PERSON'),
        MagicMock(text='Google', label_='ORG'),
        MagicMock(text='California', label_='GPE')
    ]
    mock_nlp_model.return_value = mock_doc

    # Import the actual function to test AFTER patching the module-level variable
    from app.nlp.ner import perform_ner
    
    text = "Sundar Pichai works at Google in California."
    entities = perform_ner(text)
    
    expected_entities = [
        ("Sundar Pichai", "PERSON"),
        ("Google", "ORG"),
        ("California", "GPE")
    ]
    assert entities == expected_entities
    mock_nlp_model.assert_called_once_with(text)
    # No assertion on st.info or load_spacy_model here, as we are directly mocking nlp_model.
    # The module-level st.info call during import is not a direct concern for perform_ner's logic.


@patch('app.nlp.ner.nlp_model')
def test_ner_perform_ner_no_entities(mock_nlp_model, mock_streamlit_functions):
    """
    Tests named entity extraction when no entities are found.
    """
    mock_doc = MagicMock()
    mock_doc.ents = [] # No entities found
    mock_nlp_model.return_value = mock_doc

    from app.nlp.ner import perform_ner

    text = "This is a simple sentence with no named entities."
    entities = perform_ner(text)
    
    assert entities == []
    mock_nlp_model.assert_called_once_with(text)
    # No assertion on st.info or load_spacy_model here.


@patch('app.nlp.ner.nlp_model')
def test_ner_perform_ner_empty_text(mock_nlp_model, mock_streamlit_functions):
    """
    Tests named entity extraction with empty input text.
    """
    from app.nlp.ner import perform_ner

    text = ""
    entities = perform_ner(text)
    
    assert entities == []
    mock_nlp_model.assert_not_called() # Should not call NLP model for empty text
    # No assertion on st.info or load_spacy_model here.


# --- Tests for Sentiment Analysis (sentiment.py) ---
# The analyze_sentiment function uses 'TextBlob' directly.
@patch('app.nlp.sentiment.TextBlob') # Patch the TextBlob class itself
def test_sentiment_analyze_positive(mock_textblob_class, mock_streamlit_functions):
    """
    Tests sentiment analysis for positive text.
    """
    from app.nlp.sentiment import analyze_sentiment

    # Configure the mock TextBlob instance and its sentiment.polarity
    mock_textblob_instance = MagicMock()
    mock_textblob_instance.sentiment.polarity = 0.5 # Positive polarity
    mock_textblob_class.return_value = mock_textblob_instance
    
    text = "This is an amazing product!"
    sentiment = analyze_sentiment(text)
    
    assert sentiment == "Positive 😊"
    mock_textblob_class.assert_called_once_with(text)

@patch('app.nlp.sentiment.TextBlob')
def test_sentiment_analyze_negative(mock_textblob_class, mock_streamlit_functions):
    """
    Tests sentiment analysis for negative text.
    """
    from app.nlp.sentiment import analyze_sentiment

    mock_textblob_instance = MagicMock()
    mock_textblob_instance.sentiment.polarity = -0.5 # Negative polarity
    mock_textblob_class.return_value = mock_textblob_instance
    
    text = "I am very disappointed with the service."
    sentiment = analyze_sentiment(text)
    
    assert sentiment == "Negative 😞"
    mock_textblob_class.assert_called_once_with(text)

@patch('app.nlp.sentiment.TextBlob')
def test_sentiment_analyze_neutral(mock_textblob_class, mock_streamlit_functions):
    """
    Tests sentiment analysis for neutral text.
    """
    from app.nlp.sentiment import analyze_sentiment

    mock_textblob_instance = MagicMock()
    mock_textblob_instance.sentiment.polarity = 0.0 # Neutral polarity
    mock_textblob_class.return_value = mock_textblob_instance
    
    text = "The quick brown fox jumps over the lazy dog."
    sentiment = analyze_sentiment(text)
    
    assert sentiment == "Neutral 😐"
    mock_textblob_class.assert_called_once_with(text)

@patch('app.nlp.sentiment.TextBlob')
def test_sentiment_analyze_empty_text(mock_textblob_class, mock_streamlit_functions):
    """
    Tests sentiment analysis with empty input text.
    """
    from app.nlp.sentiment import analyze_sentiment

    text = ""
    sentiment = analyze_sentiment(text)
    
    assert sentiment == "No text provided for sentiment analysis."
    mock_textblob_class.assert_not_called() # Should not call TextBlob for empty text

# --- Tests for Summarizer (summarizer.py) ---
# The summarize_text function uses 'summarizer_pipeline'
@patch('app.nlp.summarizer.summarizer_pipeline') # Patch the 'summarizer_pipeline' instance in summarizer.py
def test_summarizer_basic(mock_summarizer_pipeline, mock_streamlit_functions):
    """
    Tests basic text summarization.
    """
    from app.nlp.summarizer import summarize_text

    long_text = "This is a very long piece of text that needs to be summarized. It contains many sentences and ideas that will be condensed into a shorter form. The goal is to capture the main points efficiently."
    mock_summarizer_pipeline.return_value = [{'summary_text': "This text summarizes a long piece of text."}]
    
    summary = summarize_text(long_text)
    
    assert summary == "This text summarizes a long piece of text."
    mock_summarizer_pipeline.assert_called_once_with(
        long_text,
        max_length=150, # Default values from the function
        min_length=30,  # Default values from the function
        do_sample=False
    )

@patch('app.nlp.summarizer.summarizer_pipeline')
def test_summarizer_short_text(mock_summarizer_pipeline, mock_streamlit_functions):
    """
    Tests summarization with text that is too short to be summarized effectively.
    """
    from app.nlp.summarizer import summarize_text

    short_text = "Hello world." # Length < min_length (30)
    summary = summarize_text(short_text)
    
    assert summary == "Not enough text to summarize effectively."
    mock_summarizer_pipeline.assert_not_called() # Should not call model for short text

@patch('app.nlp.summarizer.summarizer_pipeline')
def test_summarizer_empty_text(mock_summarizer_pipeline, mock_streamlit_functions):
    """
    Tests summarization with empty input text.
    """
    from app.nlp.summarizer import summarize_text

    text = ""
    summary = summarize_text(text)
    
    assert summary == "Not enough text to summarize effectively." # Matches the function's return for empty text
    mock_summarizer_pipeline.assert_not_called()

# --- Tests for Topic Modeling (topic_modeling.py) ---
# The get_top_n_words function uses 'nlp_topic_model'
@patch('app.nlp.topic_modeling.nlp_topic_model') # Patch the 'nlp_topic_model' instance in topic_modeling.py
def test_topic_modeling_get_top_n_words_basic(mock_nlp_topic_model, mock_streamlit_functions):
    """
    Tests basic top N word extraction.
    """
    from app.nlp.topic_modeling import get_top_n_words

    # Configure the mock nlp_topic_model to return a list of mock tokens
    # Mimic spacy.tokens.Token behavior for is_alpha, is_stop, and text
    mock_doc = [
        MagicMock(text='software', is_alpha=True, is_stop=False),
        MagicMock(text='development', is_alpha=True, is_stop=False),
        MagicMock(text='is', is_alpha=True, is_stop=True),
        MagicMock(text='booming', is_alpha=True, is_stop=False),
        MagicMock(text='the', is_alpha=True, is_stop=True),
        MagicMock(text='stock', is_alpha=True, is_stop=False),
        MagicMock(text='market', is_alpha=True, is_stop=False),
        MagicMock(text='is', is_alpha=True, is_stop=True),
        MagicMock(text='volatile', is_alpha=True, is_stop=False),
        MagicMock(text='software', is_alpha=True, is_stop=False), # Duplicate for counting
    ]
    mock_nlp_topic_model.return_value = mock_doc
    
    text = "Software development is booming. The stock market is volatile. Software."
    top_words = get_top_n_words(text, n=3)
    
    expected_words = [
        ("software", 2),
        ("development", 1),
        ("booming", 1)
    ]
    assert top_words == expected_words
    mock_nlp_topic_model.assert_called_once_with(text.lower())

@patch('app.nlp.topic_modeling.nlp_topic_model')
def test_topic_modeling_get_top_n_words_empty_documents(mock_nlp_topic_model, mock_streamlit_functions):
    """
    Tests top N word extraction with an empty input text.
    """
    from app.nlp.topic_modeling import get_top_n_words

    text = ""
    top_words = get_top_n_words(text)
    
    assert top_words == []
    mock_nlp_topic_model.assert_not_called()

@patch('app.nlp.topic_modeling.nlp_topic_model')
def test_topic_modeling_get_top_n_words_no_alpha_or_stopwords(mock_nlp_topic_model, mock_streamlit_functions):
    """
    Tests top N word extraction with text containing only non-alpha or stopwords.
    """
    from app.nlp.topic_modeling import get_top_n_words

    mock_doc = [
        MagicMock(text='.', is_alpha=False, is_stop=False),
        MagicMock(text='the', is_alpha=True, is_stop=True),
        MagicMock(text='!', is_alpha=False, is_stop=False),
    ]
    mock_nlp_topic_model.return_value = mock_doc

    text = ". The !"
    top_words = get_top_n_words(text)

    assert top_words == []
    mock_nlp_topic_model.assert_called_once_with(text.lower())


# --- Tests for Translator (translator.py) ---
# The translate_text function calls load_translator_pipeline, which returns a pipeline.
# We need to mock the pipeline call itself.
@patch('app.nlp.translator.load_translator_pipeline') # Patch the function that loads the pipeline
def test_translator_basic(mock_load_translator_pipeline, mock_streamlit_functions):
    """
    Tests basic text translation.
    """
    from app.nlp.translator import translate_text

    # Mock the pipeline that load_translator_pipeline returns
    mock_pipeline_instance = MagicMock()
    mock_pipeline_instance.return_value = [{'translation_text': "Hola Mundo"}]
    mock_load_translator_pipeline.return_value = mock_pipeline_instance
    
    text = "Hello World"
    src_lang = "en"
    tgt_lang = "es"
    translated_text = translate_text(text, target_language=tgt_lang, source_language=src_lang)
    
    assert translated_text == "Hola Mundo"
    mock_load_translator_pipeline.assert_called_once_with(src_lang, tgt_lang)
    mock_pipeline_instance.assert_called_once_with(text)
    mock_streamlit_functions["info"].assert_not_called() # No info message called by translate_text itself

@patch('app.nlp.translator.load_translator_pipeline')
def test_translator_same_language(mock_load_translator_pipeline, mock_streamlit_functions):
    """
    Tests translation when source and target languages are the same.
    """
    from app.nlp.translator import translate_text

    text = "Hello World"
    src_lang = "en"
    tgt_lang = "en"
    translated_text = translate_text(text, target_language=tgt_lang, source_language=src_lang)
    
    assert translated_text == text # Should return original text
    mock_load_translator_pipeline.assert_not_called() # Should not load model if languages are same
    mock_streamlit_functions["info"].assert_called_once_with(f"Source language '{src_lang}' is same as target language. Returning original text.")


@patch('app.nlp.translator.load_translator_pipeline')
def test_translator_empty_text(mock_load_translator_pipeline, mock_streamlit_functions):
    """
    Tests translation with empty input text.
    """
    from app.nlp.translator import translate_text

    text = ""
    src_lang = "en"
    tgt_lang = "es"
    translated_text = translate_text(text, target_language=tgt_lang, source_language=src_lang)
    
    assert translated_text == "No text provided for translation."
    mock_load_translator_pipeline.assert_not_called()
    mock_streamlit_functions["info"].assert_not_called()

@patch('app.nlp.translator.load_translator_pipeline')
def test_translator_error_handling(mock_load_translator_pipeline, mock_streamlit_functions):
    """
    Tests error handling during translation.
    """
    from app.nlp.translator import translate_text

    # Mock the pipeline that load_translator_pipeline returns to raise an exception
    mock_pipeline_instance = MagicMock()
    mock_pipeline_instance.side_effect = Exception("Translation service unavailable")
    mock_load_translator_pipeline.return_value = mock_pipeline_instance
    
    text = "Hello World"
    src_lang = "en"
    tgt_lang = "fr"
    translated_text = translate_text(text, target_language=tgt_lang, source_language=src_lang)
    
    assert translated_text == "Failed to translate text."
    mock_load_translator_pipeline.assert_called_once_with(src_lang, tgt_lang)
    mock_pipeline_instance.assert_called_once_with(text)
    mock_streamlit_functions["error"].assert_called_once_with(f"An error occurred during translation: Translation service unavailable")
    mock_streamlit_functions["exception"].assert_called_once() # Assuming you log the exception
