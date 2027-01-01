# Required minimum distributions (RMDs)

US rules for traditional (pre-tax) 401(k)s, 403(b)s and IRAs. Roth IRAs and, since 2024, Roth 401(k)s have
no RMDs during the owner's life.

- **Starting age:** 73 if born 1951–1959; 75 if born 1960 or later. Someone born before 1951 is
  already taking them.
  (Born in 1959: the law names both 73 and 75; 73 is the IRS's proposed rule. Say so if it matters to them.)
- **Each year's RMD** = the account's balance on December 31 of the year before ÷ the factor for the
  age the person turns that year (IRS Uniform Lifetime Table, below).
- The first RMD may wait until April 1 of the next year, but then two come out that year. Plans
  take it in the year the person reaches the starting age; mention the April option only if
  they ask.
- Not covered here: inherited accounts, a spouse who is the sole beneficiary and more than 10 years
  younger (a different table), and still-working exceptions. Say so and suggest a tax advisor if
  one applies. Count the 10 years by the ages each turns in the year, not by birth dates (IRS Publication 590-B): 75 and 65
  is not more than 10, even if the birthdays are 10 years and 4 months apart.

## Ask first

When a plan has a pre-tax account and runs past the starting age, explain what an RMD is and ask
whether they'd like an estimate included (SKILL.md §2, retirement question 10). If they say no,
leave RMDs out of the plan and skip the check, but say that the account can then look larger than it
will be. Don't tell them the RMDs are covered by its withdrawals unless you've compared the years: an
account that comes late in the drawdown order may pay nothing for years after RMDs start. If they don't know,
include the estimate and offer to take it out. Ask both spouses' birth years:
the factor and the 10-year rule above need them. If they already take RMDs, ask whether this year's is done and whether the
balance is from before or after it; the plan should start from the balance after it. "This year's" is the RMD of the
calendar year the balance was read in: for a plan that starts January 1 from a December balance, that is the year just
ending, and the new year's RMD is the first one in the plan. When you are checking a plan that's already
in the app and can't ask, assume this year's is done and the balance is from after it, and say so. If it's still to come (and this isn't a spend-down plan, see below), take it off the account
and add what's left after tax to where it goes (usually Savings), and say you did. If yes:

- **Nothing else draws from the account:** model the RMDs as transfers (below).
- **The account already pays an expense**, a bill or a measuring expense that makes a withdrawal
  grow (e.g. 401(k) → "401k Draw" → Savings, SKILL.md "route it through an expense"): send the
  RMDs through a holding account ("When the account already pays an expense", below). Each year the
  account then pays the larger of the RMD and what it already pays, never both.
