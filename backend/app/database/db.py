"""
Database operations for chat history management
"""
import sqlite3
import json
from typing import List, Dict, Optional
from datetime import datetime
import logging
from contextlib import contextmanager

logger = logging.getLogger(__name__)

DATABASE_PATH = "chat_history.db"

@contextmanager
def get_db_connection():
    """Context manager for database connections"""
    conn = sqlite3.connect(DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
    finally:
        conn.close()

def init_db():
    """Initialize database tables"""
    try:
        with get_db_connection() as conn:
            cursor = conn.cursor()
            
            # Chat sessions table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS chat_sessions (
                    session_id TEXT PRIMARY KEY,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    last_activity TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    user_agent TEXT,
                    ip_address TEXT,
                    metadata TEXT
                )
            """)
            
            # Chat messages table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS chat_messages (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    session_id TEXT NOT NULL,
                    role TEXT NOT NULL,
                    content TEXT NOT NULL,
                    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    tokens_used INTEGER DEFAULT 0,
                    FOREIGN KEY (session_id) REFERENCES chat_sessions(session_id)
                )
            """)
            
            # Create indexes
            cursor.execute("""
                CREATE INDEX IF NOT EXISTS idx_session_timestamp 
                ON chat_messages(session_id, timestamp)
            """)
            
            cursor.execute("""
                CREATE INDEX IF NOT EXISTS idx_sessions_activity 
                ON chat_sessions(last_activity)
            """)
            
            conn.commit()
            logger.info("Database initialized successfully")
            
    except Exception as e:
        logger.error(f"Error initializing database: {str(e)}")

def create_session(session_id: str, ip_address: str = None, user_agent: str = None) -> bool:
    """Create a new chat session"""
    try:
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                INSERT OR IGNORE INTO chat_sessions 
                (session_id, ip_address, user_agent, metadata) 
                VALUES (?, ?, ?, ?)
            """, (session_id, ip_address, user_agent, json.dumps({})))
            conn.commit()
            return True
    except Exception as e:
        logger.error(f"Error creating session: {str(e)}")
        return False

def save_chat(session_id: str, user_message: str, bot_response: str, tokens_used: int = 0):
    """Save chat message to database"""
    try:
        with get_db_connection() as conn:
            cursor = conn.cursor()
            
            # Update session last activity
            cursor.execute("""
                UPDATE chat_sessions 
                SET last_activity = CURRENT_TIMESTAMP 
                WHERE session_id = ?
            """, (session_id,))
            
            # Save user message
            cursor.execute("""
                INSERT INTO chat_messages (session_id, role, content, tokens_used)
                VALUES (?, ?, ?, ?)
            """, (session_id, 'user', user_message, 0))
            
            # Save bot response
            cursor.execute("""
                INSERT INTO chat_messages (session_id, role, content, tokens_used)
                VALUES (?, ?, ?, ?)
            """, (session_id, 'assistant', bot_response, tokens_used))
            
            conn.commit()
            logger.debug(f"Chat saved for session: {session_id}")
            
    except Exception as e:
        logger.error(f"Error saving chat: {str(e)}")

def get_chat_history(session_id: str, limit: int = 50) -> List[Dict]:
    """Retrieve chat history for a session"""
    try:
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT role, content, timestamp 
                FROM chat_messages 
                WHERE session_id = ? 
                ORDER BY timestamp ASC
                LIMIT ?
            """, (session_id, limit))
            
            rows = cursor.fetchall()
            
            history = []
            for row in rows:
                history.append({
                    "role": row["role"],
                    "content": row["content"],
                    "timestamp": row["timestamp"]
                })
            
            return history
            
    except Exception as e:
        logger.error(f"Error retrieving chat history: {str(e)}")
        return []

def get_session(session_id: str) -> Optional[Dict]:
    """Get session information"""
    try:
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT * FROM chat_sessions WHERE session_id = ?
            """, (session_id,))
            
            row = cursor.fetchone()
            if row:
                return {
                    "session_id": row["session_id"],
                    "created_at": row["created_at"],
                    "last_activity": row["last_activity"],
                    "ip_address": row["ip_address"],
                    "user_agent": row["user_agent"],
                    "metadata": json.loads(row["metadata"]) if row["metadata"] else {}
                }
            return None
            
    except Exception as e:
        logger.error(f"Error retrieving session: {str(e)}")
        return None

def delete_old_sessions(days: int = 30):
    """Delete sessions older than specified days"""
    try:
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                DELETE FROM chat_sessions 
                WHERE last_activity < datetime('now', ?)
            """, (f'-{days} days',))
            
            deleted = cursor.rowcount
            conn.commit()
            logger.info(f"Deleted {deleted} old sessions")
            
    except Exception as e:
        logger.error(f"Error deleting old sessions: {str(e)}")

def get_session_stats() -> Dict:
    """Get database statistics"""
    try:
        with get_db_connection() as conn:
            cursor = conn.cursor()
            
            # Total sessions
            cursor.execute("SELECT COUNT(*) FROM chat_sessions")
            total_sessions = cursor.fetchone()[0]
            
            # Total messages
            cursor.execute("SELECT COUNT(*) FROM chat_messages")
            total_messages = cursor.fetchone()[0]
            
            # Active today
            cursor.execute("""
                SELECT COUNT(*) FROM chat_sessions 
                WHERE last_activity > datetime('now', '-1 day')
            """)
            active_today = cursor.fetchone()[0]
            
            return {
                "total_sessions": total_sessions,
                "total_messages": total_messages,
                "active_today": active_today,
                "database_path": DATABASE_PATH
            }
            
    except Exception as e:
        logger.error(f"Error getting stats: {str(e)}")
        return {}