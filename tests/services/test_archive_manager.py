import pytest
from unittest.mock import MagicMock
from datetime import date
from app.services.archive_manager import ArchiveManager


def test_archive_moves_all_expenses(monkeypatch):
    """
    Test Case 50 - AM-01
    Archiwizacja powinna przenieść wszystkie wydatki w poprawnym zakresie dat.
    """
    mock_repo = MagicMock()
    mock_repo.archive_expenses.return_value = 3

    manager = ArchiveManager(mock_repo)

    result = manager.archive(date(2025, 1, 1), date(2025, 1, 31))

    assert result == 3
    mock_repo.archive_expenses.assert_called_once_with(
        date(2025, 1, 1), date(2025, 1, 31), None
    )


def test_archive_returns_zero_if_no_expenses(monkeypatch):
    """
    Test Case 51 - AM-02
    Archiwizacja powinna zwrócić 0, jeśli brak wydatków w zakresie dat.
    """
    mock_repo = MagicMock()
    mock_repo.archive_expenses.return_value = 0

    manager = ArchiveManager(mock_repo)

    result = manager.archive(date(2024, 1, 1), date(2024, 1, 31))

    assert result == 0
    mock_repo.archive_expenses.assert_called_once_with(
        date(2024, 1, 1), date(2024, 1, 31), None
    )


def test_archive_with_custom_name(monkeypatch):
    """
    Test Case 52 - AM-03
    Archiwizacja powinna umożliwiać podanie własnej nazwy pliku archiwum.
    """
    mock_repo = MagicMock()
    mock_repo.archive_expenses.return_value = 2

    manager = ArchiveManager(mock_repo)

    result = manager.archive(date(2025, 2, 1), date(2025, 2, 28), archive_db_name="custom_archive")

    assert result == 2
    mock_repo.archive_expenses.assert_called_once_with(
        date(2025, 2, 1), date(2025, 2, 28), "custom_archive"
    )


def test_archive_propagates_exception(monkeypatch):
    """
    Test Case 53 - AM-04
    Archiwizacja powinna propagować wyjątki repozytorium.
    """
    mock_repo = MagicMock()
    mock_repo.archive_expenses.side_effect = RuntimeError("DB connection failed")

    manager = ArchiveManager(mock_repo)

    with pytest.raises(RuntimeError, match="DB connection failed"):
        manager.archive(date(2025, 3, 1), date(2025, 3, 31))
