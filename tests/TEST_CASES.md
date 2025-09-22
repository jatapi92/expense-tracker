# TEST_CASES.md

## Models – Test Cases

### Test Case 1
- **ID:** BUD-01  
- **Wymaganie:** Obiekt budżetu powinien poprawnie przechowywać dane.  
- **GIVEN:** `Budget(category_id=1, limit_amount=500.0, budget_id=10)`  
- **WHEN:** Obiekt zostaje utworzony.  
- **THEN:** `budget_id=10`, `category_id=1`, `limit_amount=500.0`.  

---

### Test Case 2
- **ID:** BUD-02  
- **Wymaganie:** `budget_id` jest opcjonalne i domyślnie ustawiane na `None`.  
- **GIVEN:** `Budget(category_id=2, limit_amount=1000.0)`  
- **WHEN:** Obiekt zostaje utworzony.  
- **THEN:** `budget_id=None`, `category_id=2`, `limit_amount=1000.0`.  

---

### Test Case 3
- **ID:** BUD-03  
- **Wymaganie:** Obiekt budżetu powinien zwracać czytelny opis przy `str()`.  
- **GIVEN:** `Budget(category_id=3, limit_amount=750.5)`  
- **WHEN:** Wywołuję `str(budget)`.  
- **THEN:** Zwraca `"Category ID 3 - Limit:750.50 PLN"`.  

---

### Test Case 4
- **ID:** CAT-01  
- **Wymaganie:** Obiekt kategorii powinien przechowywać `id` i `name`.  
- **GIVEN:** `Category(category_id=1, name="Jedzenie")`  
- **WHEN:** Obiekt zostaje utworzony.  
- **THEN:** `category_id=1`, `name="Jedzenie"`.  

---

### Test Case 5
- **ID:** CAT-02  
- **Wymaganie:** Pola powinny mieć wartości domyślne.  
- **GIVEN:** `Category()`  
- **WHEN:** Obiekt zostaje utworzony.  
- **THEN:** `category_id=None`, `name=""`.  

---

### Test Case 6
- **ID:** CAT-03  
- **Wymaganie:** Obiekt kategorii powinien zwracać nazwę przy `str()`.  
- **GIVEN:** `Category(category_id=5, name="Transport")`  
- **WHEN:** Wywołuję `str(category)`.  
- **THEN:** Zwraca `"Transport"`.  

---

### Test Case 7
- **ID:** EXP-01  
- **Wymaganie:** Obiekt wydatku powinien inicjalizować się z wartościami domyślnymi.  
- **GIVEN:** `Expense()` bez argumentów  
- **WHEN:** Obiekt zostaje utworzony.  
- **THEN:** `expense_id=None`, `category_id=0`, `amount=0.0`, `description=""`, `expense_date=None`.  

---

### Test Case 8
- **ID:** EXP-02  
- **Wymaganie:** Wszystkie pola powinny być ustawione zgodnie z argumentami.  
- **GIVEN:**  
  `Expense(expense_id=1, category_id=2, amount=123.45, description="Zakupy", expense_date=date(2024, 5, 10))`  
- **WHEN:** Obiekt zostaje utworzony.  
- **THEN:** Wszystkie pola mają wartości zgodne z przekazanymi argumentami.  

---

### Test Case 9
- **ID:** EXP-03  
- **Wymaganie:** `__post_init__` powinien konwertować string `YYYY-MM-DD` na `date`.  
- **GIVEN:** `Expense(category_id=1, amount=50.0, description="Lunch", expense_date="2024-05-15")`  
- **WHEN:** Obiekt zostaje utworzony.  
- **THEN:** `expense_date=date(2024, 5, 15)`.  

---

### Test Case 10
- **ID:** EXP-04  
- **Wymaganie:** Przy błędnym formacie daty powinien zostać rzucony wyjątek.  
- **GIVEN:** `Expense(category_id=1, amount=50.0, description="Lunch", expense_date="15-05-2024")`  
- **WHEN:** Obiekt zostaje utworzony.  
- **THEN:** Rzucony `ValueError`.  

---

### Test Case 11
- **ID:** EXP-05  
- **Wymaganie:** Obiekt Expense powinien mieć czytelną reprezentację.  
- **GIVEN:**  
  `Expense(..., expense_date=date(2024, 5, 15), description="Kawa", amount=12.5, category_id=7)`  
- **WHEN:** Wywołuję `str(exp)`.  
- **THEN:** Zwraca `"2024-05-15: Kawa - 12.50PLN (kategoria ID: 7)"`.  

---

### Test Case 12 
- **ID:** EXP-06  
- **Wymaganie:** Nawet puste pola powinny być poprawnie formatowane.  
- **GIVEN:**  
  `Expense(..., description="", amount=0, category_id=0, expense_date=date(2024, 1, 1))`  
