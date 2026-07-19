"""
db.py
-----
Tiny SQLite wrapper for storing user check-in entries (text, predicted
mood, sentiment score, timestamp). Uses only the Python standard
library (sqlite3) so no extra dependency is required.
"""

import sqlite3
import os
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, "data", "wellness.db")


def get_connection():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_connection()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS entries (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            text TEXT NOT NULL,
            mood TEXT NOT NULL,
            confidence REAL NOT NULL,
            sentiment_score REAL NOT NULL,
            created_at TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()


def add_entry(username, text, mood, confidence, sentiment_score):
    conn = get_connection()
    conn.execute(
        """INSERT INTO entries (username, text, mood, confidence, sentiment_score, created_at)
           VALUES (?, ?, ?, ?, ?, ?)""",
        (username, text, mood, confidence, sentiment_score, datetime.utcnow().isoformat()),
    )
    conn.commit()
    conn.close()


def get_entries(username, limit=100):
    conn = get_connection()
    rows = conn.execute(
        """SELECT * FROM entries WHERE username = ? ORDER BY created_at DESC LIMIT ?""",
        (username, limit),
    ).fetchall()
    conn.close()
    return [dict(row) for row in rows]
