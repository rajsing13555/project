# Invoice matching controls

**Business Analysis** · Process redesign · Exception costing

How much variance can automated invoice matching safely accept?

## Method and assumptions

Match 10,000 invoices to orders and receipt flags. Always route duplicates and missing receipts to a reviewer. Compare the cost of manual checks with the value of undetected overbilling.

## Results

A 3% tolerance minimizes modeled cost at ₹59,386, yet 104 overcharges escape review. Tightening the tolerance to 2% catches 35 more at roughly ₹16,175 in extra total cost.

| Allowed variance (%) | Review queue | Missed errors | Total cost (₹) |
| --- | --- | --- | --- |
| 0 | 10000.0 | 0.0 | 320000.0 |
| 1 | 4772.0 | 33.0 | 156891.889 |
| 2 | 2064.0 | 69.0 | 75560.94 |
| 3 | 1321.0 | 104.0 | 59386.3 |
| 4 | 1180.0 | 148.0 | 67399.96 |
| 5 | 1116.0 | 207.0 | 83125.876 |
| 6 | 1058.0 | 265.0 | 107439.159 |
| 7 | 1007.0 | 316.0 | 129781.563 |
| 8 | 955.0 | 368.0 | 155086.949 |

## Decision rule

Accounts payable owns exceptions. Require duplicate blocking and receipt evidence even at the cheapest tolerance. Route unrecognized purchase orders to manual review in a live integration.

## Limitations

Reviewers catch every error in the simulation. Variance is relative to purchase order value. Legitimate freight adjustments are noisy and errors can overlap with them.

## Reproduce

From the decision-lab directory after installing [dependencies](../../requirements.txt), run

    python lab.py invoices

[Model](model.py) · [Scenario settings](case.json) · [CSV](results.csv) · [Portfolio](../../README.md)
