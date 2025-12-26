import cohere
import logging
from app.config import Config
from typing import List, Dict, Any, Optional

class GeneratorService:
    """Service class to manage response generation using LLM."""

    def __init__(self):
        """Initialize Cohere client for generation."""
        if not Config.COHERE_API_KEY:
            raise ValueError("COHERE_API_KEY must be set in environment variables")

        # Use the newer ClientV2 format as per your example
        self.client = cohere.ClientV2(api_key=Config.COHERE_API_KEY)
        self.chat_model = getattr(Config, 'COHERE_CHAT_MODEL', None)
        self.temperature = getattr(Config, 'COHERE_TEMPERATURE', 0.3)
        self.max_tokens = getattr(Config, 'COHERE_MAX_TOKENS', 500)
        self._available_model = None
        self._sdk_version = "unknown"

        # Try to get the SDK version
        try:
            import importlib.metadata
            self._sdk_version = importlib.metadata.version("cohere")
            logging.info(f"Cohere SDK version: {self._sdk_version}")
        except Exception:
            # Fallback if importlib.metadata is not available or cohere version cannot be determined
            try:
                import pkg_resources
                self._sdk_version = pkg_resources.get_distribution("cohere").version
                logging.info(f"Cohere SDK version: {self._sdk_version}")
            except Exception as e:
                logging.info(f"Could not determine Cohere SDK version: {e}")
                self._sdk_version = "unknown"

    def _get_available_model(self):
        """Return the configured model (now using the verified working model)."""
        if self._available_model:
            return self._available_model

        # Use the configured model
        model = "command-r-08-2024"  # Default fallback
        if self.chat_model:  # If a specific model was configured, use it instead
            model = self.chat_model

        # Test if the model works
        try:
            test_response = self.client.chat(
                model=model,
                messages=[{"role": "user", "content": [{"type": "text", "text": "Test"}]}],
                temperature=0.0
            )
            self._available_model = model
            logging.info(f"Using Cohere model: {model}")
            return model
        except Exception as e:
            logging.error(f"Model {model} failed: {str(e)}")
            raise Exception(f"Configured model {model} is not available: {str(e)}")

    def _extract_response_text(self, response):
        """Extract text from response in a robust way."""
        # Try different possible attributes based on the new ClientV2 format
        if hasattr(response, 'message') and hasattr(response.message, 'content'):
            # For ClientV2 format: response.message.content is a list of content blocks
            content_blocks = response.message.content
            if isinstance(content_blocks, list):
                text_parts = []
                for block in content_blocks:
                    if hasattr(block, 'text'):
                        text_parts.append(block.text)
                    elif isinstance(block, dict) and 'text' in block:
                        text_parts.append(block['text'])
                    elif hasattr(block, 'type') and block.get('type') == 'text' and 'text' in block:
                        text_parts.append(block['text'])
                    else:
                        text_parts.append(str(block))
                return " ".join(text_parts)
            else:
                return str(response.message.content)
        elif hasattr(response, 'text'):
            return response.text
        elif hasattr(response, 'message'):
            return response.message
        elif hasattr(response, 'content'):
            if isinstance(response.content, list):
                # If content is a list of message parts, extract text
                text_parts = []
                for part in response.content:
                    if hasattr(part, 'text'):
                        text_parts.append(part.text)
                    elif isinstance(part, dict) and 'text' in part:
                        text_parts.append(part['text'])
                    else:
                        text_parts.append(str(part))
                return " ".join(text_parts)
            else:
                return str(response.content)
        else:
            # Raise an exception with type and available attributes for debugging
            response_type = type(response)
            response_attrs = [attr for attr in dir(response) if not attr.startswith('_')]
            error_msg = f"Response object of type {response_type} has no recognizable text attribute. Available attributes: {response_attrs}"
            logging.error(error_msg)
            raise Exception(error_msg)

    def generate_response(self, question: str, context: str, citations: List[Dict[str, Any]] = None) -> str:
        """Generate a response based on the question and provided context."""
        if not context.strip():
            return "I don't have enough information in the course materials to answer this question. Please ask about topics covered in the Physical AI & Humanoid Robotics textbook."

        # Build the message for the chat API using the new format
        system_message = {
            "role": "system",
            "content": [
                {
                    "type": "text",
                    "text": """
                    You are an AI assistant for the Physical AI & Humanoid Robotics textbook.
                    Answer the user's question based ONLY on the provided context from the textbook.

                    Instructions:
                    - Answer the question based only on the provided context
                    - If the answer is not in the context, clearly state that
                    - Provide specific citations where possible
                    - Be concise but thorough
                    - Maintain academic tone
                    """
                }
            ]
        }

        user_message = {
            "role": "user",
            "content": [
                {
                    "type": "text",
                    "text": f"Context: {context}\n\nQuestion: {question}"
                }
            ]
        }

        model = self._get_available_model()
        response = self.client.chat(
            model=model,
            messages=[system_message, user_message],
            temperature=self.temperature
        )

        generated_text = self._extract_response_text(response).strip()

        # Add citation information if available
        if citations:
            citation_text = "\n\nSources cited from the textbook:"
            for i, citation in enumerate(citations, 1):
                heading = citation.get('heading', citation.get('title', 'Unknown'))
                # Clean up the file path to show just the filename
                doc_path = citation.get('doc_path', 'Unknown')
                # Extract just the filename from the full path
                import os
                clean_path = os.path.basename(doc_path) if doc_path != 'Unknown' else 'Unknown'
                citation_text += f"\n[{i}] {clean_path} | {heading} | Confidence: {citation.get('confidence', 0.0):.2f}"
            generated_text += citation_text

        return generated_text

    def generate_response_from_selected_text(self, question: str, selected_text: str) -> str:
        """Generate a response based only on the selected text, with no external knowledge."""
        if not selected_text.strip():
            return "Please provide some selected text to answer your question about."

        # Build the message for the chat API using the new format
        system_message = {
            "role": "system",
            "content": [
                {
                    "type": "text",
                    "text": """
                    You are an AI assistant for the Physical AI & Humanoid Robotics textbook.
                    Answer the user's question based ONLY on the provided selected text.
                    Do not use any external knowledge or information beyond what's in the selected text.

                    Instructions:
                    - Answer the question based ONLY on the selected text
                    - If the answer is not in the selected text, clearly state "This information is not available in the selected text"
                    - Be concise but thorough
                    - Maintain academic tone
                    """
                }
            ]
        }

        user_message = {
            "role": "user",
            "content": [
                {
                    "type": "text",
                    "text": f"Selected Text: {selected_text}\n\nQuestion: {question}"
                }
            ]
        }

        model = self._get_available_model()
        response = self.client.chat(
            model=model,
            messages=[system_message, user_message],
            temperature=self.temperature
        )

        generated_text = self._extract_response_text(response).strip()

        # Add citation information if available (for consistency with generate_response)
        # Note: For selected text, we don't have traditional citations, so this is typically not used
        # But we keep the structure for consistency

        # If the response indicates the info is not in the selection, return that message
        if "not available in the selected text" in generated_text.lower():
            return "This information is not available in the selected text. Please select different text or ask a question that can be answered from the provided selection."

        return generated_text

    def test_generation(self, question: str, context: str = "") -> Dict[str, Any]:
        """Test generation only - for debugging purposes."""
        user_message = {
            "role": "user",
            "content": [
                {
                    "type": "text",
                    "text": f"Question: {question}\nContext: {context if context else 'No specific context provided'}"
                }
            ]
        }

        model = self._get_available_model()
        response = self.client.chat(
            model=model,
            messages=[user_message],
            temperature=self.temperature
        )

        # Return the raw response for debugging
        response_data = {
            "model_used": model,
            "sdk_version": self._sdk_version,
            "raw_response_attrs": [attr for attr in dir(response) if not attr.startswith('_')],
        }

        # Add the extracted text
        response_data["text"] = self._extract_response_text(response).strip()

        # Add any other attributes that might be useful
        for attr in ["message", "text", "content", "meta", "usage"]:
            if hasattr(response, attr):
                response_data[attr] = getattr(response, attr)

        return response_data