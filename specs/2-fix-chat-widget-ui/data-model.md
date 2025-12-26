# Data Model: Chat Widget Component

## Component Structure

### ChatWidget Component
- **Props**:
  - `isOpen`: boolean - Controls visibility of the chat panel
  - `onToggle`: function - Callback to handle open/close state changes
  - `initialMessages`: array - Initial message history to display
  - `onSendMessage`: function - Callback to handle message submission

### ChatPanel Sub-component
- **State**:
  - `messages`: array - List of chat messages with content, sender, timestamp
  - `inputValue`: string - Current value of the input field
  - `isLoading`: boolean - Whether the widget is waiting for a response

### FloatingButton Sub-component
- **State**:
  - `isVisible`: boolean - Whether the floating button is visible
  - `isPanelOpen`: boolean - Whether the chat panel is currently open

## UI Elements

### Root Container (.tbChatRoot)
- **Purpose**: Isolate widget styles from global CSS
- **Properties**: CSS reset, fixed positioning, z-index management

### Header Section
- **Elements**: Title, close button, minimize button
- **Functionality**: Panel title display, close/minimize controls

### Body Section
- **Elements**: Message list, scrollable container
- **Functionality**: Display chat history with scroll capability

### Footer Section
- **Elements**: Input field, send button
- **Functionality**: Message input and submission

## Styling Classes
- `.tbChatRoot` - Main container with CSS isolation
- `.tbChatPanel` - The floating panel element
- `.tbChatHeader` - Header section
- `.tbChatBody` - Message area
- `.tbChatFooter` - Input area
- `.tbFloatingButton` - The floating icon button