# OfferUp Local Marketplace & Deals Scraper — Python & n8n API Examples

> **Live Payload Inspector, Pricing Calculator & All 4 US Data APIs:** [autonest.buzz](https://autonest.buzz)

[![Apify Actor](https://img.shields.io/badge/Apify%20Store-OfferUp%20Scraper-00C853?style=for-the-badge)](https://apify.com/nktquan/offerup-marketplace-scraper)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![n8n Workflow](https://img.shields.io/badge/n8n-Ready%20Workflow-EA4B71?style=for-the-badge)](n8n/offerup_local_deal_sniper.json)

Production-ready **Python scripts** and an **n8n deal-sniper workflow** for pulling live local pickup and shipped listings from **OfferUp** using the headless-free **[OfferUp Local Marketplace & Deals Scraper](https://apify.com/nktquan/offerup-marketplace-scraper)** on Apify Store.

## What Data You Get

- **US ZIP & GPS Radius Search:** Target any 5-digit US ZIP code (or custom `latitude`/`longitude`) + radius (5–100 miles), price range, delivery mode (`Pickup & Shipping`, `Local Pickup Only`, `Shipping Only`), and sort order (`Newest First`, `Price Low/High`, `Closest`).
- **Deep Seller & Deal Enrichment:** Full item description, `original_price_usd` / `price_drop_usd`, seller name, average rating, review count, total items sold, join date, exact ZIP/GPS, and all `1080p` HD photos.
- **Pure GraphQL Speed (~1.8s / page):** Extracts up to 45 listings per page with cursor pagination and built-in US residential proxy pool — zero browser overhead.

## Quickstart (Python)

```bash
pip install -r requirements.txt
export APIFY_TOKEN="your_apify_api_token"

# 1. Search newest iPhone 15 deals within 30 miles of Dallas (75201) -> CSV & JSON
python python/search_local_deals.py

# 2. Enrich specific OfferUp listing UUIDs or URLs with seller ratings & 1080p photos
python python/item_detail_and_seller.py 37aa0785-e80c-360f-a921-2d726fa6e930
```

## Quickstart (n8n)

Import [`n8n/offerup_local_deal_sniper.json`](n8n/offerup_local_deal_sniper.json) into n8n, set your `APIFY_TOKEN` header, and snipe freshly listed underpriced items in your target ZIP code automatically.

## Transparent Pay-Per-Event Pricing

- **Search mode (`listing-search`):** `$1.00 / 1,000` listings (`$0.001` each)
- **Detail + Seller mode (`listing-detail`):** `$2.50 / 1,000` enriched listings (`$0.0025` each)
- **Actor start (`apify-actor-start`):** `$0.00005` per run (waives first 5s compute)

👉 **[Try it live on Apify Store (Free $5 monthly credits)](https://apify.com/nktquan/offerup-marketplace-scraper)**

## More Headless-Free US Data APIs on Apify Store

| Scraper API | Target Data | Starting Price |
|---|---|---|
| [Copart & IAAI Live Auction Scraper](https://apify.com/nktquan/copart-iaai-live-auction-scraper) | Salvage/clean-title auctions, VIN lookup, bids, Buy It Now, ACV, HD photos | $1.50 / 1,000 |
| [Crexi Commercial Real Estate Scraper](https://apify.com/nktquan/crexi-commercial-real-estate-scraper) | US CRE listings, Cap Rate, NOI, SqFt, broker contacts & profile URLs | $1.40 / 1,000 |
| [CarGurus Used Car & Deal Rating Scraper](https://apify.com/nktquan/cargurus-used-car-scraper) | Unmasked 17-char VINs, Deal Ratings, IMV, price drops, accident/owner history | $1.20 / 1,000 |
| [OfferUp Local Marketplace & Deals Scraper](https://apify.com/nktquan/offerup-marketplace-scraper) | US ZIP/GPS local & shipped deals, seller ratings, items sold, 1080p photos | $1.00 / 1,000 |

## License

MIT License — see [LICENSE](LICENSE).
