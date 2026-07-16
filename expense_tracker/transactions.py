"""Transaction entry and listing."""

from .prompts import prompt_amount, prompt_date, prompt_type
from .storage import append_entry, load_data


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
