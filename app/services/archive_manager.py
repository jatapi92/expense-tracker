from datetime import date
from app.repositories.expense_repository import ExpenseRepository

class ArchiveManager:
    """
    Serwis odpowiedzialny za archiwizację wydatków.
    """

    def __init__(self, expense_repo: ExpenseRepository):
        """
        Inicjalizacja ArchiveManager.

        Args:
            expense_repo (ExpenseRepository): repozytorium wydatków.
        """
        self.expense_repo = expense_repo

    def archive(self, start_date: date, end_date: date,
                archive_db_name: str | None = None) -> int:
        """
        Archiwizuje wydatki z podanego przedziału dat.

        Args:
            start_date (date): początek przedziału do archiwizacji.
            end_date (date): koniec przedziału do archiwizacji.
            archive_db_name (str, opcjonalnie): nazwa pliku archiwum.

        Returns:
            int: liczba przeniesionych rekordów.
        """
        count = self.expense_repo.archive_expenses(start_date, end_date,
                                                   archive_db_name)
        return count