import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

# Load environment variables
load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    raise ValueError(
        "GEMINI_API_KEY not found. Please add it to the .env file."
    )

TEXT_MODEL ="gemini-2.0-flash"
VISION_MODEL = "gemini-2.0-flash"


def get_text_llm(temperature: float = 0.2):
    """
    Returns a Gemini text model.
    """
    return ChatGoogleGenerativeAI(
        model=TEXT_MODEL,
        temperature=temperature,
        google_api_key=GEMINI_API_KEY,
    )


def get_vision_llm(temperature: float = 0.2):
    """
    Returns a Gemini vision-capable model.
    """
    return ChatGoogleGenerativeAI(
        model=VISION_MODEL,
        temperature=temperature,
        google_api_key=GEMINI_API_KEY,
    )