#!/usr/bin/env python3
"""Social Security claiming-age calculator for Retirement Estimator plans.

Two commands:

  benefits  Work out the monthly benefit at each claiming age (62 to 70) from the
            full-retirement-age (FRA) amount on a Social Security statement.
  plan      Add one Social Security income and one scenario per claiming age to a
            Retirement Estimator plan (.financialplan JSON).

Only the person's own retirement benefit (no spousal or survivor benefits).
Exact arithmetic (fractions) so results match SSA's percentages with no float drift.
"""
import argparse
import calendar
import copy
import json
import math
import sys
from datetime import date, timedelta
from fractions import Fraction


# ---------------------------------------------------------------- dates

def add_months(year, month, n):
    """(year, month) plus n months."""
    total = year * 12 + (month - 1) + n
    return total // 12, total % 12 + 1


def month_index(year, month):
    return year * 12 + (month - 1)


def attain_date(birth, years, months=0):
    """SSA: you attain an age on the day BEFORE the matching birthday."""
    y, m = add_months(birth.year, birth.month, years * 12 + months)
    d = min(birth.day, calendar.monthrange(y, m)[1])
    return date(y, m, d) - timedelta(days=1)


def attain_month(birth, years, months=0):
    """The month in which the person attains an age (20 CFR 404.409: unreduced benefits and
    delayed credits count from the month the age is attained)."""
    a = attain_date(birth, years, months)
    return a.year, a.month


def first_full_month(birth, years, months=0):
    """First month in which the person is that age for the whole month.

    If the age is attained on the 1st, that month counts; otherwise the next month.
    So people born on the 1st or 2nd of a month start in their birthday month.
    """
    a = attain_date(birth, years, months)
    if a.day == 1:
        return a.year, a.month
    return add_months(a.year, a.month, 1)


# ---------------------------------------------------------------- rules

def rules_birth_year(birth):
    """Birth year used for FRA: someone born Jan 1 is treated as born the year before."""
    return (birth - timedelta(days=1)).year


def fra(birth):
    """Full retirement age as (years, months)."""
    y = rules_birth_year(birth)
    if y <= 1937:
        return 65, 0
    if y <= 1942:
        return 65, 2 * (y - 1937)
    if y <= 1954:
        return 66, 0
    if y <= 1959:
        return 66, 2 * (y - 1954)
    return 67, 0


def delayed_credit_per_month(birth):
    """Delayed retirement credit per month after FRA (2/3 of 1% for 1943 and later)."""
    y = rules_birth_year(birth)
    if y >= 1943:
        return Fraction(2, 3) / 100
    table = {1937: Fraction(13, 24), 1938: Fraction(13, 24), 1939: Fraction(7, 12),
             1940: Fraction(7, 12), 1941: Fraction(5, 8), 1942: Fraction(5, 8)}
    return table.get(y, Fraction(13, 24)) / 100


def benefit_factor(months_from_fra, birth):
    """Fraction of the FRA amount paid when claiming this many months from FRA."""
    if months_from_fra < 0:
        early = -months_from_fra
        cut = Fraction(5, 9) / 100 * min(early, 36) + Fraction(5, 12) / 100 * max(early - 36, 0)
        return 1 - cut
    return 1 + delayed_credit_per_month(birth) * months_from_fra


def parse_age(text):
    """'62', '64:6', '64y6m', '64.5' (=64 and 6 months), or 'now' -> (years, months) or 'now'."""
    if text.strip().lower() == "now":
        return "now"
    t = text.strip().lower().replace("years", "y").replace("year", "y").replace(" ", "")
    if ":" in t:
        y, m = t.split(":")
        return int(y), int(m)
    if "y" in t:
        y, rest = t.split("y", 1)
        m = rest.replace("months", "").replace("month", "").replace("m", "")
        return int(y), int(m or 0)
    f = Fraction(t)
    years = int(f)
    return years, int(round((f - years) * 12))


def age_label(years, months):
    return f"{years}" if months == 0 else f"{years} and {months} month{'s' if months != 1 else ''}"


# Raises SSA has announced, by the January they are first paid (percent). Add the next one each October:
# https://www.ssa.gov/oact/cola/latestCOLA.html
ANNOUNCED_COLAS = {2027: "3.6"}


