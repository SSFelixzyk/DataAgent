import asyncio
from app.graph.workflow import create_graph

async def main():
    print("Initializing Graph...")
    app = create_graph()
    
    print("Running Graph with test input...")
    initial_state = {
        "input": "Show me all users",
        "agent_id": "test_agent",
        "chat_history": []
    }
    
    result = await app.ainvoke(initial_state)
    
    print("\n--- RESULT ---")
    print(f"Rewritten Query: {result.get('rewritten_query')}")
    print(f"SQL Query: {result.get('sql_query')}")
    print("--------------")

if __name__ == "__main__":
    asyncio.run(main())
