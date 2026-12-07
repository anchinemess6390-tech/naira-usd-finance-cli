## Naira-USD Finance CLI (`naira-usd-finance-cli`)

A dual-currency command-line personal finance and budget tracker built with Python. Log income and expenses in **NGN (₦)** or **USD (\$)**, set monthly category spending limits, get automatic **80% / 100% budget alerts**, and export reports to CSV.

### Features
* **Dual-Currency Tracking:** Record transactions in NGN or USD with automatic conversion using a configurable exchange rate.
* **Category Budget Alerts:** Triggers terminal warnings when category spending reaches **80%** (`⚠️ WARNING`) or **100%+** (`🚨 ALERT`).
* **Persistent JSON Storage:** Automatically saves and loads transactions, limits, and exchange rates in `data.json` with built-in error handling for missing or corrupted files.
* **Filtering & CSV Export:** Filter transaction history by category and export converted summaries to `summary.csv`.

## Project Structure
```text
naira-usd-finance-cli/
├── main.py        # Interactive CLI menu and CSV export
├── models.py      # Transaction & BudgetTracker OOP classes with type hints
├── storage.py     # JSON persistence and error handling
├── .gitignore     # Excludes local data.json and *.csv files
└── README.md      # Project documentation
```

## How to Run
1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd naira-usd-finance-cli
   ```
2. **Start the application (Python 3.10+ required, no external libraries needed):**
   ```bash
   python main.py
   ```

## Sample Usage
```text
💰 Welcome to Naira-USD Finance CLI!

Choose an option:
1. Add Income / Expense (NGN or USD)
2. Set Category Budget Limit (NGN)
3. View Summary & Balances
4. Filter Transactions by Category
5. Update USD -> NGN Exchange Rate
6. Export Transactions to CSV
7. Save & Exit
```