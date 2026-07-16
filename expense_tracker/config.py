"""Application configuration."""

import os

DATA_DIR = "data"
CHART_DIR = "charts"
CSV_FILE = os.path.join(DATA_DIR, "expenses.csv")
FIELDNAMES = ["Date", "Type", "Category", "Description", "Amount"]

VALID_TYPES = {"income", "expense"}
