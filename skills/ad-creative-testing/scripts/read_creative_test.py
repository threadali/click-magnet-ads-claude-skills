"""Give every ad in a creative test one call from an ad level export.

Standard library only. Reads the file as data and prints Markdown.
It changes nothing in any ad account. Every call it prints is a recommendation to review.

    python read_creative_test.py ads.csv --target-cost 30
    python read_creative_test.py ads.csv --target-cost 30 --fair-multiple 3 --test-budget 900

    --target-cost    the most the business wants to pay for one result
    --fair-multiple  how many times the target cost an ad must spend before no result means much (default 2.5)
    --near           percent over target that still counts as near the target (default 30)
    --test-budget    optional, the money set aside for testing, to show how many concepts it can feed

The export needs an ad name, the amount spent and results. Impressions, link clicks and
frequency are used when they are there. Column names from Meta Ads Manager are recognised,
and so are plain names such as Ad, Spend, Results, Impressions, Clicks, Frequency.
"""
import argparse
import csv
import re
import statistics
import sys

COLUMNS = {
    "ad": ("ad name", "ad", "creative", "ad creative"),
    "spend": ("amount spent", "spend", "cost"),
    "results": ("results", "purchases", "leads", "conversions"),
    "impr": ("impressions", "impr."),
    "clicks": ("link clicks", "clicks", "clicks (all)"),
    "freq": ("frequency",),
}


def number(cell):
    cleaned = re.sub(r"[^0-9.\-]", "", cell or "")
    if cleaned in ("", "-", "--", "."):
        return 0.0
    try:
        return float(cleaned)
    except ValueError:
        return 0.0


def find_columns(header):
    """Match a header row to the columns we need. 'Amount spent (USD)' counts as 'amount spent'."""
    index = {}
    cleaned = [re.sub(r"\s*\(.*?\)\s*$", "", cell.strip().lower()) for cell in header]
    for key, names in COLUMNS.items():
        for name in names:
            if name in cleaned:
                index[key] = cleaned.index(name)
                break
    return index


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
    for at, row in enumerate(rows):
        index = find_columns(row)
        if "ad" in index and "spend" in index:
            break
    else:
        sys.exit("No ad name and amount spent columns found. Export the ads table as CSV, broken down by ad.")
    if "results" not in index:
        sys.exit("No results column found. Stop here. An ad is never called on clicks alone.")
    ads = {}
    for row in rows[at + 1:]:
        if len(row) <= max(index.values()):
            continue
        name = row[index["ad"]].strip()
        if not name or name.lower().startswith("total"):
            continue
        ad = ads.setdefault(name, {"ad": name, "spend": 0.0, "results": 0.0, "impr": 0.0, "clicks": 0.0, "freq": []})
        for key in ("spend", "results", "impr", "clicks"):
            if key in index:
                ad[key] += number(row[index[key]])
        if "freq" in index and number(row[index["freq"]]):
            ad["freq"].append(number(row[index["freq"]]))
    if not ads:
        sys.exit("The file has a header but no ad rows.")
    return list(ads.values()), index


def call(ad, target, fair, near, strong_rate):
    spend, results = ad["spend"], ad["results"]
    cost = spend / results if results else None
    rate = ad["clicks"] / ad["impr"] if ad["impr"] else None
    strong = rate is not None and strong_rate is not None and rate >= strong_rate
    if spend < fair:
        if cost is not None and cost <= target and results >= 3:
            return "Too early", f"Under target so far, but only {spend / fair:.0%} of fair spend. Keep it running"
        return "Too early", f"Has spent {spend / fair:.0%} of the fair spend. Do not judge it yet"
    if cost is not None and cost <= target:
        return "Keep", "Beats the target cost at fair spend. Move it to the main campaign"
    if cost is not None and cost <= target * (1 + near / 100):
        extra = " and the click rate is strong" if strong else ""
        return "Iterate", f"Within {near:.0f}% of the target{extra}. Make a variation of it"
    if strong:
        return "Stop", "Well over the target at fair spend. The click rate is strong, so reuse the hook on a new body"
    if cost is None:
        return "Stop", "Reached fair spend with no result and no strong early sign"
    return "Stop", "Well over the target at fair spend with no strong early sign"


def main():
    parser = argparse.ArgumentParser(description="One call per ad in a creative test.")
    parser.add_argument("file")
    parser.add_argument("--target-cost", type=float, required=True)
    parser.add_argument("--fair-multiple", type=float, default=2.5)
    parser.add_argument("--near", type=float, default=30.0)
    parser.add_argument("--test-budget", type=float)
    args = parser.parse_args()
    if args.target_cost <= 0 or args.fair_multiple <= 0:
        parser.error("--target-cost and --fair-multiple must be above 0")

    ads, index = load(args.file)
    fair = args.target_cost * args.fair_multiple
    rates = [a["clicks"] / a["impr"] for a in ads if a["impr"] and "clicks" in index]
    strong_rate = statistics.median(rates) * 1.25 if len(rates) >= 3 else None
    spend = sum(a["spend"] for a in ads)
    results = sum(a["results"] for a in ads)

    print("## Creative test summary\n")
    print("| Measure | Value |")
    print("|---|---|")
    print(f"| Ads read | {len(ads)} |")
    print(f"| Spend | {spend:,.2f} |")
    print(f"| Results | {results:,.0f} |")
    print(f"| Cost per result across all ads | {spend / results:,.2f} |" if results else "| Cost per result across all ads | no results |")
    print(f"| Target cost per result | {args.target_cost:,.2f} |")
    print(f"| Fair spend per ad before a verdict | {fair:,.2f} ({args.fair_multiple:g} times the target) |")
    if strong_rate is not None:
        print(f"| Click rate that counts as a strong early sign | {strong_rate:.2%} (a quarter above the median ad) |")
    else:
        print("| Click rate that counts as a strong early sign | not used, fewer than three ads have impressions and clicks |")
    if args.test_budget:
        print(f"| Concepts the test budget of {args.test_budget:,.2f} can feed at once | {int(args.test_budget // fair)} |")

    order = {"Keep": 0, "Iterate": 1, "Stop": 2, "Too early": 3}
    rows = []
    for ad in ads:
        verdict, reason = call(ad, args.target_cost, fair, args.near, strong_rate)
        rows.append((order[verdict], -ad["spend"], ad, verdict, reason))
    rows.sort(key=lambda r: (r[0], r[1]))

    print("\n## One call per ad\n")
    print("| Ad | Spend | Results | Cost per result | Click rate | Frequency | Call | Reason |")
    print("|---|---|---|---|---|---|---|---|")
    for _, _, ad, verdict, reason in rows:
        cost = f"{ad['spend'] / ad['results']:,.2f}" if ad["results"] else "none"
        rate = f"{ad['clicks'] / ad['impr']:.2%}" if ad["impr"] and "clicks" in index else "not in export"
        freq = f"{max(ad['freq']):.1f}" if ad["freq"] else "not in export"
        print(f"| {ad['ad']} | {ad['spend']:,.2f} | {ad['results']:,.0f} | {cost} | {rate} | {freq} | {verdict} | {reason} |")

    counts = {v: sum(1 for r in rows if r[3] == v) for v in order}
    print("\n" + ", ".join(f"{v} {counts[v]}" for v in order) + ".")
    print("\nThe calls use the platform's own count of results. Compare the winners with the business's own")
    print("orders or leads before anything is scaled. Sales that arrive days after the click are not all in yet,")
    print("so end the export before the most recent days. Nothing is paused or raised without approval.")


if __name__ == "__main__":
    main()
