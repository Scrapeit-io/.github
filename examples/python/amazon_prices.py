from decimal import Decimal


def price_changes(samples, domain, asin, currency):
    """Read (marketplace, product) pairs in time order."""
    previous = None
    for market, product in samples:
        if (market != domain or product.get("domain", market) != domain
                or product.get("asin") != asin):
            yield "different product", None
            continue
        raw = product.get("price")
        if raw is None:
            yield "missing price", None
            continue
        if product.get("currency") != currency:
            yield "check currency", None
            continue
        if type(raw) not in (int, float, Decimal):
            yield "invalid price", None
            continue
        price = Decimal(str(raw))
        if not price.is_finite() or price <= 0:
            yield "invalid price", None
            continue
        delta = None if previous is None else price - previous
        previous = price
        yield "observed", delta


if __name__ == "__main__":
    # Illustrative input. No network calls.
    asin = "B004YAVF8I"
    samples = [
        ("amazon.com", {"asin": asin, "price": n, "currency": c})
        for n, c in [(19.99, "USD"), (None, "USD"), (16, "EUR"), (17.49, "USD")]
    ]
    for status, change in price_changes(samples, "amazon.com", asin, "USD"):
        print(status, change)
