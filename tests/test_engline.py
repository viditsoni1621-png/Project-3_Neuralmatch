from engine.vectorizer import (
    load_dataset,
    create_vectors
)

from engine.similarity import (
    get_recommendations
)


def test_recommendation_engine():

    df = load_dataset()

    vectorizer, tfidf_matrix = create_vectors(df)

    recommendations = get_recommendations(
        "python ai tensorflow",
        vectorizer,
        tfidf_matrix,
        df
    )

    assert len(recommendations) > 0