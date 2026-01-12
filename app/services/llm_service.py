from langchain_openai import ChatOpenAI
from app.core.config import settings

class LLMService:
    def __init__(self):
        # Initialize ChatModel based on provider
        # For now, defaulting to OpenAI compatible interface (works for DashScope too)
        self.llm = ChatOpenAI(
            model_name="qwen-flash", # Example model
            openai_api_key=settings.DASHSCOPE_API_KEY or settings.OPENAI_API_KEY,
            openai_api_base="https://dashscope.aliyuncs.com/compatible-mode/v1", # DashScope endpoint
            temperature=0
        )

    async def chat(self, prompt: str) -> str:
        response = await self.llm.ainvoke(prompt)
        return response.content

llm_service = LLMService()
