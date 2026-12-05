from contextlib import closing
from app.database import get_connection


def create_message(conversation_id: int, role: str, content: str) -> int:
    with closing(get_connection()) as conn:
        cursor = conn.execute(
            """
            INSERT INTO messages (conversation_id, role, content)
            VALUES (?, ?, ?)
            """,
            (conversation_id, role, content)
        )
        conn.commit()

        return cursor.lastrowid

def get_messages(conversation_id: int):
    with closing(get_connection()) as conn:
        cursor = conn.execute(
            """
            SELECT * FROM messages
            WHERE conversation_id = ?
            ORDER BY message_id ASC
            """,
            (conversation_id,)
        )

        return cursor.fetchall()