"""Work out what an advertiser can afford to pay, from their own numbers.

Standard library only. Prints Markdown. All percentages are given as whole numbers.

    Online shop    python ads_math.py --sale-value 120 --margin 55 --cpc 1.40 --page-rate 2.5
    Lead business  python ads_math.py --sale-value 2400 --margin 60 --close-rate 20 --cpc 6 --page-rate 8

    --sale-value    average order value, or revenue from one new customer
    --margin        gross margin percent after cost of goods and delivery
    --close-rate    percent of leads that become customers (leave out for online sales)
    --profit-share  percent of gross profit you accept to spend on ads (100 is break even)
    --cpc           current or expected cost per click
    --page-rate     percent of ad clicks that convert on the landing page
    --weekly-events conversions per week the platform should get to learn (default 50)
"""
import argparse


def money(x):
    return f"{x:,.2f}"


def main():
    parser = argparse.ArgumentParser(description="Break even and target numbers for paid ads.")
    parser.add_argument("--sale-value", type=float, required=True)
    parser.add_argument("--margin", type=float, required=True)
    parser.add_argument("--close-rate", type=float, default=100.0)
    parser.add_argument("--profit-share", type=float, default=100.0)
    parser.add_argument("--cpc", type=float)
    parser.add_argument("--page-rate", type=float)
    parser.add_argument("--weekly-events", type=float, default=50.0)
    args = parser.parse_args()

    for name in ("margin", "close_rate", "profit_share"):
        value = getattr(args, name)
        if not 0 < value <= 100:
            parser.error(f"--{name.replace('_', '-')} must be above 0 and at most 100")

    margin = args.margin / 100
    close = args.close_rate / 100
    share = args.profit_share / 100
    profit = args.sale_value * margin
    lead_business = args.close_rate < 100
    unit = "lead" if lead_business else "sale"
    breakeven = profit * close
    target = breakeven * share

    rows = [
        ("Gross profit per sale", money(profit)),
        ("Break even ROAS", f"{1 / margin:.2f}"),
        ("Break even cost per sale", money(profit)),
    ]
    if lead_business:
        rows.append(("Break even cost per lead", money(breakeven)))
    rows.append((f"Target cost per {unit} at {args.profit_share:.0f}% of profit", money(target)))
    rows.append((f"ROAS at that target", f"{args.sale_value * close / target:.2f}"))

    if args.page_rate:
        rows.append(("Highest cost per click the target allows", money(target * args.page_rate / 100)))
    if args.cpc:
        needed = args.cpc / target
        rows.append(("Page conversion rate needed at this cost per click", f"{100 * needed:.2f}%"))
        rows.append(("Clicks with no conversion before that rate is ruled out", f"{3 / needed:,.0f}"))
        rows.append(("Spend that many clicks cost", money(3 / needed * args.cpc)))
    weekly = args.weekly_events * target
    rows.append((f"Weekly budget for {args.weekly_events:.0f} conversions at target", money(weekly)))
    rows.append(("Daily budget for that", money(weekly / 7)))

    print("| Measure | Value |")
    print("|---|---|")
    for label, value in rows:
        print(f"| {label} | {value} |")
    print("\nMargin, close rate and page rate are the advertiser's own figures. Missing ones are not guessed.")
    print("The clicks row uses the rule of three. No conversions in that many clicks means the true rate is")
    print("very likely under the rate needed, so the spend is not paying back at this cost per click.")


if __name__ == "__main__":
    main()
