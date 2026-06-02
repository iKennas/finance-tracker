import csv
import io
from dataclasses import dataclass


@dataclass
class Txn:
    date: str
    description: str
    amount: float
    category: str = "uncategorized"


def parse_csv(text):
    """Parse a date,description,amount CSV. Tolerates currency symbols, commas,
    and parenthesised negatives."""
    reader = csv.DictReader(io.StringIO(text))
    txns = []
    for row in reader:
        row = {k.strip().lower(): (v or "").strip() for k, v in row.items()}
        amount = _money(row.get("amount", "0"))
        txns.append(
            Txn(
                date=row.get("date", ""),
                description=row.get("description", ""),
                amount=amount,
            )
        )
    return txns


def _money(s):
    s = s.replace("$", "").replace(",", "").strip()
    neg = s.startswith("(") and s.endswith(")")
    s = s.strip("()")
    try:
        val = float(s)
    except ValueError:
        return 0.0
    return -val if neg else val
