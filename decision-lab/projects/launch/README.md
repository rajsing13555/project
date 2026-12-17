# Same-day delivery pilot

**Product Management** · Unit economics · Monte Carlo

What adoption level makes a premium delivery option viable?

## Method and assumptions

Model a monthly pilot with 20,000 eligible customers, a ₹99 fee and ₹48,000 fixed operating cost. Sample fulfillment cost, cannibalization and repeat usage across 4,000 scenarios.

## Results

At 6% adoption, median monthly profit is positive while the downside case loses ₹18,626. At 10%, even the tenth percentile is just above break-even.

| Eligible users adopting (%) | Median profit (₹) | 10th percentile (₹) | Profitable trials (%) |
| --- | --- | --- | --- |
| 2 | -29369.853 | -38208.71 | 0.0 |
| 4 | -10739.705 | -28417.419 | 24.775 |
| 6 | 7890.442 | -18626.129 | 65.325 |
| 8 | 26520.589 | -8834.839 | 82.75 |
| 10 | 45150.736 | 956.452 | 90.5 |
| 12 | 63780.884 | 10747.742 | 94.3 |
| 14 | 82411.031 | 20539.032 | 96.4 |
| 16 | 101041.178 | 30330.322 | 97.25 |
| 18 | 119671.326 | 40121.613 | 98.075 |
| 20 | 138301.473 | 49912.903 | 98.65 |

## Decision rule

Pilot in one delivery zone only after the downside case covers fixed cost. Track repeat orders, on-time delivery and support contacts with a holdout zone.

## Limitations

Adoption is a scenario input. Unit costs and substitution are independent assumptions. The model excludes peak-hour capacity and changes to base-product retention.

## Reproduce

From the decision-lab directory after installing [dependencies](../../requirements.txt), run

    python lab.py launch

[Model](model.py) · [Scenario settings](case.json) · [CSV](results.csv) · [Portfolio](../../README.md)

[Product brief and acceptance criteria](brief.md)