def missing_cola(birth, today, last_year):
    """The coming January whose raise SSA has announced by now but this script doesn't know, or None.

    SSA announces it in mid October. It matters only for someone who turns 62 before that January,
    and only when the results reach it.
    """
    year = today.year + 1
    if (today.month, today.day) < (10, 15) or year in ANNOUNCED_COLAS or last_year < year:
        return None
    return year if attain_month(birth, 62, 0)[0] < year else None


def parse_announced(text):
    """'2028:3.1' -> (2028, '3.1')"""
    try:
        year, pct = text.split(":")
        if not 0 <= float(pct) < 20 or not 2027 <= int(year) <= 2100:
            raise ValueError
        return int(year), pct
    except ValueError:
        raise SystemExit(f"--announced {text!r}: use the January and the percent, e.g. 2028:3.1.")


def cola_growth(birth, today, start_year, cola_pct):
    """(growth factor from today to the first payment, announced raises used {year: percent}).

    An announced raise replaces the assumed one. It only counts for people who turned 62 by the end
    of the year before: COLAs start with December of the year a person becomes eligible (20 CFR 404.271).
    """
    factor, used = Fraction(1), {}
    turns_62 = attain_month(birth, 62, 0)[0]
    for year in range(today.year + 1, start_year + 1):
        pct = str(cola_pct)
        if year in ANNOUNCED_COLAS and turns_62 < year:
            pct = ANNOUNCED_COLAS[year]
            used[str(year)] = float(pct)
        factor *= 1 + Fraction(pct) / 100
    return factor, used


def cola_count(today, start_year, start_month):
    """COLAs that take effect between today and the first payment.

    A COLA applies to December's benefit, first paid in January. Count the Januaries
    after today up to and including the first payment month.
    """
    first_jan_year = today.year + 1
    last_jan_year = start_year  # the January of the payment year, if payment is in/after January
    return max(0, last_jan_year - first_jan_year + 1)


def compute(pia, birth, ages, cola_pct=None, today=None, amount_date=None):
    fra_y, fra_m = fra(birth)
    # Full retirement age and 70 count from the month the age is attained. Age 62 is the
    # exception: a person must be 62 for the whole month (20 CFR 404.311(a)(2)), so someone born after
    # the 2nd of a month can first claim at 62 and 1 month.
    fra_month = attain_month(birth, fra_y, fra_m)
    m70 = attain_month(birth, 70, 0)
    m62 = first_full_month(birth, 62, 0)
    today = today or date.today()
    base = amount_date or today  # raises are counted from the day the amount was read
    rows = []
    next_month = month_index(today.year, today.month) + 1  # earliest month a new claim can start
    for age in ages:
        if age == "now":
            claim = max(next_month, month_index(*m62))
            if claim > month_index(*m70):
                raise SystemExit("The person is past 70; there is no claiming age left to compare.")
            # age in whole months attained by that benefit month (the same count as a given age: attain_month)
            n = claim - month_index(*attain_month(birth, 62, 0)) + 62 * 12
            years, months = n // 12, n % 12
        else:
            years, months = age
            if (years, months) < (62, 0) or (years, months) > (70, 0):
                raise SystemExit(f"Claiming age {age_label(years, months)} is outside 62 to 70.")
            claim = attain_month(birth, years, months)
            claim = max(month_index(*claim), month_index(*m62))
            claim = min(claim, month_index(*m70))
        cy, cm = claim // 12, claim % 12 + 1
        diff = claim - month_index(*fra_month)
        factor = benefit_factor(diff, birth)
        monthly = math.floor(Fraction(pia) * factor)  # SSA rounds the benefit down to the dollar
        pay_y, pay_m = add_months(cy, cm, 1)  # the benefit for a month is paid the next month
        row = {
            "claimingAge": age_label(years, months),
            "firstBenefitMonth": f"{cy:04d}-{cm:02d}",
            "firstPaymentDate": f"{pay_y:04d}-{pay_m:02d}-01",
            "monthsFromFRA": diff,
            "percentOfFRA": round(float(factor * 100), 4),
            "monthlyTodayDollars": monthly,
        }
        if claim < next_month:
            row["alreadyPassed"] = True
        if cola_pct is not None:
            n = cola_count(base, pay_y, pay_m)
            factor, announced = cola_growth(birth, base, pay_y, cola_pct)
            grown = Fraction(monthly) * factor
            if announced:
                row["announcedColas"] = announced
            row["colasBeforeStart"] = n
            row["monthlyAtStart"] = round(float(grown), 2)
            # The app raises an income on the anniversary of its begin date; COLAs come in January.
            # Unless payments start in January, the plan needs the first calendar year on its own.
            if pay_m != 1 and cola_pct:
                row["nextJanuary"] = f"{pay_y + 1:04d}-01-01"
                row["monthlyFromNextJanuary"] = round(float(
                    Fraction(monthly) * cola_growth(birth, base, pay_y + 1, cola_pct)[0]), 2)
        rows.append(row)
    result = {
        "birthDate": birth.isoformat(),
        "fullRetirementAge": age_label(fra_y, fra_m),
        "fraFirstMonth": f"{fra_month[0]:04d}-{fra_month[1]:02d}",
        "earliestMonth": f"{m62[0]:04d}-{m62[1]:02d}",
        "fraMonthlyTodayDollars": pia,
        "colaPercentPerYear": cola_pct,
        "today": today.isoformat(),
        "amountAsOf": base.isoformat(),
        "results": rows,
    }
    last_year = max((int(r.get("nextJanuary", r["firstPaymentDate"])[:4]) for r in rows), default=0)
    year = missing_cola(birth, today, last_year) if cola_pct is not None else None
    if year:
        result["outOfDate"] = (
            f"SSA has probably announced the raise for January {year}, but this version doesn't have it and used "
            f"{cola_pct:g}%. Find it at ssa.gov/cola and run again with --announced {year}:<percent>.")
    return result


