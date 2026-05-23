from enum import Enum

API_V1_PREFIX = "/api/v1"
HEALTH_CHECK_ENDPOINT = "/health"

ALLOWED_FILE_TYPES = {"pdf"}
DEFAULT_MAX_UPLOAD_SIZE = 52428800

DEFAULT_CHUNK_SIZE = 1000
DEFAULT_CHUNK_OVERLAP = 200

DEFAULT_LLM_TEMPERATURE = 0.7
DEFAULT_LLM_MAX_TOKENS = 2000


class Environment(str, Enum):
    DEVELOPMENT = "development"
    STAGING = "staging"
    PRODUCTION = "production"


class ChatRole(str, Enum):
    USER = "user"
    ASSISTANT = "assistant"
    SYSTEM = "system"