- **WHEN:** Wywołuję `str(exp)`.  
- **THEN:** Zwraca `"2024-01-01:  - 0.00PLN (kategoria ID: 0)"`.  

---

### Test Case 13
- **ID:** EXP-07  
- **Wymaganie:** Próba użycia `None` jako daty powinna zostać obsłużona.  
- **GIVEN:** `Expense(expense_date=None, description="Brak daty", amount=10.0, category_id=1)`  
- **WHEN:** Wywołuję `str(exp)`.  
- **THEN:** Może zostać rzucony `TypeError`, ponieważ `None` nie sformatuje się jako data.  


## Repositories – Test Cases

### Test Case 14
- **ID:** BR-01  
- **Wymaganie:** Repozytorium powinno tworzyć tabelę `budgets`, jeśli nie istnieje.  
- **GIVEN:** Nowa baza danych SQLite (`:memory:`).  
- **WHEN:** Tworzę instancję `BudgetRepository`.  
- **THEN:** Tabela `budgets` istnieje (można wstawić rekord bez błędu).  

---

### Test Case 15
- **ID:** BR-02  
- **Wymaganie:** Repozytorium powinno umożliwiać dodanie budżetu.  
- **GIVEN:** Pusta tabela `budgets` i obiekt `Budget(category_id=1, limit_amount=1000.0)`.  
- **WHEN:** Wywołam `add_budget(budget)`.  
- **THEN:**  
  - Rekord zostaje zapisany w bazie.  
  - `budget.budget_id` jest ustawione (nie `None`).  

---

### Test Case 16
- **ID:** BR-03  
- **Wymaganie:** Dodanie budżetu dla tej samej kategorii powinno aktualizować limit.  
- **GIVEN:** `Budget(category_id=1, limit_amount=1000.0)` zapisany w bazie.  
- **WHEN:** Dodam ponownie `Budget(category_id=1, limit_amount=2000.0)`.  
- **THEN:**  
  - Rekord w bazie ma nową wartość `limit_amount=2000.0`.  

---

### Test Case 17
- **ID:** BR-04  
- **Wymaganie:** Repozytorium powinno zwracać budżet dla danej kategorii.  
- **GIVEN:** W bazie istnieje `Budget(category_id=2, limit_amount=500.0)`.  
- **WHEN:** Wywołam `get_budget(2)`.  
- **THEN:** Zwrócony obiekt `Budget` ma `category_id=2` i `limit_amount=500.0`.  

---

### Test Case 18
- **ID:** BR-05  
- **Wymaganie:** Jeśli budżet nie istnieje, metoda ma zwrócić `None`.  
- **GIVEN:** Brak budżetu dla kategorii `99`.  
- **WHEN:** Wywołam `get_budget(99)`.  
- **THEN:** Zwraca `None`.  

---

### Test Case 19
- **ID:** BR-06  
- **Wymaganie:** Repozytorium powinno zwracać wszystkie budżety.  
- **GIVEN:** W bazie są 3 różne budżety (`category_id=1..3`).  
- **WHEN:** Wywołam `get_all_budgets()`.  
- **THEN:**  
  - Lista zawiera 3 elementy.  
  - Każdy element jest obiektem `Budget` z poprawnymi danymi.  

---

### Test Case 20
- **ID:** BR-07  
- **Wymaganie:** Repozytorium powinno usuwać budżet dla danej kategorii.  
- **GIVEN:** Istnieje budżet `Budget(category_id=4, limit_amount=1500.0)`.  
- **WHEN:** Wywołam `delete_budget(4)`.  
- **THEN:**  
  - Rekord zostaje usunięty z bazy.  
  - `get_budget(4)` zwraca `None`.  

---

### Test Case 21
- **ID:** CR-01  
- **Wymaganie:** Repozytorium powinno tworzyć tabelę `categories`, jeśli nie istnieje.  
- **GIVEN:** Nowa baza SQLite (`:memory:`).  
- **WHEN:** Tworzę instancję `CategoryRepository`.  
- **THEN:** Tabela `categories` istnieje (można wstawić rekord bez błędu).  

---

### Test Case 22
- **ID:** CR-02  
- **Wymaganie:** Repozytorium powinno umożliwiać dodanie nowej kategorii.  
- **GIVEN:** Pusta tabela `categories`.  
- **WHEN:** Wywołam `add_category("Jedzenie")`.  
- **THEN:** W bazie istnieje rekord z nazwą `"Jedzenie"`.  

---

### Test Case 23
- **ID:** CR-03  
- **Wymaganie:** Repozytorium powinno zwracać wszystkie kategorie.  
- **GIVEN:** W bazie są 2 rekordy (`"Jedzenie"`, `"Transport"`).  
- **WHEN:** Wywołam `get_all_categories()`.  
- **THEN:** Lista zawiera 2 obiekty `Category` z poprawnymi polami.  

---

