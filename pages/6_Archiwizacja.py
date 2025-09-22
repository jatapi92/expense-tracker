import streamlit as st

st.header("Archiwizuj")

from datetime import date

from app.config import DB_PATH
from app.repositories.expense_repository import ExpenseRepository
from app.repositories.category_repository import CategoryRepository
from app.repositories.budget_repository import BudgetRepository
from app.services.expense_manager import ExpenseManager
from app.services.budget_manager import BudgetManager
from app.services.report_generator import ReportGenerator
from app.services.archive_manager import ArchiveManager

# --- Inicjalizacja repozytoriów i serwisów ---
db_path = DB_PATH
expense_repo = ExpenseRepository(DB_PATH)
category_repo = CategoryRepository(DB_PATH)
budget_repo = BudgetRepository(DB_PATH)
archive_manager = ArchiveManager(expense_repo)

expense_manager = ExpenseManager(expense_repo, category_repo)
budget_manager = BudgetManager(expense_repo, budget_repo)
report_generator = ReportGenerator(expense_repo, category_repo, budget_manager)
start_date = st.date_input("Data początkowa", date.today())
end_date = st.date_input("Data końcowa", date.today())
archive_name = st.text_input("Nazwa pliku archiwum (opcjonalnie)")
if st.button("Archiwizuj"):
    try:
        moved_count = archive_manager.archive(start_date, end_date,
                                              archive_name or None)
        if moved_count > 0:
            st.success(f"Przeniesiono {moved_count} wydatków.")
        else:
            st.info(f"Brak rekordów do przeniesienia.")
    except Exception as e:
        st.error(f"Błąd podczas archiwizacji: {e}")
