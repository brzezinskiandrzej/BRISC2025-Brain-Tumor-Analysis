# Licencje i prywatność — przegląd przed v1.0.0

Stan audytu: 1 grudnia 2026 r. To dokumentacja ustaleń, nie potwierdzenie praw, których nie udało się udokumentować.

## Kod i wagi

Właściciel projektu wskazał brak licencji Ultralytics Enterprise i wybrał **AGPL-3.0**. Dołączono pełny tekst AGPL z dystrybucji Ultralytics 8.3.200. Kod projektu, modyfikacje przenośności oraz publikowane wagi YOLO udostępnia się odbiorcom wraz z odpowiednimi źródłami na tych warunkach; zachowaj powiadomienia i tekst licencji. Nie zakładaj, że prywatny GitHub eliminuje obowiązki wobec odbiorców lub osób korzystających z modyfikowanego oprogramowania przez sieć. Nie zmieniono widoczności repozytorium i nie zastosowano dodatkowych zakazów dalszego udostępniania sprzecznych z licencją.

[Ultralytics](https://www.ultralytics.com/license) podaje AGPL-3.0 i Enterprise jako dostępne modele licencjonowania, w tym dla wytrenowanych/fine-tuned modeli. Jego publiczne wyjaśnienia należy czytać łącznie z właściwym tekstem [AGPL](https://www.gnu.org/licenses/agpl-3.0.html), w szczególności wymaganiami dotyczącymi corresponding source, dystrybucji i zdalnej interakcji. Sam wybór AGPL dla kodu nie nadaje praw do cudzych danych ani nie rozstrzyga wszystkich praw do wag pochodnych innych źródeł.

Zachowano architektury torchvision i Segmentation Models PyTorch oraz modele wytrenowane z użyciem ImageNet. Przy inferencji nie redystrybuuje się ani nie pobiera osobnych bazowych checkpointów ImageNet. Metadane licencji rzeczywiście zainstalowanych komponentów (m.in. Torch, Torchvision, SMP, Gradio, NumPy, Pandas, OpenCV, scikit-learn, Optuna, KaggleHub) zapisano w [dependency_licenses.json](dependency_licenses.json). Zależności instaluje się z ich źródeł dystrybucyjnych; zachowują własne licencje i powiadomienia. Lista metadanych nie zastępuje tekstów licencji i weryfikacji praw do danych treningowych.

## Dataset BRISC2025, konkretnie wersja 6

Wersję ustalono z zapisanych ścieżek tabel, lokalnego cache KaggleHub i identycznego manifestu. Jego SHA-256 to `4eaa0c3b88ce1fd246d90382c1dcd1010cc126fff1bd3a4a415159661ca8b605`. Lokalnie sprawdzono 15 586 plików. README dostarczony w tym wydaniu opisuje zbiór i cytowanie, ale **nie zawiera jednoznacznego tekstu licencji**.

Oficjalne SDK Kaggle pozwoliło potwierdzić metadane po niepowodzeniu starszych bezpośrednich endpointów. `get_dataset_metadata` zwróciło licencję **CC BY 4.0**, a `get_dataset` potwierdziło `current_version_number=6`, tę samą licencję i wersję 6 w rejestrze wydań. Dowód: [kaggle_sdk_metadata_probe.json](kaggle_sdk_metadata_probe.json). Osobne pobranie manifestu v6 bez użycia wcześniejszego cache również potwierdziło zapisany SHA-256.

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) dopuszcza udostępnianie i opracowywanie objętego materiału przy zachowaniu wymaganych oznaczeń. Należy uznać autorstwo i źródło, podać licencję i oznaczyć modyfikacje. Nie przypisujemy autorom datasetu poparcia projektu. [Pełny tekst licencji](https://creativecommons.org/licenses/by/4.0/legalcode.en) określa zakres praw i warunki. Opis prywatnego, edukacyjnego i niekomercyjnego zastosowania zespołu nie jest dodatkowym ograniczeniem licencji.

**Decyzja dystrybucyjna pozostaje bez zmian:** brak MRI, miniaturek, nakładek i surowych audytowych ZIP w Git i Release ze względu na ustalenia prywatności. Dane pobiera się bezpośrednio u źródła jako v6. Udostępniane są wagi, wyniki, metadane integralności i mapy istotności bez obrazu bazowego; projekt/YOLO pozostaje na AGPL-3.0, a informacje o źródle danych i CC BY 4.0 są zachowane. Nie potwierdzamy pełnej anonimizacji ani praw, których sama licencja nie obejmuje, w szczególności prywatności i praw osobistych.

Stare zapytania HTTP 404 zachowano jako zapis etapu audytu, a nie aktualny status licencji. Dokumenty LEGAL we wcześniej przygotowanych archiwach stanowią ten sam historyczny zapis. Do Release dodano osobno [LICENSES_ADDENDUM_v1.0.0.md](LICENSES_ADDENDUM_v1.0.0.md), który potwierdza aktualny stan, bez zmieniania zatwierdzonych archiwów i ich sum SHA-256.

## Dane identyfikujące i bezpieczeństwo

Raport etapu I odnotował 683 pliki z potencjalnie identyfikującymi polami EXIF i 672 przypadki niestandardowej orientacji. W czasie przygotowania dystrybucji **nie odczytywano wartości tych pól**. Nie przeprowadzano ani nie deklaruje się pełnego audytu anonimizacji lub wszystkich napisów w każdym MRI. Z tego względu również niezależnie od licencji obrazy i ich nakładki są wyłączone.

Notebook zawiera tylko osiem osadzonych wykresów zbiorczych. Wykluczono `validation_examples.png`, wszystkie `case.png`, `train_batch*`, `val_batch*`, eksportowane MRI detekcji oraz pełne archiwa, które mogły zawierać dane obrazowe. Zachowano tabele i opisowe wartości naukowe. Usunięcie ścieżki użytkownika z zapisanych outputów notebooka nie zmienia wartości wyników. Oryginalne raporty pozostają niezmienione; historyczne ścieżki w JSON/CSV/YAML są jedynie śladem pochodzenia i są mapowane przy odczycie.

Przeskanowano publikowane pliki tekstowe i notebook pod kątem rozpoznawalnych wzorców tokenów/kluczy. Nie wykryto takich wartości; [wynik kontroli](security_review.json). Kontrola wzorców nie dowodzi nieobecności każdego możliwego sekretu. Nie otwierano plików logowania ani nie wyświetlano tokenów. `.venv`, pliki Kaggle, klucze, `.env`, konfiguracja lokalna i eksporty są ignorowane przez Git.

Gradio działa lokalnie z `share=False`; dostęp do datasetu i katalogów checkpointów jest zablokowany dla pobierania plików przez UI. Eksporty są zapisywane lokalnie i nie są publikowane. Checkpointy PyTorch/YOLO należy ładować wyłącznie z zaufanego wydania po weryfikacji SHA-256, ponieważ ich format może wykorzystywać pickle.

## Limity GitHub i wybrana dystrybucja

Sprawdzono [limity zwykłych plików GitHub](https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github): ostrzeżenie powyżej 50 MiB, blokada powyżej 100 MiB. [Dokumentacja Releases](https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases) wskazuje pliki poniżej 2 GiB oraz do 1000 assetów. Dlatego kod i dokumentacja trafiają do Git, a gotowe modele do Release v1.0.0. Research jest podzielony na niezależnie rozpakowywane części poniżej limitu; pobiera się je łącznie. Nie wprowadzono kosztów ani dodatkowego mechanizmu Git LFS dla zakończonych eksperymentów.
