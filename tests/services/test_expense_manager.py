import pytest
import datetime
from unittest.mock import MagicMock
from app.models.expense import Expense
from app.services.expense_manager import sum_expenses, ExpenseManager


# --- Test Case 66 ---
def test_sum_expenses_normal():
    expenses = [
        Expense(amount=100.0, expense_date="2025-01-01", category_id=1),
        Expense(amount=50.5, expense_date="2025-01-02", category_id=1),
        Expense(amount=20.0, expense_date="2025-01-03", category_id=1),
    ]
    assert sum_expenses(expenses) == 170.5


# --- Test Case 67 ---
def test_sum_expenses_empty():
    assert sum_expenses([]) == 0.0


# --- Test Case 68 ---
def test_add_expense_calls_repo():
    repo = MagicMock()
    manager = ExpenseManager(repo, MagicMock())

    manager.add_expense(100.0, datetime.date(
        2025, 1, 10), 1, "Zakupy")

    repo.add_expense.assert_called_once()
    added_expense = repo.add_expense.call_args[0][0]
    assert added_expense.amount == 100.0
    assert added_expense.expense_date == datetime.date(2025, 1, 10)
    assert added_expense.category_id == 1
    assert added_expense.description == "Zakupy"


# --- Test Case 69 ---
def test_get_all_expenses_returns_list():
    repo = MagicMock()
    expected = [
        Expense(amount=10, expense_date="2025-01-01", category_id=1),
        Expense(amount=20, expense_date="2025-01-02", category_id=2),
    ]
    repo.get_all_expenses.return_value = expected
    manager = ExpenseManager(repo, MagicMock())

    result = manager.get_all_expenses()

    assert result == expected


# --- Test Case 70 ---
def test_delete_expense_calls_repo():
    repo = MagicMock()
    manager = ExpenseManager(repo, MagicMock())

    manager.delete_expense(42)

    repo.delete_expense.assert_called_once_with(42)


# --- Test Case 71 ---
def test_filter_expenses_by_date():
    repo = MagicMock()
    expenses = [
        Expense(amount=10, expense_date=datetime.date(2025, 1, 1),
                category_id=1),
        Expense(amount=20, expense_date=datetime.date(2025, 1, 15),
                category_id=1),
        Expense(amount=30, expense_date=datetime.date(2025, 2, 1),
                category_id=1),
    ]
    repo.get_all_expenses.return_value = expenses
    manager = ExpenseManager(repo, MagicMock())

    result = manager.filter_expenses(
        start_date=datetime.date(2025, 1, 10),
        end_date=datetime.date(2025, 1, 31)
    )

    assert len(result) == 1
    assert result[0].expense_date == datetime.date(2025, 1, 15)


# --- Test Case 72 ---
def test_filter_expenses_by_category():
    repo = MagicMock()
    expenses = [
        Expense(amount=10, expense_date="2025-01-01", category_id=1),
        Expense(amount=20, expense_date="2025-01-02", category_id=2),
        Expense(amount=30, expense_date="2025-01-03", category_id=1),
    ]
    repo.get_all_expenses.return_value = expenses
    manager = ExpenseManager(repo, MagicMock())

    result = manager.filter_expenses(category_id=1)

    assert all(e.category_id == 1 for e in result)
    assert len(result) == 2


# --- Test Case 73 ---
def test_filter_expenses_by_amount_range():
    repo = MagicMock()
    expenses = [
        Expense(amount=50.0, expense_date="2025-01-01", category_id=1),
        Expense(amount=100.0, expense_date="2025-01-02", category_id=1),
        Expense(amount=200.0, expense_date="2025-01-03", category_id=1),
    ]
    repo.get_all_expenses.return_value = expenses
    manager = ExpenseManager(repo, MagicMock())

    result = manager.filter_expenses(min_amount=60.0, max_amount=150.0)

    assert len(result) == 1
    assert result[0].amount == 100.0


# --- Test Case 74 ---
def test_filter_expenses_by_description_case_insensitive():
    repo = MagicMock()
    expenses = [
        Expense(amount=10, expense_date="2025-01-01", category_id=1,
                description="Zakupy spożywcze"),
        Expense(amount=20, expense_date="2025-01-02", category_id=1,
                description="Rachunek za prąd"),
    ]
    repo.get_all_expenses.return_value = expenses
    manager = ExpenseManager(repo, MagicMock())

    result = manager.filter_expenses(description_contains="ZAKUPY")

    assert len(result) == 1
    assert "Zakupy" in result[0].description


# --- Test Case 75 ---
def test_filter_expenses_multiple_criteria():
    repo = MagicMock()
    expenses = [
        Expense(amount=40, expense_date=datetime.date(2025, 1, 1),
                category_id=1, description="Mały wydatek"),
        Expense(amount=60, expense_date=datetime.date(2025, 1, 5),
                category_id=2, description="Większy wydatek"),
        Expense(amount=70, expense_date=datetime.date(2024, 12, 31),
                category_id=2, description="Stary wydatek"),
        Expense(amount=100, expense_date=datetime.date(2025, 1, 10),
                category_id=2, description="Duży wydatek"),
    ]
    repo.get_all_expenses.return_value = expenses
    manager = ExpenseManager(repo, MagicMock())

    result = manager.filter_expenses(
        start_date=datetime.date(2025, 1, 1),
        category_id=2,
        min_amount=50.0
    )

    assert all(
        e.category_id == 2 and e.amount >= 50.0 and e.expense_date >= datetime.date(
            2025, 1, 1)
        for e in result
    )
    assert len(result) == 2
