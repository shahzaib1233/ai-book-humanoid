from typing import Dict, Any, List, Optional
from sqlalchemy.orm import Session
from app.db.models import ChatSession
from app.config import Config
from datetime import datetime, timedelta
import uuid
import json

class SessionService:
    """Service class to manage chat sessions and conversation history."""

    def __init__(self):
        self.session_expiry_days = Config.SESSION_EXPIRY_DAYS

    def get_or_create_session(self, session_id: Optional[str], user_id: Optional[str], db: Session) -> ChatSession:
        """Get existing session or create a new one."""
        if session_id:
            # Try to get existing session
            existing_session = db.query(ChatSession).filter(
                ChatSession.session_id == uuid.UUID(session_id)
            ).first()

            if existing_session:
                # Update the session's updated_at timestamp
                existing_session.updated_at = datetime.utcnow()
                db.commit()
                return existing_session

        # Create new session
        new_session_id = uuid.UUID(session_id) if session_id else uuid.uuid4()
        expires_at = datetime.utcnow() + timedelta(days=self.session_expiry_days)

        new_session = ChatSession(
            session_id=new_session_id,
            user_id=user_id,
            expires_at=expires_at,
            conversation_history=[]
        )

        db.add(new_session)
        db.commit()
        db.refresh(new_session)

        return new_session

    def add_conversation_turn(self, session: ChatSession, user_message: str, assistant_response: str, db: Session) -> ChatSession:
        """Add a conversation turn to the session history."""
        # Create conversation turn
        turn = {
            "user_message": user_message,
            "assistant_response": assistant_response,
            "timestamp": datetime.utcnow().isoformat()
        }

        # Add to conversation history
        if session.conversation_history is None:
            session.conversation_history = []

        session.conversation_history.append(turn)

        # Update the updated_at timestamp
        session.updated_at = datetime.utcnow()

        db.commit()
        return session

    def get_conversation_history(self, session: ChatSession) -> List[Dict[str, Any]]:
        """Get the conversation history for a session."""
        if session.conversation_history is None:
            return []
        return session.conversation_history

    def clear_expired_sessions(self, db: Session) -> int:
        """Remove expired sessions and return the count of deleted sessions."""
        expired_sessions = db.query(ChatSession).filter(
            ChatSession.expires_at < datetime.utcnow()
        ).all()

        deleted_count = 0
        for session in expired_sessions:
            db.delete(session)
            deleted_count += 1

        db.commit()
        return deleted_count

    def validate_session(self, session: ChatSession) -> bool:
        """Validate that the session is still active and not expired."""
        if session.expires_at and session.expires_at < datetime.utcnow():
            return False
        return True