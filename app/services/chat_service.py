from datetime import datetime
from typing import List, Optional
from app.services.pdf_service import pdf_service
from app.services.rag_service import rag_service
from app.models.db_models import Message, Document, Conversation
from app.utils.logger import get_logger
from app.utils.constants import ChatRole
from app.utils.exceptions import ChatServiceError

logger = get_logger(__name__)


class ChatService:
    """Service for managing chat conversations and RAG integration."""

    async def create_conversation(
        self,
        conversation_id: str,
        user_id: Optional[str] = None,
        title: Optional[str] = None
    ) -> Conversation:
        """Create a new conversation."""
        try:
            conversation = Conversation(
                conversation_id=conversation_id,
                user_id=user_id,
                title=title
            )
            logger.info(f"Conversation created: {conversation_id}")
            return conversation
        except Exception as e:
            logger.error(f"Error creating conversation: {str(e)}")
            raise ChatServiceError(str(e))

    async def add_message(
        self,
        conversation: Conversation,
        role: str,
        content: str
    ) -> Message:
        """Add message to conversation."""
        try:
            message = Message(
                role=role,
                content=content,
                timestamp=datetime.utcnow()
            )
            conversation.messages.append(message)
            conversation.updated_at = datetime.utcnow()
            logger.debug(f"Message added to {conversation.conversation_id}")
            return message
        except Exception as e:
            logger.error(f"Error adding message: {str(e)}")
            raise ChatServiceError(str(e))

    async def process_user_message(
        self,
        conversation: Conversation,
        user_message: str
    ) -> dict:
        """
        Process user message and generate response.

        Args:
            conversation: Current conversation
            user_message: User's message

        Returns:
            Response dictionary with answer and sources
        """
        try:
            await self.add_message(
                conversation,
                ChatRole.USER.value,
                user_message
            )

            response = await self._generate_response(
                user_message,
                conversation.messages
            )

            await self.add_message(
                conversation,
                ChatRole.ASSISTANT.value,
                response["answer"]
            )

            logger.info(f"Response generated for {conversation.conversation_id}")
            return response

        except Exception as e:
            logger.error(f"Error processing message: {str(e)}")
            raise ChatServiceError(str(e))

    async def add_document(
        self,
        conversation: Conversation,
        file_path: str,
        document_name: str,
        document_id: str
    ) -> Document:
        """Add document to conversation."""
        try:
            extracted_data = await pdf_service.extract_pdf(
                file_path,
                document_id
            )

            content = self._extract_content_from_pdf_data(extracted_data)

            documents = await rag_service.process_document(
                content,
                {"document_id": document_id, "name": document_name}
            )

            await rag_service.add_documents(documents)

            doc = Document(
                document_id=document_id,
                name=document_name,
                size=len(content),
                pages=len(extracted_data.get("pages", [])),
                content=content
            )

            conversation.documents.append(doc)
            conversation.updated_at = datetime.utcnow()

            logger.info(f"Document added to conversation: {document_id}")
            return doc

        except Exception as e:
            logger.error(f"Error adding document: {str(e)}")
            raise ChatServiceError(str(e))

    async def _generate_response(
        self,
        query: str,
        conversation_history: List[Message]
    ) -> dict:
        """Generate RAG-based response."""
        try:
            qa_chain = await rag_service.get_qa_chain()
            if not qa_chain:
                return {
                    "answer": "RAG system not initialized. Please ensure documents are loaded.",
                    "sources": []
                }

            response = await qa_chain.arun(
                query=query,
                return_source_documents=True
            )

            return {
                "answer": response.get("result", ""),
                "sources": [
                    {
                        "content": doc.page_content,
                        "metadata": doc.metadata
                    }
                    for doc in response.get("source_documents", [])
                ]
            }
        except Exception as e:
            logger.error(f"Error generating response: {str(e)}")
            return {
                "answer": f"Error generating response: {str(e)}",
                "sources": []
            }

    def _extract_content_from_pdf_data(self, extracted_data: dict) -> str:
        """Extract text content from PDF extraction result."""
        pages = extracted_data.get("pages", [])
        content_parts = []

        for page in pages:
            if isinstance(page, dict):
                text = page.get("text", "")
            else:
                text = str(page)
            if text:
                content_parts.append(text)

        return "\n".join(content_parts)


chat_service = ChatService()
