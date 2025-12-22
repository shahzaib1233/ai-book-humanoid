# Quickstart: Fix Chat Widget UI Styling

## Overview
This guide provides step-by-step instructions to fix the styling issues in the floating chatbot widget on the Docusaurus site by implementing CSS isolation and proper positioning.

## Prerequisites
- Node.js and npm installed
- Docusaurus project setup
- Access to the chat widget component files

## Step 1: Create the Unique Root Container
1. Locate the main chat widget component file
2. Wrap the entire widget UI in a div with class `tbChatRoot`
3. Ensure all child elements are contained within this wrapper

## Step 2: Create Dedicated CSS File
1. Create a new CSS file: `chat-widget.css`
2. Scope all widget styles under the `.tbChatRoot` selector
3. Include all existing widget styles within this scope

## Step 3: Implement CSS Reset
Add the following CSS reset inside the `.tbChatRoot` selector to neutralize global overrides:

```css
.tbChatRoot {
  all: initial; /* Reset all inherited styles */
  box-sizing: border-box;
  font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
  font-size: 14px;
  line-height: 1.4;
  color: #000; /* Default text color */
  background: #fff; /* Default background */
  opacity: 1 !important; /* Ensure full opacity */
}

.tbChatRoot *,
.tbChatRoot *::before,
.tbChatRoot *::after {
  box-sizing: inherit;
  all: unset; /* Reset inherited styles */
}
```

## Step 4: Fix Positioning and Sizing
Apply the following styles for proper positioning:

```css
.tbChatRoot .tbFloatingButton {
  position: fixed;
  bottom: 24px;
  right: 24px;
  z-index: 9999;
  display: flex;
  align-items: center;
  justify-content: center;
}

.tbChatRoot .tbChatPanel {
  position: fixed;
  bottom: 90px;
  right: 24px;
  width: 380px;
  height: 580px;
  max-width: 92vw;
  max-height: 80vh;
  border-radius: 18px;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.15);
  z-index: 9999;
  display: flex;
  flex-direction: column;
  background: white;
}
```

## Step 5: Implement Flex Column Layout
Ensure the panel has proper flex layout:

```css
.tbChatRoot .tbChatPanel {
  display: flex;
  flex-direction: column;
}

.tbChatRoot .tbChatHeader {
  flex: 0 0 auto;
  padding: 16px;
  border-bottom: 1px solid #e0e0e0;
}

.tbChatRoot .tbChatBody {
  flex: 1 1 auto;
  overflow-y: auto;
  padding: 16px;
}

.tbChatRoot .tbChatFooter {
  flex: 0 0 auto;
  padding: 16px;
  border-top: 1px solid #e0e0e0;
}
```

## Step 6: Ensure Theme Compatibility
Add styles that work with both light and dark themes:

```css
/* Light theme */
.tbChatRoot .tbChatPanel {
  background: white;
  color: #000;
}

/* Dark theme */
[data-theme="dark"] .tbChatRoot .tbChatPanel {
  background: #242526;
  color: #e4e5e6;
}

[data-theme="dark"] .tbChatRoot .tbChatHeader,
[data-theme="dark"] .tbChatRoot .tbChatFooter {
  border-color: #444;
}
```

## Step 7: Test Across Devices
1. Test on desktop with various screen sizes
2. Test on mobile devices (portrait and landscape)
3. Verify functionality in both light and dark themes
4. Confirm that global CSS doesn't affect the widget

## Verification
After implementation, verify:
- Floating icon stays in bottom-right corner
- Panel opens with correct dimensions (360-420px desktop, 92vw mobile)
- Text is clearly visible with high contrast
- Input and send button are properly styled
- Panel has proper flex layout (header, scrollable body, fixed footer)
- No global CSS overrides affecting the widget