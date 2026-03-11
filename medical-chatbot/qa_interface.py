from utils_simple import get_groq_model
from langchain_core.messages import HumanMessage, SystemMessage
from prompts import MEDICAL_ASSISTANT_PROMPT

def run_medical_qa(user_query: str, chat_history: list = None) -> str:
    """
    Run the generic medical QA using Groq Llama models.
    
    Args:
        user_query (str): The current question from the user.
        chat_history (list): A list of dictionaries representing past messages
                             e.g., [{"role": "user", "content": "..."}, {"role": "assistant", "content": "..."}]
    
    Returns:
        str: The AI's response content.
    """
    # Attempting to use a robust available model on Groq. "llama-3.3-70b-versatile" is a good default.
    llm = get_groq_model(model_name="llama-3.3-70b-versatile", temperature=0.3)
    
    messages = []
    
    # Add system message to set the AI's identity and constraints
    system_instruction = "You are a helpful Medical AI Assistant. Always remind users to consult a certified doctor."
    messages.append(SystemMessage(content=system_instruction))
    
    # Inject conversational history to retain context
    if chat_history:
        from langchain_core.messages import AIMessage
        for msg in chat_history:
            if msg["role"] == "user":
                messages.append(HumanMessage(content=msg["content"]))
            elif msg["role"] == "assistant":
                messages.append(AIMessage(content=msg["content"]))
    
    # Construct the final prompt with the current query using our template
    final_prompt = MEDICAL_ASSISTANT_PROMPT.format(query=user_query)
    messages.append(HumanMessage(content=final_prompt))
    
    # Retrieve answer
    response = llm.invoke(messages)
    return response.content
