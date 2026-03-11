import unittest
from unittest.mock import MagicMock, patch
from pdf2epub.converter import PDFToEPUBConverter

class TestPDFToEPUBConverter(unittest.TestCase):
    @patch('pdf2epub.converter.PDFParser')
    @patch('pdf2epub.converter.EPUBGenerator')
    def test_convert_basic(self, MockEPUBGen, MockParser):
        # Setup mocks
        mock_parser = MockParser.return_value
        mock_parser.get_metadata.return_value = {"title": "Test Title", "author": "Test Author"}
        mock_parser.extract_content.return_value = [
            {"page_num": 1, "content": "<h1>Page 1</h1><p>Content 1</p>"},
            {"page_num": 2, "content": "<h1>Page 2</h1><p>Content 2</p>"}
        ]
        
        mock_epub_gen = MockEPUBGen.return_value

        # Run converter
        converter = PDFToEPUBConverter("test.pdf", "test.epub")
        converter.convert()

        # Assertions
        MockParser.assert_called_once_with("test.pdf")
        MockEPUBGen.assert_called_once_with("Test Title", "Test Author")
        self.assertEqual(mock_epub_gen.add_chapter.call_count, 2)
        mock_epub_gen.generate.assert_called_once_with("test.epub")
        mock_parser.close.assert_called_once()

if __name__ == '__main__':
    unittest.main()
