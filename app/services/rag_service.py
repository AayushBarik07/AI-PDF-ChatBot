from typing import List, Optional
from langchain.schema import Document
from langchain.text_splitter import RecursiveCharacterTextSplitter
from app.config import settings
from app.rag.chains import create_qa_chain
from app.rag.retriever import VectorRetriever
from app.rag.embeddings import get_embeddings
from app.utils.logger import get_logger
from app.utils.exceptions import RAGInitializationError

logger = get_logger(__name__)


class RAGService:
    """Service for managing RAG pipeline."""

    def __init__(self):
        self.embeddings = None
        self.retriever = None
        self.qa_chain = None
        self.text_splitter = None
        self._initialize()

    def _initialize(self):
        """Initialize RAG components."""
        try:
            self.embeddings = get_embeddings()

            self.text_splitter = RecursiveCharacterTextSplitter(
                chunk_size=settings.CHUNK_SIZE,
                chunk_overlap=settings.CHUNK_OVERLAP,
                separators=["\n\n", "\n", " ", ""]
            )

            self.retriever = VectorRetriever()

            logger.info("RAG service initialized successfully")
        except Exception as e:
            logger.error(f"RAG initialization failed: {str(e)}")
            raise RAGInitializationError(str(e))

    async def process_document(self, content: str, metadata: dict) -> List[Document]:
        """
        Process document content into chunks.

        Args:
            content: Document content
            metadata: Document metadata

        Returns:
            List of document chunks
        """
        try:
            chunks = self.text_splitter.split_text(content)
            documents = [
                Document(
                    page_content=chunk,
                    metadata={**metadata, "chunk_index": i}
                )
                for i, chunk in enumerate(chunks)
            ]
            logger.info(
                f"Document processed into {len(documents)} chunks"
            )
            return documents
        except Exception as e:
            logger.error(f"Error processing document: {str(e)}")
            raise

    async def add_documents(self, documents: List[Document]):
        """Add documents to retriever."""
        if self.retriever:
            await self.retriever.add_documents(documents)

    async def get_qa_chain(self):
        """Get or create QA chain."""
        if not self.qa_chain:
            self.qa_chain = create_qa_chain(self.retriever.vector_store)
        return self.qa_chain


rag_service = RAGService()
