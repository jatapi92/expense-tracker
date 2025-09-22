# Expense Tracker

Aplikacja do zarządzania wydatkami i budżetem domowym zbudowana w Pythonie i Streamlit.  
Umożliwia dodawanie wydatków, zarządzanie kategoriami, budżetem, raportowanie i archiwizację.  

---

## Uruchomienie lokalne

### 1. Klonowanie repozytorium
``` bash
git clone https://github.com/jatapi92/expense_tracker.git
cd expense_tracker
```
### 2. Utworzenie środowiska wirtualnego
``` bash
python -m venv .venv
source .venv/bin/activate      # Linux / macOS
.venv\Scripts\activate         # Windows
```
### 3. Instalacja zależności
``` bash
pip install -r requirements.txt
```
### 4. Uruchomienie aplikacji
```bash
streamlit run Home.py
```
Aplikacja będzie dostępna pod adresem:
http://localhost:8501

---

## Uruchomienie w Dockerze
### 1. Budowanie obrazu
``` bash
docker-compose build
```
### 2. Uruchomienie kontenera
``` bash
docker-compose up
```
Aplikacja będzie dostępna pod adresem:
http://localhost:8501

### 3. Uruchomienie w tle (detached mode)
``` bash
docker-compose up -d
```
### 4. Zatrzymanie i usunięcie kontenerów
``` bash
docker-compose down
```

---

## Struktura projektu
```bash
expense_tracker/
├── app/
│   ├── models/          # definicje modeli (Budget, Expense, Category)
│   ├── repositories/    # repozytoria do komunikacji z bazą danych
│   ├── services/        # logika biznesowa (managerowie, generator raportów)
│   ├── pages/           # strony aplikacji Streamlit
│   └── __init__.py
├── data/                # baza danych SQLite (mapowana w Dockerze)
├── tests/               # testy jednostkowe
├── Home.py              # strona główna aplikacji
├── requirements.txt     # zależności projektu
├── Dockerfile           # definicja obrazu Dockera
├── docker-compose.yml   # konfiguracja Docker Compose
└── README.md            # dokumentacja projektu
```

---

## Konfiguracja bazy danych
Domyślnie baza danych SQLite expenses.db tworzona jest w katalogu data/.

W Dockerze katalog ./data jest mapowany jako wolumen do /app/data.

---

## Technologie
Python 3.11

Streamlit – interfejs użytkownika

SQLite – baza danych

Pandas / NumPy – analiza danych

Plotly – wizualizacja danych 

Docker / Docker Compose – konteneryzacja

---

## Autor
Projekt przygotowany w ramach zajęć Programowanie Wysokiego Poziomu II.