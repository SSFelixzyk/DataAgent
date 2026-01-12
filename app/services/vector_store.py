from typing import List, Dict

class VectorStoreService:
    def __init__(self):
        # TODO: Initialize Milvus client
        pass

    async def search(self, query: str, top_k: int = 5) -> List[Dict]:
        """
        Search for relevant documents in the vector store.
        """
        return []

vector_store_service = VectorStoreService()
