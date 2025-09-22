import pytest
from app.models.category import Category


### Test Case 4 - CAT-01
def test_category_stores_id_and_name():
    # GIVEN
    category = Category(category_id=1, name="Jedzenie")

    # WHEN & THEN
    assert category.category_id == 1
    assert category.name == "Jedzenie"


### Test Case 5 - CAT-02
def test_category_has_default_values():
    # GIVEN
    category = Category()

    # WHEN & THEN
    assert category.category_id is None
    assert category.name == ""


### Test Case 6 - CAT-03
def test_category_str_returns_name():
    # GIVEN
    category = Category(category_id=5, name="Transport")

    # WHEN
    result = str(category)

    # THEN
    assert result == "Transport"
