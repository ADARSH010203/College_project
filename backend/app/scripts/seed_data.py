import sys
import os
import asyncio
import uuid
from datetime import datetime, timezone

# Add the parent directory to the path so we can import app modules
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from app.core.db import connect_to_mongo, close_mongo_connection
from app.core.security import get_password_hash

async def seed_data():
    """
    Seed the database with sample data
    """
    print("Seeding MongoDB with sample data...")
    
    try:
        client = await connect_to_mongo()
        db = client["document_analysis"]
        
        # Create a sample user
        user_id = str(uuid.uuid4())
        user_data = {
            "id": user_id,
            "email": "test@example.com",
            "hashed_password": get_password_hash("password123"),
            "is_active": True,
            "created_at": datetime.now(timezone.utc)
        }
        
        # Check if user already exists
        existing_user = await db.users.find_one({"email": "test@example.com"})
        if not existing_user:
            await db.users.insert_one(user_data)
            print(f"Created user with ID: {user_id}")
        else:
            user_id = existing_user["id"]
            print(f"User already exists with ID: {user_id}")
        
        # Create a sample file
        file_id = str(uuid.uuid4())
        file_data = {
            "id": file_id,
            "user_id": user_id,
            "filename": "sample_recipe.jpg",
            "content_type": "image/jpeg",
            "file_type": "image",
            "size": 102400,
            "storage_path": f"uploads/{file_id}_sample_recipe.jpg",
            "url": f"http://localhost:9000/documents/{file_id}_sample_recipe.jpg",
            "status": "completed",
            "created_at": datetime.now(timezone.utc),
            "updated_at": datetime.now(timezone.utc)
        }
        
        # Check if file already exists
        existing_file = await db.files.find_one({"id": file_id})
        if not existing_file:
            await db.files.insert_one(file_data)
            print(f"Created file with ID: {file_id}")
        else:
            print(f"File already exists with ID: {file_id}")
        
        # Create a sample analysis result
        analysis_data = {
            "file_id": file_id,
            "domain": "recipe",
            "summary": "Chocolate chip cookies recipe",
            "entities": {
                "ingredients": ["flour", "sugar", "butter", "eggs", "chocolate chips"],
                "steps": ["Mix ingredients", "Shape into balls", "Bake at 350°F"]
            },
            "text_content": {"1": "Chocolate Chip Cookies Ingredients: 2 cups flour, 1 cup sugar, 1/2 cup butter, 1 egg, 1 cup chocolate chips. Instructions: Mix all ingredients together. Shape into balls and place on baking sheet. Bake at 350°F for 10-12 minutes."},
            "captions": ["Image of chocolate chip cookies"],
            "object_detections": ["cookies", "baking_sheet"],
            "llm_response": {"summary": "Recipe for chocolate chip cookies", "servings": 24},
            "confidence": 0.95,
            "created_at": datetime.now(timezone.utc)
        }
        
        # Check if analysis already exists
        existing_analysis = await db.analysis_results.find_one({"file_id": file_id})
        if not existing_analysis:
            await db.analysis_results.insert_one(analysis_data)
            print(f"Created analysis for file ID: {file_id}")
        else:
            print(f"Analysis already exists for file ID: {file_id}")
        
        print("Seeding completed successfully!")
        
    except Exception as e:
        print(f"Error seeding data: {e}")
    finally:
        await close_mongo_connection()

if __name__ == "__main__":
    asyncio.run(seed_data())