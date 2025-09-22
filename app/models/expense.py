from dataclasses import dataclass
from datetime import date, datetime
from typing import Optional

@dataclass
class Expense:
    """
    Klasa reprezentująca pojedynczy wydatek.

    Atrybuty:
        expense_id (int): unikalny identyfikator wydatku w bazie danych.
        category_id (int): identyfikator kategorii wydatku.
        amount (float): kwota wydatku.
        description (str): opis wydatku.
        expense_date (date): data dokonania wydatku.
    """
    expense_id: Optional[int] = None
    category_id: int = 0
    amount: float = 0.0
    description: str = ""
    expense_date: date = None

    def __post_init__(self):
        if isinstance(self.expense_date, str):
            self.expense_date = datetime.strptime(self.expense_date,
                                                  "%Y-%m-%d").date()

    def __str__(self) -> str:
        if self.expense_date is None:
            raise TypeError("expense_date cannot be None")
        return f"{self.expense_date}: {self.description} - {
        self.amount:.2f}PLN (kategoria ID: {self.category_id})"
