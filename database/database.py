
import sqlite3
import os

DB_PATH = os.path.join(
    os.path.dirname(__file__),
    "creatorflow.db"
)


def create_table():
    conn = sqlite3.connect(DB_PATH)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS content_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            topic TEXT,
            platform TEXT,
            research TEXT,
            strategy TEXT,
            content TEXT,
            review TEXT,
            approval_status TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()


def save_content(
    topic,
    platform,
    research,
    strategy,
    content,
    review,
    approval_status
):
    conn = sqlite3.connect(DB_PATH)

    conn.execute("""
        INSERT INTO content_history (
            topic, platform, research, strategy,
            content, review, approval_status
        )
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        topic, platform, research, strategy,
        content, review, approval_status
    ))

    conn.commit()
    conn.close()
