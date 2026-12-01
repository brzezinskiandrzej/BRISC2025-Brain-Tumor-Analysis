## 16. Podsumowanie eksperymentów i wyniki końcowe
### 16.1. Cel, zakres i przygotowanie danych
Celem było porównanie architektur uczenia głębokiego dla trzech zadań na obrazach MRI BRISC2025: klasyfikacji czterech klas, detekcji obszaru guza oraz segmentacji binarnej. Projekt obejmował import, walidację integralności, EDA (rozkłady, korelacje, PCA, IQR), kontrolę podobieństwa obrazów, preprocessing, trening, optymalizację, ocenę na zamrożonym teście, XAI i demonstrator. Dane: [BRISC2025 — Kaggle](https://www.kaggle.com/datasets/briscdataset/brisc2025/). Licencja konkretnego wydania oraz prywatność nie zostały potwierdzone.

W zbiorze wejściowym było 6000 obrazów klasyfikacji i 4793 par obrazu z maską. Kontrola SHA-256, hashów pikseli, pHash/dHash i SSIM służyła ograniczeniu przecieku podobnych obrazów. Ostateczny podział przyjęto po konserwatywnym grupowaniu niepewnych par (korekta etapu I przed treningiem II), a nie z pierwszego raportu etapu I. Wyłączono 109 aktywnych obrazów należących do grup ze sprzecznymi maskami z zadań detekcji i segmentacji (9 train, 100 test); klasyfikacja zachowała te przypadki. Negatywy mają puste maski/etykiety. Preprocessing referencyjny: letterbox, normalizacja ImageNet, bez CLAHE, augmentacja tylko train, bez odbicia poziomego; YOLO korzysta z własnej normalizacji pikseli. Brak identyfikatorów pacjentów uniemożliwia gwarancję niezależności na poziomie pacjentów.

**Ostateczny zamrożony podział (raport II, potwierdzony w III–VI):**

| Zadanie        |   Train |   Val |   Test |   Razem |
|:---------------|--------:|------:|-------:|--------:|
| classification |    4124 |   729 |    992 |    5845 |
| segmentation   |    4115 |   729 |    892 |    5736 |
| detection      |    4115 |   729 |    892 |    5736 |

Fingerprint podziału: `7399cf02394605c8a9c9dbc3ce316ff896c24a811b983ea52a18269def8f4118`. SHA-256 manifestu: `4eaa0c3b88ce1fd246d90382c1dcd1010cc126fff1bd3a4a415159661ca8b605`.

### 16.2. Modele bazowe — historyczne wyniki walidacji (II–IV)
Historyczne wyniki z wykonanych notebooków II–IV. Klasyfikatory z II nie miały dostępnych wag przy etapie V, dlatego odtworzono je w V; nie utożsamiamy wyników pierwotnych z ponownym treningiem.

**Klasyfikacja — etap II**

| Model           | Accuracy   | Macro F1   |   Parametry |
|:----------------|:-----------|:-----------|------------:|
| cnn_baseline    | 94.10%     | 94.08%     |      520612 |
| resnet50        | 99.31%     | 99.33%     |    23516228 |
| efficientnet_b0 | 99.31%     | 99.33%     |     4012672 |

**Detekcja — etap III**

| Model   | mAP50   | mAP50:95   | Czułość @0,25   | Swoistość @0,25   |
|:--------|:--------|:-----------|:----------------|:------------------|
| yolo11n | 85.30%  | 61.24%     | 91.61%          | 98.22%            |
| yolo11s | 84.23%  | 61.31%     | 86.25%          | 98.82%            |

**Segmentacja — etap IV**

| Model        | Dice+   | IoU+   | Swoistość obrazowa @0,5   |   Fałszywe maski |   Epoka best |
|:-------------|:--------|:-------|:--------------------------|-----------------:|-------------:|
| unet         | 86.62%  | 79.54% | 94.67%                    |                9 |           39 |
| unetplusplus | 86.89%  | 79.79% | 84.02%                    |               27 |           28 |

U-Net++ z epoki 38 (last) miał korzystniejszy kompromis między swoistością i Dice niż checkpoint wybrany wyłącznie wg najlepszego Dice. Zbadano to w V, przed testem.

### 16.3. Optymalizacja — etap V
Wykonano po 20 prób Optuna dla EfficientNet-B0, YOLO11n i U-Net (łącznie 60, wraz z próbami pruned), po maks. 20 epok w próbie. Ablation study: 21 konfiguracji (7 + 5 + 9), wspólny budżet przesiewowy oraz seed. Pełne treningi najlepszych konfiguracji, powtórzenia seedów 42/43/44, dobór progów, kalibracja i postprocessing były prowadzone na danych treningowych/walidacyjnych. Nie otwierano testu w V.

**Ablation study — wyniki przesiewowe, nie wyniki testu:**

**Optuna — podsumowanie prób przesiewowych**

| Zadanie        |   COMPLETE |   PRUNED |   Najlepszy trial | Wynik   |          LR |          WD | Dodatkowo     |
|:---------------|-----------:|---------:|------------------:|:--------|------------:|------------:|:--------------|
| classification |          6 |       14 |                 0 | 99.475% | 0.00047825  | 1.00055e-05 | LR głowicy ×3 |
| detection      |          4 |       16 |                 5 | 62.122% | 0.000298795 | 3.1772e-05  | —             |
| segmentation   |          3 |       17 |                 0 | 85.952% | 9.78411e-05 | 1.22947e-05 | tversky       |

Najlepsze konfiguracje poddano pełnemu treningowi; wartości w tabeli dotyczą budżetu przesiewowego.

| Zadanie        | Eksperyment           | Metryka   |   Różnica od ref. (p.p.) |
|:---------------|:----------------------|:----------|-------------------------:|
| classification | reference             | 99.35%    |                     0    |
| classification | clahe                 | 99.46%    |                     0.11 |
| classification | no_augmentation       | 99.44%    |                     0.09 |
| classification | extended_augmentation | 99.46%    |                     0.11 |
| classification | higher_resolution     | 99.19%    |                    -0.16 |
| classification | minmax                | 99.19%    |                    -0.16 |
| classification | mri                   | 99.06%    |                    -0.29 |
| detection      | reference             | 59.48%    |                     0    |
| detection      | clahe                 | 59.08%    |                    -0.4  |
| detection      | no_augmentation       | 60.20%    |                     0.72 |
| detection      | extended_augmentation | 57.60%    |                    -1.88 |
| detection      | higher_resolution     | 61.45%    |                     1.97 |
| segmentation   | reference             | 86.52%    |                     0    |
| segmentation   | clahe                 | 85.79%    |                    -0.73 |
| segmentation   | no_augmentation       | 85.50%    |                    -1.02 |
| segmentation   | extended_augmentation | 86.19%    |                    -0.33 |
| segmentation   | higher_resolution     | 86.51%    |                    -0.01 |
| segmentation   | minmax                | 86.27%    |                    -0.25 |
| segmentation   | mri                   | 85.92%    |                    -0.61 |
| segmentation   | bce                   | 84.98%    |                    -1.54 |
| segmentation   | tversky               | 86.01%    |                    -0.51 |

Metryki: Macro F1 (klasyfikacja), mAP50:95 (detekcja), Dice+ (segmentacja). Wyższa rozdzielczość korzystna dla detekcji w przesiewie, nie dla pozostałych zadań; CLAHE nie zapewniła systematycznej poprawy. Zestawienia z pojedynczego seedu nie dowodzą istotności statystycznej.

**Wykresy ablation study z etapu V**

(Wykres w finalnym notebooku oraz pakiecie Research.)

(Wykres w finalnym notebooku oraz pakiecie Research.)

(Wykres w finalnym notebooku oraz pakiecie Research.)

**Powtarzalność treningu (trzy seedy, metryki treningowo-walidacyjne)**

| Zadanie        |   N | Średnia   |   SD (p.p.) |
|:---------------|----:|:----------|------------:|
| classification |   3 | 99.42%    |        0.32 |
| detection      |   3 | 60.83%    |        1.13 |
| segmentation   |   3 | 86.46%    |        0.41 |

W segmentacji metryka powtórzeń dotyczy protokołu treningowego, nie końcowego postprocessingu.

### 16.4. Niezależny zbiór testowy — etap VI
Zamrożono modele, wagi, progi i kalibrację przed inferencją testową. Porównano 15 konfiguracji; `U-Net Combined` i `U-Net Optuna` mają identyczne wagi i politykę inferencji, nie stanowią niezależnych modeli. Poniższe wartości odczytano z `validation_test_comparison.csv` etapu VI.

**classification — test**

| Model           | Główny   | accuracy   | macro_f1   |
|:----------------|:---------|:-----------|:-----------|
| Własna CNN      | Nie      | 83.17%     | 81.88%     |
| EfficientNet-B0 Combined         | Nie      | 96.37%     | 96.03%     |
| EfficientNet-B0 | Nie      | 95.87%     | 95.26%     |
| EfficientNet-B0 Optuna           | Nie      | 97.48%     | 97.04%     |
| ResNet50        | Tak      | 97.48%     | 97.31%     |

**detection — test**

| Model    | Główny   | map50   | map50_95   | localization_recall   | sensitivity   | specificity   |
|:---------|:---------|:--------|:-----------|:----------------------|:--------------|:--------------|
| YOLO11n Combined  | Nie      | 86.46%  | 61.86%     | 84.74%                | 96.95%        | 97.84%        |
| YOLO11n Optuna    | Tak      | 84.43%  | 61.19%     | 85.11%                | 96.81%        | 96.40%        |
| YOLO11n  | Nie      | 83.96%  | 60.61%     | 83.00%                | 93.76%        | 99.28%        |
| YOLO11s  | Nie      | 82.82%  | 60.16%     | 81.51%                | 91.90%        | 97.12%        |

**segmentation — test**

| Model        | Główny   | dice_positive   | iou_positive   | image_sensitivity_overlap   | image_specificity   |
|:-------------|:---------|:----------------|:---------------|:----------------------------|:--------------------|
| U-Net Combined      | Nie      | 85.56%          | 77.81%         | 98.80%                      | 100.00%             |
| U-Net Optuna        | Nie      | 85.56%          | 77.81%         | 98.80%                      | 100.00%             |
| U-Net best   | Nie      | 84.80%          | 77.36%         | 97.48%                      | 100.00%             |
| U-Net last   | Nie      | 84.71%          | 77.25%         | 97.34%                      | 100.00%             |
| U-Net++ best | Nie      | 85.44%          | 78.29%         | 97.21%                      | 97.84%              |
| U-Net++ last | Tak      | 85.70%          | 78.35%         | 98.14%                      | 99.28%              |

**Generalizacja głównych modeli**

| Zadanie        | Metryka       | Val    | Test   |   Zmiana (p.p.) |
|:---------------|:--------------|:-------|:-------|----------------:|
| classification | macro_f1      | 99.60% | 97.31% |           -2.29 |
| detection      | map50_95      | 61.56% | 61.19% |           -0.37 |
| segmentation   | dice_positive | 86.88% | 85.70% |           -1.18 |

**Wykresy generalizacji z etapu VI**

(Wykres w finalnym notebooku oraz pakiecie Research.)

(Wykres w finalnym notebooku oraz pakiecie Research.)

(Wykres w finalnym notebooku oraz pakiecie Research.)

**Porównania sparowane – bootstrap grupowy (5000 powtórzeń)**

| Zadanie        | Główny            | Baseline        | Metryka             |   Różnica (p.p.) | 95% PU (p.p.)   |
|:---------------|:------------------|:----------------|:--------------------|-----------------:|:----------------|
| classification | resnet50          | efficientnet_b0 | macro_f1            |             2.06 | +0.65 do +3.46  |
| detection      | optuna_full       | yolo11n         | localization_recall |             2.11 | +0.12 do +4.07  |
| segmentation   | unetplusplus_last | unet            | dice_positive       |             0.9  | +0.11 do +1.67  |

Nominalne przedziały 95% dla grup podobieństwa obrazów, bez korekty na wielokrotne porównania. Nie są to przedziały na poziomie pacjentów. W tych trzech porównaniach dolna granica jest dodatnia, ale nie identyfikuje izolowanego efektu architektury czy Optuny.

**Kalibracja na niezależnym teście**

| Model           |   Temperatura |   NLL przed |   NLL po |   ECE po |
|:----------------|--------------:|------------:|---------:|---------:|
| Własna CNN      |       0.86635 |     0.48791 |  0.52854 |  0.08662 |
| ResNet50        |       1       |     0.14818 |  0.14818 |  0.0192  |
| EfficientNet-B0 |       1.05696 |     0.20007 |  0.19168 |  0.0279  |
| EfficientNet-B0 Optuna           |       1.26587 |     0.10875 |  0.09213 |  0.01474 |
| EfficientNet-B0 Combined         |       1       |     0.16634 |  0.16634 |  0.02863 |

ResNet50 i EfficientNet-B0 Combined pozostawiono z T=1 po odrzuceniu źle generalizującej kalibracji na walidacji. EfficientNet-B0 Optuna ma niższy NLL na teście niż ResNet50; nie zmieniamy wyboru modelu ani temperatur na podstawie testu.

### 16.5. Explainable AI, błędy i niepewność — etap VII
39 przypadków XAI (12 losowanych warstwowo, 27 celowo dobranych), 268 map. Analiza błędów objęła 992 obrazy klasyfikacji i 892 wspólne obrazy detekcji/segmentacji. Próba losowa jest zbalansowana po klasach, nie reprezentuje naturalnego rozkładu testu. Metryki przestrzenne dla 9 losowych obrazów z guzem; Deletion dla wszystkich 12 losowych obrazów. Wyniki nie służą do dalszego dostrajania.

| Metoda        | Istotność w GT   | Top 10% IoU   |   Deletion AUC advantage |
|:--------------|:-----------------|:--------------|-------------------------:|
| cls_gradcam   | 12.75%           | 11.14%        |                    4.542 |
| cls_gradcampp | 12.31%           | 11.14%        |                    4.439 |
| cls_lime      | 5.65%            | 5.78%         |                    5.632 |
| cls_shap      | 7.71%            | 8.67%         |                    5.865 |

Grad-CAM koncentruje więcej dodatniej istotności w masce guza, SHAP i LIME osiągają wyższy wynik Deletion. Test perturbacyjny może faworyzować metody oparte na perturbacjach; brak dowodu klinicznego rozumowania. Dla 9 przypadków z guzem istotność w GT: YOLO Occlusion 16,95%, U-Net++ Grad-CAM 1,96%, U-Net++ Occlusion 20,73%. Metryki zależą od celu i definicji mapy.

| Model           |   Błędy | Średnia pewność błędnej predykcji   |   Błędy ≥95% confidence |
|:----------------|--------:|:------------------------------------|------------------------:|
| Własna CNN      |     167 | 82.25%                              |                      43 |
| ResNet50        |      25 | 85.78%                              |                      13 |
| EfficientNet-B0 |      41 | 82.57%                              |                      15 |
| EfficientNet-B0 Optuna           |      25 | 80.92%                              |                       8 |
| EfficientNet-B0 Combined         |      36 | 85.52%                              |                      15 |

ResNet50: 13/25 błędów przy confidence ≥95%. Wysokie prawdopodobieństwo nie oznacza poprawności. Oponiaki odpowiadają za 19/25 błędów wieloklasowych; glejaki dominują w błędach lokalizacji i segmentacji.

**Wykresy zapisane w etapie VII (bez ponownych obliczeń)**

(Wykres w finalnym notebooku oraz pakiecie Research.)

(Wykres w finalnym notebooku oraz pakiecie Research.)

**Komplementarność zadań (753 wspólne obrazy z guzami):** oba modele bez zdefiniowanego błędu lokalizacji: 665, tylko YOLO popełnia błąd: 74, tylko U-Net++: 5, oba: 9. Dla YOLO kryterium to brak jakiegokolwiek dopasowania boxa przy IoU 0,5, dla segmentacji brak pokrycia maski. Nie mylić tego odsetka obrazów z recall wszystkich boxów (85,11%). Wyniki uzasadniają równoległą prezentację predykcji, nie dowodzą skuteczności zespołu modeli.

### 16.6. Wnioski końcowe
1. Transfer learning wyraźnie poprawił generalizację względem własnej CNN (Macro F1 test: 81,88% wobec 97,31% ResNet50). EfficientNet-B0 Optuna uzyskał identyczne Accuracy (97,48%) przy niższym NLL. ResNet50 pozostaje głównym modelem zgodnie z wyborem przed testem.
2. YOLO11n Optuna osiągnął recall lokalizacji 85,11% przy mAP50:95 61,19%. Dobór progu zredukował liczbę przeoczonych obrazów na walidacji kosztem dodatkowych fałszywych alarmów. Combined uzyskał wyższe mAP na teście, lecz nie zmieniamy zamrożonego wyboru.
3. U-Net++ last po postprocessingu osiągnął Dice+ 85,70%, swoistość obrazową 99,28% i pokrycie guza na 739/753 obrazach pozytywnych. Wybór checkpointu według pojedynczej metryki nie gwarantuje najlepszego kompromisu; próg i filtrowanie komponentów mają znaczenie.
4. Optuna i ablation study dały niewielkie, zależne od zadania poprawy. Większa rozdzielczość nie zawsze pomaga, podobnie CLAHE i rozszerzona augmentacja. Badanie kontrolowane pozwala uzasadnić wybory, lecz nie dowodzi uniwersalnej przewagi metod.
5. XAI pokazuje różnicę między zgodnością przestrzenną a wpływem perturbacji na wynik modelu. Najtrudniejsze przypadki: oponiaki w klasyfikacji oraz glejaki w lokalizacji. Wysoka pewność klasyfikatora może wystąpić przy błędzie; konieczna jest ostrożna interpretacja.
6. Demonstrator VIII integruje prezentację trzech niezależnych zadań, bez nowej reguły diagnostycznej i bez dodatkowego treningu. Wartość projektu polega na reprodukowalnym procesie badawczym i możliwości jakościowego przeglądu wyników.

### 16.7. Ograniczenia i dalsze prace
- Brak identyfikatorów pacjentów i walidacji zewnętrznej: nie można deklarować skuteczności klinicznej ani niezależności pacjentów. Grupy duplikatów ograniczają, lecz nie eliminują ryzyka przecieku.
- Analiza dotyczy przekrojów 2D, a nie wolumenów MRI; HD95 i maski są w pikselach przeskalowanej siatki. `no_tumor` to etykieta datasetu, nie stwierdzenie zdrowia.
- Wyłączenie 100 obrazów testowych ze sprzecznymi maskami wpływa na reprezentatywność detekcji/segmentacji; wyniki tych zadań nie dotyczą wszystkich 992 obrazów klasyfikacyjnych.
- Wielokrotnie użyta walidacja może prowadzić do optymizmu; test był zamrożony przed VI, a późniejsze XAI jest retrospektywne. Nie dobieramy progów po teście. Bootstrap nie uwzględnia pacjentów, wielokrotnych porównań ani pełnej niepewności treningu.
- Mała, częściowo celowo dobrana próba XAI; SHAP jako grupowa aproksymacja Monte Carlo, LIME jako model zastępczy na grupach siatki, Grad-CAM++ jako aproksymacja z gradientów pierwszego rzędu. Mapa nie jest dowodem poprawnej lokalizacji ani przyczynowości.
- Potwierdzić licencję konkretnego wydania BRISC2025 i wykonać przegląd prywatności (w etapie I wykryto potencjalnie identyfikujące pola EXIF); nie publikować MRI ani danych pochodnych przed przeglądem. W dalszej pracy: niezależny zbiór z ID pacjentów, ocena przez ekspertów, testy odporności i prospektywna walidacja reguł niepewności.
- Demonstrator obsługuje wyłącznie PNG/JPEG 2D podobne do BRISC2025. Brak walidacji DICOM, dowolnych protokołów MRI i danych spoza rozkładu. Nie jest produktem klinicznym.

### 16.8. Reprodukowalność i źródła wyników
Źródła: wykonane notebooki II–IV (historyczne), `brisc_stage5_audit.zip` (Optuna, ablation i powtarzalność), `brisc_stage6_audit.zip` (zamrożenie, predykcje, metryki), `brisc_stage7_audit.zip` (XAI i błędy), wykonany `brisc2025_brain_tumor_etap7_WSL_GPU_FIXED2(1).ipynb`. Zachować lokalnie przygotowane tabele, dataset i wagi oraz katalogi wyników V–VII. Wszystkie parametry demonstracji pobierane z `freeze.json`; żadna konfiguracja nie jest dostrajana w VIII. W notebooku finalnym historyczne komórki są nieaktywne. Uruchomienie od sekcji 15 nie wykonuje poprzednich etapów.

### 16.9. Raport techniczny i uruchomienie demonstratora
Raport VIII opisuje gotowość interfejsu i stan krótkiej kontroli zgodności, nie nowe wyniki skuteczności. Archiwum techniczne nie zawiera MRI, map XAI, wag ani wyników przesyłanych przez UI. Po uruchomieniu serwera użyj lokalnego adresu wyświetlonego w logu. Zamknięcie kernela zatrzyma serwer; ponowne wykonanie ostatniej komórki zamknie wcześniejszą instancję. Po zakończeniu pokazu można wykonać `DEMO8.close()` w nowej komórce.
