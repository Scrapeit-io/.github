# ScrapeIt

[Dashboard](https://app.scrapeit.io) · [API documentation](https://docs.scrapeit.io) · [Quickstart](https://docs.scrapeit.io/guide/quickstart) · [API reference](https://docs.scrapeit.io/reference/openapi) · [Website](https://www.scrapeit.io)

## Web Scraping API

Fetch HTML and text, render JavaScript, or extract structured data from a page. For common tasks, use dedicated endpoints for [Google Search](https://docs.scrapeit.io/products/google-serp-api), [Google Maps](https://docs.scrapeit.io/products/google-maps-api), [Amazon](https://docs.scrapeit.io/products/amazon-scraper) and [more](https://docs.scrapeit.io).

[Create an account](https://app.scrapeit.io/auth/register) and confirm your email to get **3,000 free credits per month**. Try a request in the [Playground](https://app.scrapeit.io/app/playground) or [create an API key](https://app.scrapeit.io/app/settings/api-keys) with the `scrape:web` scope. Set `SCRAPEIT_API_KEY` in your environment, then run this example to get the text of a page.

```bash
curl -sS https://api.scrapeit.io/api/v1/scrape/web \
  -H "x-api-key: $SCRAPEIT_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url":"https://example.com","outputFormat":["text"]}'
```

| What you want to do | Where to start |
| --- | --- |
| Fetch a page or render JavaScript | [Web Scraping API](https://docs.scrapeit.io/products/web-scraping-api) · [Authentication](https://docs.scrapeit.io/guide/authentication) |
| Collect many pages | [Batch requests](https://docs.scrapeit.io/products/batch-scraping) · [Website Crawler](https://docs.scrapeit.io/products/website-crawler) · [Webhooks](https://docs.scrapeit.io/products/webhooks) |
| Build an app | [SDK guide](https://docs.scrapeit.io/guide/sdks) · [Node.js](https://www.npmjs.com/package/scrapeit-sdk) · [Python](https://pypi.org/project/scrapeit-sdk/) |
| Connect an AI agent or workflow | [MCP server](https://docs.scrapeit.io/products/mcp-server) · [AI frameworks](https://docs.scrapeit.io/products/ai-frameworks) · [n8n](https://www.npmjs.com/package/n8n-nodes-scrapeit) · [Integrations](https://docs.scrapeit.io/products/integrations) |
| Estimate usage | [Plans and credits](https://docs.scrapeit.io/guide/billing-and-credits) · [Concurrency limits](https://docs.scrapeit.io/guide/concurrency-and-limits) |

## Managed web scraping

We build, run and maintain web scrapers for our clients and deliver ready datasets. You tell us which websites, which fields and how often - we handle the rest and repair the scrapers when a website changes.

- **What we collect:** marketplace prices and buy box (Amazon, Walmart, eMAG, Allegro), property listings, car listings, hotel and travel prices, job postings - 1000+ websites in 16 categories.
- **How you get it:** CSV, XLSX, JSON or XML through our API, a JSON feed, e-mail, FTP/SFTP, Amazon S3 or Google Drive.
- **Pricing:** one-time dataset from EUR 199, monthly plans from EUR 169/month.

### Free open data

- [German Supermarket Weekly Offers (Kaufland, REWE), November 2026](https://doi.org/10.5281/zenodo.24658434) - 1,077 promo offers, CC BY 4.0. Also on [Hugging Face](https://huggingface.co/datasets/scrapeit/german-supermarket-weekly-offers) and [Kaggle](https://www.kaggle.com/datasets/andreiivanouscrapeit/german-supermarket-weekly-offers-kaufland-rewe).
- More free samples: https://www.scrapeit.io/data-sample

### Contact

https://www.scrapeit.io · info@scrapeit.io · Bialystok, Poland
