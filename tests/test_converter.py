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
        mock_parser.to_markdown.return_value = "# Test Markdown"
        
        mock_epub_gen = MockEPUBGen.return_value

        # Run converter
        converter = PDFToEPUBConverter("test.pdf", "test.epub")
        converter.convert()

        # Assertions
        MockParser.assert_called_once_with("test.pdf")
        mock_parser.to_markdown.assert_called_once()
        MockEPUBGen.assert_called_once_with("Test Title", "Test Author")
        mock_epub_gen.generate_from_markdown.assert_called_once_with("# Test Markdown", "test.epub")
        mock_parser.close.assert_called_once()

if __name__ == '__main__':
    unittest.main()
