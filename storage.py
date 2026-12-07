import json
from models import Transaction, BudgetTracker


def save_data(filepath: str, tracker: BudgetTracker) -> None:
    payload = {
        "usd_to_ngn_rate": tracker.usd_to_ngn_rate,
        "category_limits": tracker.category_limits,
        "transactions": [tx.to_dict() for tx in tracker.transactions],
    }
    try:
        with open(filepath, "w", encoding="utf-8") as file:
            json.dump(payload, file, indent=4)
    except OSError as err:
        print(f"⚠️ Could not save data to {filepath}: {err}")


def load_data(filepath: str) -> BudgetTracker:
    tracker = BudgetTracker()
    try:
        with open(filepath, "r", encoding="utf-8") as file:
            payload = json.load(file)
    except FileNotFoundError:
        # First time running the app—return a fresh tracker
        return tracker
    except (json.JSONDecodeError, OSError) as err:
        print(f"⚠️ Warning: Could not read {filepath} ({err}). Starting fresh.")
        return tracker

    tracker.usd_to_ngn_rate = float(payload.get("usd_to_ngn_rate", 1600.0))
    tracker.category_limits = payload.get("category_limits", {})
    for row in payload.get("transactions", []):
        try:
            tracker.add_transaction(Transaction.from_dict(row))
        except (KeyError, ValueError, TypeError):
            print("⚠️ Skipping a corrupted transaction entry in saved data.")

    return tracker
# make sure u choose the right numbers