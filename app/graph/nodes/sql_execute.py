from app.graph.state import AgentState
from sqlalchemy import create_engine, text
import os

# Use the test DB for now
BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
DB_PATH = os.path.join(BASE_DIR, "data", "test.db")
DB_URL = f"sqlite:///{DB_PATH}"

def sql_execute_node(state: AgentState) -> dict:
    """
    Executes the generated SQL against the database.
    """
    print("--- SQL EXECUTE NODE ---")
    sql_query = state.get("sql_query")
    
    if not sql_query:
        return {"error_message": "No SQL query generated."}
    
    try:
        engine = create_engine(DB_URL)
        with engine.connect() as connection:
            result = connection.execute(text(sql_query))
            # Convert to list of dicts
            columns = result.keys()
            data = [dict(zip(columns, row)) for row in result.fetchall()]
            
        return {"sql_result": data}
    except Exception as e:
        return {"error_message": str(e)}
