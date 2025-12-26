# Complete Integration Guide: RAG Chatbot with Docusaurus Frontend

## Overview

This guide explains the complete integration of the RAG (Retrieval-Augmented Generation) Chatbot backend with the Docusaurus textbook frontend. The integration provides students with an AI assistant that can answer questions about the robotics textbook content using both general knowledge from the entire book and specific text selections.

## Architecture

```
┌─────────────────┐    HTTP Requests    ┌──────────────────┐
│                 │ ──────────────────> │                  │
│  Docusaurus     │                     │   Python         │
│  Frontend       │ <────────────────── │   FastAPI        │
│  (React)        │    API Responses    │   Backend        │
│                 │                     │                  │
└─────────────────┘                     └──────────────────┘
       │                                          │
       │           ┌──────────────────┐           │
       └────────── │   Textbook       │ <─────────┘
                 │   Content          │
                 │   (docs/)          │
                 └──────────────────┘
```

## Frontend Components

### 1. Floating Chat Button (`src/components/Chatbot/FloatingChatButton.jsx`)
- Appears on the bottom-right of every page
- Detects text selection on the page
- Provides access to the chat interface
- Shows unread message indicators

### 2. Chat Interface (`src/components/Chatbot/Chatbot.jsx`)
- Full-featured chat interface
- Supports both normal Q&A and selected text modes
- Shows citations from the textbook
- Maintains conversation history
- Session management

### 3. API Configuration (`src/config/api.js`)
- Centralized API endpoint management
- Environment-based URL configuration
- Default timeout and header settings

### 4. Theme Integration (`src/theme/Layout/index.js`)
- Wraps the default Docusaurus layout
- Injects the floating chat button on all pages
- Ensures consistent integration

## Backend API Endpoints

### Chat Endpoints
- `POST /api/chat/ask` - General Q&A with semantic search
- `POST /api/chat/ask_selected` - Q&A using only selected text
- `GET /api/health` - Health check endpoint

### Request Format
```json
{
  "question": "What is ROS2?",
  "user_id": "optional-user-id",
  "session_id": "optional-session-id",
  "top_k": 5,
  "filters": {
    "module": "ROS2"
  }
}
```

### Selected Text Request Format
```json
{
  "question": "Explain this concept?",
  "selected_text": "The Robot Operating System (ROS2) is a flexible framework...",
  "page_url": "https://example.com/docs/ros2/introduction",
  "page_title": "ROS2 Introduction"
}
```

### Response Format
```json
{
  "success": true,
  "data": {
    "answer": "ROS2 is a flexible framework...",
    "citations": [
      {
        "doc_path": "docs/ros2/introduction.md",
        "heading": "ROS2 -> Introduction",
        "chunk_id": "chunk-123",
        "confidence": 0.85
      }
    ],
    "confidence": 0.85,
    "session_id": "session-456"
  }
}
```

## Text Selection Feature

### How It Works
1. User selects text on any page
2. The floating chat button detects the selection
3. When chat is opened, it automatically switches to selected text mode
4. The selected text is sent to the backend with the question
5. The backend responds using ONLY the provided text (no semantic search)

### Implementation Details
- Uses `window.getSelection()` to detect text selection
- Stores selected text in component state
- Pre-fills the chat input with a prompt about the selected text
- Automatically uses the `/api/chat/ask_selected` endpoint

## Styling and User Experience

### CSS Features
- Floating button with pulse animation for unread messages
- Responsive design for mobile and desktop
- Consistent color scheme matching Docusaurus theme
- Smooth animations and transitions
- Proper z-index management

### User Experience
- Intuitive text selection workflow
- Clear visual indicators for selected text
- Loading states and typing indicators
- Error handling and user feedback
- Session continuity across page navigation

## Environment Configuration

### Frontend Environment Variables
Create `.env` file in the root directory:

```env
# Backend API URL
REACT_APP_API_BASE_URL=http://localhost:8000

# Optional: API timeout (in milliseconds)
# REACT_APP_API_TIMEOUT=30000
```

