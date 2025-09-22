import sqlite3
from typing import List, Optional
from datetime import date
import os

from app.models.expense import Expense
from app.config import DB_PATH_ARCH


class ExpenseRepository:
    """
    Repozytorium odpowiedzialne za operacje CRUD na wydatkach w bazie danych.
    """

    def __init__(self, db_path: str):
        """
        Inicjalizacja repozytorium.

        Args:
            db_path (str): ścieżka do pliku bazy SQLite.
        """
        self.db_path = db_path
        self._create_table()

    def _connect(self):
        """Tworzy i zwraca połączenie do bazy danych."""
        return sqlite3.connect(self.db_path)

    def _create_table(self):
        """Tworzy tabelę expenses w bazie, jeśli nie istnieje."""
        with self._connect() as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS expenses (
                    expense_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    category_id INTEGER NOT NULL CHECK(category_id > 0),
                    amount REAL NOT NULL,
                    description TEXT,
                    expense_date DATE NOT NULL
                )
                """
            )
            conn.commit()

    # -------------------------
    # CRUD
    # -------------------------

    def add_expense(self, expense: Expense) -> None:
        """Dodaje nowy wydatek do bazy."""
        with self._connect() as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                INSERT INTO expenses (category_id, amount, description,
                expense_date)
                VALUES (?, ?, ?, ?)
                """,
                (expense.category_id, expense.amount,
                 expense.description, expense.expense_date),
            )
            conn.commit()
            expense.expense_id = cursor.lastrowid

    def get_all_expenses(self) -> List[Expense]:
        """Pobiera wszystkie wydatki z bazy."""
        with self._connect() as conn:
            cursor = conn.cursor()
            cursor.execute(
                "SELECT expense_id, category_id, amount, description,"
                "expense_date FROM expenses"
            )
            rows = cursor.fetchall()
            return [
                Expense(
                    expense_id=row[0],
                    category_id=row[1],
                    amount=row[2],
                    description=row[3],
                    expense_date=row[4],
                )
                for row in rows
            ]

    def get_expenses_by_category(self,
                                 category_id: int) -> List[Expense]:
        """Pobiera wydatki dla danej kategorii."""
        with self._connect() as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                SELECT expense_id, category_id, amount,description, 
                expense_date
                FROM expenses
                WHERE category_id = ?
                """,
                (category_id,),
            )
            rows = cursor.fetchall()
            return [
                Expense(
                    expense_id=row[0],
                    category_id=row[1],
                    amount=row[2],
                    description=row[3],
                    expense_date=row[4],
                )
                for row in rows
            ]

    def get_expenses_by_date_range(self, start_date: date,
                                   end_date: date) -> List[Expense]:
        """Pobiera wydatki w podanym przedziale dat."""
        with self._connect() as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                SELECT expense_id, category_id, amount, description, 
                expense_date
                FROM expenses
                WHERE expense_date BETWEEN ? AND ?
                """,
                (start_date, end_date),
            )
            rows = cursor.fetchall()
            return [
                Expense(
                    expense_id=row[0],
                    category_id=row[1],
                    amount=row[2],
                    description=row[3],
                    expense_date=row[4],
                )
                for row in rows
            ]

    def delete_expense(self, expense_id: int) -> None:
        """Usuwa wydatek o podanym ID."""
        with self._connect() as conn:
            cursor = conn.cursor()
            cursor.execute(
                "DELETE FROM expenses WHERE expense_id = ?",
                (expense_id,),
            )
            conn.commit()

    # -------------------------
    # Archiwizacja
    # -------------------------

    def archive_expenses(
        self,
        start_date: date,
        end_date: date,
        archive_db_name: Optional[str] = None,
    ) -> int:
        """
        Archiwizuje wydatki z podanego przedziału dat do nowej bazy SQLite
        i usuwa je z głównej bazy.

        Args:
            start_date (date): początek przedziału do archiwizacji.
            end_date (date): koniec przedziału do archiwizacji.
            archive_db_name (str, opcjonalnie): nazwa pliku archiwum.
            Jeśli None, użyje domyślnej nazwy 'archive_YYYYMMDD_YYYYMMDD.db'.

        Returns:
            int: liczba przeniesionych rekordów.
        """
        if archive_db_name is None:
            archive_db_name = f"archive_{start_date.strftime('%Y%m%d')}_{
            end_date.strftime('%Y%m%d')}.db"
        else:
            archive_db_name = f"{archive_db_name}.db"

        archive_db_name = os.path.join(DB_PATH_ARCH, archive_db_name)

        expenses_to_archive = self.get_expenses_by_date_range(start_date,
                                                              end_date)
        if not expenses_to_archive:
            return 0

        # Nadpisz istniejący plik archiwum
        if os.path.exists(archive_db_name):
            os.remove(archive_db_name)

        with (sqlite3.connect(archive_db_name) as archive_conn,
              self._connect() as main_conn):
            archive_cursor = archive_conn.cursor()
            main_cursor = main_conn.cursor()

            archive_cursor.execute(
                """
                CREATE TABLE expenses (
                    expense_id INTEGER PRIMARY KEY,
                    category_id INTEGER NOT NULL,
                    amount REAL NOT NULL,
                    description TEXT,
                    expense_date DATE NOT NULL
                )
                """
            )

            for expense in expenses_to_archive:
                archive_cursor.execute(
                    """
                    INSERT INTO expenses (expense_id, category_id, amount, 
                    description, expense_date)
                    VALUES (?, ?, ?, ?, ?)
                    """,
                    (
                        expense.expense_id,
                        expense.category_id,
                        expense.amount,
                        expense.description,
                        expense.expense_date,
                    ),
                )

            archive_conn.commit()

            # Usuń przeniesione rekordy z głównej bazy
            main_cursor.execute(
                "DELETE FROM expenses WHERE expense_date BETWEEN ? AND ?",
                (start_date, end_date),
            )
            main_conn.commit()

        return len(expenses_to_archive)
