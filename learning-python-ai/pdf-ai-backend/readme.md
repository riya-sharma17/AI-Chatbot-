command to run project
<!-- uvicorn app.main:app --reload -->
<!-- .\venv\Scripts\activate -->
<!-- pip install -r requirements.txt -->

📄 AI PDF Question Answering System (RAG Backend)

An AI-powered backend system that allows users to upload PDF documents and ask questions about their content.
The system extracts text from PDFs, converts it into embeddings, stores it in a vector database, and uses Gemini LLM to generate context-aware answers.

This project demonstrates a Retrieval Augmented Generation (RAG) architecture using FastAPI, ChromaDB, Sentence Transformers, and Gemini AI.

🚀 Features

Upload PDF documents

Extract text from uploaded PDFs

Chunk large documents into smaller segments

Generate embeddings for semantic search

Store vectors in ChromaDB

Perform vector similarity search

Use Gemini LLM to generate accurate answers

Built with a modular, production-ready backend architecture

🧠 How It Works (System Flow)
Upload PDF
↓
Extract Text
↓
Split Into Chunks
↓
Generate Embeddings
↓
Store Vectors (ChromaDB)
↓
Semantic Search
↓
Send Context to Gemini
↓
Generate Final Answer
🏗 Architecture
Client
↓
FastAPI Backend
↓
Document Processing
↓
Vector Database (ChromaDB)
↓
Retriever
↓
Gemini LLM
↓
AI Response

This architecture follows the RAG (Retrieval Augmented Generation) pattern used in modern AI systems like:

ChatGPT File Upload

Perplexity AI

ChatPDF

Notion AI

📂 Project Structure
pdf-ai-backend
│
├── app
│ ├── main.py # FastAPI entry point
│
│ ├── routes
│ │ ├── upload.py # Upload PDF API
│ │ └── chat.py # Ask question API
│
│ ├── services
│ │ ├── pdf_service.py # Extract text from PDFs
│ │ ├── chunk_service.py # Split text into chunks
│ │ ├── embedding_service.py# Create embeddings
│ │ ├── vector_service.py # ChromaDB vector operations
│ │ └── llm_service.py # Gemini LLM integration
│
├── uploads # Uploaded PDF files
├── database # ChromaDB storage
├── test_gemini.py # Gemini API test script
├── requirements.txt
└── README.md
⚙️ Tech Stack
Backend

FastAPI

Python

AI & NLP

Gemini API

Sentence Transformers

Vector Database

ChromaDB

Document Processing

PyPDF

Environment Management

python-dotenv

🧩 Core Concepts
1️⃣ Document Ingestion Pipeline

The ingestion pipeline processes uploaded documents.

Steps:

Upload PDF

Extract text

Split into chunks

Generate embeddings

Store vectors in ChromaDB

This prepares documents for semantic search.

2️⃣ Embeddings

Embeddings convert text into numerical vectors.

Example:

"React is a JavaScript library"

becomes:

[0.123, -0.456, 0.998, ...]

These vectors capture the semantic meaning of the text.

Similar texts produce similar vectors.

3️⃣ Vector Database (ChromaDB)

ChromaDB stores embeddings and enables fast similarity search.

Example stored record:

ID | Text | Vector

Example:

chunk_1 | React is a JS library | [0.32, 0.45, ...]

When a question is asked, the database returns the most semantically similar chunks.

4️⃣ Semantic Search

User question:

Where does Krishna Mahto work?

Converted to embedding:

[0.34, -0.21, 0.88, ...]

The vector database finds the closest matching document chunks.

5️⃣ LLM Response Generation

Retrieved document chunks are passed to Gemini LLM as context.

Prompt example:

Context:
In my current role at Codingworkx...

Question:
Where does Krishna Mahto work?

Gemini generates a final answer:

Krishna Mahto currently works at Codingworkx where he builds React and Next.js applications.
🔌 API Endpoints
Upload PDF
POST /upload

Uploads a PDF and processes it into vector embeddings.

Response:

{
"message": "PDF processed",
"total_chunks": 12
}
Ask Question
POST /ask

Request:

{
"question": "Where does Krishna Mahto work?"
}

Response:

{
"question": "Where does Krishna Mahto work?",
"answer": "Krishna Mahto currently works at Codingworkx...",
"context_used": ["document chunk..."]
}
🛠 Installation
1️⃣ Clone Repository
git clone <repo-url>
cd pdf-ai-backend
2️⃣ Create Virtual Environment
python -m venv venv
source venv/bin/activate
3️⃣ Install Dependencies
pip install -r requirements.txt
4️⃣ Setup Environment Variables

Create .env

GEMINI_API_KEY=your_api_key_here
5️⃣ Run Server
uvicorn app.main:app --reload

Server runs at:

http://127.0.0.1:8000
📚 Testing APIs

Open:

http://127.0.0.1:8000/docs

Swagger UI allows testing all endpoints.

📈 Future Improvements

Possible enhancements:

Persistent vector database storage

Multi-document support

Page-level citations

Streaming AI responses

Chat history memory

Frontend chat interface

Hybrid search (keyword + vector)

Re-ranking models for better retrieval

🧑‍💻 Learning Outcomes

This project demonstrates:

Retrieval Augmented Generation (RAG)

Vector databases

Embedding models

LLM integration

AI-powered search systems

Production-grade backend architecture
