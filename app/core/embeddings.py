from sentence_transformers import SentenceTransformer
model=SentenceTransformer("all-MiniLM-L6-v2")
def generate_embedding(text: str) ->list:
    if not text.strip():
        raise ValueError("Text cannot be empty")
    embedding= model.encode(text)
    return embedding.tolist()