import streamlit as st
from app.config import DB_PATH

st.set_page_config(page_title="Home", page_icon="🏠")  # musi być na początku pliku
st.title("🪙 Rejestr wydatków 🪙")
st.write("👈Witamy w aplikacji Rejestr wydatków 👈 "
         "Skorzystaj z menu po prawej stronie 👈")


from app.repositories.expense_repository import ExpenseRepository
from app.repositories.category_repository import CategoryRepository
from app.repositories.budget_repository import BudgetRepository



# --- Inicjalizacja repozytoriów i serwisów ---
db_path = DB_PATH
expense_repo = ExpenseRepository(DB_PATH)
category_repo = CategoryRepository(DB_PATH)
budget_repo = BudgetRepository(DB_PATH)