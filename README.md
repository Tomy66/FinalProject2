# Task Manager Application

Aplikacja do zarządzania zadaniami. Umożliwia użytkownikom tworzenie, edytowanie, usuwanie oraz śledzenie swoich zadań. Aplikacja posiada system użytkowników, dzięki czemu każdy użytkownik może mieć swoje własne zadania.

## Funkcjonalności

1. **Logowanie**: Użytkownicy mogą się zarejestrować, a następnie zalogować w celu zarządzania swoimi zadaniami. Na potrzeby projektu został stworzony następujący profil: **Nazwa użytkownika: user |
Hasło: projekt123**
2. **Zarządzanie zadaniami**: Użytkownicy mogą:
   - Tworzyć nowe zadania.
   - Edytować istniejące zadania.
   - Usuwać zadania.
3. **Wprowadzenie dat**: Możliwośc wprowadzenia daty do której dane zadanie powinno zostać wykonane.
4. **Priorytety zadań**: Możliwość przypisania priorytetu do zadań (Niski, Średni, Wysoki, Krytyczny).
5. **Podgląd zadań**: Użytkownicy mogą zobaczyć listę swoich zadań.
6. **Responsive Design**: Aplikacja jest responsywna i działa na różnych urządzeniach, w tym komputerach i urządzeniach mobilnych.

## Wymagania

Aby uruchomić aplikację lokalnie, musisz mieć zainstalowane następujące oprogramowanie:

- **Python** (w wersji 3.7 lub wyższej)
- **Django** (w wersji 5.2 lub wyższej)
- **SQLite** (baza danych używana w tej aplikacji, domyślnie dostępna w Pythonie)

## Instalacja i uruchamianie aplikacji lokalnie

1. **Klonowanie repozytorium**:
   Aby rozpocząć, sklonuj repozytorium aplikacji na swoje lokalne urządzenie:
   ```bash
   git clone https://github.com/Tomy66/FinalProject2.git
2. **Utworzenie wirtualnego środowiska**:
Przejdź do katalogu aplikacji i utwórz wirtualne środowisko:

 -   cd nazwa_aplikacji
     python -m venv .venv


3. **Aktywacja wirtualnego środowiska**:
Aktywuj wirtualne środowisko:

- Na systemie Windows:

    .venv\Scripts\activate


-   Na systemie macOS/Linux:

    source .venv/bin/activate


4. **Instalacja zależności**:
Zainstaluj wymagane zależności:

- pip install -r requirements.txt


5. **Migracje bazy danych**:
Aby utworzyć bazę danych, uruchom migracje:

- python manage.py migrate


6. **Uruchomienie aplikacji**:
Teraz możesz uruchomić aplikację lokalnie:

- python manage.py runserver


7. **Dostęp do aplikacji**:
Otwórz przeglądarkę i przejdź pod adres:

- http://127.0.0.1:8000/