# ScrapeIt Research | December 2026

Run `python3 summarize.py` from this directory to check the published numbers offline with Python 3.10+. No key, requests or dependencies required.

## [What rendering costs](https://www.scrapeit.io/research/web-scraping-api-benchmark?utm_source=github&utm_medium=referral&utm_campaign=research_dec26)

We sent 36 sequential calls to the public Web Scraping API from a single ScrapeIt server on December 27, 2026 UTC. This is a vendor-run test on two tiny, synthetic pages we host. One includes the price in HTML. The other sets it with JavaScript. We used datacenter proxies, disabled API caching and requested CSS extraction. All six mode orders appear once per fixture. Each round alternates which page comes first. Three setup calls are excluded.

In [observations.csv](observations.csv), each line is a separate API call. A match requires HTTP 200 or 201 from the API, HTTP 200 from the target and the exact string `EUR 29.90` in the price field. The mode is the requested jsRendering value. Runtime and charged credits come from the API response. Elapsed time includes the network round trip and reading the JSON. All six false calls on the scripted page ran in a browser and cost 30 credits each. A shorter median in six calls cannot establish which setting will be faster on other targets.

**Optional live reproduction uses credits.** Set SCRAPEIT_API_KEY in your environment with access to scrape:web. Check [current rates](https://docs.scrapeit.io/products/web-scraping/request-cost) first. Running `python3 benchmark.py --run --output my-run.csv` makes up to 36 calls, up to 1,080 credits at the test rates. The original run used 820. The script now stops on an unexpected HTTP status or charge. This guard cannot prevent the first changed charge. Use a new filename and keep keys and private results out of version control. The fixture HTML is included for inspection. Live calls target the hosted copies.

## [How many listing rows repeat?](https://www.scrapeit.io/research/listing-duplicates?utm_source=github&utm_medium=referral&utm_campaign=research_dec26)

[listings.csv](listings.csv) contains build totals from four ScrapeIt datasets, frozen on December 27, 2026. Each row gives the source slug, inclusive file dates, file count, original key, records kept and repeats removed. Divide removed by kept plus removed to get the repeat share. Rows with empty keys are skipped. We count each key once within a build. No cross-site matching is implied. A recurring listing may have changed price between observations.

These aggregates allow readers to check the arithmetic. The underlying commercial listings are excluded.
