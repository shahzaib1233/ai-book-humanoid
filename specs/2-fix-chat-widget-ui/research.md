# Research: Fix Chat Widget UI Styling

## Overview
This research addresses the styling issues in the floating chatbot widget on the Docusaurus site. The core problem is that Docusaurus/global CSS is overriding the widget styles, causing improper sizing, positioning, and text visibility.

## Decision: CSS Isolation Strategy
**Rationale**: To prevent Docusaurus/global CSS from overriding the widget styles, we'll implement a unique root container with comprehensive CSS resets and scoped styles. This approach ensures complete isolation from external styles.

**Alternatives considered**:
1. CSS Modules - Provides local scoping but may still be affected by global resets
2. CSS-in-JS - Provides stronger isolation but adds complexity
3. Shadow DOM - Provides strongest isolation but may have compatibility issues
4. Unique root class with resets (selected) - Provides good isolation with broad compatibility

## Decision: Component Structure
**Rationale**: The chat widget will be implemented as a React component with a dedicated root container (.tbChatRoot) to encapsulate all styling and prevent external CSS interference.

## Decision: Positioning Strategy
**Rationale**: Fixed positioning with proper z-index will ensure the floating icon stays visible and the popup panel appears in the correct location without affecting page layout.

## Decision: Responsive Design Approach
**Rationale**: Using CSS media queries and viewport units (vw/vh) will ensure the widget adapts properly to different screen sizes while maintaining usability.

## Technical Implementation Plan
1. Identify existing chat widget component files
2. Wrap entire widget UI in a unique root container (.tbChatRoot)
3. Create dedicated CSS file with all rules scoped under .tbChatRoot
4. Implement CSS reset inside the root container to neutralize global styles
5. Apply proper positioning, sizing, and layout properties
6. Ensure theme consistency for light/dark modes
7. Test across different devices and screen sizes