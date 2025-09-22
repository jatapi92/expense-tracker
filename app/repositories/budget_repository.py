import sqlite3

from app.models.budget import Budget

class BudgetRepository:
    def __init__(self, db_path: str):
        self.db_path = db_path
        self.conn = sqlite3.connect(self.db_path)
        self._create_table()

    def _create_table(self):
        cursor = self.conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS budgets (
                budget_id INTEGER PRIMARY KEY AUTOINCREMENT,
                category_id INTEGER UNIQUE NOT NULL,
                limit_amount REAL NOT NULL
            )
        """)
        self.conn.commit()

    def add_budget(self, budget: Budget):
        cursor = self.conn.cursor()
        cursor.execute("""
            INSERT INTO budgets (category_id, limit_amount)
            VALUES (?, ?)
            ON CONFLICT(category_id) DO UPDATE SET 
            limit_amount=excluded.limit_amount
        """, (budget.category_id, budget.limit_amount))
        self.conn.commit()

        cursor.execute(
            "SELECT budget_id FROM budgets WHERE category_id = ?",
            (budget.category_id,)
        )
        budget.budget_id = cursor.fetchone()[0]

    def get_budget(self, category_id: int) -> Budget | None:
        cursor = self.conn.cursor()
        cursor.execute(
            "SELECT budget_id, category_id, limit_amount FROM "
            "budgets WHERE category_id=?",
            (category_id,)
        )
        row = cursor.fetchone()
        if row:
            return Budget(category_id=row[1], limit_amount=row[2],
                          budget_id=row[0])
        return None

    def get_all_budgets(self) -> list[Budget]:
        cursor = self.conn.cursor()
        cursor.execute("SELECT budget_id, category_id, limit_amount FROM"
                       " budgets")
        rows = cursor.fetchall()
        return [Budget(category_id=r[1], limit_amount=r[2], budget_id=r[0])
                for r in rows]

    def delete_budget(self, category_id: int):
        cursor = self.conn.cursor()
        cursor.execute("DELETE FROM budgets WHERE category_id = ?",
                       (category_id,))
        self.conn.commit()
