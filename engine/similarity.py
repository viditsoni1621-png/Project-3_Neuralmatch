from sklearn.metrics.pairwise import cosine_similarity
import numpy as np


def get_recommendations(user_input, vectorizer, tfidf_matrix, df):

    # Convert user skills into vector
    user_vector = vectorizer.transform([user_input])

    # Compare with all career vectors
    similarity_scores = cosine_similarity(
        user_vector,
        tfidf_matrix
    )

    # Convert matrix into simple array
    scores = similarity_scores.flatten()

    # Sort highest scores first
    ranked_indices = np.argsort(scores)[::-1]

    recommendations = []

    # Create recommendation list
    for idx in ranked_indices:

        recommendations.append({
            "role": df.iloc[idx]["role"],
            "score": round(scores[idx] * 100, 2),
            "skills": df.iloc[idx]["skills"]
        })

    return recommendations