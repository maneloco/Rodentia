import sqlite3
from typing import List
from src.application.ports.repository_port import RepositoryPort
from src.domain.models.message import Message

class SQLiteRepositoryAdapter(RepositoryPort):
    """
    SQLite adapter for local persistence.
    """
    def __init__(self, db_path: str = "rodentia.db"):
        self.db_path = db_path
        self._init_db()

    def _init_db(self) -> None:
        connection = sqlite3.connect(self.db_path)
        cursor = connection.cursor()

        sql = """CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            sender_name TEXT NOT NULL,
            content BLOB NOT NULL,
            is_media INTEGER,
            timestamp TEXT NOT NULL
        );"""

        cursor.execute(sql)
        connection.commit()
        connection.close()

    def save_message(self, message: Message) -> None:
        connection = sqlite3.connect(self.db_path)
        cursor = connection.cursor()

        sender_name = message.sender_name
        content = message.content
        is_media = 1 if message.is_media else 0
        timestamp = message.timestamp
        
        sql = "INSERT INTO messages (sender_name, content, is_media, timestamp) VALUES (?, ?, ?, ?);"
        cursor.execute(sql, (sender_name, content, is_media, timestamp))

        connection.commit()
        connection.close()

    def get_all_messages(self) -> List[Message]:
        connection = sqlite3.connect(self.db_path)
        cursor = connection.cursor()

        sql = "SELECT * from messages ORDER BY timestamp ASC;"

        cursor.execute(sql)

        messages = cursor.fetchall()
        
        result = list()

        for message in messages:
            sender_name = message[1]
            content = message[2]
            is_media = bool(message[3])
            timestamp = message[4]

            result.append(Message(sender_name, content, is_media, timestamp))
        
        connection.close()
        return result

