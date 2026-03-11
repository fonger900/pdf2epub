import fitz
import pymupdf4llm
import os
from typing import Dict, Optional

class PDFParser:
    def __init__(self, pdf_path: str):
        self.pdf_path = pdf_path
        self.doc = fitz.open(pdf_path)

    def get_metadata(self) -> Dict[str, str]:
        """Extract metadata from the PDF."""
        metadata = self.doc.metadata
        return {
            "title": metadata.get("title", os.path.basename(self.pdf_path)),
            "author": metadata.get("author", "Unknown Author"),
        }

    def to_markdown(self) -> str:
        """Extract entire PDF content as Markdown using pymupdf4llm."""
        # This handles multi-column layouts and artifacts automatically
        return pymupdf4llm.to_markdown(self.pdf_path)

    def close(self):
        self.doc.close()
