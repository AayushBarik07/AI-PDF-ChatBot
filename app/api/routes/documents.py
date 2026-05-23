from fastapi import APIRouter, Depends, HTTPException, status
from app.models.response_models import DocumentResponse, ConversationResponse
from app.api.dependencies import get_database
from app.utils.logger import get_logger
from app.utils.exceptions import DocumentNotFound, ConversationNotFound
from datetime import datetime

logger = get_logger(__name__)

router = APIRouter(prefix="/api/documents", tags=["documents"])


@router.get("/{conversation_id}", response_model=ConversationResponse)
async def get_conversation_documents(
    conversation_id: str,
    db=Depends(get_database)
):
    """Get all documents in a conversation."""
    try:
        conversations = db.get_collection("conversations")
        conversation = await conversations.find_one(
            {"conversation_id": conversation_id}
        )

        if not conversation:
            raise ConversationNotFound(conversation_id)

        documents = conversation.get("documents", [])
        message_count = len(conversation.get("messages", []))
        document_count = len(documents)

        return ConversationResponse(
            conversation_id=conversation_id,
            title=conversation.get("title"),
            message_count=message_count,
            document_count=document_count,
            created_at=conversation.get("created_at", datetime.utcnow()),
            updated_at=conversation.get("updated_at", datetime.utcnow())
        )

    except ConversationNotFound as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=e.message
        )
    except Exception as e:
        logger.error(f"Error retrieving documents: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )


@router.delete("/{document_id}")
async def delete_document(
    document_id: str,
    conversation_id: str,
    db=Depends(get_database)
):
    """Delete a document from a conversation."""
    try:
        conversations = db.get_collection("conversations")
        result = await conversations.update_one(
            {"conversation_id": conversation_id},
            {"$pull": {"documents": {"document_id": document_id}}}
        )

        if result.matched_count == 0:
            raise ConversationNotFound(conversation_id)

        if result.modified_count == 0:
            raise DocumentNotFound(document_id)

        logger.info(f"Document deleted: {document_id}")

        return {
            "message": "Document deleted successfully",
            "document_id": document_id
        }

    except (DocumentNotFound, ConversationNotFound) as e:
        raise HTTPException(
            status_code=e.status_code,
            detail=e.message
        )
    except Exception as e:
        logger.error(f"Error deleting document: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )
