import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer


def load_dataset():
    df = pd.read_csv("data/raw_skills.csv")
    return df


def create_vectors(df):

    vectorizer = TfidfVectorizer()

    tfidf_matrix = vectorizer.fit_transform(df["skills"])

    return vectorizer, tfidf_matrix