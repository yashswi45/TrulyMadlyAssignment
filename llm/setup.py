import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_groq import ChatGroq

load_dotenv()


def get_llm(model_type="groq"):
    """
    Returns the configured LLM instance.
    Defaults to 'groq' for speed.
    """
    if model_type == "groq":
        api_key = os.getenv("GROQ_API_KEY")
        if not api_key:
            raise ValueError("GROQ_API_KEY not found in .env")
        # UPDATED MODEL NAME:
        return ChatGroq(model="llama-3.3-70b-versatile", temperature=0)

    elif model_type == "openai":
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise ValueError("OPENAI_API_KEY not found in .env")
        return ChatOpenAI(model="gpt-4o-mini", temperature=0)

    elif model_type == "gemini":
        api_key = os.getenv("GOOGLE_API_KEY")
        if not api_key:
            raise ValueError("GOOGLE_API_KEY not found in .env")
        return ChatGoogleGenerativeAI(model="gemini-pro", temperature=0)

    else:
        raise ValueError("Unsupported model_type. Check your .env config.")