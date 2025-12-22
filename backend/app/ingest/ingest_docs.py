import os
import glob
from typing import Dict, Any, List
from sqlalchemy.orm import Session
from app.db.models import CourseContentChunk, IngestionLog
from app.services.embeddings import EmbeddingService
from app.db.qdrant_client import QdrantService
from app.ingest.chunking import ChunkingService
from app.utils.validation import validate_document_path
from app.db.connection import init_db
import logging
import hashlib
import yaml
from datetime import datetime

class IngestionService:
    """Service class to manage the document ingestion pipeline."""

    def __init__(self):
        # Initialize database tables if they don't exist
        init_db()

        self.embedding_service = EmbeddingService()
        self.qdrant_service = QdrantService()
        self.chunking_service = ChunkingService()
        self.logger = logging.getLogger(__name__)

    def ingest_documents(self, source_path: str, force_reprocess: bool = False, db: Session = None) -> Dict[str, Any]:
        """Main ingestion method to parse, chunk, embed, and index documents."""
        if db is None:
            from app.db.connection import get_db
            db = next(get_db())

        # Start ingestion log
        log_entry = IngestionLog(
            operation_type="ingest",
            doc_path=source_path,
            status="processing",
            start_time=datetime.utcnow()
        )
        db.add(log_entry)
        db.commit()

        processed_count = 0
        error_count = 0
        errors = []

        try:
            # Find all markdown files in the source path
            pattern = os.path.join(source_path, "**/*.md")
            markdown_files = glob.glob(pattern, recursive=True)

            for file_path in markdown_files:
                try:
                    self.logger.info(f"Processing file: {file_path}")

                    # Extract module from path (assuming structure like docs/ros2/, docs/gazebo/, etc.)
                    module = self._extract_module_from_path(file_path)

                    # Read and parse the document
                    content, metadata = self._read_document(file_path)

                    # Check if document has changed (skip if not force_reprocess)
                    if not force_reprocess and self._has_document_changed(file_path, content, db):
                        self.logger.info(f"Document unchanged, skipping: {file_path}")
                        continue

                    # Chunk the content while preserving headings
                    chunks = self.chunking_service.chunk_text_with_headings(
                        text=content,
                        doc_path=file_path,
                        title=metadata.get('title', os.path.basename(file_path)),
                        module=module
                    )

                    # Process each chunk
                    for chunk_data in chunks:
                        self._process_chunk(chunk_data, db)

                    processed_count += 1
                    self.logger.info(f"Successfully processed: {file_path}")

                except Exception as e:
                    error_count += 1
                    error_msg = f"Error processing {file_path}: {str(e)}"
                    errors.append(error_msg)
                    self.logger.error(error_msg)

            # Update log entry
            log_entry.processed_chunks = processed_count
            log_entry.status = "success" if error_count == 0 else "partial"
            log_entry.error_message = "; ".join(errors) if errors else None
            log_entry.end_time = datetime.utcnow()
            db.commit()

            message = f"Successfully processed {processed_count} documents"
            if error_count > 0:
                message += f" with {error_count} errors"

            return {
                'processed_count': processed_count,
                'error_count': error_count,
                'message': message
            }

        except Exception as e:
            # Update log entry with failure status
            log_entry.status = "failed"
            log_entry.error_message = str(e)
            log_entry.end_time = datetime.utcnow()
            db.commit()

            self.logger.error(f"Ingestion failed: {str(e)}")
            raise

    def _extract_module_from_path(self, file_path: str) -> str:
        """Extract module name from file path."""
        path_parts = file_path.split(os.sep)
        for part in path_parts:
            if 'ros' in part.lower():
                return 'ROS2'
            elif 'gazebo' in part.lower() or 'unity' in part.lower():
                return 'Gazebo+Unity'
            elif 'isaac' in part.lower():
                return 'Isaac'
            elif 'vla' in part.lower():
                return 'VLA'
        return 'General'  # Default module if none identified

    def _read_document(self, file_path: str) -> tuple[str, dict]:
        """Read and parse a markdown document, extracting content and metadata."""
        with open(file_path, 'r', encoding='utf-8') as file:
            content = file.read()

        # Try to extract YAML frontmatter if it exists
        metadata = {}
        if content.startswith('---'):
            try:
                end_frontmatter = content.find('---', 3)
                if end_frontmatter != -1:
                    frontmatter = content[3:end_frontmatter].strip()
                    metadata = yaml.safe_load(frontmatter)
                    content = content[end_frontmatter + 3:].strip()
            except yaml.YAMLError:
                # If YAML parsing fails, continue with empty metadata
                pass

        return content, metadata

    def _has_document_changed(self, file_path: str, content: str, db: Session) -> bool:
        """Check if document has changed since last ingestion."""
        # Create hash of current content
        current_hash = hashlib.md5(content.encode()).hexdigest()

        # Check if we have ingested this document before with the same hash
        existing_chunk = db.query(CourseContentChunk).filter(
            CourseContentChunk.doc_path == file_path
        ).first()

        if existing_chunk:
            # If we have an existing chunk from this document, check if content hash matches
            return existing_chunk.text_hash != current_hash

        # If no existing chunk, this is a new document
        return True

    def _process_chunk(self, chunk_data: Dict[str, Any], db: Session):
        """Process a single chunk: store in DB and upsert to Qdrant."""
        # Create embedding for the chunk content
        embedding = self.embedding_service.create_embedding(chunk_data['text_content'])

        # Create and store CourseContentChunk in database
        chunk = CourseContentChunk(
            chunk_id=chunk_data['chunk_id'],
            doc_id=chunk_data['doc_id'],
            doc_path=chunk_data['doc_path'],
            title=chunk_data['title'],
            module=chunk_data['module'],
            headings=chunk_data['headings'],
            chunk_index=chunk_data['chunk_index'],
            text_content=chunk_data['text_content'],
            text_hash=chunk_data['text_hash'],
            qdrant_point_id=chunk_data['qdrant_point_id']
        )

        db.add(chunk)
        db.commit()

        # Upsert embedding to Qdrant with payload
        payload = {
            'chunk_id': chunk_data['chunk_id'],
            'doc_path': chunk_data['doc_path'],
            'title': chunk_data['title'],
            'module': chunk_data['module'],
            'headings': chunk_data['headings'],
            'text_content': chunk_data['text_content'],
            'chunk_index': chunk_data['chunk_index']
        }

        self.qdrant_service.upsert_embedding(
            point_id=chunk_data['qdrant_point_id'],
            vector=embedding,
            payload=payload
        )

    def _validate_source_path(self, source_path: str) -> bool:
        """Validate that the source path is acceptable for ingestion."""
        if not os.path.exists(source_path):
            return False

        if not os.path.isdir(source_path):
            return False

        return True