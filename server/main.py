
from dotenv import load_dotenv
from fastapi import File, UploadFile

    
from fastapi import FastAPI
from pydantic import BaseModel
import json
from typing import List, Dict, Any
# from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_google_genai import ChatGoogleGenerativeAI
import os
# from rag import get_rag_response  # Import the RAG function
from google import genai


import getpass
import os
from langchain_google_genai import GoogleGenerativeAIEmbeddings
# CORS (Cross-Origin Resource Sharing) middleware
# It's recommended to be specific about the origins allowed to make requests.
# Using a wildcard ("*") is insecure.
# We'll fetch the allowed origins from an environment variable for flexibility.
ALLOWED_ORIGINS_STR = os.getenv("ALLOWED_ORIGINS")
if ALLOWED_ORIGINS_STR:
    origins = [origin.strip() for origin in ALLOWED_ORIGINS_STR.split(',') if origin.strip()]
else:
    # Default for development if the env var is not set.
    # In production, you should set ALLOWED_ORIGINS to your frontend's domain.
    origins = ["http://localhost:3000", "http://127.0.0.1:3000"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
    print(f"Successfully processed all {len(tickets)} tickets")
    return results
