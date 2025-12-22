# Frontend Integration for RAG Chatbot

This document explains how the RAG Chatbot backend has been integrated with the Docusaurus frontend.

## Features

### Floating Chat Widget
- A chat icon appears on the bottom-right corner of every page
- Click the icon to open the chat interface
- The chat supports both normal Q&A and selected text Q&A modes

### Text Selection Integration
- Users can select text on any page
- The floating chat icon will detect the selection
- When the chat is opened, it will be pre-configured to ask about the selected text
- This enables the "selected text only" mode of the backend

## How It Works

### Components
1. **FloatingChatButton.jsx** - The floating button that appears on all pages
2. **Chatbot.jsx** - The main chat interface component
3. **API Configuration** - Handles communication with the backend

### API Endpoints Used
- `POST /api/chat/ask` - For normal Q&A mode
- `POST /api/chat/ask_selected` - For selected text Q&A mode

### Text Selection Detection
The system listens for text selection events and automatically detects when users select text on the page. When text is selected and the user opens the chat, the interface is pre-configured to ask questions about the selected text.

## Configuration

### Environment Variables
Create a `.env` file in the root directory with the following:

```env
REACT_APP_API_BASE_URL=http://localhost:8000
```

### Backend URL
The frontend will connect to the backend at `http://localhost:8000` by default. You can change this by setting the `REACT_APP_API_BASE_URL` environment variable.

## Running the Integrated System

### 1. Start the Backend
```bash
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload
```

### 2. Start the Frontend
```bash
npm install
npm start
```

The Docusaurus site will be available at `http://localhost:3000` and the backend API at `http://localhost:8000`.

## API Communication

The frontend communicates with the backend using the following request formats:

### Normal Q&A Request
```json
{
  "question": "Your question here",
  "user_id": "docusaurus-user",
  "session_id": "optional-session-id"
}
```

### Selected Text Q&A Request
```json
{
  "question": "Your question about the selected text",
  "selected_text": "The text that was selected by the user",
  "user_id": "docusaurus-user",
  "session_id": "optional-session-id"
}
```

## Troubleshooting

### CORS Issues
If you encounter CORS issues, ensure that the backend is configured to allow requests from your frontend domain. The backend is currently configured to allow all origins for development.

### Backend Not Responding
- Ensure the backend server is running on the configured port (default: 8000)
- Check that the API URL in the frontend configuration matches the backend URL
- Verify that your firewall is not blocking the connection

### Text Selection Not Working
- Ensure JavaScript is enabled in your browser
- Check browser console for any JavaScript errors