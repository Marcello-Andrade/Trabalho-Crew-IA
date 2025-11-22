import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

def get_groq_llm():
    """Configura e retorna o LLM do Groq"""
    groq_api_key = os.getenv("GROQ_API_KEY")
    
    if not groq_api_key:
        raise ValueError("GROQ_API_KEY não encontrada no arquivo .env")
    
    return ChatGroq(
        model="llama3-70b-8192",
        temperature=0.7,
        groq_api_key=groq_api_key
    )

llm = get_groq_llm()