import os

import requests

RULES = {
    "groceries": ["whole foods", "trader joe", "safeway", "aldi", "grocery", "market"],
    "dining": ["restaurant", "cafe", "coffee", "starbucks", "mcdonald", "pizza", "bar"],
    "transport": ["uber", "lyft", "shell", "chevron", "metro", "transit", "gas"],
    "subscriptions": ["netflix", "spotify", "youtube", "icloud", "patreon", "prime"],
    "utilities": ["electric", "water", "comcast", "at&t", "verizon", "internet"],
    "income": ["payroll", "deposit", "salary", "refund"],
    "shopping": ["amazon", "target", "walmart", "ebay", "etsy"],
}


def rule_category(description):
    desc = description.lower()
    for cat, keywords in RULES.items():
        if any(k in desc for k in keywords):
            return cat
    return None


def categorize(txns):
    unknown = []
    for t in txns:
        cat = rule_category(t.description)
        if cat:
            t.category = cat
        else:
            unknown.append(t)
    if unknown:
        _llm_categorize(unknown)
    return txns


def _llm_categorize(txns):
    key = os.environ.get("OPENAI_API_KEY")
    if not key:
        return  # leave as uncategorized in offline mode
    base = os.environ.get("OPENAI_BASE_URL", "https://api.openai.com/v1")
    cats = ", ".join(RULES.keys())
    for t in txns:
        try:
            resp = requests.post(
                f"{base}/chat/completions",
                headers={"Authorization": f"Bearer {key}"},
                json={
                    "model": "gpt-4o-mini",
                    "messages": [
                        {
                            "role": "user",
                            "content": f"Categorize '{t.description}' as one of: {cats}, other. One word.",
                        }
                    ],
                },
                timeout=20,
            )
            resp.raise_for_status()
            t.category = resp.json()["choices"][0]["message"]["content"].strip().lower()
        except Exception:
            pass
