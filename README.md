# Scientific Calculator (Tkinter)

![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?logo=python&logoColor=white)
![GUI](https://img.shields.io/badge/GUI-Tkinter-informational)
![License](https://img.shields.io/badge/license-MIT-green)

A desktop calculator written in Python and Tkinter: my first GUI project, built in an object-oriented style.

![Screenshot of the calculator](docs/screenshot.png)

## Features

- Basic arithmetic: `+ − × ÷`
- Powers and roots: **x², x³, √x, ∛x**
- Two-line display: the running expression above, the result below
- Clear button and an *About* menu
- Safe evaluation: only numbers and operators are evaluated, and invalid input (e.g. division by zero) shows "Error" instead of crashing

## Getting started

No extra packages are needed; Tkinter comes with Python.

```bash
git clone https://github.com/Diva96/tkinter-calculator.git
cd tkinter-calculator
python calculator.py
```

## What I learned

- Building a GUI from a single `CalculatorApp` class
- Laying out a button grid with `grid()` and generating buttons in a loop
- Event handling with callbacks, and showing errors with `messagebox`

## Author

**Divagar Yogananth**, Computing Science student at Coventry University London
[GitHub](https://github.com/Diva96) · [LinkedIn](https://www.linkedin.com/in/divagar-yogananth)
