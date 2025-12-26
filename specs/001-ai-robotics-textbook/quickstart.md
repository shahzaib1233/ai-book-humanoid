# Quickstart Guide: AI Robotics Textbook Development

## Overview
This guide provides step-by-step instructions to set up the development environment and begin contributing to the AI Robotics Textbook project.

## Prerequisites
- Node.js (v18 or higher)
- Python (v3.9 or higher)
- Docker and Docker Compose
- Git
- An OpenAI API key
- Access to vector database service (Pinecone or Qdrant)

## Environment Setup

### 1. Clone the Repository
```bash
git clone <repository-url>
cd <repository-name>
```

### 2. Install Node.js Dependencies
```bash
cd frontend  # or main project directory
npm install
```

### 3. Install Python Dependencies
```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 4. Set Up Environment Variables
Create `.env` files in both frontend and backend directories:

**Frontend (.env):**
```
REACT_APP_API_BASE_URL=http://localhost:8000
REACT_APP_OPENAI_API_KEY=your_openai_key_here
REACT_APP_VECTOR_DB_URL=your_vector_db_url
```

**Backend (.env):**
```
OPENAI_API_KEY=your_openai_key_here
VECTOR_DB_URL=your_vector_db_url
VECTOR_DB_API_KEY=your_vector_db_api_key
DATABASE_URL=postgresql://user:password@localhost:5432/robotics_textbook
JWT_SECRET=your_jwt_secret
```

## Running the Application

### 1. Start Database Services
```bash
docker-compose up -d
```

### 2. Run Backend Services
```bash
cd backend
source venv/bin/activate
uvicorn main:app --reload --port 8000
```

### 3. Run Frontend Development Server
```bash
cd frontend
npm start
```

The application will be available at `http://localhost:3000`

## Content Creation Workflow

### 1. Create New Chapter
1. Create a new Markdown file in `docs/module-X/` directory
2. Follow the standard frontmatter format:
```markdown
---
title: Chapter Title
description: Brief description of the chapter
sidebar_position: X
---

# Chapter Title

Your content here...
```

### 2. Add Citations in APA Format
Use the standard citation format:
```
According to Smith et al. (2023), the importance of...
```

### 3. Update Knowledge Base
After adding content, update the vector database:
```bash
cd backend
python -m scripts.update_knowledge_base
```

## Development Commands

### Frontend Commands
```bash
npm start                    # Start development server
npm run build               # Build for production
npm run serve               # Serve production build locally
npm test                    # Run tests
npm run lint                # Run linter
```

### Backend Commands
```bash
python -m pytest            # Run tests
python -m scripts.check_readability  # Check Flesch-Kincaid grade level
python -m scripts.validate_citations # Validate APA citations
uvicorn main:app --reload   # Run development server
```

## API Endpoints

### Authentication
- `POST /auth/login` - User login
- `POST /auth/register` - User registration

### Content
- `GET /content/modules` - Get all modules
- `GET /content/modules/{moduleId}/chapters` - Get chapters in a module
- `GET /content/chapters/{chapterId}` - Get chapter content

### AI Services
- `POST /chatbot/query` - Chatbot query endpoint
- `POST /translation/urdu` - Urdu translation endpoint

### User Preferences
- `GET/PUT /personalization/settings` - Manage personalization settings
- `POST /progress/{chapterId}` - Update chapter progress

## Testing

### Run All Tests
```bash
# Frontend
npm test

# Backend
python -m pytest
```

### Test Coverage
- Target: 80% code coverage for critical components
- Run coverage report: `npm run test -- --coverage` (frontend) or `python -m pytest --cov` (backend)

## Deployment

### Local Deployment
```bash
# Build frontend
cd frontend
npm run build

# Deploy with Docker
docker-compose -f docker-compose.prod.yml up -d
```

### Production Deployment
1. Set up environment variables in production
2. Run database migrations
3. Build and deploy frontend
4. Deploy backend services
5. Update vector database with latest content

## Quality Assurance

### Content Validation
- Run readability check: `python -m scripts.check_readability`
- Validate citations: `python -m scripts.validate_citations`
- Check word count and source requirements

### Code Quality
- Run linters before committing
- Ensure tests pass before pushing
- Follow the established code style

## Troubleshooting

### Common Issues
1. **API errors**: Check environment variables and API keys
2. **Database connection**: Verify Docker containers are running
3. **Content not appearing**: Ensure knowledge base is updated after content changes
4. **Chatbot not responding**: Check OpenAI API key and vector database connection

### Development Tips
- Use feature flags for experimental features
- Maintain separate environments for development and testing
- Regularly update the vector database when content changes
- Monitor API usage to stay within rate limits