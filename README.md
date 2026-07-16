# Personal Expense Tracker

A simple command-line Python app to track daily income and expenses. Data is saved locally in CSV, with summaries, monthly reports, and spending charts.

## Features

- Add income and expense entries
- View all transactions
- Category-wise summary with totals and percentages
- Monthly expense report with optional CSV export
- Spending visualizations (bar and pie charts)

## Requirements

- Python 3.8+
- matplotlib

## Setup

```bash
python3 -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Run

```bash
python expense_tracker.py
```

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
├── expense_tracker.py   # Main application
├── requirements.txt     # Python dependencies
├── data/                # Local CSV data (gitignored)
└── charts/              # Generated charts (gitignored)
```

## License

MIT — see [LICENSE](LICENSE).
