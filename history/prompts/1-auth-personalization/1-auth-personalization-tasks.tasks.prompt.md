---
id: 1
title: auth-personalization-tasks
stage: tasks
date: 2025-12-26
surface: agent
model: Claude Sonnet 4.5
feature: auth-personalization
branch: 1-auth-personalization
user: Claude Code
command: /sp.tasks **Auth + Personalization Tasks (Better Auth + Neon + Docusaurus)**

1) Create Auth API Service (Node/TypeScript)
- Add new folder: `apps/auth-api` (or similar)
- Install: `better-auth`, `pg`
- Create `auth.ts` using Better Auth + Postgres Pool with existing `DATABASE_URL` env. :contentReference[oaicite:5]{index=5}
- Expose auth endpoints (per Better Auth integration pattern) and enable CORS for Docusaurus domain.

2) DB: Migrations / Schema
- Use Better Auth schema generation/migration tooling to create auth tables in Neon. :contentReference[oaicite:6]{index=6}
- Create table `user_profile` (SQL migration):
  - user_id (PK/FK), software_level, software_interests, hardware_level, hardware_exposure, learning_goal, timestamps

3) Docusaurus Frontend Integration
- Add auth UI pages:
  - `/signup` (email/password + questionnaire)
  - `/signin`
  - `/logout`
- Use `createAuthClient` from `better-auth/react` and point to `AUTH_API_URL`. :contentReference[oaicite:7]{index=7}
- After signup success:
  - call `POST /profile` (Auth API) to store questionnaire (or do it server-side during signup if supported)

4) Personalization UI
- After login, fetch profile and show:
  - "Recommended Module Path" based on goal + background
  - quick links to modules (ROS2 / Digital Twin / Isaac / VLA)
- Add simple guard:
  - If not logged in → hide personalization blocks and show sign-in CTA

5) Verification / QA
- Run: signup → confirm Neon rows exist (user + profile)
- Run: signin → refresh page → session persists
-
labels: ["auth", "personalization", "tasks", "better-auth", "docusaurus"]
links:
  spec: "specs/1-auth-personalization/spec.md"
  plan: "specs/1-auth-personalization/plan.md"
  ticket: null
  adr: null
  pr: null
files:
  - "specs/1-auth-personalization/tasks.md"
tests: []
---

# Prompt

```
/sp.tasks **Auth + Personalization Tasks (Better Auth + Neon + Docusaurus)**

1) Create Auth API Service (Node/TypeScript)
- Add new folder: `apps/auth-api` (or similar)
- Install: `better-auth`, `pg`
- Create `auth.ts` using Better Auth + Postgres Pool with existing `DATABASE_URL` env. :contentReference[oaicite:5]{index=5}
- Expose auth endpoints (per Better Auth integration pattern) and enable CORS for Docusaurus domain.

2) DB: Migrations / Schema
- Use Better Auth schema generation/migration tooling to create auth tables in Neon. :contentReference[oaicite:6]{index=6}
- Create table `user_profile` (SQL migration):
  - user_id (PK/FK), software_level, software_interests, hardware_level, hardware_exposure, learning_goal, timestamps

3) Docusaurus Frontend Integration
- Add auth UI pages:
  - `/signup` (email/password + questionnaire)
  - `/signin`
  - `/logout`
- Use `createAuthClient` from `better-auth/react` and point to `AUTH_API_URL`. :contentReference[oaicite:7]{index=7}
- After signup success:
  - call `POST /profile` (Auth API) to store questionnaire (or do it server-side during signup if supported)

4) Personalization UI
- After login, fetch profile and show:
  - "Recommended Module Path" based on goal + background
  - quick links to modules (ROS2 / Digital Twin / Isaac / VLA)
- Add simple guard:
  - If not logged in → hide personalization blocks and show sign-in CTA

5) Verification / QA
- Run: signup → confirm Neon rows exist (user + profile)
- Run: signin → refresh page → session persists
-
```

# Response

Successfully generated comprehensive tasks for the Auth + Personalization feature. The tasks.md file includes:

- 70 detailed tasks organized across 7 phases
- Tasks organized by user story priority (P1, P2) as defined in the specification
- Proper task formatting with IDs, story labels, and parallelization markers
- Dependencies clearly defined between phases
- Parallel execution opportunities identified
- Implementation strategy outlining MVP scope (User Stories 1 and 2)
- All tasks follow the required checklist format with file paths and clear descriptions

The tasks cover all aspects of the feature:
- Auth API service setup with Better Auth and PostgreSQL integration
- Database schema with user_profile table for personalization data
- Docusaurus frontend integration with signup/signin/signout flows
- Personalization UI with recommendation engine
- Protected content access with authentication guards
- Verification and quality assurance tasks