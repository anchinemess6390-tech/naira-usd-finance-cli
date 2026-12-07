import csv
from models import Transaction, BudgetTracker
from storage import save_data, load_data

DATA_FILE = "PROJ_001.json"
CSV_FILE = "summary.csv"


def get_positive_float(prompt: str) -> float:
    while True:
        try:
            value = float(input(prompt).strip())
            if value <= 0:
                print("⚠️ Please enter a number greater than 0.")
                continue
            return value
        except ValueError:
            print("⚠️ Invalid number. Please enter digits only.")


def get_choice(prompt: str, valid_options: list[str]) -> str:
    while True:
        choice = input(prompt).strip().upper()
        if choice in valid_options:
            return choice
        print(f"⚠️ Please choose one of: {', '.join(valid_options)}")


def add_transaction_flow(tracker: BudgetTracker) -> None:
    tx_type = get_choice("Type (INCOME / EXPENSE): ", ["INCOME", "EXPENSE"]).lower()
    currency = get_choice("Currency (NGN / USD): ", ["NGN", "USD"])
    amount = get_positive_float(f"Amount ({currency}): ")
    category = input("Category (e.g., Food, Transport, Salary): ").strip().title() or "General"
    description = input("Description (optional): ").strip()

    tx = Transaction(
        amount=amount,
        currency=currency,
        category=category,
        tx_type=tx_type,
        description=description,
    )
    alert = tracker.add_transaction(tx)
    save_data(DATA_FILE, tracker)
    print(f"✅ Saved {tx_type}: {currency} {amount:,.2f} under '{category}'.")

    if alert:
        print(alert)


def set_budget_flow(tracker: BudgetTracker) -> None:
    category = input("Category name to limit: ").strip().title()
    if not category:
        print("⚠️ Category cannot be empty.")
        return
    limit = get_positive_float(f"Monthly budget limit for {category} (in NGN): ")
    tracker.set_budget(category, limit)
    save_data(DATA_FILE, tracker)
    print(f"✅ Budget for '{category}' set to ₦{limit:,.2f}.")


def view_summary_flow(tracker: BudgetTracker) -> None:
    balance_ngn = tracker.get_balance_ngn()
    balance_usd = tracker.to_usd(balance_ngn)

    print("\n--- ACCOUNT SUMMARY ---")
    print(f"Exchange Rate : $1 = ₦{tracker.usd_to_ngn_rate:,.2f}")
    print(f"Net Balance   : ₦{balance_ngn:,.2f}  (${balance_usd:,.2f})")

    if tracker.category_limits:
        print("\n--- CATEGORY BUDGETS ---")
        for cat, limit in tracker.category_limits.items():
            spent = tracker.get_category_spent_ngn(cat)
            pct = (spent / limit) * 100 if limit > 0 else 0
            print(f"• {cat}: ₦{spent:,.2f} / ₦{limit:,.2f} ({pct:.1f}%)")
    print("-----------------------\n")


def filter_category_flow(tracker: BudgetTracker) -> None:
    category = input("Enter category to filter: ").strip()
    matches = tracker.get_transactions_by_category(category)
    if not matches:
        print(f"No transactions found for '{category}'.")
        return

    print(f"\n--- TRANSACTIONS IN '{category.title()}' ---")
    for tx in matches:
        print(f"[{tx.date}] {tx.tx_type.upper()} | {tx.currency} {tx.amount:,.2f} | {tx.description}")
    print("------------------------------------------\n")


def update_rate_flow(tracker: BudgetTracker) -> None:
    new_rate = get_positive_float("Enter new exchange rate (1 USD in NGN): ")
    tracker.usd_to_ngn_rate = new_rate
    save_data(DATA_FILE, tracker)
    print(f"✅ Exchange rate updated to $1 = ₦{new_rate:,.2f}.")


def export_csv_flow(tracker: BudgetTracker) -> None:
    if not tracker.transactions:
        print("⚠️ No transactions available to export.")
        return

    try:
        with open(CSV_FILE, "w", newline="", encoding="utf-8") as file:
            fieldnames = ["date", "tx_type", "category", "currency", "amount", "amount_ngn", "description"]
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            for tx in tracker.transactions:
                row = tx.to_dict()
                row["amount_ngn"] = round(tracker.to_ngn(tx.amount, tx.currency), 2)
                writer.writerow(row)
        print(f"✅ Exported {len(tracker.transactions)} transactions to {CSV_FILE}.")
    except OSError as err:
        print(f"⚠️ Failed to export CSV: {err}")


def main() -> None:
    tracker = load_data(DATA_FILE)
    print("💰 Welcome to Naira-USD Finance CLI!")

    while True:
        print("\nChoose an option:")
        print("1. Add Income / Expense (NGN or USD)")
        print("2. Set Category Budget Limit (NGN)")
        print("3. View Summary & Balances")
        print("4. Filter Transactions by Category")
        print("5. Update USD -> NGN Exchange Rate")
        print("6. Export Transactions to CSV")
        print("7. Save & Exit")

        choice = input("Enter choice (1-7): ").strip()

        if choice == "1":
            add_transaction_flow(tracker)
        elif choice == "2":
            set_budget_flow(tracker)
        elif choice == "3":
            view_summary_flow(tracker)
        elif choice == "4":
            filter_category_flow(tracker)
        elif choice == "5":
            update_rate_flow(tracker)
        elif choice == "6":
            export_csv_flow(tracker)
        elif choice == "7":
            save_data(DATA_FILE, tracker)
            print("👋 Data saved. Goodbye!")
            break
        else:
            print("⚠️ Invalid choice. Please enter a number from 1 to 7.")


if __name__ == "__main__":
    main()
## Make sure one is chosen from the above 