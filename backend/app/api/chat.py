from fastapi import APIRouter, HTTPException, Depends
from typing import Optional
from app.schemas.chat import AskRequest, AskSelectedRequest, ChatResponse
from app.services.generator import GeneratorService
from app.services.retriever import RetrieverService
from app.services.citations import CitationService
from app.utils.validation import validate_question, validate_selected_text
from app.db.connection import get_db
from sqlalchemy.orm import Session
import uuid
import logging
import traceback

router = APIRouter()

# Initialize services
generator_service = GeneratorService()
retriever_service = RetrieverService()
citation_service = CitationService()

# Logger
logger = logging.getLogger(__name__)

@router.post("/ask", response_model=ChatResponse)
async def ask_question(request: AskRequest, db: Session = Depends(get_db)):
    """Endpoint to ask a question about course content with semantic search."""
    try:
        # Validate question
        is_valid, error_msg = validate_question(request.question)
        if not is_valid:
            raise HTTPException(status_code=400, detail=error_msg)

        # Retrieve similar content
        filters = request.filters if request.filters else {}
        retrieved_chunks = retriever_service.retrieve_similar_content(
            query=request.question,
            top_k=request.top_k or 5,
            filters=filters
        )

        if not retrieved_chunks:
            return ChatResponse(
                success=False,
                message="No relevant content found in the course materials to answer this question.",
                data=None
            )

        # Build context from retrieved chunks
        context_parts = []
        for chunk in retrieved_chunks:
            context_parts.append(chunk.get('text_content', ''))
        context = "\n\n".join(context_parts)

        # Generate response
        answer = generator_service.generate_response(
            question=request.question,
            context=context,
            citations=retrieved_chunks
        )

        # Format citations
        formatted_citations = []
        for chunk in retrieved_chunks:
            formatted_citations.append({
                'doc_path': chunk.get('doc_path', ''),
                'heading': ' -> '.join(chunk.get('headings', [])) if chunk.get('headings') else chunk.get('title', ''),
                'chunk_id': str(chunk.get('chunk_id', '')),
                'confidence': chunk.get('score', 0.0)
            })

        # Calculate confidence as average of top 3 scores if available
        confidence_scores = [chunk.get('score', 0.0) for chunk in retrieved_chunks[:3]]
        confidence = sum(confidence_scores) / len(confidence_scores) if confidence_scores else 0.0

        # Generate or use provided session ID
        session_id = request.session_id or str(uuid.uuid4())

        response_data = {
            'answer': answer,
            'citations': formatted_citations,
            'confidence': confidence,
            'session_id': session_id
        }

        logger.info(f"Successfully processed question for session {session_id}")
        return ChatResponse(success=True, data=response_data)

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error processing question: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error while processing question")


@router.post("/ask_selected", response_model=ChatResponse)
async def ask_selected_text(request: AskSelectedRequest, db: Session = Depends(get_db)):
    """Endpoint to ask a question about selected text (no semantic search)."""
    try:
        # Validate question
        is_valid, error_msg = validate_question(request.question)
        if not is_valid:
            raise HTTPException(status_code=400, detail=error_msg)

        # Validate selected text
        is_valid, error_msg = validate_selected_text(request.selected_text)
        if not is_valid:
            raise HTTPException(status_code=400, detail=error_msg)

        # Generate response from selected text only
        answer = generator_service.generate_response_from_selected_text(
            question=request.question,
            selected_text=request.selected_text
        )

        # For selected text mode, we don't have traditional citations
        # but we can provide the source information if available
        formatted_citations = []
        if request.page_url or request.page_title:
            formatted_citations.append({
                'doc_path': request.page_url or 'unknown',
                'heading': request.page_title or 'Selected Text',
                'chunk_id': 'selected-text',
                'confidence': 1.0  # High confidence since it's direct from selection
            })

        # Generate session ID
        session_id = str(uuid.uuid4())

        response_data = {
            'answer': answer,
            'citations': formatted_citations,
            'confidence': 0.9 if "not available in the selected text" not in answer.lower() else 0.1,
            'session_id': session_id
        }

        logger.info(f"Successfully processed selected text question for session {session_id}")
        return ChatResponse(success=True, data=response_data)

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error processing selected text question: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error while processing selected text question")


