# What's new in Retirement Estimator for Claude

The plugin's version is the Retirement Estimator skill's version. The Social Security claiming add-on
has its own version numbers, listed after it. The newest version is first in each list.

## Retirement Estimator skill

The newest version is first. The skill's version is separate from the app's version.

### 1.6.10 (2027-01-01)

- **Required withdrawals when you already withdraw from the account:** Claude compares them with your withdrawal
  including its tax, tells you which years it covers and the first year it doesn't, and describes the tax correctly.

### 1.6.9 (2027-01-01)

- **Spending an account down, near the end or with a small account:** the monthly spending came out too low when your
  other income is more than what's left in the account. Corrected; if that's you, ask Claude to redo the figure.
- **A spend-down plan that ends earlier in the month than its payment day** no longer counts one withdrawal too many.
- **Required withdrawals in a spend-down plan** are compared with your withdrawals for each calendar year.
- **A change to keep and a what-if in one request:** Claude gives you two files and the order to open them in.
- **Bringing a plan up to date partway through the month** accounts for groceries you haven't bought yet, also in a
  plan with start dates.

### 1.6.8 (2027-01-01)

- **Spending an account down, the redo before each withdrawal:** in a plan without begin dates the new monthly
  spending came out slightly too high (about 0.3%) when it went in through Update Balances or an update file.
  Corrected; if you use this, ask Claude to redo the figure before your next withdrawal.
- **Required withdrawals in a spend-down plan:** what you already took this year counts toward the year's amount.

### 1.6.7 (2027-01-01)

- **Bringing a plan up to date on a day that isn't your bills' day:** Claude can keep your pay and bills on their
  usual day from today's balances alone, and tells you when the first moved raise comes.
- **A change partway through the year** now starts on the day of the month your plan's pay and bills use.
- **Spending an account down:** clearer handling of this year's required withdrawal, of a first redo before the
  plan begins, and of cash you keep aside.

### 1.6.6 (2027-01-01)

- **Paying a loan off early with one payment:** Claude adds the payoff as a one-time cost in place of that
  month's regular payment and ends the loan there.
- **A savings balance from a few days after the plan's start date** is used as you gave it.
- **When a rebuilt plan moves your yearly raises,** Claude tells you the new month and offers to keep the old one.

### 1.6.5 (2027-01-01)

- **A plan rebuilt partway through the month:** Claude now says that yearly raises count from the plan's new
  start date, and accounts for spending that comes out through the month, such as groceries. Version 1.6.4 had
  this wrong.

### 1.6.4 (2027-01-01)

- **Updating your balances on a day your bills aren't due:** Claude now asks which pay and bills have just gone
  through, so they aren't counted twice on the update's date.
- **A bill that will change on a later date,** such as rent going up in July: Claude gives the steps to add it
  after an update, with the right dates.
- **"Show me the old plan against the new one":** Claude keeps your plan in the app and gives the changed one to
  import with Compare.
- **Budgets:** weekly pay stays weekly when it only goes into accounts, weekly and six-monthly bills are made
  monthly, and retirement accounts don't pay bills for someone under 59½ unless you ask.
- **A sum of money you name,** such as a gift or "cut by $300 a month", is used as you gave it. Only the price of
  something bought later is raised for inflation.
- **More defaults when you don't say:** which account pays first, raises on pay and pensions, a Medicare premium
  taken from pay, and accounts with two owners.
- **Checking an update file:** the checking script can compare it with its plan file.

### 1.6.3 (2027-01-01)

- **A plan that starts mid-month,** such as on the 15th: required minimum distributions (RMDs) now run on that
  day too.
- **Amounts you give as bank deposits** are taken as they are, with no tax taken off again. The same goes for
  income whose tax is already in your plan as its own bill, such as estimated tax payments.
- **A yearly bill with a due date,** such as property tax each November: Claude spreads it over the year, tells
  you so, and offers to put it on its date.
- **Before you open the graph,** Claude tells you when the app will first list advisories about dates, and what
  to tap.
- **More everyday cases covered:** pay or a bill on the last day of each month, a yearly bill due on February 29,
  and bills on uneven dates.

### 1.6.2 (2026-12-31)

- **New names on Social Security statements:** Claude knows that the "Standard Monthly Benefit Age" on a newer
  statement is the full retirement age. The Social Security add-on 1.1.4 covers all three new names.

### 1.6.1 (2026-12-31)

- **Something already under way,** such as a pension paid since 2019 or a lease that began last August: Claude
  enters today's amount with no start date, so the plan counts it from the plan's first day. A raise that comes
  in another month gets its own start date.
