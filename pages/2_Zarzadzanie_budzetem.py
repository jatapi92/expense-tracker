import streamlit as st

st.header("Zarządzanie budżetem")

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

expense_manager = ExpenseManager(expense_repo, category_repo)
budget_manager = BudgetManager(expense_repo, budget_repo)
report_generator = ReportGenerator(expense_repo, category_repo, budget_manager)
archive_manager = ArchiveManager(expense_repo)

menu = st.sidebar.radio(
    "Wybierz opcję",
    [
        "Sprawdź budżet",
        "Zmień budżet",
    ])

if menu == "Sprawdź budżet":
    st.subheader("Sprawdź budżet")
    categories = category_repo.get_all_categories()
    if len(categories) > 0:
        category_dict = {c.name: c.category_id for c in categories}
        selected_name = st.selectbox("Wybierz kategorię",
                                     list(category_dict.keys()))
        selected_id = category_dict[selected_name]

        # Wyświetlenie obecnego limitu i pozostałej kwoty
        current_budget = budget_manager.remaining_budget(selected_id)
        if current_budget is not None:
            st.info(f"Pozostało w budżecie: {current_budget:.2f}")
    else:
        st.info("Brak dodanych kategorii w aplikacji")

elif menu == "Zmień budżet":
    st.subheader("Zmień budżet")
    categories = category_repo.get_all_categories()
    if len(categories) > 0:
        category_dict = {c.name: c.category_id for c in categories}
        selected_name = st.selectbox("Wybierz kategorię",
                                     list(category_dict.keys()))
        selected_id = category_dict[selected_name]
        # UStawianie nowego limitu
        new_limit = st.number_input("Ustaw limit dla kategorii", min_value=0.0,
                                    step=0.01)
        if st.button("Zapisz limit"):
            budget_manager.set_budget(selected_id, new_limit)
            st.success(
                f"Limit ustawiony na {new_limit:.2f} dla {selected_name}.")

            # Wyświetlenie obecnego limitu i pozostałej kwoty
            current_budget = budget_manager.remaining_budget(selected_id)
            if current_budget is not None:
                st.info(f"Pozostało w budżecie: {current_budget:.2f}")
    else:
        st.info("Brak dodanych kategorii w aplikacji")