### Backend Environment Variables
Located in `backend/.env`:

```env
# API Keys
COHERE_API_KEY=your_cohere_api_key_here
QDRANT_URL=your_qdrant_cluster_url_here
QDRANT_API_KEY=your_qdrant_api_key_here
NEON_DATABASE_URL=your_neon_database_connection_string_here
SECRET_KEY=your_secret_key_for_authentication_here

# Application Settings
DEBUG=false
LOG_LEVEL=info
MAX_CONTENT_LENGTH=10000
DEFAULT_TOP_K=5
SESSION_EXPIRY_DAYS=30
```

## Running the Integrated System

### Development Setup

1. **Start the Backend:**
```bash
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload
```

2. **Start the Frontend:**
```bash
npm install
npm start
```

3. **Access the Application:**
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:8000
   - Backend docs: http://localhost:8000/docs

### Production Deployment

1. **Build the Frontend:**
```bash
npm run build
```

2. **Serve the Build:**
Use your preferred static file server or deployment platform.

3. **Deploy the Backend:**
Deploy the Python backend to your preferred platform (Heroku, AWS, etc.)

## API Communication Flow

### Normal Q&A Mode
1. User types question in chat
2. Frontend sends request to `/api/chat/ask`
3. Backend performs semantic search in Qdrant
4. Retrieved content is sent to LLM
5. Response with citations is returned to frontend

### Selected Text Mode
1. User selects text and asks question
2. Frontend sends request to `/api/chat/ask_selected`
3. Backend uses only provided text (no search)
4. Response is generated from selected text only
5. Answer is returned to frontend

## Error Handling

### Frontend Error Handling
- Network error detection and user-friendly messages
- Backend unavailability detection
- Invalid response format handling
- Graceful degradation when backend is down

### Backend Error Handling
- Input validation and sanitization
- API key validation
- Database connection management
- Rate limiting and abuse prevention

## Security Considerations

### CORS Configuration
- Backend configured to allow all origins (development)
- Production should restrict to specific domains
- Secure headers for API requests

### Rate Limiting
- Implemented on backend to prevent abuse
- Configurable limits per IP address
- HTTP 429 responses for exceeded limits

### Input Validation
- Question length limits
- Sanitization of user inputs
- Session management security

## Testing the Integration

### Manual Testing Steps
1. Start both backend and frontend
2. Navigate to any textbook page
3. Verify floating chat button appears
4. Test normal Q&A functionality
5. Select text on a page
6. Verify chat switches to selected text mode
7. Ask question about selected text
8. Verify response uses only selected content
9. Check citations point to correct sources

### API Testing
Use the API endpoints directly to verify backend functionality:
```bash
# Test normal Q&A
curl -X POST http://localhost:8000/api/chat/ask \
  -H "Content-Type: application/json" \
  -d '{"question": "What is ROS2?"}'

# Test selected text Q&A
curl -X POST http://localhost:8000/api/chat/ask_selected \
  -H "Content-Type: application/json" \
  -d '{"question": "Explain this", "selected_text": "ROS2 is a framework..."}'
```

## Troubleshooting

### Common Issues

1. **Chat button not appearing:**
   - Verify `src/theme/Layout/index.js` is properly configured
   - Check browser console for JavaScript errors

2. **Backend connection errors:**
   - Verify backend server is running
   - Check API URL configuration
   - Confirm CORS settings

3. **Text selection not working:**
   - Ensure JavaScript is enabled
   - Check for conflicting event handlers
   - Verify browser compatibility

4. **CORS errors:**
   - Verify backend CORS configuration
   - Check that backend is running on correct port
   - Ensure frontend and backend URLs are properly configured

### Debugging Tips
- Check browser developer tools for console errors
- Verify backend logs for API request processing
- Use browser network tab to inspect API calls
- Test API endpoints directly using curl or Postman