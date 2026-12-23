# Check search and price data before you compare it

These examples use Python 3.10+ and the standard library. Run them in this directory. The sample values are illustrative. No API key or network access is needed.

| Command | Input for your own data |
| --- | --- |
| `python google_rank.py` | [Google Search](https://docs.scrapeit.io/products/google-serp-api) response body under `data` and the target URL |
| `python amazon_prices.py` | [Amazon Product](https://docs.scrapeit.io/products/amazon-scraper) snapshots in chronological order, each paired with the marketplace you requested |
| `python allegro_totals.py` | [Allegro Listing](https://docs.scrapeit.io/products/allegro-scraper) items from one snapshot and a set of approved offer IDs as strings |

Run `python -m unittest -v` to check the examples. Validate API success before passing data to a function. For JSON prices, `json.loads(text, parse_float=Decimal)` preserves decimal values when you import `Decimal` from `decimal`.
