# Inventory shock simulator

**Logistics & Supply Chain** · Inventory simulation · Lost sales

How much safety stock is worth carrying when supplier lead times vary?

## Method and assumptions

Replay 100 one-year demand paths with random two-to-six-day lead times. Order each evening up to four days of expected demand plus a buffer, including stock in transit. Charge ₹2 per unit held overnight and ₹45 per unit lost.

## Results

Adding a second buffer day raises the fill rate from 95.75% to 99.49% for about ₹219 more per year per store. A third day adds over ₹25,000 in annual cost.

| Buffer demand (days) | Total cost (₹) | Fill rate (%) | Lost units |
| --- | --- | --- | --- |
| 0 | 114289.38 | 85.288 | 2147.58 |
| 1 | 62598.24 | 95.746 | 621.02 |
| 2 | 62817.24 | 99.492 | 74.1 |
| 3 | 88097.81 | 99.997 | 0.37 |
| 4 | 117278.48 | 100.0 | 0.0 |
| 5 | 146478.48 | 100.0 | 0.0 |
| 6 | 175678.48 | 100.0 | 0.0 |
| 7 | 204878.48 | 100.0 | 0.0 |
| 8 | 234078.48 | 100.0 | 0.0 |
| 9 | 263278.48 | 100.0 | 0.0 |

## Decision rule

Compare the lowest-cost buffer with the smallest one meeting a 98% fill target. Confirm the working-capital limit with procurement before changing reorder rules.

## Limitations

Demand is Poisson at 40 units a day. Lost customers never backorder. All paths start with their target on hand. Unreceived final orders carry no terminal charge.

## Reproduce

From the decision-lab directory after installing [dependencies](../../requirements.txt), run

    python lab.py inventory

[Model](model.py) · [Scenario settings](case.json) · [CSV](results.csv) · [Portfolio](../../README.md)
