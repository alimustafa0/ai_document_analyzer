import streamlit as st
import pandas as pd
from datetime import datetime
from config import PREVIEW_TEXT_MAX_LENGTH, PREVIEW_SUMMARY_MAX_LENGTH # Import constants

def history_page():
    # st.set_page_config(page_title="History", layout="centered") # REMOVED: Centralized in main.py

    st.title("📜 Document History")
    st.markdown(
        """
        View the history of documents processed in this session.
        """
    )

    # Initialize history list in session state if it doesn't exist
    if 'processing_history' not in st.session_state:
        st.session_state.processing_history = []

    # Check if there's any history to display
    if st.session_state.processing_history:
        st.subheader("Session Processing Log")

        # Convert history list to a DataFrame for better display
        df_history = pd.DataFrame(st.session_state.processing_history)

        # Reorder columns for better readability
        # Ensure column names match what's being added to history in main.py and summarizer.py
        df_history = df_history[['timestamp', 'file_name', 'extracted_text_preview', 'summary_preview']]

        # Display the history table
        st.dataframe(df_history, use_container_width=True, hide_index=True)

        st.markdown("---")
        st.info("💡 **Note:** This history is temporary and will be cleared when the application restarts or the browser tab is closed. Persistent history will be added in a later phase.")

        if st.button("Clear Session History"):
            st.session_state.processing_history = []
            st.success("Session history cleared!")
            st.rerun() # Rerun to update the display
    else:
        st.info(
            "No processing history found for this session. "
            "Upload and analyze documents on the 'Home' page to start building history."
        )
        if st.button("Go to Home Page"):
            st.markdown("[Click here to go to Home Page](/)")


if __name__ == "__main__":
    history_page()
