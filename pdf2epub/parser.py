import fitz
import os
from typing import Dict, List, Optional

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

    def extract_content(self) -> List[Dict[str, any]]:
        """Extract text and structure from the PDF."""
        pages_content = []
        for page_num in range(len(self.doc)):
            page = self.doc.load_page(page_num)
            # Use 'xhtml' to get structured content
            xhtml = page.get_text("xhtml")
            pages_content.append({
                "page_num": page_num + 1,
                "content": xhtml
            })
        return pages_content

    def close(self):
        self.doc.close()
