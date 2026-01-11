# Research: Auth + Personalization Implementation

## Overview
This research document addresses the technical decisions and best practices needed for implementing the Better Auth solution with personalization for the Physical AI & Humanoid Robotics learning platform.

## Decision: Better Auth Server Integration Approach
**Rationale**: Better Auth needs to be integrated as a separate API service since Docusaurus is a static site that cannot host server-side authentication endpoints.
**Alternatives considered**:
- Direct integration in Docusaurus (not feasible due to static nature)
- Third-party auth service (less control over user data and personalization)
- Custom auth implementation (higher complexity and security risks)

## Decision: Neon Postgres Integration
**Rationale**: Use Better Auth's PostgreSQL adapter with pg Pool to connect to existing Neon database via DATABASE_URL from environment variables.
**Alternatives considered**:
- Prisma ORM (additional complexity for simple auth needs)
- Direct pg client (less convenient than Better Auth's built-in adapter)
- Separate database (unnecessary complexity)

## Decision: Session Strategy
**Rationale**: Cookie-based sessions with secure flags and proper CORS configuration for production deployment.
**Alternatives considered**:
- JWT tokens in localStorage (vulnerable to XSS attacks)
- JWT tokens in httpOnly cookies (more complex to implement than Better Auth's default)
- Session-based auth with httpOnly cookies (chosen approach)

## Decision: Profile Storage Architecture
**Rationale**: Separate `user_profile` table linked to Better Auth user IDs to store personalization data, allowing for complex user background information while maintaining separation from core auth data.
**Alternatives considered**:
- Storing profile data in Better Auth user metadata (limited flexibility and querying capabilities)
- Separate service entirely (unnecessary complexity for this use case)

## Decision: Frontend Integration Pattern
**Rationale**: Use `better-auth/react` client library to handle authentication state and UI components, with custom components for profile collection and personalization features.
**Alternatives considered**:
- Raw API calls (more error-prone and requires more custom code)
- Third-party auth UI components (less customizable for profile collection needs)

## Decision: API Security and CORS
**Rationale**: Configure CORS to allow only the Docusaurus origin, use HTTPS in production, and implement proper authentication for profile endpoints.
**Alternatives considered**:
- Open CORS (security risk)
- API key authentication (unnecessary for this use case)

## Best Practices for Better Auth Implementation
1. **Security**: Use HTTPS in production, implement rate limiting, and validate all user inputs
2. **Database**: Use connection pooling with pg Pool for efficient database connections
3. **Session Management**: Configure appropriate session timeouts and secure cookie flags
4. **Error Handling**: Implement proper error handling and logging for authentication failures
5. **Testing**: Include comprehensive tests for authentication flows and edge cases

## Technical Requirements Validation
- ✅ Docusaurus remains unchanged (no modifications to existing Python chatbot)
- ✅ Neon Postgres database is used with existing credentials
- ✅ Separate Auth API service addresses static site limitations
- ✅ Personalization data stored separately from core auth data
- ✅ Session management handles user state across page refreshes
- ✅ Protected routes prevent unauthorized access to personalized content

## Architecture Validation
- ✅ Auth API service communicates with Neon Postgres using Better Auth
- ✅ Docusaurus frontend uses `better-auth/react` client to connect to Auth API
- ✅ Profile data stored in separate table linked to user ID
- ✅ Personalization engine can access profile data to provide recommendations
- ✅ Session state maintained securely across application