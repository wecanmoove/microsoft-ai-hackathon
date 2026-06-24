"""Application FastAPI - Microsoft AI Hackathon Copilot"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import logging

logging.basicConfig(level="INFO")
logger = logging.getLogger(__name__)

app = FastAPI(
    title="Microsoft AI Hackathon - Copilot IA",
    description="Copilot IA avec Azure Cosmos DB et OpenAI",
    version="1.0.0"
)

app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

class ChatMessage(BaseModel):
    message: str
    user_id: str = "anonymous"

@app.get("/health")
async def health():
    return {"status": "healthy", "version": "1.0.0"}

@app.post("/api/chat")
async def chat(message: ChatMessage):
    # RAG pipeline: embed -> search -> prompt -> generate
    return {"response": f"Processing: {message.message}", "status": "ok"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)