### Test Case 24
- **ID:** CR-04  
- **Wymaganie:** Repozytorium powinno zwracać kategorię po ID.  
- **GIVEN:** W bazie istnieje `Category(category_id=1, name="Jedzenie")`.  
- **WHEN:** Wywołam `get_category_by_id(1)`.  
- **THEN:** Zwraca `Category(category_id=1, name="Jedzenie")`.  

---

### Test Case 25
- **ID:** CR-05  
- **Wymaganie:** Repozytorium powinno zwracać `None` dla nieistniejącego ID.  
- **GIVEN:** Brak kategorii o `category_id=99`.  
- **WHEN:** Wywołam `get_category_by_id(99)`.  
- **THEN:** Zwraca `None`.  

---

### Test Case 26
- **ID:** CR-06  
- **Wymaganie:** Repozytorium powinno zwracać nazwę kategorii.  
- **GIVEN:** W bazie istnieje `Category(category_id=1, name="Transport")`.  
- **WHEN:** Wywołam `get_category_name(1)`.  
- **THEN:** Zwraca `"Transport"`.  

---

### Test Case 27
- **ID:** CR-07  
- **Wymaganie:** Dla nieistniejącego ID powinna być zwrócona `"Nieznana kategoria"`.  
- **GIVEN:** Brak kategorii o `category_id=123`.  
- **WHEN:** Wywołam `get_category_name(123)`.  
- **THEN:** Zwraca `"Nieznana kategoria"`.  

---

### Test Case 28
- **ID:** CR-08  
- **Wymaganie:** Repozytorium powinno zwracać ID kategorii.  
- **GIVEN:** W bazie istnieje `Category(category_id=1, name="Jedzenie")`.  
- **WHEN:** Wywołam `get_category_id("Jedzenie")`.  
- **THEN:** Zwraca `1`.  

---

### Test Case 29
- **ID:** CR-09  
- **Wymaganie:** Repozytorium powinno zwracać `0`, jeśli kategoria nie istnieje.  
- **GIVEN:** Brak kategorii `"Luksusy"`.  
- **WHEN:** Wywołam `get_category_id("Luksusy")`.  
- **THEN:** Zwraca `0`.  

---

### Test Case 30
- **ID:** CR-10  
- **Wymaganie:** Repozytorium powinno umożliwiać usunięcie kategorii.  
- **GIVEN:** Istnieje `Category(category_id=1, name="Jedzenie")`.  
- **WHEN:** Wywołam `delete_category(1)`.  
- **THEN:** Rekord znika z tabeli `categories`.  

---

### Test Case 31
- **ID:** CR-11  
- **Wymaganie:** Usunięcie kategorii powinno usunąć również powiązany budżet (przy podanym `budget_repo`).  
- **GIVEN:** Istnieje kategoria `1` i odpowiadający jej rekord w `budgets`.  
- **WHEN:** Wywołam `delete_category(1, budget_repo=mock_budget_repo)`.  
- **THEN:** `budget_repo.delete_budget(1)` zostało wywołane.  

---

### Test Case 32
- **ID:** CR-12  
- **Wymaganie:** Usunięcie kategorii powinno usunąć powiązane wydatki, jeśli `delete_expenses=True`.  
- **GIVEN:** Istnieje `Expense(category_id=2)` w tabeli `expenses`.  
- **WHEN:** Wywołam `delete_category(2, expense_repo=mock_expense_repo, delete_expenses=True)`.  
- **THEN:** Rekord z `expenses` zostaje usunięty.  

---

### Test Case 33
- **ID:** CR-13  
- **Wymaganie:** Usunięcie kategorii powinno ustawić `category_id` wydatków na `"Uncategorized"`, jeśli `delete_expenses=False`.  
- **GIVEN:** Istnieje `Expense(category_id=3)` w tabeli `expenses`.  
- **WHEN:** Wywołam `delete_category(3, expense_repo=mock_expense_repo, delete_expenses=False)`.  
- **THEN:** Rekord w `expenses` ma `category_id="Uncategorized"`.  

---

### Test Case 34
- **ID:** ER-01  
- **Wymaganie:** Repozytorium powinno umożliwiać dodanie poprawnego wydatku.  
- **GIVEN:** Obiekt `Expense(category_id=1, amount=100.0, description="Jedzenie", expense_date="2025-01-01")`.  
- **WHEN:** Wywołam `add_expense(expense)`.  
- **THEN:** Wydatek zostaje dodany do bazy, `expense.expense_id` ustawione automatycznie.  

---

### Test Case 35
- **ID:** ER-02  
- **Wymaganie:** Repozytorium powinno umożliwiać dodanie wydatku z minimalnymi danymi.  
- **GIVEN:** Obiekt `Expense(category_id=1, amount=0.01, description="", expense_date="2025-01-01")`.  
- **WHEN:** Wywołam `add_expense(expense)`.  
- **THEN:** Wydatek zostaje dodany poprawnie.  

