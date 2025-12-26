import pytest
from app.services.citations import CitationService, Citation

class TestCitationService:
    """Unit tests for CitationService."""

    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.citation_service = CitationService()

    def test_format_citations(self):
        """Test formatting of retrieved chunks into citation objects."""
        retrieved_chunks = [
            {
                'doc_path': 'docs/ros2/introduction.md',
                'headings': ['ROS2', 'Introduction'],
                'chunk_id': 'chunk-123',
                'score': 0.85
            },
            {
                'doc_path': 'docs/ros2/installation.md',
                'headings': ['ROS2', 'Installation'],
                'chunk_id': 'chunk-456',
                'score': 0.72
            }
        ]

        citations = self.citation_service.format_citations(retrieved_chunks)

        assert len(citations) == 2
        assert citations[0].doc_path == 'docs/ros2/introduction.md'
        assert citations[0].heading == 'ROS2 -> Introduction'
        assert citations[0].confidence == 0.85

    def test_validate_citations_valid(self):
        """Test validation of valid citations."""
        citations = [
            Citation(doc_path='docs/test.md', heading='Test Heading', chunk_id='1', confidence=0.8),
            Citation(doc_path='docs/test2.md', heading='Test Heading 2', chunk_id='2', confidence=0.9)
        ]

        is_valid = self.citation_service.validate_citations(citations)
        assert is_valid is True

    def test_validate_citations_invalid_empty_doc_path(self):
        """Test validation of citations with empty doc_path."""
        citations = [
            Citation(doc_path='', heading='Test Heading', chunk_id='1', confidence=0.8)
        ]

        is_valid = self.citation_service.validate_citations(citations)
        assert is_valid is False

    def test_validate_citations_invalid_confidence_out_of_range(self):
        """Test validation of citations with confidence out of range."""
        citations = [
            Citation(doc_path='docs/test.md', heading='Test Heading', chunk_id='1', confidence=1.5)
        ]

        is_valid = self.citation_service.validate_citations(citations)
        assert is_valid is False

    def test_generate_citation_text(self):
        """Test generation of human-readable citation text."""
        citations = [
            Citation(doc_path='docs/test1.md', heading='Heading 1', chunk_id='1', confidence=0.85),
            Citation(doc_path='docs/test2.md', heading='Heading 2', chunk_id='2', confidence=0.72)
        ]

        citation_text = self.citation_service.generate_citation_text(citations)

        assert '[1] Source: docs/test1.md | Section: Heading 1 | Confidence: 0.85' in citation_text
        assert '[2] Source: docs/test2.md | Section: Heading 2 | Confidence: 0.72' in citation_text