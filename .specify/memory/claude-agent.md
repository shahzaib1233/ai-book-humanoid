# Physical AI & Humanoid Robotics Development Guidelines

Auto-generated from all feature plans. Last updated: 2025-12-26

## Active Technologies

- Node.js (18+) for Auth API service
- TypeScript (4.9+) for type safety
- Better Auth for authentication
- PostgreSQL (via pg client) for database
- Neon Postgres for cloud database hosting
- Docusaurus for frontend documentation site
- React (18+) for frontend components
- Express.js for API server

## Project Structure

```text
auth-api/
├── src/
│   ├── server/
│   │   ├── auth.ts          # Better Auth configuration
│   │   ├── middleware.ts    # Authentication middleware
│   │   └── routes.ts        # Custom profile routes
│   ├── services/
│   │   ├── profile-service.ts    # User profile operations
│   │   └── database.ts           # Database connection
│   ├── types/
│   │   └── auth.d.ts        # Type definitions
│   └── index.ts             # Server entry point
├── migrations/
│   └── 001-create-user-profile.sql  # Database schema
├── tests/
│   ├── unit/
│   └── integration/
└── package.json

docusaurus/
├── src/
│   ├── components/
│   │   ├── auth/
│   │   │   ├── SignupForm.tsx
│   │   │   ├── SigninForm.tsx
│   │   │   └── UserProfileForm.tsx
│   │   ├── personalization/
│   │   │   └── RecommendationEngine.tsx
│   │   └── guards/
│   │       └── ProtectedRoute.tsx
│   ├── pages/
│   │   ├── signup.tsx
│   │   ├── signin.tsx
│   │   └── profile.tsx
│   ├── hooks/
│   │   └── useAuth.ts
│   └── utils/
│       └── auth-helpers.ts
├── docusaurus.config.js
└── package.json
```

## Commands

### Auth API
- `npm run dev` - Start the Auth API in development mode
- `npm run build` - Build the Auth API
- `npm run start` - Start the production Auth API

### Docusaurus
- `npm run start` - Start Docusaurus development server
- `npm run build` - Build Docusaurus static site
- `npm run serve` - Serve built Docusaurus site locally

### Database
- Apply migrations manually to Neon Postgres
- Use `psql` or similar tools to manage database schema

## Code Style

### TypeScript
- Use strict typing throughout
- Follow functional programming patterns where possible
- Use async/await for asynchronous operations
- Implement proper error handling with try/catch blocks

### React Components
- Use functional components with hooks
- Implement proper TypeScript interfaces for props
- Use React Testing Library for component testing
- Follow accessibility best practices

### API Design
- Use RESTful principles for API endpoints
- Implement proper HTTP status codes
- Use consistent error response format
- Validate all user inputs

## Recent Changes

- Auth + Personalization: Added authentication system with user profile collection for personalization, separate Auth API service, and Docusaurus integration
- User Profile System: Implemented user background collection during registration with software/hardware experience levels and learning goals
- Personalization Engine: Created recommendation system based on user profile data to suggest learning content

<!-- MANUAL ADDITIONS START -->
<!-- MANUAL ADDITIONS END -->