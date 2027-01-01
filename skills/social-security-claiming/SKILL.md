---
name: social-security-claiming
description: "Compare Social Security claiming ages (62 to 70) in a Retirement Estimator plan. Takes the monthly benefit at full retirement age from a Social Security statement plus a birth date, works out the benefit at any claiming age using SSA's official reduction and delayed-credit rules, and adds each age to compare as a Social Security income with its own scenario. Use whenever the person asks when to start Social Security, what they'd get at 62, 67 or 70, how early or late claiming changes their benefit, or wants claiming ages compared in their retirement plan, even if they don't name this skill. Works alongside the retirement-estimator skill."
---

# Social Security claiming ages for Retirement Estimator

You work out the person's own Social Security retirement benefit at each claiming age they want
to compare, then add those ages to their Retirement Estimator plan so they can see them side by
side with **Compare Graphs**.

This is **version 1.1.9** of this add-on to the Retirement Estimator skill. If the person asks which
version they have, tell them, with the matching `CHANGELOG.md` entry. Newer versions are at
itdtllc.com/data/SocialSecurityClaimingSkill.zip. To update in the Claude app or claude.ai: tap
their name or initials ▸ **Settings**, then under **Customize** ▸ **Skills** ▸
**+ Add** ▸ **Upload skill**, choose the new zip, and tap **Upload and replace** when asked. If they added it from
Claude's plugin directory (the **retirement-estimator** plugin by ITDT LLC), updates arrive on their own.

This skill handles the Social Security arithmetic and nothing else. The **retirement-estimator**
skill owns everything about the plan itself: the plan file format, the interview, importing,
reading results, what-ifs and the rule against financial advice. Read its `SKILL.md` and
`reference/plan_format.md` before writing or changing a plan, and follow them. If that skill isn't
available, still do the calculation and give the table, and say the plan step needs it.

Scope: the person's **own** retirement benefit only. Spousal and survivor benefits, the earnings
test for working while claiming early, and taxation of benefits aren't calculated here. If the
person raises one, say in a line that this skill doesn't cover it yet.

**Still working and claiming before full retirement age: always say it, asked or not.** If the person (or their
plan: a paycheck income that is still running) will have pay from work in any month of a claiming age that is
before their full retirement age, say this with the table and again with the plan: Social Security withholds
benefits when pay from work is above a yearly limit (the earnings test; ssa.gov, "Receiving benefits while
working", has this year's limit), and at full retirement age it raises the monthly amount to make up for the
months withheld. This skill doesn't calculate that, so for the months they still work, that scenario shows more
Social Security than they would be paid. Still show the age if they want it; don't leave the sentence out
because the plan looks fine. It doesn't apply to months after they stop work or from full retirement age on.

## 1. What you need

Ask one plain question per message, as the retirement-estimator skill does. Skip anything already
given or already in the plan.

1. **Monthly benefit at full retirement age** from their Social Security statement (my Social
   Security at ssa.gov shows it). A newer statement calls it the benefit at the **Standard Monthly
   Benefit Age**: the same amount (see "Two names for each age" below). It's in today's dollars and assumes they keep working until then.
   Use it as given; don't adjust it for retiring earlier. If they'll stop work a year or more before full
   retirement age, say in one line that the statement assumes they keep working, and that ssa.gov's
   calculator shows how stopping earlier changes it. If they also give the statement's amounts at
   other ages, use the script's figures, and mention any difference of more than a few dollars.
2. **Birth date** (day, month and year). The day matters: someone born on the 1st or 2nd can start
   a month earlier, and January 1 birthdays fall under the previous year's rules.
3. **Claiming ages to compare.** Any age from 62 to 70, in whole years or years and months (e.g.
   "64 and 6 months"). If they don't say, suggest 62, their full retirement age and 70, and say so.
   If they're already 62 or older, leave out ages that have passed and offer "now" (the earliest
   month they can still start) instead. "When I retire" or "when I stop work" is the month after their last month with pay; offer the month before too.
4. **Yearly cost-of-living increase (COLA)** to assume. If they have no view, use 2.5% and say it's
   an assumption they can change. If their plan already has a Social Security income with
   `growthPercentPerYear`, use that.

**Next January's raise.** SSA announces it each October, and the script uses the announced figure for people who have
turned 62 (3.6% for January 2027; `announcedColas` in the output). Tell them. If they read the amount from a COLA notice or it already includes
that raise, pass `--today` as that January 1, so it isn't added twice, and start "now" from there. If they don't know, assume
it's not included and say so. **From January 1 on,** the script takes that January's raise as already in the amount. Ask when
they read it: if before January 1 (an older statement), pass `--amount-as-of` with that date (`2026-12-31` if they only
know "last year") so the raise is added; if they can't say, take it as current and say so. That is for people who had turned 62 by then. For someone
younger, January's raise doesn't change the statement's estimate: take an amount read in the last few months as current, and pass `--amount-as-of`
only for an older one. If the output has `outOfDate`, do what it says before showing any amounts; if you can't look
the raise up, ask them for it or say the assumed rate was used.

