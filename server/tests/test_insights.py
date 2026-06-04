from app.categorize import rule_category, categorize
from app.insights import spend_by_category, suggestions
from app.parse import Txn, parse_csv

CSV = """date,description,amount
2024-01-03,Whole Foods Market,-54.20
2024-01-05,Payroll Deposit,2500.00
2024-01-09,Uber trip,-18.50
2024-01-14,"AMAZON, INC",-29.99
"""


def test_parse_money_variants():
    txns = parse_csv(CSV)
    assert len(txns) == 4
    assert txns[0].amount == -54.20
    assert txns[1].amount == 2500.0


def test_rule_category():
    assert rule_category("Whole Foods Market") == "groceries"
    assert rule_category("Uber trip") == "transport"
    assert rule_category("mystery vendor xyz") is None


def test_spend_by_category_excludes_income():
    txns = categorize(parse_csv(CSV))
    spend = spend_by_category(txns)
    assert "income" not in spend
    assert spend["groceries"] == 54.20


def test_suggestions_flags_jump():
    txns = [
        Txn("2024-01-10", "cafe", -100, "dining"),
        Txn("2024-02-10", "cafe", -200, "dining"),
    ]
    tips = suggestions(txns)
    assert any("Dining" in t for t in tips)
