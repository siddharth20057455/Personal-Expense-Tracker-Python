"""Summary and reporting features."""

import csv
import os
from collections import defaultdict
from datetime import datetime

from .config import DATA_DIR, FIELDNAMES
from .storage import load_data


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

    export = input("Export this month's report to CSV? (y/n): ").strip().lower()
    if export == "y":
        report_path = os.path.join(DATA_DIR, f"report_{raw}.csv")
        with open(report_path, mode="w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
            writer.writeheader()
            writer.writerows(month_data)
        print(f"  Report saved to {report_path}\n")
