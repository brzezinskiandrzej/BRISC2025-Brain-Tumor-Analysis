# Licencje i prywatność — przegląd przed v1.0.0

Stan audytu: 1 grudnia 2026 r. To dokumentacja ustaleń, nie potwierdzenie praw, których nie udało się udokumentować.

## Kod i wagi

Właściciel projektu wskazał brak licencji Ultralytics Enterprise i wybrał **AGPL-3.0**. Dołączono pełny tekst AGPL z dystrybucji Ultralytics 8.3.200. Kod projektu, modyfikacje przenośności oraz publikowane wagi YOLO udostępnia się odbiorcom wraz z odpowiednimi źródłami na tych warunkach; zachowaj powiadomienia i tekst licencji. Nie zakładaj, że prywatny GitHub eliminuje obowiązki wobec odbiorców lub osób korzystających z modyfikowanego oprogramowania przez sieć. Nie zmieniono widoczności repozytorium i nie zastosowano dodatkowych zakazów dalszego udostępniania sprzecznych z licencją.

[Ultralytics](https://www.ultralytics.com/license) podaje AGPL-3.0 i Enterprise jako dostępne modele licencjonowania, w tym dla wytrenowanych/fine-tuned modeli. Jego publiczne wyjaśnienia należy czytać łącznie z właściwym tekstem [AGPL](https://www.gnu.org/licenses/agpl-3.0.html), w szczególności wymaganiami dotyczącymi corresponding source, dystrybucji i zdalnej interakcji. Sam wybór AGPL dla kodu nie nadaje praw do cudzych danych ani nie rozstrzyga wszystkich praw do wag pochodnych innych źródeł.

Zachowano architektury torchvision i Segmentation Models PyTorch oraz modele wytrenowane z użyciem ImageNet. Przy inferencji nie redystrybuuje się ani nie pobiera osobnych bazowych checkpointów ImageNet. Metadane licencji rzeczywiście zainstalowanych komponentów (m.in. Torch, Torchvision, SMP, Gradio, NumPy, Pandas, OpenCV, scikit-learn, Optuna, KaggleHub) zapisano w [dependency_licenses.json](dependency_licenses.json). Zależności instaluje się z ich źródeł dystrybucyjnych; zachowują własne licencje i powiadomienia. Lista metadanych nie zastępuje tekstów licencji i weryfikacji praw do danych treningowych.

## Dataset BRISC2025, konkretnie wersja 6

Wersję ustalono z zapisanych ścieżek tabel, lokalnego cache KaggleHub i identycznego manifestu. Jego SHA-256 to `4eaa0c3b88ce1fd246d90382c1dcd1010cc126fff1bd3a4a415159661ca8b605`. Lokalnie sprawdzono 15 586 plików. README dostarczony w tym wydaniu opisuje zbiór i cytowanie, ale **nie zawiera jednoznacznego tekstu licencji**.

Karta [Kaggle](https://www.kaggle.com/datasets/briscdataset/brisc2025/) nie udostępniła odczytywalnego oznaczenia licencji wersji 6 w użytym narzędziu. Próby publicznych endpointów metadanych zwróciły HTTP 404; zapis kontroli: [kaggle_license_probe.json](kaggle_license_probe.json). Nie potwierdzono zatem prawa do redystrybucji obrazów tego konkretnego wydania. Licencja CC BY 4.0 widoczna przy [preprincie autorów](https://arxiv.org/html/2506.14318v3) dotyczy publikacji i nie została uznana za automatyczny dowód licencji każdej paczki datasetu.

**Decyzja dystrybucyjna:** brak MRI, miniaturek, nakładek na MRI i surowych audytowych ZIP w Git i Release. Zachowano metadane integralności, identyfikatory obrazów, tabele badawcze, predykcje modeli i mapy istotności bez obrazu bazowego. Dane pobiera się bezpośrednio u źródła przez przypięty handle v6, na warunkach zaakceptowanych przez użytkownika. Jeśli źródło jest niedostępne, należy uzyskać dostęp lub potwierdzenie od autorów; nie zastępować innej wersji datasetu i nie redystrybuować lokalnej kopii jako obejścia.

**Ograniczenie pozostające przed publikacją:** nie uzyskano niezależnego potwierdzenia warunków wersji 6 dotyczących udostępniania wytrenowanych wag i pochodnych danych. AGPL reguluje kod/YOLO, lecz nie usuwa tej niepewności. Nie należy przedstawiać paczek jako mających w pełni potwierdzone prawa do wszystkich elementów. Właściciel otrzymuje tę informację w raporcie przed akceptacją publikacji; ewentualne ograniczenia wydania należy potwierdzić u źródła przed dalszą dystrybucją wymagającą takich praw.

## Dane identyfikujące i bezpieczeństwo

Raport etapu I odnotował 683 pliki z potencjalnie identyfikującymi polami EXIF i 672 przypadki niestandardowej orientacji. W czasie przygotowania dystrybucji **nie odczytywano wartości tych pól**. Nie przeprowadzano ani nie deklaruje się pełnego audytu anonimizacji lub wszystkich napisów w każdym MRI. Z tego względu również niezależnie od licencji obrazy i ich nakładki są wyłączone.

Notebook zawiera tylko osiem osadzonych wykresów zbiorczych. Wykluczono `validation_examples.png`, wszystkie `case.png`, `train_batch*`, `val_batch*`, eksportowane MRI detekcji oraz pełne archiwa, które mogły zawierać dane obrazowe. Zachowano tabele i opisowe wartości naukowe. Usunięcie ścieżki użytkownika z zapisanych outputów notebooka nie zmienia wartości wyników. Oryginalne raporty pozostają niezmienione; historyczne ścieżki w JSON/CSV/YAML są jedynie śladem pochodzenia i są mapowane przy odczycie.

Przeskanowano publikowane pliki tekstowe i notebook pod kątem rozpoznawalnych wzorców tokenów/kluczy. Nie wykryto takich wartości; [wynik kontroli](security_review.json). Kontrola wzorców nie dowodzi nieobecności każdego możliwego sekretu. Nie otwierano plików logowania ani nie wyświetlano tokenów. `.venv`, pliki Kaggle, klucze, `.env`, konfiguracja lokalna i eksporty są ignorowane przez Git.

Gradio działa lokalnie z `share=False`; dostęp do datasetu i katalogów checkpointów jest zablokowany dla pobierania plików przez UI. Eksporty są zapisywane lokalnie i nie są publikowane. Checkpointy PyTorch/YOLO należy ładować wyłącznie z zaufanego wydania po weryfikacji SHA-256, ponieważ ich format może wykorzystywać pickle.

## Limity GitHub i wybrana dystrybucja

Sprawdzono [limity zwykłych plików GitHub](https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github): ostrzeżenie powyżej 50 MiB, blokada powyżej 100 MiB. [Dokumentacja Releases](https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases) wskazuje pliki poniżej 2 GiB oraz do 1000 assetów. Dlatego kod i dokumentacja trafiają do Git, a gotowe modele do Release v1.0.0. Research jest podzielony na niezależnie rozpakowywane części poniżej limitu; pobiera się je łącznie. Nie wprowadzono kosztów ani dodatkowego mechanizmu Git LFS dla zakończonych eksperymentów.