---

### Test Case 36
- **ID:** ER-03  
- **Wymaganie:** Repozytorium powinno zgłaszać błąd przy dodaniu wydatku z niepoprawnym `category_id`.  
- **GIVEN:** Obiekt `Expense(category_id=-1, amount=50, description="Błąd", expense_date="2025-01-01")`.  
- **WHEN:** Wywołam `add_expense(expense)`.  
- **THEN:** Zwracany jest błąd constraintu SQLite.  

---

### Test Case 37
- **ID:** ER-04  
- **Wymaganie:** Repozytorium powinno zwracać pustą listę, gdy brak wydatków.  
- **GIVEN:** Pusta tabela `expenses`.  
- **WHEN:** Wywołam `get_all_expenses()`.  
- **THEN:** Zwraca pustą listę.  

---

### Test Case 38
- **ID:** ER-05  
- **Wymaganie:** Repozytorium powinno zwracać wszystkie wydatki.  
- **GIVEN:** W bazie są 2 wydatki.  
- **WHEN:** Wywołam `get_all_expenses()`.  
- **THEN:** Zwraca listę obiektów `Expense` o długości 2.  

---

### Test Case 39
- **ID:** ER-06  
- **Wymaganie:** Repozytorium powinno zwracać wydatki dla istniejącej kategorii.  
- **GIVEN:** W bazie są 2 wydatki dla `category_id=1`.  
- **WHEN:** Wywołam `get_expenses_by_category(1)`.  
- **THEN:** Lista zawiera 2 wydatki.  

---

### Test Case 40
- **ID:** ER-07  
- **Wymaganie:** Repozytorium powinno zwracać pustą listę, jeśli kategoria nie ma wydatków.  
- **GIVEN:** Brak wydatków dla `category_id=99`.  
- **WHEN:** Wywołam `get_expenses_by_category(99)`.  
- **THEN:** Zwraca pustą listę.  

---

### Test Case 41
- **ID:** ER-08  
- **Wymaganie:** Repozytorium powinno zwracać wydatki w podanym zakresie dat.  
- **GIVEN:** W bazie są 2 wydatki w zakresie `2025-01-01 – 2025-01-31`.  
- **WHEN:** Wywołam `get_expenses_by_date_range("2025-01-01", "2025-01-31")`.  
- **THEN:** Lista zawiera 2 wydatki.  

---

### Test Case 42
- **ID:** ER-09  
- **Wymaganie:** Repozytorium powinno zwracać pustą listę, gdy brak wydatków w zakresie dat.  
- **GIVEN:** Brak wydatków w zakresie `2024-01-01 – 2024-01-31`.  
- **WHEN:** Wywołam `get_expenses_by_date_range("2024-01-01", "2024-01-31")`.  
- **THEN:** Zwraca pustą listę.  

---

### Test Case 43
- **ID:** ER-10  
- **Wymaganie:** Repozytorium powinno zwracać wydatki dla daty granicznej.  
- **GIVEN:** W bazie jest wydatek z datą `2025-01-01`.  
- **WHEN:** Wywołam `get_expenses_by_date_range("2025-01-01", "2025-01-01")`.  
- **THEN:** Lista zawiera 1 wydatek.  

---

### Test Case 44
- **ID:** ER-11  
- **Wymaganie:** Repozytorium powinno usuwać istniejący wydatek po ID.  
- **GIVEN:** Wydatek `expense_id=1` istnieje w bazie.  
- **WHEN:** Wywołam `delete_expense(1)`.  
- **THEN:** Wydatek zostaje usunięty.  

---

### Test Case 45
- **ID:** ER-12  
- **Wymaganie:** Usunięcie nieistniejącego wydatku nie powinno powodować błędu.  
- **GIVEN:** Brak wydatku o `expense_id=999`.  
- **WHEN:** Wywołam `delete_expense(999)`.  
- **THEN:** Brak zmian w bazie i brak błędu.  

---

### Test Case 46
- **ID:** ER-13  
- **Wymaganie:** Repozytorium powinno archiwizować wydatki z przedziału dat do pliku archiwum i usuwać je z głównej bazy.  
- **GIVEN:** 3 wydatki w zakresie `2025-01-01 – 2025-01-31`.  
- **WHEN:** Wywołam `archive_expenses("2025-01-01", "2025-01-31")`.  
- **THEN:** 3 rekordy przeniesione do pliku archiwum, usunięte z głównej bazy.  

---

### Test Case 47
- **ID:** ER-14  
- **Wymaganie:** Archiwizacja powinna zwracać `0`, gdy brak wydatków w przedziale.  
- **GIVEN:** Brak wydatków w zakresie `2024-01-01 – 2024-01-31`.  
- **WHEN:** Wywołam `archive_expenses("2024-01-01", "2024-01-31")`.  
- **THEN:** Metoda zwraca `0`, plik archiwum nie został utworzony.  

