import React, { useState, useEffect } from 'react';
import Chatbot from './Chatbot';
import './FloatingChatButton.module.css';

const FloatingChatButton = () => {
  const [isChatOpen, setIsChatOpen] = useState(false);
  const [isChatMinimized, setIsChatMinimized] = useState(false);
  const [hasUnread, setHasUnread] = useState(false);
  const [selectedText, setSelectedText] = useState('');

  // Function to get selected text from the page
  const getSelectedText = () => {
    const selection = window.getSelection();
    const text = selection.toString().trim();
    return text;
  };

  // Function to handle text selection
  const handleTextSelection = () => {
    const selected = getSelectedText();
    if (selected.length > 0) {
      setSelectedText(selected);
      // Open the chat if it's not already open
      if (!isChatOpen) {
        setIsChatOpen(true);
        setIsChatMinimized(false);
      }
    }
  };

  // Add event listeners for text selection
  useEffect(() => {
    const handleMouseUp = () => {
      setTimeout(() => { // Allow time for selection to complete
        const selected = getSelectedText();
        if (selected.length > 0) {
          setSelectedText(selected);
        }
      }, 0);
    };

    document.addEventListener('mouseup', handleMouseUp);

    return () => {
      document.removeEventListener('mouseup', handleMouseUp);
    };
  }, []);

  const toggleChat = () => {
    if (isChatOpen && isChatMinimized) {
      // If chat is open but minimized, just expand it
      setIsChatMinimized(false);
    } else if (isChatOpen) {
      // If chat is open and expanded, close it
      setIsChatOpen(false);
      setIsChatMinimized(false);
    } else {
      // If chat is closed, open it
      setIsChatOpen(true);
      setIsChatMinimized(false);
      setHasUnread(false); // Clear unread status when opening
    }
  };

  const closeChat = () => {
    setIsChatOpen(false);
    setIsChatMinimized(false);
  };

  const handleChatMessage = () => {
    // Set unread status when a new message comes in
    if (!isChatOpen || isChatMinimized) {
      setHasUnread(true);
    }
  };

  return (
    <>
      {!isChatOpen && (
        <button
          className={`tb-floating-chat-btn ${hasUnread ? 'tb-unread' : ''}`}
          onClick={toggleChat}
          title="Open Textbook Assistant"
          aria-label="Open chat"
        >
          <svg
            width="24"
            height="24"
            viewBox="0 0 24 24"
            fill="none"
            xmlns="http://www.w3.org/2000/svg"
          >
            <path
              d="M21 15C21 15.5304 20.7893 16.0391 20.4142 16.4142C20.0391 16.7893 19.5304 17 19 17H17L12.5 21.5C12.3011 21.6989 12.0397 21.817 11.763 21.83C11.4862 21.843 11.2197 21.7499 11.0128 21.5728C10.8059 21.3957 10.6726 21.1485 10.6374 20.8811C10.6022 20.6138 10.6672 20.3455 10.82 20.13L12.87 17H5C4.46957 17 3.96086 16.7893 3.58579 16.4142C3.21071 16.0391 3 15.5304 3 15V5C3 4.46957 3.21071 3.96086 3.58579 3.58579C3.96086 3.21071 4.46957 3 5 3H19C19.5304 3 20.0391 3.21071 20.4142 3.58579C20.7893 3.96086 21 4.46957 21 5V15Z"
              stroke="white"
              strokeWidth="2"
              strokeLinecap="round"
              strokeLinejoin="round"
            />
            <path
              d="M9 10H15"
              stroke="white"
              strokeWidth="2"
              strokeLinecap="round"
              strokeLinejoin="round"
            />
            <path
              d="M9 14H15"
              stroke="white"
              strokeWidth="2"
              strokeLinecap="round"
              strokeLinejoin="round"
            />
          </svg>
          {hasUnread && <span className="tb-unread-dot"></span>}
        </button>
      )}

      {isChatOpen && (
        <Chatbot
          onClose={closeChat}
          isFloating={true}
          onMessage={handleChatMessage}
          selectedText={selectedText}
          onSelectedTextChange={setSelectedText}
        />
      )}
    </>
  );
};

export default FloatingChatButton;