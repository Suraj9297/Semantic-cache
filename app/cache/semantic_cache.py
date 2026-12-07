import uuid
import numpy as np

from app.cache.redis_client import redis_client
from app.core.embeddings import generate_embedding

def store_cache(query: str, response: str):
    embedding=generate_embedding(query)
    vector=np.array(embedding, dtype=np.float32).tobytes()   
    key=f"cache:{uuid.uuid4().hex}"
    redis_client.hset(
        key,
        mapping={
            "query": query,
            "response": response,
            "embedding": vector
        }
    )
    return key


def search_cache(query: str, threshold: float = 0.85):
    embedding = generate_embedding(query)
    vector = np.array(embedding, dtype=np.float32).tobytes()

    q = "*=>[KNN 1 @embedding $vec AS score]"

    results = redis_client.execute_command(
        "FT.SEARCH",
        "semantic_cache_idx",
        q,
        "PARAMS", 2, "vec", vector,
        "SORTBY", "score",
        "RETURN", 3, "query", "response", "score",
        "DIALECT", 2
    )

    if results[b"total_results"] == 0:
        return None

    record = results[b"results"][0]
    fields = record[b"extra_attributes"]

    distance = float(fields[b"score"])
    similarity = 1 - distance

    if similarity >= threshold:
        return {
            "query": fields[b"query"].decode(),
            "response": fields[b"response"].decode(),
            "similarity": similarity
        }

    return None