# ---------------------------------------------------------------- plan

def full_date(text):
    """A plan date as YYYY-MM-DD ('2027-03' means the 1st), or ''."""
    text = str(text or "")
    return text + "-01" if len(text) == 7 else text


def at_scenario_start(result, r, start):
    """r as the plan needs it when its first payment comes before the scenario begins: the amount of the
    scenario's first year, with every January raise up to then, and the next January's."""
    cola, year = result["colaPercentPerYear"], int(start[:4])
    r = dict(r, underWay=True)
    if not cola:
        return r
    birth, base = date.fromisoformat(result["birthDate"]), date.fromisoformat(result["amountAsOf"])
    grown = [cola_growth(birth, base, y, cola) for y in (year, year + 1)]
    r["monthlyAtStart"] = round(float(r["monthlyTodayDollars"] * grown[0][0]), 2)
    r["announcedColas"] = grown[0][1]
    r["colasBeforeStart"] = cola_count(base, year, int(start[5:7]))
    r.pop("nextJanuary", None)
    if start[5:7] != "01":  # without a begin the raise comes in the scenario's own month
        r["nextJanuary"] = f"{year + 1}-01-01"
        r["monthlyFromNextJanuary"] = round(float(r["monthlyTodayDollars"] * grown[1][0]), 2)
    return r


def never_paid(result, scenario):
    """Claiming ages whose first payment comes after the scenario ends."""
    end = full_date(scenario.get("end"))
    return [r["claimingAge"] for r in result["results"] if end and r["firstPaymentDate"] > end]


