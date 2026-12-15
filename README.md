# Python CLI Calculator 

## Project Overview
A modular, command-line calculator built in Python featuring structured function dispatch, type annotations, and comprehensive exception handling for invalid inputs and mathematical edge cases.


## Features
- **Core Arithmetic Operations:** Addition, subtraction, multiplication, division, exponentiation, and modulus.
- **Defensive Exception Handling:** Gracefully catches `ValueError` for non-numeric inputs and `ZeroDivisionError` for division/modulus by zero without crashing the session.
- **Clean Architecture:** Uses a dictionary-based operation dispatch pattern (`OPERATIONS`) rather than repetitive conditional chains.
- **Clear Status Messages:** Reports whether each operation succeeded or failed using `else` and `finally` blocks.
- **Repeat or Exit Prompt:** Asks whether to perform another operation and repeats the  question if the answer isn't valid.

## Technologies Used
- Python 3
- Git & GitHub
- Visual Studio Code (VS Code)

## How to Run
1. Clone the repository:
   ```bash
   git clone https://github.com/MapulaMokoma/python-calculator.git
   cd python-calculator
   ```
2. Run the calculator:
   ```bash
   python3 Calculator.py
   ```

## Author
Mapula Mokoma
