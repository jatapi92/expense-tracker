from typing import Optional
from app.models.budget import Budget
from app.repositories.budget_repository import BudgetRepository
from app.repositories.expense_repository import ExpenseRepository

class BudgetManager:
    """Serwis odpowiedzialny za logikę biznesową dotyczącą budżetów."""

    def __init__(self, expense_repo: ExpenseRepository,
                 budget_repo: BudgetRepository):
        self.expense_repo = expense_repo
        self.budget_repo = budget_repo

    def set_budget(self, category_id: int, limit: float):
        """Dodaje lub aktualizuje limit budżetu dla kategorii."""
        budget = Budget(category_id=category_id, limit_amount=limit)
        self.budget_repo.add_budget(budget)

    def remaining_budget(self, category_id: int) -> Optional[float]:
        """Zwraca pozostałą kwotę w budżecie kategorii."""
        budget = self.budget_repo.get_budget(category_id)
        if not budget:
            return None
        expenses = self.expense_repo.get_expenses_by_category(category_id)
        spent = sum(exp.amount for exp in expenses)
        return budget.limit_amount - spent

    def check_budget(self, category_id: int, amount: float) -> bool:
        """Sprawdza, czy dodanie wydatku mieści się w limicie."""
        remaining = self.remaining_budget(category_id)
        if remaining is None:
            return True
        return amount <= remaining

    def get_budget(self, category_id: int):
        return self.budget_repo.get_budget(category_id)