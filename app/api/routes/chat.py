from fastapi import APIRouter, HTTPException
from app.models.schemas.chat import ChatRequest, ChatResponse
from app.graph.workflow import create_graph

router = APIRouter()
graph_app = create_graph()

@router.post("/send", response_model=ChatResponse)
async def send_message(request: ChatRequest):
    try:
        # Initialize state
        initial_state = {
            "input": request.message,
            "agent_id": request.agent_id,
            "chat_history": []
        }
        
        # Run graph
        result = await graph_app.ainvoke(initial_state)
        
        return ChatResponse(
            response=f"Processed query: {result.get('rewritten_query')}",
            sql_query=result.get("sql_query"),
            data=result.get("sql_result")
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
