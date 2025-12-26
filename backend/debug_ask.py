import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.services.generator import GeneratorService
from app.services.retriever import RetrieverService
from app.utils.validation import validate_question
from dotenv import load_dotenv
from sqlalchemy.orm import Session
from app.db.connection import get_db

load_dotenv()

# Test the components used in the ask endpoint
generator = GeneratorService()
retriever = RetrieverService()

print("Testing individual components of the ask endpoint...")

# Test 1: Validation
question = "What is humanoid robotics?"
is_valid, error_msg = validate_question(question)
print(f"Validation: is_valid={is_valid}, error_msg={error_msg}")

if is_valid:
    # Test 2: Retrieval
    print("\nTesting retrieval...")
    try:
        retrieved_chunks = retriever.retrieve_similar_content(
            query=question,
            top_k=5,
            filters={}
        )
        print(f"Retrieved {len(retrieved_chunks)} chunks")

        if retrieved_chunks:
            # Test 3: Context building
            context_parts = []
            for chunk in retrieved_chunks:
                context_parts.append(chunk.get('text_content', ''))
            context = "\n\n".join(context_parts)
            print(f"Context length: {len(context)} characters")

            # Test 4: Generation
            print("\nTesting generation...")
            answer = generator.generate_response(
                question=question,
                context=context,
                citations=retrieved_chunks
            )
            print(f"Generation successful: {answer[:100]}...")
        else:
            print("No chunks retrieved - this might be the issue")

    except Exception as e:
        print(f"Error in retrieval/generation: {e}")
        import traceback
        traceback.print_exc()
else:
    print(f"Validation failed: {error_msg}")