import sqlite3
import json
from typing import List


class OrderModel:
    def __init__(self, conn: sqlite3.Connection):
        self.conn = conn

    def create(self, user_id: int, items: list, total: float) -> int:
        cursor = self.conn.execute(
            "INSERT INTO orders (user_id, items, total) VALUES (?, ?, ?)",
            (user_id, json.dumps(items), total),
        )
        self.conn.commit()
        return cursor.lastrowid

    def get_by_user(self, user_id: int) -> List[dict]:
        rows = self.conn.execute(
            "SELECT * FROM orders WHERE user_id = ? ORDER BY created_at DESC",
            (user_id,),
        ).fetchall()
        result = []
        for row in rows:
            o = dict(row)
            o["items"] = json.loads(o["items"])
            result.append(o)
        return result

    def get_by_id(self, order_id: int) -> dict | None:
        row = self.conn.execute(
            "SELECT * FROM orders WHERE id = ?", (order_id,)
        ).fetchone()
        if not row:
            return None
        o = dict(row)
        o["items"] = json.loads(o["items"])
        return o

    def update_status(self, order_id: int, status: str) -> bool:
        cursor = self.conn.execute(
            "UPDATE orders SET status = ? WHERE id = ?", (status, order_id)
        )
        self.conn.commit()
        return cursor.rowcount > 0