---

### Test Case 48
- **ID:** ER-15  
- **Wymaganie:** Archiwizacja powinna umożliwiać podanie własnej nazwy pliku archiwum.  
- **GIVEN:** 2 wydatki w zakresie `2025-01-01 – 2025-01-31`.  
- **WHEN:** Wywołam `archive_expenses("2025-01-01", "2025-01-31", archive_db_name="custom_archive")`.  
- **THEN:** Utworzony zostaje plik `custom_archive.db`, dane przeniesione poprawnie.  

---

### Test Case 49
- **ID:** ER-16  
- **Wymaganie:** Archiwizacja powinna nadpisywać istniejący plik archiwum.  
- **GIVEN:** Istnieje już plik `archive_20250101_20250131.db`.  
- **WHEN:** Wywołam `archive_expenses("2025-01-01", "2025-01-31")`.  
- **THEN:** Istniejący plik zostaje nadpisany nowym, dane przeniesione poprawnie.  

---

## Services – Test Cases

### Test Case 50
- **ID:** AM-01  
- **Wymaganie:** Archiwizacja powinna przenieść wszystkie wydatki w poprawnym zakresie dat.  
- **GIVEN:** W repozytorium są 3 wydatki w zakresie `2025-01-01 – 2025-01-31`.  
- **WHEN:** Wywołam `archive("2025-01-01", "2025-01-31")`.  
- **THEN:** Zwraca `3`, a metoda `ExpenseRepository.archive_expenses` została wywołana raz z tymi parametrami.  

---

### Test Case 51
- **ID:** AM-02  
- **Wymaganie:** Archiwizacja powinna zwrócić `0`, jeśli brak wydatków w zakresie dat.  
- **GIVEN:** W repozytorium brak wydatków w zakresie `2024-01-01 – 2024-01-31`.  
- **WHEN:** Wywołam `archive("2024-01-01", "2024-01-31")`.  
- **THEN:** Zwraca `0`, brak błędów.  

---

### Test Case 52
- **ID:** AM-03  
- **Wymaganie:** Archiwizacja powinna umożliwiać podanie własnej nazwy pliku archiwum.  
- **GIVEN:** W repozytorium są wydatki w zakresie `2025-02-01 – 2025-02-28`.  
- **WHEN:** Wywołam `archive("2025-02-01", "2025-02-28", archive_db_name="custom_archive")`.  
- **THEN:** Repozytorium `ExpenseRepository.archive_expenses` wywołane z przekazaną nazwą pliku, zwrócona liczba przeniesionych rekordów.  

---

### Test Case 53
- **ID:** AM-04  
- **Wymaganie:** Archiwizacja powinna propagować wyjątki repozytorium.  
- **GIVEN:** `ExpenseRepository.archive_expenses` rzuca wyjątek (np. błąd połączenia z bazą).  
- **WHEN:** Wywołam `archive(start_date, end_date)`.  
- **THEN:** Wyjątek zostaje propagowany dalej, metoda `archive` nie przechwytuje błędu.  

---

### Test Case 54
- **ID:** BM-01  
- **Wymaganie:** `set_budget` powinien utworzyć obiekt `Budget` z podanym `category_id` i `limit` oraz wywołać `budget_repo.add_budget`.  
- **GIVEN:** `budget_repo` – mock; `expense_repo` – mock; instancja `BudgetManager(budget_repo=mock_budget_repo, expense_repo=mock_expense_repo)`.  
- **WHEN:** Wywołuję `set_budget(category_id=5, limit=1234.56)`.  
- **THEN:**  
  - `mock_budget_repo.add_budget(...)` została wywołana dokładnie raz.  
  - Przekazany obiekt ma `category_id == 5` i `limit_amount == 1234.56`.

---

### Test Case 55
- **ID:** BM-02  
- **Wymaganie:** `remaining_budget` powinien zwracać `None`, jeśli dla danej kategorii nie istnieje budżet.  
- **GIVEN:** `budget_repo.get_budget(category_id)` zwraca `None`.  
- **WHEN:** Wywołuję `remaining_budget(category_id=10)`.  
- **THEN:** Zwraca `None`.  
- **Dodatkowo:** `expense_repo.get_expenses_by_category` **nie jest** wywoływane (opcjonalnie: można asercją sprawdzić brak wywołania).

---

### Test Case 56
- **ID:** BM-03  
- **Wymaganie:** Gdy istnieje budżet, ale brak wydatków w kategorii, `remaining_budget` zwraca równą `limit_amount` wartość.  
- **GIVEN:** `budget_repo.get_budget(2)` zwraca `Budget(category_id=2, limit_amount=1000.0)`; `expense_repo.get_expenses_by_category(2)` zwraca `[]`.  
- **WHEN:** Wywołuję `remaining_budget(2)`.  
- **THEN:** Zwraca `1000.0`.

