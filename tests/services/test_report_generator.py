import pytest
from unittest.mock import MagicMock
from datetime import date
from app.models.expense import Expense
from app.services.report_generator import ReportGenerator


@pytest.fixture
def category_repo():
    return MagicMock()


@pytest.fixture
def expense_repo():
    return MagicMock()


@pytest.fixture
def budget_manager():
    return MagicMock()


@pytest.fixture
def report_generator(expense_repo, category_repo, budget_manager):
    return ReportGenerator(expense_repo, category_repo, budget_manager)


def make_category(name: str):
    """Tworzy mock kategorii z ustawionym atrybutem .name"""
    m = MagicMock()
    m.name = name
    return m


# --- Test Case 76 ---
def test_monthly_report_sums_and_categories(report_generator, expense_repo,
                                            category_repo):
    expenses = [
        Expense(expense_id=1, amount=100, description="A",
                expense_date=date(2025, 1, 5), category_id=1),
        Expense(expense_id=2, amount=200, description="B",
                expense_date=date(2025, 1, 10), category_id=2),
        Expense(expense_id=3, amount=50, description="C",
                expense_date=date(2025, 1, 20), category_id=1),
    ]
    expense_repo.get_expenses_by_date_range.return_value = expenses
    category_repo.get_category_by_id.side_effect = lambda cid: make_category(
        "Żywność" if cid == 1 else "Transport")

    result = report_generator.generate_monthly_report(2025, 1)

    assert result["total_amount"] == 350
    assert result["by_category"] == {"Żywność": 150, "Transport": 200}


# --- Test Case 77 ---
def test_monthly_report_empty_period(report_generator, expense_repo):
    expense_repo.get_expenses_by_date_range.return_value = []

    result = report_generator.generate_monthly_report(2025, 2)

    assert result["total_amount"] == 0
    assert result["by_category"] == {}


# --- Test Case 78 ---
def test_category_report(report_generator, expense_repo, category_repo):
    expenses = [
        Expense(expense_id=1, amount=50, description="a",
                expense_date=date(2025, 1, 1), category_id=1),
        Expense(expense_id=2, amount=70, description="b",
                expense_date=date(2025, 1, 2), category_id=1),
    ]
    expense_repo.get_expenses_by_category.return_value = expenses
    category_repo.get_category_by_id.return_value = make_category("Żywność")

    result = report_generator.generate_category_report(1)

    assert result["total_amount"] == 120
    assert result["by_category"] == {"Żywność": 120}


# --- Test Case 79 ---
def test_custom_report_filters_dates(report_generator, expense_repo,
                                     category_repo):
    expenses = [
        Expense(expense_id=1, amount=10, description="a",
                expense_date=date(2025, 1, 5), category_id=1),
        Expense(expense_id=2, amount=20, description="b",
                expense_date=date(2025, 1, 20), category_id=1),
        Expense(expense_id=3, amount=30, description="c",
                expense_date=date(2025, 2, 1), category_id=1),
    ]
    expense_repo.get_expenses_by_date_range.return_value = expenses[:2]
    category_repo.get_category_by_id.return_value = make_category("Żywność")

    result = report_generator.generate_custom_report(date(2025, 1, 1),
                                                     date(2025, 1, 31))

    assert len(result["expenses"]) == 2
    assert all(exp.expense_date.month == 1 for exp in result["expenses"])


# --- Test Case 80 ---
def test_predict_future_expenses_empty(report_generator, expense_repo):
    expense_repo.get_all_expenses.return_value = []

    result = report_generator.predict_future_expenses(3)

    assert result == {"predicted_months": [], "predicted_amounts": []}


# --- Test Case 81 ---
def test_predict_future_expenses_labels(report_generator, expense_repo):
    expenses = [
        Expense(expense_id=1, amount=100, description="a",
                expense_date=date(2025, 1, 5), category_id=1),
        Expense(expense_id=2, amount=150, description="b",
                expense_date=date(2025, 2, 10), category_id=1),
        Expense(expense_id=3, amount=200, description="c",
                expense_date=date(2025, 3, 15), category_id=1),
    ]
    expense_repo.get_all_expenses.return_value = expenses

    result = report_generator.predict_future_expenses(2)

    assert result["predicted_months"] == ["2025-04", "2025-05"]
    assert len(result["predicted_amounts"]) == 2


# --- Test Case 82 ---
def test_budget_report_with_limit(report_generator, expense_repo,
                                  category_repo, budget_manager):
    expenses = [
        Expense(expense_id=1, amount=100, description="a",
                expense_date=date(2025, 1, 1), category_id=1),
        Expense(expense_id=2, amount=200, description="b",
                expense_date=date(2025, 1, 2), category_id=1),
    ]
    expense_repo.get_expenses_by_category.return_value = expenses
    category_repo.get_category_name.return_value = "Żywność"
    budget_manager.get_budget.return_value = MagicMock(limit_amount=500)
    budget_manager.remaining_budget.return_value = 200

    result = report_generator.generate_budget_report(1)

    assert result["total_amount"] == 300
    assert result["budget_limit"] == 500
    assert result["remaining"] == 200
    assert result["by_category"] == {"Żywność": 300}


# --- Test Case 83 ---
def test_budget_report_none_category(report_generator):
    result = report_generator.generate_budget_report(None)
    assert result == {}


# --- Test Case 84 ---
def test_outlier_report_detects_outliers(report_generator, expense_repo,
                                         category_repo):
    expenses = [
        Expense(expense_id=1, amount=10, description="a",
                expense_date=date(2025, 1, 1), category_id=1),
        Expense(expense_id=2, amount=12, description="b",
                expense_date=date(2025, 1, 2), category_id=1),
        Expense(expense_id=3, amount=11, description="c",
                expense_date=date(2025, 1, 3), category_id=1),
        Expense(expense_id=4, amount=300, description="d",
                expense_date=date(2025, 1, 4), category_id=1),
    ]
    expense_repo.get_all_expenses.return_value = expenses
    category_repo.get_category_by_id.return_value = make_category("Żywność")

    result = report_generator.generate_outlier_report()

    outlier_amounts = [o["amount"] for o in result["outliers"]]
    normal_amounts = [n["amount"] for n in result["normal"]]

    assert 300 in outlier_amounts
    assert {10, 11, 12}.issubset(normal_amounts)


# --- Test Case 85 ---
def test_outlier_report_empty(report_generator, expense_repo):
    expense_repo.get_all_expenses.return_value = []

    result = report_generator.generate_outlier_report()

    assert result == {}


# --- Test Case 86 ---
def test_total_summary(report_generator, expense_repo, category_repo):
    expenses = [
        Expense(expense_id=1, amount=100, description="a",
                expense_date=date(2025, 1, 1), category_id=1),
        Expense(expense_id=2, amount=50, description="b",
                expense_date=date(2025, 1, 2), category_id=2),
        Expense(expense_id=3, amount=30, description="c",
                expense_date=date(2025, 1, 3), category_id=1),
    ]
    expense_repo.get_all_expenses.return_value = expenses
    category_repo.get_category_by_id.side_effect = lambda cid: make_category(
        "Żywność" if cid == 1 else "Transport")

    result = report_generator.generate_total_summary()

    assert result["total_amount"] == 180
    assert result["by_category"] == {"Żywność": 130, "Transport": 50}
