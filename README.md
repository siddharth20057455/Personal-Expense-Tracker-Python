# Personal Expense Tracker

A simple command-line Python app to track daily income and expenses. Data is saved locally in CSV, with summaries, monthly reports, and spending charts.

## Features

- Add income and expense entries
- View all transactions
- Category-wise summary with totals and percentages
- Monthly expense report with optional CSV export
- Spending visualizations (bar and pie charts)

## Quick Start

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python main.py
```

## Requirements

- Python 3.8+
- matplotlib

## Setup

From the project root:

```bash
python3 -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Run

**With venv activated:**

```bash
python main.py
```

**Without activating venv (macOS/Linux):**

```bash
python3 main.py
# or
python3 -m expense_tracker
```

> **macOS note:** `python` is not available globally on most Macs. Use `python3` above, or activate `venv` first — then `python` works inside the virtual environment.

## Usage

| Option | Action |
|--------|--------|
| 1 | Add income/expense entry |
| 2 | View all transactions |
| 3 | Category-wise summary |
| 4 | Monthly report |
| 5 | Generate spending charts |
| 6 | Exit |

On first run, the app creates:

- `data/expenses.csv` — transaction storage
- `charts/` — generated chart images

## Project Structure

```
.
├── expense_tracker/       # Application package
│   ├── config.py          # Constants and paths
│   ├── storage.py         # CSV read/write
│   ├── prompts.py         # User input helpers
│   ├── transactions.py    # Add and list entries
│   ├── summaries.py       # Category and monthly reports
│   ├── charts.py          # Spending visualizations
│   └── cli.py             # Menu and main loop
├── main.py                # Entry point
├── requirements.txt       # Python dependencies
├── data/                  # Local CSV data (gitignored)
└── charts/                # Generated charts (gitignored)
```

## License

MIT — see [LICENSE](LICENSE).
