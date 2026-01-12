from app.graph.state import AgentState
from app.services.llm_service import llm_service
from app.services.prompt_service import prompt_service

async def keyword_extract_node(state: AgentState) -> dict:
    """
    Extracts keywords from the rewritten query.
    """
    print("--- KEYWORD EXTRACT NODE ---")
    query = state.get("rewritten_query") or state["input"]
    
    prompt_template = prompt_service.get_prompt("keyword_extract")
    prompt = prompt_template.format(question=query)
    
    try:
        response = await llm_service.chat(prompt)
        keywords = [k.strip() for k in response.split(",")]
        print(f"Keywords: {keywords}")
    except Exception as e:
        print(f"LLM Error: {e}")
        keywords = []
    
    return {"extracted_keywords": keywords}
