import streamlit as st

st.header("Raporty")

import pandas as pd
import datetime
import plotly.express as px
import json

from app.config import DB_PATH
from app.repositories.expense_repository import ExpenseRepository
from app.repositories.category_repository import CategoryRepository
from app.services.budget_manager import BudgetManager
from app.repositories.budget_repository import BudgetRepository
from app.services.report_generator import ReportGenerator

# --- Inicjalizacja repozytoriów ---
db_path = DB_PATH
expense_repo = ExpenseRepository(DB_PATH)
category_repo = CategoryRepository(DB_PATH)
budget_repo = BudgetRepository(DB_PATH)
budget_manager = BudgetManager(expense_repo, budget_repo)
report_gen = ReportGenerator(expense_repo, category_repo, budget_manager)


def export_json(report_name: str, report_data, *args):
    """
    Eksport raportu do JSON przez Streamlit download_button.

    Args:
        report_name (str): nazwa raportu (np. "raport_anomalie").
        report_data (dict): dane raportu.
        *args: dodatkowe elementy dopisywane do nazwy pliku.
    """

    suffix = "_".join(str(a) for a in args) if args else ""
    filename = report_name.replace(" ", "_")
    filename = f"{filename.lower()}_{suffix if suffix else ''}.json"

    st.download_button(
        label=f"Pobierz raport: {report_name} (JSON)",
        data=json.dumps(report_data, indent=4, default=str),
        file_name=f"report_{filename}",
        mime="application/json"
    )


def export_csv(report_name: str, report_data, *args):
    """
    Eksport raportu do CSV przez Streamlit download_button.

    Args:
        report_name (str): nazwa raportu (np. "raport_anomalie").
        report_data (dict): dane raportu, musi zawierać klucz "expenses".
        *args: dodatkowe elementy dopisywane do nazwy pliku.
    """

    suffix = "_".join(str(a) for a in args) if args else ""
    filename = report_name.replace(" ", "_")
    filename = f"{filename.lower()}_{suffix if suffix else ''}.csv"

    expenses = report_data.get("expenses", [])
    if expenses and not isinstance(expenses[0], dict):
        expenses = [e.__dict__ for e in expenses]

    st.download_button(
        label=f"Pobierz raport: {report_name} (CSV)",
        data=pd.DataFrame(expenses).to_csv(index=False).encode("utf-8"),
        file_name=f"report_{filename}",
        mime="text/csv"
    )


# --- Wybór rodzaju raportu ---
report_type = st.sidebar.radio(
    "Wybierz raport:",
    [
        "Miesięczny",
        "Dla kategorii",
        "Zakres dat",
        "Podsumowanie całkowite"
    ]
)

# --- Raport miesięczny ---
if report_type == "Miesięczny":
    st.subheader("Raport miesięczny")
    report_type = "Miesieczny"
    year = st.number_input("Rok", value=datetime.date.today().year, step=1)
    month = st.number_input("Miesiąc", min_value=1, max_value=12,
                            value=datetime.date.today().month)
    if st.button("Generuj"):
        report = report_gen.generate_monthly_report(int(year), int(month))
        st.write(f"Łączna kwota: {report['total_amount']:.2f} zł")
        df = pd.DataFrame(report['by_category'].items(),
                          columns=["Kategoria", "Suma"])
        st.dataframe(df, hide_index=True)
        st.plotly_chart(
            px.bar(df, x="Kategoria", y="Suma", title="Wydatki wg kategorii"))

        # eksport
        export_csv(f"{report_type}", report, year, month)
        export_json(f"{report_type}", report, year, month)


# --- Raport dla kategorii ---
elif report_type == "Dla kategorii":
    st.subheader("Raport dla kategorii")
    categories = category_repo.get_all_categories()
    category_map = {c.name: c.category_id for c in categories}
    selected_name = st.selectbox("Kategoria", list(category_map.keys()))
    if st.button("Generuj"):
        if selected_name is not None:
            report = report_gen.generate_category_report(
                category_map[selected_name])
            st.write(f"Łączna kwota: {report['total_amount']:.2f} zł")
            df = pd.DataFrame(report['by_category'].items(),
                              columns=["Kategoria", "Suma"])
            st.dataframe(df, hide_index=True)

            # eksport
            export_csv(f"{report_type}", report, selected_name)
            export_json(f"{report_type}", report, selected_name)
        else:
            st.info("Wybierz kategorię!")

# --- Raport dla zakresu dat ---
elif report_type == "Zakres dat":
    st.subheader("Raport dla zakresu dat")
    col1, col2 = st.columns(2)
    with col1:
        start_date = st.date_input("Data początkowa",
                                   datetime.date.today() - datetime.timedelta(
                                       days=30))
    with col2:
        end_date = st.date_input("Data końcowa", datetime.date.today())
    if st.button("Generuj"):
        report = report_gen.generate_custom_report(start_date, end_date)
        st.write(f"Łączna kwota: {report['total_amount']:.2f} zł")
        df = pd.DataFrame(report['by_category'].items(),
                          columns=["Kategoria", "Suma"])
        st.dataframe(df, hide_index=True)
        st.plotly_chart(px.pie(df, names="Kategoria", values="Suma",
                               title="Struktura wydatków"))

        # eksport
        export_csv(f"{report_type}", report, start_date, end_date)
        export_json(f"{report_type}", report, start_date, end_date)

# --- Podsumowanie ---
elif report_type == "Podsumowanie całkowite":
    st.subheader("Podsumowanie wszystkich wydatków")
    if st.button("Generuj"):
        report = report_gen.generate_total_summary()
        st.write(f"Łączna kwota: {report['total_amount']:.2f} zł")
        df = pd.DataFrame(report['by_category'].items(),
                          columns=["Kategoria", "Suma"])
        st.dataframe(df, hide_index=True)
        st.plotly_chart(px.bar(df, x="Kategoria", y="Suma",
                               title="Łączne wydatki wg kategorii"))
