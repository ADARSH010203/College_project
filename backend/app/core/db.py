import os
from typing import Optional
from motor.motor_asyncio import AsyncIOMotorClient, AsyncIOMotorDatabase
from app.core.config import settings

# Global variables for database connections
_client: Optional[AsyncIOMotorClient] = None
_db: Optional[AsyncIOMotorDatabase] = None

async def connect_to_mongo() -> AsyncIOMotorClient:
    """Create a MongoDB connection using motor."""
    global _client
    if _client is None:
        try:
            mongodb_url = os.getenv("MONGODB_URL", "mongodb://root:example@mongodb:27017")
            _client = AsyncIOMotorClient(mongodb_url)
            # Verify connection is working
            await _client.admin.command('ping')
            print("Successfully connected to MongoDB")
        except Exception as e:
            print(f"Error connecting to MongoDB: {str(e)}")
            raise
    return _client

def get_database(database_name: Optional[str] = None) -> AsyncIOMotorDatabase:
    """Get database instance."""
    global _client
    if _client is None:
        raise RuntimeError("Database client not initialized. Call connect_to_mongo() first.")
    db_name = database_name or os.getenv("MONGODB_DATABASE", "document_analysis")
    return _client[db_name]

async def close_mongo_connection() -> None:
    """Close MongoDB connection."""
    global _client
    if _client:
        _client.close()
        _client = None
        print("MongoDB connection closed")