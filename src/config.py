"""
Configuration module for ICD10 Classification application.

Handles environment variable validation, logging setup, and LLM initialization.
"""

import logging
import os
from functools import lru_cache
from typing import Optional

from dotenv import load_dotenv
from langchain_openai import AzureChatOpenAI, AzureOpenAIEmbeddings
from langchain_community.vectorstores import FAISS
from langsmith import Client

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)


class Settings:
    """Application settings loaded from environment variables."""

    # Azure OpenAI
    AZURE_OPENAI_API_KEY: str = os.getenv("AZURE_OPENAI_API_KEY", "")
    AZURE_OPENAI_ENDPOINT: str = os.getenv("AZURE_OPENAI_ENDPOINT", "")
    AZURE_OPENAI_MODEL: str = os.getenv("AZURE_OPENAI_MODEL", "gpt-35-turbo-16k")
    OPENAI_API_VERSION: str = os.getenv("OPENAI_API_VERSION", "2023-03-15-preview")

    # LangChain / LangSmith
    LANGCHAIN_TRACING_V2: str = os.getenv("LANGCHAIN_TRACING_V2", "false")
    LANGCHAIN_PROJECT: str = os.getenv("LANGCHAIN_PROJECT", "ICD10 classification")
    LANGCHAIN_API_KEY: Optional[str] = os.getenv("LANGCHAIN_API_KEY")

    # Vector Store
    FAISS_INDEX_PATH: str = os.getenv("FAISS_INDEX_PATH", "faiss_store_icd_guidelines")
    RETRIEVER_K: int = int(os.getenv("RETRIEVER_K", "10"))

    @classmethod
    def validate(cls) -> None:
        """Validate required environment variables."""
        required = ["AZURE_OPENAI_API_KEY", "AZURE_OPENAI_ENDPOINT"]
        missing = [var for var in required if not getattr(cls, var)]
        if missing:
            raise EnvironmentError(
                f"Missing required environment variables: {', '.join(missing)}"
            )


@lru_cache()
def get_settings() -> Settings:
    """Get cached settings instance."""
    Settings.validate()
    return Settings()


@lru_cache()
def get_llm() -> AzureChatOpenAI:
    """Initialize and cache Azure OpenAI LLM."""
    settings = get_settings()
    logger.info(f"Initializing Azure OpenAI LLM: {settings.AZURE_OPENAI_MODEL}")
    return AzureChatOpenAI(
        model=settings.AZURE_OPENAI_MODEL,
        api_version=settings.OPENAI_API_VERSION,
    )


@lru_cache()
def get_embeddings() -> AzureOpenAIEmbeddings:
    """Initialize and cache Azure OpenAI embeddings."""
    logger.info("Initializing Azure OpenAI embeddings")
    return AzureOpenAIEmbeddings()


@lru_cache()
def get_retriever():
    """Load FAISS vector store and return retriever."""
    settings = get_settings()
    logger.info(f"Loading FAISS index from: {settings.FAISS_INDEX_PATH}")
    db = FAISS.load_local(
        settings.FAISS_INDEX_PATH,
        embeddings=get_embeddings(),
        allow_dangerous_deserialization=True,
    )
    return db.as_retriever(
        search_type="similarity",
        search_kwargs={"k": settings.RETRIEVER_K},
    )


def get_langsmith_client() -> Optional[Client]:
    """Get LangSmith client if API key is configured."""
    settings = get_settings()
    if settings.LANGCHAIN_API_KEY:
        os.environ["LANGCHAIN_TRACING_V2"] = settings.LANGCHAIN_TRACING_V2
        os.environ["LANGCHAIN_PROJECT"] = settings.LANGCHAIN_PROJECT
        return Client()
    return None
