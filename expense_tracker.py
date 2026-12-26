"""Command-Line Expense Tracker: add expenses and view monthly summaries."""

import csv
import os
from datetime import datetime

# Keep expenses.csv in the same folder as this program
FILE_NAME = os.path.join(os.path.dirname(os.path.abspath(__file__)), "expenses.csv")
HEADERS = ["Date", "Category", "Amount", "Note"]


def create_file_if_missing():
    """Create the CSV file with a header row if it is missing or empty."""
    if not os.path.exists(FILE_NAME) or os.path.getsize(FILE_NAME) == 0:
        with open(FILE_NAME, "w", newline="", encoding="utf-8") as file:
            csv.writer(file).writerow(HEADERS)


def is_valid_format(text, date_format, length):
    """Return True if text is a real date written in the exact format."""
    try:
        datetime.strptime(text, date_format)
    except ValueError:
        return False
    return len(text) == length  # rejects short forms such as 2026-1-5


def parse_amount(text):
    """Return the amount as a number, or None if it is not acceptable."""
    try:
        amount = round(float(text), 2)
    except ValueError:
        print("Error: Amount must be a number, for example 150 or 99.50.")
        return None
    if amount <= 0:
        print("Error: Amount must be greater than zero.")
        return None
    # float() also accepts words like "nan" and "inf", so check the upper limit
    if not amount < 1000000000:
        print("Error: Please enter a realistic amount.")
        return None
    return amount


def ask_date():
    """Keep asking until the user types a valid date."""
    while True:
        date = input("Date (YYYY-MM-DD): ").strip()
        if is_valid_format(date, "%Y-%m-%d", 10):
            return date
        print("Error: Invalid date. Use YYYY-MM-DD, for example 2026-12-25.")


def ask_category():
    """Keep asking until the category is not empty."""
    while True:
        category = input("Category: ").strip()
        if category:
            return category.title()  # "food" and "FOOD" both become "Food"
        print("Error: Category cannot be empty.")


def ask_amount():
    """Keep asking until the user types a valid amount."""
    while True:
        text = input("Amount: ").strip()
        if not text:
            print("Error: Amount cannot be empty.")
            continue
        amount = parse_amount(text)
        if amount is not None:
            return amount


def add_expense():
    """Ask for one expense and add it to the end of the CSV file."""
    print("\n--- Add Expense ---")
    date = ask_date()
    category = ask_category()
    amount = ask_amount()
    note = input("Note/Description: ").strip()

    try:
        create_file_if_missing()

        # If the last line has no line break, add one so rows do not join
        with open(FILE_NAME, "rb") as file:
            file.seek(-1, os.SEEK_END)
            needs_newline = file.read(1) != b"\n"

        # "a" means append: old expenses are never overwritten
        with open(FILE_NAME, "a", newline="", encoding="utf-8") as file:
            if needs_newline:
                file.write("\n")
            csv.writer(file).writerow([date, category, f"{amount:.2f}", note])
        print("Expense saved successfully!")
    except OSError:
        print("Error: Could not save. Close expenses.csv if it is open and try again.")


def load_expenses():
    """Read the CSV file and return a list of expense dictionaries."""
    expenses = []
    create_file_if_missing()
    # utf-8-sig also handles files that were re-saved by Excel
    with open(FILE_NAME, "r", newline="", encoding="utf-8-sig") as file:
        for row in csv.DictReader(file):
            try:
                date = row["Date"].strip()
                category = row["Category"].strip().title()
                amount = float(row["Amount"])
                note = (row["Note"] or "").strip()
            except (KeyError, ValueError, TypeError, AttributeError):
                print("Warning: Skipped a damaged row in expenses.csv.")
                continue
            if (is_valid_format(date, "%Y-%m-%d", 10) and category
                    and 0 < amount < 1000000000):
                expenses.append({"date": date, "category": category,
                                 "amount": amount, "note": note})
            else:
                print("Warning: Skipped an invalid row in expenses.csv.")
    return expenses


def view_monthly_summary():
    """Show total, category totals and the largest expense for one month."""
    print("\n--- Monthly Summary ---")
    while True:
        month = input("Month (YYYY-MM): ").strip()
        if is_valid_format(month, "%Y-%m", 7):
            break
        print("Error: Invalid month. Use YYYY-MM, for example 2026-12.")

    try:
        expenses = load_expenses()
    except (OSError, UnicodeDecodeError, csv.Error):
        print("Error: Could not read expenses.csv.")
        return

    total = 0
    category_totals = {}
    largest = None

    for expense in expenses:
        if expense["date"].startswith(month):
            total += expense["amount"]
            category = expense["category"]
            category_totals[category] = category_totals.get(category, 0) + expense["amount"]
            if largest is None or expense["amount"] > largest["amount"]:
                largest = expense

    if largest is None:
        print(f"No expenses found for {month}.")
        return

    print(f"\nSummary for {month}")
    print(f"Total expenses: {total:.2f}")
    print("\nSpending by category:")
    for category, amount in category_totals.items():
        print(f"  {category}: {amount:.2f}")
    print("\nLargest expense:")
    print(f"  Category: {largest['category']}")
    print(f"  Amount: {largest['amount']:.2f}")
    print(f"  Note: {largest['note'] or '(no note)'}")


def main():
    """Show the menu until the user chooses Exit."""
    try:
        create_file_if_missing()
        while True:
            print("\n===== EXPENSE TRACKER =====")
            print("1. Add Expense")
            print("2. View Monthly Summary")
            print("3. Exit")
            choice = input("Choose an option (1-3): ").strip()

            if choice == "1":
                add_expense()
            elif choice == "2":
                view_monthly_summary()
            elif choice == "3":
                print("Goodbye!")
                break
            else:
                print("Error: Please enter 1, 2 or 3.")
    except (KeyboardInterrupt, EOFError):
        print("\nGoodbye!")
    except OSError:
        print("Error: Could not create expenses.csv in this folder.")


if __name__ == "__main__":
    main()
