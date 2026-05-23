from datetime import datetime
from fastapi import APIRouter, File, UploadFile, Depends, HTTPException, status
from app.config import settings
from app.models.request_models import ChatMessageRequest
from app.models.response_models import ChatResponse
from app.models.db_models import Conversation
from app.api.dependencies import get_database
from app.services.chat_service import chat_service
from app.utils.logger import get_logger
from app.utils.exceptions import InvalidFileType, FileTooLarge
import aiofiles
import os
from pathlib import Path

logger = get_logger(__name__)

router = APIRouter(prefix="/api/chat", tags=["chat"])


@router.post("/message", response_model=ChatResponse)
async def send_message(
    request: ChatMessageRequest,
    db=Depends(get_database)
):
    """Send a message to the chatbot."""
    try:
        conversation = Conversation(
            conversation_id=request.conversation_id,
            messages=[],
            documents=[]
        )

        response = await chat_service.process_user_message(
            conversation,
            request.message
        )

        return ChatResponse(
            conversation_id=request.conversation_id,
            message=response["answer"],
            sources=response.get("sources"),
            timestamp=datetime.utcnow()
        )

    except Exception as e:
        logger.error(f"Error processing message: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )


@router.post("/upload")
async def upload_document(
    conversation_id: str,
    file: UploadFile = File(...),
    db=Depends(get_database)
):
    """Upload a PDF document."""
    try:
        if not file.filename.lower().endswith(".pdf"):
            raise InvalidFileType(file.filename.split(".")[-1])

        contents = await file.read()
        if len(contents) > settings.MAX_UPLOAD_SIZE:
            raise FileTooLarge(len(contents), settings.MAX_UPLOAD_SIZE)

        Path(settings.UPLOAD_FOLDER).mkdir(parents=True, exist_ok=True)

        file_path = os.path.join(settings.UPLOAD_FOLDER, file.filename)
        async with aiofiles.open(file_path, "wb") as f:
            await f.write(contents)

        logger.info(f"File uploaded: {file.filename}")

        return {
            "filename": file.filename,
            "size": len(contents),
            "message": "File uploaded successfully"
        }

    except InvalidFileType as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=e.message
        )
    except FileTooLarge as e:
        raise HTTPException(
            status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE,
            detail=e.message
        )
    except Exception as e:
        logger.error(f"Error uploading file: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )
