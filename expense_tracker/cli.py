"""CLI menu and main loop."""

from .charts import visualize_spending
from .config import CSV_FILE
from .storage import ensure_storage
from .summaries import category_summary, monthly_report
from .transactions import add_entry, view_transactions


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
            print(f"Goodbye! Your data is saved in {CSV_FILE}")
            break
        else:
            print("  Invalid choice, please select 1-6.\n")
