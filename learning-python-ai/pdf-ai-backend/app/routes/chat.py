from fastapi import APIRouter
from app.services.vector_service import search_chunks
from app.services.llm_service import generate_answer

router = APIRouter()


@router.post("/ask")
def ask(question: str):
    """
    Final RAG pipeline

    1. Search vector database
    2. Retrieve document chunks
    3. Send chunks + question to Gemini
    4. Return generated answer
    """

    # Step 1 — search vector database
    chunks = search_chunks(question)

    # Step 2 — generate answer with Gemini
    answer = generate_answer(chunks, question)

    return {
        "question": question,
        "answer": answer,
        "context_used": chunks
    }