import os

# katalog główny projektu (tam, gdzie jest Home.py)
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# katalog na dane
DATA_DIR = os.path.join(BASE_DIR, "data")
os.makedirs(DATA_DIR, exist_ok=True)  # utworzy folder, jeśli go nie ma

# pełna ścieżka do bazy
DB_PATH = os.path.join(DATA_DIR, "expenses.db")
DB_PATH_ARCH = os.path.join(DATA_DIR)