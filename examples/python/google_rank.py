from urllib.parse import urldefrag, urlsplit


def rank_pair(data, target):
    """Return best positions on one page for the target and its exact host."""
    target = urldefrag(target).url
    host = urlsplit(target).hostname
    if not host:
        raise ValueError("Use an absolute target URL")
    matches = []
    for row in data["organic_results"]:
        link = row.get("link")
        rank = row.get("position")
        if not link or type(rank) is not int or rank < 1:
            continue
        url = urldefrag(link).url
        if urlsplit(url).hostname == host:
            matches.append((rank, url))
    best = min(matches, default=(None, None))
    exact = min((n for n, u in matches if u == target), default=None)
    return {"target": exact, "host": best[0], "winning_url": best[1]}


if __name__ == "__main__":
    # Illustrative input. No network calls.
    target = "https://example.com/grinders"
    for market, rows in [
        ("us", [(3, target + "#reviews")]),
        ("gb", [(2, target + "/uk"), (8, target)]),
    ]:
        data = {"organic_results": [{"position": p, "link": u} for p, u in rows]}
        print(market, rank_pair(data, target))
