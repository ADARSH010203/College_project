from fastapi import APIRouter, HTTPException
from motor.motor_asyncio import AsyncIOMotorDatabase
from app.core.db import get_database
from app.schemas.analysis import AnalysisResponse

router = APIRouter()

@router.get("/{file_id}", response_model=AnalysisResponse)
async def get_analysis(file_id: str):
    """Get the analysis results for a file by its ID."""
    db: AsyncIOMotorDatabase = get_database()
    
    # Find file in database
    file_doc = await db.files.find_one({"id": file_id})
    if not file_doc:
        raise HTTPException(status_code=404, detail="File not found")
    
    # Find analysis result in database
    analysis_doc = await db.analysis_results.find_one({"file_id": file_id})
    if not analysis_doc:
        raise HTTPException(status_code=404, detail="Analysis not found")
    
    return AnalysisResponse(
        file_id=file_id,
        filename=file_doc["filename"],
        domain=analysis_doc.get("domain", "unknown"),
        summary=analysis_doc.get("summary", ""),
        entities=analysis_doc.get("entities", {}),
        ocr_text=str(analysis_doc.get("text_content", {})),
        captions=analysis_doc.get("captions", []) or [],
        object_detections=analysis_doc.get("object_detections", []) or [],
        llm_response=analysis_doc.get("llm_response", {}),
        confidence=analysis_doc.get("confidence", 0.0),
        created_at=analysis_doc.get("created_at")
    )