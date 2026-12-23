"""Place this week inside the range of the weeks before it, so a wobble is not called a trend.

Standard library only. Reads the file as data and prints Markdown.
It changes nothing in any ad account.

    python weekly_range.py weeks.csv
    python weekly_range.py weeks.csv --target-cpa 50 --weeks 8

The file has one row per week (or per day or month), oldest first, with a period column and
cost, clicks, impressions and conversions. A conversion value column is used when it is there.
The last row is the period being checked. The rows before it are its history.
"""
import argparse
import csv
import re
import statistics
import sys

EDGE = 0.02  # a value within 2% of the edge of the range still counts as inside it
COLUMNS = {
    "period": ("week", "period", "date", "day", "month"),
    "cost": ("cost", "spend", "amount spent"),
    "clicks": ("clicks", "link clicks"),
    "impr": ("impressions", "impr."),
    "conv": ("conversions", "conv.", "results", "purchases", "leads"),
    "value": ("conv. value", "conversion value", "purchase value", "revenue"),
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
        header = [re.sub(r"\s*\(.*?\)\s*$", "", c.strip().lower()) for c in row]
        index = {key: header.index(name) for key, names in COLUMNS.items() for name in names if name in header}
        if "period" in index and "cost" in index:
            break
    else:
        sys.exit("No period and cost columns found. One row per week with week, cost, clicks, impressions, conversions.")
    periods = []
    for row in rows[at + 1:]:
        if len(row) <= max(index.values()) or not row[index["period"]].strip():
            continue
        if row[index["period"]].strip().lower().startswith("total"):
            continue
        periods.append({key: (row[i].strip() if key == "period" else number(row[i])) for key, i in index.items()})
    return periods, index


def ratio(top, bottom):
    return top / bottom if bottom else None


def measures(p):
    return {
        "Spend": p.get("cost"),
        "Clicks": p.get("clicks"),
        "Cost per click": ratio(p.get("cost", 0), p.get("clicks", 0)),
        "Click rate": ratio(p.get("clicks", 0), p.get("impr", 0)),
        "Conversions": p.get("conv"),
        "Conversion rate": ratio(p.get("conv", 0), p.get("clicks", 0)),
        "Cost per conversion": ratio(p.get("cost", 0), p.get("conv", 0)),
        "Return on ad spend": ratio(p.get("value", 0), p.get("cost", 0)) if "value" in p else None,
    }


def show(label, value):
    if value is None:
        return "none"
    if label in ("Click rate", "Conversion rate"):
        return f"{value:.2%}"
    if label in ("Clicks", "Conversions"):
        return f"{value:,.0f}" if value == int(value) else f"{value:,.1f}"
    return f"{value:,.2f}"


def main():
    parser = argparse.ArgumentParser(description="Place this period inside the range of the periods before it.")
    parser.add_argument("file")
    parser.add_argument("--weeks", type=int, default=8, help="how many earlier periods make the range (default 8)")
    parser.add_argument("--target-cpa", type=float)
    args = parser.parse_args()

    periods, index = load(args.file)
    if len(periods) < 4:
        sys.exit("Fewer than four periods in the file. That is too little history to call anything a movement.")
    now, history = periods[-1], periods[:-1][-args.weeks:]
    current, before = measures(now), measures(history[-1])
    past = [measures(p) for p in history]

    print(f"## {now['period']} against the {len(history)} periods before it\n")
    print("| Measure | This period | Period before | Change | Lowest | Middle | Highest | Reading |")
    print("|---|---|---|---|---|---|---|---|")
    outside = []
    for label, value in current.items():
        values = [m[label] for m in past if m[label] is not None]
        if value is None and not values:
            continue
        if value is None or len(values) < 3:
            print(f"| {label} | {show(label, value)} | {show(label, before[label])} | | | | | not enough data |")
            continue
        low, mid, high = min(values), statistics.median(values), max(values)
        prev = before[label]
        change = f"{(value - prev) / prev:+.0%}" if prev else ""
        change = "0%" if change in ("+0%", "-0%") else change
        reading = "inside the range"
        if value > high * (1 + EDGE):
            reading = "above the range"
        elif value < low * (1 - EDGE):
            reading = "below the range"
        if reading != "inside the range":
            outside.append(f"{label} ({reading.split()[0]})")
        print(f"| {label} | {show(label, value)} | {show(label, prev)} | {change} | {show(label, low)} | {show(label, mid)} | {show(label, high)} | {reading} |")

    print()
    if outside:
        print("Outside the range of the earlier periods are " + ", ".join(outside) + ".")
        print("Match each one to the change history before naming a cause.")
    else:
        print("Every measure sits inside the range of the earlier periods. On these numbers the call is Hold")
        print("unless a fault is seen elsewhere, such as a broken form or a disapproved ad.")

    if args.target_cpa and current["Cost per click"]:
        needed = current["Cost per click"] / args.target_cpa
        print(f"\nAt this cost per click the page has to convert {needed:.2%} of clicks to meet a target of {args.target_cpa:,.2f}.")
        print(f"No conversion in {3 / needed:,.0f} clicks would rule that rate out. This period had {show('Clicks', now.get('clicks'))} clicks.")

    print("\nThe most recent days undercount when sales arrive after the click. A range from a few periods is a")
    print("guide to what is normal for this account. It is not a statistical test. A value within 2% of the")
    print("edge of the range counts as inside it.")


if __name__ == "__main__":
    main()
