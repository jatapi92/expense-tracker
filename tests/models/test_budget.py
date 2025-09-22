import pytest
from app.models.budget import Budget


### Test Case 1 - BUD-01
def test_budget_stores_data_correctly():
    # GIVEN
    budget = Budget(category_id=1, limit_amount=500.0, budget_id=10)

    # WHEN & THEN
    assert budget.budget_id == 10
    assert budget.category_id == 1
    assert budget.limit_amount == 500.0


### Test Case 2 - BUD-02
def test_budget_id_defaults_to_none():
    # GIVEN
    budget = Budget(category_id=2, limit_amount=1000.0)

    # WHEN & THEN
    assert budget.budget_id is None
    assert budget.category_id == 2
    assert budget.limit_amount == 1000.0


### Test Case 3 - BUD-03
def test_budget_str_returns_readable_text():
    # GIVEN
    budget = Budget(category_id=3, limit_amount=750.5)

    # WHEN
    result = str(budget)

    # THEN
    assert result == "Category ID 3 - Limit:750.50 PLN"
