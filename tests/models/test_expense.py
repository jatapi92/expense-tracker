import pytest
from datetime import date
from app.models.expense import Expense


# --- Test Case 7 ---
def test_expense_defaults():
    exp = Expense()
    assert exp.expense_id is None
    assert exp.category_id == 0
    assert exp.amount == 0.0
    assert exp.description == ""
    assert exp.expense_date is None


# --- Test Case 8 ---
def test_expense_with_all_fields():
    exp = Expense(
        expense_id=1,
        category_id=2,
        amount=123.45,
        description="Zakupy",
        expense_date=date(2024, 5, 10)
    )
    assert exp.expense_id == 1
    assert exp.category_id == 2
    assert exp.amount == 123.45
    assert exp.description == "Zakupy"
    assert exp.expense_date == date(2024, 5, 10)


# --- Test Case 9 ---
def test_expense_post_init_string_date():
    exp = Expense(
        category_id=1,
        amount=50.0,
        description="Lunch",
        expense_date="2024-05-15"
    )
    assert exp.expense_date == date(2024, 5, 15)


# --- Test Case 10 ---
def test_expense_post_init_invalid_date():
    with pytest.raises(ValueError):
        Expense(
            category_id=1,
            amount=50.0,
            description="Lunch",
            expense_date="15-05-2024"  # błędny format
        )


# --- Test Case 11 ---
def test_expense_str_representation():
    exp = Expense(
        category_id=7,
        amount=12.5,
        description="Kawa",
        expense_date=date(2024, 5, 15)
    )
    assert str(exp) == "2024-05-15: Kawa - 12.50PLN (kategoria ID: 7)"


# --- Test Case 12 ---
def test_expense_str_with_empty_fields():
    exp = Expense(
        category_id=0,
        amount=0,
        description="",
        expense_date=date(2024, 1, 1)
    )
    assert str(exp) == "2024-01-01:  - 0.00PLN (kategoria ID: 0)"


# --- Test Case 13 ---
def test_expense_str_with_none_date():
    exp = Expense(
        category_id=1,
        amount=10.0,
        description="Brak daty",
        expense_date=None
    )
    with pytest.raises(TypeError):
        _ = str(exp)  # próba sformatowania None jako daty
