# Guide d'Installation

## Prérequis
- Python 3.9+
- Azure CLI
- Git

## Installation
```bash
git clone https://github.com/wecanmoove/microsoft-ai-hackathon
cd microsoft-ai-hackathon
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# Remplir .env avec vos credentials Azure
python -m uvicorn src.app:app --reload
```

## Configuration Azure
1. Azure Cosmos DB (vCore MongoDB)
2. Azure OpenAI Service
3. Variables d'environnement dans .env