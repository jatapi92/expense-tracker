import datetime
from typing import List, Optional
from app.models.expense import Expense


def sum_expenses(expenses: List[Expense]) -> float:
    """
    Oblicza sumę kwot z listy wydatków.

    Args:
        expenses (List[Expense]): Lista wydatków.

    Returns:
        float: Łączna suma kwot wydatków.
    """
    return sum(e.amount for e in expenses)


class ExpenseManager:
    """
    Manager obsługujący operacje na wydatkach.

    Umożliwia dodawanie nowych wydatków, pobieranie wszystkich wydatków,
    filtrowanie według różnych kryteriów oraz sumowanie kwot wydatków.
    """

    def __init__(self, expense_repository, category_repository):
        """
        Inicjalizuje menedżera wydatków z repozytoriami.

        Args:
            expense_repository: Repozytorium obsługujące zapis i odczyt
            wydatków.
            category_repository: Repozytorium obsługujące kategorie wydatków.
        """
        self.expense_repository = expense_repository
        self.category_repository = category_repository

    def add_expense(
            self,
            amount: float,
            expense_date,
            category_id: int,
            description: str = ""
    ):
        """
        Dodaje nowy wydatek do repozytorium.

        Args:
            amount (float): Kwota wydatku.
            expense_date: Data wydatku (datetime.date lub str YYYY-MM-DD).
            category_id (int): ID kategorii przypisanej do wydatku.
            description (str): Opcjonalny opis wydatku.
        """
        expense = Expense(
            amount=amount,
            expense_date=expense_date,
            category_id=category_id,
            description=description
        )
        self.expense_repository.add_expense(expense)

    def get_all_expenses(self) -> List[Expense]:
        """
        Zwraca wszystkie wydatki z repozytorium.

        Returns:
            List[Expense]: Lista wszystkich wydatków.
        """
        return self.expense_repository.get_all_expenses()

    def delete_expense(self, expense_id: int) -> None:
        """
        Usuwa wydatek o podanym ID z repozytorium.

        Args:
            expense_id (int): ID wydatku do usunięcia.

        Returns:
            None
        """
        self.expense_repository.delete_expense(expense_id)

    def filter_expenses(
            self,
            start_date: Optional[datetime.date] = None,
            end_date: Optional[datetime.date] = None,
            category_id: Optional[int] = None,
            min_amount: Optional[float] = None,
            max_amount: Optional[float] = None,
            description_contains: Optional[str] = None
    ) -> List[Expense]:
        """
        Filtruje wydatki po podanych kryteriach.

        Args:
            start_date (Optional[str]): Filtruj wydatki od tej daty (
            inclusive).
            end_date (Optional[str]): Filtruj wydatki do tej daty (inclusive).
            category_id (Optional[int]): Filtruj wydatki dla podanej kategorii.
            min_amount (Optional[float]): Filtruj wydatki większe lub równe
            tej kwocie.
            max_amount (Optional[float]): Filtruj wydatki mniejsze lub równe
            tej kwocie.
            description_contains (Optional[str]): Filtruj wydatki zawierające
            tekst w opisie.

        Returns:
            List[Expense]: Lista wydatków spełniających wszystkie kryteria.
        """
        expenses = self.get_all_expenses()

        if start_date:
            expenses = [e for e in expenses if e.expense_date >= start_date]

        if end_date:
            expenses = [e for e in expenses if e.expense_date <= end_date]

        if category_id is not None:
            expenses = [e for e in expenses if e.category_id == category_id]

        if min_amount is not None:
            expenses = [e for e in expenses if e.amount >= min_amount]

        if max_amount is not None:
            expenses = [e for e in expenses if e.amount <= max_amount]

        if description_contains:
            expenses = [
                e for e in expenses
                if description_contains.lower() in
                   (e.description or "").lower()
            ]

        return expenses
