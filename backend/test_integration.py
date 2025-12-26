import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.services.generator import GeneratorService
from app.services.retriever import RetrieverService
from dotenv import load_dotenv

load_dotenv()

# Test the generator service directly
generator = GeneratorService()
retriever = RetrieverService()

print("Testing generator directly...")
try:
    result = generator.generate_response("What is 2+2?", "Simple math: 2+2=4")
    print(f"Success: {result}")
except Exception as e:
    print(f"Generator error: {e}")
    import traceback
    traceback.print_exc()

print("\nTesting retriever...")
try:
    results = retriever.retrieve_similar_content("humanoid robotics", top_k=2)
    print(f"Retrieved {len(results)} chunks")
    if results:
        print(f"First chunk preview: {results[0].get('text_content', '')[:100]}...")
except Exception as e:
    print(f"Retriever error: {e}")
    import traceback
    traceback.print_exc()