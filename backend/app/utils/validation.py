from typing import Optional
import re

def validate_document_path(doc_path: str) -> bool:
    """Validate that the document path is well-formed."""
    if not doc_path:
        return False

    # Check for valid path characters and structure
    pattern = r'^[a-zA-Z0-9/_\-\.]+\.md$'
    return bool(re.match(pattern, doc_path))

def validate_selected_text(selected_text: str) -> tuple[bool, Optional[str]]:
    """Validate selected text and return (is_valid, error_message)."""
    if not selected_text or not selected_text.strip():
        return False, "Selected text cannot be empty or whitespace only"

    if len(selected_text.strip()) < 5:
        return False, "Selected text must be at least 5 characters long"

    if len(selected_text) > 5000:  # Max length from schema
        return False, "Selected text exceeds maximum length of 5000 characters"

    return True, None

def validate_question(question: str) -> tuple[bool, Optional[str]]:
    """Validate question and return (is_valid, error_message)."""
    if not question or not question.strip():
        return False, "Question cannot be empty or whitespace only"

    if len(question.strip()) < 3:
        return False, "Question must be at least 3 characters long"

    if len(question) > 1000:  # Max length from schema
        return False, "Question exceeds maximum length of 1000 characters"

    return True, None

def validate_module(module: str) -> bool:
    """Validate that the module is one of the allowed values."""
    allowed_modules = {"ROS2", "Gazebo+Unity", "Isaac", "VLA"}
    return module in allowed_modules