- **A spend-down plan** (`spend_down.md`): its withdrawal is usually above the RMD every year, so check the years and say
  so; add the holding account only if a year comes out short. This year's RMD, if still to come, is not taken off the balance here: the plan's
  withdrawals for the rest of the year count toward it, with what they already took this year, so compare the total, tax included, with it. Use the custodian's figure for this year's RMD if they have it; otherwise the balance of last December 31 ÷ the factor (without
  that balance, estimate from the one they gave and say the custodian's figure decides). For the later years, `scripts/spend_down.py` prints
  `byCalendarYear`: a year is short if `withdrawn` is less than `startBalance` ÷ the factor. Its first year has only the plan's own months, and its last year may be partial.

## Check the plan against the RMDs

After the import (SKILL.md §6):

1. Get the account's balance at the start of each year from the RMD age onward, and what was
   withdrawn from it that year. A **CSV report** gives both exactly: the investment's balance by
   period, and in TRANSFERS the amount of each transfer out of it by period (use the amount
   including tax). The CSV's January amount is after January's withdrawal, so add that back to
   get the December 31 balance (`csv_report.md`). **Plan Summary** gives balances by year only; estimate the withdrawals as
   start balance × (1 + yearly return) − end balance, and call the result an estimate.
2. RMD for each year = start balance ÷ factor.
3. List the years where the withdrawals are below the RMD, with both numbers. Withdrawals at or
   above the RMD are fine; the RMD is a minimum, not an extra withdrawal.
4. If there are short years, offer a what-if (SKILL.md §7). Usually: add the RMDs through a holding
   account (below), or move the pre-tax account earlier in the drawdown order. An
   account last in the order that is barely drawn can be taken out of the order for the what-if
   (remove its bill transfers) and given RMD transfers into Savings instead. Then SKILL.md §3's "An
   account that never pays bills" applies: say so, since Monte Carlo counts a run as failed if the
   other accounts run out.

## Optional: model the RMDs as transfers

When **no other transfer takes money out of that account**, the RMD transfers go straight to where
the money goes. When the account already pays an expense, they go to a holding account instead
(next section); sent straight to savings, the app would take them on top of the other withdrawals.
It takes one transfer per year of age (28 from age 73 to 100). If you can run scripts, let
`scripts/rmd_transfers.py` write them (`--help` lists its options); it follows the rules below.

- The account: `"compound": "month"`. The percents are for monthly growth: in an account that compounds yearly every RMD comes out about
  2.4% low at 5.5% (checked in the app, 2027-01-01). If the plan's account compounds another way, set it to `month` with the same
  `returnPercentPerYear`, and say so.
- One transfer per age, from the account to where the money goes (usually taxable Savings):
  `"every": "month"`, `"begin": "<year>-01-01"`, `"end": "<year>-12-31"` for the year the person
  turns that age (a scenario that begins on another day of the month, say the 15th: `"<year>-01-15"`,
  so they run on the day every other transfer from the account uses; the script does this from `--begin`; for a
  begin on the 29th to the 31st, start the scenario on the 1st of the next month), and `"percent"` from the table for the account's return (columns are its
  `returnPercentPerYear`; for a return between two columns, interpolate, or use the formula below).
