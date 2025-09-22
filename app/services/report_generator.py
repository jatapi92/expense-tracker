from datetime import date
from typing import List, Dict
import numpy as np
from sklearn.linear_model import LinearRegression

from app.models.expense import Expense
from app.repositories.expense_repository import ExpenseRepository
from app.repositories.category_repository import CategoryRepository
from app.services.budget_manager import BudgetManager


class ReportGenerator:
    """
    Serwis generujący raporty wydatków.
    """

    def __init__(self, expense_repo: ExpenseRepository,
                 category_repo: CategoryRepository,
                 budget_manager: BudgetManager):
        self.expense_repo = expense_repo
        self.category_repo = category_repo
        self.budget_manager = budget_manager

    def _generate_report(self, expenses: List[Expense]) -> dict:
        """
        Pomocnicza metoda tworząca raport.

        Returns:
            dict: {
                'total_amount': float,
                'by_category': {category_name: sum_amount}
            }
        """
        total_amount = sum(exp.amount for exp in expenses)
        by_category: dict[str, float] = {}

        for exp in expenses:
            category = self.category_repo.get_category_by_id(exp.category_id)
            category_name = category.name if category else "Nieznana"
            by_category[category_name] = by_category.get(category_name,
                                                         0) + exp.amount

        return {
            'total_amount': total_amount,
            'by_category': by_category,
            'expenses': expenses  # opcjonalnie lista wszystkich wydatków
        }

    def generate_monthly_report(self, year: int, month: int) -> dict:
        """
        Generuje raport dla podanego miesiąca.

        Returns:
            dict: zawiera sumę wydatków i podział wg kategorii.
        """
        start_date = date(year, month, 1)
        if month == 12:
            end_date = date(year + 1, 1, 1)
        else:
            end_date = date(year, month + 1, 1)

        expenses = self.expense_repo.get_expenses_by_date_range(start_date,
                                                                end_date)
        return self._generate_report(expenses)

    def generate_category_report(self, category_id: int) -> dict:
        """
        Generuje raport dla wybranej kategorii.

        Returns:
            dict: suma wydatków i lista wydatków w kategorii.
        """
        expenses = self.expense_repo.get_expenses_by_category(category_id)
        return self._generate_report(expenses)

    def generate_custom_report(self, start_date: date, end_date: date) -> dict:
        """
        Generuje raport dla dowolnego przedziału dat.

        Returns:
            dict: suma wydatków i podział wg kategorii.
        """
        expenses = self.expense_repo.get_expenses_by_date_range(start_date,
                                                                end_date)
        return self._generate_report(expenses)

    def predict_future_expenses(self, months: int = 3) -> dict:
        """
        Prognozuje wydatki na kolejne miesiące
        na podstawie danych historycznych.

        Args:
            months (int): liczba miesięcy do prognozy.

        Returns:
            dict: {'predicted_months': [YYYY-MM], 'predicted_amounts': [kwota]}
        """
        # Pobranie wszystkich wydatków z repozytorium
        expenses = self.expense_repo.get_all_expenses()
        if not expenses:
            return {'predicted_months': [], 'predicted_amounts': []}

        # Grupowanie wydatków po miesiącach
        monthly_totals = {}
        for exp in expenses:
            month_key = exp.expense_date.strftime("%Y-%m")
            monthly_totals[month_key] = monthly_totals.get(month_key,
                                                           0) + exp.amount

        # Sortowanie po miesiącach
        months_sorted = sorted(monthly_totals.keys())
        # numer miesiąca jako cecha
        X = np.array(range(len(months_sorted))).reshape(-1, 1)
        y = np.array([monthly_totals[m] for m in months_sorted])

        # Trening modelu regresji liniowej
        model = LinearRegression()
        model.fit(X, y)

        # Predykcja dla kolejnych miesięcy
        future_x = np.array(
            range(len(months_sorted), len(months_sorted) + months)).reshape(-1,
                                                                            1)
        predicted_amounts = model.predict(future_x)

        # Generowanie etykiet miesięcy dla predykcji
        last_year, last_month = map(int, months_sorted[-1].split('-'))
        predicted_months = []
        for i in range(months):
            last_month += 1
            if last_month > 12:
                last_month = 1
                last_year += 1
            predicted_months.append(f"{last_year:04d}-{last_month:02d}")

        return {'predicted_months': predicted_months,
                'predicted_amounts': predicted_amounts.tolist()}

    def generate_budget_report(self, category_id: int) -> Dict:
        """
        Przygotowuje dane do analizy budżetu (limit vs. wydatki)
        dla wybranej kategorii, zamieniając ID kategorii na nazwę.

        Returns:
            dict: {
                'total_amount': float,
                'by_category': {category_name: sum_amount},
                'expenses': list of dicts with category_name,
                'budget_limit': float,
                'remaining': float
            }
        """
        # Pobranie wydatków w danej kategorii
        if category_id is not None:
            expenses = self.expense_repo.get_expenses_by_category(category_id)
        else:
            return {}
        # Obliczenie limitu i pozostałej kwoty
        budget = self.budget_manager.get_budget(category_id)
        budget_limit = budget.limit_amount if budget else None
        remaining = self.budget_manager.remaining_budget(category_id)

        # Zamiana ID kategorii na nazwę w każdym wydatku
        enriched_expenses = []
        category_name = self.category_repo.get_category_name(category_id)
        for exp in expenses:
            enriched_expenses.append({
                "ID": exp.expense_id,
                "Kwota": exp.amount,
                "Data": exp.expense_date,
                "Kategoria": category_name,
                "Opis": exp.description
            })

        # Suma wydatków w kategorii
        total_amount = sum(exp.amount for exp in expenses)
        by_category = {category_name: total_amount}

        return {
            "total_amount": total_amount,
            "by_category": by_category,
            "expenses": enriched_expenses,
            "budget_limit": budget_limit,
            "remaining": remaining
        }

    def generate_outlier_report(self) -> Dict:
        """
        Przygotowuje dane do analizy wydatków anomalnych metodą IQR.
        Zwraca wydatki wzbogacone o nazwę kategorii.
        """
        expenses = self.expense_repo.get_all_expenses()
        if len(expenses) == 0: return {}

        amounts = np.array([exp.amount for exp in expenses])
        q1 = np.percentile(amounts, 25)
        q3 = np.percentile(amounts, 75)
        iqr = q3 - q1
        lower_bound = q1 - 1.5 * iqr
        upper_bound = q3 + 1.5 * iqr

        outliers = [exp for exp in expenses if
                    exp.amount < lower_bound or exp.amount > upper_bound]
        normal = [exp for exp in expenses if
                  lower_bound <= exp.amount <= upper_bound]

        # wzbogacamy wydatki o nazwę kategorii
        def enrich(exp_list):
            enriched = []
            for exp in exp_list:
                category = self.category_repo.get_category_by_id(
                    exp.category_id)
                enriched.append({
                    "expense_id": exp.expense_id,
                    "amount": exp.amount,
                    "description": exp.description,
                    "expense_date": exp.expense_date,
                    "category": category.name if category else "Nieznana"
                })
            return enriched

        return {
            "outliers": enrich(outliers),
            "normal": enrich(normal)
        }

    def generate_total_summary(self) -> Dict:
        """
        Przygotowuje dane do łącznych zestawień wydatków wg kategorii.
        """
        expenses = self.expense_repo.get_all_expenses()
        by_category: Dict[str, float] = {}
        for exp in expenses:
            category = self.category_repo.get_category_by_id(
                exp.category_id)
            category_name = category.name if category else "Nieznana"
            by_category[category_name] = by_category.get(category_name,
                                                         0) + exp.amount

        total_amount = sum(by_category.values())
        return {
            "total_amount": total_amount,
            "by_category": by_category,
            "expenses": expenses
        }
