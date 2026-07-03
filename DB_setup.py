import sqlite3
def initialSetup():
    conn = sqlite3.connect("chatbot.db")
    cursor = conn.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS documents (
        document_id TEXT PRIMARY KEY,
        name TEXT NOT NULL,
        upload_date TEXT,
        status TEXT
    )
    """)

    # Chats
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS chats (
        chat_id TEXT PRIMARY KEY,
        title TEXT,
        created_at TEXT
    )
    """)

    # Messages
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS messages (
        message_id TEXT PRIMARY KEY,
        chat_id TEXT NOT NULL,
        role TEXT NOT NULL,
        content TEXT NOT NULL,
        timestamp TEXT,
        FOREIGN KEY (chat_id) REFERENCES chats(chat_id)
    )
    """)

    # Chat ↔ Documents (many-to-many)
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS chat_documents (
        chat_id TEXT NOT NULL,
        document_id TEXT NOT NULL,
        PRIMARY KEY (chat_id, document_id),
        FOREIGN KEY (chat_id) REFERENCES chats(chat_id),
        FOREIGN KEY (document_id) REFERENCES documents(document_id)
    )
    """)
    conn.commit()
    conn.close()