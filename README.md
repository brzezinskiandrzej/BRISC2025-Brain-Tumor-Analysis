# BRISC2025 — analiza guzów mózgu na MRI

<!-- RELEASE_TRANSFER_STATUS -->
> **Dostępność v1.0.0:** Pakiet Demo jest kompletny i dostępny w Release. Trwa przesyłanie Research — do jego ukończenia wybierz `demo` w Quick Start. Po skompletowaniu plików wydanie otrzyma status stabilny. Pobranie Demo i start modeli/Gradio ze świeżego klonu: [PASS](docs/PUBLISHED_DEMO_VERIFICATION.md).
<!-- /RELEASE_TRANSFER_STATUS -->

Kompletny projekt badawczy: przygotowanie danych, klasyfikacja, detekcja, segmentacja, optymalizacja, ewaluacja, Explainable AI i lokalny interfejs Gradio. Udostępniamy gotowe modele. **Uruchomienie demonstratora nie wymaga treningu, Optuny, Ablation Study ani pełnej ewaluacji.**

## Dostęp i przeznaczenie

Projekt jest udostępniany w **prywatnym repozytorium wyłącznie zaproszonym członkom zespołu**, do niekomercyjnej pracy edukacyjnej. Nie jest planowane zewnętrzne udostępnianie aplikacji ani publiczny serwer. Ten opis określa zamierzone zastosowanie zespołu; kod, komponenty, wagi i dataset nadal podlegają warunkom wskazanym w LICENSE, NOTICE.md i dokumentacji licencji.

Aby inny członek zespołu uzyskał dostęp, właściciel repozytorium musi zaprosić jego konto GitHub w ustawieniach dostępu repozytorium. Zaproszona osoba przyjmuje zaproszenie i loguje GitHub CLI na **własne konto** (`gh auth login`). Wtedy może klonować repozytorium oraz pobierać prywatny Release v1.0.0 według Quick Start. Sam link nie nadaje uprawnień; nie należy współdzielić tokenów ani konta właściciela.

## Quick Start

