import pandas as pd
import re
import nltk

from nltk.corpus import stopwords
from nltk.stem import PorterStemmer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# download once
nltk.download('stopwords')

stop_words = set(stopwords.words('english'))
stemmer = PorterStemmer()

# -------------------------------
# NLP CLEANING FUNCTION
# -------------------------------
def clean_text(text):
    text = text.lower()

    # remove punctuation
    text = re.sub(r'[^\w\s]', '', text)

    # tokenization
    words = text.split()

    # remove stopwords + stemming
    words = [stemmer.stem(word) for word in words if word not in stop_words]

    return " ".join(words)

# -------------------------------
# LOAD DATA
# -------------------------------
df = pd.read_csv("data/imdb_movies_2024.csv")

df['Storyline'] = df['Storyline'].fillna("")
df['clean_storyline'] = df['Storyline'].apply(clean_text)

# -------------------------------
# TF-IDF WITH N-GRAMS
# -------------------------------
vectorizer = TfidfVectorizer(
    max_features=5000,
    ngram_range=(1, 2),
    min_df=2
)

tfidf_matrix = vectorizer.fit_transform(df['clean_storyline'])

# -------------------------------
# RECOMMENDATION FUNCTION
# -------------------------------
def recommend_movies(user_story, top_n=5):

    # clean input
    user_clean = clean_text(user_story)

    # vectorize input
    user_vec = vectorizer.transform([user_clean])

    # cosine similarity
    similarity = cosine_similarity(user_vec, tfidf_matrix)[0]

    # -------------------------------
    # KEYWORD BOOST (IMPORTANT FIX)
    # -------------------------------
    keywords = user_clean.split()

    for i, storyline in enumerate(df['clean_storyline']):
        for word in keywords:
            if word in storyline:
                similarity[i] += 0.1   # boost

    # get top matches
    indices = similarity.argsort()[-top_n:][::-1]

    results = df.iloc[indices][["Movie Name", "Storyline"]]

    return results