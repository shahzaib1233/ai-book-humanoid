---
description: "Task list for fixing chatbot widget UI styling on Docusaurus"
---

# Tasks: Fix Chat Widget UI Styling

**Input**: Design documents from `/specs/2-fix-chat-widget-ui/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Frontend component**: `src/components/ChatWidget/` at repository root
- **CSS files**: `src/components/ChatWidget/` or `src/styles/`
- Paths adjusted for chat widget implementation

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create ChatWidget component directory structure at src/components/ChatWidget/
- [x] T002 [P] Identify existing chat widget files to be modified (found: src/components/Chatbot/Chatbot.jsx, src/components/Chatbot/Chatbot.module.css, src/components/Chatbot/FloatingChatButton.jsx, src/components/Chatbot/FloatingChatButton.module.css)
- [x] T003 [P] Create placeholder files for new component structure

---
## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T004 Locate existing chat widget React component files (src/components/Chatbot/Chatbot.jsx, src/components/Chatbot/FloatingChatButton.jsx)
- [x] T005 [P] Create base ChatWidget.tsx file with proper React component structure
- [x] T006 [P] Create dedicated CSS file for widget styling at src/components/ChatWidget/ChatWidget.module.css
- [x] T007 Set up unique root container (.tbChatRoot) in the component
- [x] T008 [P] Create index.ts export file for the ChatWidget component

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Access Chat Widget (Priority: P1) 🎯 MVP

**Goal**: User can click the floating chat icon and see a properly sized floating panel with clear, readable text and functional input controls

**Independent Test**: Click the floating chat icon and verify the panel appears with correct dimensions, styling, and readable text content

### Implementation for User Story 1

- [x] T009 [P] [US1] Implement unique root container wrapper (.tbChatRoot) in ChatWidget.tsx
- [x] T010 [US1] Add CSS reset styles inside .tbChatRoot to prevent global CSS overrides
- [x] T011 [US1] Implement fixed bottom-right positioning for floating icon
- [x] T012 [US1] Implement fixed bottom-right positioning for popup panel (right: 24px, bottom: 90px)
- [x] T013 [US1] Set panel dimensions: width 360-420px, height 520-640px for desktop
- [x] T014 [US1] Add responsive constraints: max-width 92vw, max-height 80vh for mobile
- [x] T015 [US1] Implement flex column layout for panel (header, scrollable body, fixed footer)
- [x] T016 [US1] Add border-radius 16-20px and box-shadow to panel
- [x] T017 [US1] Set high z-index (>= 9999) to ensure panel appears above other content
- [x] T018 [US1] Implement explicit text colors and opacity: 1 to ensure readability
- [x] T019 [US1] Style header section with fixed height and proper borders
- [x] T020 [US1] Style body section as scrollable area with flex: 1 and overflow-y: auto
- [x] T021 [US1] Style footer section with fixed height for input and send button
- [x] T022 [US1] Ensure input and send button are properly aligned and styled in footer

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Use Chat Interface on Different Devices (Priority: P2)

**Goal**: User accesses the chat widget on different devices (desktop, tablet, mobile) and experiences consistent behavior and styling that adapts appropriately to screen size

**Independent Test**: Open the chat widget on various screen sizes and verify responsive behavior maintains usability

### Implementation for User Story 2

- [x] T023 [P] [US2] Add CSS media queries for responsive behavior in ChatWidget.module.css
- [x] T024 [US2] Implement mobile-specific styling with max-width 92vw and max-height 80vh
- [x] T025 [US2] Adjust padding and spacing for smaller screens to maintain usability
- [x] T026 [US2] Test and adjust input field visibility on mobile devices
- [x] T027 [US2] Ensure all interactive elements maintain appropriate touch targets on mobile

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Switch Between Light/Dark Themes (Priority: P3)

**Goal**: User using the Docusaurus site in either light or dark theme expects the chat widget to adapt to the current theme consistently

**Independent Test**: Toggle between light/dark themes and verify the chat widget adapts appropriately

### Implementation for User Story 3

- [x] T028 [P] [US3] Implement theme-aware styling for light theme in ChatWidget.module.css
- [x] T029 [US3] Implement theme-aware styling for dark theme using [data-theme="dark"] selector
- [x] T030 [US3] Ensure proper contrast ratios in both light and dark themes
- [x] T031 [US3] Test theme switching functionality and visual consistency

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T032 [P] Test widget functionality across different browsers (Chrome, Firefox, Safari)
- [x] T033 Validate that no global Docusaurus CSS affects the widget styling
- [x] T034 Verify text contrast meets accessibility standards in both themes
- [x] T035 [P] Test mobile responsiveness on various screen sizes and orientations
- [x] T036 Ensure floating icon remains visible and accessible at all times
- [x] T037 Validate that input and send button remain functional in all scenarios
- [x] T038 Run accessibility checks on the widget UI
- [x] T039 Final validation against all acceptance criteria

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May build on US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May build on US1/US2 but should be independently testable

### Within Each User Story

- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch foundational tasks together:
Task: "Create base ChatWidget.tsx file with proper React component structure"
Task: "Create dedicated CSS file for widget styling"

# Launch styling tasks together:
Task: "Implement fixed bottom-right positioning for floating icon"
Task: "Set panel dimensions: width 360-420px, height 520-640px for desktop"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [US1], [US2], [US3] labels map tasks to specific user stories for traceability
- Each user story should be independently completable and testable
- Verify functionality after each task or logical group
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence