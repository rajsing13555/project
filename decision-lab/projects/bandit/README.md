# Discovery versus conversion

**Artificial Intelligence** · Thompson sampling · Online learning

When a shopper’s preferences change, how quickly should a recommender forget?

## Method and assumptions

Simulate three product placements over 120 days and 250 independent stores. Swap the strongest category halfway through. Compare discounted beta posteriors against a fixed first-slot rule and the expected reward of an informed oracle.

## Results

Retaining 98% of history each day earns 21.64 clicks per store over 120 days versus 18.62 for a fixed placement. Keeping all history slows adaptation.

| Daily history retained (%) | Adaptive clicks | Static clicks | Oracle clicks |
| --- | --- | --- | --- |
| 50 | 19.416 | 18.624 | 33.0 |
| 60 | 19.916 | 18.624 | 33.0 |
| 70 | 20.08 | 18.624 | 33.0 |
| 80 | 20.272 | 18.624 | 33.0 |
| 85 | 20.4 | 18.624 | 33.0 |
| 90 | 20.952 | 18.624 | 33.0 |
| 95 | 21.516 | 18.624 | 33.0 |
| 98 | 21.644 | 18.624 | 33.0 |
| 99 | 21.456 | 18.624 | 33.0 |
| 100 | 20.376 | 18.624 | 33.0 |

## Decision rule

Track how quickly the policy recovers after the switch. Require minimum exposure and a stable holdout before testing with customers.

## Limitations

Rewards are independent Bernoulli draws and the shift is abrupt. The oracle is an expected upper benchmark. Real shoppers produce delayed, correlated feedback.

## Reproduce

From the decision-lab directory after installing [dependencies](../../requirements.txt), run

    python lab.py bandit

[Model](model.py) · [Scenario settings](case.json) · [CSV](results.csv) · [Portfolio](../../README.md)
