# Raport przed zatwierdzeniem publikacji BRISC2025

> Raport z etapu przygotowania dystrybucji. Późniejsze potwierdzenie CC BY 4.0 dla datasetu v6 opisano w [LICENSES_AND_PRIVACY.md](LICENSES_AND_PRIVACY.md), a zakończoną publikację i pobieranie w [PUBLISHED_VERIFICATION.md](PUBLISHED_VERIFICATION.md).

**Stan: gotowe do przeglądu technicznego; push i upload nie zostały wykonane.**

Repozytorium docelowe: `brzezinskiandrzej/BRISC2025-Brain-Tumor-Analysis`, main. GitHub CLI zalogowany jako właściciel, dostęp push/admin potwierdzony. Repozytorium jest obecnie **PRIVATE** — potwierdzono ponownie po zmianie wykonanej przez właściciela. Żadnych plików nie przesłano w okresie, gdy było publiczne. Nie ma dotychczas Release kolidującego z v1.0.0.

Katalog dystrybucyjny: `BRISC2025-distribution` obok oryginalnego projektu w Ubuntu. Osobny katalog `BRISC2025-portability-check` służy wyłącznie weryfikacji rozpakowanych pakietów. Oryginalny katalog projektu i środowisko Python zachowano.

## Struktura i zakres commita

Jeden finalny notebook, README, LICENSE/NOTICE, requirements, setup/download, konfiguracja wersji datasetu, przypięte środowisko, manifesty, skrypty techniczne, wybrane raporty i dokumentacja. Wagi i duże wyniki pozostają poza Git, w gotowych archiwach Release. Wstępny rozmiar plików Git: **2.38 MiB** plus niniejszy raport i metadane Git; dokładny końcowy rozmiar podano w wyniku kontroli commita. Lista wszystkich plików poniżej. Szczegóły struktury i uruchomienia: [README](../README.md).

## Pakiety

Demo: **37 ścieżek**, 537,817,030 bajtów po rozpakowaniu. Research: **1610 ścieżek**, 3,225,716,630 bajtów. Wliczono teksty licencji i powiadomienia. Numeryczne duplikaty wymagane pod kilkoma ścieżkami odtwarzane są jako aliasy, bez dublowania zawartości archiwum.

| Asset Release v1.0.0 | Bajty | MiB |
|---|---:|---:|
| `brisc2025-demo-v1.0.0.tar.gz` | 485,327,849 | 462.84 |
| `brisc2025-research-v1.0.0-part01.tar.gz` | 1,126,165,844 | 1074.00 |
| `brisc2025-research-v1.0.0-part02.tar.gz` | 963,722,311 | 919.08 |
| `brisc2025-research-v1.0.0-part03.tar.gz` | 873,351,744 | 832.89 |


Archiwa mieszczą się w limicie poniżej 2 GiB na asset. Pakiety są przygotowane lokalnie w `release_assets/`; planowane jest przesłanie czterech archiwów i `SHA256SUMS`. Pełne listy zawartości, rola, rozmiar i SHA-256: [Demo](../manifests/demo.json), [Research](../manifests/research.json), [wszystkie artefakty CSV](../manifests/artifacts.csv), [sumy archiwów](../manifests/releases.json). Research pobiera się we wszystkich trzech częściach.

## Wykluczenia i pochodzenie

Nie publikujemy starszych notebooków, .venv, cache, sekretów, lokalnej konfiguracji, MRI, nakładek/przykładów MRI, surowych audytowych ZIP, zbędnych checkpointów last/resume, nieudanych/pruned wag Optuny, duplikatów kopii C/Ubuntu ani nowych eksportów użytkowników. Wymagane checkpointy last pozostają niezmienione, mimo zawartych w nich stanów optymalizatora, bo dokładne pliki są objęte zamrożonymi SHA-256. [Szczegółowe wykluczenia](../manifests/excluded.json).

Wszystkie 100 plików wynikowych z C jest identyczne SHA-256 z odpowiednikami WSL; nie ma wersji dostępnych wyłącznie na C. WSL ma 2482 dodatkowe pliki i jest źródłem pełnego zestawu V–VIII. Dataset to v6, wskazany w zapisanych tabelach i zweryfikowany manifestem. Wagi klasyfikatorów z historycznego II nie były zachowane; dołączono zachowane odtworzone baseline V i oznaczony raport II. Nie odtwarzano niczego treningiem. Ponownie sprawdzono 2692 pliki źródłowe: **0 zmian**. [Audyt](AUDIT.md), [porównanie źródeł](source_comparison.json), [integralność oryginałów](final_integrity.json).

## Testy przenośności

