from typing import List, Dict, Any
from pydantic import BaseModel
import uuid

class Citation(BaseModel):
    """Model for citation information."""
    doc_path: str
    heading: str
    chunk_id: str
    confidence: float

class CitationService:
    """Service class to manage citation formatting and generation."""

    def format_citations(self, retrieved_chunks: List[Dict[str, Any]]) -> List[Citation]:
        """Format retrieved chunks into proper citation objects."""
        citations = []

        for chunk in retrieved_chunks:
            # Extract citation information from chunk
            doc_path = chunk.get('doc_path', '')
            heading_path = ' -> '.join(chunk.get('headings', [])) if chunk.get('headings') else chunk.get('title', '')
            chunk_id = str(chunk.get('chunk_id', ''))
            confidence = chunk.get('score', 0.0)  # Assuming score is provided with retrieved chunks

            citation = Citation(
                doc_path=doc_path,
                heading=heading_path,
                chunk_id=chunk_id,
                confidence=confidence
            )

            citations.append(citation)

        return citations

    def validate_citations(self, citations: List[Citation]) -> bool:
        """Validate that citations meet academic standards."""
        for citation in citations:
            if not citation.doc_path or not citation.heading:
                return False
            if not 0.0 <= citation.confidence <= 1.0:
                return False

        return True

    def generate_citation_text(self, citations: List[Citation]) -> str:
        """Generate human-readable citation text from citation objects."""
        if not citations:
            return ""

        citation_texts = []
        for i, citation in enumerate(citations, 1):
            citation_text = f"[{i}] Source: {citation.doc_path} | Section: {citation.heading} | Confidence: {citation.confidence:.2f}"
            citation_texts.append(citation_text)

        return "\n".join(citation_texts)