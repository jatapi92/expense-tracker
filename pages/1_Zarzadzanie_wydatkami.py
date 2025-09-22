import streamlit as st
st.header("Zarządzanie wydatkami")

from datetime import date, timedelta
import pandas as pd

from app.config import DB_PATH
import app.services.expense_manager as expense_service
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
        "Dodaj wydatek",
        "Usuń wydatek",
        "Przegląd wydatków"
    ])

# --- Dodawanie wydatku ---
if menu == "Dodaj wydatek":
    st.subheader("Dodaj wydatek")
    # pobranie kategorii
    categories = category_repo.get_all_categories()
    selected_category = None

    # inputy użytkownika
    amount = st.number_input("Kwota", min_value=0.0, step=1.00)
    expense_date = st.date_input("Data wydatku")
    description = st.text_input("Opis (opcjonalnie - max 255 znaków)")[:255]

    if not categories:
        st.warning(
            "Brak kategorii! Dodaj kategorię w zakładce 'Zarządzanie kategoriami'.")
    else:
        selected_category = st.selectbox(
            "Wybierz kategorię",
            options=categories,
            format_func=lambda c: c.name
        )

        # przycisk dodawania wydatku
        if st.button("Dodaj wydatek"):
            if selected_category is None:
                st.error("Musisz wybrać kategorię!")
            elif amount <= 0:
                st.error("Kwota musi być większa od 0.00 zł!")
            else:
                if len(description) > 255:
                    st.warning("Opis skrócony do 255 znaków")
                    description = description[:255]
                expense_manager.add_expense(
                    amount=amount,
                    expense_date=expense_date,
                    category_id=selected_category.category_id,
                    description=description
                )
                st.success(
                    f"Dodano wydatek: {amount:.2f} zł, kategoria:"
                    f" {selected_category.name}")

# --- Usuwanie wydatku ---
elif menu == "Usuń wydatek":
    st.subheader("Usuń wydatek")
    expenses = expense_manager.get_all_expenses()
    try:
        df = pd.DataFrame([
            {
                "ID": exp.expense_id,
                "Kwota": f"{exp.amount:.2f}",
                "Kategoria": category_repo.get_category_name(exp.category_id),
                "Opis": exp.description or "brak opisu",
                "Data": exp.expense_date
            }
            for exp in expenses
        ])

        st.dataframe(df, hide_index=True)

        selected_id = st.selectbox(
            "Wybierz ID wydatku do usunięcia", df["ID"].tolist()
        )

        if st.button("Usuń"):
            expense_manager.delete_expense(selected_id)
            st.success("Wydatek usunięty!")
            st.rerun()
    except:
        st.write("Lista wydatków jest pusta.")

# --- Przegląd wydatków ---
elif menu == "Przegląd wydatków":
    st.subheader("Przegląd wydatków")

    categories = category_repo.get_all_categories()
    category_options = ["Wszystkie"] + [category_repo.get_category_name(
        c.category_id) for c in categories]

    start_date = st.date_input("Data początkowa", value=date.today() -
                                                        timedelta(days=7))
    end_date = st.date_input("Data końcowa")
    category_name = st.selectbox("Kategoria", category_options)
    min_amount = st.number_input("Kwota minimalna", min_value=0.0, step=0.01, value=0.0)
    max_amount = st.number_input("Kwota maksymalna", min_value=0.0, step=0.01, value=0.0)
    description_contains = st.text_input("Opis zawiera (opcjonalnie)")

    if category_name == "Wszystkie":
        category_id = None
    else:
        category_id = category_repo.get_category_id(category_name)

    if st.button("Filtruj"):
        filtered_expenses = expense_manager.filter_expenses(
            start_date=start_date,
            end_date=end_date,
            category_id=category_id,
            min_amount=min_amount if min_amount > 0 else None,
            max_amount=max_amount if max_amount > 0 else None,
            description_contains=description_contains or None
        )

        if filtered_expenses:
            st.dataframe([
                {
                    "ID": exp.expense_id,
                    "Kwota": f"{exp.amount:.2f}",
                    "Data": exp.expense_date,
                    "Kategoria": category_repo.get_category_name(exp.category_id),
                    "Opis": exp.description
                } for exp in filtered_expenses
            ])
            total = expense_service.sum_expenses(
                filtered_expenses)
            st.success(f"Łączna suma wydatków: {total:.2f} zł")
        else:
            st.info("Brak wydatków spełniających kryteria")