import pytest
from unittest.mock import Mock

from app.models.category import Category
from app.repositories.category_repository import CategoryRepository


@pytest.fixture
def repo(tmp_path):
    db_path = tmp_path / "test.db"
    return CategoryRepository(str(db_path))


# --- CR-01 ---
def test_create_table_categories_exists(repo):
    cursor = repo.conn.cursor()
    cursor.execute("INSERT INTO categories (name) VALUES (?)", ("Test",))
    repo.conn.commit()
    cursor.execute("SELECT name FROM categories WHERE name = 'Test'")
    assert cursor.fetchone()[0] == "Test"


# --- CR-02 ---
def test_add_category(repo):
    repo.add_category("Jedzenie")
    cursor = repo.conn.cursor()
    cursor.execute("SELECT name FROM categories WHERE name = 'Jedzenie'")
    assert cursor.fetchone()[0] == "Jedzenie"


# --- CR-03 ---
def test_get_all_categories(repo):
    repo.add_category("Jedzenie")
    repo.add_category("Transport")
    categories = repo.get_all_categories()
    names = [c.name for c in categories]
    assert "Jedzenie" in names
    assert "Transport" in names
    assert all(isinstance(c, Category) for c in categories)


# --- CR-04 ---
def test_get_category_by_id(repo):
    repo.add_category("Jedzenie")
    category = repo.get_category_by_id(1)
    assert category is not None
    assert category.category_id == 1
    assert category.name == "Jedzenie"


# --- CR-05 ---
def test_get_category_by_id_not_found(repo):
    assert repo.get_category_by_id(99) is None


# --- CR-06 ---
def test_get_category_name(repo):
    repo.add_category("Transport")
    assert repo.get_category_name(1) == "Transport"


# --- CR-07 ---
def test_get_category_name_not_found(repo):
    assert repo.get_category_name(123) == "Nieznana kategoria"


# --- CR-08 ---
def test_get_category_id(repo):
    repo.add_category("Jedzenie")
    assert repo.get_category_id("Jedzenie") == 1


# --- CR-09 ---
def test_get_category_id_not_found(repo):
    assert repo.get_category_id("Luksusy") == 0


# --- CR-10 ---
def test_delete_category_removes_record(repo):
    repo.add_category("Jedzenie")
    repo.delete_category(1)
    cursor = repo.conn.cursor()
    cursor.execute("SELECT * FROM categories WHERE category_id = 1")
    assert cursor.fetchone() is None


# --- CR-11 ---
def test_delete_category_calls_budget_repo(repo):
    repo.add_category("Jedzenie")
    mock_budget_repo = Mock()
    repo.delete_category(1, budget_repo=mock_budget_repo)
    mock_budget_repo.delete_budget.assert_called_once_with(1)


# --- CR-12 ---
def test_delete_category_with_delete_expenses(repo):
    # przygotowanie danych
    cursor = repo.conn.cursor()
    cursor.execute("CREATE TABLE IF NOT EXISTS expenses (expense_id INTEGER PRIMARY KEY, category_id INTEGER)")
    repo.add_category("Test")
    cursor.execute("INSERT INTO expenses (category_id) VALUES (?)", (1,))
    repo.conn.commit()

    mock_expense_repo = Mock()
    repo.delete_category(1, expense_repo=mock_expense_repo, delete_expenses=True)

    cursor.execute("SELECT * FROM expenses WHERE category_id = 1")
    assert cursor.fetchone() is None


# --- CR-13 ---
def test_delete_category_without_delete_expenses(repo):
    cursor = repo.conn.cursor()
    cursor.execute("CREATE TABLE IF NOT EXISTS expenses (expense_id INTEGER PRIMARY KEY, category_id TEXT)")
    repo.add_category("Test")
    cursor.execute("INSERT INTO expenses (category_id) VALUES (?)", (1,))
    repo.conn.commit()

    mock_expense_repo = Mock()
    repo.delete_category(1, expense_repo=mock_expense_repo, delete_expenses=False)

    cursor.execute("SELECT category_id FROM expenses")
    row = cursor.fetchone()
    assert row[0] == "Uncategorized"
