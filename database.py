import sqlite3
from contextlib import closing

from config import DATA_DIR, DATABASE_PATH


def initialize_database():

    DATA_DIR.mkdir(parents=True, exist_ok=True)

    with closing(sqlite3.connect(DATABASE_PATH)) as connection:

        connection.execute("""
            CREATE TABLE IF NOT EXISTS documents (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                filename TEXT NOT NULL,
                file_type TEXT,
                status TEXT DEFAULT 'pending',
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        """)

        connection.commit()


def get_database_status():

    with closing(sqlite3.connect(DATABASE_PATH)) as connection:

        connection.execute("SELECT 1")

        cursor = connection.execute(
            "SELECT COUNT(*) FROM documents"
        )

        document_count = cursor.fetchone()[0]

        return {
            "status": "connected",
            "documents": document_count
        }