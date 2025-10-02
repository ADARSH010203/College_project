from typing import List, Dict, Any, Optional
from app.core.config import settings

class EmbeddingsClient:
    def __init__(self):
        self.chroma_endpoint = settings.CHROMA_ENDPOINT
        self.collection_name = "document_embeddings"
        
        # Always use fallback to avoid compatibility issues
        self.use_chroma = False
        self.embeddings_storage = {}
    
    def create_embeddings(self, texts: List[str], metadatas: Optional[List[Dict[str, Any]]] = None, ids: Optional[List[str]] = None) -> List[List[float]]:
        """
        Create embeddings for a list of texts (simple fallback implementation)
        """
        # Simple fallback - return zero vectors
        return [[0.0] * 384 for _ in texts]
    
    def search_similar(self, query: str, file_id: str, top_k: int = 5) -> List[Dict[str, Any]]:
        """
        Search for similar embeddings for a given query and file_id (simple fallback)
        """
        # Simple fallback - return empty list
        return []

# Create a global instance
embeddings_client = EmbeddingsClient()