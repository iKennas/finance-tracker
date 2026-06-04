from collections import defaultdict


def spend_by_category(txns):
    """Total spend (absolute value of negative amounts) per category."""
    totals = defaultdict(float)
    for t in txns:
        if t.amount < 0:
            totals[t.category] += -t.amount
    return dict(sorted(totals.items(), key=lambda kv: kv[1], reverse=True))


def month_of(date):
    # expects ISO-ish YYYY-MM-DD
    return date[:7]


def monthly_totals(txns):
    totals = defaultdict(float)
    for t in txns:
        if t.amount < 0:
            totals[month_of(t.date)] += -t.amount
    return dict(sorted(totals.items()))


def suggestions(txns):
    """Compare the two most recent months and flag categories that jumped."""
    months = sorted({month_of(t.date) for t in txns if t.amount < 0})
    if len(months) < 2:
        return ["Not enough history yet — import another month to see trends."]

    prev, cur = months[-2], months[-1]
    by_cat = defaultdict(lambda: defaultdict(float))
    for t in txns:
        if t.amount < 0:
            by_cat[t.category][month_of(t.date)] += -t.amount

    tips = []
    for cat, m in by_cat.items():
        p, c = m.get(prev, 0.0), m.get(cur, 0.0)
        if p > 0 and c > p * 1.25:
            jump = round((c / p - 1) * 100)
            tips.append(f"{cat.title()} spend is up {jump}% vs last month (${c:.0f}).")
    if not tips:
        tips.append("Spending looks steady across categories. Nice.")
    return tips
