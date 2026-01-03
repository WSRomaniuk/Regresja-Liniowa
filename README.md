# 📈 Linear & Nonlinear Regression Calculator

**Course Project: Scripting Languages (Summer 2023/2024)** **Group:** 2  

A desktop application written in **Python**, designed to load data from spreadsheets, calculate regression coefficients (linear or nonlinear), and visualize the results on interactive charts.

---

## 🚀 Key Features

* **GUI Interface:** Modern and clean user interface built using the `CustomTkinter` library.
* **Data Import:** Support for Excel files (`.xlsx`) from local storage.
* **Model Selection:** Ability to switch between linear and nonlinear regression using *Radio Buttons*.
* **Visualization:**
    * Generates charts in a separate window.
    * **Blue dots:** Measured data points.
    * **Red line:** Fitted regression model.
    * **Results:** Displays calculated coefficients directly on the chart.
* **Error Handling:** Robust protection against calculation attempts without a selected file (using `try/except` blocks).
* **Flexibility:** Allows changing the regression type for the currently loaded file without the need to reload the data.
* **Automation:** The program automatically sorts input data before performing calculations (ensuring compatibility with NumPy algorithms).

---

## 🛠️ Requirements & Installation

The project requires a Python interpreter and the following libraries (listed in `requirements.txt`):

* `numpy`
* `matplotlib`
* `pandas`
* `tkinter` (Standard library)
* `customtkinter`
* `openpyxl` (For Excel file handling)

### Dependency Installation:
```bash
pip install -r requirements.txt