# Debug endpoint for retrieval only
@router.post("/debug/retrieve")
async def debug_retrieve(request: AskRequest, db: Session = Depends(get_db)):
    """Debug endpoint to test retrieval without generation."""
    try:
        # Validate question
        is_valid, error_msg = validate_question(request.question)
        if not is_valid:
            raise HTTPException(status_code=400, detail=error_msg)

        # Retrieve similar content
        filters = request.filters if request.filters else {}

        # Step 1: embedding
        try:
            retrieved_chunks = retriever_service.retrieve_similar_content(
                query=request.question,
                top_k=request.top_k or 5,
                filters=filters
            )
        except Exception as e:
            logger.error(f"Error in retrieval step: {str(e)}\nTraceback: {traceback.format_exc()}")
            raise HTTPException(status_code=500, detail=f"Retrieval error: {str(e)}")

        # Format results for debugging
        debug_results = []
        for chunk in retrieved_chunks:
            debug_results.append({
                'score': chunk.get('score', 0.0),
                'doc_path': chunk.get('doc_path', ''),
                'title': chunk.get('title', ''),
                'text_preview': chunk.get('text_content', '')[:200] + '...' if len(chunk.get('text_content', '')) > 200 else chunk.get('text_content', ''),
                'headings': chunk.get('headings', [])
            })

        return {
            "success": True,
            "data": {
                "retrieved_chunks": debug_results,
                "count": len(debug_results)
            }
        }

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error in debug retrieve: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error in debug retrieve")




# New endpoint that replicates ask_selected structure but only accepts question (uses semantic search)
@router.post("/ask_simple", response_model=ChatResponse)
async def ask_simple(request: AskRequest, db: Session = Depends(get_db)):
    """Endpoint to ask a question with semantic search - simplified version."""
    try:
        # Validate question
        is_valid, error_msg = validate_question(request.question)
        if not is_valid:
            raise HTTPException(status_code=400, detail=error_msg)

        # Retrieve similar content (same as original ask)
        filters = request.filters if request.filters else {}
        retrieved_chunks = retriever_service.retrieve_similar_content(
            query=request.question,
            top_k=request.top_k or 5,
            filters=filters
        )

        if not retrieved_chunks:
            return ChatResponse(
                success=False,
                message="No relevant content found in the course materials to answer this question.",
                data=None
            )

        # Build context from retrieved chunks
        context_parts = []
        for chunk in retrieved_chunks:
            context_parts.append(chunk.get('text_content', ''))
        context = "\n\n".join(context_parts)

        # Generate response (same as original ask)
        answer = generator_service.generate_response(
            question=request.question,
            context=context,
            citations=retrieved_chunks
        )

        # Format citations
        formatted_citations = []
        for chunk in retrieved_chunks:
            formatted_citations.append({
                'doc_path': chunk.get('doc_path', ''),
                'heading': ' -> '.join(chunk.get('headings', [])) if chunk.get('headings') else chunk.get('title', ''),
                'chunk_id': str(chunk.get('chunk_id', '')),
                'confidence': chunk.get('score', 0.0)
            })

        # Calculate confidence as average of top 3 scores if available
        confidence_scores = [chunk.get('score', 0.0) for chunk in retrieved_chunks[:3]]
        confidence = sum(confidence_scores) / len(confidence_scores) if confidence_scores else 0.0

        # Generate or use provided session ID
        session_id = request.session_id or str(uuid.uuid4())

        response_data = {
            'answer': answer,
            'citations': formatted_citations,
            'confidence': confidence,
            'session_id': session_id
        }

        logger.info(f"Successfully processed simple question for session {session_id}")
        return ChatResponse(success=True, data=response_data)

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error processing simple question: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error while processing question")


# Debug endpoint for generation only
@router.post("/debug/generate")
async def debug_generate(request: AskRequest):
    """Debug endpoint to test generation only without retrieval."""
    try:
        context = request.question  # Use the question as context for simple test
        if hasattr(request, 'filters') and request.filters and 'context' in request.filters:
            context = request.filters['context']  # Allow context to be passed in filters

        result = generator_service.test_generation(
            question=request.question,
            context=context
        )

        return {
            "success": True,
            "data": result
        }
    except Exception as e:
        logger.exception(f"Error in debug generation: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error in debug generation")