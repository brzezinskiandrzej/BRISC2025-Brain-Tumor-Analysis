# Weryfikacja opublikowanego wydania v1.0.0

Data kontroli: 1 grudnia 2026 r. Właściciel zaakceptował push i publikację oraz określił projekt jako prywatny, niekomercyjny i edukacyjny, przeznaczony dla zespołu. README opisuje ten zakres oraz sposób dostępu zaproszonych członków. Oficjalne SDK Kaggle potwierdziło CC BY 4.0 dla datasetu v6; dowód zachowano w repozytorium, a do Release dołączono aneks aktualizujący pierwotny audyt.

## Repozytorium i Release

- [Repozytorium](https://github.com/brzezinskiandrzej/BRISC2025-Brain-Tumor-Analysis): **PRIVATE**, potwierdzone przed publikacją i po testach pobierania.
- [Release v1.0.0](https://github.com/brzezinskiandrzej/BRISC2025-Brain-Tumor-Analysis/releases/tag/v1.0.0): opublikowany, nie draft i nie prerelease.
- Commit źródłowy tagu: `f4fb61c4233f51927a1b0d3de170377428aa710e`.
- Świeży klon w chwili kontroli: 82 plików; dokładnie jeden notebook końcowy, brak wag, MRI, .venv, cache i eksportów w Git. Po kontroli dodano wyłącznie niniejsze potwierdzenie dokumentacyjne.
- Cztery archiwa, aneks licencyjny i SHA256SUMS: kompletne; rozmiary i udostępnione przez GitHub digesty SHA-256 zgodne z manifestami repozytorium.

| Plik | Rozmiar (bajty) | Stan |
|---|---:|---|
| `brisc2025-demo-v1.0.0.tar.gz` | 485,327,849 | uploaded |
| `brisc2025-research-v1.0.0-part01.tar.gz` | 1,126,165,844 | uploaded |
| `brisc2025-research-v1.0.0-part02.tar.gz` | 963,722,311 | uploaded |
| `brisc2025-research-v1.0.0-part03.tar.gz` | 873,351,744 | uploaded |
| `LICENSES_ADDENDUM_v1.0.0.md` | 2,010 | uploaded |
| `SHA256SUMS` | 507 | uploaded |


## Test pobrania przez GitHub CLI

Sklonowano repozytorium z GitHub do nowego katalogu `BRISC2025-published-check`. Sprawdzono, że po tagu zmieniła się wyłącznie dokumentacja licencji, oraz zgodność README z opublikowaną gałęzią main. Użyto środowiska weryfikacyjnego zainstalowanego niezależnie przed publikacją; nie instalowano ponownie wszystkich bibliotek ani nie zmieniano oryginalnego środowiska badawczego. Tag wskazuje niezmienny commit źródłowy wydania; main zawiera dodatkowe późniejsze potwierdzenia dokumentacyjne.

`scripts/download_assets.py demo`: autoryzowane pobranie z rzeczywistego prywatnego Release, weryfikacja archiwum, rozpakowanie i SHA-256 wszystkich 37 ścieżek — **PASS**.

`scripts/download_assets.py research`: pobranie wszystkich trzech części z rzeczywistego Release, rozpakowanie, odtworzenie aliasów i SHA-256 wszystkich 1610 ścieżek — **PASS**.

Pobrano SHA256SUMS z Release i porównano bajtowo z lokalnym zatwierdzonym plikiem — **PASS**. Pobrano także aneks licencyjny i sprawdzono jego SHA-256 — **PASS**. Szczegóły maszynowe: [published_verification.json](published_verification.json).

## Uruchomienie opublikowanego Demo

W nowym klonie wskazano niezależną lokalną kopię datasetu v6 poleceniem `prepare_data.py --source ...`; kontrola 15 586 plików oraz podziału danych — **PASS**. Wagi i raporty pochodziły wyłącznie z pobranych assetów Release.

`run_demo.py --test --device cuda`: wczytanie gotowych modeli, klasyfikacja, detekcja, segmentacja, cztery przykłady smoke testu oraz start/zamknięcie Gradio z HTTP 200 — **PASS**. Treningu, Optuny, ablation i pełnej ewaluacji nie wykonywano. Metody XAI i CPU sprawdzono przed publikacją na identycznych checkpointach, jak opisano w [VERIFICATION.md](VERIFICATION.md).

Osobno pobrano z KaggleHub sam plik `brisc2025/manifest.csv` wydania `briscdataset/brisc2025/versions/6`, z nowym cache i do nowego katalogu. Zgodność SHA-256 manifestu — **PASS**. Nie pobierano w tej próbie MRI ani nie testowano ponownego pełnego pobrania datasetu. [Wynik próby](dataset_download_probe.json).

## Dostęp zespołu

Repozytorium i Release wymagają uprawnień prywatnego repozytorium. Właściciel zaprasza konta GitHub członków zespołu, a oni przyjmują zaproszenie i korzystają z własnej sesji `gh auth login`. Nie wysyłano zaproszeń do nieokreślonych osób ani nie współdzielono poświadczeń. Quick Start w README odpowiada opublikowanym nazwom plików i tagowi.

Oryginalne pliki projektu i środowisko badawcze zachowano. Pierwotny [raport przed publikacją](PUBLICATION_REVIEW.md) jest materiałem historycznym; niniejszy dokument opisuje stan po zaakceptowanej publikacji.
