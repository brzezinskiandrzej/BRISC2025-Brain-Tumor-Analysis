# Audyt i selekcja artefaktów

> Raport z etapu przygotowania dystrybucji. Późniejsze potwierdzenie CC BY 4.0 dla datasetu v6 opisano w [LICENSES_AND_PRIVACY.md](LICENSES_AND_PRIVACY.md), a zakończoną publikację i pobieranie w [PUBLISHED_VERIFICATION.md](PUBLISHED_VERIFICATION.md).

Źródła odczytywano wyłącznie ze wskazanych katalogów projektu Ubuntu, przygotowanych danych, lokalnych wyników WSL, wyników na dysku C oraz konkretnego cache KaggleHub. Nie przeszukiwano niepowiązanych katalogów użytkownika ani całego C.

## Ubuntu i dysk C

Porównano 100 plików wynikowych z C z odpowiednikami WSL: **100 identycznych SHA-256, 0 różnic, 0 plików dostępnych wyłącznie na C**. WSL ma 2482 dodatkowe pliki, w tym etapy V–VIII. Wynik: [source_comparison.json](source_comparison.json). Głównym źródłem są kompletne wyniki WSL; pliki wspólne są równoważne bajtowo. Nie wybierano wersji wyłącznie po dacie.

Dataset v6 i finalny notebook pochodzą z Ubuntu. Identyfikatory: podział `7399cf02394605c8`, detekcja `62e362ece20b1bf2`, segmentacja `d18b7c9639b5e3b9`, optymalizacja `a43ff90a8d76e776`, freeze/test/demo `6122b562cf98b9f4`, XAI `b1a588f73446b99c`. Dodatkowy katalog segmentacji o innym ID nie zastępuje zamrożonego zestawu; jego zachowany raport nie jest używany do wyboru modeli. Lokalnych audytowych ZIP VI–VIII nie kopiowano w całości: wybrano zweryfikowane artefakty rozpakowane w katalogach wyników. Oryginały zachowano.

## Kompletność

Demo: **37 ścieżek artefaktów**, **537,817,030 bajtów** po rozpakowaniu. Research: **1610 ścieżek**, **3,225,716,630 bajtów**. Manifesty podają rozmiar, przeznaczenie, ścieżkę względną i SHA-256. Bajtowo identyczne pliki są deduplikowane w archiwach przez `alias_of`, a przy rozpakowaniu odtwarzane w wymaganych miejscach. Archiwa nie dublują kopii Ubuntu/Windows.

Wymagania Demo wynikają z całych aktywnych komórek VIII, w tym słowników EXPECTED6_8/EXPECTED7_8, freeze, danych predykcji, masek, przykładów i konfiguracji XAI. Wszystkie zapisane oczekiwane hashe sprawdzono. Research zachowuje rejestry candidate/selected/baseline, raporty i dane Optuny, ablation, seedów, kalibracji, bootstrapu, predykcji i numeryczne mapy XAI. Wcześniejsze wagi etapu II nie były zachowane; zawarto później odtworzone baseline V i zachowany raport II. Nie odtwarzano brakujących plików treningiem.

## Przenośność i niezmienność

Jeden główny finalny notebook; kod naukowy nie został rozbity na moduły. Skrypty są instalatorami, downloaderami, launcherem i narzędziami technicznymi. Oryginalne raporty/checkpointy są kopiowane bez zmiany bajtów. Wagi wskazane we freeze są mapowane w głębokiej kopii konfiguracji w pamięci, po zachowaniu oryginalnego fingerprintu. Ścieżki datasetu w tabelach są relokowane względem dawnego korzenia rozpoznawanego ze struktury tabel. JSON/YAML/CSV w assets pozostają materiałem audytowym; nie są traktowane jako lokalna konfiguracja systemu. Część historycznych plików zawiera dawne ścieżki użytkownika, lecz aktywne wykonanie nie wymaga tych katalogów.

Zmiany w notebooku: konfigurowalny katalog projektu, osobne assets/outputs, izolacja ustawień Gradio/Ultralytics, blokada treningu YOLO, obsługa CPU/FP32, instrukcje błędów, usunięcie automatycznej instalacji Gradio. Architektury, wagi, normalizacja, temperatury, progi, podział i historyczne wyniki pozostają zachowane. Oryginalny notebook na komputerze nie jest nadpisywany.

## Wykluczenia

Wykluczono 990 plików z drzewa wyników; lista z rozmiarami i uzasadnieniem: [excluded.json](../manifests/excluded.json). Ponadto poza Git pozostają starsze notebooki, .venv, cache, raw dataset, archiwa audytowe, pobrane pakiety, lokalna konfiguracja i wszystkie nowe eksporty. MRI, nakładki i przykłady obrazowe są wykluczone także z Release. Zbędne last.pt/optimizer-resume nie są dołączane; wyjątki stanowią pliki dokładnie wskazane przez zamrożone porównanie i wyniki seedów. Nie stripowano tych wymaganych checkpointów, bo zmieniłoby to zapisane SHA-256.

## Publikacja

Cel: istniejące repozytorium, docelowo prywatne `brzezinskiandrzej/BRISC2025-Brain-Tumor-Analysis`, gałąź main, Release v1.0.0. Zdalny Git jest dostępny; początkowo zawierał wyłącznie README. Lokalny commit przygotowuje się w osobnym katalogu Ubuntu. Do chwili akceptacji raportu nie wykonuje się push ani uploadu. GitHub CLI jest zalogowany jako właściciel repozytorium; sprawdzono uprawnienia push/admin bez odczytywania tokenów. Pierwsza kontrola wykazała widoczność PUBLIC; właściciel zmienił ją w trakcie przygotowania. Ponowna kontrola API i `gh repo view` potwierdziła **PRIVATE** przed przygotowaniem commita. Nie przesłano projektu, gdy repozytorium było publiczne. Po publikacji należy sprawdzić listę assetów, tag/commit, prywatność, pobranie obu wariantów i zgodność README z opublikowaną strukturą.

Pozostałe ograniczenia i wyniki rzeczywiście wykonanych testów: [VERIFICATION.md](VERIFICATION.md). Kwestie licencji i niepotwierdzone warunki v6 dla wag: [LICENSES_AND_PRIVACY.md](LICENSES_AND_PRIVACY.md).

Ponownie przeliczono SHA-256 wszystkich 2692 zinwentaryzowanych plików źródłowych: 0 zmian. Wynik: [final_integrity.json](final_integrity.json).
