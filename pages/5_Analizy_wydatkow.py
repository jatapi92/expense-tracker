import streamlit as st

st.header("Analizy wydatków")

import pandas as pd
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
        "Prognoza przyszłych wydatków",
        "Budżet kategorii",
        "Wydatki anomalne"
    ]
)

# --- Prognoza ---
if report_type == "Prognoza przyszłych wydatków":
    st.subheader("Prognoza przyszłych wydatków")
    months = st.slider("Na ile miesięcy prognoza?", 1, 12, 3)
    if st.button("Generuj"):
        report = report_gen.predict_future_expenses(months=months)
        if report["predicted_amounts"]:
            df = pd.DataFrame({
                "Miesiąc": report["predicted_months"],
                "Prognozowana kwota": report["predicted_amounts"]
            })
            st.dataframe(df, hide_index=True)
            st.plotly_chart(
                px.line(df, x="Miesiąc", y="Prognozowana kwota", markers=True,
                        title="Prognoza wydatków"))

            # eksport
            export_csv(f"{report_type}", report, months, "msc")
            export_json(f"{report_type}", report, months, "msc")
        else:
            st.info("Brak wydatków do analizy")

elif report_type == "Budżet kategorii":
    st.subheader("Budżet kategorii")
    report_type_name = "Budzet_kategorii"  # do użycia w nazwach plików
    categories = category_repo.get_all_categories()
    category_map = {c.name: c.category_id for c in categories}
    selected_name = st.selectbox("Kategoria", list(category_map.keys()))

    if st.button("Generuj"):
        if selected_name is not None:
            report = (report_gen.generate_budget_report
                      (category_map[selected_name]))
            # Wyświetlenie limitu i pozostałego budżetu
            if report['budget_limit'] is not None:
                st.write(f"Limit: {report['budget_limit']}")
                st.write(f"Pozostało: {report['remaining']}")
            else:
                st.write(f"Limit: Nie ustalono")
                st.write(f"Pozostało: Nie ustalono limitu")

            # Tworzymy DataFrame bez vars()
            df = pd.DataFrame(report['expenses'])
            st.dataframe(df, hide_index=True)

            # Eksport raportu
            export_csv(report_type_name, report, selected_name)
            export_json(report_type_name, report, selected_name)
        else:
            st.info("Wybierz kategotię!")

# --- Anomalie ---
elif report_type == "Wydatki anomalne":
    st.subheader("Wydatki anomalne")

    if st.button("Generuj"):
        report = report_gen.generate_outlier_report()
        if report == {}:
            st.info("Brak wydatków do analizy.")
        else:
            st.subheader("Anomalie")
            df_outliers = pd.DataFrame(report['outliers'])
            st.dataframe(df_outliers, hide_index=True)

            st.subheader("Normalne")
            df_normal = pd.DataFrame(report['normal'])
            st.dataframe(df_normal, hide_index=True)

            # eksport
            report_outliers = {"expenses": report['outliers']}
            export_csv(report_type, report_outliers)
            export_json(report_type, report_outliers)
