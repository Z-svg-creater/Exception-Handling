# Python Exception Handling (Smart ATM System)

## 📌 Overview
This project demonstrates **Exception Handling** in Python using a practical, menu-driven **Smart ATM System**. The program handles runtime errors smoothly without crashing and covers built-in exceptions, custom exceptions, and all four exception-handling blocks (`try`, `except`, `else`, `finally`).

## 🛠️ Exception Types Covered
1. **`ValueError`**: Handles non-numeric inputs or negative withdrawal amounts.
2. **`KeyError`**: Handles invalid account numbers during login.
3. **`ZeroDivisionError`**: Handles division by zero when calculating a monthly budget.
4. **`IndexError`**: Handles out-of-range index lookups in transaction history.
5. **`FileNotFoundError`**: Handles missing receipt files when attempting to read records.
6. **`TypeError`**: Handles data type mismatches.
7. **`InsufficientBalanceError` (Custom Exception)**: User-defined exception raised when withdrawal exceeds the available balance.

## 🚀 How to Run
1. Make sure Python 3 is installed on your system.
2. Run the script using the terminal:
   ```bash
   python atm_exception_handling.py
   ```
