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
        """Perform the conversion process."""
        parser = PDFParser(self.input_pdf)
        metadata = parser.get_metadata()

        book_title = self.title or metadata["title"]
        book_author = self.author or metadata["author"]

        epub_gen = EPUBGenerator(book_title, book_author)

        pages = parser.extract_content()
        
        for i, page in enumerate(pages):
            epub_gen.add_chapter(
                title=f"Page {page['page_num']}",
                content=page['content'],
                file_name=f"page_{page['page_num']}.xhtml"
            )
            if progress_callback:
                progress_callback(i + 1, len(pages))

        epub_gen.generate(self.output_epub)
        parser.close()