---

### Test Case 57
- **ID:** BM-04  
- **Wymaganie:** `remaining_budget` sumuje wydatki i odejmuje je od limitu.  
- **GIVEN:** `budget_repo.get_budget(3)` zwraca `Budget(category_id=3, limit_amount=1000.0)`; `expense_repo.get_expenses_by_category(3)` zwraca listę wydatków o kwotach `[100.0, 200.5]`.  
- **WHEN:** Wywołuję `remaining_budget(3)`.  
- **THEN:** Zwraca `699.5` (1000.0 - (100.0 + 200.5)).  

---

### Test Case 58
- **ID:** BM-05  
- **Wymaganie:** Jeśli suma wydatków równa jest limitowi, metoda zwraca `0.0`.  
- **GIVEN:** `budget_repo.get_budget(4)` zwraca `Budget(..., limit_amount=300.0)`; `expense_repo.get_expenses_by_category(4)` zwraca wydatki `[100.0, 200.0]`.  
- **WHEN:** Wywołuję `remaining_budget(4)`.  
- **THEN:** Zwraca `0.0`.

---

### Test Case 59
- **ID:** BM-06  
- **Wymaganie:** Jeśli suma wydatków przekracza limit, metoda zwraca wartość ujemną (przekroczenie).  
- **GIVEN:** `budget_repo.get_budget(6)` zwraca `Budget(..., limit_amount=500.0)`; `expense_repo.get_expenses_by_category(6)` zwraca wydatki `[300.0, 250.0]`.  
- **WHEN:** Wywołuję `remaining_budget(6)`.  
- **THEN:** Zwraca `-50.0` (500.0 - 550.0).

---

### Test Case 60
- **ID:** BM-07  
- **Wymaganie:** `check_budget` powinien zwrócić `True` jeśli nie ma ustawionego budżetu (brak limitu → brak blokady).  
- **GIVEN:** `budget_repo.get_budget(7)` zwraca `None`.  
- **WHEN:** Wywołuję `check_budget(7, amount=1000.0)`.  
- **THEN:** Zwraca `True`.

---

### Test Case 61
- **ID:** BM-08  
- **Wymaganie:** `check_budget` zwraca `True` jeśli `amount <= remaining`.  
- **GIVEN:** `remaining_budget(8)` (pośrednio: `budget_repo.get_budget(8)` + `expense_repo`) daje `remaining = 150.0`.  
- **WHEN:** Wywołuję `check_budget(8, amount=150.0)` oraz `check_budget(8, amount=100.0)`.  
- **THEN:** Oba wywołania zwracają `True`.

---

### Test Case 62
- **ID:** BM-09  
- **Wymaganie:** `check_budget` zwraca `False` gdy `amount > remaining`.  
- **GIVEN:** `remaining_budget(9)` zwraca `remaining = 50.0`.  
- **WHEN:** Wywołuję `check_budget(9, amount=51.0)`.  
- **THEN:** Zwraca `False`.

---

### Test Case 63
- **ID:** BM-10  
- **Wymaganie:** `get_budget` ma delegować żądanie do `budget_repo.get_budget`.  
- **GIVEN:** `budget_repo.get_budget(11)` skonfigurowany jako mock zwracający `Budget(category_id=11, limit_amount=200.0)`.  
- **WHEN:** Wywołuję `get_budget(11)`.  
- **THEN:** Zwraca wartość zwróconą przez `budget_repo.get_budget` oraz `budget_repo.get_budget` zostało wywołane raz z parametrem `11`.

---

### Test Case 64
- **ID:** BM-11  
- **Wymaganie:** `remaining_budget` powinien wywołać `budget_repo.get_budget` i `expense_repo.get_expenses_by_category` w tym porządku (albo przynajmniej oba).  
- **GIVEN:** mocki dla obu repozytoriów zwracające testowe dane.  
- **WHEN:** Wywołuję `remaining_budget(category_id)`.  
- **THEN:** Oba mocki zostały wywołane (można asercją sprawdzić `assert_called_once_with` dla każdego).  

---

### Test Case 65
- **ID:** BM-12  
- **Wymaganie:** Metody poprawnie obsługują limit `0`.  
- **GIVEN:** `budget_repo.get_budget(12)` zwraca `Budget(limit_amount=0.0)`; brak wydatków.  
- **WHEN:** Wywołuję `remaining_budget(12)` oraz `check_budget(12, amount=0.0)` i `check_budget(12, amount=0.01)`.  
- **THEN:** `remaining_budget` zwraca `0.0`; `check_budget(..., 0.0)` → `True`; `check_budget(..., 0.01)` → `False`.

---

