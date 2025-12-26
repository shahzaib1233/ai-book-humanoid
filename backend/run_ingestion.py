#!/usr/bin/env python3
"""
Script to run the content ingestion process for the RAG Chatbot.
This will parse your textbook markdown files and populate the Qdrant vector database.
"""

import os
import sys
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Add the app directory to the path so we can import our modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '.'))

from app.ingest.ingest_docs import IngestionService
from app.db.connection import get_db, init_db

def main():
    print("Starting content ingestion process...")

    # Check that required environment variables are set
    required_vars = ['COHERE_API_KEY', 'QDRANT_URL', 'NEON_DATABASE_URL']
    missing_vars = [var for var in required_vars if not os.getenv(var)]

    if missing_vars:
        print(f"Error: Missing required environment variables: {', '.join(missing_vars)}")
        print("Please set these variables in your .env file")
        return

    # Initialize database tables
    try:
        print("Initializing database tables...")
        init_db()
        print("Database tables initialized successfully")
    except Exception as e:
        print(f"Error initializing database: {e}")
        return

    # Initialize the ingestion service
    try:
        ingestion_service = IngestionService()
        print("Ingestion service initialized successfully")
    except Exception as e:
        print(f"Error initializing ingestion service: {e}")
        return

    # Get database session
    try:
        db = next(get_db())
        print("Database connection established")
    except Exception as e:
        print(f"Error connecting to database: {e}")
        return

    # Define the source path - adjust this to match your docs directory
    source_path = os.getenv('SOURCE_PATH', 'docs/')  # Default to docs/ directory

    if not os.path.exists(source_path):
        print(f"Error: Source path '{source_path}' does not exist")
        print(f"Looking for markdown files in the current directory...")

        # Look for common documentation directories
        possible_paths = ['docs', 'documentation', 'content', 'textbook']
        for path in possible_paths:
            if os.path.exists(path):
                source_path = path
                print(f"Found documentation directory: {source_path}")
                break
        else:
            print("No documentation directory found. Please create a 'docs' directory with your markdown files.")
            return

    print(f"Starting ingestion from: {source_path}")

    try:
        # Run the ingestion
        result = ingestion_service.ingest_documents(
            source_path=source_path,
            force_reprocess=True,  # Force reprocessing to ensure fresh data
            db=db
        )

        print(f"Ingestion completed successfully!")
        print(f"Processed {result['processed_count']} documents")
        if result['error_count'] > 0:
            print(f"Encountered {result['error_count']} errors")

        print(f"Message: {result['message']}")

    except Exception as e:
        print(f"Error during ingestion: {e}")
        import traceback
        traceback.print_exc()

    finally:
        db.close()
        print("Database connection closed")

if __name__ == "__main__":
    main()