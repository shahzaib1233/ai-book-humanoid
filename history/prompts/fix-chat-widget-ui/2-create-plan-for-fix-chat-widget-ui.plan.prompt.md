---
id: 2
title: create-plan-for-fix-chat-widget-ui
stage: plan
date: '2025-12-22'
surface: agent
model: Claude Sonnet 4.5
feature: fix-chat-widget-ui
branch: 2-fix-chat-widget-ui
user: Claude Code
command: /sp.plan
labels:
  - planning
  - chat-widget
  - ui-fix
  - docusaurus
links:
  spec: specs/2-fix-chat-widget-ui/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/2-fix-chat-widget-ui/plan.md
  - specs/2-fix-chat-widget-ui/research.md
  - specs/2-fix-chat-widget-ui/data-model.md
  - specs/2-fix-chat-widget-ui/quickstart.md
tests: []
---

# Prompt History Record: Create Plan for Fix Chat Widget UI

## User Input

```
Plan (Frontend only — DO NOT touch backend)
1) Identify the widget root container and wrap the entire chatbot UI in a uniquely-named root class (e.g., .tbChatRoot) to isolate styles from Docusaurus/global CSS.
2) Create a dedicated CSS file / CSS module for the widget and scope ALL rules under .tbChatRoot.
3) Add a "local reset" inside .tbChatRoot (box-sizing, font, opacity, color) to neutralize global overrides that cause faint text / broken spacing.
4) Fix floating button positioning (fixed bottom-right) and ensure it stays above page content via z-index.
5) Fix popup panel positioning and sizing:
   - fixed bottom-right
   - width/height constraints
   - max-width/max-height responsive
   - proper border radius + shadow
6) Ensure correct layout using flex column:
   - header fixed height
   - body scrollable (flex: 1; overflow-y: auto)
   - footer pinned (input + send)
7) Ensure readability in both themes:
   - explicit background + text colors
   - avoid inheriting opacity/filters
   - optionally u
```

## Response Summary

Created a comprehensive implementation plan for fixing the frontend UI styling of the floating chatbot widget. The plan includes:

- Implementation Plan (plan.md): Outlined the technical approach and project structure
- Research (research.md): Researched the CSS isolation strategy and technical implementation
- Data Model (data-model.md): Defined the component structure and UI elements
- Quickstart Guide (quickstart.md): Provided step-by-step instructions for implementation

The plan addresses all the requirements from the user input:
1. CSS isolation using a unique root class (.tbChatRoot)
2. Dedicated CSS file with scoped rules
3. CSS reset to neutralize global overrides
4. Proper positioning with fixed bottom-right placement
5. Responsive sizing with constraints
6. Flex column layout for proper structure
7. Theme compatibility for light/dark modes

## Outcome

Successfully created all required planning artifacts for the chat widget UI fix. The implementation plan is ready for the task creation phase and includes all necessary technical details, research findings, data models, and implementation guidance.