Polecenia wykonuj w Ubuntu/WSL2, w swoim katalogu domowym. Wymagane: Git, [GitHub CLI](https://cli.github.com/), [uv](https://docs.astral.sh/uv/getting-started/installation/), dostęp do prywatnego repozytorium i sterownik NVIDIA obsługujący CUDA 13.2. Instalacja tych narzędzi i wariant CPU są opisane poniżej.

```bash
gh auth login
gh repo clone brzezinskiandrzej/BRISC2025-Brain-Tumor-Analysis
cd BRISC2025-Brain-Tumor-Analysis
uv python install 3.13.18
PYTHON="$(uv python find 3.13.18)" bash setup.sh cuda
source .venv/bin/activate
bash download_assets.sh demo
python scripts/prepare_data.py
python scripts/run_demo.py
```

Otwórz adres lokalny wypisany przez Gradio, zwykle `http://127.0.0.1:7860`. Pierwszy start wykonuje krótki smoke test na czterech obrazach. Pobieranie bibliotek i danych wymaga internetu; kolejne uruchomienia działają lokalnie. Brak plików zatrzymuje start z komunikatem — kod nie uruchamia treningu zastępczego.

Jedyny notebook projektu: **[brisc2025_brain_tumor_FINAL_WSL_GPU2.ipynb](brisc2025_brain_tumor_FINAL_WSL_GPU2.ipynb)**. Skrypt startowy wykonuje jego aktywne komórki; nie zawiera osobnej implementacji modeli.

## Cel i zakres

Porównano architektury dla trzech zadań na pojedynczych przekrojach MRI: rozpoznawania etykiety obrazu, lokalizacji guzów prostokątami oraz wyznaczania binarnej maski. Końcowy wybór modeli i progów oparto na walidacji, następnie zamrożono konfigurację przed oceną testową. Wyniki i ograniczenia są zachowane w notebooku, [pełnym podsumowaniu](docs/RESULTS.md) i raportach.

**Demonstrator badawczy i edukacyjny, nie narzędzie diagnostyczne.** Nie podejmuj na jego podstawie decyzji klinicznych. Aplikacja analizuje obraz 2D, a nie pacjenta ani całą objętość guza. Nie przesyłaj danych pacjentów ani danych osobowych.

## Dataset i niezmienny podział

Źródło: [BRISC2025 na Kaggle](https://www.kaggle.com/datasets/briscdataset/brisc2025/), autorzy Fateh i współautorzy. W projekcie wykorzystano **wersję 6**, przypiętą przez `briscdataset/brisc2025/versions/6`. Zbiór wejściowy obejmuje 6000 obrazów klasyfikacji (oficjalnie 5000/1000) i 4793 pary obraz–maska, przekroje T1 po kontraście, płaszczyzny axial/coronal/sagittal. Klasy: `glioma`, `meningioma`, `no_tumor`, `pituitary`; detektor ma trzy klasy guzów. Negatywy wykorzystują maski puste wynikające z etykiety.

Po audycie duplikatów i podobieństwa obrazów zachowano:

| Zadanie | Train | Val | Test | Razem |
|---|---:|---:|---:|---:|
| Klasyfikacja | 4124 | 729 | 992 | 5845 |
| Detekcja | 4115 | 729 | 892 | 5736 |
| Segmentacja | 4115 | 729 | 892 | 5736 |

Z detekcji i segmentacji wyłączono 109 aktywnych obrazów z grup o sprzecznych maskach (9 train, 100 test). Podział nie jest losowany na nowo. SHA-256 manifestu datasetu: `4eaa0c3b88ce1fd246d90382c1dcd1010cc126fff1bd3a4a415159661ca8b605`. Fingerprint podziału: `7399cf02394605c8a9c9dbc3ce316ff896c24a811b983ea52a18269def8f4118`.

Nie dołączono MRI do Git ani Release. Odtworzenie danych polega na pobraniu v6, weryfikacji 15 586 plików według manifestu i użyciu zachowanych tabel preprocessingu. Nie wykonuje się ponownie EDA, grupowania, losowania podziału ani treningu. Metadane Kaggle potwierdzają licencję **CC BY 4.0 dla v6**; obrazy wykluczono ze względu na ustalenia prywatności. Potwierdzenie i warunki: [LICENSES_AND_PRIVACY.md](docs/LICENSES_AND_PRIVACY.md).

## Architektura i preprocessing

```mermaid
flowchart LR
 A[PNG/JPEG w skali szarości] --> B[Letterbox 256 i ImageNet]
 B --> C[ResNet50: 4 klasy]
 B --> D[U-Net++: maska]
 A --> E[YOLO11n: detekcje 640]
 C --> F[Gradio i lokalny eksport]
 D --> F
 E --> F
 C --> G[Grad-CAM / Grad-CAM++ / SHAP / LIME]
 D --> H[Grad-CAM i Occlusion]
 E --> I[Occlusion]
 G --> F
 H --> F
 I --> F
```

Modele główne są pobierane z `freeze.json`, identyfikator zamrożenia **`6122b562cf98b9f4`**:

| Zadanie | Model | Ustawienia inferencji |
|---|---|---|
| Klasyfikacja | ResNet50 | 256×256, ImageNet, bez CLAHE, temperatura **1,0** |
| Detekcja | YOLO11n Optuna | 640, FP32, `rect=False`, wyświetlanie confidence **0,025**, NMS IoU **0,7**; minimalny confidence do predykcji/AP **0,001** |
| Segmentacja | U-Net++ `last.pt`, encoder ResNet34 | 256×256, ImageNet, bez CLAHE, próg **0,3**, 8-spójność, komponent co najmniej **20 px** |

ResNet50 i U-Net++ powielają kanał szarości do RGB. Letterbox zachowuje proporcje i wypełnia brzeg zerem. Geometria opiera się na zdekodowanych pikselach z pominięciem orientacji EXIF, zgodnie z badaniem. AMP jest stosowane do referencyjnej inferencji PyTorch na CUDA, FP32 do gradientów XAI. CPU korzysta z FP32. Modele są budowane z `pretrained=False`, bez pobierania dodatkowych wag ImageNet. Wyświetlane binarne sygnały trzech zadań nie tworzą połączonej reguły diagnostycznej.

## Etapy I–VIII

| Etap | Zachowana praca |
|---|---|
| I | Import, integralność SHA-256, EDA, PCA/IQR, kontrola EXIF, hashe pikseli, pHash/dHash, SSIM, grupowanie podobnych obrazów, preprocessing i podział |
| II | Własna CNN, ResNet50, EfficientNet-B0; historyczne wyniki walidacji |
| III | YOLO11n i YOLO11s; boxy z komponentów masek, walidacja detekcji |
| IV | U-Net i U-Net++ z encoderem ResNet34; porównanie best i last |
| V | 60 prób Optuna łącznie, 21 wariantów ablation, pełne treningi wybranych konfiguracji, seedy 42/43/44, progi, postprocessing, kalibracja i bootstrap walidacyjny |
| VI | Zamrożenie 15 konfiguracji, końcowa ocena testowa, kalibracja oceniana bez dostrajania do testu, 5000 replik bootstrapu grup podobieństwa |
| VII | 39 przypadków, XAI, błędy, niepewność, podgrupy i krzywe risk–coverage; retrospektywna analiza zachowanych wyników |
| VIII | Gradio, przykłady, pojedyncza inferencja, XAI na żądanie, smoke test i lokalny eksport |

Kod I–VII pozostaje w tym samym notebooku pod `if False`. Historyczne instrukcje opisują realizację badania i nie są instrukcją wznowienia. Nie włączaj tych bloków podczas pokazu. Brak modeli nie uruchamia ich odtwarzania treningiem.

## Explainable AI

Grad-CAM i Grad-CAM++ wykorzystują gradienty wybranego logitu oraz ostatniego bloku ResNet50. SHAP to zachowana **grupowa aproksymacja permutation Shapley**, a LIME wykorzystuje regiony siatki i ważoną regresję Ridge. Nie wymagają osobnych bibliotek `shap` i `lime`, bo implementacja badawcza jest zawarta w notebooku. Parametry siatki, tła i perturbacji pochodzą z raportu VII, bez zmieniania ich na potrzeby demonstracji.

U-Net++ udostępnia Grad-CAM encodera i Occlusion Sensitivity. YOLO wykorzystuje Occlusion względem boxa o najwyższym confidence (cel: IoU × confidence właściwej klasy). Przy braku boxa powyżej progu mapa detektora jest pomijana. Przy pustej masce cel segmentacji obejmuje pole obrazu. Mapy są warunkowe względem celu i tła; nie stanowią dowodu klinicznego. Ujemne i dodatnie mapy perturbacyjne mają skalę względną. Więcej szczegółów i ograniczeń zawiera sekcja VII notebooka.

## Rzeczywiste wyniki i wnioski

Poniższa tabela jest generowana z zachowanego `validation_test_comparison.csv` etapu VI. To wyniki badania, a nie ponownie wykonana pełna ewaluacja.

| Zadanie / model | Metryka | Walidacja | Test |
|---|---|---:|---:|
| classification / resnet50 | Accuracy | 99.59% | 97.48% |
| classification / resnet50 | Macro F1 | 99.60% | 97.31% |
| detection / optuna_full | mAP50:95 | 61.56% | 61.19% |
| detection / optuna_full | mAP50 | 86.22% | 84.43% |
| detection / optuna_full | Recall lokalizacji | 89.18% | 85.11% |
| detection / optuna_full | Czułość obrazowa | 96.96% | 96.81% |
| detection / optuna_full | Swoistość obrazowa | 95.86% | 96.40% |
| segmentation / unetplusplus_last | Dice+ | 86.88% | 85.70% |
| segmentation / unetplusplus_last | IoU+ | 79.88% | 78.35% |
| segmentation / unetplusplus_last | Swoistość obrazowa | 98.22% | 99.28% |


Zachowane wykresy ROC i macierze pomyłek pięciu klasyfikatorów z VI są dostępne bez pobierania modeli: [reports/figures](reports/figures/README.md).

Historyczna walidacja etapu II: Macro F1 własnej CNN 94,08%, ResNet50 i EfficientNet-B0 99,33%. Klasyfikatory z II nie miały dostępnych wag w V; zachowano ich raport, a do V odtworzono baseline. Raportu II nie należy utożsamiać z późniejszymi checkpointami.

Wyniki wskazują na spadek jakości między walidacją i testem; sama wysoka walidacja nie wystarcza do oceny generalizacji. Optuna i CLAHE nie zapewniły systematycznej przewagi dla wszystkich zadań. U-Net++ last wybrano przed testem ze względu na kompromis jakości segmentacji i swoistości. Własna CNN miała wyraźnie słabszy wynik testowy niż sieci transfer learning. Segmentatory `Optuna` i `Combined` w VI mają identyczne wagi i politykę — nie są niezależnymi modelami. Pełne porównania, przedziały ufności, ablation i wnioski: [RESULTS.md](docs/RESULTS.md).

Ograniczenia: brak ID pacjenta (grupy podobieństwa nie gwarantują rozłączności pacjentów), brak zewnętrznej i klinicznej walidacji, wielokrotne użycie validation, różne populacje testowe klasyfikacji i lokalizacji, HD95 w pikselach zamiast mm, mała i częściowo celowo dobrana próba XAI. `no_tumor` oznacza etykietę datasetu, nie stwierdzenie zdrowia.

## Struktura repozytorium i pakietów

```text
.
├── brisc2025_brain_tumor_FINAL_WSL_GPU2.ipynb
├── README.md / LICENSE / NOTICE.md
├── requirements.txt
├── setup.sh / download_assets.sh
├── config/dataset.json             # wersja, fingerprinty
├── environment/                    # pełna lista wersji i constraints
├── manifests/                      # pliki, rozmiary, role, SHA-256, Release
├── scripts/                        # instalacja danych, kontrola, start i testy
├── reports/                        # wybrane raporty i tabele bez MRI
├── docs/                           # wyniki, licencje, audyt, przenośność
├── assets/                         # po pobraniu; poza Git
│   ├── results/                    # oryginalne raporty i checkpointy
│   ├── prepared/                   # niezmienne tabele preprocessingu
│   └── dataset_metadata/           # manifesty wersji 6, bez MRI
├── data/                           # opcjonalna lokalna kopia danych, poza Git
└── outputs/                        # nowe predykcje/eksporty/testy, poza Git
```

**Demo Package** obejmuje trzy zamrożone checkpointy, freeze, wymagane raporty VI/VII, predykcje referencyjne (w tym boxy i spakowane maski), rejestr 39 przykładów, tabelę podziału, konfigurację XAI, manifest datasetu i historyczny smoke test VIII. Trzy wagi same nie wystarczają do startu.

**Research Package** jest samodzielny i obejmuje Demo oraz zachowane modele porównawcze i powtórzenia seedów, metadane Optuny i ablation, konfiguracje, wyniki walidacji/testu, kalibrację, bootstrap, numeryczne mapy XAI i raporty. Nie zawiera surowych MRI, nakładek na MRI, tymczasowych checkpointów ani wag nieudanych/pruned prób. Niektóre wymagane `last.pt` zawierają stan optymalizatora; pozostają niezmienione, ponieważ ich dokładne bajty są objęte zapisanym SHA-256. Pozostałe zbędne `last.pt` wykluczono.

Do Release dołączono `LICENSES_ADDENDUM_v1.0.0.md` z potwierdzeniem CC BY 4.0 dla v6; uzupełnia on pierwotny zapis audytu licencji wewnątrz niezmienionych archiwów.

Pełna lista: [artifacts.csv](manifests/artifacts.csv), [Demo](manifests/demo.json), [Research](manifests/research.json), [wykluczenia](manifests/excluded.json). Części Research pobiera się razem — nie są alternatywnymi wersjami. Pliki binarne dystrybuowane są jako assety Release **v1.0.0**, poza historią Git.

## Sprzęt i system

Środowisko źródłowe: Ubuntu 26.04.1 w WSL2, Python 3.13.18, RTX 5090 Laptop GPU 24 GB, sterownik Windows 617.71, PyTorch 2.15.0+cu132, Torchvision 0.29.2+cu132. Biblioteki bezpośrednie i przechodnie są przypięte na podstawie działającego środowiska, nie szacowane. Gradio: **6.5.1**.

Dla CUDA wymagana jest karta obsługiwana przez ten build PyTorch i sterownik obsługujący CUDA 13.2. `check_environment.py` wykonuje rzeczywistą operację na GPU i torchvision NMS. Lista architektur buildu i wynik testów znajdują się w [raporcie weryfikacji](docs/VERIFICATION.md). Nie deklarujemy sprawdzenia na kartach, których fizycznie nie testowano. Starsze karty mogą wymagać innego buildu i osobnej walidacji zgodności.

Zapewnij miejsce na środowisko PyTorch/CUDA, dataset, archiwa i rozpakowane artefakty; praktyczny zapas to co najmniej 25 GB dla Demo i 35 GB dla Research. XAI jest znacznie wolniejsze od samej inferencji. Batch perturbacji jest ograniczony do 4, z redukcją przy CUDA OOM. Pamięć GPU potrzebna do demonstracji zależy od wybranych metod; użycie 24 GB w środowisku źródłowym nie oznacza takiego minimum.

## Windows: WSL2, NVIDIA i VS Code

1. W PowerShell administratora uruchom `wsl --install -d Ubuntu`, zrestartuj komputer i utwórz własnego użytkownika Ubuntu. Następnie `wsl --update` oraz `wsl --list --verbose`; Ubuntu powinno używać wersji 2. [Instrukcja Microsoft](https://learn.microsoft.com/en-us/windows/wsl/install).
2. Zainstaluj aktualny sterownik NVIDIA **w Windows**, odpowiedni dla karty i CUDA 13.2. Sprawdź `nvidia-smi` wewnątrz Ubuntu. Nie instaluj linuksowego sterownika NVIDIA wewnątrz WSL; dostarcza go host Windows. [NVIDIA WSL User Guide](https://docs.nvidia.com/cuda/wsl-user-guide/index.html). Systemowy CUDA Toolkit/nvcc nie jest potrzebny do tej inferencji z binarnym PyTorch.
3. Zainstaluj [VS Code dla Windows](https://code.visualstudio.com/download) i rozszerzenia Microsoft: **WSL** (`ms-vscode-remote.remote-wsl`), **Python** (`ms-python.python`) i **Jupyter** (`ms-toolsai.jupyter`). Python/Jupyter doinstaluj w kontekście WSL. [Oficjalny przewodnik](https://code.visualstudio.com/docs/remote/wsl).
4. W Ubuntu pracuj w katalogu pod `~`, a nie w `/mnt/c`. Otwórz projekt poleceniem `code .`; lewy dolny róg VS Code powinien wskazywać WSL: Ubuntu. Pozwala to uniknąć różnic uprawnień, problemów `chmod` i spowolnienia operacji Git na montowanym dysku Windows.

## Instalacja środowiska krok po kroku

Zainstaluj Git i potrzebne narzędzia systemowe w Ubuntu:

```bash
sudo apt update
sudo apt install -y git curl ca-certificates libgl1 libglib2.0-0
```

GitHub CLI zainstaluj według [oficjalnej instrukcji Linux](https://github.com/cli/cli/blob/trunk/docs/install_linux.md). Zainstaluj uv według [instrukcji Astral](https://docs.astral.sh/uv/getting-started/installation/), a następnie `uv python install 3.13.18`. Nie zmieniaj systemowego Pythona ani środowiska używanego do wcześniejszych badań. [Zarządzanie wersją Pythona](https://docs.astral.sh/uv/guides/install-python/).

Przyjmij zaproszenie do repozytorium, wykonaj `gh auth login` i wybierz GitHub.com oraz autoryzację przez przeglądarkę. Tokenów nie wpisuj do notebooka, plików projektu ani komunikatów. `gh auth status` sprawdza sesję. Klonowanie przez HTTPS:

```bash
git clone https://github.com/brzezinskiandrzej/BRISC2025-Brain-Tumor-Analysis.git
cd BRISC2025-Brain-Tumor-Analysis
PYTHON="$(uv python find 3.13.18)" bash setup.sh cuda
source .venv/bin/activate
```

Jeżeli Git nie korzysta jeszcze z sesji CLI, użyj `gh auth setup-git` albo `gh repo clone` z Quick Start. Instalator tworzy wyłącznie repozytoryjne `.venv`, instaluje PyTorch i Torchvision z kanału `cu132`, potem przypięte wymagania i wykonuje `pip check`, importy, operację tensorową i NMS.

Osobna instalacja PyTorch (np. podczas diagnostyki w **nowym** venv):

```bash
python -m pip install 'torch==2.15.0+cu132' 'torchvision==0.29.2+cu132' --index-url https://download.pytorch.org/whl/cu132
python -m pip install -c environment/constraints.txt -r requirements.txt
python -m pip check
python scripts/check_environment.py --device cuda
```

Wariant CPU: w nowym katalogu/venv wykonaj `bash setup.sh cpu` (lub z tym samym `PYTHON=...` co powyżej). Instalowane są `torch==2.15.0+cpu` i `torchvision==0.29.2+cpu` z kanału `cpu`. Start: `python scripts/run_demo.py --device cpu`. Modele i progi pozostają identyczne; AMP nie jest stosowane na CPU, więc numeryczne różnice są możliwe. Inferencję CPU i XAI sprawdzono na buildzie cu132 z urządzeniem CPU; osobnej instalacji kół CPU nie wykonywano. Inferencję CPU i XAI sprawdzono na buildzie cu132 z urządzeniem CPU; osobnej instalacji kół CPU nie wykonywano. Smoke test wykrywa różnice i może zatrzymać automatyczny start. `--no-smoke` służy wyłącznie świadomej demonstracji po ocenie różnic, nie potwierdza zgodności badań. Wynik faktycznie przeprowadzonych testów CPU jest w raporcie weryfikacji.

## Pobranie modeli i danych

```bash
source .venv/bin/activate
gh auth status
bash download_assets.sh demo       # lub: research
python scripts/download_assets.py demo --verify-only
python scripts/prepare_data.py
```

Skrypt pobiera assety z prywatnego Release przez `gh release download`, sprawdza SHA-256 archiwów zapisane w repozytorium, rozpakowuje tylko pozycje z manifestu, weryfikuje rozmiary i SHA-256 każdego pliku. Odmawia rozpakowania nieoczekiwanych ścieżek i dowiązań. Aktualne nazwy i rozmiary archiwów: [releases.json](manifests/releases.json). Nie używaj publicznych URL pobierania bez autoryzacji do prywatnego repozytorium.

KaggleHub pobiera dokładnie v6. Jeśli Kaggle wymaga zalogowania/akceptacji warunków, zrób to według [dokumentacji KaggleHub](https://github.com/Kaggle/kagglehub#authentication) poza repozytorium; nie udostępniaj plików uwierzytelniających. Istniejący dataset można wskazać przez:

```bash
python scripts/prepare_data.py --source /twoj/katalog/brisc2025
# Opcjonalna niezależna kopia, jeśli data/brisc2025 jeszcze nie istnieje:
python scripts/prepare_data.py --source /twoj/katalog/brisc2025 --copy
```

Argument wskazuje katalog zawierający `manifest.csv`, `classification_task` i `segmentation_task`. Wynik to ignorowany przez Git `config/local.json`; tabele w `assets/prepared` są niezmienne. Notebook mapuje historyczne ścieżki na lokalne dane. Żadne obrazy nie są wysyłane do GitHub.

## Notebook i kernel Jupyter

Otwórz finalny notebook w VS Code w WSL. `Select Kernel` → `Python Environments` → interpreter **`.venv/bin/python`** w sklonowanym repozytorium. Instalator rejestruje również nazwę **BRISC2025** wewnątrz tego venv. W razie braku pozycji: `Python: Select Interpreter` → `Enter interpreter path` → `.venv/bin/python`, następnie ponownie wybierz kernel. Alternatywnie po aktywacji uruchom `jupyter lab`.

**Wykonaj od sekcji 15.1 („Uruchomienie lokalnego demonstratora”) do końca**, używając `Run Below` przy pierwszej komórce konfiguracji etapu VIII (zaczyna się od `# Przenośna konfiguracja demonstratora`). Wcześniejsze etapy są archiwum pod `if False`. Cały notebook nie instaluje pakietów; instalację przeprowadza `setup.sh`. Przy ponownym pokazie zrestartuj kernel i wykonaj tę samą sekcję.

Kernel powinien startować w katalogu repozytorium. W innym katalogu ustaw przed uruchomieniem `BRISC_PROJECT_ROOT` na ścieżkę klonu. Opcjonalne zmienne: `BRISC_DATASET_ROOT` (katalog datasetu), `BRISC_DEVICE=cpu|cuda`, `BRISC_LAUNCH_UI=0` (bez serwera), `BRISC_SMOKE=0` (jawne pominięcie kontroli). Domyślnie smoke test jest włączony, urządzenie wybierane automatycznie.

## Obsługa i testowanie Gradio

Wybierz zapisany przykład albo własny, pozbawiony danych osobowych PNG/JPG, metodę XAI i kliknij **Analizuj obraz**. Dostępnych jest 39 retrospektywnych przykładów VII po lokalnym pobraniu datasetu. SHAP, LIME i dodatkowe XAI lokalizacji są wolniejsze. Interfejs pokazuje prawdopodobieństwa, boxy w oryginalnych pikselach, maskę w siatce 256 i warunkowe wyjaśnienia. Obsługiwane są pojedyncze 8-bitowe PNG/JPEG do 25 MiB, nie DICOM.

Automatyczna krótka weryfikacja (bez pełnej ewaluacji):

```bash
python scripts/check_environment.py --device cuda
python scripts/run_demo.py --test --xai
```

Test obejmuje wczytanie trzech modeli, cztery przykłady, zgodność z zapisanymi predykcjami VI, Grad-CAM/Grad-CAM++, SHAP, LIME, Occlusion U-Net++/YOLO, eksport ZIP i odpowiedź HTTP Gradio. Referencyjne kryteria VIII: zgodność klasy, minimalny symetryczny IoU boxów ≥0,9 oraz IoU masek ≥0,95. Różnica prawdopodobieństw jest raportowana. Zachowano również historyczny `smoke_test.csv` VIII w assets. Pełne wyniki testów dystrybucji: [VERIFICATION.md](docs/VERIFICATION.md).

Nowe wyniki: `outputs/demo_6122b562cf98b9f4/`, pliki ZIP: `outputs/exports/`, pliki tymczasowe Gradio: `outputs/gradio_tmp/`, lokalna konfiguracja Ultralytics: `outputs/ultralytics/`. Eksport zawiera JSON, maskę PNG i opcjonalnie numeryczne mapy XAI, bez surowego wejścia. Pozostaje lokalny i jest ignorowany przez Git; sam eksport może ujawniać pochodne informacji z obrazu, więc nie udostępniaj go automatycznie.

Zakończenie w terminalu: `Ctrl+C`. W notebooku: `DEMO8.close()` lub zamknięcie/restart kernela. Ponowne uruchomienie ostatniej komórki zamyka wcześniejszą instancję. Po restarcie kernela wykonaj ponownie od 15.1. Serwer wiąże tylko `127.0.0.1`, `share=False`; w VS Code można użyć lokalnego przekierowania portu. Nie otwieraj serwera publicznie.

## Przegląd badań i ponowna ewaluacja bez treningu

Zestawienia można przeglądać bez obliczeń w `reports/`, `docs/RESULTS.md` i sekcji 16 notebooka. Research zawiera oryginalne raporty etapów, rejestry modeli, tabele predykcji, Optunę, ablation, kalibrację, bootstrap i numeryczne XAI. Historyczne ścieżki wewnątrz raportów są danymi audytowymi, a nie wymaganymi katalogami — ich zmiana naruszyłaby SHA-256. Warstwa mapowania dotyczy lokalnych ścieżek dostępu do plików, nie konfiguracji naukowej.

Skrypt techniczny ponownej ewaluacji wczytuje definicje evaluatorów VI z **tego samego notebooka**, sprawdza checkpointy i stosuje zamrożone polityki. Domyślnie ogranicza się do czterech obrazów. Przykład kontroli wybranego modelu:

```bash
bash download_assets.sh research
python scripts/reevaluate.py --task classification --candidate resnet50 --limit 4
```

Jawne `--limit 0` wybiera cały zapisany podzbiór; `--subset val` wybiera walidację, `--task all` wszystkie 15 konfiguracji. Taka operacja może być długa i **nie jest częścią uruchomienia Demo**. Nie uruchomiono ponownie pełnej ewaluacji podczas przygotowania dystrybucji. Nowe wyniki trafiają wyłącznie do `outputs/reevaluation_<czas>/`; nie zmieniają freeze, kalibracji, progów, rankingów ani historycznych raportów. Bootstrap i analizy eksperymentalne przegląda się z zapisanych wyników. Oryginalny kod badawczy pozostaje dostępny do inspekcji, bez automatycznego uruchamiania.

## Rozwiązywanie problemów

| Objaw | Rozwiązanie |
|---|---|
| `CUDA unavailable` | Sprawdź `nvidia-smi` w WSL, sterownik Windows, `python scripts/check_environment.py --device cuda` i interpreter `.venv/bin/python`. Build CPU nie udostępni CUDA. Można jawnie użyć trybu CPU. |
| `no kernel image` | Karta może nie być objęta architekturami buildu cu132. Porównaj z `torch.cuda.get_arch_list()`; inny build wymaga osobnego sprawdzenia. |
| CUDA OOM | Zamknij inne kernele/procesy zajmujące GPU, zrestartuj kernel, wyłącz dodatkowe XAI, uruchom od 15.1. Porcja perturbacji zmniejsza się automatycznie; nie zmieniaj wag ani progów. |
| Brak Gradio / niezgodne API | Aktywuj właściwy venv; sprawdź `python -m pip show gradio`. W nowym środowisku ponów instalację z requirements i constraints. Wymagane 6.5.1. |
| Niezgodne biblioteki | `python -m pip check`, porównanie z `environment/reference.txt`; utwórz nowy venv według setup.sh. Nie aktualizuj pakietów pojedynczo w środowisku badawczym. |
| Brak checkpointu / zły SHA | `bash download_assets.sh demo` lub `research`, potem `--verify-only`. Nie uruchamiaj treningu w celu uzupełnienia braków. |
| `404` Release / `gh` brak autoryzacji | Przyjmij zaproszenie, `gh auth login`, `gh auth status`; sprawdź dostęp do prywatnego repozytorium i istnienie v1.0.0. |
| Kaggle wymaga uprawnień | Zaloguj się i zaakceptuj warunki u źródła. Nie wpisuj tokenów do repozytorium; użyj konfiguracji KaggleHub poza projektem. |
| Złe ścieżki datasetu | Ponów `prepare_data.py --source ...` lub ustaw `BRISC_DATASET_ROOT`. Wskazany katalog ma zawierać manifest wersji 6. Nie edytuj `freeze.json` i przygotowanych CSV. |
| `chmod`, odmowa dostępu w `/mnt/c` | Sklonuj do systemu plików Ubuntu pod `~`; sprawdź właściciela nowego klonu. Nie używaj `sudo pip` ani masowego `chmod 777`. |
| Port zajęty | Zamknij wcześniejszy demonstrator. W notebooku ustaw `UI_PORT=None` lub wolny port. Skrypt wybiera dostępny lokalny port. |
| Smoke `REVIEW_DIFFERENCES` | Przejrzyj `outputs/.../smoke_test.csv`; mogą wystąpić różnice FP32/AMP lub backendu. Nie zmieniaj zamrożonych progów. Zachowaj raport i sprawdź wersje. |

## Licencja, cytowanie i pochodzenie

Projekt jest udostępniany na warunkach **AGPL-3.0** zgodnie z decyzją właściciela i wykorzystaniem Ultralytics YOLO. Tekst licencji: [LICENSE](LICENSE), powiadomienia i komponenty: [NOTICE.md](NOTICE.md). Prywatny dostęp do repozytorium nie zastępuje obowiązków wobec odbiorców kodu i wag. Ultralytics opisuje własny model licencjonowania na [stronie licencji](https://www.ultralytics.com/license); przegląd wymagań i ograniczeń konkretnego datasetu v6 jest w [dokumencie licencyjnym](docs/LICENSES_AND_PRIVACY.md). Licencja artykułu naukowego nie jest sama w sobie dowodem licencji wszystkich plików datasetu.

Źródło danych należy cytować: Fateh i in., *BRISC: Annotated Dataset for Brain Tumor Segmentation and Classification*, Scientific Data 13, 361 (2026), [DOI](https://doi.org/10.1038/s41597-026-06753-y); wcześniejszy [preprint](https://arxiv.org/abs/2506.14318). Wyniki w tym repozytorium pochodzą z projektu BRISC2025, nie z wyników referencyjnych autorów datasetu.

Audyt kopii Ubuntu i Windows, selekcja plików oraz zakres faktycznie wykonanych kontroli: [AUDIT.md](docs/AUDIT.md). Oryginałów badawczych nie nadpisywano ani nie usuwano.
