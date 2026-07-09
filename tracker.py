import csv
import datetime
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILE = os.path.join(BASE_DIR, "expenses.csv")


def initialize_file():
    """Create the CSV file with header if it does not exist."""
    if not os.path.exists(FILE):
        with open(FILE, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["Date", "Item", "Amount", "Category"])


def add_expense(item, amount, category):
    """Add a new expense record to the CSV file."""
    initialize_file()

    with open(FILE, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([datetime.date.today(), item, amount, category])

    print("Expense added successfully!")


def view_expenses():
    """Display all expense records."""
    if not os.path.exists(FILE):
        print("No expenses found.")
        return

    with open(FILE, "r", newline="") as f:
        reader = csv.reader(f)
        rows = list(reader)

        if len(rows) <= 1:
            print("No expenses found.")
            return

        print("\n--- Expense Records ---")

        # Skip header row
        for row in rows[1:]:
            print(
                f"Date: {row[0]} | "
                f"Item: {row[1]} | "
                f"Amount: Rs.{row[2]} | "
                f"Category: {row[3]}"
            )


def total_expenses():
    """Calculate and display total amount spent."""
    if not os.path.exists(FILE):
        print("No expenses found.")
        return

    total = 0

    with open(FILE, "r", newline="") as f:
        reader = csv.reader(f)

        next(reader, None)  # Skip header

        for row in reader:
            try:
                total += float(row[2])

            except (ValueError, IndexError):
                continue

    print(f"\nTotal Spent: Rs. {total:.2f}")