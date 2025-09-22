import os
import sqlite3
import pytest
from datetime import date
from app.models.expense import Expense
from app.repositories.expense_repository import ExpenseRepository


@pytest.fixture
def repo(tmp_path):
    """Repozytorium testowe z osobną bazą SQLite."""
    db_path = tmp_path / "test_expenses.db"
    return ExpenseRepository(str(db_path))


# --- Test Case 34
def test_add_valid_expense(repo):
    exp = Expense(category_id=1, amount=100.0,
                  description="Jedzenie", expense_date="2025-01-01")
    repo.add_expense(exp)
    all_expenses = repo.get_all_expenses()
    assert len(all_expenses) == 1
    assert all_expenses[0].amount == 100.0
    assert exp.expense_id is not None


# --- Test Case 35
def test_add_minimal_expense(repo):
    exp = Expense(category_id=1, amount=0.01,
                  description="", expense_date="2025-01-01")
    repo.add_expense(exp)
    all_expenses = repo.get_all_expenses()
    assert len(all_expenses) == 1
    assert all_expenses[0].amount == 0.01


# --- Test Case 36
def test_add_invalid_category_id(repo):
    exp = Expense(category_id=-1, amount=50,
                  description="Błąd", expense_date="2025-01-01")
    with pytest.raises(sqlite3.IntegrityError):
        repo.add_expense(exp)


# --- Test Case 37
def test_get_all_expenses_empty(repo):
    assert repo.get_all_expenses() == []


# --- Test Case 38
def test_get_all_expenses_two(repo):
    e1 = Expense(category_id=1, amount=10,
                 description="A", expense_date="2025-01-01")
    e2 = Expense(category_id=2, amount=20,
                 description="B", expense_date="2025-01-02")
    repo.add_expense(e1)
    repo.add_expense(e2)
    all_expenses = repo.get_all_expenses()
    assert len(all_expenses) == 2


# --- Test Case 39
def test_get_expenses_by_category_existing(repo):
    e1 = Expense(category_id=1, amount=10, description="A", expense_date="2025-01-01")
    e2 = Expense(category_id=1, amount=20, description="B", expense_date="2025-01-02")
    repo.add_expense(e1)
    repo.add_expense(e2)
    expenses = repo.get_expenses_by_category(1)
    assert len(expenses) == 2


# --- Test Case 40
def test_get_expenses_by_category_none(repo):
    assert repo.get_expenses_by_category(99) == []


# --- Test Case 41
def test_get_expenses_by_date_range_existing(repo):
    e1 = Expense(category_id=1, amount=10, description="A", expense_date="2025-01-05")
    e2 = Expense(category_id=1, amount=20, description="B", expense_date="2025-01-10")
    repo.add_expense(e1)
    repo.add_expense(e2)
    expenses = repo.get_expenses_by_date_range("2025-01-01", "2025-01-31")
    assert len(expenses) == 2


# --- Test Case 42
def test_get_expenses_by_date_range_none(repo):
    assert repo.get_expenses_by_date_range("2024-01-01", "2024-01-31") == []


# --- Test Case 43
def test_get_expenses_by_date_range_border_date(repo):
    e1 = Expense(category_id=1, amount=50,
                 description="Granica", expense_date="2025-01-01")
    repo.add_expense(e1)
    expenses = repo.get_expenses_by_date_range("2025-01-01", "2025-01-01")
    assert len(expenses) == 1
    assert expenses[0].description == "Granica"


# --- Test Case 44
def test_delete_existing_expense(repo):
    e1 = Expense(category_id=1, amount=10, description="X", expense_date="2025-01-01")
    repo.add_expense(e1)
    repo.delete_expense(e1.expense_id)
    assert repo.get_all_expenses() == []


# --- Test Case 45
def test_delete_nonexistent_expense(repo):
    repo.delete_expense(999)  # brak wyjątku
    assert repo.get_all_expenses() == []


# --- Test Case 46
def test_archive_expenses_moves_records(repo, tmp_path, monkeypatch):
    # mock ścieżki archiwum
    monkeypatch.setattr("app.repositories.expense_repository.DB_PATH_ARCH", str(tmp_path))

    e1 = Expense(category_id=1, amount=10, description="A", expense_date="2025-01-05")
    e2 = Expense(category_id=1, amount=20, description="B", expense_date="2025-01-06")
    e3 = Expense(category_id=1, amount=30, description="C", expense_date="2025-01-07")
    for e in (e1, e2, e3):
        repo.add_expense(e)

    count = repo.archive_expenses(date(2025, 1, 1), date(2025, 1, 31))
    assert count == 3
    assert repo.get_all_expenses() == []

    # sprawdź w archiwum
    archive_db = tmp_path / "archive_20250101_20250131.db"
    assert archive_db.exists()
    with sqlite3.connect(archive_db) as conn:
        cur = conn.cursor()
        cur.execute("SELECT COUNT(*) FROM expenses")
        assert cur.fetchone()[0] == 3


# --- Test Case 47
def test_archive_no_expenses_returns_zero(repo, tmp_path, monkeypatch):
    monkeypatch.setattr("app.repositories.expense_repository.DB_PATH_ARCH", str(tmp_path))
    count = repo.archive_expenses(date(2024, 1, 1), date(2024, 1, 31))
    assert count == 0
    assert not any(f.name.startswith("archive") for f in tmp_path.iterdir())


# --- Test Case 48
def test_archive_custom_filename(repo, tmp_path, monkeypatch):
    monkeypatch.setattr("app.repositories.expense_repository.DB_PATH_ARCH", str(tmp_path))
    e1 = Expense(category_id=1, amount=10, description="X", expense_date="2025-01-05")
    e2 = Expense(category_id=1, amount=20, description="Y", expense_date="2025-01-06")
    repo.add_expense(e1)
    repo.add_expense(e2)

    repo.archive_expenses(date(2025, 1, 1), date(2025, 1, 31), archive_db_name="custom_archive")
    archive_db = tmp_path / "custom_archive.db"
    assert archive_db.exists()


# --- Test Case 49
def test_archive_overwrites_existing_file(repo, tmp_path, monkeypatch):
    monkeypatch.setattr("app.repositories.expense_repository.DB_PATH_ARCH", str(tmp_path))

    # utwórz plik archiwum na start
    archive_db = tmp_path / "archive_20250101_20250131.db"
    with open(archive_db, "w") as f:
        f.write("stare dane")

    e1 = Expense(category_id=1, amount=10, description="X", expense_date="2025-01-05")
    repo.add_expense(e1)

    repo.archive_expenses(date(2025, 1, 1), date(2025, 1, 31))
    assert archive_db.exists()
    # plik został nadpisany – zawiera tabelę expenses
    with sqlite3.connect(archive_db) as conn:
        cur = conn.cursor()
        cur.execute("SELECT COUNT(*) FROM expenses")
        assert cur.fetchone()[0] == 1
