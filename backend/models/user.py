import sqlite3
from typing import Optional


class UserModel:
    def __init__(self, conn: sqlite3.Connection):
        self.conn = conn

    def find_by_email(self, email: str) -> Optional[dict]:
        row = self.conn.execute(
            "SELECT * FROM users WHERE email = ?", (email,)
        ).fetchone()
        return dict(row) if row else None

    def find_by_id(self, user_id: int) -> Optional[dict]:
        row = self.conn.execute(
            "SELECT id, name, email, created_at FROM users WHERE id = ?", (user_id,)
        ).fetchone()
        return dict(row) if row else None

    def create(self, name: str, email: str, password_hash: str) -> int:
        cursor = self.conn.execute(
            "INSERT INTO users (name, email, password_hash) VALUES (?, ?, ?)",
            (name, email, password_hash),
        )
        self.conn.commit()
        return cursor.lastrowid

    def email_exists(self, email: str) -> bool:
        row = self.conn.execute(
            "SELECT 1 FROM users WHERE email = ?", (email,)
        ).fetchone()
        return row is not None
