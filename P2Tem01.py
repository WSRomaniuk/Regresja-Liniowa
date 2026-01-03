# Import potrzebnych bibliotek
import customtkinter as ctk
from customtkinter import *
from P2Tem01_functions import *  # import funkcji z pliku P2Tem01_functions.py
from tkinter import StringVar
-
ctk.set_appearance_mode("dark")  # tryb ciemny interfejsu
ctk.set_default_color_theme("blue")  # domyslny kolor niebieski

app = CTk() # stworzenie instacji aplikacji customtkinter
app.geometry("500x400") # usawienie wielkosci aplikacji

file = None
regression_type = StringVar(app, "Regresja liniowa")  # ustawienie domyslnej wartosci typu regresji na liniową


# Funkcja która będzie wywoływana po nacisnieciu przycisku, będzie uruchamiała wybór pliku
def choose_file():
    global file
    file = chooseFile()  # przypisanie wybranego pliku do zmiennej


# Funkcja uruchamiana po wybraniu opcji regresji liniowej za pomocą radioButton
def choose_regression_type_linear():
    global regression_type
    regression_type.set("Regresja liniowa")  # ustawienie wartosci zmiennej na Regresję liniową


# Funkcja uruchamiana po wybraniu opcji regresji nieliniowej za pomocą radioButton
def choose_regression_type_nonlinear():
    global regression_type
    regression_type.set("Regresja nieliniowa")  # ustawienie wartosci zmiennej na Regresję nieliniową


# Funkcja uruchamiana po wcisnięciu przycisku "Oblicz"
def calculate():
    global file, regression_type

    try:
        if file is None:               # sprawdzenie czy plik został wybrany
            raise ValueError("Nie wybrano pliku!")
        dataFrame = readData(file)               # przypisanie danych do zmiennej dataFrame za pomocą funkcji readData
        regression_type_str = regression_type.get()            # pobranie wartosci zmiennej i ustawienie typu regresji na "liniową" lub "nieliniową"
        regression_type_int = 1 if regression_type_str == "Regresja liniowa" else 2  # ustawienie wartosci 1 lub 2 w zależnosci od rodzaju regresji

        regression = regressionCompute(dataFrame, regression_type_int) # obliczenie regresji za pomocą funkcji
        regressionPlot(dataFrame, regression, regression_type_str)     # narysownie odpowiedniego wykresu
    except ValueError as e:
        print(e)


# Funkcja uruchamiana po uruchomieniu programu, nazwa zgodna z wytycznymi
# Funkcja tworzy elementy interfejsu i przypisuje im komendy
def click_fun(wn, _ml):
    global file, regression_type

    headline_font = ctk.CTkFont(family="Helvetica", size=34, slant="italic")  # stworzenie czcionki dla nagłówka
    ProjectLabel = CTkLabel(master=app, text="Projekt Regresja", font=headline_font)  # stworzenie nagłówka
    ProjectLabel.pack(pady=20)  # wyswietlenie nagłówka

    FileChoiceButton = CTkButton(master=app, text="Wybierz plik", command=choose_file)  # stworzenie przycisku obsługującego wybór pliku
    FileChoiceButton.pack(pady=20) # wyswietlenie przycisku

    regressionTypeLabel = CTkLabel(master=app, text="Wybierz rodzaj regresji:") # stworzenie napisu z poleceniem wyboru regresji
    regressionTypeLabel.pack(pady=10)  # wyswietlenie napisu

    radioButtonFrame = ctk.CTkFrame(app)  # stworzenie ramki dla przycisków Radio
    radioButtonFrame.pack()  # wyswietlenie ramki

    # stworzenie przycisku radio do wyboru regresji liniowej
    linearRadioButton = ctk.CTkRadioButton(master=radioButtonFrame, text="Liniowa", variable=regression_type, value="Regresja liniowa", command=choose_regression_type_linear)
    linearRadioButton.pack(side="left")

    # stworzenie przycisku radio do wyboru regresji nieliniowej
    nonlinearRadioButton = ctk.CTkRadioButton(master=radioButtonFrame, text="Nieliniowa", variable=regression_type, value="Regresja nieliniowa", command=choose_regression_type_nonlinear)
    nonlinearRadioButton.pack(side="left")

    CalculateButton = CTkButton(master=app, text="Oblicz", command=calculate, width=300, height=60) # stworzenie przycisku do obliczenia
    CalculateButton.pack(pady=30) # wyswietlenie przycisku

    app.mainloop()  # pętla programu


if __name__ == "__main__":
    click_fun(None,None)
