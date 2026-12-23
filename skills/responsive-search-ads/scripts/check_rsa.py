"""Check a responsive search ad draft against Google Ads length and count limits.

Standard library only. Reads a plain text draft and prints Markdown.

    python check_rsa.py draft.txt
    python check_rsa.py draft.txt --keyword "standing desk"

Draft format, one item per line under each label:

    headlines
    Electric Standing Desks
    Free Delivery In 3 Days [pin 1]
    descriptions
    Dual motor desks with a 10 year frame warranty. Order today.
    paths
    standing-desks
    electric

Exit code 0 means no limit is broken. Warnings do not change the exit code.
"""
import argparse
import re
import sys

LIMITS = {"headlines": 30, "descriptions": 90, "paths": 15}
COUNTS = {"headlines": (3, 15), "descriptions": (2, 4), "paths": (0, 2)}


def shown_length(text):
    """Length as Google counts it. A keyword insertion counts as its default text."""
    return len(re.sub(r"\{[A-Za-z]+:([^}]*)\}", r"\1", text))


def encoding_of(path):
    """Ad platforms export some files as UTF-16, so check the first two bytes."""
    with open(path, "rb") as handle:
        return "utf-16" if handle.read(2) in (b"\xff\xfe", b"\xfe\xff") else "utf-8-sig"


def parse(path):
    items = {key: [] for key in LIMITS}
    section = None
    with open(path, encoding=encoding_of(path)) as handle:
        for raw in handle:
            line = raw.strip()
            if not line or line.startswith("#"):
                continue
            label = line.rstrip(":").lower()
            if label in items:
                section = label
                continue
            if section is None:
                continue
            pin = re.search(r"\s*\[pin\s*(\d)\]\s*$", line, re.I)
            if pin:
                line = line[:pin.start()].strip()
            items[section].append((line, pin.group(1) if pin else ""))
    return items


def main():
    parser = argparse.ArgumentParser(description="Check a responsive search ad draft.")
    parser.add_argument("draft")
    parser.add_argument("--keyword", help="main keyword that some headlines should contain")
    args = parser.parse_args()

    items = parse(args.draft)
    errors, warnings = [], []

    for kind, rows in items.items():
        low, high = COUNTS[kind]
        if not rows and kind == "paths":
            continue
        print(f"## {kind.capitalize()} ({len(rows)} of {high})\n")
        print("| # | Text | Length | Limit | Pin | Result |")
        print("|---|---|---|---|---|---|")
        for n, (text, pin) in enumerate(rows, 1):
            length = shown_length(text)
            ok = length <= LIMITS[kind]
            if not ok:
                errors.append(f"{kind[:-1]} {n} is {length - LIMITS[kind]} over the {LIMITS[kind]} character limit")
            print(f"| {n} | {text} | {length} | {LIMITS[kind]} | {pin or ''} | {'ok' if ok else 'TOO LONG'} |")
        print()
        if len(rows) < low:
            errors.append(f"{len(rows)} {kind}, Google needs at least {low}")
        if len(rows) > high:
            errors.append(f"{len(rows)} {kind}, Google allows {high} at most")
        if kind != "paths" and low <= len(rows) < high:
            warnings.append(f"{len(rows)} of {high} {kind} used. Empty slots give Google less to test")
        seen = {}
        for n, (text, _) in enumerate(rows, 1):
            key = re.sub(r"[^a-z0-9]", "", text.lower())
            if key in seen:
                errors.append(f"{kind[:-1]} {n} repeats {kind[:-1]} {seen[key]}")
            seen[key] = n

    heads = [text for text, _ in items["headlines"]]
    for n, text in enumerate(heads, 1):
        if "!" in text:
            errors.append(f"headline {n} has an exclamation mark, which Google does not allow in headlines")
        words = re.findall(r"[A-Za-z]{4,}", text)
        if any(word.isupper() for word in words):
            warnings.append(f"headline {n} has a word in capitals, which can be disapproved")
    for n, (text, _) in enumerate(items["descriptions"], 1):
        if text.count("!") > 1:
            errors.append(f"description {n} has more than one exclamation mark")

    starts = {}
    for n, text in enumerate(heads, 1):
        start = " ".join(text.lower().split()[:2])
        starts.setdefault(start, []).append(n)
    for start, where in starts.items():
        if len(where) >= 3:
            warnings.append(f"headlines {', '.join(map(str, where))} all start with '{start}'. Vary the openings")

    pins = [pin for _, pin in items["headlines"] if pin]
    if len(pins) > 3:
        warnings.append(f"{len(pins)} headlines are pinned. Heavy pinning limits what Google can test")

    if args.keyword:
        hits = sum(1 for text in heads if args.keyword.lower() in text.lower())
        if hits == 0:
            warnings.append(f"no headline contains '{args.keyword}'")
        elif heads and hits > len(heads) / 2:
            warnings.append(f"{hits} of {len(heads)} headlines contain '{args.keyword}'. Leave room for benefits, proof and offers")

    print("## Result\n")
    if errors:
        print(f"FAILED with {len(errors)} problem(s)")
        for e in errors:
            print(" -", e)
    else:
        print("OK, no limit is broken")
    if warnings:
        print(f"\n{len(warnings)} thing(s) to look at")
        for w in warnings:
            print(" -", w)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
