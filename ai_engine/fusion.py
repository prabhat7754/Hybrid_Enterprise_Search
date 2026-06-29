def reciprocal_rank_fusion(
    semantic_results,
    bm25_results,
    k=60
):

    scores = {}

    # Semantic Results

    for rank, doc in enumerate(
        semantic_results["documents"][0]
    ):

        scores[doc] = scores.get(doc, 0) + 1 / (k + rank)

    # BM25 Results

    for rank, (doc, _) in enumerate(
        bm25_results
    ):

        scores[doc] = scores.get(doc, 0) + 1 / (k + rank)

    ranked = sorted(
        scores.items(),
        key=lambda x: x[1],
        reverse=True
    )

    return ranked