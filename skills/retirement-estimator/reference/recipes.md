# Recipes for common situations

Patterns that came up when building real plans, each checked in the app (CSV report, 2026-10-14).
SKILL.md §3 has the general rules; these apply them.

## Pay, contributions and taxes

- **What a percent from a paycheck is of.** The income's `taxPercent` comes off each payment first;
  its transfers then share the after-tax amount. A percent into an investment is a percent of the
  **gross** payment. Example: $7,083.33 a month, 22% tax, 10% → 401(k), then 100% → Savings: the
  401(k) gets $708.33 and Savings $4,816.67 ($7,083.33 − $1,558.33 tax − $708.33). So write the
  contribution percent as given (10, not 10 ÷ 0.78). Bills paid straight from the paycheck get at
  most what's left after the tax and earlier transfers (help §2.7, "What a percentage means"). The
  plan taxes the pre-tax contribution too, which makes it a little cautious; say so in a line when
  the contribution is large.
- **The leftover transfer stays at 100%.** A contribution plus the leftover transfer (income → 100%
  → Savings) adds up to more than 100% into investments. That's the intent: the leftover transfer
  gets what's left. Keep it at 100% (90% would leave money in the income every period). The app's
  checker notes it as a warning, which the app's import doesn't show; the **Import Plan** shortcut
  lists warnings ("percent transfers into investments add up to more than 100%..."). If they see it
  there, it's expected and harmless.
- **Employer match.** Its own income item, e.g. "Employer 401k Match": the match percent of the
  pay as its amount, the same `every`, `growthPercentPerYear` and `end` as the pay, no `taxPercent`,
  and one transfer 100% → the 401(k). It then rises with raises, stops at retirement, and doesn't
  come out of the pay.
- **Pay every two weeks, or weekly.** Enter it monthly (yearly pay ÷ 12; weekly pay × 52 ÷ 12) when it pays monthly bills or feeds a
  monthly savings transfer, so all its transfers share one schedule (SKILL.md §3, "One source, one
  schedule").
- **Pay or a bill on the last day of each month.** A monthly item can't start after the 28th (not every month has
  the day). Put it on the 1st of the next month and say so; for pay that ends, count the paychecks so the last one isn't lost.
- **A yearly bill due on February 29.** Use February 28 as its `begin`.
- **Bills on uneven dates** (estimated taxes on April 15, June 15, September 15 and January 15): no schedule fits. Either
  spread the year's total monthly (the default), or, when the dates matter, make each payment a one-time expense with its
  date as `begin`, fed by a monthly set-aside as in "A yearly bill on its own due date" below. Say which you did.

## Accounts

- **Keep a minimum in savings** ("keep $20,000 as an emergency fund"). Split the account into two
  investments: "Savings" (the balance above the minimum, receiving leftover pay) and "Emergency
  Fund" (the minimum), with the Emergency Fund last in the drawdown order. It's then used only when
  everything else is empty, so no bill shows unpaid while money is left. When their statement later
  shows one balance for both (an update file, SKILL.md §7), split it the same way and say so.
- **Fewer transfers: a hub.** Send every income into Savings (after any contributions) and let the
  accounts pay the bills in drawdown order, Savings first, rather than a transfer from every income to
  every bill. This takes the place of SKILL.md §3's income → bill transfers; the result is the same. Bills that
  grow at the same rate and are paid from the same accounts can be one expense (e.g. everyday
  spending + property tax ÷ 12 + insurance ÷ 12 as "Living Expenses"); list what it includes in its
  `notes` and in your summary, so later changes (and update files) use the combined amount.

- **Deposits and tax paid separately.** An amount given as what reaches the bank (a deposit, "after Medicare",
  "after withholding") is take-home: no `taxPercent`, whatever the defaults table says for pensions and Social
  Security. If it isn't clear whether tax is already out, ask. If the plan has their income tax as its own bills
  (estimated tax payments, say), don't also take the default tax off the incomes and interest those bills
  cover: that counts it twice. Say in your summary which incomes have no tax and why.

