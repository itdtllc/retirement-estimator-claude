#!/usr/bin/env python3
"""Spend-down calculator: the monthly spending that brings one account to a target balance
(usually $0) by an end date, and this month's withdrawal.

It mirrors how Retirement Estimator runs a simple plan, month by month:
- The account grows at (1 + yearly return)^(1/12) - 1 per month on last month's balance, less
  any tax on growth, then that month's transfers apply (none of the growth in the first month).
- Bills and income step up once a year, on the anniversary of the plan's begin date.
- Income pays the bills first (after its own tax); the account pays the rest, grossed up for
  the withdrawal tax: amount / (1 - tax), the app's "add" tax mode.
The app is the authority. Use this for a close first answer, then check the account's end
value in the app and adjust (see reference/spend_down.md).

  python3 scripts/spend_down.py --balance 380000 --return 7 --start 2026-11-01 --end 2044-04-30 \
      --income 2600 --income-growth 2.5 --income-tax 10 --inflation 3 --withdrawal-tax 12

Add --spending 4800 to check a given spending level instead of solving for it.

Add --update-balances when the new balance goes into the app through Update Balances or an update
file (not a new plan file) AND the account has a begin date in the plan. An account with no begin
date is stored as entered: leave the flag out. For a dated account Update Balances keeps the account's compounding day: the statement
balance at the start of that day is stored with that day's interest added, so the account grows in
the first month too. Without the flag, the solved spending leaves money over at the end.
"""
import argparse, calendar, json, math


def months_between(start, end):
    """Monthly withdrawals from start to end, on the start's day of the month, both included.

    The last month has none if the plan ends before that day (begun on the 15th, ended on the 10th).
    A date without a day (2044-04) is the whole month.
    """
    (y1, m1, *d1), (y2, m2, *d2) = start, end
    n = (y2 - y1) * 12 + (m2 - m1) + 1
    if d1 and d2 and d2[0] < min(d1[0], calendar.monthrange(y2, m2)[1]):
        n -= 1
    return n


def run(a, spending, detail=False):
    mrate = (1 + a.ret / 100) ** (1 / 12) - 1
    mrate *= (1 - a.growth_tax / 100)
    bal = a.balance
    rows, a.calendar = [], []
    year0, month0 = (int(x) for x in a.start.split("-")[:2])
    for k in range(a.months):
        if k > 0 or a.update_balances:
            bal *= 1 + mrate
        year = k // 12
        bills = spending * (1 + a.inflation / 100) ** year
        income = a.income * (1 + a.income_growth / 100) ** year * (1 - a.income_tax / 100)
        need = max(bills - income, 0.0)
        draw = need / (1 - a.withdrawal_tax / 100)
        if detail:  # by calendar year, to compare with the RMDs (reference/rmd.md)
            y = year0 + (month0 - 1 + k) // 12
            if not a.calendar or a.calendar[-1]["year"] != y:
                a.calendar.append({"year": y, "startBalance": round(bal, 2), "withdrawn": 0.0})
            a.calendar[-1]["withdrawn"] = round(a.calendar[-1]["withdrawn"] + draw, 2)
        bal -= draw
        if detail and (k == 0 or k % 12 == 0 or k == a.months - 1):
            rows.append({"month": k + 1, "bills": round(bills, 2), "incomeAfterTax": round(income, 2),
                         "withdrawal": round(draw, 2), "balanceAfter": round(bal, 2)})
    return bal, rows


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--balance", type=float, required=True, help="Account balance on the start date")
    p.add_argument("--return", dest="ret", type=float, required=True, help="Yearly return %%, e.g. 7")
    p.add_argument("--growth-tax", type=float, default=0, help="Tax on growth %% (0 for an IRA or 401(k))")
    p.add_argument("--start", required=True, help="First withdrawal date (the plan's begin), YYYY-MM-DD")
    p.add_argument("--end", required=True, help="The plan's end, YYYY-MM-DD: the last day of the target month")
    p.add_argument("--income", type=float, default=0, help="Other monthly income before tax (e.g. Social Security)")
    p.add_argument("--income-growth", type=float, default=0, help="Yearly raise on that income %%")
    p.add_argument("--income-tax", type=float, default=0, help="Tax on that income %%")
    p.add_argument("--inflation", type=float, default=0, help="Yearly increase in spending %%")
    p.add_argument("--withdrawal-tax", type=float, default=0, help="Tax on withdrawals %% (added on top)")
    p.add_argument("--target", type=float, default=0, help="Balance to leave at the end (default 0)")
    p.add_argument("--spending", type=float, default=None, help="Check this monthly spending instead of solving")
    p.add_argument("--update-balances", action="store_true",
                   help="The balance goes in through Update Balances or an update file on the compounding day of "
                        "an account that has a begin date (the app adds that day's interest). Not for a new "
                        "plan file, and not for an account with no begin date")
    a = p.parse_args()
    s = [int(x) for x in a.start.split("-")]
    e = [int(x) for x in a.end.split("-")]
    a.months = months_between(s, e)
    if a.months < 1:
        p.error("there is no withdrawal between --start and --end")

    if a.spending is None:
        most = run(a, 0)[0]  # the end balance with no withdrawals at all
        if most < a.target:
            p.error(f"the target can't be reached: with no withdrawals at all the account ends at ${most:,.2f}. "
                    "Choose a lower --target")
        # Upper bound: one month can spend the whole account (with a month's growth) and that month's income.
        # Near the end of a spend-down the income is more than what's left in the account.
        lo, hi = 0.0, a.balance * 2 + a.income  # monthly spending bounds
        for _ in range(200):
            mid = (lo + hi) / 2
            end_bal, _ = run(a, mid)
            if end_bal > a.target:
                lo = mid
            else:
                hi = mid
        # Round down to the cent: rounding up could leave the account a few dollars short in
        # the last month, which the app shows as part of that month's spending unpaid.
        spending = math.floor(lo * 100) / 100
        while run(a, spending)[0] < a.target and spending > 0:
            spending = round(spending - 0.01, 2)
    else:
        spending = a.spending
    end_bal, rows = run(a, spending, detail=True)
    print(json.dumps({"months": a.months, "monthlySpending": spending,
                      "firstWithdrawal": rows[0]["withdrawal"], "endBalance": round(end_bal, 2),
                      "byYear": rows, "byCalendarYear": a.calendar}, indent=2))


if __name__ == "__main__":
    main()
