import sqlite3
from app.models.category import Category

class CategoryRepository:
    """Repozytorium odpowiedzialne za operacje CRUD na kategoriach."""

    def __init__(self, db_path: str):
        self.db_path = db_path
        self.conn = sqlite3.connect(self.db_path)
        self._create_table()

    def _create_table(self):
        cursor = self.conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS categories (
                category_id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL UNIQUE
            )
        """)
        self.conn.commit()

    def add_category(self, name: str):
        cursor = self.conn.cursor()
        cursor.execute("INSERT INTO categories (name) VALUES (?)", (name,))
        self.conn.commit()

    def get_all_categories(self):
        cursor = self.conn.cursor()
        cursor.execute("SELECT category_id, name FROM categories")
        rows = cursor.fetchall()
        return [Category(category_id=r[0], name=r[1]) for r in rows]

    def get_category_by_id(self, category_id: int) -> Category | None:
        cursor = self.conn.cursor()
        cursor.execute(
            "SELECT category_id, name FROM categories WHERE "
            "category_id = ?",
            (category_id,)
        )
        row = cursor.fetchone()
        return Category(*row) if row else None

    def get_category_name(self, category_id: int) -> str:
        cursor = self.conn.cursor()
        cursor.execute("SELECT name FROM categories WHERE category_id = ?",
                       (category_id,))
        result = cursor.fetchone()
        return result[0] if result else "Nieznana kategoria"

    def get_category_id(self, name: str) -> int:
        cursor = self.conn.cursor()
        cursor.execute("SELECT category_id FROM categories WHERE name = ?",
                       (name,))
        result = cursor.fetchone()
        return result[0] if result else 0

    def delete_category(self, category_id: int, budget_repo=None,
                        expense_repo=None, delete_expenses=False):
        cursor = self.conn.cursor()

        if budget_repo:
            budget_repo.delete_budget(category_id)

        if expense_repo:
            if delete_expenses:
                cursor.execute("DELETE FROM expenses WHERE "
                               "category_id = ?", (category_id,))
            else:
                cursor.execute(
                    "UPDATE expenses SET category_id = ? WHERE "
                    "category_id = ?",
                    ("Uncategorized", category_id)
                )

        cursor.execute("DELETE FROM categories WHERE category_id = ?",
                       (category_id,))
        self.conn.commit()
