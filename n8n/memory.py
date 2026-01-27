import sqlite3
from pathlib import Path

DB_PATH = Path("memory.db")

class MemoryStore:
    def __init__(self):
        self.conn = sqlite3.connect(DB_PATH, check_same_thread=False)
        self._init_db()

    def _init_db(self):
        cur = self.conn.cursor()
        cur.execute("""
            CREATE TABLE IF NOT EXISTS memory (
                user_id TEXT PRIMARY KEY,
                history TEXT
            )
        """)
        self.conn.commit()

    def get(self, user_id: str) -> str:
        cur = self.conn.cursor()
        cur.execute("SELECT history FROM memory WHERE user_id=?", (user_id,))
        row = cur.fetchone()
        return row[0] if row else ""

    def append(self, user_id: str, user_msg: str, bot_msg: str):
        history = self.get(user_id)
        history += f"\nUser: {user_msg}\nBot: {bot_msg}\n"

        cur = self.conn.cursor()
        cur.execute(
            "INSERT OR REPLACE INTO memory (user_id, history) VALUES (?, ?)",
            (user_id, history),
        )
        self.conn.commit()
