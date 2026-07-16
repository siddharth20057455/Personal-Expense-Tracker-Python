"""User input helpers."""

from datetime import datetime

from .config import VALID_TYPES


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
