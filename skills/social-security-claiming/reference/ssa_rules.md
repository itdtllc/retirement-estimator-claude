# SSA rules used by this skill

These are the rules for the person's own retirement benefit, as SSA publishes them. Sources:
the regulations in 20 CFR 404.409 (full retirement age), 404.410 (reduction for claiming early) and
404.313 (delayed retirement credits), and ssa.gov's "Retirement Benefits: Benefits Planner" pages.

## Full retirement age

Since the Claiming Age Clarity Act (H.R. 5284, signed November 20, 2026) SSA's name for it is the **Standard
Monthly Benefit Age**; 62 is the **Minimum Monthly Benefit Age** and 70 the **Maximum Monthly Benefit Age**.
The law changes names only. The regulations cited here still use the earlier names.

| Birth year | FRA |
|---|---|
| 1943–1954 | 66 |
| 1955 | 66 and 2 months |
| 1956 | 66 and 4 months |
| 1957 | 66 and 6 months |
| 1958 | 66 and 8 months |
| 1959 | 66 and 10 months |
| 1960 and later | 67 |

Someone born on January 1 uses the previous year's row, because SSA counts an age as reached the
day before the birthday.

## When an age begins

A person reaches an age the day before their birthday (20 CFR 404.102).
- **Full retirement age, 70, and any claiming age after 62** start in the month the age is reached
  (404.409: unreduced benefits "beginning with the month you attain" FRA; 404.313: delayed credits
  run to the month you attain 70). Born on the 1st: that's the month before the birthday month.
- **Age 62** needs the whole month (404.311(a)(2): before full retirement age, benefits start with
  the first month "throughout which" every requirement, including being 62, is met). Born on the
  1st or 2nd: the birthday month. Born on any other day: the month after, i.e. 62 and 1 month.

So for most people (born after the 2nd), the earliest claim is one month short of the full early
reduction: with FRA 67, 59 months early = 70.42% of the FRA amount, not 70%.

## Reduction for claiming early

- 5/9 of 1% for each of the first 36 months before FRA (20% for 36 months).
- 5/12 of 1% for each month beyond 36 (5% a year).

## Credit for claiming late (born 1943 or later)

- 2/3 of 1% for each month after FRA (8% a year), up to age 70. Nothing is gained after 70.
- SSA actually adds credits earned during a year in the following January (except at 70). The
  skill applies them from the start, which is the amount the person settles at.

## Rounding and payment

- The monthly benefit is rounded down to the whole dollar.
- The benefit for a month is paid in the following month.

## Yearly raises (COLAs)

- A COLA takes effect in December and is first paid in January (ssa.gov, "Latest Cost-of-Living Adjustment").
- It applies from December of the year a person turns 62 (20 CFR 404.271). Before that, the estimate moves with
  national wages instead; the skill uses the assumed COLA for those years too, which is a simplification.
- Announced: 3.6% for January 2027 (SSA, October 14, 2026). **Add the new one to `ANNOUNCED_COLAS` in the script each October.**

## Claiming late, with back benefits

After full retirement age, an application can reach back up to 6 months, never to a month before full retirement age
(20 CFR 404.621(a)(2) and (3)).

## Check values (percent of the FRA amount)

| Claim at | FRA 66 | FRA 66 + 6 mo | FRA 67 |
|---|---|---|---|
| 62 | 75% | 72.5% | 70% |
| 63 | 80% | 77.5% | 75% |
| 64 | 86.67% | 83.33% | 80% |
| 65 | 93.33% | 90% | 86.67% |
| 66 | 100% | 96.67% | 93.33% |
| 67 | 108% | 104% | 100% |
| 68 | 116% | 112% | 108% |
| 69 | 124% | 120% | 116% |
| 70 | 132% | 128% | 124% |

## Not covered

Spousal and survivor benefits, the earnings test (benefits withheld if working before FRA),
Medicare premiums deducted from the benefit, and income tax on benefits.

The earnings test is not calculated, but it must be mentioned whenever a claiming age before FRA overlaps
months with pay from work (SKILL.md, "Still working and claiming before full retirement age").
