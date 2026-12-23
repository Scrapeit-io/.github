# 31 CSV samples for property, vehicle, retail and travel data

Try an import with 10 rows from each of 31 ScrapeIt datasets. The 310 rows cover different entities, from a home listing to a hotel stay. Each file has its own schema. Join files only after checking what each row represents.

These are selected columns from dated snapshots. We excluded direct contact fields. The examples are useful for testing CSV parsing and field mapping. They are too small for market estimates. Keep EANs and manufacturer codes as strings, check currency before comparing prices and leave missing amounts blank.

## Example

```python
import csv
from decimal import Decimal
from pathlib import Path

with Path("allegro-products-by-ean.csv").open(encoding="utf-8", newline="") as f:
    for row in csv.DictReader(f):
        if row["price"] and row["delivery_price"]:
            total = Decimal(row["price"]) + Decimal(row["delivery_price"])
            print(row["ean"], total, row["currency"])
```

## File index

Each CSV is UTF-8 with a header. The full dataset links show the snapshot date, full schema, current row count and purchase options. Buying a file is optional.

| CSV | Snapshot | Sample fields | Full dataset |
| --- | --- | ---: | --- |
| [zillow-homes-for-sale.csv](zillow-homes-for-sale.csv) | December 2026 | 9 | [Zillow homes for sale](https://www.scrapeit.io/datasets/zillow-homes-for-sale?utm_source=github&utm_medium=referral&utm_campaign=dataset_samples) |
| [zillow-rentals.csv](zillow-rentals.csv) | December 2026 | 9 | [Zillow rental listings](https://www.scrapeit.io/datasets/zillow-rentals?utm_source=github&utm_medium=referral&utm_campaign=dataset_samples) |
| [zillow-rental-buildings.csv](zillow-rental-buildings.csv) | December 2026 | 5 | [Zillow apartment buildings and units](https://www.scrapeit.io/datasets/zillow-rental-buildings?utm_source=github&utm_medium=referral&utm_campaign=dataset_samples) |
| [rrr-lt-used-auto-parts.csv](rrr-lt-used-auto-parts.csv) | December 2026 | 6 | [RRR.lt used auto parts, new in the month](https://www.scrapeit.io/datasets/rrr-lt-used-auto-parts?utm_source=github&utm_medium=referral&utm_campaign=dataset_samples) |
| [mobile-de-vehicles.csv](mobile-de-vehicles.csv) | December 2026 | 9 | [mobile.de vehicle listings](https://www.scrapeit.io/datasets/mobile-de-vehicles?utm_source=github&utm_medium=referral&utm_campaign=dataset_samples) |
| [autoscout24-vehicles.csv](autoscout24-vehicles.csv) | November - December 2026 | 12 | [AutoScout24 vehicle listings, Italy](https://www.scrapeit.io/datasets/autoscout24-vehicles?utm_source=github&utm_medium=referral&utm_campaign=dataset_samples) |
| [bol-com-products.csv](bol-com-products.csv) | November - December 2026 | 10 | [bol.com products, Netherlands and Belgium](https://www.scrapeit.io/datasets/bol-com-products?utm_source=github&utm_medium=referral&utm_campaign=dataset_samples) |
| [farfetch-products.csv](farfetch-products.csv) | October - November 2026 | 7 | [Farfetch products](https://www.scrapeit.io/datasets/farfetch-products?utm_source=github&utm_medium=referral&utm_campaign=dataset_samples) |
| [99acres-property-listings.csv](99acres-property-listings.csv) | November - December 2026 | 6 | [99acres property listings](https://www.scrapeit.io/datasets/99acres-property-listings?utm_source=github&utm_medium=referral&utm_campaign=dataset_samples) |
| [funda-homes.csv](funda-homes.csv) | December 2026 | 10 | [Funda homes for sale](https://www.scrapeit.io/datasets/funda-homes?utm_source=github&utm_medium=referral&utm_campaign=dataset_samples) |
| [pigu-lt-products.csv](pigu-lt-products.csv) | January - February 2025 | 5 | [Pigu.lt products and sellers](https://www.scrapeit.io/datasets/pigu-lt-products?utm_source=github&utm_medium=referral&utm_campaign=dataset_samples) |
| [emag-offers.csv](emag-offers.csv) | October - November 2024 | 6 | [eMAG offers, Romania, Bulgaria, Hungary](https://www.scrapeit.io/datasets/emag-offers?utm_source=github&utm_medium=referral&utm_campaign=dataset_samples) |
| [skroutz-products.csv](skroutz-products.csv) | July 2024 | 4 | [Skroutz products and sellers](https://www.scrapeit.io/datasets/skroutz-products?utm_source=github&utm_medium=referral&utm_campaign=dataset_samples) |
| [joybuy-deals.csv](joybuy-deals.csv) | May 2026 | 10 | [Joybuy deals](https://www.scrapeit.io/datasets/joybuy-deals?utm_source=github&utm_medium=referral&utm_campaign=dataset_samples) |
| [ebay-auto-parts.csv](ebay-auto-parts.csv) | August - December 2025 | 6 | [eBay auto parts listings](https://www.scrapeit.io/datasets/ebay-auto-parts?utm_source=github&utm_medium=referral&utm_campaign=dataset_samples) |
| [rrr-lt-used-auto-parts-full.csv](rrr-lt-used-auto-parts-full.csv) | December 2026 | 6 | [RRR.lt used auto parts, full catalog](https://www.scrapeit.io/datasets/rrr-lt-used-auto-parts-full?utm_source=github&utm_medium=referral&utm_campaign=dataset_samples) |
| [zolo-homes.csv](zolo-homes.csv) | September 2024 - June 2026 | 8 | [Zolo homes for sale and sold, Canada](https://www.scrapeit.io/datasets/zolo-homes?utm_source=github&utm_medium=referral&utm_campaign=dataset_samples) |
| [propertyguru-malaysia-listings.csv](propertyguru-malaysia-listings.csv) | January 2024 - July 2025 | 6 | [PropertyGuru property listings, Malaysia](https://www.scrapeit.io/datasets/propertyguru-malaysia-listings?utm_source=github&utm_medium=referral&utm_campaign=dataset_samples) |
| [immoscout24-germany-listings.csv](immoscout24-germany-listings.csv) | June 2025 | 8 | [ImmobilienScout24 property listings, Germany](https://www.scrapeit.io/datasets/immoscout24-germany-listings?utm_source=github&utm_medium=referral&utm_campaign=dataset_samples) |
| [sahibinden-land-for-sale.csv](sahibinden-land-for-sale.csv) | August 2025 - March 2026 | 5 | [Sahibinden land for sale, Turkey](https://www.scrapeit.io/datasets/sahibinden-land-for-sale?utm_source=github&utm_medium=referral&utm_campaign=dataset_samples) |
| [sahibinden-used-cars.csv](sahibinden-used-cars.csv) | October 2025 | 7 | [Sahibinden used cars, Turkey](https://www.scrapeit.io/datasets/sahibinden-used-cars?utm_source=github&utm_medium=referral&utm_campaign=dataset_samples) |
| [imoradar24-romania-listings.csv](imoradar24-romania-listings.csv) | November 2025 | 6 | [Imoradar24 property listings, Romania](https://www.scrapeit.io/datasets/imoradar24-romania-listings?utm_source=github&utm_medium=referral&utm_campaign=dataset_samples) |
| [getinked-tattoo-studios.csv](getinked-tattoo-studios.csv) | August 2025 | 3 | [GetInked tattoo studios directory](https://www.scrapeit.io/datasets/getinked-tattoo-studios?utm_source=github&utm_medium=referral&utm_campaign=dataset_samples) |
| [google-maps-tattoo-and-language-schools.csv](google-maps-tattoo-and-language-schools.csv) | July - August 2025 | 4 | [Google Maps tattoo studios and English schools, UK](https://www.scrapeit.io/datasets/google-maps-tattoo-and-language-schools?utm_source=github&utm_medium=referral&utm_campaign=dataset_samples) |
| [tapology-mma.csv](tapology-mma.csv) | June 2025 | 5 | [Tapology MMA fighter profiles](https://www.scrapeit.io/datasets/tapology-mma?utm_source=github&utm_medium=referral&utm_campaign=dataset_samples) |
| [booking-car-rental-prices.csv](booking-car-rental-prices.csv) | January 2024 - June 2026 | 8 | [Booking.com car rental prices, Ireland and Europe](https://www.scrapeit.io/datasets/booking-car-rental-prices?utm_source=github&utm_medium=referral&utm_campaign=dataset_samples) |
| [booking-hotels.csv](booking-hotels.csv) | January - June 2026 | 7 | [Booking.com hotel prices, European cities](https://www.scrapeit.io/datasets/booking-hotels?utm_source=github&utm_medium=referral&utm_campaign=dataset_samples) |
| [imobiliare-ro-sale.csv](imobiliare-ro-sale.csv) | December 2025 | 5 | [Imobiliare.ro properties for sale, Romania](https://www.scrapeit.io/datasets/imobiliare-ro-sale?utm_source=github&utm_medium=referral&utm_campaign=dataset_samples) |
| [imobiliare-ro-rent.csv](imobiliare-ro-rent.csv) | January 2026 | 5 | [Imobiliare.ro properties for rent, Romania](https://www.scrapeit.io/datasets/imobiliare-ro-rent?utm_source=github&utm_medium=referral&utm_campaign=dataset_samples) |
| [allegro-products-by-ean.csv](allegro-products-by-ean.csv) | May 2026 | 7 | [Allegro product offers by EAN, Poland](https://www.scrapeit.io/datasets/allegro-products-by-ean?utm_source=github&utm_medium=referral&utm_campaign=dataset_samples) |
| [domain-sold-homes.csv](domain-sold-homes.csv) | December 2026 | 9 | [Domain sold residential properties](https://www.scrapeit.io/datasets/domain-sold-homes?utm_source=github&utm_medium=referral&utm_campaign=dataset_samples) |
