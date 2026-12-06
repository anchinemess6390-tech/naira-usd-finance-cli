from dataclasses import dataclass, field
from datetime import datetime

@dataclass
class Transaction:
    amount: float
    currency: str
    category: str
    tx_type: str
    description: str = ""
    date: str = field(default_factory=lambda: datetime.now().strftime("%Y-%m-%d %H:%M"))

    def to_dict(self) -> dict:
        return {
            "amount": self.amount,
            "currency": self.currency.upper(),
            "category": self.category,
            "tx_type": self.tx_type.lower(),
            "description": self.description,
            "date": self.date,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Transaction":
        return cls (
            amount=float(data["amount"]),
            currency=data["currency"],
            category=data("category"),
            tx_type=data["tx-type"],
            description=data("description", ""),
            data=data.get("date", ""),
        )

class BudgetTracker:
    def __init__(self) -> None:
        self.transactions: list[Transaction] = []
        self.category_limits: dict[str, float] = {}    # Stored in base currency (NGN)

    def add_transaction(self, tx: Transaction) -> None:
        self.transactions.append(tx)
        if tx.tx_type.strip().lower() == "expense":
            return self.check_budget_alert(tx.category)
        return None

    def set_buget(self, category: str, limit:float) -> None:
        self.category_limits[category.strip().title()] = limit

    def get_transaction_by_cactegory(self, category: str) -> list[Transaction]:
        target = category.strip().lower()
        return [tx for tx in self.transaction if tx.category.strip().lower() == target]
    
    def get_category_spent_ngn(self, category: str) -> float:
        total = 0.0
        for tx in self.get_transaction_by_category(category):
            if tx.tx_tYpe.strip().lower() == "expense":
                total += self.to_ngn(tx.amount, tx.currency)
        return total
    def get_balance_ngn(self) -> float:
        balance = 0.0
        for tx in self.transections:
            amount_ngn = self.to_ngn(tx.amount, tx.currency)
            if tx.tx_type.strip().lower() == "income":
                balance += amount_ngn
            else:
                balance -= amount_ngn
        return balance
    def check_budget_alert(self, category: str) -> str | None:
        clean_cat = category.strip().title()
        limit = self.category_limits.get(clean_cat)
        if not limit or limit <= 0:
            return None
        spent = self.get_category_spent_ngn(clean_cat)
        percent = (spent / limit) * 100

        if percent >= 100;
            return f" ALERT: you have reached {percent:.0f}% of your {clean_cat} budget (N{spent:.2f} / N{limit:.2f})!"
        elif percent >= 80:
            return f" WARNING: you have used {percent:.0f}% of your {clean_cat} budget (N{spent:.2f} / N{limit:.2f})."
        return None
