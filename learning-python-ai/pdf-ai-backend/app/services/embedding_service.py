# Import SentenceTransformer from sentence_transformers library
# This library provides pretrained models that convert text into embeddings (vectors)
from sentence_transformers import SentenceTransformer


# Load a small but powerful embedding model
# This model converts sentences into vectors
# It runs locally so we don't need OpenAI API
model = SentenceTransformer("all-MiniLM-L6-v2")


def create_embeddings(chunks):
    """
    This function converts text chunks into embeddings (vectors)

    Input:
        chunks -> list of text chunks

    Output:
        embeddings -> list of vectors
    """

    # encode() converts text into vector numbers
    embeddings = model.encode(chunks)

    # Return embeddings
    return embeddings