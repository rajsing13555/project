# Who benefits from a coupon?

**Data Science** · Causal inference · T-learner

Can a retailer spend less by targeting incremental buyers instead of likely buyers?

## Method and assumptions

Randomize coupon exposure among 60,000 customers. Train separate purchase models by treatment on 40,000 rows. On untouched customers, estimate incremental margin using inverse probability weighting against no offer. A purchase earns ₹300 before a ₹60 coupon.

## Results

At 20% reach, the uplift model estimates ₹294,240 in incremental margin versus ₹7,680 for targeting likely buyers. The estimate peaks at 35% reach in this sample.

| Customers targeted (%) | Uplift policy (₹) | Propensity policy (₹) | Random policy (₹) |
| --- | --- | --- | --- |
| 5 | 72960.0 | -48000.0 | 1680.0 |
| 10 | 163560.0 | -42240.0 | 21120.0 |
| 15 | 236880.0 | -24120.0 | 24240.0 |
| 20 | 294240.0 | 7680.0 | 34200.0 |
| 25 | 341160.0 | 57720.0 | 48480.0 |
| 30 | 366600.0 | 103440.0 | 51720.0 |
| 35 | 376680.0 | 154200.0 | 70560.0 |
| 40 | 367320.0 | 184320.0 | 82800.0 |
| 45 | 370560.0 | 222480.0 | 82320.0 |
| 50 | 372000.0 | 214560.0 | 104400.0 |

## Decision rule

Compare targeted policies at equal reach. Require an independent randomized pilot and uncertainty estimates before spending on the best observed segment.

## Limitations

The synthetic response curve rewards mid-intent buyers. Exposure probability is known and constant. Reusing this holdout for budget selection makes the apparent optimum optimistic.

## Reproduce

From the decision-lab directory after installing [dependencies](../../requirements.txt), run

    python lab.py uplift

[Model](model.py) · [Scenario settings](case.json) · [CSV](results.csv) · [Portfolio](../../README.md)
