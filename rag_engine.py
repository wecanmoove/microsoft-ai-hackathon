"""RAG Engine - Retrieval-Augmented Generation"""

import logging
from typing import List, Dict, Any

logger = logging.getLogger(__name__)

class RAGEngine:
    """Moteur RAG: Vector Search + LLM Generation"""

    def __init__(self, cosmos_client, openai_key, openai_endpoint, model="gpt-4"):
        self.cosmos = cosmos_client
        self.model = model
        from openai import AzureOpenAI
        self.client = AzureOpenAI(api_key=openai_key, azure_endpoint=openai_endpoint, api_version="2024-02-15-preview")

    async def query(self, query: str, top_k: int = 5) -> Dict[str, Any]:
        embedding = await self._embed(query)
        docs = await self.cosmos.vector_search(embedding, top_k)
        context = self._build_context(docs)
        prompt = f"Context:\n{context}\n\nQuestion: {query}"
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[{"role": "user", "content": prompt}],
            temperature=0.7, max_tokens=500
        )
        return {"response": response.choices[0].message.content, "sources": [d.get("id") for d in docs[:3]]}

    async def _embed(self, text: str) -> List[float]:
        r = self.client.embeddings.create(input=[text], model="text-embedding-3-large")
        return r.data[0].embedding

    def _build_context(self, docs: List[Dict]) -> str:
        return "\n".join(f"[{i+1}] {d.get('content','')[:300]}" for i, d in enumerate(docs))