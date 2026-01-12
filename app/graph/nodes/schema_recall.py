from app.graph.state import AgentState
from app.services.schema_service import schema_service

async def schema_recall_node(state: AgentState) -> dict:
    """
    Recalls schema based on extracted keywords.
    """
    print("--- SCHEMA RECALL NODE ---")
    keywords = state.get("extracted_keywords", [])
    
    # In a real app, this would use the keywords to search the vector store
    # For now, we just return the mock schema from SchemaService
    schema_dto = await schema_service.recall_schema(keywords)
    
    print(f"Recalled Tables: {schema_dto['table_names']}")
    
    return {"schema_context": schema_dto}
