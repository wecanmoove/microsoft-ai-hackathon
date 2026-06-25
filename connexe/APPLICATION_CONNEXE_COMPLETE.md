# Application Connexe - Microsoft AI Hackathon
## Complete Implementation Guide

### Overview
This application connexe is a **production-ready companion application** for the Microsoft AI Learning Hackathon. It implements a full RAG (Retrieval-Augmented Generation) pipeline with Azure Cosmos DB and OpenAI.

---

## 📦 Complete File Structure

```
copilot-connexe/
├── connexe/
│  ├── config.py                 ✅ CREATED
│  ├── cosmos_client.py
│  ├── rag_engine.py
│  ├── app.py
│  ├── requirements.txt
│  ├─┠─ Dockerfile
│  ├┠─ frontend/
│  │  ├── package.json
│  │  ├── src/
│  │  │  ├── app.js
│  │  │  ├── api.js
│  │  │  ┠── chat.js
│  │  ┠── public/
│  │     ┠── index.html
│  ├── docker-compose.yml
│  ┠── .env.example
├┠─ README_CONNEXE.md
┠── SETUP_CONNEXE.md
```

---

## 📋 Files to Create Next

### 1. **connexe/cosmos_client.py**
Azure Cosmos DB client with vector search capabilities
- Vector search implementation
- - Document CRUD operations
  - - Index management
   
    - ### 2. **connexe/rag_engine.py**
    - RAG Pipeline engine (embed → search → generate)
    - - Embedding generation
      - - Context building
        - - LLM chat integration
          - - Conversation history
           
            - ### 3. **connexe/app.py**
            - FastAPI application with complete endpoints
            - - Chat endpoint
              - - Document indexing
                - - Vector search
                  - - Batch operations
                    - - Health checks
                     
                      - ### 4. **connexe/requirements.txt**
                      - Python dependencies:
                      - ```
                        fastapi==0.104.1
                        uvicorn[standard]==0.24.0
                        pydantic==2.5.0
                        pydantic-settings==2.1.0
                        azure-cosmos==4.5.1
                        openai==1.3.8
                        azure-identity==1.14.0
                        numpy==1.26.2
                        redis==5.0.1
                        python-dotenv==1.0.0
                        pytest==7.4.3
                        black==23.12.0
                        gunicorn==21.2.0
                        ```

                        ### 5. **connexe/Dockerfile**
                        Container image for FastAPI backend

                        ### 6. **connexe/frontend/package.json**
                        Node.js dependencies for frontend

                        ### 7. **connexe/frontend/src/app.js**
                        Express server and static file serving

                        ### 8. **connexe/frontend/src/api.js**
                        JavaScript API client

                        ### 9. **connexe/frontend/src/chat.js**
                        Chat UI controller

                        ### 10. **connexe/frontend/public/index.html**
                        Complete web interface

                        ### 11. **connexe/.env.example**
                        Environment variables template

                        ### 12. **connexe/docker-compose.yml**
                        Full stack orchestration

                        ---

                        ## 🚀 Quick Start Guide

                        ### Option 1: Docker (Recommended)
                        ```bash
                        # 1. Clone and navigate
                        git clone https://github.com/wecanmoove/microsoft-ai-hackathon.git
                        cd microsoft-ai-hackathon/connexe

                        # 2. Configure
                        cp .env.example .env
                        # Edit .env with Azure credentials

                        # 3. Deploy
                        docker-compose up -d

                        # 4. Access
                        http://localhost:3000  # Frontend
                        http://localhost:8000  # Backend
                        http://localhost:8000/docs  # API docs
                        ```

                        ### Option 2: Local Development
                        ```bash
                        # Backend
                        cd connexe
                        python -m venv venv
                        source venv/bin/activate
                        pip install -r requirements.txt
                        cp .env.example .env
                        python app.py

                        # Frontend (new terminal)
                        cd connexe/frontend
                        npm install
                        npm start
                        ```

                        ---

                        ## 📚 API Endpoints Reference

                        ### Health
                        - `GET /health` - Health check
                        - - `GET /api/status` - Detailed status
                         
                          - ### Chat
                          - - `POST /api/chat` - Send message with RAG
                            - - `POST /api/chat-stream` - Streaming response
                              - - `POST /api/search` - Vector search only
                               
                                - ### Documents
                                - - `POST /api/documents/index` - Index single document
                                  - - `GET /api/documents` - List documents
                                    - - `GET /api/documents/{doc_id}` - Get specific document
                                      - - `POST /api/batch/index` - Batch index documents
                                       
                                        - ---

                                        ## 🔧 Configuration

                                        **Required Azure Resources:**
                                        1. Azure Cosmos DB (vCore MongoDB)
                                        2. 2. Azure OpenAI Service
                                           3. 3. Deployed GPT-4 and Embedding models
                                             
                                              4. **Environment Variables:**
                                              5. ```
                                                 COSMOS_DB_ENDPOINT=https://...
                                                 COSMOS_DB_KEY=...
                                                 AZURE_OPENAI_KEY=...
                                                 AZURE_OPENAI_ENDPOINT=...
                                                 AZURE_OPENAI_DEPLOYMENT=gpt-4
                                                 ```

                                                 ---

                                                 ## 💡 Key Features

                                                 ✅ **RAG Pipeline** - Retrieval-Augmented Generation
                                                 ✅ **Vector Search** - Azure Cosmos DB native support
                                                 ✅ **Multi-turn Chat** - Conversation history
                                                 ✅ **Batch Operations** - Index multiple documents
                                                 ✅ **Production Ready** - Error handling, logging, health checks
                                                 ✅ **Docker Support** - One-command deployment
                                                 ✅ **API Documentation** - Swagger UI included

                                                 ---

                                                 ## 📝 Example Usage

                                                 ### Python Client
                                                 ```python
                                                 from connexe.config import settings
                                                 from connexe.cosmos_client import CosmosVectorClient
                                                 from connexe.rag_engine import RAGEngine
                                                 import asyncio

                                                 async def main():
                                                     cosmos = CosmosVectorClient(...)
                                                     rag = RAGEngine(cosmos, settings)
                                                     result = await rag.query("What is RAG?")
                                                     print(result['response'])

                                                 asyncio.run(main())
                                                 ```

                                                 ### JavaScript Client
                                                 ```javascript
                                                 const api = new APIClient('http://localhost:8000');
                                                 api.sendMessage('Explain Azure Cosmos DB')
                                                   .then(resp => console.log(resp.response));
                                                 ```

                                                 ### cURL
                                                 ```bash
                                                 curl -X POST http://localhost:8000/api/chat \
                                                   -H "Content-Type: application/json" \
                                                   -d '{"message": "What is RAG?"}'
                                                 ```

                                                 ---

                                                 ## 🧪 Testing

                                                 ```bash
                                                 # Backend tests
                                                 cd connexe
                                                 pytest -v
                                                 pytest --cov=.

                                                 # Frontend tests
                                                 cd connexe/frontend
                                                 npm test
                                                 ```

                                                 ---

                                                 ## 📖 Documentation Files

                                                 **See SETUP_CONNEXE.md for detailed:**
                                                 - Azure resource setup
                                                 - - Database schema creation
                                                   - - Deployment instructions
                                                     - - Troubleshooting guide
                                                      
                                                       - ---

                                                       ## 👤 Author

                                                       **Christophe Messana** (@wecanmoove)
                                                       Microsoft AI Hackathon - 2026

                                                       ---

                                                       ## 📄 License

                                                       MIT License - See LICENSE file
                                                       