- Nowe venv i instalacja wszystkich przypiętych zależności: PASS; `pip check` po Gradio 6.5.1: PASS.
- Dataset v6: 15 586 plików SHA-256 i fingerprint podziału: PASS; inferencja na niezależnej lokalnej kopii danych.
- CUDA / tensor / torchvision NMS: PASS na RTX 5090 Laptop GPU.
- Wczytanie trzech modeli, klasyfikacja, detekcja, segmentacja, smoke czterech klas: PASS na GPU i CPU.
- Zgodność z historycznym smoke VIII: PASS; maski IoU=1,0, minimalne IoU boxów około 0,999799; klasa zgodna we wszystkich czterech przypadkach.
- Grad-CAM, Grad-CAM++, SHAP, LIME, U-Net++ Grad-CAM/Occlusion, YOLO Occlusion: PASS na GPU i CPU.
- Eksport ZIP i start/zamknięcie Gradio z HTTP 200: PASS.
- Wszystkie 15 zamrożonych konfiguracji porównawczych: ograniczona inferencja czterech obrazów PASS; brak pełnej ponownej ewaluacji.
- Cały notebook w nowym kernelu: PASS; 87 archiwalnych komórek jest nieaktywnych, brak aktywnych wywołań treningu i instalacji.
- Oba finalne pakiety: rozpakowanie i SHA-256 w kolejnym katalogu PASS; sam pakiet Demo uruchamia smoke i Gradio.
- Aktywny kod nie wymaga pierwotnych katalogów użytkownika; historyczne ścieżki w niezmienionych raportach są mapowane przy odczycie.
- Przegląd osadzonych wykresów, skan wzorców sekretów, odnośniki lokalne README, składnia Python i Bash: PASS.

Zakres i ograniczenia dowodów: [VERIFICATION.md](VERIFICATION.md). Nie testowano innych fizycznych GPU ani osobnej instalacji kół CPU; CPU wykonano na cu132 z urządzeniem CPU. Nie klikano ręcznie całego UI; testowano te same funkcje backendu i odpowiedź HTTP. Pobrania assetów z opublikowanego prywatnego Release nie można potwierdzić przed jego publikacją; to obowiązkowa kontrola po zatwierdzonym uploadzie. Nie uruchomiono treningów, Optuny, ablation, pełnego testu ani ponownego bootstrapu.

## Licencje i kwestie nierozstrzygnięte

Właściciel wybrał AGPL-3.0 bez Enterprise; tekst licencji i powiadomienia są w repozytorium oraz pakietach. MRI i ich nakładki są wykluczone również z Release. Raport źródłowy wskazuje 683 potencjalnie identyfikujące rekordy EXIF; ich wartości nie były odczytywane. Nie deklarujemy pełnej anonimizacji datasetu.

**Nie udało się potwierdzić licencji konkretnej wersji datasetu v6 ani jej warunków dotyczących dystrybucji wytrenowanych wag i pochodnych.** Lokalny README nie zawiera jednoznacznego tekstu licencji, a publiczne metadane nie były dostępne. Licencja publikacji naukowej nie wystarcza do rozstrzygnięcia warunków datasetu. AGPL dotycząca kodu/YOLO nie nadaje praw do cudzych danych. To pozostaje zastrzeżeniem wymagającym uwzględnienia przed akceptacją dystrybucji wag. [Pełny przegląd](LICENSES_AND_PRIVACY.md).

## Czynności dopiero po akceptacji

Push zweryfikowanego commita i tagu v1.0.0 do prywatnego repozytorium, utworzenie Release z powyższymi assetami i notatkami, kontrola tag/commit, listy i rozmiarów assetów, następnie autoryzowane pobranie obu wariantów i weryfikacja ich SHA-256 z rzeczywistego Release. Przed wysłaniem zostanie ponownie sprawdzona prywatność. Nie zmieniamy widoczności ani nie nadpisujemy zdalnej historii bez potrzeby.

## Wszystkie pliki commita

```text
.gitattributes
.gitignore
LICENSE
NOTICE.md
README.md
brisc2025_brain_tumor_FINAL_WSL_GPU2.ipynb
config/dataset.json
docs/AUDIT.md
docs/LICENSES_AND_PRIVACY.md
docs/PUBLICATION_REVIEW.md
docs/RELEASE_NOTES_v1.0.0.md
docs/RESULTS.md
docs/VERIFICATION.md
docs/dependency_licenses.json
docs/final_integrity.json
docs/kaggle_license_probe.json
docs/portability_check.json
docs/security_review.json
docs/smoke_cpu.csv
docs/smoke_cuda.csv
docs/source_comparison.json
docs/technical_checks.json
docs/verification_cpu.json
docs/verification_cuda.json
download_assets.sh
environment/constraints.txt
environment/reference.txt
environment/runtime.json
environment/verification_installed.txt
manifests/artifacts.csv
manifests/demo.json
manifests/excluded.json
manifests/releases.json
manifests/research.json
reports/ablation_results.csv
reports/detection_validation_summary.csv
reports/optuna_classification.csv
reports/optuna_detection.csv
reports/optuna_segmentation.csv
reports/provenance.json
reports/seed_summary.csv
reports/segmentation_validation_summary.csv
reports/smoke_test_historical.csv
reports/stage1_summary.json
reports/stage2_historical_report.json
reports/stage3_report.json
reports/stage4_report.json
reports/stage5_report.json
reports/stage6_report.json
reports/stage7_report.json
reports/stage8_historical_report.json
reports/test_bootstrap_ci.csv
reports/test_calibration.csv
reports/test_paired_bootstrap.csv
reports/uncertainty_summary.csv
reports/validation_ranking.csv
reports/validation_test_comparison.csv
reports/xai_summary.csv
requirements.txt
scripts/check_environment.py
scripts/download_assets.py
scripts/package_assets.py
scripts/prepare_data.py
scripts/reevaluate.py
scripts/run_demo.py
setup.sh
```
