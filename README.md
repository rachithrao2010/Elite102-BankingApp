# Elite 102 Banking App
A modern, secure banking simulation built with Python, [CustomTkinter](https://tcl.tk), and [sv-ttk](https://github.com).

## Key Features
*   **Modern UI:** High-performance dashboard using `CustomTkinter` and the Sun Valley theme.
*   **Secure Authentication:** User credentials protected via **SHA-512 password hashing**.
*   **Bank Logic:** Fully functional **Deposit** and **Withdrawal** system with real-time balance updates.
*   **Overdraft Protection:** Backend validation prevents accounts from falling into a negative balance.
*   **Persistence:** All transactions and account data are saved to an [SQLite3](https://python.org) database.
*   **Automated Testing:** 5 comprehensive unit tests to ensure mathematical and logic accuracy.

## Installation
1. **Python Requirement:** Python 3.10 or higher.
2. **Install Dependencies:**
   ```bash
   pip install customtkinter sv-ttk
   ```

## Getting Started
1. **Launch the App:**
   ```bash
   python main.py
   ```
2. **Run Backend Tests (if you want to):** 
   To verify the banking logic independently of the UI, run:
   ```bash
   python -m unittest -v main.py
   ```
