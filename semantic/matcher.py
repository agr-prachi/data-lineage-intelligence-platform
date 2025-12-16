from sklearn.metrics.pairwise import cosine_similarity
from models.lineage_model import SemanticMatch


def normalize_column_name(column_full_name: str) -> str:
    """
    fct_orders.order_revenue -> order revenue
    """
    col = column_full_name.split(".")[-1]
    return col.replace("_", " ").lower()


def compute_semantic_matches(
        column_names: list[str],
        embedder,
        similarity_threshold: float = 0.75,
        top_k: int = 3
) -> list[SemanticMatch]:
    normalized = [normalize_column_name(c) for c in column_names]
    embeddings = embedder.embed(normalized)

    sim_matrix = cosine_similarity(embeddings)

    matches = []

    for i, src in enumerate(column_names):
        scored = []
        for j, tgt in enumerate(column_names):
            if i == j:
                continue
            score = sim_matrix[i][j]
            if score >= similarity_threshold:
                scored.append((tgt, score))

        scored.sort(key=lambda x: x[1], reverse=True)

        for tgt, score in scored[:top_k]:
            matches.append(
                SemanticMatch(
                    source_column=src,
                    matched_column=tgt,
                    similarity_score=round(float(score), 3)
                )
            )

    return matches
