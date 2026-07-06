from model.llm import get_llm
from model.prompt import get_prompt


def get_chain():
    
    """
    Create BookGPT LangChain pipeline
    """

    llm = get_llm()

    prompt = get_prompt()
    
    chain = prompt | llm
    

    return chain