### Test Case 66
- **ID:** EM-01  
- **Wymaganie:** Funkcja `sum_expenses` powinna poprawnie obliczać sumę kwot.  
- **GIVEN:** Lista wydatków: `[100.0, 50.5, 20.0]`.  
- **WHEN:** Wywołam `sum_expenses(expenses)`.  
- **THEN:** Wynik to `170.5`.  

---

### Test Case 67
- **ID:** EM-02  
- **Wymaganie:** Funkcja `sum_expenses` powinna zwrócić `0.0` dla pustej listy.  
- **GIVEN:** Pusta lista wydatków.  
- **WHEN:** Wywołam `sum_expenses([])`.  
- **THEN:** Wynik to `0.0`.  

---

### Test Case 68
- **ID:** EM-03  
- **Wymaganie:** Dodawanie wydatku powinno tworzyć obiekt i zapisać go w repozytorium.  
- **GIVEN:** Repozytorium mockowane.  
- **WHEN:** Wywołam `add_expense(100.0, "2025-01-10", 1, "Zakupy")`.  
- **THEN:** Repozytorium `add_expense` zostało wywołane raz z obiektem `Expense` o podanych parametrach.  

---

### Test Case 69
- **ID:** EM-04  
- **Wymaganie:** Pobieranie wszystkich wydatków powinno zwracać listę z repozytorium.  
- **GIVEN:** Repozytorium zwraca listę `[Expense1, Expense2]`.  
- **WHEN:** Wywołam `get_all_expenses()`.  
- **THEN:** Wynik to ta sama lista `[Expense1, Expense2]`.  

---

### Test Case 70
- **ID:** EM-05  
- **Wymaganie:** Usuwanie wydatku powinno wywołać odpowiednią metodę repozytorium.  
- **GIVEN:** Repozytorium mockowane.  
- **WHEN:** Wywołam `delete_expense(42)`.  
- **THEN:** Repozytorium `delete_expense` zostało wywołane raz z ID `42`.  

---

### Test Case 71
- **ID:** EM-06  
- **Wymaganie:** Filtrowanie powinno zwracać wydatki w zakresie dat.  
- **GIVEN:** Repozytorium zwraca 3 wydatki z datami: `2025-01-01`, `2025-01-15`, `2025-02-01`.  
- **WHEN:** Wywołam `filter_expenses(start_date="2025-01-10", end_date="2025-01-31")`.  
- **THEN:** Wynik zawiera tylko wydatek z datą `2025-01-15`.  

---

### Test Case 72
- **ID:** EM-07  
- **Wymaganie:** Filtrowanie po kategorii powinno zwracać tylko pasujące wydatki.  
- **GIVEN:** Repozytorium zwraca 3 wydatki o kategoriach: `1`, `2`, `1`.  
- **WHEN:** Wywołam `filter_expenses(category_id=1)`.  
- **THEN:** Wynik zawiera tylko wydatki z kategorią `1`.  

---

### Test Case 73
- **ID:** EM-08  
- **Wymaganie:** Filtrowanie po minimalnej i maksymalnej kwocie powinno działać poprawnie.  
- **GIVEN:** Repozytorium zwraca wydatki o kwotach: `50.0`, `100.0`, `200.0`.  
- **WHEN:** Wywołam `filter_expenses(min_amount=60.0, max_amount=150.0)`.  
- **THEN:** Wynik zawiera tylko wydatek `100.0`.  

---

### Test Case 74
- **ID:** EM-09  
- **Wymaganie:** Filtrowanie po fragmencie opisu powinno działać niezależnie od wielkości liter.  
- **GIVEN:** Repozytorium zwraca wydatki z opisami: `"Zakupy spożywcze"`, `"Rachunek za prąd"`.  
- **WHEN:** Wywołam `filter_expenses(description_contains="ZAKUPY")`.  
- **THEN:** Wynik zawiera tylko `"Zakupy spożywcze"`.  

---

### Test Case 75
- **ID:** EM-10  
- **Wymaganie:** Filtrowanie z wieloma kryteriami powinno zwracać wydatki spełniające wszystkie warunki.  
- **GIVEN:** Repozytorium zwraca 4 wydatki o różnych datach, kwotach i opisach.  
- **WHEN:** Wywołam `filter_expenses(start_date="2025-01-01", category_id=2, min_amount=50.0)`.  
- **THEN:** Wynik zawiera tylko te wydatki, które spełniają wszystkie trzy kryteria jednocześnie.  

---

### Test Case 76
- **ID:** RG-01  
- **Wymaganie:** Miesięczny raport powinien poprawnie sumować kwoty i rozdzielać je wg kategorii.  
- **GIVEN:** Repozytorium zwraca 3 wydatki w styczniu 2025 o kwotach 100, 200 i 50 w kategoriach `1`, `2`, `1`. Kategorie mają nazwy: `Żywność`, `Transport`.  
- **WHEN:** Wywołam `generate_monthly_report(2025, 1)`.  
- **THEN:**  
  - `total_amount = 350`.  
  - `by_category = {"Żywność": 150, "Transport": 200}`.  

