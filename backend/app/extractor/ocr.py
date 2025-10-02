import pytesseract
import pdfplumber
import fitz  # PyMuPDF
from PIL import Image
import io
import os
try:
    from docx import Document
    HAS_DOCX = True
except ImportError:
    HAS_DOCX = False
    Document = None

from app.utils.file_utils import get_file_type

def extract_text_from_image(image_path: str) -> str:
    """
    Extract text from an image using pytesseract OCR
    """
    try:
        # TODO: Add image preprocessing (deskew, denoise, auto-rotate)
        text = pytesseract.image_to_string(Image.open(image_path))
        return text
    except Exception as e:
        print(f"Error extracting text from image: {e}")
        return ""

def extract_text_from_pdf(pdf_path: str) -> str:
    """
    Extract text from a PDF using pdfplumber
    """
    try:
        text = ""
        with pdfplumber.open(pdf_path) as pdf:
            for page in pdf.pages:
                text += page.extract_text() or ""
        return text
    except Exception as e:
        print(f"Error extracting text from PDF: {e}")
        return ""

def extract_text_from_docx(docx_path: str) -> str:
    """
    Extract text from a DOCX file
    """
    if not HAS_DOCX or Document is None:
        return "DOCX text extraction not available (python-docx not installed)"
        
    try:
        doc = Document(docx_path)
        text = ""
        for paragraph in doc.paragraphs:
            text += paragraph.text + "\n"
        return text
    except Exception as e:
        print(f"Error extracting text from DOCX: {e}")
        return ""

def extract_text(file_path: str) -> str:
    """
    Extract text from a file based on its type
    """
    file_type = get_file_type(file_path)
    
    if file_type == "image":
        return extract_text_from_image(file_path)
    elif file_type == "pdf":
        return extract_text_from_pdf(file_path)
    elif file_type == "docx":
        return extract_text_from_docx(file_path)
    elif file_type == "txt":
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                return f.read()
        except Exception as e:
            print(f"Error reading text file: {e}")
            return ""
    else:
        return ""