- **Rebuilding a plan from a CSV report:** from app 1.8.1's reports Claude keeps an account's yearly growth rate
  to two decimals, so the rebuilt plan matches the report.
- **The plan checker** points out an item that begins before its scenario.

### 1.6.0 (2026-12-27)

- **Just ask.** Questions such as "Will my money last?" or "How much can I take out each month?" now start the
  skill, even when you don't name the app.
- **Plans are checked before you get them.** Claude runs a checker that knows the app's import rules on every
  plan and update file, so a mistake is fixed before you open the file.
- **RMD estimates are worked out by a script,** one transfer for each year of age, and Claude asks for both
  spouses' birth years. If this year's RMD is still to come, the plan accounts for it first.
- **"How long does the money last?"** Claude shows you where to read the answer on the app's graph.
- **Turning 65 during the plan:** Claude asks about health coverage now and what you expect Medicare to cost.
- **Matches app 1.8.1:** CSV reports show rates with up to four decimals, so a plan rebuilt from a report keeps
  finer rates. Names such as "401(k)" or "Dad's IRA" stay as you typed them. The app's help is updated too.
- **Small differences after an edit:** in app 1.8.0 and earlier, saving an item rounded its rates to two
  decimals. Claude can explain when that moved a result; app 1.8.1 keeps them exactly.
- **A spouse's Social Security benefit** is compared using the amounts at full retirement age.

### 1.5.3 (2026-12-26)

- **One-time costs and lump sums**, such as a new roof, a car every few years or a house sale, now have a
  tested recipe. So do debts, income that starts years from now, and when yearly raises come.
- **Monte Carlo with a set withdrawal.** When a plan measures out a regular withdrawal, the accounts that come
  later can now cover it too, so the chance of success reflects all your savings.
- **Social Security raises:** the raise SSA has announced for next January is used instead of an assumed one.
- **RMDs:** clearer choices, including when you aren't sure, and guidance for more than one pre-tax account.
- **Clearer steps** for the graph's date advisory and for adding a new account by hand, and item names you can
  edit freely in the app.

### 1.5.2 (2026-10-26)

- **Spend-downs stay on target with Update Balances.** When you redo a spend-down before a
  withdrawal with Update Balances or an update file, Claude now counts the interest the app adds on
  that day, so the account still ends at about $0 at your target age instead of leaving money unspent.
  Claude can also give you the redo as an update file to open on your device.

### 1.5.1 (2026-10-26)

- Steps for updating the skill now match Claude's current menus: under **Customize** ▸ **Skills**,
  tap **+ Add** ▸ **Upload skill**, choose the new zip, and tap **Upload and replace**. Your earlier
  version stays in the skill's version history.

### 1.5.0 (2026-10-26)

- **Update Balances.** When only balances and dates change, Claude points you to the app's new
  Money ▸ Update Balances instead of building a new plan file, including before each spend-down
  withdrawal. Pick any date; when your scenarios give different values, you choose which one they
  come from. A scenario with transfer conflicts can be fixed right from Update Balances.
  Claude explains what isn't carried forward (unpaid bills, pay not yet passed on), when an undated
  yearly bill comes due after an update, and gives yearly bills a begin date when it knows the due date.
- **Update files.** Claude can fill Update Balances in for you: give it the date and your statement
  balances, and it writes a small update file. Open it in the app, check the values, and tap Review ▸
  Apply. It can use a CSV report for the exact item names and to compare your balances with the plan.
  A new account or bill can't go in an update file; Claude gives you the values to add it in the app.
- **Better plans for couples and people still working:** employer match, pay every two weeks, a
  minimum kept in savings, fewer transfers, costs that start later, and when a couple's plan ends
  (new `reference/recipes.md`). Spend-downs work for a full plan before retirement, and the RMD
  check can turn a barely-used account into an RMD what-if.
- **Premium is assumed.** Claude says you'll need Premium and builds the plan the way it should be,
  without trimming it to the free limits. A yearly bill can keep its due date with its own fund.
- **Growing withdrawals kept intact.** When Claude rebuilds a plan from a CSV report, it recognizes
  an expense you use to make a withdrawal grow (account → expense → savings), keeps every transfer
  of it, including one that covers its tax from savings, and describes it as a withdrawal, not a
  bill.
- **RMDs next to withdrawals you already have.** When your 401(k) or IRA already pays a bill or a
  growing withdrawal, Claude puts the RMDs into a new account that pays those first. Each year the
  account pays whichever is larger, the RMD or your usual withdrawal, never both, and your existing
  transfers stay as they are. RMD money you don't need is kept in the new account.
