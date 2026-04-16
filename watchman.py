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


def extract_candidates(html: str) -> list[dict]:
    soup = BeautifulSoup(html, "html.parser")
    results = []
    seen_urls_this_page = set()

    for a in soup.find_all("a", href=True):
        href = a["href"].strip()
        url = urljoin(BASE_URL, href)

        if not url.startswith(BASE_URL):
            continue

        lower_url = url.lower()
        if any(x in lower_url for x in [
            "/category/",
            "/tag/",
            "/page/",
            "/cart",
            "/checkout",
            "/my-account",
            "/contact",
            "/about",
        ]):
            continue

        if url in seen_urls_this_page:
            continue

        container = a.parent
        blob_parts = []

        if a.get_text(" ", strip=True):
            blob_parts.append(a.get_text(" ", strip=True))

        if container:
            blob_parts.append(container.get_text(" ", strip=True))

        text_blob = " | ".join(x for x in blob_parts if x)
        price = parse_price(text_blob)

        if price is None:
            continue

        title = a.get_text(" ", strip=True)
        if not title:
            continue

        seen_urls_this_page.add(url)
        results.append({
            "title": title,
            "url": url,
            "price": price,
            "raw": text_blob[:300],
        })

    deduped = {}
    for item in results:
        key = item["url"]
        if key not in deduped:
            deduped[key] = item
        else:
            old = deduped[key]
            if len(item["title"]) > len(old["title"]):
                deduped[key] = item

    return list(deduped.values())


def main() -> int:
    seen = load_seen()
    print(f"Checking URL: {TARGET_URL}")

    try:
        html = fetch_page(TARGET_URL)
    except Exception as e:
        print(f"ERROR fetching page: {e}", file=sys.stderr)
        return 1

    items = extract_candidates(html)

    qualifying = [x for x in items if x["price"] <= PRICE_LIMIT_GBP]
    new_items = [x for x in qualifying if x["url"] not in seen]

    if not new_items:
        print(f"No new watches at or under £{PRICE_LIMIT_GBP:.2f}")
    else:
        # TODO: Add macOS notification when a new watch below/equal threshold is found.
        print(f"New watches at or under £{PRICE_LIMIT_GBP:.2f}:")
        for item in sorted(new_items, key=lambda x: (x["price"], x["title"].lower())):
            print(f"- £{item['price']:.2f} | {item['title']}")
            print(f"  {item['url']}")
            seen.add(item["url"])

        save_seen(seen)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