def add_to_plan(plan, result, base_scenario=None, replace_id=None, tax_percent=None):
    """Return a new plan with one SS income and one scenario per claiming age."""
    plan = copy.deepcopy(plan)
    incomes = plan.setdefault("income", [])
    transfers = plan.setdefault("transfers", [])
    scenarios = plan.setdefault("scenarios", [])
    if not scenarios:
        raise SystemExit("The plan has no scenario to base the comparisons on.")
    base = next((s for s in scenarios if s["name"] == base_scenario), None) if base_scenario else scenarios[0]
    if base is None:
        raise SystemExit(f"No scenario named {base_scenario!r}.")

    # One id, or several when the plan's Social Security is split into a first year and the years after.
    replace_ids = [replace_id] if isinstance(replace_id, str) else list(replace_id or [])
    olds = []
    for rid in replace_ids:
        found = next((i for i in incomes if i["id"] == rid), None)
        if found is None:
            raise SystemExit(f"No income with id {rid!r}.")
        olds.append(found)
    old = olds[0] if olds else None
    cola = result["colaPercentPerYear"]
    passed = [r["claimingAge"] for r in result["results"] if r.get("alreadyPassed")]
    if passed:
        raise SystemExit("Already passed, can't be added: " + ", ".join(passed)
                         + ". Use 'now' for the earliest month they can still start.")

    start = full_date(base.get("begin"))
    # An end date the old Social Security had stays (none if any part of it runs to the plan's end).
    old_ends = [full_date(i.get("end")) for i in olds]
    old_end = max(old_ends) if old_ends and all(old_ends) else ""

    new_ids = []      # one list of income ids per claiming age
    new_incomes = []
    for r in result["results"]:
        # A first payment before the scenario begins: the income is under way for the plan, so it gets no begin
        # (the app would count every payment since an earlier begin at the scenario's start, all at once).
        if start and r["firstPaymentDate"] < start:
            r = at_scenario_start(result, r, start)
        sid = "ss" + r["claimingAge"].replace(" and ", "_").replace(" months", "m").replace(" month", "m")
        amount = r.get("monthlyAtStart", r["monthlyTodayDollars"])
        inc = {"id": sid, "name": f"Social Security at {r['claimingAge']}",
               "amount": amount, "every": "month", "begin": r["firstPaymentDate"]}
        if r.get("underWay"):
            del inc["begin"]
        if old_end > max(r["firstPaymentDate"], r.get("nextJanuary", ""), start):
            inc["end"] = old_end
        if cola:
            inc["growthPercentPerYear"] = cola
        tax = tax_percent if tax_percent is not None else (old or {}).get("taxPercent")
        if tax:
            inc["taxPercent"] = tax
        inc["notes"] = (f"FRA amount ${result['fraMonthlyTodayDollars']} x {r['percentOfFRA']}% "
                        f"= ${r['monthlyTodayDollars']} in today's dollars"
                        + (f", grown by {r['colasBeforeStart']} COLA(s) of {cola}%" if cola else "")
                        + "".join(f" (January {y}: SSA's announced {p:g}%)" for y, p in r.get("announcedColas", {}).items())
                        + f". Benefit for {r['firstBenefitMonth']} is paid in the following month.")
        if r.get("underWay"):
            inc["notes"] += (f" First paid {r['firstPaymentDate']}, before the scenario begins ({start}), so it has "
                             f"no begin date and the amount is the one for {start[:4]}.")
        ids = [sid]
        if r.get("nextJanuary") and cola:
            year = int(r["nextJanuary"][:4]) - 1
            first = dict(inc, id=f"{sid}_{year}", name=f"{inc['name']} in {year}", end=f"{year}-12-31")
            del first["growthPercentPerYear"]
            first["notes"] += f" This item is {year} only, so the next COLA comes in January."
            inc["amount"], inc["begin"] = r["monthlyFromNextJanuary"], r["nextJanuary"]
            inc["notes"] += (f" Payments start {start if r.get('underWay') else r['firstPaymentDate']} as \"{first['name']}\"; "
                             f"this item follows from January {year + 1} with one more COLA.")
            new_incomes.append(first)
            ids.insert(0, first["id"])
        new_ids.append(ids)
        new_incomes.append(inc)
    all_ids = [x for ids in new_ids for x in ids]
    taken = {i["id"] for k in ("income", "investments", "expenses") for i in plan.get(k, [])} - set(replace_ids)
    twice = [x for x in all_ids if x in taken]
    if twice:
        raise SystemExit(f"The plan already has {', '.join(twice)}, from an earlier comparison. Use the plan from before that "
                         "comparison, or give every old Social Security id with --replace.")

    if old:
        pos = incomes.index(old)
        before = [i for i in incomes[:pos] if i["id"] not in replace_ids]
        after = [i for i in incomes[pos + 1:] if i["id"] not in replace_ids]
        incomes[:] = before + new_incomes + after
    else:
        incomes.extend(new_incomes)

    # Copy each transfer from the replaced income once per new income, in the same place.
    if old:
        out = []
        for t in transfers:
            if t["from"] == old["id"]:
                for sid in all_ids:
                    t2 = dict(t)
                    t2["from"] = sid
                    # Dates that only followed the old claiming age don't fit the new ones.
                    if full_date(t.get("begin")) <= max(full_date(old.get("begin")), start):
                        t2.pop("begin", None)
                    if old.get("end") and full_date(t.get("end")) >= full_date(old["end"]):
                        t2.pop("end", None)
                    out.append(t2)
            elif t["from"] not in replace_ids:
                out.append(t)
        transfers[:] = out

    # One scenario per claiming age, each switching off the other SS incomes.
    base_excl = [x for x in base.get("exclude", []) if x not in replace_ids]
    new_scen = []
    for ids, r in zip(new_ids, result["results"]):
        s = {"name": f"{base['name']} - SS at {r['claimingAge']}"}
        s.update({k: v for k, v in base.items() if k not in ("name", "exclude", "notes")})
        excl = base_excl + [x for x in all_ids if x not in ids]
        if excl:
            s["exclude"] = excl
        new_scen.append(s)
    pos = scenarios.index(base)
    if old:
        scenarios[pos:pos + 1] = new_scen  # the base scenario relied on the replaced income
    else:
        scenarios[pos + 1:pos + 1] = new_scen
    # Any other scenario must not run every new SS income at once.
    for s in scenarios:
        if s in new_scen:
            continue
        s["exclude"] = [x for x in s.get("exclude", []) if x not in replace_ids] + all_ids
    return plan