- **Undated items stay undated.** A CSV report shows the scenario's dates for items with no Begin or
  End Date (from app 1.8.0, that item's column titles say "Begin Date (Scenario Begin)" /
  "End Date (Scenario End)"). When rebuilding from one,
  Claude leaves those dates out, so transfers and accounts keep following the scenario instead of
  getting a fixed start date before the income they carry.

### 1.4.1 (2026-10-03)

- Available as the **retirement-estimator** plugin in Claude's plugin directory, together with the
  Social Security claiming add-on. Added from the directory, updates arrive on their own.

### 1.4.0 (2026-10-03)

- **Spend down by a target age.** Ask how much you can spend each month so an account lasts until
  an age you choose, such as 90. Claude works out the monthly spending and this month's withdrawal,
  builds the plan, and explains the Monte Carlo odds and what to weigh, such as living past
  the age you chose. Before every withdrawal, give Claude the new
  balance: it redoes the numbers so the plan stays on track to the age you chose.

### 1.3.2 (2026-10-03)

- **Social Security claiming add-on.** When you ask when to start Social Security, Claude uses the
  new Social Security claiming add-on if you have it. If you don't, Claude tells you where to get
  it, and can still compare claiming ages using the amounts on your Social Security statement.

### 1.3.1 (2026-10-03)

- Steps for adding and updating the skill now match Claude's current menus: tap your name or
  initials ▸ **Settings**, then under **Customize** ▸ **Skills**. To update, tap
  **retirement-estimator** ▸ **⋯** ▸ **Replace** and choose the new zip.

### 1.3.0 (2026-10-02)

- **Changing a plan that's already in the app.** The app can't export a plan file, so Claude rebuilds
  your plan from a **CSV report**, which lists every item's settings (transfers in priority order).
  Claude reads only the settings rows to keep usage down, makes the changes you ask for, and
  suggests an Export Data backup before you import with Replace.
