from app.graph.state import AgentState
from app.services.llm_service import llm_service
from app.services.prompt_service import prompt_service

async def planner_node(state: AgentState) -> dict:
    """
    Generates an execution plan.
    """
    print("--- PLANNER NODE ---")
    query = state.get("rewritten_query") or state["input"]
    schema = state.get("schema_context")
    
    prompt_template = prompt_service.get_prompt("planner")
    prompt = prompt_template.format(schema=str(schema), question=query)
    
    try:
        response = await llm_service.chat(prompt)
        # Parse response into a list (assuming numbered list)
        plan = [line.strip() for line in response.split("\n") if line.strip()]
        print(f"Plan: {plan}")
    except Exception as e:
        print(f"LLM Error: {e}")
        plan = ["Generate SQL directly"]
    
    return {"plan": plan}
