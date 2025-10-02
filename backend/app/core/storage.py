import os
from typing import Optional, BinaryIO
import logging
from minio import Minio
from minio.error import S3Error
from fastapi import UploadFile
from app.core.config import settings

logger = logging.getLogger(__name__)

class StorageClient:
    def __init__(self):
        """Initialize the storage client with MinIO configuration."""
        self.client = None
        self.initialized = False
        self.bucket_name = settings.S3_BUCKET_NAME
        
        # Try to initialize the client
        try:
            self.client = Minio(
                settings.S3_ENDPOINT,
                access_key=settings.S3_ACCESS_KEY,
                secret_key=settings.S3_SECRET_KEY,
                secure=settings.S3_SECURE
            )
            
            # Test connection by checking if we can list buckets
            self.client.list_buckets()
            
            # Create bucket if it doesn't exist
            try:
                if not self.client.bucket_exists(self.bucket_name):
                    self.client.make_bucket(self.bucket_name)
                    logger.info(f"Created bucket: {self.bucket_name}")
                self.initialized = True
            except S3Error as e:
                logger.warning(f"Could not create bucket {self.bucket_name}: {e}")
                self.initialized = False
        except Exception as e:
            logger.warning(f"Could not initialize MinIO client: {e}")
            self.initialized = False
    
    def _ensure_initialized(self):
        """Ensure the storage client is initialized before operations."""
        if not self.initialized or self.client is None:
            raise Exception("Storage client not properly initialized. Check MinIO connection.")
    
    async def upload_file_stream(self, file: UploadFile, object_name: str) -> str:
        """Upload a file from FastAPI UploadFile and return the URL."""
        self._ensure_initialized()
        
        try:
            # Get file size
            file.file.seek(0, 2)  # Seek to end
            file_size = file.file.tell()
            file.file.seek(0)  # Reset to beginning
            
            # Upload file
            self.client.put_object(
                self.bucket_name,
                object_name,
                file.file,
                file_size,
                content_type=file.content_type
            )
            
            return self._get_object_url(object_name)
        except S3Error as e:
            logger.error(f"Error uploading file {object_name}: {e}")
            raise
        except Exception as e:
            logger.error(f"Unexpected error uploading file {object_name}: {e}")
            raise
    
    def upload_file(self, file_path: str, object_name: str) -> str:
        """Upload a file from disk and return the URL."""
        self._ensure_initialized()
        
        try:
            self.client.fput_object(
                self.bucket_name,
                object_name,
                file_path
            )
            return self._get_object_url(object_name)
        except S3Error as e:
            logger.error(f"Error uploading file {object_name}: {e}")
            raise
        except Exception as e:
            logger.error(f"Unexpected error uploading file {object_name}: {e}")
            raise
            
    def download_file(self, object_name: str, file_path: str) -> None:
        """Download a file from storage to disk."""
        self._ensure_initialized()
        
        try:
            self.client.fget_object(
                self.bucket_name,
                object_name,
                file_path
            )
        except S3Error as e:
            logger.error(f"Error downloading file {object_name}: {e}")
            raise
        except Exception as e:
            logger.error(f"Unexpected error downloading file {object_name}: {e}")
            raise
            
    def get_file_stream(self, object_name: str) -> BinaryIO:
        """Get a file as a stream."""
        self._ensure_initialized()
        
        try:
            return self.client.get_object(
                self.bucket_name,
                object_name
            )
        except S3Error as e:
            logger.error(f"Error getting file stream for {object_name}: {e}")
            raise
        except Exception as e:
            logger.error(f"Unexpected error getting file stream for {object_name}: {e}")
            raise
            
    def delete_file(self, object_name: str) -> None:
        """Delete a file from storage."""
        self._ensure_initialized()
        
        try:
            self.client.remove_object(self.bucket_name, object_name)
        except S3Error as e:
            logger.error(f"Error deleting file {object_name}: {e}")
            raise
        except Exception as e:
            logger.error(f"Unexpected error deleting file {object_name}: {e}")
            raise
    
    def _get_object_url(self, object_name: str) -> str:
        """Get the URL for an object."""
        self._ensure_initialized()
        
        try:
            return f"http{'s' if settings.S3_SECURE else ''}://{settings.S3_ENDPOINT}/{self.bucket_name}/{object_name}"
        except Exception as e:
            logger.error(f"Error generating URL for {object_name}: {e}")
            raise

# Create a singleton instance
storage = StorageClient()