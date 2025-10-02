# Backend Documentation

## Overview
This is the backend service for the multi-domain document & image analysis application. It provides RESTful APIs for user authentication, file upload, document analysis, and question answering.

## Tech Stack
- **Framework**: FastAPI
- **Database**: MongoDB
- **Task Queue**: Celery with Redis
- **Storage**: S3-compatible storage (MinIO for local development)
- **OCR**: pytesseract, pdfplumber, PyMuPDF
- **Vision Models**: BLIP (captioning), YOLO (object detection) - stubs included
- **Embeddings**: ChromaDB with sentence-transformers fallback
- **LLM**: Groq API with local model fallback

## API Endpoints

### Authentication
- `POST /api/v1/auth/register` - Register a new user
- `POST /api/v1/auth/login` - Login and get access token

### File Upload & Analysis
- `POST /api/v1/upload` - Upload a document/image for analysis
- `GET /api/v1/task/{task_id}` - Get task status
- `GET /api/v1/analysis/{file_id}` - Get analysis results
- `POST /api/v1/qa` - Ask questions about analyzed documents
- `POST /api/v1/delete` - Delete a file and its analysis

## Worker Pipeline
The analysis process is handled by a Celery worker that performs these steps:
1. Download file from storage
2. Detect mime and type
3. Convert pages to images (if needed)
4. For each image:
   - Preprocess (deskew/denoise/auto-rotate)
   - Run OCR
   - Run vision models (stubs)
5. Aggregate OCR and visual metadata
6. Run domain classifier
7. Call domain extractors
8. Create embeddings and store in ChromaDB
9. Build analysis JSON and save to DB
10. Generate LLM analysis
11. Update task status

## Domain Extractors
- Medicine: Extract medications, doses, frequencies
- Receipt: Extract merchant, items, totals
- Law: Extract parties, clauses, risks
- Recipe: Extract ingredients, steps, servings
- Generic: Extract captions and objects

## Development Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Set up environment variables (see `.env.example`)

3. Initialize the database:
   ```bash
   python app/scripts/init_db.py
   ```

4. Run the development server:
   ```bash
   uvicorn app.main:app --reload
   ```

5. Run the Celery worker:
   ```bash
   celery -A app.workers.celery_app worker --loglevel=info
   ```

## Environment Variables
See `.env.example` for required environment variables.