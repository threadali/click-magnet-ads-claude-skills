"""Mine a Google Ads search terms export for waste, negatives and new keywords.

Standard library only. Reads the file as data and prints Markdown.
It changes nothing in any ad account. Every list it prints is a draft to review.

    python mine_search_terms.py export.csv --target-cpa 40
    python mine_search_terms.py export.csv --min-cost 25 --total-clicks 4200 --top 15

The export may keep Google's title rows above the header and its total rows below.
"""
import argparse
import collections
import csv
import re
import sys

COLUMNS = {
    "term": ("search term", "search terms", "query"),
    "clicks": ("clicks",),
    "cost": ("cost", "spend", "amount spent"),
    "conv": ("conversions", "conv.", "all conv."),
    "value": ("conv. value", "conversion value", "all conv. value"),
    "status": ("added/excluded",),
}
STOPWORDS = set("a an and are at best buy by for from in is me my near of on or the to vs with".split())


def number(cell):
    """Turn '1,234.50', '$12.00', '--' or '' into a float."""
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
    header_at = None
    for i, row in enumerate(rows):
        if any(cell.strip().lower() in COLUMNS["term"] for cell in row):
            header_at = i
            break
    if header_at is None:
        sys.exit("No 'Search term' column found. Export the search terms report as CSV and try again.")
    header = [cell.strip().lower() for cell in rows[header_at]]
    index = {}
    for key, names in COLUMNS.items():
        for name in names:
            if name in header:
                index[key] = header.index(name)
                break
    for needed in ("clicks", "cost"):
        if needed not in index:
            sys.exit(f"No '{needed}' column found. Add it to the report and export again.")
    if "conv" not in index:
        sys.exit("No conversions column found. Stop here. Never add negatives from clicks alone.")
    terms = []
    for row in rows[header_at + 1:]:
        if len(row) <= max(index.values()):
            continue
        term = row[index["term"]].strip().lower()
        if not term or term.startswith("total") or term == "--":
            continue
        terms.append({
            "term": term,
            "clicks": number(row[index["clicks"]]),
            "cost": number(row[index["cost"]]),
            "conv": number(row[index["conv"]]),
            "value": number(row[index["value"]]) if "value" in index else 0.0,
            "status": row[index["status"]].strip() if "status" in index else "",
        })
    return terms


def table(headers, rows):
    out = ["| " + " | ".join(headers) + " |", "|" + "---|" * len(headers)]
    out += ["| " + " | ".join(str(cell) for cell in row) + " |" for row in rows]
    return "\n".join(out)


def money(x):
    return f"{x:,.2f}"


