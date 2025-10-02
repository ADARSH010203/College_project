import os
from datetime import datetime, timezone
import tempfile
from pathlib import Path
from typing import Dict, Any, Optional, Callable
import uuid

from motor.motor_asyncio import AsyncIOMotorClient  # pyright: ignore[reportMissingImports]
from pymongo import MongoClient  # pyright: ignore[reportMissingImports]

from app.workers.celery_app import celery_app
from app.core.storage import storage
from app.extractor.preprocessing import preprocess_image
from app.extractor.ocr import extract_text
from app.extractor.vision import caption_stub, detect_objects_stub
from app.extractor.domain_classifier import classify_domain
from app.extractor.domain_extractors import (
    medicine_extractor,
    receipt_extractor,
    law_extractor,
    recipe_extractor
)
from app.models.file import FileStatus

@celery_app.task(bind=True, max_retries=3)
def analyze_file(self, file_id: str, task_id: str) -> Dict[str, Any]:
    """Analyze an uploaded file and extract information."""
    client: MongoClient = MongoClient(os.getenv("MONGODB_URL", "mongodb://localhost:27017"))
    db = client[os.getenv("MONGODB_DATABASE", "document_analysis")]
    temp_dir = tempfile.mkdtemp()
    
    try:
        # Update task and file status to processing
        db.task_logs.update_one(
            {"task_id": task_id},
            {
                "$set": {
                    "status": "processing",
                    "started_at": datetime.now(timezone.utc)
                }
            }
        )
        
        db.files.update_one(
            {"id": file_id},
            {"$set": {"status": "processing"}}
        )
        
        # Get file info
        file_doc = db.files.find_one({"id": file_id})
        if not file_doc:
            raise ValueError(f"File {file_id} not found")
        
        # Download file
        local_path = os.path.join(temp_dir, str(file_doc["filename"]))
        storage.download_file(str(file_doc["storage_path"]), local_path)
        
        # Process document based on type
        file_type = str(file_doc["file_type"])
        pages = {1: local_path}  # Simplified preprocessing for now
        
        # Extract text from pages
        text_results: Dict[int, str] = {}
        for page_num, page_path in pages.items():
            text_results[page_num] = str(extract_text(page_path))
        
        # Run vision analysis
        vision_results = {}
        for page_num, page_path in pages.items():
            vision_results[page_num] = {
                "caption": caption_stub(page_path),
                "objects": detect_objects_stub(page_path)
            }
        
        # Combine text for analysis
        full_text = " ".join(
            text for page_num in sorted(text_results.keys())
            for text in [text_results[page_num]]
        )
        
        # Analyze domain and extract entities
        domain, confidence = classify_domain(full_text)
        if file_doc.get("domain_hint"):
            domain = str(file_doc["domain_hint"])
        
        # Get domain-specific extractor
        extractors = {
            "medicine": medicine_extractor,
            "receipt": receipt_extractor,
            "law": law_extractor,
            "recipe": recipe_extractor,
        }
        extractor = extractors.get(domain, lambda x: {"type": "unknown"})
        entities = extractor(full_text)
        
        # Generate summary (placeholder for now)
        summary = f"Document with {len(pages)} page(s), classified as {domain} with {confidence:.2f} confidence."
        
        # Create analysis result
        analysis_result = {
            "file_id": file_id,
            "domain": domain,
            "text_content": text_results,
            "vision_content": vision_results,
            "entities": entities,
            "embedding_ids": [],  # Embeddings not implemented yet
            "summary": summary,
            "created_at": datetime.now(timezone.utc)
        }
        
        # Save analysis result
        db.analysis_results.insert_one(analysis_result)
        
        # Update file status
        db.files.update_one(
            {"id": file_id},
            {"$set": {
                "status": "completed",
                "metadata": {
                    "page_count": len(pages),
                    "domain": domain,
                    "has_entities": bool(entities),
                }
            }}
        )
        
        # Update task status
        db.task_logs.update_one(
            {"task_id": task_id},
            {
                "$set": {
                    "status": "completed",
                    "completed_at": datetime.now(timezone.utc),
                    "result": {
                        "page_count": len(pages),
                        "domain": domain,
                        "entity_count": len(entities) if isinstance(entities, list) else 1
                    }
                }
            }
        )
        
        return {
            "status": "completed",
            "file_id": file_id,
            "task_id": task_id,
            "domain": domain,
            "confidence": confidence,
            "page_count": len(pages)
        }
        
    except Exception as e:
        # Update task status to error
        db.task_logs.update_one(
            {"task_id": task_id},
            {
                "$set": {
                    "status": "error",
                    "error": str(e),
                    "completed_at": datetime.now(timezone.utc)
                }
            }
        )
        
        # Update file status to error
        db.files.update_one(
            {"id": file_id},
            {
                "$set": {
                    "status": "error",
                    "error": str(e)
                }
            }
        )
        
        self.retry(exc=e)
        # Return a default response to satisfy the return type
        return {
            "status": "error",
            "file_id": file_id,
            "task_id": task_id,
            "error": str(e)
        }
        
    finally:
        # Close MongoDB connection
        client.close()
        
        # Cleanup temp files
        if os.path.exists(temp_dir):
            import shutil
            shutil.rmtree(temp_dir)