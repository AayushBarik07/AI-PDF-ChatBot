from motor.motor_asyncio import AsyncIOMotorClient, AsyncIOMotorDatabase
from app.config import settings
from app.utils.logger import get_logger

logger = get_logger(__name__)

_mongodb_client: AsyncIOMotorClient = None
_db: AsyncIOMotorDatabase = None


async def connect_to_mongo():
    """Connect to MongoDB."""
    global _mongodb_client, _db
    try:
        _mongodb_client = AsyncIOMotorClient(settings.mongodb_url_with_auth)
        _db = _mongodb_client[settings.MONGODB_DB_NAME]
        await _mongodb_client.server_info()
        logger.info("Connected to MongoDB successfully")
    except Exception as e:
        logger.error(f"Failed to connect to MongoDB: {str(e)}")
        raise


async def close_mongo_connection():
    """Close MongoDB connection."""
    global _mongodb_client
    if _mongodb_client is not None:
        _mongodb_client.close()
        logger.info("Closed MongoDB connection")


def get_database() -> AsyncIOMotorDatabase:
    """Get MongoDB database instance."""
    return _db
