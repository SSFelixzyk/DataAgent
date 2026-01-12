from app.graph.state import AgentState
from app.services.llm_service import llm_service
from app.services.prompt_service import prompt_service

async def sql_generate_node(state: AgentState) -> dict:
    """
    Generates SQL based on the rewritten query and schema.
    """
    print("--- SQL GENERATE NODE ---")
    query = state.get("rewritten_query") or state["input"]
    
    # Mock Schema for now (In real app, get from state['schema_context'])
    schema_str = """
    Table: sales
    Columns: id (int), product_name (text), category (text), amount (float), region (text), sale_date (date)
    """
    
    # Get prompt template
    prompt_template = prompt_service.get_prompt("sql_generate")
    prompt = prompt_template.format(schema=schema_str, question=query)
    
    # Call LLM
    try:
        sql_query = await llm_service.chat(prompt)
        # Clean up SQL (remove markdown backticks if present)
        # Clean up SQL (remove markdown backticks if present)
        sql_query = sql_query.replace("```sql", "").replace("```", "")
        if sql_query.lower().startswith("sql query:"):
            sql_query = sql_query[10:]
        sql_query = sql_query.strip()
        print(f"Generated SQL: {sql_query}")
    except Exception as e:
        print(f"LLM Error: {e}")
        sql_query = ""
    
    return {"sql_query": sql_query}
