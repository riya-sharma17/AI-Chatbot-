from fastapi import APIRouter, UploadFile, File
import shutil

# Import our services
from app.services.pdf_service import extract_text
from app.services.chunk_service import split_text
from app.services.vector_service import store_chunks, debug_print_chunks

router = APIRouter()

"""
        Upload PDF
        ↓
        Extract text
        ↓
        Chunk text
        ↓
        Store chunks in vector database
"""

@router.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):

    # Define file path where uploaded PDF will be saved
    file_path = f"uploads/{file.filename}"

    # Save uploaded file
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Extract text from PDF
    text = extract_text(file_path)

    print("EXTRACTED TEXT SAMPLE:")
    print(text[:200])

    # Split document text into smaller chunks
    chunks = split_text(text)

    print("TOTAL CHUNKS:", len(chunks))
    print("FIRST CHUNK:", chunks[0])

    # Store chunks in vector database
    store_chunks(chunks)

    debug_print_chunks()

    return {
        "message": "PDF processed and stored in vector DB",
        "total_chunks": len(chunks)
    }