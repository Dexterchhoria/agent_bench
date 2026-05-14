"""Context drift measurement module."""
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def measure_drift(original_task, current_summary):
    """Measure context drift between original task and current summary.

    Args:
        original_task: The original task description.
        current_summary: The current project state summary.

    Returns:
        Dictionary with similarity score and drift score (0-1 range).
    """
    documents = [
        original_task,
        current_summary
    ]


    vectorizer = TfidfVectorizer()


    tfidf_matrix = vectorizer.fit_transform(documents).toarray()  # type: ignore

    similarity = cosine_similarity(
        tfidf_matrix[0:1],
        tfidf_matrix[1:2]
    )[0][0]


    drift_score = round(
        1 - similarity,
        3
    )


    return {
        "similarity": round(similarity, 3),
        "drift_score": drift_score
    }
