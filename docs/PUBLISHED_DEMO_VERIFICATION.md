# Demo pobrane z GitHub — kontrola uruchomienia

1 grudnia 2026 r. pobrano pakiet Demo przez GitHub CLI z rzeczywistego prywatnego Release v1.0.0, opublikowanego na tym etapie jako prerelease podczas przesyłania Research.

W nowym klonie repozytorium wykonano automatyczne pobranie, rozpakowanie i weryfikację SHA-256 wszystkich 37 ścieżek Demo. Użyto wcześniej niezależnie zainstalowanego i sprawdzonego venv oraz odrębnej lokalnej kopii datasetu v6. `prepare_data.py` potwierdził 15 586 plików i zapisany podział danych. Nie wykonywano ponownej instalacji wszystkich zależności ani treningu.

Wyniki: **PASS** dla trzech modeli, czterech klas smoke testu i uruchomienia Gradio z HTTP 200. Wszystkie klasy zgodne z VI; minimalne IoU boxów około 0,999799, IoU masek 1,0. W smoke sprawdzono również Grad-CAM jednego przypadku. Pozostałe metody XAI i CPU testowano przed publikacją na identycznych checkpointach, jak opisano w VERIFICATION.md.

Dowód maszynowy: [published_demo_verification.json](published_demo_verification.json). Pełny pakiet Research jest przesyłany osobno; końcowa weryfikacja całego stabilnego wydania zostanie dodana po ukończeniu wszystkich części. Osoby z dostępem do prywatnego repozytorium mogą już korzystać z Quick Start i pakietu `demo`.
