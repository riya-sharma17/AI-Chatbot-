from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routes import chat, upload;

app = FastAPI()



# Allow frontend origins
origins = [
    "http://localhost:3000",
    "http://127.0.0.1:3000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,   # allowed frontend origins
    allow_credentials=True,
    allow_methods=["*"],     # allow all HTTP methods
    allow_headers=["*"],     # allow all headers
)

app.include_router(chat.router)
app.include_router(upload.router)

@app.get("/")
def home():
    return {"message": "AI PDF Backend Running"}
