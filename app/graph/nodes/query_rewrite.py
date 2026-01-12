from app.graph.state import AgentState
from app.services.llm_service import llm_service
from app.services.prompt_service import prompt_service

async def query_rewrite_node(state: AgentState) -> dict:
    """
    Rewrites the user query to be more specific.
    """
    print("--- QUERY REWRITE NODE ---")
    original_query = state["input"]
    
    # Get prompt template
    prompt_template = prompt_service.get_prompt("query_rewrite")
    prompt = prompt_template.format(question=original_query)
    
    # Call LLM
    try:
        rewritten_query = await llm_service.chat(prompt)
        print(f"Rewritten Query: {rewritten_query}")
    except Exception as e:
        print(f"LLM Error: {e}")
        rewritten_query = original_query # Fallback
    
    return {"rewritten_query": rewritten_query}
