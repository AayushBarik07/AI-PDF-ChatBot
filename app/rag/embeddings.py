from langchain_openai import OpenAIEmbeddings
from app.config import settings
from app.utils.logger import get_logger

logger = get_logger(__name__)


def get_embeddings():
    """Get LangChain embeddings using Claude via OpenAI compatibility layer."""
    try:
        embeddings = OpenAIEmbeddings(
            model=settings.EMBEDDINGS_MODEL,
            api_key=settings.ANTHROPIC_API_KEY,
        )
        logger.info(f"Embeddings initialized with model: {settings.EMBEDDINGS_MODEL}")
        return embeddings
    except Exception as e:
        logger.error(f"Failed to initialize embeddings: {str(e)}")
        raise
