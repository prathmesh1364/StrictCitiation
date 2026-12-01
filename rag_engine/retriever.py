
import math

from rag_engine.embeddings import generate_embeddings
from rag_engine.vector_store import get_all_chunks


def cosine_similarity(vector_a, vector_b):

    if len(vector_a) != len(vector_b):
        raise ValueError("Embedding dimensions do not match")

    dot_product = sum(
        a * b for a, b in zip(vector_a, vector_b)
    )

    magnitude_a = math.sqrt(sum(a * a for a in vector_a))
    magnitude_b = math.sqrt(sum(b * b for b in vector_b))

    if magnitude_a == 0 or magnitude_b == 0:
        return 0.0

    return dot_product / (magnitude_a * magnitude_b)


def retrieve_documents(question, top_k=5):

    # 1. Generate embedding for the user's question
    question_embedding = generate_embeddings([question])[0]

    # 2. Get stored document chunks
    stored_chunks = get_all_chunks()

    if not stored_chunks:
        return []

    # 3. Calculate similarity for every stored chunk
    results = []

    for chunk in stored_chunks:

        score = cosine_similarity(
            question_embedding,
            chunk["embedding"]
        )

        results.append({
            "text": chunk["text"],
            "source": chunk["source"],
            "page": chunk["page"],
            "section": chunk["section"],
            "score": score
        })

    # 4. Sort by highest similarity
    results.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    # 5. Return top matching chunks
    return results[:top_k]
