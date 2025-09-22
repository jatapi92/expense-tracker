import streamlit as st

st.header("Zarządzanie kategoriami")

import pandas as pd

from app.config import DB_PATH
from app.repositories.expense_repository import ExpenseRepository
from app.repositories.category_repository import CategoryRepository
from app.repositories.budget_repository import BudgetRepository
from app.services.expense_manager import ExpenseManager
from app.services.budget_manager import BudgetManager
from app.services.report_generator import ReportGenerator

# --- Inicjalizacja repozytoriów i serwisów ---
db_path = DB_PATH
expense_repo = ExpenseRepository(DB_PATH)
category_repo = CategoryRepository(DB_PATH)
budget_repo = BudgetRepository(DB_PATH)

expense_manager = ExpenseManager(expense_repo, category_repo)
budget_manager = BudgetManager(expense_repo, budget_repo)
report_generator = ReportGenerator(expense_repo, category_repo, budget_manager)

menu = st.sidebar.radio(
    "Wybierz opcję",
    [
        "Dodaj kategorię",
        "Wyświetl kategorie",
        "Usuń kategorię"
    ])

# --- Dodaj kategorię ---
if menu == "Dodaj kategorię":
    st.subheader("Dodaj kategorię")

    new_category = st.text_input("Dodaj nową kategorię")
    new_category = new_category.strip()
    if st.button("Dodaj kategorię"):
        if new_category:
            categories_names = [c.name for c in
                                category_repo.get_all_categories()]
            if new_category not in categories_names:
                category_repo.add_category(new_category)
                st.success(f"Kategoria '{new_category}' dodana!")
            else:
                st.warning(f"Kategoria '{new_category}' już istnieje!")
        else:
            st.info("Nazwa kategorii nie może być pusta.")

    # Wyświetlenie listy istniejących kategorii
    categories = category_repo.get_all_categories()
    category_data = [{"ID": c.category_id, "Nazwa": c.name} for c in
                     categories]
    df = pd.DataFrame(category_data)
    st.dataframe(df, hide_index=True)

# --- Wyświetl kategorie ---
elif menu == "Wyświetl kategorie":
    st.subheader("Wszystkie kategorie")

    # Wyświetlenie listy istniejących kategorii
    categories = category_repo.get_all_categories()
    if len(categories) > 0:
        category_data = [{"ID": c.category_id, "Nazwa": c.name} for c in
                         categories]
        df = pd.DataFrame(category_data)
        st.dataframe(df, hide_index=True)
    else:
        st.info("Brak istniejących kategorii w aplikacji")

# --- Usuń kategorię ---
elif menu == "Usuń kategorię":
    st.subheader("Usuń kategorię")

    # Wyświetlenie listy istniejących kategorii
    categories = category_repo.get_all_categories()
    if len(categories) > 0:
        category_data = [{"ID": c.category_id, "Nazwa": c.name} for c in
                         categories]
        df = pd.DataFrame(category_data)
        st.dataframe(df, hide_index=True)

        # Wybór kategorii do usunięcia
        selected_category = st.selectbox(
            "Wybierz kategorię",
            options=categories,
            format_func=lambda c: c.name
        )
        delete_expenses = st.checkbox(
            "Usuń także wszystkie wydatki powiązane z tą kategorią",
            value=False
        )

        if st.button("Usuń kategorię"):
            category_repo.delete_category(
                category_id=selected_category.category_id,
                budget_repo=budget_repo,
                expense_repo=expense_repo,
                delete_expenses=delete_expenses
            )
            st.success(
                f"Kategoria '{selected_category.name}' została usunięta.")

            # Wyświetlenie listy istniejących kategorii
            categories = category_repo.get_all_categories()
            category_data = [{"ID": c.category_id, "Nazwa": c.name} for c in
                             categories]
            df = pd.DataFrame(category_data)
            st.dataframe(df, hide_index=True)
            st.rerun()
    else:
            st.info("Brak istniejących kategorii w aplikacji")