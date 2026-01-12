from app.graph.state import AgentState
from app.services.llm_service import llm_service
from app.services.prompt_service import prompt_service

async def table_relation_node(state: AgentState) -> dict:
    """
    Analyzes relationships between recalled tables.
    """
    print("--- TABLE RELATION NODE ---")
    query = state.get("rewritten_query") or state["input"]
    schema = state.get("schema_context")
    
    # Format schema for prompt
    schema_str = str(schema) # Simple string representation for now
    
    prompt_template = prompt_service.get_prompt("table_relation")
    prompt = prompt_template.format(schema=schema_str, question=query)
    
    try:
        relations = await llm_service.chat(prompt)
        print(f"Relations: {relations}")
    except Exception as e:
        print(f"LLM Error: {e}")
        relations = "No relations identified."
    
    return {"table_relations": relations}
