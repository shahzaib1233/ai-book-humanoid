@echo off
echo Setting up RAG Chatbot and ingesting textbook content...
echo.

REM Change to backend directory
cd backend

echo Installing Python dependencies...
pip install -r requirements.txt

echo.
echo Running setup and ingestion...
python setup_and_ingest.py

echo.
echo Setup process completed!
echo Check the output above for status.
echo.

pause