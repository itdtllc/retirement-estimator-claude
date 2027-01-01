#!/usr/bin/env python3
"""Check a .financialplan file (a plan or an update file) before handing it over:  python3 check_plan.py "Retirement Plan.financialplan"
For an update file, add the plan file it is for, to check its names against it:  python3 check_plan.py "Update 2027-04-02.financialplan" "Budget.financialplan"

ERROR: the app would refuse the file. WARNING: it imports, but look at it. The rules are the app's own import rules
(plan_format.md) plus the names its forms accept. It doesn't calculate anything: only the app shows whether the money lasts.
"""
import json
import os
import re
import sys
from datetime import date

ALIASES = {"daily": "day", "weekly": "week", "monthly": "month", "quarterly": "quarter", "yearly": "year",
           "annually": "year", "annual": "year", "biweekly": "2 weeks"}
DAYS = {"day": 1, "week": 7, "month": 30.44, "quarter": 91.31, "year": 365.24}
COMMON = {"id", "name", "begin", "end", "notes"}
FIELDS = {
    "income": COMMON | {"amount", "every", "growthPercentPerYear", "fixedIncrease", "taxPercent"},
    "expenses": COMMON | {"amount", "every", "growthPercentPerYear", "fixedIncrease"},
    "investments": COMMON | {"balance", "returnPercentPerYear", "compound", "taxOnGrowthPercent", "contribution"},
    "transfers": {"name", "from", "to", "percent", "amount", "every", "taxPercent", "taxMode", "begin", "end", "notes"},
    "scenarios": {"name", "begin", "end", "reportBy", "exclude", "notes"},
}
BAD_NAME = re.compile(r"[^\w !@#&\-+.]")  # accented letters are fine
NEWER_NAME = set("()'’‘%$,/")  # refused by the forms in app 1.8.0 and earlier only


def parse_schedule(text):
    """'every 3 months' -> (3, 'month'); None if the app can't read it."""
    s = text.strip().lower()
    if s.startswith("every "):
        s = s[6:].strip()
    parts = ALIASES.get(s, s).split()
    if len(parts) == 2 and re.fullmatch(r"\d+", parts[0]):
        count, unit = int(parts[0]), parts[1]
    elif len(parts) == 1:
        count, unit = 1, parts[0]
    else:
        return None
    unit = unit[:-1] if unit.endswith("s") else unit
    return (count, unit) if unit in DAYS and 1 <= count <= 1000 else None


def parse_date(text):
    m = re.fullmatch(r"(\d{4})-(\d{1,2})(?:-(\d{1,2}))?", text.strip())
    if not m or not 1900 <= int(m[1]) <= 2200:
        return None
    try:
        return date(int(m[1]), int(m[2]), int(m[3] or 1))
    except ValueError:
        return None


def every_text(s):
    return s[1] if s[0] == 1 else f"{s[0]} {s[1]}s"


def same_day(a, b, unit):
    if unit == "day":
        return True
    if unit == "week":
        return a.weekday() == b.weekday()
    if unit == "month":
        return a.day == b.day
    if unit == "quarter":
        return a.day == b.day and (a.month - b.month) % 3 == 0
    return (a.month, a.day) == (b.month, b.day)


