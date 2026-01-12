"""
PDF Extractor - Extract text from PDF, DOCX, and TXT files
"""

import os
from typing import Optional


class PDFExtractor:
    """Extract text from various file formats"""
    
    def __init__(self):
        """Initialize the extractor"""
        pass
    
    def extract_text(self, filepath: str) -> Optional[str]:
        """
        Extract text from file based on extension
        
        Args:
            filepath: Path to the file
            
        Returns:
            Extracted text or None if extraction fails
        """
        if not os.path.exists(filepath):
            raise FileNotFoundError(f"File not found: {filepath}")
        
        extension = filepath.rsplit('.', 1)[-1].lower()
        
        if extension == 'pdf':
            return self._extract_from_pdf(filepath)
        elif extension == 'docx':
            return self._extract_from_docx(filepath)
        elif extension == 'txt':
            return self._extract_from_txt(filepath)
        else:
            raise ValueError(f"Unsupported file format: {extension}")
    
    def _extract_from_pdf(self, filepath: str) -> str:
        """Extract text from PDF file"""
        try:
            import PyPDF2
            
            text = []
            with open(filepath, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                for page in pdf_reader.pages:
                    page_text = page.extract_text()
                    if page_text:
                        text.append(page_text)
            
            return '\n'.join(text)
        
        except ImportError:
            # Fallback to pdfplumber if PyPDF2 not available
            try:
                import pdfplumber
                
                text = []
                with pdfplumber.open(filepath) as pdf:
                    for page in pdf.pages:
                        page_text = page.extract_text()
                        if page_text:
                            text.append(page_text)
                
                return '\n'.join(text)
            
            except ImportError:
                raise ImportError(
                    "PDF extraction requires PyPDF2 or pdfplumber. "
                    "Install with: pip install PyPDF2 or pip install pdfplumber"
                )
    
    def _extract_from_docx(self, filepath: str) -> str:
        """Extract text from DOCX file"""
        try:
            import docx
            
            doc = docx.Document(filepath)
            text = []
            
            for paragraph in doc.paragraphs:
                if paragraph.text.strip():
                    text.append(paragraph.text)
            
            # Also extract from tables
            for table in doc.tables:
                for row in table.rows:
                    for cell in row.cells:
                        if cell.text.strip():
                            text.append(cell.text)
            
            return '\n'.join(text)
        
        except ImportError:
            raise ImportError(
                "DOCX extraction requires python-docx. "
                "Install with: pip install python-docx"
            )
    
    def _extract_from_txt(self, filepath: str) -> str:
        """Extract text from TXT file"""
        try:
            with open(filepath, 'r', encoding='utf-8') as file:
                return file.read()
        except UnicodeDecodeError:
            # Try with different encoding
            with open(filepath, 'r', encoding='latin-1') as file:
                return file.read()
