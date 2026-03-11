from typing import Optional
from pdf2epub.parser import PDFParser
from pdf2epub.epub_gen import EPUBGenerator

class PDFToEPUBConverter:
    def __init__(self, input_pdf: str, output_epub: str, title: Optional[str] = None, author: Optional[str] = None):
        self.input_pdf = input_pdf
        self.output_epub = output_epub
        self.title = title
        self.author = author

    def convert(self, progress_callback=None):
        """Perform the conversion process using PDF -> Markdown -> EPUB pipeline."""
        parser = PDFParser(self.input_pdf)
        metadata = parser.get_metadata()

        book_title = self.title or metadata["title"]
        book_author = self.author or metadata["author"]

        if progress_callback:
            progress_callback(10, 100, "Extracting text and layout...")

        # 1. PDF -> Markdown
        markdown_content = parser.to_markdown()

        # Save for debugging if it gets stuck
        with open("debug_intermediate.md", "w") as f:
            f.write(markdown_content)

        if progress_callback:
            progress_callback(50, 100, "Generating EPUB with Pandoc...")

        # 2. Markdown -> EPUB
        epub_gen = EPUBGenerator(book_title, book_author)
        epub_gen.generate_from_markdown(markdown_content, self.output_epub)

        if progress_callback:
            progress_callback(100, 100, "Done!")

        parser.close()