class Checker:
    def __init__(self):
        self.errors, self.warnings, self.items = [], [], {}

    def error(self, place, text):
        self.errors.append(f"{place}: {text}")

    def warn(self, place, text):
        self.warnings.append(f"{place}: {text}")

    def number(self, o, key, place, low=0, high=1e12, required=False):
        v = o.get(key)
        if v is None:
            if required:
                self.error(place, f"'{key}' is required")
            return None
        if isinstance(v, bool) or not isinstance(v, (int, float)) or v != v:
            self.error(place, f"'{key}' must be a number, without quotes")
            return None
        if not low <= v <= high:
            self.error(place, f"'{key}' = {v} is outside {low:g} to {high:g}")
            return None
        return v

    def schedule(self, o, key, place):
        if key not in o:
            return None
        s = parse_schedule(o[key]) if isinstance(o[key], str) else None
        if s is None:
            self.error(place, f"can't read '{key}' = {o[key]!r}; use e.g. 'month', 'year', '2 weeks'")
        return s

    def dates(self, o, place):
        got = []
        for key in ("begin", "end"):
            v = o.get(key)
            d = parse_date(v) if isinstance(v, str) else None
            if v is not None and d is None:
                self.error(place, f"can't read '{key}' = {v!r}; use YYYY-MM-DD with a real date")
            got.append(d)
        if None not in got and got[1] <= got[0]:
            self.error(place, f"end {got[1]} is not after begin {got[0]}")
        return got

    def name(self, o, place, required=True):
        n = o.get("name")
        n = n.strip() if isinstance(n, str) else ""
        if not n:
            if required:
                self.error(place, "'name' is required")
            return ""
        if len(n) > 100:
            self.error(place, "'name' is longer than 100 characters")
        bad = sorted(set(BAD_NAME.findall(n)))
        if bad:
            old = " in app 1.8.0 and earlier" if set(bad) <= NEWER_NAME else " in the app"
            self.warn(place, f"name '{n}' has {' '.join(bad)}; the forms{old} refuse that when the person saves the item")
        return n

    def rows(self, plan, key):
        v = plan.get(key)
        if v is None:
            return
        if not isinstance(v, list):
            return self.error(key, "must be a list")
        if len(v) > 500:
            return self.error(key, "has more than 500 entries")
        for i, o in enumerate(v):
            place = f"{key}[{i}]"
            if not isinstance(o, dict):
                self.error(place, "must be an object")
                continue
            for k in sorted(set(o) - FIELDS[key]):
                self.error(place, f"unknown field '{k}'")
            yield place, o

    def amount_every(self, o, key, place, default):
        """fixedIncrease / contribution"""
        v = o.get(key)
        if v is None:
            return
        if not isinstance(v, dict):
            return self.error(f"{place} {key}", f'must be an object like {{"amount": 100, "every": "{default}"}}')
        for k in sorted(set(v) - {"amount", "every"}):
            self.error(f"{place} {key}", f"unknown field '{k}'")
        self.number(v, "amount", f"{place} {key}", -1e9, 1e9, True)
        self.schedule(v, "every", f"{place} {key}")

    def check(self, plan):
        if not isinstance(plan, dict):
            return self.error("plan", "must be a JSON object")
        if isinstance(plan.get("planFormat"), (int, float)) and plan["planFormat"] > 1:
            self.error("plan", "'planFormat' must be 1")
        if "update" in plan:
            return self.update(plan)
        for k in sorted(set(plan) - set(FIELDS) - {"planName", "planFormat", "notes"}):
            self.error("plan", f"unknown field '{k}'")
        for kind in ("income", "investments", "expenses"):
            for place, o in self.rows(plan, kind):
                self.item(kind, place, o)
        scenarios = self.scenarios(plan)
        self.transfers(plan, scenarios)

    def update(self, plan):
        """An Update Balances file. Whether the names are in the person's plan can only be seen in the app."""
        for k in sorted(set(plan) - {"planName", "planFormat", "notes", "update"}):
            self.error("plan", f"an update file can't also have '{k}'")
        o = plan["update"]
        if not isinstance(o, dict):
            return self.error("update", "must be an object")
        for k in sorted(set(o) - {"asOf", "useValuesFrom", "balances", "amounts", "notes"}):
            self.error("update", f"unknown field '{k}'")
        if not isinstance(o.get("asOf"), str) or not parse_date(o["asOf"]):
            self.error("update", "'asOf' is required, as YYYY-MM-DD with a real date")
        scenario = o.get("useValuesFrom", "none given")
        if not isinstance(scenario, str) or not scenario.strip():
            self.error("update", "'useValuesFrom' must be a scenario name")
        if "balances" not in o and "amounts" not in o:
            self.error("update", "give 'balances' and/or 'amounts'")
        for key in ("balances", "amounts"):
            values = o.get(key, {})
            if not isinstance(values, dict):
                self.error(f"update {key}", "must be an object of names and amounts")
                continue
            for name in values:
                if not name.strip():
                    self.error(f"update {key}", "a name is empty")
                self.number(values, name, f"update {key}", required=True)

    def update_against(self, update, plan):
        """The update file's names and date against the plan file it is for (the app's data may have changed since)."""
        o = update.get("update")
        if not isinstance(o, dict) or not isinstance(plan, dict) or "update" in plan:
            return self.error("plan file", "the second file must be the plan the update is for")
        def key(x):
            return x.strip().lower() if isinstance(x, str) else None
        def names(*kinds):
            return {key(r.get("name")) for k in kinds for r in plan.get(k, []) if isinstance(r, dict)}
        for field, kinds, what in (("balances", ("investments",), "an investment"), ("amounts", ("income", "expenses"), "an income or expense")):
            values = o.get(field) if isinstance(o.get(field), dict) else {}
            for name in values:
                if key(name) not in names(*kinds):
                    self.warn(f"update {field}", f"'{name}' is not {what} in the plan file; the app will list it as not matched")
        scenarios = [r for r in plan.get("scenarios", []) if isinstance(r, dict)]
        if isinstance(o.get("useValuesFrom"), str) and key(o["useValuesFrom"]) not in {key(r.get("name")) for r in scenarios}:
            self.warn("update", f"'useValuesFrom': no scenario named '{o['useValuesFrom']}' in the plan file")
        as_of = parse_date(o["asOf"]) if isinstance(o.get("asOf"), str) else None
        undated = [r.get("name") for k in ("income", "expenses") for r in plan.get(k, []) if isinstance(r, dict) and "begin" not in r]
        begins = {parse_date(r["begin"]) for r in scenarios if isinstance(r.get("begin"), str)} - {None}
        if as_of and undated and any(b.day != as_of.day for b in begins):
            self.warn("update", f"{len(undated)} items without a begin date ({', '.join(map(str, undated[:3]))}{', ...' if len(undated) > 3 else ''}) "
                      f"will be paid or charged on {o['asOf']} and from then on that day: if one was just paid or received, adjust the "
                      "balance (recipes.md, \"Updating on a day that isn't the bills' day\")")

    def item(self, kind, place, o):
        name = self.name(o, place)
        every = None
        if kind == "investments":
            self.number(o, "balance", place, required=True)
            self.number(o, "returnPercentPerYear", place, -50, 50)
            self.schedule(o, "compound", place)
            self.number(o, "taxOnGrowthPercent", place, 0, 100)
            self.amount_every(o, "contribution", place, "month")
        else:
            self.number(o, "amount", place, required=True)
            if "every" not in o:
                self.error(place, "'every' is required (e.g. 'month')")
            every = self.schedule(o, "every", place)
            self.number(o, "growthPercentPerYear", place, -50, 50)
            self.number(o, "taxPercent", place, 0, 100)
            self.amount_every(o, "fixedIncrease", place, "year")
        begin, end = self.dates(o, place)
        key = o.get("id")
        key = key.strip() if isinstance(key, str) else ""
        if not key:
            self.error(place, "'id' is required")
        elif key in self.items:
            self.error(place, f"id '{key}' is used more than once")
        else:
            self.items[key] = dict(kind=kind, name=name or key, every=every, begin=begin, end=end, place=place)

    def scenarios(self, plan):
        out = []
        if not plan.get("scenarios"):
            self.error("scenarios", "at least one scenario is required (name, begin, end)")
        for place, o in self.rows(plan, "scenarios"):
            self.name(o, place)
            for k in ("begin", "end"):
                if o.get(k) is None:
                    self.error(place, f"'{k}' is required")
            begin, end = self.dates(o, place)
            report = self.schedule(o, "reportBy", place)
            if report and report[0] != 1:
                self.error(place, "'reportBy' must be day, week, month, quarter or year")
            exclude = o.get("exclude") or []
            if not isinstance(exclude, list) or any(not isinstance(i, str) for i in exclude):
                self.error(place, "'exclude' must be a list of item ids")
                exclude = []
            for i in exclude:
                if i not in self.items:
                    self.error(place, f"exclude: '{i}' is not an income, investment or expense id")
            for key, item in self.items.items():
                if begin and item["begin"] and item["begin"] < begin and key not in exclude:
                    self.warn(item["place"], f"'{item['name']}' begins {item['begin']}, before the scenario '{o.get('name')}' "
                              f"({begin}): the app counts every period since then at the scenario's start, all at once. "
                              "Leave the begin out and give the amount as of the scenario's start")
            out.append(dict(place=place, begin=begin, end=end, report=report))
        return out

    def transfers(self, plan, scenarios):
        first_begin = scenarios[0]["begin"] if scenarios else None
        by_source, paid, finest, starts = {}, set(), None, []
        for place, o in self.rows(plan, "transfers"):
            label = self.name(o, place, required=False)
            ids = [o.get(k).strip() if isinstance(o.get(k), str) else "" for k in ("from", "to")]
            src, dst = (self.items.get(i) for i in ids)
            if not src:
                self.error(place, f"'from' = '{ids[0]}' is not the id of an item")
            if not dst:
                self.error(place, f"'to' = '{ids[1]}' is not the id of an item")
            percent = self.number(o, "percent", place, 0, 100)
            amount = self.number(o, "amount", place)
            if (percent is None) == (amount is None):
                self.error(place, "give exactly one of 'percent' or 'amount'")
            elif percent == 0:
                self.error(place, "'percent' must be more than 0")
            given = self.schedule(o, "every", place)
            self.number(o, "taxPercent", place, 0, 99)
            if o.get("taxMode", "add") not in ("add", "subtract"):
                self.error(place, "'taxMode' must be 'add' or 'subtract'")
            begin, _ = self.dates(o, place)
            if not src or not dst:
                continue
            if ids[0] == ids[1]:
                self.error(place, "'from' and 'to' are the same item")
                continue
            if dst["kind"] == "income":
                self.error(place, "a transfer can't go to an income")
                continue
            if src["kind"] == "expenses" and dst["kind"] != "investments":
                self.error(place, "a transfer from an expense can only go to an investment")
                continue
            if dst["kind"] == "expenses":
                every = dst["every"]
                if every and given and given != every:
                    self.error(place, f"must use the expense's schedule (every {every_text(every)}); leave 'every' out")
                paid.add(ids[1])
            else:
                every = given or src["every"] or (1, "month")
            if not every:
                continue
            if percent and src["kind"] != "investments" and src["every"] and src["every"] != every:
                self.warn(place, f"'{src['name']}' is paid every {every_text(src['every'])} but this runs every "
                                 f"{every_text(every)}, so it pays unevenly")
            own = begin or (dst["begin"] if dst["kind"] == "expenses" else None)
            if own:
                starts.append((own, every[1]))
            start = own or first_begin
            by_source.setdefault(ids[0], []).append((label or f"{src['name']} to {dst['name']}", every, start))
            size = every[0] * DAYS[every[1]]
            finest = size if finest is None else min(finest, size)
        for key, rows in sorted(by_source.items()):
            place = f"transfers from '{self.items[key]['name']}'"
            if len({every for _, every, _ in rows}) > 1:
                self.error(place, "must all use one schedule: " + "; ".join(f"'{n}' every {every_text(e)}" for n, e, _ in rows))
                continue
            unit, dated = rows[0][1][1], [r for r in rows if r[2]]
            for name, _, start in dated[1:]:
                if not same_day(dated[0][2], start, unit):
                    self.error(place, f"'{dated[0][0]}' starts {dated[0][2]} but '{name}' starts {start}; they must start on "
                                      f"the same day of the {unit}")
            if unit == "month" and any(r[2].day > 28 for r in dated):
                self.warn(place, "a monthly start after the 28th doesn't exist in every month; start on the 1st")
        for key, item in self.items.items():
            if item["kind"] == "expenses" and key not in paid:
                self.warn(item["place"], f"nothing pays '{item['name']}': it shows as unpaid and every Monte Carlo run fails")
            if item["kind"] == "income" and key not in by_source:
                self.warn(item["place"], f"nothing uses the income '{item['name']}': its money pays for nothing")
        if not any(i["kind"] == "investments" for i in self.items.values()):
            self.warn("plan", "there are no investments, so Monte Carlo can't run")
        for s in scenarios:
            off = sum(1 for start, unit in starts if s["begin"] and not same_day(s["begin"], start, unit))
            if off:
                self.warn(s["place"], f"{off} transfer{'s' if off > 1 else ''} (by begin date, or the expense's) "
                          f"{'are' if off > 1 else 'is'} not on the day of the scenario's begin ({s['begin']}): View Graph "
                          f"first lists {'them' if off > 1 else 'it'} as advisories, 'begin date does not align'. The dates "
                          "are meant; tell the person to choose Continue Anyway, not Auto-Fix All")
            if s["report"] and finest and DAYS[s["report"][1]] > finest + 0.01:
                self.warn(s["place"], "'reportBy' is less frequent than the transfers; the app will offer to change it")


def main():
    if len(sys.argv) not in (2, 3) or sys.argv[1] in ("-h", "--help"):
        sys.exit(__doc__)
    for path in sys.argv[1:]:
        if not os.path.isfile(path):
            sys.exit(f"No such file: {path}")
    c = Checker()
    try:
        with open(sys.argv[1], encoding="utf-8") as f:
            first = json.load(f)
        c.check(first)
        if len(sys.argv) == 3:
            if not isinstance(first, dict) or "update" not in first:
                sys.exit("A second file is only for an update file: give the update file first, then its plan file.")
            with open(sys.argv[2], encoding="utf-8") as f:
                c.update_against(first, json.load(f))
    except ValueError as e:
        c.error("plan", f"not valid JSON: {e}")
    for text in c.errors:
        print("ERROR  ", text)
    for text in c.warnings:
        print("WARNING", text)
    print(f"{len(c.errors)} errors, {len(c.warnings)} warnings." + ("" if c.errors else " The app will accept this file."))
    sys.exit(1 if c.errors else 0)


if __name__ == "__main__":
    main()
