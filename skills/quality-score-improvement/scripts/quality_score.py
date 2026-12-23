"""Find where Quality Score costs the most, from a Google Ads keywords export.

Standard library only. Reads the file as data and prints Markdown.
It changes nothing in any ad account. Every row it prints is something to look at.

    python quality_score.py keywords.csv
    python quality_score.py keywords.csv --top 15

Export the keywords report as CSV with the columns Keyword, Campaign, Ad group, Impr.,
Clicks, Cost, Quality Score, Exp. CTR, Ad relevance and Landing page exp. Google's title
rows above the header and total rows below are skipped. A keyword with no score, shown
as two dashes, is counted apart and never treated as a low score.
"""
import argparse
import collections
import csv
import re
import sys

COLUMNS = {
    "keyword": ("keyword", "search keyword"),
    "campaign": ("campaign",),
    "group": ("ad group",),
    "impr": ("impr.", "impressions"),
    "clicks": ("clicks",),
    "cost": ("cost", "spend"),
    "qs": ("quality score",),
    "ctr": ("exp. ctr", "expected ctr", "expected clickthrough rate"),
    "rel": ("ad relevance",),
    "page": ("landing page exp.", "landing page experience"),
}
PARTS = (("ctr", "Expected click rate"), ("rel", "Ad relevance"), ("page", "Landing page experience"))
FIX = {
    "ctr": "Rewrite the ads for this theme so the headline answers the search, fill the assets, and check the match type is not pulling loose searches",
    "rel": "Split the ad group so each one holds one theme, and put that theme's words in the headlines",
    "page": "Send the keyword to a page about exactly this search, and fix speed and phone use on that page",
}


def number(cell):
    cleaned = re.sub(r"[^0-9.\-]", "", cell or "")
    if cleaned in ("", "-", "--", "."):
        return 0.0
    try:
        return float(cleaned)
    except ValueError:
        return 0.0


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
        header = [c.strip().lower() for c in row]
        if any(name in header for name in COLUMNS["keyword"]) and "quality score" in header:
            break
    else:
        sys.exit("No Keyword and Quality Score columns found. Add the Quality Score columns to the keywords report and export again.")
    index = {key: header.index(name) for key, names in COLUMNS.items() for name in names if name in header}
    if "cost" not in index:
        sys.exit("No cost column found. Add it to the report, since the fixes are ranked by cost.")
    keywords = []
    for row in rows[at + 1:]:
        if len(row) <= max(index.values()):
            continue
        word = row[index["keyword"]].strip()
        if not word or word.lower().startswith("total"):
            continue
        item = {"keyword": word}
        for key in ("campaign", "group"):
            item[key] = row[index[key]].strip() if key in index else ""
        for key in ("impr", "clicks", "cost"):
            item[key] = number(row[index[key]]) if key in index else 0.0
        score = row[index["qs"]].strip()
        item["qs"] = int(number(score)) if re.match(r"^\d+$", score) else None
        for key, _ in PARTS:
            item[key] = row[index[key]].strip().lower() if key in index else ""
        keywords.append(item)
    if not keywords:
        sys.exit("The file has a header but no keyword rows.")
    return keywords, index


