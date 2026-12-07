"""Fetch full OfferUp listing description, price drops, seller profile & 1080p photos."""

from __future__ import annotations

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

    listing_ids = sys.argv[1:] or ["37aa0785-e80c-360f-a921-2d726fa6e930"]
    client = ApifyClient(token)

    run_input = {
        "mode": "item_detail",
        "listingIds": listing_ids,
    }

    print(f"Enriching {len(listing_ids)} OfferUp listing(s) via {ACTOR_ID}...")
    run = client.actor(ACTOR_ID).call(run_input=run_input)
    items = list(client.dataset(run["defaultDatasetId"]).iterate_items())

    Path("offerup_details.json").write_text(
        json.dumps(items, indent=2, ensure_ascii=False), encoding="utf-8"
    )

    for item in items:
        print(
            f"[{item.get('listing_id')}] {item.get('title')} | "
            f"${item.get('price_usd')} | {item.get('location_name')} {item.get('zipcode')} | "
            f"Seller: {item.get('seller_name')} ({item.get('seller_rating_avg')}★, {item.get('seller_items_sold')} sold) | "
            f"Photos: {item.get('photo_count')}"
        )

    print("Saved offerup_details.json")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
