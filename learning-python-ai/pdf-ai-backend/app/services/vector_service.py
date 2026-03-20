# Import Chroma vector database
import chromadb

# Import embedding model so Chroma knows how to create vectors
from chromadb.utils import embedding_functions


# Create embedding function using the same model
# Create embedding function using a sentence transformer model
# This model converts text into vector embeddings
embedding_function = embedding_functions.SentenceTransformerEmbeddingFunction(
    model_name="all-MiniLM-L6-v2"
)


# Create a Chroma database client
# persist_directory means data will be stored on disk
client = chromadb.Client()


# Create or load a collection
# Collection = table in vector database
collection = client.get_or_create_collection(
    name="pdf_documents",
    embedding_function=embedding_function
)


# def store_chunks(chunks):
#     """
#     Store text chunks in vector database
#     """

#     # Generate unique IDs for each chunk
#     ids = [f"id_{i}" for i in range(len(chunks))]

#     # Add documents into vector database
#     collection.add(
#         documents=chunks,  # text chunks
#         ids=ids            # unique IDs
#     )
def store_chunks(chunks):
    """
    Store text chunks in vector database
    """

    try:
        # safer delete
        collection.delete(ids=collection.get()["ids"])
    except:
        print("No previous data to delete")

    ids = [f"id_{i}" for i in range(len(chunks))]

    collection.add(
        documents=chunks,
        ids=ids
    )
    
    
def debug_print_chunks():
    """
    Prints stored chunks from vector database
    """

    results = collection.get()

    print("STORED DOCUMENTS:")
    print(results["documents"])


# This function will search the vector database
# using a user question

def search_chunks(question, k=3):
    """
    Searches the vector database for the most
    relevant chunks related to the question

    Parameters
    ----------
    question : str
        user question

    k : int
        number of chunks to return
    """

    # Query the vector database
    results = collection.query(
        query_texts=[question],  # user question
        n_results=k              # return top k matches
    )

    # Extract the documents from results
    documents = results["documents"][0]

    return documents