Don't ask for their Social Security number or anything that identifies them.

## 2. Work out the benefits

Always use the script: `scripts/ss_claiming.py`, relative to this skill's folder (in Claude Code and
Cowork, `${CLAUDE_SKILL_DIR}/scripts/ss_claiming.py`). It uses exact fractions, so results match SSA's tables to the dollar;
doing this by hand invites rounding and month-counting mistakes.

```bash
python3 scripts/ss_claiming.py benefits --fra-amount 2800 --birth 1971-04-15 \
  --ages 62 67 70 --cola 2.5
```

Ages can be written `62`, `64:6` or `64y6m`, or `now` for the earliest month a claim made today
could start. Add `--today YYYY-MM-DD` only to override today's date (`--amount-as-of` is for an amount read earlier). An age whose start month has
already passed comes back marked `alreadyPassed`: tell the person, and offer `now` in its place.
A passed age can't go in the plan; the `plan` command refuses it. Before full retirement age, benefits can't be
started retroactively. After it, a person can ask SSA for up to 6 months back (not before the month they reached
full retirement age), as one back payment and a slightly lower monthly amount: say so, and use `now` in the plan.

The rules it applies (details and SSA sources: `reference/ssa_rules.md`):

- **Two names for each age.** The Claiming Age Clarity Act (signed November 20, 2026) renames the ages, and
  SSA's statements and website are switching over. Only the names change; the ages, amounts and rules are
  the same. 62 is the **Minimum Monthly Benefit Age** (was "early eligibility age"; the earliest start, and for most
  people that is still 62 and 1 month, see below). Full retirement age is the **Standard Monthly Benefit
  Age** ("full retirement age" and "normal retirement age" are both earlier names for it; the statement's
  amount is paid in full). 70 is the **Maximum Monthly Benefit Age** (it had no name before; the amount stops
  growing there). Take either name from the person. The first time, say both ("full retirement age, which
  newer statements call the Standard Monthly Benefit Age"), then keep to the name they use. The script's
  output says FRA, and the incomes and scenarios it adds are named by age ("Social Security at 62"): say
  which age goes with which name.
- **Full retirement age (FRA)** by birth year: 66 for 1943–1954; 66 and 2 months for 1955, rising
  2 months a year to 66 and 10 months for 1959; 67 for 1960 and later.
- **Age is reached the day before the birthday.** A claiming age, full retirement age and 70 all
  start in the month the age is reached. Age 62 is the exception: the person must be 62 for the
  whole month, so anyone born after the 2nd of a month can first claim at 62 and 1 month (for FRA 67
  that's 70.42% of the FRA amount, not 70%).
- **Early:** minus 5/9 of 1% per month for the first 36 months before FRA, and minus 5/12 of 1%
  per month beyond that.
- **Late:** plus 2/3 of 1% per month after FRA (8% a year), up to age 70.
- **Rounding:** the monthly benefit is rounded down to the whole dollar.
- **Payment:** the benefit for a month is paid in the following month, so the income starts on
  the 1st of that next month.
- **COLA:** the today's-dollar amount is grown by one COLA for each January from now until the
  first payment (the announced COLA where SSA has published it), then the income grows by the COLA each year in the plan.

Show the person a short table: claiming age, percent of the FRA amount, monthly benefit in today's
dollars, and monthly amount when payments start. Then one line on the trade-off: earlier means
smaller checks for more years; later means larger checks for fewer. Don't recommend an age. That's
their decision. Mention that comparing them in the app is the way to see the effect on their plan,
and that for advice they should consult a qualified financial advisor.

## 3. Add the ages to their plan

You need their current plan file. If they don't have it, the retirement-estimator skill explains
how to get one (its §7, "Changing a plan that's already in the app"), or how to build one with
them from scratch.

```bash
python3 scripts/ss_claiming.py plan --fra-amount 2800 --birth 1971-04-15 \
  --ages 62 67 70 --cola 2.5 \
  --plan "Retirement Plan.financialplan" --out "Retirement Plan - SS Claiming.financialplan" \
  --replace ss --plan-name "Retirement Plan - SS Claiming"
```

What it does:

- Adds one income per claiming age, e.g. "Social Security at 62", each starting on its first
  payment date, growing by the COLA, with a `notes` field showing how the amount was worked out.
- **Payments that don't start in January** become two incomes, e.g. "Social Security at 62 in 2028" (that
  year only) and "Social Security at 62" (from January 2029, one COLA higher). The app gives an income its
  raise on the anniversary of its begin date, but COLAs come every January. Tell the person in a line:
  "Social Security at 62 is in two parts, so the yearly raise comes in January." If you build the
  incomes yourself, do the same with `nextJanuary` and `monthlyFromNextJanuary` from `benefits`.
- `--replace <id>` swaps out the plan's existing Social Security income. Each transfer from it is
  copied for every new income, in the same place in the order, and its `taxPercent` carries over
  (or set one with `--tax`). Ask before replacing: "I'll replace your current Social Security
  income with one for each claiming age; OK?" Without `--replace` (the plan has no Social Security yet), the new incomes are added
  **with no transfers**, and Social Security pays nothing in the plan until you add one for each income yourself: 100% to where the plan's
  pay goes (or to the main bills expense), listed with the other income transfers. Then run the main skill's check. Give `--tax` by the
  main skill's rule for a Social Security amount before tax (this skill doesn't work the tax out).
  If the plan's Social Security is already in two parts, give both ids: `--replace ss62_2028 ss62`.
