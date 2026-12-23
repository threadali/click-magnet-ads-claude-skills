"""Check whether ad spend is on pace for the month, and what daily budget finishes it on budget.

Standard library only. Prints Markdown. It changes nothing in any ad account.

    One campaign or a whole account
        python pacing.py --budget 6000 --spent 3150 --day 12 --days 30
        python pacing.py --budget 6000 --spent 3150 --day 12 --days 30 --daily-budget 200

    Several campaigns from a file
        python pacing.py --file pacing.csv --day 12 --days 30

    --budget        the money agreed for the whole month
    --spent         spend so far this month, up to the end of yesterday
    --day           how many days of the month are finished
    --days          how many days the month has
    --daily-budget  optional, the daily budget set in the platform today
    --tolerance     percent either side of even pace that still counts as on pace (default 10)

The file has one row per campaign with the columns Campaign, Monthly budget, Spend to date
and, if you have it, Daily budget.
"""
import argparse
import csv
import re
import sys


def number(cell):
    cleaned = re.sub(r"[^0-9.\-]", "", cell or "")
    try:
        return float(cleaned)
    except ValueError:
        return 0.0


def encoding_of(path):
    """Ad platforms export some files as UTF-16, so check the first two bytes."""
    with open(path, "rb") as handle:
        return "utf-16" if handle.read(2) in (b"\xff\xfe", b"\xfe\xff") else "utf-8-sig"


def read_file(path):
    names = {"campaign": ("campaign", "name"), "budget": ("monthly budget", "budget"),
             "spent": ("spend to date", "spent", "cost", "spend"), "daily": ("daily budget", "current daily budget")}
    with open(path, encoding=encoding_of(path), newline="") as handle:
        sample = handle.read(4096)
        handle.seek(0)
        delimiter = "\t" if sample.count("\t") > sample.count(",") else ","
        rows = list(csv.reader(handle, delimiter=delimiter))
    header = [c.strip().lower() for c in rows[0]]
    index = {key: header.index(n) for key, options in names.items() for n in options if n in header}
    for needed in ("campaign", "budget", "spent"):
        if needed not in index:
            sys.exit("The file needs the columns Campaign, Monthly budget and Spend to date.")
    out = []
    for row in rows[1:]:
        if len(row) <= max(index.values()) or not row[index["campaign"]].strip():
            continue
        daily = number(row[index["daily"]]) if "daily" in index else None
        out.append((row[index["campaign"]].strip(), number(row[index["budget"]]), number(row[index["spent"]]), daily or None))
    return out


def line(name, budget, spent, daily, day, days, tolerance):
    left = days - day
    expected = budget * day / days
    pace = spent / expected if expected else 0
    run_rate = spent / day
    projected = spent + run_rate * left
    remaining = budget - spent
    needed = remaining / left if left else 0
    if pace > 1 + tolerance / 100:
        status = "Over pace"
    elif pace < 1 - tolerance / 100:
        status = "Under pace"
    else:
        status = "On pace"
    if remaining <= 0:
        status, needed = "Budget already spent", 0
    cells = [name, f"{budget:,.2f}", f"{spent:,.2f}", f"{expected:,.2f}", f"{pace:.0%}", f"{run_rate:,.2f}",
             f"{projected:,.2f}", f"{projected - budget:+,.2f}", f"{needed:,.2f}"]
    if daily is not None:
        cells.append(f"{daily:,.2f}")
        cells.append(f"{spent + daily * left:,.2f}")
    cells.append(status)
    return cells, status, projected


def main():
    parser = argparse.ArgumentParser(description="Month to date budget pacing.")
    parser.add_argument("--file")
    parser.add_argument("--budget", type=float)
    parser.add_argument("--spent", type=float)
    parser.add_argument("--daily-budget", type=float)
    parser.add_argument("--day", type=int, required=True)
    parser.add_argument("--days", type=int, required=True)
    parser.add_argument("--tolerance", type=float, default=10.0)
    args = parser.parse_args()
    if not 0 < args.day <= args.days:
        parser.error("--day must be at least 1 and no more than --days")
    if args.file:
        campaigns = read_file(args.file)
    elif args.budget is not None and args.spent is not None:
        campaigns = [("Account", args.budget, args.spent, args.daily_budget)]
    else:
        parser.error("give --file, or both --budget and --spent")

    has_daily = any(c[3] is not None for c in campaigns)
    head = ["Campaign", "Monthly budget", "Spent", "Even pace by now", "Pace", "Spend per day so far",
            "Month end at this rate", "Against budget", "Daily spend needed from here"]
    if has_daily:
        head += ["Daily budget set now", "Month end at the set budget"]
    head.append("Status")
    print(f"## Budget pacing after day {args.day} of {args.days}\n")
    print("| " + " | ".join(head) + " |")
    print("|" + "---|" * len(head))
    total_budget = total_spent = total_projected = 0.0
    for name, budget, spent, daily in campaigns:
        cells, _, projected = line(name, budget, spent, daily if has_daily else None, args.day, args.days, args.tolerance)
        if has_daily and daily is None:
            cells[-1:-1] = ["not given", "not given"]
        print("| " + " | ".join(cells) + " |")
        total_budget, total_spent, total_projected = total_budget + budget, total_spent + spent, total_projected + projected
    if len(campaigns) > 1:
        cells, _, _ = line("All campaigns", total_budget, total_spent, None, args.day, args.days, args.tolerance)
        if has_daily:
            cells[-1:-1] = ["", ""]
        print("| " + " | ".join(cells) + " |")

    print(f"\nOn pace means within {args.tolerance:g}% of an even spread across the month. An even spread is a plain")
    print("yardstick. A business with busy and quiet weeks should pace against its own pattern from earlier months.")
    print("Pace says nothing about whether the spend is earning. Read cost per conversion before moving money")
    print("toward a campaign that is under pace or away from one that is over.")


if __name__ == "__main__":
    main()
