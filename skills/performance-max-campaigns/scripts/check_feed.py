"""Check a Google Merchant Center product feed before a Shopping or Performance Max campaign.

Standard library only. Reads the file as data and prints Markdown.
It changes nothing in the feed or in any account. Every row it prints is something to look at.

    python check_feed.py feed.csv
    python check_feed.py feed.tsv --top 20

The feed can be comma or tab separated, with the attribute names Merchant Center uses in
the header (id, title, description, link, image_link, availability, price and so on).
Spaces in place of underscores are accepted, so "image link" reads as image_link.

The limits and allowed values below follow Google's product data specification as read in
December 2026. Google changes it. Confirm a limit there before sending a feed change live.
"""
import argparse
import collections
import csv
import re
import sys

REQUIRED = ("id", "title", "description", "link", "image_link", "availability", "price")
AVAILABILITY = {"in_stock", "out_of_stock", "preorder", "backorder"}
CONDITION = {"new", "refurbished", "used"}
LIMITS = {"id": 50, "title": 150, "description": 5000}
PROMO = re.compile(r"\b(free (shipping|delivery)|sale|% ?off|best price|cheap(est)?|buy now|discount|deal)\b", re.I)
PRICE = re.compile(r"^\d+(\.\d{1,2})? [A-Z]{3}$")


def gtin_ok(value):
    """A GTIN has 8, 12, 13 or 14 digits and its last digit is a check digit."""
    if not value.isdigit() or len(value) not in (8, 12, 13, 14):
        return False
    digits = [int(c) for c in value]
    body, check = digits[:-1], digits[-1]
    total = sum(d * (3 if i % 2 == 0 else 1) for i, d in enumerate(reversed(body)))
    return (10 - total % 10) % 10 == check


def amount(value):
    m = re.match(r"^(\d+(?:\.\d+)?)", value)
    return float(m.group(1)) if m else None


def encoding_of(path):
    """Ad platforms export some files as UTF-16, so check the first two bytes."""
    with open(path, "rb") as handle:
        return "utf-16" if handle.read(2) in (b"\xff\xfe", b"\xfe\xff") else "utf-8-sig"


def load(path):
    with open(path, encoding=encoding_of(path), newline="") as handle:
        sample = handle.read(4096)
        handle.seek(0)
        delimiter = "\t" if sample.count("\t") > sample.count(",") else ","
        rows = list(csv.reader(handle, delimiter=delimiter))
    if not rows:
        sys.exit("The file is empty.")
    header = [re.sub(r"[\s-]+", "_", cell.strip().lower()) for cell in rows[0]]
    header = [{"colour": "color", "image": "image_link"}.get(h, h) for h in header]
    if "id" not in header or "title" not in header:
        sys.exit("No id and title columns in the first row. Export the feed with its attribute names as the header.")
    products = []
    for row in rows[1:]:
        if not any(cell.strip() for cell in row):
            continue
        row = row + [""] * (len(header) - len(row))
        products.append({name: row[i].strip() for i, name in enumerate(header)})
    return header, products


def check(product, header, seen_ids):
    found = []
    get = lambda key: product.get(key, "")
    for key in REQUIRED:
        if not get(key):
            found.append((f"{key} is missing", "needs source"))
    pid = get("id")
    if pid:
        if pid in seen_ids:
            found.append(("id is used by more than one product", pid))
        seen_ids.add(pid)
    for key, limit in LIMITS.items():
        if len(get(key)) > limit:
            found.append((f"{key} is over {limit} characters", f"{len(get(key))} characters"))
    title = get("title")
    if title:
        if PROMO.search(title):
            found.append(("title carries promotional text", PROMO.search(title).group(0)))
        if "!" in title:
            found.append(("title has an exclamation mark", title[:40]))
        words = re.findall(r"[A-Za-z]{4,}", title)
        if words and sum(1 for w in words if w.isupper()) > len(words) / 2:
            found.append(("title is mostly capitals", title[:40]))
        if len(title) < 25:
            found.append(("title is very short, under 25 characters", title))
    availability = re.sub(r"[\s-]+", "_", get("availability").lower())
    if get("availability") and availability not in AVAILABILITY:
        found.append(("availability is not an allowed value", get("availability")))
    price, sale = get("price"), get("sale_price")
    if price:
        if not PRICE.match(price):
            found.append(("price is not a number then a currency code, such as 349.00 USD", price))
        elif amount(price) == 0:
            found.append(("price is zero", price))
    if sale and price and amount(sale) is not None and amount(price) is not None and amount(sale) >= amount(price):
        found.append(("sale price is not below the regular price", f"{sale} against {price}"))
    gtin = get("gtin")
    if gtin and not gtin_ok(gtin):
        found.append(("gtin has the wrong length or a wrong check digit", gtin))
    if "gtin" in header or "mpn" in header:
        if not gtin and not get("mpn"):
            found.append(("no gtin and no mpn", "needs source"))
    if "brand" in header and not get("brand"):
        found.append(("brand is missing", "needs source"))
    if get("condition") and get("condition").lower() not in CONDITION:
        found.append(("condition is not an allowed value", get("condition")))
    for key in ("link", "image_link"):
        if get(key) and not get(key).lower().startswith("https://"):
            found.append((f"{key} does not start with https", get(key)[:50]))
    if get("item_group_id") and not (get("color") or get("size")):
        found.append(("variant has an item group but no colour or size", get("item_group_id")))
    return found


def main():
    parser = argparse.ArgumentParser(description="Check a product feed before a Shopping or Performance Max campaign.")
    parser.add_argument("file")
    parser.add_argument("--top", type=int, default=15, help="most products to list in the detail table")
    args = parser.parse_args()

    header, products = load(args.file)
    seen_ids, by_check, by_product = set(), collections.OrderedDict(), []
    for product in products:
        found = check(product, header, seen_ids)
        if found:
            by_product.append((product.get("id") or "(no id)", product.get("title", "")[:45], found))
        for label, _ in found:
            by_check.setdefault(label, []).append(product.get("id") or "(no id)")

    absent = [c for c in ("brand", "gtin", "mpn", "google_product_category", "product_type", "custom_label_0") if c not in header]
    print("## Feed summary\n")
    print("| Measure | Value |")
    print("|---|---|")
    print(f"| Products read | {len(products)} |")
    print(f"| Products with at least one finding | {len(by_product)} |")
    print(f"| Products with none | {len(products) - len(by_product)} |")
    print(f"| Columns in the feed | {len(header)} |")
    print(f"| Useful columns the feed does not have | {', '.join(absent) if absent else 'none'} |")

    if not by_check:
        print("\nNo finding from the checks this script can make. It cannot see disapprovals, the live page or the image.")
        return
    print("\n## Findings by check\n")
    print("| Finding | Products | First ids |")
    print("|---|---|---|")
    for label, ids in sorted(by_check.items(), key=lambda kv: -len(kv[1])):
        print(f"| {label} | {len(ids)} | {', '.join(ids[:5])} |")

    print(f"\n## Products to fix first (up to {args.top}, most findings first)\n")
    print("| id | Title | Findings |")
    print("|---|---|---|")
    for pid, title, found in sorted(by_product, key=lambda p: -len(p[2]))[:args.top]:
        detail = ". ".join(f"{label} ({value})" for label, value in found)
        print(f"| {pid} | {title} | {detail} |")

    print("\nThis script reads the file only. It cannot see Merchant Center disapprovals, whether the price and stock")
    print("match the live page, or what the image shows. Check those in Merchant Center and on the page.")
    print("A missing value is marked needs source. Never fill it with a guess.")


if __name__ == "__main__":
    main()
