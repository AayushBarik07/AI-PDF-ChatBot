from fastapi import HTTPException, status


class AppException(Exception):
    def __init__(self, message: str, status_code: int = 500):
        self.message = message
        self.status_code = status_code
        super().__init__(self.message)


class PDFServiceException(AppException):
    def __init__(self, message: str):
        super().__init__(message, status.HTTP_502_BAD_GATEWAY)


class DocumentNotFound(AppException):
    def __init__(self, document_id: str):
        super().__init__(
            f"Document not found: {document_id}",
            status.HTTP_404_NOT_FOUND
        )


class ConversationNotFound(AppException):
    def __init__(self, conversation_id: str):
        super().__init__(
            f"Conversation not found: {conversation_id}",
            status.HTTP_404_NOT_FOUND
        )


class InvalidFileType(AppException):
    def __init__(self, file_type: str):
        super().__init__(
            f"Invalid file type: {file_type}. Only PDF files are allowed.",
            status.HTTP_400_BAD_REQUEST
        )


class FileTooLarge(AppException):
    def __init__(self, size: int, max_size: int):
        super().__init__(
            f"File size {size} exceeds maximum allowed {max_size}",
            status.HTTP_413_REQUEST_ENTITY_TOO_LARGE
        )


class RAGInitializationError(AppException):
    def __init__(self, message: str):
        super().__init__(
            f"RAG initialization error: {message}",
            status.HTTP_500_INTERNAL_SERVER_ERROR
        )


class ChatServiceError(AppException):
    def __init__(self, message: str):
        super().__init__(
            f"Chat service error: {message}",
            status.HTTP_500_INTERNAL_SERVER_ERROR
        )
