## Plan: Dodanie testów FastAPI

TL;DR - Co, dlaczego i jak: Dodajemy testy backendu do katalogu `tests/`, korzystając z `pytest` i `fastapi.testclient` (synchronowy klient). Testy będą importować aplikację z `src/app.py` jako `src.app`. Dodatkowo dodamy `pytest` do `requirements.txt` (CI sprawdza jego obecność). Testy będą izolować/odtwarzać stan aplikacji między przypadkami testowymi przy użyciu fixture. Testy będą zorganizowane zgodnie ze wzorcem Arrange-Act-Assert (AAA) — każda funkcja testowa będzie wyraźnie podzielona na sekcje Arrange, Act i Assert.

**Steps**
1. Dodać `pytest` do `requirements.txt` — to zapewni zgodność z workflow CI.
2. Utworzyć katalog `tests/` w repozytorium (root repo).
3. Dodać plik `tests/test_app.py` z zestawem testów integracyjnych korzystających z `fastapi.testclient.TestClient` i importem `src.app.app`. Testy będą stosować wzorzec AAA (Arrange-Act-Assert) — wyraźne sekcje Arrange, Act i Assert w każdej funkcji testowej.
4. Dodać fixture `reset_state` w `tests/conftest.py`, która resetuje lub przywraca stan aplikacji (np. kopiowanie oryginalnych danych lub re-inicjalizacja struktur w `src.app`). *depends on step 3*
5. Napisać testy pokrywające kluczowe ścieżki: `GET /activities`, `POST /activities/{name}/signup`, `DELETE /activities/{name}/participants` oraz scenariusze edge-case (np. signup dla nieistniejącej aktywności).
6. Uruchomić lokalnie `pip install -r requirements.txt` i `pytest -q` w celu weryfikacji; poprawić testy jeśli wymagane.

**Relevant files**
- `/requirements.txt` — dodać `pytest`.
- `/pytest.ini` — istnieje i ustawia `pythonpath = .` (bez zmian wymaganych).
- `/src/app.py` — główna aplikacja FastAPI; import jako `from src.app import app` w testach.
- `/tests/test_app.py` — nowy plik z testami (do utworzenia).
- `/tests/conftest.py` — nowy plik z fixture do resetowania stanu (do utworzenia).

**Verification**
1. `pip install -r requirements.txt` — sprawdź, że `pytest` jest zainstalowany.
2. `pytest -q` — wszystkie testy powinny przejść.
3. Sprawdzenie CI: workflow w repo wymaga istnienia katalogu `tests/` i `pytest` w `requirements.txt`.
4. Dodatkowo uruchomić testy w różnych kolejnościach by upewnić się, że fixture resetuje stan poprawnie.

**Decisions / assumptions**
- Używamy synchronowego `TestClient` (prostszy do uruchamiania w tym repo). Alternatywa: `httpx.AsyncClient` — jeśli aplikacja ma ważne async-only ścieżki.
- Testy importują aplikację jako `from src.app import app` (konfiguracja `pytest.ini` umożliwia import z `src`).
- Aplikacja używa w pamięci struktur (słowników) do przechowywania stanu — dlatego potrzebna jest fixture do resetu stanu między testami.
- Testy będą stosować wzorzec Arrange-Act-Assert (AAA) — ułatwia czytelność i separację etapów testów.

**Further Considerations**
1. Jeśli wolisz asynchroniczne testy, zmienić na `httpx.AsyncClient` i dodać `pytest-asyncio` do `requirements.txt`.
2. Możemy dodać prosty skrypt `tests/run_tests.sh` (opcjonalnie) z komendami uruchomienia testów.
3. Jeśli chcesz, mogę teraz zaimplementować pliki testów i zaktualizować `requirements.txt` — potwierdź preferencje (poniżej zadaję krótkie pytania wyboru).