- Name them "RMD 73", "RMD 74", and so on, and keep them in age order.
- End the scenario on December 31 of the year they turn 100, or of the last year if they chose an
  earlier age (not their birthday), so the last RMD year is complete. For a couple, the scenario has one end (`recipes.md`, "Couples: when the plan ends": December 31 of the younger person's
  100th year, or the end they asked for) and each pre-tax account's transfers run to it, past its owner's 100 if need be.
  If they chose a later end (the younger one's 95th year, say), add a transfer for each year up to it: the table goes
  to 110. Without them the RMDs stop at 100 while the plan runs on.
- Tax: `"taxPercent"` with `"taxMode": "subtract"`. The account gives up exactly the RMD and the
  destination gets the RMD minus the tax.
- Checked in the app (2026-10-01, 7% column): the yearly total matched the true RMD within 0.01% at
  every age from 73 to 100. The other columns come from the same formula. Monte Carlo varies the
  return, so the RMDs there are only approximate.

The monthly percent `p` makes 12 monthly withdrawals add up to balance ÷ factor:
`p × (1 − q¹²) / (1 − q) = 1 / factor`, where `q = (1 − p)(1 + m)` and `m = (1 + yearly return)^(1/12) − 1`.
Solve for `p` numerically (e.g. by bisection) and give it to 4 decimal places as a percent.
Dividing 1 by (12 × factor) is not close enough: it under-withdraws by up to 4% at older ages.

## When the account already pays an expense

RMD transfers added next to the account's own transfers would take both. Send them through a
holding account that pays the same expenses first:

1. **Add an investment for RMD money**, e.g. "RMD Brokerage": `balance` 0, no begin date. RMD money
   that isn't spent stays there. Set it up from what the plan already shows, rather than asking:
   - **Return, compounding and tax on growth:** copy the account where the plan already puts money
     taken from the pre-tax account; RMD money not spent would land there too. E.g. 401(k) →
     "401k Draw" → Savings: copy Savings. If the account pays bills directly, copy the plan's
     taxable savings or investment account. Only if there's none, use the pre-tax account's return
     with the RMD's tax rate on growth.
     If the copied account has a tax on withdrawals instead of on growth, give the holding account
     `taxOnGrowthPercent` 12 and say it's your assumption; its own transfers stay untaxed.
   - **Dates and naming:** like the plan's other accounts (usually no dates, so it follows each
     scenario), and include it in every scenario that has the RMDs.
   - **An existing taxable account that pays nothing** (e.g. a brokerage only growing) can be the
     holding account instead of a new one.
   - **"Put the extra in my savings", when savings pays bills:** still use a new account, e.g. "RMD Savings", with
     savings' return and tax, spent right after it. Say: "It can be the same bank account; the plan keeps RMD money on
     its own line." Add both balances when you quote their savings.
   State these in one line ("RMD money you don't need goes to a new RMD Brokerage that earns 2% with
   15% tax on its growth, like your savings") and change them if asked.
2. **The RMD transfers** (above) go from the pre-tax account into it, at the top of the priority list.
3. **For each expense the pre-tax account pays** (a bill, or a measuring expense, `csv_report.md`
   "Spotting a measuring expense"), add a transfer from the holding account to that expense:
   `percent` 100, no tax (the RMD was taxed when it left the account), placed **right before** the
   pre-tax account's own transfer to that expense.
4. **Bills paid by accounts that can run dry** (e.g. only Savings pays them): add a transfer from the
   holding account to each, `percent` 100, right after the taxable accounts and before the first pre-tax
   account that pays the bill (last if none does). Otherwise its money sits
   unused while a bill goes unpaid, and Monte Carlo counts a failure (SKILL.md §3, "An account that
   never pays bills").
5. **Change nothing else.** The account's own transfers, a measuring expense and its tax top-up keep
   their dates, percents, tax and order. Don't end them.

**A fixed withdrawal straight to the bills, with savings spent before more of the account** ("$1,500 a month from my
IRA, then savings, then the IRA again"): the account pays the bills at two places in the order, so step 3 can't
work as it is. Turn the fixed withdrawal into a measuring expense and say so: an expense "IRA Draw" of that amount, paid by the holding
account first, then the IRA (with its tax), then the later accounts; "IRA Draw" → Savings 100%; then each bill is
paid by Savings, the holding account, the IRA, and the later accounts. Otherwise the plan takes the RMD **and** the usual
withdrawal ($45,800 instead of $24,700 in a test plan). Checked in the app (2026-12-25).

A transfer into an expense never pays more than the expense still owes. So the RMD money pays first,
and the account's own transfer pays only what's left: each year the account pays the larger of the
RMD and its usual amount. A larger RMD leaves the rest in the holding account; a smaller one is
topped up by the account as before. Checked in the app (2026-10-20), for a growing withdrawal and a
bill paid directly. Three details:

- In a year the RMD is smaller, it counts toward the expense after its tax. If the account's own transfer adds its tax on top
  (`taxMode: "add"`) at the same rate, the year's total is exactly the usual one (checked in the app, 2027-01-01: $28,457 with and without the
  RMDs). If that transfer has no tax, or takes it out (`"subtract"`), the account pays its usual amount plus the tax on the RMD part (at 12%, about $12,000
  more on a $100,000 RMD).
- When the account pays anything else during the year, its RMD transfers come out a little below the true
  RMD, because the monthly percent is of a shrinking balance. Check the account's **total** for the year.
- When the holding account pays a measuring expense whose own transfer takes the tax out, savings receives the full amount instead of the
  amount after tax; the tax was paid on the RMD.

Tell the person in plain words, without asking them to pick a method: "Each year your 401(k) pays
whichever is larger: your RMD or your usual withdrawal. RMD money you don't need is kept in a new
account, RMD Brokerage." If the first RMD is within about three years, or they ask whether what they
take already covers it, give estimates before writing the file: the first RMD year and a few later ones, next to the usual withdrawal
**with its tax** (that is what counts toward the RMD; without it a covered year can look short). When the account pays one growing withdrawal and nothing else, `scripts/spend_down.py --spending
<the withdrawal>` with the account's balance, return, `--inflation <its yearly increase>` and `--withdrawal-tax` prints both by year (`byCalendarYear`: compare `withdrawn` with `startBalance` ÷ the factor).
Cover can end after a few years, since the factor shrinks: name the first short year. Otherwise, if the first RMD is further off, don't
project it yourself; read it from the app after the import. The app's transfer form will show "Percent
transfers from "401(k)" total …%"; that's expected: it adds up every RMD percent and the 100% to the
expense, but only one RMD runs each year and a transfer to an expense never pays more than it owes.

After the import, check it with a CSV report: from the first RMD year, the account's yearly total out
(the RMD plus its own transfers, amounts including tax) is the larger of the two, and nothing is
unpaid.

**The account isn't the last one in the drawdown order:** add each later account as a payer of the
measuring expense, after the account's own transfer, in drawdown order and with its own tax. Otherwise the
expense shows unpaid once this account is empty, and Monte Carlo counts a failure though the later accounts
still have money. In a test plan (2026-12-25) that showed 45% instead of 65%.

**Two pre-tax accounts:** each gets its own RMD transfers from its own balance (and its owner's age for a couple).
They can share one holding account. In the drawdown order it goes right after the taxable accounts and before
the first pre-tax account.

**Two owners, one account item:** if a couple's pre-tax accounts are one investment item and they
ask to treat it as one person's, use that person's birth year. It's exact if one person owns it
all, and close if they're near in age; say so in one line. Otherwise give each person's account its
own item.

## Tax on the RMDs

RMDs are taxed as ordinary income, and large ones usually push the rate above what the person used
for smaller withdrawals. If they ask you to choose a rate, estimate the **average rate on the RMD
alone**: tax on all income with the RMD, minus tax without it, divided by the RMD. Use their filing
status (ask if unknown), the standard deduction, current brackets indexed for inflation (about
2.5% a year), 85% of Social Security taxable at these incomes, and their state's income tax. Say
it's an estimate, list the assumptions, mention that a surviving spouse files as single (narrower
brackets) and that tax law can change, and suggest a tax professional. Because each RMD transfer
covers one year, each can get its own `taxPercent` if the rate changes much over the years;
otherwise one rounded rate for all keeps it simple.

Example (invented numbers): a married couple with a $30,000 pension, $25,000 of Social Security and a
$200,000 RMD, in today's brackets. Most of the RMD falls in the 22% bracket and some in lower ones,
so the average rate on it comes out near 18%, well above the 12% often used for smaller withdrawals.

## Factors and monthly percents

Monthly `percent` for each age, by the account's yearly return:

| Age | Factor | 3% | 4% | 5% | 6% | 7% | 8% |
|---|---|---|---|---|---|---|---|
| 73 | 26.5 | 0.3157 | 0.3143 | 0.3129 | 0.3115 | 0.3101 | 0.3088 |
| 74 | 25.5 | 0.3283 | 0.3268 | 0.3253 | 0.3239 | 0.3225 | 0.3211 |
| 75 | 24.6 | 0.3405 | 0.3390 | 0.3375 | 0.3360 | 0.3345 | 0.3330 |
| 76 | 23.7 | 0.3537 | 0.3521 | 0.3505 | 0.3490 | 0.3475 | 0.3459 |
| 77 | 22.9 | 0.3663 | 0.3647 | 0.3630 | 0.3614 | 0.3598 | 0.3583 |
| 78 | 22.0 | 0.3816 | 0.3799 | 0.3782 | 0.3765 | 0.3749 | 0.3732 |
| 79 | 21.1 | 0.3983 | 0.3965 | 0.3947 | 0.3930 | 0.3912 | 0.3895 |
| 80 | 20.2 | 0.4164 | 0.4146 | 0.4127 | 0.4109 | 0.4091 | 0.4073 |
| 81 | 19.4 | 0.4340 | 0.4321 | 0.4301 | 0.4282 | 0.4263 | 0.4245 |
| 82 | 18.5 | 0.4557 | 0.4536 | 0.4516 | 0.4496 | 0.4476 | 0.4456 |
| 83 | 17.7 | 0.4768 | 0.4747 | 0.4725 | 0.4704 | 0.4684 | 0.4663 |
| 84 | 16.8 | 0.5031 | 0.5008 | 0.4986 | 0.4964 | 0.4942 | 0.4920 |
| 85 | 16.0 | 0.5290 | 0.5266 | 0.5243 | 0.5219 | 0.5196 | 0.5173 |
| 86 | 15.2 | 0.5577 | 0.5552 | 0.5527 | 0.5502 | 0.5478 | 0.5454 |
| 87 | 14.4 | 0.5898 | 0.5871 | 0.5844 | 0.5818 | 0.5792 | 0.5767 |
| 88 | 13.7 | 0.6209 | 0.6181 | 0.6153 | 0.6126 | 0.6099 | 0.6072 |
| 89 | 12.9 | 0.6609 | 0.6579 | 0.6549 | 0.6520 | 0.6491 | 0.6462 |
| 90 | 12.2 | 0.7003 | 0.6972 | 0.6940 | 0.6909 | 0.6878 | 0.6848 |
| 91 | 11.5 | 0.7448 | 0.7414 | 0.7380 | 0.7347 | 0.7314 | 0.7282 |
| 92 | 10.8 | 0.7953 | 0.7916 | 0.7880 | 0.7845 | 0.7810 | 0.7775 |
| 93 | 10.1 | 0.8531 | 0.8492 | 0.8453 | 0.8415 | 0.8377 | 0.8340 |
| 94 | 9.5 | 0.9098 | 0.9056 | 0.9015 | 0.8974 | 0.8934 | 0.8894 |
| 95 | 8.9 | 0.9745 | 0.9701 | 0.9656 | 0.9613 | 0.9569 | 0.9527 |
| 96 | 8.4 | 1.0360 | 1.0312 | 1.0265 | 1.0219 | 1.0173 | 1.0127 |
| 97 | 7.8 | 1.1209 | 1.1157 | 1.1106 | 1.1056 | 1.1006 | 1.0956 |
| 98 | 7.3 | 1.2030 | 1.1975 | 1.1920 | 1.1865 | 1.1812 | 1.1759 |
| 99 | 6.8 | 1.2982 | 1.2922 | 1.2862 | 1.2803 | 1.2745 | 1.2688 |
| 100 | 6.4 | 1.3860 | 1.3795 | 1.3731 | 1.3668 | 1.3606 | 1.3544 |
| 101 | 6.0 | 1.4865 | 1.4795 | 1.4726 | 1.4658 | 1.4591 | 1.4525 |
| 102 | 5.6 | 1.6027 | 1.5952 | 1.5877 | 1.5804 | 1.5731 | 1.5660 |
| 103 | 5.2 | 1.7388 | 1.7306 | 1.7225 | 1.7144 | 1.7065 | 1.6987 |
| 104 | 4.9 | 1.8571 | 1.8483 | 1.8396 | 1.8310 | 1.8225 | 1.8141 |
| 105 | 4.6 | 1.9927 | 1.9832 | 1.9739 | 1.9646 | 1.9555 | 1.9464 |
| 106 | 4.3 | 2.1499 | 2.1396 | 2.1294 | 2.1194 | 2.1095 | 2.0997 |
| 107 | 4.1 | 2.2693 | 2.2584 | 2.2476 | 2.2370 | 2.2264 | 2.2161 |
| 108 | 3.9 | 2.4029 | 2.3913 | 2.3798 | 2.3685 | 2.3573 | 2.3462 |
| 109 | 3.7 | 2.5533 | 2.5409 | 2.5286 | 2.5165 | 2.5045 | 2.4927 |
| 110 | 3.5 | 2.7239 | 2.7106 | 2.6975 | 2.6845 | 2.6716 | 2.6590 |
