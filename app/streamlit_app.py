import sys
import os

# Allow Streamlit to access project folders
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import streamlit as st
from nlp.recommendation_model import recommend_movies

st.title("IMDb Movie Recommendation System")

st.write("Enter a movie storyline and get similar movie recommendations.")

story_input = st.text_area("Enter Storyline")

if st.button("Recommend Movies"):

    if story_input.strip() == "":
        st.warning("Please enter a storyline.")

    else:

        results = recommend_movies(story_input)

        st.subheader("Top 5 Recommended Movies")

        for index, row in results.iterrows():

            st.write("### " + row["Movie Name"])
            st.write(row["Storyline"])
            st.write("---")