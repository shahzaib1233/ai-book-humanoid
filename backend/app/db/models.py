from sqlalchemy import Column, Integer, String, Text, DateTime, JSON, UUID, Boolean
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.sql import func
import uuid

Base = declarative_base()

class CourseContentChunk(Base):
    """Represents a segment of course material with associated metadata for retrieval and citation purposes."""

    __tablename__ = "course_content_chunks"

    chunk_id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    doc_id = Column(String, nullable=False)  # Document identifier from source content
    doc_path = Column(String, nullable=False)  # File path of the source document
    title = Column(String, nullable=False)  # Title of the source document
    module = Column(String, nullable=False)  # Course module identifier (ROS2, Gazebo+Unity, Isaac, VLA)
    headings = Column(JSON)  # Hierarchy of headings that contain this chunk
    chunk_index = Column(Integer, nullable=False)  # Sequential index of chunk within document
    text_content = Column(Text, nullable=False)  # The actual text content of the chunk
    text_hash = Column(String, nullable=False)  # Hash of the text content for change detection
    qdrant_point_id = Column(UUID(as_uuid=True), nullable=False)  # Reference to the corresponding vector in Qdrant
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

class ChatSession(Base):
    """Represents a conversation between a user and the chatbot, containing the conversation history and user identification."""

    __tablename__ = "chat_sessions"

    session_id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(String, nullable=True)  # Identifier for authenticated user
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    expires_at = Column(DateTime(timezone=True))  # Expiration timestamp (30 days from last activity)
    conversation_history = Column(JSON)  # Array of conversation turns

class IngestionLog(Base):
    """Tracks content ingestion operations for monitoring and debugging purposes."""

    __tablename__ = "ingestion_logs"

    log_id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    operation_type = Column(String, nullable=False)  # Type of operation (ingest, update, delete)
    doc_path = Column(String, nullable=False)  # Path of the document being processed
    status = Column(String, nullable=False)  # Status of the operation (success, failed, partial)
    error_message = Column(Text, nullable=True)  # Error details if operation failed
    processed_chunks = Column(Integer, nullable=False, default=0)  # Number of chunks processed
    start_time = Column(DateTime(timezone=True), server_default=func.now())  # When the operation started
    end_time = Column(DateTime(timezone=True), nullable=True)  # When the operation completed
    created_at = Column(DateTime(timezone=True), server_default=func.now())