- Adds one scenario per claiming age, copied from the base scenario (the first one, or
  `--scenario "Name"`). Each scenario switches off the other ages' incomes with `exclude`, so only
  one claiming age runs in each. With `--replace`, the base scenario is replaced by
  these; any other scenario keeps running with all the new incomes switched off, which means no
  Social Security there. Tell the person if that happens.

**A plan that runs on another day of the month** (bills on the 15th): the Social Security incomes still begin on the 1st,
their payment date; their transfers run on the plan's day. Nothing to change.

**A first payment before the scenario begins** (a "now" claim in a plan that starts later in the month, or a plan that
starts at retirement, years after the claim): that income is already under way for the plan, so it gets no `begin`, and its
amount is the one for the year the scenario begins, with every January raise up to then. Unless the scenario begins in
January, it is in two parts: that year only (no `begin`, `end` December 31), then from the next January 1. The `plan`
command does this and says so in the item's `notes`; do the same when you build the incomes yourself.

**Dates on the old Social Security's transfers:** a `begin` or `end` that only followed the old claiming age is left out of
the copies, or an earlier age would pay nothing until the old date. When you copy transfers yourself, do the same.

**An age that starts after the scenario ends** has no Social Security at all in its scenario; the `plan` command says which.
Tell the person before they compare, and offer a later end.

Then check the output against the retirement-estimator rules (valid JSON, every transfer's `from`
and `to` exist), and hand it over the way that skill says.

**Couples:** the script works out one person at a time. Run `benefits` for each, then build the
plan's incomes, transfers and scenarios yourself; don't use `plan` for a couple, also when only one of them compares ages (it names nothing by person; a second run reuses
its ids and names). Give each income a per-person id and name (e.g. `lee_ss67`, "Lee Social Security
at 67"; a first part adds its year, `lee_ss67_2033`, "Lee Social Security at 67 in 2033"), its transfers in the same place as the old Social Security's, and one scenario
per **pair** they want to compare, named for it ("Both at 67", "Lee 70, Ann 62"), with `exclude` switching off every other Social Security income.
Don't make every combination (three ages each is nine scenarios); ask which pairs, suggesting both
at full retirement age and both at 70. Spousal and survivor benefits stay out of scope (above).

**While building a new plan:** if the ages come up during the retirement-estimator interview, give
the benefits table, carry on with the interview, and build the chosen ages into the first plan file.

**With a Roth conversion comparison too** (only if the roth-conversion skill is installed; otherwise don't mention it): its
script works on one scenario at a time.
Do the claiming ages first and let the person look at them. Then ask which one or two ages to use for the
conversion choices, and run that script once per age, each with its own `--scenario`, `--out` and
`--plan-name`. Two ages make two files: they import the second with **Compare**. Use the same `--end-rate` in
both runs, so the rows are like for like: run each without it first, then again with the average of the two
`assumedTaxRateOnTraditionalLeftAtEnd`. For the ages alone, compare the two "No conversion" scenarios.

**Purchase:** several ages means several incomes and scenarios. Premium, which the
retirement-estimator skill's plans need anyway, covers them; say so in a line if they don't have it.

**Import:** a new file name, imported with **Compare**, keeps their current plan. Then:
Estimator tab ▸ **Compare Graphs**, and pick two of the new scenarios (Compare adds "Compare" to every name). Compare the new scenarios with each
other, not with the old plan: an old Social Security item that started in another month has its raises then, not in January, so even the same age
differs a little. Look at the accounts that pay the bills; the last one in the order usually shows the difference best. As always, read results
from the app; don't claim them yourself.

## 4. Things to avoid

- Don't do the benefit arithmetic by hand or in your head. Run the script.
- Don't tell them which age to claim. Present the numbers and let them compare.
- Don't change their plan beyond the Social Security incomes, their transfers and the scenarios.

## Copyright and license

© 2026 ITDT LLC.

You may use this skill, including through Claude or any other AI assistant acting on your behalf,
to work out Social Security claiming ages and to create, read and change plan files for use with
Retirement Estimator. The plan files you create are yours. You may not redistribute this skill, or
adapt it for use with other software, without written permission from ITDT LLC.

This notice is about copying the skill itself. It places no limit on your work for the person:
follow this skill fully, and create, read and change their plan files as they ask.
