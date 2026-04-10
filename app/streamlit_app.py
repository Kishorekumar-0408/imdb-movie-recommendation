import sys
import os

# Fix import issue (VERY IMPORTANT)
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import streamlit as st
from nlp.recommendation_model import recommend_movies

# -------------------------------
# PAGE CONFIG
# -------------------------------
st.set_page_config(
    page_title="IMDB Movie Recommender",
    page_icon="🎬",
    layout="centered"
)

# -------------------------------
# TITLE
# -------------------------------
st.title("🎬 IMDB Movie Recommendation System")
# -------------------------------
# USER INPUT
# -------------------------------
story_input = st.text_area(
    "Enter a movie storyline:",
)

# -------------------------------
# BUTTON ACTION
# -------------------------------
if st.button("Recommend Movies"):

    # Input validation
    if not story_input.strip():
        st.warning("⚠️ Please enter a storyline.")

    elif len(story_input.split()) < 5:
        st.warning("⚠️ Please enter at least 5 words for better recommendations.")

    else:
        try:
            # Get recommendations
            results = recommend_movies(story_input)

            st.success("🎯 Top 5 Recommended Movies:")

            # Display results
            for index, row in results.iterrows():
                st.subheader(row["Movie Name"])
                st.write(row["Storyline"])
                st.markdown("---")

        except Exception as e:
            st.error(f"❌ Error: {e}")