from decimal import Decimal


def shortlist(items, approved):
    """Rank reviewed offer IDs from one snapshot. Flag conflicting totals."""
    prices = {}
    conflicts = set()
    for item in items:
        offer = str(item.get("offer_id") or "").strip()
        pricing = item.get("pricing") or {}
        total = pricing.get("price_with_delivery_amount")
        if not offer or offer not in approved:
            continue
        if (pricing.get("price") or {}).get("currency") != "PLN":
            continue
        if type(total) not in (int, float, Decimal):
            continue
        amount = Decimal(str(total))
        if not amount.is_finite() or amount < 0:
            continue
        if prices.setdefault(offer, amount) != amount:
            conflicts.add(offer)
    ranked = sorted((v, k) for k, v in prices.items() if k not in conflicts)
    return ranked[:5], sorted(conflicts)


if __name__ == "__main__":
    # Illustrative input. No network calls.
    rows = [
        {"offer_id": key, "pricing": {
            "price": {"currency": "PLN"}, "price_with_delivery_amount": total
        }}
        for key, total in [("A", 112), ("B", 108), ("C", 85),
                           ("D", None), ("E", 101), ("E", 103)]
    ]
    print(shortlist(rows, {"A", "B", "D", "E"}))
