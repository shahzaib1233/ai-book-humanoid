#!/usr/bin/env python3
"""
Test database connection and table creation.
"""

import os
import sys
from dotenv import load_dotenv
from sqlalchemy import create_engine, inspect

# Fix Windows Unicode console issues
try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

# Load environment variables
load_dotenv()

# Add the app directory to the path so we can import our modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '.'))

def main():
    print("Testing Database Connection and Table Creation")
    print("=" * 50)

    # Check environment variables
    required_vars = ['COHERE_API_KEY', 'QDRANT_URL', 'NEON_DATABASE_URL']
    missing_vars = [var for var in required_vars if not os.getenv(var)]

    if missing_vars:
        print(f"[ERROR] Missing required environment variables: {', '.join(missing_vars)}")
        return False

    print("[SUCCESS] All required environment variables are set")

    # Get database URL from config
    db_url = os.getenv('NEON_DATABASE_URL')
    print(f"[INFO] Database URL: {db_url}")

    try:
        # Create engine directly
        engine = create_engine(db_url, echo=True)  # Enable echo to see SQL statements

        # Test connection
        with engine.connect() as conn:
            print("[SUCCESS] Database connection successful")

            # Check existing tables
            inspector = inspect(engine)
            existing_tables = inspector.get_table_names()
            print(f"[INFO] Existing tables: {existing_tables}")

        # Import and create tables
        from app.db.models import Base

        print("[INFO] Creating tables if they don't exist...")
        Base.metadata.create_all(engine)
        print("[SUCCESS] Tables creation attempted")

        # Check tables again
        inspector = inspect(engine)
        new_tables = inspector.get_table_names()
        print(f"[INFO] Tables after creation: {new_tables}")

        # Check specifically for our tables
        expected_tables = {'course_content_chunks', 'chat_sessions', 'ingestion_logs'}
        created_tables = set(new_tables)
        missing_tables = expected_tables - created_tables

        if missing_tables:
            print(f"[ERROR] Still missing expected tables: {missing_tables}")
            return False
        else:
            print(f"[SUCCESS] All expected tables created: {expected_tables}")
            return True

    except Exception as e:
        print(f"[ERROR] Database operation failed: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = main()
    if success:
        print("\n[SUCCESS] Database connection and table creation test passed!")
    else:
        print("\n[ERROR] Database test failed!")
        sys.exit(1)