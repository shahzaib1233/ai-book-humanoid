---
id: 1
title: auth-personalization-spec
stage: spec
date: 2025-12-26
surface: agent
model: Claude Sonnet 4.5
feature: auth-personalization
branch: 1-auth-personalization
user: Claude Code
command: /sp.specify **Auth + Personalization (Better Auth) for Physical AI & Humanoid Robotics (Docusaurus Frontend + Python Chatbot Unchanged)**

**Goal (Bonus Points)**:
Implement **Signup + Signin** using **Better Auth** (https://www.better-auth.com/). During **signup**, collect user background (software + hardware) so we can **personalize learning content**.
**Hard constraints**:
- Frontend is **Docusaurus** (React static site).
- Chatbot is **Python** → **DO NOT modify chatbot code at all**.
- Database is **Neon Postgres** → credentials already in **.env** → **do not change env values**.
- Auth must work end-to-end without requiring Docusaurus to run server routes.

**Architecture Requirement**:
- Create a separate **Auth API service** (Node/TypeScript) that hosts Better Auth endpoints (because Docusaurus is static).
- Use Better Auth with **PostgreSQL adapter / pg Pool** and connect via existing `DATABASE_URL` (Neon) in env.
- Docusaurus uses `better-auth/react` client to call the Auth API and manage session state. :contentReference[oaicite:0]{index=0}

**User Stories**:
1) User can **Sign up** (email/password)
   - During signup ask:
     - Software background: (Beginner/Intermediate/Advanced) + stack interests (Python/ROS2/C++/JS/etc)
     - Hardware background: (None/Basic/Intermediate/Advanced) + robotics exposure (Arduino/RPi/Sensors/Mechanics)
     - Learning goal (pick: ROS2 / Sim / Isaac / VLA / Capstone)
   - Store answers in DB linked to user id.
2) User can **Sign in / Sign out**.
3) Protected experience:
   - If not signed in → show login CTA and restrict "personalized sections".
4) Personalization:
   - After login, Docusaurus fetches user profile and shows "Recommended next module / content path".
   - (No chatbot changes) If personalization needs to influence chatbot, do it via frontend-only metadata appended to user prompt (UI layer), without touching backend chatbot.

**Data Model (Neon/Postgres)**:
- Use Better Auth tables (generated/migrated by Better Auth tooling).
- Add custom table: `user_profile`
  - `user_id` (PK/FK)
  - `software_level`, `software_interests` (json/text[])
  - `hardware_level`, `hardware_exposure` (json/text[])
  - `learning_goal`
  - timestamps

**Security/Compliance**:
- Store password securely via Better Auth defaults.
- Session strategy documented (cookie-based) and CORS configured for Docusaurus origin.
- No secrets in client; all secrets remain server-side in env.

**Acceptance Criteria**:
- Signup + signin fully working using Better Auth. :contentReference[oaicite:1]{index=1}
- Signup includes background questionnaire and persists it in Neon.
- Docusaurus shows user state (logged in/out) and displays personalized recommendations after login.
- Chatbot python code unchanged (verified by PR diff / repo check).
- Env credentials untouched; only read from existing `.env`.

**Not Building**:
- No vendor comparisons, no rewriting chatbot, no complex RBAC (unless required later).
- No email verification unless explicitly requested (if enabled later, may require SMTP/Rese
labels: ["auth", "personalization", "specification"]
links:
  spec: "specs/1-auth-personalization/spec.md"
  ticket: null
  adr: null
  pr: null
files:
  - "specs/1-auth-personalization/spec.md"
  - "specs/1-auth-personalization/checklists/requirements.md"
tests: []
---

# Prompt

```
/sp.specify **Auth + Personalization (Better Auth) for Physical AI & Humanoid Robotics (Docusaurus Frontend + Python Chatbot Unchanged)**

**Goal (Bonus Points)**:
Implement **Signup + Signin** using **Better Auth** (https://www.better-auth.com/). During **signup**, collect user background (software + hardware) so we can **personalize learning content**.
**Hard constraints**:
- Frontend is **Docusaurus** (React static site).
- Chatbot is **Python** → **DO NOT modify chatbot code at all**.
- Database is **Neon Postgres** → credentials already in **.env** → **do not change env values**.
- Auth must work end-to-end without requiring Docusaurus to run server routes.

**Architecture Requirement**:
- Create a separate **Auth API service** (Node/TypeScript) that hosts Better Auth endpoints (because Docusaurus is static).
- Use Better Auth with **PostgreSQL adapter / pg Pool** and connect via existing `DATABASE_URL` (Neon) in env.
- Docusaurus uses `better-auth/react` client to call the Auth API and manage session state. :contentReference[oaicite:0]{index=0}

**User Stories**:
1) User can **Sign up** (email/password)
   - During signup ask:
     - Software background: (Beginner/Intermediate/Advanced) + stack interests (Python/ROS2/C++/JS/etc)
     - Hardware background: (None/Basic/Intermediate/Advanced) + robotics exposure (Arduino/RPi/Sensors/Mechanics)
     - Learning goal (pick: ROS2 / Sim / Isaac / VLA / Capstone)
   - Store answers in DB linked to user id.
2) User can **Sign in / Sign out**.
3) Protected experience:
   - If not signed in → show login CTA and restrict "personalized sections".
4) Personalization:
   - After login, Docusaurus fetches user profile and shows "Recommended next module / content path".
   - (No chatbot changes) If personalization needs to influence chatbot, do it via frontend-only metadata appended to user prompt (UI layer), without touching backend chatbot.

**Data Model (Neon/Postgres)**:
- Use Better Auth tables (generated/migrated by Better Auth tooling).
- Add custom table: `user_profile`
  - `user_id` (PK/FK)
  - `software_level`, `software_interests` (json/text[])
  - `hardware_level`, `hardware_exposure` (json/text[])
  - `learning_goal`
  - timestamps

**Security/Compliance**:
- Store password securely via Better Auth defaults.
- Session strategy documented (cookie-based) and CORS configured for Docusaurus origin.
- No secrets in client; all secrets remain server-side in env.

**Acceptance Criteria**:
- Signup + signin fully working using Better Auth. :contentReference[oaicite:1]{index=1}
- Signup includes background questionnaire and persists it in Neon.
- Docusaurus shows user state (logged in/out) and displays personalized recommendations after login.
- Chatbot python code unchanged (verified by PR diff / repo check).
- Env credentials untouched; only read from existing `.env`.

**Not Building**:
- No vendor comparisons, no rewriting chatbot, no complex RBAC (unless required later).
- No email verification unless explicitly requested (if enabled later, may require SMTP/Rese
```

# Response

Created feature specification for user authentication and personalization system for the Physical AI & Humanoid Robotics learning platform. The specification includes:

- User stories for registration with personalization data, authentication, personalized content experience, and protected access
- Functional requirements covering registration, authentication, security, personalization, and system constraints
- Key entities (User and UserProfile)
- Success criteria with measurable outcomes
- Quality validation checklist

The specification was refined to remove implementation-specific details and focus on user value and business requirements, while maintaining the core functionality requirements from the original request.