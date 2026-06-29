from ai_engine.embeddings import create_query_embedding
from ai_engine.vector_store import search_embeddings


def semantic_search(query):

    query_embedding = create_query_embedding(query)

    results = search_embeddings(query_embedding)

    return results