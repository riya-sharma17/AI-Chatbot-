# # Import Gemini SDK
# # from google import genai
# import google.generativeai as genai
# import os
# from dotenv import load_dotenv

# # Load environment variables (.env)
# load_dotenv()

# # Read API key
# api_key = os.getenv("GEMINI_API_KEY")

# # Create Gemini client
# client = genai.Client(api_key=api_key)


# def generate_answer(context_chunks, question):
#     """
#     This function sends retrieved document chunks
#     and the user question to Gemini to generate an answer
#     """

#     # Combine chunks into one context string
#     context = "\n\n".join(context_chunks)

#     # Create prompt for the LLM
#     prompt = f"""
# You are an AI assistant that answers questions from documents.

# Use the following context from a document to answer the question.

# Context:
# {context}

# Question:
# {question}

# Answer clearly based on the document.
# """

#     # Send request to Gemini
#     response = client.models.generate_content(
#         model="gemini-3-flash-preview",
#         contents=prompt
#     )

#     # Return generated answer
#     return response.text

# Import Gemini SDK
import google.generativeai as genai
import os
from dotenv import load_dotenv

# Load environment variables (.env)
load_dotenv()

# Read API key
api_key = os.getenv("GEMINI_API_KEY")

# Configure Gemini
genai.configure(api_key=api_key)

# Load model
model = genai.GenerativeModel("gemini-3-flash-preview")


def generate_answer(context_chunks, question):
    """
    This function sends retrieved document chunks
    and the user question to Gemini to generate an answer
    """

    print("into generate answer ____________")
    # Combine chunks into one context string
    context = "\n\n".join(context_chunks)

    # Create prompt for the LLM
    prompt = f"""
You are an AI assistant that answers questions from documents.

Use the following context from a document to answer the question.

Context:
{context}

Question:
{question}

Answer clearly based on the document.
"""

    # Send request to Gemini
    response = model.generate_content(prompt)

    # Return generated answer
    return response.text