---
id: 1
title: create-spec-for-fix-chat-widget-ui
stage: spec
date: '2025-12-22'
surface: agent
model: Claude Sonnet 4.5
feature: fix-chat-widget-ui
branch: 2-fix-chat-widget-ui
user: Claude Code
command: /sp.specify
labels:
  - specification
  - chat-widget
  - ui-fix
  - docusaurus
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - specs/2-fix-chat-widget-ui/spec.md
  - specs/2-fix-chat-widget-ui/checklists/requirements.md
tests: []
---

# Prompt History Record: Create Specification for Fix Chat Widget UI

## User Input

```
Task: Fix ONLY the frontend UI styling of the floating chatbot widget (Docusaurus site). Do NOT touch backend APIs, backend code, server, database, or env keys.

Problem:
- When clicking the floating chat icon, the popup renders as a huge white box (nearly full-screen)
- Text inside becomes faint/low contrast (looks like opacity/color is overridden)
- Input + Send button layout is broken (stuck/unstyled)
- Popup loses its intended floating panel position/size
- This happens due to Docusaurus/global CSS overriding the widget styles (width/height/opacity/color/typography/box-model).

Goal:
Make the chat open as a proper floating panel with consistent styling in both light/dark themes and on mobile, isolated from Docusaurus global styles.

Requirements:
1) Floating icon stays fixed bottom-right (always visible).
2) On click, open a floating chat panel:
   - position: fixed
   - anchored bottom-right (e.g., right: 24px, bottom: 90px)
   - width: 360–420px desktop, max-width: 92vw mobile
   - height: 520–640px desktop, max-height: 80vh
   - border-radius: 16–20px
   - box-shadow
   - high z-index (>= 9999)
3) Panel layout must be flex column:
   - Header (title + close/minimize)
   - Scrollable body (messages/content)
   - Footer fixed (input + send)
4) Restore correct text visibility:
   - no faded text; force opacity: 1
   - explicit text color and background
5) Stop global CSS overrides:
   - Wrap widget with a unique root container (e.g., .tbChatRoot)
   - Scope styles to .tbChatRoot only
   - Apply CSS resets inside widget root only (box-sizing, font, line-height, margins, opacity)
6) Mobile responsive behavior:
   - panel max-width 92vw
   - panel max-height 75–85vh
   - keep padding usable; input still visible

Implementation Deliverables:
- Provide full updated React component code + full CSS (CSS module or plain CSS) that:
  a) adds the unique root wrapper
  b) fixes popup positioning/sizing
  c) ensures correct contrast and layout
  d) prevents Docusaurus/global styles from breaking the widget

Non-
```

## Response Summary

Created a comprehensive specification for fixing the frontend UI styling of the floating chatbot widget on a Docusaurus site. The specification includes:

- User scenarios with prioritized user stories (P1-P3)
- Functional requirements (FR-001 to FR-015) covering all aspects of the widget behavior
- Success criteria (SC-001 to SC-006) with measurable outcomes
- Edge cases to consider during implementation
- A quality checklist to validate the specification

The specification addresses the core issues: fixing the positioning, sizing, text contrast, and layout problems caused by Docusaurus/global CSS overrides. It ensures the chat widget will function properly as a floating panel with consistent styling across light/dark themes and responsive behavior on different devices.

## Outcome

Successfully created a detailed specification document at specs/2-fix-chat-widget-ui/spec.md with all required sections completed. The specification is ready for the planning phase and includes a quality checklist at specs/2-fix-chat-widget-ui/checklists/requirements.md.