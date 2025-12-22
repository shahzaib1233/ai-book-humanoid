import pytest
from app.ingest.chunking import ChunkingService

class TestChunkingService:
    """Unit tests for ChunkingService."""

    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.chunking_service = ChunkingService()

    def test_chunk_text_with_headings_simple(self):
        """Test chunking simple text with headings."""
        text = "# Introduction\n\nThis is an introduction to ROS2.\n\n## Installation\n\nHow to install ROS2."
        doc_path = "docs/ros2/intro.md"
        title = "ROS2 Introduction"
        module = "ROS2"

        chunks = self.chunking_service.chunk_text_with_headings(text, doc_path, title, module)

        assert len(chunks) >= 1
        # Should have at least one chunk with proper metadata
        chunk = chunks[0]
        assert chunk['doc_path'] == doc_path
        assert chunk['module'] == module
        assert 'introduction' in chunk['text_content'].lower() or 'install' in chunk['text_content'].lower()

    def test_chunk_text_preserves_headings(self):
        """Test that headings are preserved in chunks."""
        text = "# Main Topic\n\nSome content here.\n\n## Subtopic\n\nMore detailed content.\n\n### Detail\n\nEven more detail."
        doc_path = "docs/test.md"
        title = "Test Document"
        module = "General"

        chunks = self.chunking_service.chunk_text_with_headings(text, doc_path, title, module)

        # Find a chunk that includes the subtopic
        subtopic_chunk = None
        for chunk in chunks:
            if 'subtopic' in chunk['text_content'].lower():
                subtopic_chunk = chunk
                break

        assert subtopic_chunk is not None
        # The chunk should have the heading hierarchy
        assert 'Main Topic' in str(subtopic_chunk['headings'])
        assert 'Subtopic' in str(subtopic_chunk['headings'])

    def test_chunk_text_with_long_content(self):
        """Test chunking of long content that exceeds max length."""
        # Create content longer than max chunk length
        long_content = "This is a very long sentence. " * 500  # This should exceed the max length
        text = f"# Long Content\n\n{long_content}"
        doc_path = "docs/long.md"
        title = "Long Document"
        module = "General"

        chunks = self.chunking_service.chunk_text_with_headings(text, doc_path, title, module)

        assert len(chunks) >= 1
        # Verify that no chunk exceeds the max length (with some buffer for metadata)
        for chunk in chunks:
            assert len(chunk['text_content']) <= self.chunking_service.max_chunk_length + 100

    def test_chunk_empty_text(self):
        """Test chunking of empty text."""
        text = ""
        doc_path = "docs/empty.md"
        title = "Empty Document"
        module = "General"

        chunks = self.chunking_service.chunk_text_with_headings(text, doc_path, title, module)

        # Should return at least one chunk or handle gracefully
        assert isinstance(chunks, list)

    def test_chunk_text_with_special_characters(self):
        """Test chunking text with special characters."""
        text = "# Special Content\n\nThis has special chars: émojis, punctuation! And \"quotes\".\n\n## Code Example\n\n```\npython code here\n```"
        doc_path = "docs/special.md"
        title = "Special Document"
        module = "General"

        chunks = self.chunking_service.chunk_text_with_headings(text, doc_path, title, module)

        assert len(chunks) >= 1
        # Should preserve special characters
        combined_content = " ".join([chunk['text_content'] for chunk in chunks])
        assert 'émojis' in combined_content or 'punctuation!' in combined_content