---

### Test Case 77
- **ID:** RG-02  
- **Wymaganie:** Miesięczny raport dla pustego okresu powinien zwrócić `0` i pustą mapę kategorii.  
- **GIVEN:** Repozytorium zwraca pustą listę dla lutego 2025.  
- **WHEN:** Wywołam `generate_monthly_report(2025, 2)`.  
- **THEN:**  
  - `total_amount = 0`.  
  - `by_category = {}`.  

---

### Test Case 78
- **ID:** RG-03  
- **Wymaganie:** Raport kategorii powinien sumować tylko wydatki z danej kategorii.  
- **GIVEN:** Repozytorium zwraca wydatki dla kategorii `1`: 50, 70. Nazwa kategorii: `Żywność`.  
- **WHEN:** Wywołam `generate_category_report(1)`.  
- **THEN:**  
  - `total_amount = 120`.  
  - `by_category = {"Żywność": 120}`.  

---

### Test Case 79
- **ID:** RG-04  
- **Wymaganie:** Raport customowy powinien uwzględniać wydatki tylko z podanego zakresu dat.  
- **GIVEN:** Repozytorium zwraca wydatki w dniach `2025-01-05`, `2025-01-20`, `2025-02-01`.  
- **WHEN:** Wywołam `generate_custom_report(2025-01-01, 2025-01-31)`.  
- **THEN:** Zwrócone są tylko dwa pierwsze wydatki ze stycznia.  

---

### Test Case 80
- **ID:** RG-05  
- **Wymaganie:** Predykcja wydatków powinna zwrócić pustą listę, gdy brak danych historycznych.  
- **GIVEN:** Repozytorium zwraca pustą listę wydatków.  
- **WHEN:** Wywołam `predict_future_expenses(3)`.  
- **THEN:**  
  - `predicted_months = []`.  
  - `predicted_amounts = []`.  

---
### Test Case 81
- **ID:** RG-06  
- **Wymaganie:** Predykcja wydatków powinna generować poprawne etykiety miesięcy.  
- **GIVEN:** Repozytorium zwraca wydatki tylko z miesięcy `2025-01`, `2025-02`, `2025-03`.  
- **WHEN:** Wywołam `predict_future_expenses(2)`.  
- **THEN:**  
  - `predicted_months = ["2025-04", "2025-05"]`.  
  - `predicted_amounts` to lista dwóch wartości zwróconych przez model.  

---

### Test Case 82
- **ID:** RG-07  
- **Wymaganie:** Raport budżetu powinien obliczać sumę wydatków i różnicę względem limitu.  
- **GIVEN:** Repozytorium zwraca wydatki kategorii `1`: 100, 200. Budżet dla `1` to 500. Nazwa kategorii: `Żywność`.  
- **WHEN:** Wywołam `generate_budget_report(1)`.  
- **THEN:**  
  - `total_amount = 300`.  
  - `budget_limit = 500`.  
  - `remaining = 200`.  
  - `by_category = {"Żywność": 300}`.  

---

### Test Case 83
- **ID:** RG-08  
- **Wymaganie:** Raport budżetu powinien zwracać pusty słownik dla `None` jako `category_id`.  
- **GIVEN:** Wywołanie `generate_budget_report(None)`.  
- **WHEN:** Metoda uruchamiana.  
- **THEN:** Zwraca `{}`.  

---

### Test Case 84
- **ID:** RG-09  
- **Wymaganie:** Raport anomalii powinien poprawnie oznaczać wartości odstające metodą IQR.  
- **GIVEN:** Repozytorium zwraca wydatki o kwotach: `10, 12, 11, 300`. Kategorie mają nazwy.  
- **WHEN:** Wywołam `generate_outlier_report()`.  
- **THEN:**  
  - `outliers` zawiera wydatek 300.  
  - `normal` zawiera 10, 12, 11.  

---

### Test Case 85
- **ID:** RG-10  
- **Wymaganie:** Raport anomalii powinien zwracać pusty słownik, gdy brak wydatków.  
- **GIVEN:** Repozytorium zwraca pustą listę wydatków.  
- **WHEN:** Wywołam `generate_outlier_report()`.  
- **THEN:** Wynik to `{}`.  

---

### Test Case 86
- **ID:** RG-11  
- **Wymaganie:** Raport sumaryczny powinien agregować wszystkie wydatki wg kategorii.  
- **GIVEN:** Repozytorium zwraca 3 wydatki: `Żywność=100`, `Transport=50`, `Żywność=30`.  
- **WHEN:** Wywołam `generate_total_summary()`.  
- **THEN:**  
  - `total_amount = 180`.  
  - `by_category = {"Żywność": 130, "Transport": 50}`.  

---

