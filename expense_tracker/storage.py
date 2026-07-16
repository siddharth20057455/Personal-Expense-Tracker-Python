"""CSV persistence helpers."""

import csv
import os

from .config import CHART_DIR, CSV_FILE, DATA_DIR, FIELDNAMES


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
