import sqlite3
from typing import List, Optional


class MenuModel:
    def __init__(self, conn: sqlite3.Connection):
        self.conn = conn

    def get_all(self) -> List[dict]:
        rows = self.conn.execute(
            "SELECT * FROM menu_items WHERE available = 1 ORDER BY category, name"
        ).fetchall()
        return [dict(r) for r in rows]

    def get_by_category(self, category: str) -> List[dict]:
        rows = self.conn.execute(
            "SELECT * FROM menu_items WHERE category = ? AND available = 1 ORDER BY name",
            (category,),
        ).fetchall()
        return [dict(r) for r in rows]

    def get_by_id(self, item_id: int) -> Optional[dict]:
        row = self.conn.execute(
            "SELECT * FROM menu_items WHERE id = ?", (item_id,)
        ).fetchone()
        return dict(row) if row else None

    def get_categories(self) -> List[str]:
        rows = self.conn.execute(
            "SELECT DISTINCT category FROM menu_items WHERE available = 1 ORDER BY category"
        ).fetchall()
        return [r["category"] for r in rows]
