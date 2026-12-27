# Check a web page or compare a CSV sample

Use the first example when your input is a URL. Use the second when you need to agree on the columns and filters for a data feed. Both examples run offline with Python 3.10+ and the standard library. Run them from the repository root.

## Did the target page return usable text?

An HTTP 200 from the API tells you that the API responded. The target site has its own status. This example uses a small fixture shaped like the [Web Scraping API response](https://docs.scrapeit.io/products/web-scraping-api#response-schema).

```python
def page_text(response):
    data = response["data"]
    if data["execution_status"] != "billable_success":
        raise ValueError("Check the execution status")
    if not 200 <= data["target_http_status"] < 300:
        raise ValueError("Check the target HTTP status")
    text = data["content"]["text"].strip()
    if not text:
        raise ValueError("No visible text")
    return text


example = {"data": {
    "execution_status": "billable_success",
    "target_http_status": 200,
    "content": {"text": "Example Domain"},
}}
print(page_text(example))
```

Expected output is `Example Domain`. For a live request, [open the Playground](https://app.scrapeit.io/app/playground/web_scraping_api?example=quickstart) and include `text` in `outputFormat`. Check the API response status before supplying its JSON to the function. Live requests use [API credits](https://www.scrapeit.io/web-scraping-api-pricing?utm_source=github&utm_medium=referral&utm_campaign=field_checks&utm_content=api#credit-calculator).

If the input is a keyword, use the [Google SERP API](https://docs.scrapeit.io/products/google-serp-api#get-the-first-organic-result) instead. A page can rank without appearing among the [AI Overview sources](https://docs.scrapeit.io/products/google-serp-api#how-to-check-ai-overview-citations).

## How many two-bedroom rentals in the sample match the brief?

The [rental preview](../dataset-samples/imobiliare-ro-rent.csv) contains ten rows. Select two-bedroom offers in Bucharest priced in euros. Print the count and the median advertised amount.

```python
import csv
from decimal import Decimal
from statistics import median

with open("dataset-samples/imobiliare-ro-rent.csv", encoding="utf-8-sig", newline="") as file:
    amounts = [
        Decimal(row["price"]) for row in csv.DictReader(file)
        if row["city"] == "București" and row["currency"] == "EUR"
        and row["bedrooms"] == "2" and row["price"].strip()
    ]
print(len(amounts), median(amounts) if amounts else "No matches")
```

Expected output is `3 475`. The three prices are 450, 475 and 540. The preview is too small for a market estimate. Check the rental period and remove duplicate adverts before using the [full rental file](https://www.scrapeit.io/datasets/imobiliare-ro-rent?utm_source=github&utm_medium=referral&utm_campaign=field_checks&utm_content=rent). Keep [asking prices for homes for sale](https://www.scrapeit.io/datasets/imobiliare-ro-sale?utm_source=github&utm_medium=referral&utm_campaign=field_checks&utm_content=sale) in a separate table.

For a recurring feed, [send ScrapeIt a sample search URL](https://www.scrapeit.io/contact-us?utm_source=github&utm_medium=referral&utm_campaign=field_checks&utm_content=managed). Include the cities, property types, price period and delivery schedule. See how the team [delivered a weekly property feed in Malaysia](https://www.scrapeit.io/case-studies/malaysia-real-estate-market-data-delivered-on-schedule?utm_source=github&utm_medium=referral&utm_campaign=field_checks&utm_content=case).
