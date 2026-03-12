from typing import Optional
import tempfile
import shutil
import os
from pdf2epub.parser import PDFParser
from pdf2epub.epub_gen import EPUBGenerator

class PDFToEPUBConverter:
    def __init__(self, input_pdf: str, output_epub: str, 
                 title: Optional[str] = None, 
                 author: Optional[str] = None,
                 dpi: int = 150,
                 image_format: str = "png",
                 toc_depth: int = 2):
        self.input_pdf = input_pdf
        self.output_epub = output_epub
        self.title = title
        self.author = author
        self.dpi = dpi
        self.image_format = image_format
        self.toc_depth = toc_depth

    def convert(self, progress_callback=None):
        """Perform the conversion process using PDF -> Markdown -> EPUB pipeline."""
        parser = PDFParser(self.input_pdf)
        metadata = parser.get_metadata()

        book_title = self.title or metadata["title"]
        book_author = self.author or metadata["author"]

        with tempfile.TemporaryDirectory() as tmp_dir:
            image_dir = os.path.join(tmp_dir, "images")
            os.makedirs(image_dir, exist_ok=True)

            if progress_callback:
                progress_callback(10, 100, "Extracting text and layout (with images)...")

            # 1. PDF -> Markdown (with images)
            markdown_content = parser.to_markdown(
                image_path=image_dir, 
                dpi=self.dpi, 
                image_format=self.image_format
            )

            if progress_callback:
                progress_callback(50, 100, "Generating EPUB with Pandoc...")

            # 2. Markdown -> EPUB
            epub_gen = EPUBGenerator(book_title, book_author)
            epub_gen.generate_from_markdown(
                markdown_content, 
                self.output_epub, 
                resource_path=image_dir,
                toc_depth=self.toc_depth
            )

        if progress_callback:
            progress_callback(100, 100, "Done!")

        parser.close()
