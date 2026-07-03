import sqlite3
import uuid
from datetime import datetime

def create_chat(title="New Chat"):
    chat_id = str(uuid.uuid4())

    conn = sqlite3.connect("chatbot.db")
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO chats (chat_id, title, created_at)
    VALUES (?, ?, ?)
    """, (
        chat_id,
        title,
        datetime.now().isoformat()
    ))

    conn.commit()
    conn.close()

    return chat_id
