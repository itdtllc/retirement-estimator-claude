# What's new in the Social Security claiming add-on

The newest version is first. This add-on works alongside the Retirement Estimator skill and has its
own version number.

## 1.1.9 (2027-01-01)

- **A plan that begins after Social Security's first payment** (one that starts when you retire, say) now has every
  January raise up to its start. Before, the amount was too low when the plan began in a later year, and the raises
  came in the plan's starting month instead of January. If that's your plan, ask Claude to compare the ages again.
- **A plan whose Social Security transfer has a start date:** every claiming age you compare now pays your bills from its
  own first payment, not from the old date. If that's your plan, ask Claude to compare the ages again.
- **An age that starts after your plan ends:** Claude tells you that its scenario has no Social Security.

## 1.1.8 (2027-01-01)

- **Couples:** clearer names for each person's Social Security and for the pairs you compare.
- **Under 62:** an amount you read shortly before January isn't raised again, since January's raise doesn't change it.
- **Comparing:** Claude says which graph lines to look at, and to compare the new choices with each other.

## 1.1.7 (2027-01-01)

- **A plan that has no Social Security yet:** Claude now always connects the new Social Security incomes to
  your bills, and says which tax it used.
- **"When I retire"** as a claiming age means the month after your last month with pay.

## 1.1.6 (2027-01-01)

- **A first payment dated before your plan starts** no longer gets a begin date in the plan, so its payments
  aren't counted from the earlier date all at once.

## 1.1.5 (2027-01-01)

- **Still working when benefits would start?** Before full retirement age, Social Security can withhold benefits
  while you have pay from work. Claude now always tells you when a claiming age you compare overlaps your working
  months. The amount withheld isn't calculated.
- **An amount read before January:** if your benefit figure is from last year, Claude adds the January raise.
- **"Now" is named by the right age.** The age shown for starting now was one month low for most birthdays. The
  amounts and dates were right.

## 1.1.4 (2026-12-31)

- **New names on Social Security statements.** A law signed in November 2026 renames the claiming ages: 62 is
  the Minimum Monthly Benefit Age, full retirement age is the Standard Monthly Benefit Age and 70 is the
  Maximum Monthly Benefit Age. Claude understands both sets of names and tells you which is which. The ages,
  amounts and rules are the same.

## 1.1.3 (2026-12-27)

- From mid October, Claude is told when the next January's announced raise is missing, and can add it.

## 1.1.2 (2026-12-26)

- **Yearly raises in January:** a claiming age whose payments start in another month now goes into the
  plan as two incomes, the first year and the years after, so each cost-of-living increase
  arrives in January, as Social Security pays it.
- **January 2027's raise** is SSA's announced 3.6% for people who have turned 62, instead of the assumed rate.

## 1.1.1 (2026-10-26)

- Steps for updating the skill now match Claude's current menus: under **Customize** ▸ **Skills**,
  tap **+ Add** ▸ **Upload skill**, choose the new zip, and tap **Upload and replace**. Your earlier
  version stays in the skill's version history.

## 1.1.0 (2026-10-26)

- **Couples:** compare claiming ages for both of you, one scenario per pair of ages you choose.
- Statement amounts at other ages that don't match SSA's rules are pointed out, and stopping work
  early is explained in a line.
- Premium is assumed, as in the Retirement Estimator skill; no separate plan per age to fit the free limits.

## 1.0.2 (2026-10-03)

- Included in the **retirement-estimator** plugin in Claude's plugin directory. Added from the
  directory, updates arrive on their own.

## 1.0.1 (2026-10-03)

- **Claiming months follow SSA's rules exactly.** Full retirement age and later claiming ages start
  in the month you reach them, and the earliest claim at 62 needs the whole month. For most people
  the earliest claim is now correctly 62 and 1 month (70.42% of the full amount with a full
  retirement age of 67).

## 1.0.0 (2026-10-03)

- **Social Security claiming ages.** Give Claude the monthly benefit at full retirement age from
  your Social Security statement and your birth date. Claude works out your benefit at any claiming
  age from 62 to 70 with SSA's official rules, and adds each age you want to compare to your plan
  as its own scenario, so you can see them side by side with Compare Graphs.
