# Wersja Pythona
FROM python:3.11-slim

# Ustaw katalog roboczy
WORKDIR /app

# Skopiuj pliki projektu
COPY . /app

# Zainstaluj wymagania
RUN pip install --no-cache-dir -r requirements.txt

# Otwórz port dla Streamlit
EXPOSE 8501

# Uruchamianie aplikacji
CMD ["streamlit", "run", "Home.py", "--server.port=8501", "--server.address=0.0.0.0"]