- **A yearly bill on its own due date.** Every transfer from one account must share a schedule
  (help §2.6), so when Savings also pays monthly bills, a yearly bill is normally spread monthly
  (÷ 12), also when they gave the due date: say it is spread and offer this recipe. When the due month
  matters to the person (e.g. to see December's property tax in the graph), give it its own fund instead. List these transfers in this order, after Savings' other
  bill transfers:
  1. Savings → 100% → a monthly expense "Property Tax Set-Aside" (begins with the scenario).
  2. Set-Aside → 100% → an investment "Property Tax Fund" (0% return, so it holds exactly what's
     set aside).
  3. Property Tax Fund → 100% → the yearly Property Tax, with its due date as `begin`.

  If the bill rises, the set-aside's raise falls on a different month from the bill's, so set it to
  **the yearly amount ÷ 12 × (1 + the yearly growth)**, with the same growth: $6,000 at 3% is
  $515 a month. Plain ÷ 12 falls short: checked in the app over 10 years, ÷ 12 left the bill unpaid
  from the fifth year on, while × 1.03 paid it in full every year and left a small surplus in the
  fund ($530 rising to $884). Without growth, ÷ 12 is exact. If the first due date is less than a
  year away, start the fund with a `balance` (taken out of Savings' balance) so the months until
  then fill it. Savings' transfers all stay monthly.

## Dates and amounts

- **One-time costs and lump sums** (a roof, a car, a house sale, an inheritance). Use the schedule the
  payer's other transfers use, begin on the date, and end **before the next due date**:
  `{"id": "roof", "name": "New Roof", "amount": 28000, "every": "month", "begin": "2028-04-01",
  "end": "2028-04-30"}`. It's charged once (checked in the app). Money coming in is an income written
  the same way, with a 100% transfer into the account it goes to. Don't make it yearly: that clashes
  with the payer's monthly transfers. Never write `end` equal to `begin`; the import refuses it.
- **Something bought every few years** (a car every 9 years): one one-time expense for each purchase,
  each at its own price: today's price × (1 + inflation)^years.
- **A debt with an interest rate** (a card, a loan): the plan has no field for its interest. Work out
  the payoff month from the balance, the monthly rate and the payment, enter the payment as an expense
  that ends there, and add a smaller last payment as a one-time cost. Each month: balance × (1 + yearly rate ÷ 12),
  then take off the payment. Compute it rather than estimating: $8,700 at 24% and $450 a month is 24
  payments and a last one of $309.64, $2,409.64 of interest. Say it's your arithmetic, that it assumes no new charges, and that
  the app shows the payments, not the balance owed.
- **A fixed-rate mortgage** doesn't rise: no `growthPercentPerYear`, unlike the other bills.

- **Costs that start later** (health insurance after retiring, Medicare, travel): ask whether the
  amount is today's price or the price when it starts. If it's today's, write the price at its
  start: amount × (1 + inflation)^years from the scenario's begin date (when the other bills' prices
  are set) to its start, and say so. If they don't know, or gave it without saying, treat it as today's price. An expense's growth only
  counts from its own begin date.
- **Income that starts later** (Social Security, a pension): the same question. The estimates on a
  Social Security statement are in today's dollars, so raise them: amount × (1 + yearly raise)^years to
  the start. For Social Security, count one raise for each January from today to the first payment (June 2028, asked in
  December 2026: two), as the claiming add-on does. From age 62, next January's is the announced raise (next item). If they give the amount they'll be paid at the start, use it as it is. Say which you
  used. Unraised, $2,000 today at 2.5% is 39% too low after 20 years. Two things to tell them:
  - Statement amounts assume they keep earning until they start. If they've stopped or will stop work earlier, theirs may be lower;
    the calculator at ssa.gov can show it with no more earnings.
  - Raises come each January. If payments start in another month, make two incomes: the first year (`end` December 31), then
    the raised amount (one more yearly raise) from January 1 with the yearly growth. Both get the same transfers, in the same places in the order (leave out a transfer whose own dates never overlap that part's).
- **Social Security already being paid:** SSA announces the raise each October and pays it from January: 3.6% for January 2027. For a later
  January, look it up at ssa.gov/cola or ask them. If you're asked before January, ask whether the amount is today's or the new one (if they can't say, take it as today's and say so). Asked in January or later, it is the current amount unless they say it's last year's. If it's today's and the plan
  begins in January, raise it by the announced percent first. The assumed 2.5% is for the years after. The announced raise also
  replaces the assumed one for someone who has turned 62 but hasn't started.
  **Before or after Medicare?** Bank deposits are usually after the Medicare premium. Ask for the amount before it, raise that, and put the
  premium in the bills. If they only know the deposit, raise the deposit, leave the premium out of the bills, and say it's an
  estimate: the raise applies before Medicare is taken out and the premium changes too. SSA's yearly notice has the exact amount.
  Use today's premium unless they know the new one, and say so. It can go in with the bills, or be its own expense if it should grow faster.
- **A spouse who turns 65 during the plan:** ask what their health coverage costs now, whether it's in the bills, and what they expect
  Medicare to cost. If they don't know, assume Medicare replaces the same cost, and say so.
- **Comparing two retirement ages** in one file: an item's `end` is the same in every scenario, so make one
  copy per age of everything that changes (pay, employer match, contribution, health insurance, Social Security),
  with its transfers, named for the age ("Salary to 55"). Make one scenario per age, with `exclude` switching off the other age's
  items. Accounts and bills are shared. Checked in the app (2026-12-25).
- **Retiring before 59½.** Ask which accounts they'd live on until then: a 401(k) or IRA withdrawal before 59½
  usually costs an extra 10% tax. Give the later accounts' transfers a `begin` in the month after they turn 59½, and list them in
  the order they apply from then on. Say that a Monte Carlo run fails if the early accounts run dry
  before that date, even with money left in the later ones.
- **Does the pay cover it?** Compare the first year's take-home pay with contributions plus bills. If it falls
  short, say by how much and which account covers it; that account's withdrawals may be taxed.
- **When raises come.** `growthPercentPerYear` applies on each anniversary of the item's `begin` (the
  scenario's begin if it has none), not every January. For a raise in another month, say when the plan raises it, or make
  two items: today's amount with an `end` the day before the raise (rent $1,650 to 2027-07-31), then the raised amount with
  its `begin` on the raise date and the yearly growth (rent $1,716 from 2027-08-01, +4%), both with the same transfers. Never
  begin the item in that month of an earlier year: an item begun before the scenario is counted from then, all at once
  (`plan_format.md`, "Dates").
- **A plan for N years** ends the day before the anniversary (2027-01-01 to 2031-12-31 for 5 years). The end date
  is included, so ending on 2032-01-01 adds one more month of pay and bills.
- **"How long does the money last?"** Say the app works that out, so the answer comes after the import. Then, on the graph,
  have them tap the point where the last account in the spending order reaches zero: from about then, income alone pays the bills,
  and what it doesn't cover goes unpaid. If that line never reaches zero, the money lasts to the end of the plan.
- **Couples: when the plan ends.** End the scenario at the younger person's 100th birthday unless
  they choose otherwise, and say so. An RMD scenario ends on December 31 of the year the account's
  **owner** turns 100, or later if they choose (`rmd.md` says what to add). Say that the plan keeps both people's income going to the end; when one dies,
  income usually drops. Offer that as a what-if. If one's amount at full retirement age (the Standard Monthly Benefit Age on newer statements) is less than half of the other's (use the amounts before Medicare if
  that's all they know), suggest asking SSA about a
  spouse's benefit; the plan doesn't work it out.
