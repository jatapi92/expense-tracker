import pytest
from unittest.mock import MagicMock
from app.services.budget_manager import BudgetManager
from app.models.budget import Budget
from app.models.expense import Expense


def test_set_budget_creates_budget_and_calls_repo():
    # TC54 - BM-01
    mock_budget_repo = MagicMock()
    mock_expense_repo = MagicMock()
    manager = BudgetManager(expense_repo=mock_expense_repo, budget_repo=mock_budget_repo)

    manager.set_budget(category_id=5, limit=1234.56)

    mock_budget_repo.add_budget.assert_called_once()
    called_budget = mock_budget_repo.add_budget.call_args[0][0]
    assert isinstance(called_budget, Budget)
    assert called_budget.category_id == 5
    assert called_budget.limit_amount == 1234.56


def test_remaining_budget_returns_none_when_no_budget():
    # TC55 - BM-02
    mock_budget_repo = MagicMock()
    mock_budget_repo.get_budget.return_value = None
    mock_expense_repo = MagicMock()

    manager = BudgetManager(expense_repo=mock_expense_repo, budget_repo=mock_budget_repo)

    result = manager.remaining_budget(10)

    assert result is None
    mock_expense_repo.get_expenses_by_category.assert_not_called()


def test_remaining_budget_equal_to_limit_if_no_expenses():
    # TC56 - BM-03
    mock_budget_repo = MagicMock()
    mock_budget_repo.get_budget.return_value = Budget(category_id=2, limit_amount=1000.0)
    mock_expense_repo = MagicMock()
    mock_expense_repo.get_expenses_by_category.return_value = []

    manager = BudgetManager(expense_repo=mock_expense_repo, budget_repo=mock_budget_repo)

    result = manager.remaining_budget(2)

    assert result == 1000.0


def test_remaining_budget_subtracts_expenses():
    # TC57 - BM-04
    mock_budget_repo = MagicMock()
    mock_budget_repo.get_budget.return_value = Budget(category_id=3, limit_amount=1000.0)
    mock_expense_repo = MagicMock()
    mock_expense_repo.get_expenses_by_category.return_value = [
        Expense(category_id=3, amount=100.0, description="A", expense_date="2025-01-01"),
        Expense(category_id=3, amount=200.5, description="B", expense_date="2025-01-02"),
    ]

    manager = BudgetManager(expense_repo=mock_expense_repo, budget_repo=mock_budget_repo)

    result = manager.remaining_budget(3)

    assert result == pytest.approx(699.5)


def test_remaining_budget_returns_zero_when_spent_equals_limit():
    # TC58 - BM-05
    mock_budget_repo = MagicMock()
    mock_budget_repo.get_budget.return_value = Budget(category_id=4, limit_amount=300.0)
    mock_expense_repo = MagicMock()
    mock_expense_repo.get_expenses_by_category.return_value = [
        Expense(category_id=4, amount=100.0, description="X", expense_date="2025-01-01"),
        Expense(category_id=4, amount=200.0, description="Y", expense_date="2025-01-02"),
    ]

    manager = BudgetManager(expense_repo=mock_expense_repo, budget_repo=mock_budget_repo)

    result = manager.remaining_budget(4)

    assert result == 0.0


def test_remaining_budget_negative_if_over_limit():
    # TC59 - BM-06
    mock_budget_repo = MagicMock()
    mock_budget_repo.get_budget.return_value = Budget(category_id=6, limit_amount=500.0)
    mock_expense_repo = MagicMock()
    mock_expense_repo.get_expenses_by_category.return_value = [
        Expense(category_id=6, amount=300.0, description="M", expense_date="2025-01-01"),
        Expense(category_id=6, amount=250.0, description="N", expense_date="2025-01-02"),
    ]

    manager = BudgetManager(expense_repo=mock_expense_repo, budget_repo=mock_budget_repo)

    result = manager.remaining_budget(6)

    assert result == -50.0


def test_check_budget_returns_true_when_no_budget():
    # TC60 - BM-07
    mock_budget_repo = MagicMock()
    mock_budget_repo.get_budget.return_value = None
    mock_expense_repo = MagicMock()

    manager = BudgetManager(expense_repo=mock_expense_repo, budget_repo=mock_budget_repo)

    assert manager.check_budget(7, amount=1000.0) is True


def test_check_budget_returns_true_if_amount_less_or_equal_remaining():
    # TC61 - BM-08
    mock_budget_repo = MagicMock()
    mock_budget_repo.get_budget.return_value = Budget(category_id=8, limit_amount=200.0)
    mock_expense_repo = MagicMock()
    mock_expense_repo.get_expenses_by_category.return_value = [
        Expense(category_id=8, amount=50.0, description="Z", expense_date="2025-01-01")
    ]

    manager = BudgetManager(expense_repo=mock_expense_repo, budget_repo=mock_budget_repo)

    assert manager.check_budget(8, amount=150.0) is True
    assert manager.check_budget(8, amount=100.0) is True


def test_check_budget_returns_false_if_amount_exceeds_remaining():
    # TC62 - BM-09
    mock_budget_repo = MagicMock()
    mock_budget_repo.get_budget.return_value = Budget(category_id=9, limit_amount=100.0)
    mock_expense_repo = MagicMock()
    mock_expense_repo.get_expenses_by_category.return_value = [
        Expense(category_id=9, amount=50.0, description="W", expense_date="2025-01-01")
    ]

    manager = BudgetManager(expense_repo=mock_expense_repo, budget_repo=mock_budget_repo)

    assert manager.check_budget(9, amount=51.0) is False


def test_get_budget_delegates_to_repo():
    # TC63 - BM-10
    mock_budget_repo = MagicMock()
    mock_budget_repo.get_budget.return_value = Budget(category_id=11, limit_amount=200.0)
    mock_expense_repo = MagicMock()

    manager = BudgetManager(expense_repo=mock_expense_repo, budget_repo=mock_budget_repo)

    result = manager.get_budget(11)

    assert isinstance(result, Budget)
    assert result.limit_amount == 200.0
    mock_budget_repo.get_budget.assert_called_once_with(11)


def test_remaining_budget_calls_both_repos():
    # TC64 - BM-11
    mock_budget_repo = MagicMock()
    mock_budget_repo.get_budget.return_value = Budget(category_id=13, limit_amount=500.0)
    mock_expense_repo = MagicMock()
    mock_expense_repo.get_expenses_by_category.return_value = []

    manager = BudgetManager(expense_repo=mock_expense_repo, budget_repo=mock_budget_repo)

    result = manager.remaining_budget(13)

    assert result == 500.0
    mock_budget_repo.get_budget.assert_called_once_with(13)
    mock_expense_repo.get_expenses_by_category.assert_called_once_with(13)


def test_methods_handle_zero_limit():
    # TC65 - BM-12
    mock_budget_repo = MagicMock()
    mock_budget_repo.get_budget.return_value = Budget(category_id=12, limit_amount=0.0)
    mock_expense_repo = MagicMock()
    mock_expense_repo.get_expenses_by_category.return_value = []

    manager = BudgetManager(expense_repo=mock_expense_repo, budget_repo=mock_budget_repo)

    assert manager.remaining_budget(12) == 0.0
    assert manager.check_budget(12, amount=0.0) is True
    assert manager.check_budget(12, amount=0.01) is False
