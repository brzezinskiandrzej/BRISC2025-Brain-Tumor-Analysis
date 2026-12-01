# BRISC2025 v1.0.0

Prywatne wydanie dla zaproszonego zespołu, przeznaczone do niekomercyjnych celów edukacyjnych.

Kompletna dystrybucja zakończonego projektu, z jednym finalnym notebookiem, polską dokumentacją, instalatorem i gotowymi modelami. Domyślny tryb: inference only, bez treningu i bez odtwarzania długich eksperymentów.

Modele główne: ResNet50 (T=1,0), YOLO11n Optuna (confidence 0,025 / NMS 0,7), U-Net++ last (próg 0,3 / min. komponent 20 px). Freeze: 6122b562cf98b9f4. Demo zawiera wszystkie wymagane zależności artefaktowe Gradio/XAI/smoke; Research zawiera dodatkowo zachowane modele porównawcze i raporty badań. Oba warianty wymagają lokalnego datasetu v6 pobranego od źródła.

MRI i nakładki nie są dołączone. Części Research pobierz wszystkie. Użyj `bash download_assets.sh demo` albo `research`; skrypt sprawdza SHA-256 archiwów i plików według manifestów z repozytorium. Zależności i Quick Start są opisane w README. Przed korzystaniem zapoznaj się z LICENSE, NOTICE.md oraz docs/LICENSES_AND_PRIVACY.md, oraz dołączonym LICENSES_ADDENDUM_v1.0.0.md: oficjalne metadane Kaggle potwierdziły CC BY 4.0 dla v6. Dokumenty LEGAL w archiwach odzwierciedlają wcześniejszy etap audytu; aktualny przegląd jest w repozytorium. Demonstrator nie jest narzędziem diagnostycznym.
