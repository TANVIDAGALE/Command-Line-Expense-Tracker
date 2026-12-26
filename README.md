# Command-Line Expense Tracker

A beginner-friendly Python program that records daily expenses in a CSV file and shows monthly summaries in the terminal.

## Features

- Add an expense with date, category, amount and note
- Input validation with clear error messages
- Permanent storage in `expenses.csv`
- Monthly total, category-wise totals and largest expense

## Technologies Used

- Python 3.6 or newer
- Built-in modules: `csv`, `os`, `datetime`

## Project Structure

```
Command-Line-Expense-Tracker/
├── expense_tracker.py
├── expenses.csv
└── README.md
```

## Installation and Running

1. Install Python 3 from https://www.python.org/downloads/ (on Windows, tick "Add Python to PATH").
2. Download this repository (**Code > Download ZIP**) and extract it.
3. Open a terminal in the project folder and run:

```
python expense_tracker.py
```

On macOS or Linux, use `python3 expense_tracker.py`. No extra libraries are needed.

## Sample Terminal Output

```
===== EXPENSE TRACKER =====
1. Add Expense
2. View Monthly Summary
3. Exit
Choose an option (1-3): 1

--- Add Expense ---
Date (YYYY-MM-DD): 2026-12-24
Category: food
Amount: -5
Error: Amount must be greater than zero.
Amount: 100
Note/Description: Tea and snacks
Expense saved successfully!
```

## Example Monthly Summary

This is the result for the included sample data:

```
Month (YYYY-MM): 2026-12

Summary for 2026-12
Total expenses: 3408.50

Spending by category:
  Food: 680.50
  Travel: 430.00
  Shopping: 1499.00
  Education: 799.00

Largest expense:
  Category: Shopping
  Amount: 1499.00
  Note: Winter jacket
```

## How Data Is Stored

Each expense is one row in `expenses.csv`:

```
Date,Category,Amount,Note
2026-12-02,Food,250.00,Lunch with friends
```

New rows are added to the end of the file, so old data is kept after restarting. If the file is missing, the program creates it with the header row. Close the file in Excel before adding expenses.

## Notes

- If two expenses tie for the largest amount, the first one in the file is shown.
- Category names are capitalised automatically, so `food` and `Food` are counted together.
