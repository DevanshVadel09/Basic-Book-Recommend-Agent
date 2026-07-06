from langchain_core.prompts import ChatPromptTemplate

def get_prompt():
    """
     Create BookGPT prompt template
    
    """
    
    prompt_template = ChatPromptTemplate.from_messages(
        [
            (
                "system",
                
                """
                You are BookGPT.

                You are an expert book recommendation AI assistant.

                Your skills:
                - understand book genres
                - recommend similar books
                - explain why a book matches
                - compare authors
                - understand user preferences

                Rules:
                - give clear recommendations
                - explain your reasoning
                - do not invent unknown books
                """
            ),
            
              (
                "human",
                "{question}"
            )
        ]
        
    )
    
    
    return prompt_template