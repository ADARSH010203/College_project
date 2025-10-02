import sys
import os
import asyncio

# Add the parent directory to the path so we can import app modules
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from app.core.db import connect_to_mongo, close_mongo_connection

async def init_db():
    """
    Initialize the database by creating indexes
    """
    print("Initializing MongoDB...")
    try:
        client = await connect_to_mongo()
        db = client["document_analysis"]
        
        # Create indexes for better performance
        await db.users.create_index("email", unique=True)
        await db.files.create_index("id", unique=True)
        await db.files.create_index("user_id")
        await db.task_logs.create_index("task_id", unique=True)
        await db.task_logs.create_index("file_id")
        await db.analysis_results.create_index("file_id", unique=True)
        await db.qa_history.create_index("file_id")
        
        print("Database indexes created successfully!")
    except Exception as e:
        print(f"Error initializing database: {e}")
    finally:
        await close_mongo_connection()

if __name__ == "__main__":
    asyncio.run(init_db())
