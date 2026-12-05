from contextlib import closing
from app.database import get_connection


def create_conversation() -> int:
    with closing(get_connection()) as conn:
        cursor = conn.execute(
            "INSERT INTO conversations DEFAULT VALUES"
        )
        conn.commit()

        return cursor.lastrowid

def get_conversation(conversation_id: int):
    with closing(get_connection()) as conn:
        cursor = conn.execute(
            "SELECT * FROM conversations WHERE conversation_id = ?",
            (conversation_id,)
        )

        return cursor.fetchone()

def get_conversations():
    with closing(get_connection()) as conn:
        cursor = conn.execute(
            "SELECT * FROM conversations ORDER BY created_at DESC"
        )

        return cursor.fetchall()