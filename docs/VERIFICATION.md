# Weryfikacja przenośnej dystrybucji

> Raport z etapu przygotowania dystrybucji. Późniejsze potwierdzenie CC BY 4.0 dla datasetu v6 opisano w [LICENSES_AND_PRIVACY.md](LICENSES_AND_PRIVACY.md), a zakończoną publikację i pobieranie w [PUBLISHED_VERIFICATION.md](PUBLISHED_VERIFICATION.md).

Data: 1 grudnia 2026 r. Testy wykonano lokalnie w odrębnym katalogu i nowym venv; nie zmieniano oryginalnego środowiska.

## Instalacja i zgodność środowiska

`setup.sh cuda` zakończony powodzeniem: Python 3.13.18, PyTorch 2.15.0+cu132, Torchvision 0.29.2+cu132, Gradio 6.5.1. `pip check`: brak błędów. Importy bibliotek badawczych, operacja tensorowa CUDA i torchvision NMS: PASS. Pełny stan po instalacji: [verification_installed.txt](../environment/verification_installed.txt). Sterownik 617.71; RTX 5090 Laptop GPU 24 GB; Ubuntu 26.04.1 WSL2. Build zgłasza architektury sm_75, sm_80, sm_86, sm_90, sm_100, sm_120. Innych fizycznych kart nie testowano; dostępność architektury nie zastępuje testu na danym urządzeniu.

## Integralność i dane

SHA-256 wszystkich plików obu manifestów: PASS. Dataset v6: 15 586 plików zgodnych z manifestem, fingerprint podziału zgodny. Do testów skopiowano dataset w nowe położenie; nie korzystano z pierwotnego cache podczas inferencji. Zdalnego pobrania datasetu od zera nie wykonywano, wykorzystano zweryfikowaną lokalną v6; metadane licencji online pozostały niedostępne. Procedura pobierania jest przypięta do wersji i nie akceptuje innego manifestu.

## Główne modele i smoke test

CUDA: **PASS**. Wczytano wszystkie trzy checkpointy. Cztery klasy zgodne z VI, minimalny IoU boxów **0.99979868**, IoU masek **1,0**. Maksymalna różnica prawdopodobieństwa wobec referencyjnych predykcji VI: **1.32963923e-07**. Zgodność z historycznym smoke testem VIII: PASS (identyfikatory, klasy, liczby boxów, IoU boxów/masek; porównanie numeryczne z tolerancją 1e-5, czasy nie są porównywane). [Smoke CUDA](smoke_cuda.csv), [kontrole techniczne](technical_checks.json).

CPU: **PASS**, trzy modele, cztery obrazy. Test przeprowadzono na tym samym buildzie cu132 z obliczeniami CPU/FP32, bez użycia GPU do inferencji. Nie wykonano drugiej pełnej instalacji buildów `+cpu`. [Smoke CPU](smoke_cpu.csv). Nie zmieniano progów ani temperatur.

## Explainable AI i eksport

CUDA i CPU: Grad-CAM, Grad-CAM++, grupowy SHAP, grupowy LIME, U-Net++ Grad-CAM, U-Net++ Occlusion i YOLO Occlusion — PASS. Testy sprawdzały kształt 256×256 i skończoność map; wykonano rzeczywiste perturbacje, bez zmniejszania parametrów XAI. ZIP z JSON, maską i mapami przechodzi kontrolę integralności. Nie jest to niezależna ocena naukowej poprawności wyjaśnień. [GPU](verification_cuda.json), [CPU](verification_cpu.json).

## Gradio i notebook

Gradio 6.5.1: zbudowanie interfejsu, start na localhost, odpowiedź HTTP 200 i zamknięcie serwera — PASS na CUDA i CPU. Inferencja i eksport zostały sprawdzone przez te same funkcje, których używa callback UI; nie przeprowadzono ręcznego klikania całego interfejsu w przeglądarce. Osiem osadzonych wykresów notebooka obejrzano: są wykresami zbiorczymi, bez MRI.

Cały notebook wykonano w odrębnym kernelu Jupyter z wyłączonym serwerem i włączonym smoke testem: PASS. **87** historycznych komórek kodu ma wyłącznie warunek `if False`; aktywne komórki nie mają wywołań treningu, backward ani kroku optymalizatora. Lokalny fit regresji Ridge jest częścią LIME. Usunięto aktywną komórkę `%pip install`. Brak odwołań aktywnego kodu do pierwotnych katalogów użytkownika lub `/content`. Brak katalogu projektu powoduje czytelny błąd; brak datasetu/artefaktów zatrzymuje start, bez fallbacku treningowego.

## Zachowane modele porównawcze

`reevaluate.py --limit 4`: **15/15** zamrożonych konfiguracji zakończyło inferencję i obliczenie metryk na czterech obrazach (po jednym z klasy). To techniczny test ładowania i evaluatorów, nie pełna ewaluacja i nie nowe wyniki skuteczności. Definicje evaluatorów są pobierane z komórek VI tego samego notebooka. Pełnego testu, Optuny, ablation, treningów, ponownego bootstrapu ani dopasowania temperatur nie wykonywano. Nie wszystkie zachowane dodatkowe checkpointy seedów uruchamiano oddzielnie; ich integralność sprawdzono SHA-256.

## Pakiety i ograniczenia końcowe

Osobny test `BRISC2025-portability-check` sprawdza rozpakowanie lokalnych assetów Release i weryfikację obu kompletnych manifestów. Samo Demo uruchamia smoke test i HTTP Gradio z rozpakowanych plików w tym kolejnym katalogu; dataset wskazuje wyłącznie nową kopię danych. Wynik: [portability_check.json](portability_check.json). Zdalne pobieranie prywatnych assetów przez GitHub CLI można ostatecznie sprawdzić dopiero po zatwierdzonej publikacji; nie jest przedstawiane jako już wykonane.

Licencja konkretnej wersji datasetu i jej warunki dotyczące wag nie zostały potwierdzone; MRI wykluczono. Nie czytano wartości potencjalnie identyfikujących pól EXIF ani plików uwierzytelniających. [Szczegóły licencji i prywatności](LICENSES_AND_PRIVACY.md).
