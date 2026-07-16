"""
Personal Expense Tracker
------------------------
A command-line Python application to track daily income and expenses,
with category-wise summaries, monthly reports, and visualizations.

Features:
    1. Add income / expense entries
    2. View all transactions
    3. Category-wise summary (with totals & percentages)
    4. Monthly expense report
    5. Visualize spending trends (bar chart & pie chart) using matplotlib
    6. Data persisted locally in a CSV file

Author: Generated with Claude
"""

import csv
import os
from datetime import datetime
from collections import defaultdict

import matplotlib
# Use a non-interactive backend so charts save to file reliably in any
# environment (headless servers, CI, etc.). Comment out the next two lines
# if you want plt.show() to pop up an interactive window on your machine.
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# --------------------------------------------------------------------------- #
# Configuration
# --------------------------------------------------------------------------- #
DATA_DIR = "data"
CHART_DIR = "charts"
CSV_FILE = os.path.join(DATA_DIR, "expenses.csv")
FIELDNAMES = ["Date", "Type", "Category", "Description", "Amount"]

VALID_TYPES = {"income", "expense"}


# --------------------------------------------------------------------------- #
# Setup / persistence helpers
# --------------------------------------------------------------------------- #
def ensure_storage():
    """Create the data/chart directories and CSV file (with header) if missing."""
    os.makedirs(DATA_DIR, exist_ok=True)
    os.makedirs(CHART_DIR, exist_ok=True)
    if not os.path.exists(CSV_FILE):
        with open(CSV_FILE, mode="w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
            writer.writeheader()


def load_data():
    """Load all transactions from the CSV file into a list of dicts."""
    ensure_storage()
    with open(CSV_FILE, mode="r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        return list(reader)


def append_entry(entry):
    """Append a single transaction dict to the CSV file."""
    ensure_storage()
    with open(CSV_FILE, mode="a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        writer.writerow(entry)


# --------------------------------------------------------------------------- #
# Input helpers
# --------------------------------------------------------------------------- #
def prompt_date():
    raw = input("Date (YYYY-MM-DD) [Enter for today]: ").strip()
    if not raw:
        return datetime.now().strftime("%Y-%m-%d")
    try:
        return datetime.strptime(raw, "%Y-%m-%d").strftime("%Y-%m-%d")
    except ValueError:
        print("  Invalid date format, using today's date instead.")
        return datetime.now().strftime("%Y-%m-%d")


def prompt_type():
    while True:
        raw = input("Type (income/expense): ").strip().lower()
        if raw in VALID_TYPES:
            return raw.capitalize()
        print("  Please enter 'income' or 'expense'.")


def prompt_amount():
    while True:
        raw = input("Amount: ").strip()
        try:
            amount = float(raw)
            if amount <= 0:
                print("  Amount must be greater than 0.")
                continue
            return round(amount, 2)
        except ValueError:
            print("  Please enter a valid number.")


# --------------------------------------------------------------------------- #
# Core features
# --------------------------------------------------------------------------- #
def add_entry():
    print("\n--- Add New Entry ---")
    date = prompt_date()
    entry_type = prompt_type()
    category = input("Category (e.g. Food, Rent, Salary, Travel): ").strip() or "Uncategorized"
    description = input("Description (optional): ").strip()
    amount = prompt_amount()

    entry = {
        "Date": date,
        "Type": entry_type,
        "Category": category,
        "Description": description,
        "Amount": amount,
    }
    append_entry(entry)
    print(f"  Added: {entry_type} of {amount} in '{category}' on {date}.\n")


def view_transactions():
    data = load_data()
    print("\n--- All Transactions ---")
    if not data:
        print("  No transactions recorded yet.\n")
        return

    print(f"{'Date':<12}{'Type':<10}{'Category':<15}{'Description':<25}{'Amount':>10}")
    print("-" * 72)
    for row in data:
        print(
            f"{row['Date']:<12}{row['Type']:<10}{row['Category']:<15}"
            f"{row['Description'][:24]:<25}{float(row['Amount']):>10.2f}"
        )
    print()


def category_summary():
    data = load_data()
    print("\n--- Category-wise Summary ---")
    if not data:
        print("  No transactions recorded yet.\n")
        return

    totals = defaultdict(float)
    total_income = 0.0
    total_expense = 0.0

    for row in data:
        amount = float(row["Amount"])
        if row["Type"] == "Expense":
            totals[row["Category"]] += amount
            total_expense += amount
        else:
            total_income += amount

    if not totals:
        print("  No expenses recorded yet.\n")
    else:
        print(f"{'Category':<20}{'Total Spent':>15}{'% of Expenses':>18}")
        print("-" * 53)
        for category, amt in sorted(totals.items(), key=lambda x: -x[1]):
            pct = (amt / total_expense * 100) if total_expense else 0
            print(f"{category:<20}{amt:>15.2f}{pct:>17.1f}%")

    print("-" * 53)
    print(f"{'Total Income:':<20}{total_income:>15.2f}")
    print(f"{'Total Expense:':<20}{total_expense:>15.2f}")
    print(f"{'Net Balance:':<20}{(total_income - total_expense):>15.2f}\n")


def monthly_report():
    data = load_data()
    print("\n--- Monthly Report ---")
    raw = input("Enter month to report on (YYYY-MM) [Enter for current month]: ").strip()
    if not raw:
        raw = datetime.now().strftime("%Y-%m")

    try:
        datetime.strptime(raw, "%Y-%m")
    except ValueError:
        print("  Invalid month format. Please use YYYY-MM.\n")
        return

    month_data = [row for row in data if row["Date"].startswith(raw)]
    if not month_data:
        print(f"  No transactions found for {raw}.\n")
        return

    totals = defaultdict(float)
    total_income = 0.0
    total_expense = 0.0

    for row in month_data:
        amount = float(row["Amount"])
        if row["Type"] == "Expense":
            totals[row["Category"]] += amount
            total_expense += amount
        else:
            total_income += amount

    print(f"\n  Report for {raw}")
    print(f"  Transactions: {len(month_data)}")
    print(f"  Total Income:  {total_income:.2f}")
    print(f"  Total Expense: {total_expense:.2f}")
    print(f"  Net Savings:   {(total_income - total_expense):.2f}\n")

    if totals:
        print(f"  {'Category':<18}{'Amount':>12}")
        print("  " + "-" * 30)
        for category, amt in sorted(totals.items(), key=lambda x: -x[1]):
            print(f"  {category:<18}{amt:>12.2f}")
    print()

    # Optionally export this filtered month to its own CSV report file
    export = input("Export this month's report to CSV? (y/n): ").strip().lower()
    if export == "y":
        report_path = os.path.join(DATA_DIR, f"report_{raw}.csv")
        with open(report_path, mode="w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
            writer.writeheader()
            writer.writerows(month_data)
        print(f"  Report saved to {report_path}\n")


def visualize_spending():
    data = load_data()
    print("\n--- Visualize Spending Trends ---")
    expenses = [row for row in data if row["Type"] == "Expense"]
    if not expenses:
        print("  No expense data available to visualize.\n")
        return

    totals = defaultdict(float)
    for row in expenses:
        totals[row["Category"]] += float(row["Amount"])

    categories = list(totals.keys())
    amounts = list(totals.values())

    # --- Bar chart: spending by category ---
    plt.figure(figsize=(8, 5))
    bars = plt.bar(categories, amounts, color="#4C72B0")
    plt.title("Expenses by Category")
    plt.xlabel("Category")
    plt.ylabel("Amount Spent")
    plt.xticks(rotation=30, ha="right")
    for bar, amt in zip(bars, amounts):
        plt.text(bar.get_x() + bar.get_width() / 2, bar.get_height(),
                  f"{amt:.0f}", ha="center", va="bottom", fontsize=8)
    plt.tight_layout()
    bar_path = os.path.join(CHART_DIR, "expenses_bar_chart.png")
    plt.savefig(bar_path)
    plt.close()

    # --- Pie chart: proportion of spending by category ---
    plt.figure(figsize=(7, 7))
    plt.pie(amounts, labels=categories, autopct="%1.1f%%", startangle=140)
    plt.title("Spending Distribution by Category")
    plt.tight_layout()
    pie_path = os.path.join(CHART_DIR, "expenses_pie_chart.png")
    plt.savefig(pie_path)
    plt.close()

    print(f"  Bar chart saved to:  {bar_path}")
    print(f"  Pie chart saved to:  {pie_path}\n")


# --------------------------------------------------------------------------- #
# Main menu
# --------------------------------------------------------------------------- #
def print_menu():
    print("=" * 40)
    print("        PERSONAL EXPENSE TRACKER")
    print("=" * 40)
    print("1. Add income/expense entry")
    print("2. View all transactions")
    print("3. Category-wise summary")
    print("4. Monthly report")
    print("5. Visualize spending trends (charts)")
    print("6. Exit")
    print("=" * 40)


def main():
    ensure_storage()
    while True:
        print_menu()
        choice = input("Choose an option (1-6): ").strip()

        if choice == "1":
            add_entry()
        elif choice == "2":
            view_transactions()
        elif choice == "3":
            category_summary()
        elif choice == "4":
            monthly_report()
        elif choice == "5":
            visualize_spending()
        elif choice == "6":
            print("Goodbye! Your data is saved in data/expenses.csv")
            break
        else:
            print("  Invalid choice, please select 1-6.\n")


if __name__ == "__main__":
    main()
