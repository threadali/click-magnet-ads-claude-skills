"""Turn a budget and honest ranges into a low, middle and high forecast for a paid ads plan.

Standard library only. Prints Markdown. This is arithmetic on your own ranges and not a prediction.

    python forecast.py --budget 3000 --cpc-low 1.20 --cpc-high 2.40 --rate-low 1.5 --rate-high 4
    python forecast.py --budget 3000 --cpc-low 4 --cpc-high 9 --rate-low 4 --rate-high 10 --target-cost 96 --unit lead

    --budget       the monthly budget for this channel
    --cpc-low      the lowest cost per click you expect, from a named source
    --cpc-high     the highest cost per click you expect
    --rate-low     the lowest percent of clicks you expect to convert
    --rate-high    the highest percent of clicks you expect to convert
    --target-cost  optional, the most you can pay for one conversion (from ads_math.py)
    --unit         what a conversion is called in the output (default sale)
"""
import argparse
import math


def main():
    parser = argparse.ArgumentParser(description="Low, middle and high forecast from a budget.")
    parser.add_argument("--budget", type=float, required=True)
    parser.add_argument("--cpc-low", type=float, required=True)
    parser.add_argument("--cpc-high", type=float, required=True)
    parser.add_argument("--rate-low", type=float, required=True)
    parser.add_argument("--rate-high", type=float, required=True)
    parser.add_argument("--target-cost", type=float)
    parser.add_argument("--unit", default="sale")
    args = parser.parse_args()
    if min(args.budget, args.cpc_low, args.rate_low) <= 0:
        parser.error("budget, cost per click and conversion rate must be above 0")
    if args.cpc_low > args.cpc_high or args.rate_low > args.rate_high:
        parser.error("each low value must not be above its high value")

    cpc_mid = math.sqrt(args.cpc_low * args.cpc_high)
    rate_mid = math.sqrt(args.rate_low * args.rate_high)
    cases = (
        ("Low (dear clicks, weak page)", args.cpc_high, args.rate_low),
        ("Middle", cpc_mid, rate_mid),
        ("High (cheap clicks, strong page)", args.cpc_low, args.rate_high),
    )
    unit = args.unit
    print(f"## Forecast for a monthly budget of {args.budget:,.2f}\n")
    head = ["Case", "Cost per click", "Conversion rate", "Clicks", f"{unit.capitalize()}s", f"Cost per {unit}"]
    if args.target_cost:
        head.append(f"Against a target of {args.target_cost:,.2f}")
    print("| " + " | ".join(head) + " |")
    print("|" + "---|" * len(head))
    under = 0
    for label, cpc, rate in cases:
        clicks = args.budget / cpc
        conversions = clicks * rate / 100
        cost = args.budget / conversions
        cells = [label, f"{cpc:,.2f}", f"{rate:.2f}%", f"{clicks:,.0f}", f"{conversions:,.1f}", f"{cost:,.2f}"]
        if args.target_cost:
            ok = cost <= args.target_cost
            under += ok
            cells.append("under target" if ok else "over target")
        print("| " + " | ".join(cells) + " |")

    if args.target_cost:
        needed = lambda cpc: 100 * cpc / args.target_cost
        print(f"\nTo meet the target the page must convert {needed(args.cpc_low):.2f}% of clicks at the cheapest click")
        print(f"and {needed(args.cpc_high):.2f}% at the dearest. Your range is {args.rate_low:g}% to {args.rate_high:g}%.")
        if under == 3:
            print("All three cases meet the target. The plan pays on these ranges.")
        elif under == 0:
            print("No case meets the target. On these ranges the channel does not pay yet.")
        else:
            print(f"{under} of 3 cases meet the target. The plan pays only if clicks and the page land on the good side of the ranges.")
    print("\nThe middle case uses the geometric middle of each range, which sits below the plain average when a range is wide.")
    print("The cases are sums on the ranges you gave. They are not a promise. Label each range with where it came from.")


if __name__ == "__main__":
    main()
