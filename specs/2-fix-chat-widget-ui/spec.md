# Feature Specification: Fix Chat Widget UI Styling

**Feature Branch**: `2-fix-chat-widget-ui`
**Created**: 2025-12-22
**Status**: Draft
**Input**: User description: "Task: Fix ONLY the frontend UI styling of the floating chatbot widget (Docusaurus site). Do NOT touch backend APIs, backend code, server, database, or env keys.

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
  d) prevents Docusaurus/global styles from breaking the widget"

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Access Chat Widget (Priority: P1)

A user browsing the Docusaurus site sees a floating chat icon in the bottom-right corner and clicks it to open the chat widget. The widget should appear as a properly sized floating panel with clear, readable text and functional input controls.

**Why this priority**: This is the core functionality that enables user interaction with the chat widget. Without this working properly, users cannot engage with the chat feature.

**Independent Test**: Can be fully tested by clicking the floating chat icon and verifying the panel appears with correct dimensions, styling, and readable text content.

**Acceptance Scenarios**:

1. **Given** user is viewing the Docusaurus site, **When** user clicks the floating chat icon, **Then** a properly styled chat panel appears in the bottom-right area with correct dimensions
2. **Given** chat panel is open, **When** user views the text content, **Then** all text should be clearly visible with high contrast against the background
3. **Given** chat panel is open, **When** user examines the input and send button, **Then** these elements should be properly styled and positioned in the footer

---

### User Story 2 - Use Chat Interface on Different Devices (Priority: P2)

A user accesses the chat widget on different devices (desktop, tablet, mobile) and expects consistent behavior and styling that adapts appropriately to screen size.

**Why this priority**: Ensures accessibility across all device types, which is critical for user experience and reach.

**Independent Test**: Can be tested by opening the chat widget on various screen sizes and verifying responsive behavior maintains usability.

**Acceptance Scenarios**:

1. **Given** user is on a mobile device, **When** user opens the chat widget, **Then** the panel should scale to max-width 92vw and max-height 80vh while maintaining usability
2. **Given** user is on a desktop device, **When** user opens the chat widget, **Then** the panel should maintain dimensions between 360-420px wide and 520-640px tall

---

### User Story 3 - Switch Between Light/Dark Themes (Priority: P3)

A user using the Docusaurus site in either light or dark theme expects the chat widget to adapt to the current theme consistently.

**Why this priority**: Enhances user experience by maintaining visual consistency with the overall site theme.

**Independent Test**: Can be tested by toggling between light/dark themes and verifying the chat widget adapts appropriately.

**Acceptance Scenarios**:

1. **Given** site is in light theme, **When** user opens the chat widget, **Then** the widget should display with appropriate colors for light theme
2. **Given** site is in dark theme, **When** user opens the chat widget, **Then** the widget should display with appropriate colors for dark theme

---

### Edge Cases

- What happens when the browser window is resized while the chat panel is open?
- How does the system handle extremely small screens (smartphones in landscape mode)?
- What occurs when multiple modal elements are present on the page?
- How does the widget behave when the page has unusual CSS that might conflict?

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: The floating chat icon MUST remain fixed in the bottom-right corner of the viewport at all times
- **FR-002**: The chat panel MUST open with fixed positioning anchored bottom-right (right: 24px, bottom: 90px)
- **FR-003**: The chat panel MUST have width between 360-420px on desktop and max-width of 92vw on mobile
- **FR-004**: The chat panel MUST have height between 520-640px on desktop and max-height of 80vh
- **FR-005**: The chat panel MUST have border-radius between 16-20px and appropriate box-shadow
- **FR-006**: The chat panel MUST have z-index >= 9999 to appear above other content
- **FR-007**: The panel layout MUST be flex column with header, scrollable body, and fixed footer
- **FR-008**: The widget MUST prevent Docusaurus/global CSS from overriding its styles
- **FR-009**: The widget MUST wrap all content in a unique root container (e.g., .tbChatRoot)
- **FR-010**: The widget MUST apply CSS resets inside the root container to prevent style conflicts
- **FR-011**: The widget MUST ensure text opacity is forced to 1 with explicit text color and background
- **FR-012**: The widget MUST maintain responsive behavior on mobile with max-width 92vw and max-height 75-85vh
- **FR-013**: The widget MUST maintain proper padding to keep input visible and usable on all devices
- **FR-014**: The widget MUST maintain consistent styling in both light and dark themes
- **FR-015**: The widget MUST not interfere with backend APIs, server, database, or environment configurations

### Key Entities *(include if feature involves data)*

- **Chat Widget**: The floating UI component containing the chat interface with fixed positioning and responsive sizing
- **Widget Container**: The unique root element (.tbChatRoot) that isolates the widget from global CSS styles
- **Chat Panel**: The visible panel that appears when the floating icon is clicked, with header, body, and footer sections

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Users can successfully open the chat widget and see properly styled content with high contrast text (95% success rate in testing)
- **SC-002**: The chat widget maintains correct dimensions across desktop (360-420px width, 520-640px height) and mobile (92vw max-width, 80vh max-height) devices
- **SC-003**: The chat widget remains isolated from Docusaurus/global CSS styles, with no style bleeding or overrides affecting appearance
- **SC-004**: The floating chat icon remains visible and accessible in the bottom-right corner at all times (100% availability)
- **SC-005**: The widget functions properly across light/dark themes and different screen sizes (tested on 3+ device types)
- **SC-006**: Input and send button remain properly styled and functional in the footer section of the panel (100% functionality)