# ---------------------------------------------------------------- CLI

def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    for name in ("benefits", "plan"):
        s = sub.add_parser(name)
        s.add_argument("--fra-amount", type=int, required=True, help="Monthly benefit at FRA from the statement")
        s.add_argument("--birth", required=True, help="YYYY-MM-DD")
        s.add_argument("--ages", nargs="+", required=True, help="e.g. 62 64:6 67 70")
        s.add_argument("--cola", type=float, default=None, help="Yearly COLA percent, e.g. 2.5")
        s.add_argument("--announced", nargs="+", default=[], metavar="YEAR:PERCENT",
                       help="a raise SSA has announced that this version doesn't have, e.g. 2028:3.1")
        s.add_argument("--today", default=None, help="YYYY-MM-DD (default: today)")
        s.add_argument("--amount-as-of", default=None, metavar="YYYY-MM-DD",
                       help="the day the FRA amount was read, if before this January 1: raises are counted from then")
    pl = sub.choices["plan"]
    pl.add_argument("--plan", required=True, help="Input .financialplan")
    pl.add_argument("--out", required=True, help="Output .financialplan")
    pl.add_argument("--replace", nargs="+", default=None,
                    help="id of the existing Social Security income to replace (both ids if it is split at a January)")
    pl.add_argument("--scenario", default=None, help="Name of the scenario to base comparisons on")
    pl.add_argument("--plan-name", default=None, help="New planName")
    pl.add_argument("--tax", type=float, default=None, help="taxPercent for the SS incomes")
    a = p.parse_args()

    birth = date.fromisoformat(a.birth)
    today = date.fromisoformat(a.today) if a.today else date.today()
    ages = [parse_age(x) for x in a.ages]
    ANNOUNCED_COLAS.update(parse_announced(x) for x in a.announced)
    amount_date = date.fromisoformat(a.amount_as_of) if a.amount_as_of else None
    if amount_date and amount_date > today:
        raise SystemExit("--amount-as-of can't be after today.")
    result = compute(a.fra_amount, birth, ages, a.cola, today, amount_date)
    if a.cmd == "benefits":
        json.dump(result, sys.stdout, indent=2)
        print()
        return
    with open(a.plan) as f:
        plan = json.load(f)
    new = add_to_plan(plan, result, a.scenario, a.replace, a.tax)
    if a.plan_name:
        new["planName"] = a.plan_name
    with open(a.out, "w") as f:
        json.dump(new, f, indent=2)
        f.write("\n")
    json.dump(result, sys.stdout, indent=2)
    print(f"\nWrote {a.out}")
    base = next((s for s in plan["scenarios"] if s["name"] == a.scenario), plan["scenarios"][0])
    late = never_paid(result, base)
    if late:
        print(f"Starting after the scenario ends ({base['end']}), so those scenarios have no Social Security at all: "
              f"age {', '.join(late)}. Tell the person, or give the plan a later end.", file=sys.stderr)
    if not a.replace:
        print("The new Social Security incomes have NO transfers yet: add one for each (SKILL.md, --replace), "
              "or they pay nothing in the plan.", file=sys.stderr)


if __name__ == "__main__":
    main()