- **New reference on CSV reports:** their layout, how each column maps to the plan file, and what to
  watch for (investment returns shown per period, percents shown rounded, balances shown
  after that day's transfers).
- **Lower usage with repeat CSV reports.** When you send a new report, Claude compares it with the
  previous one and tells you only what changed, instead of reading the whole file again. It also
  checks a newly imported plan against the file it built.
- **RMDs that replace a withdrawal.** If your 401(k) already sends a regular withdrawal to savings,
  Claude can replace it with RMDs from the first RMD year, at the same priority, so nothing is taken
  twice, then check with a CSV report that the RMDs are the larger amount.
- **Tax on RMDs.** If you ask, Claude estimates an average tax rate for your RMDs and explains its
  assumptions.

### 1.2.2 (2026-10-02)

- Updating the skill: Claude now tells you to use **Replace** in Claude's Settings ▸ Skills
  (⋯ ▸ Replace) to install a newer version, instead of uploading it again.

### 1.2.1 (2026-10-01)

- Example scenarios added to the 1.0.0 notes, to show what Claude does for you.

### 1.2.0 (2026-10-01)

- **Required minimum distributions (RMDs).** If you have a traditional 401(k) or IRA, Claude
  explains what an RMD is and asks whether you'd like your plan to include an estimate. If the
  account isn't paying your bills, Claude adds each year's RMD to the plan. If it is, Claude checks
  after the import that your planned withdrawals reach each year's RMD.
- **Pay left over after bills** is moved into your savings account.
- **Accounts you keep out of the drawdown order.** Claude points out what happens if the accounts
  that pay your bills run out, and offers a what-if.
- New suggested starting values for a bond-heavy account and for tax on savings interest.

### 1.1.0 (2026-10-01)

- **Moving money between accounts that grows each year,** such as an inflation-adjusted withdrawal
  from a 401(k), Roth conversions over a set of years, shifting gradually into bonds, or
  contributing up to a limit that rises each year.

### 1.0.0 (2026-09-26)

- First release. Claude interviews you one question at a time, builds your plan as a file that
  Retirement Estimator imports, and helps you read the results and try what-ifs.
- **Example: planning retirement.** "I'm 62 and want to retire at 65." Claude asks about your
  Social Security, accounts and spending, one question at a time, builds the plan, and after you
  import it shows you how long your money lasts.
- **Example: a monthly budget.** "Does my pay cover my bills, and can I save $300 a month?" Claude
  sets up your pay, bills and savings goal so you can see each month where your money goes.
- **Example: what-ifs.** "What if I retire at 67 instead?" Claude makes a second version of your
  plan with only that change, and you see both on one graph.
- **Example: which account to spend first.** Social Security first, then savings, then the 401(k):
  Claude sets up the order you choose, and you see when each account is drawn down.
- **Example: a couple.** Claude sets up each person's income and accounts, so the plan covers both
  of you.
- **Example: a big one-time cost.** A new car in 2028 or a roof repair: Claude adds it on its date
  and shows the effect on your savings.
- **Example: reading your results.** Send Claude a screenshot of your graph and it explains what
  it shows: whether the money lasts, and the few numbers that matter most.

## Social Security claiming add-on

The newest version is first. This add-on works alongside the Retirement Estimator skill and has its
own version number.

### 1.1.9 (2027-01-01)

- **A plan that begins after Social Security's first payment** (one that starts when you retire, say) now has every
  January raise up to its start. Before, the amount was too low when the plan began in a later year, and the raises
  came in the plan's starting month instead of January. If that's your plan, ask Claude to compare the ages again.
- **A plan whose Social Security transfer has a start date:** every claiming age you compare now pays your bills from its
  own first payment, not from the old date. If that's your plan, ask Claude to compare the ages again.
- **An age that starts after your plan ends:** Claude tells you that its scenario has no Social Security.

### 1.1.8 (2027-01-01)

- **Couples:** clearer names for each person's Social Security and for the pairs you compare.
- **Under 62:** an amount you read shortly before January isn't raised again, since January's raise doesn't change it.
- **Comparing:** Claude says which graph lines to look at, and to compare the new choices with each other.

### 1.1.7 (2027-01-01)

- **A plan that has no Social Security yet:** Claude now always connects the new Social Security incomes to
  your bills, and says which tax it used.
- **"When I retire"** as a claiming age means the month after your last month with pay.

### 1.1.6 (2027-01-01)

- **A first payment dated before your plan starts** no longer gets a begin date in the plan, so its payments
  aren't counted from the earlier date all at once.

### 1.1.5 (2027-01-01)

- **Still working when benefits would start?** Before full retirement age, Social Security can withhold benefits
  while you have pay from work. Claude now always tells you when a claiming age you compare overlaps your working
  months. The amount withheld isn't calculated.
- **An amount read before January:** if your benefit figure is from last year, Claude adds the January raise.
- **"Now" is named by the right age.** The age shown for starting now was one month low for most birthdays. The
  amounts and dates were right.

### 1.1.4 (2026-12-31)

- **New names on Social Security statements.** A law signed in November 2026 renames the claiming ages: 62 is
  the Minimum Monthly Benefit Age, full retirement age is the Standard Monthly Benefit Age and 70 is the
  Maximum Monthly Benefit Age. Claude understands both sets of names and tells you which is which. The ages,
  amounts and rules are the same.

### 1.1.3 (2026-12-27)

- From mid October, Claude is told when the next January's announced raise is missing, and can add it.

### 1.1.2 (2026-12-26)

- **Yearly raises in January:** a claiming age whose payments start in another month now goes into the
  plan as two incomes, the first year and the years after, so each cost-of-living increase
  arrives in January, as Social Security pays it.
- **January 2027's raise** is SSA's announced 3.6% for people who have turned 62, instead of the assumed rate.

### 1.1.1 (2026-10-26)

- Steps for updating the skill now match Claude's current menus: under **Customize** ▸ **Skills**,
  tap **+ Add** ▸ **Upload skill**, choose the new zip, and tap **Upload and replace**. Your earlier
  version stays in the skill's version history.

### 1.1.0 (2026-10-26)

- **Couples:** compare claiming ages for both of you, one scenario per pair of ages you choose.
- Statement amounts at other ages that don't match SSA's rules are pointed out, and stopping work
  early is explained in a line.
- Premium is assumed, as in the Retirement Estimator skill; no separate plan per age to fit the free limits.

### 1.0.2 (2026-10-03)

- Included in the **retirement-estimator** plugin in Claude's plugin directory. Added from the
  directory, updates arrive on their own.

### 1.0.1 (2026-10-03)

- **Claiming months follow SSA's rules exactly.** Full retirement age and later claiming ages start
  in the month you reach them, and the earliest claim at 62 needs the whole month. For most people
  the earliest claim is now correctly 62 and 1 month (70.42% of the full amount with a full
  retirement age of 67).

### 1.0.0 (2026-10-03)

- **Social Security claiming ages.** Give Claude the monthly benefit at full retirement age from
  your Social Security statement and your birth date. Claude works out your benefit at any claiming
  age from 62 to 70 with SSA's official rules, and adds each age you want to compare to your plan
  as its own scenario, so you can see them side by side with Compare Graphs.
