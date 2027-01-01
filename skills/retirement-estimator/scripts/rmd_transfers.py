#!/usr/bin/env python3
"""Write the RMD transfers for a plan file (rmd.md, "model the RMDs as transfers").

python3 rmd_transfers.py --from ira --to rmdsav --birth-year 1956 --return 5.5 --tax 12 \
    --begin 2027-01-01 --end 2058-12-31

--begin is the scenario's begin. Its day (1 to 28) is the day of every transfer: a plan that starts on
February 15 gets RMD transfers from January 15 of each year.

Prints a JSON list: one monthly transfer per year of age, to paste into "transfers" in the right place
(before the account's own transfers). --return is the account's returnPercentPerYear. Uses the IRS Uniform Lifetime Table
(Publication 590-B, Appendix B, Table III).
"""
import argparse
import json
import sys
from datetime import date

FACTORS = dict(zip(range(73, 121), [
    26.5, 25.5, 24.6, 23.7, 22.9, 22.0, 21.1, 20.2, 19.4, 18.5, 17.7, 16.8, 16.0, 15.2, 14.4, 13.7, 12.9, 12.2, 11.5, 10.8,
    10.1, 9.5, 8.9, 8.4, 7.8, 7.3, 6.8, 6.4, 6.0, 5.6, 5.2, 4.9, 4.6, 4.3, 4.1, 3.9, 3.7, 3.5, 3.4, 3.3, 3.1, 3.0, 2.9,
    2.8, 2.7, 2.5, 2.3, 2.0]))


def monthly_percent(factor, yearly_return):
    """The percent that, taken once in each of 12 months with growth after each, adds up to balance / factor."""
    growth = (1 + yearly_return / 100) ** (1 / 12)
    low, high = 0.0, 1.0
    for _ in range(100):
        p = (low + high) / 2
        left, taken = 1.0, 0.0
        for _ in range(12):
            out = left * p
            taken, left = taken + out, (left - out) * growth
        low, high = (p, high) if taken * factor < 1 else (low, p)
    return round(p * 100, 4)


def start_age(birth_year):
    return 75 if birth_year >= 1960 else 73


def transfers(source, to, birth_year, yearly_return, tax, begin, end, label="RMD"):
    out = []
    for year in range(max(begin.year, birth_year + start_age(birth_year)), end.year + 1):
        age = year - birth_year
        first, last = max(begin, date(year, 1, begin.day)), min(end, date(year, 12, 31))
        if last <= first:
            continue
        t = {"from": source, "to": to, "name": f"{label} {age}",
             "percent": monthly_percent(FACTORS[min(age, 120)], yearly_return), "every": "month"}
        if tax:
            t.update(taxPercent=tax, taxMode="subtract")
        t.update(begin=str(first), end=str(last))
        out.append(t)
    return out


def main():
    a = argparse.ArgumentParser(description="RMD transfers for a plan file")
    a.add_argument("--from", dest="source", required=True, help="id of the pre-tax account")
    a.add_argument("--to", required=True, help="id of the account the money goes to")
    a.add_argument("--birth-year", type=int, required=True, help="the account owner's")
    a.add_argument("--return", dest="ret", type=float, required=True, help="the account's returnPercentPerYear")
    a.add_argument("--tax", type=float, default=0, help="percent")
    a.add_argument("--begin", type=date.fromisoformat, required=True, help="the scenario's begin")
    a.add_argument("--end", type=date.fromisoformat, required=True, help="the scenario's end")
    a.add_argument("--label", default="RMD", help='start of each name, e.g. "Ann RMD" when two people have them')
    o = a.parse_args()
    if o.end <= o.begin:
        a.error("--end must be after --begin")
    if o.begin.day > 28:
        a.error("--begin must be on day 1 to 28: the RMD transfers run every month on the scenario's day, and "
                "not every month has a 29th, 30th or 31st. Start the scenario on the 1st of the next month.")
    out = transfers(o.source, o.to, o.birth_year, o.ret, o.tax, o.begin, o.end, o.label)
    if not out:
        print(f"No RMD years: they start in {o.birth_year + start_age(o.birth_year)}.", file=sys.stderr)
    if o.end < date(o.end.year, 12, 31):
        print("Note: the last year isn't complete, so its RMD isn't either. End the scenario on December 31.", file=sys.stderr)
    if o.begin.day != 1 and out:
        print(f"Note: the scenario begins on day {o.begin.day}, so each year's transfers begin on January "
              f"{o.begin.day}, the day every other transfer from the account uses.", file=sys.stderr)
    if o.begin.month != 1 and out and out[0]["begin"] == str(o.begin):
        print("Note: the first year is partial. Its transfers take the monthly percent for the months left; ask what has "
              "already been taken this year.", file=sys.stderr)
    print("[\n" + ",\n".join("  " + json.dumps(t) for t in out) + "\n]")


if __name__ == "__main__":
    main()
