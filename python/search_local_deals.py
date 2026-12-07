"""Search live OfferUp local & shipped deals by US ZIP code and export to CSV & JSON."""

from __future__ import annotations

import csv
import json
import os
import sys
from pathlib import Path

from apify_client import ApifyClient

ACTOR_ID = "nktquan/offerup-marketplace-scraper"


def main() -> int:
    token = os.environ.get("APIFY_TOKEN")
    if not token:
        print("Error: set APIFY_TOKEN environment variable first.", file=sys.stderr)
        return 1

    client = ApifyClient(token)

    run_input = {
        "mode": "search",
        "query": "iphone 15",
        "zipCode": "75201",
        "distanceMiles": 30,
        "deliveryParam": "p_s",
        "priceMin": 250,
        "priceMax": 800,
        "sort": "-posted",
        "includeDetailsAndSeller": False,
        "maxItems": 30,
    }

    print(f"Running {ACTOR_ID}...")
    run = client.actor(ACTOR_ID).call(run_input=run_input)
    items = list(client.dataset(run["defaultDatasetId"]).iterate_items())
    print(f"Fetched {len(items)} live OfferUp listings.")

    Path("offerup_results.json").write_text(
        json.dumps(items, indent=2, ensure_ascii=False), encoding="utf-8"
    )

    if items:
        columns = [
            "listing_id",
            "title",
            "price_usd",
            "condition",
            "is_firm_price",
            "is_local_pickup",
            "is_shipping",
            "location_name",
            "city",
            "state",
            "url",
        ]
        with Path("offerup_results.csv").open("w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=columns, extrasaction="ignore")
            writer.writeheader()
            writer.writerows(items)
        print("Saved offerup_results.json and offerup_results.csv")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
