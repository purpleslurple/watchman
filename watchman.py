#!/usr/bin/env python3

import json
import re
import sys
from pathlib import Path
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

BASE_URL = "https://antiquewatchstore.com"
# TARGET_URL = "https://antiquewatchstore.com/whats-new/"
TARGET_URL = "https://antiquewatchstore.com/watch-movements/"
SEEN_FILE = Path.home() / ".antique_watchstore_seen.json"
PRICE_LIMIT_GBP = 100.00
MAX_PAGES = 10

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/124.0 Safari/537.36"
    )
}


def load_seen() -> set[str]:
    if not SEEN_FILE.exists():
        return set()
    try:
        data = json.loads(SEEN_FILE.read_text(encoding="utf-8"))
        return set(data)
    except Exception:
        return set()


def save_seen(seen: set[str]) -> None:
    SEEN_FILE.write_text(
        json.dumps(sorted(seen), indent=2),
        encoding="utf-8",
    )


def parse_price(text: str) -> float | None:
    if not text:
        return None
    match = re.search(r"£\s*([\d,]+(?:\.\d{2})?)", text)
    if not match:
        return None
    try:
        return float(match.group(1).replace(",", ""))
    except ValueError:
        return None


def fetch_page(url: str) -> str:
    response = requests.get(url, headers=HEADERS, timeout=20)
    response.raise_for_status()
    return response.text


def build_page_url(page_num: int) -> str:
    if page_num == 1:
        return TARGET_URL
    return f"{TARGET_URL}?avia-element-paging={page_num}"


def extract_candidates(html: str) -> list[dict]:
    soup = BeautifulSoup(html, "html.parser")
    results = []
    for product in soup.select("li.product"):
        classes = set(product.get("class", []))
        link = product.select_one("a.woocommerce-LoopProduct-link, a.woocommerce-loop-product__link")
        if link is None:
            continue

        href = link.get("href", "").strip()
        if not href:
            continue

        url = urljoin(BASE_URL, href)
        title_el = product.select_one(".woocommerce-loop-product__title")
        title = title_el.get_text(" ", strip=True) if title_el else ""
        if not title:
            continue

        price = parse_price(product.get_text(" ", strip=True))
        if price is None:
            continue

        results.append(
            {
                "title": title,
                "url": url,
                "price": price,
                "available": "instock" in classes and "outofstock" not in classes,
            }
        )

    return results


def fetch_all_candidates() -> list[dict]:
    all_items = []
    seen_urls = set()

    # Assumes WooCommerce-style paging: ?avia-element-paging=N.
    # If this breaks, inspect the archive pagination and make this more robust.
    for page_num in range(1, MAX_PAGES + 1):
        page_url = build_page_url(page_num)
        if page_num > 1:
            print(f"Checking page {page_num}: {page_url}")

        page_items = extract_candidates(fetch_page(page_url))
        if not page_items:
            return all_items

        for item in page_items:
            if item["url"] in seen_urls:
                continue
            seen_urls.add(item["url"])
            all_items.append(item)

    raise RuntimeError(
        f"Reached page limit ({MAX_PAGES}). "
        "Follow the pagination links the page already exposes."
    )


def main() -> int:
    seen = load_seen()
    print(f"Checking URL: {TARGET_URL}")

    try:
        items = fetch_all_candidates()
    except Exception as e:
        print(f"ERROR fetching page: {e}", file=sys.stderr)
        return 1

    qualifying = [x for x in items if x["price"] <= PRICE_LIMIT_GBP]
    unavailable = [x for x in qualifying if not x["available"]]
    available = [x for x in qualifying if x["available"]]
    new_items = [x for x in available if x["url"] not in seen]

    if not new_items:
        print(f"No new available watches at or under £{PRICE_LIMIT_GBP:.2f}")
        if unavailable:
            print(f"{len(unavailable)} matching item(s) were reserved/unavailable")
    else:
        print(f"Found {len(qualifying)} item(s) at or under £{PRICE_LIMIT_GBP:.2f}")
        if unavailable:
            print(f"Filtered out {len(unavailable)} reserved/unavailable item(s) from listing page")
        print()
        # TODO: Add macOS notification when a new watch below/equal threshold is found.
        print(f"New available watches at or under £{PRICE_LIMIT_GBP:.2f}:")
        for item in sorted(new_items, key=lambda x: (x["price"], x["title"].lower())):
            print(f"- £{item['price']:.2f} | {item['title']}")
            print(f"  {item['url']}")
            seen.add(item["url"])

        save_seen(seen)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
