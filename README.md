# Multi-Domain Document & Image Analysis Platform

## Overview
A web application that allows users to upload any image/document (jpg/png/pdf/docx/txt), analyzes it using OCR, computer vision, and domain-specific extraction, stores structured results, and provides a chat/Q&A interface bound to each uploaded file.

Initial supported domains:
- Recipe
- Medicine (prescription)
- Receipt/Invoice
- Law/Contract
- General images

## Features
- **Upload Interface**: Drag & drop or camera capture for documents/images
- **AI Analysis**: OCR, vision models, and domain-specific extraction
- **Structured Data**: Extracted entities organized by domain
- **Chat Interface**: Q&A system bound to each document
- **Export Options**: JSON, CSV, PDF summary export
- **Responsive Design**: Works on mobile and desktop

## Tech Stack

### Backend
- **Framework**: Python + FastAPI
- **Database**: MongoDB
- **Task Queue**: Celery with Redis
- **Storage**: S3-compatible (MinIO for local dev)
- **OCR & Parsing**: PyMuPDF, pdfplumber, pytesseract
- **Vision**: BLIP captioning and YOLO object-detection stubs
- **Embeddings**: ChromaDB with sentence-transformers fallback
- **LLM**: Groq API with local model fallback

### Frontend
- **Framework**: React with Vite
- **Styling**: Tailwind CSS
- **UI Components**: Responsive, SnapRecipe-inspired UX

## Architecture
```mermaid
graph TD
    A[Frontend - React/Vite] --> B[Backend API - FastAPI]
    B --> C[MongoDB]
    B --> D[Redis - Celery]
    B --> E[S3/MinIO Storage]
    F[Celery Workers] --> B
    F --> G[ChromaDB]
    F --> H[LLM - Groq/HF]
```

## Quick Start

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd document-analysis-platform
   ```

2. **Set up environment variables**
   ```bash
   cp .env.example .env
   # Edit .env file with your configuration
   ```

3. **Start all services**
   ```bash
   docker-compose up --build
   ```

4. **Initialize the database**
   ```bash
   docker-compose exec backend python app/scripts/init_db.py
   ```

5. **Access the application**
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:8000
   - MinIO Console: http://localhost:9001

## API Endpoints

### Authentication
- `POST /api/v1/auth/register` - Register a new user
- `POST /api/v1/auth/login` - Login and get access token

### File Management
- `POST /api/v1/upload` - Upload a document/image
- `GET /api/v1/task/{task_id}` - Get task status
- `GET /api/v1/analysis/{file_id}` - Get analysis results
- `POST /api/v1/qa` - Ask questions about analyzed documents
- `POST /api/v1/delete` - Delete a file and its analysis

## Development

### Backend Development
1. Install Python dependencies:
   ```bash
   cd backend
   pip install -r requirements.txt
   ```

2. Run the development server:
   ```bash
   uvicorn app.main:app --reload
   ```

3. Run Celery worker:
   ```bash
   celery -A app.workers.celery_app worker --loglevel=info
   ```

### Frontend Development
1. Install Node dependencies:
   ```bash
   cd frontend
   npm install
   ```

2. Run the development server:
   ```bash
   npm run dev
   ```

## Environment Variables
See `.env.example` for all required environment variables.

## Project Structure
```
├── backend/
│   ├── app/
│   │   ├── api/          # API endpoints
│   │   ├── core/         # Core configuration and utilities
│   │   ├── models/       # Database models
│   │   ├── schemas/      # Pydantic schemas
│   │   ├── workers/      # Celery workers
│   │   ├── extractor/    # OCR and domain extractors
│   │   ├── llm/          # LLM client and prompts
│   │   ├── embeddings/   # Embedding utilities
│   │   ├── utils/        # Utility functions
│   │   └── scripts/      # Initialization scripts
│   ├── requirements.txt
│   └── Dockerfile
├── frontend/
│   ├── src/
│   │   ├── components/   # React components
│   │   ├── pages/        # Page components
│   │   └── utils/        # Utility functions
│   ├── package.json
│   └── Dockerfile
├── docker-compose.yml
├── .env.example
└── README.md
```

## Adding New Domain Extractors

1. Create a new extractor function in `backend/app/extractor/domain_extractors.py`
2. Add domain-specific prompt in `backend/app/llm/prompts.py`
3. Update the domain classifier in `backend/app/extractor/domain_classifier.py`
4. Update the frontend to display the new entity types

## Production Considerations

1. **Security**:
   - Use HTTPS in production
   - Set strong passwords for all services
   - Use production-ready JWT secrets
   - Implement proper user authentication and authorization

2. **Infrastructure**:
   - Use managed services for MongoDB, Redis, and S3 in production
   - Deploy ChromaDB separately or use managed vector database
   - Use production LLM API keys (Groq)
   - Implement proper logging and monitoring

3. **Scaling**:
   - Scale Celery workers based on workload
   - Use CDN for static assets
   - Implement caching for frequently accessed data

## License
This project is licensed under the MIT License - see the LICENSE file for details.