"""Spending visualization."""

import os
from collections import defaultdict

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from .config import CHART_DIR
from .storage import load_data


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

    plt.figure(figsize=(8, 5))
    bars = plt.bar(categories, amounts, color="#4C72B0")
    plt.title("Expenses by Category")
    plt.xlabel("Category")
    plt.ylabel("Amount Spent")
    plt.xticks(rotation=30, ha="right")
    for bar, amt in zip(bars, amounts):
        plt.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height(),
            f"{amt:.0f}",
            ha="center",
            va="bottom",
            fontsize=8,
        )
    plt.tight_layout()
    bar_path = os.path.join(CHART_DIR, "expenses_bar_chart.png")
    plt.savefig(bar_path)
    plt.close()

    plt.figure(figsize=(7, 7))
    plt.pie(amounts, labels=categories, autopct="%1.1f%%", startangle=140)
    plt.title("Spending Distribution by Category")
    plt.tight_layout()
    pie_path = os.path.join(CHART_DIR, "expenses_pie_chart.png")
    plt.savefig(pie_path)
    plt.close()

    print(f"  Bar chart saved to:  {bar_path}")
    print(f"  Pie chart saved to:  {pie_path}\n")
