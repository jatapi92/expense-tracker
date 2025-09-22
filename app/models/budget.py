from dataclasses import dataclass

@dataclass
class Budget:
    """
    Klasa reprezentująca limit budżetu dla kategorii wydatków.

    Atrybuty:
        budget_id (int): unikalny identyfikator rekordu w bazie danych.
        category_id (int): identyfikator kategorii budżetu.
        limit_amount (float): maksymalna kwota do wydania w danej kategorii.
    """
    category_id: int
    limit_amount: float
    budget_id: int = None

    def __str__(self) -> str:
        """
        Zwraca czytelną reprezentację budżetu.

        Returns:
            str: tekstowa informacja o limicie kategorii.
        """
        return f"Category ID {self.category_id} - Limit:{
        self.limit_amount:.2f} PLN"
