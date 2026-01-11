---
id: 1
title: auth-personalization-plan
stage: plan
date: 2025-12-26
surface: agent
model: Claude Sonnet 4.5
feature: auth-personalization
branch: 1-auth-personalization
user: Claude Code
command: /sp.plan  **Auth + Personalization (Better Auth) Implementation Plan (Docusaurus + Neon + Python Chatbot Unchanged)**

Create: architecture sketch, section structure, research approach, quality validation.
Technical details:
- Research-concurrent (research wh Auth API service + connect Neon + migrate schema
3) Analysis:
   - Implement signup form (with questionnaire) + profile persistence + session UI
4) Synthesis:
   - Route protection + personalization UX + final tests + documentationile writing/implementing)
- Document in **Docusaurus docs** (project book) as "Auth & Personalization" section
- Organize by phases: Research → Foundation → Analysis → Synthesis

**Architecture Sketch**
- Docusaurus (client):
  - Uses `better-auth/react` client for signup/signin/session state. :contentReference[oaicite:2]{index=2}
  - Calls Auth API base URL (env: `AUTH_API_URL`).
- Auth API service (Node/TS):
  - Runs Better Auth server instance + routes.
  - Connects to Neon via `DATABASE_URL` using `pg` Pool. :contentReference[oaicite:3]{index=3}
  - Handles profile write/read endpoints (or Better Auth hooks/plugins if available).
- Neon Postgres:
  - Stores auth + sessions + `user_profile`.

**Section Structure (Docs in Docusaurus)**
1) Overview: why auth + personalization, constraints (Docusaurus static, chatbot unchanged)
2) System Diagram + Request Flows
3) Setup: Auth API service + env vars
4) DB schema: Better Auth tables + `user_profile`
5) Frontend integration: UI pages, route guarding, personalization UI
6) Testing + troubleshooting

**Decisions needing documentation**
- Where to host auth logic:
  - Option A: Separate Auth API (recommended for static Docusaurus)
  - Option B: Migrate frontend to fullstack framework (not allowed)
- Session strategy:
  - Cookie sessions vs token storage (prefer cookie sessions; document CORS + secure flags)
- Profile storage:
  - Separate `user_profile` table vs storing in auth user metadata

**Testing strategy (validation checks)**
- Signup happy path: user created + profile saved + session established
- Signin happy path: session persists across refresh
- Logout: session cleared
- Profile fetch: correct personalization returned
- Security checks: CORS only allows intended origins; cookies secure in prod
- Regression: chatbot untouched (no file changes), env unchanged (no secret edits)

**Phases**
1) Research:
   - Confirm Better Auth server/client integration approach + Postgres adapter usage. :contentReference[oaicite:4]{index=4}
2) Foundation:
   - Create
labels: ["auth", "personalization", "plan", "better-auth", "docusaurus"]
links:
  spec: "specs/1-auth-personalization/spec.md"
  ticket: null
  adr: null
  pr: null
files:
  - "specs/1-auth-personalization/plan.md"
  - "specs/1-auth-personalization/research.md"
  - "specs/1-auth-personalization/data-model.md"
  - "specs/1-auth-personalization/quickstart.md"
  - "specs/1-auth-personalization/contracts/auth-api.yaml"
  - ".specify/memory/claude-agent.md"
tests: []
---

# Prompt

```
/sp.plan  **Auth + Personalization (Better Auth) Implementation Plan (Docusaurus + Neon + Python Chatbot Unchanged)**

Create: architecture sketch, section structure, research approach, quality validation.
Technical details:
- Research-concurrent (research wh Auth API service + connect Neon + migrate schema
3) Analysis:
   - Implement signup form (with questionnaire) + profile persistence + session UI
4) Synthesis:
   - Route protection + personalization UX + final tests + documentationile writing/implementing)
- Document in **Docusaurus docs** (project book) as "Auth & Personalization" section
- Organize by phases: Research → Foundation → Analysis → Synthesis

**Architecture Sketch**
- Docusaurus (client):
  - Uses `better-auth/react` client for signup/signin/session state. :contentReference[oaicite:2]{index=2}
  - Calls Auth API base URL (env: `AUTH_API_URL`).
- Auth API service (Node/TS):
  - Runs Better Auth server instance + routes.
  - Connects to Neon via `DATABASE_URL` using `pg` Pool. :contentReference[oaicite:3]{index=3}
  - Handles profile write/read endpoints (or Better Auth hooks/plugins if available).
- Neon Postgres:
  - Stores auth + sessions + `user_profile`.

**Section Structure (Docs in Docusaurus)**
1) Overview: why auth + personalization, constraints (Docusaurus static, chatbot unchanged)
2) System Diagram + Request Flows
3) Setup: Auth API service + env vars
4) DB schema: Better Auth tables + `user_profile`
5) Frontend integration: UI pages, route guarding, personalization UI
6) Testing + troubleshooting

**Decisions needing documentation**
- Where to host auth logic:
  - Option A: Separate Auth API (recommended for static Docusaurus)
  - Option B: Migrate frontend to fullstack framework (not allowed)
- Session strategy:
  - Cookie sessions vs token storage (prefer cookie sessions; document CORS + secure flags)
- Profile storage:
  - Separate `user_profile` table vs storing in auth user metadata

**Testing strategy (validation checks)**
- Signup happy path: user created + profile saved + session established
- Signin happy path: session persists across refresh
- Logout: session cleared
- Profile fetch: correct personalization returned
- Security checks: CORS only allows intended origins; cookies secure in prod
- Regression: chatbot untouched (no file changes), env unchanged (no secret edits)

**Phases**
1) Research:
   - Confirm Better Auth server/client integration approach + Postgres adapter usage. :contentReference[oaicite:4]{index=4}
2) Foundation:
   - Create
```

# Response

Successfully created the implementation plan for the Auth + Personalization feature. The following artifacts were generated:

1. **Plan document** (specs/1-auth-personalization/plan.md): Comprehensive implementation plan with technical context, architecture decisions, and project structure.

2. **Research document** (specs/1-auth-personalization/research.md): Technical research covering Better Auth integration, database architecture, session management, and security considerations.

3. **Data model** (specs/1-auth-personalization/data-model.md): Detailed data model for User and UserProfile entities with validation rules and database schema.

4. **Quickstart guide** (specs/1-auth-personalization/quickstart.md): Step-by-step setup guide for both Auth API service and Docusaurus frontend integration.

5. **API contracts** (specs/1-auth-personalization/contracts/auth-api.yaml): API specification for authentication and profile endpoints.

6. **Agent context** (.specify/memory/claude-agent.md): Updated agent guidelines with new technologies and project structure.

The plan addresses all requirements from the original specification:
- Separate Auth API service for Docusaurus static site limitations
- Better Auth integration with Neon Postgres
- User profile collection during registration
- Personalization engine for content recommendations
- Protected routes and session management
- Python chatbot remains unchanged
- All security and architectural requirements met