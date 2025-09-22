from dataclasses import dataclass

@dataclass
class Category:
    """
    Klasa reprezentująca kategorię wydatków.

    Atrybuty:
        category_id (int): unikalny identyfikator kategorii w bazie danych.
        name (str): nazwa kategorii.
    """
    category_id: int = None
    name: str = ""

    def __str__(self) -> str:
        """
        Zwraca czytelną reprezentację kategorii.

        Returns:
            str: nazwa kategorii.
        """
        return self.name
