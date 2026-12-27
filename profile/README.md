# ScrapeIt

[Dashboard](https://app.scrapeit.io) · [API documentation](https://docs.scrapeit.io) · [Quickstart](https://docs.scrapeit.io/guide/quickstart) · [API reference](https://docs.scrapeit.io/reference/openapi) · [Platform overview](https://www.scrapeit.io/platform?utm_source=github&utm_medium=referral&utm_campaign=api_launch&utm_content=org_profile) · [Website](https://www.scrapeit.io)

## ScrapeIt Research

[Check the numbers offline](https://github.com/Scrapeit-io/.github/tree/main/research/render-v1) from 36 rendering calls and four listing datasets. The CSV files and Python summary need no API key.

## Web Scraping API

[Check the target page status in Python](https://github.com/Scrapeit-io/.github/blob/main/examples/field-checks.md#did-the-target-page-return-usable-text) with a local example before using credits.

Fetch HTML and text, render JavaScript, or extract structured data from a page. For common tasks, use dedicated endpoints for [Google Search](https://docs.scrapeit.io/products/google-serp-api), [Google Maps](https://docs.scrapeit.io/products/google-maps-api) and [Amazon](https://docs.scrapeit.io/products/amazon-scraper). [Browse all site APIs](https://www.scrapeit.io/scraper-apis).

[Create an account](https://app.scrapeit.io/auth/register) and confirm your email to get **3,000 free credits per month** for your first workspace. Try a request in the [Playground](https://app.scrapeit.io/app/playground/web_scraping_api?example=quickstart) or [create an API key](https://app.scrapeit.io/app/settings/api-keys) with the `scrape:web` scope. Set `SCRAPEIT_API_KEY` in your environment, then run this example to get the text of a page.

```bash
curl -sS https://api.scrapeit.io/api/v1/scrape/web \
  -H "x-api-key: $SCRAPEIT_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url":"https://example.com","outputFormat":["text"]}'
```

### Did the page load, and what did it cost?

A successful API call can still return a 404 from the target site. The [Node.js example](https://github.com/Scrapeit-io/.github/blob/main/examples/web-scraping.mjs) checks both responses and prints the credits charged before showing the page text.

With Node.js 20 or later and the key above, run `node examples/web-scraping.mjs` from the repository root. This sends one request to fetch example.com. A standard fetch costs 4 credits. For a `non_billable_failure`, the script prints `No credits charged` and the reason.

[Compare plain and JavaScript-rendered requests](https://www.scrapeit.io/web-scraping-api?utm_source=github&utm_medium=referral&utm_campaign=web_scraping_api&utm_content=node_example)

| What you want to do | Where to start |
| --- | --- |
| Fetch a page or render JavaScript | [Web Scraping API](https://docs.scrapeit.io/products/web-scraping-api) · [Authentication](https://docs.scrapeit.io/guide/authentication) |
| Collect many pages | [Batch requests](https://docs.scrapeit.io/products/batch-scraping) · [Website Crawler](https://docs.scrapeit.io/products/website-crawler) · [Webhooks](https://docs.scrapeit.io/products/webhooks) |
| Build an app | [SDK guide](https://docs.scrapeit.io/guide/sdks) · [Node.js](https://www.npmjs.com/package/scrapeit-sdk) · [Python](https://pypi.org/project/scrapeit-sdk/) |
| Connect an AI agent | [MCP server](https://docs.scrapeit.io/products/mcp-server) · [LangChain](https://docs.scrapeit.io/products/ai-frameworks#langchain) · [LlamaIndex](https://docs.scrapeit.io/products/ai-frameworks#llamaindex) · [CrewAI](https://docs.scrapeit.io/products/ai-frameworks#crewai) |
| Automate a workflow | [n8n Cloud and self-hosted](https://n8n.io/integrations/scrapeit/) · [Node source](https://github.com/Scrapeit-io/n8n-nodes-scrapeit) · [Make HTTP and Webhooks by Zapier](https://docs.scrapeit.io/products/integrations) |
| Estimate usage | [Cost per 1,000 requests](https://www.scrapeit.io/web-scraping-api-pricing#credit-calculator) · [Plans and credits](https://docs.scrapeit.io/guide/billing-and-credits) · [Concurrency limits](https://docs.scrapeit.io/guide/concurrency-and-limits) |

[Import the page check into Postman](https://raw.githubusercontent.com/Scrapeit-io/.github/main/examples/web-page-check.postman_collection.json) or [download the n8n workflow](https://raw.githubusercontent.com/Scrapeit-io/n8n-nodes-scrapeit/main/examples/web-page-check.json). Each example fetches example.com once for 4 standard credits. In Postman, set `SCRAPEIT_API_KEY` privately and open Test Results. In n8n, select a Header Auth credential with the name `x-api-key` in the HTTP Request node and run manually.

### Run one API check in Postman

Choose a collection and set `SCRAPEIT_API_KEY` in a private environment. Send one request, then open the Postman Console.

- [Google - Compare rankings and AI Overview sources](https://www.postman.com/scrapeit-io/scrapeit-web-scraping-api/collection/yd0ukxw/scrapeit-google-serp-api-ai-overview-sources)
- [Amazon - Check an ASIN against a USD 15 budget](https://www.postman.com/scrapeit-io/scrapeit-web-scraping-api/collection/un43i3m/scrapeit-amazon-product-api-asin-price-check)
- [Allegro - Compare delivered prices by EAN](https://www.postman.com/scrapeit-io/scrapeit-web-scraping-api/collection/gogh83f/scrapeit-allegro-api-delivered-prices-by-ean)

[Download the three-request collection](https://raw.githubusercontent.com/Scrapeit-io/.github/main/examples/scrapeit-search-prices.postman_collection.json) to run all three examples from one collection.

| Question | Change in Params | Base credits |
| --- | --- | ---: |
| [Which URLs does a Google AI Overview cite?](https://docs.scrapeit.io/products/google-serp-api?utm_source=github&utm_medium=referral&utm_campaign=api_examples&utm_content=google) | Set `q`, `gl` and `hl`. An absent overview is different from one without references. | 30 |
| [Is an Amazon offer within USD 15?](https://docs.scrapeit.io/products/amazon-scraper?utm_source=github&utm_medium=referral&utm_campaign=api_examples&utm_content=amazon) | Set `asin`. The check flags a missing price or a currency other than USD. | 15 |
| [Which Allegro offers cost least with delivery?](https://docs.scrapeit.io/products/allegro-scraper?utm_source=github&utm_medium=referral&utm_campaign=api_examples&utm_content=allegro) | Set `phrase` to an EAN. Check the variant and pack size before using the five lowest known PLN totals on the page. | 40 |

[Run the Allegro comparison in n8n](https://github.com/Scrapeit-io/n8n-nodes-scrapeit/tree/main/examples#allegro-offers-by-ean) or [estimate monthly credit use](https://www.scrapeit.io/web-scraping-api-pricing?utm_source=github&utm_medium=referral&utm_campaign=api_examples&utm_content=calculator#credit-calculator).

### Check a price or a citation in n8n

[Set up the ScrapeIt node](https://github.com/Scrapeit-io/n8n-nodes-scrapeit/tree/main/examples), then use **Import from URL** in n8n with one of these JSON links. Select your own credential and run the workflow manually.

| Workflow JSON | What one request tells you | Base credits |
| --- | --- | ---: |
| [Amazon price check](https://raw.githubusercontent.com/Scrapeit-io/n8n-nodes-scrapeit/main/examples/amazon-price.json) | A USD 14.25 offer leaves USD 0.75 of a USD 15 budget before shipping. Missing prices and currency mismatches get separate flags. | 15 |
| [Google AI Overview citations](https://raw.githubusercontent.com/Scrapeit-io/n8n-nodes-scrapeit/main/examples/google-citations.json) | Check a page's organic position and whether Google cites its URL. Keep unresolved links separate from confirmed misses. | 30 |

### Try one search in Postman

[Check Google AI Overview citations in your browser](https://www.scrapeit.io/tools/ai-overview-citations.html?utm_source=github&utm_medium=referral&utm_campaign=api_launch&utm_content=serp_checker). The sample has 20 fictional searches. Only eight show an overview. Two cite the target page. Change the URL or open your own saved JSON files to see which pages were cited. No API key or upload is needed for the checker.

For live searches, open the [full Postman reference with 174 requests](https://www.postman.com/scrapeit-io/scrapeit-web-scraping-api/collection/uwajlti/scrapeit-api-complete-reference) or use the shorter walkthrough below.

1. Import the [ScrapeIt quickstart collection](https://www.scrapeit.io/scrapeit.postman_collection.json) into Postman. Set `SCRAPEIT_API_KEY` as a local environment value. Use a key with `usage:read` and `scrape:web`.
2. Send **Check usage**, then run **Google Search - Results** once. The example searches for `coffee grinder` in the US in English. Running the whole collection uses credits for other services too.
3. Check `data.organic_results` for ranking URLs. If Google shows an AI Overview, compare them with `data.ai_overview.references`. A publisher name alone cannot identify the cited page.
4. Send **Check usage** again. Compare the debit with the [Google Search estimate](https://www.scrapeit.io/web-scraping-api-pricing#calc-google-search) before running more queries.

## Managed web scraping

[Run a sample rental analysis](https://github.com/Scrapeit-io/.github/blob/main/examples/field-checks.md#how-many-two-bedroom-rentals-in-the-sample-match-the-brief) to see which fields you need for a property feed.

We build, run and maintain web scrapers for our clients and deliver ready datasets. You tell us which websites, which fields and how often - we handle the rest and repair the scrapers when a website changes.

- **What we collect:** marketplace prices and buy box (Amazon, Walmart, eMAG, Allegro), property listings, car listings, hotel and travel prices, job postings - 1000+ websites in 16 categories.
- **How you get it:** CSV, XLSX, JSON or XML through our API, a JSON feed, e-mail, FTP/SFTP, Amazon S3 or Google Drive.
- **Pricing:** one-time dataset from EUR 199, monthly plans from EUR 169/month.

### Free open data

[Download 31 CSV samples](https://github.com/Scrapeit-io/.github/tree/main/dataset-samples) with 10 rows each from Zillow, mobile.de, Allegro and other sources. Each sample links to the full dataset and column list.

- [German Supermarket Weekly Offers (Kaufland, REWE), November 2026](https://doi.org/10.5281/zenodo.24658434) - 1,077 promo offers, CC BY 4.0. Also on [Hugging Face](https://huggingface.co/datasets/scrapeit/german-supermarket-weekly-offers) and [Kaggle](https://www.kaggle.com/datasets/andreiivanouscrapeit/german-supermarket-weekly-offers-kaufland-rewe).
- More free samples: https://www.scrapeit.io/data-sample

### Contact

https://www.scrapeit.io · info@scrapeit.io · Bialystok, Poland