def main():
    parser = argparse.ArgumentParser(description="Rank Quality Score fixes by the cost they touch.")
    parser.add_argument("file")
    parser.add_argument("--top", type=int, default=10)
    args = parser.parse_args()

    keywords, index = load(args.file)
    scored = [k for k in keywords if k["qs"] is not None]
    cost = sum(k["cost"] for k in keywords)
    scored_cost = sum(k["cost"] for k in scored)
    impr = sum(k["impr"] for k in scored)
    if not scored:
        sys.exit("No keyword in the file has a Quality Score. Google shows one only after enough exact searches.")

    print("## Quality Score summary\n")
    print("| Measure | Value |")
    print("|---|---|")
    print(f"| Keywords read | {len(keywords)} |")
    print(f"| Keywords with a score | {len(scored)} |")
    print(f"| Keywords with no score yet | {len(keywords) - len(scored)} |")
    print(f"| Cost | {cost:,.2f} |")
    print(f"| Share of cost on keywords with a score | {scored_cost / cost:.0%} |" if cost else "| Share of cost on keywords with a score | no cost |")
    if impr:
        print(f"| Average score weighted by impressions | {sum(k['qs'] * k['impr'] for k in scored) / impr:.1f} |")
    if scored_cost:
        print(f"| Average score weighted by cost | {sum(k['qs'] * k['cost'] for k in scored) / scored_cost:.1f} |")

    print("\n## Cost by score band\n")
    print("| Score | Keywords | Cost | Share of scored cost |")
    print("|---|---|---|---|")
    for label, low, high in (("1 to 4", 1, 4), ("5 to 6", 5, 6), ("7 to 10", 7, 10)):
        band = [k for k in scored if low <= k["qs"] <= high]
        band_cost = sum(k["cost"] for k in band)
        share = f"{band_cost / scored_cost:.0%}" if scored_cost else "none"
        print(f"| {label} | {len(band)} | {band_cost:,.2f} | {share} |")

    print("\n## Which part is below average, by cost\n")
    print("| Part | Keywords below average | Cost on them | Share of scored cost | What usually fixes it |")
    print("|---|---|---|---|---|")
    part_cost = {}
    for key, label in PARTS:
        if key not in index:
            print(f"| {label} | not in export | | | Add the column and export again |")
            continue
        low = [k for k in scored if k[key].startswith("below")]
        part_cost[key] = sum(k["cost"] for k in low)
        share = f"{part_cost[key] / scored_cost:.0%}" if scored_cost else "none"
        print(f"| {label} | {len(low)} | {part_cost[key]:,.2f} | {share} | {FIX[key]} |")

    groups = collections.defaultdict(lambda: {"cost": 0.0, "n": 0, "ctr": 0.0, "rel": 0.0, "page": 0.0})
    for k in scored:
        g = groups[(k["campaign"], k["group"])]
        g["cost"] += k["cost"]
        g["n"] += 1
        for key, _ in PARTS:
            if k[key].startswith("below"):
                g[key] += k["cost"]
    ranked = sorted(groups.items(), key=lambda kv: -max(kv[1]["ctr"], kv[1]["rel"], kv[1]["page"]))
    print(f"\n## Ad groups to fix first (up to {args.top}, by cost on a below average part)\n")
    print("| Campaign | Ad group | Keywords | Cost | Weakest part | Cost on it | Share of the ad group |")
    print("|---|---|---|---|---|---|---|")
    shown = 0
    for (campaign, group), g in ranked:
        key = max(("ctr", "rel", "page"), key=lambda p: g[p])
        if g[key] <= 0 or shown >= args.top:
            continue
        shown += 1
        label = dict(PARTS)[key]
        print(f"| {campaign} | {group} | {g['n']} | {g['cost']:,.2f} | {label} | {g[key]:,.2f} | {g[key] / g['cost']:.0%} |")
    if not shown:
        print("| none | | | | | | |")

    print(f"\n## Keywords to look at (up to {args.top}, score 6 or lower, most cost first)\n")
    print("| Keyword | Ad group | Score | Cost | Clicks | Below average on |")
    print("|---|---|---|---|---|---|")
    low_keywords = sorted((k for k in scored if k["qs"] <= 6), key=lambda k: -k["cost"])[:args.top]
    for k in low_keywords:
        weak = ", ".join(label.lower() for key, label in PARTS if k[key].startswith("below")) or "nothing, all parts average"
        print(f"| {k['keyword']} | {k['group']} | {k['qs']} | {k['cost']:,.2f} | {k['clicks']:,.0f} | {weak} |")
    if not low_keywords:
        print("| none | | | | | |")

    print("\nQuality Score is Google's own rating of exact searches for a keyword. It is a pointer to a problem")
    print("and not a goal. A keyword with a low score that sells under the target cost is left alone.")
    print("Costs in the part table overlap when one keyword is below average on two parts. Do not add them up.")


if __name__ == "__main__":
    main()
