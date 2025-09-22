import pytest

from app.models.budget import Budget
from app.repositories.budget_repository import BudgetRepository


@pytest.fixture
def repo():
    """Tworzy nowe repozytorium na bazie w pamięci dla każdego testu."""
    return BudgetRepository(":memory:")


# BR-01
def test_create_table_exists(repo):
    budget = Budget(category_id=1, limit_amount=1000.0)
    # Jeśli tabela istnieje, insert się uda
    repo.add_budget(budget)
    assert budget.budget_id is not None


# BR-02
def test_add_budget_inserts_record_and_sets_id(repo):
    budget = Budget(category_id=1, limit_amount=1000.0)
    repo.add_budget(budget)

    # sprawdzenie w bazie
    loaded = repo.get_budget(1)
    assert loaded is not None
    assert loaded.limit_amount == 1000.0
    assert budget.budget_id is not None


# BR-03
def test_add_budget_updates_existing_record(repo):
    budget1 = Budget(category_id=1, limit_amount=1000.0)
    repo.add_budget(budget1)

    budget2 = Budget(category_id=1, limit_amount=2000.0)
    repo.add_budget(budget2)

    loaded = repo.get_budget(1)
    assert loaded.limit_amount == 2000.0


# BR-04
def test_get_budget_returns_correct_object(repo):
    budget = Budget(category_id=2, limit_amount=500.0)
    repo.add_budget(budget)

    loaded = repo.get_budget(2)
    assert isinstance(loaded, Budget)
    assert loaded.category_id == 2
    assert loaded.limit_amount == 500.0


# BR-05
def test_get_budget_returns_none_if_not_exists(repo):
    loaded = repo.get_budget(99)
    assert loaded is None


# BR-06
def test_get_all_budgets_returns_all_records(repo):
    budgets = [
        Budget(category_id=1, limit_amount=100.0),
        Budget(category_id=2, limit_amount=200.0),
        Budget(category_id=3, limit_amount=300.0),
    ]
    for b in budgets:
        repo.add_budget(b)

    all_budgets = repo.get_all_budgets()
    assert len(all_budgets) == 3
    assert all(isinstance(b, Budget) for b in all_budgets)
    categories = [b.category_id for b in all_budgets]
    assert set(categories) == {1, 2, 3}


# BR-07
def test_delete_budget_removes_record(repo):
    budget = Budget(category_id=4, limit_amount=1500.0)
    repo.add_budget(budget)

    repo.delete_budget(4)
    loaded = repo.get_budget(4)
    assert loaded is None
