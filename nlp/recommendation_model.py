import pandas as pd
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

df = pd.read_csv("data/imdb_movies_2024.csv")

# Clean text
df['Storyline'] = df['Storyline'].fillna('')

def clean_text(text):
    text = text.lower()
    text = re.sub(r'[^\w\s]', '', text)
    return text

df['clean_storyline'] = df['Storyline'].apply(clean_text)

# TF-IDF
vectorizer = TfidfVectorizer(stop_words='english')
tfidf_matrix = vectorizer.fit_transform(df['clean_storyline'])

# Similarity
cosine_sim = cosine_similarity(tfidf_matrix, tfidf_matrix)

def recommend_movies(storyline):

    input_vec = vectorizer.transform([storyline])

    similarity = cosine_similarity(input_vec, tfidf_matrix)

    indices = similarity.argsort()[0][-5:][::-1]

    return df.iloc[indices][['Movie Name','Storyline']]