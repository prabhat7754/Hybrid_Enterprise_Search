from ai_engine.search import semantic_search
from ai_engine.bm25 import bm25_search
from ai_engine.fusion import reciprocal_rank_fusion
from ai_engine.reranker import rerank
from ai_engine.ollama import ask_ollama


def hybrid_search(query):

    # Semantic Search
    semantic_results = semantic_search(query)

    # BM25 Search
    bm25_results = bm25_search(query)

    # Hybrid Fusion
    fusion_results = reciprocal_rank_fusion(
        semantic_results,
        bm25_results
    )

    # Extract documents
    documents = []

    for doc, score in fusion_results:
        documents.append(doc)

    # Cross Encoder
    reranked = rerank(query, documents)

    if len(reranked) == 0:
        return "No answer found."

    # Best document
    best_document = reranked[0][0]

    # Ask Ollama
    answer = ask_ollama(query, best_document)

    return answer