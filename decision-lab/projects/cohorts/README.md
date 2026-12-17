# Retention without censoring bias

**Product Analytics** · SQLite · Cohort retention

How much does counting immature cohorts understate repeat activity?

## Method and assumptions

Create 6,000 accounts across sixteen weeks with duplicate sessions. Count distinct active users at each age. Compare a denominator restricted to observable accounts with one that includes recent signups.

## Results

At week six, 29.98% of eligible users return. Counting all signups reports only 18.53% because 2,291 users have not had six weeks to return.

| Weeks since signup (weeks) | Eligible retention (%) | Naive retention (%) | Eligible users |
| --- | --- | --- | --- |
| 1 | 51.994 | 48.683 | 5618.0 |
| 2 | 48.228 | 41.733 | 5192.0 |
| 3 | 42.047 | 33.75 | 4816.0 |
| 4 | 38.546 | 28.55 | 4444.0 |
| 5 | 33.594 | 22.883 | 4087.0 |
| 6 | 29.981 | 18.533 | 3709.0 |
| 7 | 27.88 | 15.45 | 3325.0 |
| 8 | 26.28 | 13.0 | 2968.0 |
| 9 | 22.787 | 9.867 | 2598.0 |
| 10 | 21.022 | 7.817 | 2231.0 |
| 11 | 18.822 | 5.75 | 1833.0 |
| 12 | 16.632 | 4.05 | 1461.0 |

## Decision rule

Add an eligibility flag to the retention dashboard. Publish the number of mature users beside each rate and audit cohort mix before diagnosing a decline.

## Limitations

Retention means any activity during the exact target week. The observation window ends at week 15. Equal age does not control for changes in acquisition quality.

## Reproduce

From the decision-lab directory after installing [dependencies](../../requirements.txt), run

    python lab.py cohorts

[Model](model.py) · [Scenario settings](case.json) · [CSV](results.csv) · [Portfolio](../../README.md)
