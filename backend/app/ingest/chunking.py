import re
from typing import List, Dict, Any, Tuple
from app.config import Config

class ChunkingService:
    """Service class to handle text chunking with heading preservation."""

    def __init__(self):
        self.max_chunk_length = Config.MAX_CONTENT_LENGTH
        self.overlap_size = 50  # Number of characters to overlap between chunks

    def chunk_text_with_headings(self, text: str, doc_path: str, title: str, module: str) -> List[Dict[str, Any]]:
        """Chunk text while preserving heading hierarchy."""
        # Split text by headings to preserve context
        heading_pattern = r'^(#{1,6})\s+(.+)$'
        lines = text.split('\n')

        chunks = []
        current_chunk = ""
        current_headings = []
        chunk_index = 0

        i = 0
        while i < len(lines):
            line = lines[i]

            # Check if this line is a heading
            heading_match = re.match(heading_pattern, line.strip())
            if heading_match:
                # Save current chunk if it's not empty
                if current_chunk.strip():
                    chunk_data = self._create_chunk(
                        content=current_chunk,
                        doc_path=doc_path,
                        title=title,
                        module=module,
                        headings=current_headings.copy(),
                        chunk_index=chunk_index
                    )
                    chunks.append(chunk_data)
                    chunk_index += 1
                    current_chunk = ""

                # Add the heading to our hierarchy
                level = len(heading_match.group(1))  # Number of # characters
                heading_text = heading_match.group(2)

                # Update headings list to reflect hierarchy
                current_headings = current_headings[:level-1]  # Remove deeper headings
                current_headings.append(heading_text)

            else:
                # Add line to current chunk
                line_to_add = line + "\n"

                # Check if adding this line would exceed the chunk size
                if len(current_chunk) + len(line_to_add) > self.max_chunk_length:
                    if current_chunk.strip():
                        # Create a chunk with the current content
                        chunk_data = self._create_chunk(
                            content=current_chunk,
                            doc_path=doc_path,
                            title=title,
                            module=module,
                            headings=current_headings.copy(),
                            chunk_index=chunk_index
                        )
                        chunks.append(chunk_data)
                        chunk_index += 1

                        # Start a new chunk with some overlap if possible
                        current_chunk = self._get_overlap_content(current_chunk) + line_to_add
                    else:
                        # If the line itself is too long, we'll add it anyway but warn
                        current_chunk += line_to_add
                else:
                    current_chunk += line_to_add

            i += 1

        # Add the last chunk if it has content
        if current_chunk.strip():
            chunk_data = self._create_chunk(
                content=current_chunk,
                doc_path=doc_path,
                title=title,
                module=module,
                headings=current_headings.copy(),
                chunk_index=chunk_index
            )
            chunks.append(chunk_data)

        return chunks

    def _create_chunk(self, content: str, doc_path: str, title: str, module: str, headings: List[str], chunk_index: int) -> Dict[str, Any]:
        """Create a chunk dictionary with metadata."""
        import hashlib
        import uuid

        # Create hash of the content
        content_hash = hashlib.sha256(content.encode()).hexdigest()

        return {
            'chunk_id': str(uuid.uuid4()),
            'doc_id': doc_path,  # Using doc_path as doc_id for simplicity
            'doc_path': doc_path,
            'title': title,
            'module': module,
            'headings': headings,
            'chunk_index': chunk_index,
            'text_content': content.strip(),
            'text_hash': content_hash,
            'qdrant_point_id': str(uuid.uuid4())
        }

    def _get_overlap_content(self, chunk: str) -> str:
        """Get the last few sentences/words from a chunk for overlap."""
        # Get the last 50 characters as overlap
        if len(chunk) <= self.overlap_size:
            return chunk
        return chunk[-self.overlap_size:]