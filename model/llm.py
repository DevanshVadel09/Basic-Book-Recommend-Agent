from langchain_ollama import ChatOllama
from dotenv import load_dotenv
import os

load_dotenv()

def get_llm():
    """
    Creat and return Ollama LLM Model
    
    """
    
    model_name = os.getenv(
        "Model_Name",
        "ollama3.2:3b"
    )
    
    llm = ChatOllama(
        model = model_name,
        
        temperature = 0.7,
        
        num_predict= 512,
    )
    
    return llm