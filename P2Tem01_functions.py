#import potrzebnych bibliotek
import pandas
import numpy
import matplotlib.pyplot as plt
from tkinter import filedialog

numpy.set_printoptions(suppress=True) #wyłączenie notacji naukowej (czasami pojawiała się przy wartosciach współczynników

#FUNCTIONS


# Funckja do wyboru plików za pomocą okna dialogowego
def chooseFile():
    file = filedialog.askopenfilename()
    return file


# Funkcja do odczytu dancyh z arkusza Excel za pomocą pandas aby umożliwić ich analizę
def readData(file):
    dataFrame = pandas.read_excel(file)
    return dataFrame


# Funkcja sortująca dwie kolumny (potrzebne do prawidłowych wyników)
def sort(columnx, columny):    # funkcja pobiera jako argumenty dwie kolumny
    n = len(columnx)
    for i in range(n):
        for j in range(0, n - i - 1):
            if columnx[j] > columnx[j + 1]:
                columnx[j], columnx[j + 1] = columnx[j + 1], columnx[j]
                columny[j], columny[j + 1] = columny[j + 1], columny[j]
    return columnx, columny     # funkcja zwraca dwie kolumny


# Funkcja do obliczania współczynników regresji
def regressionCompute(dataFrame, regressionType):  # funckja pobiera jako argumenty dane oraz typ wybranej regresji
    headers = dataFrame.columns.ravel()            # przekazanie do listy headers nagłówków kolumn z danych
    columnx = dataFrame[headers[0]].tolist()       # przekazanie wartosci z kolumn do list
    columny = dataFrame[headers[1]].tolist()       # jak wyżej
    sort(columnx,columny)                          # sortowanie
    regression = numpy.polyfit(columnx, columny, regressionType)   # obliczanie regresji numpy, argumenty to dwie kolumny oraz typ regresji (stopień wielomianu: 1 dla liniowej, 2 dla nieliniowej)
    return regression                              # funkcja zwraca regresję


# Funkcja do wykreslania danych i regresji na wykresie
def regressionPlot(dataFrame, regression, regression_type_str):  # funkcja pobiera jako argumenty dane, regresję oraz typ regresji jako nazwę ("Liniowa", "Nieliniowa")
    headers = dataFrame.columns.ravel()                          # przekazanie do listy headers nagłówków kolumn z danych
    columnx = dataFrame[headers[0]].tolist()                     # przekazanie wartosci z kolumn do list
    columny = dataFrame[headers[1]].tolist()                     # jak wyżej
    sort(columnx, columny)                                       # sortowanie
    plt.figure(figsize=(12, 10))                                 # ustawienie wielkosci wykresu
    plt.plot(columnx, columny, 'o')                        # narysowanie danych jako kropek
    plt.plot(columnx, numpy.polyval(regression, columnx), color='red', label=regression_type_str) #rysowanie krzywej regresji na wykresie: columnx - wartosc X, numpy.polyval(regression, columnx) - wartosci Y, które są obliczane na podstawie współczynników regresji oraz wartości X
    plt.xlabel(headers[0], fontsize=15)                          # ustawienie opisów osi
    plt.ylabel(headers[1], fontsize=15)                          # jak wyżej
    plt.suptitle(regression_type_str, fontsize=30)               # dopisanie tytułu jako nazwę regresji
    plt.title("Współczynniki: "+str(regression), fontsize=15)    # dopisanie wyników regresji (współczynniki)
    plt.legend()                                                 # dodanie legendy
    plt.grid(True)                                               # dodanie siatki
    plt.show()                                                   # wyswietlenie wykresu


