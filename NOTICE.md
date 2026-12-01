# Powiadomienia i pochodzenie

BRISC2025 — projekt analizy guzów mózgu; repozytorium właściciela: brzezinskiandrzej/BRISC2025-Brain-Tumor-Analysis.

Właściciel wybrał udostępnienie projektu na AGPL-3.0. Tekst licencji: [LICENSE](LICENSE). Ultralytics YOLO11 / Ultralytics 8.3.200 wykorzystano do detekcji i wytrenowania zachowanych modeli YOLO; zachowaj powiadomienia właściwe dla tego komponentu. Pozostałe biblioteki zachowują własne licencje — lista z zainstalowanych dystrybucji: [docs/dependency_licenses.json](docs/dependency_licenses.json).

Dataset: BRISC2025, wydanie Kaggle 6, Fateh i współautorzy. Kaggle potwierdziło licencję CC BY 4.0 dla wersji 6: https://creativecommons.org/licenses/by/4.0/. Nie jest objęty licencją kodu tego repozytorium. Zachowano dostarczony README datasetu w pakietach jako materiał pochodzenia. MRI nie są redystrybuowane. Status konkretnych warunków wydania i ograniczenia udostępniania wag: [docs/LICENSES_AND_PRIVACY.md](docs/LICENSES_AND_PRIVACY.md).

Cytowanie źródła danych: Fateh i in., *BRISC: Annotated Dataset for Brain Tumor Segmentation and Classification*, Scientific Data 13, 361 (2026), DOI: [10.1038/s41597-026-06753-y](https://doi.org/10.1038/s41597-026-06753-y). Preprint: [arXiv:2506.14318](https://arxiv.org/abs/2506.14318).

Wagi porównawcze klasyfikacji z etapu II nie były dostępne w zachowanych wynikach. Pakiet Research zawiera później odtworzone baseline etapu V oraz oryginalny raport historyczny II. Nie są one przedstawiane jako te same uruchomienia treningowe.

Kod badawczy pozostaje w jednym finalnym notebooku. Zmiany dystrybucyjne obejmują mapowanie ścieżek, izolację eksportów/konfiguracji lokalnej, obsługę urządzenia CPU, usunięcie automatycznej instalacji Gradio oraz skrypty instalacji, weryfikacji i pakowania. Nie zmieniono architektur, wag, podziału danych, normalizacji, kalibracji, progów ani wartości historycznych wyników. AMP dotyczy referencyjnej inferencji CUDA; CPU używa FP32 i podlega odrębnemu smoke testowi.

Źródła projektu to finalny notebook i skrypty w repozytorium wskazanym powyżej, udostępniane odbiorcom wraz z wagami. Wykorzystane źródła komponentów: [Ultralytics v8.3.200](https://github.com/ultralytics/ultralytics/tree/v8.3.200), [torchvision v0.29.2](https://github.com/pytorch/vision/tree/v0.29.2), [Segmentation Models PyTorch v0.5.0](https://github.com/qubvel-org/segmentation_models.pytorch/tree/v0.5.0). Pełne wersje zainstalowanych zależności są w environment/reference.txt; zachowaj ich odrębne licencje i powiadomienia.
