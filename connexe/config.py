"""Configuration centralisée via variables d'environnement"""
from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):
      # Azure Cosmos DB
      cosmos_db_endpoint: str = "https://your-cosmos.documents.azure.com:443/"
      cosmos_db_key: str = "your-key"
      cosmos_db_database: str = "hackathon_db"
      cosmos_db_container: str = "documents"

    # Azure OpenAI
      azure_openai_key: str = "your-key"
      azure_openai_endpoint: str = "https://your-resource.openai.azure.com/"
      azure_openai_deployment: str = "gpt-4"
      azure_openai_embedding_model: str = "text-embedding-3-large"

    # App
      environment: str = "development"
      log_level: str = "INFO"
      port: int = 8000
      redis_url: Optional[str] = None

    class Config:
              env_file = ".env"
              case_sensitive = False

settings = Settings()