def main():
    parser = argparse.ArgumentParser(description="Search terms report to add, negate and leave alone lists.")
    parser.add_argument("csv_path")
    parser.add_argument("--target-cpa", type=float, help="most you can pay for one conversion")
    parser.add_argument("--min-cost", type=float, help="cost a term must reach before zero conversions counts")
    parser.add_argument("--total-clicks", type=float, help="all clicks for the same campaigns and dates")
    parser.add_argument("--top", type=int, default=20, help="rows per table")
    args = parser.parse_args()

    terms = load(args.csv_path)
    if not terms:
        sys.exit("The file has a header and no search terms.")
    clicks = sum(t["clicks"] for t in terms)
    cost = sum(t["cost"] for t in terms)
    conv = sum(t["conv"] for t in terms)

    if args.min_cost:
        floor, floor_from = args.min_cost, "the cost floor you gave"
    elif args.target_cpa:
        floor, floor_from = args.target_cpa, "your target cost per conversion"
    elif conv > 0:
        floor, floor_from = 2 * cost / conv, "twice the average cost per conversion in this file"
    else:
        sys.exit("No conversions in the file and no --target-cpa or --min-cost given. Nothing can be judged.")

    print("## Search terms summary\n")
    summary = [
        ("Search terms read", f"{len(terms):,}"),
        ("Clicks", f"{clicks:,.0f}"),
        ("Cost", money(cost)),
        ("Conversions", f"{conv:,.1f}"),
        ("Cost per conversion", money(cost / conv) if conv else "no conversions"),
        ("Cost floor for a verdict", f"{money(floor)} ({floor_from})"),
    ]
    if args.total_clicks:
        share = 100 * clicks / args.total_clicks if args.total_clicks else 0
        summary.append(("Clicks with a visible search term", f"{share:.0f}% of {args.total_clicks:,.0f}"))
    else:
        summary.append(("Clicks with a visible search term", "not checked (pass --total-clicks)"))
    print(table(["Measure", "Value"], summary))

    winners = sorted((t for t in terms if t["conv"] > 0), key=lambda t: (-t["conv"], t["cost"]))
    print("\n## Converting terms to review as keywords\n")
    if winners:
        print(table(
            ["Search term", "Clicks", "Cost", "Conversions", "Cost per conversion", "Status in export"],
            [(t["term"], f"{t['clicks']:.0f}", money(t["cost"]), f"{t['conv']:.1f}",
              money(t["cost"] / t["conv"]), t["status"] or "not given") for t in winners[:args.top]],
        ))
    else:
        print("None.")

    losers = sorted((t for t in terms if t["conv"] == 0 and t["cost"] >= floor), key=lambda t: -t["cost"])
    print("\n## Single terms over the floor with no conversions\n")
    if losers:
        print(table(["Search term", "Clicks", "Cost"],
                    [(t["term"], f"{t['clicks']:.0f}", money(t["cost"])) for t in losers[:args.top]]))
    else:
        print("None. No single term has spent enough to judge.")

    grams = collections.defaultdict(lambda: {"queries": 0, "clicks": 0.0, "cost": 0.0, "conv": 0.0, "waste": 0.0})
    for t in terms:
        words = t["term"].split()
        seen = {" ".join(words[i:i + n]) for n in (1, 2, 3) for i in range(len(words) - n + 1)}
        for gram in seen:  # a set, so one query counts once per word group
            g = grams[gram]
            g["queries"] += 1
            g["clicks"] += t["clicks"]
            g["cost"] += t["cost"]
            g["conv"] += t["conv"]
            if t["conv"] == 0:
                g["waste"] += t["cost"]

    def shortest_only(pairs):
        """Drop a longer word group when a shorter one inside it covers the same search terms."""
        kept = []
        for gram, data in sorted(pairs, key=lambda item: len(item[0].split())):
            padded = f" {gram} "
            if any(f" {g} " in padded and d["queries"] == data["queries"] and d["cost"] == data["cost"] for g, d in kept):
                continue
            kept.append((gram, data))
        return sorted(kept, key=lambda item: -item[1]["cost"])

    never = [(g, d) for g, d in grams.items() if d["conv"] == 0 and d["queries"] >= 2]
    clean = shortest_only((g, d) for g, d in never if d["cost"] >= floor / 2)
    print("\n## Word groups that never converted (negative keyword candidates)\n")
    if clean:
        print(table(["Word group", "Search terms", "Clicks", "Cost", "Conversions in any term with it"],
                    [(g, d["queries"], f"{d['clicks']:.0f}", money(d["cost"]), "0") for g, d in clean[:args.top]]))
        print("\nCosts overlap between rows when one search term holds two word groups. Do not add them up.")
    else:
        print("None over half the floor in two or more search terms.")

    small = shortest_only((g, d) for g, d in never if d["cost"] < floor / 2)
    print("\n## Word groups under the floor (too little spend to judge, decide on intent alone)\n")
    if small:
        print(table(["Word group", "Search terms", "Clicks", "Cost"],
                    [(g, d["queries"], f"{d['clicks']:.0f}", money(d["cost"])) for g, d in small[:10]]))
    else:
        print("None.")

    common = {g for g, d in grams.items() if d["queries"] > len(terms) / 2} | STOPWORDS
    risky = shortest_only((g, d) for g, d in grams.items()
                          if d["conv"] > 0 and d["waste"] >= floor and d["queries"] >= 2
                          and not all(word in common for word in g.split()))
    risky = sorted(risky, key=lambda item: -item[1]["waste"])
    print("\n## Word groups to leave alone (they waste money and also convert)\n")
    if risky:
        print(table(["Word group", "Search terms", "Cost in terms with no conversion", "Conversions in other terms"],
                    [(g, d["queries"], money(d["waste"]), f"{d['conv']:.1f}") for g, d in risky[:10]]))
        print("\nA negative on any of these would block buyers. Look at the single terms instead.")
    else:
        print("None.")

    print("\nEvery row is a draft. Check each negative against the converting terms and get approval before adding it.")


if __name__ == "__main__":
    main()
