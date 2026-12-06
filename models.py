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

    def set_buget(self, category: str, limit:float) -> None:
        self.category_limits[category.strip().title()] = limit

    def get_transaction_by_cactegory(self, category: str) -> list[Transaction]:
        target = category.strip().lower()
        return [tx for tx in self.transaction if tx.category.strip().lower() == target]

