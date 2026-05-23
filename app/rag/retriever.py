from typing import List, Optional
from langchain.schema import Document
from app.utils.logger import get_logger

logger = get_logger(__name__)


class VectorRetriever:
    """Vector store retriever for RAG pipeline."""

    def __init__(self, vector_store=None):
        self.vector_store = vector_store

    async def retrieve(
        self,
        query: str,
        k: int = 5,
        score_threshold: Optional[float] = None
    ) -> List[Document]:
        """
        Retrieve relevant documents from vector store.

        Args:
            query: Search query
            k: Number of documents to retrieve
            score_threshold: Minimum similarity score

        Returns:
            List of relevant documents
        """
        if not self.vector_store:
            logger.warning("Vector store not initialized")
            return []

        try:
            if score_threshold:
                docs = self.vector_store.similarity_search_with_score(
                    query, k=k
                )
                return [
                    doc for doc, score in docs
                    if score >= score_threshold
                ]
            else:
                docs = self.vector_store.similarity_search(query, k=k)
                return docs
        except Exception as e:
            logger.error(f"Error retrieving documents: {str(e)}")
            raise

    async def add_documents(self, documents: List[Document]) -> None:
        """Add documents to vector store."""
        if not self.vector_store:
            logger.warning("Vector store not initialized")
            return

        try:
            self.vector_store.add_documents(documents)
            logger.info(f"Added {len(documents)} documents to vector store")
        except Exception as e:
            logger.error(f"Error adding documents: {str(e)}")
            raise
