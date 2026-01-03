# 📈 Kalkulator Regresji Liniowej i Nieliniowej

**Projekt zaliczeniowy: Języki Skryptowe (Lato 2023/2024)** **Grupa:** 2  

Aplikacja desktopowa napisana w języku Python, służąca do wczytywania danych z arkuszy kalkulacyjnych, obliczania współczynników regresji (liniowej lub nieliniowej) oraz wizualizacji wyników na wykresach.



## 🚀 Funkcjonalności

* **Interfejs GUI:** Nowoczesny i przejrzysty interfejs zbudowany przy użyciu biblioteki `CustomTkinter`.
* **Wczytywanie danych:** Obsługa plików Excel (`.xlsx`) z lokalnego dysku.
* **Wybór modelu:** Możliwość wyboru między regresją liniową a nieliniową za pomocą *Radio Buttons*.
* **Wizualizacja:**
    * Generowanie wykresu w osobnym oknie.
    * Niebieskie punkty: dane pomiarowe.
    * Czerwona linia: dopasowany model regresji.
    * Wyświetlanie obliczonych współczynników bezpośrednio na wykresie.
* **Obsługa błędów:** Zabezpieczenie przed próbą obliczeń bez wybranego pliku (blok `try/except`).
* **Elastyczność:** Możliwość zmiany typu regresji dla załadowanego pliku bez konieczności ponownego wczytywania danych.
* **Automatyzacja:** Program automatycznie sortuje dane wejściowe przed wykonaniem obliczeń (wymóg biblioteki NumPy).

---

## 🛠️ Wymagania i Instalacja

Projekt wymaga zainstalowanego interpretera Python oraz następujących bibliotek (zawartych w pliku `requirements.txt`):

* `numpy`
* `matplotlib`
* `pandas`
* `tkinter` (biblioteka standardowa)
* `customtkinter`
* `openpyxl` (do obsługi Excela)

### Instalacja zależności:
```bash
pip install -r requirements.txt
