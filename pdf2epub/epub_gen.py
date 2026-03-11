import os
from ebooklib import epub
from bs4 import BeautifulSoup
from typing import List, Dict

class EPUBGenerator:
    def __init__(self, title: str, author: str):
        self.book = epub.EpubBook()
        self.book.set_identifier("id123456") # Simplified for now
        self.book.set_title(title)
        self.book.set_language("en")
        self.book.add_author(author)
        self.chapters = []
        self._add_default_style()

    def _add_default_style(self):
        """Add default CSS style to the EPUB."""
        style = """
        @namespace epub "http://www.idpf.org/2007/ops";
        body {
            font-family: serif;
            margin: 1em;
            line-height: 1.5;
        }
        h1 {
            text-align: center;
        }
        img {
            max-width: 100%;
            height: auto;
        }
        """
        nav_css = epub.EpubItem(uid="style_nav", file_name="style/nav.css", media_type="text/css", content=style)
        self.book.add_item(nav_css)
        self.default_style = nav_css

    def sanitize_html(self, html_content: str) -> str:
        """Sanitize XHTML from PyMuPDF for EPUB compatibility."""
        soup = BeautifulSoup(html_content, "html.parser")
        # For simplicity, remove absolute positioning and other complex styles
        # for tag in soup.find_all(True):
        #     tag.attrs = {k: v for k, v in tag.attrs.items() if k not in ['style']}
        return str(soup)

    def add_chapter(self, title: str, content: str, file_name: str):
        """Add a chapter to the EPUB."""
        sanitized_content = self.sanitize_html(content)
        chapter = epub.EpubHtml(title=title, file_name=file_name, lang="en")
        chapter.content = f"<html><body><h1>{title}</h1>{sanitized_content}</body></html>"
        chapter.add_item(self.default_style)
        self.book.add_item(chapter)
        self.chapters.append(chapter)

    def generate(self, output_path: str):
        """Finalize and save the EPUB."""
        # Add basic navigation and spine
        self.book.toc = tuple(self.chapters)
        self.book.add_item(epub.EpubNcx())
        self.book.add_item(epub.EpubNav())

        # Define spine
        self.book.spine = ["nav"] + self.chapters

        # Save to file
        epub.write_epub(output_path, self.book, {})
